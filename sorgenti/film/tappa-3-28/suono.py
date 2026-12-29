import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Pochissima musica: note lunghe e sole. Sulla deportazione e dopo la domanda, silenzio.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.10):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,3.4),v)
put(mus,I['cassa']+.5,corda(-15,3.4),.10)
corde(I['libro']+.5,fine('libro'),[-13,-8,-6],.10)
corde(I['scuola']+.5,fine('scuola'),[-13,-8,-6,-4],.10)
corde(I['pagina']+.5,fine('pagina'),[-13,-8],.09)
corde(I['titolo']+.6,I['titolo']+2.4,[-13,-8,-6],.12)
chiudi()
