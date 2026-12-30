"""Linneo (film 408). Volto, parrucca chiara, abito color mattone e fiorellino all'occhiello dal ritratto di Alexander Roslin, 1775 (Nationalmuseum, Stoccolma)."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def linneo():
    F=Fig();O=V(0,2.46,.03);ca='#ecbe9c';cp='#d9cdb4'
    testa_vera(F,tuple(O),'linneo4','linneo4.jpg',cp,'#3a2c22',carne=ca,taglio='niente',collo=.08,largo=.120,uniforme=.94,luce=.4);calotta_capelli(F,O,cp,fronte=.185,lungo=-.12,spesso=.018,mosso=.006);sopracciglia(F,O,'#8a7358',.009)
    R=[]
    for s in(-1,1):
        for i,(y,z,r) in enumerate([(.10,.02,.062),(.02,.03,.066),(-.06,.02,.068),(-.15,.0,.070),(-.24,-.02,.066),(.06,-.10,.066),(-.03,-.11,.068),(-.12,-.12,.070),(-.21,-.12,.068)]):R.append(palla((s*(.285+.018*(i%2)),y,z),r,16,(.95,.86,1.15)))
    v,t=unisci(*R);F.add('riccioli',(v+O,t),cp,'pelo','testa');v,t=tubo([(0,-.05,-.31),(0,-.26,-.32),(0,-.44,-.28)],np.array([.075,.065,.03]),12);F.add('coda',(v+O,t),cp,'pelo','testa')
    abito_corto(F,'#8a3a2c','#9c4836',calze='#f2ece0',carne=ca,seme=427,mani=(.35,.65),polso=('#f6f0e2','lino'),mg='velluto',nb=8);pizzo_collo(F,lungo=.42)
    v=unisci(*[palla((.27+.05*a,1.80+.05*b,.335-.02*a),.020,8) for a,b in((-.6,.7),(.5,1),(.2,-.2))]);F.add('fiorellini',v,'#f3c8d2','lino','corpo');F.add('stelo_f',tubo([(.25,1.68,.36),(.27,1.80,.33)],.010,6),'#5a8a4a','lino','corpo')
    return F
if __name__=='__main__':salva(linneo=linneo)
