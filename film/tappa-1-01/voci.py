import numpy as np, onnxruntime as ort, espeakng_loader as el, soundfile as sf
from phonemizer.backend.espeak.wrapper import EspeakWrapper as W
W.set_library(el.get_library_path()); W.set_data_path(el.get_data_path())
from phonemizer.backend import EspeakBackend as B
D='/tmp/film/voci/kokoro-multi-lang-v1_0/'
tk={}
for l in open(D+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); s,i=l.rsplit(' ',1); tk[s if s else ' ']=int(i)
V=np.fromfile(D+'voices.bin',dtype=np.float32).reshape(-1,510,256)
S=ort.InferenceSession(D+'model.onnx'); IN=[i.name for i in S.get_inputs()]
be=B('it',preserve_punctuation=True,with_stress=True,tie='^')
# espeak dà dittonghi all'inglese e due parole che si capiscono male: corrette dopo averle riascoltate con un riconoscitore vocale
GIUSTE=(('maʊrˈɛlio','mawrˈɛljo'),('trˈaʧːa','trˈatʧa'),('vʊˈɔi','vuˈɔi'),('fˌʊi','fˈui'),('ʊ','u'),('ɪ','i'))
def fon(t):
    p=be.phonemize([t],strip=True)[0]
    for a,b in (('t^ʃ','ʧ'),('d^ʒ','ʤ'),('t^s','ʦ'),('d^z','ʣ'),('^','')): p=p.replace(a,b)
    for a,b in GIUSTE: p=p.replace(a,b)
    return p
def di(t,sid,v,fonemi=None):
    p=fonemi or fon(t); x=[tk[c] for c in p if c in tk]; m=[c for c in p if c not in tk]
    if m: print('mancano',m)
    st=V[sid][len(x)][None]
    st=st.astype(np.float32); o=S.run(None,dict(zip(IN,[np.array([[0]+x+[0]],dtype=np.int64),st,np.array([v],dtype=np.float32)])))[0].ravel()
    k=np.where(np.abs(o)>.008)[0]; return p,o[max(0,k[0]-600):k[-1]+2400]
L=[("m1","Sono Maurelio.",36,.84),("m2","Di me si racconta molto, ma si sa poco.",36,.86),
("m3","Si dice che fui vescovo della Chiesa nata a Voghenza, poi passata sul Po.",36,.86),
("m4","Nessuno scritto del mio tempo parla di me.",36,.86),("m5","Restano un nome, e una festa.",36,.82),
("m6","Una traccia, da sola, non parla.",36,.82),("m7","Vuoi imparare a farla parlare?",36,.86),
("b1","Sì, proviamo.",17,.92)]
if __name__=='__main__':
    print(IN,V.shape)
    for n,t,s,v in L:
        p,a=di(t,s,v); sf.write(f'/tmp/film/v_{n}.wav',a,24000); print(n,round(len(a)/24000,2),p)
