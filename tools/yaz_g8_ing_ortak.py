"""8. sınıf İngilizce üreticileri için ortak yardımcılar."""
import json, os
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(f'{kok}/icerik/g8-ing', exist_ok=True)

def tablo(bas, *sat):
    h = "<table class='t'><tr>" + ''.join(f'<th>{b}</th>' for b in bas) + '</tr>'
    for s in sat: h += '<tr>' + ''.join(f'<td>{x}</td>' for x in s) + '</tr>'
    return h + '</table>'

def mc(s, o, d, c): return {'s': s, 'o': o, 'd': d, 'c': c}
def dy(s, v, c): return {'s': s, 'dy': v, 'c': c}
def ka(s, d, c): return {'s': s, 'd': d, 'c': c}
def ex(s, adim, cevap, o=None):
    e = {'s': s}
    if o: e['o'] = o
    e['adim'] = adim; e['cevap'] = cevap; return e
def kaydet(u):
    json.dump(u, open(f"{kok}/icerik/g8-ing/u{u['no']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

