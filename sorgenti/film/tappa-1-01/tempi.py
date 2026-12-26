import json,numpy as np,soundfile as sf
P,S,B='Il paggio','San Maurelio','Borso'
# battuta: file, da, a (nel file), inquadratura, quando comincia lì, segno, testo, chi
x,r=sf.read('../voci/maurelio3.wav');sf.write('../voci/maurelio3b.wav',np.concatenate([x[int(19.5*r):int(20.88*r)],np.zeros(int(.06*r)),x[int(21.3*r):int(22.6*r)]]),r)
L=[('paggio1',0,4.3,0,.9,'fantasia','Ecco, adesso sai muoverti. Andiamo da Maurelio.',P),
('borso4',0,1.78,0,5.3,'fantasia','Il santo? E dov’è?',B),
('paggio1',4.68,8.1,1,.5,'fantasia','È lì. Ma la Macchia gli ha portato via quasi tutto.',P),
('maurelio3',.2,5.2,2,.6,'fantasia','Sono Maurelio. Di me si racconta molto, ma si sa poco.',S),
('maurelio3',5.55,11.95,3,.6,'racconta','Si dice che fui vescovo della Chiesa nata a Voghenza, poi passata sul Po.',S),
('maurelio3',12.62,14.5,4,.6,'fantasia','La mia festa è il 7…',S),
('paggio1',8.74,11.45,4,3.4,'fantasia','Eccola! Si è mangiata la parola!',P),
('borso4',2.3,6.5,5,.6,'fantasia','Sette. Sette che cosa? Sette pani? Sette metri?',B),
('paggio1',11.86,14.35,5,5.3,'fantasia','È proprio quello che ci manca.',P),
('maurelio3',15.2,18.76,6,.6,'fantasia','Una traccia, da sola, non parla.',S),
('maurelio3b',0,2.7,6,4.7,'fantasia','Vuoi imparare a farla parlare?',S),
('borso4',7.28,9.08,7,.4,'fantasia','Sì. Proviamo.',B)]
D=[7.6,4.2,6,7.5,6.5,8.2,7.8,2.7,5.4];I=np.cumsum([0]+D)
R=json.dump;parla=[[t,round(t+b-a,2)] for _,a,b,_,t,*_ in L]
R(dict(dur=D,parla=parla,pani=.62,metri=.84,testi=[[q,t-.05,round(min(t+b-a+.3,D[q]-.05),2),sg,tx,ch] for (_,a,b,q,t,sg,tx,ch) in L]),open('tempi.json','w'),ensure_ascii=False,indent=0)
R([[f,a,b,round(float(I[q]+t),3)] for f,a,b,q,t,*_ in L],open('battute.json','w'))
print(float(I[-1])+4.2)
