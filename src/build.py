import subprocess,sys,re
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
REPO=HERE+'..'
s=subprocess.check_output(['git','-C',REPO,'show','2f8e4cd:index.html']).decode()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:90])
    s=s.replace(a,b)
exec(open(HERE+'edits.py').read())
p3=open(HERE+'p3.js').read()
rep("setTimeout(()=>{(window.requestIdleCallback||setTimeout)(warm)},3000);\n return {ok,build,raster,fonts,","setTimeout(()=>{(window.requestIdleCallback||setTimeout)(warm)},3000);\n return {ok,build,raster,fonts,metal,MT,lugGeo,shapeFromPath,crownGeo,shapeFromHand,")
try: tl=open(HERE+'tools3.js').read()
except FileNotFoundError: tl=''
rep('</script><!--/WG3D--></body>','</script><script id="p3d">'+p3+tl+'</script><!--/WG3D--></body>')
open(sys.argv[1],'w').write(s)
