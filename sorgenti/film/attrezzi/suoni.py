"""Suoni e musica dei film. Nel suono.py di un film: from suoni import *; si riempiono mus ed eff con put, brano, corda…; alla fine chiudi().
I[nome] = inizio di un'inquadratura, PA[chiave] = [inizio, fine] di una battuta dentro la sua inquadratura."""
import json,os,numpy as np,soundfile as sf,librosa
from scipy.ndimage import uniform_filter1d
SR=44100;T=json.load(open('tempi.json'));D=round(sum(T['dur'].values()),3);N=int(SR*(D+.2));rng=np.random.default_rng(3)
src=open(os.path.dirname(os.path.abspath(__file__))+'/../../gioco/src/musica.js').read()
B=json.JSONDecoder().raw_decode(src[src.index('const BRANI = ')+14:])[0];B={b['t']:b['n'] for b in B}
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

I={};_t=0
for _n,_d in T['dur'].items():I[_n]=_t;_t+=_d
DUR=T['dur'];PA=T['parla'];W=os.environ.get('LAVORO','.')+'/'
def riv(x,v):
    y=x.copy()
    for d,g in((.031,.32),(.047,.26),(.071,.21),(.113,.16),(.171,.12),(.259,.09),(.37,.06)):i=int(d*SR);y[i:]+=x[:-i]*g*v
    return y
def carica(f,a,b):
    x,r=sf.read(f'{W}scelte/{f}.wav');x=x[int(a*r):int(b*r)];x=librosa.resample(x,orig_sr=r,target_sr=SR);n=int(.03*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);F*=q**4/(q**4+75.**4);x=np.fft.irfft(F,len(x));e=np.abs(x);g=x[e>e.max()*.05];return x*(.13/np.sqrt((g**2).mean()))
def chiudi():
    """voci allo stesso volume, la musica si abbassa sotto, dissolvenza finale"""
    L=riv(mus,1.1)+riv(eff,.5);R=riv(np.roll(mus,240),1.2)+riv(np.roll(eff,60),.5);fondo=np.stack([L,R],1);V=np.zeros(N)
    for f,a,b,t in json.load(open('battute.json')):x=carica(f,a,b);i=int(t*SR);V[i:i+len(x)]+=x[:N-i]
    amb=riv(V,.35);env=uniform_filter1d((np.abs(V)>.01).astype(float),int(.45*SR));duck=1-.62*np.clip(env*1.6,0,1)
    fondo*=.42/np.abs(fondo).max();vs=np.stack([V+.22*(amb-V),V+.22*np.roll(amb-V,200)],1);o=np.tanh((fondo*duck[:,None]+vs*1.35)*1.15);o*=.89/np.abs(o).max();o*=np.clip((D-np.arange(N)/SR)/1.0,0,1)[:,None]
    sf.write('audio.wav',o,SR,subtype='PCM_16');m=V!=0;print('voce/fondo dB',round(20*np.log10(np.sqrt((vs[m]**2).mean())*1.35/np.sqrt(((fondo*duck[:,None])[m]**2).mean())),1),'durata',D)
