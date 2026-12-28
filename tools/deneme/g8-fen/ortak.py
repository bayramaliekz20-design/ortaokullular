# 8. sınıf Fen Bilimleri: ortak yardımcılar
from fractions import Fraction as Fr
def L(rows): return [q(a, b, c, d) for a, b, c, d in rows]
def _s(R, soru): return R.choice(soru) if isinstance(soru, list) else soru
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
def od(x, b=2): return ond(float(x), b)

# ---- Kısa kurucular: konu ve ünite testleri ----
def konu(F, G, S, ad, bas, KK=(), KZ=(), KC=(), ekstra=(), ekk=(), ekz=(), ekc=(), gq=None):
    gq = gq or ("“{x}” hangi gruba girer?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?")
    h = len(F) // 2
    return {
     'kolay': uret(L(KK) + [tn(F, "“{t}”<br>Bu açıklama hangi kavrama aittir?", ad + 't1', bol=(0, max(h, 6))), gs(G, gq[0], ad + 'g', ekstra=ekstra), dogru_s(S, DS(bas))] + list(ekk), 15, tavan=5),
     'zor': uret(L(KZ) + [kv(F, "“{k}” için doğru açıklama hangisidir?", ad + 'k'), gh(G, gq[1], ad=ad + 'h'), dogru_s(S, YS(bas), yanlis=True), oncul_s(S)] + list(ekz), 15, tavan=4),
     'cokzor': uret(L(KC) + [oncul_s(S, 4), gh(G, gq[2], degil=True, ad=ad + 'd'), tn(F, "“{t}”<br>Bu tanım hangi kavramı anlatır?", ad + 't2', bol=(h, None)), kv(F, "Aşağıdakilerden hangisi “{k}” kavramının tanımıdır?", ad + 'k2', bol=(0, h))] + list(ekc), 15, tavan=5),
    }
def unite(KL, SU, bas, UK=(), UZ=(), UC=(), ekstra=(), ek=()):
    F = [x for k in KL for x in k[0]]; G = {}
    for k in KL: G.update(k[1])
    from collections import Counter
    _c = Counter(x for v in G.values() for x in set(v)); G = {g: [x for x in v if _c[x] == 1] for g, v in G.items()}
    G = {g: v for g, v in G.items() if v}
    return {
     'kolay': uret(L(UK) + [tn(F, "Tanım: “{t}”<br>Bu tanım hangi kavrama aittir?", 'uT'), gs(G, "Bilgi: “{x}”<br>Bu bilgi hangi başlığa aittir?", 'uG', ekstra=ekstra), dogru_s(SU, DS(bas))] + list(ek), 20, tavan=8),
     'zor': uret(L(UZ) + [kv(F, "{k} ile ilgili doğru açıklama hangisidir?", 'uK'), gh(G, "Aşağıdakilerden hangisi “{g}” başlığıyla ilgilidir?", ad='uH'), oncul_s(SU), dogru_s(SU, YS(bas), yanlis=True), gs(G, "“{x}” bilgisi aşağıdaki başlıklardan hangisine aittir?", 'uG2', ekstra=ekstra)] + list(ek), 20, tavan=5),
     'cokzor': uret(L(UC) + [oncul_s(SU, 4), gh(G, "Aşağıdakilerden hangisi “{g}” başlığıyla ilgili değildir?", degil=True, ad='uD'), tn(F, "“{t}” ifadesi hangi kavramı tanımlar?", 'uT2'), kv(F, "Aşağıdakilerden hangisi “{k}” kavramını doğru açıklar?", 'uK2')] + list(ek), 20, tavan=6),
    }
