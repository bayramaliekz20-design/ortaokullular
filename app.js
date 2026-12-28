/* Ortaokullular — çevrimdışı çalışabilen konu anlatımı + soru bankası uygulaması.
   Saf JavaScript; içerik data/*.json dosyalarından okunur. */
{
const $app = document.getElementById('app');
const KEY = 'dersAtlasi.v1';
const cache = {};
let katalog = null;
let quiz = null;

/* ---------- kayıt (yalnızca bu cihazda) ---------- */
const S = (() => {
  let d = {};
  try { d = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { d = {}; }
  d.grade ||= '5'; d.read ||= {}; d.tests ||= {}; d.wrong ||= {}; d.xp ||= 0; d.days ||= []; d.big ||= false;
  return d;
})();
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const today = () => { const t = new Date(); return `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, '0')}-${String(t.getDate()).padStart(2, '0')}`; };
function activity(xp) {
  S.xp += xp;
  const t = today();
  if (S.days[S.days.length - 1] !== t) { S.days.push(t); if (S.days.length > 400) S.days.shift(); }
  save();
}
function streak() {
  let n = 0; const set = new Set(S.days); const d = new Date();
  if (!set.has(today())) d.setDate(d.getDate() - 1);
  for (;;) {
    const k = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    if (!set.has(k)) break; n++; d.setDate(d.getDate() - 1);
  }
  return n;
}

/* ---------- yardımcılar ---------- */
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// İçerik bizim yazdığımız güvenilir HTML'dir; {{3/4}} biçimini kesir gösterimine çevirir.
const fmt = h => String(h ?? '').replace(/\{\{([^{}\/]+)\/([^{}]+)\}\}/g, '<span class="fr"><span>$1</span><span>$2</span></span>');
const LET = ['A', 'B', 'C', 'D', 'E'];
const trLower = s => s.replace(/I/g, 'ı').replace(/İ/g, 'i').toLowerCase();

/* ---------- hata bildir ---------- */
const REPO = 'https://github.com/bayramaliekz20-design/ortaokullular';
const REP = [];
const plain = h => { const t = document.createElement('div'); t.innerHTML = fmt(h).replace(/<span class="fr"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, '$1/$2'); return t.textContent.replace(/\s+/g, ' ').trim(); };
// Bir soru ya da örnek için "Hata bildir" düğmesi; bilgiler tıklanınca kullanılmak üzere saklanır.
function repBtn(etiket, q, cevap) {
  REP.push({ etiket, s: plain(q.s) + (q.o ? ' | ' + q.o.map((o, j) => `${LET[j]}) ${plain(o)}`).join(' ') : ''), cevap: plain(cevap ?? '') });
  return `<button class="repb" type="button" data-rep="${REP.length - 1}" aria-label="Bu soruda hata bildir">⚑ Hata bildir</button>`;
}
const NEDEN = ['Cevap anahtarı yanlış', 'Soru ya da çözüm hatalı', 'Yazım / görünüm hatası', 'Diğer'];
function openReport(r) {
  const h1 = document.querySelector('.shead h1')?.textContent.trim() || '', yer = r.etiket.startsWith(h1) ? r.etiket : [h1, r.etiket].filter(Boolean).join(' · ');
  const box = document.createElement('div');
  box.className = 'modal';
  box.innerHTML = `<div class="mbox" role="dialog" aria-modal="true" aria-labelledby="repT">
    <h2 id="repT">Hata bildir</h2>
    <p class="prog-note">${esc(yer)}</p>
    <div class="nedenler">${NEDEN.map((n, i) => `<label><input type="radio" name="neden" value="${i}" ${i ? '' : 'checked'}> ${n}</label>`).join('')}</div>
    <textarea id="repNot" rows="3" maxlength="600" placeholder="Ne yanlış? Doğrusu ne olmalı? (isteğe bağlı)"></textarea>
    <p class="prog-note">Ad, e-posta gibi kişisel bilgi yazma. Bildirim önce bu cihaza kaydedilir; GitHub'a göndermek istersen hazır metinle bir konu (issue) sayfası açılır.</p>
    <div class="next" style="justify-content:flex-start;flex-wrap:wrap">
      <button class="btn" id="repGh">Kaydet ve GitHub'da aç</button>
      <button class="btn ghost" id="repCp">Kaydet ve metni kopyala</button>
      <button class="btn ghost" id="repX">Vazgeç</button>
    </div><p id="repMsg" class="prog-note" role="status"></p></div>`;
  document.body.appendChild(box);
  const close = () => { box.remove(); document.removeEventListener('keydown', onKey); };
  const onKey = e => { if (e.key === 'Escape') close(); };
  document.addEventListener('keydown', onKey);
  box.onclick = e => { if (e.target === box) close(); };
  const kayit = () => {
    const neden = NEDEN[+box.querySelector('[name=neden]:checked').value], not = box.querySelector('#repNot').value.trim();
    const rec = { at: today(), yer, adres: location.hash, neden, not, s: r.s.slice(0, 1200), cevap: r.cevap.slice(0, 200) };
    S.reports ||= []; S.reports.push(rec); if (S.reports.length > 100) S.reports.shift(); save();
    return rec;
  };
  const metin = rec => `Yer: ${rec.yer}\nAdres: ${location.origin}${location.pathname}${rec.adres}\nNeden: ${rec.neden}\n\nSoru: ${rec.s}\nUygulamadaki cevap: ${rec.cevap || '-'}\n\nAçıklama: ${rec.not || '-'}`;
  box.querySelector('#repX').onclick = close;
  box.querySelector('#repGh').onclick = () => {
    const rec = kayit();
    window.open(`${REPO}/issues/new?title=${encodeURIComponent('Hata bildirimi: ' + rec.yer.slice(0, 90))}&labels=hata-bildirimi&body=${encodeURIComponent(metin(rec))}`, '_blank', 'noopener');
    close();
  };
  box.querySelector('#repCp').onclick = async () => {
    const rec = kayit(), t = metin(rec), msg = box.querySelector('#repMsg');
    try { await navigator.clipboard.writeText(t); msg.textContent = 'Kaydedildi ve kopyalandı. Öğretmenine ya da bize iletebilirsin.'; }
    catch (e) { msg.textContent = 'Kaydedildi. Kopyalama desteklenmiyor; metni elle seçebilirsin.'; box.querySelector('#repNot').value = t; }
    box.querySelector('#repCp').disabled = box.querySelector('#repGh').disabled = true;
  };
  box.querySelector('#repNot').focus();
}
document.addEventListener('click', e => { const b = e.target.closest('[data-rep]'); if (b && REP[b.dataset.rep]) openReport(REP[b.dataset.rep]); });
const normAns = s => trLower(String(s)).replace(/−/g, '-').replace(/\s+/g, '').replace(/,/g, '.').replace(/[°'"’‘`]/g, '').replace(/ı/g, 'i').replace(/\.$/, '');

async function load(file) {
  if (cache[file]) return cache[file];
  const r = await fetch('data/' + file);
  if (!r.ok) throw new Error(file + ' yüklenemedi');
  return (cache[file] = await r.json());
}

function setColor(c) { document.documentElement.style.setProperty('--c', c || '#e5483b'); }
function navOn(name) { document.querySelectorAll('[data-nav]').forEach(a => a.classList.toggle('on', a.dataset.nav === name)); }

/* ---------- ilerleme hesapları ---------- */
function konuKey(g, d, u, k) { return `g${g}-${d}-u${u}-k${k}`; }
function unitProgress(g, d, data) {
  let total = 0, done = 0;
  data.uniteler.forEach(u => {
    u.konular.forEach(k => { total += 2; const key = konuKey(g, d, u.no, k.no); if (S.read[key]) done++; if (S.tests[key + '-test']) done++; });
    total += 1; if (S.tests[`g${g}-${d}-u${u.no}-test`]) done++;
  });
  return total ? done / total : 0;
}

/* ---------- görünümler ---------- */
function boardArt() {
  return `<svg class="boardart" viewBox="0 0 360 230" role="img" aria-label="Kara tahtada üçgen, kesir ve sayı doğrusu çizimleri">
  <rect x="6" y="8" width="348" height="196" rx="14" fill="#264b41" stroke="#8a6a3f" stroke-width="10"/>
  <g fill="none" stroke="#f4f1e6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".92">
    <path d="M36 160 L106 60 L160 160 Z"/><path d="M96 160 a10 10 0 0 1 -2 -12" />
    <path d="M190 120 h140"/><path d="M200 112v16M235 112v16M270 112v16M305 112v16"/>
    <circle cx="270" cy="120" r="6" fill="#ffd84a" stroke="#ffd84a"/>
  </g>
  <g fill="#f4f1e6" font-family="Lexend,sans-serif" font-size="18">
    <text x="58" y="186">180°</text><text x="196" y="150" font-size="14">0</text><text x="230" y="150" font-size="14">1</text><text x="265" y="150" font-size="14">2</text>
    <text x="210" y="72" font-size="30">3</text><path d="M204 80h32" stroke="#f4f1e6" stroke-width="3"/><text x="210" y="106" font-size="30">4</text>
    <text x="262" y="92" font-size="26" fill="#ffd84a">= %75</text>
  </g>
  <rect x="270" y="196" width="56" height="10" rx="3" fill="#f4f1e6"/><rect x="60" y="198" width="34" height="7" rx="3" fill="#ffd84a"/>
</svg>`;
}

function viewHome() {
  navOn('ana'); setColor('#e5483b');
  const g = S.grade, sn = katalog.siniflar[g];
  const last = S.last;
  const subjects = Object.entries(sn.dersler).map(([id, d]) => {
    const meta = katalog.dersler[id];
    const p = d.hazir && cache[d.dosya] ? unitProgress(g, id, cache[d.dosya]) : 0;
    return `<a class="subj" href="#g${g}-${id}" style="--c:${meta.renk}">
      <span class="tag ${d.hazir ? '' : 'soon'}">${d.hazir ? 'Hazır' : 'Hazırlanıyor'}</span>
      <span class="dot">${esc(meta.ad.slice(0, 1))}</span>
      <h3>${esc(meta.ad)}</h3>
      <small>${d.uniteler.length ? d.uniteler.length + ' ünite' : 'Program eklenecek'}</small>
      <span class="bar"><i style="width:${Math.round(p * 100)}%"></i></span>
    </a>`;
  }).join('');
  $app.innerHTML = `
  <section class="hero"><div class="wrap">
    <div>
      <h1>Konu anlatımı, çözümlü örnek, soru bankası</h1>
      <p>Sınıfını ve dersini seç. Her konuda önce anlatımı oku, sonra çözümlü örnekleri incele, en sonunda değerlendirme testini çöz. Yanlışların, tekrar etmen için Yanlışlarım sayfasında birikir.</p>
      <div class="stats">
        <div class="stat"><b>${streak()}</b><span>günlük seri</span></div>
        <div class="stat"><b>${S.xp}</b><span>puan</span></div>
        <div class="stat"><b>${Object.keys(S.wrong).length}</b><span>tekrar bekleyen soru</span></div>
      </div>
      ${last ? `<a class="continue" href="#${esc(last.h)}"><span><b>Kaldığın yerden devam et</b>${esc(last.t)}</span></a>` : ''}
    </div>
    ${boardArt()}
  </div></section>
  <div class="wrap">
    <div class="ana-arama">${aramaKutusu()}</div>
    <div class="grades" role="tablist" aria-label="Sınıf seçimi">
      ${['5', '6', '7', '8'].map(x => `<button class="chip ${x === g ? 'on' : ''}" data-grade="${x}" role="tab" aria-selected="${x === g}">${x}. sınıf</button>`).join('')}
    </div>
    <p class="prog-note">${g}. sınıf, 2026-2027: ${esc(sn.program)}</p>
    <div class="subjects">${subjects}</div>
    <p class="prog-note home-links"><a href="#denemeler">Kademeli denemeler</a> · <a href="#kaynaklar">Kaynaklar ve içeriğin hazırlanışı</a></p>
  </div>`;
  $app.querySelectorAll('[data-grade]').forEach(b => b.onclick = () => { S.grade = b.dataset.grade; save(); viewHome(); });
  aramaKutusuBagla($app);
}

async function viewSubject(g, d) {
  navOn('ana');
  const meta = katalog.dersler[d], entry = katalog.siniflar[g]?.dersler[d];
  if (!meta || !entry) return notFound();
  setColor(meta.renk);
  const head = `<section class="shead"><div class="wrap">
    <div class="crumb"><a href="#ana">Dersler</a> · ${g}. sınıf</div>
    <h1>${esc(meta.ad)}</h1>
    <div>${g}. sınıf · ${esc(katalog.siniflar[g].program)}</div>
  </div></section>`;
  if (!entry.hazir) {
    $app.innerHTML = head + `<div class="wrap"><div class="units">
      <div class="box key"><b>Bu ders hazırlanıyor.</b> Aşağıda MEB 2026-2027 çerçeve yıllık planına göre yılın üniteleri yer alıyor. Konu anlatımları, çözümlü örnekler ve testler pilot onaylandıktan sonra eklenecek.</div>
      ${entry.uniteler.length ? entry.uniteler.map((u, i) => `<div class="unit"><header><span class="no">${i + 1}</span><div><b>${esc(u)}</b></div></header></div>`).join('') : '<p class="empty">Bu dersin yıllık planı henüz eklenmedi.</p>'}
    </div></div>`;
    return;
  }
  const data = await load(entry.dosya);
  $app.innerHTML = head + `<div class="wrap"><div class="units">
    ${data.uniteler.map(u => `<article class="unit">
      <header><span class="no">${u.no}</span><div><b>${esc(u.ad)}</b><small>${u.saat} ders saati · ${u.konular.length} konu</small></div></header>
      <ul class="klist">
        ${u.konular.map(k => {
          const key = konuKey(g, d, u.no, k.no), t = S.tests[key + '-test'], r = S.read[key], ok = t && t.best >= 70;
          return `<li><a href="#${key}"><span class="ic ${ok ? 'done' : ''}">${ok ? '✓' : k.no}</span><span>${esc(k.ad)}</span>
          <span class="st ${ok ? 'done' : ''}">${t ? 'Test: %' + t.best : r ? 'Okundu' : ''}</span></a></li>`;
        }).join('')}
        <li class="end"><a href="#g${g}-${d}-u${u.no}-ornek"><span class="ic">★</span><span>Ünite sonu çözümlü sorular</span><span class="st">${u.ornekler.length} soru</span></a></li>
        <li class="end"><a href="#g${g}-${d}-u${u.no}-test"><span class="ic">★</span><span>Ünite değerlendirme testi</span>
          <span class="st ${S.tests[`g${g}-${d}-u${u.no}-test`] ? 'done' : ''}">${S.tests[`g${g}-${d}-u${u.no}-test`] ? 'En iyi: %' + S.tests[`g${g}-${d}-u${u.no}-test`].best : u.test.length + ' soru'}</span></a></li>
      </ul>
    </article>`).join('')}
    ${await havuzLink(g, d)}
  </div></div>`;
}

function konuHeader(g, d, u, k, tab) {
  const meta = katalog.dersler[d];
  const base = k ? konuKey(g, d, u.no, k.no) : `g${g}-${d}-u${u.no}`;
  const tabs = k
    ? [['', 'Anlatım'], ['-ornek', 'Çözümlü örnekler'], ['-test', 'Test']]
    : [['-ornek', 'Çözümlü sorular'], ['-test', 'Ünite testi']];
  return `<section class="shead"><div class="wrap">
    <div class="crumb"><a href="#ana">Dersler</a> · <a href="#g${g}-${d}">${g}. sınıf ${esc(meta.ad)}</a> · ${u.no}. ünite</div>
    <h1>${esc(k ? k.ad : u.ad)}</h1>
    <div>${k ? esc(u.ad) : 'Ünite sonu'}</div>
  </div></section>
  <div class="wrap"><nav class="tabs">${tabs.map(([s, t]) => `<a href="#${base}${s}" class="${s === tab ? 'on' : ''}">${t}</a>`).join('')}</nav></div>`;
}

async function getUnit(g, d, un, kn) {
  const entry = katalog.siniflar[g]?.dersler[d];
  if (!entry?.hazir) return null;
  const data = await load(entry.dosya);
  const u = data.uniteler.find(x => x.no === un);
  if (!u) return null;
  const k = kn ? u.konular.find(x => x.no === kn) : null;
  if (kn && !k) return null;
  return { data, u, k };
}

function examplesHTML(list, startNo = 1) {
  return list.map((e, i) => `<div class="ex" id="ex${i}">
    <div class="q"><span class="n">Örnek ${startNo + i}.</span>${fmt(e.s)}
      ${e.o ? `<ul class="opts-static">${e.o.map((o, j) => `<li><b>${LET[j]})</b> ${fmt(o)}</li>`).join('')}</ul>` : ''}
    </div>
    <footer><button class="btn ghost" data-open="${i}">Çözümü göster</button>${repBtn(`Örnek ${startNo + i}`, e, e.cevap)}</footer>
    <div class="sol"><b>Çözüm</b><ol>${e.adim.map(a => `<li>${fmt(a)}</li>`).join('')}</ol>
      <div class="ans">Cevap: ${fmt(e.cevap)}</div></div>
  </div>`).join('');
}
function bindExamples() {
  $app.querySelectorAll('[data-open]').forEach(b => b.onclick = () => {
    const ex = b.closest('.ex'); ex.classList.toggle('open');
    b.textContent = ex.classList.contains('open') ? 'Çözümü gizle' : 'Çözümü göster';
  });
}

async function viewKonu(g, d, un, kn, tab) {
  navOn('ana');
  const r = await getUnit(g, d, un, kn);
  if (!r) return notFound();
  const { u, k } = r;
  setColor(katalog.dersler[d].renk);
  const key = konuKey(g, d, un, kn);
  S.last = { h: key + tab, t: `${g}. sınıf ${katalog.dersler[d].ad} · ${k.ad}` }; save();
  const idx = u.konular.indexOf(k), nextK = u.konular[idx + 1];
  let body = '';
  if (tab === '') {
    body = `<article class="lesson">
      <div class="outcomes"><b>Öğrenme çıktıları:</b> ${k.ciktilar.map(esc).join(' · ')}</div>
      ${k.anlatim.map(s => `<section><h2>${esc(s.b)}</h2>${fmt(s.h)}</section>`).join('')}
      <div class="next"><a class="btn" href="#${key}-ornek" id="readDone">Okudum, çözümlü örneklere geç</a></div>
    </article>`;
  } else if (tab === '-ornek') {
    body = `<article class="lesson"><p>Önce soruyu kendin çözmeyi dene, sonra çözümü aç ve adımları karşılaştır.</p>${examplesHTML(k.ornekler)}
      <div class="next"><a class="btn" href="#${key}-test">Değerlendirme testine geç</a></div></article>`;
  } else {
    startQuiz(key + '-test', k.test, `${k.ad} · Değerlendirme`, nextK ? `#${konuKey(g, d, un, nextK.no)}` : `#g${g}-${d}-u${un}-ornek`, nextK ? 'Sonraki konu' : 'Ünite sonu sorulara geç');
  }
  $app.innerHTML = konuHeader(g, d, u, k, tab) + `<div class="wrap">${body || '<div class="quiz" id="quiz"></div>'}</div>`;
  if (tab === '') {
    const rd = document.getElementById('readDone');
    rd.onclick = () => { if (!S.read[key]) { S.read[key] = 1; activity(5); } };
  }
  bindExamples();
  if (tab === '-test') drawQuiz();
  window.scrollTo(0, 0);
}

async function viewUnitEnd(g, d, un, tab) {
  navOn('ana');
  const r = await getUnit(g, d, un);
  if (!r) return notFound();
  const { data, u } = r;
  setColor(katalog.dersler[d].renk);
  const base = `g${g}-${d}-u${un}`;
  S.last = { h: base + tab, t: `${g}. sınıf ${katalog.dersler[d].ad} · ${u.ad} (ünite sonu)` }; save();
  let body;
  if (tab === '-ornek') {
    body = `<article class="lesson"><div class="outcomes"><b>Ünitenin öğrenme çıktıları:</b> ${u.ciktilar.map(esc).join(' · ')}</div>
      ${examplesHTML(u.ornekler)}<div class="next"><a class="btn" href="#${base}-test">Ünite değerlendirme testine geç</a></div></article>`;
  } else {
    const nu = data.uniteler.find(x => x.no === un + 1);
    startQuiz(base + '-test', u.test, `${u.ad} · Ünite değerlendirme`, nu ? `#${konuKey(g, d, nu.no, 1)}` : `#g${g}-${d}`, nu ? 'Sonraki üniteye geç' : 'Ders sayfasına dön');
    body = '<div class="quiz" id="quiz"></div>';
  }
  $app.innerHTML = konuHeader(g, d, u, null, tab) + `<div class="wrap">${body}</div>`;
  bindExamples();
  if (tab === '-test') drawQuiz();
  window.scrollTo(0, 0);
}

/* ---------- test motoru ---------- */
function startQuiz(id, qs, title, nextHref, nextLabel, isReview) {
  quiz = { id, qs, title, nextHref, nextLabel, i: 0, ans: [], checked: false, pick: null, isReview };
}
function qType(q) { return q.o ? 'mc' : q.dy !== undefined ? 'dy' : 'short'; }
function isRight(q, a) {
  const t = qType(q);
  if (t === 'mc') return a === q.d;
  if (t === 'dy') return a === q.dy;
  const ok = (Array.isArray(q.d) ? q.d : [q.d]).map(normAns);
  return ok.includes(normAns(a));
}
function answerText(q) {
  const t = qType(q);
  if (t === 'mc') return `${LET[q.d]}) ${q.o[q.d]}`;
  if (t === 'dy') return q.dy ? 'Doğru' : 'Yanlış';
  return Array.isArray(q.d) ? q.d[0] : q.d;
}
function drawQuiz() {
  const el = document.getElementById('quiz'); if (!el || !quiz) return;
  const { qs, i } = quiz;
  if (i >= qs.length) return drawResult(el);
  const q = qs[i], t = qType(q), c = quiz.checked, a = quiz.pick;
  let opts;
  if (t === 'mc' || t === 'dy') {
    const list = t === 'mc' ? q.o : ['Doğru', 'Yanlış'];
    opts = `<div class="opts">${list.map((o, j) => {
      const val = t === 'mc' ? j : j === 0;
      const right = t === 'mc' ? j === q.d : val === q.dy;
      const cls = c ? (right ? 'ok' : val === a ? 'no' : '') : (val === a ? 'sel' : '');
      return `<button class="opt ${cls}" data-v="${j}" ${c ? 'disabled' : ''}><span class="L">${t === 'mc' ? LET[j] : j ? 'Y' : 'D'}</span><span>${fmt(o)}</span></button>`;
    }).join('')}</div>`;
  } else {
    opts = `<form class="short" id="sf"><input id="sa" inputmode="${q.num ? 'decimal' : 'text'}" autocomplete="off" placeholder="Cevabını yaz" value="${a != null ? esc(a) : ''}" ${c ? 'disabled' : ''} aria-label="Cevap"></form>`;
  }
  const right = c && isRight(q, a);
  el.innerHTML = `
    <div class="qtop"><span>${esc(quiz.title)}</span><span>${i + 1} / ${qs.length}</span></div>
    <div class="qbar"><i style="width:${(i / qs.length) * 100}%"></i></div>
    <div class="qtext">${fmt(q.s)}</div>
    ${opts}
    ${c ? `<div class="feedback ${right ? 'ok' : 'no'}"><h3>${right ? 'Doğru!' : 'Yanlış'}</h3>${right ? '' : `<p>Doğru cevap: <b>${fmt(answerText(q))}</b></p>`}<div>${fmt(q.c)}</div>${repBtn(`${quiz.title} · ${i + 1}. soru`, q, answerText(q))}</div>` : ''}
    <div class="next">
      ${c ? `<button class="btn" id="go">${i + 1 < qs.length ? 'Sonraki soru' : 'Sonucu gör'}</button>`
          : `<button class="btn" id="chk" ${a == null || a === '' ? 'disabled' : ''}>Kontrol et</button>`}
    </div>`;
  el.querySelectorAll('.opt').forEach(b => b.onclick = () => {
    const j = +b.dataset.v; quiz.pick = t === 'mc' ? j : j === 0; drawQuiz();
  });
  const inp = el.querySelector('#sa');
  if (inp && !c) {
    inp.oninput = () => { quiz.pick = inp.value; el.querySelector('#chk').disabled = !inp.value.trim(); };
    el.querySelector('#sf').onsubmit = e => { e.preventDefault(); if (inp.value.trim()) check(); };
    inp.focus();
  }
  const chk = el.querySelector('#chk'); if (chk) chk.onclick = check;
  const go = el.querySelector('#go'); if (go) { go.onclick = () => { quiz.i++; quiz.checked = false; quiz.pick = null; drawQuiz(); el.scrollIntoView({ block: 'start' }); }; go.focus(); }
}
function check() {
  const q = quiz.qs[quiz.i], ok = isRight(q, quiz.pick);
  quiz.ans[quiz.i] = ok; quiz.checked = true;
  const wid = q._wid || `${quiz.id}#${quiz.i}`;
  if (ok) { activity(10); if (S.wrong[wid] && quiz.isReview) delete S.wrong[wid]; }
  else { S.wrong[wid] = { q, src: quiz.title, at: today() }; }
  save(); drawQuiz();
}
function drawResult(el) {
  const n = quiz.qs.length, k = quiz.ans.filter(Boolean).length, p = Math.round((k / n) * 100);
  if (!quiz.isReview) {
    const prev = S.tests[quiz.id];
    S.tests[quiz.id] = { best: Math.max(prev?.best || 0, p), last: p, at: today() };
    save();
  }
  const R = 64, C = 2 * Math.PI * R;
  const msg = p >= 85 ? 'Harika! Bu konuyu öğrenmişsin.' : p >= 60 ? 'İyi gidiyorsun. Yanlışlarını tekrar etmeyi unutma.' : 'Konu anlatımına ve çözümlü örneklere bir kez daha göz at, sonra tekrar dene.';
  el.innerHTML = `<div class="result">
    <svg class="ring" viewBox="0 0 150 150" role="img" aria-label="Başarı yüzde ${p}">
      <circle cx="75" cy="75" r="${R}" fill="none" stroke="var(--line)" stroke-width="14"/>
      <circle cx="75" cy="75" r="${R}" fill="none" stroke="var(--c)" stroke-width="14" stroke-linecap="round" stroke-dasharray="${C}" stroke-dashoffset="${C * (1 - p / 100)}" transform="rotate(-90 75 75)"/>
      <text x="75" y="84" text-anchor="middle" font-size="30" font-weight="700" fill="currentColor">%${p}</text>
    </svg>
    <h2>${k} doğru, ${n - k} yanlış</h2><p>${msg}</p>
    <div class="next" style="justify-content:center">
      <button class="btn ghost" id="again">Testi tekrar çöz</button>
      ${quiz.nextHref ? `<a class="btn" href="${quiz.nextHref}">${esc(quiz.nextLabel)}</a>` : ''}
    </div><div id="yeniSoru"></div></div>`;
  el.querySelector('#again').onclick = () => { quiz.qs = shuffle(quiz.qs, rng(Date.now())); quiz.i = 0; quiz.ans = []; quiz.checked = false; quiz.pick = null; drawQuiz(); };
  if (!quiz.isReview) yeniSoruLink(quiz.id, quiz.title).then(h => { const y = el.querySelector('#yeniSoru'); if (y && h) y.innerHTML = h; });
}

/* ---------- yanlışlarım ---------- */
function viewWrong() {
  navOn('yanlislar'); setColor('#e5483b');
  const items = Object.entries(S.wrong);
  $app.innerHTML = `<section class="shead" style="--c:#1d3b35;background:var(--board)"><div class="wrap"><h1>Yanlışlarım</h1>
    <div>Testlerde yanlış yaptığın sorular burada birikir. Tekrar çözüp doğru yaptığında listeden çıkar.</div></div></section>
    <div class="wrap"><div class="lesson">${items.length ? `
      <div class="next" style="justify-content:flex-start;margin:0 0 18px"><button class="btn" id="redo">${items.length} soruyu tekrar çöz</button></div>
      <div class="wrong-list">${items.map(([id, w]) => `<div class="ex"><div class="q"><small style="color:var(--soft)">${esc(w.src)}</small><div>${fmt(w.q.s)}</div>
        ${w.q.o ? `<ul class="opts-static">${w.q.o.map((o, j) => `<li><b>${LET[j]})</b> ${fmt(o)}</li>`).join('')}</ul>` : ''}</div>
        <footer><button class="btn ghost" data-open>Çözümü göster</button></footer>
        <div class="sol"><div class="ans">Cevap: ${fmt(answerText(w.q))}</div><p>${fmt(w.q.c)}</p></div></div>`).join('')}</div>`
      : '<p class="empty">Henüz yanlışın yok. Bir değerlendirme testi çözdüğünde yanlış yaptığın sorular burada görünür.</p>'}
    </div></div>`;
  bindExamples();
  const redo = document.getElementById('redo');
  if (redo) redo.onclick = () => {
    const qs = items.map(([id, w]) => ({ ...w.q, _wid: id }));
    startQuiz('tekrar', qs, 'Yanlışları tekrar', '#yanlislar', 'Yanlışlarım sayfasına dön', true);
    $app.querySelector('.lesson').innerHTML = '<div class="quiz" id="quiz"></div>';
    drawQuiz();
  };
}

/* ---------- sınavlar: LGS, İOKBS, OYSS, SBS ---------- */
let SV = null;            // sinavlar.json
let run = null;           // çalışan deneme
let timerId = null;
S.exams ||= {};
const sinavlar = async () => SV || (SV = await load('sinavlar.json'));
function rng(seed) { let s = seed >>> 0 || 1; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
function shuffle(a, r) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const hashStr = s => [...s].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7);

// Bir dersin bütün çoktan seçmeli sorularını ünite bilgisiyle toplar
async function mcPool(g, d) {
  const e = katalog.siniflar[g]?.dersler[d]; if (!e?.hazir) return [];
  const data = await load(e.dosya), out = [];
  data.uniteler.forEach(u => {
    const add = (q, yer) => { if (q.o && q.o.length === 4) out.push({ ...q, _u: u.no, _yer: yer }); };
    u.konular.forEach(k => k.test.forEach((q, i) => add(q, `${u.no}.${k.no}#${i}`)));
    u.test.forEach((q, i) => add(q, `${u.no}#${i}`));
  });
  return out;
}
const testDers = (sv, g, d) => sv.sinifFarki?.[g]?.[d] || d;

// Ünitelere yayılmış, birbiriyle çakışmayan denemeler: havuz karıştırılır, sırayla denemelere dağıtılır
async function denemeSayisi(sv, g) {
  let n = 99;
  for (const o of sv.oturumlar) for (const t of o.testler) n = Math.min(n, Math.floor((await mcPool(g, testDers(sv, g, t.ders))).length / t.adet));
  return Math.max(0, Math.min(n, 8));
}
async function denemeKur(sv, g, no, otId) {
  const n = await denemeSayisi(sv, g), o = sv.oturumlar.find(x => x.id === otId);
  const tests = [];
  for (const t of o.testler) {
    const d = testDers(sv, g, t.ders);
    const pool = shuffle(await mcPool(g, d), rng(hashStr(`${sv.id}-${g}-${d}`)));
    pool.sort((a, b) => a._u - b._u);
    const mine = pool.filter((q, i) => i % n === no - 1).slice(0, t.adet);
    tests.push({ ders: d, ad: katalog.dersler[d].ad, qs: mine.map(q => ({ ...q, _wid: `${sv.id}:g${g}-${d}#${q._yer}` })) });
  }
  return { o, tests };
}

function fmtTime(s) { s = Math.max(0, s); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; }

async function viewSinavlar() {
  navOn('sinav'); setColor('#1d3b35');
  const sv = await sinavlar(), g = S.grade;
  const cards = sv.sinavlar.map(x => {
    const ok = x.siniflar.includes(g);
    return `<a class="subj exam ${ok ? '' : 'off'}" href="${ok ? `#s-${x.id}-${g}` : `#s-${x.id}-${x.siniflar[0]}`}" style="--c:${x.renk}">
      <span class="tag ${ok ? '' : 'soon'}">${ok ? g + '. sınıf' : x.siniflar.join(', ') + '. sınıflar'}</span>
      <span class="dot">${esc(x.ad.slice(0, 1))}</span><h3>${esc(x.ad)}</h3><small>${esc(x.uzun)}</small></a>`;
  }).join('');
  $app.innerHTML = `<section class="shead" style="background:var(--board)"><div class="wrap"><h1>Sınavlar</h1>
    <div>Gerçek sınav biçiminde, süreli deneme ve yazılı provası. Optik form, net hesabı ve ders ders analiz.</div></div></section>
    <div class="wrap">
      <div class="grades" role="tablist" aria-label="Sınıf seçimi">${['5', '6', '7', '8'].map(x => `<button class="chip ${x === g ? 'on' : ''}" data-grade="${x}">${x}. sınıf</button>`).join('')}</div>
      <div class="subjects">${cards}</div>
    </div>`;
  $app.querySelectorAll('[data-grade]').forEach(b => b.onclick = () => { S.grade = b.dataset.grade; save(); viewSinavlar(); });
}

function examHead(sv, g, alt) {
  return `<section class="shead" style="--c:${sv.renk};background:${sv.renk}"><div class="wrap">
    <div class="crumb"><a href="#sinavlar">Sınavlar</a> · ${g}. sınıf</div><h1>${esc(sv.ad)}</h1><div>${esc(alt || sv.uzun)}</div></div></section>`;
}

async function viewSinav(id, g) {
  navOn('sinav');
  const sv = (await sinavlar()).sinavlar.find(x => x.id === id);
  if (!sv || !sv.siniflar.includes(g)) return notFound();
  setColor(sv.renk);
  const other = sv.siniflar.length > 1 ? `<div class="grades">${sv.siniflar.map(x => `<a class="chip ${x === g ? 'on' : ''}" href="#s-${id}-${x}">${x}. sınıf</a>`).join('')}</div>` : '';
  let body = '';
  if (sv.tur === 'test') {
    const n = await denemeSayisi(sv, g);
    const fmtTbl = sv.oturumlar.map(o => `<tr><td>${esc(o.ad)}</td><td>${o.testler.map(t => `${esc(katalog.dersler[testDers(sv, g, t.ders)].ad)} ${t.adet}`).join(', ')}</td><td>${o.sure} dk</td></tr>`).join('');
    const rows = [];
    for (let i = 1; i <= n; i++) {
      rows.push(`<div class="unit"><header><span class="no">${i}</span><div><b>${esc(sv.ad)} Deneme ${i}</b><small>Ortaokullular soru bankasından, ünitelere dağıtılmış</small></div></header>
        <ul class="klist">${sv.oturumlar.map(o => { const r = S.exams[`${id}-${g}-${i}-${o.id}`];
          return `<li><a href="#s-${id}-${g}-d${i}-${o.id}"><span class="ic ${r ? 'done' : ''}">${r ? '✓' : '▶'}</span><span>${esc(o.ad)} · ${o.testler.reduce((a, t) => a + t.adet, 0)} soru · ${o.sure} dk</span><span class="st ${r ? 'done' : ''}">${r ? 'Net: ' + r.net : ''}</span></a></li>`; }).join('')}</ul></div>`);
    }
    body = `<div class="box key">${esc(sv.bilgi)}</div>
      <table class="t"><tr><th>Oturum</th><th>Testler (soru sayısı)</th><th>Süre</th></tr>${fmtTbl}</table>
      <p class="prog-note">Net = Doğru − Yanlış ÷ ${sv.ceza}. Boş bırakılan soru puanı düşürmez.</p>
      <h2>Denemeler</h2>${rows.join('') || '<p class="empty">Bu sınıf için deneme hazırlanıyor.</p>'}
      ${await ynListe(sv, g)}
      ${await cikmisListe(sv, g)}`;
  } else if (sv.tur === 'yazili') {
    const dersler = sv.dersler.filter(d => !(sv.haric?.[g] || []).includes(d) && katalog.siniflar[g].dersler[d]?.hazir);
    body = `<div class="box key">${esc(sv.bilgi)}</div>
      <p>Her ders için dönemin iki ortak yazılısına prova yap. Kapsam, MEB yıllık planındaki ünite sırasına göre belirlendi. Açık uçlu sorularda cevabını yazdıktan sonra cevap anahtarıyla karşılaştırıp kendi puanını ver; kısa cevaplı sorular otomatik değerlendirilir.</p>
      ${dersler.map(d => `<div class="unit"><header><span class="no" style="background:${katalog.dersler[d].renk}">${esc(katalog.dersler[d].ad.slice(0, 1))}</span><div><b>${esc(katalog.dersler[d].ad)}</b></div></header>
        <ul class="klist">${YAZILI.map(y => { const r = S.exams[`oyss-${g}-${d}-${y.id}`];
          return `<li><a href="#s-oyss-${g}-y-${d}-${y.id}"><span class="ic ${r ? 'done' : ''}">${r ? '✓' : '✎'}</span><span>${y.ad}</span><span class="st ${r ? 'done' : ''}">${r ? r.puan + ' puan' : ''}</span></a></li>`; }).join('')}</ul></div>`).join('')}`;
  } else {
    const liste = await cikmisListe(sv, g);
    body = `<div class="box key">${esc(sv.bilgi)}</div>
      <p>SBS eski öğretim programına göre hazırlanmıştı; bazı konular bugünkü programda farklı sınıflarda ya da hiç yer almıyor. Yine de soru tarzını görmek ve tekrar yapmak için iyi bir kaynaktır.</p>
      ${liste || `<p class="empty">MEB'in sitesinde hâlâ erişilebilen ${g}. sınıf SBS kitapçığı bulunamadı. 7. ve 8. sınıf 2011 SBS kitapçıklarına bakabilirsin.</p>`}`;
  }
  $app.innerHTML = examHead(sv, g) + `<div class="wrap"><div class="units">${other}${body}</div></div>`;
}

/* ----- süreli deneme ----- */
async function startDeneme(id, g, no, otId) {
  const sv = (await sinavlar()).sinavlar.find(x => x.id === id);
  if (!sv || sv.tur !== 'test' || !sv.siniflar.includes(g)) return notFound();
  const { o, tests } = await denemeKur(sv, g, no, otId);
  if (!o || !tests.length || tests.some(t => !t.qs.length)) return notFound();
  const qs = []; tests.forEach((t, ti) => t.qs.forEach(q => qs.push({ ...q, _t: ti })));
  run = { key: `${id}-${g}-${no}-${otId}`, sv, g, no, o, tests, qs, ans: Array(qs.length).fill(null), i: 0, end: Date.now() + o.sure * 60000, start: Date.now(), done: false,
    title: `${sv.ad} Deneme ${no} · ${o.ad}`, again: () => startDeneme(id, g, no, otId) };
  drawRun();
}
function drawRun() {
  navOn(run.nav || 'sinav'); setColor(run.sv.renk);
  if (location.search === '?test') window.__run = run; // yalnızca otomatik denetim için
  clearInterval(timerId);
  const { qs, i, ans, tests } = run, q = qs[i], t = tests[q._t];
  $app.innerHTML = `<div class="runbar" style="--c:${run.sv.renk}"><div class="wrap">
      <b>${esc(run.title)}</b>
      <span class="clock" id="clock" aria-live="off">${fmtTime(Math.round((run.end - Date.now()) / 1000))}</span>
      <button class="btn" id="finish">Sınavı bitir</button></div></div>
    <div class="wrap"><div class="quiz">
      <div class="qtop"><span>${esc(t.ad)}</span><span>Soru ${i + 1} / ${qs.length}</span></div>
      <div class="qtext">${fmt(q.s)}</div>
      <div class="opts">${q.o.map((o, j) => `<button class="opt ${ans[i] === j ? 'sel' : ''}" data-v="${j}"><span class="L">${LET[j]}</span><span>${fmt(o)}</span></button>`).join('')}</div>
      <div class="next" style="justify-content:space-between">
        <button class="btn ghost" id="prev" ${i ? '' : 'disabled'}>Önceki</button>
        ${ans[i] != null ? '<button class="btn ghost" id="clear">İşareti kaldır</button>' : ''}
        <button class="btn" id="nxt">${i + 1 < qs.length ? 'Sonraki' : 'Optik forma bak'}</button>
      </div>
      ${run.not ? `<p class="prog-note">${run.not}</p>` : ''}
      <h3 class="optik-h">Optik form</h3>
      <div class="optik">${tests.map((tt, ti) => `<div><small>${esc(tt.ad)}</small><div class="cells">${qs.map((x, k) => x._t === ti ? `<button class="cell ${k === i ? 'cur' : ''} ${ans[k] != null ? 'on' : ''}" data-k="${k}" aria-label="Soru ${k + 1}">${ans[k] != null ? LET[ans[k]] : k + 1}</button>` : '').join('')}</div></div>`).join('')}</div>
    </div></div>`;
  const go = k => { run.i = Math.max(0, Math.min(qs.length - 1, k)); drawRun(); window.scrollTo(0, 0); };
  $app.querySelectorAll('.opt').forEach(b => b.onclick = () => { run.ans[i] = +b.dataset.v; drawRun(); });
  $app.querySelectorAll('.cell').forEach(b => b.onclick = () => go(+b.dataset.k));
  document.getElementById('prev').onclick = () => go(i - 1);
  document.getElementById('nxt').onclick = () => i + 1 < qs.length ? go(i + 1) : document.querySelector('.optik').scrollIntoView({ behavior: 'smooth' });
  const cl = document.getElementById('clear'); if (cl) cl.onclick = () => { run.ans[i] = null; drawRun(); };
  const fin = document.getElementById('finish');
  fin.onclick = () => {
    const bos = run.ans.filter(a => a == null).length;
    if (fin.dataset.sure || !bos) return finishRun();
    fin.dataset.sure = 1; fin.textContent = `${bos} boş soru var. Yine de bitir`;
  };
  const tick = () => {
    const left = Math.round((run.end - Date.now()) / 1000), c = document.getElementById('clock');
    if (c) { c.textContent = fmtTime(left); c.classList.toggle('low', left < 300); }
    if (left <= 0) finishRun();
  };
  timerId = setInterval(tick, 1000);
}
function finishRun() {
  clearInterval(timerId);
  const { qs, ans, tests, sv } = run;
  const rows = tests.map((t, ti) => {
    let D = 0, Y = 0, B = 0;
    qs.forEach((q, k) => { if (q._t !== ti) return; if (ans[k] == null) B++; else if (ans[k] === q.d) D++; else Y++; });
    return { ad: dersKisa(t.ders, t.ad), n: t.qs.length, D, Y, B, net: +(D - Y / sv.ceza).toFixed(2) };
  });
  const net = +rows.reduce((a, r) => a + r.net, 0).toFixed(2), n = qs.length;
  qs.forEach((q, k) => {
    if (ans[k] === q.d) { if (S.wrong[q._wid]) delete S.wrong[q._wid]; }
    else S.wrong[q._wid] = { q: (({ _t, _u, _yer, _wid, ...r }) => r)(q), src: `${run.title} · ${tests[q._t].ad}`, at: today() };
  });
  const prev = S.exams[run.key];
  S.exams[run.key] = { net: prev ? Math.max(prev.net, net) : net, last: net, at: today() };
  activity(rows.reduce((a, r) => a + r.D, 0) * 2);
  run.done = true; run.rows = rows; run.net = net; run.sure = Math.round((Date.now() - run.start) / 1000);
  drawRunResult();
}
function drawRunResult() {
  const { rows, net, qs, ans, sv, g, tests } = run, n = qs.length;
  const p = Math.round(Math.max(0, net) / n * 100);
  $app.innerHTML = (run.head ? run.head(`${run.title} sonucu`) : examHead(sv, g, `${run.title} sonucu`)) + `<div class="wrap"><div class="lesson">
    ${sv.ceza === Infinity ? (() => { const r0 = rows[0], ks = KADEME.findIndex(x => x[0] === run.o.id), sonraki = KADEME[ks + 1];
      const yorum = p >= 80 ? (sonraki ? `Harika! Bu kademeyi geçtin; şimdi <b>${sonraki[1]}</b> kademeyi dene.` : 'Harika! En zor kademeyi de başardın.') : p >= 50 ? 'İyi gidiyorsun. Yanlışlarının açıklamalarını oku, sonra bu kademeyi yeniden çöz.' : 'Konu anlatımına dönüp tekrar et, açıklamaları okuduktan sonra yeniden dene.';
      return `<div class="result"><h2>${r0.D} doğru · ${r0.Y} yanlış · ${r0.B} boş</h2><p>${n} sorudan %${p} başarı · Süre: ${fmtTime(run.sure)}</p><p>${yorum}</p></div>`; })()
    : `<div class="result"><h2>Toplam net: ${net} / ${n}</h2><p>Başarı yüzdesi (nete göre): %${p} · Süre: ${fmtTime(run.sure)}</p></div>`}
    <table class="t"><tr><th>Test</th><th>Soru</th><th>Doğru</th><th>Yanlış</th><th>Boş</th><th>Net</th></tr>
      ${rows.map(r => `<tr><td>${esc(r.ad)}</td><td>${r.n}</td><td>${r.D}</td><td>${r.Y}</td><td>${r.B}</td><td><b>${r.net}</b></td></tr>`).join('')}</table>
    <p class="prog-note">Yanlış ve boş bıraktığın sorular Yanlışlarım sayfasına eklendi.</p>
    <div class="next" style="justify-content:flex-start"><a class="btn" href="${run.back || `#s-${sv.id}-${g}`}">${run.backAd || (run.back ? 'Konulara dön' : 'Sınava dön')}</a><button class="btn ghost" id="again">${run.againAd || (run.back ? 'Yeni sorular' : 'Yeniden çöz')}</button></div>
    ${run.not ? `<p class="prog-note">${run.not}</p>` : ''}
    <h2>Soru soru çözümler</h2>
    ${qs.map((q, k) => { const ok = ans[k] === q.d; return `<div class="ex ${ok ? '' : 'bad'}"><div class="q"><span class="n">${k + 1}. ${esc(tests[q._t].ad)} · ${ans[k] == null ? 'Boş' : ok ? 'Doğru' : 'Yanlış (' + LET[ans[k]] + ')'}</span>${fmt(q.s)}
      <ul class="opts-static">${q.o.map((o, j) => `<li class="${j === q.d ? 'right' : ''}"><b>${LET[j]})</b> ${fmt(o)}</li>`).join('')}</ul></div>
      <footer><button class="btn ghost" data-open>Çözümü göster</button>${repBtn(`${run.title} · ${k + 1}. soru`, q, answerText(q))}</footer><div class="sol"><div class="ans">Cevap: ${LET[q.d]}</div><p>${fmt(q.c)}</p></div></div>`; }).join('')}
  </div></div>`;
  bindExamples();
  document.getElementById('again').onclick = () => run.again();
  window.scrollTo(0, 0);
}

/* ----- özgün yeni nesil soru setleri ----- */
let ynData = null;
async function yeninesil() { return ynData ||= await load('yeninesil.json'); }
async function ynSetler(id, g) {
  return (await yeninesil()).setler.filter(s => s.sinif === g && (s.sinav === id || (id === 'iokbs' && g === '8' && s.sinav === 'lgs' && ['tr', 'mat', 'fen', 'ink'].includes(s.ders))));
}
async function ynListe(sv, g) {
  const L = await ynSetler(sv.id, g);
  if (!L.length) return '';
  return `<h2>Yeni nesil soru setleri</h2>
    <p>Tablo, grafik, paragraf ve akıl yürütmeye dayalı, ${esc(sv.ad)} tarzında özgün sorular. Her soru çözümlüdür.</p>
    <div class="unit"><ul class="klist">${L.map(s => { const r = S.exams[`yn-${s.sinav}-${g}-${s.ders}`];
      return `<li><a href="#y-${s.sinav}-${g}-${s.ders}"><span class="ic ${r ? 'done' : ''}">${r ? '✓' : '★'}</span><span>${esc(katalog.dersler[s.ders].ad)} · ${s.qs.length} soru · ${s.qs.length * 2} dk</span><span class="st ${r ? 'done' : ''}">${r ? 'Net: ' + r.net : ''}</span></a></li>`; }).join('')}</ul></div>`;
}
async function startYeni(sinav, g, d) {
  const sv = (await sinavlar()).sinavlar.find(x => x.id === sinav);
  const set = (await yeninesil()).setler.find(s => s.sinav === sinav && s.sinif === g && s.ders === d);
  if (!sv || !set) return notFound();
  const ad = katalog.dersler[d].ad;
  const qs = set.qs.map((q, i) => ({ ...q, _t: 0, _wid: `yn:${sinav}-${g}-${d}#${i}` }));
  const o = { id: 'yn', ad, sure: qs.length * 2 };
  run = { key: `yn-${sinav}-${g}-${d}`, sv, g, no: 0, o, tests: [{ ders: d, ad, qs }], qs, ans: Array(qs.length).fill(null), i: 0,
    end: Date.now() + o.sure * 60000, start: Date.now(), done: false, title: `Yeni nesil · ${ad}`, again: () => startYeni(sinav, g, d) };
  drawRun();
}


/* ----- ek soru havuzları: açık lisanslı (Matematik.ai, CC BY 4.0) ve Ortaokullular özgün ----- */
const HAV_NOT = `Kaynak: <a href="https://matematik.ai/" target="_blank" rel="noopener">Matematik.ai</a> (ZONTROY Yazılım A.Ş.) açık veri setleri, <a href="https://creativecommons.org/licenses/by/4.0/deed.tr" target="_blank" rel="noopener">CC BY 4.0</a>. Görselsiz, çözümlü sorular seçildi; biçim dönüştürüldü. Bu sorular Ortaokullular tarafından yazılmadı; içerik yapay zekâ destekli üretilmiş olabilir, hata görürsen kitabınla karşılaştır.`;
const HAV = {
  h: { dir: 'acik', ad: 'Ek soru havuzu', alt: 'açık kaynak', not: HAV_NOT, ic: '+' },
  o: { dir: 'ozgun', ad: 'Özgün soru havuzu', alt: 'Ortaokullular', ic: '∞',
    not: 'Bu sorular Ortaokullular için yazıldı. Matematikte sayılar her denemede değişir ve cevaplar program tarafından hesaplanır; öteki derslerde sorular, ders bilgilerinden kurulan tablolardan üretilir.' }
};
const havIdx = {};
async function havuzIdx(src) { return havIdx[src] ||= await load(`${HAV[src].dir}/index.json`).catch(() => ({ dersler: [] })); }
function havHead(src, g, d, alt) {
  const m = katalog.dersler[d];
  return `<section class="shead"><div class="wrap"><div class="crumb"><a href="#g${g}-${d}">${esc(m.ad)}</a> · ${g}. sınıf</div><h1>${HAV[src].ad}</h1><div>${esc(alt)}</div></div></section>`;
}
async function havuzLink(g, d) {
  let li = '';
  for (const src of ['o', 'h']) {
    const x = (await havuzIdx(src)).dersler.find(e => e.sinif === g && e.ders === d);
    if (x) li += `<li class="end"><a href="#${src}-${g}-${d}"><span class="ic">${HAV[src].ic}</span><span>${HAV[src].ad} (${HAV[src].alt}, ${x.soru} soru)</span><span class="st">${x.konular.length} konu</span></a></li>`;
  }
  return li ? `<div class="unit"><ul class="klist">${li}</ul></div>` : '';
}
// Konu testinin sonunda: aynı konunun özgün/ek havuzundan her seferinde yeni 10 soru.
async function yeniSoruLink(id, title) {
  const m = /^g(\d)-([a-z]+)-u(\d+)-k(\d+)/.exec(id); if (!m) return '';
  const [, g, d, un] = m, ad = title.replace(/ · Değerlendirme$/, '');
  let out = '';
  for (const src of ['o', 'h']) {
    const x = (await havuzIdx(src).catch(() => ({ dersler: [] }))).dersler.find(e => e.sinif === g && e.ders === d);
    if (!x) continue;
    let i = x.konular.findIndex(([a]) => trLower(a) === trLower(ad));
    if (i < 0) i = x.konular.findIndex(([a]) => a.startsWith(`${un}. `));
    const href = i < 0 ? `#${src}-${g}-${d}` : `#${src}-${g}-${d}-${i}`;
    out += `<a class="btn ghost" href="${href}">${src === 'o' ? '∞ Yeni sorular çöz' : '+ Ek sorular çöz'}${i < 0 ? ' (karışık)' : ''}</a>`;
  }
  return out ? `<p class="prog-note" style="margin-top:14px">Bu konuda pratiğe devam et; her seferinde farklı sorular gelir.</p><div class="next" style="justify-content:center;flex-wrap:wrap">${out}</div>` : '';
}
async function viewHavuz(src, g, d) {
  navOn('ana');
  const x = (await havuzIdx(src)).dersler.find(e => e.sinif === g && e.ders === d), m = katalog.dersler[d];
  if (!x || !m) return notFound();
  setColor(m.renk);
  const k_ = S.exams[`${src}-${g}-${d}-k`];
  $app.innerHTML = havHead(src, g, d, `${m.ad} · ${x.soru} çözümlü soru · ${HAV[src].alt}`) + `<div class="wrap"><div class="units">
    <div class="box key">Konu anlatımı ve testlerden sonra fazladan pratik için. Her seferinde konudan rastgele 10 soru gelir; yanlışların Yanlışlarım sayfasına eklenir.</div>
    <div class="unit"><ul class="klist">
      <li class="end"><a href="#${src}-${g}-${d}-k"><span class="ic">★</span><span>Karışık 10 soru (tüm konular)</span><span class="st">${k_ ? 'Net: ' + k_.net : ''}</span></a></li>
      ${x.konular.map(([ad, n], i) => { const r = S.exams[`${src}-${g}-${d}-${i}`];
        return `<li><a href="#${src}-${g}-${d}-${i}"><span class="ic ${r ? 'done' : ''}">${r ? '✓' : i + 1}</span><span>${esc(ad)}</span><span class="st ${r ? 'done' : ''}">${r ? 'Net: ' + r.net : n + ' soru'}</span></a></li>`; }).join('')}
    </ul></div>
    <p class="prog-note">${HAV[src].not}${src === 'o' && x.uretim ? ` Sorular her hafta yeniden üretilir; bu haftanın soruları ${esc(x.uretim)} tarihinde hazırlandı.` : ''}</p></div></div>`;
}
async function startHavuz(src, g, d, ki) {
  const x = (await havuzIdx(src)).dersler.find(e => e.sinif === g && e.ders === d), m = katalog.dersler[d];
  if (!x || !m || (ki !== 'k' && !x.konular[+ki])) return notFound();
  const data = await load(`${HAV[src].dir}/g${g}-${d}.json`);
  const hepsi = data.konular.flatMap((k, i) => k.qs.map((q, j) => ({ ...q, _k: i, _j: j })));
  const havuz = ki === 'k' ? hepsi : hepsi.filter(q => q._k === +ki);
  const qs = shuffle(havuz, rng(Date.now())).slice(0, 10).map(({ u, _k, _j, ...q }) => ({ ...q, _t: 0, _wid: `${src}:${g}-${d}-${_k}-${_j}` }));
  const ad = ki === 'k' ? 'Karışık' : data.konular[+ki].ad;
  const o = { id: src, ad, sure: qs.length * 2 };
  run = { key: `${src}-${g}-${d}-${ki}`, sv: { id: src, ad: HAV[src].ad, renk: m.renk, ceza: 3 }, g, no: 0, o, tests: [{ ders: d, ad: m.ad, qs }], qs,
    ans: Array(qs.length).fill(null), i: 0, end: Date.now() + o.sure * 60000, start: Date.now(), done: false, title: `${src === 'o' ? 'Özgün' : 'Ek'} sorular · ${ad}`,
    again: () => startHavuz(src, g, d, ki), back: `#${src}-${g}-${d}`, not: HAV[src].not, head: alt => havHead(src, g, d, alt) };
  drawRun();
}

/* ----- MEB çıkmış soru kitapçıkları (optik form ile) ----- */
let cikmisData = null, cik = null;
async function cikmis() { return cikmisData ||= await load('cikmis.json'); }
const KISA = { ink: 'İnkılap Tarihi', din: 'Din Kültürü', ing: 'İngilizce' };
const dersKisa = (d, ad) => KISA[d] || ad;
const OTURUM_AD = { sozel: 'Sözel bölüm', sayisal: 'Sayısal bölüm', tek: 'Tek oturum' };
function cikDersAd(k, d) { if (k.sinav === 'sbs' && d === 'fen') return 'Fen ve Teknoloji'; return k.sinav === 'iokbs' && k.sinif === '8' && d === 'sos' ? 'Sosyal Bilimler' : katalog.dersler[d].ad; }
async function cikmisListe(sv, g) {
  const L = (await cikmis()).kitapciklar.filter(k => k.sinav === sv.id && k.sinif === g);
  if (!L.length) return '';
  const yillar = [...new Set(L.map(k => k.yil))];
  return `<h2>Çıkmış sorular (MEB resmî kitapçıkları)</h2>
    <p>Kitapçık MEB'in sitesinden açılır; cevaplarını burada optik forma işaretlersin, uygulama MEB cevap anahtarıyla netini hesaplar ve yanlışlarını gösterir.</p>
    ${yillar.map(y => `<div class="unit"><header><span class="no" style="background:${sv.renk}">${String(y).slice(2)}</span><div><b>${y} ${esc(sv.ad)}</b><small>${g}. sınıf · A kitapçığı</small></div></header>
      <ul class="klist">${L.filter(k => k.yil === y).map(k => { const r = S.exams['c-' + k.id], n = k.testler.reduce((a, t) => a + t.anahtar.length, 0);
        return `<li><a href="#c-${k.id}"><span class="ic ${r ? 'done' : ''}">${r ? '✓' : '▶'}</span><span>${OTURUM_AD[k.oturum]} · ${n} soru · ${k.sure} dk</span><span class="st ${r ? 'done' : ''}">${r ? 'Net: ' + r.net : ''}</span></a></li>`; }).join('')}</ul></div>`).join('')}
    <p class="prog-note">Kaynak: MEB Ölçme, Değerlendirme ve Sınav Hizmetleri Genel Müdürlüğü. Kitapçıkların her hakkı MEB'e aittir; uygulamada soru metni kopyalanmaz, yalnızca MEB'in yayımladığı adrese bağlantı verilir.</p>`;
}
async function viewCikmis(id) {
  navOn('sinav');
  if (!ortData) ortData = await load('ortalama.json').catch(() => ({}));
  const k = (await cikmis()).kitapciklar.find(x => x.id === id);
  if (!k) return notFound();
  const sv = (await sinavlar()).sinavlar.find(x => x.id === k.sinav);
  setColor(sv.renk);
  if (!cik || cik.id !== id) cik = { id, k, sv, ans: k.testler.map(t => Array(t.anahtar.length).fill(null)), end: null, start: null, done: false };
  drawCikmis();
}
function drawCikmis() {
  const { k, sv, ans, done } = cik;
  clearInterval(timerId);
  const n = k.testler.reduce((a, t) => a + t.anahtar.length, 0), isaret = ans.flat().filter(a => a != null).length;
  const bar = cik.end && !done ? `<div class="runbar" style="--c:${sv.renk}"><div class="wrap"><b>${k.yil} ${esc(sv.ad)} · ${OTURUM_AD[k.oturum]}</b>
      <span class="clock" id="clock">${fmtTime(Math.round((cik.end - Date.now()) / 1000))}</span><button class="btn" id="finish">Sınavı bitir</button></div></div>` : '';
  const res = done ? cik.rows : null;
  $app.innerHTML = bar + (cik.end && !done ? '' : examHead(sv, k.sinif, `${k.yil} · ${OTURUM_AD[k.oturum]} · resmî kitapçık`)) + `<div class="wrap"><div class="lesson">
    ${done ? `<div class="result"><h2>Toplam net: ${cik.net} / ${n}</h2><p>Başarı yüzdesi (nete göre): %${Math.round(Math.max(0, cik.net) / n * 100)}${cik.sure ? ' · Süre: ' + fmtTime(cik.sure) : ''}</p></div>
      <table class="t"><tr><th>Test</th><th>Soru</th><th>Doğru</th><th>Yanlış</th><th>Boş</th><th>Net</th></tr>
      ${res.map(r => `<tr><td>${esc(r.ad)}</td><td>${r.n}</td><td>${r.D}</td><td>${r.Y}</td><td>${r.B}</td><td><b>${r.net}</b></td></tr>`).join('')}</table>
      ${cik.ort ? `<h3>Türkiye ortalamasıyla karşılaştır</h3><table class="t"><tr><th>Test</th><th>Senin doğrun</th><th>Türkiye ort. doğru${cik.ort.yaklasik ? ' (≈)' : ''}</th></tr>
        ${k.testler.map((t, ti) => cik.ort.dogru[t.ders] == null ? '' : `<tr><td>${esc(res[ti].ad)}</td><td>${res[ti].D}</td><td>${String(cik.ort.dogru[t.ders]).replace('.', ',')}</td></tr>`).join('')}</table>
        <p class="prog-note">Sınava giren tüm öğrencilerin test başına doğru cevap ortalaması${cik.ort.yaklasik ? '; bu yıl için raporda verilen ortalama güçlük × soru sayısıyla hesaplandı' : ''}. Kaynak: MEB ODSGM merkezî sınav raporları, <a href="${esc(cik.ortKaynak.url)}" target="_blank" rel="noopener">Lemma Akademi veri seti</a> (CC BY 4.0).</p>` : ''}
      <p class="prog-note">Yeşil: doğru cevap. Kırmızı: senin yanlış işaretin. Kitapçıkta bu soruları yeniden çözmeyi dene.</p>` : `
      <div class="box key"><b>Nasıl çözülür?</b> 1) Kitapçığı MEB'in sitesinden aç. 2) İstersen süreyi başlat (${k.sure} dk). 3) Cevaplarını aşağıdaki optik forma işaretle. 4) "Sınavı bitir" ile netini gör. Net = Doğru − Yanlış ÷ ${sv.ceza}.</div>
      <div class="next" style="justify-content:flex-start;flex-wrap:wrap">
        <a class="btn" href="${esc(k.url)}" target="_blank" rel="noopener">Kitapçığı aç (MEB, PDF)</a>
        ${cik.end ? '' : `<button class="btn ghost" id="timer">Süreyi başlat (${k.sure} dk)</button>`}
        <a class="btn ghost" href="${esc(k.sayfa)}" target="_blank" rel="noopener">MEB duyurusu</a>
      </div>`}
    <h2>Optik form <small class="prog-note">${isaret}/${n} işaretli</small></h2>
    <div class="oform">${k.testler.map((t, ti) => `<section><h3>${esc(cikDersAd(k, t.ders))} <small>${t.anahtar.length} soru</small></h3><ol class="orows">
      ${[...t.anahtar].map((dog, qi) => { const a = ans[ti][qi];
        return `<li><span class="no">${qi + 1}</span>${'ABCD'.split('').map(L => {
          const cls = done ? (L === dog ? 'right' : L === a ? 'wrong' : '') : (L === a ? 'on' : '');
          return `<button class="bub ${cls}" data-t="${ti}" data-q="${qi}" data-v="${L}" ${done ? 'disabled' : ''} aria-label="${qi + 1}. soru ${L}">${L}</button>`; }).join('')}</li>`; }).join('')}
    </ol></section>`).join('')}</div>
    <div class="next" style="justify-content:flex-start">${done ? `<a class="btn" href="#s-${sv.id}-${k.sinif}">Sınava dön</a><button class="btn ghost" id="again">Yeniden çöz</button>`
      : `<button class="btn" id="finish2">Sınavı bitir</button>`}</div>
  </div></div>`;
  if (location.search === '?test') window.__cik = cik;
  $app.querySelectorAll('.bub:not([disabled])').forEach(b => b.onclick = () => {
    const t = +b.dataset.t, q = +b.dataset.q; cik.ans[t][q] = cik.ans[t][q] === b.dataset.v ? null : b.dataset.v;
    const row = b.parentElement; row.querySelectorAll('.bub').forEach(x => x.classList.toggle('on', x.dataset.v === cik.ans[t][q]));
    const h = $app.querySelector('.oform').previousElementSibling.querySelector('small'); if (h) h.textContent = `${cik.ans.flat().filter(a => a != null).length}/${n} işaretli`;
  });
  const tm = document.getElementById('timer'); if (tm) tm.onclick = () => { cik.start = Date.now(); cik.end = Date.now() + k.sure * 60000; drawCikmis(); };
  const ag = document.getElementById('again'); if (ag) ag.onclick = () => { cik = null; viewCikmis(k.id); };
  ['finish', 'finish2'].forEach(fid => { const f = document.getElementById(fid); if (!f) return;
    f.onclick = () => { const bos = cik.ans.flat().filter(a => a == null).length;
      if (f.dataset.sure || !bos) return finishCikmis(); f.dataset.sure = 1; f.textContent = `${bos} boş soru var. Yine de bitir`; }; });
  if (cik.end && !done) timerId = setInterval(() => {
    const left = Math.round((cik.end - Date.now()) / 1000), c = document.getElementById('clock');
    if (c) { c.textContent = fmtTime(left); c.classList.toggle('low', left < 300); }
    if (left <= 0) finishCikmis();
  }, 1000);
}
let ortData = null;
function finishCikmis() {
  clearInterval(timerId);
  const { k, sv, ans } = cik;
  cik.rows = k.testler.map((t, ti) => { let D = 0, Y = 0, B = 0;
    [...t.anahtar].forEach((dog, qi) => { const a = ans[ti][qi]; if (a == null) B++; else if (a === dog) D++; else Y++; });
    return { ad: dersKisa(t.ders, cikDersAd(k, t.ders)), n: t.anahtar.length, D, Y, B, net: +(D - Y / sv.ceza).toFixed(2) }; });
  cik.net = +cik.rows.reduce((a, r) => a + r.net, 0).toFixed(2);
  cik.sure = cik.start ? Math.round((Date.now() - cik.start) / 1000) : 0;
  if (k.sinav === 'lgs') { const O = ortData || {}; cik.ort = O.lgs?.[k.yil]; cik.ortKaynak = O; }
  const prev = S.exams['c-' + k.id];
  S.exams['c-' + k.id] = { net: prev ? Math.max(prev.net, cik.net) : cik.net, last: cik.net, at: today() };
  activity(cik.rows.reduce((a, r) => a + r.D, 0));
  cik.done = true; drawCikmis(); window.scrollTo(0, 0);
}

/* ----- OYSS yazılı provası ----- */
const YAZILI = [
  { id: '1-1', ad: '1. dönem 1. ortak yazılı', a: 0, b: 0.25 },
  { id: '1-2', ad: '1. dönem 2. ortak yazılı', a: 0, b: 0.5 },
  { id: '2-1', ad: '2. dönem 1. ortak yazılı', a: 0.5, b: 0.75 },
  { id: '2-2', ad: '2. dönem 2. ortak yazılı', a: 0.5, b: 1 }
];
async function yaziliKur(g, d, yid) {
  const y = YAZILI.find(x => x.id === yid), e = katalog.siniflar[g]?.dersler[d];
  if (!y || !e?.hazir) return null;
  const data = await load(e.dosya), top = data.uniteler.reduce((a, u) => a + u.saat, 0);
  let acc = 0; const units = [];
  data.uniteler.forEach(u => { const st = acc / top; acc += u.saat; if (st >= y.a - 1e-9 && st < y.b - 1e-9) units.push(u); });
  const r = rng(hashStr(`oyss-${g}-${d}-${yid}`));
  const acik = [], kisa = [], dyq = [];
  units.forEach(u => {
    const exs = [...u.konular.flatMap(k => k.ornekler.map((x, i) => ({ ...x, _yer: `${u.no}.${k.no}#o${i}` }))), ...u.ornekler.map((x, i) => ({ ...x, _yer: `${u.no}#o${i}` }))];
    acik.push(...exs.filter(x => !x.o));
    const qs = [...u.konular.flatMap(k => k.test.map((q, i) => ({ ...q, _yer: `${u.no}.${k.no}#${i}` }))), ...u.test.map((q, i) => ({ ...q, _yer: `${u.no}#${i}` }))];
    kisa.push(...qs.filter(q => !q.o && q.dy === undefined));
    dyq.push(...qs.filter(q => q.dy !== undefined).map(q => ({ ...q, dy: undefined, s: `Doğru mu, yanlış mı? ${q.s}`, d: [q.dy ? 'doğru' : 'yanlış', q.dy ? 'd' : 'y'] })));
  });
  const A = shuffle(acik, r).slice(0, 5);
  let K = shuffle(kisa, r).slice(0, 10 - A.length);
  if (K.length + A.length < 10) K = [...K, ...shuffle(dyq, r).slice(0, 10 - A.length - K.length)];
  const items = [...K.map(q => ({ tip: 'kisa', q })), ...A.map(x => ({ tip: 'acik', q: x }))];
  return { y, units, items };
}
async function viewYazili(g, d, yid) {
  navOn('sinav');
  const sv = (await sinavlar()).sinavlar.find(x => x.id === 'oyss');
  if (!sv.siniflar.includes(g) || (sv.haric?.[g] || []).includes(d)) return notFound();
  const P = await yaziliKur(g, d, yid);
  if (!P || !P.items.length) return notFound();
  setColor(sv.renk);
  const puan = 100 / P.items.length;
  const st = { val: {}, self: {}, shown: {} };
  const draw = () => {
    $app.innerHTML = examHead(sv, g, `${katalog.dersler[d].ad} · ${P.y.ad} provası`) + `<div class="wrap"><div class="lesson">
      <div class="outcomes"><b>Kapsam:</b> ${P.units.map(u => `${u.no}. ${esc(u.ad)}`).join(' · ')}</div>
      <p>${P.items.length} soru, her biri ${Math.round(puan * 10) / 10} puan. Önce bütün soruları cevapla, sonra "Kâğıdı değerlendir" düğmesine bas.</p>
      ${P.items.map((it, k) => `<div class="ex ${st.shown[k] ? 'open' : ''}"><div class="q"><span class="n">${k + 1}. soru (${it.tip === 'acik' ? 'açık uçlu' : 'kısa cevaplı'})</span>${fmt(it.q.s)}</div>
        ${it.tip === 'acik'
          ? `<textarea class="yaz" data-k="${k}" rows="4" placeholder="Çözümünü ve cevabını yaz">${esc(st.val[k] || '')}</textarea>`
          : `<input class="yaz" data-k="${k}" value="${esc(st.val[k] || '')}" placeholder="Cevabın" autocomplete="off">`}
        ${st.checked ? (it.tip === 'acik'
          ? `<div class="sol" style="display:block"><b>Cevap anahtarı</b><ol>${it.q.adim.map(a => `<li>${fmt(a)}</li>`).join('')}</ol><div class="ans">Cevap: ${fmt(it.q.cevap)}</div>${repBtn(`${P.y.ad} provası · ${k + 1}. soru`, it.q, it.q.cevap)}
              <div class="selfs">Kendini puanla: ${[[1, 'Tam'], [0.5, 'Kısmen'], [0, 'Yanlış/boş']].map(([v, l]) => `<button class="chip ${st.self[k] === v ? 'on' : ''}" data-self="${k}" data-v="${v}">${l}</button>`).join('')}</div></div>`
          : `<div class="feedback ${isRight(it.q, st.val[k] || '') ? 'ok' : 'no'}"><h3>${isRight(it.q, st.val[k] || '') ? 'Doğru' : 'Yanlış'}</h3><p>Cevap: <b>${fmt(answerText(it.q))}</b></p><div>${fmt(it.q.c)}</div>${repBtn(`${P.y.ad} provası · ${k + 1}. soru`, it.q, answerText(it.q))}</div>`) : ''}
      </div>`).join('')}
      <div class="next">${st.checked ? `<div id="total"></div>` : '<button class="btn" id="eval">Kâğıdı değerlendir</button>'}</div>
    </div></div>`;
    $app.querySelectorAll('.yaz').forEach(x => x.oninput = () => { st.val[x.dataset.k] = x.value; });
    const ev = document.getElementById('eval'); if (ev) ev.onclick = () => { st.checked = true; draw(); score(); };
    $app.querySelectorAll('[data-self]').forEach(b => b.onclick = () => { st.self[b.dataset.self] = +b.dataset.v; const y = scrollY; draw(); scrollTo(0, y); score(); });
    if (st.checked) score();
  };
  const score = () => {
    let p = 0, bekleyen = 0;
    P.items.forEach((it, k) => {
      if (it.tip === 'kisa') {
        const ok = isRight(it.q, st.val[k] || ''); if (ok) p += puan;
        const wid = `oyss:g${g}-${d}#${it.q._yer}`;
        if (!ok) S.wrong[wid] = { q: (({ _yer, ...r }) => r)(it.q), src: `OYSS provası · ${katalog.dersler[d].ad} · ${P.y.ad}`, at: today() }; else delete S.wrong[wid];
      } else if (st.self[k] == null) bekleyen++; else p += puan * st.self[k];
    });
    p = Math.round(p);
    const el = document.getElementById('total');
    if (el) el.innerHTML = bekleyen ? `<p class="prog-note">Açık uçlu ${bekleyen} soru için kendi puanını ver. Şu ana kadar: <b>${p} puan</b></p>` : `<div class="result"><h2>Yazılı puanın: ${p} / 100</h2><a class="btn" href="#s-oyss-${g}">Yazılı listesine dön</a></div>`;
    if (!bekleyen) { S.exams[`oyss-${g}-${d}-${yid}`] = { puan: Math.max(S.exams[`oyss-${g}-${d}-${yid}`]?.puan || 0, p), at: today() }; }
    save();
  };
  draw(); window.scrollTo(0, 0);
}

/* ---------- kaynaklar ---------- */
function viewSources() {
  navOn('kaynaklar'); setColor('#1d3b35');
  $app.innerHTML = `<section class="shead" style="background:var(--board)"><div class="wrap"><h1>Kaynaklar ve yöntem</h1>
    <div>İçerik nasıl hazırlandı, hangi kaynaklara dayanıyor</div></div></section>
    <div class="wrap"><div class="lesson">
      <h2>Program ve sıralama</h2>
      <ul class="src">
        <li>MEB Türkiye Yüzyılı Maarif Modeli Ortaokul Matematik Dersi Öğretim Programı: tema, öğrenme çıktısı, süreç bileşeni, anahtar kavram ve genellemeler (<a href="https://tymm.meb.gov.tr" rel="noopener">tymm.meb.gov.tr</a>).</li>
        <li>MEB 2026-2027 taslak çerçeve yıllık planları (Matematik, Fen Bilimleri, Türkçe, Sosyal Bilgiler, T.C. İnkılap Tarihi, İngilizce): ünitelerin yıl içindeki işleniş sırası.</li>
        <li>MEB ortak yazılı sınav konu-soru dağılım tabloları (EBA): hangi öğrenme çıktısından soru sorulduğu.</li>
        <li>8. sınıf: 2018 öğretim programı ve LGS kapsamı (2026-2027'de 8. sınıfta Maarif Modeli uygulanmıyor).</li>
      </ul>
      <h2>İçerik</h2>
      <p>Konu anlatımları, çözümlü örnekler ve değerlendirme soruları bu uygulama için özgün olarak yazıldı. Ders kitaplarından ve yayınevi kaynaklarından soru kopyalanmadı. Sorular, MEB'in ölçme yaklaşımına uygun olarak gerçek yaşam bağlamı, kısa cevaplı ve çoktan seçmeli türlerle hazırlandı.</p>
      <h2>Sınavlar</h2>
      <p>LGS ve İOKBS denemeleri, gerçek sınavın bölüm, soru sayısı, süre ve net hesabıyla (3 yanlış 1 doğruyu götürür) kurulur; sorular bu uygulamanın soru bankasından seçilir. OYSS provaları MEB'in ortak yazılı sınav takvimindeki dönemlere göre açık uçlu ve kısa cevaplı sorulardan oluşur. Sınav biçimi bilgileri MEB Ölçme, Değerlendirme ve Sınav Hizmetleri Genel Müdürlüğü duyurularına dayanır (<a href="https://odsgm.meb.gov.tr" rel="noopener">odsgm.meb.gov.tr</a>). MEB'in çıkmış soru kitapçıkları MEB'in kendi adresinden açılır; uygulamada yalnızca cevap anahtarı harfleri tutulur. Yayınevi ve özel sitelerin soru bankaları kopyalanmaz.</p>
      <h2>Açık lisanslı kaynaklar</h2>
      <p><b>Ek soru havuzu:</b> <a href="https://matematik.ai/" rel="noopener">Matematik.ai</a> (ZONTROY Yazılım A.Ş.) tarafından <a href="https://creativecommons.org/licenses/by/4.0/deed.tr" rel="noopener">CC BY 4.0</a> lisansıyla yayımlanan <a href="https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-meb-maarif" rel="noopener">Maarif</a> ve <a href="https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-lgs" rel="noopener">LGS</a> soru veri setlerinden (18.12.2026 sürümü). Değişiklikler: yalnızca 5-8. sınıf, görselsiz, tek doğru cevaplı ve çözümlü sorular alındı; formüller ve tablolar uygulamanın biçimine çevrildi. Veri sahibi içeriğin yapay zekâ destekli üretilmiş olabileceğini belirtir; bu sorular örneklem ve otomatik denetimle kontrol edildi, tek tek incelenmedi.</p>
      <p><b>LGS Türkiye ortalamaları:</b> MEB ODSGM merkezî sınav raporlarından derlenen <a href="https://huggingface.co/datasets/lemmaakademi/lgs-odsgm-raporlar-dagilimlar" rel="noopener">Lemma Akademi veri seti</a> (CC BY 4.0, doi:10.5281/zenodo.24841657).</p>
      <h2>Hata bildirimi</h2>
      <p>Bir soruda, cevapta ya da çözümde hata görürsen sorunun altındaki <b>⚑ Hata bildir</b> düğmesine dokun. Bildirim bu cihaza kaydedilir; istersen hazır metinle <a href="${REPO}/issues" rel="noopener">GitHub konu sayfasına</a> gönderebilir ya da metni kopyalayıp öğretmenine iletebilirsin. Bildirimler incelenip içerik düzeltilir.</p>
      ${S.reports?.length ? `<p class="prog-note">Bu cihazdan ${S.reports.length} bildirim yapıldı.</p><ul class="src rep-list">${S.reports.slice(-5).reverse().map(r => `<li><b>${esc(r.at)}</b> · ${esc(r.yer)} · ${esc(r.neden)}</li>`).join('')}</ul>` : ''}
      <h2>Gizlilik</h2>
      <p>Ortaokullular hesap açtırmaz, kişisel veri toplamaz, reklam içermez; ilerlemen yalnızca bu cihazda saklanır. Ayrıntılar: <a href="gizlilik.html">Gizlilik Politikası</a>.</p>
      <h2>Bu cihazdaki kayıtlar</h2>
      <p>İlerlemen, puanın ve yanlışların yalnızca bu tarayıcıda saklanır. Hesap ya da kişisel bilgi istenmez.</p>
      <div class="settings">
        <button class="btn ghost" id="big">${S.big ? 'Normal yazı boyutu' : 'Büyük yazı'}</button>
        <button class="btn ghost" id="reset">İlerlemeyi sıfırla</button>
      </div>
      <p id="resetMsg" class="prog-note"></p>
    </div></div>`;
  document.getElementById('big').onclick = () => { S.big = !S.big; save(); document.body.classList.toggle('big', S.big); viewSources(); };
  const rb = document.getElementById('reset');
  rb.onclick = () => {
    if (rb.dataset.sure) { S.read = {}; S.tests = {}; S.wrong = {}; S.exams = {}; S.xp = 0; S.days = []; delete S.last; save(); document.getElementById('resetMsg').textContent = 'İlerleme sıfırlandı.'; rb.textContent = 'İlerlemeyi sıfırla'; delete rb.dataset.sure; }
    else { rb.dataset.sure = 1; rb.textContent = 'Emin misin? Tekrar dokun'; }
  };
}

/* ---------------- Denemeler: konu ve ünite sonu için Kolay / Zor / Çok zor kademeli denemeler ---------------- */
const KADEME = [['kolay', 'Kolay', 1.5, '#2e9b5f'], ['zor', 'Zor', 2, '#d97a12'], ['cokzor', 'Çok zor', 2.5, '#c0392b']];
let dnIdx = null;
const denIndeks = async () => dnIdx ||= await load('deneme/index.json').catch(() => ({ dersler: [] }));
function denHead(g, d, alt) {
  const m = katalog.dersler[d];
  return `<section class="shead" style="--c:${m.renk};background:${m.renk}"><div class="wrap">
    <div class="crumb"><a href="#denemeler">Denemeler</a> · ${g}. sınıf</div><h1>${esc(m.ad)} denemeleri</h1><div>${esc(alt || 'Her konu ve ünite sonu için üç kademe: Kolay, Zor, Çok zor')}</div></div></section>`;
}
async function viewDenemeler() {
  navOn('deneme'); setColor('#1d3b35');
  const idx = await denIndeks(), g = S.grade, sn = katalog.siniflar[g];
  const cards = Object.keys(sn.dersler).map(d => {
    const m = katalog.dersler[d], x = idx.dersler.find(e => e.sinif === g && e.ders === d);
    return `<a class="subj ${x ? '' : 'off'}" href="${x ? `#dn-${g}-${d}` : '#denemeler'}" style="--c:${m.renk}" ${x ? '' : 'aria-disabled="true"'}>
      <span class="tag ${x ? '' : 'soon'}">${x ? x.soru + ' soru' : 'Hazırlanıyor'}</span>
      <span class="dot">${esc(m.ad.slice(0, 1))}</span><h3>${esc(m.ad)}</h3>
      <small>${x ? `${x.konular.length} konu, ${x.uniteler.length} ünite sonu denemesi` : 'Yakında'}</small></a>`;
  }).join('');
  $app.innerHTML = `<section class="shead" style="background:var(--board)"><div class="wrap"><h1>Denemeler</h1>
    <div>Her konu için 15'er, her ünite sonu için 20'şer soruluk üç kademe: <b>Kolay</b>, <b>Zor</b>, <b>Çok zor</b>. Her kademe bir öncekinden daha zor; sonunda doğru-yanlışını ve her sorunun açıklamasını görürsün.</div></div></section>
    <div class="wrap">
      <div class="grades" role="tablist" aria-label="Sınıf seçimi">${['5', '6', '7', '8'].map(x => `<button class="chip ${x === g ? 'on' : ''}" data-grade="${x}">${x}. sınıf</button>`).join('')}</div>
      <div class="subjects">${cards}</div>
    </div>`;
  $app.querySelectorAll('[data-grade]').forEach(b => b.onclick = () => { S.grade = b.dataset.grade; save(); viewDenemeler(); });
}
function denKademeler(anah, adet) {
  return `<div class="lvls">${KADEME.map(([id, ad, , renk], i) => {
    const r = S.exams[`${anah}-${id}`];
    return `<a class="lvl" style="--lc:${renk}" href="#${anah}-${id}"><b>${i + 1}. ${ad}</b><small>${r ? `En iyi: ${r.net}/${adet}` : `${adet} soru`}</small></a>`;
  }).join('')}</div>`;
}
async function viewDenemeDers(g, d) {
  navOn('deneme');
  const m = katalog.dersler[d], x = (await denIndeks()).dersler.find(e => e.sinif === g && e.ders === d);
  if (!m || !x) return notFound();
  setColor(m.renk);
  const data = await load(`deneme/g${g}-${d}.json`), ders = await load(katalog.siniflar[g].dersler[d].dosya);
  const birim = ders.uniteler.map(u => {
    const ks = data.konular.filter(k => k.u === u.no), us = data.uniteler.find(y => y.u === u.no);
    if (!ks.length && !us) return `<div class="unit off"><header><span class="no">${u.no}</span><div><b>${esc(u.ad)}</b><small>Hazırlanıyor</small></div></header></div>`;
    return `<div class="unit"><header><span class="no">${u.no}</span><div><b>${esc(u.ad)}</b><small>${ks.length} konu denemesi${us ? ' + ünite sonu' : ''}</small></div></header>
      ${ks.map(k => `<div class="dn-row"><div class="dn-ad">${esc(k.ad)}</div>${denKademeler(`dn-${g}-${d}-u${u.no}-k${k.k}`, 15)}</div>`).join('')}
      ${us ? `<div class="dn-row dn-unite"><div class="dn-ad">★ Ünite sonu denemesi</div>${denKademeler(`dn-${g}-${d}-u${u.no}-u`, 20)}</div>` : ''}</div>`;
  }).join('');
  $app.innerHTML = denHead(g, d) + `<div class="wrap"><div class="units">
    <p class="prog-note">Önce Kolay ile başla; çoğunu doğru yapınca Zor'a, sonra Çok zor'a geç. Deneme bitince her sorunun doğru cevabını ve açıklamasını görürsün; yanlışların Yanlışlarım sayfasına eklenir.</p>
    ${birim}</div></div>`;
}
async function startDenemeSet(g, d, un, kn, lv) {
  const m = katalog.dersler[d], kd = KADEME.find(x => x[0] === lv);
  if (!m || !kd || !(await denIndeks()).dersler.some(e => e.sinif === g && e.ders === d)) return notFound();
  const data = await load(`deneme/g${g}-${d}.json`);
  const set = kn === 'u' ? data.uniteler.find(x => x.u === un) : data.konular.find(x => x.u === un && x.k === kn);
  if (!set || !set.s[lv]?.length) return notFound();
  const anah = `dn-${g}-${d}-u${un}-${kn === 'u' ? 'u' : 'k' + kn}`;
  const ad = kn === 'u' ? `${un}. ünite sonu · ${set.ad}` : set.ad;
  const qs = set.s[lv].map((q, j) => ({ ...q, _t: 0, _wid: `${anah}-${lv}-${j}` }));
  const o = { id: lv, ad: kd[1], sure: Math.round(qs.length * kd[2]) };
  run = { key: `${anah}-${lv}`, sv: { id: 'dn', ad: 'Denemeler', renk: m.renk, ceza: Infinity }, g, no: 0, o, tests: [{ ders: d, ad: `${kd[1]} kademe`, qs }], qs,
    ans: Array(qs.length).fill(null), i: 0, end: Date.now() + o.sure * 60000, start: Date.now(), done: false, nav: 'deneme',
    title: `${ad} · ${kd[1]}`, again: () => startDenemeSet(g, d, un, kn, lv), back: `#dn-${g}-${d}`, backAd: 'Denemelere dön', againAd: 'Yeniden çöz',
    not: `Süre: ${o.sure} dakika. Yanlış cevap doğruyu götürmez; puanın doğru sayındır.`, head: alt => denHead(g, d, alt) };
  drawRun();
}
/* ---------------- Arama: bütün sınıf ve derslerde ünite, konu ve anlatım metni ---------------- */
const aramaNorm = t => trLower(String(t)).replace(/[çğıöşüâîû]/g, c => ({ ç: 'c', ğ: 'g', ı: 'i', ö: 'o', ş: 's', ü: 'u', â: 'a', î: 'i', û: 'u' }[c]));
const htmlYazi = h => String(h ?? '').replace(/\{\{([^{}\/]+)\/([^{}]+)\}\}/g, '$1/$2').replace(/<\/?(?:b|i|u|em|strong|span|sup|sub|mark|small|a)\b[^>]*>/g, '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&[a-z]+;/g, ' ').replace(/\s+/g, ' ').trim();
let aramaIdx = null;
async function aramaIndeksi() {
  if (aramaIdx) return aramaIdx;
  const isler = [];
  for (const [g, sn] of Object.entries(katalog.siniflar))
    for (const [d, e] of Object.entries(sn.dersler)) if (e.hazir) isler.push(load(e.dosya).then(data => ({ g, d, data })).catch(() => null));
  const idx = [];
  for (const x of await Promise.all(isler)) {
    if (!x) continue;
    const dad = katalog.dersler[x.d].ad;
    for (const u of x.data.uniteler) for (const k of u.konular) {
      const bol = (k.anlatim || []).map(a => ({ b: htmlYazi(a.b), t: htmlYazi(a.h) }));
      idx.push({ g: x.g, d: x.d, u: u.no, k: k.no, dad, uad: u.ad, kad: k.ad, bol,
        nk: aramaNorm(k.ad), nu: aramaNorm(u.ad), nd: aramaNorm(dad), nb: bol.map(b => aramaNorm(b.b)), nt: bol.map(b => aramaNorm(b.t)) });
    }
  }
  return (aramaIdx = idx);
}
const aramaTerim = q => aramaNorm(q).split(/\s+/).filter(t => t.length >= 2);
function aramaYap(idx, q, sinif) {
  const terimler = aramaTerim(q);
  if (!terimler.length) return [];
  const sonuc = [];
  for (const e of idx) {
    if (sinif && e.g !== sinif) continue;
    let puan = 0, tamam = true;
    for (const t of terimler) {
      let p = 0;
      if (e.nk.includes(t)) p += e.nk.startsWith(t) || e.nk.includes(' ' + t) ? 12 : 8;
      if (e.nu.includes(t)) p += 5;
      if (e.nd.includes(t)) p += 3;
      if (e.nb.some(b => b.includes(t))) p += 3;
      if (e.nt.some(b => b.includes(t))) p += 1;
      if (!p) { tamam = false; break; }
      puan += p;
    }
    if (tamam) sonuc.push({ e, puan });
  }
  return sonuc.sort((a, b) => b.puan - a.puan || a.e.g - b.e.g).slice(0, 60);
}
function aramaVurgu(metin, terimler) {
  // Normalleştirilmiş metinde eşleşen yerleri bulup özgün metinde işaretler (harf sayısı aynı kalır).
  metin = String(metin);
  const n = aramaNorm(metin), isaret = new Array(metin.length).fill(false);
  if (n.length === metin.length) for (const t of terimler) { let i = n.indexOf(t); while (i >= 0) { for (let j = i; j < i + t.length; j++) isaret[j] = true; i = n.indexOf(t, i + t.length); } }
  let out = '', ac = false;
  for (let i = 0; i < metin.length; i++) {
    if (isaret[i] && !ac) { out += '<mark>'; ac = true; } else if (!isaret[i] && ac) { out += '</mark>'; ac = false; }
    out += esc(metin[i]);
  }
  return out + (ac ? '</mark>' : '');
}
function aramaOzet(e, terimler) {
  for (let i = 0; i < e.bol.length; i++) {
    const n = e.nt[i], j = terimler.map(t => n.indexOf(t)).filter(x => x >= 0).sort((a, b) => a - b)[0];
    if (j === undefined) continue;
    const bas = Math.max(0, j - 60), t = e.bol[i].t;
    return (e.bol[i].b ? `<b>${aramaVurgu(e.bol[i].b, terimler)}:</b> ` : '') + (bas ? '…' : '') + aramaVurgu(t.slice(bas, j + 140), terimler) + (j + 140 < t.length ? '…' : '');
  }
  const b = e.bol.find((x, i) => terimler.some(t => e.nb[i].includes(t)));
  return b ? `<b>${aramaVurgu(b.b, terimler)}</b>` : esc((e.bol[0]?.t || '').slice(0, 140));
}
function aramaKutusu(q = '') {
  return `<form class="arama" role="search" action="#ara"><input type="search" name="q" value="${esc(q)}" placeholder="Konu ya da kelime ara" aria-label="Konu ara" autocomplete="off" enterkeyhint="search"><button class="btn" type="submit">Ara</button></form>`;
}
function aramaKutusuBagla(kok, canli) {
  const f = kok.querySelector('form.arama'); if (!f) return;
  const inp = f.querySelector('input');
  f.onsubmit = ev => { ev.preventDefault(); const q = inp.value.trim(); if (canli) { canli(q, true); inp.blur(); } else location.hash = 'ara=' + encodeURIComponent(q); };
  if (canli) { let z; inp.oninput = () => { clearTimeout(z); z = setTimeout(() => canli(inp.value.trim(), true), 180); }; }
}
async function viewAra(q0) {
  navOn('ara'); setColor('#2f63d6');
  let sinif = S.araSinif || '';
  $app.innerHTML = `<div class="wrap ara-sayfa">
    <h2>Konu ara</h2>
    ${aramaKutusu(q0)}
    <div class="grades" role="tablist" aria-label="Sınıf süzgeci">${['', '5', '6', '7', '8'].map(x => `<button class="chip ${x === sinif ? 'on' : ''}" data-s="${x}">${x ? x + '. sınıf' : 'Bütün sınıflar'}</button>`).join('')}</div>
    <div id="sonuc"><p class="loading">Dersler yükleniyor…</p></div></div>`;
  const kutu = $app.querySelector('#sonuc'), inp = $app.querySelector('form.arama input');
  if (!q0) inp.focus();
  const idx = await aramaIndeksi();
  const goster = (q, kalici) => {
    if (kalici) history.replaceState(null, '', '#ara' + (q ? '=' + encodeURIComponent(q) : ''));
    const terimler = aramaTerim(q);
    if (!terimler.length) { kutu.innerHTML = `<p class="prog-note">En az 2 harf yaz. Arama ${idx.length} konunun başlığında, ünite adında ve anlatım metninde yapılır. Türkçe harfler olmadan da yazabilirsin (ör. "carpanlar").</p>`; return; }
    const r = aramaYap(idx, q, sinif);
    if (!r.length) { kutu.innerHTML = `<p class="empty">"${esc(q)}" için sonuç bulunamadı.${sinif ? ' Bütün sınıflarda aramayı dene.' : ' Daha kısa ya da farklı bir kelime dene.'}</p>`; return; }
    kutu.innerHTML = `<p class="prog-note">${r.length === 60 ? 'İlk 60 sonuç' : r.length + ' sonuç'}</p><ul class="ara-liste">${r.map(({ e }) => `<li><a href="#g${e.g}-${e.d}-u${e.u}-k${e.k}" style="--c:${katalog.dersler[e.d].renk}">
      <span class="ara-etiket">${e.g}. sınıf · ${esc(dersKisa(e.d, e.dad))} · ${e.u}. ünite</span>
      <b>${aramaVurgu(e.kad, terimler)}</b>
      <small>${aramaVurgu(e.uad, terimler)}</small>
      <span class="ara-ozet">${aramaOzet(e, terimler)}</span></a></li>`).join('')}</ul>`;
  };
  aramaKutusuBagla($app, goster);
  $app.querySelectorAll('[data-s]').forEach(b => b.onclick = () => { sinif = S.araSinif = b.dataset.s; save(); $app.querySelectorAll('[data-s]').forEach(c => c.classList.toggle('on', c === b)); goster(inp.value.trim()); });
  goster(q0);
}
/* ---------------- İngilizce sözlük: İngilizce sayfalarında, sayfadan çıkmadan açılan panel ---------------- */
let szVeri = null;
const szSayfa = () => /^#g[5-8]-ing(?:-u\d+(?:-k\d+)?)?(?:-ornek)?$/.test(location.hash);
async function szYukle() {
  if (szVeri) return szVeri;
  const ham = await load('sozluk.json');
  return (szVeri = ham.map(([en, tr, k]) => ({ en, tr, k, ne: aramaNorm(en.replace(/\s*\(.*?\)/g, '')), nt: tr.split(/\s*,\s*/).map(t => aramaNorm(t.replace(/\s*\(.*?\)/g, ''))) })));
}
function szBul(v, q, yon) {
  q = aramaNorm(q).replace(/^to\s+/, '').replace(/[.!?]+$/, '').trim();
  if (!q) return [];
  const p = [];
  for (const e of v) {
    let s = 0;
    if (yon === 'en') {
      if (e.ne === q) s = 100; else if (e.ne.startsWith(q + ' ') || e.ne.startsWith(q)) s = 60 - e.ne.length / 100; else if ((' ' + e.ne + ' ').includes(' ' + q + ' ')) s = 30;
    } else {
      for (const t of e.nt) {
        const k = t === q ? 100 : t.startsWith(q) ? 60 - t.length / 100 : (' ' + t + ' ').includes(' ' + q + ' ') ? 30 : (q.length >= 4 && t.includes(q)) ? 10 : 0;
        if (k > s) s = k;
      }
    }
    if (s) p.push({ e, s });
  }
  return p.sort((a, b) => b.s - a.s || a.e.en.length - b.e.en.length).slice(0, 8).map(x => x.e);
}
function szSeslendir(metin) {
  try { const u = new SpeechSynthesisUtterance(metin.replace(/\s*\(.*?\)/g, '')); u.lang = 'en-US'; u.rate = .9; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (e) {}
}
function szKur() {
  if (document.getElementById('szBtn')) return;
  document.body.insertAdjacentHTML('beforeend', `
  <button id="szBtn" class="sz-fab" type="button" hidden aria-haspopup="dialog">Aa Sözlük</button>
  <div id="szPanel" class="sz-panel" hidden role="dialog" aria-label="İngilizce-Türkçe sözlük">
    <div class="sz-ust"><b>Sözlük</b><span>İngilizce ⇄ Türkçe</span><button type="button" class="sz-kapat" aria-label="Sözlüğü kapat">✕</button></div>
    <form class="arama sz-form" role="search"><input type="search" placeholder="Kelime yaz" aria-label="Çevrilecek kelime" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"><button class="btn" type="submit">Çevir</button></form>
    <div class="sz-yon" role="radiogroup" aria-label="Çeviri yönü"><button type="button" class="chip" data-yon="en" role="radio">Eng → Tr</button><button type="button" class="chip" data-yon="tr" role="radio">Tr → Eng</button></div>
    <div class="sz-sonuc" aria-live="polite"></div>
  </div>`);
  const btn = document.getElementById('szBtn'), pan = document.getElementById('szPanel');
  const inp = pan.querySelector('input'), sonuc = pan.querySelector('.sz-sonuc');
  let yon = S.szYon || 'en';
  const yonGoster = () => pan.querySelectorAll('[data-yon]').forEach(b => { b.classList.toggle('on', b.dataset.yon === yon); b.setAttribute('aria-checked', b.dataset.yon === yon); });
  const kart = e => `<li><div class="sz-en"><b lang="en">${esc(e.en)}</b><button type="button" class="sz-ses" data-ses="${esc(e.en)}" aria-label="${esc(e.en)} kelimesini dinle">🔊</button></div><div class="sz-tr">${esc(e.tr)}</div>${e.k ? `<small>${e.k.split('-')[0]}. sınıf · ${e.k.split('-')[1]}. ünite</small>` : ''}</li>`;
  async function ara() {
    const q = inp.value.trim();
    if (!q) { sonuc.innerHTML = `<p class="sz-not">Kelimeyi yaz, yönü seç: <b>Eng → Tr</b> İngilizce kelimenin Türkçesini, <b>Tr → Eng</b> Türkçe kelimenin İngilizcesini verir. Metinde bir kelimeyi seçip sözlüğü açarsan kendiliğinden yazılır.</p>`; return; }
    const v = await szYukle();
    const r = szBul(v, q, yon);
    if (r.length) { sonuc.innerHTML = `<ul class="sz-liste">${r.map(kart).join('')}</ul>`; return; }
    const ters = szBul(v, q, yon === 'en' ? 'tr' : 'en');
    sonuc.innerHTML = `<p class="sz-not">"${esc(q)}" sözlükte yok.</p>` +
      (ters.length ? `<p><button type="button" class="btn ghost sz-ters">Bu kelime ${yon === 'en' ? 'Türkçe' : 'İngilizce'} görünüyor: ${yon === 'en' ? 'Tr → Eng' : 'Eng → Tr'} ara</button></p>` : '') +
      `<p><button type="button" class="btn ghost sz-net">İnternetten çevir</button></p><p class="sz-not"><small>İnternetten çeviride yalnızca yazdığın kelime MyMemory çeviri hizmetine gönderilir.</small></p>`;
  }
  async function netCevir() {
    const q = inp.value.trim(), kutu = sonuc.querySelector('.sz-net')?.parentElement;
    if (!q || !kutu) return;
    kutu.innerHTML = '<span class="sz-not">Çevriliyor…</span>';
    try {
      const r = await fetch(`https://api.mymemory.translated.net/get?q=${encodeURIComponent(q.slice(0, 200))}&langpair=${yon === 'en' ? 'en|tr' : 'tr|en'}`);
      const j = await r.json(), t = j?.responseData?.translatedText;
      if (!r.ok || !t || j.responseStatus >= 400) throw new Error();
      kutu.innerHTML = `<ul class="sz-liste"><li><div class="sz-en"><b ${yon === 'en' ? 'lang="en"' : ''}>${esc(q)}</b></div><div class="sz-tr" ${yon === 'tr' ? 'lang="en"' : ''}>${esc(t)}</div><small>MyMemory çevirisi; makine çevirisi hatalı olabilir.</small></li></ul>`;
    } catch (e) { kutu.innerHTML = '<span class="sz-not">İnternetten çeviri şu an yapılamadı. Bağlantını kontrol et ya da farklı bir kelime dene.</span>'; }
  }
  let z;
  inp.oninput = () => { clearTimeout(z); z = setTimeout(ara, 150); };
  pan.querySelector('form').onsubmit = ev => { ev.preventDefault(); ara(); };
  pan.querySelectorAll('[data-yon]').forEach(b => b.onclick = () => { yon = S.szYon = b.dataset.yon; save(); yonGoster(); ara(); inp.focus(); });
  sonuc.onclick = ev => {
    const s = ev.target.closest('[data-ses]'); if (s) return szSeslendir(s.dataset.ses);
    if (ev.target.closest('.sz-ters')) { yon = S.szYon = yon === 'en' ? 'tr' : 'en'; save(); yonGoster(); return ara(); }
    if (ev.target.closest('.sz-net')) return netCevir();
  };
  const kapat = () => { pan.hidden = true; btn.setAttribute('aria-expanded', 'false'); btn.focus(); };
  pan.querySelector('.sz-kapat').onclick = kapat;
  pan.addEventListener('keydown', ev => { if (ev.key === 'Escape') kapat(); });
  btn.onmousedown = btn.ontouchstart = () => { btn._secim = String(getSelection?.() || '').trim(); };
  btn.onclick = () => {
    if (!pan.hidden) return kapat();
    const sec = btn._secim || '';
    if (sec && sec.length <= 40 && sec.split(/\s+/).length <= 4) { inp.value = sec; yon = /[çğıöşüÇĞİÖŞÜ]/.test(sec) ? 'tr' : 'en'; }
    yonGoster(); pan.hidden = false; btn.setAttribute('aria-expanded', 'true'); ara(); inp.focus(); inp.select();
    szYukle().catch(() => {});
  };
  yonGoster();
}
function szDurum() {
  szKur();
  const goster = szSayfa();
  document.getElementById('szBtn').hidden = !goster;
  if (!goster) document.getElementById('szPanel').hidden = true;
}
function notFound() { $app.innerHTML = `<div class="wrap"><p class="empty">Sayfa bulunamadı. <a href="#ana">Derslere dön</a></p></div>`; }

/* ---------- yönlendirme ---------- */
async function route() {
  REP.length = 0;
  const h = location.hash.slice(1);
  clearInterval(timerId);
  try {
    if (!katalog) katalog = await load('katalog.json');
    if (!h || h === 'ana') {
      viewHome();
      const ready = Object.values(katalog.siniflar[S.grade].dersler).filter(x => x.hazir && !cache[x.dosya]);
      if (ready.length) { await Promise.all(ready.map(x => load(x.dosya).catch(() => 0))); if (!location.hash.slice(1) || location.hash === '#ana') viewHome(); }
      return;
    }
    if (h === 'ara' || h.startsWith('ara=')) return viewAra(decodeURIComponent(h.slice(4)));
    if (h === 'denemeler') return viewDenemeler();
    { const dx = h.match(/^dn-([5-8])-([a-z]+)(?:-u(\d+)-(u|k\d+)-(kolay|zor|cokzor))?$/);
      if (dx) return dx[3] ? startDenemeSet(dx[1], dx[2], +dx[3], dx[4] === 'u' ? 'u' : +dx[4].slice(1), dx[5]) : viewDenemeDers(dx[1], dx[2]); }
    if (h === 'yanlislar') return viewWrong();
    if (h === 'kaynaklar') return viewSources();
    if (h === 'sinavlar') return viewSinavlar();
    let x = h.match(/^s-([a-z]+)-([5-8])$/);
    if (x) return viewSinav(x[1], x[2]);
    x = h.match(/^s-([a-z]+)-([5-8])-d(\d+)-([a-z]+)$/);
    if (x) return startDeneme(x[1], x[2], +x[3], x[4]);
    x = h.match(/^s-oyss-([5-8])-y-([a-z]+)-(\d-\d)$/);
    if (x) return viewYazili(x[1], x[2], x[3]);
    if (/^c-[a-z]+-\d{4}-[5-8]-[a-z]+$/.test(h)) return viewCikmis(h.slice(2));
    x = h.match(/^([ho])-([5-8])-([a-z]+)(?:-(k|\d+))?$/);
    if (x) return x[4] ? startHavuz(x[1], x[2], x[3], x[4]) : viewHavuz(x[1], x[2], x[3]);
    x = h.match(/^y-([a-z]+)-([5-8])-([a-z]+)$/);
    if (x) return startYeni(x[1], x[2], x[3]);
    const m = h.match(/^g([5-8])-([a-z]+)(?:-u(\d+))?(?:-k(\d+))?(-ornek|-test)?$/);
    if (!m) return notFound();
    const [, g, d, u, k, tab = ''] = m;
    if (g !== S.grade) { S.grade = g; save(); }
    if (!u) return viewSubject(g, d);
    if (!k) return viewUnitEnd(g, d, +u, tab || '-ornek');
    return viewKonu(g, d, +u, +k, tab);
  } catch (e) {
    $app.innerHTML = `<div class="wrap"><p class="empty">İçerik yüklenemedi. İnternet bağlantını kontrol edip sayfayı yenile.<br><small>${esc(e.message)}</small></p></div>`;
  }
}
document.body.classList.toggle('big', !!S.big);
addEventListener('hashchange', route);
addEventListener('hashchange', szDurum);
route();
szDurum();

/* Çevrimdışı kullanım: kendi alan adında yayınlandığında çalışır, desteklenmeyen yerlerde sessizce geçilir. */
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('sw.js').catch(() => {});
}
}
