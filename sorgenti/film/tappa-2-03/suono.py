import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Al bivio la musica resta sospesa su una nota; quando la regola e' chiara, scende a casa (re).
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def ali(t,v):
    for k in range(4):put(eff,t+k*.34,fruscio(.22,250,1400),v*(1-.18*k))
c=I['colle'];put(eff,c+.1,fruscio(3.0,150,900),.20);corde(c+.6,fine('colle'),[-10,-3,0,5,2,-3],.12);passi(c+.9,I['colle']+PA['ercoleprimo0'][0]-.4,.42,.12)
u=I['uccelli'];a,b=PA['romolo0'];corde(u+.3,u+a+.5*(b-a),[-10,-5],.10);ali(u+a+.55*(b-a),.40);ali(u+a+.77*(b-a),.55);ali(u+a+.90*(b-a),.45)
corde(I['lite']+.4,fine('lite'),[-10,-2,-5,-9],.10)
r=I['rombo'];a,b=PA['isabella1'];penna(r+a,r+b,.12)
for q,n in((0,5),(.5,9),(.75,12)):put(mus,r+a+q*(b-a),corda(n,1.8),.15)
z=I['bivio'];put(mus,z+.3,corda(9,2.5),.12);put(mus,z+PA['ercoleprimo2'][1]+1.1,corda(-14,2),.20);put(eff,z+PA['ercoleprimo2'][1]+1.05,fruscio(.35,120,900),.40);put(mus,z+PA['isabella2'][0],corda(9,2.5),.10)
s=I['strada'];a,b=PA['isabella3'];penna(s+a+.2*(b-a),s+a+.45*(b-a),.12)
for i,n in enumerate([9,7,5,2]):put(mus,s+b-.3+i*.55,corda(n,2.0),.18)
corde(I['versioni']+.4,fine('versioni'),[-10,-7,-3,-10],.10)
m=I['missione'];put(eff,m+.2,fruscio(3.0,150,900),.18);corde(m+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
