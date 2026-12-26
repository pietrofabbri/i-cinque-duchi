import librosa,numpy as np,sys
for f in sys.argv[1:]:
    x,r=librosa.load(f,sr=16000);p,v,_=librosa.pyin(x,fmin=60,fmax=500,sr=r,frame_length=1024);p=p[v];print(f,[int(np.percentile(p,q)) for q in(10,50,90)])
