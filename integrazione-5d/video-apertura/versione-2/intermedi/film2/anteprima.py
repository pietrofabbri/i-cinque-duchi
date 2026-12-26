import bpy,pickle,numpy as np,sys,math
from mathutils import Vector
from materiali import *
D=pickle.load(open('figure.pkl','rb'))
def prova(lista,out,cam,look,res=(1100,1100),spp=24,lens=60):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;MAT.clear()
    for n,x,ry in lista:
        for k,p in D[n]['p'].items():
            o=oggetto(n+'_'+k,p);o.location=(x,0,0);o.rotation_euler=(0,0,ry)
    bpy.ops.mesh.primitive_plane_add(size=60);bpy.context.object.data.materials.append(semplice('pav',(.45,.40,.34),.8))
    luce('AREA',(-4,-5,6),900,4,(1,.93,.82));luce('AREA',(5,-3,3),180,5,(.7,.8,1));luce('AREA',(2,5,5),500,2,(1,.85,.6));mondo((.30,.33,.40),.6)
    camera(cam,look,lens);ciclo(spp,res);s.render.filepath=out;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    if sys.argv[1]==str(0):prova([('borso',-.0,.35)],'/home/user/film2/v1.png',(0.1,-3.4,2.55),(0,0,2.35),lens=85)
    if sys.argv[1]==str(1):prova([('borso',-2.4,.3),('papa',-.8,.2),('paggio',.8,-.2),('maurelio',2.4,-.3)],'/home/user/film2/v2.png',(0,-9.5,2.4),(0,0,1.6),res=(1600,1000),lens=50)
