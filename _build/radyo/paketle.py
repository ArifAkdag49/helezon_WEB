"""radyo.py ve cark.py çıktılarını assets/radyo/ altına WebP olarak koyar:  python _build/radyo/paketle.py <cikti-klasoru>"""
import sys, os
from PIL import Image
K = sys.argv[1]; H = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'radyo'); os.makedirs(H, exist_ok=True)
ac = lambda ad: Image.open(os.path.join(K, ad + '.png'))
def yaz(im, ad, q): p = os.path.join(H, ad + '.webp'); im.save(p, 'WEBP', quality=q, method=6); print(ad, im.size, os.path.getsize(p) // 1024, 'KB')
# sahne sınırları (x0, x1, z0, z1) ve tuş kesiti: radyo.py ile aynı ölçüler
for ad, (x0, x1, z0, z1), (a, b, c, d) in (('masa', (-12.4, 12.4, -1.7, 11.5), (-2.75, 2.75, 1.1, 2.6)), ('kule', (-5.4, 5.4, -1.1, 13.7), (-1.77, 1.77, 1.2, 2.8))):
    if not os.path.exists(os.path.join(K, ad + '-tus.png')): continue
    for hal in ('kapali', 'acik'): yaz(ac(f'{ad}-{hal}').convert('RGB'), f'{ad}-{hal}', 84)
    t = ac(ad + '-tus').convert('RGB'); s = t.width / (x1 - x0)
    yaz(t.crop((round((a - x0) * s), round((z1 - d) * s), round((b - x0) * s), round((z1 - c) * s))), ad + '-tus', 86)
if os.path.exists(os.path.join(K, 'dugme-39.png')):
    g = ac('dugme-00').width; S = Image.new('RGBA', (g * 8, g * 5))
    for i in range(40): S.paste(ac('dugme-%02d' % i).convert('RGBA'), (i % 8 * g, i // 8 * g))
    yaz(S, 'dugme', 84)
for ad, q in (('disk', 80), ('govde', 82), ('gobek', 86), ('ibre', 88)):
    if os.path.exists(os.path.join(K, f'cark-{ad}.png')): yaz(ac(f'cark-{ad}').convert('RGBA'), f'cark-{ad}', q)
