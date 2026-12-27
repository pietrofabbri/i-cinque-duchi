import re
h=open('/home/user/film/gioco.html').read();f=open('film2.js').read()
def s(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:80],h.count(a));h=h.replace(a,b)
m=re.search(r"if\(k>6\.5&&k<7\.5\)\{[^}]*\}",h).group(0)
s(m,"if(k>6.5&&k<7.5){ink=0.;id=.02;c=vec3(.075,.065,.13);}");s("if(k>7.5&&k<9.)sempre=1.;","if(k>6.5&&k<9.)sempre=1.;");s("dr*.5+hl*.45)","dr*.5+hl*.45*step(.02,dr))")
# --- figure ---
s("vW=w.xyz; vN=","""
#ifdef FIG
  {float q=clamp((1.33-position.y)/1.33,0.,1.),q2=pow(q,1.5),H=position.y,a=atan(position.x,position.z);w.xyz+=mat3(modelMatrix)*vec3(.075*q2*(uOnda.x*sin(H*3.2)+uOnda.y*sin(H*3.2+1.57)),0.,-.085*q2*(uOnda.x*sin(H*2.6+1.)+uOnda.y*sin(H*2.6+2.57)));}
#endif
  vW=w.xyz; vN=""")
s("in vec3 col; in vec4 aux; in vec2 ext;","in vec3 col; in vec4 aux; in vec2 ext;\n#ifdef FIG\nuniform vec4 uOnda;\n#endif")
s("#ifdef TEX\nuniform sampler2D uTex;","#ifdef FIG\nuniform sampler2D uMot;\n#endif\n#ifdef TEX\nuniform sampler2D uTex;")
s("  vec3 c=vCol; float oro=vAux.x","""
#ifdef FIG
  {float mt=floor(vExt.x+.5),ao=vAux.w;vec3 b=vCol*vCol;vec3 V=normalize(cameraPosition-vW);float met=0.,ru=.6,sheen=0.,sss=0.,co=0.;
   if(mt>8.5){vec2 q=mt<9.5?vUv*vec2(9.,2.6):vUv*vec2(1.,3.4);float f=texture(uMot,q).r;if(mt<9.5){b=mix(b,vec3(.80,.47,.13),f);met=f*.8;}else{b=mix(vec3(.72,.42,.12),vec3(.32,.03,.035),f);met=.6*(1.-f);}ru=.42;
     vec2 dq=vec2(dFdx(f),dFdy(f));vec3 X=dFdx(vW),Y=dFdy(vW);vec3 gr=cross(Y,N)*dq.x+cross(N,X)*dq.y;float de=dot(X,cross(Y,N));N=normalize(N-gr/(abs(de)+1e-7)*sign(de)*.010*clamp(1.-vZ/40.,0.,1.));sheen=.15;}
   else if(mt<.5){ru=.45;sss=1.;} else if(mt<1.5){ru=.07;co=1.;} else if(mt<2.5){ru=.5;sheen=.2;} else if(mt<3.5){ru=.85;sheen=.7;} else if(mt<4.5){ru=.8;sheen=.1;} else if(mt<5.5)ru=.45; else if(mt<6.5){met=1.;ru=.25;} else {ru=.12;co=1.;}
   float nl=dot(N,uSun),sh=ombra(vW,N);float w=sss*.35+.08;float dif=clamp((nl+w)/(1.+w),0.,1.)*mix(sh,1.,sss*.12);vec3 L=vec3(1.62,1.42,1.16)*dif;L=mix(L,L*vec3(1.12,.93,.84),sss*(1.-dif));
   float a2=ao*ao*(1.6-.6*ao);vec3 amb=mix(vec3(.34,.27,.25),vec3(.50,.58,.78),N.y*.5+.5)*a2;vec3 col_=b*(1.-met*.75)*(L*mix(.6,1.,ao)+amb);
   vec3 HV=normalize(V+uSun);float p=2./(ru*ru*ru*ru+.002);float sp=pow(max(dot(N,HV),0.),p)*(p+2.)*.02*sh*step(0.,nl);float fr=pow(1.-clamp(dot(N,V),0.,1.),4.);vec3 F0=mix(vec3(.04),b,met);
   vec3 R=reflect(-V,N);vec3 env=mix(vec3(.20,.14,.10),mix(vec3(1.05,.92,.72),vec3(.50,.66,1.),smoothstep(.05,.7,R.y)),smoothstep(-.25,.12,R.y+.08*sin(atan(R.x,R.z)*5.)));
   col_+=F0*sp*vec3(1.6,1.45,1.2)*min(1.,3.*(1.-ru)+.2)*(met>.3?2.2:3.)+(F0+fr*(1.-ru)*.5)*env*(met*1.05+(1.-ru)*.25+co*.25)*ao+b*sheen*fr*1.4*ao+vec3(.75,.85,1.)*fr*.10*ao;
   col_=col_/(1.+col_*.32)*1.12;g0=vec4(sqrt(clamp(col_,0.,1.)),0.);g1=vec4(N.xy*.5+.5,.99,1.);g2=vec4(.7,0.,0.,.5);return;}
#endif
  vec3 c=vCol; float oro=vAux.x""")
s("  float neb=0.;\n","  bool fig=B.z>.97;if(fig){col=mix(A.rgb,A.rgb*vec3(1.08,1.,.84),uGold*.4);col=mix(sk,col,1.-smoothstep(120.,330.,d)*.88);line=max(smoothstep(.02,.07,abs(ed)/max(dm,1.))*.75,ei*.6);}\n  else line=pow(line,1.25);\n  float neb=0.;\n")
# segni più puliti: tratteggio leggero, colori pieni
s("pi=mix(pi,om*.62,C.g*.42);","pi=mix(pi,om*.72,C.g*.16);");s("smoothstep(0.,.3,uGold)),hl*.26);","smoothstep(0.,.3,uGold)),hl*.08);");s("pi*=.90+.20*(.35+.3*vn(px*.42));pi=mix(pi,pi*pg*1.12,.45);","pi*=.985+.05*fbm(px*.05);pi=mix(pi,pi*pg*1.12,.25);")
s("float lit=smoothstep(-.05,.75,lam)*mix(.12,1.,sh);","float lit=smoothstep(-.15,.8,lam)*mix(.16,1.,sh);")
i=h.index("function borso(mat)");h=h[:i]+"\n"+h[i:]
for n in('borso','paggio','maurelio'):s(f"function {n}(mat)",f"function {n}_vecchio(mat)")
j=h.index("function borso_vecchio(mat)");h=h[:j]+open('figure_dati.js').read()+open('figure_nuove.js').read()+h[j:]
i=h.rindex('}</script>');open('film2.html','w').write(h[:i]+f+'\n'+h[i:])
