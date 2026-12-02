"""Integra únicamente los capítulos ampliados y sus elementos documentales dependientes."""
from pathlib import Path
import importlib.util,json,re,subprocess,os
from docx import Document
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image
from copy import deepcopy

BASE=Path(__file__).resolve().parent
PARENT=BASE.parent
spec=importlib.util.spec_from_file_location('formato',PARENT/'construir_revision_integral.py')
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
OUT=BASE/'output';OUT.mkdir(exist_ok=True)
TITLE='PROTOTIPO DE SISTEMA INTEGRADO IOT–PID–INTELIGENCIA ARTIFICIAL PARA LA REGULACIÓN MICROCLIMÁTICA Y DETECCIÓN TEMPRANA DE PLAGAS EN EL CULTIVO DE PAPA BAJO INVERNADERO'

def bodypara(d,text):
 p=b.para(d,text)
 tokens=['Tᶦⁿᵈ_k','T_a','C_eq','Q_cal','Q_sol','Q_perd','Q_vent','e_s','e_a','r_k','y_k','y_f,k','e_k','T_s','K_p','K_i','K_d','IAE_b','r_b','Δt_k']
 pattern='('+'|'.join(re.escape(t) for t in sorted(tokens,key=len,reverse=True))+')'
 value=p.text;p.clear()
 for part in re.split(pattern,value):
  if part not in tokens:b.font(p.add_run(part));continue
  left,right=part.split('_',1)
  if left=='Tᶦⁿᵈ':
   b.font(p.add_run('T'));run=b.font(p.add_run('ind'));run.font.superscript=True
  else:b.font(p.add_run(left))
  run=b.font(p.add_run(right));run.font.subscript=True
 return p

def chapter(d,data,kind):
 inserted=False;eq=0
 for sec in data['sections']:
  b.heading(d,sec['heading'],sec.get('level',2))
  for t in sec.get('paragraphs',[]):bodypara(d,t)
  if sec.get('table'):
   t=sec['table'];tb=b.table(d,t['caption'],t['headers'],t['rows'])
   if len(t['headers'])==4:
    section=d.sections[-1];width=(section.page_width-section.left_margin-section.right_margin-section.gutter)//4
    for col in tb.columns:col.width=width
    for row in tb.rows:
     for cell in row.cells:cell.width=width
  for e in sec.get('equations',[]):
   eq+=1;p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Cm(0)
   image=b.mathpng(e['latex'],eq);iw=Image.open(image).width
   p.add_run().add_picture(str(image),width=Cm(e.get('width_cm',min(13,iw/300*2.54))))
   if e.get('description'):bodypara(d,e['description'])
  eligible=sec['heading'].startswith('1.5.2') if kind==1 else ('PID' in sec['heading'] and sec.get('level',2)>2)
  if eligible and not inserted:
   svg=b.research_diagram('arquitectura' if kind==1 else 'control')
   subprocess.run([b.NODE,str(PARENT/'render_math.cjs'),str(svg)],check=True,env={**os.environ,'NODE_PATH':b.PKG+':/tmp/tesis_entrega_20261126/math_runtime/node_modules'})
   if kind==1:
    b.figure(d,svg.with_suffix('.png'),'Arquitectura conceptual del prototipo para el estudio','Diseño previsto. El lazo térmico será local; la rama de IA permanecerá observacional, sin modificar consignas ni orientar al operador durante los bloques comparativos. Las flechas no acreditan montaje ni desempeño.')
   else:
    b.figure(d,svg.with_suffix('.png'),'Realimentación térmica y actuación en rango partido','Esquema conceptual. La referencia será común y fija por bloque; la medición del lazo no sustituye al instrumento independiente de evaluación. La sintonización y la respuesta física permanecen por contrastar.')
   inserted=True

def main():
 c1=json.loads((BASE/'cap1.json').read_text());c2=json.loads((BASE/'cap2.json').read_text())
 if (BASE/'fuentes_nuevas.json').exists():
  added=json.loads((BASE/'fuentes_nuevas.json').read_text())
  added=added.get('references',added.get('fuentes',[])) if isinstance(added,dict) else added
  known={r['id'] for r in c2['references']}
  c2['references'].extend(r for r in added if r['id'] not in known)
 b.REFS={r['id']:r for r in c2['references'] if r['verified']}
 used=set(re.findall(r'\[\[([A-Z][A-Z0-9_]+)\]\]',json.dumps([c1,c2['sections']],ensure_ascii=False)))
 assert not used-set(b.REFS),used-set(b.REFS)
 d=Document(PARENT/'output/Tesis_capitulos_I_II_revision_integral.docx')
 annex_start=next((p._p for p in d.paragraphs if p.text.startswith('ANEXO B')),None)
 annex=[]
 if annex_start is not None:
  all_elements=list(d.element.body);at=all_elements.index(annex_start)
  annex=[deepcopy(el) for el in all_elements[at:] if not el.tag.endswith('}sectPr')]
 # Conservar los pretextuales existentes, con restauración expresa del título.
 for p in d.paragraphs:
  if p.text.startswith('EVALUACIÓN DEL DESEMPEÑO DE UN SISTEMA INTEGRADO'):
   p.clear();b.font(p.add_run(TITLE),14,True)
 start=next(p._p for p in d.paragraphs if p.text.replace('\n',' ').strip()=='CAPÍTULO I INTRODUCCIÓN')
 body=d.element.body;elements=list(body);position=elements.index(start)
 for el in elements[position:]:
  if el.tag.endswith('}sectPr'):continue
  body.remove(el)
 b.COUNTS={'Tabla':0,'Figura':0}
 h=b.heading(d,'CAPÍTULO I\nINTRODUCCIÓN',1);h.paragraph_format.page_break_before=False
 chapter(d,c1,1)
 b.heading(d,'CAPÍTULO II\nFUNDAMENTACIÓN TEÓRICA Y LEGAL',1)
 chapter(d,c2,2)
 b.heading(d,'REFERENCIAS',1)
 refs=sorted([b.REFS[k] for k in used],key=lambda r:r['citation'].casefold())
 for group in ['Publicaciones académicas y libros','Documentación técnica e institucional']:
  entries=[r for r in refs if r.get('group','Publicaciones académicas y libros')==group]
  if not entries:continue
  b.heading(d,group,2)
  for r in entries:
   entry=r['citation'] if re.search('https?://',r['citation']) else r['citation']+' '+r['url']
   italic=r.get('italic_title')
   if italic and italic in entry:
    p=d.add_paragraph();left,right=entry.split(italic,1);b.font(p.add_run(left));b.font(p.add_run(italic)).italic=True;b.font(p.add_run(right))
   else:p=b.reference_paragraph(d,entry,r)
   p.paragraph_format.first_line_indent=Cm(-1.25);p.paragraph_format.left_indent=Cm(1.25);p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.paragraph_format.keep_together=True
 # La matriz forma parte del capítulo I. El plan de seis meses se conserva como anexo.
 for el in annex:d.element.body.insert(len(d.element.body)-1,el)
 d.core_properties.title=TITLE;d.core_properties.subject='Capítulos I y II ampliados; investigación prevista'
 name=OUT/'Tesis_titulo_original_capitulos_I_II.docx';d.save(name)
 (BASE/'referencias_utilizadas.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2))
 print(name);print('Fuentes utilizadas',len(refs))
if __name__=='__main__':main()
