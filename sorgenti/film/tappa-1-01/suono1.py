import json,numpy as np,soundfile as sf
import librosa
s=open('/root/s5d/integrazione-5d/video-apertura/versione-2/sorgenti/suono.py').read()
musica='/root/s5d/integrazione-5d/cinque-duchi-livello-1/sorgenti/src/musica.js'
a=s.index("S=[0,6");exec(s[:a].replace("D=105.8","D=55.0").replace('/mnt/project-files/cinque-duchi-livello-1/sorgenti/src/musica.js',musica).replace("json.loads(src[src.index('const BRANI = ')+14:].rsplit(';',1)[0])","json.JSONDecoder().raw_decode(src[src.index('const BRANI = ')+14:])[0]"))
T=json.load(open('tempi.json'));S=[0];[S.append(S[-1]+d) for d in T['dur']];PA=T['parla']
# 1 si cammina: il ballo del tutorial, leggero
brano('Belreguardo',.3,S[1]+.5,1,.07,.19,0,.15,.08);passi(.4,S[1]-1,.38,.09)
# 2-3 il santo sbiadito
for i,n in enumerate([3,-2,0,-5,-9]):put(mus,S[1]+.3+i*1.9,corda(n,3),.2)
melma(S[1]+1.0,S[2]+.4,.10,60)
# 4 il teatrino
put(eff,S[3],fruscio(.9,250,2200),.18);brano('Anello',S[3]+.35,S[4]-.1,1.0,.08,.18,0,.14,.12);put(eff,S[3]+4.3,rum(2.6,250,1100)*inv(int(2.6*SR),.5,.5),.07)
# 5 la Macchia striscia, si allunga fino alla parola, la inghiotte e ricade (stessi tempi di mangia() in scena1.js)
scala(S[4]+PA[5][0]+1.0,[10,15,19],.06,.2);m=S[4]+PA[5][1]-.35;melma(m,m+1.3,.34,40);put(eff,m+1.62,fruscio(.42,250,1900),.26);put(eff,m+2.08,goccia(),.6);put(eff,m+2.79,tonfo(),.5);melma(m+3.6,m+5.1,.26,40)
for i in range(6):put(mus,m+i*.27,corda([-12,-11,-9,-11][i%4],2),.2)
# 6 sette che cosa
b,e=PA[7]
for i,n in enumerate([-9,-2,-9,-4,-9,-2,-5]):put(mus,S[5]+.3+i*1.15,corda(n,3),.17)
for f in(T['pani'],T['metri']):scala(S[5]+b+(e-b)*f,[12,19],.05,.15)
# 7-8 l'invito
for i,n in enumerate([-9,-2,3,-5,2,7,-2]):put(mus,S[6]+.3+i*1.15,corda(n,3),.18)
scala(S[7]+1.7,[-2,3,7,10,15],.09,.22)
# 9 gli stendardi
brano('Belreguardo',S[8]+.2,S[9]+.3,.96,.10,.21,0,.17,.15);passi(S[8]+1.0,S[8]+4.3,.31,.10)
for i in range(7):put(eff,S[8]+.4+i*.34+(.5 if i else 0),goccia(.3),.35)
put(eff,S[9],fruscio(.8,150,1200),.3);scala(S[9]+.5,[-9,-2,3,7,10,15,19,22],.09,.3)
i=s.index("# riverbero corto");exec(s[i:s.index("o=np.stack")])
fondo=np.stack([L,R],1)
# voci: allineate, stesso volume, poca aria attorno; la musica si abbassa sotto
def carica(f,a,b):
    x,r=sf.read(f'../v5s/{f}.wav');x=x[int(a*r):int(b*r)];x=librosa.resample(x,orig_sr=r,target_sr=SR);n=int(.03*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);F*=q**4/(q**4+75.**4);x=np.fft.irfft(F,len(x));e=np.abs(x);g=x[e>e.max()*.05];return x*(.13/np.sqrt((g**2).mean()))
V=np.zeros(N)
for f,a,b,t in json.load(open('battute.json')):
    x=carica(f,a,b);i=int(t*SR);V[i:i+len(x)]+=x[:N-i]
amb=riv(V,.35);env=np.convolve((np.abs(V)>.01).astype(float),np.ones(int(.45*SR))/int(.45*SR),'same');duck=1-.62*np.clip(env*1.6,0,1)
fondo*=.42/np.abs(fondo).max();vs=np.stack([V+.22*(amb-V),V+.22*np.roll(amb-V,200)],1)
o=fondo*duck[:,None]+vs*1.35;o=np.tanh(o*1.15);o*=.89/np.abs(o).max();o*=np.clip((D-np.arange(N)/SR)/1.0,0,1)[:,None]
sf.write('audio.wav',o,SR,subtype='PCM_16')
m=V!=0;print('voce/fondo dB',round(20*np.log10(np.sqrt((vs[m]**2).mean())*1.35/np.sqrt(((fondo*duck[:,None])[m]**2).mean())),1))
