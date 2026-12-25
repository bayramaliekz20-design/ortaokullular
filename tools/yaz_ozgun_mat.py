"""Özgün matematik soru havuzu (5-8. sınıf; 5-6 kalıpları tools/ozgun_mat56.py): her konu için sayıları değişen soru kalıpları.
Sorular bu uygulama için yazıldı. Doğru cevap ve çeldiriciler programla hesaplanır (çeldiriciler tipik
öğrenci hatalarından gelir), böylece cevap anahtarı hatası olmaz.
Çıktı: data/ozgun/g5..g8-mat.json, data/ozgun/index.json
Kullanım: python3 tools/yaz_ozgun_mat.py"""
import json, os, random, math
from fractions import Fraction as Fr

kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('OZGUN_OUT', f'{kok}/data/ozgun')
ADET = int(os.environ.get('ADET', 20))  # konu başına soru (haftalık yenilemede 30)
TOHUM = os.environ.get('TOHUM', '')  # haftalık yenileme: yıl-hafta (ör. 2027-W01); boşsa sabit

# ---------------------------------------------------------------- yardımcılar
def ks(x):
    """Kesir/tam sayı yazımı: {{a/b}} biçimi, negatifte −."""
    x = Fr(x)
    if x.denominator == 1: return f'−{-x.numerator}' if x < 0 else str(x.numerator)
    return ('−' if x < 0 else '') + f'{{{{{abs(x.numerator)}/{x.denominator}}}}}'

def ds(x):
    """Ondalık yazım, virgülle."""
    x = Fr(x)
    s = f'{float(x):.6f}'.rstrip('0').rstrip('.')
    return s.replace('-', '−').replace('.', ',')

def ts(n):
    """Tam sayı, eksi işaretiyle."""
    return f'−{-n}' if n < 0 else str(n)

def us(t, u):
    return f'{t}<sup>{ts(u)}</sup>'

def tablo(bas, *satir):
    h = "<table class='t'><tr>" + ''.join(f'<th>{x}</th>' for x in bas) + '</tr>'
    return h + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in s) + '</tr>' for s in satir) + '</table>'

