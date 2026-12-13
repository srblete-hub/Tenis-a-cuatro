import sys, json, math, time, random, os; sys.path.insert(0,'/home/claude/blender')
from comun_b import *
HL,HW=11.885,5.485; AX,AZ=9.5,17.5
e=Escena()
NAVY='#17375e'; CAP='#f3ead8'; TEAL='#1f9d8b'; AMB='#f5a623'
# postes de la red
for sx in(-1,1): e.cil(sx*(HW+0.9),0.56,0,0.07,0.07,1.12,'#22303f',10); e.esfera(sx*(HW+0.9),1.15,0,0.09,'#f3ead8')
# vallas con paneles de colores
for sx in(-1,1):
    e.caja(sx*(AX+0.15),0.62,0,0.3,1.2,2*AZ+0.6,NAVY); e.caja(sx*(AX+0.15),1.27,0,0.36,0.1,2*AZ+0.6,CAP)
    for k in range(11):
        z=-15+k*3.0; e.caja(sx*(AX-0.012),0.62,z,0.02,0.78,2.3,[TEAL,AMB,CAP][k%3])
for sz in(-1,1):
    e.caja(0,0.62,sz*(AZ+0.15),2*AX-0.1,1.2,0.3,NAVY); e.caja(0,1.27,sz*(AZ+0.15),2*AX-0.1,0.1,0.36,CAP)
    for k in range(6):
        x=-7.5+k*3.0; e.caja(x,0.62,sz*(AZ-0.012),2.3,0.78,0.02,[AMB,CAP,TEAL][k%3])
# gradas pegadas a la pista: 7 filas a los lados y al fondo
asientos=[]; G1='#4b6079'; G2='#5a7090'; N=7; prof=1.1; sube=0.62; paso=0.76
for i in range(N):
    h=1.5+sube*i; col=G1 if i%2 else G2; tira=[TEAL,AMB][i%2]
    zc=-(AZ+0.35+prof*(i+0.5)); ancho=2*(AX+0.35+prof*N)
    e.caja(0,h/2,zc,ancho,h,prof,col); e.caja(0,h+0.05,zc+prof*0.32,ancho-0.4,0.1,prof*0.3,tira)
    n=int((ancho-1)/paso)
    for k in range(n): asientos.append([round(-(n-1)*paso/2+k*paso,2),round(h+0.32,2),round(zc-0.1,2),0])
    for sx in(-1,1):
        xc=sx*(AX+0.35+prof*(i+0.5)); z0,z1=-(AZ+0.35),15.5
        e.caja(xc,h/2,(z0+z1)/2,prof,h,z1-z0,col); e.caja(xc-sx*prof*0.32,h+0.05,(z0+z1)/2,prof*0.3,0.1,z1-z0-0.4,tira)
        n=int((z1-z0-0.6)/paso)
        for k in range(n): asientos.append([round(xc+sx*0.1,2),round(h+0.32,2),round(z0+0.5+k*paso,2),-sx])
# muro alto, toldo y banderines
top=1.5+sube*N+1.3; R=AX+0.35+prof*N+0.25; zt=-(AZ+0.35+prof*N+0.25)
e.caja(0,top/2,zt,2*R+0.4,top,0.4,'#2c4263')
for sx in(-1,1): e.caja(sx*R,top/2,(zt+15.5)/2,0.4,top,15.5-zt,'#2c4263')
cols=['#e5484d','#f2c230',TEAL,AMB,'#2f7fe0','#d457b0']
for k in range(13):
    x=-R+1.5+k*(2*R-3)/12; e.cil(x,top+1.1,zt,0.05,0.05,2.2,CAP,6); e.caja(x+0.5,top+1.85,zt,0.9,0.55,0.03,cols[k%6])
for sx in(-1,1):
    for k in range(7):
        z=zt+3+k*4.2; e.cil(sx*R,top+1.1,z,0.05,0.05,2.2,CAP,6); e.caja(sx*R,top+1.85,z+0.5,0.03,0.55,0.9,cols[(k+2)%6])
# marcador grande al fondo
e.caja(0,top+2.2,zt-0.2,9,3.4,0.5,'#1a2738'); e.caja(0,top+2.2,zt+0.07,8.4,2.8,0.05,'#0e1826')
for dx,c in((-2.6,AMB),(2.6,TEAL)): e.caja(dx,top+2.2,zt+0.11,2.2,1.6,0.03,c,emis=0.6)
# torres de luz
for sx in(-1,1):
    e.cil(sx*(R+2.5),9,zt-1,0.25,0.34,18,'#7d8a99',8); e.caja(sx*(R+2.5),18.6,zt-1,3.6,1.7,0.5,'#2b3a4d'); e.caja(sx*(R+2.5),18.6,zt-0.72,3.2,1.3,0.06,'#fff7d6',emis=2.5)
