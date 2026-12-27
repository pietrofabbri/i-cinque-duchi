import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Pochissima musica: note lunghe e sole. Il tennis ha solo i colpi. Sulle leggi e sul carcere, silenzio.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,3.4),v)
p=I['porta'];b=PA['borso0'][1];passi(p+b-.4,fine('porta')-.1,.62,.07)
corde(I['tomba']+.5,fine('tomba'),[-13,-8,-6],.12)
t=I['tennis']
for k in range(int(DUR['tennis']/1.25)):put(eff,t+k*1.25+.02,tonfo(.4),.30);put(eff,t+k*1.25+.90,tonfo(.25),.16)
l=I['leggi'];a,b=PA['narra2']
for i in range(3):penna(l+a+(b-a)*(.35+.13*i),l+a+(b-a)*(.50+.13*i),.10)
corde(I['scuola']+.4,fine('scuola'),[-13,-10],.11)
corde(I['carcere']+.6,fine('carcere'),[-20],.12)
corde(I['libro']+.5,fine('libro'),[-13,-8,-6,-4],.12)
c=I['cinema'];t=c
while t<fine('cinema')-.15:put(eff,t,fruscio(.05,1500,6000),.05);t+=.125
corde(I['esce']+.4,fine('esce'),[-13,-8],.12)
corde(I['titolo']+.6,I['titolo']+2.4,[-13,-8,-1],.15)
chiudi()
