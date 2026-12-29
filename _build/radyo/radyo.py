"""Helezon Radyo görselleri: ahşap, pirinç, kumaş ve ışık Blender (Cycles) ile çizilir; hazır görsel kullanılmaz.
   blender -b -P _build/radyo/radyo.py -- <masa|kule> <cikti-klasoru> [olcek] [ornek]
   Çıktı: <bicim>-kapali.png, <bicim>-acik.png (kadran yanık), <bicim>-tus.png (tuşlar basılı), dugme-XX.png (masa ile)
   Ardından _build/radyo/paketle.py bunları assets/radyo/ altına WebP olarak koyar."""
import bpy, sys, math, os
from mathutils import Vector
arg = sys.argv[sys.argv.index('--') + 1:]
BICIM, CIKTI = arg[0], arg[1]
OLCEK = float(arg[2]) if len(arg) > 2 else 1.0
ORNEK = int(arg[3]) if len(arg) > 3 else 160
SADE = arg[4].split(',') if len(arg) > 4 else ['kapali', 'acik', 'tus', 'dugme']

# Ölçüler (birim). Ön yüz y=0, izleyici -y yönünde.
if BICIM == 'masa':
    W, H, R = 16.0, 10.1, 1.3
    SAHNE = (-12.4, 12.4, -1.7, 11.5)          # x0,x1,z0,z1 : görselin kapsadığı alan
    KUMAS = (-7.2, 7.2, 5.65, 9.35)
    KADRAN = (-7.2, 7.2, 3.05, 5.25)
    DUGME = [(-6.0, 1.88), (6.0, 1.88)]
    TUS = [(-1.75, 1.85), (0.0, 1.85), (1.75, 1.85)]; TUSW, TUSH = 1.62, 1.12
    GOZ = (6.2, 4.15, .62)
    AMBLEM = (0, 7.5, 1.12)
    CUBUK = [-3.55, -1.75, 1.75, 3.55]
else:
    W, H, R = 9.6, 13.0, 4.4
    SAHNE = (-5.4, 5.4, -1.1, 13.7)
    KUMAS = (-4.0, 4.0, 6.55, 12.2)
    KADRAN = (-4.15, 4.15, 3.35, 6.05)
    DUGME = [(-3.02, 2.0), (3.02, 2.0)]
    TUS = [(-1.14, 2.0), (0.0, 2.0), (1.14, 2.0)]; TUSW, TUSH = 1.08, 1.4
    GOZ = (0, 7.55, .5)
    AMBLEM = (0, 9.3, .8)
    CUBUK = []
D = 5.0

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'
pr = bpy.context.preferences.addons['cycles'].preferences
for tip in ('OPTIX', 'CUDA'):
    try:
        pr.compute_device_type = tip; pr.get_devices(); [setattr(d, 'use', True) for d in pr.devices]; S.cycles.device = 'GPU'; break
    except Exception as e: print(e)
S.cycles.samples = ORNEK; S.cycles.use_denoising = True
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'

# ---------- malzemeler ----------
def mat(ad):
    m = bpy.data.materials.new(ad); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
def koy(b, **k):
    ad = dict(renk='Base Color', puruz='Roughness', metal='Metallic', vernik='Coat Weight', vpuruz='Coat Roughness', isik='Emission Color', guc='Emission Strength')
    for a, v in k.items(): b.inputs[ad[a]].default_value = (*v, 1) if isinstance(v, tuple) else v

