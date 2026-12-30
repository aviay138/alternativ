import sys;sys.path.insert(0,'/home/claude/r')
from scene import *;from views import VIEWS
from PIL import Image,ImageDraw
names=[a for a in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1] else list(VIEWS);px=int(sys.argv[2]) if len(sys.argv)>2 else 360;smp=int(sys.argv[3]) if len(sys.argv)>3 else 12;grid=px<600
for n in names:
    t,d,h,roll,flt=VIEWS[n];s=init();s.cycles.samples=smp;sk=skin()
    keep=flt(V) if flt else np.ones(len(V),bool);m=np.full(len(V),-1);m[keep]=np.arange(keep.sum());F=m[I];F=F[(F>=0).all(1)]
    add('b',V[keep],F,sk,RED[keep],1 if grid else 3)
    if not flt or V[keep][:,1].max()<.1:
        sv,si=mesh('short');
        if flt is None:add('s',sv,si,plain('#2c6a56'),None,1)
    if n in('ear','top','upback','shoulder'):hair()
    C=cam(s,t,d,h,roll,px);s.render.filepath=f'/tmp/v/{n}.png';bpy.ops.render.render(write_still=True)
import os
