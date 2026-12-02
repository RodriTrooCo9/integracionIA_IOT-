"""Actualiza índices y exporta sin sustituirlos por texto estático."""
import sys,time,subprocess,os,tempfile
from pathlib import Path
sys.path.append('/usr/lib/python3/dist-packages')
import uno
from com.sun.star.beans import PropertyValue
ROOT=Path(__file__).resolve().parent
TMP=Path('/tmp/tesis_entrega_20261126');TMP.mkdir(exist_ok=True)
def prop(k,v):
 p=PropertyValue();p.Name=k;p.Value=v;return p
log=open(TMP/'soffice_socket.log','w')
lo='/home/rodrigo/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/soffice'
env={**os.environ,'FONTCONFIG_FILE':str(TMP/'fonts.conf')}
proc=subprocess.Popen([lo,'-env:UserInstallation=file://'+tempfile.mkdtemp(prefix='lo_tesis_',dir=TMP),'--headless','--accept=socket,host=localhost,port=2017;urp;StarOffice.ComponentContext','--norestore','--nodefault','--nofirststartwizard'],stdout=log,stderr=log,env=env)
try:
 local=uno.getComponentContext();resolver=local.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver',local)
 ctx=None
 for i in range(100):
  try:ctx=resolver.resolve('uno:socket,host=localhost,port=2017;urp;StarOffice.ComponentContext');break
  except Exception:time.sleep(.2)
 if ctx is None:raise RuntimeError('No se inició LibreOffice UNO')
 desktop=ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop',ctx)
 for file in sys.argv[1:]:
  p=Path(file).resolve();doc=desktop.loadComponentFromURL(p.as_uri(),'_blank',0,(prop('Hidden',True),prop('UpdateDocMode',3)))
  if doc is None:raise RuntimeError('No se abrió '+str(p))
  print('Abierto:',p.name,flush=True)
  doc.lockControllers()
  for token,category in [('[[INDICE_GENERAL_CAMPO]]',None),('[[INDICE_TABLAS_CAMPO]]','Tabla'),('[[INDICE_FIGURAS_CAMPO]]','Figura')]:
   finder=doc.createSearchDescriptor();finder.SearchString=token;found=doc.findFirst(finder)
   if found:
    print('Insertando:',token,flush=True)
    idx=doc.createInstance('com.sun.star.text.ContentIndex' if category is None else 'com.sun.star.text.IllustrationsIndex')
    idx.Title=''
    if category is None:idx.CreateFromOutline=True;idx.Level=4
    else:idx.CreateFromLabels=True;idx.LabelCategory=category
    doc.Text.insertTextContent(found,idx,True)
  doc.unlockControllers()
  doc.refresh()
  for n in range(3):
   indexes=doc.getDocumentIndexes()
   for i in range(indexes.getCount()):indexes.getByIndex(i).update()
   doc.calculateAll() if hasattr(doc,'calculateAll') else doc.refresh()
  print(p.name,'índices:',indexes.getCount(),'páginas:',doc.getCurrentController().PageCount,flush=True)
  doc.storeAsURL(p.as_uri(),(prop('FilterName','Office Open XML Text'),prop('Overwrite',True)))
  pdf=p.with_suffix('.pdf');doc.storeToURL(pdf.as_uri(),(prop('FilterName','writer_pdf_Export'),prop('Overwrite',True)))
  doc.close(True)
 desktop.terminate()
finally:
 try:proc.wait(timeout=10)
 except subprocess.TimeoutExpired:proc.terminate()
 log.close()
