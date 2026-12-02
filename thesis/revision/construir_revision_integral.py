"""Construye entregables académicos desde capítulos y auditoría verificables."""
from pathlib import Path
import json,re,subprocess,os,html,sys
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION_START,WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
BASE=Path(__file__).resolve().parent
OUT=BASE/'output';OUT.mkdir(exist_ok=True)
TMP=Path('/tmp/tesis_entrega_20261126');TMP.mkdir(exist_ok=True)
NODE='/home/rodrigo/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node'
PKG='/home/rodrigo/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
COUNTS={'Tabla':0,'Figura':0}
REFS={}
def font(run,size=None,bold=None):
 run.font.name='Arial';run.font.color.rgb=RGBColor(0,0,0)
 if size:run.font.size=Pt(size)
 if bold is not None:run.bold=bold
 rf=run._element.get_or_add_rPr();f=rf.find(qn('w:rFonts'))
 if f is None:f=OxmlElement('w:rFonts');rf.insert(0,f)
 for n in ['ascii','hAnsi','eastAsia','cs']:f.set(qn('w:'+n),'Arial')
 return run

def field(p,code,cache=''):
 r=OxmlElement('w:r');a=OxmlElement('w:fldChar');a.set(qn('w:fldCharType'),'begin');r.append(a);p._p.append(r)
 r=OxmlElement('w:r');t=OxmlElement('w:instrText');t.set(qn('xml:space'),'preserve');t.text=' '+code+' ';r.append(t);p._p.append(r)
 r=OxmlElement('w:r');a=OxmlElement('w:fldChar');a.set(qn('w:fldCharType'),'separate');r.append(a);p._p.append(r)
 if cache:font(p.add_run(cache))
 r=OxmlElement('w:r');a=OxmlElement('w:fldChar');a.set(qn('w:fldCharType'),'end');r.append(a);p._p.append(r)

def resolve(t):
 def sub(m):
  key=m.group(1)
  if key.startswith('INDICE_'):return m.group(0)
  if key not in REFS:raise ValueError('Cita sin referencia: '+key)
  r=REFS[key];return r.get('intext') or '('+r['citation'].split('. (')[0]+', '+re.search(r'\(([^)]+)\)',r['citation']).group(1)+')'
 value=re.sub(r'\[\[([^\]]+)\]\]',sub,str(t)).replace('**','').replace(' *',' ')
 if '[[' in str(t) and 'INDICE_' not in str(t):
  value=value.replace(') (','; ')
  value=re.sub(r'\.\s+(\([^()]*\))$',r' \1.',value)
 return value

def para(d,text,style=None):
 p=d.add_paragraph(style=style);font(p.add_run(resolve(text)));return p

def heading(d,text,level=2):
 p=d.add_paragraph(text,style='Heading '+str(level));return p

def reference_paragraph(d,entry,r):
 p=d.add_paragraph()
 italic={
 'AHDB2020':'Development and implementation of a new national warning system for potato late blight in Great Britain (Hutton Criteria)',
 'FAO2009':'Año internacional de la papa 2008: Nueva luz sobre un tesoro enterrado',
 'CHANCHI2022':'Revista Científica, 44',
 'WARD2024':'Jurnal Nasional Teknik Elektro dan Teknologi Informasi, 13',
 'HUANG2024':'Electronics, 13',
 'VALLE2025':'Novasinergia, 8',
 'MOHANTY2016':'Frontiers in Plant Science, 7',
 'LI2024':'Scientific Reports, 14',
 'AKYON2022':'2022 IEEE International Conference on Image Processing (ICIP)',
 'ALLEN1998':'Crop evapotranspiration: Guidelines for computing crop water requirements',
 'CIP2011':'Guía de identificación de plagas que afectan a la papa en la zona andina',
 'SKOGESTAD2003':'Journal of Process Control, 13',
 'YOLO2026':'Ultralytics YOLO26',
 'XGBOOST2016':'Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining',
 'SHAP2017':'Advances in Neural Information Processing Systems',
 'ESP32':'ESP32 series datasheet',
 'SHT2022':'Datasheet SHT3x-DIS: Humidity and temperature sensor',
 'ROHM2011':'BH1750FVI: Digital 16bit serial output type ambient light sensor IC',
 'DS2019':'DS18B20: Programmable resolution 1-Wire digital thermometer',
 'MQTT2014':'MQTT version 3.1.1',
 'ISO2024':'Internet of Things (IoT)—Reference architecture'
 }.get(r['id'])
 if italic and italic in entry:
  a,b=entry.split(italic,1);font(p.add_run(a));font(p.add_run(italic)).italic=True;font(p.add_run(b))
 else:font(p.add_run(entry))
 return p

