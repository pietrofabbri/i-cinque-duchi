import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
GIUSTA=[2,3,4,6,4,3,2,3,1,0];STORTA=[2,0,4,1,4,6,2,5,1,3];ST=[0,2,3,5,7,9,10]   # posizioni sul rigo -> semitoni sopra il re. La melodia e' inventata
canta=lambda t,p,d=.40,v=.20,ott=0:(put(mus,t,fl(ST[p]+ott,d),v),put(mus,t,corda(ST[p]+ott),v*.9))
# strada: corde basse, poche note; passi di Salinguerra che se ne va
a=I['strada'];e=I['parte']+DUR['parte']
for i,n in enumerate([-9,-2,3,-4,-9,-5,0,-4]):put(mus,a+.4+i*(I['parte']-a)/8,corda(n,3),.20)
put(eff,a,rum(e-a,90,420)*inv(int((e-a)*SR),1,1),.05);put(eff,I['canzone']+PA['salinguerra2'][0]+.2,fruscio(.7,500,3000),.12)
passi(I['parte']+.1,I['parte']+DUR['parte']-.4,.60,.10)
for i,n in enumerate([-9,-10,-12,-14]):put(mus,I['parte']+.3+i*1.5,corda(n,3),.24)
# pagina indietro
put(eff,I['pagina']+.9,fruscio(1.5,500,4200),.42);scala(I['pagina']+.3,[19,15,12,10,7,3,0],.16,.22)
# chiostro
brano('Anello',I['chiostro']+.2,I['foglio']+1,1.08,.08,.17,0,.13,.06);passi(I['chiostro']+.3,I['chiostro']+DUR['chiostro']*.8,.37,.06)
put(eff,I['foglio']+.9,fruscio(.8,600,3600),.16)
# la Macchia sposta le note: gli stessi tempi di T_M e PASSO in scena.js
m=I['macchia'];M=[(i,g,s) for i,(g,s) in enumerate(zip(GIUSTA,STORTA)) if g!=s];P=(DUR['macchia']-2.3)/len(M);melma(m+.1,m+DUR['macchia']-.2,.24,46)
for j,(i,g,s) in enumerate(M):
    t=m+1.15+j*P;put(eff,t+P*.30,goccia(.4),.7);canta(t+P*.36,s,.16,.11)
# la canzone storta, poi il paggio accenna quella giusta
for i,p in enumerate(STORTA):canta(I['storta']+PA['guido1'][1]+.35+i*.42,p)
t=I['memoria']+PA['paggio2'][1]+.5
for i,p in enumerate(GIUSTA[:9]):
    if t+i*.42<I['riga']-.3:canta(t+i*.42,p,.38,.17,12)
for i,n in enumerate([-9,-2,3]):put(mus,I['riga']+.4+i*1.4,corda(n,3),.15)
# la nota che sale e scende
S=[0,1,2,3,4,5,6,5,4,3,2,1,0];a,b=PA['guido3']
for i,p in enumerate(S):canta(I['sale']+a+.15+i*(b-a+1.1)/len(S),p,.24,.26)
brano('Anello',I['anni']+.1,I['posto']+.3,1.12,.07,.16,0,.12,0);melma(I['anni']+.8,I['posto']-.8,.08,44)
for i,n in enumerate([-9,-2,3,7,3,-2]):put(mus,I['posto']+.4+i*1.2,corda(n,3),.16)
put(eff,I['titolo'],fruscio(.8,150,1200),.3)
for i,p in enumerate([2,3,4,6]):canta(I['titolo']+.6+i*.42,p,.4 if i<3 else 1.0,.2)
chiudi()