def ahsap(ad, koyu, orta, acik, olcek=1.0, yon=(1, 1, 1), vernik=.75):
    m, n, l, b = mat(ad)
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = yon
    l.new(tc.outputs['Object'], mp.inputs['Vector'])
    egri = n.new('ShaderNodeTexNoise'); egri.inputs['Scale'].default_value = .55 * olcek; egri.inputs['Detail'].default_value = 4; egri.inputs['Distortion'].default_value = 1.4
    l.new(mp.outputs[0], egri.inputs['Vector'])
    dalga = n.new('ShaderNodeMath'); dalga.operation = 'MULTIPLY'; dalga.inputs[1].default_value = 62; l.new(egri.outputs[0], dalga.inputs[0])
    sinx = n.new('ShaderNodeMath'); sinx.operation = 'SINE'; l.new(dalga.outputs[0], sinx.inputs[0])
    nor = n.new('ShaderNodeMapRange'); nor.inputs[1].default_value = -1; nor.inputs[2].default_value = 1; l.new(sinx.outputs[0], nor.inputs[0])
    lif = n.new('ShaderNodeTexNoise'); lif.inputs['Scale'].default_value = 26 * olcek; lif.inputs['Detail'].default_value = 8; lif.inputs['Roughness'].default_value = .7
    mp2 = n.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value = tuple(v * (1 if v > .5 else .35) for v in yon); l.new(tc.outputs['Object'], mp2.inputs['Vector']); l.new(mp2.outputs[0], lif.inputs['Vector'])
    kar = n.new('ShaderNodeMix'); kar.data_type = 'FLOAT'; kar.inputs[0].default_value = .55; l.new(nor.outputs[0], kar.inputs[2]); l.new(lif.outputs[0], kar.inputs[3])
    rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].position = .22; e[0].color = (*koyu, 1); e[1].position = .8; e[1].color = (*acik, 1); o = e.new(.5); o.color = (*orta, 1)
    l.new(kar.outputs[0], rp.inputs[0]); l.new(rp.outputs[0], b.inputs['Base Color'])
    bm = n.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .08; bm.inputs['Distance'].default_value = .02; l.new(lif.outputs[0], bm.inputs['Height']); l.new(bm.outputs[0], b.inputs['Normal'])
    koy(b, puruz=.42, vernik=vernik, vpuruz=.09)
    return m
CEVIZ = ahsap('ceviz', (.032, .011, .005), (.13, .046, .017), (.30, .125, .045), 1.0, (.16, 1, 1))
CEVIZ2 = ahsap('ceviz2', (.018, .006, .003), (.055, .02, .009), (.12, .046, .018), 1.2, (.2, 1, 1))
MASA = ahsap('masa', (.016, .007, .004), (.045, .018, .009), (.085, .036, .016), .6, (.12, 1, 1), .35)
PIRINC, _, _, b = mat('pirinc'); koy(b, renk=(.80, .53, .22), metal=1.0, puruz=.2)
SIYAH, _, _, b = mat('siyah'); koy(b, renk=(.012, .009, .008), puruz=.3, vernik=.6)
FILDISI, _, _, b = mat('fildisi'); koy(b, renk=(.78, .66, .46), puruz=.28, vernik=.7, vpuruz=.08); b.inputs['Subsurface Weight'].default_value = .15; b.inputs['Subsurface Radius'].default_value = (.2, .12, .06)
BAKALIT, _, _, b = mat('bakalit'); koy(b, renk=(.055, .016, .010), puruz=.22, vernik=.8, vpuruz=.06)
DUVAR, n, l, b = mat('duvar'); koy(b, renk=(.085, .024, .022), puruz=.85)

KUMASM, n, l, b = mat('kumas')
tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0])
def isl(op, a, bb=None):
    x = n.new('ShaderNodeMath'); x.operation = op
    for i, v in enumerate((a, bb)):
        if v is None: continue
        if isinstance(v, (int, float)): x.inputs[i].default_value = v
        else: l.new(v, x.inputs[i])
    return x.outputs[0]
