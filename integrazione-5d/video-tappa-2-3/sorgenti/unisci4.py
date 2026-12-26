import json,base64
s=open('../film3/gioco_r.html').read();i=s.index('const FIG_DATI=')+15;d=json.JSONDecoder();A,n=d.raw_decode(s[i:])
b=open('dati4.js').read();B=json.loads(b[b.index('=')+1:].rstrip().rstrip(';'))
ba=base64.b64decode(A['b']);bb=base64.b64decode(B['b']);ba+=b'\0'*(-len(ba)%4)
for k,v in B['g'].items():
    for r in v:r[1]+=len(ba)
    A['g'][k]=v
A['b']=base64.b64encode(ba+bb).decode();s=s[:i]+json.dumps(A,separators=(',',':'))+s[i+n:]
open('gioco4.html','w').write(s);print(len(s),list(A['g']))
