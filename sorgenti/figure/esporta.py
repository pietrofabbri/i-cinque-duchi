"""Alleggerisce i personaggi e li scrive in un file unico per Three.js, con l'ombra di contatto già calcolata"""
import bpy,pickle,numpy as np,json,base64,sys,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from figure import normali
import os;from PIL import Image;NV=Image.open('volti.png').width//512;KS=float(os.environ.get('LEGGERO','1'));USC=os.environ.get('USCITA','figure_dati.js')
D=pickle.load(open('figure.pkl','rb'));bpy.ops.wm.read_factory_settings(use_empty=True)
MATS=['pelle','occhio','pelo','velluto','lino','cuoio','oro','perla','gemma','broccato','ricamo','volto'];PESO=dict(occhio=.12,pelle=.30,pelo=.16,oro=.22,perla=.2,gemma=.4,broccato=.22,ricamo=.10,velluto=.2,lino=.16,cuoio=.2,volto=.7)
rg=np.random.default_rng(1);z=rg.uniform(.05,1,40);a=rg.uniform(0,6.283,40);HEM=np.stack([np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z],-1)
OUT={};blob=b''
for n in sys.argv[1:]:
    P=[];
    for k,p in D[n]['p'].items():
        me=bpy.data.meshes.new(k);v=p['v'];t=p['t'];me.from_pydata(v.tolist(),[],t.tolist());c=me.color_attributes.new('col','FLOAT_COLOR','POINT');q=np.ones((len(v),4),np.float32);q[:,:3]=p['col'];c.data.foreach_set('color',q.ravel())
        if p['uv'] is not None:
            u=p['uv'][t].copy();sp=(u[...,0].max(1)-u[...,0].min(1))>.3
            if p['mat'] not in('ricamo','volto'):u[sp,:,0]=np.where(u[sp,:,0]<.2,u[sp,:,0]+(1. if u[...,0].max()>.6 else .45),u[sp,:,0])
            me.uv_layers.new(name='UVMap').data.foreach_set('uv',u.astype(np.float32).ravel())
        o=bpy.data.objects.new(k,me);bpy.context.collection.objects.link(o);r=PESO[p['mat']]*KS
        if k=='viso':r=.42*max(KS,.6)
        if k=='cranio':r=.14
        if k=='volto':r=.8
        if k=='capelli':r=max(r,.30)
        if k.startswith('occhio_') and p['mat']=='volto':r=1
        if len(t)<1500:r=max(r,.5 if KS==1 else .22)
        if len(t)*r<(300 if KS==1 else 60):r=1 if KS==1 else .4
        if r<1:m=o.modifiers.new('d','DECIMATE');m.ratio=r
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();nv=len(e.vertices);V=np.empty(nv*3,np.float32);e.vertices.foreach_get('co',V);V=V.reshape(-1,3);T=np.empty(len(e.loop_triangles)*3,np.int32);e.loop_triangles.foreach_get('vertices',T);LT=np.empty(len(T),np.int32);e.loop_triangles.foreach_get('loops',LT)
        C=np.empty(nv*4,np.float32);e.color_attributes['col'].data.foreach_get('color',C);C=C.reshape(-1,4)[:,:3];N=normali(V,T.reshape(-1,3))
        if p['uv'] is not None:
            UL=np.empty(len(e.loops)*2,np.float32);e.uv_layers[0].data.foreach_get('uv',UL);UL=UL.reshape(-1,2)[LT];key=np.concatenate([T[:,None],np.round(UL*(20000 if p['mat']=='volto' else 2000)).astype(np.int32)],1);_,i,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);U=UL[i];V=V[T[i]];N=N[T[i]];C=C[T[i]];T=inv.ravel()
        else:U=np.zeros((len(V),2),np.float32)
        P.append([k,p['g'],MATS.index(p['mat']),V,N,C,U,T.reshape(-1,3)]);o.to_mesh_clear();bpy.data.objects.remove(o)
    AV=np.vstack([x[3] for x in P]);off=np.cumsum([0]+[len(x[3]) for x in P]);AT=np.vstack([x[7]+off[i] for i,x in enumerate(P)]);bv=BVHTree.FromPolygons(AV.tolist(),AT.tolist());AN=np.vstack([x[4] for x in P]);AO=np.ones(len(AV))
    for i in range(len(AV)):
        nn=AN[i];b=np.cross(nn,(0,1,0) if abs(nn[1])<.9 else (1,0,0));b/=np.linalg.norm(b)+1e-9;tt=np.cross(nn,b);O=Vector(AV[i]+nn*.012);s=0
        for h in HEM[::2]:
            d=b*h[0]+tt*h[1]+nn*h[2];r=bv.ray_cast(O,Vector(d),.45)
            if r[0] is not None:s+=(1-r[3]/.45)*h[2]
        AO[i]=max(0,1-s/HEM[::2,2].sum()*1.25)
    for i,x in enumerate(P):
        if x[2]==MATS.index('volto'):q_=.75 if x[0].startswith('occhio') else .45;AO[off[i]:off[i+1]]=np.clip(q_+(1.2-q_)*AO[off[i]:off[i+1]],0,1)
        if x[2]==MATS.index('occhio'):AO[off[i]:off[i+1]]=np.clip(.62+.6*AO[off[i]:off[i+1]],0,1)
        if x[0]=='capelli':AO[off[i]:off[i+1]]=.40+.60*AO[off[i]:off[i+1]]
    G={}
    for i,x in enumerate(P):G.setdefault(x[1],[]).append((x,AO[off[i]:off[i+1]]))
    R=[]
    for g,L in G.items():
        nv=0;arr=[[],[],[],[]];ix=[]
        for x,ao in L:
            m=len(x[3]);arr[0].append(np.round((x[3]-[0,2,0])*8000).astype('<i2'));arr[1].append(np.concatenate([np.round(x[4]*127),np.full((m,1),0)],1).astype('i1'));arr[2].append(np.concatenate([np.round(np.clip(x[5],0,1)*255),np.round(ao[:,None]*255)],1).astype('u1'));arr[3].append(np.concatenate([np.round(x[6]*(8000*np.array([4/NV,1]) if x[2]==MATS.index('volto') else 8000)),np.full((m,1),x[2])],1).astype('<i2'));ix.append(x[7]+nv);nv+=m
        I=np.vstack(ix).ravel();
        parts=[np.concatenate(a,0).tobytes() for a in arr]+[I.astype('<u4').tobytes()];pos=len(blob);
        for b in parts:blob+=b;blob+=b'\0'*(-len(blob)%4)
        pv=D[n]['piv'].get(g);R.append([g,pos,nv,len(I),[round(float(q),4) for q in pv] if pv is not None else [0,0,0]])
    OUT[n]=R;print(n,sum(r[2] for r in R),sum(r[3] for r in R)//3,len(blob)//1024,'KB',flush=True)
from materiali import motivo
from PIL import Image;import io;b=io.BytesIO();Image.fromarray((motivo(256)*255).astype('uint8')).save(b,'PNG');nome=sys.argv[1] if len(sys.argv)<4 else 'figure'
open(USC,'w').write('const FIG_DATI='+json.dumps(dict(g=OUT,b=base64.b64encode(blob).decode(),mot='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()),separators=(',',':'))+';\n')
j=io.BytesIO();Image.open('volti.png').convert('RGB').save(j,'JPEG',quality=86);open(USC,'a').write('const FIG_VOLTI="data:image/jpeg;base64,'+base64.b64encode(j.getvalue()).decode()+'";const FIG_NV='+str(Image.open('volti.png').width//512)+';\n')
