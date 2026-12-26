"""Kademeli denemeler: her konu için Kolay / Zor / Çok zor (15'er soru), her ünite sonu için aynı üç kademe (20'şer soru).
Kaynak: tools/deneme/g<sınıf>-<ders>/u<ünite>.py. Her dosya şunları tanımlar:
    K = {konu_no: {'kolay': [...], 'zor': [...], 'cokzor': [...]}, ...}
    U = {'kolay': [...], 'zor': [...], 'cokzor': [...]}          # ünite sonu
Soru yazımı (dosyalara hazır gelir):
    q(soru, dogru, [yanlis1, yanlis2, yanlis3], aciklama)          # şıklar karıştırılır, doğru cevap dağıtılır
    qs(soru, [A, B, C, D], dogru_indeks, aciklama)                 # şık sırası sabit ("I ve II" gibi şıklar için)
Denetim: kademe soru sayısı, 4 farklı şık, açıklama, bütün denemelerde ve konu testlerinde aynı sorunun tekrar etmemesi.
Çıktı: data/deneme/g<sınıf>-<ders>.json ve data/deneme/index.json
Kullanım: python3 tools/yaz_deneme.py"""
import glob, hashlib, json, os, random, re, sys
if os.environ.get('PYTHONHASHSEED') != '0':  # küme sırası her çalıştırmada aynı olsun: çıktı kararlı
    os.environ['PYTHONHASHSEED'] = '0'; os.execv(sys.executable, [sys.executable] + sys.argv)

kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAYNAK, OUT = f'{kok}/tools/deneme', f'{kok}/data/deneme'
SEVIYE = ['kolay', 'zor', 'cokzor']
ADET = {'konu': 15, 'unite': 20}

def q(s, dogru, yanlis, c):
    assert len(yanlis) == 3, (s, yanlis)
    o = [dogru] + list(yanlis)
    r = random.Random(hashlib.md5(s.encode() + dogru.encode()).hexdigest())
    r.shuffle(o)
    return {'s': s, 'o': o, 'd': o.index(dogru), 'c': c}

def qs(s, o, d, c):
    return {'s': s, 'o': list(o), 'd': d, 'c': c}

# ---- Sayısal şablonlar (Matematik, Fen hesapları) ----
def sayi(n):
    """Binlik bölükleri boşlukla ayırır: 12345 -> 12 345 (bölünmez boşluk)."""
    return f'{n:,}'.replace(',', '\u00a0')

def ond(x, b=2):
    """Ondalık sayıyı Türkçe virgülle yazar, gereksiz sıfırları atar: 2.50 -> 2,5"""
    t = f'{x:.{b}f}'.rstrip('0').rstrip('.') if '.' in f'{x:.{b}f}' else f'{x:.{b}f}'
    return t.replace('.', ',')

