// ===== STILE: il mondo è un codice miniato =====
// Ogni oggetto scrive tre immagini (pigmento, geometria, tratteggio); l'ultima passata le compone su pergamena:
// prima solo inchiostro (dato), poi pigmento bagnato (informazione), infine foglia d'oro (conoscenza).
const V2 = (x, y) => new THREE.Vector2(x, y), V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const U = {
  uT: { value: 0 }, uC: { value: V3(0, 0, 0) }, uSun: { value: V3(-.55, .72, .62).normalize() },
  uDraw: { value: 0 },                                             // raggio del disegno a inchiostro
  uSpot: { value: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(() => new THREE.Vector4(0, 0, -20, 0)) }, // macchie di colore: x, z, raggio
  uGold: { value: 0 }, uShadow: { value: null }, uShadowM: { value: new THREE.Matrix4() },
  uPlayer: { value: V3(0, 0, 0) }, uAspect: { value: 1.6 },
};
const NOISE = `
float h21(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+7.1;a*=.5;}return s;}
`;
// il foglio si arriccia: lontano dal giocatore la città sale come una pagina, alla maniera delle vedute antiche
const BEND = `
uniform vec3 uC;
vec3 piega(vec3 w){float r=length(w.xz-uC.xz);float b=min(max(0.,r-42.),190.);w.y+=b*b*.0011;return w;}
`;
const VERT = `
in vec3 col; in vec4 aux; in vec2 ext;
#ifdef FIG
uniform vec4 uOnda;
#endif
out vec3 vW,vN,vCol; out vec4 vAux; out vec2 vUv,vExt; out float vZ;
${BEND}
void main(){
  vec4 w=modelMatrix*vec4(position,1.);
  
#ifdef FIG
  {float q=clamp((1.33-position.y)/1.33,0.,1.),q2=pow(q,1.5),H=position.y,a=atan(position.x,position.z);w.xyz+=mat3(modelMatrix)*vec3(.075*q2*(uOnda.x*sin(H*3.2)+uOnda.y*sin(H*3.2+1.57)),0.,-.085*q2*(uOnda.x*sin(H*2.6+1.)+uOnda.y*sin(H*2.6+2.57)));}
#endif
  vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); vCol=col; vAux=aux; vUv=uv; vExt=ext;
  vec4 m=viewMatrix*vec4(piega(w.xyz),1.); vZ=-m.z; gl_Position=projectionMatrix*m;
}`;
// aux = (oro, identità, tipo, seme). tipi: 0 liscio, 1 muro di casa, 2 tetto, 3 suolo, 4 marmo a fasce, 5 broccato, 6 schizzo lontano, 7 macchia, 8 sempre a colori, 10 nuvola di confine, 11 acqua. seme 9 = sempre a colori
const FRAG = `
precision highp float; precision highp sampler2D;
layout(location=0) out vec4 g0; layout(location=1) out vec4 g1; layout(location=2) out vec4 g2;
in vec3 vW,vN,vCol; in vec4 vAux; in vec2 vUv,vExt; in float vZ;
uniform float uT,uDraw,uGold,uAspect; uniform vec3 uSun,uPlayer; uniform vec4 uSpot[11]; uniform sampler2D uShadow; uniform mat4 uShadowM; uniform mat4 projectionMatrix;
#ifdef FIG
uniform sampler2D uMot;uniform sampler2D uVolti;
#endif
#ifdef TEX
uniform sampler2D uTex; uniform float uTint;
#endif
${NOISE}
float riga(float x,float w){float f=fwidth(x)+1e-5;float d=abs(fract(x-.5)-.5);return (1.-smoothstep(w,w+f*1.3,d))*(1.-smoothstep(.28,.6,f));}
float ombra(vec3 w,vec3 n){
  vec4 p=uShadowM*vec4(w+n*.18,1.);vec3 q=p.xyz*.5+.5;if(q.x<0.||q.x>1.||q.y<0.||q.y>1.||q.z>1.)return 1.;
  float s=0.;for(int i=0;i<4;i++){vec2 o=(vec2(i&1,i>>1)-.5)/1500.;s+=step(q.z-.0016,texture(uShadow,q.xy+o).r);}return s*.25;}
void main(){
  vec3 N=normalize(vN); if(!gl_FrontFacing)N=-N;

#ifdef FIG
  {float mt=floor(vExt.x+.5),ao=vAux.w;vec3 b=vCol*vCol;vec3 V=normalize(cameraPosition-vW);float met=0.,ru=.6,sheen=0.,sss=0.,co=0.;
   if(mt>10.5){b=texture(uVolti,vec2(vUv.x*.25,vUv.y)).rgb;b=mix(b,b*b,.5)*b;ru=.52;sss=1.;}
   else if(mt>8.5){vec2 q=mt<9.5?vUv*vec2(9.,2.6):vUv*vec2(1.,3.4);float f=texture(uMot,q).r;if(mt<9.5){b=mix(b,vec3(.80,.47,.13),f);met=f*.8;}else{b=mix(vec3(.72,.42,.12),vec3(.32,.03,.035),f);met=.6*(1.-f);}ru=.42;
     vec2 dq=vec2(dFdx(f),dFdy(f));vec3 X=dFdx(vW),Y=dFdy(vW);vec3 gr=cross(Y,N)*dq.x+cross(N,X)*dq.y;float de=dot(X,cross(Y,N));N=normalize(N-gr/(abs(de)+1e-7)*sign(de)*.010*clamp(1.-vZ/40.,0.,1.));sheen=.15;}
   else if(mt<.5){ru=.45;sss=1.;} else if(mt<1.5){ru=.07;co=1.;} else if(mt<2.5){ru=.5;sheen=.2;} else if(mt<3.5){ru=.85;sheen=.7;} else if(mt<4.5){ru=.8;sheen=.1;} else if(mt<5.5)ru=.45; else if(mt<6.5){met=1.;ru=.25;} else {ru=.12;co=1.;}
   float nl=dot(N,uSun),sh=ombra(vW,N);float w=sss*.35+.08;float dif=clamp((nl+w)/(1.+w),0.,1.)*mix(sh,1.,sss*.12);vec3 L=vec3(1.62,1.42,1.16)*dif;L=mix(L,L*vec3(1.12,.93,.84),sss*(1.-dif));
   float a2=ao*ao*(1.6-.6*ao);vec3 amb=mix(vec3(.34,.27,.25),vec3(.50,.58,.78),N.y*.5+.5)*a2;vec3 col_=b*(1.-met*.75)*(L*mix(.6,1.,ao)+amb);
   vec3 HV=normalize(V+uSun);float p=2./(ru*ru*ru*ru+.002);float sp=pow(max(dot(N,HV),0.),p)*(p+2.)*.02*sh*step(0.,nl);float fr=pow(1.-clamp(dot(N,V),0.,1.),4.);vec3 F0=mix(vec3(.04),b,met);
   vec3 R=reflect(-V,N);vec3 env=mix(vec3(.20,.14,.10),mix(vec3(1.05,.92,.72),vec3(.50,.66,1.),smoothstep(.05,.7,R.y)),smoothstep(-.25,.12,R.y+.08*sin(atan(R.x,R.z)*5.)));
   col_+=F0*sp*vec3(1.6,1.45,1.2)*min(1.,3.*(1.-ru)+.2)*(met>.3?2.2:3.)+(F0+fr*(1.-ru)*.5)*env*(met*1.05+(1.-ru)*.25+co*.25)*ao+b*sheen*fr*1.4*ao+vec3(.75,.85,1.)*fr*.10*ao;
   col_=col_/(1.+col_*.32)*1.12;g0=vec4(sqrt(clamp(col_,0.,1.)),0.);g1=vec4(N.xy*.5+.5,.99,1.);g2=vec4(.7,0.,0.,.5);return;}
#endif
  vec3 c=vCol; float oro=vAux.x,id=vAux.y,k=vAux.z,seed=vAux.w,ink=0.,sempre=0.;
  if((k>.5&&k<2.5||k>5.5&&k<6.5)&&vW.z>37.)discard; // spaccato: le case a sud non coprono la piazza
  if(k>.5&&k<1.5){ // finestre, porte, marcapiani
    float L=vExt.x,H=vExt.y,n=max(1.,floor(L/3.4)),pw=L/n;vec2 q=vec2(vUv.x/pw,vUv.y/3.7);vec2 ce=floor(q),f=vec2((fract(q.x)-.5)*pw,fract(q.y)*3.7);
    float rnd=h21(ce+seed*91.);bool su=vUv.y>3.9&&ce.y*3.7+3.2<H;float w=.52,h0=.95,h1=2.25;
    if(!su&&vUv.y<3.7){w=rnd>.6?.8:.42;h0=rnd>.6?0.:1.3;h1=rnd>.6?2.2:2.2;}
    if(L>2.4&&(su||vUv.y<3.7)){float top=h1+sqrt(max(0.,w*w-f.x*f.x));float t2=h1+sqrt(max(0.,(w+.24)*(w+.24)-f.x*f.x));
      if(abs(f.x)<w&&f.y>h0&&f.y<top){c=rnd>.45?vec3(.13,.16,.33):vec3(.24,.35,.30);id=fract(id+.37);if(rnd>.45)ink=.35;else ink=riga(f.y*5.,.08)*.6;}
      else if(su&&rnd>.3&&abs(f.x)<w+.62&&abs(f.x)>w+.06&&f.y>h0&&f.y<h1+.25){float q2=h21(vec2(seed*13.,3.));c=q2>.6?vec3(.24,.47,.38):q2>.3?vec3(.62,.24,.17):vec3(.24,.36,.60);id=fract(id+.44);ink=riga(f.y*4.5,.07)*.55;}
      else if(su&&rnd>.72&&abs(f.x)<w+.3&&f.y>h0-.42&&f.y<h0){float fi=h21(floor(vec2(f.x*6.,f.y*7.))+ce);c=f.y<h0-.24?vec3(.70,.36,.22):fi>.55?vec3(.88,.25,.24):vec3(.36,.56,.30);id=fract(id+.77);}
      else if(abs(f.x)<w+.24&&f.y>h0-.12&&f.y<t2){c=mix(c,vec3(.97,.93,.84),.75);id=fract(id+.61);}}
    if(abs(vUv.y-3.75)<.12){c=mix(c,vec3(.96,.9,.8),.6);id=fract(id+.2);}
    if(vUv.y>H-.45){c=mix(c,vec3(.95,.86,.72),.6);id=fract(id+.5);}
    float br=fbm(vW.xz*.6+vUv*.5);c*=.88+.24*br;
  }
  if(k>1.5&&k<2.5){vec2 g=normalize(N.xz+1e-4);float a=dot(vW.xz,vec2(-g.y,g.x)),b=dot(vW.xz,g);float lod=1.-smoothstep(25.,75.,vZ);
    ink=max(riga(a*1.5,.05)*.75,riga(b*1.1+floor(a*1.5)*.5,.03)*.5)*lod;c*=.85+.3*h21(floor(vec2(a*1.5,b*1.1))+seed);}
  if(k>2.5&&k<3.5){ // piazza: lastre, fasce chiare, tarsie
    vec2 p=vW.xz;float r=floor(p.y/1.15);vec2 s=vec2(p.x/2.1+mod(r,2.)*.5,p.y/1.15);float lod=1.-smoothstep(18.,60.,vZ);
    vec2 fa=abs(fract(p/8.)-.5)*8.;bool fascia=max(fa.x,fa.y)>3.65;
    float t=h21(floor(s));c=mix(vec3(.80,.62,.52),vec3(.88,.76,.62),t);
    vec2 cella=floor(p/8.);if(mod(cella.x+cella.y,2.)>.5)c=mix(vec3(.72,.74,.70),vec3(.80,.82,.74),t);
    vec2 cc=(fract(p/8.)-.5)*8.;float dd=abs(cc.x)+abs(cc.y);
    ink=max(riga(s.x,.012),riga(s.y,.02))*.55*lod;
    float an=atan(cc.y,cc.x),rr=length(cc);bool ste=mod(cella.x+cella.y,2.)>.5;if(!fascia&&ste&&rr<1.75*(.72+.28*cos(an*8.))+.12){float s8=.72+.28*cos(an*8.);c=rr<.42?vec3(.95,.80,.42):rr<1.25*s8?vec3(.20,.34,.62):vec3(.93,.87,.72);id=rr<.42?.71:rr<1.25*s8?.79:.87;oro=rr<.42?.8:0.;ink=0.;}
    if(!fascia&&!ste&&dd<1.5){c=mix(vec3(.62,.20,.16),vec3(.70,.27,.2),t);id=.83;ink=0.;if(dd<.75){c=vec3(.93,.85,.62);id=.71;oro=.8;}}
    if(fascia){c=vec3(.95,.90,.80);id=.93;ink=0.;oro=.5;vec2 fm=4.-fa;float t1=min(abs(fa.x-3.76),abs(fa.y-3.76));if(max(fa.x,fa.y)<3.80&&t1<.03){ink=.6*lod;}if(max(fa.x,fa.y)>3.90){vec2 qd=abs(fract(p*1.25)-.5);if(qd.x+qd.y<.36){c=vec3(.66,.24,.20);oro=0.;}}}
    float d=length(p-vec2(0.,14.));if(d>70.){oro=0.;c=mix(c,vec3(.85,.74,.58),.8);ink*=.3;id=.5;}
  }
  if(k>3.5&&k<4.5){float b=step(.5,fract(vW.y/1.6));c=mix(c,vec3(.90,.62,.55),b*.75);ink=riga(vW.y/1.6*2.,.012)*.5;c*=.93+.14*vn(vW.xy*1.7);}
  if(k>4.5&&k<5.5){vec2 q=vec2(vUv.x*vExt.x,vUv.y*vExt.y);q.x+=mod(floor(q.y),2.)*.5;vec2 f=fract(q)-.5;float fl=abs(f.x)*1.3+abs(f.y);
    if(fl<.40&&fl>.24||fl<.1){c=vec3(.95,.76,.32);oro=1.;ink=0.;}}
  if(k>6.5&&k<7.5){sempre=1.;ink=.75;c=vec3(.05,.04,.06);}
  if(k>7.5&&k<9.)sempre=1.;
  if((k<.5||k>4.5&&k<5.5)&&seed>8.5&&seed<9.5)sempre=1.; // persone e cose da usare sono già a colori
  if(k>10.5){sempre=1.;c=mix(vec3(.16,.38,.66),vec3(.36,.62,.78),vn(vW.xz*.8+uT*.15));ink=riga(vW.z*.8+.3*sin(vW.x*1.1+uT*.7),.035)*.5;}
  if(k>9.5&&k<10.5){float a2=atan(vUv.y-.55,(fract(vUv.x*2.)-.5)*1.6),r2=length(vec2((fract(vUv.x*2.)-.5)*1.6,vUv.y-.55));ink=riga(r2*7.-a2/6.2832,.07)*(1.-smoothstep(.30,.36,r2))*.45;}
  #ifdef TEX
        vec4 tx=texture(uTex,gl_FrontFacing?vUv:vec2(1.-vUv.x,vUv.y));if(tx.a<.5)discard;
    ink=(1.-tx.r)*.96;c=mix(vec3(.97,.98,1.),vCol,uTint);sempre=1.;
  #endif
  // colore che avanza come acquerello bagnato
  float nz=fbm(vW.xz*.22+vW.y*.17)*7.+fbm(vW.xz*1.3+vW.y)*1.6;float rev=0.;
  for(int i=0;i<11;i++){if(uSpot[i].z<-19.)continue;float d=length(vW.xz-uSpot[i].xy)+vW.y*.25+nz-4.;rev=max(rev,1.-smoothstep(uSpot[i].z-2.6,uSpot[i].z,d));}
  rev=max(rev,sempre*.999);
  float dr=1.-smoothstep(uDraw-9.,uDraw,length(vW.xz-uPlayer.xz)+nz*1.5+vW.y*.5);if(sempre>.5)dr=1.;
  float lam=dot(N,uSun);float sh=k>5.5&&k<6.5?1.:ombra(vW,N);float lit=smoothstep(-.05,.75,lam)*mix(.12,1.,sh);
  if(k>9.5&&k<10.5){lit=.52+.26*smoothstep(-.5,.8,N.y);}
  #ifdef TEX
  lit=.72;
  #endif
  // tratteggio ancorato alla materia, con densità costante sullo schermo
  vec3 a=abs(N);vec2 hp=a.y>a.x&&a.y>a.z?vW.xz:(a.x>a.z?vW.zy:vW.xy);
  float lv=log2(max(vZ,4.)/9.),l0=floor(lv),fr=lv-l0;hp+=.12*vec2(vn(hp*1.4),vn(hp*1.4+9.));float dark=1.-lit;
  float h1=0.,h2=0.,hl=0.;for(int i=0;i<2;i++){float sp=.17*exp2(l0+float(i));float we=i==0?1.-fr:fr;
    h1+=we*riga((hp.x+hp.y)/sp,mix(.02,.13,smoothstep(.35,1.,dark)))*smoothstep(.35,.5,dark);
    h2+=we*riga((hp.x-hp.y*1.1)/sp,.12)*smoothstep(.80,.95,dark)*.8;
    hl+=we*riga((hp.x+hp.y*.9)/sp*.8,.07)*smoothstep(.80,.97,lit);}
  g0=vec4(c,oro);g1=vec4(N.xy*.5+.5,fract(id)*.9+.05,rev);
  g2=vec4(lit,max(h1,h2*.8),max(ink*.999,0.),dr*.5+hl*.45);
}`;

