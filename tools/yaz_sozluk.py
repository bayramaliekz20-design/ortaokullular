"""İngilizce-Türkçe sözlük: data/sozluk.json
Kaynaklar: (1) 5-8. sınıf İngilizce ders içeriğindeki kelime tabloları (Türkçe / Anlamı sütunu olanlar),
(2) tools/ozgun_bilgi2.py içindeki ing_tr(...) kelime tabloları, (3) tools/sozluk_temel.txt temel kelime listesi.
Her kayıt: [ingilizce, türkçe, kaynak]; kaynak "7-3" = 7. sınıf 3. ünite, "" = temel liste.
Kullanım: python3 tools/yaz_sozluk.py"""
import ast, html, json, os, re

kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
temiz = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
kayit = {}  # anahtar (küçük harf ingilizce) -> [en, [tr...], kaynak]

def ekle(en, tr, kaynak):
    en, tr = en.strip().strip('.'), tr.strip().strip('.')
    ep, tp = re.split(r'\s+/\s+', en), re.split(r'\s+/\s+', tr)
    if len(ep) > 1:  # "download / upload" = "indirmek / yüklemek" -> iki kayıt
        if len(ep) == len(tp):
            for a, b in zip(ep, tp): ekle(a, b, kaynak)
        return
    if not en or not tr or en == '…' or len(en.split()) > 4 or len(tr.split()) > 7: return
    if not re.search(r'[A-Za-z]', en) or re.search(r'[çğıöşüÇĞİÖŞÜ]', en): return  # İngilizce sütun değil
    k = en.lower()
    if k not in kayit: kayit[k] = [en, [], kaynak]
    e = kayit[k]
    for t in re.split(r'\s*[;/,]\s*', tr):
        if t and t not in e[1]: e[1].append(t)
    if kaynak and not e[2]: e[2] = kaynak

ING_SUTUN = {'Türkçe', 'Anlamı', 'Anlam'}
ATLA = {'Örnek', 'Yapı', 'Soru', 'Cevap', 'İfade', 'Olumlu', 'Olumsuz', 'Teklif', 'Kabul', 'Bağlaç', 'Sıra'}
for g in (5, 6, 7, 8):
    for u in json.load(open(f'{kok}/data/g{g}-ing.json'))['uniteler']:
        for k in u['konular']:
            for s in k['anlatim']:
                for t in re.findall(r"<table class='t'>(.*?)</table>", s['h']):
                    rows = re.findall(r'<tr>(.*?)</tr>', t)
                    hd = [temiz(x) for x in re.findall(r'<th>(.*?)</th>', rows[0])]
                    for i in range(len(hd) - 1):
                        if hd[i + 1] not in ING_SUTUN or hd[i] in ATLA: continue
                        for rw in rows[1:]:
                            c = [temiz(x) for x in re.findall(r'<td>(.*?)</td>', rw)]
                            if len(c) > i + 1: ekle(c[i], c[i + 1], f'{g}-{u["no"]}')

# ozgun_bilgi2.py: ING = {7: {ünite: [ing_tr([...]), ...]}, 8: {...}} ve EKLE[('ing', g)]
agac = ast.parse(open(f'{kok}/tools/ozgun_bilgi2.py', encoding='utf-8').read())
def tara(dugum, g=None, u=None):
    if isinstance(dugum, ast.Call) and getattr(dugum.func, 'id', '') == 'ing_tr':
        for en, tr in ast.literal_eval(dugum.args[0]): ekle(en, tr, f'{g}-{u}' if g else '')
        return
    if isinstance(dugum, ast.Dict):
        for a, b in zip(dugum.keys, dugum.values):
            try: anah = ast.literal_eval(a)
            except Exception: anah = None
            if isinstance(anah, tuple) and anah[0] == 'ing': tara(b, anah[1], None)
            elif isinstance(anah, int) and g is None and anah in (7, 8): tara(b, anah, None)
            elif isinstance(anah, int) and g: tara(b, g, anah)
            else: tara(b, g, u)
        return
    for c in ast.iter_child_nodes(dugum): tara(c, g, u)
for n in agac.body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in ('ING', 'EKLE'): tara(n.value)

for satir in open(f'{kok}/tools/sozluk_temel.txt', encoding='utf-8'):
    satir = satir.strip()
    if not satir or satir.startswith('#'): continue
    en, tr = satir.split(' = ', 1)
    ekle(en, tr, '')

out = sorted(([e[0], ', '.join(e[1]), e[2]] for e in kayit.values()), key=lambda x: x[0].lower())
json.dump(out, open(f'{kok}/data/sozluk.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'kelime;', sum(1 for x in out if x[2]), 'ders içeriğinden')
