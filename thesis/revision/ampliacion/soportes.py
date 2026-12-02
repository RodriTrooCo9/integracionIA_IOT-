"""Genera trazabilidad y traspaso de la ampliación sin modificar los insumos."""
import csv,json
from pathlib import Path
BASE=Path(__file__).resolve().parent
OUT=BASE/'output';OUT.mkdir(exist_ok=True)
c1=json.loads((BASE/'cap1.json').read_text())
audit=json.loads((BASE.parent/'auditoria_base.json').read_text())
with (OUT/'Trazabilidad_observaciones_relator.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['ID','Observación','Evidencia en documento anterior','Corrección y control en esta ampliación','Ubicación','Estado y límite'])
 for r in audit['observations']:
  criterion=r['criterion'];action=r['action'];location=r.get('final_location','Capítulos I y II')
  if r['id']=='I-07':
   action='Conservar literalmente el título original; alinear problema, objetivos e hipótesis de dos proposiciones sin cambiarlo. Delimitar componente térmico del microclima y síntomas compatibles con dos tizones.'
   location='Portada; 1.2; 1.3; 1.4.4; 1.4.8; 2.2 y 2.3'
  if r['id'] in ['I-07','I-09']:
   action+=' La hipótesis ampliada diferencia regulación térmica y adelanto frente a inspección experta; los casos no estimables, sin alerta y censurados se informarán.'
   location+='; 1.4.4–1.4.8 y 2.3.1'
  overrides={
   'PRE-04':('Actualizar el índice general con campos automáticos y comprobar cada destino en el PDF ampliado.','Índice general'),
   'PRE-05':('Actualizar los índices automáticos de las tres tablas y dos figuras del documento ampliado.','Índices de tablas y figuras'),
   'PRE-06':('Mantener formato y desarrollar 25 páginas de capítulo I y 32 de capítulo II, verificadas en PDF.','Capítulos I y II completos'),
   'TR-03':('Parear las citas con las 30 referencias utilizadas y sus fuentes de comprobación.','Citas de I y II; Referencias'),
   'TR-05':('Incorporar la matriz de consistencia en el capítulo I y conservar el plan de seis meses como anexo B.','1.4.8 y anexo B'),
   'I-14':('Desarrollar concepto, beneficiarios e interacciones; incorporar arquitectura conceptual sin afirmar implementación física.','1.5 y Figura 1'),
   'I-09':('Explicitar hipótesis de regulación y adelanto, variables, denominadores, unidades y límites del contraste descriptivo.','1.4.4–1.4.8'),
   'TR-01':('Conservar el nombre INTRODUCCIÓN en el capítulo I, corregir redacción y conservar literalmente el título original de la tesis.','Capítulo I; portada'),
  }
  if r['id'] in overrides:action,location=overrides[r['id']]
  action=action.replace('anexo A','matriz de 1.4.8').replace('Anexo A','Matriz de 1.4.8')
  location=location.replace('anexo A','matriz de 1.4.8').replace('Anexo A','Matriz de 1.4.8')
  status='Atendido documentalmente; no acredita resultados experimentales.'
  if r['id'] in ['PRE-02','I-02','TR-06','MET-05','MET-07','MET-11']:status='Criterio y límite explicitados; datos, ratificación o acreditación pendientes según la lista consolidada.'
  w.writerow([r['id'],criterion,r['evidence'],action,location,status])

pending=list(c1['pending'])
pending+=['Confirmar las decisiones de formato ya identificadas como no inequívocas en la guía: tamaño Carta de respaldo, reinicio de numeración y tamaño de título en portada. No se modificaron para conseguir la extensión.', 'Personalizar dedicatoria y agradecimientos y confirmar apoyos recibidos antes de la entrega institucional.']
lines=['DATOS FALTANTES Y SUPUESTOS DE LA AMPLIACIÓN','El cierre editorial no acredita instalación, resultados ni autorización para ejecutar el ensayo.','']
for i,t in enumerate(pending,1):lines.append(f'{i}. [DATO FALTANTE] {t}')
lines+=['','SUPUESTOS PROPUESTOS']+['[SUPUESTO] '+t for t in c1.get('assumptions',[])]
(OUT/'Datos_faltantes_y_supuestos.txt').write_text('\n'.join(lines),encoding='utf-8')
handoff='''CONTEXTO DEL PROYECTO
Tesis de investigación de Ingeniería de Sistemas de la Universidad Salesiana de Bolivia, La Paz; prototipo en desarrollo y sin resultados experimentales acreditados.
Título original inmutable: PROTOTIPO DE SISTEMA INTEGRADO IOT–PID–INTELIGENCIA ARTIFICIAL PARA LA REGULACIÓN MICROCLIMÁTICA Y DETECCIÓN TEMPRANA DE PLAGAS EN EL CULTIVO DE PAPA BAJO INVERNADERO.
Población prevista: doce plantas Waycha en dos módulos del campus Achachicala; seis meses de trabajo, con comparabilidad e instalación pendientes de acreditación.
Comparación propuesta: seis bloques sucesivos de 24 h, manual y PID simultáneos dentro de cada bloque, referencia común fija e IA observacional.
Vigilancia: hojas con síntomas compatibles con tizón temprano y tardío, negativos revisados y seguimiento por planta–clase; diagnóstico etiológico fuera de la capacidad de la imagen.

DECISIONES TOMADAS
Capítulo I de 25 páginas y capítulo II de 32 páginas, contados sin pretextuales, referencias ni anexos. Formato institucional conservado.
Hipótesis: medianas negativas de diferencias PID menos manual para IAE y tiempo fuera de banda; mediana positiva de adelanto experto menos alerta correcta en casos incidentes con marcas pareadas. Concordancia descriptiva, sin inferencia que suponga independencia de bloques o fotografías.
Mantener ocultas las salidas de IA hasta finalizar tanto los bloques térmicos como el seguimiento visual evaluable. Mantener la captura tras inspección positiva para admitir alertas tardías y registrar censuras.
El supervisor adaptativo queda fuera de la comparación. No se prometen ahorro hídrico, prevención, rendimiento ni detección anterior a síntomas.
Repositorio consultado sin modificar software, documentos técnicos o PNG originales durante esta ampliación. Las gráficas de constantes y simulaciones no son resultados de campo.

AGENTES Y ROLES
Coordinador integra; auditor verifica relatoría; arquitecto alinea matriz e hipótesis; redactores desarrollan I y II; verificador contrasta fuentes; especialista maqueta; revisores independientes examinan coherencia y páginas.

PASOS PENDIENTES
Completar los datos y ratificaciones del archivo Datos_faltantes_y_supuestos.txt. No tratar el documento como protocolo ya ejecutado.
Solicitar revisión del docente sobre hipótesis, delimitación y viabilidad antes del ensayo. Conservar registros originales y versiones cuando se obtengan datos.

QUÉ HACER AL RECIBIR ESTE TRASPASO
Leer los capítulos y los JSON de thesis/revision/ampliacion, la validación y la trazabilidad. No cambiar el título ni volver a modificar el repositorio operativo.
Incorporar únicamente datos confirmados o correcciones nuevas; reconstruir Word, actualizar campos, renderizar y comprobar 25/32 páginas e índices. No reutilizar una validación anterior si cambian los archivos.
'''
(OUT/'Traspaso_ampliacion.txt').write_text(handoff,encoding='utf-8')
print('Trazabilidad',len(audit['observations']),'observaciones; pendientes',len(pending))
