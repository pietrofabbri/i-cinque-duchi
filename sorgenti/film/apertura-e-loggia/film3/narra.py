"""Mette la voce narrante sopra la musica di apertura (A) o loggia (B). La musica si abbassa mentre il narratore parla."""
import json,sys,numpy as np,soundfile as sf,subprocess as sp
A=sys.argv[1]=='A';T=json.load(open('testiA_r.json' if A else 'testi_r.json'));k='a' if A else 'b'
V='/root/film/v7s/' if len(sys.argv)<3 else sys.argv[2]
m,r=sf.read('/home/user/film/audio.wav' if A else 'audio_r.wav',dtype='float32')
if m.ndim==1:m=np.stack([m,m],1)
voce=np.zeros(len(m),'float32')
for i,(a,b,*_) in enumerate(T):
    f=f'{V}{k}{i:02d}_1.wav'
    p=sp.run(['ffmpeg','-v','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=70','-ar',str(r),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(p,'float32').copy();e=np.sqrt(np.mean(x[abs(x)>abs(x).max()*.05]**2));x*=.18/e
    d=len(x)/r;fine=T[i+1][0] if i+1<len(T) else len(m)/r;t=a+min(.35,max(0,(b-a-d)/2))
    if t+d>fine+.05:print('SFORA',i,round(t+d-fine,2),T[i][3])
    j=int(t*r);n=min(len(x),len(m)-j);voce[j:j+n]+=x[:n]
q=int(r*.02);env=np.repeat(np.sqrt(np.convolve(voce**2,np.ones(q)/q,'same')[::q])>.004,q)[:len(m)].astype('float32');env=np.pad(env,(0,len(m)-len(env)))
g=int(r*.35);c=np.cumsum(np.pad(env,(g,0)));env=(c[g:]-c[:-g])/g;env=np.clip(np.roll(env,-g//2)*1.6,0,1)
o=m*(1-.78*env[:,None])+voce[:,None];rm=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);z=env>.9
print('voce/fondo dB',round(rm(voce[z])-rm((m*(1-.78*env[:,None])).mean(1)[z]),1),'picco',abs(o).max().round(2))
n='narrA.wav' if A else 'narrB.wav';sf.write('t.wav',o,r,subtype='FLOAT')
sp.run(['ffmpeg','-v','error','-y','-i','t.wav','-af','alimiter=limit=0.84:level=false',n],check=True)
