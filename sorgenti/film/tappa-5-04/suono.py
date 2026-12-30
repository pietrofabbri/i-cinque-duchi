import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['acqua']+.3,fine('acqua'),[-1,2,6,9],.11);put(eff,I['acqua'],fruscio(DUR['acqua'],700,2600),.045)
corde(I['cupola']+.3,fine('cupola'),[-8,-1,6,10,15],.10)
c=I['curva'];a,b=PA['lastra1']
for q,n in((0,11),(.3,6),(.55,3),(.75,11),(1,11)):put(mus,c+a+(b-a)*q,corda(n,2.4),.14)
corde(I['buio']+.3,fine('buio'),[-8,-6,-1],.12)
z=I['strisce'];a,b=PA['leonora1']
for i in range(8):put(mus,z+a+(b-a)*(i+1)/9,corda(16-2*i,1.4),.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,6,11,15],.16)
chiudi()