F = 44
ax, az = isl('MULTIPLY', sp.outputs['X'], F), isl('MULTIPLY', sp.outputs['Y'], F)   # levha yatık çizilir: dikey eksen Y
sx, sz = isl('ABSOLUTE', isl('SINE', ax)), isl('ABSOLUTE', isl('SINE', az))
damali = isl('GREATER_THAN', isl('MULTIPLY', isl('SINE', isl('MULTIPLY', ax, .5)), isl('SINE', isl('MULTIPLY', az, .5))), 0)
yuk = isl('ADD', isl('MULTIPLY', damali, sx), isl('MULTIPLY', isl('SUBTRACT', 1, damali), sz))
gur = n.new('ShaderNodeTexNoise'); gur.inputs['Scale'].default_value = 9; gur.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], gur.inputs['Vector'])
sim = isl('GREATER_THAN', isl('SINE', isl('MULTIPLY', sp.outputs['X'], 7.75)), .80)   # sırma çizgiler
rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].position = .1; e[0].color = (.045, .024, .012, 1); e[1].position = .95; e[1].color = (.46, .30, .145, 1); l.new(isl('MULTIPLY', yuk, isl('ADD', gur.outputs[0], .45)), rp.inputs[0])
mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(isl('MULTIPLY', sim, isl('MULTIPLY', yuk, .8)), mx.inputs[0]); l.new(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.85, .56, .22, 1); l.new(mx.outputs[2], b.inputs['Base Color'])
bm = n.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .8; bm.inputs['Distance'].default_value = .03; l.new(yuk, bm.inputs['Height']); l.new(bm.outputs[0], b.inputs['Normal'])
koy(b, puruz=.7); b.inputs['Sheen Weight'].default_value = .3

