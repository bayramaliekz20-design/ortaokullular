# 8. sınıf Matematik · 2. ünite: Üslü İfadeler
K = {}
# ---------------- K1 Tam sayıların kuvvetleri ----------------
def u_hes(R):
    a = R.choice([-5, -4, -3, -2, 2, 3, 4, 5, -6, 6, 7, -7]); n = R.randint(2, 4 if abs(a) < 5 else 3); v = a ** n
    return q(f"{us(a, n)} ifadesinin değeri kaçtır?", ts(v), sec(R, ts(v), [ts(-v), ts(a * n), ts(a + n), ts(v + a), ts(abs(a) ** (n - 1))]), f"{' · '.join([pr(a)] * n)} = {ts(v)}.")
def u_isaret(R):
    a = R.randint(2, 6); n = R.randint(2, 4); v1 = -(a ** n); v2 = (-a) ** n
    return q(f"−{a}<sup>{n}</sup> ve {us(-a, n)} ifadelerinin değerleri sırasıyla hangisidir?", f"{ts(v1)} ve {ts(v2)}", [f"{ts(v2)} ve {ts(v1)}", f"{ts(v1)} ve {ts(v1)}", f"{ts(-v1)} ve {ts(-v1)}"] if v1 != v2 else (_ for _ in ()).throw(Atla()),
             f"−{a}<sup>{n}</sup>'de üs yalnız {a}'e aittir: {ts(v1)}. {us(-a, n)}'de taban −{a}'tür: {ts(v2)}.")
def u_neg(R):
    a = R.choice([2, 3, 4, 5, 10]); n = R.randint(1, 3 if a < 10 else 4); v = a ** n
    return q(f"{us(a, -n)} ifadesinin değeri hangisidir?", kes(1, v), sec(R, kes(1, v), [ts(-v), kes(1, a * n), ts(-a * n), kes(n, a), kes(1, v * a)]), f"{us(a, -n)} = 1 / {us(a, n)} = {kes(1, v)}.")
def u_kesir(R):
    a, b = R.sample([2, 3, 4, 5, 7], 2); n = R.randint(2, 3)
    if gcd(a, b) != 1: raise Atla
    tip = R.choice(['poz', 'neg'])
    if tip == 'poz':
        v = Fr(a ** n, b ** n)
        return q(f"({kes(a, b)})<sup>{n}</sup> ifadesinin değeri hangisidir?", rs(v), sec(R, rs(v), [rs(Fr(a * n, b * n)) if Fr(a * n, b * n) != v else rs(Fr(a, b ** n)), rs(Fr(a, b ** n)), rs(Fr(a ** n, b)), rs(Fr(b ** n, a ** n))]), f"Pay ve paydanın {n}. kuvveti alınır: {rs(v)}.")
    v = Fr(b ** n, a ** n)
    return q(f"({kes(a, b)})<sup>{ts(-n)}</sup> ifadesinin değeri hangisidir?", rs(v), sec(R, rs(v), [rs(-Fr(a ** n, b ** n)), rs(Fr(a ** n, b ** n)), rs(-v), rs(Fr(b * n, a * n)) if Fr(b * n, a * n) != v else rs(v + 1)]), f"Negatif üs kesri ters çevirir: ({kes(b, a)})<sup>{n}</sup> = {rs(v)}.")
def u_sifir(R):
    a = R.choice([-9, -7, 5, 12, 2026, -100]); b = R.randint(2, 5); c = R.randint(1, 3)
    v = 1 + b ** c
    return q(f"{us(a, 0)} + {us(b, c)} işleminin sonucu kaçtır?", str(v), sec(R, str(v), [str(b ** c), str(a + b ** c), str(v + 1), str(b * c + 1)]), f"Sıfırdan farklı her sayının 0. kuvveti 1'dir: 1 + {b ** c} = {v}.")
