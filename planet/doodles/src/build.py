# builds doodles/index.html (scripts inlined so soft navigation can run them)
import os
d=os.path.dirname(os.path.abspath(__file__))
s=open(d+'/index.src.html').read()
s=s.replace('/*@SUBJECTS@*/',open(d+'/subjects.js').read()).replace('/*@PAINT@*/',open(d+'/paint.js').read())
open(d+'/../index.html','w').write(s)
