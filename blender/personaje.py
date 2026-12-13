# Piezas del personaje (cuerpo redondeado, extremidades, raqueta y 8 peinados) para montar en el juego.
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
COL=bpy.context.scene.collection
def nuevo(nombre,bm,pivote=(0,0,0),suave=True,subdiv=0):
    """bm en coordenadas del juego relativas al pivote (x, y arriba, z frente)."""
    for v in bm.verts: v.co=Vector((v.co.x,-v.co.z,v.co.y))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for f in bm.faces: f.smooth=suave
    me=bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(nombre,me); COL.objects.link(ob)
    ob.location=(pivote[0],-pivote[2],pivote[1])
    if subdiv:
        m=ob.modifiers.new('s','SUBSURF'); m.levels=subdiv; m.render_levels=subdiv
    return ob
def torno(bm,perfil,pasos=20):
    """perfil [(radio,y)] girado alrededor del eje vertical."""
    vs=[bm.verts.new((r,y,0)) for r,y in perfil]
    es=[bm.edges.new((vs[i],vs[i+1])) for i in range(len(vs)-1)]
    bmesh.ops.spin(bm,geom=vs+es,cent=(0,0,0),axis=(0,1,0),angle=math.pi*2,steps=pasos,use_duplicate=False)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=0.0008)
def esfera(bm,c,r,esc=(1,1,1),u=14,v=10):
    vs=bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=r)['verts']
    for q in vs: q.co=Vector((q.co.x,q.co.z,q.co.y))          # eje de la esfera hacia arriba (y)
    for q in vs: q.co=Vector((q.co.x*esc[0]+c[0],q.co.y*esc[1]+c[1],q.co.z*esc[2]+c[2]))
    return vs
B=bmesh.new
# cuerpo (camiseta) y pantalón
bm=B(); torno(bm,[(0,0.60),(0.20,0.60),(0.295,0.66),(0.315,0.78),(0.30,0.92),(0.26,1.05),(0.20,1.15),(0.12,1.21),(0,1.22)],24); nuevo('cuerpo',bm)
bm=B(); torno(bm,[(0,0.43),(0.19,0.44),(0.275,0.49),(0.315,0.58),(0.31,0.68),(0.0,0.68)],24); nuevo('pantalon',bm)
# pierna y zapato (pivote en la cadera)
bm=B(); torno(bm,[(0,-0.43),(0.07,-0.43),(0.078,-0.25),(0.092,-0.02),(0.06,0.04),(0,0.05)],12); nuevo('pierna',bm,(0,0.5,0))
bm=B(); esfera(bm,(0,-0.455,0.055),0.1,(1.05,0.62,1.65),14,8)
for v in bm.verts:
    if v.co.y<-0.49: v.co.y=-0.49
nuevo('zapato',bm,(0,0.5,0))
bm=B(); esfera(bm,(0,-0.495,0.055),0.1,(1.1,0.12,1.72),14,6); nuevo('suela',bm,(0,0.5,0))
# brazo con mano tipo manopla, y manga (pivote en el hombro)
bm=B(); torno(bm,[(0,-0.40),(0.05,-0.40),(0.058,-0.22),(0.07,-0.04),(0.05,0.02),(0,0.03)],12); esfera(bm,(0,-0.45,0),0.088,(1,1.08,1),12,8); nuevo('brazo',bm,(0,0,0))
bm=B(); torno(bm,[(0,-0.17),(0.09,-0.165),(0.098,-0.08),(0.092,0.02),(0.06,0.07),(0,0.08)],12); nuevo('manga',bm,(0,0,0))
# raqueta: mango, marco ovalado y cuerdas (pivote en el hombro, como el brazo)
bm=B(); torno(bm,[(0,-0.74),(0.028,-0.74),(0.03,-0.5),(0.022,-0.46),(0,-0.46)],8)
nuevo('mango',bm)
bm=B()
c=bmesh.ops.create_circle(bm,segments=8,radius=0.02)['verts']
for q in c: q.co=Vector((q.co.x+0.2,0,q.co.y))
es=list({e for q in c for e in q.link_edges})
bmesh.ops.spin(bm,geom=c+es,cent=(0,0,0),axis=(0,0,1),angle=math.pi*2,steps=24,use_duplicate=False)
bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=0.0008)
for q in bm.verts: q.co=Vector((q.co.x,q.co.y*1.25-1.0,q.co.z))
# cuello de la raqueta
for sx in(-1,1):
    vs=bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=0.014,radius2=0.014,depth=0.16)['verts']
    for q in vs: q.co=Vector((q.co.x,q.co.z,q.co.y))
    bmesh.ops.rotate(bm,verts=vs,cent=(0,0,0),matrix=Matrix.Rotation(sx*0.5,3,'Z'))
    bmesh.ops.translate(bm,verts=vs,vec=(sx*0.04,-0.76,0))
