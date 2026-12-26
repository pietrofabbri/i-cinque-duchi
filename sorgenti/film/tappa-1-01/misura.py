import sys,soundfile as sf,numpy as np,librosa
from speechmos import dnsmos
for f in sys.argv[1:]:
    x,r=sf.read(f,dtype='float32');y=librosa.resample(x,orig_sr=r,target_sr=16000);y=y/abs(y).max()*.9;f0=librosa.pyin(y,fmin=50,fmax=500,sr=16000)[0];q=f0[~np.isnan(f0)];m=dnsmos.run(np.tile(y,1+int(16000*9.1/len(y))),16000);print(f,round(len(x)/r,1),'sonoro',round(float(np.mean(~np.isnan(f0))),2),'F0',np.round(np.percentile(q,[10,50,90])),'mos',round(float(m['ovrl_mos']),2),round(float(m['sig_mos']),2))
