"""Le navi veneziane fermano le merci; Salinguerra guida l'assalto. uso: python3 navi.py cartella t1,t2,  |  cartella passo resto"""
import sys
_a=sys.argv;src=open('/home/user/film3/base_sala.py').read().replace('/home/user/film2/figure.pkl','/home/user/film4/figure.pkl');exec(src)
Q=9;FPS=24;INI=14.0;DUR=8.0;L3=lambda a,b,k:[mix(x,y,k) for x,y in zip(a,b)]
legno=pietra('legno',(.10,.045,.022),(.24,.12,.055),3,.6);scuro=pietra('scuro',(.045,.022,.014),(.10,.05,.03),4,.6);vela=semplice('vela',(.93,.87,.74),.9);corda=semplice('corda',(.55,.42,.27),.9);ferro=semplice('ferro',(.62,.65,.70),.35,1);pelle=semplice('pelle',(.80,.60,.47),.55)
def scafo(n,L,W,H,m,alza=1.2,pos=None):
    """scafo con fasciame: sezioni a U, prua e poppa rialzate"""
    e=bpy.data.objects.new(n,None);COL.objects.link(e);N=28;K=15;P=[];F=[]
    f=lambda u:(max(.02,(1-abs(u)**2.6))**.62,alza*abs(u)**3)
    for i in range(N+1):
        u=i/N*2-1;w,a=f(u)
        for j in range(K+1):q=j/K*math.pi;P.append(B(u*L/2,-.35*H+a+H*(1-math.sin(q)**.55)*1.0+0,math.cos(q)*W/2*w))
    for i in range(N):
        for j in range(K):F.append((i*(K+1)+j,i*(K+1)+j+1,(i+1)*(K+1)+j+1,(i+1)*(K+1)+j))
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(p) for p in P],[],F);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));o=bpy.data.objects.new(n,me);COL.objects.link(o);o.parent=e;s_=o.modifiers.new('s','SOLIDIFY');s_.thickness=.09
    for h,r in((0,.09),(-.28,.05),(-.52,.05)):   # corsi di tavole sporgenti
        for sg in(-1,1):
            cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;sp=cu.splines.new('POLY');sp.points.add(N)
            for i in range(N+1):u=i/N*2-1;w,a=f(u);sp.points[i].co=(*B(u*L/2,H*.65+a+h,sg*(W/2*w*(1-.10*(-h)**1.0)+.02)),1)
            c=bpy.data.objects.new('c',cu);COL.objects.link(c);cu.materials.append(scuro);c.parent=e
    d=scatola('pon',(0,H*.12,0),(L*.86,.08,W*.72),legno,.01);d.parent=e
    return e
def palo(a,b,r,m,par):
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=2;sp=cu.splines.new('POLY');sp.points.add(1);sp.points[0].co=(*B(*a),1);sp.points[1].co=(*B(*b),1);cu.use_fill_caps=True;o=bpy.data.objects.new('p',cu);COL.objects.link(o);cu.materials.append(m);o.parent=par;return o
COLM=[(.42,.10,.08),(.55,.44,.26),(.20,.30,.20),(.35,.24,.16),(.60,.56,.46),(.24,.28,.42)]
STM=[semplice('st%d'%i,tuple(v**.5 for v in c),.85) for i,c in enumerate(COLM)]
def uomo(par,x,y,z,ry,seme,lancia=0,remo=0):
    e=bpy.data.objects.new('u',None);COL.objects.link(e);e.parent=par;e.location=B(x,y,z);e.rotation_euler=(0,0,ry);g=[]
    m=STM[int(rnd(seme)*6)];g.append(giro('c',[(0,.30),(.25,.33),(.6,.27),(.95,.25),(1.18,.29),(1.32,.24),(1.42,.11),(1.44,.001)],m,nu=20));g.append(giro('t',[(1.36,.001)]+[(1.62-.23*math.cos(a),.21*math.sin(a)) for a in np.linspace(.2,2.94,10)]+[(1.85,.001)],pelle,nu=20))
    h=giro('ca',[(1.24,.30),(1.34,.25),(1.42,.17)]+[(1.62-.228*math.cos(a),.228*math.sin(a)) for a in np.linspace(.75,2.94,9)]+[(1.85,.001)],STM[int(rnd(seme+2)*6)],nu=22);h.location=(0,.055,0);g.append(h)
    g.append(giro('el',[(1.68,.36),(1.70,.36),(1.74,.24),(1.84,.215),(1.93,.13),(1.96,.001)],ferro,nu=20))
    for s in(-1,1):
        h=(s*.20,.92,.42) if remo else (s*.34,1.0 if s<0 else 1.25,.22);palo((s*.27,1.28,0),h,.085,m,e);k=oro_((0,0,0),.075);k.data.materials.clear();k.data.materials.append(pelle);k.location=B(*h);k.parent=e
    if lancia:palo((.36,.1,.24),(.36,3.0,.20),.022,corda,e);q=giro('pu',[(0,.03),(.12,.055),(.36,.001)],ferro,nu=8);q.location=B(.36,3.0,.20);q.parent=e;r=giro('sc',[(-.03,.001),(-.03,.36),(.02,.38),(.05,.3),(.09,.09),(.13,.001)],STM[int(rnd(seme+4)*6)],nu=24);r.location=B(-.40,.95,.26);r.rotation_euler=(1.45,0,0);r.parent=e
    for o in g:o.parent=e
    return e
