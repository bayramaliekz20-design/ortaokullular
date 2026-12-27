# 7. sınıf Din Kültürü: ortak yardımcılar (7. sınıf Sosyal ile aynı)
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
        tip = R.choice(['ilk', 'son', 'sira'])
        s_ = sorted(sec_)
        if tip == 'ilk': return q("Aşağıdaki gelişmelerden hangisi tarihsel olarak en önce gerçekleşmiştir?", s_[0][1], [o for _, o in s_[1:]], "Sıra: " + "; ".join(f"{o} ({y})" for y, o in s_) + ".")
        if tip == 'son': return q("Aşağıdaki gelişmelerden hangisi tarihsel olarak en son gerçekleşmiştir?", s_[-1][1], [o for _, o in s_[:-1]], "Sıra: " + "; ".join(f"{o} ({y})" for y, o in s_) + ".")
        r = ['I', 'II', 'III', 'IV'][:n]; et = dict(zip([o for _, o in sec_], r))
        d = " – ".join(et[o] for _, o in s_)
        from itertools import permutations
        yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
        govde = "<br>".join(f"{et[o]}. {o}" for _, o in sec_)
        return q(f"{govde}<br>Bu gelişmelerin kronolojik (eskiden yeniye) sıralaması hangisidir?", d, R.sample(yan, 3), "Sıra: " + "; ".join(f"{o} ({y})" for y, o in s_) + ".")
    f.__name__ = 'kron_s'; return f
def sira_s(SEQ, konu, ad='sq', n=4):
    """SEQ: sıralı liste. Seçilen n öğenin doğru sırasını ya da ilk/son olanını sorar."""
    def f(R):
        idx = sorted(R.sample(range(len(SEQ)), n)); karis = R.sample(idx, n); tip = R.choice(['ilk', 'son', 'sira'])
        anah = (ad, tip, tuple(idx))
        if anah in KUL: raise Atla
        KUL.add(anah); ac = "Doğru sıra: " + " → ".join(SEQ[i] for i in idx) + "."
        if tip == 'ilk': return q(f"{konu} sırasına göre aşağıdakilerden hangisi diğerlerinden önce gelir?", SEQ[idx[0]], [SEQ[i] for i in idx[1:]], ac)
        if tip == 'son': return q(f"{konu} sırasına göre aşağıdakilerden hangisi diğerlerinden sonra gelir?", SEQ[idx[-1]], [SEQ[i] for i in idx[:-1]], ac)
        r = ['I', 'II', 'III', 'IV', 'V'][:n]; et = {i: r[j] for j, i in enumerate(karis)}
        d = " – ".join(et[i] for i in idx)
        from itertools import permutations
        yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
        govde = "<br>".join(f"{et[i]}. {SEQ[i]}" for i in karis)
        return q(f"{govde}<br>{konu} bakımından doğru sıralama hangisidir?", d, R.sample(yan, 3), ac)
    f.__name__ = 'sira_s'; return f
