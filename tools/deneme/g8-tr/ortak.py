# 8. sınıf Türkçe: cümle içinde tür bulma şablonları (7. sınıftan)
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
    _k = lambda x: {'İ': 'i', 'I': 'ı'}.get(x[0], x[0].lower()) + x[1:]
    adlar = {b: _k(b) for _, b in C} | (adlar or {})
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
