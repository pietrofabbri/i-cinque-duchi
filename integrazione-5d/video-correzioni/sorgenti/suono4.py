s=open('/home/user/film/suono.py').read();a=s.index("S=[0,6");exec(s[:a].replace("D=105.8","D=76.2").replace("json.loads(src[src.index('const BRANI = ')+14:].rsplit(';',1)[0])","json.JSONDecoder().raw_decode(src[src.index('const BRANI = ')+14:])[0]"))
S=[0,6,14,22,27,42.6,50,61,71.6]
brano('Belreguardo',.2,5.8,1,.09,.2,0,.15,.10);scala(3.0,[10,8,7],.12,.16)
# il conto con il nome coperto
melma(6.1,9.4,.22,54)
for i,n in enumerate([3,2,0,-5,-2,-5,-9]):put(mus,6.3+i*1.05,corda(n,3),.22)
# il fiume: acqua, remi, tamburo che cresce
n=int(8*SR);x=rum(8,120,900)*(1+.35*np.sin(np.arange(n)/SR*2.1))*inv(n,.5,.5);put(eff,14,x,.16)
for i in range(4):put(mus,14.2+i*.95,corda([-9,-12][i%2],3),.24)
for i in range(8):
    t=17.8+i*.52;put(mus,t,tamb(),.14+.022*i);put(mus,t+.26,tamb(.5),.12+.02*i);put(mus,t,corda([-9,-9,-7,-9,-5,-7,-4,-2][i],2.4),.22)
for i in range(3):put(eff,17.9+i*1.047*1.0,fruscio(.7,250,1700),.24)
scala(20.9,[-9,-2,3,7,10],.1,.22)
# si volta pagina
put(eff,22,fruscio(1.4,250,1500),.10);put(eff,23.4,fruscio(1.3,900,6000),.26);put(eff,25.2,fruscio(1.4,250,1500),.09);scala(23.5,[-2,5,10,12,17,22],.12,.2)
# la strada del 1240
brano('Leoncello',26.9,42.5,1.25,.07,.19,0,.15,.07);passi(36.8,42.4,.33,.11);put(eff,27,rum(15.6,200,900)*inv(int(15.6*SR),1,1),.035)
# dialogo: da qui tutto e' 7,2 s piu' avanti
_p=put
def put(b,t,*a,**k):return _p(b,t+7.2,*a,**k)
brano('Anello',35.6,46.5,1.5,0,.15,0,.12)
# arriva il signore della piazza
for i in range(6):put(mus,47.4+i*.58,tamb(),.24);put(mus,47.4+i*.58,corda([-12,-5][i%2],3),.18)
passi(47.4,50.8,.49,.17)
for t in np.arange(47.5,50.8,.49):put(eff,t,rum(.12,3800,9000)*np.exp(-np.linspace(0,7,int(SR*.12))),.07)
scala(51.0,[-9,-2,3,10],.1,.24)
# i segni
put(mus,54.0,corda(3,3),.3);put(mus,54.0,corda(10,3),.26);put(eff,54.0,tonfo(.35),.5);put(eff,56.8,fruscio(1.0,300,2000),.12);put(mus,57.6,corda(-2,3),.26);put(mus,57.6,corda(5,3),.2)
for i in range(4):put(mus,55.1+i*.6,corda([7,10,7,3][i],2.4),.12)
melma(60.6,64.4,.34,54);passi(62.1,64.3,.25,.12)
for i in range(13):put(mus,60.9+i*.27,corda([-9,-2,-9,-4][i%4],2),.18)
put(eff,64.4,fruscio(.8,150,1200),.3);scala(64.95,[-9,-2,3,7,10,15,19,22],.09,.3)
put=_p
exec(s[s.index("# riverbero corto"):].replace("range(0,105,3)","range(0,74,3)").replace("audio.wav","/home/user/film4/audio.wav"))
