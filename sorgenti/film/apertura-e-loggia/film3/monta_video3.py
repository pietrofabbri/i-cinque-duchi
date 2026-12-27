import json,subprocess as sp,os,shutil
os.chdir('/home/user/film3')
# da 12 a 24 pose al secondo, una scena per volta: gli stacchi restano netti
INI=[24.2,31.2,40.6]
import math
for q in(0,):
    a,b=(math.ceil(INI[q+k]*12-1e-6) for k in(0,1));A,B=(round(INI[q+k]*24) for k in(0,1));B=B;d=f'i{q}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
    sp.run(['ffmpeg','-v','error','-y','-framerate','12','-start_number',str(a),'-i','f12/%05d.jpg','-frames:v',str(b-a),'-c:v','ffv1',d+'/a.mkv'],check=True)
    sp.run(['ffmpeg','-v','error','-y','-i',d+'/a.mkv','-vf','tpad=stop_mode=clone:stop=4,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none','-frames:v',str(B-A+1),'-start_number',str(A),'-q:v','2',d+'/%05d.jpg'],check=True)
os.makedirs('tutti',exist_ok=True);N=round(60.2*24)
for i in range(N):
    f=f'f/{i:05d}.jpg'
    if not os.path.exists(f):f=f'i0/{i:05d}.jpg' if i/24<INI[1]-1e-6 else f'f24/{i:05d}.jpg' if i%2 else f'f12/{i//2:05d}.jpg'
    assert os.path.exists(f),i
    d=f'tutti/{i:05d}.jpg'
    if os.path.lexists(d):os.remove(d)
    os.symlink('../'+f,d)
T=json.load(open('testi.json'));cmd=['ffmpeg','-v','error','-y','-framerate','24','-i','tutti/%05d.jpg','-i','audio.wav']
fc="[0:v]scale=1280:720,format=yuv420p[v0];"
for i,(a,b,*_) in enumerate(T):
    d=b-a;cmd+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',f'cart/{i}.png'];fc+=f"[{i+2}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,fade=out:st={d-.25:.3f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[c{i}];[v{i}][c{i}]overlay=eof_action=pass[v{i+1}];"
sp.run(cmd+['-filter_complex',fc+f'[v{len(T)}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]','-map','[o]','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','2150k','-bufsize','6400k','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k','-shortest','ponte.mp4'],check=True)
f=lambda s:f'{int(s//3600):02d}:{int(s//60)%60:02d}:{s%60:06.3f}'
open('sottotitoli.vtt','w').write('WEBVTT\n\n'+'\n\n'.join(f'{f(a)} --> {f(b)}\n{(o[2]+": ") if len(o)>2 and o[2] else ""}{o[1]}' for a,b,*o in T)+'\n')
