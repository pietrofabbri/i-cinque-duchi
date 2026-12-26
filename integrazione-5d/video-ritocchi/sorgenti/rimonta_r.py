import json,subprocess as sp,sys
A=sys.argv[1]=='A'
T=json.load(open('testiA_r.json' if A else 'testi_r.json'));o=0 if A else 20
v='/home/user/film2/tutti/%05d.jpg' if A else 'tutti_r/%05d.jpg';w='/home/user/film/audio.wav' if A else 'audio_r.wav'
fc="[0:v]scale=1280:720,format=yuv420p"+(",eq=gamma=1.14:saturation=1.04:enable='lt(t,17.8)',fade=in:st=0:d=0.8:enable='lt(t,1)',fade=out:st=22.3:d=1.2:color=0x0c0a14:enable='between(t,22.2,23.79)'" if A else "")+"[v0];"
cmd=['ffmpeg','-v','error','-y','-framerate','24','-i',v,'-i',w]
for i,(a,b,*_) in enumerate(T):
    d=b-a;cmd+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',f'cart_r/{i+o}.png'];fc+=f"[{i+2}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,fade=out:st={d-.25:.3f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[c{i}];[v{i}][c{i}]overlay=eof_action=pass[v{i+1}];"
n='apertura4' if A else 'ponte3'
sp.run(cmd+['-filter_complex',fc+f'[v{len(T)}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]','-map','[o]','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','2150k','-bufsize','6400k','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k','-shortest',n+'.mp4'],check=True)
f=lambda s:f'{int(s//3600):02d}:{int(s//60)%60:02d}:{s%60:06.3f}'
open(n+'.vtt','w').write('WEBVTT\n\n'+'\n\n'.join(f'{f(a)} --> {f(b)}\n{(r[2]+": ") if len(r)>2 and r[2] else ""}{r[1]}' for a,b,*r in T)+'\n')
