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
for r in range(8):penna(I['archivio']+.4+r*.28,I['archivio']+.8+r*.28,.10)
corde(I['archivio']+.4,fine('archivio'),[-8,-3,1,4],.15)
D=DUR['monta']-.5
for k in range(6):put(eff,I['monta']+D*(k*.11+.40),scatto(500+90*k,.14),.20)
corde(I['monta']+.4,fine('monta'),[-8,-4,-1,-4,-8,-4],.14)
for k in('borso0','borso1'):put(eff,I['parti']+PA[k][1]+.15,scatto(300,.16),.16)
corde(I['parti']+PA['prisciani1'][0],fine('parti'),[-3,1,4],.13)
for k in range(3):penna(I['ciclo']+.15+k*.35,I['ciclo']+.5+k*.35,.12)
u=I['ciclo']+1.6
while u<fine('ciclo')-.2:put(eff,u,scatto(700),.09);u+=1/(.62*3)
corde(I['ciclo']+.4,fine('ciclo'),[-8,-4,-1,4,-1,-4],.13)
a,b=PA['borso2'];put(eff,I['muove']+a+(b-a)*.93,scatto(380,.2),.28);gira(I['muove']+b,fine('muove'),.13);corde(I['muove']+b,fine('muove'),[4,8,11,16],.20)
gira(I['sempre'],fine('sempre'),.09);corde(I['sempre']+PA['prisciani2'][0],fine('sempre'),[-9,-10],.15)
b=PA['prisciani3'][1];gira(I['memoria'],I['memoria']+b,.10);put(eff,I['memoria']+b+.12,scatto(260,.25),.20);corde(I['memoria']+PA['prisciani4'][0],fine('memoria'),[-8,-1,4,3],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
