"""Le due scene vere del ponte 1-1/1-2 in Blender. uso: python3 bottega.py scena cartella t1,t2,  |  scena cartella passo resto"""
exec(open('/home/user/film3/base_sala.py').read())
Q=int(sys.argv[1]);A={}
legno=pietra('legno',(.13,.055,.025),(.26,.12,.055),4,.5);marmo=pietra('marmo',(.50,.45,.38),(.70,.66,.58),1.2,.35);muro=pietra('muro',(.50,.25,.16),(.62,.34,.22),1.1,.85);pav=pietra('pav',(.48,.38,.30),(.62,.52,.42),1.5,.6);oro=semplice('oro2',(.95,.70,.22),.24,1)
COLS=[(.42,.03,.05),(.02,.06,.27),(.02,.17,.12),(.62,.36,.05),(.24,.05,.22),(.55,.13,.03),(.66,.60,.48)]
PAN=[stoffa('pan'+str(i),c,(2,1.2),tuple(min(1,v*1.5+.12) for v in c)) for i,c in enumerate(COLS)]
def rotolo(c,L,r,m,ry=0,rz=0):
    n=26;P=[];F=[];N=14
    for j in range(N+1):
        x=(j/N-.5)*L
        for i in range(n):a=i/n*6.283;q=r*(1+.025*math.sin(a*3+j));P.append((x,q*math.cos(a),q*math.sin(a)))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(N) for i in range(n)];k=len(P)
    for s in(-1,1):
        P.append((s*L*.5+s*.01,0,0));b=0 if s<0 else N*n;F+=[(b+i,b+(i+1)%n,k+(s>0)) for i in range(n)]
    me=bpy.data.meshes.new('rot');me.from_pydata(P,[],F);l=me.uv_layers.new(name='UVMap')
    for pl in me.polygons:
        for li in pl.loop_indices:v=me.vertices[me.loops[li].vertex_index].co;l.data[li].uv=(v.x/L*1.0+.5,(math.atan2(v.z,v.y)/6.283+.5)*.8)
    me.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in me.polygons]);me.materials.append(m);o=bpy.data.objects.new('rot',me);COL.objects.link(o);o.location=B(*c);o.rotation_euler=(0,rz,ry);return o
