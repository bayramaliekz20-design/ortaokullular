"""İçerik derleyici: icerik/<ders>/uN.json dosyalarını birleştirir, denetler ve data/<ders>.json yazar.
Kullanım: python3 tools/derle.py g5-mat"""
import json, sys, re, glob, os, hashlib, random
ad = sys.argv[1]
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
uniteler = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(f'{kok}/icerik/{ad}/u*.json'), key=lambda x: int(re.search(r'u(\d+)', x).group(1)))]
hata = []
META = re.compile(r'hepsi|hiçbiri|yukarıdaki|ikisi|eşit|aynı|both|all of|none of', re.I)
def sayi(x):
    try: return float(re.sub(r'[^0-9,.\-−]', '', x).replace(',', '.').replace('−', '-'))
    except ValueError: return None
def karistir(q):
    """Doğru cevabın hep aynı şıkta toplanmaması için seçenekleri soru metnine bağlı, sabit bir sırayla karıştırır.
    Sayısal ve sıralı seçenekler ile 'Hepsi/Hiçbiri' gibi seçenekler yerinde kalır."""
    o = q['o']; n = [sayi(x) for x in o]
    if all(v is not None for v in n) and (n == sorted(n) or n == sorted(n, reverse=True)): return
    sabit = [i for i, x in enumerate(o) if META.search(x)]
    oynar = [i for i in range(len(o)) if i not in sabit]
    rnd = random.Random(hashlib.md5(q['s'].encode()).hexdigest())
    yeni = oynar[:]; rnd.shuffle(yeni)
    sira = list(range(len(o)))
    for hedef, kaynak in zip(oynar, yeni): sira[hedef] = kaynak
    dogru = o[q['d']]
    q['o'] = [o[i] for i in sira]; q['d'] = q['o'].index(dogru)
def q_denetle(q, yer):
    if 's' not in q or 'c' not in q: hata.append(f'{yer}: s/c eksik')
    if 'o' in q:
        if not isinstance(q.get('d'), int) or not 0 <= q['d'] < len(q['o']): hata.append(f'{yer}: d seçenek dışında')
        if len(set(q['o'])) != len(q['o']): hata.append(f'{yer}: tekrar eden seçenek')
        elif isinstance(q.get('d'), int) and 0 <= q['d'] < len(q['o']): karistir(q)
    elif 'dy' in q:
        if not isinstance(q['dy'], bool): hata.append(f'{yer}: dy bool değil')
    else:
        if not q.get('d'): hata.append(f'{yer}: kısa cevap yok')
    extra = set(q) - {'s', 'o', 'd', 'c', 'dy', 'num'}
    if extra: hata.append(f'{yer}: bilinmeyen alan {extra}')
def svg_denetle(h, yer):
    for svg in re.findall(r'<svg.*?</svg>', h, flags=re.S):
        if '{{' in svg: hata.append(f'{yer}: SVG içinde kesir sözdizimi')
toplam = {'konu': 0, 'ornek': 0, 'soru': 0}
for u in uniteler:
    for k in u['konular']:
        toplam['konu'] += 1
        for s in k['anlatim']: svg_denetle(s['h'], f"u{u['no']}k{k['no']}")
        for i, q in enumerate(k['test']): q_denetle(q, f"u{u['no']}k{k['no']}t{i+1}")
        toplam['ornek'] += len(k['ornekler']); toplam['soru'] += len(k['test'])
        for e in k['ornekler']:
            if not e.get('adim') or not e.get('cevap'): hata.append(f"u{u['no']}k{k['no']}: örnek eksik")
    for i, q in enumerate(u['test']): q_denetle(q, f"u{u['no']}t{i+1}")
    toplam['ornek'] += len(u['ornekler']); toplam['soru'] += len(u['test'])
if hata:
    print('\n'.join(hata)); sys.exit(1)
json.dump({'uniteler': uniteler}, open(f'{kok}/data/{ad}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f"{ad}: {len(uniteler)} ünite, {toplam['konu']} konu, {toplam['ornek']} çözümlü örnek, {toplam['soru']} değerlendirme sorusu")
