"""Le quattro scene 'vere' (0-23,8 s) in Blender. uso: python3 sala.py scena cartella t1,t2..  |  scena cartella passo resto (tutti i fotogrammi con i%passo==resto)"""
import bpy,bmesh,pickle,sys,os,math,time,numpy as np
from mathutils import Vector
from materiali import *
import materiali as MM
FPS=12;DUR=[6,4.6,7.2,6];INI=[0,6,10.6,17.8]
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
Q=int(sys.argv[1]);A={}
if Q<3:
    marmo=pietra('marmo',(.62,.56,.47),(.80,.76,.68),1.2,.22);muro=pietra('muro',(.56,.40,.27),(.66,.50,.36),.8,.85);pav=pietra('pav',(.62,.55,.45),(.78,.72,.62),1.5,.16,scacchi=.62);rosso=stoffa('rosso',(.36,.012,.02),(2,13));blu=stoffa('blu',(.014,.035,.17),(3,4.5));blu2=stoffa('blu2',(.014,.035,.17),(2,3));verde=stoffa('verde',(.012,.09,.065),(2,3));legno=pietra('legno',(.07,.026,.012),(.15,.06,.028),5,.4);oro=semplice('oro2',(.92,.66,.26),.24,1)
    scatola('p',(0,-.1,18),(24,.2,40),pav,0);telo('tap',lambda u,v:(-1.5+3*u,.02+.012*math.sin(v*70),12.2+20*v),rosso,24,120)
    for x,c in((-1.5,1),(1.5,1)):scatola('b',(x,.03,22.2),(.09,.05,20),oro,.02)
    for i,(w,d) in enumerate([(8.6,5.2),(7.2,4.4),(5.8,3.6)]):scatola('gr',(0,.1+.2*i,9.2-.2*i),(w,.2,d),marmo,.04)
    telo('tap2',lambda u,v:(-1.5+3*u,[.615,.615,.415,.415,.215,.215,.02][int(v*6.001)],[6.6,10.63,10.66,11.23,11.26,11.83,11.86][int(v*6.001)]),rosso,12,7)
    # fondale: baldacchino e trono
    telo('dosso',lambda u,v:(-2.3+4.6*u,.6+6.6*v,6.7+.10*math.sin(u*44)),blu,150,12)
    scatola('bal',(0,7.35,7.7),(5.4,.35,2.6),legno,.05);telo('mant',lambda u,v:(-2.75+5.5*u,7.35-(.95-.35*abs(math.sin(u*math.pi*7)))*v,9.02+.03*math.sin(u*60)),semplice('mant',(.62,.06,.09),.8),170,10)
    for i in range(8):oro_((-2.75+5.5*i/7,6.68,9.03),.075)
    scatola('tr',(0,1.35,7.7),(1.7,.22,1.4),legno,.05);scatola('ts',(0,2.6,7.1),(1.7,2.9,.2),legno,.06);scatola('tc',(0,1.52,7.75),(1.5,.2,1.2),materiale('velluto') if 0 else stoffa('cusc',(.36,.012,.02),(1,1)),.09)
    for d in(-1,1):scatola('tb',(d*.82,1.75,7.7),(.16,.7,1.3),legno,.04);oro_((d*.82,2.2,8.3),.11);oro_((d*.82,4.15,7.1),.12)
    w=arco_muro('m0',24,10.5,4.2,muro);w.location=B(0,0,5.9);w.rotation_euler=(math.pi/2,0,0)
    for d in(-1,1):
        w=arco_muro('m'+str(d),34,10.5,4.2,muro);w.location=B(d*9.2,0,20);w.rotation_euler=(math.pi/2,0,math.pi/2)
    w=arco_muro('mf',24,10.5,8.4,muro,r=1.7,imp=4.6);w.location=B(0,0,34);w.rotation_euler=(math.pi/2,0,0);scatola('por',(0,3,34.5),(5,7,.2),legno,.05)
    cie=emette('cielo',(.42,.62,1.0),1.5)
    for c,d in(((0,5,2.5),(30,14,.1)),((13,5,20),(.1,14,44)),((-13,5,20),(.1,14,44))):setattr(scatola('cie',c,d,cie,0),'visible_shadow',False)
    for z in np.arange(8,34,2.4):scatola('tr',(0,10.55,z),(19,.45,.42),legno,.05)
    scatola('sof',(0,10.95,20),(20,.2,32),stoffa('sof',(.02,.05,.20),(12,18)),0)
    base=[(0,.62),(.25,.62),(.27,.52),(.42,.56),(.5,.47),(.62,.42),(.7,.36)];co=giro('col',base+[(y,.36-.05*((y-.7)/5.6)) for y in np.linspace(.8,6.3,8)]+[(6.35,.37),(6.42,.37),(6.45,.33)],marmo,(-6.1,0,11));ca=giro('cap',[(6.45,.33),(6.55,.40),(6.75,.38),(6.95,.46),(7.12,.62),(7.15,.55),(7.22,.66),(7.34,.66),(7.35,.001)],oro,(-6.1,0,11))
    for d in(-1,1):
        for j in range(5):
            if d>0 or j:copia(co,(d*6.1,0,11+j*4.6));copia(ca,(d*6.1,0,11+j*4.6))
        scatola('arch',(d*6.1,7.6,20),(.95,.5,28),muro,.05);scatola('cor',(d*6.1,7.95,20),(1.1,.16,28),oro,.04)
        for j in range(4):
            z=13.3+j*4.6;telo('ar',lambda u,v,z=z,d=d:(d*(6.1-.0)+.05*math.sin(u*40),7.2-(2.0+.25*math.cos((u-.5)*6.28))*v,z-.95+1.9*u),[blu2,verde][(j+(d>0))%2],60,14)
    luce('SUN',(0,0,0),7,.03,(1,.80,.55),Vector((-.62,.10,-.62)))
    for i,z in enumerate((9.5,13.5,19,25)):luce('AREA',B(8.6,4.3,z),130,2.4,(.70,.82,1),B(0,1.5,z));luce('AREA',B(-8.6,4.3,z),130,2.4,(.80,.86,1),B(0,1.5,z))
    mondo((.40,.42,.52),.35)
    A['b']=b=Pup('borso');A['p']=p=Pup('papa',1.05);A['bac']=bacchetta();A['bac'].rotation_mode='XYZ'
    A['c']=[]
    for i,(x,z) in enumerate([(-3.2,13.6),(-4.3,15.4),(-3.3,17.6),(-4.4,19.8),(-3.4,22.2),(3.2,13.6),(4.3,15.4),(3.3,17.6),(4.4,19.8),(3.4,22.2)]):q=Pup(f'corte{[0,1,2,3,4,3,2,4,1,0][i]}',.98+.05*rnd(i));A['c'].append((q,x,z,i))
    me=bpy.data.meshes.new('f');me.from_pydata([(-.05,-.035,0),(0,-.05,.015),(.05,-.03,0),(.055,.035,0),(0,.05,.018),(-.05,.04,0)],[],[(0,1,4,5),(1,2,3,4)]);me.materials.append(oro);A['f']=[]
    for i in range(110):o=bpy.data.objects.new('f',me);COL.objects.link(o);A['f'].append(o)
