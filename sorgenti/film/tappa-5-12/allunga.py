import numpy as np,soundfile as sf
x,r=sf.read('prove/paggio1_1.wav',dtype='float32');h=int(.01*r)
# marche dei periodi nella vocale, per correlazione
a,b=74*h,89*h;T=r/149;m=[a+int(np.argmax(x[a:a+int(T)]))]
while m[-1]+1.2*T<b:
    c=int(m[-1]+T);g=range(c-25,c+26);w=int(T/2);u=x[m[-1]-w:m[-1]+w];m.append(max(g,key=lambda i:float(np.dot(u,x[i-w:i+w]))))
print(len(m),np.diff(m))
D=.80;i0,i1=2,len(m)-3;t=0;o=np.zeros(int(r*(D+.2)));pos=[];N=int(D*r)
while t<N:
    q=t/N;k=i0+(i1-i0)*(q*2.0%1 if int(q*2.0)%2==0 else 1-(q*2.0%1)) if q<.9 else i0+(i1-i0)*(q-.9)/.1   # avanti e indietro nella vocale
    s=m[int(round(k))];f=149*(1+.055*np.sin(np.pi*min(1,q*1.05)*.5)+.006*np.sin(2*np.pi*5*t/r));P=int(r/f);W=2*P;g=x[s-P:s+P]*np.hanning(W)
    p=t+P;o[p-P:p+P]+=g*(1+.12*np.sin(np.pi*q));pos.append(p);t+=P
v=o[pos[0]:pos[-1]]
f=int(.006*r)
def cuci(A,B):
    w=np.linspace(0,1,f);return np.concatenate([A[:-f],A[-f:]*(1-w)+B[:f]*w,B[f:]])
A=x[58*h:m[i0]+f];C=x[m[i1]-f//2:112*h].copy();C[-int(.03*r):]*=np.linspace(1,0,int(.03*r))
E=x[114*h:].copy();E[:int(.004*r)]*=np.linspace(0,1,int(.004*r))
y=cuci(cuci(A,v.astype('float32')),C);y=np.concatenate([y,np.zeros(int(.30*r),'float32'),E]);sf.write('prove/paggio1_4.wav',y,r);print(len(y)/r)
