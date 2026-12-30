import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['campo']+.3,fine('campo'),[-3,1,-4,-8],.11)
corde(I['strada']+.3,fine('strada'),[-8,-4,1,4],.11);put(eff,I['strada'],fruscio(DUR['strada'],120,500),.05)
p=I['pianta'];a,b=PA['snow1'];c,d=PA['snow2']
for i in range(20):put(eff,p+.1+(a-.1)*i/20,fruscio(.05,300,1500),.20)
for q,n in((a,9),(a+.6,4),(c,8),(c+(d-c)*.5,13)):put(mus,p+q,corda(n,2.4),.15)
put(eff,I['maniglia']+DUR['maniglia']*.2,fruscio(.25,900,3600),.3);corde(I['maniglia']+.3,fine('maniglia'),[4,1,-3],.12)
corde(I['pozzo']+.2,fine('pozzo'),[1,4,9],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-3,1,4,9],.16)
chiudi()
