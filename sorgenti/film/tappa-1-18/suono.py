import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Il suono del Lettore: scatti di legno e ottone, regolari quando finalmente gira.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def scatto(f=900.,d=.09):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(int(f));return (np.sin(2*np.pi*f*s)*.5+np.sin(2*np.pi*f*2.7*s)*.25+g.normal(0,.3,len(s))*np.exp(-s*220))*np.exp(-s*55)
def gira(t0,t1,v=.10,p=.30):
    k=0;t=t0
    while t<t1-.1:put(eff,t,scatto(620 if k%2 else 840),v);t+=p;k+=1
corde(I['porta']+.4,fine('porta'),[-8,-9,-4,-5,-8],.14)
corde(I['grata']+.3,fine('grata'),[-1,3,6,3],.14);put(eff,I['grata']+PA['tasso0'][1]-.5,fruscio(.4,900,4000),.22)
corde(I['lettere']+.3,fine('lettere'),[-8,-1,-10],.14);put(eff,I['lettere']+PA['alfonsoii1'][1],fruscio(.3,900,3000),.12)
a,b=PA['paggio0'];put(eff,I['monta']+a+(b-a)*.42,scatto(520,.2),.24);put(eff,I['monta']+b-.1,scatto(420,.2),.24);gira(I['monta']+b,fine('monta'),.12);corde(I['monta']+.3,fine('monta'),[-4,-1,4,8],.14)
for k in range(6):penna(I['bus']+.5+k*.3,I['bus']+.8+k*.3,.10)
u=I['bus']+2.6
while u<fine('bus')-.3:put(eff,u,scatto(760,.07),.09);u+=.95
corde(I['bus']+.4,fine('bus'),[-8,-4,-1,4,-1,-4],.13)
corde(I['bagnata']+.3,fine('bagnata'),[-8,-4,-10],.14);gira(I['bagnata']+PA['paggio1'][0]-.35,fine('bagnata'),.06)
corde(I['missione']+.4,fine('missione'),[-9,-4,-1,3,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
