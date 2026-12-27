"""Fotogrammi + audio + sottotitoli = mp4 e vtt. Uso: python3 monta.py uscita (dalla cartella di lavoro, con f/, cart/, audio.wav)"""
import json,subprocess as sp,sys,glob
o=sys.argv[1];T=json.load(open('testi.json'));N=len(glob.glob('f/*.jpg'));D=N/24
cmd=['ffmpeg','-v','error','-y','-framerate','24','-i','f/%05d.jpg','-i','audio.wav'];fc="[0:v]scale=1280:720,format=yuv420p[v0];"
for i,(a,b,*_) in enumerate(T):
    d=b-a;cmd+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',f'cart/{i}.png'];fc+=f"[{i+2}:v]format=rgba,fade=in:st=0:d=0.2:alpha=1,fade=out:st={d-.2:.3f}:d=0.2:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[c{i}];[v{i}][c{i}]overlay=eof_action=pass[v{i+1}];"
sp.run(cmd+['-filter_complex',fc+f'[v{len(T)}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]','-map','[o]','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','2150k','-bufsize','6400k','-pix_fmt','yuv420p','-colorspace','bt709','-movflags','+faststart','-af','volume=-1dB,alimiter=limit=0.70:attack=2:release=60:level=false','-c:a','aac','-b:a','160k','-t',str(D),o+'.mp4'],check=True)
f=lambda s:f'{int(s//3600):02d}:{int(s//60)%60:02d}:{s%60:06.3f}'
open(o+'.vtt','w').write('WEBVTT\n\n'+'\n\n'.join(f'{f(a)} --> {f(b)}\n{(q[1]+": ") if len(q)>1 and q[1] else ""}{q[0]}' for a,b,_,*q in T)+'\n');print(D)
