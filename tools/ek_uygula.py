"""Konulara ek içerik uygular: "Kısaca" özeti (anlatımın başına), "Dikkat" bölümü (sonuna) ve ek test soruları
(her konu testini 10 soruya tamamlar). Ek içerik tools/ek/<ders>.py dosyasındadır:
  EK = {(ünite, konu): dict(kisaca=[...], dikkat=[...], test=[soru, ...])}
Soru biçimleri: mc(s, [seçenekler], doğru_indeks, çözüm), dy(s, True/False, çözüm), ka(s, [cevaplar], çözüm).
Matematikte eksik sorular, cevapları programla hesaplanan özgün soru kalıplarından alınır (--mat).
Tekrar çalıştırmak güvenlidir: var olan bölüm ve soru yeniden eklenmez.
Kullanım: python3 tools/ek_uygula.py g8-ink   (sonra: python3 tools/derle.py g8-ink)"""
import json, os, sys, glob, re, subprocess, tempfile
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEDEF = 10
KISA_B, DIKKAT_B = 'Kısaca', 'Dikkat: sık yapılan hatalar'

def mc(s, o, d, c): return {'s': s, 'o': o, 'd': d, 'c': c}
def dy(s, v, c): return {'s': s, 'dy': v, 'c': c}
def ka(s, d, c, num=False):
    q = {'s': s, 'd': d if isinstance(d, list) else [d], 'c': c}
    if num: q['num'] = True
    return q

def ozgun_mat(g, gerek):
    """Konu adı -> özgün kalıplardan üretilmiş sorular (konu testine özel tohumla)."""
    with tempfile.TemporaryDirectory() as t:
        env = dict(os.environ, TOHUM='konu-testi', ADET='12', OZGUN_OUT=t)
        subprocess.run([sys.executable, f'{kok}/tools/yaz_ozgun_mat.py'], env=env, check=True, capture_output=True)
        return {k['ad']: k['qs'] for k in json.load(open(f'{t}/g{g}-mat.json'))['konular']}

def uygula(ders):
    EK = {}
    yol = f'{kok}/tools/ek/{ders}.py'
    if os.path.exists(yol):
        ns = {'mc': mc, 'dy': dy, 'ka': ka}; exec(open(yol, encoding='utf-8').read(), ns); EK = ns['EK']
    mat = ders.endswith('-mat'); oz = ozgun_mat(ders[1], True) if mat else {}
    eklenen = 0; eksik = []
    for f in sorted(glob.glob(f'{kok}/icerik/{ders}/u*.json'), key=lambda x: int(re.search(r'u(\d+)', x).group(1))):
        u = json.load(open(f, encoding='utf-8'))
        for k in u['konular']:
            e = EK.get((u['no'], k['no']), {})
            basl = [s['b'] for s in k['anlatim']]
            if e.get('kisaca') and KISA_B not in basl:
                k['anlatim'].insert(0, {'b': KISA_B, 'h': "<ul class='ozet'>" + ''.join(f'<li>{x}</li>' for x in e['kisaca']) + '</ul>'})
            if e.get('dikkat') and DIKKAT_B not in basl:
                k['anlatim'].append({'b': DIKKAT_B, 'h': "<div class='box warn'><ul>" + ''.join(f'<li>{x}</li>' for x in e['dikkat']) + '</ul></div>'})
            var = {q['s'] for q in k['test']}
            for q in e.get('test', []) + oz.get(k['ad'], []):
                if len(k['test']) >= HEDEF: break
                if q['s'] not in var: k['test'].append(q); var.add(q['s']); eklenen += 1
            if len(k['test']) < HEDEF: eksik.append(f"u{u['no']}k{k['no']} ({len(k['test'])})")
        json.dump(u, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(ders, 'eklenen soru:', eklenen, '| 10\'a ulaşmayan:', ', '.join(eksik) or 'yok')

if __name__ == '__main__':
    for d in sys.argv[1:]: uygula(d)
