import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Anno 2: corde piu' chiare, un tema di quattro note che sale (la carta che si riempie).
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
a=I['arriva'];corde(a+.4,fine('arriva'),[-10,-3,2,4,9,4,2],.13);e=PA['ercoleprimo0'][0];passi(a+e-2.6,a+e-.4,.45,.14)
b=I['bianca'];put(eff,b+PA['ercoleprimo1'][0]-.4,fruscio(.7,600,3000),.4);put(eff,b+PA['ercoleprimo2'][0],fruscio(.5,600,3000),.35);corde(b+.3,fine('bianca'),[-3,2,1,-3],.11)
o=I['ordine'];put(mus,o+PA['ercoleprimo3'][1]+.2,corda(-10,2),.16);put(mus,o+PA['ercoleprimo3'][1]+.7,corda(-11,2),.16)
p=I['pezzi'];corde(p+.8,fine('pezzi'),[2,4,6,9,14],.13)
m=I['monte'];put(eff,m+.1,fruscio(2.4,120,700),.4);corde(m+.5,fine('monte'),[-15,-8,-3,2,-8,-3],.12);e=PA['ercoleprimo4'][0];passi(m+e-4,m+e-.5,.42,.12)
s=I['segni'];g=PA['isabella3'][0]
for i in range(19):put(mus,s+g+.1+i*.07,corda([2,4,6,9,11,14][i%6],.8),.06)
corde(s+g+1.8,fine('segni'),[-3,2,6],.12)
c=I['capre'];corde(c+.5,fine('capre'),[-10,-3,2,4],.12);put(eff,c+PA['isabella4'][1],fruscio(.8,300,1800),.25)
f=I['confine'];e=PA['ercoleprimo5'];penna(f+e[0]+.3,f+e[1]+.2,.1);put(eff,f+e[1]+.5,goccia(.5),.6);melma(f+e[1]+1.1,f+e[1]+2.0,.14)
corde(I['missione']+.3,fine('missione'),[-10,-3,2,4],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
