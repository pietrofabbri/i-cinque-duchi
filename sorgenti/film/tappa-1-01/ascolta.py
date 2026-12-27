import sys;from faster_whisper import WhisperModel
import soundfile as sf,numpy as np
def carica(f):
    x,r=sf.read(f,dtype='float32');x=x if x.ndim==1 else x.mean(1);n=int(len(x)*16000/r);return np.interp(np.arange(n)*r/16000,np.arange(len(x)),x).astype('float32')
m=WhisperModel('small',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    s,_=m.transcribe(carica(f),language='it',word_timestamps=True)
    print(f);[print(f'  {x.start:.2f}-{x.end:.2f} {x.text}  ', ' '.join(f"{w.word.strip()}@{w.start:.2f}" for w in x.words)) for x in s]
