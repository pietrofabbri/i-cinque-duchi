"""Un ritratto di profilo: il riconoscitore non lo legge, quindi i punti si segnano a mano sul dipinto
e il resto del volto si piega di conseguenza (partendo da un volto medio). Scrive un .npz come leggi.py."""
import numpy as np,volto as V
from scipy.interpolate import RBFInterpolator as RB
B=np.mean([V.leggi(V.QUI+n+'.npz',V.RIT+f)['F'] for n,f in(('borso','schifanoia-aprile-dettaglio.jpg'),('maur','tura-maurelio.jpg'))],0)
MEZZO={10:(393,162),151:(372,197),9:(356,226),8:(354,234),168:(354,243),6:(351,254),197:(341,269),195:(331,285),5:(321,302),4:(317,316),1:(318,322),2:(344,330),164:(343,338),0:(346,343),13:(352,348),14:(352,349),17:(356,362),18:(358,367),200:(352,381),199:(357,395),152:(378,411)}
LATO={263:(391,262),362:(368,259),386:(372,250),374:(375,265),291:(374,351),454:(480,275),361:(480,318),397:(462,376),379:(425,408),389:(472,240),251:(455,205),284:(425,178),327:(358,318),336:(361,231),334:(378,229),300:(404,239),280:(405,300),425:(395,325)}
sp=V.specchio();S,T=[],[]
for i,(x,y) in MEZZO.items():S.append([0,B[i,1],B[i,2]]);T.append([x+2.5,y])
for i,p in LATO.items():
    q=B[i] if B[i,0]>0 else B[sp[i]]
    S+=[q,q*[-1,1,1]];T+=[p,p]
S,T=np.array(S),np.array(T,float);W=RB(S,T,kernel='thin_plate_spline',smoothing=1e-4)(B)
k=np.ptp(T[:,1])/np.ptp(S[:,1]);X=B[:,0]*k*(1+.10*np.exp(-((B[:,1]+.16)/.09)**2))   # guance piene
L=np.stack([W[:,0],W[:,1],-X],-1);M=np.eye(4);M[:3,:3]=np.array([[0,0,1],[0,1,0],[-1,0,0]]).T@np.eye(3)
M[:3,:3]=np.stack([[0,0,1],[0,1,0],[-1,0,0]],-1);np.savez(V.QUI+'papa.npz',L=L,M=M);print('scritto',L.min(0),L.max(0))
