import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia di Alfonso: quattro note che salgono e non arrivano mai all'ultima. Torna in tutto il terzo anno.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
v=I['valigia'];corde(v+.6,fine('valigia')-1.2,VAL,.13)
c=I['cassa']
for i in range(3):put(eff,c-1.0+i*.24,fruscio(.09,120,700),.55)
put(eff,c+.1,fruscio(1.0,120,600),.30);put(eff,c+1.2,fruscio(.25,80,500),.5);corde(c+PA['lucrezia0'][1]+.2,fine('cassa'),[-10,-9],.12)
b=I['bastone']
for i in range(5):put(eff,b+i*2.6,fruscio(2.8,250,1500),.12)
corde(b+.5,fine('bastone'),[-3,2,4,9,4],.11)
z=I['zero'];m=(PA['alfonso2'][0]+PA['alfonso2'][1])/2;f=PA['alfonso2'][1]+.7
for i,n in enumerate([5,3,0,-2,-5]):put(mus,z+m+(i+.8)*(f-m)/5,corda(n,1.4),.20)
r=I['ruota'];e=PA['eratostene1'][1]+.5
for i in range(16):put(mus,r+e+i*.10,corda(-10+i,.5),.08)
put(mus,r+e+2.6,corda(5,2.2),.20);put(mus,r+.3,corda(-10,2.6),.12)
corde(I['debito']+.3,fine('debito'),[-3,-5,-10],.12)
s=I['missione']
for i in range(3):put(eff,s+i*2.6,fruscio(2.8,250,1500),.11)
corde(s+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
