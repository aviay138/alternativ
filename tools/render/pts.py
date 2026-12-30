import sys;sys.path.insert(0,'/home/claude/r')
from scene import *;from views import VIEWS
import json
s=init()
VIEWS['kneef']=([1.65,-3.6,.3],[.18,.05,1],3.0,0,lambda V:(V[:,0]>0)&(V[:,1]<0))
C={n:cam(s,*VIEWS[n][:4],360) for n in VIEWS}
def ax(y,x0=0):
    q=V[(abs(V[:,1]-y)<.12)&(V[:,0]>0)&(V[:,0]<3)];return (q[:,0].min()+q[:,0].max())/2,(q[:,2].min()+q[:,2].max())/2
def leg(y,a):
    x,z=ax(y);r=math.radians(a);d=Vector((math.sin(r),0,math.cos(r)));h=BV.ray_cast(Vector((x,y,z)),d);return [round(c,3) for c in h[0]]
def ray(p,d):return [round(c,3) for c in BV.ray_cast(Vector(p),Vector(d))[0]]
print('ST36 ang',[math.degrees(math.atan2(1.82-ax(-4.38)[0],.551-ax(-4.38)[1]))],'SP6',math.degrees(math.atan2(1.686-ax(-6.55)[0],.02-ax(-6.55)[1])))
e=V[(V[:,0]>.8)&(V[:,1]>7.5)&(V[:,1]<8.8)];i=e[:,1].argmax();ez=e[i][2];print('ear apex',e[i])
# view, picks
U={'SJ3':('hand',[(35.5,42)]),'YTD':('hand',[(50,50),(37.5,51)]),'PC8':('palm',[(53,45)]),'SI3':('ulna',[(54,39)]),
'LI11':('fore',[(57,30)]),'LI10':('fore',[(51.7,37.8)]),'SJ5':('fore',[(37,72)]),'LU5':('fore2',[(40,41)]),'LU7':('fore2',[(75.8,69.3)]),
'LI15':('shoulder',[(38,40)]),'CV17':('chest',[(50,56)]),'KI27':('chest',[(61,28),(39,28)]),'LU1':('chest',[(80,36),(20,36)]),
'CV12':('belly',[(50,41)]),'CV6':('belly',[(50,69)]),'ST25':('belly',[(60,61),(40,61)]),'GV14':('upback',[(50,29)]),'SI11':('upback',[(73,49),(27,49)]),'BL13':('upback',[(43,40),(57,40)]),'BL23':('lowback',[(43.5,53),(56.5,53)]),
'KI3':('ankin',[(30,45)]),'KI6':('ankin',[(40,54)]),'SP4':('ankin',[(67,64)]),'BL60':('ankout',[(74.5,50)]),'GB41':('foot',[(61,51)]),'ST44':('foot',[(48.3,67.5)]),'SJ17':('ear',[(40,59.5)])}
R={}
for k,(v,l) in U.items():
    R[k]=[v,[list(x) for x in l],[unproj(C[v],*x) for x in l]]
def d3(k,v,ps):R[k]=[v,[[round(c,2) for c in proj(C[v],p)] for p in ps],ps]
d3('XY','kneef',[leg(-3.72,35),leg(-3.72,-28)]);d3('GB34','shin',[leg(-3.98,72)]);d3('ST34','kneef',[leg(-2.85,35)]);d3('SP10','kneein',[leg(-2.85,-42)]);d3('SP9','kneein',[leg(-4.0,-74)]);d3('ST40','shin',[leg(-5.45,48)]);d3('BL40','kneeback',[leg(-3.6,180)])
sj=R['SJ17'][2][0];gb=[.37,7.6,-.048];m=[(a+b)/2 for a,b in zip(sj,gb)];cx=.0;an=ray((0.1,m[1],.35),(m[0]-.1,0,m[2]-.35));d3('ANM','ear',[an]);print('gb20 in ear',proj(C['ear'],gb))
d3('GV20','top',[ray((0,8.0,ez),(0,1,0))])
f=lambda x,y:ray((x,y,5),(0,0,-1))
E={'BL2':('YT',[(44.5,41),(55.5,41)],[f(.14,8.3),f(-.14,8.3)]),'GB14':('YT',[(38,31),(62,31)],[f(.31,8.55),f(-.31,8.55)]),'ST2':('YT',[(38,57),(62,57)],[f(.31,7.92),f(-.31,7.92)]),
'BL10':('GB20',[(43.7,59.5),(56.3,59.5)],[ray((.21,7.46,-5),(0,0,1)),ray((-.21,7.46,-5),(0,0,1))])}
for k,x in E.items():R[k]=[x[0],[list(a) for a in x[1]],x[2]]
if len(sys.argv)>1:
    S={'ST6':(43,76),'ST7':(46,55),'SI19':(53,53)}
    for k,p in S.items():R[k]=['TY',[list({'ST6':(58,73),'ST7':(57,57),'SI19':(62.6,56.5)}[k])],[unproj(C['side'],*p)]]
J=lambda x:float(x) if not isinstance(x,(list,str)) else x
json.dump({'R':R,'D':{n:list(VIEWS[n][1]) for n in VIEWS}},open('/home/claude/r/pts.json','w'),default=float)
for k,x in R.items():print(k,x)
