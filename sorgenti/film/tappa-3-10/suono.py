import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Un tocco leggero per ogni confronto, uno basso per ogni spostamento.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['porta'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16)
corde(I['fonderia']+.3,fine('fonderia'),[-10,-5,-3,2,-3],.13);corde(I['costa']+.3,fine('costa'),[-10,-8,-10],.12)
f=I['fila'];L=[3,5,1,2,4];S=[]
for i in range(4):
    b=i
    for j in range(i+1,5):
        S.append((.55,0,L[j]))
        if L[j]<L[b]:b=j
    if b!=i:S.append((1.5,1,L[b]));L[i],L[b]=L[b],L[i]
S.append((1.6,2,0));W=sum(s[0] for s in S);q=0;K=(DUR['fila']-1.2)/W
for w,k,n in S:
    t=f+.7+q*K
    if k==0:put(mus,t,corda([0,-10,-5,-3,2,5][n]+12,.8),.07)
    elif k==1:put(eff,t+.15,fruscio(.8,80,500),.45);put(mus,t+w*K*.85,corda([0,-10,-5,-3,2,5][n],1.8),.17)
    q+=w
corde(I['quanti']+.3,fine('quanti'),[-3,2],.12)
corde(I['missione']+.4,fine('missione'),VAL[:3],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