def newdoc():
 d=Document();s=d.sections[0];s.page_width=Cm(21.59);s.page_height=Cm(27.94)
 s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Cm(2.54);s.gutter=Cm(1)
 s.header_distance=Cm(1.2);s.footer_distance=Cm(1.2)
 normal=d.styles['Normal'];normal.font.name='Arial';normal.font.size=Pt(11);normal.font.color.rgb=RGBColor(0,0,0)
 pf=normal.paragraph_format;pf.line_spacing=1.5;pf.first_line_indent=Cm(1.25);pf.space_after=Pt(0);pf.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;pf.widow_control=True
 for i in range(1,5):
  st=d.styles['Heading '+str(i)];st.font.name='Arial';st.font.size=Pt(12 if i==1 else 11);st.font.color.rgb=RGBColor(0,0,0);st.font.bold=i<3;st.font.italic=i==3
  pf=st.paragraph_format;pf.first_line_indent=Cm(0);pf.line_spacing=2;pf.space_before=Pt(0);pf.space_after=Pt(0);pf.keep_with_next=True
  pf.alignment=WD_ALIGN_PARAGRAPH.CENTER if i==1 else WD_ALIGN_PARAGRAPH.LEFT
  if i==1:pf.page_break_before=True
 for name in ['Caption','TOC Heading','TOC 1','TOC 2','TOC 3']:
  try:st=d.styles[name]
  except KeyError:st=d.styles.add_style(name,1)
  st.font.name='Arial';st.font.size=Pt(11);st.font.color.rgb=RGBColor(0,0,0);st.paragraph_format.first_line_indent=Cm(0);st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
 for st in d.styles:
  if st.type==1 and st.font:
   st.font.color.rgb=RGBColor(0,0,0)
   for border in st.element.xpath('.//w:pBdr'):border.getparent().remove(border)
 settings=d.settings.element;u=OxmlElement('w:updateFields');u.set(qn('w:val'),'true');settings.append(u)
 d.core_properties.author='Alvaro Rodrigo De La Barra Velasco';d.core_properties.title='Tesis de investigación IoT PID IA para papa Waycha';d.core_properties.subject='Capítulos I y II corregidos; diseño previsto'
 return d

def titlepage(d,title):
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.RIGHT;p.paragraph_format.first_line_indent=Cm(0)
 f=TMP/'logos/portada-001.png'
 if f.exists():
  im=Image.open(f).convert('RGBA');im.putalpha(Image.open(TMP/'logos/portada-002.png').convert('L'));bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);bg.convert('RGB').save(TMP/'logo_ius.png');p.add_run().add_picture(str(TMP/'logo_ius.png'),width=Cm(2.2))
 def cent(t,size,b=False):
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Cm(0);p.paragraph_format.line_spacing=1;p.paragraph_format.space_after=Pt(9);font(p.add_run(t),size,b);return p
 cent('UNIVERSIDAD SALESIANA DE BOLIVIA',22,True);cent('INGENIERÍA DE SISTEMAS',18,True);cent('TESIS',20,True)
 p=cent('',11)
 p.add_run().add_picture(str(TMP/'logos/portada-000.png'),height=Cm(3))
 cent('TESIS DE GRADO',14,True);cent('Para optar al grado académico de Licenciatura en Ingeniería de Sistemas',14)
 pp=cent(title,14,True);pp.style=d.styles['Title'];pp.paragraph_format.space_after=Pt(9)
 cent('Postulante: Alvaro Rodrigo De La Barra Velasco',12);cent('Docente guía: Freddy Cosme Garnica Carrasco',12)
 cent('LA PAZ – BOLIVIA\n2026',12)

def front(d,title,text):
 d.add_page_break();p=d.add_paragraph(title,style='TOC Heading');p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 for t in text:para(d,t)

