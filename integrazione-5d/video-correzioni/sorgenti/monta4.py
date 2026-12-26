import json,subprocess as sp,os
os.makedirs('tutti',exist_ok=True);N=round(76.2*24)
for i in range(N):
    f=f'f/{i:05d}.jpg' if os.path.exists(f'f/{i:05d}.jpg') else f'fb/{i:05d}.jpg';assert os.path.exists(f),i
    d=f'tutti/{i:05d}.jpg';os.path.lexists(d) and os.remove(d);os.symlink('../'+f,d)
T=json.load(open('testi.json'));cmd=['ffmpeg','-v','error','-y','-framerate','24','-i','tutti/%05d.jpg','-i','audio.wav'];fc="[0:v]scale=1280:720,format=yuv420p,fade=in:st=0:d=0.5[v0];"
for i,(a,b,*_) in enumerate(T):
    d=b-a;cmd+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',f'cart/{i}.png'];fc+=f"[{i+2}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,fade=out:st={d-.25:.3f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[c{i}];[v{i}][c{i}]overlay=eof_action=pass[v{i+1}];"
sp.run(cmd+['-filter_complex',fc+f'[v{len(T)}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]','-map','[o]','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','2150k','-bufsize','6400k','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k','-shortest','cap3.mp4'],check=True)
f=lambda s:f'{int(s//3600):02d}:{int(s//60)%60:02d}:{s%60:06.3f}'
open('cap3.vtt','w').write('WEBVTT\n\n'+'\n\n'.join(f'{f(a)} --> {f(b)}\n{(o[1]+": ") if len(o)>1 and o[1] else ""}{o[0]}' for a,b,_,*o in T)+'\n')
