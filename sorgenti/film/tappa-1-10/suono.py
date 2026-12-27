import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Biblioteca silenziosa: pagine e corde. Tre scatti quando la striscia scorre di tre posti; la penna quando Borso scrive.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.4),v)
def pagina(t,v=.12):put(eff,t,fruscio(.38,900,5200),v)
corde(I['aula']+.4,fine('aula'),[-9,-5,-2,3,7,3],.17);pagina(I['aula']+1.4);pagina(I['aula']+3.1,.09)
corde(I['fratello']+.2,fine('fratello'),[-7,-2,3,0],.15)
melma(I['scaffale']+.1,I['scaffale']+1.6,.10);corde(I['scaffale'],fine('scaffale'),[-14,-13,-9],.16);pagina(I['scaffale']+.7,.08)
for k,n in enumerate((3,5,7)):put(eff,I['cesare']+.95+k*.8,tonfo(.10),.22);put(mus,I['cesare']+.95+k*.8,corda(n,2.0),.19)
corde(I['cesare']+3.2,fine('cesare'),[10,7,3],.14)
s=I['scrive'];penna(s+.35,s+1.1,.16);a=s+PA['borso1'][1]+.1
for i,n in enumerate((3,7,10,8,10)):penna(a+i*.36,a+i*.36+.26,.13);put(mus,a+.3+i*.36,corda(n,1.8),.15)
melma(I['strada'],fine('strada'),.12);corde(I['strada']+.2,fine('strada'),[-14,-10,-13,-9],.15)
corde(I['bravo']+.2,fine('bravo'),[3,7,10,7,3],.16)
pagina(I['lettera']+.05,.14);corde(I['lettera']+.6,fine('lettera'),[-9,-8,-9,-13],.15)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-9,-2,3,7],.20)
chiudi()
