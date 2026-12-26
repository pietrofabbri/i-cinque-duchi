import json,subprocess as sp
T=json.load(open('testi.json'))
def ts(s):return '%02d:%02d.%03d'%(s//60,s%60,round(s%1*1000)%1000)
open('apertura.vtt','w').write('WEBVTT\n\n'+'\n'.join(f"{ts(a)} --> {ts(b)}\n{(chi+': ') if (chi:=(o[1] if len(o)>1 else None)) else ''}{o[0]}\n" for a,b,seg,*o in T))
base=['-c:v','libx264','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k','-shortest']
vin=['-framerate','24','-i','f/%05d.jpg','-i','audio.wav']
cmd=['ffmpeg','-v','error','-y',*vin];fc='[0:v]format=yuv420p[v0];'
for i,(a,b,*_) in enumerate(T):
    d=b-a;cmd+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',f'cart/{i}.png']
    fc+=f"[{i+2}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,fade=out:st={d-.25:.3f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[c{i}];[v{i}][c{i}]overlay=eof_action=pass[v{i+1}];"
sp.run(cmd+['-filter_complex',fc+f'[v{len(T)}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]','-map','[o]','-map','1:a','-crf','28','-maxrate','3200k','-bufsize','6400k',*base,'apertura.mp4'],check=True)
