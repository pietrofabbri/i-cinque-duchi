import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['corda']+.3,fine('corda'),[-1,4,8,6],.11)
corde(I['cortile']+.3,fine('cortile'),[-8,-4,-3,1,4],.11)
c=I['cifre'];a,b=PA['tavoletta1']
for q,n in((.0,4),(.36,8),(.48,9),(.66,13),(.86,16)):put(mus,c+a+(b-a)*q,corda(n,2.2),.15);put(eff,c+a+(b-a)*q,fruscio(.08,400,1800),.2)
corde(I['scarto']+.3,fine('scarto'),[1,-3,-4,-8],.11)
corde(I['firma']+.2,fine('firma'),[4,8,11],.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-3,1,4,8],.16)
chiudi()
