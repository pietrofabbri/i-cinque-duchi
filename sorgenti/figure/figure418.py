"""Solimano il Magnifico (film 418). Nel ritratto di Vienna (cerchia di Tiziano) e' di profilo: turbante enorme, naso lungo, baffi scuri, caffettano rosso sotto un mantello nero. Il volto di fronte non c'e': e' ricostruito partendo da un altro viso magro, con il naso allungato, quindi inventato."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def solimano():
    F=Fig();O=V(0,2.46,.03);ca='#dba57e';cp='#2a1c16'
    testa_vera(F,tuple(O),'solimano4','cesare-tuscolo.jpg',cp,'#3a2418',carne=ca,taglio='niente',collo=.10,largo=.112,uniforme=.96,luce=.5);sopracciglia(F,O,cp,.010);baffi(F,O,cp,giu=-.185,largo=.12,sp=.022)
    turbante(F,O,'#f6efdc',r=(.45,.31,.44),y=.29,giri=40);F.add('calotto',palla(tuple(O+V(0,.56,-.02)),.12,18,(1,.8,1)),'#a8322c','velluto','testa');F.add('piuma',tubo([tuple(O+V(.16,.36,.40)),tuple(O+V(.22,.58,.38)),tuple(O+V(.34,.78,.28))],np.array([.018,.034,.010]),8),'#5a2a24','pelo','testa');F.add('spilla',palla(tuple(O+V(.16,.34,.42)),.034,12),'#d3a043','oro','testa')
    corpo(F,'#c2413a',mat='broccato',seme=418,pieghe=14,carne=ca,mani=(.55,.35),sc='#c99a45',man='#c2413a',mm='broccato',cinta='#d3a043');mantello(F,'#26222a',seme=419,apre=.62,orlo='#6a4a34',largo=.055);y=np.linspace(1.92,1.42,7);r=raggio(LUNGA,y);F.add('bottoni',unisci(*[palla((0,a,b*.87+.03),.024,10) for a,b in zip(y,r)]),'#d3a043','oro','corpo')
    return F
if __name__=='__main__':salva(solimano=solimano)
