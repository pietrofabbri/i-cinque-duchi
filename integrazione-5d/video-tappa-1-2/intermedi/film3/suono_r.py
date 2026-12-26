s=open('/home/user/film/suono.py').read();a=s.index("S=[0,6");exec(s[:a].replace("D=105.8","D=68.7833").replace("json.loads(src[src.index('const BRANI = ')+14:].rsplit(';',1)[0])","json.JSONDecoder().raw_decode(src[src.index('const BRANI = ')+14:])[0]"))
_put=put
def put(b,t,x,v=1):return _put(b,t+(8.5833 if t>=6.39 else 0),x,v)
S=[0,6.4,11.8,16.8,24.2,31.2,40.6,48.2,55.8]
# piazza: i dati tornano
for i in range(3):scala(.5+i*.7,[[10,15],[12,17],[15,19]][i],.06,.22);penna(.5+i*.7,1.3+i*.7,.09)
scala(.3,[-9,-2,3,7,10,15],.1,.18);brano('Leoncello',2.6,6.2,1.1,.07,.19,0,.14);melma(3.8,6.4,.22,58);ali(3.4,.2)
# san Maurelio
_p=put;put=_put
brano('Leoncello',6.5,11.6,1.05,.06,.17,0,.13);melma(10.8,15,.26,56)
put=_p
# la fuga
melma(6.4,9.7,.34,56);passi(7.7,11.6,.26,.13)
for i in range(18):put(mus,6.5+i*.28,corda([-9,-2,-9,-4][i%4],2),.20)
put(eff,9.55,goccia(),.6);scala(9.7,[3,7,10,15,19],.07,.2)
# si volta pagina
put(eff,11.8,fruscio(1.6,250,1500),.10);put(eff,13.2,fruscio(1.3,900,6000),.26);put(eff,15.2,fruscio(1.4,250,1500),.09);scala(13.3,[-2,5,10,12,17,22],.12,.2)
# 1473
brano('Belreguardo',16.6,30.9,1,.10,.2,0,.16,.12)
def tin(v=.4,f=2900):
    t=np.arange(int(SR*.5))/SR;return v*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*d)*g for k,d,g in((1,11,1),(1.52,16,.6),(2.31,24,.4)))
for q in(0,1,2,3,4,5):put(eff,24.75+q*1.15,tin(.35,2700+q*60),.5)
# il grano, continuo; le monete, una per una
n=int(5.0*SR);x=rum(5.0,1600,7500)*(1+.25*np.sin(np.arange(n)/SR*9))*inv(n,.15,.35);put(eff,31.2,x,.17)
g=np.arange(int(4.6*SR))/SR;f=np.cumsum(146.8*2**(g/4.6*7/12))/SR;put(mus,31.4,np.sin(2*np.pi*f)*inv(len(g),.5,.6)+.25*np.sin(4*np.pi*f)*inv(len(g),.5,.6),.07)
for i in range(6):put(eff,31.2+5.0+i*.62+.46,tin(.6,2500),.8);put(mus,31.2+5.46+i*.62,corda([3,5,7,8,10,15][i],3),.27)
# i conti
melma(41.2,45.9,.32,54)
for i in range(12):put(mus,41.0+i*.38,corda([-12,-11,-9,-11][i%4],2.4),.18)
for i in range(13):put(eff,40.6+5.0+(i+1)/13*1.9,tin(.3,2300),.35);put(mus,45.6+(i+1)/13*1.9,corda([3,5,7,8,10,12,14,15,17,19,20,22,27][i],2.4),.17)
# la Loggia, e il titolo
melma(48.2,55.6,.17,50);brano('Belreguardo',49.4,56,.96,.10,.21,0,.17,.15);passi(49.8,54.5,.31,.10)
for i in range(7):put(eff,50.6+i*.4,goccia(.3),.35)
put(eff,55.8,fruscio(.8,150,1200),.3);scala(56.35,[-9,-2,3,7,10,15,19,22],.09,.3)
exec(s[s.index("# riverbero corto"):].replace("range(0,105,3)","range(0,66,3)").replace("audio.wav","audio_r.wav"))