# kadran camı: krem zemin, altta ampuller; yanınca kenarlara doğru koyulaşan sıcak ışık
KADRANM, n, l, b = mat('kadran')
koy(b, renk=(.56, .45, .28), puruz=.35, vernik=1.0, vpuruz=.03)
tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sp.inputs[0])
kx = isl('ABSOLUTE', isl('SUBTRACT', sp.outputs['X'], .5)); kz = isl('ABSOLUTE', isl('SUBTRACT', sp.outputs['Y'], .4))
sol = isl('SUBTRACT', 1.12, isl('ADD', isl('MULTIPLY', isl('POWER', kx, 2.0), 2.9), isl('MULTIPLY', isl('POWER', kz, 2.0), 1.9)))
GUC = n.new('ShaderNodeValue'); GUC.outputs[0].default_value = 0
l.new(isl('MULTIPLY', sol, GUC.outputs[0]), b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (1.0, .46, .10, 1)
GOZM, n, l, b = mat('goz'); koy(b, renk=(.004, .012, .008), puruz=.1, vernik=1.0, vpuruz=.02)

# ---------- biçimler ----------
def ekle(ad, me, m):
    o = bpy.data.objects.new(ad, me); S.collection.objects.link(o)
    if m: o.data.materials.append(m)
    return o
def yuvarlak(x0, x1, z0, z1, r, ust=None, k=14):
    """Köşeleri yuvarlatılmış dikdörtgen; ust: üst köşelerin ayrı yarıçapı."""
    rt = r if ust is None else ust; p = []
    for cx, cz, rr, a in ((x1, z0, r, -90), (x1, z1, rt, 0), (x0, z1, rt, 90), (x0, z0, r, 180)):
        rr = min(rr, (x1 - x0) / 2 - .001, z1 - z0 - .001)
        ox = cx - rr if cx == x1 else cx + rr; oz = cz - rr if cz == z1 else cz + rr
        for i in range(k + 1):
            t = math.radians(a + 90 * i / k); p.append((ox + rr * math.cos(t), oz + rr * math.sin(t)))
    return p
def levha(ad, dis, y0, y1, m, delikler=(), pah=.06, seg=4):
    """Ön yüzü y0'da, arkası y1'de; delikli levha (2B eğri, pahlı)."""
    c = bpy.data.curves.new(ad, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'
    for hat in (dis, *delikler):
        s = c.splines.new('POLY'); s.points.add(len(hat) - 1); s.use_cyclic_u = True
        for q, (x, z) in zip(s.points, hat): q.co = (x, z, 0, 1)
    kal = abs(y1 - y0); c.extrude = max(kal / 2 - pah, .0005); c.bevel_depth = pah; c.bevel_resolution = seg; c.offset = -pah
    o = ekle(ad, c, m); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, (y0 + y1) / 2, 0)
    return o
def boru(ad, hat, y, kal, m, kapali=True):
    c = bpy.data.curves.new(ad, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = kal; c.bevel_resolution = 6
    s = c.splines.new('POLY'); s.points.add(len(hat) - 1); s.use_cyclic_u = kapali
    for q, (x, z) in zip(s.points, hat): q.co = (x, y, z, 1)
    return ekle(ad, c, m)
def torna(ad, profil, m, dis=0, der=0, seg=192):
    """profil: (yarıçap, öne çıkıntı); dis: tırtık sayısı."""
    v, f = [], []
    for r, h, *t in profil:
        for i in range(seg):
            a = 2 * math.pi * i / seg; rr = r - (der * (0.5 - 0.5 * math.cos(a * dis)) if t and dis else 0)
            v.append((rr * math.cos(a), -h, rr * math.sin(a)))
    for j in range(len(profil) - 1):
        for i in range(seg):
            k = (i + 1) % seg; f.append((j * seg + i, j * seg + k, (j + 1) * seg + k, (j + 1) * seg + i))
    f.append(tuple((len(profil) - 1) * seg + i for i in range(seg)))
    me = bpy.data.meshes.new(ad); me.from_pydata(v, [], f); me.validate(); me.shade_smooth()
    o = ekle(ad, me, m)
    md = o.modifiers.new('k', 'EDGE_SPLIT'); md.split_angle = math.radians(38)
    return o

# ---------- gövde ----------
dis = yuvarlak(-W / 2, W / 2, .28, H, .5, R)
ic = yuvarlak(-W / 2 + .42, W / 2 - .42, .66, H - .42, .3, R - .3)
levha('govde', dis, .0, D, CEVIZ, pah=.16, seg=8)
levha('cerceve', dis, -.42, .05, CEVIZ, [ic], pah=.13, seg=8)
levha('on', yuvarlak(-W / 2 + .4, W / 2 - .4, .62, H - .4, .3, R - .3), -.06, .02, CEVIZ2, pah=.01)
boru('cita', yuvarlak(-W / 2 + .5, W / 2 - .5, .74, H - .5, .26, R - .36), -.09, .045, PIRINC)
for x in (-W / 2 + 1.5, W / 2 - 1.5):
    for y in (.6, D - .8):
        a = torna('ayak', [(.36, 0), (.42, .06), (.42, .3), (.34, .36)], SIYAH); a.rotation_euler = (math.pi / 2 * -1, 0, 0); a.location = (x, y, .36)

# kumaş
x0, x1, z0, z1 = KUMAS; ust = None if BICIM == 'masa' else 3.7
kh = yuvarlak(x0, x1, z0, z1, .35, ust or .55)
levha('kumas', kh, .02 - .09, .0, KUMASM, pah=.005)
boru('kumas-cita', kh, -.1, .085, PIRINC)
boru('kumas-cita2', yuvarlak(x0 - .2, x1 + .2, z0 - .2, z1 + .2, .5, (ust or .55) + .15), -.08, .035, PIRINC)
for x in CUBUK: boru('cubuk', [(x, z0), (x, z1)], -.13, .055, PIRINC, False)
if BICIM == 'kule':
    # kule radyonun kemerli kafesi: kumaşın üstünde iki dikme ve bir ters kemer
    for s in (-1, 1):
        hat = [(s * (1.75 - .55 * math.sin(math.pi * t / 30)), z0 + .08 + (z1 - .75 - z0) * t / 30) for t in range(31)]
        boru('kafes', hat, -.17, .11, CEVIZ, False)

# kadran
x0, x1, z0, z1 = KADRAN
levha('kadran', yuvarlak(x0, x1, z0, z1, .3), -.10, .0, KADRANM, pah=.03)
boru('kadran-cita', yuvarlak(x0 - .03, x1 + .03, z0 - .03, z1 + .03, .33), -.13, .11, PIRINC)

# sihirli göz yuvası
gx, gz, gr = GOZ
o = torna('goz-halka', [(gr * 1.34, 0), (gr * 1.34, .10), (gr * 1.25, .17), (gr * 1.08, .17), (gr, .08), (gr, .02)], PIRINC); o.location = (gx, -.09, gz)
o = torna('goz-cam', [(gr, 0), (gr * .98, .05), (gr * .8, .1), (gr * .4, .14), (.01, .15)], GOZM); o.location = (gx, -.09, gz)

# amblem: derginin helezonu (12 birimlik SVG'deki yarım çemberler)
ax0, az0, ar = AMBLEM; hat = []; cx, r = 0.0, 1.0; yon = 1
hat = []; x = -1.0; s = 1
for r in range(1, 10):
    mrk = x + s * r
    for i in range(24 + (r == 9)):
        t = math.pi * i / 24; hat.append((mrk - s * r * math.cos(t), s * r * math.sin(t)))
    x = mrk + s * r; s = -s
if BICIM == 'masa':
    boru('amblem', [(ax0 + p[0] * ar / 9, az0 + p[1] * ar / 9) for p in hat], -.17, .036, PIRINC, False)
    t = bpy.data.curves.new('yazi', 'FONT'); t.body = 'Helezon'; t.font = bpy.data.fonts.load(r'C:\Windows\Fonts\GARABD.TTF'); t.size = .92; t.extrude = .05; t.bevel_depth = .006; t.space_character = 1.12
    o = ekle('yazi', t, PIRINC); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (-6.75, -.14, 6.25)
else:
    boru('amblem', [(ax0 + p[0] * ar / 9, az0 + p[1] * ar / 9) for p in hat], -.18, .026, PIRINC, False)

# tuşlar
tuslar = []
tx = [t[0] for t in TUS]; tz = TUS[0][1]
levha('tus-yuva', yuvarlak(min(tx) - TUSW / 2 - .1, max(tx) + TUSW / 2 + .1, tz - TUSH / 2 - .1, tz + TUSH / 2 + .1, .1), -.075, .0, SIYAH, pah=.01)
boru('tus-cita', yuvarlak(min(tx) - TUSW / 2 - .13, max(tx) + TUSW / 2 + .13, tz - TUSH / 2 - .13, tz + TUSH / 2 + .13, .12), -.09, .04, PIRINC)
for x, z in TUS:
    o = levha('tus', yuvarlak(-TUSW / 2 + .05, TUSW / 2 - .05, 0, TUSH - .02, .1), -.5, .0, FILDISI, pah=.07, seg=6); o.location = (x, -.22, z - TUSH / 2 + .01); tuslar.append(o)

# düğmeler
def dugme(x, z, r=.98):
    p = []
    g = torna('d-govde', [(r * 1.06, 0), (r * 1.06, .1), (r * 1.0, .16), (r * .985, .17, 1), (r * .955, .62, 1), (r * .92, .70), (r * .84, .74), (r * .70, .74)], BAKALIT, 30, .055); p.append(g)
    p.append(torna('d-halka', [(r * .74, .70), (r * .74, .775), (r * .71, .80), (r * .60, .80)], PIRINC))
    p.append(torna('d-kapak', [(r * .60, .80), (r * .57, .785), (r * .30, .77), (.01, .765)], PIRINC))
    c = bpy.data.curves.new('isaret', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .05; c.bevel_resolution = 5; s = c.splines.new('POLY'); s.points.add(1)
    s.points[0].co = (0, -.765, r * .76, 1); s.points[1].co = (0, -.72, r * .92, 1); c.use_fill_caps = True; p.append(ekle('d-isaret', c, FILDISI))
    k = bpy.data.objects.new('dugme', None); S.collection.objects.link(k)
    for o in p: o.parent = k
    k.location = (x, -.08, z); return k, p
DR = .98 if BICIM == 'masa' else 1.0
parca = []
for x, z in DUGME:
    boru('yuva', [(x + DR * 1.14 * math.cos(2 * math.pi * i / 64), z + DR * 1.14 * math.sin(2 * math.pi * i / 64)) for i in range(64)], -.08, .05, PIRINC)
    k, p = dugme(x, z, DR); parca += p
    for o in p: o.visible_camera = False       # gölgesi ve yansıması kalır, kendisi ayrı karelerde

# ---------- oda ----------
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0)); bpy.context.object.data.materials.append(MASA); masa = bpy.context.object
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, D + 3.2, 0), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(DUVAR); duvar = bpy.context.object
w = bpy.data.worlds.new('d'); S.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(os.path.dirname(bpy.app.binary_path), '5.2', 'datafiles', 'studiolights', 'world', 'interior.exr'))
nt.links.new(env.outputs[0], nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value = .22
def isik(ad, loc, hedef, boy, guc, renk, boy2=None):
    d = bpy.data.lights.new(ad, 'AREA'); d.energy = guc; d.color = renk; d.size = boy
    if boy2: d.shape = 'RECTANGLE'; d.size_y = boy2
    o = bpy.data.objects.new(ad, d); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
isik('pencere', (-15, -15, 17), (0, 0, H * .5), 6, 3300, (1, .86, .70), 9)
isik('dolgu', (17, -17, 7), (0, 0, 4), 7, 420, (1, .74, .52))
isik('serit', (0, -9, 17), (0, 0, H * .7), 15, 700, (1, .9, .78), 1.4)

# ---------- kamera: önden bakar, kaydırmalı mercek (ön yüz dikdörtgen kalır, tepe görünür) ----------
def kamera(x0, x1, z0, z1, uzak=46, goz=None):
    en, boy = x1 - x0, z1 - z0; c = bpy.data.cameras.new('k'); o = bpy.data.objects.new('k', c); S.collection.objects.link(o)
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; gx, gz = goz or (0, H + 3.2)
    o.location = (gx, -uzak, gz); o.rotation_euler = (math.pi / 2, 0, 0)
    c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 36; c.lens = 36 * uzak / en; c.shift_x = (cx - gx) / en; c.shift_y = (cz - gz) / en; c.clip_end = 500
    S.camera = o; return en, boy
def ciz(ad, en_px, en, boy, saydam=False):
    S.render.resolution_x = round(en_px * OLCEK); S.render.resolution_y = round(en_px * boy / en * OLCEK); S.render.film_transparent = saydam
    S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA' if saydam else 'RGB'
    S.render.filepath = os.path.join(CIKTI, ad + '.png'); bpy.ops.render.render(write_still=True)
en, boy = kamera(*SAHNE)
PX = 2200 if BICIM == 'masa' else 1080
if 'kapali' in SADE: ciz(BICIM + '-kapali', PX, en, boy)
GUC.outputs[0].default_value = .8
if 'acik' in SADE: ciz(BICIM + '-acik', PX, en, boy)
if 'tus' in SADE:
    for o in tuslar: o.location.y += .2; o.rotation_euler.x += math.radians(2.5)
    ciz(BICIM + '-tus', PX, en, boy)
if 'dugme' in SADE:
    # yalnız düğme görünür; 40 kare, 300 derece (sol alttan sağ alta)
    for o in S.collection.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): o.hide_render = True
    k, p = dugme(0, 1.2); S.cycles.samples = max(48, ORNEK // 2)
    en, boy = kamera(-1.1, 1.1, .1, 2.3, goz=(0, 1.2))
    for i in range(40):
        k.rotation_euler = (0, math.radians(-150 + 300 * i / 39), 0); ciz('dugme-%02d' % i, 240, en, boy, True)
print('BITTI')
