"""Ana sayfadaki çarkın görselleri; radyo ile aynı ceviz ve pirinç (malzemeler radyo.py'den alınır).
   blender -b -P _build/radyo/cark.py -- <cikti-klasoru> [olcek] [ornek] [disk,govde,gobek,ibre]
   Çıktı: cark-disk (dönen tabla; ışığı her yöne eşittir ki dönünce bozulmasın), cark-govde (duran kasnak), cark-gobek, cark-ibre. Çiviler sayfada CSS ile çizilir.
   Ardından _build/radyo/paketle.py bunları assets/radyo/ altına WebP olarak koyar. Yazılar görselde değil, sayfada (7 dil)."""
import sys, os
_a = sys.argv[sys.argv.index('--') + 1:]
sys.argv = ['blender', '--', 'kule', _a[0], _a[1] if len(_a) > 1 else '1', _a[2] if len(_a) > 2 else '160']
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'radyo.py'), encoding='utf8').read().split('# ---------- gövde ----------')[0], 'radyo.py', 'exec'))
SADE = _a[3].split(',') if len(_a) > 3 else ['disk', 'govde', 'gobek', 'ibre']

R, IC, DISS, YARI = 10.0, 2.3, 11.9, 12.4      # tabla, göbek, kasnak dışı, görselin yarı eni
FILD, n, l, b = mat('kagit'); koy(b, renk=(.84, .66, .40), puruz=.5, vernik=.25, vpuruz=.25)
DERI, n, l, b = mat('deri'); koy(b, renk=(.105, .009, .014), puruz=.46, vernik=.2, vpuruz=.3)
vr = n.new('ShaderNodeTexVoronoi'); vr.inputs['Scale'].default_value = 9; tc = n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'], vr.inputs['Vector'])
bm = n.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .35; bm.inputs['Distance'].default_value = .03; l.new(vr.outputs[0], bm.inputs['Height']); l.new(bm.outputs[0], b.inputs['Normal'])
KAKMA = ahsap('kakma', (.022, .008, .004), (.040, .015, .007), (.066, .026, .011), .7, (.12, 1, 1), .4)
KASNAK = ahsap('kasnak', (.032, .011, .005), (.12, .042, .016), (.27, .11, .04), .8, (.3, 1, 1))

def pt(r, derece): t = math.radians(derece); return (r * math.sin(t), r * math.cos(t))
def cember(r, k=160): return [pt(r, 360 * i / k) for i in range(k)]
def halka(ad, profil, m, seg=256):
    v = [(r * math.cos(2 * math.pi * i / seg), -h, r * math.sin(2 * math.pi * i / seg)) for r, h in profil for i in range(seg)]
    f = [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(len(profil) - 1) for i in range(seg)]
    me = bpy.data.meshes.new(ad); me.from_pydata(v, [], f); me.validate(); me.shade_smooth(); o = ekle(ad, me, m)
    md = o.modifiers.new('k', 'EDGE_SPLIT'); md.split_angle = math.radians(40); return o
def yay(r0, r1, h0, h1, k=10):      # iki nokta arası dışbükey kavis
    return [(r0 + (r1 - r0) * i / k, h0 + (h1 - h0) * i / k + .16 * math.sin(math.pi * i / k)) for i in range(k + 1)]
grup = {}
def al(ad, onceki): grup[ad] = [o for o in S.collection.objects if o.name not in onceki]
def simdi(): return {o.name for o in S.collection.objects}

s = simdi()
for i in range(12):
    a = [pt(R + .3, i * 30 + 30 * k / 20) for k in range(21)] + [pt(IC - .6, i * 30 + 30 - 30 * k / 20) for k in range(21)]
    levha('dilim', a, -.05, .1, (FILD, DERI, KAKMA)[i % 3], pah=.004)
    boru('cizgi', [pt(IC - .4, i * 30), pt(R + .3, i * 30)], -.05, .042, PIRINC, False)
