import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Aria aperta: corde chiare e larghe; un colpo di pietra a ogni statua che cambia.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def pietra(d=.55):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(19);n=np.convolve(g.normal(0,1,len(s)),np.ones(40)/40,'same');return (np.sin(2*np.pi*74*s)*.8+n*2.2)*np.exp(-s*13)
def campanello(f=1320.,d=.5):
    s=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*s)+.4*np.sin(2*np.pi*f*2.76*s))*np.exp(-s*9)*.5
corde(I['colonna']+.4,fine('colonna'),[-8,-4,-1,4,3],.14)
for k in range(4):
    if k:put(eff,I['risposte']+PA[f'lettore{k}'][0]-.30,pietra(),.34)
corde(I['risposte']+.2,fine('risposte'),[-8,-6,-4,-1,-3,-8],.13)
corde(I['prato']+.3,fine('prato'),[-4,-1,4,8,4],.14)
for k in range(5):penna(I['regole']+(4.2 if k==2 else .4+(k-1 if k>2 else k)*.8),I['regole']+(4.2 if k==2 else .4+(k-1 if k>2 else k)*.8)+.5,.13)
corde(I['regole']+.4,fine('regole'),[-8,-1,4,-1],.12)
for t in(.3+.3+3.3*2/3,4.2+.3+2.8/3,4.2+.3+2.8*2/3,7.6+.3+1.4):put(eff,I['porte']+t,campanello(),.13)
corde(I['porte']+.4,fine('porte'),[-9,-4,-1,3,-1,-4,-8],.12)
penna(I['messaggio']+PA['borso2'][0]+.2,I['messaggio']+PA['borso2'][1],.13);corde(I['messaggio']+.3,fine('messaggio'),[-8,-3,-8],.14)
corde(I['missione']+.4,fine('missione'),[-10,-8,-3,-1,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
