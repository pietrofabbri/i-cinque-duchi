import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Le campane sono il suono del film: somma di armoniche non intere, come nel bronzo vero.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def campana(f=392.,d=3.2):
    s=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f*r*s+r)*np.exp(-s*k) for r,a,k in((.5,.5,.9),(1,.8,1.3),(1.19,.55,1.7),(1.5,.35,2.2),(2,.6,2.6),(2.74,.25,4),(3.0,.2,4.6),(4.1,.12,7)))*np.minimum(1,s/.002)
corde(I['chiesa']+.4,fine('chiesa'),[-8,-1,4,8,4,-1],.16);put(eff,I['chiesa']+.9,campana(330,3.5),.05)
melma(I['regola']+.1,I['regola']+1.8,.07);b=I['regola']+PA['beatrice1'][1]
for i,n in enumerate((-8,-5,-1,2,4,8)):put(eff,b+.6+i*.42,campana(523*2**(n/12),1.4),.055);penna(b+.5+i*.42,b+.85+i*.42,.10)
for k in range(4):put(eff,I['suona']+.25+k*.60,campana(392,2.6),.20)
corde(I['suona']+PA['beatrice2'][0],fine('suona'),[-8,-9],.13)
corde(I['idea']+.3,fine('idea'),[-1,4,6,8,11,8],.15)
for k in range(7):penna(I['pezzi']+.15+k*.28,I['pezzi']+.40+k*.28,.13)
corde(I['pezzi']+.3,fine('pezzi'),[-8,-4,-1,4,8,4],.14)
corde(I['pittore']+.2,fine('pittore'),[-3,1,4,-1],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);put(eff,I['titolo']+.7,campana(330,3.4),.10);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