def u_sira(R):
    a = R.randint(2, 4); ns = R.sample([2, 3, 4, 5], 3); xs = [(-a) ** n for n in ns]
    if len(set(xs)) < 3: raise Atla
    m = max(xs); i = xs.index(m)
    secs = [us(-a, n) for n in ns] + [f"−{a}<sup>{ns[0]}</sup>"]
    if -(a ** ns[0]) >= m: raise Atla
    return q("Aşağıdakilerden hangisinin değeri en büyüktür?", us(-a, ns[i]), [x for x in secs if x != us(-a, ns[i])][:3], "Değerler: " + ", ".join(f"{us(-a, n)} = {ts((-a) ** n)}" for n in ns) + f", −{a}<sup>{ns[0]}</sup> = {ts(-(a ** ns[0]))}.")
def u_tek(R):
    n = R.randint(11, 99); a = R.choice([-1, 1]); b = R.choice([-1, 1]); m = R.randint(10, 99)
    v = a ** n + b ** m
    return q(f"{us(a, n)} + {us(b, m)} işleminin sonucu kaçtır?", ts(v), sec(R, ts(v), [ts(x) for x in [-2, 0, 2, 1, -1] if x != v]), f"{us(a, n)} = {ts(a ** n)}, {us(b, m)} = {ts(b ** m)}; toplam {ts(v)}. (−1'in çift kuvveti 1, tek kuvveti −1'dir.)")
NE1 = [("Negatif bir sayının çift kuvveti pozitiftir.", True, ""), ("Negatif bir sayının tek kuvveti negatiftir.", True, ""), ("−2<sup>4</sup> = 16'dır.", False, "−16'dır; üs yalnız 2'ye aittir"),
       ("Sıfırdan farklı her sayının sıfırıncı kuvveti 1'dir.", True, ""), ("2<sup>−3</sup> = −8'dir.", False, "1/8'dir"), ("1'in bütün kuvvetleri 1'dir.", True, ""), ("Negatif üs, sayıyı negatif yapar.", False, "çarpmaya göre tersini alır"),
       ("(−3)<sup>2</sup> ile −3<sup>2</sup> eşittir.", False, "9 ve −9'dur"), ("Bir kesrin negatif kuvveti, ters çevrilmiş kesrin pozitif kuvvetidir.", True, ""), ("0<sup>5</sup> = 0'dır.", True, "")]
