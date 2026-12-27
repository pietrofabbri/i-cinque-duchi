"""python3 finito.py NN id 'Quinta tappa: Nome' 'Luogo' secondo_copertina 'voci per da-vedere, separate da |'
Dopo aver guardato il film montato: copertina, riga in gioco/film.html, sezione in da-vedere.md, avanzamento 'finito' con volume e durata misurati."""
import sys,os,json,re,subprocess,datetime
n,i,tit,dove,sec,voci=sys.argv[1:7];n=int(n);R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/';V=R+f'gioco/{i}.mp4'
o=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr;h,m,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',o).groups();dur=int(h)*3600+int(m)*60+float(s);lu=re.findall(r'I:\s+(-[\d.]+) LUFS',o)[-1];pk=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',o)[-1]
if float(pk)>-1:sys.exit(f'picco troppo alto: {pk} dBFS')
f=f'/root/f{n}/vera/f/{round(float(sec)*24):05d}.jpg'   # il fotogramma pulito, senza scritte
if os.path.exists(f):open(R+f'gioco/copertina-{i}.jpg','wb').write(open(f,'rb').read())
p=R+'gioco/film.html';s=open(p).read();a='const FILM = [\n';b=s.index('];\n',s.index(a))
if f"id: '{i}'" not in s:s=s[:b]+f"  {{ id: '{i}', titolo: {json.dumps(tit,ensure_ascii=False)}, dove: {json.dumps(dove,ensure_ascii=False)} }},\n"+s[b:];open(p,'w').write(s)
p=R+'sorgenti/film/da-vedere.md';s=open(p).read();t=f'## Film {n}, '
if t not in s:open(p,'w').write(s.rstrip()+f"\n\n{t}{tit.split(': ',1)[1]}\n\n"+''.join(f'- {v.strip()}\n' for v in voci.split('|')))
p=R+'sorgenti/film/avanzamento.json';d=json.load(open(p))
for q in d['film']:
    if q['livello']==n:q.update(stato='finito',passo_fatto='nel gioco',da=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%Y-%m-%dT%H:%M+01:00'),note=f"{dur:.0f} secondi, volume {lu} LUFS, picchi {pk} dB. Fotogrammi con le scritte guardati. In gioco/{i}.mp4.")
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);print(n,i,round(dur,1),lu,pk)
