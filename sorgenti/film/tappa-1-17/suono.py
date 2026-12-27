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
corde(I['casa']+.4,fine('casa'),[-9,-6,-2,3,-2,-6],.14);put(eff,I['casa']+PA['marfisa0'][0]-.2,fruscio(.3,200,900),.12)
b=PA['marfisa1'][1]
for i in range(3):penna(I['verso']+b-.1+i*.45,I['verso']+b+.25+i*.45,.13)
corde(I['verso']+b,fine('verso'),[-8,-1,4,8],.16)
gira(I['guardia'],I['guardia']+PA['borso0'][1],.07);corde(I['guardia']+.3,fine('guardia'),[-9,-6],.13)
o=I['spento']+DUR['spento']*.34;put(eff,o,scatto(240,.3),.28);corde(o+.3,fine('spento'),[3,-2,-6,-9],.14)
corde(I['alba']+.3,fine('alba'),[-8,-4,-1,4],.14);put(eff,I['alba']+PA['paggio0'][1]-.4,scatto(420,.2),.24);gira(I['alba']+PA['paggio0'][1],fine('alba'),.11)
for i in range(3):penna(I['diversa']+.45+i*.5,I['diversa']+.8+i*.5,.12)
penna(I['diversa']+PA['marfisa2'][0],I['diversa']+PA['marfisa2'][0]+.7,.16);corde(I['diversa']+.4,fine('diversa'),[-8,-1,-10],.14)
gira(I['missione'],fine('missione'),.05);corde(I['missione']+.4,fine('missione'),[-8,-4,-1,4,-1],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