def bars(baslik, etiket, deger, birim=''):
    W, H, sol, alt = 320, 190, 34, 30
    mx = max(deger); adim = next(t for t in (1, 2, 5, 10, 20, 25, 50, 100) if mx / t <= 6); ust = (mx // adim + 1) * adim
    bw = (W - sol - 10) / len(deger)
    g = [f"<svg viewBox='0 0 {W} {H}' width='{W}' role='img' aria-label='{baslik}'>"]
    for t in range(0, ust + 1, adim):
        y = H - alt - (H - alt - 14) * t / ust
        g.append(f"<line x1='{sol}' y1='{y:.1f}' x2='{W - 6}' y2='{y:.1f}' stroke='currentColor' stroke-opacity='.15'/><text x='{sol - 4}' y='{y + 4:.1f}' font-size='10' text-anchor='end' fill='currentColor'>{t}</text>")
    for i, (e, v) in enumerate(zip(etiket, deger)):
        x = sol + i * bw + bw * .2; h = (H - alt - 14) * v / ust
        g.append(f"<rect x='{x:.1f}' y='{H - alt - h:.1f}' width='{bw * .6:.1f}' height='{h:.1f}' fill='var(--c)' rx='2'/><text x='{x + bw * .3:.1f}' y='{H - alt - h - 4:.1f}' font-size='11' font-weight='700' text-anchor='middle' fill='currentColor'>{v}</text><text x='{x + bw * .3:.1f}' y='{H - alt + 14}' font-size='10' text-anchor='middle' fill='currentColor'>{e}</text>")
    g.append(f"<line x1='{sol}' y1='{H - alt}' x2='{W - 6}' y2='{H - alt}' stroke='currentColor'/>")
    if birim: g.append(f"<text x='{sol + 8}' y='10' font-size='10' fill='currentColor'>{birim}</text>")
    return f"<div class='fig'><b>{baslik}</b>{''.join(g)}</svg></div>"

def line_chart(baslik, etiket, deger, birim=''):
    W, H, sol, alt = 320, 190, 34, 30
    mx = max(deger); adim = next(t for t in (1, 2, 5, 10, 20, 25, 50, 100) if mx / t <= 6); ust = (mx // adim + 1) * adim
    bw = (W - sol - 20) / (len(deger) - 1)
    g = [f"<svg viewBox='0 0 {W} {H}' width='{W}' role='img' aria-label='{baslik}'>"]
    for t in range(0, ust + 1, adim):
        y = H - alt - (H - alt - 14) * t / ust
        g.append(f"<line x1='{sol}' y1='{y:.1f}' x2='{W - 6}' y2='{y:.1f}' stroke='currentColor' stroke-opacity='.15'/><text x='{sol - 4}' y='{y + 4:.1f}' font-size='10' text-anchor='end' fill='currentColor'>{t}</text>")
    pts = [(sol + 8 + i * bw, H - alt - (H - alt - 14) * v / ust) for i, v in enumerate(deger)]
    g.append("<polyline fill='none' stroke='var(--c)' stroke-width='2.5' points='" + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + "'/>")
    for (x, y), e, v in zip(pts, etiket, deger):
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3.5' fill='var(--c)'/><text x='{x:.1f}' y='{y - 7:.1f}' font-size='11' font-weight='700' text-anchor='middle' fill='currentColor'>{v}</text><text x='{x:.1f}' y='{H - alt + 14}' font-size='10' text-anchor='middle' fill='currentColor'>{e}</text>")
    g.append(f"<line x1='{sol}' y1='{H - alt}' x2='{W - 6}' y2='{H - alt}' stroke='currentColor'/>")
    if birim: g.append(f"<text x='{sol + 8}' y='10' font-size='10' fill='currentColor'>{birim}</text>")
    return f"<div class='fig'><b>{baslik}</b>{''.join(g)}</svg></div>"

class Atla(Exception): pass

BIR = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']
ON = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']
def son_kelime(n):
    n = abs(int(n))
    if n == 0: return 'sıfır'
    if n % 10: return BIR[n % 10]
    if n % 100: return ON[n % 100 // 10]
    if n % 1000: return 'yüz'
    return 'bin' if n % 1000000 else 'milyon'
def ek(n, tur):
    """Sayıya gelen ek, kesme işaretiyle: tur e (yönelme), i (belirtme), in (ilgi), den (ayrılma), dir, iyelik (ü/si)."""
    w = son_kelime(n.numerator if isinstance(n, Fr) else n)
    v = [ch for ch in w if ch in 'aeıioöuü'][-1]
    kalin = v in 'aıou'; yuv = v in 'oöuü'
    sesli = w[-1] in 'aeıioöuü'; sert = w[-1] in 'fstkçşhp'
    dar = ('u' if kalin else 'ü') if yuv else ('ı' if kalin else 'i')
    gen = 'a' if kalin else 'e'
    e = {'e': ('y' if sesli else '') + gen,
         'i': ('y' if sesli else '') + dar,
         'in': ('n' if sesli else '') + dar + 'n',
         'den': ('t' if sert else 'd') + gen + 'n',
         'dir': ('t' if sert else 'd') + dar + 'r',
         'iyelik': ('s' if sesli else '') + dar}[tur]
    return "'" + e

def par(x): return ts(x) if x >= 0 else f'({ts(x)})'
def lin(k, c):
    """kx + c"""
    if k == 0: return ts(c)
    bas = {1: 'x', -1: '−x'}.get(k, f'{ts(k)}x')
    return bas if c == 0 else f"{bas} {'+' if c > 0 else '−'} {abs(c)}"


def soru(r, s, dogru, yanlis, c):
    """Doğru cevap ve çeldiricilerden 4 seçenekli soru. Yetersiz farklı çeldirici varsa Atla."""
    dogru = str(dogru)
    w = []
    for y in yanlis:
        y = str(y)
        if dogru.isdigit() and y.startswith('−'): continue  # sayma sorularında eksi çeldirici olmaz
        if y != dogru and y not in w: w.append(y)
    if len(w) < 3: raise Atla
    o = [dogru] + w[:3]
    r.shuffle(o)
    return {'s': s, 'o': o, 'd': o.index(dogru), 'c': c}

def sayisal(dogru, *aday, f=ts):
    """Sayısal çeldiriciler: adaylar + yakın değerler."""
    out = [f(a) for a in aday]
    for k in (1, -1, 2, -2, 10, -10):
        out.append(f(dogru + k))
    return out

ISIM = ['Ada', 'Ece', 'Kerem', 'Mert', 'Zeynep', 'Deniz', 'Elif', 'Can', 'Selin', 'Emir', 'Nehir', 'Arda']

# ================================================================ 7. SINIF
G7 = {}
def konu(tablo_, ad):
    def kayit(f):
        tablo_.setdefault(ad, []).append(f); return f
    return kayit

@konu(G7, 'Tam sayılar ve rasyonel sayılar')
def _(r):
    t0, d, u = r.randint(-6, 8), r.randint(7, 15), r.randint(2, 9)
    son = t0 - d + u
    return soru(r, f"Bir kentte sabah hava sıcaklığı {ts(t0)} °C'dir. Öğlene kadar {d} °C düşen sıcaklık akşama doğru {u} °C yükselmiştir.<br>Akşamki hava sıcaklığı kaç °C'dir?",
                ts(son), sayisal(son, t0 + d - u, t0 - d - u, -(t0 - d + u) if son else 5), f"{ts(t0)} − {d} + {u} = {ts(son)} °C.")
@konu(G7, 'Tam sayılar ve rasyonel sayılar')
def _(r):
    b = r.choice([3, 4, 5, 6, 7, 8]); a = r.randint(b + 1, 4 * b)
    if a % b == 0: raise Atla
    x = Fr(-a, b); alt = math.floor(x)
    yan = [f'{ts(alt + k)} ile {ts(alt + k + 1)}' for k in (1, -1, 2)] + [f'{a // b} ile {a // b + 1}']
    return soru(r, f"{ks(x)} rasyonel sayısı sayı doğrusunda hangi iki ardışık tam sayı arasındadır?",
                f'{ts(alt)} ile {ts(alt + 1)}', yan, f"{ks(x)} = −{a // b} tam {ks(Fr(a % b, b))} demektir; −{a // b} ile −{a // b + 1} arasındadır. Küçük olan {ts(alt)}, büyük olan {ts(alt + 1)}.")

@konu(G7, 'Rasyonel sayıların ondalık gösterimi')
def _(r):
    b = r.choice([4, 8, 20, 25, 40, 50]); a = r.randint(1, b - 1)
    x = Fr(a, b)
    if x.denominator == 1: raise Atla
    yan = [ds(Fr(a, 10)), ds(Fr(x.denominator, x.numerator * 100)) if x.numerator else '0', ds(x * 10), ds(x / 10), f'{a},{b}']
    return soru(r, f"{ks(x)} kesrinin ondalık gösterimi hangisidir?", ds(x), yan,
                f"Paydayı 10'un kuvvetine genişlet ya da payı paydaya böl: {x.numerator} ÷ {x.denominator} = {ds(x)}.")
@konu(G7, 'Rasyonel sayıların ondalık gösterimi')
def _(r):
    a = r.randint(1, 8)
    tip = r.choice([9, 99])
    if tip == 9:
        x = Fr(a, 9); dog = f"0,<span class='ovl'>{a}</span>"
        yan = [f'0,{a}', f"0,0<span class='ovl'>{a}</span>", f"{a},<span class='ovl'>9</span>", f'{ds(Fr(a, 10))}9']
        c = f"Payı paydaya bölünce {a} sürekli tekrar eder: {a} ÷ 9 = 0,{a}{a}{a}… = 0,{a} (devirli)."
    else:
        a = r.randint(10, 98)
        if a % 11 == 0: raise Atla
        x = Fr(a, 99); dog = f"0,<span class='ovl'>{a:02d}</span>"
        yan = [f'0,{a:02d}', f"0,{a // 10}<span class='ovl'>{a % 10}</span>", f"0,0<span class='ovl'>{a:02d}</span>", f"{a},<span class='ovl'>99</span>"]
        c = f"Paydası 99 olan kesirde pay iki basamaklı olarak devreder: {a} ÷ 99 = 0,{a:02d}{a:02d}… ."
    return soru(r, f"{{{{{a}/{tip}}}}} kesrinin ondalık gösterimi hangisidir?", dog, yan, c)

@konu(G7, 'Rasyonel sayıları karşılaştırma ve sıralama')
def _(r):
    xs = set()
    while len(xs) < 3:
        b = r.randint(2, 9); a = r.randint(-2 * b, 2 * b)
        x = Fr(a, b)
        if x.denominator > 1: xs.add(x)
    xs = list(xs); ad = ['a', 'b', 'c']
    for i, ch in enumerate(ad): pass
    sira = sorted(range(3), key=lambda i: xs[i])
    dog = ' &lt; '.join(ad[i] for i in sira)
    import itertools
    yan = [' &lt; '.join(ad[i] for i in p) for p in itertools.permutations(range(3)) if list(p) != sira]
    r.shuffle(yan)
    return soru(r, f"a = {ks(xs[0])}, b = {ks(xs[1])}, c = {ks(xs[2])} sayılarının doğru sıralanışı hangisidir?", dog, yan,
                f"Ondalık değerler: a ≈ {ds(round(float(xs[0]), 3))}, b ≈ {ds(round(float(xs[1]), 3))}, c ≈ {ds(round(float(xs[2]), 3))}. Negatif sayılarda mutlak değeri büyük olan daha küçüktür. Sıralama: {dog}.")
@konu(G7, 'Rasyonel sayıları karşılaştırma ve sıralama')
def _(r):
    ns = r.sample(ISIM, 3); b = r.choice([8, 10, 12, 16, 20])
    ks_ = sorted(r.sample(range(1, b), 3)); xs = [Fr(k, b) for k in ks_]; r.shuffle(xs)
    yaz = [ks(xs[0]), ds(xs[1]) if Fr(xs[1]).denominator in (2, 4, 5, 8, 10, 20, 25, 50) else ks(xs[1]), ks(xs[2])]
    en = ns[xs.index(max(xs))]
    return soru(r, f"{ns[0]}, {ns[1]} ve {ns[2]} aynı uzunluktaki yolun sırasıyla {yaz[0]}, {yaz[1]} ve {yaz[2]} kadarını yürümüştür.<br>En fazla yolu kim yürümüştür?",
                en, [n for n in ns if n != en] + ['Hepsi eşit yol yürümüştür'], f"Hepsini aynı biçime çevir: {', '.join(ds(x) for x in xs)}. En büyük değer {ds(max(xs))}, yani {en}.")

@konu(G7, 'Rasyonel sayılarla işlemler')
def _(r):
    a, b = Fr(r.randint(1, 5), r.choice([2, 3, 4, 6])), Fr(r.randint(1, 5), r.choice([2, 3, 5]))
    c = Fr(r.choice([2, 3, 4, 6]), r.randint(1, 5))
    if c == 1: raise Atla
    dog = a + b * c; yanlis = (a + b) * c
    return soru(r, f"{ks(a)} + {ks(b)} · {ks(c)} işleminin sonucu kaçtır?", ks(dog),
                [ks(yanlis), ks(a * b + c), ks(a + b + c), ks(dog + 1)], f"Önce çarpma: {ks(b)} · {ks(c)} = {ks(b * c)}. Sonra toplama: {ks(a)} + {ks(b * c)} = {ks(dog)}. Soldan sağa yapılırsa yanlış olarak {ks(yanlis)} bulunur.")
@konu(G7, 'Rasyonel sayılarla işlemler')
def _(r):
    T = r.choice([60, 80, 120, 160, 240]); p = Fr(r.randint(1, 3), 4); q = Fr(r.randint(1, 2), 3)
    kul1 = T * p; kalan = T - kul1; kul2 = kalan * q; son = kalan - kul2
    if son.denominator != 1 or kul2.denominator != 1: raise Atla
    return soru(r, f"{T} litre su alan bir deponun {ks(p)}{ek(p, 'iyelik')} sabah kullanılmıştır. Kalan suyun {ks(q)}{ek(q, 'iyelik')} öğleden sonra kullanılmıştır.<br>Depoda kaç litre su kalmıştır?",
                ts(son.numerator), [ts(int(T - T * p - T * q)) if (T * q).denominator == 1 else '0', ts(int(kalan)), ts(int(kul2)), ts(int(son) + 10)],
                f"Sabah: {T} · {ks(p)} = {ks(kul1)} L, kalan {ks(kalan)} L. Öğleden sonra: {ks(kalan)} · {ks(q)} = {ks(kul2)} L. Kalan: {ks(kalan)} − {ks(kul2)} = {ks(son)} L. İkinci kesir, ilk kalan miktarın kesridir; deponun tamamının değil.")

@konu(G7, 'Eş küplerle yapılar ve görünümleri')
def _(r):
    n = r.randint(3, 7)
    dog = (n - 2) ** 3
    return soru(r, f"{n * n * n} eş birim küp kullanılarak bir kenarı {n} birim olan büyük bir küp yapılıyor. Büyük küpün tüm dış yüzeyleri boyanıyor.<br>Hiçbir yüzü boyanmamış kaç birim küp vardır?",
                dog, sayisal(dog, (n - 1) ** 3, n ** 3 - 6 * n * n, 6 * (n - 2) ** 2, (n - 2) ** 2), f"Boyanmayan küpler içteki küpü oluşturur. Her kenardan iki dış katman çıkar: ({n} − 2)³ = {n - 2}³ = {dog}.")
@konu(G7, 'Eş küplerle yapılar ve görünümleri')
def _(r):
    a, b, c = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
    tam = a * b * c; var = tam - r.randint(3, 8)
    return soru(r, f"Eş birim küplerle {a} × {b} × {c} boyutlarında dikdörtgenler prizması biçiminde bir yapı tamamlanmak isteniyor. Şu an yapıda {var} küp vardır.<br>Yapıyı tamamlamak için en az kaç küp gerekir?",
                tam - var, sayisal(tam - var, tam, 2 * (a * b + b * c + a * c) - var, a * b * c - a * b - var if a * b * c - a * b - var > 0 else tam + 1),
                f"Tam yapıdaki küp sayısı {a} · {b} · {c} = {tam}. Eksik: {tam} − {var} = {tam - var}.")

@konu(G7, 'Dikdörtgenler prizmasının yüzey alanı')
def _(r):
    a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(2, 12)
    if len({a, b, c}) < 3: raise Atla
    A = 2 * (a * b + b * c + a * c)
    return soru(r, f"Ayrıt uzunlukları {a} cm, {b} cm ve {c} cm olan dikdörtgenler prizmasının yüzey alanı kaç cm²'dir?",
                A, sayisal(A, a * b * c, A // 2, 4 * (a + b + c), 2 * a * b + b * c + a * c), f"Yüzey alanı = 2 · ({a}·{b} + {b}·{c} + {a}·{c}) = 2 · ({a * b} + {b * c} + {a * c}) = {A} cm².")
@konu(G7, 'Dikdörtgenler prizmasının yüzey alanı')
def _(r):
    a, b, h = r.randint(10, 40), r.randint(10, 30), r.randint(5, 20)
    A = a * b + 2 * (a * h + b * h)
    return soru(r, f"Taban ayrıtları {a} cm ve {b} cm, yüksekliği {h} cm olan <b>üstü açık</b> dikdörtgenler prizması biçiminde bir kutu kartondan yapılacaktır.<br>Kaç cm² karton gerekir? (Birleşme yerleri ihmal edilecek.)",
                A, sayisal(A, 2 * (a * b + a * h + b * h), 2 * a * b + 2 * (a * h + b * h) - a, 2 * (a * h + b * h), a * b * h),
                f"Üstü açık olduğu için bir taban eksik: {a}·{b} + 2·({a}·{h} + {b}·{h}) = {a * b} + {2 * (a * h + b * h)} = {A} cm².")

@konu(G7, 'Dikdörtgenler prizmasının hacmi ve hacim birimleri')
def _(r):
    a, b, h = r.choice([40, 50, 60, 80, 100]), r.choice([20, 25, 30, 40]), r.choice([30, 40, 50])
    su = r.choice([x for x in range(10, h, 5)])
    L = Fr(a * b * su, 1000)
    return soru(r, f"İç ölçüleri {a} cm × {b} cm × {h} cm olan bir akvaryuma {su} cm yüksekliğinde su konmuştur.<br>Akvaryumda kaç litre su vardır?",
                ds(L), [ds(Fr(a * b * h, 1000)), ds(L * 10), ds(L / 10), ds(L + 1)],
                f"Su hacmi = {a} · {b} · {su} = {a * b * su} cm³. 1 L = 1 dm³ = 1000 cm³ olduğundan {a * b * su} ÷ 1000 = {ds(L)} L.")
@konu(G7, 'Dikdörtgenler prizmasının hacmi ve hacim birimleri')
def _(r):
    m = Fr(r.randint(2, 95), r.choice([10, 100]))
    birim = r.choice(['m³', 'dm³'])
    if birim == 'm³': dog = m * 1000; yan = [m * 100, m * 10, m * 1000000]; c = '1 m³ = 1000 dm³ = 1000 L'
    else: dog = m; yan = [m * 1000, m / 10, m * 10]; c = '1 dm³ = 1 L'
    return soru(r, f"{ds(m)} {birim} kaç litredir?", ds(dog), [ds(y) for y in yan], f"{c} olduğundan {ds(m)} {birim} = {ds(dog)} L.")

@konu(G7, 'Yüzey alanı ve hacim problemleri')
def _(r):
    a, b, h = r.choice([10, 12, 15, 20]), r.choice([8, 10, 12]), r.randint(6, 15)
    A, B = r.choice([5, 6, 8, 10]), r.choice([4, 5, 6])
    V = a * b * h
    if V % (A * B): raise Atla
    H = V // (A * B)
    return soru(r, f"Taban ayrıtları {a} cm ve {b} cm olan dikdörtgenler prizması biçimindeki kapta {h} cm yüksekliğinde su vardır. Bu suyun tamamı taban ayrıtları {A} cm ve {B} cm olan başka bir prizma biçimindeki kaba boşaltılıyor (su taşmıyor).<br>İkinci kaptaki suyun yüksekliği kaç cm olur?",
                H, sayisal(H, h, V // (A * B * 2) if V % (A * B * 2) == 0 else H + 3, a * b * h // A if a * b * h % A == 0 else H + 4),
                f"Su hacmi değişmez: {a} · {b} · {h} = {V} cm³. İkinci kapta {A} · {B} · x = {V} ⇒ x = {V} ÷ {A * B} = {H} cm.")
@konu(G7, 'Yüzey alanı ve hacim problemleri')
def _(r):
    k = r.randint(2, 5); a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    n = (a * k) * (b * k) * (c * k) // k ** 3
    return soru(r, f"Ayrıtları {a * k} cm, {b * k} cm ve {c * k} cm olan dikdörtgenler prizması biçimindeki bir kutu, bir ayrıtı {k} cm olan küp biçimindeki şekerlerle boşluk kalmadan dolduruluyor.<br>Kutuya kaç şeker sığar?",
                n, sayisal(n, (a * k) * (b * k) * (c * k) // k, a * b * c * k, (a * k) * (b * k) * (c * k)),
                f"Her ayrıta sığan şeker: {a * k} ÷ {k} = {a}, {b * k} ÷ {k} = {b}, {c * k} ÷ {k} = {c}. Toplam {a} · {b} · {c} = {n}.")

@konu(G7, 'Sürekli veri, gösterimler ve merkezî eğilim')
def _(r):
    n = r.choice([5, 7])
    v = sorted(r.sample(range(10, 60), n))
    ss = v[:]; r.shuffle(ss)
    ne = r.choice(['ortanca', 'açıklık', 'aritmetik ortalama'])
    if ne == 'ortanca': dog = v[n // 2]; yan = [ss[n // 2], round(sum(v) / n), v[n // 2 + 1], v[-1] - v[0]]; c = f"Önce sırala: {', '.join(map(str, v))}. Ortadaki ({n // 2 + 1}.) değer {dog}."
    elif ne == 'açıklık': dog = v[-1] - v[0]; yan = [v[-1], ss[-1] - ss[0], v[-1] + v[0], v[n // 2]]; c = f"Açıklık = en büyük − en küçük = {v[-1]} − {v[0]} = {dog}."
    else:
        if sum(v) % n: raise Atla
        dog = sum(v) // n; yan = [v[n // 2], sum(v), dog + 2, dog - 3]; c = f"Toplam {sum(v)}, veri sayısı {n}: {sum(v)} ÷ {n} = {dog}."
    return soru(r, f"Bir koşu kulübündeki {n} sporcunun bir haftada koştuğu mesafeler (km): {', '.join(map(str, ss))}.<br>Bu verinin {ne}sı kaçtır?".replace('ortancası', 'ortancası').replace('açıklıksı', 'açıklığı').replace('ortalamasısı', 'ortalaması'),
                dog, yan, c)
@konu(G7, 'İstatistiksel sonuçları tartışma')
def _(r):
    v = sorted(r.sample(range(20, 40), 6)); ayk = r.randint(150, 300); v2 = v + [ayk]
    ort = Fr(sum(v2), 7); med = v2[3]
    if ort.denominator != 1: raise Atla
    fark = int(ort) - med
    return soru(r, f"Bir sınıftaki 7 öğrencinin bir haftalık harçlıkları (TL): {', '.join(map(str, v2))}.<br>Aritmetik ortalama ile ortanca arasındaki fark kaçtır ve hangisi sınıfın tipik harçlığını daha iyi temsil eder?",
                f'{fark}; ortanca', [f'{fark}; aritmetik ortalama', f'{fark + 10}; ortanca', f'{abs(int(ort) - v2[0])}; aritmetik ortalama'],
                f"Ortalama = {sum(v2)} ÷ 7 = {int(ort)}, ortanca = {med}. Fark {fark}. {ayk} TL aykırı değer ortalamayı büyütür; ortanca aykırı değerden etkilenmediği için tipik değeri daha iyi gösterir.")

@konu(G7, 'Yansıma dönüşümü')
def _(r):
    x, y = r.choice([v for v in range(-7, 8) if v]), r.choice([v for v in range(-7, 8) if v])
    if abs(x) == abs(y): raise Atla
    ek = r.choice(['x ekseni', 'y ekseni'])
    dog = (x, -y) if ek == 'x ekseni' else (-x, y)
    P = lambda p: f'({ts(p[0])}, {ts(p[1])})'
    yan = [P(p) for p in [(x, -y), (-x, y), (-x, -y), (y, x)] if p != dog]
    return soru(r, f"Koordinat düzlemindeki A{P((x, y))} noktasının {ek}ne göre yansıması olan noktanın koordinatları hangisidir?",
                P(dog), yan, f"{ek.capitalize()}ne göre yansımada {'x değişmez, y işaret değiştirir' if ek == 'x ekseni' else 'y değişmez, x işaret değiştirir'}: {P(dog)}.")
@konu(G7, 'Yansıma dönüşümü')
def _(r):
    x1 = r.randint(-6, -1); d = r.randint(1, 5); dog = x1 + 2 * d; m = x1 + d
    return soru(r, f"Sayı doğrusu üzerinde {ts(x1)} noktası, x = {ts(m)} doğrusuna göre yansıtılıyor.<br>Görüntü hangi noktadır?",
                ts(dog), sayisal(dog, -x1, m, 2 * m), f"{ts(x1)} noktasının {ts(m)}{ek(m, 'e')} uzaklığı {d}. Görüntü diğer tarafta aynı uzaklıkta: {ts(m)} + {d} = {ts(dog)}.")

@konu(G7, 'Orta dikme ve açıortay inşası')
def _(r):
    x = r.randint(2, 9); a, b = r.randint(2, 5), r.randint(1, 9)
    c = a + r.randint(1, 3); d = c * x - (a * x + b)
    if d <= 0: raise Atla
    PA = a * x + b
    return soru(r, f"P noktası [AB]'nin orta dikmesi üzerindedir. |PA| = {a}x + {b} cm ve |PB| = {c}x − {d} cm'dir.<br>|PA| kaç cm'dir?",
                PA, sayisal(PA, x, 2 * PA, a * x), f"Orta dikme üzerindeki her nokta A ve B'ye eşit uzaklıktadır: {a}x + {b} = {c}x − {d} ⇒ x = {x}. |PA| = {a}·{x} + {b} = {PA} cm.")
@konu(G7, 'Orta dikme ve açıortay inşası')
def _(r):
    t = r.randint(4, 30); a = r.randint(2, 5); k = r.randint(5, 20)
    yarim = a * t + k; m = k - t  # (a+1)t + m = yarim
    if 2 * yarim > 160 or m == 0: raise Atla
    return soru(r, f"[OC, AOB açısının açıortayıdır. m(AOC) = ({lin(a, k)})° ve m(COB) = ({lin(a + 1, m)})°'dir.<br>m(AOB) kaç derecedir?",
                f'{2 * yarim}°', [f'{yarim}°', f'{t}°', f'{2 * yarim + 10}°', f'{180 - 2 * yarim}°'],
                f"Açıortay açıyı iki eş parçaya böler: {lin(a, k)} = {lin(a + 1, m)} ⇒ x = {t}. m(AOC) = {yarim}°, m(AOB) = 2 · {yarim} = {2 * yarim}°.")

@konu(G7, 'Üçgende kenarortay, açıortay ve yükseklik')
def _(r):
    x = r.randint(2, 9); a = r.randint(2, 4); b = r.randint(1, 8); c = a + 1; d = c * x - (a * x + b)
    if d <= 0: raise Atla
    BD = a * x + b
    return soru(r, f"ABC üçgeninde [AD] kenarortaydır (D, [BC] üzerindedir). |BD| = {a}x + {b} cm ve |DC| = {c}x − {d} cm'dir.<br>|BC| kaç cm'dir?",
                2 * BD, sayisal(2 * BD, BD, x, 3 * BD), f"Kenarortay karşı kenarı iki eş parçaya ayırır: {a}x + {b} = {c}x − {d} ⇒ x = {x}. |BD| = {BD}, |BC| = 2 · {BD} = {2 * BD} cm.")
@konu(G7, 'Üçgende kenarortay, açıortay ve yükseklik')
def _(r):
    a = r.randint(4, 20); h = r.randint(3, 15); A = a * h
    if A % 2: raise Atla
    return soru(r, f"Alanı {A // 2} cm² olan ABC üçgeninde |BC| = {a} cm'dir.<br>A köşesinden [BC]'ye çizilen yüksekliğin uzunluğu kaç cm'dir?",
                h, sayisal(h, Fr(A, 2) / a if (Fr(A, 2) / a).denominator == 1 else h + 3, A, a), f"Alan = taban · yükseklik ÷ 2 ⇒ {A // 2} = {a} · h ÷ 2 ⇒ h = {A} ÷ {a} = {h} cm.")
@konu(G7, 'Üçgende kenarortay, açıortay ve yükseklik')
def _(r):
    B, C = r.randint(30, 80), r.randint(30, 80)
    A = 180 - B - C
    if A <= 10 or A % 2: raise Atla
    return soru(r, f"ABC üçgeninde m(B) = {B}° ve m(C) = {C}°'dir. A köşesinden çizilen açıortay [BC]'yi D noktasında kesiyor.<br>m(BAD) kaç derecedir?",
                f'{A // 2}°', [f'{A}°', f'{(180 - B) // 2}°', f'{A // 2 + 10}°', f'{90 - B}°'], f"m(A) = 180 − {B} − {C} = {A}°. Açıortay ikiye böler: {A} ÷ 2 = {A // 2}°.")

@konu(G7, 'Oran')
def _(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    if math.gcd(a, b) != 1 or a == b: raise Atla
    k = r.randint(5, 40) * 10; T = (a + b) * k
    return soru(r, f"{T} TL, iki kardeş arasında {a}{ek(a, 'e')} {b} oranında paylaştırılıyor.<br>Büyük payı alan kaç TL alır?",
                max(a, b) * k, sayisal(max(a, b) * k, T // 2, min(a, b) * k, T // max(a, b) if T % max(a, b) == 0 else T // 3),
                f"Toplam {a} + {b} = {a + b} pay; bir pay {T} ÷ {a + b} = {k} TL. Büyük pay {max(a, b)} · {k} = {max(a, b) * k} TL.")
@konu(G7, 'Oran')
def _(r):
    p1, n1, p2, n2 = r.choice([24, 30, 36, 45]), r.choice([4, 6]), r.choice([40, 50, 56, 63]), r.choice([7, 8, 10])
    b1, b2 = Fr(p1, n1), Fr(p2, n2)
    if b1 == b2: raise Atla
    uc = 'Birinci paket' if b1 < b2 else 'İkinci paket'
    return soru(r, f"Birinci pakette {n1} kalem {p1} TL'ye, ikinci pakette {n2} kalem {p2} TL'ye satılıyor.<br>Bir kalemin fiyatına göre hangisi daha ucuzdur ve kalem başına fark kaç TL'dir?",
                f'{uc}, {ds(abs(b1 - b2))} TL', [f"{'İkinci paket' if uc == 'Birinci paket' else 'Birinci paket'}, {ds(abs(b1 - b2))} TL", f'{uc}, {abs(p1 - p2)} TL', f'{uc}, {ds(abs(b1 - b2) + 1)} TL'],
                f"Birim fiyatlar: {p1} ÷ {n1} = {ds(b1)} TL, {p2} ÷ {n2} = {ds(b2)} TL. Fark {ds(abs(b1 - b2))} TL; {'birinci' if uc.startswith('Birinci') else 'ikinci'} paket daha ucuz.")

@konu(G7, 'Orantı ve doğru orantı')
def _(r):
    n1 = r.randint(2, 6); bf = r.randint(3, 15) * 5; n2 = r.randint(7, 15)
    return soru(r, f"{n1} kg elma {n1 * bf} TL'dir.<br>Aynı fiyattan {n2} kg elma kaç TL'dir?",
                n2 * bf, sayisal(n2 * bf, n1 * bf + n2, n1 * bf * n2, (n2 - n1) * bf), f"1 kg = {n1 * bf} ÷ {n1} = {bf} TL. {n2} kg = {n2} · {bf} = {n2 * bf} TL (doğru orantı).")
@konu(G7, 'Orantı ve doğru orantı')
def _(r):
    a = r.randint(2, 5); b = r.randint(3, 8); k = r.randint(2, 6)
    if a == b: raise Atla
    x = b * k
    return soru(r, f"{a} / {b} = {a * k} / x orantısında x kaçtır?".replace(f'{a} / {b}', f'{{{{{a}/{b}}}}}').replace(f'{a * k} / x', f'{{{{{a * k}/x}}}}'),
                x, sayisal(x, a * k * a // b if a * k * a % b == 0 else x + 5, b + k, a * k + b), f"İçler dışlar çarpımı: {a} · x = {b} · {a * k} ⇒ x = {b * a * k} ÷ {a} = {x}.")

@konu(G7, 'Olay, tümleyen ve eş olasılık')
def _(r):
    n = r.choice([10, 12, 15, 20, 24, 30])
    tip = r.choice(['asal', 'çift', '3 ün katı'])
    asal = lambda v: v > 1 and all(v % i for i in range(2, int(v ** .5) + 1))
    f = {'asal': asal, 'çift': lambda v: v % 2 == 0, '3 ün katı': lambda v: v % 3 == 0}[tip]
    k = sum(f(v) for v in range(1, n + 1)); P = Fr(n - k, n)
    ad = {'asal': 'asal sayı', 'çift': 'çift sayı', '3 ün katı': "3'ün katı"}[tip]
    return soru(r, f"1'den {n}{ek(n, 'e')} kadar numaralandırılmış eş kartlardan rastgele biri çekiliyor.<br>Çekilen kartın {ad} <b>olmama</b> olasılığı kaçtır?",
                ks(P), [ks(Fr(k, n)), ks(Fr(n - k - 1, n)) if n - k > 1 else ks(Fr(1, n)), ks(Fr(1, k)) if k else '0', ks(Fr(n - k, n + 1))],
                f"1–{n} arasında {k} tane {ad} var. P({ad}) = {ks(Fr(k, n))}. Tümleyen: 1 − {ks(Fr(k, n))} = {ks(P)}.")
@konu(G7, 'Olay, tümleyen ve eş olasılık')
def _(r):
    k, m, y = r.randint(2, 8), r.randint(2, 8), r.randint(2, 8)
    T = k + m + y; renk = r.choice([('kırmızı', k), ('mavi', m), ('yeşil', y)])
    P = Fr(renk[1], T)
    return soru(r, f"Bir torbada {k} kırmızı, {m} mavi ve {y} yeşil top vardır. Torbadan rastgele bir top çekiliyor.<br>Topun {renk[0]} olma olasılığı kaçtır?",
                ks(P), [ks(Fr(renk[1], T - renk[1])), ks(Fr(1, 3)), ks(1 - P), ks(Fr(renk[1] + 1, T))],
                f"Toplam top {T}, {renk[0]} top {renk[1]}. Olasılık = {renk[1]}/{T} = {ks(P)}.")

@konu(G7, 'Ayrık olan ve olmayan olaylar')
def _(r):
    n = r.choice([20, 24, 30, 36, 40]); a, b = r.sample([2, 3, 4, 5, 6], 2)
    A = {v for v in range(1, n + 1) if v % a == 0}; B = {v for v in range(1, n + 1) if v % b == 0}
    U = len(A | B); kes = len(A & B)
    return soru(r, f"1'den {n}{ek(n, 'e')} kadar numaralı eş toplardan rastgele biri çekiliyor. A: \"{a}{ek(a, 'in')} katı gelmesi\", B: \"{b}{ek(b, 'in')} katı gelmesi\" olaylarıdır.<br>A <b>veya</b> B olayının olma olasılığı kaçtır?",
                ks(Fr(U, n)), [ks(Fr(len(A) + len(B), n)), ks(Fr(kes, n)), ks(Fr(U - 1, n)), ks(Fr(len(A), n))],
                f"A'da {len(A)}, B'de {len(B)} sayı var; ikisinde birden olan {kes} sayı ({'ayrık değiller' if kes else 'ayrık olaylar'}). {len(A)} + {len(B)} − {kes} = {U}. Olasılık {U}/{n} = {ks(Fr(U, n))}.")

@konu(G7, 'Cebirsel ifadelerle işlemler')
def _(r):
    a, b, c, d, e, f = r.randint(2, 6), r.randint(1, 9), r.randint(2, 5), r.randint(2, 6), r.randint(1, 9), 0
    k1 = a * b - c * d; k0 = a * e + c * r.randint(1, 1) * 0
    s0 = a * e + c * e  # a(bx + e) − c(dx − e)
    x = lin
    if k1 == 0 or b == 1 or d == 1: raise Atla
    return soru(r, f"{a}({b}x + {e}) − {c}({d}x − {e}) ifadesinin en sade hâli hangisidir?",
                x(k1, s0), [x(k1, a * e - c * e), x(a * b + c * d, s0), x(k1, a * e - c * e if a * e - c * e != s0 else s0 + 1), x(a * b - d, a * e + e)],
                f"Dağıt: {a * b}x + {a * e} − {c * d}x + {c * e}. (−{c} ile −{e}{ek(e, 'in')} çarpımı +{c * e}.) Benzer terimler: {x(k1, s0)}.")

@konu(G7, 'Denklemler ve eşitsizlikler')
def _(r):
    x = r.randint(-8, 12); a, c = r.sample(range(2, 9), 2); b = r.randint(-10, 15); d = a * x + b - c * x
    return soru(r, f"{a}x {'+' if b >= 0 else '−'} {abs(b)} = {c}x {'+' if d >= 0 else '−'} {abs(d)} denkleminin çözümü kaçtır?",
                ts(x), sayisal(x, -x, x + 3, (d + b) // (a - c) if (a - c) and (d + b) % (a - c) == 0 else x - 4),
                f"Bilinmeyenleri bir tarafa, sayıları diğer tarafa topla: {a}x − {c}x = {ts(d)} − {par(b)} ⇒ {lin(a - c, 0)} = {ts(d - b)} ⇒ x = {ts(x)}.")
@konu(G7, 'Denklemler ve eşitsizlikler')
def _(r):
    c = r.randint(6, 14); k = r.randint(3, 5); yil = r.randint(2, 8)
    # baba k katı çocuk; yil sonra toplam
    b = k * c; T = b + c + 2 * yil
    return soru(r, f"Bir annenin yaşı kızının yaşının {k} katıdır. {yil} yıl sonra yaşlarının toplamı {T} olacaktır.<br>Kızın şimdiki yaşı kaçtır?",
                c, sayisal(c, (T - yil) // (k + 1) if (T - yil) % (k + 1) == 0 else c + 3, T // (k + 1) if T % (k + 1) == 0 else c - 2, c + yil),
                f"Kız x, anne {k}x. {yil} yıl sonra (x + {yil}) + ({k}x + {yil}) = {T} ⇒ {k + 1}x = {T - 2 * yil} ⇒ x = {c}. Her ikisinin yaşı {yil} artar; toplam {2 * yil} artar.")

@konu(G7, 'Sayı özellikleri, ispat ve algoritmalar')
def _(r):
    m, a, d = r.randint(2, 5), r.randint(1, 9), r.choice([2, 3])
    g = r.randint(2, 15)
    if (m * g + a) % d: raise Atla
    out = (m * g + a) // d
    return soru(r, f"Bir algoritmanın adımları: <br>1) Sayıyı {m} ile çarp. 2) Sonuca {a} ekle. 3) Sonucu {d}{ek(d, 'e')} böl. 4) Sonucu yaz.<br>Algoritmanın yazdığı sayı {out} ise başlangıçtaki sayı kaçtır?",
                g, sayisal(g, (out - a) // m if (out - a) % m == 0 else g + 2, (out * d + a) // m if (out * d + a) % m == 0 else g + 3, out * d),
                f"Adımları tersten uygula: {out} · {d} = {out * d}; {out * d} − {a} = {out * d - a}; {out * d - a} ÷ {m} = {g}.")
@konu(G7, 'Sayı özellikleri, ispat ve algoritmalar')
def _(r):
    n = r.randint(3, 6); t = 2 * n * (n + 1) // 2  # ilk n çift sayının toplamı n(n+1)
    k = r.randint(8, 30); dog = k * (k + 1)
    return soru(r, f"İlk n pozitif çift sayının toplamı n · (n + 1) formülüyle bulunabilir. Örneğin ilk {n} çift sayının toplamı {n} · {n + 1} = {n * (n + 1)}.<br>2 + 4 + 6 + … + {2 * k} toplamı kaçtır?",
                dog, sayisal(dog, 2 * k * (2 * k + 1), k * k, (2 * k) * (2 * k + 1) // 2), f"Son terim {2 * k} olduğundan {k} çift sayı toplanıyor: {k} · {k + 1} = {dog}.")

@konu(G7, 'Dairenin ve daire diliminin alanı')
def _(r):
    rr = r.randint(2, 15); A = 3 * rr * rr
    return soru(r, f"Yarıçapı {rr} cm olan dairenin alanı kaç cm²'dir? (π yerine 3 alınız.)", A, sayisal(A, 2 * 3 * rr, 3 * rr, (3 * rr) ** 2, 3 * 2 * rr * 2 * rr // 2),
                f"Alan = π · r² = 3 · {rr}² = 3 · {rr * rr} = {A} cm². (2πr çevre formülüdür.)")
@konu(G7, 'Dairenin ve daire diliminin alanı')
def _(r):
    rr = r.choice([2, 4, 6, 8, 10, 12]); a = r.choice([30, 45, 60, 90, 120, 150, 240, 270])
    A = Fr(3 * rr * rr * a, 360)
    if A.denominator != 1: raise Atla
    return soru(r, f"Yarıçapı {rr} cm olan bir dairenin merkez açısı {a}° olan diliminin alanı kaç cm²'dir? (π = 3)",
                int(A), sayisal(int(A), 3 * rr * rr, int(Fr(2 * 3 * rr * a, 360)) if Fr(2 * 3 * rr * a, 360).denominator == 1 else int(A) + 6, 3 * rr * rr - int(A)),
                f"Dilim alanı = π r² · (a/360) = 3 · {rr * rr} · {a}/360 = {int(A)} cm².")

@konu(G7, 'Eşkenar dörtgen ve yamuğun alanı')
def _(r):
    e, f = r.randint(3, 20), r.randint(3, 20)
    if (e * f) % 2: raise Atla
    return soru(r, f"Köşegen uzunlukları {e} cm ve {f} cm olan eşkenar dörtgenin alanı kaç cm²'dir?", e * f // 2, sayisal(e * f // 2, e * f, e + f, 2 * (e + f)),
                f"Eşkenar dörtgende alan = köşegenlerin çarpımı ÷ 2 = {e} · {f} ÷ 2 = {e * f // 2} cm².")
@konu(G7, 'Eşkenar dörtgen ve yamuğun alanı')
def _(r):
    a, c, h = r.randint(8, 25), r.randint(3, 15), r.randint(3, 12)
    if a == c or ((a + c) * h) % 2: raise Atla
    A = (a + c) * h // 2
    return soru(r, f"Paralel kenarları {a} m ve {c} m, bu kenarlar arasındaki uzaklık {h} m olan yamuk biçimindeki bahçenin alanı kaç m²'dir?",
                A, sayisal(A, (a + c) * h, a * c * h // 2 if a * c * h % 2 == 0 else A + 5, a * h), f"Yamuğun alanı = (alt taban + üst taban) · yükseklik ÷ 2 = ({a} + {c}) · {h} ÷ 2 = {A} m².")

# ================================================================ 8. SINIF
G8 = {}
ASAL = [2, 3, 5, 7, 11, 13]
def carpan_yaz(d): return ' · '.join(us(p, e) if e > 1 else str(p) for p, e in sorted(d.items()))

@konu(G8, 'Çarpanlar ve asal çarpanlara ayırma')
def _(r):
    ps = r.sample(ASAL[:4], r.choice([2, 3])); d = {p: r.randint(1, 3) for p in ps}
    n = math.prod(p ** e for p, e in d.items())
    if n > 3000: raise Atla
    y1 = dict(d); k = r.choice(ps); y1[k] += 1
    y2 = {p: e for p, e in d.items()}; y2[ps[0]] = max(1, d[ps[0]] - 1) if d[ps[0]] > 1 else d[ps[0]] + 2
    return soru(r, f"{n} sayısının asal çarpanlarına ayrılmış hâli hangisidir?", carpan_yaz(d),
                [carpan_yaz(y1), carpan_yaz(y2), ' · '.join(str(p * e) for p, e in sorted(d.items())), carpan_yaz({**d, 9 if 3 not in d else 4: 1}) if True else ''],
                f"{n} sayısını en küçük asal sayıdan başlayarak art arda böl: {n} = {carpan_yaz(d)}. Kontrol: {' · '.join(str(p ** e) for p, e in sorted(d.items()))} = {n}. Diğer seçeneklerde ya çarpım {n} etmez ya da asal olmayan çarpan vardır.")
@konu(G8, 'Çarpanlar ve asal çarpanlara ayırma')
def _(r):
    d = {p: r.randint(1, 3) for p in r.sample([2, 3, 5, 7], 2)}
    n = math.prod(p ** e for p, e in d.items()); b = math.prod(e + 1 for e in d.values())
    return soru(r, f"{n} = {carpan_yaz(d)} olduğuna göre {n} sayısının kaç tane pozitif tam sayı çarpanı (böleni) vardır?",
                b, sayisal(b, sum(d.values()), math.prod(d.values()), len(d), b + 2), f"Üslere 1 ekleyip çarp: {' · '.join(f'({e} + 1)' for e in d.values())} = {b}.")

@konu(G8, 'EBOB, EKOK ve aralarında asal sayılar')
def _(r):
    a, b = r.randint(2, 8) * 6, r.randint(2, 8) * 6 + r.choice([0, 12])
    if a == b: raise Atla
    g = math.gcd(a, b)
    n = a * b // (g * g)
    return soru(r, f"Boyutları {a} cm ve {b} cm olan dikdörtgen biçimindeki bir duvar, hiç boşluk kalmadan ve kesilmeden eş kare fayanslarla kaplanacaktır.<br>Bu iş için <b>en az</b> kaç fayans gerekir?",
                n, sayisal(n, a * b // 4, g, a * b // math.lcm(a, b), n * 4), f"En az fayans için fayans kenarı en büyük olmalı: EBOB({a}, {b}) = {g} cm. Fayans sayısı ({a} ÷ {g}) · ({b} ÷ {g}) = {a // g} · {b // g} = {n}.")
@konu(G8, 'EBOB, EKOK ve aralarında asal sayılar')
def _(r):
    a, b = r.sample([10, 12, 15, 18, 20, 24, 30, 40, 45], 2); L = math.lcm(a, b)
    s = r.randint(7, 9); dk = s * 60 + L
    if dk >= 24 * 60 or L > 360: raise Atla
    saat = f'{dk // 60:02d}.{dk % 60:02d}'
    yan = [f'{(s * 60 + a * b) // 60:02d}.{(s * 60 + a * b) % 60:02d}', f'{(s * 60 + math.gcd(a, b)) // 60:02d}.{(s * 60 + math.gcd(a, b)) % 60:02d}', f'{(dk + 30) // 60:02d}.{(dk + 30) % 60:02d}', f'{(dk + L) // 60:02d}.{(dk + L) % 60:02d}']
    return soru(r, f"Bir duraktan A hattı otobüsleri {a} dakikada bir, B hattı otobüsleri {b} dakikada bir kalkıyor. İki otobüs saat {s:02d}.00'da birlikte kalkmıştır.<br>İki otobüs bir sonraki sefer saat kaçta birlikte kalkar?",
                saat, yan, f"Birlikte kalkış aralığı EKOK({a}, {b}) = {L} dakika. {s:02d}.00 + {L} dk = {saat}.")

@konu(G8, 'Tam sayıların kuvvetleri')
def _(r):
    a = r.randint(2, 5); n = r.randint(2, 5)
    tip = r.choice(['p', 'm'])
    if tip == 'p': ifade = f'(−{a})<sup>{n}</sup>'; dog = (-a) ** n
    else: ifade = f'−{a}<sup>{n}</sup>'; dog = -(a ** n)
    return soru(r, f"{ifade} ifadesinin değeri kaçtır?", ts(dog), [ts(-dog), ts(-a * n), ts(a * n), ts(dog + a)],
                f"{'Parantez içindeki −' + str(a) + ' sayısı ' + str(n) + ' kez çarpılır; ' + ('çift' if n % 2 == 0 else 'tek') + ' kuvvette işaret ' + ('+' if n % 2 == 0 else '−') + ' olur' if tip == 'p' else 'Üs yalnız ' + str(a) + ' sayısına aittir: −(' + str(a) + '<sup>' + str(n) + '</sup>)'} = {ts(dog)}.")
@konu(G8, 'Tam sayıların kuvvetleri')
def _(r):
    a = r.randint(2, 10); n = r.choice([1, 2, 3])
    dog = Fr(1, a ** n)
    return soru(r, f"{a}<sup>−{n}</sup> ifadesinin değeri kaçtır?", ks(dog), [ts(-(a ** n)), ts(-a * n), ks(Fr(-1, a ** n)), ks(Fr(1, a * n))] if a * n != a ** n else [ts(-(a ** n)), ks(Fr(-1, a ** n)), ts(a ** n), ks(Fr(1, a * n + 1))],
                f"Negatif üs, tabanın çarpmaya göre tersini alır: {a}<sup>−{n}</sup> = 1 / {a}<sup>{n}</sup> = {ks(dog)}. Sonuç negatif olmaz.")

@konu(G8, 'Üslü ifadelerle işlemler')
def _(r):
    m, n, k = r.randint(2, 9), r.randint(-4, 9), r.randint(1, 8); a = r.choice([2, 3, 5, 7, 10])
    e = m + n - k
    return soru(r, f"{us(a, m)} · {us(a, n)} ÷ {us(a, k)} işleminin sonucu hangisidir?", us(a, e),
                [us(a, m * n - k), us(a, m + n + k), us(a, m - n - k), us(a * a, e)], f"Tabanlar aynı: çarpmada üsler toplanır, bölmede çıkarılır. {m} + {par(n)} − {k} = {ts(e)} ⇒ {us(a, e)}.")
@konu(G8, 'Üslü ifadelerle işlemler')
def _(r):
    x, y = r.randint(1, 6), r.randint(1, 5); e = x + 2 * y; t = r.choice([3, 4])
    k = 3 * x + t * y if False else None
    return soru(r, f"{us(2, x)} · {us(4, y)} çarpımı 2'nin kaçıncı kuvvetidir?", e, sayisal(e, x + y, x * 2 * y, 2 * (x + y)),
                f"4 = 2² olduğundan {us(4, y)} = {us(2, 2 * y)}. {us(2, x)} · {us(2, 2 * y)} = {us(2, e)}.")

@konu(G8, 'Ondalık gösterimler ve bilimsel gösterim')
def _(r):
    m = r.randint(11, 99); e = r.randint(4, 9)
    n = m * 10 ** (e - 1)
    s_ = f'{n:,}'.replace(',', '.')
    a = Fr(m, 10)
    return soru(r, f"Bir ülkenin nüfusu {s_} kişidir. Bu sayının bilimsel gösterimi hangisidir?", f'{ds(a)} · 10<sup>{e}</sup>',
                [f'{m} · 10<sup>{e - 1}</sup>', f'{ds(a)} · 10<sup>{e - 1}</sup>', f'{ds(a)} · 10<sup>{e + 1}</sup>', f'{ds(a / 10)} · 10<sup>{e + 1}</sup>'],
                f"Bilimsel gösterimde katsayı 1 ile 10 arasında olmalı: {ds(a)}. Virgül {e} basamak sola kaydı: {ds(a)} · 10<sup>{e}</sup>.")
@konu(G8, 'Ondalık gösterimler ve bilimsel gösterim')
def _(r):
    m = r.randint(11, 99); e = r.randint(3, 7)
    x = Fr(m, 10 ** (e + 1)); a = Fr(m, 10)
    return soru(r, f"Bir bakterinin boyu {ds(x)} metredir. Bu uzunluğun bilimsel gösterimi hangisidir?", f'{ds(a)} · 10<sup>−{e}</sup>',
                [f'{ds(a)} · 10<sup>{e}</sup>', f'{ds(a)} · 10<sup>−{e + 1}</sup>', f'{m} · 10<sup>−{e}</sup>', f'{ds(a)} · 10<sup>−{e - 1}</sup>'],
                f"Virgülü sıfır olmayan ilk rakamın sağına getirmek için {e} basamak sağa kaydırırız; bu yüzden üs −{e}: {ds(a)} · 10<sup>−{e}</sup>.")

@konu(G8, 'Tam kare sayılar ve karekök')
def _(r):
    n = r.randint(2, 180)
    k = math.isqrt(n)
    if k * k == n: raise Atla
    return soru(r, f"√{n} hangi iki ardışık doğal sayı arasındadır?", f'{k} ile {k + 1}', [f'{k + 1} ile {k + 2}', f'{k - 1} ile {k}', f'{n // 2} ile {n // 2 + 1}', f'{k + 2} ile {k + 3}'],
                f"{k}² = {k * k} &lt; {n} &lt; {(k + 1) ** 2} = {k + 1}² olduğundan {k} &lt; √{n} &lt; {k + 1}.")
@konu(G8, 'Tam kare sayılar ve karekök')
def _(r):
    k = r.randint(4, 25); A = k * k
    return soru(r, f"Alanı {A} m² olan kare biçimindeki bir odanın çevresi kaç metredir?", 4 * k, sayisal(4 * k, k, A // 4 if A % 4 == 0 else 4 * k + 4, 2 * k),
                f"Kenar = √{A} = {k} m. Çevre = 4 · {k} = {4 * k} m.")

@konu(G8, 'Kareköklü ifadelerle işlemler')
def _(r):
    b = r.choice([2, 3, 5, 6, 7]); a = r.randint(2, 6)
    n = a * a * b
    return soru(r, f"√{n} ifadesi a√b biçiminde yazıldığında a + b kaçtır? (b en küçük doğal sayı)", a + b, sayisal(a + b, a * a + b, a * b, n),
                f"√{n} = √({a * a} · {b}) = {a}√{b}. a + b = {a} + {b} = {a + b}.")
@konu(G8, 'Kareköklü ifadelerle işlemler')
def _(r):
    b = r.choice([2, 3, 5]); x, y, z = r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)
    k = x - (y if False else 0)
    # √(x²b) + √(y²b) − √(z²b)
    s = x + y - z
    if s == 0: raise Atla
    kok_ = lambda c: f'{"−" if c < 0 else ""}{abs(c) if abs(c) != 1 else ""}√{b}'
    return soru(r, f"√{x * x * b} + √{y * y * b} − √{z * z * b} işleminin sonucu hangisidir?", kok_(s),
                [kok_(s + 1), f'√{x * x * b + y * y * b - z * z * b}' if x * x + y * y - z * z > 0 else kok_(s - 1), kok_(x + y + z), kok_(-s)],
                f"Her terimi sadeleştir: {kok_(x)} + {kok_(y)} − {kok_(z)}. Kökler aynı olduğu için katsayılar toplanır: {kok_(s)}. Kökün içleri toplanamaz.")

@konu(G8, 'Ondalık ifadelerin karekökü ve gerçek sayılar')
def _(r):
    k = r.randint(2, 19)
    if k % 10 == 0: raise Atla
    tip = r.choice([100, 10000])
    x = Fr(k * k, tip); dog = Fr(k, int(math.isqrt(tip)))
    return soru(r, f"√{ds(x)} ifadesinin değeri kaçtır?", ds(dog), [ds(dog * 10), ds(dog / 10), ds(x / 2), ds(dog + Fr(1, 10))],
                f"{ds(x)} = {k * k}/{tip} ⇒ √{ds(x)} = √{k * k} / √{tip} = {k}/{math.isqrt(tip)} = {ds(dog)}.")
@konu(G8, 'Ondalık ifadelerin karekökü ve gerçek sayılar')
def _(r):
    kare = r.sample([4, 9, 16, 25, 36, 49, 64, 81, 100], 3); ir = r.choice([2, 3, 5, 6, 7, 8, 10, 12, 15, 20])
    sec = [f'√{kare[0]}', f'√{ds(Fr(kare[1], 100))}', ks(Fr(-kare[2], 7)), f'√{ir}']
    return soru(r, "Aşağıdakilerden hangisi <b>irrasyonel</b> bir sayıdır?", f'√{ir}', sec[:3],
                f"√{kare[0]} = {math.isqrt(kare[0])}, √{ds(Fr(kare[1], 100))} = {ds(Fr(math.isqrt(kare[1]), 10))} ve {ks(Fr(-kare[2], 7))} kesir olarak yazılabilir (rasyonel). {ir} tam kare olmadığından √{ir} irrasyoneldir.")

@konu(G8, 'Çizgi ve sütun grafikleri')
def _(r):
    ay = ['Oca', 'Şub', 'Mar', 'Nis', 'May']; v = [r.randint(3, 20) * 5 for _ in ay]
    i, j = r.sample(range(5), 2)
    if i > j: i, j = j, i
    art = v[j] - v[i]
    TAM = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs']
    return soru(r, line_chart('Bir kütüphaneden ödünç alınan kitap sayısı', ay, v) + f"Grafiğe göre {TAM[i]} ayından {TAM[j]} ayına ödünç alınan kitap sayısı nasıl değişmiştir?",
                f"{abs(art)} {'arttı' if art > 0 else 'azaldı'}" if art else 'değişmedi', [f"{abs(art)} {'azaldı' if art > 0 else 'arttı'}" if art else '5 arttı', f"{abs(art) + 5} {'arttı' if art > 0 else 'azaldı'}", f"{v[i] + v[j]} {'arttı' if art > 0 else 'azaldı'}", 'değişmedi' if art else '10 azaldı'],
                f"{TAM[i]}: {v[i]}, {TAM[j]}: {v[j]}. Fark {v[j]} − {v[i]} = {ts(art)}.")
@konu(G8, 'Çizgi ve sütun grafikleri')
def _(r):
    sb = ['8-A', '8-B', '8-C', '8-D']; v = [r.randint(4, 20) for _ in sb]
    if sum(v) % 4: raise Atla
    o = sum(v) // 4; ust = sum(x > o for x in v)
    return soru(r, bars('Şubelere göre kütüphaneye üye öğrenci sayısı', sb, v) + "Grafikteki şubelerin ortalama üye sayısı kaçtır ve kaç şubenin üye sayısı bu ortalamanın üstündedir?",
                f'{o}; {ust}', [f'{o}; {4 - ust}' if 4 - ust != ust else f'{o}; {ust + 1}', f'{o + 2}; {max(0, ust - 1)}', f'{o - 2}; {ust + 1}', f'{sum(v)}; {ust}'],
                f"Toplam {' + '.join(map(str, v))} = {sum(v)}, ortalama {sum(v)} ÷ 4 = {o}. {o}{ek(o, 'den')} büyük olanlar: {ust} şube.")

@konu(G8, 'Grafikler arası dönüşümler')
def _(r):
    ad = ['Futbol', 'Basketbol', 'Voleybol', 'Yüzme']; v = [r.randint(2, 15) * 2 for _ in ad]
    T = sum(v); i = r.randrange(4); a = Fr(v[i] * 360, T)
    if a.denominator != 1: raise Atla
    return soru(r, tablo(['Spor dalı', 'Öğrenci sayısı'], *[[x, y] for x, y in zip(ad, v)]) + f"Bu tablo daire grafiğine dönüştürülürse {ad[i]} dilimine ait merkez açı kaç derece olur?",
                f'{int(a)}°', [f'{v[i]}°', f'{int(a) + 10}°', f'{round(v[i] * 100 / T)}°', f'{360 // 4}°'] if int(a) != 90 else [f'{v[i]}°', '100°', '80°', '45°'],
                f"Toplam {T} öğrenci 360°'ye karşılık gelir. {ad[i]}: {v[i]} / {T} · 360° = {int(a)}°.")

@konu(G8, 'Olası durumlar ve eşit şans')
def _(r):
    n1, n2 = r.randint(2, 5), r.randint(2, 6)
    return soru(r, f"Bir lokantada {n1} çeşit çorba ve {n2} çeşit ana yemek vardır. Bir çorba ve bir ana yemekten oluşan kaç farklı menü seçilebilir?",
                n1 * n2, sayisal(n1 * n2, n1 + n2, n1 * n2 * 2, n1 ** n2), f"Her çorba her ana yemekle eşleşebilir: {n1} · {n2} = {n1 * n2}.")
@konu(G8, 'Olası durumlar ve eşit şans')
def _(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    tor = [(a, a), (a, b), (a + 1, a), (b, a + 2)]
    if a == b: raise Atla
    sec = [f'{x} sarı, {y} mavi' for x, y in tor]
    return soru(r, "Hangi torbadan rastgele bir top çekildiğinde sarı ve mavi gelme olasılıkları <b>eşittir</b>?", sec[0], sec[1:],
                f"Eşit şans için iki rengin top sayısı eşit olmalıdır: {a} sarı, {a} mavi.")

@konu(G8, 'Basit bir olayın olasılığını hesaplama')
def _(r):
    m, k = r.randint(2, 9), r.randint(1, 5); x = r.randint(2, 10)
    T = m + k + x; P = Fr(m, T)
    return soru(r, f"Bir torbada {m} mavi, {k} kırmızı ve bir miktar beyaz bilye vardır. Rastgele çekilen bir bilyenin mavi olma olasılığı {ks(P)} olduğuna göre torbada kaç beyaz bilye vardır?",
                x, sayisal(x, P.denominator - m if P.denominator - m - k != x else x + 1, P.denominator, T), f"Mavi olasılığı {m}/{T} = {ks(P)} olmalı ⇒ toplam {T} bilye. Beyaz: {T} − {m} − {k} = {x}.")
@konu(G8, 'Basit bir olayın olasılığını hesaplama')
def _(r):
    kelime = r.choice(['MATEMATİK', 'OLASILIK', 'ORTAOKUL', 'İSTATİSTİK', 'KAREKÖK', 'ÖZDEŞLİK'])
    harf = r.choice(sorted(set(kelime)))
    k = kelime.count(harf); P = Fr(k, len(kelime))
    return soru(r, f"\"{kelime}\" kelimesinin harfleri ayrı ayrı eş kartlara yazılıp bir kutuya atılıyor. Kutudan rastgele bir kart çekiliyor.<br>Kartta \"{harf}\" harfi yazma olasılığı kaçtır?",
                ks(P), [ks(Fr(1, len(set(kelime)))), ks(Fr(k, len(kelime) - k)) if len(kelime) - k else '1', ks(1 - P), ks(Fr(k + 1, len(kelime)))],
                f"Kelimede {len(kelime)} harf, bunlardan {k} tanesi \"{harf}\". Olasılık {k}/{len(kelime)} = {ks(P)}.")

def pol(*k):
    """k: (x², x, sabit) katsayıları → metin"""
    t = []
    for c, v in zip(k, ['x²', 'x', '']):
        if c == 0: continue
        s = ('−' if c < 0 else '+') + ' ' + (str(abs(c)) if abs(c) != 1 or v == '' else '') + v
        t.append(s)
    o = ' '.join(t)
    return o[2:] if o.startswith('+ ') else '−' + o[2:]

@konu(G8, 'Cebirsel ifadelerle çarpma')
def _(r):
    a, b, c, d = r.randint(1, 4), r.choice([v for v in range(-7, 8) if v]), r.randint(1, 4), r.choice([v for v in range(-7, 8) if v])
    k = (a * c, a * d + b * c, b * d)
    if k[1] == 0: raise Atla
    f1 = pol(0, a, b); f2 = pol(0, c, d)
    return soru(r, f"({f1}) · ({f2}) çarpımının sonucu hangisidir?", pol(*k),
                [pol(a * c, 0, b * d), pol(a * c, a * d - b * c, b * d) if a * d != b * c * -1 and a * d - b * c != k[1] else pol(a * c, k[1] + 1, b * d), pol(a * c, k[1], -b * d), pol(a + c, k[1], b * d)],
                f"Her terimi her terimle çarp: {pol(a * c, 0, 0)} {'+' if a * d >= 0 else '−'} {abs(a * d) if abs(a * d) != 1 else ''}x {'+' if b * c >= 0 else '−'} {abs(b * c) if abs(b * c) != 1 else ''}x {'+' if b * d >= 0 else '−'} {abs(b * d)} = {pol(*k)}.")

@konu(G8, 'Özdeşlikler ve çarpanlara ayırma')
def _(r):
    a = r.randint(2, 15); m = r.choice([1, 4, 9])
    t = r.choice(['kare', 'fark'])
    if t == 'fark':
        s = f"x² − {a * a}"; dog = f"(x − {a})(x + {a})"; yan = [f"(x − {a})²", f"(x + {a})²", f"(x − {a * a})(x + 1)", f"(x − {a // 2 or 1})(x + {2 * a})"]
        c = f"İki kare farkı: x² − {a}² = (x − {a})(x + {a})."
    else:
        s = f"x² + {2 * a}x + {a * a}"; dog = f"(x + {a})²"; yan = [f"(x + {2 * a})²", f"(x − {a})²", f"(x + {a})(x − {a})", f"(x + {a * a})²"]
        c = f"Tam kare: x² + 2 · {a} · x + {a}² = (x + {a})²."
    return soru(r, f"{s} ifadesinin çarpanlarına ayrılmış hâli hangisidir?", dog, yan, c)
@konu(G8, 'Özdeşlikler ve çarpanlara ayırma')
def _(r):
    m = r.choice([50, 100, 200, 1000]); d = r.randint(1, 9)
    a, b = m + d, m - d
    return soru(r, f"{a}² − {b}² işleminin sonucu kaçtır?", a * a - b * b, sayisal(a * a - b * b, (a - b) ** 2, 2 * d * m, a * a - b * b - 2 * d * d),
                f"İki kare farkı: ({a} − {b}) · ({a} + {b}) = {a - b} · {a + b} = {a * a - b * b}.")

@konu(G8, 'Birinci dereceden bir bilinmeyenli denklemler')
def _(r):
    x = r.randint(-6, 15); b, d = r.choice([2, 3, 4, 5]), r.choice([2, 3, 6])
    a, c = r.randint(-5, 9), r.randint(-5, 9)
    if (x + a) % b or (x - c) % d or b == d: raise Atla
    L, R = (x + a) // b, (x - c) // d
    k = R - L
    s = f"{{{{x {'+' if a >= 0 else '−'} {abs(a)}/{b}}}}} {'+' if k >= 0 else '−'} {abs(k)} = {{{{x {'+' if -c >= 0 else '−'} {abs(c)}/{d}}}}}"
    return soru(r, f"{s} denkleminin çözüm kümesi hangisidir?", f'{{{ts(x)}}}', [f'{{{ts(-x)}}}', f'{{{ts(x + 1)}}}', f'{{{ts(x - 2)}}}', f'{{{ts(2 * x if x else 3)}}}'],
                f"Paydaları eşitle (EKOK {math.lcm(b, d)}) ve sadeleştir; x = {ts(x)} bulunur. Kontrol: sol taraf {ts(L)} {'+' if k >= 0 else '−'} {abs(k)} = {ts(R)}, sağ taraf {ts(R)}.")
@konu(G8, 'Birinci dereceden bir bilinmeyenli denklemler')
def _(r):
    p = r.randint(2, 6) * 5; k = r.randint(20, 60); n = r.randint(5, 20)
    T = k + p * n
    return soru(r, f"Bir taksinin açılış ücreti {k} TL, kilometre başına ücreti {p} TL'dir. {r.choice(ISIM)} bu taksiyle yaptığı yolculuk için {T} TL ödemiştir.<br>Yolculuk kaç km sürmüştür?",
                n, sayisal(n, T // p, (T + k) // p if (T + k) % p == 0 else n + 4, n + k // p), f"{k} + {p} · x = {T} ⇒ {p}x = {T - k} ⇒ x = {n} km.")

@konu(G8, 'Koordinat sistemi ve doğrusal ilişkiler')
def _(r):
    m = r.choice([v for v in range(-4, 6) if v]); n = r.randint(-9, 9)
    x0 = r.randint(-5, 6); y0 = m * x0 + n
    return soru(r, f"y = {pol(0, m, n) if n else pol(0, m, 0)} doğrusu üzerindeki bir noktanın apsisi {ts(x0)} ise ordinatı kaçtır?",
                ts(y0), sayisal(y0, m + x0 + n, (x0 - n) // m if m and (x0 - n) % m == 0 else y0 + 3, -y0 if y0 else 5), f"x = {ts(x0)} yazılır: y = {ts(m)} · ({ts(x0)}) {'+' if n >= 0 else '−'} {abs(n)} = {ts(y0)}.")
@konu(G8, 'Koordinat sistemi ve doğrusal ilişkiler')
def _(r):
    b0 = r.randint(2, 10) * 10; h = r.randint(2, 9); t = r.randint(3, 12)
    y = b0 + h * t
    return soru(r, tablo(['Gün', '0', '1', '2', '3'], ['Fidan boyu (cm)', b0, b0 + h, b0 + 2 * h, b0 + 3 * h]) + f"Fidan aynı düzenle uzamaya devam ederse {t}. gün sonunda boyu kaç cm olur?",
                y, sayisal(y, b0 * t, h * t, b0 + h * (t + 1)), f"Fidan her gün {h} cm uzuyor: y = {h}x + {b0}. x = {t} için y = {h} · {t} + {b0} = {y} cm.")

@konu(G8, 'Doğrunun eğimi')
def _(r):
    x1, y1 = r.randint(-5, 5), r.randint(-6, 6); x2, y2 = r.randint(-5, 8), r.randint(-6, 9)
    if x1 == x2 or y1 == y2: raise Atla
    m = Fr(y2 - y1, x2 - x1)
    return soru(r, f"A({ts(x1)}, {ts(y1)}) ve B({ts(x2)}, {ts(y2)}) noktalarından geçen doğrunun eğimi kaçtır?",
                ks(m), [ks(1 / m), ks(-m), ks(Fr(y2 + y1, x2 + x1)) if x2 + x1 else ks(m + 1), ks(m + 1)],
                f"Eğim = (y₂ − y₁) / (x₂ − x₁) = ({ts(y2)} − {par(y1)}) / ({ts(x2)} − {par(x1)}) = {ts(y2 - y1)}/{ts(x2 - x1)} = {ks(m)}.")
@konu(G8, 'Doğrunun eğimi')
def _(r):
    h = r.randint(1, 6) * 10; l = r.randint(2, 12) * 10
    m = Fr(h, l)
    return soru(r, f"Bir rampa yatayda {l} cm ilerlerken dikeyde {h} cm yükselmektedir.<br>Rampanın eğimi kaçtır?", ks(m), [ks(1 / m), ks(Fr(h, l + h)), ks(Fr(l - h, l)) if l != h else '0', ks(m * 2)],
                f"Eğim = dikey değişim ÷ yatay değişim = {h}/{l} = {ks(m)}.")

@konu(G8, 'Eşitsizlikleri ifade etme ve sayı doğrusunda gösterme')
def _(r):
    a = r.randint(-8, 2); b = r.randint(a + 2, a + 12)
    ka, kb = r.choice([('&lt;', 1), ('≤', 0)]), r.choice([('&lt;', 0), ('≤', 1)])
    n = (b - a + 1) - ka[1] - (1 - kb[1])
    return soru(r, f"{ts(a)} {ka[0]} x {kb[0]} {ts(b)} eşitsizliğini sağlayan kaç tam sayı vardır?", n, sayisal(n, b - a, b - a + 1, b - a - 1, b + a),
                f"Uç noktalar: {ts(a)} {'dahil değil' if ka[1] else 'dahil'}, {ts(b)} {'dahil' if kb[1] else 'dahil değil'}. Sayarsak {n} tam sayı bulunur.")
@konu(G8, 'Eşitsizlikleri ifade etme ve sayı doğrusunda gösterme')
def _(r):
    n = r.randint(10, 80)
    durum = r.choice([('en az', '≥'), ('en çok', '≤'), ('den fazla', '&gt;'), ('den az', '&lt;')])
    cumle = {'en az': f'Asansör en az {n} kg yükle çalışır.', 'en çok': f'Asansör en çok {n} kg taşıyabilir.', 'den fazla': f'Etkinliğe {n} yaşından büyük olanlar katılabilir.', 'den az': f'Bu oyuncak {n} aydan küçük bebeklere uygundur.'}[durum[0]]
    harf = 'x'
    tum = {'≥': f'x ≥ {n}', '≤': f'x ≤ {n}', '&gt;': f'x &gt; {n}', '&lt;': f'x &lt; {n}'}
    return soru(r, f"\"{cumle}\" ifadesini gösteren eşitsizlik hangisidir?", tum[durum[1]], [v for k, v in tum.items() if k != durum[1]],
                f"\"{durum[0]}\" ifadesi {durum[1]} sembolüyle gösterilir: {tum[durum[1]]}.")

@konu(G8, 'Eşitsizlikleri çözme')
def _(r):
    a = r.choice([v for v in range(-5, 6) if v not in (0, 1, -1)]); b = r.randint(-9, 9); c = r.randint(-15, 20)
    sinir = Fr(c - b, a)
    if a > 0:
        en = math.ceil(sinir) - 1 if sinir.denominator == 1 else math.floor(sinir); soru_ = 'en büyük'
    else:
        en = math.floor(sinir) + 1 if sinir.denominator == 1 else math.ceil(sinir); soru_ = 'en küçük'
    return soru(r, f"{ts(a)}x {'+' if b >= 0 else '−'} {abs(b)} &lt; {ts(c)} eşitsizliğini sağlayan {soru_} tam sayı kaçtır?",
                ts(en), sayisal(en, -en if en else 2, math.floor(sinir) if math.floor(sinir) != en else en + 2, en + (1 if a > 0 else -1)),
                f"{ts(a)}x &lt; {ts(c - b)} ⇒ x {'&lt;' if a > 0 else '&gt;'} {ks(sinir)}{' (negatif sayıya bölünce yön değişir)' if a < 0 else ''}. {soru_.capitalize()} tam sayı {ts(en)}.")

@konu(G8, 'Yardımcı elemanlar, kenar ve açı ilişkileri')
def _(r):
    a, b = r.randint(3, 15), r.randint(3, 15)
    if a == b: raise Atla
    n = (a + b - 1) - (abs(a - b) + 1) + 1
    return soru(r, f"Bir üçgenin iki kenarının uzunlukları {a} cm ve {b} cm'dir. Üçüncü kenarın uzunluğu bir tam sayıdır.<br>Üçüncü kenar kaç farklı değer alabilir?",
                n, sayisal(n, a + b, a + b - abs(a - b), n + 2), f"Üçgen eşitsizliği: {abs(a - b)} &lt; x &lt; {a + b}. Tam sayılar {abs(a - b) + 1}{ek(abs(a - b) + 1, 'den')} {a + b - 1}{ek(a + b - 1, 'e')} kadar: {n} değer.")
@konu(G8, 'Yardımcı elemanlar, kenar ve açı ilişkileri')
def _(r):
    A, B = r.randint(30, 90), r.randint(25, 80); C = 180 - A - B
    if C <= 15 or len({A, B, C}) < 3: raise Atla
    kar = {'a': A, 'b': B, 'c': C}
    sira = sorted(kar, key=kar.get)
    dog = ' &lt; '.join(sira)
    import itertools
    yan = [' &lt; '.join(p) for p in itertools.permutations('abc') if list(p) != sira]
    return soru(r, f"ABC üçgeninde m(A) = {A}° ve m(B) = {B}°'dir. a, b, c sırasıyla A, B, C köşelerinin karşısındaki kenarlardır.<br>Kenar uzunluklarının sıralaması hangisidir?",
                dog, yan, f"m(C) = 180 − {A} − {B} = {C}°. Büyük açının karşısında büyük kenar bulunur: {dog}.")

@konu(G8, 'Üçgen inşası ve Pisagor bağıntısı')
def _(r):
    p = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10), (7, 24, 25)]); k = r.randint(1, 4)
    a, b, c = (x * k for x in p)
    return soru(r, f"Boyu {c} m olan bir merdiven duvara dayanmıştır. Merdivenin alt ucu duvardan {a} m uzaklıktadır.<br>Merdivenin üst ucu yerden kaç m yüksektedir?",
                b, sayisal(b, c - a, c + a, int(math.sqrt(c * c + a * a)) if False else b + 2), f"Pisagor: {a}² + h² = {c}² ⇒ h² = {c * c} − {a * a} = {b * b} ⇒ h = {b} m.")
@konu(G8, 'Üçgen inşası ve Pisagor bağıntısı')
def _(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    c2 = a * a + b * b; k = math.isqrt(c2)
    dog = str(k) if k * k == c2 else f'√{c2}'
    return soru(r, f"Dik kenarları {a} cm ve {b} cm olan dik üçgenin hipotenüsü kaç cm'dir?", dog, [str(a + b), f'√{a + b}', f'√{abs(a * a - b * b) or 2}', f'√{c2 + 1}'],
                f"Hipotenüs² = {a}² + {b}² = {a * a} + {b * b} = {c2} ⇒ hipotenüs = {dog} cm.")

@konu(G8, 'Eş ve benzer şekiller')
def _(r):
    a, b, c = r.randint(3, 9), r.randint(3, 9), r.randint(3, 9)
    if not (abs(a - b) < c < a + b): raise Atla
    k = Fr(r.randint(2, 5), r.choice([1, 2]))
    if k == 1: raise Atla
    a2 = a * k
    if a2.denominator != 1: raise Atla
    C2 = (a + b + c) * k
    return soru(r, f"ABC ile DEF üçgenleri benzerdir (A↔D, B↔E, C↔F). |AB| = {a} cm, |BC| = {b} cm, |AC| = {c} cm ve |DE| = {int(a2)} cm'dir.<br>DEF üçgeninin çevresi kaç cm'dir?",
                ds(C2), [ds(a + b + c), ds(C2 + 2), ds((a + b + c) * k * k), ds(int(a2) + b + c)], f"Benzerlik oranı {int(a2)}/{a} = {ks(k)}. Çevreler de aynı oranda: ({a} + {b} + {c}) · {ks(k)} = {ds(C2)} cm.")
@konu(G8, 'Eş ve benzer şekiller')
def _(r):
    g = Fr(r.choice([8, 10, 12, 15, 20]), 10); k = r.choice([Fr(1, 2), Fr(3, 2), Fr(2), Fr(5, 4), Fr(3, 4), Fr(5, 2)])
    h = g * k; b = r.randint(3, 24)
    H = b / k
    if H.denominator not in (1, 2, 4, 5, 10, 20) or h.denominator not in (1, 2, 4, 5, 10, 20): raise Atla
    return soru(r, f"Güneşli bir günde boyu {ds(g)} m olan bir çubuğun gölgesi {ds(h)} m'dir. Aynı anda bir ağacın gölgesi {b} m'dir.<br>Ağacın boyu kaç metredir? (Güneş ışınları paralel kabul edilir.)",
                ds(H), [ds(b * k), ds(b + g), ds(g * b), ds(b - h) if b > h else ds(H + 1)],
                f"Çubuk ve ağaç, gölgeleriyle benzer dik üçgenler oluşturur: boy / gölge oranı aynıdır. {ds(g)} / {ds(h)} = x / {b} ⇒ x = {ds(g)} · {b} ÷ {ds(h)} = {ds(H)} m.")

@konu(G8, 'Öteleme ve yansıma')
def _(r):
    x, y = r.randint(-6, 6), r.randint(-6, 6); a, b = r.choice([v for v in range(-5, 6) if v]), r.choice([v for v in range(-5, 6) if v])
    P = lambda p, q: f'({ts(p)}, {ts(q)})'
    yon = f"{abs(a)} birim {'sağa' if a > 0 else 'sola'} ve {abs(b)} birim {'yukarı' if b > 0 else 'aşağı'}"
    return soru(r, f"K{P(x, y)} noktası {yon} ötelenirse görüntüsü hangi nokta olur?", P(x + a, y + b), [P(x - a, y - b), P(x + b, y + a), P(x + a, y - b), P(x - a, y + b)],
                f"Sağa/sola öteleme apsisi, yukarı/aşağı öteleme ordinatı değiştirir: ({ts(x)} {'+' if a > 0 else '−'} {abs(a)}, {ts(y)} {'+' if b > 0 else '−'} {abs(b)}) = {P(x + a, y + b)}.")

@konu(G8, 'Ardışık dönüşümler')
def _(r):
    x, y = r.choice([v for v in range(-6, 7) if v]), r.choice([v for v in range(-6, 7) if v])
    a = r.choice([v for v in range(-4, 5) if v])
    P = lambda p, q: f'({ts(p)}, {ts(q)})'
    ek = r.choice(['x', 'y'])
    if ek == 'x': son = (x + a, -y); ad = 'x eksenine'
    else: son = (-(x + a), y); ad = 'y eksenine'
    return soru(r, f"M{P(x, y)} noktası önce {abs(a)} birim {'sağa' if a > 0 else 'sola'} ötelenip sonra {ad} göre yansıtılıyor.<br>Son görüntünün koordinatları hangisidir?",
                P(*son), [P(-son[0], -son[1]), P(son[0], -son[1]) if ek == 'x' and son[1] != 0 else P(-son[0], son[1]), P(x - a, -y) if ek == 'x' else P(-(x - a), y), P(son[1], son[0])],
                f"Öteleme: {P(x + a, y)}. Sonra {ad} göre yansıma: {P(*son)}.")

@konu(G8, 'Prizmalar')
def _(r):
    n = r.randint(3, 10); ad = {3: 'üçgen', 4: 'dörtgen', 5: 'beşgen', 6: 'altıgen', 7: 'yedigen', 8: 'sekizgen', 9: 'dokuzgen', 10: 'ongen'}[n]
    ne = r.choice(['yüz', 'ayrıt', 'köşe']); dog = {'yüz': n + 2, 'ayrıt': 3 * n, 'köşe': 2 * n}[ne]
    return soru(r, f"Tabanı {ad} olan dik prizmanın kaç {ne}{'ü' if ne == 'yüz' else 'ı' if ne == 'ayrıt' else 'si'} vardır?", dog, sayisal(dog, n + 2, 3 * n, 2 * n, n + 1, 2 * n + 2),
                f"n = {n} için prizmada yüz sayısı n + 2 = {n + 2}, ayrıt sayısı 3n = {3 * n}, köşe sayısı 2n = {2 * n}.")
@konu(G8, 'Prizmalar')
def _(r):
    a, b, h = r.randint(3, 12), r.randint(3, 12), r.randint(5, 20)
    if (a * b) % 2: raise Atla
    V = a * b // 2 * h
    return soru(r, f"Tabanı dik kenarları {a} cm ve {b} cm olan dik üçgen, yüksekliği {h} cm olan üçgen dik prizmanın hacmi kaç cm³'tür?", V, sayisal(V, a * b * h, (a + b) * h, V // 3 if V % 3 == 0 else V + 6),
                f"Hacim = taban alanı · yükseklik = ({a} · {b} ÷ 2) · {h} = {a * b // 2} · {h} = {V} cm³.")

@konu(G8, 'Silindir: yüzey alanı ve hacim')
def _(r):
    rr, h = r.randint(1, 10), r.randint(2, 20); V = 3 * rr * rr * h
    return soru(r, f"Taban yarıçapı {rr} cm, yüksekliği {h} cm olan dik silindirin hacmi kaç cm³'tür? (π = 3)", V, sayisal(V, 3 * 2 * rr * h, 3 * rr * h, V // 3 if V % 3 == 0 else V + 3, 3 * (2 * rr) ** 2 * h),
                f"Hacim = π r² h = 3 · {rr}² · {h} = {V} cm³.")
@konu(G8, 'Silindir: yüzey alanı ve hacim')
def _(r):
    rr, h = r.randint(1, 10), r.randint(2, 20); A = 2 * 3 * rr * rr + 2 * 3 * rr * h
    return soru(r, f"Taban yarıçapı {rr} cm, yüksekliği {h} cm olan kapalı dik silindirin yüzey alanı kaç cm²'dir? (π = 3)", A,
                sayisal(A, 2 * 3 * rr * h, 3 * rr * rr + 2 * 3 * rr * h, 3 * rr * rr * h, 2 * 3 * rr * rr + 3 * rr * h),
                f"İki taban: 2 · π r² = 2 · 3 · {rr * rr} = {6 * rr * rr}. Yanal yüz (dikdörtgen): 2πr · h = 2 · 3 · {rr} · {h} = {6 * rr * h}. Toplam {A} cm².")

@konu(G8, 'Piramit ve koni')
def _(r):
    n = r.randint(3, 10); ad = {3: 'üçgen', 4: 'kare', 5: 'beşgen', 6: 'altıgen', 7: 'yedigen', 8: 'sekizgen', 9: 'dokuzgen', 10: 'ongen'}[n]
    ne = r.choice(['yüz', 'ayrıt', 'köşe']); dog = {'yüz': n + 1, 'ayrıt': 2 * n, 'köşe': n + 1}[ne]
    return soru(r, f"Tabanı {ad} olan piramidin kaç {ne}{'ü' if ne == 'yüz' else 'ı' if ne == 'ayrıt' else 'si'} vardır?", dog, sayisal(dog, n + 2, 3 * n, 2 * n, n, n + 1),
                f"n kenarlı tabanı olan piramitte yüz sayısı n + 1 = {n + 1} (taban + {n} yan yüz), ayrıt sayısı 2n = {2 * n}, köşe sayısı n + 1 = {n + 1}.")
@konu(G8, 'Piramit ve koni')
def _(r):
    p = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
    rr, h, l = p if r.random() < .5 else (p[1], p[0], p[2])
    ne = r.choice(['ana doğru', 'yükseklik'])
    if ne == 'ana doğru':
        return soru(r, f"Taban yarıçapı {rr} cm ve yüksekliği {h} cm olan dik koninin ana doğrusunun uzunluğu kaç cm'dir?", l, sayisal(l, rr + h, h - rr if h > rr else rr - h + 20, l + 2),
                    f"Yükseklik, yarıçap ve ana doğru dik üçgen oluşturur: l² = {rr}² + {h}² = {l * l} ⇒ l = {l} cm.")
    return soru(r, f"Taban yarıçapı {rr} cm ve ana doğrusu {l} cm olan dik koninin yüksekliği kaç cm'dir?", h, sayisal(h, l - rr, l + rr, h + 3),
                f"h² + {rr}² = {l}² ⇒ h² = {l * l} − {rr * rr} = {h * h} ⇒ h = {h} cm.")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ozgun_mat56.py'), encoding='utf-8').read())

# ================================================================ üret
def uret(G, g):
    konular = []
    for ad, kaliplar in G.items():
        r = random.Random(f'{TOHUM}{g}-{ad}')
        qs, gor, dene = [], set(), 0
        while len(qs) < ADET and dene < 4000:
            dene += 1
            f = kaliplar[dene % len(kaliplar)]
            try: q = f(r)
            except (Atla, ZeroDivisionError): continue
            if q['s'] in gor: continue
            assert len(q['o']) == 4 and len(set(q['o'])) == 4 and 0 <= q['d'] < 4, (ad, q)
            gor.add(q['s']); qs.append(q)
        assert len(qs) >= 12, (ad, len(qs))
        konular.append({'ad': ad, 'qs': qs})
    return konular

os.makedirs(OUT, exist_ok=True)
idx = []
for g, G in (('5', G5), ('6', G6), ('7', G7), ('8', G8)):
    k = uret(G, g)
    json.dump({'konular': k}, open(f'{OUT}/g{g}-mat.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    idx.append({'sinif': g, 'ders': 'mat', 'soru': sum(len(x['qs']) for x in k), 'konular': [[x['ad'], len(x['qs'])] for x in k]})
    print(g, idx[-1]['soru'], 'soru,', len(k), 'konu', [(x['ad'][:20], len(x['qs'])) for x in k if len(x['qs']) < ADET])
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yaz_ozgun_bilgi import index_yaz  # bütün özgün havuzlardan (matematik + bilgi dersleri) index.json
if 'OZGUN_OUT' not in os.environ: index_yaz()
