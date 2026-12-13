# Utilidades para construir escenarios con Blender (bpy) y exportarlos ya iluminados ("horneados") a .glb
import bpy, bmesh, math, json
from mathutils import Matrix, Vector

def hexc(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    lin=lambda c: c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
    return (lin(r),lin(g),lin(b),1)

class Escena:
    """Coordenadas del juego: x derecha, y arriba, z hacia la cámara. Blender: (x, -z, y)."""
    def __init__(s):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s.bm=bmesh.new(); s.mats=[]; s.idx={}
    def mat(s,color,emis=0):
        k=(color,emis)
        if k not in s.idx:
            m=bpy.data.materials.new(color); m.use_nodes=True
            b=m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value=hexc(color); b.inputs['Roughness'].default_value=0.9
            if emis:
                b.inputs['Emission Color'].default_value=hexc(color); b.inputs['Emission Strength'].default_value=emis
            s.idx[k]=len(s.mats); s.mats.append(m)
        return s.idx[k]
    def _fin(s,verts,color,x,y,z,rot=None,emis=0):
        mi=s.mat(color,emis); caras=set()
        for v in verts:
            for f in v.link_faces: caras.add(f)
        for f in caras: f.material_index=mi; f.smooth=False
        if rot is not None: bmesh.ops.rotate(s.bm,verts=verts,cent=(0,0,0),matrix=rot)
        bmesh.ops.translate(s.bm,verts=verts,vec=(x,-z,y))
        return verts
    def caja(s,x,y,z,w,h,d,color,rotY=0,emis=0):
        """centro (x,y,z), ancho w (x), alto h (y), fondo d (z)"""
        r=bmesh.ops.create_cube(s.bm,size=1)['verts']
        bmesh.ops.scale(s.bm,verts=r,vec=(w,d,h))
        return s._fin(r,color,x,y,z,Matrix.Rotation(rotY,3,'Z') if rotY else None,emis)
    def suelo(s,x0,x1,z0,z1,y,color,paso=0.5):
        nx=max(1,round((x1-x0)/paso)); nz=max(1,round((z1-z0)/paso))
        r=bmesh.ops.create_grid(s.bm,x_segments=nx,y_segments=nz,size=0.5)['verts']
        bmesh.ops.scale(s.bm,verts=r,vec=(x1-x0,z1-z0,1))
        return s._fin(r,color,(x0+x1)/2,y,(z0+z1)/2)
    def cil(s,x,y,z,r1,r2,h,color,seg=12,emis=0,eje=None):
        r=bmesh.ops.create_cone(s.bm,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=h)['verts']
        v=s._fin(r,color,x,y,z,eje,emis)
        for vv in v:
            for f in vv.link_faces:
                if len(f.verts)==4: f.smooth=True
        return v
    def esfera(s,x,y,z,r,color,sx=1,sy=1,sz=1,u=12,v=8,emis=0):
        rr=bmesh.ops.create_uvsphere(s.bm,u_segments=u,v_segments=v,radius=r)['verts']
        bmesh.ops.scale(s.bm,verts=rr,vec=(sx,sz,sy))
        vs=s._fin(rr,color,x,y,z,None,emis)
        for vv in vs:
            for f in vv.link_faces: f.smooth=True
        return vs
    def objeto(s,nombre):
        me=bpy.data.meshes.new(nombre); s.bm.to_mesh(me); s.bm.free()
        for m in s.mats: me.materials.append(m)
        ob=bpy.data.objects.new(nombre,me); bpy.context.scene.collection.objects.link(ob)
        s.ob=ob; return ob
    def luz(s,sol=(0.5,-0.35,1.0),fuerza=3.2,cielo='#bfdcff',fcielo=1.0,angulo=6):
        sc=bpy.context.scene
        w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
        bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=hexc(cielo); bg.inputs[1].default_value=fcielo
        l=bpy.data.lights.new('sol','SUN'); l.energy=fuerza; l.angle=math.radians(angulo); l.color=(1.0,0.96,0.88)
        o=bpy.data.objects.new('sol',l); sc.collection.objects.link(o)
        d=Vector(sol).normalized(); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    def hornear(s,muestras=24):
        sc=bpy.context.scene; ob=s.ob
        sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=muestras; sc.cycles.use_denoising=False
        sc.cycles.max_bounces=3; sc.cycles.diffuse_bounces=2
        ca=ob.data.color_attributes.new('Col','FLOAT_COLOR','CORNER'); ob.data.color_attributes.active_color=ca
        try: ob.data.color_attributes.render_color_index=0
        except Exception: pass
        for o in bpy.context.view_layer.objects: o.select_set(False)
        ob.select_set(True); bpy.context.view_layer.objects.active=ob
        bk=sc.render.bake; bk.target='VERTEX_COLORS'
        bpy.ops.object.bake(type='COMBINED')
    def exportar(s,ruta):
        for o in bpy.context.view_layer.objects: o.select_set(False)
        s.ob.select_set(True); bpy.context.view_layer.objects.active=s.ob
        # un solo material: el color final ya va en los vértices
        m=bpy.data.materials.new('horneado'); s.ob.data.materials.clear(); s.ob.data.materials.append(m)
        for p in s.ob.data.polygons: p.material_index=0
        bpy.ops.export_scene.gltf(filepath=ruta,use_selection=True,export_format='GLB',export_normals=False,export_texcoords=False,
            export_materials='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_apply=True,export_yup=True)

def previa(ob,ruta,pos,mira,fovV=36,res=(640,360),muestras=6,extra=None):
    """Imagen de comprobación con los colores horneados (sin luces), desde la cámara del juego."""
    sc=bpy.context.scene
    m=bpy.data.materials.new('ver'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; em=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(a.outputs['Color'],em.inputs['Color']); nt.links.new(em.outputs[0],o.inputs['Surface'])
    ob.data.materials.clear(); ob.data.materials.append(m)
    for p in ob.data.polygons: p.material_index=0
    for o2 in list(sc.objects):
        if o2.type=='LIGHT': bpy.data.objects.remove(o2)
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
    g=lambda p:Vector((p[0],-p[2],p[1]))
    co.location=g(pos); co.rotation_euler=(g(mira)-g(pos)).to_track_quat('-Z','Y').to_euler()
    cam.sensor_fit='VERTICAL'; cam.angle_y=math.radians(fovV)
    sc.render.resolution_x,sc.render.resolution_y=res; sc.render.filepath=ruta; sc.render.image_settings.file_format='JPEG'
    sc.cycles.samples=muestras; sc.view_settings.view_transform='Standard'
    if extra: extra()
    bpy.ops.render.render(write_still=True)