def nave(x,z,ry,seme):
    e=scafo('nave',15,3.5,1.9,legno,1.9);e.location=B(x,0,z);e.rotation_euler=(0,0,ry);palo((1.2,.2,0),(1.2,11,0),.15,scuro,e)
    a=(5.4,5.6,.3);b=(-3.6,12.2,.3);palo(a,b,.10,scuro,e)
    # vela raccolta sull'antenna, legata a tratti
    n=60;P=[];F=[]
    for i in range(n+1):
        k=i/n;r=.13+.17*math.sin(math.pi*k)**.6*(.72+.28*abs(math.sin(k*math.pi*9)));c=[mix(p,q,k) for p,q in zip(a,b)];c[1]-=.30
        for j in range(10):t=j/10*6.283;P.append(tuple(B(c[0]+.55*r*math.cos(t),c[1]+.8*r*math.cos(t),c[2]+r*math.sin(t))))
    F=[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(n) for j in range(10)];me=bpy.data.meshes.new('v');me.from_pydata(P,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(vela);o=bpy.data.objects.new('v',me);COL.objects.link(o);o.parent=e
    for q in((6.8,2.6,0),(-6.9,2.6,0),(3,1.4,1.6),(-1,1.4,1.6)):palo((1.2,10.6,0),q,.022,corda,e)
    for i in range(9):  # remi e scudi sul bordo
        for s in(-1,1):palo((-4.2+i*1.0,1.25,s*1.45),(-4.7+i*1.0,-.25,s*3.7),.045,corda,e)
        for s in(-1,1):
            r=giro('sc',[(-.03,.001),(-.03,.33),(.02,.35),(.06,.2),(.11,.001)],STM[(i*2+seme)%6],nu=22);r.location=B(-4.6+i*1.0,1.28,s*1.86);r.rotation_euler=(-s*math.pi/2 if s<0 else math.pi/2,0,0);r.parent=e
    for i in range(6):uomo(e,-5+i*1.9,.35,.9 if i%2 else .5,rnd(i+seme)*.8-.4,i+seme*7,lancia=1)
    return e
def barca(carico=0,seme=0):
    e=scafo('barca',6.4,1.9,1.0,legno,.8)
    if carico:
        for i in range(9):
            o=giro('sa',[(0,.001),(.02,.30),(.25,.40),(.5,.34),(.62,.12),(.66,.10),(.74,.16),(.70,.001)],[corda,vela,STM[1]][i%3],nu=18);o.location=B(-1.7+(i%5)*.75,.1+(.5 if i>4 else 0),(.3 if i%2 else -.3));o.parent=e
        uomo(e,2.3,.1,0,-1.57,seme);return e
    for i in range(3):
        for s in(-1,1):
            uomo(e,-2.0+i*1.15,.05,s*.42,-math.pi/2,seme+i*2+s,remo=1);q=bpy.data.objects.new('rm',None);COL.objects.link(q);q.parent=e;q.location=B(-1.5+i*1.15,1.0,s*.8);palo((0,.22,-s*.5),(0,-1.05,s*1.75),.04,corda,q);pp=palo((0,-.85,s*1.45),(0,-1.2,s*2.0),.10,scuro,q);pp.scale=(1,1,1)
    return e
# acqua del Po
m,N,L,b=nodi('acqua');b.inputs['Base Color'].default_value=(.035,.065,.055,1);b.inputs['Roughness'].default_value=.10;b.inputs['Specular IOR Level'].default_value=.7;g=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1.5,1);L.new(g.outputs['Object'],mp.inputs[0]);bu=None;ONDA=[]
for sc,fo,di in((.9,.35,.35),(3.2,.22,.08)):
    t=N.new('ShaderNodeTexNoise');t.noise_dimensions='4D';t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=3;L.new(mp.outputs[0],t.inputs['Vector']);k=N.new('ShaderNodeBump');k.inputs['Strength'].default_value=fo;k.inputs['Distance'].default_value=di;L.new(t.outputs[0],k.inputs['Height'])
    if bu:L.new(bu.outputs[0],k.inputs['Normal'])
    bu=k;ONDA.append(t)
