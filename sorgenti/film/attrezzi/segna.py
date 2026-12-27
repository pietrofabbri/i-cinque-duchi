"""segna.py NN 'nota' 'riga per LEGGIMI figure' — prenota il film e aggiunge la riga del ritratto"""
import json,sys,datetime
n=int(sys.argv[1]);R='/home/user/i-cinque-duchi/sorgenti/';p=R+'film/avanzamento.json';d=json.load(open(p))
for f in d['film']:
    if f['livello']==n:f.update(stato='in lavorazione',passo_fatto='fotogrammi di prova',chi='thread Pianificare i due account',da=(datetime.datetime.utcnow()+datetime.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M+01:00'),note=sys.argv[2]+f" DA FARE: notte.sh {n:02d} /root/f{n}, prova.sh, disegna.sh.")
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p=R+'figure/LEGGIMI.md';s=open(p).read();a="\n\nSe di una persona non si trova"
if len(sys.argv)>3 and sys.argv[3] not in s:s=s.replace(a,"\n"+sys.argv[3]+a,1);open(p,'w').write(s)
