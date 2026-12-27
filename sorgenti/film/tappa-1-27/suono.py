import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Il chiostro e' calmo. Sotto la piena si sente l'acqua, bassa; quando le tre misure vanno d'accordo, tre note.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['certosa'];corde(c+.4,fine('certosa'),[-13,-6,-8,-1],.13);passi(c+.3,c+PA['borso0'][0]-.5,.52)
q=I['coperta'];b=PA['paggio0'][1];corde(q+.3,fine('coperta'),[-8,-9],.11);penna(q+b-.9,q+b-.1,.13)
p=I['piena'];put(eff,p+.3,fruscio(DUR['piena']-.4,90,520),.22);corde(p+.4,fine('piena'),[-20,-13,-15],.13)
g=I['grafico'];penna(g+.6,g+1.9,.10);penna(g+6.0,g+7.3,.10);penna(g+7.4,g+8.7,.10)
for i,n in enumerate((-4,1,8)):put(mus,g+9.2+i*.16,corda(n,2.6),.17)
corde(g+.4,g+9,[-8,-4,-1,-6,-3],.12)
s=I['strano'];melma(s+.6,fine('strano')-.3,.13);corde(s+.3,fine('strano'),[-8,-3,-9],.12)
corde(I['missione']+.3,fine('missione'),[-13,-8,-6,-13],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