L.new(bu.outputs[0],b.inputs['Normal']);scatola('acq',(0,-.05,0),(260,.1,260),m,0)
# riva lontana: argine, alberi, canne
erba=pietra('erba',(.06,.09,.03),(.14,.16,.055),.6,.95);foglie=[pietra('fo%d'%i,c,tuple(v*1.8 for v in c),2.2,.95) for i,c in enumerate([(.045,.085,.03),(.07,.09,.028),(.055,.075,.04)])]
telo('riva',lambda u,v:(-75+150*u,-.3+1.5*sm(0,.25,v)+.25*math.sin(u*40)*sm(0,.3,v),-20-1.6*math.sin(u*17)-24*v),erba,90,12)
for i in range(46):
    x=-52+i*2.3+2*rnd(i);z=-24-12*rnd(i*3);h=2.6+3.0*rnd(i*5);e=bpy.data.objects.new('al',None);COL.objects.link(e);palo((x,.6,z),(x,1+h*.5,z),.16,scuro,e)
    for j in range(4):
        me=bpy.data.meshes.new('ch');q=bmesh.new();bmesh.ops.create_icosphere(q,subdivisions=3,radius=1)
        for v in q.verts:v.co*=1+.16*math.sin(v.co.x*7+i)+.14*math.sin(v.co.y*8+j)+.12*math.sin(v.co.z*9+i*j)
        q.to_mesh(me);q.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(foglie[(i+j)%3]);o=bpy.data.objects.new('ch',me);COL.objects.link(o);r=.9+.7*rnd(i*7+j);o.location=B(x+(rnd(i+j*3)-.5)*1.8,1+h*(.55+.16*j),z+(rnd(i*2+j)-.5)*1.4);o.scale=(r*1.1,r*1.1,r)
A={};A['n']=[nave(-9,-9,.10,1),nave(6.5,-10.5,-.08,2),nave(21,-9.5,.06,3)]
A['m']=[barca(1,5),barca(1,9)];A['b']=[barca(0,11),barca(0,23),barca(0,37),barca(0,41)]
sal=Pup('salinguerra',.82);fiac=[]
fu=emette('fuoco',(1,.24,.025),2.0)
for i,e in enumerate(A['b']):palo((2.55,.3,.42),(2.75,2.5,.55),.035,scuro,e);f=giro('fi',[(0,.03),(.12,.13),(.28,.11),(.48,.04),(.62,.001)],fu,nu=14);f.parent=e;f.location=B(2.76,2.5,.555);fiac.append(f)
# foschia: veli sottili fra i piani
for z,a in((-13.5,.10),(-19,.20),(-30,.25)):
    m,N,L,b=nodi('fos%d'%z);N.remove(b);tr=N.new('ShaderNodeBsdfTransparent');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(.95,.70,.52,1);em.inputs[1].default_value=.75;mx=N.new('ShaderNodeMixShader');g=N.new('ShaderNodeTexCoord');s_=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Generated'],s_.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=1;r.inputs[3].default_value=a;r.inputs[4].default_value=0;L.new(s_.outputs[2],r.inputs[0]);L.new(r.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],[n for n in N if n.type=='OUTPUT_MATERIAL'][0].inputs[0]);o=telo('fos',lambda u,v,z=z:(-90+180*u,9*v,z),m,2,2);o.visible_shadow=False
