import bpy,numpy as np,sys,math,json
sys.path.insert(0,'/home/claude/r')
from load import mesh,dec,D
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
V,I=mesh('body');RED=dec(D['body']['r'],'u1')/255
B2=lambda p:(p[0],-p[2],p[1])   # y-up -> z-up
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
def init():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.render.film_transparent=True;s.view_settings.view_transform='AgX' if 0 else 'Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.95,.88,1);w.node_tree.nodes['Background'].inputs[1].default_value=.2
    return s
def skin():
    m=bpy.data.materials.new('skin');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    a=n.new('ShaderNodeAttribute');a.attribute_name='red';mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*lin('#c99a7c'),1);mx.inputs[7].default_value=(*lin('#b06a55'),1);l.new(a.outputs['Fac'],mx.inputs[0])
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.6;t.inputs['Detail'].default_value=6;h=n.new('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs[0].default_value=.22;l.new(mx.outputs[2],h.inputs[6]);l.new(t.outputs['Color'],h.inputs[7]);
    bw=n.new('ShaderNodeRGBToBW');l.new(t.outputs['Color'],bw.inputs[0]);r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=.72;r.inputs[4].default_value=1.05;l.new(bw.outputs[0],r.inputs[0]);l.new(r.outputs[0],h.inputs[7])
    l.new(h.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.52;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.12,.05,.03);b.inputs['Subsurface Scale'].default_value=1
    if 'Specular IOR Level' in b.inputs:b.inputs['Specular IOR Level'].default_value=.35
    v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=60;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.06;bp.inputs['Distance'].default_value=.01;l.new(v.outputs['Distance'],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def add(name,V,I,mat,red=None,sub=2):
    m=bpy.data.meshes.new(name);m.from_pydata([B2(p) for p in V],[],I.tolist());o=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(o);m.materials.append(mat)
    if red is not None:
        a=m.attributes.new('red','FLOAT','POINT');a.data.foreach_set('value',red.astype('f4'))
    bpy.context.view_layer.objects.active=o;o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.tris_convert_to_quads(face_threshold=1.2,shape_threshold=1.2);bpy.ops.object.mode_set(mode='OBJECT');bpy.ops.object.shade_smooth()
    if sub:x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
    o.select_set(False);return o
def plain(c,r=.85):
    m=bpy.data.materials.new('p');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Roughness'].default_value=r;return m
def cam(s,t,d,h,roll=0,px=820,up=(0,1,0)):
    """t מרכז, d כיוון מהמרכז למצלמה, h גובה התמונה ביחידות"""
    for o in [o for o in s.collection.objects if o.type in('CAMERA','LIGHT')]:bpy.data.objects.remove(o)
    d=np.array(d,float);d/=np.linalg.norm(d);f=22;dist=h/2/math.tan(math.radians(f)/2);p=np.array(t)+d*dist
    z=d;x=np.cross(up,z);x/=np.linalg.norm(x);y=np.cross(z,x);c,q=math.cos(math.radians(roll)),math.sin(math.radians(roll));x,y=c*x+q*y,-q*x+c*y
    cd=bpy.data.cameras.new('c');cd.angle=math.radians(f);o=bpy.data.objects.new('c',cd);s.collection.objects.link(o)
    M=Matrix.Identity(4)
    for i,a in enumerate((x,y,z)):
        for j,e in enumerate(B2(a)):M[j][i]=e
    for j,e in enumerate(B2(p)):M[j][3]=e
    o.matrix_world=M;s.camera=o;s.render.resolution_x=s.render.resolution_y=px
    for off,e,sz,co in(((-1.1,1.2,1.4),160,.8,(1,.93,.85)),((1.5,.1,.8),24,1.4,(.86,.95,1)),((.6,1.1,-1.3),80,.7,(1,.96,.9))):
        q=np.array(t)+(x*off[0]+y*off[1]+z*off[2])*h*1.3;L=bpy.data.lights.new('l','AREA');L.energy=e*h*h/3.2;L.size=sz*h;L.color=co;lo=bpy.data.objects.new('l',L);s.collection.objects.link(lo);lo.location=B2(q);lo.rotation_euler=(Vector(B2(t))-lo.location).to_track_quat('-Z','Y').to_euler()
    return dict(p=p,x=x,y=y,z=z,k=math.tan(math.radians(f)/2))
BV=BVHTree.FromPolygons([tuple(p) for p in V],I.tolist())
def proj(C,q):
    r=np.array(q)-C['p'];w=-r@C['z'];return [50+50*(r@C['x'])/w/C['k'],50-50*(r@C['y'])/w/C['k']]
def unproj(C,u,v):
    d=C['x']*(u-50)/50*C['k']+C['y']*(50-v)/50*C['k']-C['z'];h=BV.ray_cast(Vector(C['p']),Vector(d/np.linalg.norm(d)));return None if h[0] is None else [round(a,3) for a in h[0]]

def hair(seed=1,n=60000):
    rng=np.random.default_rng(seed);hv,hi=mesh('hair');T=BVHTree.FromPolygons([tuple(p) for p in hv],hi.tolist())
    c=V[I].mean(1);nr=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]);ar=np.linalg.norm(nr,axis=1);nr/=ar[:,None]
    ok=[]
    for j in np.where((c[:,1]>7.4)&(ar>1e-9))[0]:
        h=T.ray_cast(Vector(c[j]+nr[j]*-.02),Vector(nr[j]));ok.append(j) if h[0] is not None and h[3]<.4 and not (abs(c[j][0])>.72 and c[j][1]<8.35) else None
    ok=np.array(ok);p=ar[ok]/ar[ok].sum();f=rng.choice(ok,n,p=p);a=rng.random((n,2));a[a.sum(1)>1]=1-a[a.sum(1)>1]
    q=V[I[f]];P0=q[:,0]+(q[:,1]-q[:,0])*a[:,:1]+(q[:,2]-q[:,0])*a[:,1:];N=nr[f]
    top=np.clip((P0[:,1]-7.7)/1.4,0,1);L=(.07+.26*top)*(.75+.5*rng.random(n))
    fl=np.stack([P0[:,0]*.25,-.9+.7*top,.1+.45*np.tanh((P0[:,2]-.15)*2.2)],1);fl/=np.linalg.norm(fl,axis=1)[:,None];g=N*.55+fl*.75+rng.normal(0,.14,(n,3));g/=np.linalg.norm(g,axis=1)[:,None]
    k=6;hc=bpy.data.hair_curves.new('hair');hc.add_curves([k]*n);pts=np.zeros((n,k,3))
    for i in range(k):
        t=i/(k-1);d=N*(1-t)*.6+g*(.5+t*.5);pts[:,i]=P0 if i==0 else pts[:,i-1]+d/np.linalg.norm(d,axis=1)[:,None]*(L/(k-1))[:,None]
    w=np.stack([pts[...,0],-pts[...,2],pts[...,1]],-1).reshape(-1,3).astype('f4');hc.attributes['position'].data.foreach_set('vector',w.ravel()) if 'position' in hc.attributes else hc.position_data.foreach_set('vector',w.ravel())
    ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.linspace(.0042,.0012,k),n).astype('f4'))
    m=bpy.data.materials.new('hm');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');b=nt.nodes.new('ShaderNodeBsdfHairPrincipled');b.parametrization='COLOR';b.inputs['Color'].default_value=(.03,.017,.01,1);b.inputs['Roughness'].default_value=.35;nt.links.new(b.outputs[0],o.inputs[0]);hc.materials.append(m)
    ob=bpy.data.objects.new('hair',hc);bpy.context.scene.collection.objects.link(ob);print('hair faces',len(ok))
