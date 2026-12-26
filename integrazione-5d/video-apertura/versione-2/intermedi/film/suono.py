import re,json,numpy as np
from wave import open as wo
SR=44100;D=105.8;N=int(SR*(D+.2));rng=np.random.default_rng(3)
src=open('/mnt/project-files/cinque-duchi-livello-1/sorgenti/src/musica.js').read()
B=json.loads(src[src.index('const BRANI = ')+14:].rsplit(';',1)[0]);B={b['t']:b['n'] for b in B}
mus=np.zeros(N);eff=np.zeros(N)
def put(b,t,x,v=1):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];b[i:i+len(x)]+=x*v
C={}
def corda(n,L=2.4):
    if (n,L) in C:return C[n,L]
    f=146.83*2**(n/12);P=int(round(SR/f));M=int(SR*L);y=np.zeros(M+P+1);b=rng.uniform(-1,1,P);b=(b+np.roll(b,1)+np.roll(b,2))/3;y[:P]=b
    for i in range(P,M,P-1):# blocchi: y[i]=.4985*(y[i-P]+y[i-P+1])
        k=min(P-1,M-i);s=y[i-P:i-P+k+1];y[i:i+k]=.4985*(s[:-1]+s[1:])
    y=y[:M];y*=np.minimum(1,np.arange(M)[::-1]/2000);C[n,L]=y/np.abs(y).max();return C[n,L]
def fl(n,d):
    f=293.66*2**(n/12);t=np.arange(int(SR*(d+.12)))/SR;e=np.minimum(1,t/.04)*np.clip((d+.1-t)/.1,0,1);vib=1+.004*np.sin(2*np.pi*5*t)*np.minimum(1,t*3);ph=2*np.pi*f*np.cumsum(vib)/SR
    return e*(np.sin(ph)+.16*np.sin(2*ph)+.07*np.sin(3*ph)+.012*rng.normal(size=len(t)))
def tamb(v=1):
    t=np.arange(int(SR*.35))/SR;return v*(np.sin(2*np.pi*(95*t+18*(1-np.exp(-t*30))/30*6))*np.exp(-t*14)+.25*rng.normal(size=len(t))*np.exp(-t*45))
def brano(nome,t0,t1,tempo=1,flauto=.09,liuto=.2,ott=0,basso=.14,tam=0,inizio=0):
    t=t0;pb=t0;c=0
    for n,d in B[nome][inizio:]:
        d*=tempo
        if t>=t1:break
        k=min(1,(t1-t)/1.6)
        if n is not None:
            if flauto:put(mus,t,fl(n+ott,d),flauto*k)
            put(mus,t,corda(n+ott),liuto*k)
            if t>=pb-.01:
                R=next((r for r in(3,8,5,10,0) if (n%12-r)%12 in(0,7,4,3)),3);put(mus,t,corda(R-12,3),basso*k);put(mus,t+.05,corda(R-5,3),basso*.6*k);pb=t+.84*tempo
                if tam:put(mus,t,tamb(),tam*k);put(mus,t+.42*tempo,tamb(.5),tam*k)
        t+=d
def rum(d,lo,hi):
    n=int(SR*d);F=np.fft.rfft(rng.normal(size=n));f=np.fft.rfftfreq(n,1/SR);F*=np.exp(-np.maximum(0,lo-f)/(lo*.25+1))*np.exp(-np.maximum(0,f-hi)/(hi*.25));x=np.fft.irfft(F,n);return x/np.abs(x).max()
def inv(n,a,r):t=np.arange(n)/SR;d=n/SR;return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def fruscio(d=.8,lo=700,hi=4200):x=rum(d,lo,hi);t=np.linspace(0,1,len(x));return x*np.sin(np.pi*t)**2
def penna(t0,t1,v=.10):
    t=t0
    while t<t1:d=rng.uniform(.07,.2);x=rum(d,1800,6500);put(eff,t,x*np.sin(np.pi*np.linspace(0,1,len(x))),v*rng.uniform(.5,1));t+=d*rng.uniform(.8,1.5)
def passi(t0,t1,p,v=.10):
    t=t0
    while t<t1:x=rum(.07,150,900);put(eff,t,x*np.exp(-np.linspace(0,6,len(x))),v);t+=p
def goccia(v=.5):
    t=np.arange(int(SR*.5))/SR;return v*np.sin(2*np.pi*np.cumsum(500+900*np.minimum(1,t*9))/SR)*np.exp(-t*13)
def melma(t0,t1,v=.2,base=62):
    n=int((t1-t0)*SR);t=np.arange(n)/SR;f=base*(1+.05*np.sin(2*np.pi*.7*t)+.03*np.sin(2*np.pi*3.1*t));p=2*np.pi*np.cumsum(f)/SR;x=np.tanh(2.2*(np.sin(p)+.6*np.sin(1.06*p+1)+.35*np.sin(2.01*p)*(1+np.sin(2*np.pi*4.3*t))/2));put(eff,t0,x*inv(n,.7,.7),v*.55)
    u=t0+.2
    while u<t1-.3:
        d=rng.uniform(.1,.24);m=int(d*SR);s=np.arange(m)/SR;g=rng.uniform(120,260);y=np.sin(2*np.pi*np.cumsum(g*(1+2.2*s/d))/SR)*np.sin(np.pi*s/d)**2;put(eff,u,y,v*.5);u+=rng.uniform(.16,.5)
