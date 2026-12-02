"""Controles estructurales del entregable y de su representación PDF."""
from pathlib import Path
from zipfile import ZipFile
import re,json,subprocess
from lxml import etree
BASE=Path(__file__).resolve().parent;OUT=BASE/'output'
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
results={}
for name in ['Tesis_capitulos_I_II_corregidos','Informe_auditoria_y_fuentes']:
 p=OUT/(name+'.docx');assert p.exists() and p.stat().st_size>10000
 with ZipFile(p) as z:
  root=etree.fromstring(z.read('word/document.xml'));texts=root.xpath('//w:t/text()',namespaces=NS);text='\n'.join(texts)
  instr=' '.join(root.xpath('//w:instrText/text()',namespaces=NS))
  assert not re.search(r'\[\[[A-Z][A-Z0-9_]+\]\]',text),'Token de cita no resuelto'
  for bad in ['Error! Reference source not found','Error: Reference source not found','Error! Bookmark not defined','Error: Bookmark not defined','\\frac','\\begin{','\\int','24/7Nivel','corrigiendo las erratas']:
   if bad in ['24/7Nivel','corrigiendo las erratas'] and name.startswith('Informe'):continue
   assert bad not in text,(name,bad)
  fonts=set(root.xpath('//w:rFonts/@w:ascii',namespaces=NS))
  records={'paragraphs':len(root.xpath('//w:p',namespaces=NS)),'tables':len(root.xpath('//w:tbl',namespaces=NS)),'fields':instr,'fonts':sorted(fonts),'pending_markers':text.count('[DATO FALTANTE'),'supposed_markers':text.count('[SUPUESTO')}
  if name.startswith('Tesis'):
   for key in ['INTRODUCCIÓN','FUNDAMENTACIÓN TEÓRICA Y LEGAL','1.5.3','2.1','2.2','2.3','ABSTRACT','ÍNDICE DE TABLAS','ÍNDICE DE FIGURAS','REFERENCIAS']:
    assert key in text,key
   assert instr.count('TOC')>=3,'Faltan campos de índices automáticos'
   assert 'SEQ Figura' in instr and 'SEQ Tabla' in instr,'Faltan campos de rótulos'
   assert records['tables']>=4
  assert (OUT/(name+'.pdf')).exists()
  txt=subprocess.check_output(['pdftotext','-layout',str(OUT/(name+'.pdf')),'-'],text=True)
  for bad in ['Error!','Error: Reference','No table of contents entries found','No se encontraron entradas']:
   assert bad not in txt,(name,bad)
  records['pdf_pages']=len([t for t in txt.split('\f') if t.strip()])
  if name.startswith('Tesis'):
   pre=txt.split('CAPÍTULO I')[0]
   assert 'Figura' in txt and 'Tabla' in txt
  results[name]=records
( BASE/'qa_estructura.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
print(json.dumps({k:{x:y for x,y in v.items() if x!='fields'} for k,v in results.items()},ensure_ascii=False,indent=2))
