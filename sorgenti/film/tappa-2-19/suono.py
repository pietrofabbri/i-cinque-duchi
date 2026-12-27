import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Lo stesso colpo su due vasi: uno si rompe, l'altro suona.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['chiusi']+.6,fine('chiusi'),[-10,-5,-3,2,4],.13)
a,b=PA['porsenna0'];z=I['versioni']+a;put(mus,z+(b-a)*.28,corda(-3,2.4),.15);put(mus,z+(b-a)*.68,corda(4,2.4),.15)
h=I['prova']+PA['ercoleprimo0'][0]+.2;put(eff,h-.05,fruscio(.10,900,7000),.6);put(eff,h+.08,fruscio(.5,1800,9000),.4);put(mus,h,corda(-15,2.0),.18)
a,b=PA['isabella1'];h=I['regge']+a+(b-a)*.55;put(eff,h-.03,fruscio(.06,900,5000),.4);put(mus,h,corda(9,3.0),.2)
corde(h+1.2,fine('regge'),[4,2,6],.12)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