# silla del juez con sombrilla
jx=-(HW+1.9)
for dx in(-0.38,0.38):
    for dz in(-0.38,0.38): e.caja(jx+dx,0.95,dz,0.08,1.9,0.08,CAP)
for yy in(0.5,1.0,1.45): e.caja(jx,yy,0.38,0.76,0.06,0.08,CAP); e.caja(jx,yy,-0.38,0.76,0.06,0.08,CAP)
e.caja(jx,1.94,0,0.95,0.09,0.95,'#e8c98f'); e.caja(jx-0.44,2.4,0,0.08,0.85,0.95,'#e8c98f')
e.cil(jx-0.5,2.7,0,0.035,0.035,2.2,CAP,6); e.cil(jx-0.2,3.95,0,1.7,0.03,0.55,'#e5484d',14); e.esfera(jx-0.2,4.25,0,0.08,CAP)
# banquillos con toallas, nevera y bolsas
bx=HW+2.3
for z,ct in((-3.8,TEAL),(3.8,AMB)):
    e.caja(bx,0.45,z,0.6,0.1,2.5,'#e8c98f'); e.caja(bx+0.28,0.82,z,0.08,0.65,2.5,'#e8c98f')
    for dz in(-1.1,1.1):
        for dx in(-0.22,0.22): e.caja(bx+dx,0.2,z+dz,0.08,0.4,0.08,'#22303f')
    e.caja(bx,0.53,z+0.6,0.5,0.06,0.45,ct); e.esfera(bx-0.05,0.68,z-0.6,0.22,ct,1.6,0.8,1)
e.caja(bx,0.32,0,0.65,0.64,1.0,'#2f7fe0'); e.caja(bx,0.67,0,0.7,0.07,1.05,CAP)
# árboles y nubes de fondo
random.seed(4)
for k in range(18):
    x=-36+k*4.3+random.uniform(-1,1); r=random.uniform(2.8,4.2)
    e.cil(x,4,zt-8,0.4,0.5,8,'#6b4a2f',6); e.esfera(x,9.5,zt-8,r,'#3f9a5e' if k%2 else '#52ad6c',1,1.15,1,10,6)
ob=e.objeto('estadio')
# suelo con la textura pintada; se hornea con luz y sombras a una imagen
me=bpy.data.meshes.new('suelo'); me.from_pydata([(-AX,-AZ,0),(AX,-AZ,0),(AX,AZ,0),(-AX,AZ,0)],[],[(0,1,2,3)])
uv=me.uv_layers.new(name='uv')
for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=c
su=bpy.data.objects.new('suelo',me); bpy.context.scene.collection.objects.link(su)
m=bpy.data.materials.new('suelo'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=0.95
alb=nt.nodes.new('ShaderNodeTexImage'); alb.image=bpy.data.images.load('/home/claude/blender/suelo_albedo.png'); nt.links.new(alb.outputs['Color'],b.inputs['Base Color'])
dest=nt.nodes.new('ShaderNodeTexImage'); dest.image=bpy.data.images.new('horno',1024,2048); nt.nodes.active=dest; me.materials.append(m)
# red solo para proyectar sombra
bmr=bmesh.new(); r=bmesh.ops.create_cube(bmr,size=1)['verts']; bmesh.ops.scale(bmr,verts=r,vec=(2*HW+1.8,0.03,0.95)); bmesh.ops.translate(bmr,verts=r,vec=(0,0,0.52))
mr=bpy.data.meshes.new('red'); bmr.to_mesh(mr); red=bpy.data.objects.new('red',mr); bpy.context.scene.collection.objects.link(red)
e.luz(sol=(-0.5,-0.42,1.0),fuerza=3.3,cielo='#cfe4ff',fcielo=1.1,angulo=4)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=40; sc.cycles.max_bounces=3
try: sc.cycles.use_denoising=True
except Exception: pass
for o in bpy.context.view_layer.objects: o.select_set(False)
su.select_set(True); bpy.context.view_layer.objects.active=su; sc.render.bake.target='IMAGE_TEXTURES'; sc.render.bake.margin=4
t=time.time(); bpy.ops.object.bake(type='COMBINED'); print('suelo horneado',round(time.time()-t,1),'s')
sc.view_settings.view_transform='Standard'
dest.image.filepath_raw='/home/claude/blender/suelo_horneado.png'; dest.image.file_format='PNG'; dest.image.save()
t=time.time(); e.hornear(24); print('estadio horneado',round(time.time()-t,1),'s','verts',len(ob.data.vertices))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blender/estadio_tenis.blend')
bpy.data.objects.remove(red)
e.exportar('/home/claude/tenis/assets/estadio.glb')
json.dump(asientos,open('/home/claude/tenis/assets/publico_tenis.json','w'),separators=(',',':'))
print('glb',os.path.getsize('/home/claude/tenis/assets/estadio.glb'),'asientos',len(asientos))
