h=open('gioco.html').read();f=open('film.js').read()
def s(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a));h=h.replace(a,b)
import re
m=re.search(r"if\(k>6\.5&&k<7\.5\)\{[^}]*\}",h).group(0)
s(m,"if(k>6.5&&k<7.5){ink=0.;id=.02;c=vec3(.075,.065,.13);}")
s("if(k>7.5&&k<9.)sempre=1.;","if(k>6.5&&k<9.)sempre=1.;")
s("dr*.5+hl*.45)","dr*.5+hl*.45*step(.02,dr))")
i=h.rindex('}</script>');open('film.html','w').write(h[:i]+f+'\n'+h[i:])
