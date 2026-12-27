"""Mette in ordine i fotogrammi della loggia: bottega da 12 a 24 al secondo, poi la scena di san Maurelio (1445-1650) dopo il fotogramma 153."""
import os,shutil,subprocess as sp
a,b,A,B=291,375,581,749
shutil.rmtree('i0',ignore_errors=True);os.makedirs('i0')
sp.run(['ffmpeg','-v','error','-y','-framerate','12','-start_number',str(a),'-i','f12/%05d.jpg','-frames:v',str(b-a),'-c:v','ffv1','i0/a.mkv'],check=True)
sp.run(['ffmpeg','-v','error','-y','-i','i0/a.mkv','-vf','tpad=stop_mode=clone:stop=4,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none','-frames:v',str(B-A+1),'-start_number',str(A),'-q:v','2','i0/%05d.jpg'],check=True)
def src(i):
    f=f'f/{i:05d}.jpg'
    return f if os.path.exists(f) else f'i0/{i:05d}.jpg' if i/24<31.2-1e-6 else f'f24/{i:05d}.jpg' if i%2 else f'f12/{i//2:05d}.jpg'
shutil.rmtree('tutti_r',ignore_errors=True);os.makedirs('tutti_r')
for n,i in enumerate([*range(154),*range(1445,1651),*range(154,1445)]):
    assert os.path.exists(src(i)),i
    os.symlink('../'+src(i),f'tutti_r/{n:05d}.jpg')
