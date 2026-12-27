"""Le battute di un film. Si lancia dalla cartella del film (dove c'e' film.py); LAVORO = cartella di lavoro.
python3 ../attrezzi/voci.py            una prova per ogni battuta; seconda e terza solo se quella che c'e' non e' buona
python3 ../attrezzi/voci.py rif nome…  tre prove del riferimento di un personaggio nuovo"""
import torch,soundfile as sf,time,os,sys
QUI=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[QUI,os.getcwd()]
from personaggi import RIF,DESC,NARRATORE
from voxcpm import VoxCPM
W=os.environ.get('LAVORO','.');torch.set_num_threads(4)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False);r=m.tts_model.sample_rate
def fai(f,t,seme,lung,**k):
    if os.path.exists(f):return
    torch.manual_seed(seme);a=time.time();x=m.generate(text=t,cfg_value=2.0,inference_timesteps=10,max_len=lung,retry_badcase=False,**k);sf.write(f+'.p.wav',x,r);os.replace(f+'.p.wav',f);print(f,round(len(x)/r,2),'s in',round(time.time()-a),flush=True)
if sys.argv[1:2]==['rif']:
    os.makedirs(W+'/rif',exist_ok=True)
    for s in(1,2,3):
        for k in sys.argv[2:]:fai(f'{W}/rif/{k}_{s}.wav',f"({DESC[k]}){RIF[k]}",50*s+3,200)
else:
    from film import B
    os.makedirs(W+'/prove',exist_ok=True)
    from scegli import giudica
    buone=set()
    for s in range(1,4):
        for k,t in B.items():
            if k in buone:continue
            n=NARRATORE;w=f'{QUI}/../voci/{n}.wav';fai(f'{W}/prove/{k}_{s}.wav',t,100*s+7,180,prompt_wav_path=w,prompt_text=RIF[n],reference_wav_path=w)
            _,ok,riga=giudica(f'{W}/prove/{k}_{s}.wav',k,t);print(riga,flush=True)
            if ok:buone.add(k)