_SON = {1: 'bir', 2: 'iki', 3: 'üç', 4: 'dört', 5: 'beş', 6: 'altı', 7: 'yedi', 8: 'sekiz', 9: 'dokuz'}
_ON = {1: 'on', 2: 'yirmi', 3: 'otuz', 4: 'kırk', 5: 'elli', 6: 'altmış', 7: 'yetmiş', 8: 'seksen', 9: 'doksan'}
def _okunus_sonu(n):
    n = abs(int(n))
    if n == 0: return 'sıfır'
    if n % 10: return _SON[n % 10]
    if n % 100: return _ON[n // 10 % 10]
    if n % 1000: return 'yüz'
    if n % 10**6: return 'bin'
    if n % 10**9: return 'milyon'
    return 'milyar'
def ek(n, tur):
    """Sayıya okunuşuna uygun ek: ek(523,'dir') → "523'tür", ek(30,'e') → "30'a", ek(6,'i') → "6'yı"."""
    w = _okunus_sonu(n); son_unlu = [c for c in w if c in 'aeıioöuü'][-1]
    kalin = son_unlu in 'aıou'; yuvarlak = son_unlu in 'ouöü'
    dort = ('u' if yuvarlak else 'ı') if kalin else ('ü' if yuvarlak else 'i')
    iki = 'a' if kalin else 'e'
    unlu_bitis = w[-1] in 'aeıioöuü'; sert = w[-1] in 'çfhkpsştf'
    if tur == 'dir': e = ('t' if sert else 'd') + dort + 'r'
    elif tur == 'e': e = ('y' if unlu_bitis else '') + iki
    elif tur == 'i': e = ('y' if unlu_bitis else '') + dort
    elif tur == 'de': e = ('t' if sert else 'd') + iki
    elif tur == 'den': e = ('t' if sert else 'd') + iki + 'n'
    elif tur == 'in': e = ('n' if unlu_bitis else '') + dort + 'n'
    elif tur == 'er': e = ('ş' if unlu_bitis else '') + iki + 'r'
    else: raise ValueError(tur)
    return f"{sayi(n) if isinstance(n, int) else n}'{e}"

class Atla(Exception): pass

def sec(R, dogru, adaylar):
    """Doğru cevaptan farklı, birbirinden farklı 3 yanlış şık seçer; yetmezse şablon yeniden denenir."""
    d, gor, out = str(dogru), {str(dogru)}, []
    adaylar = [str(a) for a in adaylar]
    R.shuffle(adaylar)
    for a in adaylar:
        if a not in gor and a.strip() and not a.startswith('-') and a not in ('0°', '0 cm'):
            gor.add(a); out.append(a)
        if len(out) == 3: return out
    raise Atla()

# ---- Bilgi tabanlı şablonlar (Fen, Sosyal, Din, İngilizce) ----
KUL = set()  # bir ünitede cevap olarak kullanılmış kavram/önermeler: aynı bilgi iki kez sorulmaz
def _bos(L, anah):
    a = [x for x in L if anah(x) not in KUL]
    if not a: raise Atla()
    return a

def tanim_s(F, soru="“{t}”<br>Bu açıklama hangi kavrama aittir?", bol=None):
    """F: [(kavram, açıklama)]. Açıklamadan kavramı sorar. bol=(a,b): yalnız F[a:b] cevap olur, çeldiriciler tüm F'den."""
    def f(R):
        k, t = R.choice(_bos(F[slice(*bol)] if bol else F, lambda x: ('t', x[0]))); KUL.add(('t', k))
        soru_ = R.choice(soru) if isinstance(soru, list) else soru
        return q(soru_.format(t=t, k=k), k, sec(R, k, [x for x, _ in F if x != k]), f"{k}: {t}")
    f.__name__ = 'tanim_s'; return f

def kavram_s(F, soru="“{k}” için verilen açıklamalardan hangisi doğrudur?", bol=None):
    """F: [(kavram, açıklama)]. Kavramdan açıklamayı sorar."""
    def f(R):
        k, t = R.choice(_bos(F[slice(*bol)] if bol else F, lambda x: ('k', x[0]))); KUL.add(('k', k))
        soru_ = R.choice(soru) if isinstance(soru, list) else soru
        return q(soru_.format(k=k, t=t), t, sec(R, t, [y for x, y in F if x != k]), f"{k}: {t}")
    f.__name__ = 'kavram_s'; return f

def grup_s(G, soru="“{x}” hangi gruba girer?", acik="{x} → {g}.", ekstra=()):
    """G: {grup: [öğeler]}. Bir öğenin grubunu sorar."""
    def f(R):
        g = R.choice(list(G)); x = R.choice(_bos(G[g], lambda x: x)); KUL.add(x)
        soru_ = R.choice(soru) if isinstance(soru, list) else soru
        return q(soru_.format(x=x), g, sec(R, g, [h for h in G if h != g] + list(ekstra)), acik.format(x=x, g=g))
    f.__name__ = 'grup_s'; return f

def kucuk1(t):
    """İlk harfi Türkçe kurala göre küçültür (İ→i, I→ı)."""
    return ({'İ': 'i', 'I': 'ı'}.get(t[0], t[0].lower()) + t[1:]) if t else t

def grup_hangi_s(G, soru="Aşağıdakilerden hangisi {g} grubundadır?", degil=False):
    """Bir gruptan bir öğe, başka gruplardan üç öğe; 'değildir' biçimi de olabilir."""
    def f(R):
        g = R.choice(list(G))
        soru_ = R.choice(soru) if isinstance(soru, list) else soru
        diger = [x for h in G if h != g for x in G[h]]
        if degil:
            if len(G[g]) < 3: raise Atla()
            x = R.choice(_bos(diger, lambda x: ('gd', x))); KUL.add(('gd', x)); yan = R.sample(G[g], 3)
            return q(soru_.format(g=kucuk1(g)), x, yan, f"{', '.join(yan)} → {g}. {x} ise bu gruba girmez.")
        if len(diger) < 3: raise Atla()
        x = R.choice(_bos(G[g], lambda x: ('g', x))); KUL.add(('g', x)); yan = R.sample(diger, 3)
        return q(soru_.format(g=kucuk1(g)), x, yan, f"{x} → {g}. Öteki seçenekler başka gruplara girer.")
    f.__name__ = 'grup_hangi_s'; return f

def DS(konu):
    """'Hangisi doğrudur' için farklı soru kökleri."""
    return [f"{konu} ile ilgili aşağıdaki ifadelerden hangisi doğrudur?", f"{konu} hakkında verilen bilgilerden hangisi doğrudur?",
            f"{konu} için aşağıdakilerden hangisi söylenebilir?", f"{konu} ile ilgili doğru bilgi hangisidir?", f"{konu} konusunda hangi ifade doğrudur?"]
def YS(konu):
    return [f"{konu} ile ilgili aşağıdaki ifadelerden hangisi yanlıştır?", f"{konu} hakkında verilen bilgilerden hangisi yanlıştır?",
            f"{konu} için aşağıdakilerden hangisi söylenemez?", f"{konu} ile ilgili yanlış bilgi hangisidir?", f"{konu} konusunda hangi ifade yanlıştır?"]
ROMEN = ['I', 'II', 'III', 'IV']
def oncul_s(S, n=3, soru="Aşağıdaki ifadelerden hangileri doğrudur?"):
    """S: [(ifade, doğru_mu, açıklama)]. n öncüllü 'hangileri doğrudur' sorusu."""
    def f(R):
        sec_ = R.sample(S, n)
        dogrular = [ROMEN[i] for i, x in enumerate(sec_) if x[1]]
        if not dogrular or len(dogrular) == n and R.random() < 0.6: raise Atla()
        def ad(L): return 'Yalnız ' + L[0] if len(L) == 1 else (', '.join(L[:-1]) + ' ve ' + L[-1])
        tum = []
        import itertools
        for r in range(1, n + 1):
            for c in itertools.combinations(ROMEN[:n], r): tum.append(ad(list(c)))
        d = ad(dogrular)
        govde = (R.choice(soru) if isinstance(soru, list) else soru) + '<br>' + '<br>'.join(f"{ROMEN[i]}. {x[0]}" for i, x in enumerate(sec_))
        acik = ' '.join(f"{ROMEN[i]}: {'doğru' if x[1] else 'yanlış'}{' (' + x[2] + ')' if len(x) > 2 and x[2] else ''}." for i, x in enumerate(sec_))
        return q(govde, d, sec(R, d, [t for t in tum if t != d]), acik)
    f.__name__ = 'oncul_s'; return f

def dogru_s(S, soru="Aşağıdaki ifadelerden hangisi doğrudur?", yanlis=False):
    """Bir doğru (ya da bir yanlış) ifade + üç karşıt ifade. soru bir liste olabilir (farklı soru kökleri)."""
    def f(R):
        soru_ = R.choice(soru) if isinstance(soru, list) else soru
        D = [x for x in S if x[1] != yanlis and x[0] not in KUL]; Y = [x for x in S if x[1] == yanlis]
        if not D or len(Y) < 3: raise Atla()
        d = R.choice(D); yan = R.sample(Y, 3); KUL.add(d[0])
        acik = ' '.join(f"“{x[0]}” {'doğrudur' if x[1] else 'yanlıştır'}{': ' + x[2] if len(x) > 2 and x[2] else ''}." for x in [d] + yan)
        return q(soru_, d[0], [y[0] for y in yan], acik)
    f.__name__ = 'dogru_s'; return f

def uret_yap(R, kokler):
    def uret(sablonlar, n, tavan=2):
        """Şablonlardan kökü daha önce görülmemiş n soru toplar. Sabit sorular (dict) bir kez,
        bir şablon ise aynı kademede en çok `tavan` kez kullanılır; böylece aynı kalıp sayıları
        değişerek arka arkaya gelmez. Şablon yetmezse hata verir (yeni şablon yazılmalı)."""
        out, sayac = [], {}
        sabit = [f for f in sablonlar if isinstance(f, dict)]
        fonk = [f for f in sablonlar if not isinstance(f, dict)]
        for x in sabit:
            k = norm(x['s']); ka = k + '||' + norm(x['o'][x['d']])
            # kısa, genel kökler ("Which sentence is correct?") şıklarıyla ayrışır: kök + cevap birlikte yeni olmalı
            if ka in kokler or (k in kokler and len(k) >= 50): hatalar.append(f'sabit soru tekrar ediyor (başka kademede ya da konu testinde var): {x["s"][:80]}'); continue
            if len(out) < n: kokler.add(k); kokler.add(ka); out.append(x)
        deneme, bos, biten = 0, {}, set()
        while len(out) < n:
            acik = [f for f in fonk if sayac.get(f, 0) < tavan and f not in biten]
            if not acik and tavan < 4:
                tavan += 1; continue  # son çare: kalıp sınırı bir artırılır (en çok 4)
            if not acik: raise RuntimeError(f'şablon yetmedi: {len(out)}/{n} ({[f.__name__ for f in fonk]})')
            f = acik[deneme % len(acik)]; deneme += 1
            if deneme > 400 * n: raise RuntimeError(f'şablonlar farklı soru üretemedi: {len(out)}/{n} {[(f.__name__, sayac.get(f, 0)) for f in fonk]}')
            try: x = f(R)
            except Atla: continue
            if x is None: continue
            k = norm(x['s']) + '||' + norm(x['o'][x['d']])  # şablon: kök + doğru cevap birlikte yeni olmalı
            if k in kokler or norm(x['s']) in kokler:
                bos[f] = bos.get(f, 0) + 1
                if bos[f] > 60: biten.add(f)  # bu kalıp yeni soru üretemiyor
                continue
            kokler.add(k); kokler.add(norm(x['s']) + '##'); out.append(x); sayac[f] = sayac.get(f, 0) + 1
        R.shuffle(out)
        return out
    return uret

duz = lambda t: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(t))).strip()
norm = lambda t: duz(t).lower()
hatalar = []

