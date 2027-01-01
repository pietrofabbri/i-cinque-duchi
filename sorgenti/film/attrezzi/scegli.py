"""Per ogni battuta sceglie la prova migliore: parole capite, ritmo, naturalezza (DNSMOS), altezza riconoscibile (una voce roca perde .4). voci.py usa giudica() per sapere se serve un'altra prova."""
import glob,re,difflib,json,shutil,os,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
from speechmos import dnsmos
from num2words import num2words
import sys;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.getcwd()];import film;from film import B;from personaggi import ALT;W=os.environ.get("LAVORO",".")+"/"
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);n=lambda s:re.sub(r'[^a-z0-9 ]','',re.sub(r'\d+',lambda q:num2words(int(q[0]),lang='it'),s).lower().replace('è','e').replace('ì','i').replace('ù','u')).split()
def giudica(f,k,t):
    """voto, buona (non serve rifarla), riga da leggere"""
    x,r=sf.read(f,dtype='float32');y=librosa.resample(x,orig_sr=r,target_sr=16000);s=''.join(q.text for q in m.transcribe(y,language='it')[0]);a=difflib.SequenceMatcher(None,''.join(n(s)),''.join(n(t))).ratio()
    e=np.convolve(abs(x),np.ones(960)/960,'same');q=np.where(e>e.max()*.04)[0];d=(q[-1]-q[0])/r;rit=len(''.join(n(t)))/d;z=y/abs(y).max()*.9;mos=dnsmos.run(np.tile(z,1+int(16000*9.1/len(z))),16000)['ovrl_mos']
    f0,_,_=librosa.pyin(y,fmin=60,fmax=450,sr=16000);p=f0[~np.isnan(f0)];st=12*np.log2(p/np.median(p));fine=np.median(st[-8:]) if len(st) else 0;alt=abs(12*np.log2(np.median(p)/ALT['narratore']))
    v=a*4+float(mos)*.6-abs(rit-13.5)*.05-max(0,alt-2)*.08-(0 if len(p) else .4)+(9 if getattr(film,'TENERE',{}).get(k)==int(f[-5]) else 0)
    return v,a>=.97 and mos>=(3.0 if d>1.3 else 2.4) and 9.5<=rit<=16.5 and alt<=3 and st.std()>=2,f'{f} capito {a:.2f} «{s.strip()}» dur {d:.2f} ritmo {rit:.1f} mos {mos:.2f} F0 {np.median(p):.0f} var {st.std():.1f} fine {fine:+.1f}'
if __name__=='__main__':
    os.makedirs(W+'scelte',exist_ok=True)
    for k,t in B.items():
        R=[]
        for f in sorted(q for q in glob.glob(W+f'prove/{k}_*.wav') if not q.endswith('.p.wav')):v,_,riga=giudica(f,k,t);R.append((v,f));print(riga,flush=True)
        if R:v,f=max(R);shutil.copy(f,W+f'scelte/{k}.wav');print('  ->',f)
