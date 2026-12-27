import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Nel finale torna la canzone del paggio (Anello, la stessa del film di Guido): prima due note, poi tutta quando torna il colore.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
f=I['fuori'];corde(f+.4,fine('fuori'),[-13,-6,-8,-1],.13);passi(f+.3,fine('fuori')-.2,.52)
p=I['pagina'];corde(p+.3,p+PA['borso1'][0],[-1,4,8,4],.12);melma(p+PA['borso1'][0]-.3,p+PA['borso1'][0]+2.6,.15)
a=I['amici'];put(eff,a+.02,fruscio(.7,100,600),.45);passi(a+.3,a+2.4,.27,.12);corde(a+.6,fine('amici'),[-8,-4,-1,4],.13)
s=I['scrive']
for i in range(4):penna(s+.6+1.4*i,s+1.4+1.4*i,.09)
corde(s+.4,fine('scrive'),[-8,-4,-1,-6,-3,1],.12)
corde(I['scusa']+.4,fine('scusa'),[-13,-8,-4],.13)
c=I['calamaio'];melma(c+.2,c+1.4,.12);put(eff,c+2.05,goccia(.6),.6);put(mus,c+2.2,corda(8,2.6),.16);put(mus,c+2.35,corda(11,2.6),.14)
corde(I['ordine']+.3,I['ordine']+PA['borso3'][1],[-8,-9],.11);put(mus,I['ordine']+PA['lettore0'][1]+.15,corda(4,2.6),.16)
r=I['riga'];b=PA['borso4'];penna(r+b[0],r+b[1]-.2,.08);corde(r+.4,fine('riga'),[-13,-8,-6,-4],.12)
brano('Anello',I['colore']+.1,I['ercole']+.2,1.02,.10,.20,0,.15,.07)
put(eff,I['aprile']+3.3,fruscio(1.1,600,3000),.24)
corde(I['ercole']+.3,fine('ercole'),[-8,-4,-1,4],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[-8,-1,4,8],.18)
chiudi()
