# 8. sınıf Din Kültürü ve Ahlak Bilgisi: ortak yardımcılar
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
        if len(diger) < 3: raise Atla()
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
def kron_s(OL, ad='kr', n=4):
    """OL: [(yıl, olay)]. Olayları kronolojik sıraya koyma / ilk-son olanı bulma."""
    def f(R):
        sec_ = R.sample(OL, n)
        anah = (ad, tuple(sorted(o for _, o in sec_)))
        if anah in KUL: raise Atla
        KUL.add(anah)
        tip = R.choice(['ilk', 'son', 'sira'] if n >= 4 else ['sira'])
        s_ = sorted(sec_)
        if tip == 'ilk': return q("Aşağıdaki gelişmelerden hangisi tarihsel olarak en önce gerçekleşmiştir?", s_[0][1], [o for _, o in s_[1:]], "Sıra: " + "; ".join(f"{o} ({int(y)})" for y, o in s_) + ".")
        if tip == 'son': return q("Aşağıdaki gelişmelerden hangisi tarihsel olarak en son gerçekleşmiştir?", s_[-1][1], [o for _, o in s_[:-1]], "Sıra: " + "; ".join(f"{o} ({int(y)})" for y, o in s_) + ".")
        r = ['I', 'II', 'III', 'IV'][:n]; et = dict(zip([o for _, o in sec_], r))
        d = " – ".join(et[o] for _, o in s_)
        from itertools import permutations
        yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
        govde = "<br>".join(f"{et[o]}. {o}" for _, o in sec_)
        return q(f"{govde}<br>Bu gelişmelerin kronolojik (eskiden yeniye) sıralaması hangisidir?", d, R.sample(yan, 3), "Sıra: " + "; ".join(f"{o} ({int(y)})" for y, o in s_) + ".")
    f.__name__ = 'kron_s'; return f
def sira_s(SEQ, konu, ad='sq', n=4):
    """SEQ: sıralı liste. Seçilen n öğenin doğru sırasını ya da ilk/son olanını sorar."""
    def f(R):
        idx = sorted(R.sample(range(len(SEQ)), n)); karis = R.sample(idx, n); tip = R.choice(['ilk', 'son', 'sira'] if n >= 4 else ['sira'])
        anah = (ad, tip, tuple(idx))
        if anah in KUL: raise Atla
        KUL.add(anah); ac = "Doğru sıra: " + " → ".join(SEQ[i] for i in idx) + "."
        if tip == 'ilk': return q(f"{konu} sırasına göre aşağıdakilerden hangisi diğerlerinden önce gelir?", SEQ[idx[0]], R.sample([SEQ[i] for i in idx[1:]], 3), ac)
        if tip == 'son': return q(f"{konu} sırasına göre aşağıdakilerden hangisi diğerlerinden sonra gelir?", SEQ[idx[-1]], R.sample([SEQ[i] for i in idx[:-1]], 3), ac)
        r = ['I', 'II', 'III', 'IV', 'V'][:n]; et = {i: r[j] for j, i in enumerate(karis)}
        d = " – ".join(et[i] for i in idx)
        from itertools import permutations
        yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
        govde = "<br>".join(f"{et[i]}. {SEQ[i]}" for i in karis)
        return q(f"{govde}<br>{konu} bakımından doğru sıralama hangisidir?", d, R.sample(yan, 3), ac)
    f.__name__ = 'sira_s'; return f
def yil_s(OL, ad='yl'):
    """OL: [(yıl, olay)]. Olayın yılını sorar."""
    def f(R):
        y, o = R.choice(_bos(OL, lambda x: (ad, x[1]))); KUL.add((ad, o))
        yy = sorted({a for a, _ in OL if a != y}, key=lambda a: abs(a - y))[:6]
        yy = yy + [y + k for k in (-2, -1, 1, 2, 3) if y + k not in yy and y + k != y]
        return q(f"“{o}” hangi yıl gerçekleşmiştir?", str(y), R.sample([str(a) for a in yy[:6]], 3), f"{o}: {y}.")
    f.__name__ = 'yil_s'; return f
