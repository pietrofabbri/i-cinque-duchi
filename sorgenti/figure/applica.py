"""Porta i volti nuovi in una pagina del gioco: dati, tessere di colore e una riga di shader"""
import re
def applica(g,dati):
    i=g.index('const FIG_DATI=');j=g.index('\n',i);g=g[:i]+open(dati).read().strip()+g[j:]
    if 'uVolti' in g:return g
    def s(a,b,n=1):
        nonlocal g
        assert g.count(a)==n,(a,g.count(a));g=g.replace(a,b)
    s("uniform sampler2D uMot;","uniform sampler2D uMot;uniform sampler2D uVolti;")
    s("if(mt>8.5){vec2 q=","if(mt>10.5){b=texture(uVolti,vec2(vUv.x*.25,vUv.y)).rgb;b=mix(b,b*b,.5)*b;ru=.52;sss=1.;}\n   else if(mt>8.5){vec2 q=")
    s("const FIG_BUF =","const FIG_TV = { value: null }; { const im = new Image(), t = new THREE.Texture(im); t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; im.onload = () => { t.needsUpdate = true; FIG_TV.pronto = true; }; im.src = FIG_VOLTI; FIG_TV.value = t; }\nconst FIG_BUF =")
    s("{ uMot: FIG_MOT,","{ uMot: FIG_MOT, uVolti: FIG_TV,");return g
