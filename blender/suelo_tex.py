# Textura de la pista de tierra batida: grano, pasadas de cepillo, pisadas y líneas gastadas. 1024x2048 (x: -9.5..9.5 m, z: -17.5..17.5 m)
import numpy as np, cv2
rng=np.random.default_rng(7)
W,H=1024,2048; AX,AZ=9.5,17.5; HL,HW,SVC,IND=11.885,5.485,6.4,4.115
px=lambda x:(x+AX)/(2*AX)*W; pz=lambda z:(z+AZ)/(2*AZ)*H
def ruido(sx,sy):
    n=rng.random((H,W),dtype=np.float32); n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy); n-=n.min(); n/=n.max(); return n
base=np.zeros((H,W,3),np.float32)
pista=np.array([0xd9,0x70,0x36],np.float32)/255; fuera=np.array([0xb8,0x58,0x2b],np.float32)/255
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
dentro=((xx>px(-HW))&(xx<px(HW))&(yy>pz(-HL))&(yy<pz(HL))).astype(np.float32)
dentro=cv2.GaussianBlur(dentro,(0,0),1.2)[...,None]
base[:]=fuera*(1-dentro)+pista*dentro
manchas=ruido(40,40); cepillo=ruido(60,2.2); grano=ruido(0.8,0.8); medio=ruido(9,9)
v=1+(manchas-0.5)*0.22+(cepillo-0.5)*0.30+(grano-0.5)*0.16+(medio-0.5)*0.12
base*=v[...,None]
# zonas gastadas (más claras) cerca de las líneas de fondo y en el centro
for zc in(-HL-0.6,HL+0.6,-HL+1.5,HL-1.5):
    g=np.exp(-(((xx-px(0))/(W*0.2))**2+((yy-pz(zc))/(H*0.035))**2)); base*=(1+0.10*g*ruido(14,5))[...,None]
# pisadas y arrastres oscuros
marcas=np.zeros((H,W),np.float32)
for _ in range(520):
    z=rng.choice([-1,1])*abs(rng.normal(HL-0.5,2.4)); x=rng.normal(0,3.4)
    if abs(x)>AX-0.5 or abs(z)>AZ-0.5: continue
    a=rng.uniform(0,180); l=int(rng.uniform(5,13)); w=int(rng.uniform(3,6))
    cv2.ellipse(marcas,(int(px(x)),int(pz(z))),(l,w),a,0,360,float(rng.uniform(0.25,0.7)),-1)
for _ in range(60):
    z=rng.choice([-1,1])*abs(rng.normal(HL-0.3,1.6)); x=rng.normal(0,3.0); a=rng.uniform(-40,40)
    cv2.ellipse(marcas,(int(px(x)),int(pz(z))),(int(rng.uniform(20,46)),int(rng.uniform(3,6))),a,0,360,float(rng.uniform(0.2,0.45)),-1)
marcas=cv2.GaussianBlur(marcas,(0,0),1.6)
base*=(1-0.33*marcas)[...,None]
# líneas blancas, algo gastadas
lin=np.zeros((H,W),np.float32); g=0.085
def raya(x0,x1,z0,z1): cv2.rectangle(lin,(int(round(px(x0))),int(round(pz(z0)))),(int(round(px(x1))),int(round(pz(z1)))),1.0,-1)
for z in(-HL,HL): raya(-HW-g/2,HW+g/2,z-g*0.75,z+g*0.75)
for x in(-HW,HW,-IND,IND): raya(x-g/2,x+g/2,-HL,HL)
for z in(-SVC,SVC): raya(-IND,IND,z-g/2,z+g/2)
raya(-g/2,g/2,-SVC,SVC)
for z in(-HL,HL): raya(-g/2,g/2,z-0.25*np.sign(z)-0.12,z-0.25*np.sign(z)+0.12)
lin=cv2.GaussianBlur(lin,(0,0),0.7)*(0.80+0.2*ruido(3,3))*(1-0.5*marcas)
blanco=np.array([1.0,0.96,0.90],np.float32)
base=base*(1-lin[...,None])+blanco*lin[...,None]
img=(np.clip(base,0,1)*255).astype(np.uint8)
cv2.imwrite('/home/claude/blender/suelo_albedo.png',cv2.cvtColor(img,cv2.COLOR_RGB2BGR))
print('ok',img.shape)