def konu(F, G, S, ad, bas, OL=None, KK=(), KZ=(), KC=(), ekstra=(), ekk=(), ekz=(), ekc=(), gq=None):
    gq = gq or ("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” başlığıyla ilgilidir?", "Aşağıdakilerden hangisi “{g}” başlığıyla ilgili değildir?")
    h = len(F) // 2; o1 = [yil_s(OL, ad + 'y')] if OL else []; o2 = [kron_s(OL, ad + 'kz', 3)] if OL else []; o3 = [kron_s(OL, ad + 'kc', 4)] if OL else []
    return {
     'kolay': uret(L(KK) + [tn(F, "“{t}”<br>Bu açıklama hangi kavrama ya da kişiye aittir?", ad + 't1', bol=(0, max(h, 6))), gs(G, gq[0], ad + 'g', ekstra=ekstra), dogru_s(S, DS(bas))] + o1 + list(ekk), 15, tavan=5),
     'zor': uret(L(KZ) + [kv(F, "“{k}” için doğru açıklama hangisidir?", ad + 'k'), gh(G, gq[1], ad=ad + 'h'), dogru_s(S, YS(bas), yanlis=True), oncul_s(S)] + o2 + list(ekz), 15, tavan=4),
     'cokzor': uret(L(KC) + [oncul_s(S, 4), gh(G, gq[2], degil=True, ad=ad + 'd'), tn(F, "“{t}”<br>Bu bilgi hangi kavramı ya da kişiyi anlatır?", ad + 't2', bol=(h, None)), kv(F, "Aşağıdakilerden hangisi “{k}” ile ilgili doğru bir bilgidir?", ad + 'k2', bol=(0, h))] + o3 + list(ekc), 15, tavan=5),
    }
def unite(KL, SU, bas, OL=None, UK=(), UZ=(), UC=(), ekstra=(), ek=()):
    F = [x for k in KL for x in k[0]]; G = {}
    for k in KL: G.update(k[1])
    from collections import Counter
    _c = Counter(x for v in G.values() for x in set(v)); G = {g: [x for x in v if _c[x] == 1] for g, v in G.items()}
    G = {g: v for g, v in G.items() if v}
    o = [kron_s(OL, 'uKr', 4), kron_s(OL, 'uKr3', 3)] if OL else []
    return {
     'kolay': uret(L(UK) + [tn(F, "Bilgi: “{t}”<br>Bu bilgi hangi kavrama ya da kişiye aittir?", 'uT'), gs(G, "“{x}” bilgisi hangi başlığa aittir?", 'uG', ekstra=ekstra), dogru_s(SU, DS(bas)), kv(F, "“{k}” kavramının anlamı hangisidir?", 'uK0')] + ([yil_s(OL, 'uY')] if OL else []) + list(ek), 20, tavan=8),
     'zor': uret(L(UZ) + [kv(F, "{k} ile ilgili doğru açıklama hangisidir?", 'uK'), gh(G, "Aşağıdakilerden hangisi “{g}” başlığıyla ilgilidir?", ad='uH'), oncul_s(SU), dogru_s(SU, YS(bas), yanlis=True), gs(G, "Aşağıdaki başlıklardan hangisi “{x}” bilgisini kapsar?", 'uG2', ekstra=ekstra)] + o[1:] + list(ek), 20, tavan=5),
     'cokzor': uret(L(UC) + [oncul_s(SU, 4), gh(G, "Aşağıdakilerden hangisi “{g}” başlığıyla ilgili değildir?", degil=True, ad='uD'), tn(F, "“{t}” ifadesi hangi kavramı ya da kişiyi tanımlar?", 'uT2'), kv(F, "Aşağıdakilerden hangisi “{k}” hakkında doğru bir bilgidir?", 'uK2')] + o[:1] + list(ek), 20, tavan=6),
    }
