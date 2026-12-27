import json,numpy as np,soundfile as sf
P,S,B='Il paggio','San Maurelio','Borso'
# battuta: file, da, a (nel file), inquadratura, quando comincia lì, segno, testo, chi
# le voci sono in voci/v4: un file per battuta; il silenzio in testa e in coda si taglia da solo
def bordi(f):
    x,r=sf.read(f'scelte/{f}.wav');e=np.convolve(np.abs(x),np.ones(int(.02*r))/int(.02*r),'same');q=np.where(e>e.max()*.04)[0];return round(max(0,q[0]/r-.04),2),round(min(len(x)/r,q[-1]/r+.10),2)
L=[('paggio0_1',0,.6,'fantasia','Vieni, dico al duca. Maurelio è là in fondo.',P),
('borso0_1',0,4.6,'fantasia','Io guardo, ma non lo vedo.',B),
('paggio1_1',1,.5,'fantasia','È lì. La Macchia lo sta cancellando.',P),
('maurelio0_1',2,.6,'fantasia','Mi chiamo Maurelio. Sono uno dei patroni di Ferrara.',S),
('maurelio1_1',3,.6,'racconta','Dicono che fossi vescovo di Voghenza.',S),
('maurelio3_1',4,.6,'fantasia','La mia festa è il 7…',S),
('paggio2_1',4,5.5,'fantasia','Ha mangiato la parola!',P),
('borso1_1',5,.5,'fantasia','Sette che cosa, chiedo io? Pani? Metri?',B),
('maurelio4_1',6,.6,'fantasia','Un numero da solo non dice niente.',S),
('maurelio5_1',6,4.4,'fantasia','Mi aiutate?',S),
('borso2_1',7,.35,'fantasia','Certo che lo aiuto.',B)]
L=[(f,*bordi(f),*o) for f,*o in L]
D=[7.2,4.2,5.4,5.6,8.2,5.6,6.6,2.6,5.4];I=np.cumsum([0]+D)
R=json.dump;parla=[[t,round(t+b-a,2)] for _,a,b,_,t,*_ in L]
R(dict(dur=D,parla=parla,pani=.63,metri=.84,testi=[[q,t-.05,round(min(max(t+b-a+.5,t+1.2+.062*len(tx)),D[q]-.05,min([o[4]-.1 for o in L if o[3]==q and o[4]>t]+[99])),2),sg,tx,ch] for (_,a,b,q,t,sg,tx,ch) in L]),open('tempi.json','w'),ensure_ascii=False,indent=0)
R([[f,a,b,round(float(I[q]+t),3)] for f,a,b,q,t,*_ in L],open('battute.json','w'))
print(float(I[-1])+4.2)
