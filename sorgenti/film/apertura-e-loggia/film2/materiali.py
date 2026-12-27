import bpy,numpy as np,math
from mathutils import Vector
MAT={}
W=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],-1)   # y in alto -> z in alto (Blender), z avanti -> -y
def nodi(n):m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def semplice(n,c,r=.6,met=0):
    m,N,L,b=nodi(n);b.inputs['Base Color'].default_value=(*[x**2.2 for x in c],1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=met;return m
def motivo(n=512):
    """melagrana damascata: disegno d'oro su fondo di seta, ripetibile"""
    y,x=np.mgrid[0:n,0:n]/n;M=np.zeros((n,n))
    def uno(cx,cy):
        X=(x-cx+.5)%1-.5;Y=(y-cy+.5)%1-.5;X=X*2.0;Y=Y*2.0;r=np.hypot(X,Y*.80);a=np.arctan2(X,Y);R=np.zeros_like(X)
        fo=.80*(1+.05*np.cos(10*a))*(1-.18*np.abs(np.sin(a/2))**3);R=np.maximum(R,(np.abs(r-fo*.86)<.035));R=np.maximum(R,(np.abs(r-fo*.70)<.016))
        p=np.hypot(X/.26,(Y+.02)/.36);R=np.maximum(R,(p<1)&~((np.abs(((X+Y)*9)%1-.5)<.13)|(np.abs(((X-Y)*9)%1-.5)<.13)));R=np.maximum(R,np.abs(p-1.22)<.10)
        for k in range(7):
            an=-1.2+k*.4;ux=np.sin(an);uy=np.cos(an);l=X*ux+(Y-.12)*uy;t=X*uy-(Y-.12)*ux;q=((l-.42)/.15)**2+(t/(.052))**2;R=np.maximum(R,q<1)
        for sg in(-1,1):
            q=((X*sg-.20-.25*(Y+.50))/.10)**2+((Y+.50)/.13)**2;R=np.maximum(R,q<1);R=np.maximum(R,(np.abs(X)<.018)&(Y<-.3)&(Y>-.70))
        return R
    M=np.maximum(uno(.5,.25),uno(0,.75));from scipy.ndimage import gaussian_filter as g;return g(M.astype(float),.9,mode='wrap')
def immagine(nome,A):
    n=A.shape[0];im=bpy.data.images.new(nome,A.shape[1],n,float_buffer=True,is_data=True);px=np.ones((n,A.shape[1],4),np.float32);px[...,:3]=A[...,None] if A.ndim==2 else A;im.pixels.foreach_set(px.ravel());return im
_mot=[None]
def materiale(k):
    if k in MAT:return MAT[k]
    m,N,L,b=nodi(k);at=N.new('ShaderNodeVertexColor');at.layer_name='col';I=b.inputs
    def bump(tex,forza,dist=.01):bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=forza;bp.inputs['Distance'].default_value=dist;L.new(tex,bp.inputs['Height']);L.new(bp.outputs[0],I['Normal'])
    def rumore(sc,det=3):t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=det;g=N.new('ShaderNodeTexCoord');L.new(g.outputs['Object'],t.inputs['Vector']);return t
    L.new(at.outputs[0],I['Base Color']);I['Roughness'].default_value=.7
    if k=='pelle':I['Subsurface Weight'].default_value=.22;I['Subsurface Radius'].default_value=(.09,.035,.02);I['Subsurface Scale'].default_value=.35;I['Roughness'].default_value=.48;I['Specular IOR Level'].default_value=.35;t=rumore(70);bump(t.outputs[0],.05)
    if k=='occhio':I['Roughness'].default_value=.06;I['Coat Weight'].default_value=1
    if k in('volto','occhiov'):
        im=bpy.data.images.get('volti.png') or bpy.data.images.load('/home/user/film2/volti.png');t=N.new('ShaderNodeTexImage');t.image=im;t.interpolation='Cubic';uv=N.new('ShaderNodeUVMap');L.new(uv.outputs[0],t.inputs[0])
        if k=='occhiov':L.new(t.outputs[0],I['Base Color']);I['Roughness'].default_value=.06;I['Coat Weight'].default_value=1
        else:g=N.new('ShaderNodeGamma');g.inputs[1].default_value=.88;L.new(t.outputs[0],g.inputs[0]);L.new(g.outputs[0],I['Base Color']);I['Subsurface Weight'].default_value=.12;I['Subsurface Radius'].default_value=(.09,.035,.02);I['Subsurface Scale'].default_value=.2;I['Roughness'].default_value=.5;I['Specular IOR Level'].default_value=.35
    if k=='pelo':I['Roughness'].default_value=.55;I['Sheen Weight'].default_value=.3;t=rumore(60);bump(t.outputs[0],.25)
    if k=='velluto':I['Sheen Weight'].default_value=.8;I['Sheen Roughness'].default_value=.35;I['Roughness'].default_value=.85;t=rumore(130);bump(t.outputs[0],.12,.004)
    if k=='lino':t=rumore(150);bump(t.outputs[0],.10,.004);I['Roughness'].default_value=.8
    if k=='cuoio':I['Roughness'].default_value=.45
    if k=='oro':I['Metallic'].default_value=1;I['Roughness'].default_value=.24;t=rumore(26);bump(t.outputs[0],.10)
    if k=='perla':I['Roughness'].default_value=.18;I['Coat Weight'].default_value=.6
    if k=='gemma':I['Roughness'].default_value=.05;I['Coat Weight'].default_value=1
    if k in('broccato','ricamo'):
        if _mot[0] is None:_mot[0]=motivo()
        im=bpy.data.images.get('motivo') or immagine('motivo',_mot[0]);im.pack();t=N.new('ShaderNodeTexImage');t.image=im;uv=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,2.6,1) if k=='broccato' else (1,3.4,1);L.new(uv.outputs[0],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector'])
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';F=t.outputs[0];sock=[s for s in mx.inputs if s.type=='RGBA'];L.new(F,mx.inputs[0]);
        if k=='broccato':L.new(at.outputs[0],sock[0]);sock[1].default_value=(.80,.47,.13,1)
        else:sock[0].default_value=(.72,.42,.12,1);sock[1].default_value=(.32,.03,.035,1)
        L.new([s for s in mx.outputs if s.type=='RGBA'][0],I['Base Color']);mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=.75;
        if k=='broccato':L.new(F,mm.inputs[0]);L.new(mm.outputs[0],I['Metallic'])
        else:I['Metallic'].default_value=.55
        I['Roughness'].default_value=.42;I['Sheen Weight'].default_value=.35;bump(F,.35,.012)
    MAT[k]=m;return m
def oggetto(nome,p):
    me=bpy.data.meshes.new(nome);v=W(p['v']);t=p['t'];me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.loops.add(len(t)*3);me.loops.foreach_set('vertex_index',t.astype(np.int32).ravel());me.polygons.add(len(t));me.polygons.foreach_set('loop_start',np.arange(0,len(t)*3,3,dtype=np.int32));me.update(calc_edges=True)
    c=me.color_attributes.new('col','FLOAT_COLOR','POINT');q=np.ones((len(v),4),np.float32);q[:,:3]=np.clip(p['col'],0,1)**2.2;c.data.foreach_set('color',q.ravel())
    if p['uv'] is not None:
        u=p['uv'][t].copy();w=u[...,0];sp=(w.max(1)-w.min(1))>.3
        if p['mat']=='volto':
            from PIL import Image as Im;u[...,0]/=Im.open('/home/user/film2/volti.png').width/512
        elif p['mat']!='ricamo':u[sp,:,0]=np.where(u[sp,:,0]<.2,u[sp,:,0]+(1.0 if w.max()>.6 else .45),u[sp,:,0])
        l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',u.astype(np.float32).ravel())
    me.polygons.foreach_set('use_smooth',np.ones(len(t),bool));me.update();me.materials.append(materiale('occhiov' if p['mat']=='volto' and 'occhio_' in nome else p['mat']));o=bpy.data.objects.new(nome,me);bpy.context.collection.objects.link(o);return o
def luce(tipo,pos,e,size,c,verso=(0,0,1.3)):
    d=bpy.data.lights.new('l',tipo);d.energy=e;d.color=c;
    if tipo=='AREA':d.size=size
    if tipo=='SUN':d.angle=size
    o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(verso)-Vector(pos)).to_track_quat('-Z','Y').to_euler();return o
def mondo(c,f):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=f
def camera(pos,look,lens):
    s=bpy.context.scene;c=s.camera
    if not c:d=bpy.data.cameras.new('c');c=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(c);s.camera=c
    c.data.lens=lens;c.location=pos;c.rotation_euler=(Vector(look)-Vector(pos)).to_track_quat('-Z','Y').to_euler();return c
def ciclo(spp,res):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=0;s.cycles.caustics_reflective=False;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.05;s.render.use_persistent_data=True;s.render.resolution_x,s.render.resolution_y=res;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