else:
    legno=pietra('legno',(.07,.026,.012),(.16,.065,.03),5,.35);muro=pietra('muro',(.40,.30,.24),(.52,.40,.32),.8,.85);oro=semplice('oro2',(.92,.66,.26),.24,1);scatola('pav',(0,-.1,16),(20,.2,20),legno,0);rosso=stoffa('rosso',(.36,.012,.02),(2,2))
    w=arco_muro('m',14,9,7,muro,r=1.35,imp=4.2);w.location=B(3.0,0,11.6);w.rotation_euler=(math.pi/2,0,0);scatola('notte',(0,5,9),(30,14,.1),emette('n',(.03,.05,.16),1.0),0);S_=emette('st',(.8,.88,1),14)
    for i in range(46):scatola('s',(-8+16*rnd(i),2+7*rnd(i*3+1),9.2),(.018+.02*rnd(i*5),)*3,S_,0)
    telo('tenda',lambda u,v:(-4.6+3.4*u,7.6*v,12.3+.17*math.sin(u*38+v)*(1-.3*v)),stoffa('tv',(.012,.03,.13),(2,4)),130,14)
    scatola('tav',(0,1.62,16),(5.2,.16,2.6),legno,.05);telo('tov',lambda u,v:(-2.2+4.4*u,1.715 if v<.72 else 1.715-(v-.72)/.28*1.2,(14.75+2.62*v/.72 if v<.72 else 17.38+.05*math.sin(u*34)*(v-.72)/.28)),stoffa('tov',(.012,.05,.045),(4,2)),160,40)
    n=40;me=bpy.data.meshes.new('cu');b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=96,v_segments=48,radius=1)
    for v in b.verts:
        x,y,z=v.co;e=.42;r=(abs(x)**4+abs(y)**4+1e-9)**.25;h=math.hypot(x,y);k=h/r if r>1e-4 else 1;x*=k;y*=k;pi=max(abs(x),abs(y));v.co=(x*1.08*(1+.10*min(abs(x),abs(y))),y*.86*(1+.10*min(abs(x),abs(y))),z*.36*(1-.35*pi**6)+.012*math.sin(x*17)*math.sin(y*15)*pi)
    b.to_mesh(me);b.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(semplice('vr',(.62,.07,.10),.75));me.materials[0].node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.8;o=bpy.data.objects.new('cu',me);COL.objects.link(o);o.location=B(-.55,2.02,16)
    for a in(-1,1):
        for c in(-1,1):oro_((-.55+a*1.02,2.0,16+c*.84),.085)
    hp=dict(D['borso']['p']['berretta']);v=hp['v'].copy();v-=np.array([0,2.525,0]);hp['v']=v;h=oggetto('cap',hp);h.location=B(-.75,2.33,15.85);h.rotation_euler=(-.10,.06,-.4);h.scale=(1.35,)*3
    bc=bacchetta();bc.location=B(-.45,2.325,16.52);bc.rotation_euler=(0,math.pi/2,.13);bc.scale=(1.15,)*3
    # rosa d'oro
    P0=B(.85,1.84,16.85);st=giro('gam',[(0,.012),(.5,.012)],oro,(0,0,0),10);st.location=P0+Vector((.0,0,0));st.rotation_euler=(0,1.45,.35)
    e=bpy.data.objects.new('ro',None);COL.objects.link(e);e.location=P0+Vector((-.02,0,.10));e.rotation_euler=(.95,-.25,0);e.scale=(1.5,)*3
    for k,(nn,R,ap) in enumerate([(3,.055,.25),(5,.09,.55),(6,.125,.9),(7,.155,1.25)]):
        for i in range(nn):
            U,V_=np.meshgrid(np.linspace(-1,1,12),np.linspace(0,1,10));w=R*.75*np.sin(np.pi*(.12+.80*V_))**.7;X=U*w;h_=V_*R*1.5;Z=h_*math.cos(ap)+R*.1*V_**4*-1;Y=h_*math.sin(ap)-.35*w*(1-U*U)*-1*.6;P=np.stack([X,-Y,Z],-1).reshape(-1,3);F=[(j*12+a,j*12+a+1,j*12+a+13,j*12+a+12) for j in range(9) for a in range(11)];me=bpy.data.meshes.new('pe');me.from_pydata(P.tolist(),[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(MAT.get('ros') or MAT.setdefault('ros',semplice('ros',(.98,.74,.32),.5,.55)));o=bpy.data.objects.new('pe',me);COL.objects.link(o);o.parent=e;o.rotation_euler=(0,0,i/nn*6.283+k*.5)
    giro('cand',[(0,.44),(.05,.44),(.08,.40),(.12,.16),(.2,.09),(.45,.07),(.5,.13),(.55,.07),(.8,.07),(.86,.24),(.9,.25),(.9,.001)],oro,(1.75,1.71,15.8),40);ce,N,L,bb=nodi('cera');bb.inputs['Base Color'].default_value=(.86,.76,.56,1);bb.inputs['Subsurface Weight'].default_value=.6;bb.inputs['Subsurface Radius'].default_value=(.3,.15,.06);bb.inputs['Subsurface Scale'].default_value=.5
    giro('cera',[(0,.125),(.3,.125),(.72,.118),(.78,.122),(.80,.10),(.775,.05),(.77,.001)],ce,(1.75,2.61,15.8),32)
    for a,l in((.4,.32),(2.2,.2),(4.6,.44)):giro('goc',[(-l,.001),(-l+.02,.03),(-l+.05,.022),(0,.016),(.02,.001)],ce,(1.75+math.cos(a)*.12,3.40,15.8+math.sin(a)*.12),10)
    giro('stop',[(0,.012),(.11,.009),(.11,.001)],semplice('st0',(.05,.04,.04),.9),(1.75,3.37,15.8),8);A['br']=giro('brace',[(-.012,.001),(0,.013),(.012,.001)],emette('brace',(1,.18,.02),12),(1.75,3.485,15.8),8)
    A['fi']=giro('fiam',[(-.04,.001),(-.02,.035),(.03,.062),(.09,.066),(.17,.046),(.26,.018),(.33,.001)],emette('fiam',(1,.42,.09),26),(1.75,3.50,15.8),24);A['fi'].visible_shadow=False
    A['l']=luce('POINT',B(1.75,3.68,15.95),120,1,(1,.55,.22));A['l'].data.shadow_soft_size=.09;luce('AREA',B(4.4,6.2,12.4),150,1.8,(.36,.50,1),B(-.3,2,16));luce('AREA',B(-3,5,22),16,3,(.4,.5,1),B(0,2,16));mondo((.10,.13,.28),.25)
    sm_=emette('fumo',(.5,.55,.7),.5);A['fu']=[];n_=40
    cu=bpy.data.curves.new('fu','CURVE');cu.dimensions='3D';cu.bevel_depth=.02;s_=cu.splines.new('POLY');s_.points.add(n_-1);mf=bpy.data.materials.new('mf');mf.use_nodes=True;N=mf.node_tree.nodes;L=mf.node_tree.links;N.clear();tr=N.new('ShaderNodeBsdfTransparent');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(.45,.52,.75,1);mx=N.new('ShaderNodeMixShader');lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;ma=N.new('ShaderNodeMath');ma.operation='SUBTRACT';ma.inputs[0].default_value=1;L.new(lw.outputs['Facing'],ma.inputs[1]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.0;L.new(ma.outputs[0],mu.inputs[0]);L.new(mu.outputs[0],mx.inputs[0]);ou=N.new('ShaderNodeOutputMaterial');L.new(tr.outputs[0],mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],ou.inputs[0]);cu.materials.append(mf);o=bpy.data.objects.new('fu',cu);COL.objects.link(o);A['cu']=cu;A['mu']=mu
ciclo(7,(1280,720));S.view_settings.exposure=.75 if Q<3 else .25;S.cycles.transparent_max_bounces=6;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=94
S.cycles.max_bounces=3;S.cycles.sample_clamp_indirect=3;S.cycles.use_fast_gi=False
def cam(a,l,f,dof=None):
    c=camera(B(*a),B(*l),f)
    if dof:c.data.dof.use_dof=True;c.data.dof.aperture_fstop=dof[1];c.data.dof.focus_distance=(B(*a)-B(*dof[0])).length
L3=lambda a,b,k:[mix(x,y,k) for x,y in zip(a,b)]
def occh(t,s=0):return max(0,1-abs(((t+s*1.7)%3.4)-.12)/.13)
def corte_(t,tb):
    for q,x,z,i in A['c']:
        an=math.atan2(tb[0]-x,tb[1]-z);q.posa(x,0,z,an*.75,t*1.3+i*2,.16,roll=.012*math.sin(t*1.1+i*2));q.g('testa',.05+.03*math.sin(t*.9+i),0,an*.25+.10*math.sin(t*.7+i*3)*(i%3==1));q.occhi(0,0,occh(t,i))
        for k in'sd':q.g('braccio_'+k,.02*math.sin(t*1.2+i),0,0)
def fiocchi(t):
    for i,o in enumerate(A['f']):
        o.hide_render=t<0
        if t<0:continue
        v=.75+rnd(i)*.6;y=7.6+rnd(i+7)*4.5-t*v*1.25;o.location=B((rnd(i*3)-.5)*8+math.sin(t*1.4+i)*.35,max(.05,y),8.5+rnd(i*5)*8);o.rotation_euler=(t*2.6+i,t*1.9+i*2,i)
def cammino(b,x,y,z,ry,pa,q):
    s=math.sin(pa);b.posa(x,y+abs(math.cos(pa))*.045*q,z,ry,pa,.35+.75*q,inc=.03*q,roll=.028*s*q)
    b.g('braccio_s',s*.42*q,0,0);b.g('braccio_d',-s*.42*q,0,0);b.g('piede_s',0,0,0);b.g('piede_d',0,0,0);b.e['piede_s'].location+=Vector((0,-s*.30*q,max(0,-math.cos(pa))*.10*q));b.e['piede_d'].location+=Vector((0,s*.30*q,max(0,math.cos(pa))*.10*q))
    b.g('testa',-.02+.02*math.cos(pa*2)*q,0,-.03*s*q)
def tieni(p,t,giu=0):
    p.posa(0,.6,mix(9.75,10.3,Q==2),0,t*.8,.12,inc=.62*giu);p.g('braccio_s',-.10+giu,0,0);p.g('braccio_d',-.10+giu,0,0);p.g('testa',.10+.18*sm(0,.6,giu),0,0);bpy.context.view_layer.update();a=p.e['braccio_s'].matrix_world;d=D['papa']['piv']['braccio_s'];q=a@(B(-.17,1.49,.75)-B(*d));r=p.e['braccio_d'].matrix_world@(B(.17,1.49,.75)-B(*D['papa']['piv']['braccio_d']));return (q+r)/2
def posa(t):
    if Q==0:
        z=23.5-t*1.15;cammino(A['b'],0,.03,z,math.pi,t*5.0,1);A['b'].occhi(.12*math.sin(t*.9),.0,occh(t,.6),.004*math.sin(t));tieni(A['p'],t);corte_(t,(0,z));fiocchi(-1);A['bac'].location=B(0,-5,0);k=t/6;cam([mix(2.3,1.3,k),mix(1.7,2.15,k),z-mix(6.6,5.0,k)],[0,mix(1.75,1.95,k),z],42,((0,2.3,z-.3),1.6))
    if Q==1:
        z=max(12.9,18.0-t*1.2);q=min(1,max(0,(z-12.9)/.5));cammino(A['b'],0,.03,z,math.pi,t*5,q);A['b'].occhi();A['bac'].location=tieni(A['p'],t);A['bac'].rotation_euler=(0,math.pi/2,0);A['p'].occhi(0,-.15,occh(t,.3));corte_(t+6,(0,z));fiocchi(-1);k=sm(-.6,5.2,t);cam(L3((4.6,5.9,27.0),(2.5,3.9,21.6),k),(0,mix(3.4,2.7,k),9.5),34)
    if Q==2:
        b,p=A['b'],A['p'];g=sm(.15,1.5,t)-sm(4.5,5.7,t);giu=.30*sm(1.7,2.9,t)-.28*sm(3.6,4.5,t);h=sm(1.8,2.8,t);b.posa(0,.03,12.05+.4*sm(4.4,5.8,t),math.pi,t*1.2+g*3,.25+.8*(g*(1-g))*4*.5,gin=g,inc=.10*math.sin(math.pi*g));al=1.5*h-.42*sm(4.4,5.6,t);su=sm(4.6,5.9,t)
        for k,s in(('s',-1),('d',1)):b.g('braccio_'+k,-al,0,-s*.34*h,b.dz);b.g('piede_'+k,0,0,0)
        b.g('testa',-.30*g*sm(1.6,2.4,t)+.22*g*(1-sm(1.6,2.4,t)),0,0,b.dz);b.occhi(0,.10*g,occh(t,.9),.012*su);m=tieni(p,t,giu);p.occhi(0,-.25*sm(.3,1.2,t)*(1-su),occh(t,.2),.006)
        bpy.context.view_layer.update();P=[b.e['braccio_'+k].matrix_world@(B(s*.50,1.0,.30)-B(*D['borso']['piv']['braccio_'+k])) for k,s in(('s',-1),('d',1))];mb=(P[0]+P[1])/2+Vector((0,0,.05));k=sm(2.85,3.35,t);A['bac'].location=m.lerp(mb,k);A['bac'].rotation_euler=(0,math.pi/2+.0,0);corte_(t+10,(0,12));[setattr(o,'hide_render',True) for q,x,z,i in A['c'] if x>0 and z<21 for o in q.r.children_recursive];fiocchi(t-3.2)
        k=sm(0,7.0,t);cam(L3((6.0,2.5,11.9),(3.7,2.15,9.75),sm(.4,6.2,t)),L3((0,1.98,11.15),(-.1,2.02,11.75),k),32,((0,2,12),2.2))
    if Q==3:
        s=sm(3.1,3.45,t);f=1+.10*math.sin(t*19)+.07*math.sin(t*31+1);A['fi'].scale=((1-s)*(1+.07*math.sin(t*17))+1e-4,)*2+((1-s)*f+1e-4,);A['fi'].rotation_euler=(.06*math.sin(t*9),.09*math.sin(t*7),0);A['l'].data.energy=135*(1-s)*(1+.07*math.sin(t*19)+.05*math.sin(t*27))+.0;A['l'].location=B(1.75+.02*math.sin(t*11),3.68,15.95);A['br'].scale=(max(1e-4,(1-sm(3.5,4.8,t))*s),)*3;v=max(0,t-3.25);A['mu'].inputs[1].default_value=.55*sm(0,.3,v)*(1-sm(1.0,2.6,v))
        for i,q in enumerate(A['cu'].splines[0].points):h=i/39*min(2.4,v*1.35);q.co=(*B(1.75+math.sin(h*3.4-v*2.6)*h*.10,3.5+h,15.8+math.cos(h*2.6-v*2)*h*.05),1);q.radius=.5+h*1.5
        k=sm(0,6,t);cam(L3((1.6,4.5,22.6),(1.05,3.9,20.6),k),L3((.25,2.62,15.9),(.42,2.6,15.9),k),44,((-.2,2.4,16.2),2.8))
if __name__=='__main__':
    out=sys.argv[2];os.makedirs(out,exist_ok=True)
    if ',' in sys.argv[3] or len(sys.argv)<5:
        for t in map(float,sys.argv[3].strip(',').split(',')):
            z=time.time();posa(t);S.render.filepath=f'{out}/s{Q}_{t:05.2f}.jpg';bpy.ops.render.render(write_still=True);print('T',Q,t,round(time.time()-z,1),file=sys.stderr)
    else:
        pa,re=int(sys.argv[3]),int(sys.argv[4]);i0=math.ceil(INI[Q]*FPS-1e-6);i1=math.ceil((INI[Q]+DUR[Q])*FPS-1e-6)
        for i in range(i0,i1):
            f=f'{out}/{i:05d}.jpg'
            if i%pa!=re or os.path.exists(f):continue
            posa(i/FPS-INI[Q]);S.render.filepath=f;bpy.ops.render.render(write_still=True)
