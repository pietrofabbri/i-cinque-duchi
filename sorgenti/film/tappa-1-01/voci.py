"""Le battute del film, lette tutte dalla voce narrante in prima persona. Più prove per battuta."""
import torch,soundfile as sf,time,os,sys
from voxcpm import VoxCPM
torch.set_num_threads(4);os.makedirs('prove',exist_ok=True)
RIF=('../voci/narratore.wav','Mi chiamo Salinguerra, e devo uscire a trattare. Borso mi chiede: e se è una trappola? Può darsi. Ma vado lo stesso. La mia gente ha una canzone, e nessuno la canta più giusta. La affido a lui.')
B={'paggio0': 'Vieni, dico al duca. Maurèlio è là in fondo.', 'borso0': 'Io guardo, ma non lo vedo.', 'paggio1': 'È lì. La Macchia lo sta cancellando.', 'maurelio0': 'Mi chiamo Maurèlio. Sono uno dei patroni di Ferrara.', 'maurelio1': 'Dicono che fossi vescovo di Voghènza.', 'maurelio3': 'La mia festa è il sette...', 'paggio2': 'Ha mangiato la parola!', 'borso1': 'Sette che cosa, chiedo io? Pàni? Metri?', 'maurelio4': 'Un numero da solo non dice niente.', 'maurelio5': 'Mi aiutate?', 'borso2': 'Certo che lo aiuto.'}
if __name__=='__main__':
    m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False);r=m.tts_model.sample_rate
    for s in map(int,sys.argv[1].split(",")):
        for k,t in B.items():
            w,p=RIF;f=f'prove/{k}_{s}.wav'
            if os.path.exists(f) or (len(sys.argv)>2 and k not in sys.argv[2].split(',')):continue
            torch.manual_seed(100*s+7);a=time.time();x=m.generate(text=t,prompt_wav_path=w,prompt_text=p,reference_wav_path=w,cfg_value=2.0,inference_timesteps=10,max_len=180,retry_badcase=False);sf.write(f,x,r);print(f,round(len(x)/r,2),round(time.time()-a),flush=True)