def moneta(c,r=.13,m=None):return giro('mon',[(0,.001),(0,r*.96),(.01,r),(.026,r),(.034,r*.95),(.034,r*.84),(.027,r*.80),(.027,r*.5),(.034,r*.42),(.034,.001)],m or oro,c,32)
if Q==0:
    scatola('p',(0,-.1,16),(34,.2,26),pav,0);scatola('mu',(0,4,8.6),(30,9,.4),muro,0)
    # scaffali con le pezze, dietro i merciai
    for y in(1.5,2.75,4.0):scatola('sc',(0,y,9.5),(12.14,.12,1.3),legno,.02)
    for x in np.arange(-6,6.1,2.4):scatola('sm',(x,2.72,9.5),(.14,2.5,1.3),legno,.02)
    for r_,y in enumerate((1.56,2.81,4.06)):
        for i in range(20):
            x=-5.6+i*.58
            if abs((x+6)%2.4-1.2)>.95:continue
            h=.20+.05*rnd(i+r_*9);rotolo((x,y+h,9.7),1.15,h,PAN[int(rnd(i*3+r_*5)*7)],math.pi/2+.05*(rnd(i)-.5))
    # portico: colonne di marmo e volte
    base=[(0,.52),(.22,.52),(.25,.42),(.36,.47),(.45,.38),(.6,.32)];co=giro('col',base+[(y,.32-.03*((y-.6)/3.2)) for y in np.linspace(.7,3.8,7)]+[(3.86,.34),(3.92,.34),(3.95,.30)],marmo,(-6.6,0,16.4));ca=giro('cap',[(3.95,.30),(4.05,.36),(4.2,.34),(4.4,.46),(4.52,.6),(4.55,.62),(4.72,.62),(4.72,.001)],marmo,(-6.6,0,16.4))
    for x in(-2.2,2.2,6.6):copia(co,(x,0,16.4));copia(ca,(x,0,16.4))
    cu=bpy.data.curves.new('ar','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.42;cu.bevel_depth=.04;P=[(-11,9),(-11,4.7)]
    for k in range(-2,3):
        c=k*4.4;P+=[(c-2.2+.36,4.7)]+[(c-1.84*math.cos(a),4.7+1.84*math.sin(a)) for a in np.linspace(.08,math.pi-.08,20)]+[(c+1.84,4.7)]
    P+=[(11,4.7),(11,9)];s_=cu.splines.new('POLY');s_.points.add(len(P)-1);[setattr(q,'co',(*p,0,1)) for q,p in zip(s_.points,P)];s_.use_cyclic_u=True;o=bpy.data.objects.new('ar',cu);COL.objects.link(o);cu.materials.append(muro);o.location=B(0,0,16.4);o.rotation_euler=(math.pi/2,0,0)
    # banco
    scatola('ban',(0,.62,13.6),(7.6,1.24,1.3),legno,.03);scatola('bt',(0,1.28,13.6),(7.9,.12,1.6),legno,.04);telo('dr',lambda u,v:(-3.0+1.5*u+.05*math.sin(v*9),1.36 if v<.42 else 1.36-(v-.42)*1.9,(12.95+1.5*v/.42 if v<.42 else 14.45+.04*math.sin(u*25)*(v-.42)*2)),PAN[0],50,40)
    for i,(x,z,c,ry) in enumerate([(-1.0,13.5,1,.1),(-1.0,13.95,2,-.08),(2.55,13.4,3,.1),(2.65,13.85,4,0),(2.6,13.62,5,.05)]):rotolo((x,1.36+.19+(.33 if i==4 else 0),z),1.15,.19,PAN[c],ry)
    for i,x in enumerate((-4.4,-3.75,3.7,4.35)):telo('ap',lambda u,v,x=x,i=i:(x-.28+.56*u,4.95-2.0*v,15.7+.08*math.sin(u*9+i)*v),PAN[(i*3+1)%7],20,24)
    scatola('asta',(0,4.97,15.7),(13,.07,.07),legno,.02)
    A['m']=[(Pup('corte0',1.0),-1.95,12.25,.15),(Pup('corte3',1.03),.0,12.2,.0),(Pup('corte1',.99),1.9,12.3,-.2)]
    A['mon']=[(moneta((-.22+.34*(i//6),1.345+.036*(i%6),13.95+.05*(i//6%2)),.125),i) for i in range(24)]
    e=bpy.data.objects.new('ce',None);COL.objects.link(e)
    giro('ciot',[(0,.001),(0,.18),(.03,.2),(.1,.3),(.16,.36),(.17,.34),(.1,.27),(.05,.001)],legno,(1.18,1.34,13.75),32)
    luce('SUN',(0,0,0),6.5,.03,(1,.82,.58),Vector((.42,.62,-.62)));luce('AREA',B(0,4.5,15.2),110,4,(1,.86,.70),B(0,1.8,12));luce('AREA',B(-6,5,21),260,4,(.70,.82,1),B(0,1.6,13));mondo((.45,.55,.75),.55)
else:
    scatola('ban',(2.2,.55,15),(16,.2,8),legno,.03);scatola('mu',(1,4,9),(34,12,.4),muro,0)
    for i in range(12):rotolo((-3.2+i*.78,1.05+.0*(i%2),12.2+.2*(i%3)),1.6,.36,PAN[(i*3)%7],math.pi/2+.1*(rnd(i)-.5))
    for i in range(11):rotolo((-2.8+i*.78,1.68,12.3),1.6,.34,PAN[(i*5+2)%7],math.pi/2+.1*(rnd(i)-.5))
    # lo staio di marmo
    giro('staio',[(.65,.001),(.65,.80),(.70,.86),(.80,.86),(.84,.82),(1.75,.90),(1.80,.96),(1.92,.96),(1.96,.92),(1.96,.80),(1.90,.77),(.8,.70),(.8,.001)],marmo,(0,0,16),72)
    gr=semplice('grano',(.80,.50,.15),.5);gr2=semplice('grano2',(.90,.64,.26),.5);gr3=semplice('grano3',(.66,.36,.09),.55)
    MG=[]
    for m in(gr,gr2,gr3):
        me=bpy.data.meshes.new('chi');b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=8,v_segments=6,radius=1);bmesh.ops.scale(b,vec=(.022,.022,.044),verts=b.verts);b.to_mesh(me);b.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);MG.append(me)
    A['mu']=bpy.data.objects.new('mucchio',None);COL.objects.link(A['mu']);R=.765
    alt=lambda r:.30*max(0,1-(r/R))**1.05
    md=giro('mucc',[(-.6,R)]+[(alt(r)-.02,max(.001,r)) for r in np.linspace(R,0,14)],gr,(0,0,0),48);md.parent=A['mu'];md.location=(0,0,0)
    for i in range(4200):
        r=R*math.sqrt((i+.5)/4200);a=i*2.39996;o=bpy.data.objects.new('c',MG[i%3]);COL.objects.link(o);o.parent=A['mu'];o.location=(r*math.cos(a),r*math.sin(a),alt(r)+.012*rnd(i));o.rotation_euler=(1.1+.9*rnd(i*3),0,6.28*rnd(i*7))
    A['g']=[]
    for i in range(900):o=bpy.data.objects.new('f',MG[i%3]);COL.objects.link(o);A['g'].append(o)
    for i in range(46):
        a=rnd(i)*6.28;r=1.0+.9*rnd(i*3)**2;o=bpy.data.objects.new('t',MG[i%3]);COL.objects.link(o);o.location=B(r*math.cos(a),.67,16+abs(r*math.sin(a)));o.rotation_euler=(1.57,0,rnd(i*5)*6)
    A['mon']=[(moneta((3.55+.46*i,.65,16.35),.20),i) for i in range(6)];A['ap']=[]
    scatola('tav',(4.75,.665,16.35),(3.5,.03,.95),stoffa('pt',(.012,.07,.05),(3,1),(.05,.16,.11)),.01)
    # una borsa di pelle, da cui vengono le monete
    giro('borsa',[(0,.001),(0,.30),(.06,.42),(.22,.46),(.40,.36),(.52,.17),(.56,.15),(.62,.24),(.66,.27),(.60,.16),(.56,.001)],semplice('cuoio',(.22,.08,.03),.6),(5.9,.65,15.0),40);giro('lac',[(.50,.19),(.53,.205),(.56,.19)],semplice('lac',(.5,.05,.05),.7),(5.9,.65,15.0),30)
    for i in range(7):q=moneta((4.0+rnd(i)*1.0,.66+.035*(i%3),15.15+rnd(i*3)*.3),.19);q.rotation_euler=(.12*(i%3),.1*(i%2),0)
    luce('SUN',(0,0,0),5.5,.04,(1,.80,.55),Vector((.55,.50,-.70)));luce('AREA',B(-3,5,20),170,3,(.75,.85,1),B(1,1,16));luce('AREA',B(6,4.5,13),90,2,(1,.75,.5),B(3,1,16));mondo((.45,.50,.65),.5)
ciclo(7,(1280,720));S.view_settings.exposure=.02;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=94;S.cycles.max_bounces=3;S.cycles.sample_clamp_indirect=3;S.cycles.use_fast_gi=False
def cam(a,l,f,dof=None):
    c=camera(B(*a),B(*l),f)
    if dof:c.data.dof.use_dof=True;c.data.dof.aperture_fstop=dof[1];c.data.dof.focus_distance=(B(*a)-B(*dof[0])).length
L3=lambda a,b,k:[mix(x,y,k) for x,y in zip(a,b)]
def occh(t,s=0):return max(0,1-abs(((t+s*1.7)%3.4)-.12)/.13)
def posa(t):
    if Q==0:
        for i,(q,x,z,ry) in enumerate(A['m']):q.posa(x,.05,z,ry+.05*math.sin(t*.8+i),t*1.3+i*2,.16,roll=.012*math.sin(t*1.1+i));q.occhi(0,-.10,occh(t,i))
        a,b,c=[m[0] for m in A['m']];w=math.sin(t*2.1)
        a.g('testa',.16,0,.18*sm(3,3.8,t)*2);a.g('braccio_s',-.16-.07*w,0,-.10);a.g('braccio_d',-.16+.07*w,0,.10)
        ci=(t%1.15)/1.15;p=math.sin(math.pi*ci);b.g('testa',.24-.03*p,0,-.12+.05*w);b.g('braccio_d',-.12-.42*p,0,.16);b.g('braccio_s',-.08,0,-.06)
        c.g('testa',.10,0,-.22+.10*math.sin(t*.9));c.g('braccio_s',-.20-.08*math.sin(t*1.7),0,-.08);c.g('braccio_d',-.14,0,.08)
        for o,i in A['mon']:o.hide_render=i>=9+int(t/1.15+.5)*2
        k=sm(0,7,t);cam(L3((.5,3.2,23.0),(.4,2.65,19.0),k),L3((.4,2.75,12.6),(.35,2.0,13),k),40,((.4,2,12.8),2.5))
    else:
        lv=mix(1.36,1.74,min(1,(t+.5)/6.0));A['mu'].location=B(0,lv,16);ce=lv+.27
        for i,o in enumerate(A['g']):
            f=((t*1.45+i/900*1.0+rnd(i)*.01)%1.0);y=4.6-4.9*(f*.80+.02)**1.6*1.0;o.hide_render=y<ce or t>5.2+f*.2
            sp=.05+.05*f;o.location=B(sp*(rnd(i*3)-.5)*2+.015*math.sin(t*5+f*6),y,16+sp*(rnd(i*7)-.5)*2);o.rotation_euler=(rnd(i)*.7+f*3,f*4,rnd(i*5)*6)
        for o,i in A['mon']:
            q=t-(5.0+i*.62);o.hide_render=q<0;h=max(0,1.9-9*q*q) if q<.46 else .10*max(0,math.sin(min(1,(q-.46)/.16)*math.pi));o.location=B(3.55+.46*i,.685+h,16.35);o.rotation_euler=(.5*h,.3*h,0)
        k=sm(4.0,5.1,t);d=sm(0,4.2,t);cam(L3(L3((-1.4,4.1,19.6),(-.7,3.7,19.0),d),(4.2+.25*sm(5,9.4,t),2.75,19.6-.4*sm(5,9.4,t)),k),L3((.1,1.75,16),(4.7,.85,16.2),k),38,(L3((0,1.8,16),(4.7,.7,16.3),k),2.6))
if __name__=='__main__':
    out=sys.argv[2];os.makedirs(out,exist_ok=True)
    if ',' in sys.argv[3]:
        for t in map(float,sys.argv[3].strip(',').split(',')):z=time.time();posa(t);S.render.filepath=f'{out}/b{Q}_{t:05.2f}.jpg';bpy.ops.render.render(write_still=True);print('T',Q,t,round(time.time()-z,1),file=sys.stderr)
    else: # fotogrammi a 24 pose, saltando quelli già fatti a 12
        pa,re=int(sys.argv[3]),int(sys.argv[4]);L=[i for i in range(749,974) if i%2]
        for i in L[re::pa]:
            f=f'{out}/{i:05d}.jpg'
            if os.path.exists(f):continue
            posa(i/24-INI[Q]);S.render.filepath=f;bpy.ops.render.render(write_still=True)
