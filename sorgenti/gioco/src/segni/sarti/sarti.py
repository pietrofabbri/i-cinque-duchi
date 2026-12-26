# Ercole Sarti disegnato, con i gesti ricalcati fotogramma per fotogramma dai filmati (vedi FONTI.md)
import cv2,json,sys,numpy as np,skia
from scipy.ndimage import gaussian_filter1d as gf
P=json.load(open('punti.json'));N=520;SS=2;W=N*SS
INK=skia.Color(24,24,38);C=lambda h:skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16))
PELLE='#f0b894';OMBRA='#d98f6c';VESTE='#1f5a5e';VESTE2='#164347';BIANCO='#ffffff';CAP='#4a2c22';FONDO='#cfe0ee'
def path(pts,close=True,t=.5):
    # curva morbida che passa per i punti
    p=np.array(pts,float);n=len(p);q=skia.Path();q.moveTo(*p[0])
    for i in range(n if close else n-1):
        a,b,c,d=(p[(i-1)%n],p[i],p[(i+1)%n],p[(i+2)%n]) if close else (p[max(i-1,0)],p[i],p[i+1],p[min(i+2,n-1)])
        q.cubicTo(*(b+(c-a)*t/3),*(c-(d-b)*t/3),*c)
    if close:q.close()
    return q
