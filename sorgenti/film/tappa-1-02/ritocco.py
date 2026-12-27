import json,os,sys
P='Il paggio';OFF=206/24
a=json.load(open('testiA.json'));b=json.load(open('testi2.json'))
a[10][1]=59.9;a[10][3]='La chiamiamo la Macchia. Da dove viene, te lo dico un’altra volta.'
a[18][3]='Aiutami a ritrovarle. Poi ci dirà lui dove andare.'
n=[b[0],[3.85,6.3,'fantasia','E guarda chi arriva.',P],[6.8,9.8,'fantasia','Grazie. Adesso la gente sa di nuovo chi sono.','San Maurelio'],[10.0,14.7,'fantasia','La Macchia però ha rovinato i conti dei merciai. Andate ad aiutarli.','San Maurelio']]
nuovi={2:('fantasia','Eccola là, scappa nella nebbia!',P),3:('fantasia','Vieni, i merciai sono da quella parte.',P),4:('fantasia','Questo cantiere non l’ho autorizzato io.','Borso'),5:('fantasia','È il 1473, duca. Sei morto da due anni.',P),6:('vero','Alla Cattedrale stanno aggiungendo una loggia, cioè un portico aperto.'),7:('vero','La pagano i merciai, che vendono stoffe.'),13:('fantasia','Dacci una mano a rifarli. Ti facciamo vedere come si fa.','I merciai')}
for i in range(2,len(b)):n.append([b[i][0]+OFF,b[i][1]+OFF,*nuovi.get(i,b[i][2:])])
json.dump(a,open('testiA_r.json','w'),ensure_ascii=False);json.dump(n,open('testi_r.json','w'),ensure_ascii=False)
s=open('film3m.html').read();i=s.index("const TESTI = [",s.index("function titolo2"));j=s.index("]];",i)+3
open('film3t.html','w').write(s[:i]+'const TESTI = '+json.dumps([[0,0,1,*x[2:]] for x in a+n],ensure_ascii=False)+';'+s[j:])
os.makedirs('tutti_r',exist_ok=True)
L=[f'tutti/{i:05d}.jpg' for i in range(154)]+[f'fm/{i:05d}.jpg' for i in range(1445,1651)]+[f'tutti/{i:05d}.jpg' for i in range(154,1445)]
for i,f in enumerate(L):
    d=f'tutti_r/{i:05d}.jpg'
    if os.path.lexists(d):os.remove(d)
    assert os.path.exists(f),f
    os.symlink('../'+f,d)
print(len(L),len(a),len(n))
r=open('rimonta.py').read().replace("'testiA.json'","'testiA_r.json'").replace("'testi2.json'","'testi_r.json'").replace("'tutti/%05d.jpg'","'tutti_r/%05d.jpg'").replace("'audio.wav'","'audio_r.wav'").replace("cart2/","cart_r/").replace("'apertura3'","'apertura4'").replace("'ponte2'","'ponte3'")
open('rimonta_r.py','w').write(r)
q=open('suono3.py').read()
q=q.replace('"D=60.2"','"D=68.7833"').replace("S=[0,6.4,","""_put=put
def put(b,t,x,v=1):return _put(b,t+(8.5833 if t>=6.39 else 0),x,v)
S=[0,6.4,""",1).replace("# la fuga e l'arco","""# san Maurelio
_p=put;put=_put
brano('Leoncello',6.5,11.6,1.05,.06,.17,0,.13);melma(10.8,15,.26,56)
put=_p
# la fuga""",1).replace('range(0,60,3)")','range(0,66,3)").replace("audio.wav","audio_r.wav")')
open('suono_r.py','w').write(q)
