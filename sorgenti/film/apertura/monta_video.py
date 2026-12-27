import json,subprocess as sp,os,math
from concurrent.futures import ThreadPoolExecutor
os.chdir('/home/user/film2')
os.makedirs('tutti',exist_ok=True)
for q,(a,b) in enumerate([(0,144),(144,255),(255,428),(428,571)]):
    for i in range(a,b):
        d=f'tutti/{i:05d}.jpg'
        if os.path.lexists(d):os.remove(d)
        os.symlink(f'../i{q}/{i:05d}.jpg',d)
for i in range(571,2539):
    d=f'tutti/{i:05d}.jpg'
    if os.path.lexists(d):os.remove(d)
    os.symlink(f'../f/{i:05d}.jpg',d)
T=json.load(open('/home/user/film/testi.json'))
cmd=['ffmpeg','-v','error','-y','-framerate','24','-i','tutti/%05d.jpg','-i','/home/user/film/audio.wav']
fc="[0:v]scale=1280:720,format=yuv420p,eq=gamma=1.14:saturation=1.04:enable='lt(t,17.8)',fade=in:st=0:d=0.8:enable='lt(t,1)',fade=out:st=22.3:d=1.2:color=0x0c0a14:enable='between(t,22.2,23.79)'[v0];"
for i,(a,b,*_) in enumerate(T):
    d=b-a;cmd+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',f'/home/user/film/cart/{i}.png']
    fc+=f"[{i+2}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,fade=out:st={d-.25:.3f}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[c{i}];[v{i}][c{i}]overlay=eof_action=pass[v{i+1}];"
sp.run(cmd+['-filter_complex',fc+f'[v{len(T)}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]','-map','[o]','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','2150k','-bufsize','6400k','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k','-shortest','apertura.mp4'],check=True)
