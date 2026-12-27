"""python3 commons.py cartella "File_1.jpg" "File_2.jpg"…  scarica le immagini di Commons (larghezza 960) e fa un foglio t.jpg"""
import hashlib,subprocess,sys,time,urllib.parse as u
from PIL import Image
d,*L=sys.argv[1:];I=[]
for i,f in enumerate(L):
    f=f.replace(' ','_');h=hashlib.md5(f.encode()).hexdigest();q=u.quote(f);b=f'{h[0]}/{h[:2]}/{q}'
    for url in (f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{b}/960px-{q}",f"https://upload.wikimedia.org/wikipedia/commons/{b}"):
        c=subprocess.run(['curl','-s','-L','-m','30','-A','Mozilla/5.0','-o',f'{d}/{i}.jpg','-w','%{http_code} %{content_type}',url],capture_output=True,text=True).stdout
        if c.startswith('200 image'):x=Image.open(f'{d}/{i}.jpg').convert('RGB');print(i,f,x.size);I.append(x.resize((int(x.width*500/x.height),500)));break
        print(i,f,c)
W=Image.new('RGB',(sum(x.width for x in I),500));a=0
for x in I:W.paste(x,(a,0));a+=x.width
W.save(f'{d}/t.jpg')
