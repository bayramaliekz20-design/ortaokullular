"""İçerik üreticileri için ortak yardımcılar: tablo, soru ve örnek kalıpları, ünite kaydı."""
import json, os
from yaz_g8_ing_ortak import tablo, mc, dy, ex
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ka(s, d, c, num=False):
    q = {'s': s, 'd': d if isinstance(d, list) else [d], 'c': c}
    if num: q['num'] = True
    return q
def kn(s, d, c): return ka(s, d, c, True)
def kaydet(ders, u):
    os.makedirs(f'{kok}/icerik/{ders}', exist_ok=True)
    json.dump(u, open(f"{kok}/icerik/{ders}/u{u['no']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def konu(no, ad, ciktilar, anlatim, ornekler, test):
    return {'no': no, 'ad': ad, 'ciktilar': ciktilar, 'anlatim': [{'b': b, 'h': h} for b, h in anlatim], 'ornekler': ornekler, 'test': test}
def unite(ders, no, ad, saat, ciktilar, konular, ornekler, test):
    kaydet(ders, {'no': no, 'ad': ad, 'saat': saat, 'ciktilar': ciktilar, 'konular': konular, 'ornekler': ornekler, 'test': test})
