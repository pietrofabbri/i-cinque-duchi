"""Le battute: ogni personaggio parla con la voce della sua prova lunga (voci/), che fa da riferimento.
Per ogni battuta quattro prove; si tiene quella che si capisce meglio e col ritmo più vicino al parlato."""
import torch,soundfile as sf,time,os,sys
from voxcpm import VoxCPM
torch.set_num_threads(4);os.makedirs("prove",exist_ok=True)
RIF={'maurelio':("voci/maurelio.wav","Buongiorno a tutti. Io abitavo in un paese qui vicino, si chiama Voghenza. Se avete un momento, vi racconto com'era."),
'borso':("voci/borso.wav","Ma guarda un po' chi si vede! Questa piazza la conosco bene, ci passavo ogni mattina. E adesso, che cosa facciamo?"),
'paggio':("voci/paggio.wav","Vieni, ti faccio vedere una cosa. L'ho scritta ieri sul registro, ma adesso non si legge più. Secondo te che cosa c'era?")}
B={'paggio0':"Vieni! Maurèlio è là in fondo.",'borso0':"Dove? Non lo vedo.",'paggio1':"Lì! La Macchia lo sta cancellando.",'maurelio0':"Sono Maurèlio, uno dei patroni di Ferrara.",'maurelio1':"Dicono che fossi vescovo di Voghènza.",'maurelio3':"La mia festa è il sette...",'paggio2':"Ha mangiato la parola!",'borso1':"Sette pàni? Sette metri?",'maurelio4':"Un numero da solo non dice niente.",'maurelio5':"Mi aiutate?",'borso2':"Certo!"}
if __name__=='__main__':
    m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False);r=m.tts_model.sample_rate
    for s in map(int,sys.argv[1].split(",")):
        for k,t in B.items():
            w,p=RIF[k.rstrip('0123456789')];f=f'prove/{k}_{s}.wav'
            if os.path.exists(f) or (len(sys.argv)>2 and k not in sys.argv[2].split(',')):continue
            torch.manual_seed(100*s+7);a=time.time();x=m.generate(text=t,prompt_wav_path=w,prompt_text=p,reference_wav_path=w,cfg_value=2.0,inference_timesteps=10,max_len=60,retry_badcase=False);sf.write(f,x,r);print(f,round(len(x)/r,2),round(time.time()-a),flush=True)
