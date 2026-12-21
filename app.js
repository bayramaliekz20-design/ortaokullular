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
    <div class="grades" role="tablist" aria-label="Sınıf seçimi">
      ${['5', '6', '7', '8'].map(x => `<button class="chip ${x === g ? 'on' : ''}" data-grade="${x}" role="tab" aria-selected="${x === g}">${x}. sınıf</button>`).join('')}
    </div>
    <p class="prog-note">${g}. sınıf, 2026-2027: ${esc(sn.program)}</p>
    <div class="subjects">${subjects}</div>
  </div>`;
  $app.querySelectorAll('[data-grade]').forEach(b => b.onclick = () => { S.grade = b.dataset.grade; save(); viewHome(); });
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
    <footer><button class="btn ghost" data-open="${i}">Çözümü göster</button></footer>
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
    ${c ? `<div class="feedback ${right ? 'ok' : 'no'}"><h3>${right ? 'Doğru!' : 'Yanlış'}</h3>${right ? '' : `<p>Doğru cevap: <b>${fmt(answerText(q))}</b></p>`}<div>${fmt(q.c)}</div></div>` : ''}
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
    </div></div>`;
  el.querySelector('#again').onclick = () => { quiz.i = 0; quiz.ans = []; quiz.checked = false; quiz.pick = null; drawQuiz(); };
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
    if (rb.dataset.sure) { S.read = {}; S.tests = {}; S.wrong = {}; S.xp = 0; S.days = []; delete S.last; save(); document.getElementById('resetMsg').textContent = 'İlerleme sıfırlandı.'; rb.textContent = 'İlerlemeyi sıfırla'; delete rb.dataset.sure; }
    else { rb.dataset.sure = 1; rb.textContent = 'Emin misin? Tekrar dokun'; }
  };
}

function notFound() { $app.innerHTML = `<div class="wrap"><p class="empty">Sayfa bulunamadı. <a href="#ana">Derslere dön</a></p></div>`; }

/* ---------- yönlendirme ---------- */
async function route() {
  const h = location.hash.slice(1);
  try {
    if (!katalog) katalog = await load('katalog.json');
    if (!h || h === 'ana') {
      viewHome();
      const ready = Object.values(katalog.siniflar[S.grade].dersler).filter(x => x.hazir && !cache[x.dosya]);
      if (ready.length) { await Promise.all(ready.map(x => load(x.dosya).catch(() => 0))); if (!location.hash.slice(1) || location.hash === '#ana') viewHome(); }
      return;
    }
    if (h === 'yanlislar') return viewWrong();
    if (h === 'kaynaklar') return viewSources();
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
route();

/* Çevrimdışı kullanım: kendi alan adında yayınlandığında çalışır, desteklenmeyen yerlerde sessizce geçilir. */
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('sw.js').catch(() => {});
}
}
