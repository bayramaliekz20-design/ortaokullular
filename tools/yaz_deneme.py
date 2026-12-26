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
                if 'o' in x: gor[(norm(x['s']), norm(x['o'][x['d']]))] = f'konu testi {u["no"]}.{k["no"]}'
    out = {'konular': [], 'uniteler': []}
    for f in sorted(glob.glob(f'{klasor}/u*.py'), key=lambda p: int(re.search(r'u(\d+)\.py$', p).group(1))):
        un = int(re.search(r'u(\d+)\.py$', f).group(1))
        ns = {'q': q, 'qs': qs}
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
