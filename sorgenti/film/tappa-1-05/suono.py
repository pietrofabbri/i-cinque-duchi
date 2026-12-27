import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.17,L=3):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,L),v)
def bussa(t,v=.6):put(eff,t,tonfo(.5)[:int(.2*SR)]*np.linspace(1,0,int(.2*SR)),v)
def metallo(t,f=1650,v=.12):s=np.arange(int(.9*SR))/SR;put(eff,t,sum(np.sin(2*np.pi*f*k*s)*np.exp(-s*(5+3*k))/(k+.3) for k in(1,2.76,5.4)),v)
def zanzara(t0,t1,v=.02):
    n=int((t1-t0)*SR);s=np.arange(n)/SR;f=610+45*np.sin(2*np.pi*.6*s)+18*np.sin(2*np.pi*3.3*s);p=2*np.pi*np.cumsum(f)/SR;put(eff,t0,(np.sin(p)+.5*np.sin(2*p))*(.5+.5*np.sin(2*np.pi*.37*s))*inv(n,.6,.6),v)
brano('Anello',I['saluto']+.2,fine('saluto')+.2,1.12,.06,.15,0,.12,0)
# palude: acqua ferma, zanzare
put(eff,I['palude'],rum(DUR['palude'],200,900)*inv(int(DUR['palude']*SR),.6,.6)[:int(DUR['palude']*SR)],.04);zanzara(I['palude']+.2,fine('palude')-.1);corde(I['palude']+.4,fine('palude'),[-9,-6,-2,-7],.16)
put(eff,I['pagina']+.8,fruscio(1.4,500,4200),.42);scala(I['pagina']+.3,[0,3,7,10,12,15,19],.16,.2)
# vicolo di notte: passi, corde rade
passi(I['vicolo'],I['vicolo']+3.4,.41,.11);corde(I['vicolo']+.5,fine('porta'),[-12,-5,-4,-9,-12,-1],.17,3.4);put(eff,I['vicolo'],rum(fine('porta')-I['vicolo'],80,300)*inv(int((fine('porta')-I['vicolo'])*SR),1,1)[:int((fine('porta')-I['vicolo'])*SR)],.045)
for d in(.12,.37,.62):bussa(I['porta']+d)
penna(I['chi']+.3,fine('chi')-.4,.07);brano('Belreguardo',I['chi']+.2,fine('chi')+.3,1.25,.0,.15,0,.12,0)
# le ombre
melma(I['ombra']+1.3,fine('ombra')-.3,.06,48);corde(I['ombra']+.2,fine('ombra'),[-12,-11,-12,-6,-7,-12],.2,3)
# pesi: un tocco di metallo per ogni parola
a,b=PA['chiozzi1']
for i,f in enumerate((2300,1900,1500,1150)):metallo(I['pesi']+a+(b-a)*.19*i+.32,f)
a,b=PA['chiozzi2'];metallo(I['cinque']+a+.5,1400,.14);metallo(I['cinque']+b,2300,.12)
brano('Belreguardo',I['pesi']+.1,fine('cinque'),1.2,.0,.12,0,.10,0,inizio=20)
# le carte che volano
for i in range(12):put(eff,I['carte']+.15+.11*i,fruscio(.5,900,5200),.13)
melma(I['carte']+.2,I['carte']+2.9,.18,60);corde(I['carte']+3,fine('carte'),[-9,-2,3],.14)
# le cifre: peso posato o posto vuoto
for i,c in enumerate((0,1,0,1)):
    t=I['cifre']+(.6,1.5,2.4,3.3)[i]+.2;put(mus,t,corda([-9,-2,3,7][i],3),.22)
    if c:metallo(t,[1150,1500,1900,2300][i],.13);put(eff,t,tonfo(.3),.2)
for i in range(4):put(eff,I['quanto']+.15+.15*i,goccia(.3),.35)
corde(I['quanto']+.9,fine('quanto'),[3,7,10],.17);put(eff,I['titolo'],fruscio(.8,150,1200),.3);corde(I['titolo']+.6,I['titolo']+2.4,[-9,-2,3,7],.2)
chiudi()