nuevo('raqueta',bm)
bm=B(); vs=bmesh.ops.create_circle(bm,cap_ends=True,segments=24,radius=0.19)['verts']
for q in vs: q.co=Vector((q.co.x,q.co.y*1.25-1.0,0))
nuevo('cuerdas',bm,suave=False)
# ---------- peinados (pivote en el centro de la cabeza, radio 0.36) ----------
R=0.36
def casco(cond,r=R*1.07,u=28,v=18,esc=(1,1,1)):
    bm=B(); esfera(bm,(0,0,0),r,esc,u,v)
    quita=[f for f in bm.faces if not cond(*(f.calc_center_median()/r))]
    bmesh.ops.delete(bm,geom=quita,context='FACES'); return bm
corto=lambda x,y,z:(y>0.52-0.25*max(0,-z)) or (z<-0.15 and y>-0.38) or (abs(x)>0.72 and z<0.25 and y>-0.1)
nuevo('pelo1',casco(corto))
nuevo('pelo2',casco(lambda x,y,z:(z>0 and y>0.30) or (z<=0.1 and y>-0.4) or (abs(x)>0.7 and z<0.3 and y>-0.2)))
melena=lambda x,y,z:(y>0.5) or (z<0.22 and y>-0.72) or (abs(x)>0.62 and z<0.42 and y>-0.72)
bm=casco(melena,R*1.1,28,18)
for q in bm.verts:
    if q.co.y<-0.05: q.co.x*=1.06; q.co.z=q.co.z*1.05-0.01
nuevo('pelo3',bm)
bm=casco(melena,R*1.1,28,18)
bm2=[]; torno(bm,[(0.34,-0.26),(0.37,-0.5),(0.36,-0.78),(0.30,-0.92)],28)
bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().y<-0.24 and f.calc_center_median().z>0.12],context='FACES')
nuevo('pelo4',bm)
bm=casco(corto); esfera(bm,(0,0.16,-0.40),0.12,(1,1,1),12,8); esfera(bm,(0,-0.02,-0.52),0.11,(0.9,1.5,0.9),12,8); esfera(bm,(0,-0.26,-0.56),0.07,(0.9,1.6,0.9),10,6); nuevo('pelo5',bm)
bm=B()
for i in range(6):
    a=-1.0+i*0.36; vs=bmesh.ops.create_cone(bm,cap_ends=True,segments=10,radius1=0.085,radius2=0.004,depth=0.30)['verts']
    for q in vs: q.co=Vector((q.co.x,q.co.z,q.co.y))
    bmesh.ops.rotate(bm,verts=vs,cent=(0,0,0),matrix=Matrix.Rotation(a,3,'X'))
    bmesh.ops.translate(bm,verts=vs,vec=(0,math.cos(a)*(R+0.1),math.sin(a)*(R+0.1)))
torno(bm,[(0,R*1.03),(0.1,R*1.02)],8)
nuevo('pelo6',bm)
bm=B(); n=26
for i in range(n):
    yy=1-(i+0.5)/n*1.25; rr=math.sqrt(max(0,1-yy*yy)); th=i*2.39996
    x,y,z=rr*math.cos(th),yy,rr*math.sin(th)
    if z>0.35 and y<0.45: continue
    esfera(bm,(x*R*1.12,y*R*1.12+0.02,z*R*1.12),0.135,(1,1,1),8,6)
esfera(bm,(0,0.03,-0.02),R*1.08,(1,1,0.98),16,10)
bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z>0.14 and f.calc_center_median().y<0.2 and f.calc_center_median().length<R*1.09],context='FACES')
nuevo('pelo7',bm)
bm=casco(corto)
for sx in(-1,1): esfera(bm,(sx*0.26,0.33,-0.03),0.15,(1,1,1),12,8)
nuevo('pelo8',bm)
m=bpy.data.materials.new('m')
for o in COL.objects: o.data.materials.append(m)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blender/personaje.blend')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath='/home/claude/tenis/assets/personaje.glb',export_format='GLB',export_texcoords=False,export_materials='NONE',export_apply=True,export_yup=True)
print('glb',os.path.getsize('/home/claude/tenis/assets/personaje.glb'),[(o.name,len(o.data.vertices)) for o in COL.objects])
