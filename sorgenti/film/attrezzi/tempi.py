"""Dai file scelti alla scaletta: durata di ogni inquadratura, inizio e fine di ogni battuta, sottotitoli.
In film.py: QUADRI = [(nome, durata minima, [voce…])], voce = (chiave di B o None, segno, testo a schermo, pausa prima)."""
import json,sys,os,numpy as np,soundfile as sf
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.getcwd()]
from film import QUADRI;from personaggi import NOMI
W=os.environ.get('LAVORO','.')+'/'
def bordi(f):
    x,r=sf.read(f);e=np.convolve(np.abs(x),np.ones(int(.02*r))/int(.02*r),'same');q=np.where(e>e.max()*.04)[0];return round(max(0,q[0]/r-.04),2),round(min(len(x)/r,q[-1]/r+.10),2)
D={};PA={};T=[];BA=[];I=0
for n,mi,V in QUADRI:
    t=0;fs=[]
    for j,(k,sg,tx,pa) in enumerate(V):
        t+=pa;leg=1.2+.062*len(tx)          # tempo per leggere
        if k:a,b=bordi(f'{W}scelte/{k}.wav');d=b-a;PA[k]=[round(t,2),round(t+d,2)];BA.append([k,a,b,round(I+t,3)]);ch=NOMI[k.rstrip('0123456789')]
        else:d=leg;ch=''
        fs.append([I+t-.05,max(t+d+.4,t+leg),sg,tx,ch]);t+=d
    fine=max([mi,t+.5]+[f[1]+.05 for f in fs]);D[n]=round(fine,2)
    for j,f in enumerate(fs):f[1]=round(min(I+f[1],fs[j+1][0]-.05 if j+1<len(fs) else 1e9),2);f[0]=round(f[0],2)
    T+=fs;I=round(I+D[n],3)
json.dump(dict(dur=D,parla=PA,testi=T),open('tempi.json','w'),ensure_ascii=False,indent=0);json.dump(BA,open('battute.json','w'));print('durata',I)
i=0
for n,d in D.items():print(f'{i:6.1f} {n} {d}');i+=d
print([(f[3],round(f[1]-f[0],1),round(1.2+.062*len(f[3]),1)) for f in T if f[1]-f[0]<1.15+.062*len(f[3])])
