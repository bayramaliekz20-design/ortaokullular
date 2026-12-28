# 8. sınıf Matematik: ortak yardımcılar (7. sınıftan devralındı + üs, kök)
from fractions import Fraction as Fr
from math import gcd

def L(rows): return [q(a, b, c, d) for a, b, c, d in rows]
def kes(a, b): return f"{{{{{a}/{b}}}}}"
def kesF(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else kes(x.numerator, x.denominator)
def bolen(n): return [d for d in range(1, n + 1) if n % d == 0]
def asal(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
def carpan(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    return out
_US = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def cstr(d):
    return ' · '.join(f"{p}{str(e).translate(_US) if e > 1 else ''}" for p, e in sorted(d.items()))
def ekok(a, b): return a * b // gcd(a, b)
def yakin(R, x, n=8, adim=1):
    return [x + adim * k for k in range(-n, n + 1) if k and x + adim * k > 0]
def saat(dk):
    dk %= 24 * 60
    return f"{dk // 60:02d}.{dk % 60:02d}"

# ---- 7. sınıf ekleri: işaretli sayılar, rasyonel ve devirli gösterim ----
MINUS = '−'
def ts(n):
    """Tam sayıyı gerçek eksi işaretiyle yazar: -5 → −5"""
    n = int(n); return (MINUS if n < 0 else '') + sayi(abs(n))
def pr(n):
    """Negatifse parantez içinde: -5 → (−5)"""
    return f"({ts(n)})" if n < 0 else ts(n)
def rs(x):
    """Rasyonel sayıyı işaretiyle yazar: Fr(-3,4) → −{{3/4}}"""
    x = Fr(x); s = MINUS if x < 0 else ''; x = abs(x)
    return s + (sayi(x.numerator) if x.denominator == 1 else kes(x.numerator, x.denominator))
def rp(x):
    """Negatif rasyoneli parantez içine alır."""
    return f"({rs(x)})" if Fr(x) < 0 else rs(x)
def tamli(x):
    """Bileşik kesri tam sayılı yazar: Fr(-7,3) → −2{{1/3}}"""
    x = Fr(x); s = MINUS if x < 0 else ''; x = abs(x); t, k = divmod(x.numerator, x.denominator)
    if k == 0: return s + str(t)
    return s + (str(t) if t else '') + kes(k, x.denominator)
def dv(x):
    """Rasyonel sayının ondalık gösterimi; devreden kısım üstü çizili."""
    x = Fr(x); s = MINUS if x < 0 else ''; x = abs(x)
    t, r = divmod(x.numerator, x.denominator); d = x.denominator
    dig, gor = [], {}
    while r and r not in gor:
        gor[r] = len(dig); r *= 10; dig.append(str(r // d)); r %= d
    if not dig: return s + sayi(t)
    if not r: return s + f"{t}," + ''.join(dig)
    i = gor[r]
    return s + f"{t}," + ''.join(dig[:i]) + "<span style='text-decoration:overline'>" + ''.join(dig[i:]) + "</span>"
def sonlu(x):
    d = Fr(x).denominator
    for p in (2, 5):
        while d % p == 0: d //= p
    return d == 1
def yakF(x, ek_=()):
    """Bir rasyonel cevap için tipik yanlış şıklar."""
    x = Fr(x); c = [-x, x + 1, x - 1, x * 2, x / 2, x + Fr(1, 2), x - Fr(1, 2), x + Fr(1, x.denominator), x - Fr(1, x.denominator)] + [Fr(e) for e in ek_]
    return [rs(v) for v in c if v != x]
def gh(G, soru, degil=False, ad='gh'):
    """G: {grup adı: [öğeler]}. Gruptan bir öğe (ya da 'değil' biçiminde gruba girmeyen öğe) sorar. Grup adı olduğu gibi yazılır."""
    def f(R):
        g = R.choice(list(G)); diger = [x for h in G if h != g for x in G[h]]
        if degil:
            if len(G[g]) < 3: raise Atla()
            x = R.choice(_bos(diger, lambda x: (ad + 'd', x))); KUL.add((ad + 'd', x)); yan = R.sample(G[g], 3)
            gx = [h for h in G if x in G[h]][0]
            return q(_s(R, soru).format(g=g), x, yan, f"{', '.join(yan)} → {g}. “{x}” ise {gx} grubundadır.")
        x = R.choice(_bos(G[g], lambda x: (ad, x))); KUL.add((ad, x)); yan = R.sample(diger, 3)
        return q(_s(R, soru).format(g=g), x, yan, f"“{x}” → {g}. Öteki seçenekler başka gruba aittir.")
    f.__name__ = 'gh'; return f
def gs(G, soru, ad='gs', ekstra=()):
    """Bir öğenin hangi gruba girdiğini sorar (grup adları olduğu gibi)."""
    def f(R):
        g = R.choice(list(G)); x = R.choice(_bos(G[g], lambda x: (ad, x))); KUL.add((ad, x))
        return q(_s(R, soru).format(x=x), g, sec(R, g, [h for h in G if h != g] + list(ekstra)), f"“{x}” → {g}.")
    f.__name__ = 'gs'; return f
def tn(F, soru, ad='tn', bol=None):
    """tanim_s gibi, ama ayrı anahtar: aynı listeyi başka kademede yeniden kullanmaya izin verir."""
    def f(R):
        k, t = R.choice(_bos(F[slice(*bol)] if bol else F, lambda x: (ad, x[0]))); KUL.add((ad, k))
        return q(_s(R, soru).format(t=t, k=k), k, sec(R, k, [x for x, _ in F if x != k]), f"{k}: {t}")
    f.__name__ = 'tn'; return f
def kv(F, soru, ad='kv', bol=None):
    def f(R):
        k, t = R.choice(_bos(F[slice(*bol)] if bol else F, lambda x: (ad, x[0]))); KUL.add((ad, k))
        return q(_s(R, soru).format(t=t, k=k), t, sec(R, t, [y for x, y in F if x != k]), f"{k}: {t}")
    f.__name__ = 'kv'; return f
def od(x, b=3): return ond(float(x), b).replace('-', MINUS)
def dv_yan(x):
    """Devirli gösterim için tipik yanlışlar: çizgisiz, çizgi yanlış yerde, rakamlar ters."""
    y = dv(x); S, E = "<span style='text-decoration:overline'>", "</span>"
    if S not in y: return []
    bas, gerisi = y.split(S); rep = gerisi.replace(E, '')
    out = [bas + rep, bas + rep + rep[:1]]
    if len(rep) > 1: out += [bas + rep[:-1] + S + rep[-1] + E, bas + S + rep[::-1] + E]
    else: out += [bas + rep + S + rep + E if False else bas[:-1] + S + bas[-1] + rep + E if bas[-1] != ',' else bas + '0' + S + rep + E]
    return [o for o in out if o != y]
def _s(R, soru): return R.choice(soru) if isinstance(soru, list) else soru

# ---- 8. sınıf ekleri ----
def us(a, n):
    """Üslü ifade: us(-2,3) → (−2)<sup>3</sup>; a metin de olabilir."""
    b = pr(a) if isinstance(a, int) else (f"({a})" if str(a).startswith(MINUS) or '/' in str(a) else str(a))
    return f"{b}<sup>{ts(n) if isinstance(n, int) else n}</sup>"
def kok(n, kat=1):
    """kat√n gösterimi."""
    k = '' if kat == 1 else (MINUS if kat == -1 else ts(kat))
    return f"{k}√<span style='text-decoration:overline'>{n}</span>"
def kare_ay(n):
    """n = a²·b, b karesiz → (a, b)"""
    a = 1
    for p in range(2, int(n ** .5) + 1):
        while n % (p * p) == 0: n //= p * p; a *= p
    return a, n
def kok_s(n):
    a, b = kare_ay(n)
    return str(a) if b == 1 else kok(b, a)
def bilim(m, e):
    """Bilimsel gösterim: m × 10^e (m float/str)."""
    return f"{ond(m, 3) if not isinstance(m, str) else m} × 10<sup>{ts(e)}</sup>"
def lin(a, b, v='x'):
    """ax + b metni"""
    if a == 0: return ts(b)
    m = '' if abs(a) == 1 else str(abs(a)); s = (MINUS if a < 0 else '') + m + v
    if b: s += f" {MINUS if b < 0 else '+'} {abs(b)}"
    return s