def denetle(liste, adet, yer, gor):
    if len(liste) != adet: hatalar.append(f'{yer}: {len(liste)} soru (beklenen {adet})')
    for i, x in enumerate(liste, 1):
        o = x['o']
        if len(o) != 4 or len(set(map(duz, o))) != 4: hatalar.append(f'{yer} #{i}: şıklar 4 farklı değil: {o}')
        if not (0 <= x['d'] < len(o)): hatalar.append(f'{yer} #{i}: cevap indeksi hatalı')
        if not x['c'].strip(): hatalar.append(f'{yer} #{i}: açıklama yok')
        anah = (norm(x['s']), norm(o[x['d']]))
        if (anah[0], '*') in gor: hatalar.append(f'{yer} #{i}: konu testindeki soruyla aynı: {x["s"][:70]}')
        if anah in gor: hatalar.append(f'{yer} #{i}: tekrar eden soru ({gor[anah]}): {x["s"][:70]}')
        gor[anah] = f'{yer} #{i}'

def ders_derle(klasor):
    g, d = re.match(r'g(\d)-([a-z]+)$', os.path.basename(klasor)).groups()
    data = json.load(open(f'{kok}/data/g{g}-{d}.json'))
    uad = {u['no']: u for u in data['uniteler']}
    gor = {}
    for u in data['uniteler']:  # konu testleri ve çözümlü örneklerle aynı soru sorulmasın
        for k in u['konular']:
            for x in k['test'] + k.get('ornekler', []):
                if 'o' in x and isinstance(x.get('d'), int): gor[(norm(x['s']), norm(x['o'][x['d']]))] = f'konu testi {u["no"]}.{k["no"]}'
                elif 's' in x: gor[(norm(x['s']), '*')] = f'konu testi {u["no"]}.{k["no"]}'
    out = {'konular': [], 'uniteler': []}
    kokler = set(k for k, _ in gor) | {f'{k}||{a}' for k, a in gor if a != '*'}
    for f in sorted(glob.glob(f'{klasor}/u*.py'), key=lambda p: int(re.search(r'u(\d+)\.py$', p).group(1))):
        un = int(re.search(r'u(\d+)\.py$', f).group(1))
        R = random.Random(f'{os.path.basename(klasor)}-u{un}'); KUL.clear()
        ns = {'q': q, 'qs': qs, 'R': R, 'sec': sec, 'Atla': Atla, 'sayi': sayi, 'ond': ond, 'ek': ek, 'tanim_s': tanim_s, 'kavram_s': kavram_s, 'grup_s': grup_s, 'grup_hangi_s': grup_hangi_s, 'oncul_s': oncul_s, 'dogru_s': dogru_s, 'DS': DS, 'YS': YS, 'kucuk1': kucuk1, 'KUL': KUL, '_bos': _bos, 'duz': duz, 'uret': uret_yap(R, kokler)}
        if os.path.exists(f'{klasor}/ortak.py'): exec(open(f'{klasor}/ortak.py', encoding='utf-8').read(), ns)  # derse özel yardımcılar
        exec(open(f, encoding='utf-8').read(), ns)
        u = uad[un]
        for kn, sv in sorted(ns.get('K', {}).items()):
            k = next(x for x in u['konular'] if x['no'] == kn)
            for lv in SEVIYE: denetle(sv.get(lv, []), ADET['konu'], f'g{g}-{d} {un}.{kn} {lv}', gor)
            out['konular'].append({'u': un, 'k': kn, 'ad': k['ad'], 's': {lv: sv.get(lv, []) for lv in SEVIYE}})
        if 'U' in ns:
            for lv in SEVIYE: denetle(ns['U'].get(lv, []), ADET['unite'], f'g{g}-{d} ünite {un} {lv}', gor)
            out['uniteler'].append({'u': un, 'ad': u['ad'], 's': {lv: ns['U'].get(lv, []) for lv in SEVIYE}})
    return g, d, out

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    idx = []
    for klasor in sorted(glob.glob(f'{KAYNAK}/g*-*')):
        g, d, out = ders_derle(klasor)
        json.dump(out, open(f'{OUT}/g{g}-{d}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        n = sum(len(x['s'][lv]) for grp in ('konular', 'uniteler') for x in out[grp] for lv in SEVIYE)
        idx.append({'sinif': g, 'ders': d, 'soru': n, 'konular': [[x['u'], x['k']] for x in out['konular']], 'uniteler': [x['u'] for x in out['uniteler']]})
        print(f'g{g}-{d}: {len(out["konular"])} konu, {len(out["uniteler"])} ünite sonu, {n} soru')
    json.dump({'dersler': idx}, open(f'{OUT}/index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    if hatalar:
        print('\n'.join(hatalar)); sys.exit(1)
