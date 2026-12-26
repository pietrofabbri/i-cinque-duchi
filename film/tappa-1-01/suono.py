"""Audio del minuto di prova: voci, passi, campana, acqua, ali, tre frasi di corde pizzicate. Tutto calcolato, nessun campione esterno.
python3 suono.py  →  /tmp/film/audio.wav (48 kHz, stereo)"""
import json, os, numpy as np, soundfile as sf
R=48000; Q=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(Q+'/tempi.json')); N=int(T['durata']*R); L=np.zeros((N+R*4,2)); g=np.random.default_rng(1466)
S=T['scene']
def metti(x,t,vol=1,pan=0):
    i=int(t*R); x=x[:len(L)-i]; L[i:i+len(x),0]+=x*vol*np.cos((pan+1)*np.pi/4)*1.41; L[i:i+len(x),1]+=x*vol*np.sin((pan+1)*np.pi/4)*1.41
def banda(x,a,b):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(F*(1/(1+(f/b)**4))*(1-1/(1+(f/max(a,1))**4)),len(x))
def rampa(n,a,b): e=np.ones(n); a=int(a*R); b=int(b*R); e[:a]=np.linspace(0,1,a); e[-b:]*=np.linspace(1,0,b); return e
def eco(x,sec,quanto,cupo):
    n=int(sec*R); h=banda(g.normal(size=n)*np.exp(-6.9*np.arange(n)/n),120,cupo); h/=np.sqrt((h**2).sum()); m=len(x)+n
    y=np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(h,m),m); y[:len(x)]+=x/quanto; return y*quanto
def corda(f,d):
    n=int(d*R); p=R/f; k=int(p); b=banda(g.uniform(-1,1,R),60,2600)[:k]; y=np.zeros(n); y[:k]=b
    for i in range(k,n,k-1):   # a blocchi: media di due campioni a un periodo di distanza
        j=min(n,i+k-1); s=np.arange(i,j)-k; y[i:j]=.9965*(.5*y[s]+.5*y[np.maximum(s-1,0)]) 
    return y*rampa(n,.002,.4)
BOCCA={}
# voci
for v in T['voci']:
    x,r=sf.read(f"/tmp/film/v_{v['id']}.wav"); passo=.965 if v['chi']=='maurelio' else 1.0   # Maurelio un poco più grave e lento
    x=np.interp(np.arange(0,len(x)-1,r/R*passo),np.arange(len(x)),x); x=banda(x,85,9500); x/=np.sqrt((x[np.abs(x)>.02]**2).mean())
    BOCCA[v['id']]=[int(np.abs(x[int(i*R/12):int((i+1)*R/12)]).mean()>.55) for i in range(int(len(x)/R*12))]
    dentro=v['id'] in('m2','m4','m5'); metti(eco(x*.11,.9 if dentro else .5,.16 if dentro else .09,3200),v['t'],1,-.12 if v['chi']=='maurelio' else .15)
# aria della piazza e acqua
for n,(a,b,vol) in {'arrivo':(150,900,.011),'incontro':(150,900,.010),'domanda':(150,900,.010),'fine':(150,900,.011)}.items():
    t0,t1=S[n]; m=int((t1-t0+.5)*R); metti(banda(g.normal(size=m),a,b)*rampa(m,.4,.5)*(1+.5*np.sin(np.arange(m)/R*.9)),t0,vol/.12)
for n in ('volto','pagina','moneta','domanda2','risposta'):
    t0,t1=S[n]; m=int((t1-t0+.4)*R); metti(banda(g.normal(size=m),90,420)*rampa(m,.2,.4),t0,.05)
t0,t1=S['po']; m=int((t1-t0+.6)*R); q=np.arange(m)/R
metti(banda(g.normal(size=m),180,1100)*(.55+.45*np.sin(q*2.1)*np.sin(q*.73))*rampa(m,.8,.8),t0,.10,-.2); metti(banda(g.normal(size=m),900,3800)*np.clip(np.sin(q*1.6)-.55,0,1)*rampa(m,.8,.8),t0,.16,.3)
# passi di Borso
t=2.6
while t<9.55:
    n=int(.09*R); metti(banda(g.normal(size=R)[:n]*np.exp(-np.arange(n)/R*70),180,1500+g.uniform(-200,500)),t,.05+.09*(t-2.6)/7,.4-.5*(t-2.6)/7); t+=.286+g.uniform(-.012,.012)
# ali
for i in range(9):
    for k in range(9): n=int(.045*R); metti(banda(g.normal(size=R)[:n]*np.hanning(n),500,2600),5.6+i*.1+k*.085,.10*np.exp(-k*.3),g.uniform(-.7,.7))
# le tre letture di 7·5: due note che restano sospese, poi quella giusta
for d,f,v in ((0,98,.3),(1.1,233.1,.3),(2.4,207.7,.3),(4.0,146.8,.45),(4.04,220,.35),(4.1,293.7,.25)): metti(eco(corda(f,2.6),1.6,.14,2200),S['data'][0]+d,v)
# campana
n=int(7*R); q=np.arange(n)/R; f0=174.6
c=sum(a*np.sin(6.283*f0*r*q+i)*np.exp(-q*d) for i,(r,a,d) in enumerate([(.5,.7,.35),(1,.8,.6),(1.19,.7,.8),(1.5,.35,1.1),(2,.6,1.3),(2.51,.28,2.0),(3.01,.2,2.6),(4.1,.13,3.5)]))*rampa(n,.004,1)
metti(c,.5,.055,-.25); metti(c,51.9,.045,-.25)
# corde: modo dorico, tre frasi diverse
for t0,note,vol in ((1.9,[(0,146.8),(.62,220),(1.05,196),(1.9,174.6),(2.35,164.8),(3.3,146.8)],.10),(17.2,[(0,110),(.9,164.8),(1.5,146.8),(3.1,130.8),(4.0,98),(5.6,110),(6.4,146.8)],.07),(53.0,[(0,146.8),(.5,174.6),(1.3,196),(1.75,220),(2.9,146.8),(2.93,110)],.10)):
    for d,f in note: metti(eco(corda(f,2.6),1.2,.12,2500),t0+d+g.uniform(-.02,.02),vol*g.uniform(.8,1.1)*4,.2)
L=L[:N]; L[-int(.6*R):]*=np.linspace(1,0,int(.6*R))[:,None]; L=np.tanh(L*2.2)/2.2; L*=.8/np.abs(L).max(); sf.write('/tmp/film/audio.wav',L,R); json.dump(BOCCA,open('/tmp/film/bocca.json','w')); print('picco voce/totale ok', round(float(np.sqrt((L**2).mean())),4))