# cielo dell'alba
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;bg=N['Background'];g=N.new('ShaderNodeTexCoord');s_=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Generated'],s_.inputs[0]);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.0;cr.color_ramp.elements[0].color=(1.0,.62,.36,1);cr.color_ramp.elements[1].position=.55;cr.color_ramp.elements[1].color=(.16,.27,.50,1);q=cr.color_ramp.elements.new(.16);q.color=(.86,.60,.50,1);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.4;t.inputs['Detail'].default_value=5;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,5);L.new(g.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=-.30;L.new(t.outputs[0],ad.inputs[0]);ad2=N.new('ShaderNodeMath');ad2.operation='ADD';ad2.inputs[1].default_value=.15;L.new(s_.outputs[2],ad2.inputs[0]);L.new(ad2.outputs[0],ad.inputs[2]);L.new(ad.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85
luce('SUN',(0,0,0),4.2,.05,(1,.74,.48),Vector((.62,.30,-.34)))
ciclo(8,(1280,720));S.view_settings.exposure=.05;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=94;S.cycles.max_bounces=5;S.cycles.transparent_max_bounces=6;S.cycles.sample_clamp_indirect=3
def dond(e,x,z,ry,t,s,k=1):e.location=B(x,.05*k*math.sin(t*1.5+s),z);e.rotation_euler=(.025*k*math.sin(t*1.2+s),.018*k*math.sin(t*1.6+s*2),ry)
def posa(t):
    for o in ONDA:o.inputs['W'].default_value=t*.35
    for i,(e,x,z,r) in enumerate(zip(A['n'],(-9,6.5,21),(-9,-10.5,-9.5),(.10,-.08,.06))):dond(e,x,z,r,t,i*2,.7)
    due=t>=3.8;u=t-3.8
    # le barche con le merci, ferme davanti alle navi
    for i,(e,x,z,r) in enumerate(zip(A['m'],(-3.2,6.0),(-1.6,.6),(1.25,1.8))):dond(e,x if not due else 60,z-.25*sm(0,2,t),r,t,i*3+1)
    for i,(e,x,z) in enumerate(zip(A['b'],(-1.0,-7.2,5.8,-13),(5.4,2.6,1.4,6.0))):
        if due:dond(e,x+.25*u,z-1.35*u,1.50+.05*i,t,i*1.7);
        else:e.location=(200,0,0)
        fl=fiac[i];fl.scale=(1+.15*math.sin(t*23+i),1+.15*math.sin(t*19+i),1+.25*math.sin(t*17+i*2))
        for c in e.children:
            if c.name[0]=='u':c.rotation_euler[0]=.22*math.sin(t*3.2)
            if c.name[:2]=='rm':c.rotation_euler=(0,0,.42*math.sin(t*3.2+1.2)*(1 if c.location.y<0 else -1))
    if due:
        x,z=-1.0+.25*u,5.4-1.35*u;sal.posa(x+.12,.72+.05*math.sin(t*1.5),z-1.55,math.pi-.10,t*1.6,.3,roll=.03*math.sin(t*1.2));k=sm(.7,1.4,u);sal.g('braccio_s',-1.9*k,0,-.10*k);sal.g('testa',-.05*k,0,.35*sm(2.2,3.0,u)*0)
        k=sm(0,4.2,u);camera(B(*L3((5.6,2.7,8.6),(5.0,2.6,4.6),k)),B(*L3((-1.2,2.3,2.4),(-.5,2.5,-2.6),k)),29)
    else:sal.posa(200,0,0);k=sm(0,3.8,t);camera(B(*L3((-8.5,3.6,14),(-3.6,3.9,12.5),k)),B(*L3((0,2.6,-6),(2.2,2.7,-7),k)),30)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    if ',' in sys.argv[2]:
        for t in map(float,sys.argv[2].strip(',').split(',')):z=time.time();posa(t);S.render.filepath=f'{out}/n{t:05.2f}.jpg';bpy.ops.render.render(write_still=True);print('T',t,round(time.time()-z,1),file=sys.stderr)
    else:
        pa,re=int(sys.argv[2]),int(sys.argv[3])
        for i in range(round(INI*FPS),round((INI+DUR)*FPS)):
            f=f'{out}/{i:05d}.jpg'
            if i%pa!=re or os.path.exists(f):continue
            posa(i/FPS-INI);S.render.filepath=f;bpy.ops.render.render(write_still=True)
