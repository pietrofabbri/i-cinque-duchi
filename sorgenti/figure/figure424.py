"""Zheng He (film 424). Nessun ritratto dal vero. Volto in prestito dal ritratto dell'imperatore Yongle, che lo mando' per mare: quindi inventato, senza barba ne baffi (era un eunuco). Veste rossa da alto funzionario e berretto nero con le due ali, come nei ritratti Ming."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def zhenghe():
    F=Fig();O=V(0,2.46,.03);ca='#dcae84';cp='#1d1715'
    testa_vera(F,tuple(O),'zhenghe4','yongle-senza-baffi.jpg',cp,'#22160f',carne=ca,taglio='niente',collo=.08,largo=.126,uniforme=.95,luce=.5);sopracciglia(F,O,cp,.012);calotta_capelli(F,O,cp,fronte=.21,lungo=-.06)
    F.add('berretto',palla(tuple(O+V(0,.235,-.05)),.318,40,(1,.60,1.0)),'#1c1a22','velluto','testa');F.add('berretto_alto',palla(tuple(O+V(0,.42,-.14)),.20,30,(1,.85,.85)),'#1c1a22','velluto','testa');w=np.linspace(0,2*np.pi,80);F.add('fascia',tubo(np.stack([.318*np.sin(w),.235+0*w,-.05+.322*np.cos(w)],-1)+O,.028,9),'#2c2934','lino','testa')
    for s in(-1,1):F.add('ala_'+('s' if s<0 else 'd'),palla(tuple(O+V(s*.54,.245,-.20)),.25,26,(1,.22,.08)),'#1c1a22','velluto','testa')
    corpo(F,'#b3262e',seme=424,pieghe=14,carne=ca,cinta='#7fb0a0',mani=(.4,.35),sc='#1c1a22',manica=1.40,man='#b3262e',polso=('#f6f0e2','lino'),scollo='#f6f0e2');P=LUNGA
    F.add('quadro',unisci(*[tubo([(-.17,1.60+.045*k,float(raggio(P,1.60+.045*k))*.87+.045),(0,1.60+.045*k,float(raggio(P,1.60+.045*k))*.87+.075),(.17,1.60+.045*k,float(raggio(P,1.60+.045*k))*.87+.045)],.024,8) for k in range(8)]),'#2f6f8a','lino','corpo');F.add('gru',unisci(palla((0,1.76,.515),.060,16,(1.3,.7,.5)),tubo([(.05,1.78,.52),(.09,1.84,.51),(.07,1.89,.50)],.012,7),tubo([(-.05,1.77,.51),(-.13,1.83,.49)],np.array([.030,.008]),7),tubo([(-.01,1.72,.52),(-.02,1.64,.52)],.008,6)),'#f8f4e8','lino','corpo');F.add('bordo_q',tubo(np.array([(-.18,1.58,.42),(0,1.58,.465),(.18,1.58,.42),(.18,1.94,.36),(0,1.94,.42),(-.18,1.94,.36),(-.18,1.58,.42)]),.012,6),'#d3a043','oro','corpo')
    return F
if __name__=='__main__':salva(zhenghe=zhenghe)