const POST_F = `
precision highp float; precision highp sampler2D;
layout(location=0) out vec4 o; in vec2 vUv;
uniform sampler2D t0,t1,t2,tD; uniform vec2 uRes; uniform float uT,uGold,uNear,uFar,uSky,uDraw,uPx; uniform mat4 uInv; uniform vec3 uCam; uniform vec3 uSun; uniform float uVarco,uVarcoS,uVelo,uVelT,uSogno; uniform vec3 uPos;
${NOISE}
float lin(float d){return uNear*uFar/(uFar-d*(uFar-uNear));}
vec3 perga(vec2 p){float f=fbm(p*.006),g=vn(p*vec2(.9,.12)*.5)*.5+vn(p*.8)*.5;vec3 c=mix(vec3(.935,.945,.935),vec3(.865,.885,.885),smoothstep(.3,.75,f));
  c*=.965+.06*g;return c;}
// nebbia: banchi bassi che stanno fuori dalla zona di gioco e scorrono piano. Densità in un punto del mondo.
float banco(vec3 w,out float lu){lu=0.;
  float ox=max(max(-21.5-w.x,w.x-27.6),0.),oz=max(max(-w.z,w.z-${(ZM + 1).toFixed(1)}),0.);if(${TAP === 2 ? '' : 'abs(w.x)<20.6&&'}w.z<1.5)oz=0.;
  float fu=length(vec2(ox,oz));if(fu<=0.)return 0.;
  float vz=1.-smoothstep(7.,13.,abs(w.z-12.));fu*=1.-vz*(uVarco*step(18.,w.x)+uVarcoS*step(w.x,-14.));
  vec2 v=vec2(uT*.30,uT*.12);float n=fbm((w.xz+v)*.10+vec2(0.,w.y*.07)),n2=vn((w.xz-v*1.7)*.42+w.y*.5);
  float cima=2.2+min(fu,14.)*.60+(n-.5)*15.+(n2-.5)*2.6; // il banco cresce allontanandosi, con creste irregolari
  float h=w.y-max(0.,length(w.xz-uPos.xz)-42.)*.12;lu=clamp(.62+(h-cima)*.13+(n2-.5)*.7,0.,1.);
  return smoothstep(0.,4.5,fu+(n-.5)*5.)*smoothstep(1.2,-1.8,h-cima);}
vec3 foglia(float luce,vec2 q){ // foglia d'oro: riquadri, graffi, lampi
  float g=vn(q*3.)*.5+vn(q*vec2(.8,14.))*.5;float l=clamp(luce+(g-.5)*.16,0.,1.);
  vec3 c=mix(vec3(.36,.20,.06),vec3(.80,.53,.14),smoothstep(0.,.45,l));c=mix(c,vec3(.98,.80,.34),smoothstep(.42,.75,l));return mix(c,vec3(1.,.97,.78),smoothstep(.76,1.,l));}
void main(){
  vec2 px=vUv*uRes/uPx;
  vec2 uv=vUv;vec2 e=uPx*.62/uRes;
  float d=lin(texture(tD,uv).r);vec4 A=texture(t0,uv),B=texture(t1,uv),C=texture(t2,uv);
  bool cielo=d>uFar*.97;
  // contorno a penna
  float ed=0.,en=0.,ei=0.,dm=d;for(int i=0;i<4;i++){vec2 of=i==0?vec2(1,1):i==1?vec2(-1,1):i==2?vec2(1,-1):vec2(-1,-1);
    vec2 u2=uv+of*e;float z=lin(texture(tD,u2).r);vec4 b=texture(t1,u2);dm=min(dm,z);ed+=z-d;en+=distance(b.xy,B.xy);ei=max(ei,step(.02,abs(b.z-B.z)));}
  float far=smoothstep(22.,120.,dm);
  float line=max(smoothstep(.02,.07,abs(ed)/max(dm,1.)),max(smoothstep(.35,.9,en)*.8,ei*.85)*(1.-far*.92));
  line*=mix(.92,.42,far);
  vec3 pg=perga(px);vec3 INK=mix(vec3(.17,.10,.07),vec3(.36,.22,.13),vn(px*.02));
  // nel sogno il foglio è blu notte e l'inchiostro è oro
  if(uSogno>0.){pg=mix(vec3(.055,.075,.215),vec3(.10,.13,.34),fbm(px*.004))*(.94+.12*vn(px*.5));INK=vec3(.93,.76,.40);}
  vec4 pw=uInv*vec4(vUv*2.-1.,1.,1.);vec3 dir=normalize(pw.xyz/pw.w-uCam);
  vec3 col;float sciolto=0.;
  // cielo: rigatura del foglio -> azzurro d'oltremare -> foglia d'oro a riquadri punzonati
  float az=atan(dir.x,-dir.z),al=dir.y;vec2 sp=vec2(az*9.,al*11.);
  vec3 sk=pg;float rg=abs(fract(al*26.)-.5);sk=mix(sk,vec3(.72,.36,.28),(1.-smoothstep(.0,.05,rg))*.28);
  {float n=fbm(sp*.9);float r=1.-smoothstep(uSky*1.9-.45,uSky*1.9-.25,al*.9+n*.4);vec3 az1=mix(vec3(.93,.90,.80),vec3(.10,.24,.62),smoothstep(.02,.62,al+n*.10));
    float nub=smoothstep(.52,.6,fbm(vec2(az*4.+uT*.01,al*13.)))*smoothstep(.05,.2,al)*(1.-smoothstep(.45,.7,al));az1=mix(az1,vec3(.97,.94,.86),nub*.75);
    az1*=.93+.14*vn(px*.35);float bo=smoothstep(0.,.5,r)*(1.-r)*1.6;sk=mix(sk,az1*(1.-bo*.35),r);}
  if(uGold>0.){vec2 q=sp*1.15;vec2 ce=floor(q),f=fract(q);float hh=h21(ce);float ord=clamp((1.-smoothstep(0.,1.1,al))*.55+hh*.45,0.,1.);float on=smoothstep(1.-uGold*1.05,1.-uGold*1.05+.04,ord);
    float tilt=hh*6.28;float lu=.56+.20*sin(tilt+az*3.+al*4.+uCam.x*.11+uCam.z*.08)+.10*(h21(ce+3.)-.5);
    vec2 dq=vec2(q.x+q.y,q.x-q.y)*2.;vec2 df=abs(fract(dq)-.5);float pu=1.-smoothstep(.025,.055,min(df.x,df.y));float pt=1.-smoothstep(.07,.13,length(fract(dq)-.5));
    lu+=pu*-.22+pt*.35;float bd=min(min(f.x,1.-f.x),min(f.y,1.-f.y));lu-=(1.-smoothstep(.0,.03,bd))*.25;
    sk=mix(sk,foglia(lu,q*6.),on);}
  if(uSogno>0.){sk=pg*(1.+.5*smoothstep(.5,-.4,al));vec2 q=vec2(az*14.,al*16.),ce=floor(q),f=fract(q)-.5;float h=h21(ce);vec2 s=f-(vec2(h21(ce+2.),h21(ce+5.))-.5)*.6;float r=length(s),br=.6+.4*sin(uT*1.3+h*40.);
    if(h>.62){float R=.035+.06*fract(h*17.);float st=max(1.-smoothstep(R*.35,R*.5,r),(1.-smoothstep(0.,.012,min(abs(s.x),abs(s.y))))*(1.-smoothstep(R*.6,R*2.2,r)));sk=mix(sk,vec3(1.,.90,.58),st*br);}
    float gi=abs(fract(length(vec2(az*1.2-.3,al-.55))*7.)-.5);sk=mix(sk,vec3(.45,.50,.85),(1.-smoothstep(.0,.03,gi))*.22);}
  if(cielo){col=sk;}
  else{
    float dr=clamp(C.a*2.,0.,1.),hl=max(0.,C.a-.5)/.45;
    float rev=B.a,bag=rev*(1.-rev)*4.;
    // a penna
    vec3 pen=pg;pen=mix(pen,INK,C.g*.50);pen=mix(pen,INK,C.b*.62);
    // a pigmento: ombre fredde e sature, lumeggiature sottili, grana della pergamena
    vec3 p=A.rgb;vec3 om=mix(p*p,p,.6)*vec3(.74,.66,.88)+vec3(.04,.03,.09);vec3 pi=mix(om,p*1.06,smoothstep(.12,.62,C.r));
    pi=mix(pi,om*.62,C.g*.42);pi=mix(pi,mix(vec3(1.,.97,.86),vec3(1.,.84,.42),smoothstep(0.,.3,uGold)),hl*.26);
    pi*=.90+.20*(.35+.3*vn(px*.42));pi=mix(pi,pi*mix(pg,vec3(.95),uSogno)*1.12,.45);pi=mix(pi,mix(INK*.8,vec3(.10,.08,.22),uSogno),C.b*.78);
    pi*=1.-bag*.38;
    float oa=A.a>.3&&A.a<.7?smoothstep(.12,.9,uGold)*.85:A.a;if(oa>.05){float lu=C.r*.55+.18+.32*sin(dot(B.xy,vec2(9.,13.))+uCam.x*.10+uCam.z*.07);vec3 au=foglia(lu,px*.05);pi=mix(pi,mix(vec3(.88,.68,.28)*(.55+.5*C.r),au,smoothstep(0.,.2,uGold)),oa*(1.-C.b));}
    col=mix(pen,pi,smoothstep(0.02,.5,rev));
    // quando arriva l'oro la luce si scalda
    col=mix(col,col*vec3(1.10,1.0,.80)+vec3(.05,.025,0.),uGold*.5*rev);
    float fo=smoothstep(120.,330.,d);col=mix(sk,col,1.-fo*.88);
    col=mix(pg,col,dr);line*=dr;
  }
  bool fig=B.z>.97;if(fig){col=mix(A.rgb,A.rgb*vec3(1.08,1.,.84),uGold*.4);col=mix(sk,col,1.-smoothstep(120.,330.,d)*.88);line=max(smoothstep(.02,.07,abs(ed)/max(dm,1.))*.75,ei*.6);}
  else line=pow(line,1.25);
  float neb=0.;
  {vec4 q=uInv*vec4(uv*2.-1.,texture(tD,uv).r*2.-1.,1.);vec3 w=cielo?uCam+dir*160.:q.xyz/q.w;vec3 r=w-uCam;float L=min(length(r),170.);vec3 rd=normalize(r);
    // si attraversa solo lo strato basso, dove la nebbia può esserci
    float t0=0.,t1=L;if(rd.y<-.001)t0=max(0.,(20.-uCam.y)/rd.y);else if(uCam.y>20.)t0=L;
    float tr=1.,lu=0.;const int N=22;t1=min(t1,t0+80.);float st=(t1-t0)/float(N);
    if(st>0.){float j=fract(52.98*fract(dot(floor(vUv*uRes),vec2(.06711,.00584))));for(int i=0;i<N;i++){float t=t0+st*(float(i)+j),l;vec3 x=uCam+rd*t;float de=banco(x,l)*smoothstep(9.,24.,t);if(de>.003){float a=1.-exp(-de*st*.55);
      lu+=tr*a*l;tr*=1.-a;if(tr<.02)break;}}}
    neb=(1.-tr)*(1.-uSogno);float ch=neb>.001?lu/neb:0.;
    // tre lavature d'acquerello invece di una sfumatura continua
    float g=ch*3.;g=(floor(g)+smoothstep(.30,.70,fract(g)))/3.;vec3 om=mix(vec3(.62,.70,.79),vec3(.78,.66,.50),uGold),ch_=mix(vec3(.985,.99,.985),vec3(1.,.93,.74),uGold);
    vec3 nc=mix(om,ch_,g)*(.965+.07*vn(px*vec2(.05,.35)));float bo=neb*(1.-neb)*4.;
    col=mix(col,nc,smoothstep(.02,.95,neb));col*=1.-bo*.05;line*=1.-smoothstep(.05,.75,neb);}
  col=mix(col,INK*mix(1.,.75,B.a),clamp(line,0.,1.)*(cielo?.9:.88));
  // la nebbia del passaggio: uguale nelle due tappe, così il cambio non si vede
  if(uVelo>0.){vec2 q=vUv*vec2(uRes.x/uRes.y,1.)*2.4;float n=fbm(q+vec2(uVelT*.10,uVelT*.03))*.75+.5*vn(q*3.-uVelT*.07)*.5,g=clamp(n*3.,0.,3.);g=(floor(g)+smoothstep(.30,.70,fract(g)))/3.;
    col=mix(col,mix(vec3(.80,.86,.91),vec3(.985,.99,.985),clamp(g,0.,1.)),smoothstep(n*.55,n*.55+.42,uVelo));}
  vec2 v=vUv-.5;col*=1.-dot(v,v)*.38;
  o=vec4(col,1.);
}`;

