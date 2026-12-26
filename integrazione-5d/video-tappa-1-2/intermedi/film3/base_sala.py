"""Le quattro scene 'vere' (0-23,8 s) in Blender. uso: python3 sala.py scena cartella t1,t2..  |  scena cartella passo resto (tutti i fotogrammi con i%passo==resto)"""
import bpy,bmesh,pickle,sys,os,math,time,numpy as np
from mathutils import Vector
from materiali import *
import materiali as MM
FPS=12;DUR=[7,9.4];INI=[24.2,31.2]
B=lambda x,y,z:Vector((x,-z,y))
sm=lambda a,b,t:(lambda k:k*k*(3-2*k))(min(1,max(0,(t-a)/(b-a))));mix=lambda a,b,k:a+(b-a)*k
rnd=lambda s:(math.sin(s*127.1+3.7)*43758.5453)%1
D=pickle.load(open('/home/user/film2/figure.pkl','rb'))
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;MAT.clear();COL=bpy.context.collection
class Pup:
    cache={}
    def __init__(s,n,sc=1.):
        d=D[n];s.e={};s.r=bpy.data.objects.new(n,None);COL.objects.link(s.r);s.r.scale=(sc,)*3;s.k=[];s.base={}
        def emp(g):
            if g in('corpo',):return s.r
            if g in s.e:return s.e[g]
            pv=d['piv'].get(g);e=bpy.data.objects.new(g,None);COL.objects.link(e);pa=emp('testa') if g[:5] in('occhi','palp_','cigli') else emp('coscia_'+g[-1]) if g[:6]=='gamba_' else s.r;e.parent=pa
            w=B(*pv);e['w']=list(w);e.location=w-(Vector(pa['w']) if pa is not s.r else Vector());s.e[g]=e;s.base[g]=e.location.copy();return e
        for k,p in d['p'].items():
            e=emp(p['g']);w=Vector(e['w']) if e is not s.r else Vector();key=(n,k)
            if key in Pup.cache:o=bpy.data.objects.new(k,Pup.cache[key]);COL.objects.link(o)
            else:
                o=oggetto(n+k,p);me=o.data;v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)-np.array(w,np.float32);me.vertices.foreach_set('co',v.ravel());Pup.cache[key]=me
                if k in('veste','orlo','camice','piviale') or k[:7]=='stolone':
                    o.shape_key_add(name='Basis');H=v[:,2];q=np.clip((1.33-H)/1.33,0,1);a=np.arctan2(v[:,0],-v[:,1])
                    for nm,f in(('oa',0),('ob',1.5708)):
                        z=v.copy();z[:,0]+=.075*q**1.5*np.sin(H*3.2+f);z[:,1]+=.085*q**1.5*np.sin(H*2.6+f+1)+.035*q*np.sin(3*a+f);sk=o.shape_key_add(name=nm);sk.data.foreach_set('co',z.ravel())
                    if n=='borso':
                        z=v.copy();lo=H<1.33;z[:,2]=np.where(lo,H*(.62/1.33),H-.71);r=1+.34*np.abs(np.sin(np.pi*np.clip(H/1.33,0,1)))**.8*lo;z[:,0]*=r;z[:,1]*=r;z[:,1]+=lo*(1.33-H)*.36+0;z[:,2]+=lo*.05*np.sin(a*9)*np.sin(np.pi*np.clip(H/1.33,0,1));sk=o.shape_key_add(name='gin');sk.data.foreach_set('co',z.ravel())
            o.parent=e
            if o.data.shape_keys:s.k.append(o.data.shape_keys)
            elif n=='borso' and p['g']=='corpo':s.base.setdefault('_fissi',[]).append(o)
    def g(s,n,x=0,y=0,z=0,dz=0):
        e=s.e[n];e.rotation_euler=(x,y,z);e.location=s.base[n]+Vector((0,0,dz))
    def posa(s,x,y,z,ry=0,t=0,vento=.4,gin=0,inc=0,roll=0):
        s.r.location=B(x,y,z);s.r.rotation_euler=(inc,roll,ry)
        for k in s.k:
            for b in k.key_blocks:
                if b.name=='oa':b.value=0;b.slider_min=-2;b.slider_max=2;b.value=vento*math.sin(t)
                if b.name=='ob':b.slider_min=-2;b.slider_max=2;b.value=vento*math.cos(t)
                if b.name=='gin':b.value=gin
        s.dz=-.71*gin
        for o in s.base.get('_fissi',[]):o.location.z=s.dz
    def occhi(s,gx=0,gy=0,ch=0,sop=0):
        for k in'sd':s.g('occhio_'+k,-gy,0,gx);s.g('palp_'+k,.95*ch-gy*.5,0,0);s.g('ciglio_'+k,0,0,0,sop)
def scatola(n,c,d,m,bev=.03,seg=3):
    x,y,z=[v/2 for v in d];me=bpy.data.meshes.new(n);b=bmesh.new();bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=(d[0],d[2],d[1]),verts=b.verts)
    if bev:bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=seg,profile=.6,affect='EDGES')
    b.to_mesh(me);b.free();o=bpy.data.objects.new(n,me);COL.objects.link(o);o.location=B(*c);me.materials.append(m);me.polygons.foreach_set('use_smooth',[bev>0]*len(me.polygons));return o
