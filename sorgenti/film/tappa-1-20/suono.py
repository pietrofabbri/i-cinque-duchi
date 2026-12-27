import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Lo studio: corde leggere, quasi un valzer lento; pennellate, scatti dei pezzi che entrano.
fine=lambda n:I[n]+DUR[n]
def valzer(t0,t1,N,v=.13,p=.62):
    t=t0;i=0
    while t<t1-.5:put(mus,t,corda(N[i%len(N)],2.0),v*(1 if i%3==0 else .6));t+=p;i+=1
def scatto(f=900.,d=.09):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(int(f));return (np.sin(2*np.pi*f*s)*.5+np.sin(2*np.pi*f*2.7*s)*.25+g.normal(0,.3,len(s))*np.exp(-s*220))*np.exp(-s*55)
def gira(t0,t1,v=.07,p=.30):
    k=0;t=t0
    while t<t1-.1:put(eff,t,scatto(620 if k%2 else 840),v);t+=p;k+=1
A=[-8,-1,4,-10,-1,3,-12,-3,4,-13,-1,3]
valzer(I['studio']+.4,fine('studio'),A);[put(eff,I['studio']+.6+k*.9,fruscio(.45,1200,5000),.10) for k in range(4)]
valzer(I['cappello']+.3,fine('cappello'),A[3:]+A[:3],.11)
for t,f in((1.9,520),(3.1,420),(4.1,420),(7.2,300),(10.0,560)):put(eff,I['pezzi']+t,scatto(f,.2),.26)
valzer(I['pezzi']+.3,fine('pezzi'),A,.11)
valzer(I['paga']+.3,fine('paga'),A[6:]+A[:6],.11)
gira(I['legge'],fine('legge'),.05);valzer(I['legge']+.4,fine('legge'),[-13,-6,-1,-13,-5,-1],.10,.8)
valzer(I['missione']+.3,fine('missione'),A[3:]+A[:3],.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35)
for i,n in enumerate((-8,-1,4,8)):put(mus,I['titolo']+.6+i*.45,corda(n,2.6),.18)
chiudi()
