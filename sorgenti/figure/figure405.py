"""Akbar (film 405). Volto da una miniatura di Govardhan, circa 1630, dipinta dopo la sua morte (Metropolitan Museum): turbante arancione, baffi, veste bianca, fusciacca, collana di perle. Il profilo e' stato girato di fronte, quindi una parte del volto e' ricostruita."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def akbar():
    F=Fig();O=V(0,2.46,.03);ca='#c08a5e';cp='#4a3a34'
    testa_vera(F,tuple(O),'akbar4','akbar-govardhan.jpg',cp,'#33201a',carne=ca,taglio='niente',collo=.07,largo=.122,uniforme=.96,luce=.45);calotta_capelli(F,O,cp,fronte=.12,lungo=-.10);sopracciglia(F,O,'#33241f',.011);baffi(F,O,'#3a2a24',giu=-.150,largo=.105,sp=.017)
    turbante(F,O,'#e0862f',r=(.335,.150,.330),y=.255,giri=60,gemma='#a3202f')
    F.add('fascia_t',tubo(np.stack([.315*np.sin(u),.215+.05*np.sin(u),-.045+.312*np.cos(u)],-1)+O,.030,10),'#a3202f','velluto','testa')
    v,t=tubo([(.02,.30,.27),(.03,.46,.25),(.00,.60,.16)],np.array([.020,.030,.008]),10);F.add('pennacchio',(v+O,t),'#f3ead6','pelo','testa')
    P=[(2.05,.17,0),(1.98,.32,0),(1.86,.425,.005),(1.60,.425,.03),(1.36,.385,.05),(1.26,.40,.06),(1.0,.52,.09),(.62,.66,.12),(.50,.70,.13)]
    corpo(F,'#f6eede',P=P,seme=405,pieghe=26,carne=ca,mani=(.4,.25),sc='#a3202f',manica=1.2)
    for s in(-1,1):F.add('calzone_'+('s' if s<0 else 'd'),tubo([(s*.2,.62,.0),(s*.2,.35,.01),(s*.2,.10,-.01)],np.array([.17,.14,.085]),16),'#e0a63a','broccato','piede_'+('s' if s<0 else 'd'))
    r=raggio(P,1.33)+.03
    for i,c in enumerate(('#7a4a8a','#e0862f','#c9a24a')):F.add('fusciacca%d'%i,tubo(np.stack([r*np.sin(u),1.385-.045*i-.02*np.cos(u),.05+r*.87*np.cos(u)],-1),.032,10),c,'velluto','corpo')
    for s,c in((-.05,'#e0862f'),(.07,'#7a4a8a')):F.add('lembo%d'%(s>0),unisci(*[tubo([(s+.022*k,1.32,.455),(s+.03*k,1.05,.55),(s+.034*k,.82,.62)],np.array([.020,.024,.022]),7) for k in(-2,-1,0,1,2)]),c,'broccato','corpo')
    F.add('scollo_v',tubo(np.array([(-.13,2.05,.19),(-.04,1.86,.375),(.10,1.66,.425),(.26,1.52,.36)]),.017,8),'#c9a24a','oro','corpo')
    collana(F,'#f4efe4',y=1.66,mat='perla',n=27,r=.022,z=.435,w=.26);collana(F,'#a3202f',y=1.74,mat='gemma',n=15,r=.020,z=.425,w=.22) if 0 else None
    return F
if __name__=='__main__':salva(akbar=akbar)
