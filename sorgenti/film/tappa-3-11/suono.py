import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Un tocco per ogni posto provato, un accordo quando la parola c'e'.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['nebbia'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16)
put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['casa']+.4,fine('casa'),[-10,-3,0,2,-3,-10],.13);corde(I['dove']+.3,fine('dove'),[-3,2],.12)
f=I['cerca'];T,P='fugge tra selve','selve';G=[]
for i in range(11):
    k=0
    while k<5 and T[i+k]==P[k]:k+=1
    G.append(min(5,k+1)+.8)
K=(DUR['cerca']-3.2)/sum(G);s=0
for i,g in enumerate(G):
    t=f+1+s*K
    if i<10:put(mus,t+.5*K,corda(9 if i%2 else 7,.8),.07);put(eff,t+(g-.8)*K,fruscio(.12,300,1500),.14)
    else:
        for j,n in enumerate([-10,-5,-1,2,7]):put(mus,t+(j+.5)*K,corda(n,2.4),.13)
    s+=g
corde(I['scappa']+.3,fine('scappa'),[-3,0,5],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
