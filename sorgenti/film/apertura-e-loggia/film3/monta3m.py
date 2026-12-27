g=open('gioco_r.html').read();b=open('base.js').read()
i=g.rindex('}</script>');open('film3m.html','w').write(g[:i]+'\n{\n'+b+open('scene_m.js').read()+open('cartello.js').read()+open('fine.js').read()+'\n}\n'+g[i:])
