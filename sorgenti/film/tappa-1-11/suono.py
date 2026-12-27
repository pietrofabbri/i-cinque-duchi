import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Sala tranquilla, poi una corsa buffa; ogni segno di Unicode ha la sua nota; tre note per le tre gocce.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.4),v)
corde(I['sala']+.4,fine('sala'),[-5,0,3,7,3,0],.17)
corde(I['accusa']+.1,fine('accusa'),[-12,-6],.17);melma(I['accusa']+.4,fine('accusa'),.08)
s=I['insegue'];passi(s,fine('insegue'),.24,.13);melma(s,fine('insegue'),.12)
for i in range(14):put(mus,s+i*.25,corda([-5,0,-5,3,-4,0,-4,3,-2,3,-2,7,0,7][i],.8),.15)
penna(I['accenti']+.1,I['accenti']+1.4,.14);corde(I['accenti']+.5,I['accenti']+PA['paggio0'][0],[-5,0,3],.14)
for k in range(5):put(eff,I['accenti']+PA['paggio0'][0]+.05+k*.07,tonfo(.07),.12)
for i,n in enumerate((-5,0,2,3,7,8,10,12)):put(mus,I['unicode']+.2+i*.22,corda(n,2.0),.15)
corde(I['unicode']+2.6,fine('unicode'),[7,3],.13)
corde(I['scuse']+.2,fine('scuse'),[-9,-6,-5,-9],.13);melma(I['scuse']+PA['borso2'][1]+.1,fine('scuse'),.07)
corde(I['ammette']+.3,fine('ammette'),[-12,-9,-5,-6,-12],.15)
melma(I['gocce'],I['gocce']+1.5,.10)
for i,n in enumerate((0,4,7)):put(eff,I['gocce']+.5+i*.22,tonfo(.09),.15);put(mus,I['gocce']+.5+i*.22,corda(n,2.6),.20)
corde(I['gocce']+2.4,fine('gocce'),[0,4,7],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-5,0,4,7],.20)
chiudi()