const FXAA = `precision highp float;layout(location=0) out vec4 o;in vec2 vUv;uniform sampler2D t;uniform vec2 uRes;
float L(vec3 c){return dot(c,vec3(.3,.59,.11));}
void main(){vec2 p=1./uRes;vec3 m=texture(t,vUv).rgb;float a=L(texture(t,vUv+vec2(-1,-1)*p).rgb),b=L(texture(t,vUv+vec2(1,-1)*p).rgb),c=L(texture(t,vUv+vec2(-1,1)*p).rgb),d=L(texture(t,vUv+p).rgb),e=L(m);
float lo=min(e,min(min(a,b),min(c,d))),hi=max(e,max(max(a,b),max(c,d)));if(hi-lo<.05){o=vec4(m,1.);return;}
vec2 g=vec2(-((a+b)-(c+d)),((a+c)-(b+d)));float k=max((a+b+c+d)*.03,.008);g=clamp(g/(min(abs(g.x),abs(g.y))+k),-6.,6.)*p;
vec3 r=.5*(texture(t,vUv+g*(-1./6.)).rgb+texture(t,vUv+g*(1./6.)).rgb),s=r*.5+.25*(texture(t,vUv-g*.5).rgb+texture(t,vUv+g*.5).rgb);float l=L(s);o=vec4(l<lo||l>hi?r:s,1.);}`;

