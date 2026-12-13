import sys, json, math, time, random; sys.path.insert(0,'/home/claude/blender')
from comun_b import *
e=Escena()
# parqué: tablones de dos tonos
for k in range(40):
    x0=-20+k; e.suelo(x0,x0+1,-6,22,0,'#d39a5c' if k%2 else '#c98d52',0.5)
# zona pintada, línea de tiros libres y semicírculo
e.suelo(-2.45,2.45,-1.2,4.6,0.01,'#1f5f8b',0.35)
# canasta
e.caja(0,3.5,-0.42,1.7,0.95,0.05,'#f4f6fa')
for (x,y,w,h) in((0,3.72,0.62,0.04),(0,3.27,0.62,0.04),(-0.31,3.5,0.04,0.49),(0.31,3.5,0.04,0.49)): e.caja(x,y,-0.385,w,h,0.02,'#e5484d')
for (x,y,w,h) in((0,4.01,1.86,0.06),(0,2.99,1.86,0.06),(-0.89,3.5,0.06,0.96),(0.89,3.5,0.06,0.96)): e.caja(x,y,-0.42,w,h,0.07,'#22303f')
e.caja(0,1.8,-1.6,0.24,3.6,0.24,'#22303f'); e.caja(0,3.45,-1.05,0.16,0.16,1.1,'#22303f'); e.caja(0,0.5,-1.6,0.6,1.0,0.6,'#e5484d')
# aro (toro) y soporte
bm=e.bm
r=bmesh.ops.create_circle(bm,segments=8,radius=0.022)['verts']
import bmesh as _b
bmesh.ops.rotate(bm,verts=r,cent=(0,0,0),matrix=Matrix.Rotation(math.pi/2,3,'X'))
bmesh.ops.translate(bm,verts=r,vec=(0.24,0,0))
geom=list({ed for v in r for ed in v.link_edges})+r
sp=bmesh.ops.spin(bm,geom=geom,cent=(0,0,0),axis=(0,0,1),angle=math.pi*2,steps=24,use_duplicate=False)
vs=list({v for v in bm.verts if abs(math.hypot(v.co.x,v.co.y)-0.24)<0.03 and abs(v.co.z)<0.03})
bmesh.ops.remove_doubles(bm,verts=vs,dist=0.0005)
vs=[v for v in bm.verts if v.is_valid and abs(math.hypot(v.co.x,v.co.y)-0.24)<0.03 and abs(v.co.z)<0.03]
e._fin(vs,'#f0652b',0,3.05,0)
e.caja(0,3.02,-0.3,0.12,0.05,0.2,'#f0652b')
# gradas al fondo y a los lados
asientos=[]; G1='#3b5475'; G2='#46618a'; prof=1.25; sube=0.72
for i in range(6):
    h=1.0+sube*i; zc=-4.2-prof*(i+0.5)
    e.caja(0,h/2,zc,34,h,prof,G1 if i%2 else G2)
    for k in range(38): asientos.append([round(-15.7+k*0.85,2),round(h+0.3,2),round(zc,2)])
    xc=-9.5-prof*(i+0.5)
    e.caja(xc,h/2,7,prof,h,20,G1 if i%2 else G2)
    for k in range(22): asientos.append([round(xc,2),round(h+0.3,2),round(-2.2+k*0.87,2)])
e.caja(0,0.5,-4.05,34,0.94,0.14,'#19b3a6'); e.caja(-9.35,0.5,7,0.14,0.94,20,'#f5a623')
# pared, ventanales y banderines
top=10; zt=-4.2-prof*6-0.3
e.caja(0,top/2,zt,40,top,0.4,'#22344f'); e.caja(-9.5-prof*6-0.3,top/2,7,0.4,top,26,'#22344f')
for k in range(6): e.caja(-12.5+k*5,7.6,zt+0.25,3.2,2.2,0.06,'#bfe2ff',emis=1.6)
cols=['#e5484d','#f2c230','#19b3a6','#f5a623','#2f7fe0','#d457b0']
for k in range(10): e.caja(-13.5+k*3,5.6,zt+0.25,1.6,1.0,0.04,cols[k%6])
# banquillo y carrito de balones a la derecha
e.caja(6.8,0.42,5,0.55,0.1,4.5,'#f1e3c6'); e.caja(7.05,0.75,5,0.08,0.6,4.5,'#f1e3c6')
for z in(3,5,7): e.caja(6.8,0.2,z,0.4,0.4,0.08,'#2b3a4d')
e.caja(5.0,0.45,9.2,1.2,0.06,0.5,'#2b3a4d')
for dx in(-0.5,0.5): e.caja(5.0+dx,0.22,9.2,0.05,0.45,0.5,'#2b3a4d')
for k in range(3): e.esfera(4.62+k*0.38,0.65,9.2,0.17,'#e8792b')
ob=e.objeto('pabellon')
e.luz(sol=(0.25,-0.45,1.0),fuerza=2.2,cielo='#dfe9ff',fcielo=1.25,angulo=25)
print('verts',len(ob.data.vertices)); t=time.time(); e.hornear(20); print('horneado',round(time.time()-t,1))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blender/pabellon.blend')
e.exportar('/home/claude/tenis/assets/pabellon.glb')
json.dump(asientos,open('/home/claude/tenis/assets/publico_basket.json','w'),separators=(',',':'))
import os; print('glb',os.path.getsize('/home/claude/tenis/assets/pabellon.glb'),'asientos',len(asientos))
previa(ob,'/home/claude/blender/previa_basket.jpg',(3.2,3.3,12.8),(-0.3,2.0,1.6))
