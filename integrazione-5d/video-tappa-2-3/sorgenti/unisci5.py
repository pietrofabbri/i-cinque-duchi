g=open('gioco4.html').read();b=open('base.js').read()
i=g.rindex('}</script>');open('film4.html','w').write(g[:i]+'\n{\n'+b+open('scena4.js').read()+open('cartello.js').read()+open('fine.js').read()+'\n}\n'+g[i:])