boru('halka2', cember(9.42), -.05, .03, PIRINC)
# helezon: göbekten çıkıp yazı halkasına açılan, dışa doğru kalınlaşan iki tur; çark dönerken açılıp kapanır gibi görünür
hz = boru('helezon', [pt(2.2 * (7.55 / 2.2) ** (i / 400), 360 * 2 * i / 400) for i in range(401)], -.05, .1, PIRINC, False)
for i, q in enumerate(hz.data.splines[0].points): q.radius = .45 + .75 * i / 400
al('disk', s); s = simdi()
halka('kasnak', [(DISS, -1.2), (DISS, .15)] + yay(DISS - .02, 11.35, .25, .62) + [(11.28, .5)] + yay(11.2, 10.42, .5, .5) + [(10.36, .38), (10.36, -.3)], KASNAK)
halka('ic-cita', [(10.4, .2)] + [(10.24 + .17 * math.cos(math.pi * i / 12), .2 + .17 * math.sin(math.pi * i / 12)) for i in range(13)] + [(10.06, -.4)], PIRINC)
halka('orta-cita', [(11.33 + .075 * math.cos(math.pi * i / 8), .56 + .085 * math.sin(math.pi * i / 8)) for i in range(9)], PIRINC)
al('govde', s); s = simdi()
torna('gobek', [(IC, 0), (IC, .3), (IC * .97, .42), (IC * .90, .46), (IC * .87, .40), (IC * .84, .40), (IC * .83, .3), (.01, .3)], PIRINC)
torna('gobek-tus', [(IC * .80, .2), (IC * .80, .5), (IC * .775, .6), (IC * .72, .66), (IC * .5, .72), (IC * .25, .75), (.01, .755)], FILDISI)
al('gobek', s); s = simdi()
# ibre: tepeden sarkan pirinç dil, ucu tablaya değer
uc = yuvarlak(-.62, .62, 11.0, 12.24, .5); dil = [(-.6, 11.6), (.6, 11.6), (.16, 9.42), (0, 9.2), (-.16, 9.42)]
levha('dil', dil, -1.12, -.8, PIRINC, pah=.12, seg=6)
o = torna('mil', [(.78, 0), (.78, .2), (.7, .32), (.56, .32), (.5, .26), (.3, .3), (.01, .34)], PIRINC); o.location = (0, -.95, 11.55)
al('ibre', s)

w = bpy.data.worlds.new('d'); S.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
def isik(ad, loc, boy, guc, renk):
    d = bpy.data.lights.new(ad, 'AREA'); d.energy = guc; d.color = renk; d.size = boy; o = bpy.data.objects.new(ad, d); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
YON = [isik('pencere', (-15, -17, 17), 7, 4600, (1, .88, .74)), isik('dolgu', (18, -17, 2), 8, 700, (1, .76, .55)), isik('tepe', (0, -12, 20), 9, 900, (1, .92, .82))]
CEVRE = [isik('c%d' % i, (21 * math.sin(math.pi * i / 6), -17, 21 * math.cos(math.pi * i / 6)), 9, 520, (1, .93, .84)) for i in range(12)]
env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(os.path.dirname(bpy.app.binary_path), '5.2', 'datafiles', 'studiolights', 'world', 'interior.exr'))
c = bpy.data.cameras.new('k'); cam = bpy.data.objects.new('k', c); S.collection.objects.link(cam); cam.rotation_euler = (math.pi / 2, 0, 0); c.type = 'ORTHO'; c.clip_end = 200; S.camera = cam
S.render.film_transparent = True; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
def ciz(ad, px, x, z, en, boy):
    for g, L in grup.items():
        for o in L: o.hide_render = g != ad
    donen = ad == 'disk'
    for o in YON: o.hide_render = donen
    for o in CEVRE: o.hide_render = not donen
    for k in list(bg.inputs[0].links): nt.links.remove(k)
    if donen: bg.inputs[0].default_value = (1, .86, .68, 1); bg.inputs[1].default_value = .62
    else: nt.links.new(env.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .2
    c.ortho_scale = max(en, boy); cam.location = (x, -40, z)
    S.render.resolution_x = round(px * OLCEK); S.render.resolution_y = round(px * boy / en * OLCEK); S.render.filepath = os.path.join(CIKTI, 'cark-' + ad + '.png'); bpy.ops.render.render(write_still=True)
if 'disk' in SADE: ciz('disk', 1160, 0, 0, 2 * R + .5, 2 * R + .5)
if 'govde' in SADE: ciz('govde', 1240, 0, 0, 2 * YARI, 2 * YARI)
if 'gobek' in SADE: ciz('gobek', 300, 0, 0, 2 * IC + .1, 2 * IC + .1)
if 'ibre' in SADE: ciz('ibre', 120, 0, 10.8, 2.0, 3.6)
print('BITTI')
