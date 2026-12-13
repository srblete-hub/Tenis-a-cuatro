import sys, json, math, time; sys.path.insert(0,'/home/claude/blender')
from comun_b import *
HL,HW,SVC,IND=11.885,5.485,6.4,4.115
e=Escena()
ARC='#cf6a33'; ARC2='#a9532b'; BL='#fff6ea'
# suelos
# zona exterior en cuatro tiras alrededor de la pista (sin solaparse con ella)
e.suelo(-13,-HW,-19.5,19.5,0,ARC2,0.5); e.suelo(HW,13,-19.5,19.5,0,ARC2,0.5)
e.suelo(-HW,HW,-19.5,-HL,0,ARC2,0.5); e.suelo(-HW,HW,HL,19.5,0,ARC2,0.5)
e.suelo(-HW,HW,-HL,HL,0.0,ARC,0.3)
# postes de la red
for sx in(-1,1): e.cil(sx*(HW+0.9),0.56,0,0.06,0.06,1.12,'#2b3a4d',10)
# vallas perimetrales (lonas)
MURO='#1c5a86'; MURO2='#e9eef5'
for sx in(-1,1):
    e.caja(sx*12.6,0.54,0,0.3,1.04,39.4,MURO); e.caja(sx*12.6,1.13,0,0.34,0.08,39.4,MURO2)
for z in(-19.4,19.4):
    e.caja(0,0.54,z,24.8,1.04,0.3,MURO); e.caja(0,1.13,z,24.8,0.08,0.34,MURO2)
# gradas: fondo y laterales, 6 filas
asientos=[]; G1='#5d7189'; G2='#6d829b'
N=6; prof=1.25; sube=0.72
for i in range(N):
    h=1.3+sube*i; zc=-19.8-prof*(i+0.5)
    e.caja(0,h/2,zc,29+2*prof*i*0,h,prof,G1 if i%2 else G2)
    for k in range(33): asientos.append([round(-13.6+k*0.85,2),round(h+0.3,2),round(zc,2)])
    for sx in(-1,1):
        xc=sx*(12.9+prof*(i+0.5))
        e.caja(xc,h/2,-1.2,prof,h,38.8,G1 if i%2 else G2)
        for k in range(44): asientos.append([round(xc,2),round(h+0.3,2),round(-19.9+k*0.87,2)])
# muro alto trasero con pilares y banderas
top=1.3+sube*N+1.0; zt=-19.8-prof*N-0.2
e.caja(0,top/2,zt,46,top,0.4,'#3f536b')
for sx in(-1,1): e.caja(sx*(12.9+prof*N+0.2),top/2,-1.2,0.4,top,38.8,'#3f536b')
cols=['#e5484d','#f2c230','#19b3a6','#f5a623','#2f7fe0','#d457b0']
for k in range(9):
    x=-16+k*4; e.cil(x,top+1.3,zt,0.05,0.05,2.6,'#e9eef5',6); e.caja(x+0.55,top+2.25,zt,1.0,0.6,0.03,cols[k%6])
# marcador del estadio
e.caja(-9.5,top+1.9,zt+0.1,6,3.2,0.5,'#22303f'); e.caja(-9.5,top+1.9,zt+0.37,5.4,2.6,0.05,'#101a28')
# torres de luz
for sx in(-1,1):
    e.cil(sx*21.5,8,zt-0.5,0.22,0.3,16,'#7d8a99',8); e.caja(sx*21.5,16.4,zt-0.5,3.4,1.6,0.5,'#2b3a4d'); e.caja(sx*21.5,16.4,zt-0.2,3.0,1.2,0.06,'#fff7d6',emis=2)
# silla del juez con sombrilla
jx=-(HW+1.7)
for dx in(-0.35,0.35):
    for dz in(-0.35,0.35): e.caja(jx+dx,0.9,dz,0.07,1.8,0.07,'#e9eef5')
for yy in(0.5,1.0,1.4): e.caja(jx,yy,0.35,0.7,0.05,0.07,'#e9eef5')
e.caja(jx,1.83,0,0.85,0.08,0.85,'#f1e3c6'); e.caja(jx-0.4,2.25,0,0.07,0.8,0.85,'#f1e3c6')
e.cil(jx-0.45,2.6,0,0.03,0.03,2.0,'#e9eef5',6); e.cil(jx-0.2,3.75,0,1.5,0.02,0.5,'#e5484d',12)
# banquillos, toallas y nevera
bx=HW+2.0
for z in(-3.6,3.6):
    e.caja(bx,0.42,z,0.55,0.1,2.3,'#f1e3c6'); e.caja(bx-0.2,0.2,z-1.0,0.08,0.4,0.08,'#2b3a4d'); e.caja(bx-0.2,0.2,z+1.0,0.08,0.4,0.08,'#2b3a4d')
    e.caja(bx+0.2,0.2,z-1.0,0.08,0.4,0.08,'#2b3a4d'); e.caja(bx+0.2,0.2,z+1.0,0.08,0.4,0.08,'#2b3a4d')
    e.caja(bx+0.25,0.75,z,0.08,0.6,2.3,'#f1e3c6'); e.caja(bx,0.5,z+0.5,0.5,0.06,0.4,'#19b3a6' if z<0 else '#f5a623')
e.caja(bx,0.3,0,0.6,0.6,0.9,'#2f7fe0'); e.caja(bx,0.62,0,0.64,0.06,0.94,'#e9eef5')
# árboles tras la grada del fondo
import random; random.seed(4)
for k in range(16):
    x=-30+k*4+random.uniform(-1,1); r=random.uniform(2.6,3.8)
    e.cil(x,3,zt-7,0.35,0.45,6,'#6b4a2f',6); e.esfera(x,7.5,zt-7,r,'#3f8f5a' if k%2 else '#4fa36a',1,1.15,1,10,6)
ob=e.objeto('estadio')
e.luz(sol=(-0.45,-0.55,1.0),fuerza=3.0,cielo='#c8e1ff',fcielo=1.15)
print('verts',len(ob.data.vertices),'caras',len(ob.data.polygons)); t=time.time()
e.hornear(20); print('horneado',round(time.time()-t,1),'s')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blender/estadio_tenis.blend')
e.exportar('/home/claude/tenis/assets/estadio.glb')
json.dump(asientos,open('/home/claude/tenis/assets/publico_tenis.json','w'),separators=(',',':'))
import os; print('glb',os.path.getsize('/home/claude/tenis/assets/estadio.glb'),'asientos',len(asientos))
previa(ob,'/home/claude/blender/previa_tenis.jpg',(0,8.6,25.5),(0,0.4,-2.2))
