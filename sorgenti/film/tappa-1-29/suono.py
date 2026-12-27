import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La cinepresa ronza piano. Negli ingrandimenti restano solo il vento fra le foglie e uno scatto a ogni foto.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def ronza(t0,t1,v=.05):
    t=t0
    while t<t1-.1:put(eff,t,fruscio(.05,1500,6000),v);t+=.11
p=I['pagina'];corde(p+.4,fine('pagina'),[-8,-4,-6,-9],.13)
ronza(I['prova']+.1,fine('prova')-.2,.045)
b=I['blowup'];put(eff,b+.2,fruscio(DUR['blowup']-.3,250,1500),.24)
for a in(0,2.6,5.0,7.4):put(eff,b+a+.02,tonfo(.3),.25);put(eff,b+a+.05,fruscio(.09,2500,7000),.35)
f=I['fonte'];penna(f+.5,f+2.3,.10);corde(f+.4,fine('fonte'),[-8,-4,-1,-6,-3,-9,-8],.12)
n=I['nome'];corde(n+.4,fine('nome'),[-13,-9],.12)
c=I['cancella'];a,z=PA['paggio1'];penna(c+a+.2,c+z+.5,.15);corde(c+z+.4,fine('cancella'),[-8],.13)
corde(I['missione']+.3,fine('missione'),[-13,-8,-4,-1],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