class Stile {
  constructor(canvas) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
    r.autoClear = true; this.scala = 1;
    this.mat = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: VERT, fragmentShader: FRAG, uniforms: U, side: THREE.DoubleSide });
    this.ombraMat = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, colorWrite: false });
    this.rtO = new THREE.WebGLRenderTarget(2048, 2048, { depthTexture: new THREE.DepthTexture(2048, 2048, THREE.UnsignedIntType) });
    U.uShadow.value = this.rtO.depthTexture;
    const s = this.sole = new THREE.OrthographicCamera(-62, 62, 62, -62, 1, 260);
    s.position.copy(U.uSun.value).multiplyScalar(120).add(V3(0, 0, 8)); s.lookAt(0, 0, 8); s.updateMatrixWorld(); s.updateProjectionMatrix();
    U.uShadowM.value.multiplyMatrices(s.projectionMatrix, s.matrixWorldInverse.copy(s.matrixWorld).invert());
    this.rt = new THREE.WebGLMultipleRenderTargets(4, 4, 3); this.rt.texture.forEach(t => { t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; });
    this.rt.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType);
    this.pu = { t0: { value: this.rt.texture[0] }, t1: { value: this.rt.texture[1] }, t2: { value: this.rt.texture[2] }, tD: { value: this.rt.depthTexture }, uRes: { value: V2(4, 4) }, uPx: { value: 1 },
      uNear: { value: .5 }, uFar: { value: 700 }, uSky: { value: 0 }, uInv: { value: new THREE.Matrix4() }, uCam: { value: V3(0, 0, 0) }, uVarco: { value: 0 }, uVarcoS: { value: 0 }, uVelo: { value: 0 }, uVelT: { value: 0 }, uSogno: { value: 0 }, uPos: U.uPlayer, uT: U.uT, uGold: U.uGold, uDraw: U.uDraw, uSun: U.uSun };
    this.post = new THREE.Scene(); this.pc = new THREE.Camera();
    const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: 'out vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: POST_F, uniforms: this.pu, depthTest: false, depthWrite: false }));
    q.frustumCulled = false; this.post.add(q);
    this.rtF = new THREE.WebGLRenderTarget(4, 4, { depthBuffer: false }); this.fin = new THREE.Scene(); const q2 = new THREE.Mesh(q.geometry, new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: q.material.vertexShader, fragmentShader: FXAA, uniforms: { t: { value: this.rtF.texture }, uRes: this.pu.uRes }, depthTest: false, depthWrite: false })); q2.frustumCulled = false; this.fin.add(q2);
  }
  matTex(tex, tint = 0) { return new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: VERT, fragmentShader: FRAG, defines: { TEX: 1 }, uniforms: Object.assign({ uTex: { value: tex }, uTint: { value: tint } }, U), side: THREE.DoubleSide }); }
  misura(w, h) {
    const pr = clamp(window.devicePixelRatio || 1, 1.5, 2) * this.scala; this.r.setPixelRatio(pr); this.r.setSize(w, h, false);
    const W = Math.floor(w * pr), H = Math.floor(h * pr); this.rt.setSize(W, H); this.rtF.setSize(W, H); this.pu.uRes.value.set(W, H); this.pu.uPx.value = Math.max(.8, pr);
  }
  dorme() { this.r.setSize(4, 4, false); this.rt.setSize(4, 4); this.rtF.setSize(4, 4); } // la tappa ferma non tiene occupata la scheda grafica
  disegna(scena, cam) {
    const r = this.r; U.uAspect.value = cam.aspect; this.pu.uNear.value = cam.near; this.pu.uFar.value = cam.far; this.pu.uCam.value.copy(cam.position);
    cam.updateMatrixWorld(); this.pu.uInv.value.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse).invert();
    U.uShadow.value = null; scena.overrideMaterial = this.ombraMat; r.setRenderTarget(this.rtO); r.clear(); r.render(scena, this.sole); scena.overrideMaterial = null; U.uShadow.value = this.rtO.depthTexture;
    r.setRenderTarget(this.rt); r.clear(); r.render(scena, cam); r.setRenderTarget(this.rtF); r.render(this.post, this.pc); r.setRenderTarget(null); r.render(this.fin, this.pc);
  }
}
