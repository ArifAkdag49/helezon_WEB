/* Helezon Radyo (ana sayfa). Yalnız assets/audio/radio.json'daki kayıtlar çalar: derginin kendi ElevenLabs sesleri
   ve gerçek insan kayıtları (_build/kaynak-uygulama.js ayıklar). Cihaz sesi (speechSynthesis) kullanılmaz.
   Kaydı olmayan tür kadranda soluk durur; oraya gelen dinleyiciye durum açıkça söylenir. */
(function(){
'use strict';
var kok = document.getElementById('radyo'); if (!kok) return;
var S = {
 tr:{lead:'Kadranı çevir, bir türde dur. Parazit dinince o türden bir yazı okunmaya başlar.',off:'Radyo kapalı',offText:'Oynat tuşuna bas ya da kadranı çevir. Bugün yayında olan istasyonlar:',n1:'{n} kayıt',n:'{n} kayıt',stat:'İstasyon aranıyor',statText:'Bir türün üzerine gelince ses netleşir.',empty:'“{g}” henüz yayında değil',emptyText:'Bu türün seslendirmeleri hazırlanıyor. Kaydı eklenince istasyon kendiliğinden açılır.',near:'En yakın yayın: {g}',read:'Yazıyı oku',issue:'Sayıya git',vol:'Ses',tune:'İstasyon',prev:'Önceki kayıt',play:'Oynat',pause:'Duraklat',next:'Sonraki kayıt',seek:'Kayıtta ilerle',note:'Yazılar Helezon’un kendi sesleriyle, yapay zekâ desteğiyle seslendirildi.',human:'Şairler insan sesiyle',humanLead:'Okurlarımızın ve yazarlarımızın seslendirdiği şiirler. Video olarak açılır.',by:'Okuyan: {r}',err:'Bu kayıt şu an açılamadı. Bağlantını denetleyip yeniden dene.',all:'Hepsini göster ({n})',none:'Radyo yayına hazırlanıyor',noneText:'İlk kayıtlar çok yakında burada olacak.',back:'Radyoya dön'},
 en:{lead:'Turn the dial and stop at a genre. When the static clears, a piece begins to play.',off:'The radio is off',offText:'Press play or turn the dial. Stations on air today:',n1:'{n} recording',n:'{n} recordings',stat:'Searching for a station',statText:'The sound clears when you reach a genre.',empty:'“{g}” is not on air yet',emptyText:'Recordings for this genre are being prepared. The station opens as soon as one is added.',near:'Nearest station: {g}',read:'Read the piece',issue:'Go to the issue',vol:'Volume',tune:'Station',prev:'Previous recording',play:'Play',pause:'Pause',next:'Next recording',seek:'Seek',note:'Read in Helezon’s own voices, made with AI. Recordings are in Turkish.',human:'Poems read by people',humanLead:'Poems read aloud by our readers and writers. They open as videos.',by:'Read by {r}',err:'This recording could not be opened. Check your connection and try again.',all:'Show all ({n})',none:'The radio is getting ready',noneText:'The first recordings will be here soon.',back:'Back to the radio'},
 de:{lead:'Dreh die Skala bis zu einer Gattung. Wenn das Rauschen weicht, beginnt ein Text.',off:'Das Radio ist aus',offText:'Drück auf Wiedergabe oder dreh die Skala. Heute auf Sendung:',n1:'{n} Aufnahme',n:'{n} Aufnahmen',stat:'Sendersuche',statText:'Bei einer Gattung wird der Ton klar.',empty:'„{g}“ ist noch nicht auf Sendung',emptyText:'Aufnahmen für diese Gattung sind in Arbeit. Der Sender öffnet, sobald eine da ist.',near:'Nächster Sender: {g}',read:'Text lesen',issue:'Zur Ausgabe',vol:'Lautstärke',tune:'Sender',prev:'Vorige Aufnahme',play:'Wiedergabe',pause:'Pause',next:'Nächste Aufnahme',seek:'Spulen',note:'Gelesen von Helezons eigenen Stimmen, mit KI erstellt. Die Aufnahmen sind türkisch.',human:'Gedichte, von Menschen gelesen',humanLead:'Gelesen von unseren Leser:innen und Autor:innen. Öffnet als Video.',by:'Gelesen von {r}',err:'Diese Aufnahme ließ sich nicht öffnen. Prüf die Verbindung und versuch es noch einmal.',all:'Alle zeigen ({n})',none:'Das Radio wird vorbereitet',noneText:'Die ersten Aufnahmen kommen bald.',back:'Zurück zum Radio'},
 fr:{lead:'Tournez le cadran jusqu’à un genre. Quand le grésillement cesse, un texte commence.',off:'La radio est éteinte',offText:'Appuyez sur lecture ou tournez le cadran. À l’antenne aujourd’hui :',n1:'{n} enregistrement',n:'{n} enregistrements',stat:'Recherche d’une station',statText:'Le son s’éclaircit sur un genre.',empty:'« {g} » n’est pas encore à l’antenne',emptyText:'Les enregistrements de ce genre sont en préparation. La station s’ouvrira dès le premier.',near:'Station la plus proche : {g}',read:'Lire le texte',issue:'Voir le numéro',vol:'Volume',tune:'Station',prev:'Enregistrement précédent',play:'Lecture',pause:'Pause',next:'Enregistrement suivant',seek:'Avancer',note:'Lus par les voix de Helezon, créées avec l’IA. Enregistrements en turc.',human:'Poèmes lus par des voix humaines',humanLead:'Lus par nos lecteurs et nos auteurs. S’ouvrent en vidéo.',by:'Lu par {r}',err:'Impossible d’ouvrir cet enregistrement. Vérifiez la connexion et réessayez.',all:'Tout afficher ({n})',none:'La radio se prépare',noneText:'Les premiers enregistrements arrivent bientôt.',back:'Retour à la radio'},
 ar:{lead:'أدر المؤشر وقف عند نوع أدبي. حين يهدأ التشويش يبدأ نص.',off:'الراديو مغلق',offText:'اضغط زر التشغيل أو أدر المؤشر. المحطات العاملة اليوم:',n1:'تسجيل واحد',n:'{n} تسجيلات',stat:'جارٍ البحث عن محطة',statText:'يصفو الصوت عند الوصول إلى نوع أدبي.',empty:'«{g}» لم تبدأ البث بعد',emptyText:'تسجيلات هذا النوع قيد الإعداد. تُفتح المحطة فور إضافة أول تسجيل.',near:'أقرب محطة: {g}',read:'اقرأ النص',issue:'إلى العدد',vol:'الصوت',tune:'المحطة',prev:'التسجيل السابق',play:'تشغيل',pause:'إيقاف مؤقت',next:'التسجيل التالي',seek:'تقدّم في التسجيل',note:'النصوص مقروءة بأصوات هليزون الخاصة المصنوعة بالذكاء الاصطناعي، وباللغة التركية.',human:'قصائد بأصوات بشرية',humanLead:'قصائد يقرؤها قرّاؤنا وكتّابنا. تُفتح كفيديو.',by:'بصوت {r}',err:'تعذّر فتح هذا التسجيل. تحقّق من الاتصال وحاول مجددًا.',all:'عرض الكل ({n})',none:'الراديو قيد الإعداد',noneText:'أولى التسجيلات قريبًا هنا.',back:'العودة إلى الراديو'},
 es:{lead:'Gira el dial y detente en un género. Cuando cesa la estática, empieza un texto.',off:'La radio está apagada',offText:'Pulsa reproducir o gira el dial. Emisoras de hoy:',n1:'{n} grabación',n:'{n} grabaciones',stat:'Buscando emisora',statText:'El sonido se aclara al llegar a un género.',empty:'«{g}» aún no está en el aire',emptyText:'Las grabaciones de este género están en preparación. La emisora se abrirá con la primera.',near:'Emisora más cercana: {g}',read:'Leer el texto',issue:'Ir al número',vol:'Volumen',tune:'Emisora',prev:'Grabación anterior',play:'Reproducir',pause:'Pausa',next:'Grabación siguiente',seek:'Avanzar',note:'Leídos con las voces propias de Helezon, creadas con IA. Grabaciones en turco.',human:'Poemas en voz humana',humanLead:'Leídos por nuestros lectores y autores. Se abren como vídeo.',by:'Lee {r}',err:'No se pudo abrir esta grabación. Revisa la conexión e inténtalo de nuevo.',all:'Mostrar todo ({n})',none:'La radio se está preparando',noneText:'Las primeras grabaciones llegarán pronto.',back:'Volver a la radio'},
 ru:{lead:'Поверните шкалу и остановитесь на жанре. Когда шум стихнет, начнётся текст.',off:'Радио выключено',offText:'Нажмите «Воспроизвести» или поверните шкалу. Сегодня в эфире:',n1:'записей: {n}',n:'записей: {n}',stat:'Поиск станции',statText:'Звук прояснится, когда вы дойдёте до жанра.',empty:'«{g}» пока не в эфире',emptyText:'Записи этого жанра готовятся. Станция откроется, как только появится первая.',near:'Ближайшая станция: {g}',read:'Читать текст',issue:'К номеру',vol:'Громкость',tune:'Станция',prev:'Предыдущая запись',play:'Воспроизвести',pause:'Пауза',next:'Следующая запись',seek:'Перемотка',note:'Читают собственные голоса Helezon, созданные с помощью ИИ. Записи на турецком.',human:'Стихи живым голосом',humanLead:'Стихи читают наши читатели и авторы. Откроется видео.',by:'Читает {r}',err:'Не удалось открыть запись. Проверьте соединение и попробуйте снова.',all:'Показать все ({n})',none:'Радио готовится к эфиру',noneText:'Первые записи скоро появятся.',back:'К радио'}
};
var html = document.documentElement;
function T(k, v){ var d = S[html.lang] || S.tr, s = d[k] || S.tr[k]; if (v) for (var x in v) s = s.replace('{' + x + '}', v[x]); return s; }
function esc(s){ return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function $(s, k){ return (k || document).querySelector(s); }
var sakin = matchMedia('(prefers-reduced-motion:reduce)').matches || new URLSearchParams(location.search).get('motion') === 'off';

/* ---------- istasyonlar ---------- */
var SIRA = [['siir','Şiir'],['hikaye','Hikâye'],['deneme','Deneme'],['makale','Makale'],['biyografi','Biyografi'],['ceviri','Çeviri'],['roportaj','Röportaj'],['gezi','Gezi'],['hatira','Hatıra'],['mektup','Mektup'],['editorden','Editörden']];
var ANAHTAR = { siir:'cats.poetry', hikaye:'cat.story', deneme:'cat.essay', makale:'cat.article', biyografi:'cat.biography', ceviri:'cat.translation', roportaj:'cat.interview', gezi:'cat.travel', hatira:'cat.memoir', mektup:'cat.letter', editorden:'cat.editorial' };
function tur(g, ad){ try{ return ANAHTAR[g].split('.').reduce(function(o, x){ return o[x]; }, I18N[current]) || ad; }catch(e){ return ad; } }
var IST = [], KAYIT = [], YT = [];
var acik = false, hedef = -1, ist = -1, kayit = -1, hata = false, tumu = false, ses = .8, deger = 0, suruk = false;
var au = new Audio(); au.preload = 'none';
var olcek = $('.ist-liste', kok), ibre = $('.ibre', kok), aralik = $('.kadran input', kok), goz = $('.goz', kok), isikEl = $('.kumas-isik', kok);
var dSes = $('.dugme.ses', kok), dAyar = $('.dugme.ayar', kok), tuslar = kok.querySelectorAll('.tus'), kart = document.getElementById('radyoProgram'), insan = document.getElementById('radyoInsan');
function yer(i){ return IST.length > 1 ? i / (IST.length - 1) * 1000 : 0; }
function enYakin(v, dolu){ var b = -1, m = 1e9; IST.forEach(function(s, i){ if (dolu && !s.k.length) return; var d = Math.abs(yer(i) - v); if (d < m){ m = d; b = i; } }); return { i: b, d: m }; }
function aralikBoyu(){ return IST.length > 1 ? 1000 / (IST.length - 1) : 1000; }

function kadranYaz(){
  olcek.innerHTML = IST.map(function(s, i){ return '<span class="ist ' + (s.k.length ? 'dolu' : 'bos') + (acik && i === ist ? ' sec' : '') + '" style="left:' + yer(i) / 10 + '%"><i></i><b>' + esc(tur(s.g, s.ad)) + '</b></span>'; }).join('');
}
function secili(){ olcek.querySelectorAll('.ist').forEach(function(e, i){ e.classList.toggle('sec', acik && i === ist); }); }

/* ---------- düğme ve ibre ---------- */
function dondur(d, a){ var k = Math.max(0, Math.min(39, Math.round((a + 150) / 300 * 39))), s = d.firstElementChild; s.style.backgroundPosition = (k % 8) / 7 * 100 + '% ' + Math.floor(k / 8) / 4 * 100 + '%'; s.style.transform = 'rotate(' + (a - (-150 + 300 * k / 39)).toFixed(2) + 'deg)'; }
function yazDeger(v){ deger = Math.max(0, Math.min(1000, v)); aralik.value = Math.round(deger); ibre.style.left = deger / 10 + '%'; dondur(dAyar, -150 + deger * .3); var y = enYakin(deger); aralik.setAttribute('aria-valuetext', y.i < 0 ? '' : tur(IST[y.i].g, IST[y.i].ad)); }
function yazSes(v){ ses = Math.max(0, Math.min(1, v)); dondur(dSes, -150 + ses * 300); dSes.setAttribute('aria-valuenow', Math.round(ses * 100)); au.volume = ses; paraziteUy(); }

/* ---------- parazit (WebAudio) ---------- */
var AC = null, kazanc = null, kaynak = null, guc = 0;
function parazitAc(){ var C = window.AudioContext || window.webkitAudioContext; if (!C) return; if (!AC) AC = new C(); if (AC.state === 'suspended') AC.resume(); if (kaynak) return; var n = AC.sampleRate * 3, b = AC.createBuffer(1, n, AC.sampleRate), d = b.getChannelData(0), y = 0; for (var i = 0; i < n; i++){ y = y * .72 + (Math.random() * 2 - 1) * .28; d[i] = y + (Math.random() < .0006 ? (Math.random() - .5) * 2.4 : 0); } kaynak = AC.createBufferSource(); kaynak.buffer = b; kaynak.loop = true; var f = AC.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 1500; f.Q.value = .5; kazanc = AC.createGain(); kazanc.gain.value = 0; kaynak.connect(f); f.connect(kazanc); kazanc.connect(AC.destination); kaynak.start(); }
function paraziteUy(){ if (kazanc) kazanc.gain.setTargetAtTime(guc * ses, AC.currentTime, .06); }
function parazit(v){ guc = v; paraziteUy(); }
function parazitKapat(){ try{ kaynak && kaynak.stop(); }catch(e){} kaynak = kazanc = null; guc = 0; }
function tik(){ if (!AC || !ses) return; var b = AC.createBuffer(1, 500, AC.sampleRate), d = b.getChannelData(0); for (var i = 0; i < 500; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / 500, 4); var s = AC.createBufferSource(), g = AC.createGain(); g.gain.value = .16 * ses; s.buffer = b; s.connect(g); g.connect(AC.destination); s.start(); }

/* ---------- çalma ---------- */
function cal(i){ kayit = i; hata = false; au.src = KAYIT[i].file; au.volume = ses; parazit(0); var p = au.play(); if (p) p.catch(function(e){ if (e.name !== 'AbortError' && e.name !== 'NotAllowedError'){ hata = true; yaz(); } else if (e.name === 'NotAllowedError') yaz(); }); yaz(); }
function sustur(){ kayit = -1; au.pause(); }
function ac(){ if (acik) return; acik = true; kok.classList.add('acik'); parazitAc(); tik(); if (!ses) yazSes(.8); }
function kapat(){ acik = false; hedef = -1; ist = -1; clearTimeout(oturT); cancelAnimationFrame(kayR); kok.classList.remove('acik'); sustur(); tik(); parazitKapat(); secili(); yaz(); }
function ayarla(v){ /* kadran v'ye geldi */
  yazDeger(v); if (!acik || !IST.length) return; var y = enYakin(deger), b = aralikBoyu();
  if (y.d < b * .3){
    if (ist !== y.i){ ist = y.i; tumu = false; tik(); if (IST[ist].k.length) cal(IST[ist].k[0]); else { sustur(); parazit(.05); yaz(); } secili(); }
    else if (!IST[ist].k.length) parazit(.05);
  } else { if (ist !== -1 || kayit !== -1){ ist = -1; sustur(); secili(); } parazit(.05 + .09 * Math.min(1, (y.d / b - .3) / .2)); yaz(); }
}
var kayR = 0, oturT = 0;
function kay(i, sonra){ /* ibre istasyona süzülür */
  cancelAnimationFrame(kayR); clearTimeout(oturT); hedef = i; var a = deger, z = yer(i), t0 = performance.now(), sure = sakin ? 0 : Math.min(1100, 260 + Math.abs(z - a) * 1.6);
  (function f(t){ var k = sure ? Math.min(1, (t - t0) / sure) : 1; if (k < 1){ yazDeger(a + (z - a) * (1 - Math.pow(1 - k, 3))); if (acik && !(ist >= 0 && Math.abs(yer(ist) - deger) < 1)) parazit(.09); kayR = requestAnimationFrame(f); } else { hedef = -1; if (sonra){ yazDeger(z); ist = i; tumu = false; secili(); sonra(); } else { ist = -1; ayarla(z); } } })(t0);
}
function otur(){ clearTimeout(oturT); if (!acik) return; oturT = setTimeout(function(){ if (acik && !suruk && ist < 0) kay(enYakin(deger).i); else if (acik && !suruk && ist >= 0 && Math.abs(yer(ist) - deger) > 1) kaydir(); }, 700); }
function kaydir(){ var a = deger, z = yer(ist), t0 = performance.now(); (function f(t){ var k = sakin ? 1 : Math.min(1, (t - t0) / 260); yazDeger(a + (z - a) * k); if (k < 1) kayR = requestAnimationFrame(f); })(t0); }
function istasyonOf(i){ for (var k = 0; k < IST.length; k++) if (IST[k].k.indexOf(i) >= 0) return k; return -1; }
function baslat(i){ ac(); var s = istasyonOf(i); if (s === ist && Math.abs(yer(s) - deger) < 1) cal(i); else { sustur(); ist = -1; secili(); yaz(); kay(s, function(){ cal(i); }); } }
function oynat(){ if (!KAYIT.length) return; if (!acik){ var y = enYakin(deger, true); baslat(IST[y.i].k[0]); return; } if (kayit < 0){ baslat(IST[enYakin(deger, true).i].k[0]); return; } if (au.paused){ parazitAc(); au.play().catch(function(){ hata = true; yaz(); }); } else au.pause(); }
function adim(y){ if (!KAYIT.length) return; var d = []; IST.forEach(function(s){ d = d.concat(s.k); }); var i = kayit >= 0 ? d.indexOf(kayit) : (y > 0 ? -1 : 0); baslat(d[(i + y + d.length) % d.length]); }
function istAdim(y){ var i = (hedef >= 0 ? hedef : enYakin(deger).i) + y; if (i < 0 || i >= IST.length) return; if (!acik) ac(); sustur(); ist = -1; secili(); yaz(); kay(i); }

/* ---------- program kâğıdı ---------- */
function sure(s){ s = Math.round(s || 0); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
function adet(n){ return T(n === 1 ? 'n1' : 'n', { n: n }); }
function satir(i){ var r = KAYIT[i]; return '<li' + (i === kayit ? ' class="cal"' : '') + '><button type="button" data-k="' + i + '"' + (i === kayit ? ' aria-current="true"' : '') + '><b lang="tr">' + esc(r.t) + '</b><small>' + sure(r.dur) + '</small><span>' + esc(r.a) + (r.insan && r.r ? ', ' + esc(T('by', { r: r.r })) : '') + '</span></button></li>'; }
var onceki = '', oncekiHal = '';
/* Liste kâğıdın içinde kayar: yeniden yazılınca yerini korur, çalan satır görünür kalır. */
function listeyiTut(u, top){ if (!u) return; u.setAttribute('data-lenis-prevent', ''); u.scrollTop = top; var c = $('.cal', u); if (!c) return; var a = c.getBoundingClientRect(), k = u.getBoundingClientRect(); if (a.top < k.top) u.scrollTop -= k.top - a.top; else if (a.bottom > k.bottom) u.scrollTop += a.bottom - k.bottom; }
function yaz(){
  var h = '', bas = function(b, d){ return '<h3>' + b + '</h3><p class="durum" role="status">' + d + '</p>'; };
  if (!KAYIT.length) h = bas(T('none'), T('noneText'));
  else if (!acik) h = bas(T('off'), T('offText')) + '<ul>' + IST.map(function(s, i){ return s.k.length ? '<li><button type="button" data-i="' + i + '"><b>' + esc(tur(s.g, s.ad)) + '</b><small>' + esc(adet(s.k.length)) + '</small></button></li>' : ''; }).join('') + '</ul>';
  else if (ist < 0) h = bas(T('stat'), T('statText'));
  else if (!IST[ist].k.length){ var y = enYakin(deger, true).i; h = bas(T('empty', { g: esc(tur(IST[ist].g, IST[ist].ad)) }), T('emptyText')) + '<div class="alt"><button type="button" class="git" data-i="' + y + '">' + T('near', { g: esc(tur(IST[y].g, IST[y].ad)) }) + '</button></div>'; }
  else {
    var s = IST[ist], l = s.k; if (!tumu && l.length > 7){ var k0 = Math.max(0, Math.min(l.length - 7, l.indexOf(kayit) - 2)); l = l.slice(k0, k0 + 7); }
    var r = KAYIT[kayit];
    h = '<h3>' + esc(tur(s.g, s.ad)) + '</h3><p class="durum" role="status">' + (hata ? T('err') : adet(s.k.length)) + '</p><ul>' + l.map(satir).join('') + '</ul>' + (l.length < s.k.length ? '<p><button type="button" class="git" data-tum="1">' + T('all', { n: s.k.length }) + '</button></p>' : '') +
      (r ? '<div class="sar"><span class="g">0:00</span><input type="range" min="0" max="1000" value="0" aria-label="' + T('seek') + '"><span class="t">' + sure(r.dur) + '</span></div><div class="alt">' + (r.u ? '<a class="git" href="' + esc(r.u) + '">' + T(r.u.indexOf('/sayi/') === 0 ? 'issue' : 'read') + '</a>' : '') + '<p class="not">' + (r.insan ? '' : T('note')) + '</p></div>' : '');
  }
  if (h !== onceki){ var od = document.activeElement && kart.contains(document.activeElement) ? document.activeElement.dataset : null, sec = od && (od.k ? '[data-k="' + od.k + '"]' : null); var u = $('ul', kart), top = u ? u.scrollTop : 0, hal = acik + '|' + ist + '|' + tumu; kart.innerHTML = onceki = h; listeyiTut($('ul', kart), hal === oncekiHal ? top : 0); oncekiHal = hal; if (sec && $(sec, kart)) $(sec, kart).focus({ preventScroll: true }); }
  ilerle(); durum();
}
function ilerle(){ var i = $('.sar input', kart); if (!i || kayit < 0) return; var d = isFinite(au.duration) && au.duration || KAYIT[kayit].dur || 0, o = d ? au.currentTime / d : 0; if (!i._sur) i.value = o * 1000; i.style.setProperty('--y', o * 100 + '%'); i.setAttribute('aria-valuetext', sure(au.currentTime) + ' / ' + sure(d)); $('.sar .g', kart).textContent = sure(au.currentTime); $('.sar .t', kart).textContent = sure(d); }
var IK = { cal: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>', dur: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>' };
function caliyor(){ return acik && kayit >= 0 && !au.paused; }
function durum(){ var c = caliyor(); tuslar[1].classList.toggle('bas', c); if (tuslar[1]._c !== c){ tuslar[1]._c = c; tuslar[1].innerHTML = c ? IK.dur : IK.cal; } tuslar[1].setAttribute('aria-label', T(c ? 'pause' : 'play')); miniYaz(); canlan(); }

/* ---------- küçük şerit: radyo ekrandan çıkınca ---------- */
var mini = document.createElement('div'); mini.className = 'mini'; mini.innerHTML = '<button type="button" class="o"></button><button type="button" class="ad"></button>'; document.body.appendChild(mini);
var gorunur = true;
function miniYaz(){ var g = acik && kayit >= 0 && !gorunur; mini.classList.toggle('gor', g); if (!g) return; var c = caliyor(); $('.o', mini).innerHTML = c ? IK.dur : IK.cal; $('.o', mini).setAttribute('aria-label', T(c ? 'pause' : 'play')); $('.ad', mini).textContent = KAYIT[kayit].t; $('.ad', mini).title = T('back'); }
$('.o', mini).addEventListener('click', oynat);
$('.ad', mini).addEventListener('click', function(){ var y = kok.getBoundingClientRect().top + scrollY - 110; if (window.lenis) window.lenis.scrollTo(y, { duration: 1.1 }); else scrollTo({ top: y, behavior: sakin ? 'auto' : 'smooth' }); });
if ('IntersectionObserver' in window){ var yk = new IntersectionObserver(function(e){ if (e[0].isIntersecting){ kok.classList.add('yakin'); yk.disconnect(); } }, { rootMargin: '1200px 0px' }); yk.observe(kok); } else kok.classList.add('yakin');
if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ gorunur = e[0].isIntersecting; miniYaz(); canlan(); }).observe(document.getElementById('radyo-sec'));

/* ---------- canlanan ayrıntılar: sihirli göz, kumaşın ardındaki ışık, titreyen ibre ---------- */
var R = 0, son = 0, sv = 0, hv = 0;
function canlan(){ if (R || !acik || !gorunur) return; R = requestAnimationFrame(kare); }
function kare(t){ R = 0; if (!acik || !gorunur){ isikEl.style.opacity = 0; return; } if (t - son > 45){ son = t; var c = caliyor(); if (Math.random() < .22) hv = c ? (Math.random() < .16 ? .06 : .35 + Math.random() * .65) : 0; sv += (hv - sv) * .34; var a = c ? 34 - sv * 27 : ist >= 0 && kayit >= 0 ? 34 : 74 + (sakin ? 0 : Math.random() * 14); if (sakin) a = c ? 12 : 60; goz.style.setProperty('--a', a.toFixed(1) + 'deg'); isikEl.style.opacity = c && !sakin ? (.22 + sv * .5).toFixed(2) : c ? .4 : 0; if (!sakin && guc > .06) ibre.style.marginLeft = (-1.5 + (Math.random() - .5) * 1.6).toFixed(1) + 'px'; else ibre.style.marginLeft = ''; } if (sakin && !caliyor()) return; R = requestAnimationFrame(kare); }

/* ---------- olaylar ---------- */
aralik.addEventListener('input', function(){ cancelAnimationFrame(kayR); hedef = -1; if (!acik) ac(); ayarla(+aralik.value); otur(); });
aralik.addEventListener('pointerdown', function(){ suruk = true; }); addEventListener('pointerup', function(){ if (suruk){ suruk = false; otur(); } }); addEventListener('pointercancel', function(){ suruk = false; otur(); });
aralik.addEventListener('keydown', function(e){ var y = { ArrowRight: 1, ArrowUp: 1, PageUp: 1, ArrowLeft: -1, ArrowDown: -1, PageDown: -1 }[e.key]; if (y){ e.preventDefault(); istAdim(y); } else if (e.key === 'Enter' || e.key === ' '){ e.preventDefault(); oynat(); } });
function cevir(d, al, ver, dokun){ /* düğmeyi parmakla/fareyle döndürme */
  var s = null; function aci(e){ var b = d.getBoundingClientRect(); return Math.atan2(e.clientY - b.top - b.height / 2, e.clientX - b.left - b.width / 2) * 180 / Math.PI; }
  d.addEventListener('pointerdown', function(e){ if (e.button) return; e.preventDefault(); d.focus({ preventScroll: true }); d.setPointerCapture(e.pointerId); s = { a: aci(e), v: al(), t: 0 }; suruk = true; });
  d.addEventListener('pointermove', function(e){ if (!s) return; var a = aci(e), f = a - s.a; if (f > 180) f -= 360; if (f < -180) f += 360; s.a = a; s.t += Math.abs(f); s.v = Math.max(0, Math.min(1, s.v + f / 300)); if (s.t > 3) ver(s.v); });
  function bit(){ if (!s) return; var t = s.t; s = null; suruk = false; if (t <= 3) dokun(); else otur(); }
  d.addEventListener('pointerup', bit); d.addEventListener('pointercancel', function(){ s = null; suruk = false; });
}
cevir(dAyar, function(){ return deger / 1000; }, function(v){ cancelAnimationFrame(kayR); hedef = -1; if (!acik) ac(); ayarla(v * 1000); }, function(){ istAdim(deger > 990 ? -(IST.length - 1) : 1); });
cevir(dSes, function(){ return ses; }, function(v){ yazSes(v); if (v < .012 && acik) kapat(); else if (v > .02 && !acik && KAYIT.length) oynat(); }, function(){ acik ? kapat() : oynat(); });
dSes.addEventListener('keydown', function(e){ var y = { ArrowRight: .05, ArrowUp: .05, ArrowLeft: -.05, ArrowDown: -.05, PageUp: .2, PageDown: -.2 }[e.key]; if (y){ e.preventDefault(); yazSes(ses + y); } else if (e.key === 'Home' || e.key === 'End'){ e.preventDefault(); yazSes(e.key === 'End' ? 1 : 0); } else if (e.key === 'Enter' || e.key === ' '){ e.preventDefault(); acik ? kapat() : oynat(); } });
tuslar[0].addEventListener('click', function(){ adim(-1); }); tuslar[1].addEventListener('click', oynat); tuslar[2].addEventListener('click', function(){ adim(1); });
kart.addEventListener('click', function(e){ var b = e.target.closest('button'); if (!b) return; if (b.dataset.k !== undefined){ if (+b.dataset.k === kayit) oynat(); else baslat(+b.dataset.k); } else if (b.dataset.i !== undefined) baslat(IST[+b.dataset.i].k[0]); else if (b.dataset.tum){ tumu = true; yaz(); } });
kart.addEventListener('input', function(e){ var d = au.duration; if (!e.target.closest('.sar') || !isFinite(d)) return; e.target._sur = true; au.currentTime = e.target.value / 1000 * d; });
kart.addEventListener('change', function(e){ if (e.target.closest('.sar')) e.target._sur = false; });
au.addEventListener('timeupdate', ilerle); au.addEventListener('loadedmetadata', ilerle);
['play', 'pause', 'playing'].forEach(function(o){ au.addEventListener(o, durum); });
au.addEventListener('error', function(){ if (kayit >= 0){ hata = true; yaz(); } });
au.addEventListener('ended', function(){ if (acik) adim(1); });
addEventListener('pagehide', function(){ if (acik) kapat(); });

/* ---------- insan sesleri (YouTube) ---------- */
function insanYaz(){ if (!insan) return; insan.hidden = !YT.length; if (!YT.length) return; $('h3', insan).textContent = T('human'); $('p', insan).textContent = T('humanLead'); $('ul', insan).innerHTML = YT.map(function(v, i){ return '<li><button type="button" data-y="' + i + '"><span class="kare"><img src="https://i.ytimg.com/vi/' + encodeURIComponent(v.id) + '/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">' + IK.cal + '</span><b lang="tr">' + esc(v.t) + '</b><span class="kim">' + esc(v.a) + (v.r ? '<br>' + esc(T('by', { r: v.r })) : '') + '</span></button></li>'; }).join(''); }
if (insan) insan.addEventListener('click', function(e){ var b = e.target.closest('[data-y]'); if (!b) return; var v = YT[+b.dataset.y]; if (acik) kapat(); var f = insan.querySelector('iframe'); if (f) insanYaz(); b = insan.querySelector('[data-y="' + YT.indexOf(v) + '"]'); $('.kare', b).innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(v.id) + '?autoplay=1&rel=0" title="' + esc(v.t) + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'; });

function dil(){ $('#radyoLead').textContent = T('lead'); $('.etiket.s', kok).textContent = T('vol'); $('.etiket.a', kok).textContent = T('tune'); aralik.setAttribute('aria-label', T('tune')); dSes.setAttribute('aria-label', T('vol')); tuslar[0].setAttribute('aria-label', T('prev')); tuslar[2].setAttribute('aria-label', T('next')); kadranYaz(); yazDeger(deger); onceki = ''; yaz(); insanYaz(); }
new MutationObserver(dil).observe(html, { attributes: true, attributeFilter: ['lang'] });
function al(u){ return fetch(u).then(function(r){ return r.ok ? r.json() : []; }).catch(function(){ return []; }); }
Promise.all([al('/assets/audio/radio.json'), al('/assets/audio/youtube.json')]).then(function(d){
  KAYIT = d[0].filter(function(r){ return r.radyoda !== 0; }); YT = d[1];
  IST = SIRA.map(function(s){ return { g: s[0], ad: s[1], k: [] }; });
  KAYIT.forEach(function(r, i){ var s = IST.find(function(x){ return x.g === r.g; }); if (!s) IST.push(s = { g: r.g, ad: r.gn || r.g, k: [] }); s.k.push(i); });
  yazSes(ses); dil(); var y = enYakin(0, true); if (y.i >= 0) yazDeger(yer(y.i));
});
})();