def fila(cv,p,c):cv.drawPath(p,skia.Paint(AntiAlias=True,Color=C(c)))
def riga(cv,p,w=3.2,c=INK):cv.drawPath(p,skia.Paint(AntiAlias=True,Color=c,Style=skia.Paint.kStroke_Style,StrokeWidth=w*SS,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def forma(cv,p,c,w=3.2):fila(cv,p,c);riga(cv,p,w)
def manica(cv,a,b,ra,rb,c):
    d=b-a;d=d/(np.linalg.norm(d)+1e-6);n=np.array([-d[1],d[0]])
    forma(cv,path([a-d*ra*.95,a+n*ra*.9-d*ra*.2,(a+b)/2+n*(ra+rb)/2*1.05,b+n*rb,b+d*rb*.35,b-n*rb,(a+b)/2-n*(ra+rb)/2*1.05,a-n*ra*.9-d*ra*.2],t=.85),c)
    for k in (.3,.55,.8):  # pieghe della stoffa
        m=a+(b-a)*k;r=ra+(rb-ra)*k;riga(cv,path([m-n*r*.92,m-n*r*.45+d*r*.22,m-n*r*.12+d*r*.18],False),1.7)
def fai(k):
    R=P[k];n=len(R);PO=np.array([[q[:2] for q in r['pose']] for r in R]);FA=np.array([r['face'] for r in R])
    PM=max([np.median([np.linalg.norm(np.array(H)[0,:2]-np.array(H)[9,:2]) for q in R for H in q['hands']]),1])
    if k=='libro':  # fotogrammi mossi: i punti della mano si ricavano da quelli nitidi vicini, spostati dove la posa vede la mano
        lat=lambda i,l:np.array(sorted(R[i]['hands'],key=lambda H:H[0][0])[l])[:,:2];cen=lambda i,l:PO[i][[18,20,22] if l==0 else [17,19,21]].mean(0)
        for i in(0,2,3,4):
            w=np.clip((i-1)/4,0,1);R[i]['hands']=[((1-w)*(lat(1,l)-cen(1,l))+w*(lat(5,l)-cen(5,l))+cen(i,l)).tolist() for l in(0,1)]
    PO=gf(PO,.6,axis=0,mode='nearest');sh=np.median(np.linalg.norm(PO[:,11]-PO[:,12],axis=1));s=205/sh*SS;mid=np.median((PO[:,11]+PO[:,12])/2,axis=0)
    off=np.array([W/2,W*.53])-mid*s;T=lambda q:np.asarray(q)*s+off;out=[]
    for i,r in enumerate(R):
        im=cv2.imread(f'{k}_{i:02d}.png');M=np.float32([[s,0,off[0]],[0,s,off[1]]]);big=cv2.warpAffine(im,M,(W,W),flags=cv2.INTER_CUBIC,borderValue=(60,155,50))
        po=T(PO[i]);fa=T(FA[i]);U=sh*s/168  # unità: 1 = un punto della figura finale ×SS
        # --- maschera delle mani: dove il filmato mostra pelle, vicino ai punti della mano
        b,g,rr=[big[...,j].astype(np.int16) for j in range(3)];luce=np.maximum(np.maximum(b,g),rr);pelle=(rr>b+8)&(rr>g-6)&(luce>70)&~((g>rr+15)&(g>b+15))
        zona=np.zeros((W,W),np.uint8);volto=np.zeros((W,W),np.uint8);cv2.fillConvexPoly(volto,cv2.convexHull(fa.astype(np.int32)),1);volto=cv2.dilate(volto,np.ones((int(10*U),)*2,np.uint8))
        nonv=np.zeros((W,W),np.uint8)
        for (w,o) in ((15,(17,19,21)),(16,(18,20,22))):
            if po[w][1]>W*1.02:continue
            c=po[list(o)].mean(0);v=c-po[w];v/=np.linalg.norm(v)+1e-6;tmp=np.zeros((W,W),np.uint8);cv2.circle(tmp,tuple(int(x) for x in c+v*14*U),int(56*U),1,-1)
            yy,xx=np.mgrid[0:W,0:W];tmp[(xx-po[w][0])*v[0]+(yy-po[w][1])*v[1]<-6*U]=0;nonv|=tmp
        nonv&=(1-volto)
        # collo e scollatura non sono mani
        cl=np.zeros((W,W),np.uint8);ch=fa[152];cv2.ellipse(cl,(int(ch[0]),int(ch[1]+16*U)),(int(34*U),int(34*U)),0,0,360,1,-1);nonv&=1-cl
        if k=='soldi':  # qui la mano e' molto piu' chiara del collo: basta la luce, e le punte delle dita restano intere
            c=po[[18,20,22]].mean(0);dito=np.zeros((W,W),np.uint8);cv2.ellipse(dito,(int(c[0]),int(c[1]-20*U)),(int(62*U),int(84*U)),0,0,360,1,-1);sog=149
            fv=np.zeros((W,W),np.uint8);cv2.fillConvexPoly(fv,cv2.convexHull(fa.astype(np.int32)),1);fv=cv2.dilate(fv,np.ones((int(9*U),)*2,np.uint8));q_=dito&(cv2.cvtColor(big,cv2.COLOR_BGR2GRAY)>sog).astype(np.uint8)&(1-fv);nonv|=cv2.dilate(cv2.morphologyEx(q_,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),np.ones((int(3*U),)*2,np.uint8))
        LAT=[(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),(5,9),(9,10),(10,11),(11,12),(9,13),(13,14),(14,15),(15,16),(13,17),(17,18),(18,19),(19,20),(0,17)]
        for H in r['hands']:
            h=T(np.array(H)[:,:2]);
            if h[0][1]>W*1.02:continue
            t=PM*s*.125+2*U
            for a,bb in LAT:cv2.line(zona,tuple(int(x) for x in h[a]),tuple(int(x) for x in h[bb]),1,int(t*2*(1.25 if bb in(1,2,5,9,13,17) else .92 if bb in(4,8,12,16,20) else 1.05)))
            cv2.fillPoly(zona,[h[[0,1,5,9,13,17]].astype(np.int32)],1)
        if k=='libro' and i in(3,4):zona[:int(fa[152][1]-(3 if i==3 else 1)*U)]=0  # le punte arrivano al mento
        yy,xx=np.mgrid[0:W,0:W]
        for go,w in((13,15),(14,16)):  # oltre il polso comincia la manica
            v=po[go]-po[w];v/=np.linalg.norm(v)+1e-6;taglio=((xx-po[w][0])*v[0]+(yy-po[w][1])*v[1]>3*U)&(np.hypot(xx-po[w][0],yy-po[w][1])<60*U);zona[taglio]=0;nonv[taglio]=0
        if k=='soldi':
            h=T(np.array(min(r['hands'],key=lambda H:H[0][1]))[:,:2]);v=h[0]-h[9];v/=np.linalg.norm(v)
            taglio=(xx-h[0][0])*v[0]+(yy-h[0][1])*v[1]>-2*U;taglio&=np.hypot(xx-h[0][0],yy-h[0][1])<70*U;zona[taglio]=0;nonv[taglio]=0;po[16]=h[0]
        m=((zona|nonv)&pelle).astype(np.uint8)
        e=int(3*U)|1;K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e,e));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*e+1,)*2))
        nl,lab,st,_=cv2.connectedComponentsWithStats(m);
        for j in range(1,nl):
            if st[j,4]<420*U*U:m[lab==j]=0
        co,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE) if 0 else (cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0],0);hi=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[1]
        for j,cc in enumerate(co):
            if hi[0][j][3]>=0 and cv2.contourArea(cc)<170*U*U:cv2.drawContours(m,[cc],-1,1,-1)
        mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.9*U);m=(mm>.5).astype(np.uint8)
        # --- figura
        sf=np.zeros((W,W,4),np.uint8);S=skia.Surface(sf);cv=S.getCanvas();cv.clear(C(FONDO));u=U
        cv.drawRect(skia.Rect(0,0,W,W),skia.Paint(Color=C(FONDO)))
        fila(cv,path([(W*.02,W*.16),(W*.2,W*.13),(W*.2,W*.62),(W*.02,W*.6)],t=.02),'#b5cbe0');fila(cv,path([(W*.045,W*.2),(W*.178,W*.175),(W*.178,W*.575),(W*.045,W*.56)],t=.02),'#dfeaf4')
        cv.drawRect(skia.Rect(0,W*.88,W,W),skia.Paint(Color=C('#b5cbe0')))
        sD,sS=po[12],po[11];chin=fa[152];top=fa[10];up=(top-chin);H_=np.linalg.norm(up);up/=H_;dx=np.array([-up[1],up[0]]);fw=np.linalg.norm(fa[454]-fa[234])
        F=lambda x,y:chin+dx*x*fw+up*y*H_
        # capelli dietro
        forma(cv,path([F(-.74,-.06),F(-.66,.1),F(-.8,.28),F(-.7,.5),F(-.76,.74),F(-.62,1.02),F(-.33,1.3),F(.05,1.36),F(.42,1.27),F(.66,1.0),F(.76,.74),F(.7,.5),F(.8,.28),F(.66,.1),F(.74,-.06),F(.5,-.14),F(.3,.02),F(-.3,.02),F(-.5,-.14)],t=1),CAP)
        # busto
        c0=(sD+sS)/2;q=lambda x,y:c0+np.array([x,y])*u
        forma(cv,path([q(-30,-32),q(-64,-20),q(-90,-2),q(-98,50),q(-88,150),q(-92,300),q(92,300),q(88,150),q(98,50),q(90,-2),q(64,-20),q(30,-32)],t=1),VESTE)
        riga(cv,path([q(0,20),q(1,150),q(0,300)],False),2.2)
        for y in range(40,300,26):cv.drawCircle(*q(7,y),4*u,skia.Paint(AntiAlias=True,Color=C('#e8b93c')));cv.drawCircle(*q(7,y),4*u,skia.Paint(AntiAlias=True,Color=INK,Style=skia.Paint.kStroke_Style,StrokeWidth=1.6*SS))
        for x in (-62,-44,48,66):riga(cv,path([q(x,30),q(x*.93,110),q(x*.9,220)],False),1.6,C('#0f3336'))
        # collo e colletto
        forma(cv,path([F(-.27,.2),F(-.28,-.18),q(-26,-14),q(26,-14),F(.28,-.18),F(.27,.2)],t=.4),OMBRA)
        forma(cv,path([q(-31,-38),q(-60,-20),q(-82,4),q(-58,26),q(-26,30),q(-4,4),q(0,-10),q(-14,-22)],t=.7),BIANCO,2.8)
        forma(cv,path([q(31,-38),q(60,-20),q(82,4),q(58,26),q(26,30),q(4,4),q(0,-10),q(14,-22)],t=.7),BIANCO,2.8)
        for sg in(-1,1):
            for x,y in((74,6),(62,16),(50,22),(38,24),(26,23)):cv.drawCircle(*q(sg*x,y-4),2.1*u,skia.Paint(AntiAlias=True,Color=INK))
        # testa: posizione, inclinazione, bocca, sopracciglia e palpebre vengono dal filmato
        yaw=((fa[1]-(fa[234]+fa[454])/2)@dx)/fw;bs=r['bs'];ap=np.linalg.norm(fa[13]-fa[14])/H_;lb=np.linalg.norm(fa[61]-fa[291])/fw
        for sg in(-1,1):forma(cv,path([F(sg*.49,.6),F(sg*.58,.62),F(sg*.57,.44),F(sg*.48,.38)],t=1),OMBRA,2.4)
        forma(cv,path([F(0,-.01),F(-.2,.03),F(-.4,.2),F(-.49,.45),F(-.5,.75),F(-.4,1.0),F(0,1.1),F(.4,1.0),F(.5,.75),F(.49,.45),F(.4,.2),F(.2,.03)],t=1),PELLE)
        G=lambda x,y:F(x+yaw*.55,y)
        su=bs.get('browInnerUp',0)*.05+(bs.get('browOuterUpLeft',0)+bs.get('browOuterUpRight',0))*.02-(bs.get('browDownLeft',0)+bs.get('browDownRight',0))*.022
        for sg,bl in((-1,'eyeBlinkRight'),(1,'eyeBlinkLeft')):
            ch_=min(1,bs.get(bl,0)*1.25);a=.047*(1-ch_)+.004
            oc=path([G(sg*.1,.6),G(sg*.2,.6+a),G(sg*.31,.6),G(sg*.2,.6-a*.8)],t=1);fila(cv,oc,BIANCO)
            cv.save();cv.clipPath(oc,True);cv.drawCircle(*G(sg*.2,.6),.05*fw,skia.Paint(AntiAlias=True,Color=INK));cv.restore()
            riga(cv,path([G(sg*.09,.6),G(sg*.2,.6+a),G(sg*.325,.605)],False,1),2.6)
            riga(cv,path([G(sg*.07,.69+su),G(sg*.2,.725+su),G(sg*.35,.68+su)],False,1),4.6,C(CAP))
        riga(cv,path([G(.03,.62),G(.055,.47),G(.07,.41),G(.0,.385)],False,1),2.4)
        for x,y in((-.36,.4),(-.32,.36),(-.28,.41)):pass
        by=np.array([(fa[13]+fa[14])/2-chin])[0]@up/H_;hw=lb/2;ah=ap/2
        forma(cv,path([G(-.1,.1),G(0,.12),G(.1,.1),G(.07,.0),G(0,-.09),G(-.07,.0)],t=1),CAP,2)  # pizzo
        bo=path([G(-hw,by),G(0,by+ah+.02),G(hw,by),G(0,by-ah-.026)],t=1);forma(cv,bo,'#b5483f',2)
        if ap>.012:fila(cv,path([G(-hw*.72,by),G(0,by+ah),G(hw*.72,by),G(0,by-ah)],t=1),'#3a1015')
        forma(cv,path([G(0,by+ah+.075),G(-.12,by+ah+.075),G(-.27,by+.01),G(-.13,by+ah+.03),G(0,by+ah+.045),G(.13,by+ah+.03),G(.27,by+.01),G(.12,by+ah+.075)],t=1),CAP,1.8)
        # ciuffo
        forma(cv,path([F(-.52,.56),F(-.47,.8),F(-.3,.93),F(-.08,1.04),F(.04,.98),F(.3,.92),F(.47,.8),F(.52,.56),F(.66,.78),F(.58,1.08),F(.36,1.27),F(.05,1.35),F(-.3,1.29),F(-.57,1.08),F(-.66,.78)],t=1),CAP)
        for a in((-.1,1.27,-.4,.98),(-.04,1.3,-.2,1.07),(.06,1.29,.26,1.02),(.14,1.25,.46,.95),(-.68,.45,-.68,.12),(.68,.45,.68,.12)):riga(cv,path([F(a[0],a[1]),F((a[0]+a[2])/2-.04,(a[1]+a[3])/2),F(a[2],a[3])],False,1),1.6,C('#1d100c'))
        # braccia
        for (sp,go,po_) in((12,14,16),(11,13,15)):
            A=po[sp]+np.array([(5 if sp==12 else -5),17])*u;B_=po[go];D=po[po_];manica(cv,A,B_,29*u,27*u,VESTE)
            if D[1]<W*1.15:
                v=D-B_;v/=np.linalg.norm(v)+1e-6;nn=np.array([-v[1],v[0]]);E=D-v*13*u;manica(cv,B_,E,27*u,20*u,VESTE)
                forma(cv,path([E-v*9*u+nn*21*u,D+v*2*u+nn*27*u,D+v*4*u,D+v*2*u-nn*27*u,E-v*9*u-nn*21*u],t=.5),BIANCO,2.8)
        # --- mani: il contorno e le linee sono quelli del filmato, colorati a inchiostro
        A4=cv2.cvtColor(np.array(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)),cv2.COLOR_BGRA2BGR).astype(np.float32)
        gr=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY).astype(np.float32);md=cv2.GaussianBlur(m.astype(np.float32),(0,0),9*U)+1e-3;med=cv2.GaussianBlur(gr*m,(0,0),9*U)/md
        g1=cv2.GaussianBlur(gr,(0,0),1.0*U);g2=cv2.GaussianBlur(gr*m,(0,0),3.6*U)/(cv2.GaussianBlur(m.astype(np.float32),(0,0),3.6*U)+1e-3)
        ln=np.clip((g2-g1-5.5)/3.5,0,1);inn=cv2.erode(m,K)
        if k=='soldi':
            g2=cv2.GaussianBlur(gr*m,(0,0),2.7*U)/(cv2.GaussianBlur(m.astype(np.float32),(0,0),2.7*U)+1e-3);ln=np.clip((g2-cv2.GaussianBlur(gr,(0,0),.8*U)-2.6)/2.6,0,1)
        ln*=inn
        for w in(15,16):cv2.circle(ln,tuple(int(x) for x in po[w]),int(19*U),0,-1)
        ln_=(ln>.45).astype(np.uint8);nl,lab,st,_=cv2.connectedComponentsWithStats(ln_)
        for j in range(1,nl):
            if max(st[j,2],st[j,3])<13*U or st[j,4]<16*U*U:ln[lab==j]=0
        # tre toni piatti presi dalla luce vera sulla mano, e le pieghe in bruno
        ref=np.percentile(gr[m>0],60) if m.any() else 1;g3=cv2.GaussianBlur(gr*m,(0,0),2.4*U)/(cv2.GaussianBlur(m.astype(np.float32),(0,0),2.4*U)+1e-3)
        bgr=lambda h:np.float32([int(h[5:7],16),int(h[3:5],16),int(h[1:3],16)]);ink=np.float32([38,24,24])
        man=np.ones((W,W,1),np.float32)*bgr('#f8cdb0')
        for so,co in((.97,PELLE),(.80,'#dc9672'),(.62,'#b86a4d')):
            o_=np.clip((so*ref-g3)/(.035*ref)+.5,0,1)[...,None];man=man*(1-o_)+bgr(co)*o_
        ln=np.clip(cv2.GaussianBlur(ln.astype(np.float32),(0,0),.8*U)*1.15,0,1)[...,None];man=man*(1-ln)+bgr('#6b2c1e')*ln
        al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None];ou=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(3.0*SS*1.7)|1,)*2)).astype(np.float32);ou=cv2.GaussianBlur(ou,(0,0),.9)[...,None]
        A4=A4*(1-ou)+ink*ou;A4=A4*(1-al)+man*al
        out.append((cv2.resize(np.clip(A4,0,255).astype(np.uint8),(N,N),interpolation=cv2.INTER_AREA),cv2.resize(big,(N,N),interpolation=cv2.INTER_AREA)))
    return out
if __name__=='__main__':
    k=sys.argv[1];o=fai(k)
    for i,(a,b) in enumerate(o):cv2.imwrite(f'S_{k}_{i:02d}.png',a);cv2.imwrite(f'V_{k}_{i:02d}.png',b)
    ii=np.unique(np.linspace(0,len(o)-1,8).round().astype(int));cv2.imwrite(f'C_{k}.png',np.vstack([np.hstack([cv2.resize(o[i][j],(240,240)) for i in ii]) for j in(1,0)]))
