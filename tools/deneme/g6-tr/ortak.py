# 6. sınıf Türkçe: cümle içinde tür bulma şablonları
def _t(x):
    return duz(x.replace("<b>", "").replace("</b>", "").replace("<u>", "").replace("</u>", ""))

def L(rows):
    return [q(a, b, c, d) for a, b, c, d in rows]

def _s(R, soru):
    return R.choice(soru) if isinstance(soru, list) else soru

def tur_s(C, soru, kats=None, ad='tur'):
    """C: [(cümle ya da örnek, tür)]. Örneğin türünü sorar; soru içinde {x} bulunur."""
    ks = kats or sorted({b for _, b in C})
    def f(R):
        x, k = R.choice(_bos(C, lambda e: (ad, e[0]))); KUL.add((ad, x))
        return q(_s(R, soru).format(x=x), k, sec(R, k, [c for c in ks if c != k]), f"{_t(x)} → {k}.")
    f.__name__ = 'tur_s'; return f

def bul_s(C, soru, adlar=None, degil=False, ad='bul', cevap=None):
    """C: [(cümle, tür)]. 'Hangisinde {k} vardır/yoktur?' Çeldiricilerin türleri açıklamada yazılır."""
    adlar = adlar or {}
    def f(R):
        k = R.choice(cevap or sorted({b for _, b in C}))
        ic = [e for e in C if e[1] == k]; dis = [e for e in C if e[1] != k]
        if degil:
            if len(ic) < 3: raise Atla()
            x = R.choice(_bos(dis, lambda e: (ad, e[0]))); yan = R.sample([e[0] for e in ic], 3)
        else:
            if len(dis) < 3: raise Atla()
            x = R.choice(_bos(ic, lambda e: (ad, e[0]))); yan = sec(R, x[0], [e[0] for e in dis])
        KUL.add((ad, x[0]))
        tur = dict(C)
        acik = ' '.join(f"“{_t(a)}” → {adlar.get(tur[a], tur[a])}." for a in [x[0]] + list(yan))
        return q(_s(R, soru).format(k=adlar.get(k, k)), x[0], list(yan), acik)
    f.__name__ = 'bul_s'; return f
