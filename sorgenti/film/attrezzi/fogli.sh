#!/bin/bash
# fogli.sh NN file.mp4: un fotogramma a meta' di ogni scritta, con le scritte del film, in /root/fNN/rivedi.jpg
source /root/film-lavoro/v/bin/activate; n=$1; W=/root/f${n#0}; mkdir -p $W/riv; rm -f $W/riv/*
python - $W "$2" <<'P'
import json,sys,subprocess
W,F=sys.argv[1:];d=json.load(open(W+'/vera/tempi.json'));T=d['testi'];print(str(T)[:200])
L=[]
def giro(x):
    if isinstance(x,dict):
        for v in x.values():giro(v)
    elif isinstance(x,list):
        nums=[y for y in x if isinstance(y,(int,float))]
        if len(nums)>=2 and any(isinstance(y,str) for y in x):L.append((nums[0],nums[1]))
        else:
            for y in x:giro(y)
giro(T);L=sorted(L);tot=sum(d['dur'].values())
ts=[(a+b)/2 if b>a else a+.5*b for a,b in L]+[tot-1.2];print([round(t,1) for t in ts])
for i,t in enumerate(ts):subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',F,'-frames:v','1','-vf','scale=640:-2',f'{W}/riv/{i:02d}.jpg'])
P
montage $W/riv/*.jpg -tile 3x -geometry +0+0 $W/rivedi.jpg 2>/dev/null || python -c "
import glob;from PIL import Image
L=[Image.open(f) for f in sorted(glob.glob('$W/riv/*.jpg'))];w,h=L[0].size;S=Image.new('RGB',(w*3,h*((len(L)+2)//3)))
for i,I in enumerate(L):S.paste(I,(i%3*w,i//3*h))
S.save('$W/rivedi.jpg')"
ffmpeg -hide_banner -i "$2" -af volumedetect -vn -f null - 2>&1 | grep -E 'Duration|mean_vol|max_vol'
