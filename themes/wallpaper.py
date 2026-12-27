"""The wallpaper of the theme: a meadow with a tree on a hill. python -m themes.wallpaper out.png [width] [samples]"""
import math, os, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def ground(name, x0, x1, z0, z1, height, color, nx=360, nz=200, spots=None):
    """A surface y = height(x, z), near z1, far z0."""
    import bpy
    xs = np.linspace(-1, 1, nx)
    zs = z0 + (z1-z0)*np.linspace(0, 1, nz)
    v = [(x0+(x1-x0)*(u+1)/2, 0, z) for z in zs for u in xs]
    v = np.array(v); v[:, 1] = height(v[:, 0], v[:, 2])
    f = [(j*nx+i, (j+1)*nx+i, (j+1)*nx+i+1, j*nx+i+1) for j in range(nz-1) for i in range(nx-1)]
    me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], f); me.shade_smooth()
    mat = bpy.data.materials.new(name); mat.use_nodes = True
    t = mat.node_tree; n, l = t.nodes, t.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .85; b.inputs["Specular IOR Level"].default_value = .15
    geo = n.new("ShaderNodeNewGeometry")
    big, fine = n.new("ShaderNodeTexNoise"), n.new("ShaderNodeTexNoise")
    big.inputs["Scale"].default_value, fine.inputs["Scale"].default_value = 1.1, 26
    fine.inputs["Detail"].default_value = 6
    stretch = n.new("ShaderNodeVectorMath"); stretch.operation = "MULTIPLY"; stretch.inputs[1].default_value = (1, .35, 1)
    l.new(geo.outputs["Position"], big.inputs["Vector"]); l.new(geo.outputs["Position"], stretch.inputs[0]); l.new(stretch.outputs[0], fine.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB")
    for e, (p, c) in zip((r.color_ramp.elements[0], r.color_ramp.elements[1]), ((.32, color[0]), (.68, color[1]))):
        e.position, e.color = p, lin(c)
    m = n.new("ShaderNodeMix"); m.data_type = "FLOAT"; m.inputs[0].default_value = .22
    l.new(big.outputs["Fac"], m.inputs[2]); l.new(fine.outputs["Fac"], m.inputs[3]); l.new(m.outputs[0], r.inputs["Fac"]); l.new(r.outputs["Color"], b.inputs["Base Color"])
    bump = n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value, bump.inputs["Distance"].default_value = .32, .02
    l.new(fine.outputs["Fac"], bump.inputs["Height"]); l.new(bump.outputs["Normal"], b.inputs["Normal"])
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return ob


def lin(h):
    return tuple(((v+.055)/1.055)**2.4 if v > .04045 else v/12.92 for v in (int(h[i:i+2], 16)/255 for i in (1, 3, 5))) + (1,)


def main(out, W=3840, samples=48):
    import bpy
    from mathutils import Vector
    import render
    from emoji import REGISTRY, key
    from emojikit.canvas import Canvas
    from emojikit.places import cloud
    s = render.setup()
    s.render.resolution_x, s.render.resolution_y = W, W*9//16
    s.render.film_transparent, s.cycles.samples = False, samples
    s.render.threads = int(os.environ.get("EMOJI_THREADS", 4))
    cam = s.camera
    cam.data.type, cam.data.lens, cam.data.sensor_width = "PERSP", 34, 36
    cam.location = (0, 1.05, 7.2)
    cam.rotation_euler = (math.radians(3.2), 0, 0)
    sun = bpy.data.lights.new("Sun", "SUN"); sun.energy, sun.angle, sun.color = 3.6, .02, (1, .95, .84)
    o = bpy.data.objects.new("Sun", sun); o.rotation_euler = (-Vector((-5, 6.5, 5))).to_track_quat("-Z", "Y").to_euler(); s.collection.objects.link(o)

    w = bpy.data.worlds.new("Sky"); s.world = w; w.use_nodes = True                     # deep blue above, pale at the horizon
    n, l = w.node_tree.nodes, w.node_tree.links
    tc, sep, r = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeValToRGB")
    l.new(tc.outputs["Generated"], sep.inputs[0]); l.new(sep.outputs["Y"], r.inputs["Fac"]); l.new(r.outputs["Color"], n["Background"].inputs[0])
    e = r.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = 0, lin("#CDEBFC"), .46, lin("#2E78DC")
    q = e.new(.14); q.color = lin("#86C4F6")
    n["Background"].inputs[1].default_value = 1.0

    # One surface from the feet of the viewer over the hill, and one far away; both sink away at the back, below what lies behind.
    far = lambda x, z: .62 + .5*np.exp(-((x+7.5)/4.2)**2) + .34*np.exp(-((x-9)/3.4)**2) + .1*np.sin(x*.7) - .03*(z+16)**2
    near = lambda x, z: (-.36 + 1.15*np.exp(-((x-2.6)/3.5)**2 - ((z+4.6)/3.0)**2) + .5*np.exp(-((x+5.2)/3.0)**2 - ((z+1.0)/2.8)**2) + .06*np.sin(x*.9+z*.4) + .035*np.sin(x*1.7-z*1.1)
                         - .06*np.maximum(-z-7, 0)**2)
    ground("far", -26, 26, -15.6, -8, far, ("#6FB08A", "#8CC79A"))
    ground("near", -16, 16, -12, 6.9, near, ("#43962A", "#8ACB42"), 640, 480)

    c = Canvas("meadow")

    def stand(what, x, z, size, f, sink=.0):
        """An emoji on the ground, size high."""
        c.depth = 0
        names = set(bpy.data.objects.keys())
        REGISTRY[key(what)](c)
        new = [o for o in bpy.data.objects if o.name not in names]
        root = bpy.data.objects.new("root", None); s.collection.objects.link(root)
        for o in new:
            if o.parent is None: o.parent = root
        root.scale = (size/2,)*3
        root.location = (x, float(f(x, z))+size/2-sink, z)
        return root
    stand("🌳", 3.0, -4.6, 1.75, near, .06)
    stand("🌳", -8.6, -14.6, 1.0, far, .05); stand("🌳", -7.6, -14.9, .75, far, .05)
    rng = np.random.default_rng(4)
    for i in range(90):                                                                  # flowers, thicker in the front
        z = 5.4 - 6.6*rng.random()**1.5
        x = (rng.random()*2-1)*(.62*(7.2-z)+.2)
        y = float(near(x, z))
        k = ("#FFFFFF", "#FFD84A", "#FFFFFF", "#F48AB8")[rng.integers(4)]
        flower(x, y, z, .035+.02*rng.random(), k, rng.random()*6)
    clouds = []
    for x, y, z, sz, yaw in ((-6.4, 5.1, -13, 2.3, -18), (-1.7, 6.5, -17, 1.6, 200), (7.0, 5.8, -15, 1.9, 24), (12.2, 3.7, -20, 1.5, 170), (-13.6, 3.7, -21, 1.6, 150), (1.4, 3.6, -22, 1.05, 30)):
        names = set(bpy.data.objects.keys())
        cloud(c, x, y, z, sz, rot=(0, yaw, 0))
        clouds += [o.name for o in bpy.data.objects if o.name not in names]
    c.finish()
    for n in clouds:
        bpy.data.objects[n].visible_shadow = False                                       # their shadows would lie on the hills as dark spots
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = str(Path(out).resolve())
    bpy.ops.render.render(write_still=True)


FLOWERS = {}


def flower(x, y, z, r, color, turn):
    """Five petals and a yellow middle on a stalk."""
    import bpy
    if color not in FLOWERS:
        def mat(k):
            m = bpy.data.materials.new(k); m.use_nodes = True
            m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = lin(k); m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .7
            return m
        import bmesh
        from mathutils import Matrix
        me, bm = bpy.data.meshes.new("flower"), bmesh.new()

        def ball(cx, cy, cz, a, b, d, i):
            q = bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=1, matrix=Matrix.Translation((cx, cy, cz)) @ Matrix.Diagonal((a, b, d, 1)))
            for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index, f.smooth = i, True
        for i in range(5):
            t = i*2*math.pi/5
            ball(math.cos(t)*.62, math.sin(t)*.62, 0, .46, .46, .16, 0)
        ball(0, 0, .1, .36, .36, .2, 1)
        ball(0, -1.9, -.15, .07, 1.8, .07, 2)
        bm.to_mesh(me); bm.free()
        for k in (color, "#F6A92C" if color == "#FFD84A" else "#FFD02E", "#4C9A2C"): me.materials.append(mat(k))
        FLOWERS[color] = me
    ob = bpy.data.objects.new("flower", FLOWERS[color])
    ob.location, ob.scale, ob.rotation_euler = (x, y+2.6*r, z), (r, r, r), (-.5, .5*math.sin(turn), .3*math.cos(turn*3))
    bpy.context.scene.collection.objects.link(ob)


if __name__ == "__main__":
    main(sys.argv[1], *map(int, sys.argv[2:]))
