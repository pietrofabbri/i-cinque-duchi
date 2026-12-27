import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La macchina ha sempre lo stesso motivo: entra la stessa terra, si sente la stessa musica.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def motore(n,k):
    a,b=PA[k];z=I[n]+a;d=b+.3-a
    for i in range(int(d/.2)):put(eff,z+i*.2,fruscio(.05,1200,5000),.22)
    for i in range(10):put(mus,z+d*(.55+.05*i),corda([-3,2,4,6,9][i%5],1.6),.12)
corde(I['agro']+.6,fine('agro'),[-10,-3,2,-5,4],.13)
corde(I['legge']+.4,fine('legge'),[-8,-1,4],.12)
motore('regola','lettore0');motore('uguale','lettore1')
corde(I['duca']+.2,fine('duca'),[6,1],.13)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
