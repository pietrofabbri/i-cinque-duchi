import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Ogni saluto e' un colpo di corda: sei radi, ventotto fitti.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['finestra'];a=PA['alfonso0'];corde(c+.3,c+a[1]+.2,VAL[:3],.12)
for i in range(3):put(eff,c+a[1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,c+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(c+PA['lettore0'][1]+.2,fine('finestra'),[-10,-9],.10)
b=I['mura'];corde(b+.4,fine('mura'),[-15,-3,0,-9,-3],.13)
s=I['saluti'];a,l,o=PA['belisario1'],PA['lettore1'],PA['lettore2']
for i in range(6):put(mus,s+a[1]-.6+(i+1)*(l[0]-a[1]+.9)/6,corda([-10,-5,-3][i%3],1.2),.15)
for i in range(28):put(mus,s+l[1]+.2+(i+1)*(o[0]-l[1])/28,corda([-3,0,2,4,9][i%5],.6),.09)
corde(s+o[1]+.6,fine('saluti'),[-10,-15],.12)
m=I['mille'];x,y=PA['alfonso1'][1],PA['lettore3'][0];i=0
while x+i*.07<y-.05:put(eff,m+x+i*.07,fruscio(.03,1500,6000),.22);i+=1
corde(m+PA['lettore3'][1],fine('mille'),[-15],.16)
corde(I['libri']+.3,fine('libri'),[-3,-9,-10,-9],.11)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