K[1] = {
 'kolay': uret([u_hes, u_neg, u_sifir, dogru_s(NE1, DS("Tam sayıların kuvvetleri"))], 15, tavan=5),
 'zor': uret([u_isaret, u_kesir, u_tek, u_neg, u_hes, dogru_s(NE1, YS("Tam sayıların kuvvetleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(L([("(−2)<sup>3</sup> · (−1)<sup>2025</sup> − (−3)<sup>0</sup> işleminin sonucu kaçtır?", "7", ["−9", "9", "−7"], "(−8)·(−1) − 1 = 8 − 1 = 7.")]) + [u_sira, u_kesir, u_isaret, u_tek, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Üslü ifadelerle işlemler ----------------
def i_carp(R):
    a = R.choice([2, 3, 5, 7, 10]); m, n = R.randint(2, 9), R.randint(-5, 9)
    if n == 0: raise Atla
    v = m + n
    return q(f"{us(a, m)} · {us(a, n)} işleminin sonucu hangisidir?", us(a, v), sec(R, us(a, v), [us(a, m * n), us(a * a, v), us(a, m - n), us(a, v + 1)]), f"Tabanlar aynı; üsler toplanır: {m} + {pr(n)} = {v}.")
def i_bol(R):
    a = R.choice([2, 3, 5, 7, 10]); m, n = R.randint(2, 12), R.randint(-4, 8)
    if n == 0 or m == n: raise Atla
    v = m - n
    return q(f"{us(a, m)} ÷ {us(a, n)} işleminin sonucu hangisidir?", us(a, v), sec(R, us(a, v), [us(a, m + n), us(a * a, v), us(a, m * n) if m * n != v else us(a, v + 2), us(a, n - m)]), f"Tabanlar aynı; üsler çıkarılır: {m} − {pr(n)} = {v}.")
def i_kuv(R):
    a = R.choice([2, 3, 5]); m, n = R.randint(2, 5), R.randint(2, 4); v = m * n
    return q(f"({us(a, m)})<sup>{n}</sup> ifadesi hangisine eşittir?", us(a, v), sec(R, us(a, v), [us(a, m + n), us(a, m ** n), us(a * n, m), us(a, v + 1)]), f"Kuvvetin kuvvetinde üsler çarpılır: {m} · {n} = {v}.")
def i_ayni_us(R):
    a, b = R.sample([2, 3, 4, 5], 2); n = R.randint(2, 6)
    return q(f"{us(a, n)} · {us(b, n)} işleminin sonucu hangisidir?", us(a * b, n), sec(R, us(a * b, n), [us(a * b, 2 * n), us(a + b, n), us(a * b, n * n), us(a, n * b)]), f"Üsler aynıysa tabanlar çarpılır: {us(a * b, n)}.")
def i_x(R):
    a = R.choice([2, 3]); x = R.randint(2, 8); c = R.randint(1, 3); v = a ** (x + c)
    return q(f"{us(a, 'x')} · {us(a, c)} = {sayi(v)} olduğuna göre x kaçtır?", str(x), sec(R, str(x), yakin(R, x, 4)), f"{sayi(v)} = {us(a, x + c)} → x + {c} = {x + c} → x = {x}.")
def i_topla(R):
    a = R.choice([2, 3, 5]); n = R.randint(3, 10); k = R.randint(2, 5)
    v = n + 1 if k == a else None
    if k == a:
        return q(f"{' + '.join([us(a, n)] * k)} toplamı hangisine eşittir?", us(a, n + 1), sec(R, us(a, n + 1), [us(a, n * k), us(a * k, n), us(a, n + k), us(k * a, n * k)]), f"{k} tane {us(a, n)} = {k} · {us(a, n)} = {us(a, 1)} · {us(a, n)} = {us(a, n + 1)}.")
    raise Atla
def i_ort(R):
    a = R.choice([2, 3]); n = R.randint(5, 12); m = R.randint(1, 3)
    if a == 2: ex = f"{us(4, m)}"; t = 2 * m
    else: ex = f"{us(9, m)}"; t = 2 * m
    v = n + t
    return q(f"{us(a, n)} · {ex} işleminin sonucu hangisidir?", us(a, v), sec(R, us(a, v), [us(a, n + m), us(a * a, n + m), us(a, n * t), us(a, v + 1)]), f"{ex} = {us(a, t)}; {n} + {t} = {v}.")
def i_karma(R):
    a = R.choice([2, 3, 5]); m, n, p = R.randint(3, 8), R.randint(2, 6), R.randint(2, 9)
    v = m * 2 + n - p
    return q(f"({us(a, m)})<sup>2</sup> · {us(a, n)} ÷ {us(a, p)} işleminin sonucu hangisidir?", us(a, v), sec(R, us(a, v), [us(a, m + 2 + n - p), us(a, 2 * m + n + p), us(a, m * n - p), us(a, v - 1)]), f"2·{m} + {n} − {p} = {v}.")
NE2 = [("Tabanlar aynıysa çarpmada üsler toplanır.", True, ""), ("Tabanlar aynıysa bölmede üsler çıkarılır.", True, ""), ("a<sup>m</sup> + a<sup>n</sup> = a<sup>m+n</sup>'dir.", False, "toplamada böyle bir kural yoktur"),
       ("(a<sup>m</sup>)<sup>n</sup> = a<sup>m·n</sup>'dir.", True, ""), ("Üsler aynıysa çarpmada tabanlar çarpılır.", True, ""), ("2<sup>3</sup> · 3<sup>3</sup> = 6<sup>6</sup>'dır.", False, "6<sup>3</sup>'tür"),
       ("3<sup>4</sup> + 3<sup>4</sup> + 3<sup>4</sup> = 3<sup>5</sup>'tir.", True, ""), ("2<sup>5</sup> ÷ 2<sup>5</sup> = 0'dır.", False, "2<sup>0</sup> = 1'dir"), ("4<sup>3</sup> = 2<sup>6</sup>'dır.", True, ""),
       ("(2<sup>3</sup>)<sup>2</sup> = 2<sup>9</sup>'dur.", False, "2<sup>6</sup>'dır")]
K[2] = {
 'kolay': uret([i_carp, i_bol, i_kuv, i_ayni_us, dogru_s(NE2, DS("Üslü ifadelerle işlemler"))], 15, tavan=4),
 'zor': uret([i_x, i_topla, i_ort, i_carp, i_bol, dogru_s(NE2, YS("Üslü ifadelerle işlemler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(L([("2<sup>x+1</sup> + 2<sup>x+1</sup> = 64 olduğuna göre x kaçtır?", "4", ["5", "3", "6"], "2 · 2<sup>x+1</sup> = 2<sup>x+2</sup> = 64 = 2<sup>6</sup> → x = 4.")]) + [i_karma, i_x, i_ort, i_topla, oncul_s(NE2, 4)], 15, tavan=4),
}
# ---------------- K3 Ondalık gösterim ve bilimsel gösterim ----------------
def b_coz(R):
    d = [R.randint(1, 9), R.randint(0, 9), R.randint(1, 9)]; e = R.randint(-2, 2)
    terms = [f"{d[i]} · {us(10, e - i)}" for i in range(3) if d[i]]
    val = sum(Fr(d[i]) * Fr(10) ** (e - i) for i in range(3))
    def yaz(v): return od(float(v), 4)
    return q(f"{' + '.join(terms)} çözümlemesi hangi sayıya aittir?", yaz(val), sec(R, yaz(val), [yaz(val * 10), yaz(val / 10), yaz(val * 100), yaz(val / 100)]), f"Basamak değerleri toplanır: {yaz(val)}.")
def b_bil(R):
    m = R.randint(11, 99); e = R.randint(3, 9); n = m * 10 ** (e - 1)
    return q(f"{sayi(n)} sayısının bilimsel gösterimi hangisidir?", bilim(m / 10, e), sec(R, bilim(m / 10, e), [bilim(m, e - 1), bilim(m / 10, e - 1), bilim(m / 10, e + 1), bilim(m / 100, e + 1)]), f"1 ≤ a < 10 olacak biçimde: {ond(m / 10)} × 10<sup>{e}</sup>.")
def b_kucuk(R):
    m = R.randint(11, 99); e = R.randint(2, 6); s_ = "0," + "0" * (e - 1) + str(m)
    return q(f"{s_} sayısının bilimsel gösterimi hangisidir?", bilim(m / 10, -e), sec(R, bilim(m / 10, -e), [bilim(m / 10, e), bilim(m / 10, -e - 1), bilim(m, -e - 1) if False else bilim(m / 10, -e + 1), bilim(m, -e)]), f"Virgül {e} basamak sağa kayar: {ond(m / 10)} × 10<sup>{ts(-e)}</sup>.")
def b_geri(R):
    m = R.randint(11, 99) / 10; e = R.choice([-4, -3, -2, 3, 4, 5, 6])
    v = Fr(round(m * 10), 10) * Fr(10) ** e
    yaz = lambda x: od(float(x), 6) if x < 1 else sayi(int(x))
    return q(f"{bilim(m, e)} hangi sayıya eşittir?", yaz(v), sec(R, yaz(v), [yaz(v * 10), yaz(v / 10), yaz(v * 100), yaz(v / 100)]), f"10<sup>{ts(e)}</sup> ile çarpmak virgülü {abs(e)} basamak {'sağa' if e > 0 else 'sola'} kaydırır.")
def b_carp(R):
    a, b = R.randint(2, 4), R.randint(2, 4); e1, e2 = R.randint(3, 8), R.randint(-5, 6)
    p = a * b; e = e1 + e2
    if p >= 10: m, e = p / 10, e + 1
    else: m = p
    return q(f"({bilim(a, e1)}) · ({bilim(b, e2)}) işleminin sonucunun bilimsel gösterimi hangisidir?", bilim(m, e), sec(R, bilim(m, e), [bilim(p, e1 * e2) if e1 * e2 != e else bilim(p, e + 2), bilim(m, e + 1), bilim(m, e - 1), bilim(a + b, e1 + e2)]), f"Katsayılar çarpılır ({p}), üsler toplanır ({e1} + {pr(e2)}); bilimsel gösterim: {bilim(m, e)}.")
def b_karsi(R):
    xs = [(R.randint(11, 99) / 10, R.randint(-6, 8)) for _ in range(4)]
    vals = [m * 10 ** e for m, e in xs]
    if len(set(vals)) < 4: raise Atla
    tip = R.choice(['en büyük', 'en küçük']); i = vals.index(max(vals) if tip == 'en büyük' else min(vals))
    return q(f"Aşağıdakilerden hangisi {tip}tür?", bilim(*xs[i]), [bilim(*x) for j, x in enumerate(xs) if j != i], "Önce 10'un kuvvetleri, eşitse katsayılar karşılaştırılır.")
def b_bag(R):
    ad, m, e = R.choice([("Dünya ile Güneş arası uzaklık", 1.5, 8), ("Işığın saniyedeki hızı", 3, 8), ("Bir kırmızı kan hücresinin çapı", 7, -6), ("Bir virüsün boyu", 1, -7), ("Dünya'nın kütlesi (kg)", 6, 24), ("Bir hidrojen atomunun çapı", 1, -10), ("Ay ile Dünya arası uzaklık (km)", 3.8, 5)])
    k = R.choice([2, 3, 4])
    p = m * k; e2 = e
    if p >= 10: p, e2 = p / 10, e + 1
    return q(f"{ad} yaklaşık {bilim(m, e)} birimdir. Bu değerin {k} katı bilimsel gösterimle hangisidir?", bilim(p, e2), sec(R, bilim(p, e2), [bilim(p, e2 + 1), bilim(m, e * k), bilim(p, e2 - 1), bilim(m + k, e)]), f"{ond(m)} · {k} = {ond(m * k)} → {bilim(p, e2)}.")
NE3 = [("Bilimsel gösterimde katsayı 1 ile 10 arasındadır (1 dahil, 10 hariç).", True, ""), ("0,005 = 5 × 10<sup>−3</sup>'tür.", True, ""), ("45 × 10<sup>3</sup> bir bilimsel gösterimdir.", False, "katsayı 10'dan küçük olmalı: 4,5 × 10<sup>4</sup>"),
       ("10<sup>−2</sup> = 0,01'dir.", True, ""), ("Çok küçük sayılarda 10'un üssü negatiftir.", True, ""), ("Bilimsel gösterimde katsayı 0 olabilir.", False, "1 ≤ a < 10 olmalıdır"),
       ("3,2 × 10<sup>5</sup> = 320 000'dir.", True, ""), ("10'un negatif kuvvetleri negatif sayılardır.", False, "pozitif ondalık sayılardır"), ("0,7 × 10<sup>3</sup> bilimsel gösterimdir.", False, "katsayı 1'den küçük olamaz"),
       ("Çözümlemede her basamak 10'un bir kuvvetiyle çarpılır.", True, "")]
K[3] = {
 'kolay': uret([b_bil, b_coz, b_geri, dogru_s(NE3, DS("Bilimsel gösterim"))], 15, tavan=5),
 'zor': uret([b_kucuk, b_carp, b_bag, b_bil, b_geri, dogru_s(NE3, YS("Bilimsel gösterim"), yanlis=True)], 15, tavan=3),
 'cokzor': uret([b_karsi, b_carp, b_kucuk, b_bag, b_coz, oncul_s(NE3, 4)], 15, tavan=3),
}
NEU = NE1 + NE2 + NE3
U = {
 'kolay': uret([u_hes, u_neg, i_carp, i_bol, i_kuv, b_bil, b_geri], 20, tavan=3),
 'zor': uret([u_isaret, u_kesir, i_x, i_ort, b_kucuk, b_carp, dogru_s(NEU, YS("Üslü ifadeler"), yanlis=True)], 20, tavan=3),
 'cokzor': uret([u_sira, i_karma, i_topla, b_karsi, b_bag, u_tek, oncul_s(NEU, 4)], 20, tavan=3),
}
