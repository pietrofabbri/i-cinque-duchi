import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Piazza: liuto allegro mentre Borso si mette in posa. Registri: corde basse e gravi. Il litigio sul chilo e' un botta e risposta di due corde.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['statua']+.4,fine('statua'),[3,7,10,15,10,7,3],.18);corde(I['base']+.5,fine('base'),[3,-2,2,-5,-2],.15)
put(eff,I['pagina']+1.0,fruscio(1.4,200,1800),.34);corde(I['pagina']+.3,fine('pagina'),[-9,-2,3,7,10,3],.17)
corde(I['registri']+.4,fine('registri'),[-14,-7,-2,2],.17);put(eff,I['decreto']+PA['obizzo1'][0]-.9,fruscio(.7,250,2200),.30);corde(I['decreto']+.4,fine('decreto'),[-12,-5,0],.15)
corde(I['spazio']+.4,fine('spazio'),[-7,-3,2],.15)
for k,n in (('obizzo3',-9),('borso4',-2)):
    for j in range(10):put(eff,I['chilo']+PA[k][0]+j*.085,tonfo(.10),.10+.01*j)
    put(mus,I['chilo']+PA[k][0],corda(n,3),.20)
melma(I['macchia']+.1,I['macchia']+1.3,.16);melma(fine('macchia')-1.5,fine('macchia')-.3,.20);corde(I['macchia']+.4,fine('macchia'),[-14,-13,-14,-11],.16)
corde(I['alfonso']+.4,fine('alfonso'),[-9,-4,0,3],.15);put(eff,I['alfonso']+PA['obizzo6'][1]+.05,tonfo(.6),.45)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-9,-2,3,7],.20)
chiudi()
