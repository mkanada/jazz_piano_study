#!/bin/bash
# ver.sh pdf ini fim cols -> build/ver.png
rm -f build/v-*.png; pdftoppm -r ${5:-62} -f $2 -l $3 -png "$1" build/v
python3 - $4 <<'P'
import glob,sys
from PIL import Image
fs=sorted(glob.glob('build/v-*.png')); ims=[Image.open(f) for f in fs]; c=int(sys.argv[1]); w,h=ims[0].size
r=-(-len(ims)//c); o=Image.new('RGB',(c*(w+6),r*(h+6)),'gray')
for i,m in enumerate(ims): o.paste(m,((i%c)*(w+6),(i//c)*(h+6)))
o.save('build/ver.png')
P
