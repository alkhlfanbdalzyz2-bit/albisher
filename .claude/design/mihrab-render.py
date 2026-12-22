import bpy,math,sys
scale=float(sys.argv[1]);samples=int(sys.argv[2]);out=sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def bez(p,n=40):
    r=[]
    for i in range(n+1):
        t=i/n;u=1-t
        r.append(tuple(u**3*p[0][j]+3*u*u*t*p[1][j]+3*u*t*t*p[2][j]+t**3*p[3][j] for j in (0,1)))
    return r
def arch(o,base=-2.2):   # o = البعد للخارج
    w=1+o;ap=2.78+o*1.18;sp=1.4
    L=[(-w,base)]+bez([(-w,sp),(-w,sp+(ap-sp)*.52),(-w*.44,sp+(ap-sp)*.8),(0,ap)])
    return L+[(-x,y) for x,y in reversed(L[:-1])]
def curve(name,loops,mat,z,ext=0,bev=0,closed=True,fill=True):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D' if fill else '3D';c.fill_mode='BOTH' if fill else 'FULL'
    c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=4
    for pts in loops:
        s=c.splines.new('POLY');s.points.add(len(pts)-1)
        for p,(x,y) in zip(s.points,pts):p.co=(x,y,0,1)
        s.use_cyclic_u=closed
    o=bpy.data.objects.new(name,c);o.location.z=z;c.materials.append(mat);sc.collection.objects.link(o);return o
def mat(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def marble(name,a,b,v,seed):
    m,t,p=mat(name);N=t.nodes;L=t.links
    co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(seed*3.1,seed*1.7,seed);L.new(co.outputs['Object'],mp.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.5;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=1.4;L.new(mp.outputs[0],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp;e.elements[0].position=.3;e.elements[0].color=(*a,1);e.elements[1].position=.72;e.elements[1].color=(*b,1);L.new(n.outputs[0],r.inputs[0])
    n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.1;n2.inputs['Detail'].default_value=12;n2.inputs['Distortion'].default_value=2.2;L.new(mp.outputs[0],n2.inputs['Vector'])
    r2=N.new('ShaderNodeValToRGB');q=r2.color_ramp;q.elements[0].position=.485;q.elements[0].color=(0,0,0,1);q.elements[1].position=.515;q.elements[1].color=(0,0,0,1);k=q.elements.new(.5);k.color=(1,1,1,1);L.new(n2.outputs[0],r2.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs['B'].default_value=(*v,1) if False else (0,0,0,1)
    mx.inputs[7].default_value=(*v,1);L.new(r2.outputs[0],mx.inputs[0]);L.new(r.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.38;p.inputs['Coat Weight'].default_value=.25;p.inputs['Coat Roughness'].default_value=.08;return m
gm,_,g=mat('gold');g.inputs['Base Color'].default_value=(.83,.52,.16,1);g.inputs['Metallic'].default_value=1;g.inputs['Roughness'].default_value=.2
def led(v):
    m,_,e=mat('led');e.inputs['Base Color'].default_value=(0,0,0,1);e.inputs['Emission Color'].default_value=(1,.66,.34,1);e.inputs['Emission Strength'].default_value=v;return m
step=.36;dz=.42;K=6
for k in range(1,K+1):
    z=k*dz;i=(k-1)*step
    m=marble(f'm{k}',(.004,.042,.036),(.009,.075,.062),(.016,.10,.08),k)
    outer=arch(i+step+.5,-3) if k<K else [(-9,-6),(-9,12),(9,12),(9,-6)]
    curve(f'p{k}',[outer,arch(i,-2.9)],m,z,ext=.05,bev=.012)
    curve(f't{k}',[arch(i+.012)],gm,z+.062,bev=.017,closed=False,fill=False)
    if k>1: curve(f'l{k}',[arch(i+.09)],led([0,0,21,13,8,4.5,2.5][k]),z-.12,bev=.02,closed=False,fill=False)
    if k==2:   # صف حبات ذهب
        P=arch(i+.18);acc=0;prev=P[0]
        me=bpy.data.meshes.new('b')
        import bmesh;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=.03);bm.to_mesh(me);me.materials.append(gm)
        for f in me.polygons:f.use_smooth=True
        d=0
        for a,b in zip(P,P[1:]):
            l=math.dist(a,b)
            while d<=l:
                o=bpy.data.objects.new('b',me);o.location=(a[0]+(b[0]-a[0])*d/l,a[1]+(b[1]-a[1])*d/l,z+.062);sc.collection.objects.link(o);d+=.12
            d-=l
def area(loc,rot,size,pw,col):
    l=bpy.data.lights.new('a','AREA');l.energy=pw;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=rot;sc.collection.objects.link(o)
area((-4,6,7),(-.75,-.5,0),3,120,(1,.86,.66));area((5,2,8),(-.1,.55,0),3,40,(.55,.85,.8))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.05,.045,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
CY=1.9;D=16;co.location=(0,CY,D);W,H=1740,1620
c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*(D-dz)/5.8
r=sc.render;r.engine='CYCLES';r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=int(scale*100);r.film_transparent=True
sc.cycles.samples=samples;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath=out
bpy.ops.render.render(write_still=True)
