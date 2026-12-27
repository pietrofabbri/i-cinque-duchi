import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Una scala che scende a ogni montagna: senza regola scende troppo, con la regola si ferma.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def scala(t0,k,N):
    a,b=PA[k]
    for i,n in enumerate(N):put(mus,t0+a+i*(b-a)/len(N),corda(n,2.0),.15)
n=I['neve'];corde(n+.6,fine('neve'),[-10,-3,0,2,0,-3,-5],.12);passi(n+1.0,n+PA['annibale0'][0]-.5,.42,.10)
for k in('neve','ordine','missione'):
    for i in range(max(1,int(DUR[k]/3))):put(eff,I[k]+.1+i*3,fruscio(2.9,200,1100),.16)
corde(I['ordine']+.4,fine('ordine'),[-10,-3],.11)
scala(I['scende'],'lettore0',[5,4,2,0,-1,-3,-5]);put(mus,I['scende']+PA['isabella0'][0],corda(-8,2),.16)
f=I['ferma'];put(eff,f+PA['isabella1'][0]+.2,fruscio(.4,150,900),.35);scala(f,'lettore1',[5,4,2,5])
corde(I['bronzo']+.4,fine('bronzo'),[-7,-3,0,4],.13)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
