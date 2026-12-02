"""Verifica fuentes, campos Word, integridad del PDF y destinos de los índices."""
import json,re,subprocess,unicodedata,csv
from pathlib import Path
from zipfile import ZipFile
from lxml import etree

BASE=Path(__file__).resolve().parent
OUT=BASE/'output'
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def norm(text):
 return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',text).encode('ascii','ignore').decode().lower())

c1=json.loads((BASE/'cap1.json').read_text());c2=json.loads((BASE/'cap2.json').read_text())
refs={r['id']:r for r in c2['references']}
used=set(re.findall(r'\[\[([A-Z][A-Z0-9_]+)\]\]',json.dumps([c1,c2['sections']],ensure_ascii=False)))
assert used==set(refs),(used-set(refs),set(refs)-used)
assert all(r['verified'] and r['url'].startswith('https://') for r in refs.values())
source_control=json.loads((BASE/'control_fuentes_integral.json').read_text())
assert {r['id'] for r in source_control['fuentes']}==used
result={'references':len(refs),'citation_reference_match':True,'documents':{}}

for name in ['Tesis_capitulos_I_II_revision_integral','Informe_revision_integral']:
 with ZipFile(OUT/(name+'.docx')) as z:
  tree=etree.fromstring(z.read('word/document.xml'))
  text='\n'.join(tree.xpath('//w:t/text()',namespaces=NS))
  fields=' '.join(tree.xpath('//w:instrText/text()',namespaces=NS))
  assert not re.search(r'\[\[[A-Z][A-Z0-9_]+\]\]',text),'Token sin resolver'
  for error in ['Error! Reference','Error: Reference','Error! Bookmark','\\frac','\\begin{','\\int']:
   assert error not in text,(name,error)
  record={'toc_fields':fields.count('TOC'),'tables':len(tree.xpath('//w:tbl',namespaces=NS)),'pending_markers':text.count('[DATO FALTANTE'),'assumption_markers':text.count('[SUPUESTO')}
  if name.startswith('Tesis'):
   assert record['toc_fields']==3
   assert 'SEQ Figura' in fields and 'SEQ Tabla' in fields
   assert 'Two equivalent modules' not in text
   assert 'transmission latency' not in text
   assert 'después del último bloque' in text
   assert 'observacional' in text
   for r in refs.values():assert norm(r.get('intext',r['id'])) in norm(text),(r['id'],'cita ausente')
   # Las secciones publicadas deben corresponder a la última versión de los JSON.
   for chapter in [c1,c2]:
    for section in chapter['sections']:
     assert norm(section['heading']) in norm(text),section['heading']
  pdftext=subprocess.check_output(['pdftotext','-layout',str(OUT/(name+'.pdf')),'-'],text=True)
  pages=[p for p in pdftext.split('\f') if p.strip()]
  record['pdf_pages']=len(pages)
  assert not any(s in pdftext for s in ['No table of contents entries found','No se encontraron entradas','Error!'])
  if name.startswith('Tesis'):
   start=next(i for i,p in enumerate(pages) if re.search(r'^\s*CAPÍTULO I\s*$',p,re.M))
   body=pages[start:]
   numbering=[]
   for p in body:
    m=re.match(r'\s*(\d+)\s*\n',p);assert m,'Sin número de página';numbering.append(int(m.group(1)))
   assert numbering==list(range(1,len(body)+1)),numbering
   entries=[]
   for page in pages[:start]:
    for label,target in re.findall(r'^\s*(.*?)\.{2,}\s*(\d+)\s*$',page,re.M):
     label=label.strip();target=int(target)
     assert 1<=target<=len(body),(label,target)
     assert norm(label) in norm(body[target-1]),('Destino incorrecto',label,target)
     entries.append({'label':label,'page':target})
   assert len(entries)>40,'Índices incompletos'
   record.update({'body_pages':len(body),'body_start_physical':start+1,'toc_entries_checked':len(entries),'toc_mismatches':0,'toc_entries':entries})
  result['documents'][name]=record

old=json.loads((BASE/'auditoria_base.json').read_text())['observations']
new=json.loads((BASE/'auditoria_integral_adicional.json').read_text())['observations']
result['traced_observations']=len(old)+len(new)
result['critical_review_fixes']=len(json.loads((BASE/'revision_critica_integral.json').read_text())['findings'])
with (OUT/'Trazabilidad_revision_integral.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow(['ID','Observación','Evidencia','Acción','Ubicación','Estado'])
 for o in old:writer.writerow([o['id'],o['criterion'],o['evidence'],o['action'],o.get('final_location',o['location']),o['final_status']])
 for o in new:writer.writerow([o['id'],o['issue'],o['evidence'],o['action'],o['location'],o['status']])
(BASE/'qa_revision_integral.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps({**result,'documents':{k:{a:b for a,b in v.items() if a!='toc_entries'} for k,v in result['documents'].items()}},ensure_ascii=False,indent=2))
