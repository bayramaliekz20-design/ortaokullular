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

def uret_yap(R, kokler):
    def uret(sablonlar, n, tavan=2):
        """Şablonlardan kökü daha önce görülmemiş n soru toplar. Sabit sorular (dict) bir kez,
        bir şablon ise aynı kademede en çok `tavan` kez kullanılır; böylece aynı kalıp sayıları
        değişerek arka arkaya gelmez. Şablon yetmezse hata verir (yeni şablon yazılmalı)."""
        out, sayac = [], {}
        sabit = [f for f in sablonlar if isinstance(f, dict)]
        fonk = [f for f in sablonlar if not isinstance(f, dict)]
        for x in sabit:
            k = norm(x['s'])
            if k in kokler: hatalar.append(f'sabit soru tekrar ediyor (başka kademede ya da konu testinde var): {x["s"][:80]}'); continue
            if len(out) < n: kokler.add(k); out.append(x)
        deneme, bos, biten = 0, {}, set()
        while len(out) < n:
            acik = [f for f in fonk if sayac.get(f, 0) < tavan and f not in biten]
            if not acik and tavan < 3:
                tavan = 3; continue  # son çare: bir kalıp en çok 3 kez
            if not acik: raise RuntimeError(f'şablon yetmedi: {len(out)}/{n} ({[f.__name__ for f in fonk]})')
            f = acik[deneme % len(acik)]; deneme += 1
            if deneme > 400 * n: raise RuntimeError(f'şablonlar farklı soru üretemedi: {len(out)}/{n} {[(f.__name__, sayac.get(f, 0)) for f in fonk]}')
            try: x = f(R)
            except Atla: continue
            if x is None: continue
            k = norm(x['s'])
            if k in kokler:
                bos[f] = bos.get(f, 0) + 1
                if bos[f] > 60: biten.add(f)  # bu kalıp yeni soru üretemiyor
                continue
            kokler.add(k); out.append(x); sayac[f] = sayac.get(f, 0) + 1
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
    kokler = set(k for k, _ in gor)
    for f in sorted(glob.glob(f'{klasor}/u*.py'), key=lambda p: int(re.search(r'u(\d+)\.py$', p).group(1))):
        un = int(re.search(r'u(\d+)\.py$', f).group(1))
        R = random.Random(f'{os.path.basename(klasor)}-u{un}')
        ns = {'q': q, 'qs': qs, 'R': R, 'sec': sec, 'Atla': Atla, 'sayi': sayi, 'ond': ond, 'ek': ek, 'uret': uret_yap(R, kokler)}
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
