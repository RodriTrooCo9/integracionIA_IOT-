"""Comprobación de extensión real, referencias, título y destinos de los índices."""
from pathlib import Path
from zipfile import ZipFile
import json,re,subprocess,unicodedata,hashlib
from lxml import etree
BASE=Path(__file__).resolve().parent
OUT=BASE/'output'
NAME='Tesis_titulo_original_capitulos_I_II'
TITLE='PROTOTIPO DE SISTEMA INTEGRADO IOT–PID–INTELIGENCIA ARTIFICIAL PARA LA REGULACIÓN MICROCLIMÁTICA Y DETECCIÓN TEMPRANA DE PLAGAS EN EL CULTIVO DE PAPA BAJO INVERNADERO'
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def norm(t):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower())
text=subprocess.check_output(['pdftotext','-layout',str(OUT/(NAME+'.pdf')),'-'],text=True)
pages=[p for p in text.split('\f') if p.strip()]
starts=[]
for label in ['CAPÍTULO I','CAPÍTULO II','REFERENCIAS']:
 starts.append(next(i for i,p in enumerate(pages) if re.search(r'^\s*'+label+r'\s*$',p,re.M)))
counts=[starts[1]-starts[0],starts[2]-starts[1]]
result={'chapter_pages':counts,'physical_starts':[i+1 for i in starts],'total_pages':len(pages)}
print(json.dumps(result))
assert counts==[25,32],('Extensión por ajustar',counts)
assert norm(TITLE) in norm(pages[0]),'Título original no coincide'
with ZipFile(OUT/(NAME+'.docx')) as z:
 root=etree.fromstring(z.read('word/document.xml'));words='\n'.join(root.xpath('//w:t/text()',namespaces=NS))
 fields=' '.join(root.xpath('//w:instrText/text()',namespaces=NS))
 assert fields.count('TOC')==3,'Índices no automáticos'
 assert 'SEQ Figura' in fields and 'SEQ Tabla' in fields
 assert not re.search(r'\[\[[A-Z][A-Z0-9_]+\]\]',words)
 assert 'EVALUACIÓN DEL DESEMPEÑO DE UN SISTEMA INTEGRADO' not in words
 for bad in ['Error!','No table of contents entries found','\\frac','\\begin{']:
  assert bad not in words and bad not in text,bad
result['toc_entries']=[]
for page in pages[:starts[0]]:
 for label,target in re.findall(r'^\s*(.*?)\.{2,}\s*(\d+)\s*$',page,re.M):
  target=int(target);assert norm(label) in norm(pages[starts[0]+target-1]),(label,target)
  result['toc_entries'].append({'label':label.strip(),'page':target})
refs=json.loads((BASE/'referencias_utilizadas.json').read_text());result['reference_count']=len(refs)
for r in refs:assert norm(r['intext']) in norm(words),r['id']
source=json.loads((BASE/'estado_inicial_repositorio.json').read_text())
changes=[p for p,h in source.items() if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h]
assert not changes,('Cambios fuera de alcance',changes)
result['repository_inputs_unchanged']=True
result['sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [OUT/(NAME+'.docx'),OUT/(NAME+'.pdf')]}
(BASE/'validacion.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('Verificados 25/32, título original, índices, fuentes y conservación del repositorio.')
