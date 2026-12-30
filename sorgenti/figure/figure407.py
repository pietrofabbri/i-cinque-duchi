"""Leibniz (film 407). Volto dal ritratto di Christoph Bernhard Francke, circa 1695 (Herzog Anton Ulrich-Museum, Braunschweig): parrucca scura e lunga, cravatta bianca. L'abito e' generico dell'epoca."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def leibniz():
    F=Fig();O=V(0,2.46,.03);ca='#e3b48e';cp='#33241c'
    testa_vera(F,tuple(O),'leibniz4','leibniz-francke.jpg',cp,'#4a4036',carne=ca,taglio='niente',collo=.08,largo=.120,uniforme=.94,luce=.5);sopracciglia(F,O,'#4a362a',.010)
    def par(p):
        x,y,z=p[...,0],p[...,1],p[...,2];ax=np.abs(x);d=ell(p,(0,.10,-.06),(.335,.330,.330));q=np.stack([ax,y,z],-1);d=su(d,cap(q,(.255,.12,-.02),(.330,-.34,.05),.115,.150),.05);d=su(d,cap(p,(0,.0,-.22),(0,-.42,-.20),.20,.24),.06)
        d=d-.030*np.sin(ax*34+y*9)*np.sin(y*36+ax*13)*np.cos(z*30)-.010*np.sin(y*78+ax*40)
        vi=np.maximum(ax-.200-.02*np.cos(y*20),y-.185+.55*np.maximum(0,ax-.02));vi=np.maximum(vi,-(z-.0));d=ss(d,vi,.025);return np.maximum(d,-ell(p,(0,.02,-.03),(.225,.275,.255)))
    attacca(F,'parrucca',par,(-.56,-.68,-.52),(.56,.50,.40),.0115,O,cp,'pelo')
    abito_corto(F,'#5a3f34','#8f7a4a',calze='#d8d0bc',carne=ca,seme=417,orlo='#c9a24a',mani=(.4,.25),polso=('#f6f0e2','lino'),sc='#1c1614');pizzo_collo(F)
    return F
if __name__=='__main__':salva(leibniz=leibniz)
