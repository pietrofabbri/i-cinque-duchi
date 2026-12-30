import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['chiave']+.3,fine('chiave'),[-3,1,2,6],.11);corde(I['ufficio']+.3,fine('ufficio'),[-8,-1,3,7],.10)
a,b=PA['lucchetto1'];put(eff,I['scatto']+a+(b-a)*.29,fruscio(.07,900,5200),.8);corde(I['scatto']+.3,fine('scatto'),[1,4,8],.10)
corde(I['numeri']+.3,fine('numeri'),[1,4,8,-3,11],.11);corde(I['firma']+.3,fine('firma'),[-8,-1,4],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,13],.16)
chiudi()