def table(d,caption,headers,rows):
 caption=re.sub(r'^Tabla\s+\d+\.?\s*','',caption)
 COUNTS['Tabla']+=1;n=COUNTS['Tabla'];p=d.add_paragraph(style='Caption');p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.paragraph_format.space_after=Pt(5);p.paragraph_format.keep_with_next=True;font(p.add_run('Tabla '),bold=True);field(p,'SEQ Tabla \\* ARABIC',str(n));p.add_run().add_break();font(p.add_run(caption)).italic=True
 tb=d.add_table(rows=1,cols=len(headers));tb.autofit=False
 avail=d.sections[-1].page_width-d.sections[-1].left_margin-d.sections[-1].right_margin-d.sections[-1].gutter
 widths=[avail//len(headers)]*len(headers)
 if len(headers)==2:widths=[int(avail*.28),int(avail*.72)]
 if len(headers)==4:widths=[int(avail*x) for x in [.12,.25,.31,.32]]
 for c,w in zip(tb.columns,widths):c.width=w
 for c,t in zip(tb.rows[0].cells,headers):c.text=str(t)
 rep=OxmlElement('w:tblHeader');rep.set(qn('w:val'),'true');tb.rows[0]._tr.get_or_add_trPr().append(rep)
 for row in rows:
  cells=tb.add_row().cells
  for c,t in zip(cells,row):c.text=resolve(t)
 for ri,row in enumerate(tb.rows):
  ns=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(ns)
  for ci,c in enumerate(row.cells):
   c.width=widths[ci]
   tc=c._tc.get_or_add_tcPr();bd=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right','insideH','insideV']:
    x=OxmlElement('w:'+edge);x.set(qn('w:val'),'single' if (edge=='top' and ri==0) or (edge=='bottom' and (ri==0 or ri==len(tb.rows)-1)) else 'nil');x.set(qn('w:sz'),'6');x.set(qn('w:color'),'000000');bd.append(x)
   tc.append(bd)
   margins=OxmlElement('w:tcMar')
   for k in ['top','bottom','left','right']:
    x=OxmlElement('w:'+k);x.set(qn('w:w'),'75');x.set(qn('w:type'),'dxa');margins.append(x)
   tc.append(margins)
   for p in c.paragraphs:
    pf=p.paragraph_format;pf.first_line_indent=Cm(0);pf.line_spacing=1;pf.space_after=Pt(2);pf.alignment=WD_ALIGN_PARAGRAPH.LEFT;pf.keep_with_next=False
    for r in p.runs:font(r,11,ri==0)
 para(d,'')
 return tb

def make_diagram(name,boxes,links,width=1200,height=520):
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#222"/></marker></defs><rect width="100%%" height="100%%" fill="white"/>'%(width,height,width,height)]
 for a,b in links:
  x,y,w,h,_=boxes[a];xx,yy,ww,hh,_=boxes[b]
  svg.append(f'<path d="M{x+w/2},{y+h} L{xx+ww/2},{yy}" fill="none" stroke="#222" stroke-width="3" marker-end="url(#a)"/>')
 for x,y,w,h,label in boxes:
  svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>')
  lines=label.split('|')
  for k,l in enumerate(lines):svg.append(f'<text x="{x+w/2}" y="{y+h/2+(k-(len(lines)-1)/2)*27+7}" text-anchor="middle" font-family="Arial" font-size="23">{html.escape(l)}</text>')
 svg.append('</svg>');p=TMP/(name+'.svg');p.write_text(''.join(svg));return p

def research_diagram(kind):
 """Esquemas originales de realimentación con IA fuera de la actuación del ensayo."""
 if kind=='arquitectura':
  boxes=[(30,20,460,120,'Referencia térmica|Común y fija por bloque'),(650,20,460,140,'Servidor y cámara|Visión y riesgo observacional|Sin órdenes al control'),(30,250,460,110,'ESP32 y PID térmico|Control local en rango partido'),(650,250,460,110,'Sensores ambientales|Medición y registro'),(30,490,460,110,'Actuadores|Calefacción y extracción'),(650,490,460,110,'Módulo de cultivo|Entorno térmico')]
  paths=['M260,140 V250','M260,360 V490','M490,545 H650','M880,490 V360','M650,305 H490','M880,250 V160','M1110,545 H1160 V90 H1110']
  width,height=1200,650
 else:
  boxes=[(25,20,300,110,'Referencia r(t)|Fija por bloque'),(420,20,300,110,'Error térmico|e(t) = r(t) − T(t)'),(820,20,340,110,'PID discreto|Límites y anti-windup'),(820,250,340,130,'Rango partido|Calefacción / extracción|Según el signo de salida'),(420,480,300,110,'Entorno térmico|Módulo de cultivo'),(25,480,300,110,'Sensor|Temperatura T(t)')]
  paths=['M325,75 H420','M720,75 H820','M990,130 V250','M990,380 V535 H720','M420,535 H325','M175,480 V270 H570 V130']
  width,height=1200,650
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><defs><marker id="a" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 Z" fill="#222"/></marker></defs><rect width="100%" height="100%" fill="white"/>']
 for path in paths:svg.append(f'<path d="{path}" fill="none" stroke="#222" stroke-width="3" marker-end="url(#a)"/>')
 for x,y,w,h,label in boxes:
  svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>')
  lines=label.split('|')
  for i,line in enumerate(lines):svg.append(f'<text x="{x+w/2}" y="{y+h/2+(i-(len(lines)-1)/2)*34+10}" text-anchor="middle" font-family="Arial" font-size="29">{html.escape(line)}</text>')
 svg.append('</svg>');out=TMP/(kind+'.svg');out.write_text(''.join(svg));return out

def figure(d,path,title,note):
 COUNTS['Figura']+=1;n=COUNTS['Figura'];p=d.add_paragraph(style='Caption');p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.paragraph_format.space_after=Pt(5);p.paragraph_format.keep_with_next=True;font(p.add_run('Figura '),bold=True);field(p,'SEQ Figura \\* ARABIC',str(n));p.add_run().add_break();font(p.add_run(title)).italic=True
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Cm(0);p.paragraph_format.keep_with_next=True;p.add_run().add_picture(str(path),width=Cm(14.8))
 if note:para(d,'Nota. '+note)

def mathpng(latex,i):
 p=TMP/f'equation_{i}.png';req=TMP/f'equation_{i}.json';req.write_text(json.dumps({'latex':latex,'out':str(p)}));subprocess.run([NODE,str(BASE/'render_math.cjs'),str(req)],check=True,env={**os.environ,'NODE_PATH':PKG+':/tmp/tesis_entrega_20261126/math_runtime/node_modules'});return p

def sections(d,data,extra_figure=None):
 eq=0
 for sec in data['sections']:
  heading(d,sec['heading'],sec.get('level',2))
  for t in sec.get('paragraphs',[]):para(d,t)
  if sec.get('table'):
   t=sec['table'];table(d,t['caption'],t['headers'],t['rows'])
  for e in sec.get('equations',[]):
   eq+=1;p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Cm(0);ep=mathpng(e['latex'],eq);iw=Image.open(ep).width; p.add_run().add_picture(str(ep),width=Cm(e.get('width_cm',min(13,iw/300*2.54))))
   if e.get('description'):para(d,e['description'])
  if extra_figure and sec['heading'].startswith(extra_figure['prefix']):figure(d,extra_figure['path'],extra_figure['title'],extra_figure['note'])

def main():
 global REFS
 c1=json.loads((BASE/'cap1.json').read_text());c2=json.loads((BASE/'cap2.json').read_text());audit=json.loads((BASE/'auditoria_base.json').read_text());REFS={r['id']:r for r in c2['references'] if r['verified']}
 used=set(re.findall(r'\[\[([A-Z][A-Z0-9_]+)\]\]',json.dumps([c1,c2['sections']],ensure_ascii=False)))
 assert not used-set(REFS),used-set(REFS)
 d=newdoc();title='EVALUACIÓN DEL DESEMPEÑO DE UN SISTEMA INTEGRADO IOT–PID–IA PARA LA REGULACIÓN TÉRMICA Y VIGILANCIA VISUAL FITOSANITARIA DE PAPA WAYCHA BAJO INVERNADERO'
 titlepage(d,title)
 front(d,'DEDICATORIA',['Borrador para personalización: A mi familia, por el acompañamiento durante mi formación universitaria.'])
 front(d,'AGRADECIMIENTOS',['Borrador para personalización: A la Universidad Salesiana de Bolivia y a mi docente guía por el espacio de formación y orientación académica. [DATO FALTANTE: confirmar las personas e instituciones que efectivamente colaboraron].'])
 abstract='La investigación tendrá como propósito evaluar el desempeño de un sistema integrado de Internet de las Cosas, control automático y visión artificial para la regulación térmica y vigilancia fitosanitaria de papa de variedad Waycha. El estudio se situará en el campus de la Universidad Salesiana de Bolivia en Achachicala, La Paz, y abarcará seis meses de preparación, desarrollo, adquisición y análisis. El diseño previsto utilizará dos módulos con seis plantas cada uno, cuya comparabilidad deberá documentarse y una comparación exploratoria entre manejo manual y operación automatizada, con condiciones contrabalanceadas durante seis bloques de 24 horas. Las unidades de tratamiento ambiental se distinguirán de las plantas, imágenes y lecturas observadas. Se caracterizará la calidad de los registros, se compararán el error térmico acumulado y el tiempo fuera de una banda de referencia y se evaluará la detección visual mediante etiquetas independientes. La referencia térmica será común y fija por bloque; la IA observará sin modificar consignas ni actuación. La latencia técnica se distinguirá del adelanto respecto de inspecciones expertas independientes. Si faltan casos positivos, los indicadores correspondientes se declararán no estimables. El prototipo incorporará un nodo ESP32, control PID en rango partido, inferencia YOLO26n con SAHI y un componente exploratorio de riesgo XGBoost con atribuciones SHAP. No se presentan resultados experimentales, efectos agronómicos ni ahorros comprobados. Los datos de demostración y simulación permanecerán separados de la evidencia empírica. El producto esperado será una evaluación reproducible del prototipo y de sus límites bajo las condiciones ensayadas.'
 front(d,'RESUMEN',[abstract,'Palabras clave: papa Waycha; IoT; control PID; vigilancia fitosanitaria; evaluación de prototipos.'])
 eng='This research will evaluate an integrated Internet of Things, automatic control and computer vision system for temperature regulation and visual crop-health monitoring of Waycha potatoes. The planned study will take place at the Universidad Salesiana de Bolivia campus in Achachicala, La Paz. A six-month work period will cover preparation, development, data collection and analysis. Two modules with six plants each, whose comparability will be documented, will support an exploratory comparison between manual management and automated operation across six counterbalanced 24-hour blocks. Environmental treatment units will be distinguished from observed plants, images and sensor readings. Evaluation will address data completeness, sampling-to-storage latency, measurement agreement, accumulated temperature error, time outside a reference band and visual detection performance against independent labels. Technical alert latency will be separated from lead time relative to independent expert inspections. The temperature reference will be common and fixed within each block, while AI will operate in observation mode without changing setpoints or actuation. Metrics requiring positive cases will be reported as not estimable when such cases are unavailable. The planned prototype will combine an ESP32 node, split-range PID control, YOLO26n with SAHI and an exploratory XGBoost risk component with SHAP explanations. No experimental results, agronomic effects or resource savings are claimed. Demonstration and synthetic data will remain separate from empirical evidence. The expected contribution is a reproducible assessment of prototype performance and limitations under the tested conditions.'
 front(d,'ABSTRACT',[eng,'Keywords: Waycha potato; IoT; PID control; crop-health monitoring; prototype evaluation.'])
 for name,code in [('ÍNDICE GENERAL','TOC \\o "1-3" \\h \\z \\u'),('ÍNDICE DE TABLAS','TOC \\h \\z \\c "Tabla"'),('ÍNDICE DE FIGURAS','TOC \\h \\z \\c "Figura"')]:
  front(d,name,[]);para(d,{'ÍNDICE GENERAL':'[[INDICE_GENERAL_CAMPO]]','ÍNDICE DE TABLAS':'[[INDICE_TABLAS_CAMPO]]','ÍNDICE DE FIGURAS':'[[INDICE_FIGURAS_CAMPO]]'}[name])
 s=d.add_section(WD_SECTION_START.NEW_PAGE);s.header.is_linked_to_previous=False
 p=s.header.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.RIGHT;p.paragraph_format.first_line_indent=Cm(0);field(p,'PAGE')
 pg=OxmlElement('w:pgNumType');pg.set(qn('w:start'),'1');s._sectPr.append(pg)
 h=heading(d,'CAPÍTULO I\nINTRODUCCIÓN',1);h.paragraph_format.page_break_before=False
 svg=research_diagram('arquitectura')
 subprocess.run([NODE,str(BASE/'render_math.cjs'),str(svg)],check=True,env={**os.environ,'NODE_PATH':PKG+':/tmp/tesis_entrega_20261126/math_runtime/node_modules'})
 sections(d,c1,{'prefix':'1.5.2','path':svg.with_suffix('.png'),'title':'Arquitectura funcional prevista del prototipo','note':'Arquitectura prevista para el ensayo: los sensores cierran el lazo térmico local. La visión y el riesgo se registrarán en modo observacional, sin modificar consignas ni actuación. Las flechas representan flujos funcionales, no desempeño acreditado.'})
 heading(d,'CAPÍTULO II\nFUNDAMENTACIÓN TEÓRICA Y LEGAL',1)
 svg=research_diagram('control');subprocess.run([NODE,str(BASE/'render_math.cjs'),str(svg)],check=True,env={**os.environ,'NODE_PATH':PKG+':/tmp/tesis_entrega_20261126/math_runtime/node_modules'})
 sections(d,c2,{'prefix':'2.2.1.2','path':svg.with_suffix('.png'),'title':'Lazo térmico previsto con actuación en rango partido','note':'La temperatura medida realimenta el cálculo del error. La referencia será común y fija por bloque durante la comparación. La representación es conceptual; no acredita sintonización ni desempeño del montaje.'})
 heading(d,'REFERENCIAS',1)
 refs=sorted([REFS[k] for k in used],key=lambda r:r['citation'].casefold())
 # La guía institucional agrupa por tipo; las entradas conservan orden alfabético dentro del grupo.
 for group in ['Publicaciones académicas y libros','Documentación técnica e institucional']:
  matching=[r for r in refs if r.get('group','Publicaciones académicas y libros')==group]
  if not matching:continue
  heading(d,group,2)
  for r in matching:
   entry=r['citation'] if ('http://' in r['citation'] or 'https://' in r['citation']) else r['citation']+' '+r['url'];p=reference_paragraph(d,entry,r);p.paragraph_format.first_line_indent=Cm(-1.25);p.paragraph_format.left_indent=Cm(1.25);p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.paragraph_format.space_after=Pt(5)
 heading(d,'ANEXO A\nMATRIZ DE CONSISTENCIA',1)
 para(d,'La matriz desarrolla el diseño previsto y no presenta resultados. Los identificadores permiten comprobar la relación entre preguntas, objetivos e indicadores.')
 for i,row in enumerate(c1['matrix']):
  ph=heading(d,'A.'+str(i+1)+' '+row.get('eje',row.get('objetivo','Relación de consistencia'))[:100],2)
  if i>0:ph.paragraph_format.page_break_before=True
  table(d,'Relación de consistencia '+str(i+1),['Elemento','Definición'],[[k.capitalize(),v] for k,v in row.items() if k!='eje'])
 heading(d,'ANEXO B\nPLAN DE TRABAJO DE SEIS MESES',1)
 table(d,'Secuencia prevista sin fechas calendario confirmadas',['Mes','Actividad','Evidencia prevista'],[['1','Recinto, diagnóstico y diseño','Disponibilidad, permisos y criterios registrados'],['2','Montaje y calibración','Bitácora, calibraciones y pruebas de adquisición'],['3','Puesta a punto y datos visuales','Configuración, etiquetas y particiones documentadas'],['4','Ensayos comparativos','Seis bloques previstos y registro equivalente'],['5','Evaluación y revisión','Diferencias, errores, incertidumbre y límites'],['6','Redacción y cierre','Documentación reproducible y revisión académica']])
 para(d,'Las fechas de inicio y cierre permanecen [DATO FALTANTE]. La secuencia es un plan de trabajo y no demuestra actividades ejecutadas. Los seis bloques de 24 horas constituyen la comparación térmica exploratoria, no seis meses continuos de experimento.')
 thesis=OUT/'Tesis_capitulos_I_II_revision_integral.docx'
 if '--report-only' not in sys.argv:d.save(thesis)
 # Informe separado: no introducir instrucciones editoriales en el cuerpo académico.
 COUNTS['Tabla']=0;COUNTS['Figura']=0
 report=newdoc();report.core_properties.title='Informe de revisión integral de la tesis';report.core_properties.subject='Trazabilidad de observaciones, fuentes, evidencia y datos pendientes';h=heading(report,'INFORME DE AUDITORÍA Y CONTROL',1);h.paragraph_format.page_break_before=False
 rp=report.sections[0].header.paragraphs[0];rp.alignment=WD_ALIGN_PARAGRAPH.RIGHT;rp.paragraph_format.first_line_indent=Cm(0);field(rp,'PAGE')
 para(report,'Revisión del documento original de 64 páginas, la relatoría de 5 páginas, la copia previa de 44 páginas y la documentación e imágenes del repositorio. El entregable reestructura los capítulos como diseño de investigación. Los marcadores señalan datos aún no acreditados; no se deben retirar sin comprobarlos.')
 table(report,'Tablero T0–T8',['Tarea','Estado','Resultado'],[['T0','Hecho','Fuentes, guía y herramientas revisadas'],['T1','Hecho','Observaciones agrupadas y contrastadas'],['T2','Hecho','Matriz incorporada'],['T3','Hecho','Capítulo I reescrito'],['T4','Hecho','Capítulo II reescrito'],['T5','Hecho','Fuentes admitidas y excluidas registradas'],['T6','Hecho','Estilos, campos, índices y maquetación'],['T7','Hecho','Revisión y correcciones documentadas'],['T8','Hecho','Entregables consolidados']])
 heading(report,'1. Trazabilidad de las observaciones',2)
 table(report,'Observaciones del relator y cierre documental',['ID','Observación y ubicación original','Acción y ubicación corregida','Estado'],[[o['id'],o['criterion']+'\n'+o['evidence']+'\n'+o['location'],o['action']+'\n'+o.get('final_location',''),o['final_status']] for o in audit['observations']])
 para(report,'El documento principal conserva tres índices automáticos. La comprobación estructural y visual se registra en el archivo de validación de esta entrega. Los datos empíricos pendientes y las decisiones de formato no confirmadas mantienen sus marcadores.')
 heading(report,'2. Revisión integral de consistencia y evidencia',2)
 para(report,'La revisión adicional contrastó la copia de 44 páginas, los documentos técnicos, el software y las catorce imágenes PNG. La comparación térmica se delimita a PID con referencia común e IA observacional. Los estados siguientes distinguen una corrección documental de la acreditación física y de los defectos de software que siguen fuera del alcance de edición.')
 additional=json.loads((BASE/'auditoria_integral_adicional.json').read_text())['observations']
 for o in additional:
  heading(report,o['id']+' '+o['issue'],3)
  para(report,'Evidencia: '+o['evidence']+'.')
  para(report,'Acción y ubicación: '+o['action']+' '+o['location']+'.')
  para(report,'Estado: '+o['status']+'.')
 para(report,'Los gráficos antiguos no se incorporan como resultados de los capítulos I y II. Su rotulación permite conservar ejemplos técnicos sin acreditarlos como ensayos. La interfaz y las exportaciones que aún mezclan demostración y evidencia requieren cambios de software antes de utilizarse como registro científico.')
 heading(report,'3. Verificación de fuentes',2)
 para(report,'La verificación acredita identidad y afirmaciones al nivel de acceso indicado: texto completo, secciones, ficha o resumen. No significa acceso integral cuando se declara una limitación.')
 table(report,'Control de referencias admitidas',['Referencia','Verificada','Enlace y observación'],[[r.get('intext',r['id']),'Sí',r['url']+'\n'+r.get('claims','')] for r in refs])
 for r in refs:
  heading(report,r['id'],3);para(report,r['citation']);para(report,'Verificación: sí. '+r.get('claims',''));para(report,'Límite: '+r.get('limitations',''));para(report,'Enlace de '+r['id']+': '+r['url'])
 table(report,'Fuentes no admitidas en la versión corregida',['Referencia','Verificada','Enlace y motivo'],[[r.get('citation',''),'No / no admitida',r.get('url','')+'\n'+r.get('reason','')] for r in c2.get('excluded',[])])
 for r in []:
  heading(report,'Fuente excluida o no verificada',3);para(report,str(r.get('citation','')));para(report,'Estado: [NO VERIFICADA] o no admitida en el texto. '+str(r.get('reason','')));para(report,str(r.get('url','')))
 pending=list(c1.get('pending',[]))+['Confirmar permisos y disposiciones técnicas o sanitarias aplicables al montaje; no declarar cumplimiento no acreditado.','Personalizar dedicatoria y agradecimientos y confirmar personas e instituciones que colaboraron.','Registrar versiones de software, pesos, datos y configuración del ensayo; confirmar las decisiones de formato señaladas.']
 assumptions=[t for t in c1.get('assumptions',[]) if not t.startswith('Los dos módulos')]
 heading(report,'4. Datos pendientes y supuestos',2)
 for t in pending:para(report,'[DATO FALTANTE] '+t)
 for t in assumptions:para(report,'[SUPUESTO] '+t)
 heading(report,'5. Decisiones de formato',2)
 for t in ['Guía USB: márgenes 2,54 cm y encuadernación adicional 1 cm; Arial 11 en cuerpo, Arial 12 en capítulos; interlineado 1,5, doble en encabezados y sencillo en tablas. Tablas sobrias, sin líneas verticales ni fondos de color.','Numeración decimal conservada por la planilla del relator; la guía contradice sus propios ejemplos sobre numerar encabezados.','[FORMATO NO CONFIRMADO] Papel Carta adoptado como valor de respaldo. El PDF original es A4, pero la guía leída no fija inequívocamente tamaño de papel.','[FORMATO NO CONFIRMADO] Título de investigación en portada Arial 14; la guía no expresa su tamaño de manera inequívoca.','[FORMATO NO CONFIRMADO] Numeración reiniciada en 1 en capítulo I y no visible en pretextuales. La guía establece visibilidad desde capítulo I, pero no aclara el reinicio.','No se atribuyen a la guía límites de extensión ni estructura específica de los capítulos de Ingeniería de Sistemas. Se usa la planilla del relator para esa estructura.','Ecuaciones renderizadas con MathJax para preservar notación entre procesadores; son imágenes, no ecuaciones nativas editables.','Las figuras son esquemas conceptuales de funciones previstas. La portada conserva los logos extraídos del documento suministrado.']:
  para(report,t)
 heading(report,'6. Revisión crítica y límites',2)
 for item in json.loads((BASE/'revision_critica_integral.json').read_text())['findings']:
  para(report,item['id']+' '+item['finding']+'. Corrección: '+item['fix']+'. Estado: '+item['status']+'.')
 for r in audit.get('risks',[]):para(report,str(r.get('priority',''))+' '+r.get('title','')+': '+r.get('detail',''))
 for t in ['La replicación del montaje es limitada: dos módulos y mediciones repetidas. No se declara tamaño muestral suficiente ni efecto preventivo sobre enfermedades.','Las clases visuales, el experto, el instrumento patrón y las reglas del manejo manual requieren confirmación material. El protocolo no debe presentarse como ejecutado.','El título se reformula hacia evaluación del desempeño y vigilancia fitosanitaria para no prometer precocidad o diagnóstico etiológico no demostrados.','Un cierre documental resuelto no confirma los datos empíricos pendientes ni equivale a aprobación del docente guía.']:
  para(report,t)
 heading(report,'7. Skills y continuidad',2)
 para(report,'Se crearon auditar-coherencia-investigativa y auditar-evidencia-visual en el directorio personal de skills. La primera conserva la modalidad de investigación cuando faltan mediciones; la segunda vincula una figura con sus datos, generador y límites de interpretación. La evaluación distingue controles que ya respondían correctamente de mejoras observadas; su registro se conserva junto al proyecto.')
 para(report,'Decisiones de ejecución: conservar la entrega anterior y emitir archivos con nombre revisión integral evita confundir versiones, a costa de mantener ambas copias. Los criterios no acreditados conservan marcadores; el documento requiere completarlos antes de ejecutar el ensayo. La edición de software permanece fuera del alcance autorizado; sus discrepancias se registran para evitar usar la interfaz como evidencia.')
 report.save(OUT/'Informe_revision_integral.docx')
 handoff='''TRASPASO — TESIS USB IOT PID IA\nContexto: tesis de Ingeniería de Sistemas, USB La Paz; prototipo en desarrollo sin resultados acreditados.\nSitio indicado: campus Achachicala, Av.Chacaltaya1258; recinto concreto pendiente.\nDiseño acordado: seis meses de trabajo completo, Waycha, dos módulos con seis plantas cada uno, cuya comparabilidad deberá documentarse.\nDiseño propuesto: manejo manual frente a PID con referencia común fija por bloque e IA observacional; seis bloques simultáneos de 24 h contrabalanceados; exploratorio, sin n=12 réplicas.\nTecnologías previstas: ESP32/SHT31/BH1750/DS18B20/capacitivo, PID split-range, YOLO26n+SAHI, XGBoost+SHAP.\n\nAGENTES: coordinador, auditor, arquitecto de consistencia, redactor, verificador de fuentes, especialista en formato y revisor crítico.\nENTREGABLES: Tesis_capitulos_I_II_revision_integral.docx y PDF correspondiente; Informe_revision_integral.docx; este traspaso.\n\nDECISIONES: mantener naturaleza prospectiva; separar datos reales, demostrativos y sintéticos; no afirmar ahorro, rendimiento ni prevención. PID con referencia común fija por bloque; IA observacional sin órdenes durante la comparación. El supervisor adaptativo queda fuera de ese ensayo. Cobertura de cajas distinta de severidad; adelanto frente a inspección experta distinto de latencia.\nPENDIENTES: completar la lista del informe sin inventar datos; confirmar lugar preciso, fechas, dispositivos disponibles, experto, clases y protocolo manual.\nAL RECIBIR: leer entregables y marcadores. No repetir auditoría desde cero. Aplicar nuevos datos confirmados, actualizar campos y referencias, renderizar y comprobar páginas antes de entregar una revisión.\n'''
 (OUT/'Traspaso_revision_integral.txt').write_text(handoff+'\nDATOS PENDIENTES\n'+'\n'.join(pending)+'\nSUPUESTOS\n'+'\n'.join(assumptions))
 manifest={'additional_observations':len(additional),'critical_review_fixes':6,'citations_used':sorted(used),'reference_count':len(refs),'pending':pending,'assumptions':assumptions,'main_tables':None,'state':'built_pending_render'}
 (BASE/'validacion_integral.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 print('Entregables construidos; referencias usadas:',len(refs),'pendientes:',len(pending))
if __name__=='__main__':main()
