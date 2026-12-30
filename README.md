# Helezon Dergisi — web sitesi

Helezon edebiyat, kültür ve sanat dergisinin yeni sitesi. Önizleme: https://helezon.vercel.app

Asıl canlı site hâlâ https://helezondergisi.com (WordPress; bu repo değil). Aynı içerik iki yerde
indekslenmesin diye `helezon.vercel.app` arama dışındadır: `vercel.json` bu hosta
`X-Robots-Tag: noindex, follow` verir, `robots.txt` site haritası duyurmaz (`_build/build.js`, `KOPYA`).
Alan adı bu siteye taşınacağı gün `_build/build.js`'teki `SITE` değeri `https://helezondergisi.com`
yapılır; noindex yalnız vercel.app hostuna bağlı olduğu için taşınmaz.

Tamamen statik bir sitedir: tek bir `index.html` (7 dilli ana sayfa) ve Helezon
uygulamasından (https://helezon.arxdigitalsevice.com, tek kaynak) üretilen yazı, yazar, tür ve
sayı sayfaları. Uygulama `/api/disa/site` adresinden herkese açık bir dışa aktarım verir.

## Klasörler

| Yol | Ne var |
|---|---|
| `index.html` | Ana sayfa: video hero, son sayı, bölümler şeridi, radyo, şiir, öne çıkan, takvim yaprağı, çay molası, çark, türler, yazarlar, arşiv, bülten |
| `assets/site.css`, `assets/site.js` | Arşiv sayfalarının ortak stil ve davranışı (7 dilli arayüz, arama) |
| `assets/extras.css`, `assets/extras.js` | Nostaljik eklentiler: gaz lambası, ayraç, çay molası, atmosfer, yazının ses kaydı, lügat, alıntı kartı, mektup, takvim yaprağı, fiş kataloğu, sahaf rafı, zaman helezonu, tefrika, hatıra defteri |
| `assets/radyo.css`, `assets/radyo.js`, `assets/radyo/` | Ana sayfadaki radyo: kadran, düğmeler, program kartı, küçük oynatıcı ve görselleri |
| `assets/audio/` | `radio.json` ve `youtube.json` (üretilir). Klasördeki mp3'ler eski ücretsiz seslerdir, sitede çalınmaz |
| `assets/kapak/` | Uygulamadaki kapakların kopyası (üretilir). Uygulamada kapak yenilenince eski adresi silinir; sayfalar bu yüzden kopyayı gösterir |
| `docs/tasarim-analizi.md` | Tasarım kararları ve dayandığı site incelemesi |
| `yazi/`, `yazar/`, `tur/`, `sayi/`, `arsiv/`, `yazilar/`, `yazarlar/`, `duyduk/`, `uygulama/`, `hatira-defteri/`, `ayraclar/` | Üretilen sayfalar (elle düzenleme; `_build/build.js` yeniden yazar). Tefrika gizli (`TEFRIKA_ACIK`, `/tefrika/` ana sayfaya yönlenir) |
| `data/` | `pieces.json` (arama ve radyo için yazı dizini), `issues.json`, `hatira.json` (onaylı hatıra defteri notları), `dize.json` (uygulamanın günün dizesi; takvim yaprağı) |
| `_build/` | Derleme betikleri. `kaynak-uygulama.js` uygulama dışa aktarımını indirip `build.js`'i çalıştırır; `arsiv-eslemesi.json` ve `arsiv-govde.json` WordPress dönemindeki adresleri ve işaretlemeyi korur. `_build/raw/`, `_build/raw-uygulama/` git dışında |

## İçerik nasıl güncellenir

Kendiliğinden: GitHub Actions "İçeriği güncelle" (`.github/workflows/icerik-guncelle.yml`)
saatte bir, elle (Run workflow) ve uygulama bir sayı yayımlayınca / medya onaylanınca
(`repository_dispatch`, `icerik-guncellendi`) çalışır: uygulamadan üretir, değişiklik varsa
"İçerik güncellendi (uygulamadan)" commit'ini main'e atar ve `DEPLOY_ACIK=true` ise Vercel'e yayınlar.

Elle (bilgisayarda):

```bash
node _build/kaynak-uygulama.js        # HELEZON_API ile başka bir uygulama adresi verilebilir
node _build/dogrula.js
```

Eski yol (WordPress dışa aktarımı `_build/raw/` ile `node _build/build.js`) hâlâ çalışır ama
kaynak artık uygulama; yazı, sayı, ses kaydı ve hatıra notları uygulamanın panelinden yönetilir.

Ana sayfa da kendiliğinden yenilenir: `_build/build.js`, `index.html` içindeki işaretli blokları (`son-sayi`,
`one-cikan`, `siir`), tür/yazı sayaçlarını ve paylaşım görselini son sayıdan yazar; bu bloklar elle düzenlenmez.

`_build/yazar-eslemesi.json`: uygulamada yazarı "Helezon" görünen yazıların gerçek yazarı (slug → ad). Uygulamada
yazar düzeltilince uygulamanınki geçer.

## Radyo kayıtları

Radyoda yalnız ElevenLabs'teki iki sesimiz (`el-kadin`, `el-erkek`) ve gerçek insan okumaları çalar.
Kayıt uygulamada üretilir, panelde onaylanır; sonraki aktarımda `assets/audio/radio.json`'a kendiliğinden girer.
Eleme `_build/kaynak-uygulama.js` içindeki `radyoyaUygun()` işlevindedir: eski ücretsiz sesleri dışarıda bırakır.
Radyoda istenmeyen eser `RADYO_DISI` listesine yazılır; kaydı yalnız kendi sayfasında çalar.
Uygulama aktarımı kayıtta `ses` alanını verirse yalnız `el-` ile başlayanlar alınır. Kaydı olmayan yazı radyoda
görünmez; hiç kaydı olmayan tür kadranda soluk durur ve "henüz yayında değil" der.

Radyonun görselleri Blender ile üretilir (yalnız görünümü değiştirmek için gerekir):

```bash
blender -b -P _build/radyo/radyo.py -- masa cikti   # ikinci tur: kule (telefon)
blender -b -P _build/radyo/cark.py -- cikti          # ana sayfadaki çark (yazıları index.html'de, 7 dil)
python _build/radyo/paketle.py cikti                # assets/radyo/ içine webp yazar
```

## Hatıra defteri

Form gönderileri `helezoniletisim@gmail.com` adresine e-posta olarak gider. `data/hatira.json`
uygulamadaki onaylı hatıra defteri notlarından üretilir (elle eklenen not bir sonraki üretimde silinir;
notu uygulamanın hatıra defterine ekleyip panelden onaylayın).