def ali(t0,v=.22):
    x=rum(1.3,300,2600);t=np.arange(len(x))/SR;put(eff,t0,x*np.maximum(0,np.sin(2*np.pi*13*t))**2*np.exp(-t*1.7),v)
def tonfo(v=.7):t=np.arange(int(SR*.5))/SR;return v*(np.sin(2*np.pi*(58*t+4*(1-np.exp(-t*25))))*np.exp(-t*9)+.3*rng.normal(size=len(t))*np.exp(-t*60))
def scala(t0,ns,p=.07,v=.25):
    for i,n in enumerate(ns):put(mus,t0+i*p,corda(n,3),v)
S=[0,6,10.6,17.8,23.8,30.8,33.6,41.2,48.2,54.6,59.8,66,74,81,86.2,93.8,101.4]
# 1471: corte
brano('Belreguardo',.3,16.6,1,.10,.2,0,.16,.13);passi(.4,5.9,.6);passi(6,8.9,.6)
scala(S[2]+3.1,[3,7,10,15,19,22,27],.06,.24);put(eff,S[2]+3.1,fruscio(1.2,2500,9000),.10)
for i,n in enumerate([3,2,0,-5]):put(mus,S[3]+.4+i*.85,corda(n,3),.26)
put(eff,S[3]+3.1,fruscio(.5,400,2500),.22);put(mus,S[3]+4.4,corda(-9,3),.2)
# il foglio
put(eff,S[4]+1.5,goccia(),.8);put(eff,S[4]+1.55,fruscio(.35,200,1800),.25);penna(S[4]+2.4,S[4]+6.6);scala(S[4]+2.4,[-2,5,10,12,17],.16,.2)
brano('Leoncello',S[4]+3.2,S[8]-.2,1.55,0,.17,12,.13);put(eff,S[5],fruscio(2.6,300,1600),.10);put(eff,S[6],fruscio(2.4,250,1500),.10)
for q in(2.6,3.5,4.4):put(eff,S[6]+q+.1,fruscio(.95,900,6000),.22)
passi(S[7]+.2,S[7]+1.9,.29,.13)
# la Macchia
melma(S[8],S[9]+.3,.30,58);ali(S[8]+1.7);ali(S[8]+2.0,.14)
for i in range(9):put(mus,S[8]+.2+i*.7,corda([-12,-11][i%2],3),.24)
melma(S[9]+.1,S[10]-.1,.42,44);put(eff,S[9]+1.0,tonfo(),.7);passi(S[9]+1.9,S[10]-.2,.26,.14)
for i in range(16):put(mus,S[9]+1+i*.24,corda([-12,-11,-9,-11][i%4],2),.16+.012*i)
# i colori tornano
put(eff,S[10]+2.2,fruscio(2.4,1200,8000),.12);scala(S[10]+2.3,[-9,-2,3,7,10,15,19,22,27],.085,.27)
brano('Belreguardo',S[10]+3.2,S[12]-.1,1,.10,.19,0,.15,.08);ali(S[11]+1.3,.12)
put(eff,S[12],fruscio(1.0,250,2200),.2);brano('Anello',S[12]+.35,S[13]-.1,.92,.10,.2,0,.15,.2)
penna(S[13]+.2,S[13]+3.4,.14);put(eff,S[13]+3.55,tonfo(),.9)
for i,n in enumerate([3,10,15,14,10]):put(mus,S[13]+.3+i*.95,corda(n,3),.17)
# i dati cancellati
for i in range(3):scala(S[14]+.35+i*.55,[[10,15],[12,17],[15,19]][i],.05,.2)
melma(S[14]+2.1,S[15],.30,56);ali(S[14]+2.7,.12)
for i in range(8):put(mus,S[14]+2.4+i*.62,corda([-12,-11][i%2],3),.22)
for q in(3.0,4.1,5.4):put(eff,S[14]+q,fruscio(.8,700,3000),.14)
# si parte
brano('Belreguardo',S[15]+.2,S[16]+.2,.96,.10,.21,0,.17,.15);passi(S[15]+1.6,S[15]+6.3,.31,.10);ali(S[15]+1.1,.10)
for i in range(7):put(eff,S[15]+2+i*.42,goccia(.3),.35)
put(eff,S[16],fruscio(.8,150,1200),.3);scala(S[16]+.55,[-9,-2,3,7,10,15,19,22],.09,.3)
# riverbero corto
def riv(x,v):
    y=x.copy()
    for d,g in((.031,.32),(.047,.26),(.071,.21),(.113,.16),(.171,.12),(.259,.09),(.37,.06)):i=int(d*SR);y[i:]+=x[:-i]*g*v
    return y
L=riv(mus,1.1)+riv(eff,.5);R=riv(np.roll(mus,240),1.2)+riv(np.roll(eff,60),.5)
o=np.stack([L,R],1);o=np.tanh(o*1.25);o*=.89/np.abs(o).max();e=np.clip((D-np.arange(N)/SR)/1.2,0,1)[:,None];o*=e
w=wo('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
r=[float(np.sqrt((o[int(a*SR):int((a+1)*SR)]**2).mean())) for a in range(0,105,3)];print([round(x,3) for x in r])