def giro(n,prof,m,c=(0,0,0),nu=48,sc=1):
    P=np.array(prof,float);u=np.linspace(0,2*np.pi,nu,endpoint=False);v=np.stack([np.outer(P[:,1],np.cos(u)),np.outer(P[:,1],np.sin(u)),np.repeat(P[:,0][:,None],nu,1)],-1).reshape(-1,3)*sc;f=[(i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j) for i in range(len(P)-1) for j in range(nu)]
    me=bpy.data.meshes.new(n);me.from_pydata(v.tolist(),[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(m);o=bpy.data.objects.new(n,me);COL.objects.link(o);o.location=B(*c);md=o.modifiers.new('e','EDGE_SPLIT');md.split_angle=.7;return o
def copia(o,c):q=bpy.data.objects.new(o.name,o.data);COL.objects.link(q);q.location=B(*c);q.rotation_euler=o.rotation_euler;[setattr(q.modifiers.new('e','EDGE_SPLIT'),'split_angle',.7) for m in o.modifiers];return q
def emette(n,c,f):
    m,N,L,b=nodi(n);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f;b.inputs['Base Color'].default_value=(0,0,0,1);return m
def pietra(n,c1,c2,sc=3,r=.35,scacchi=0):
    m,N,L,b=nodi(n);g=N.new('ShaderNodeTexCoord');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=6;t.inputs['Distortion'].default_value=1.6;L.new(g.outputs['Object'],t.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=.62;cr.color_ramp.elements[0].color=(*c1,1);cr.color_ramp.elements[1].color=(*c2,1);L.new(t.outputs[0],cr.inputs[0]);out=cr.outputs[0]
    if scacchi:
        k=N.new('ShaderNodeTexChecker');k.inputs['Scale'].default_value=scacchi;L.new(g.outputs['Object'],k.inputs['Vector']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;q=[i for i in mx.inputs if i.type=='RGBA'];L.new(out,q[0]);k.inputs['Color1'].default_value=(1,1,1,1);k.inputs['Color2'].default_value=(.32,.13,.10,1);L.new(k.outputs[0],q[1]);out=[o for o in mx.outputs if o.type=='RGBA'][0]
    L.new(out,b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
def stoffa(n,col,rep,oro=(.75,.45,.13)):
    """arazzo o tappeto con la melagrana"""
    materiale('broccato');m,N,L,b=nodi(n);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images['motivo'];g=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(*rep,1);L.new(g.outputs['UV'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';q=[i for i in mx.inputs if i.type=='RGBA'];q[0].default_value=(*col,1);q[1].default_value=(*oro,1);L.new(t.outputs[0],mx.inputs[0]);L.new([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;b.inputs['Sheen Weight'].default_value=.08;bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.02;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def telo(n,f,m,nu=60,nv=30):
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));P=np.array([B(*f(a,b)) for a,b in zip(u.ravel(),v.ravel())]);F=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)];me=bpy.data.meshes.new(n);me.from_pydata(P.tolist(),[],F);l=me.uv_layers.new(name='UVMap');uv=np.stack([u.ravel(),v.ravel()],-1)[[i for q in F for i in q]];l.data.foreach_set('uv',uv.astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(m);o=bpy.data.objects.new(n,me);COL.objects.link(o);return o
def arco_muro(n,L,H,passo,m,sp=.7,r=1.25,imp=3.6):
    """muro traforato da finestre ad arco"""
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=sp/2;cu.bevel_depth=.05;cu.bevel_resolution=2
    def sp_(P):s_=cu.splines.new('POLY');s_.points.add(len(P)-1);[setattr(q,'co',(*p,0,1)) for q,p in zip(s_.points,P)];s_.use_cyclic_u=True
    sp_([(-L/2,0),(L/2,0),(L/2,H),(-L/2,H)]);k=int(L/passo)
    for i in range(k):x=(i-(k-1)/2)*passo;sp_([(x-r,1.1),(x-r,imp)]+[(x-r*math.cos(a),imp+r*math.sin(a)*1.15) for a in np.linspace(.1,math.pi-.1,18)]+[(x+r,imp),(x+r,1.1)])
    o=bpy.data.objects.new(n,cu);COL.objects.link(o);cu.materials.append(m);return o
def bacchetta():
    e=bpy.data.objects.new('bac',None);COL.objects.link(e);o=giro('b',[(-.72,.001),(-.715,.04),(-.68,.055),(-.645,.035),(-.62,.024),(-.2,.022),(-.17,.036),(-.14,.022),(.14,.022),(.17,.036),(.2,.022),(.60,.024),(.63,.045),(.66,.03),(.70,.062),(.75,.066),(.79,.04),(.82,.001)],semplice('oro3',(.95,.70,.28),.2,1),nu=24);o.parent=e;o.scale=(1,1,.62) if Q<3 else (1,1,1);return e
def oro_(c,r):return giro('pal',[(-r,.001)]+[(-r*math.cos(a),r*math.sin(a)) for a in np.linspace(.2,2.94,12)]+[(r,.001)],MAT.setdefault('oro4',semplice('oro4',(.92,.66,.26),.24,1)) if 'oro4' not in MAT else MAT['oro4'],c,20)
