# 7. sınıf Matematik · 1. ünite: Sayılar ve Nicelikler (1)
# K1 Tam sayılar ve rasyonel sayılar · K2 Ondalık gösterim · K3 Karşılaştırma ve sıralama · K4 İşlemler
K = {}
PAY = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
def rkes(R, mx=9, neg=True):
    b = R.choice(PAY); a = R.randint(1, mx)
    x = Fr(a, b)
    if x.denominator == 1: x += Fr(1, b if b > 1 else 2)
    return -x if neg and R.random() < .5 else x

# ---------------- K1 Tam sayılar ve rasyonel sayılar ----------------
def k1_mutlak(R):
    a, b = R.randint(2, 30), R.randint(2, 30); sa, sb = R.choice([-1, 1]), R.choice([-1, 1])
    v = a + b
    return q(f"|{ts(sa * a)}| + |{ts(sb * b)}| işleminin sonucu kaçtır?", ts(v), sec(R, ts(v), [ts(sa * a + sb * b), ts(-v), ts(a - b), ts(b - a), ts(v + 1)]), f"|{ts(sa * a)}| = {a}, |{ts(sb * b)}| = {b}; {a} + {b} = {v}.")
def k1_mutlak_fark(R):
    a, b = R.randint(2, 25), R.randint(2, 25)
    v = a - b
    return q(f"|{ts(-a)}| − |{ts(b)}| işleminin sonucu kaçtır?", ts(v), sec(R, ts(v), [ts(-a - b), ts(a + b), ts(-v), ts(v + 1), ts(v - 1)]), f"|{ts(-a)}| = {a}, |{b}| = {b}; {a} − {b} = {ts(v)}.")
def k1_dogru(R):
    a, d = R.randint(-9, 9), R.randint(3, 12); yon = R.choice(['sağındaki', 'solundaki'])
    v = a + d if yon == 'sağındaki' else a - d
    return q(f"Sayı doğrusunda {ts(a)} sayısının {d} birim {yon} sayı kaçtır?", ts(v), sec(R, ts(v), [ts(a - d if v == a + d else a + d), ts(-v), ts(v + 1), ts(v - 1)]), f"{yon.replace('ındaki', 'a').replace('undaki', 'a')} gitmek: {ts(a)} {'+' if v > a else '−'} {d} = {ts(v)}.")
def k1_arasi(R):
    a, b = R.randint(2, 15), R.randint(2, 15)
    v = a + b - 1
    return q(f"{ts(-a)} ile {ts(b)} arasında (bu sayılar hariç) kaç tam sayı vardır?", str(v), sec(R, str(v), [str(v + 1), str(v + 2), str(v - 1), str(abs(b - a))]), f"{MINUS}{ek(a - 1, 'den')} {ek(b - 1, 'e')} kadar: {a - 1} negatif, 0 ve {b - 1} pozitif → {v} tam sayı.")
def k1_sicak(R):
    a, d = R.randint(2, 12), R.randint(3, 15); v = -a + d
    return q(f"Sabah hava sıcaklığı {ts(-a)} °C idi. Öğlene kadar sıcaklık {d} °C arttı. Öğlen hava sıcaklığı kaç °C oldu?", f"{ts(v)} °C", sec(R, f"{ts(v)} °C", [f"{ts(x)} °C" for x in [-a - d, a + d, -v, v + 1, v - 1]]), f"{ts(-a)} + {d} = {ts(v)}.")
def k1_deniz(R):
    a, d = R.randint(10, 40), R.randint(3, 9)
    v = -a + d
    return q(f"Bir dalgıç deniz seviyesinin {a} m altındadır. {d} m yükselirse dalgıcın bulunduğu yer hangi tam sayıyla gösterilir?", ts(v), sec(R, ts(v), [ts(-a - d), ts(a - d), ts(a + d), ts(v - 1)]), f"Deniz seviyesinin altı negatiftir: {ts(-a)} + {d} = {ts(v)}.")
def k1_ters(R):
    x = rkes(R)
    return q(f"{rs(x)} sayısının ters işaretlisi hangisidir?", rs(-x), sec(R, rs(-x), [rs(x), rs(1 / x), rs(-1 / x), rs(-x + 1)]), f"Ters işaretli sayının işareti değişir: {rs(-x)}.")
def k1_tamli(R):
    b = R.choice([3, 4, 5, 6, 7, 8]); t = R.randint(1, 4); a = R.randint(1, b - 1)
    if gcd(a, b) > 1: raise Atla
    x = -(t + Fr(a, b))
    return q(f"{tamli(x)} sayısının bileşik kesir gösterimi hangisidir?", rs(x), sec(R, rs(x), [rs(-Fr(t * b - a, b)), rs(-Fr(t + a, b)), rs(-x), rs(-Fr(t * a + b, b))]), f"{t} × {b} + {a} = {t * b + a}; işaret korunur: {rs(x)}.")
def k1_denk(R):
    a, b = R.randint(1, 8), R.randint(2, 9)
    if gcd(a, b) > 1 or a == b: raise Atla
    k = R.randint(2, 5)
    d = f"{{{{{a * k}/{MINUS}{b * k}}}}}"
    yan = [kes(a * k, b * k), f"{{{{{MINUS}{a * k}/{MINUS}{b * k}}}}}", rs(-Fr(b, a)), rs(-Fr(a + k, b + k))]
    return q(f"Aşağıdakilerden hangisi {rs(-Fr(a, b))} sayısına eşittir?", d, sec(R, d, yan), f"Pay ve payda {k} ile genişletilir; eksi işareti paydada da olabilir: {a * k}/(−{b * k}) = −{a}/{b}.")
def k1_abs_denk(R):
    a = R.randint(3, 15); tip = R.choice(['toplamı', 'çarpımı'])
    v = 0 if tip == 'toplamı' else -a * a
    return q(f"|x| = {a} eşitliğini sağlayan x tam sayılarının {tip} kaçtır?", ts(v), sec(R, ts(v), [ts(a), ts(2 * a), ts(a * a), ts(-a), ts(-2 * a)]), f"x = {a} ya da x = {ts(-a)}; {tip}: {ts(v)}.")
def k1_uzak(R):
    a, b = R.randint(2, 12), R.randint(2, 12)
    v = a + b
    return q(f"Sayı doğrusunda {ts(-a)} ile {ts(b)} sayıları arasındaki uzaklık kaç birimdir?", str(v), sec(R, str(v), [str(abs(a - b)), str(v + 1), str(v - 1), ts(-v)]), f"|{ts(b)} − ({ts(-a)})| = {b} + {a} = {v}.")
K1_K = L([("Aşağıdakilerden hangisi bir tam sayı değildir?", "{{1/2}}", ["−7", "0", "15"], "{{1/2}} bir tam sayı değil, rasyonel sayıdır."),
          ("Her tam sayı için hangisi doğrudur?", "Bir rasyonel sayıdır.", ["Pozitiftir.", "Doğal sayıdır.", "Kesirli sayıdır."], "Her tam sayı paydası 1 olan bir kesir olarak yazılabilir."),
          ("Bir sayının sayı doğrusunda 0'a olan uzaklığına ne ad verilir?", "Mutlak değer", ["Ters işaretli", "Çarpmaya göre tersi", "Ondalık gösterim"], "|−5| = 5.")])
K1_C = L([("Aşağıdakilerden hangisi her zaman doğrudur?", "Her doğal sayı bir tam sayıdır.", ["Her rasyonel sayı bir tam sayıdır.", "Her tam sayı bir doğal sayıdır.", "Her negatif sayı bir doğal sayıdır."], "Doğal sayılar ⊂ tam sayılar ⊂ rasyonel sayılar."),
          ("Paydası 0 olan bir kesir için hangisi söylenir?", "Tanımsızdır, rasyonel sayı değildir.", ["0'a eşittir.", "Paya eşittir.", "Negatif bir rasyonel sayıdır."], "Rasyonel sayıda payda 0 olamaz.")])
K[1] = {
 'kolay': uret(K1_K + [k1_mutlak, k1_dogru, k1_sicak, k1_ters, k1_deniz], 15, tavan=3),
 'zor': uret([k1_mutlak_fark, k1_arasi, k1_tamli, k1_uzak, k1_denk, k1_sicak, k1_dogru], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_abs_denk, k1_denk, k1_arasi, k1_uzak, k1_tamli, k1_mutlak_fark], 15, tavan=3),
}

# ---------------- K2 Ondalık gösterim ----------------
SON_P = [2, 4, 5, 8, 10, 20, 25, 40, 50]
DEV_P = [3, 6, 9, 11, 12, 15, 18, 33, 7]
def k2_ceviri(R):
    b = R.choice(SON_P); a = R.randint(1, 3 * b)
    x = Fr(a, b)
    if x.denominator == 1: raise Atla
    yan = [dv(x * 10), dv(x / 10), dv(x + Fr(1, 10)), f"{a},{b}", dv(Fr(b, a)) if Fr(b, a) != x else dv(x + 1)]
    return q(f"{kes(a, b)} kesrinin ondalık gösterimi hangisidir?", dv(x), sec(R, dv(x), yan), f"{a} ÷ {b} = {dv(x)}.")
def k2_devir(R):
    b = R.choice(DEV_P); a = R.randint(1, b - 1); x = Fr(a, b)
    if sonlu(x): raise Atla
    y = dv(x)
    yan = dv_yan(x) + [dv(Fr(a, 9)) if Fr(a, 9) != x else dv(Fr(a + 1, 9)), dv(Fr(a + 1, b)) if not sonlu(Fr(a + 1, b)) else dv(Fr(a, 9) + Fr(1, 9))]
    return q(f"{kes(a, b)} rasyonel sayısının ondalık gösterimi hangisidir?", y, sec(R, y, yan), f"{a} ÷ {b} işleminde kalanlar tekrar eder: {y}.")
def k2_sonlu_hangi(R):
    b1 = R.choice(SON_P); a1 = R.randint(1, b1 - 1)
    if Fr(a1, b1).denominator == 1: raise Atla
    yan = []
    for b in R.sample(DEV_P, 5):
        a = R.randint(1, b - 1)
        if not sonlu(Fr(a, b)): yan.append(kes(a, b))
    return q("Aşağıdaki rasyonel sayılardan hangisinin ondalık gösterimi sonludur (devirli değildir)?", kes(a1, b1), sec(R, kes(a1, b1), yan), f"Sadeleşmiş paydasının asal çarpanları yalnızca 2 ve 5 olduğu için {kes(a1, b1)} sonludur.")
def k2_sonlu_tuzak(R):
    p = R.choice([3, 7, 9]); b = R.choice([2, 4, 5, 8, 10]) * p; a = p * R.randint(1, b // p - 1)
    x = Fr(a, b)
    if not sonlu(x) or a >= b: raise Atla
    yan = []
    for bb in [3, 6, 7, 9, 11, 12, 15, 21]:
        aa = R.randint(1, bb - 1)
        if not sonlu(Fr(aa, bb)): yan.append(kes(aa, bb))
    return q("Aşağıdaki kesirlerden hangisinin ondalık gösterimi sonludur?", kes(a, b), sec(R, kes(a, b), yan), f"{kes(a, b)} = {kesF(x)} olarak sadeleşir; payda yalnızca 2 ve 5 çarpanlarını içerdiği için sonludur: {dv(x)}.")
def k2_geri(R):
    b = R.choice([4, 5, 8, 20, 25, 50]); a = R.randint(1, b - 1); x = Fr(a, b)
    if x.denominator != b: raise Atla
    s = dv(x)
    return q(f"{s} ondalık gösteriminin en sade kesir biçimi hangisidir?", kesF(x), sec(R, kesF(x), [kes(x.numerator + 1, x.denominator), kes(x.numerator, x.denominator + 1), kes(int(s.replace(',', '').lstrip('0') or 0), 10), kes(x.denominator, x.numerator)]), f"{s} = {kes(int(s.split(',')[1]), 10 ** len(s.split(',')[1]))} = {kesF(x)}.")
def k2_devir_geri(R):
    tip = R.choice([1, 2, 3])
    if tip == 1: a = R.randint(1, 8); x = Fr(a, 9); g = f"0,<span style='text-decoration:overline'>{a}</span>"; ac = f"0,{a}̅ = {kes(a, 9)}"
    elif tip == 2:
        a = R.randint(10, 98)
        if a % 11 == 0: raise Atla
        x = Fr(a, 99); g = f"0,<span style='text-decoration:overline'>{a}</span>"; ac = f"Devreden iki basamak: {kes(a, 99)} = {kesF(x)}"
    else:
        a, b = R.randint(1, 8), R.randint(1, 9)
        if a == b: raise Atla
        x = Fr(10 * a + b - a, 90); g = f"0,{a}<span style='text-decoration:overline'>{b}</span>"; ac = f"({a}{b} − {a}) / 90 = {kes(10 * a + b - a, 90)} = {kesF(x)}"
    yan = [kesF(x + Fr(1, 9)), kesF(x * Fr(9, 10)), kesF(x + Fr(1, 10)), kesF(x - Fr(1, 90)) if x > Fr(1, 90) else kesF(x + Fr(2, 9))]
    return q(f"{g} devirli ondalık gösteriminin kesir biçimi hangisidir?", kesF(x), sec(R, kesF(x), yan), ac + ".")
def k2_basamak(R):
    b = R.choice([7, 11, 37, 27]); a = R.randint(1, b - 1); x = Fr(a, b)
    if sonlu(x): raise Atla
    t, r = divmod(a, b); dig = []
    for _ in range(60): r *= 10; dig.append(r // b); r %= b
    n = R.randint(15, 50); d = dig[n - 1]
    return q(f"{kes(a, b)} sayısının ondalık gösteriminde virgülden sonraki {n}. basamakta hangi rakam vardır?", str(d), sec(R, str(d), [str(v) for v in set(dig[:12])] + [str((d + 1) % 10), str((d + 3) % 10)]),
             f"{kes(a, b)} = {dv(x)}. Devreden kısmın uzunluğuna göre {n}. basamak {d} olur.")
K2_K = L([("{{1/3}} sayısının ondalık gösterimi hangisidir?", "0,<span style='text-decoration:overline'>3</span>", ["0,3", "0,03", "3,3"], "1 ÷ 3 = 0,333…"),
          ("Ondalık gösterimde devreden kısmı göstermek için ne yapılır?", "Devreden rakamların üzerine çizgi çekilir.", ["Rakamlar parantez dışına yazılır.", "Virgül kaldırılır.", "Rakamların altı çizilir."], "0,3̅ biçiminde gösterilir.")])
K2_C = L([("Sadeleştirilmiş bir kesrin ondalık gösterimi ne zaman sonludur?", "Paydanın asal çarpanları yalnızca 2 ve 5 ise", ["Payı çift ise", "Paydası tek ise", "Payı paydasından küçük ise"], "Payda 10'un kuvvetine genişletilebilmelidir."),
          ("0,<span style='text-decoration:overline'>9</span> sayısı aşağıdakilerden hangisine eşittir?", "1", ["0,9", "{{9/10}}", "{{99/100}}"], "0,9̅ = 9/9 = 1.")])
K[2] = {
 'kolay': uret(K2_K + [k2_ceviri, k2_geri, k2_devir, k2_sonlu_hangi], 15, tavan=4),
 'zor': uret([k2_devir, k2_devir_geri, k2_sonlu_hangi, k2_ceviri, k2_geri], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_basamak, k2_sonlu_tuzak, k2_devir_geri, k2_devir], 15, tavan=4),
}

# ---------------- K3 Karşılaştırma ve sıralama ----------------
def _goster(R, x):
    x = Fr(x)
    if sonlu(x) and x.denominator != 1 and R.random() < .4: return dv(x)
    return rs(x)
def _dort(R):
    xs = set()
    while len(xs) < 4: xs.add(rkes(R, 12))
    return list(xs)
def k3_buyuk(R):
    xs = _dort(R); g = [_goster(R, x) for x in xs]; m = xs.index(max(xs))
    return q(f"Aşağıdaki sayılardan hangisi en büyüktür?", g[m], [g[i] for i in range(4) if i != m], f"Ondalık gösterimleri: {', '.join(f'{gg} ≈ {od(x)}' for gg, x in zip(g, xs))}.")
def k3_kucuk(R):
    xs = _dort(R); g = [_goster(R, x) for x in xs]; m = xs.index(min(xs))
    return q(f"Aşağıdaki sayılardan hangisi en küçüktür?", g[m], [g[i] for i in range(4) if i != m], f"Ondalık gösterimleri: {', '.join(f'{gg} ≈ {od(x)}' for gg, x in zip(g, xs))}.")
def k3_sirala(R):
    xs = list({rkes(R, 12) for _ in range(3)})
    if len(xs) < 3: raise Atla
    ad = ['a', 'b', 'c']; tanim = ', '.join(f"{n} = {rs(x)}" for n, x in zip(ad, xs))
    o = sorted(range(3), key=lambda i: xs[i]); d = ' < '.join(ad[i] for i in o)
    from itertools import permutations
    yan = [' < '.join(ad[i] for i in p) for p in permutations(range(3)) if list(p) != o]
    return q(f"{tanim} olduğuna göre aşağıdaki sıralamalardan hangisi doğrudur?", d, sec(R, d, yan), f"Ondalık değerler: {', '.join(f'{n} ≈ {od(x)}' for n, x in zip(ad, xs))}.")
def k3_arasi(R):
    a = rkes(R, 10); b = a + Fr(R.randint(1, 3), R.choice([2, 3, 4]))
    m = (a + b) / 2
    yan = [rs(a - Fr(1, 2)), rs(b + Fr(1, 3)), rs(a - 1), rs(b + 1), rs(-m) if -m < a or -m > b else rs(b + 2)]
    return q(f"Aşağıdaki sayılardan hangisi {rs(a)} ile {rs(b)} arasındadır?", rs(m), sec(R, rs(m), yan), f"{rs(a)} ≈ {od(a)}, {rs(b)} ≈ {od(b)}; {rs(m)} ≈ {od(m)} bu iki sayı arasındadır.")
def k3_neg(R):
    a, b = rkes(R, 9, False), rkes(R, 9, False)
    if a == b: raise Atla
    buyuk = -a if -a > -b else -b; kucuk = -b if buyuk == -a else -a
    d = f"{rs(buyuk)} > {rs(kucuk)}"
    return q(f"{rs(-a)} ile {rs(-b)} sayıları için hangisi doğrudur?", d, [f"{rs(kucuk)} > {rs(buyuk)}", f"{rs(-a)} = {rs(-b)}", f"|{rs(buyuk)}| > |{rs(kucuk)}|"], f"Negatif sayılarda mutlak değeri büyük olan daha küçüktür.")
def k3_pay_esit(R):
    a = R.randint(2, 9); bs = sorted(R.sample(range(a + 1, a + 15), 4))
    d = kes(a, bs[0])
    return q(f"{', '.join(kes(a, b) for b in R.sample(bs, 4))} kesirlerinden en büyüğü hangisidir?", d, [kes(a, b) for b in bs[1:]], "Payları eşit pozitif kesirlerde paydası küçük olan büyüktür.")
def k3_kac_tam(R):
    a, b = rkes(R, 30), rkes(R, 30)
    lo, hi = min(a, b), max(a, b)
    import math
    n = sum(1 for k in range(math.floor(lo) - 1, math.ceil(hi) + 2) if lo < k < hi)
    if n < 1: raise Atla
    return q(f"{rs(lo)} ile {rs(hi)} arasında kaç tam sayı vardır?", str(n), sec(R, str(n), [str(n + 1), str(n - 1), str(n + 2), str(max(n - 2, 0))]), f"{rs(lo)} ≈ {od(lo, 2)}, {rs(hi)} ≈ {od(hi, 2)}; aradaki tam sayılar sayılınca {n} bulunur.")
K3_K = L([("Aşağıdakilerden hangisi doğrudur?", "−3 < −1", ["−3 > −1", "−5 > 0", "−1 < −2"], "Negatiflerde mutlak değeri büyük olan küçüktür."),
          ("Sayı doğrusunda sağa doğru gidildikçe sayılar nasıl değişir?", "Büyür.", ["Küçülür.", "Değişmez.", "Negatif olur."], "Sağdaki sayı soldakinden büyüktür.")])
K3_C = L([("a < 0 < b olduğuna göre aşağıdakilerden hangisi kesinlikle doğrudur?", "a · b < 0", ["a + b > 0", "a + b < 0", "|a| < |b|"], "Ters işaretli sayıların çarpımı negatiftir; toplamın işareti mutlak değerlere bağlıdır.")])
K[3] = {
 'kolay': uret(K3_K + [k3_buyuk, k3_kucuk, k3_neg, k3_pay_esit], 15, tavan=4),
 'zor': uret([k3_buyuk, k3_kucuk, k3_sirala, k3_arasi, k3_neg], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_sirala, k3_arasi, k3_kac_tam, k3_buyuk, k3_kucuk], 15, tavan=3),
}

# ---------------- K4 İşlemler ----------------
def _ikiop(R, op):
    a, b = rkes(R, 9), rkes(R, 9)
    v = {'+': a + b, '−': a - b, '·': a * b, ':': a / b}[op]
    return a, b, v
def k4_top(R):
    a, b, v = _ikiop(R, '+')
    return q(f"{rs(a)} + {rp(b)} işleminin sonucu kaçtır?", rs(v), sec(R, rs(v), yakF(v, [a - b, Fr(a.numerator + b.numerator, a.denominator + b.denominator)])), f"Paydalar eşitlenir: {rs(a)} + {rp(b)} = {rs(v)}.")
def k4_cik(R):
    a, b, v = _ikiop(R, '−')
    return q(f"{rs(a)} − {rp(b)} işleminin sonucu kaçtır?", rs(v), sec(R, rs(v), yakF(v, [a + b])), f"Çıkanın işareti değiştirilip toplanır: {rs(a)} + {rp(-b)} = {rs(v)}.")
def k4_carp(R):
    a, b, v = _ikiop(R, '·')
    return q(f"{rs(a)} · {rp(b)} işleminin sonucu kaçtır?", rs(v), sec(R, rs(v), yakF(v, [a / b, a + b])), f"Paylar ve paydalar çarpılır; işaret kuralı uygulanır: {rs(v)}.")
def k4_bol(R):
    a, b, v = _ikiop(R, ':')
    return q(f"{rs(a)} : {rp(b)} işleminin sonucu kaçtır?", rs(v), sec(R, rs(v), yakF(v, [a * b, 1 / v])), f"Bölme, ikinci sayının çarpmaya göre tersiyle çarpmadır: {rs(a)} · {rp(1 / b)} = {rs(v)}.")
def k4_tam(R):
    a, b, c = R.randint(-12, 12), R.randint(-9, 9), R.randint(-9, 9)
    if b in (0, 1, -1) or c in (0, 1, -1) or min(a, b, c) >= 0: raise Atla
    v = a + b * c
    return q(f"{ts(a)} + {pr(b)} · {pr(c)} işleminin sonucu kaçtır?", ts(v), sec(R, ts(v), [ts((a + b) * c), ts(a - b * c), ts(-v), ts(v + 1), ts(v - 1)]), f"Önce çarpma: {pr(b)} · {pr(c)} = {ts(b * c)}; {ts(a)} + {pr(b * c)} = {ts(v)}.")
def k4_oncelik(R):
    a, b, c, d = R.randint(2, 9), R.randint(2, 6), R.randint(2, 9), R.randint(2, 9)
    v = -a * b - (c - d) * 2
    return q(f"{ts(-a)} · {b} − ({c} − {d}) · 2 işleminin sonucu kaçtır?", ts(v), sec(R, ts(v), [ts(-a * b - c - d * 2), ts(-a * b + (c - d) * 2), ts(-v), ts(v + 2), ts(v - 2)]), f"Parantez: {ts(c - d)}; çarpmalar: {ts(-a * b)} ve {ts((c - d) * 2)}; {ts(-a * b)} − {pr((c - d) * 2)} = {ts(v)}.")
def k4_depo(R):
    b = R.choice([6, 8, 10, 12]); a = R.randint(b // 2 + 1, b - 1); c = R.randint(1, a - 1)
    x, y = Fr(a, b), Fr(c, b * 2 if R.random() < .5 else b)
    if y >= x: raise Atla
    v = x - y
    return q(f"Bir su deposunun {kesF(x)}'i doludur. Deponun tamamının {kesF(y)}'i kadar su kullanılırsa depoda deponun kaçta kaçı kadar su kalır?", kesF(v), sec(R, kesF(v), [kesF(x + y), kesF(1 - v), kesF(x * y), kesF(v + Fr(1, b))]), f"{kesF(x)} − {kesF(y)} = {kesF(v)}.")
def k4_para(R):
    t = R.choice([120, 180, 240, 300, 360, 480, 600]); a, b = R.choice([(1, 3), (1, 4), (2, 5), (1, 6), (3, 8)]), R.choice([(1, 2), (1, 3), (1, 4)])
    x = Fr(*a) * t; kalan = t - x; y = Fr(*b) * kalan; v = kalan - y
    if v.denominator != 1 or x.denominator != 1: raise Atla
    return q(f"Elif {t} TL'sinin {kes(*a)}'ini kitaba, kalan parasının {kes(*b)}'sini kırtasiyeye harcadı. Elif'in kaç TL'si kaldı?", f"{int(v)} TL", sec(R, f"{int(v)} TL", [f"{int(x)} TL", f"{int(kalan)} TL", f"{int(t - x - Fr(*b) * t)} TL" if (t - x - Fr(*b) * t).denominator == 1 else f"{int(v) + 10} TL", f"{int(v) - 10} TL"]),
             f"Kitap: {int(x)} TL, kalan {int(kalan)} TL; kırtasiye: {int(y)} TL; kalan {int(v)} TL.")
def k4_ifade(R):
    a, b, c = rkes(R, 5), rkes(R, 5), R.choice([2, 3, 4])
    v = (a - b) * c
    return q(f"({rs(a)} − {rp(b)}) · {c} işleminin sonucu kaçtır?", rs(v), sec(R, rs(v), yakF(v, [a - b * c, a * c - b])), f"Önce parantez: {rs(a - b)}; sonra {c} ile çarp: {rs(v)}.")
def k4_ust(R):
    a = R.randint(2, 5); n = R.choice([2, 3])
    v = (-a) ** n
    return q(f"({ts(-a)})^{n} işleminin sonucu kaçtır?".replace('^2', '²').replace('^3', '³'), ts(v), sec(R, ts(v), [ts(-v), ts(-a * n), ts(a * n), ts(v + 1)]), f"Negatif sayının {'çift' if n % 2 == 0 else 'tek'} kuvveti {'pozitif' if n % 2 == 0 else 'negatif'}tir: {ts(v)}.")
K4_K = L([("Aynı işaretli iki sayı çarpıldığında sonucun işareti ne olur?", "Pozitif", ["Negatif", "Sıfır", "Belirlenemez"], "(−)·(−) = (+), (+)·(+) = (+)."),
          ("(−6) : (+2) işleminin sonucu kaçtır?", "−3", ["3", "−12", "−4"], "Farklı işaret → negatif.")])
K4_C = L([("a < 0 ve b < 0 olmak üzere aşağıdakilerden hangisi kesinlikle pozitiftir?", "a · b", ["a + b", "a − b", "b − a"], "İki negatifin çarpımı pozitiftir; diğerleri sayılara bağlıdır.")])
K[4] = {
 'kolay': uret(K4_K + [k4_tam, k4_top, k4_carp, k4_ust], 15, tavan=4),
 'zor': uret([k4_top, k4_cik, k4_carp, k4_bol, k4_tam, k4_depo], 15, tavan=3),
 'cokzor': uret(K4_C + [k4_oncelik, k4_ifade, k4_para, k4_depo, k4_bol, k4_cik], 15, tavan=3),
}

U = {
 'kolay': uret(L([("Hangisi bir rasyonel sayı değildir?", "{{5/0}}", ["−{{2/3}}", "0", "1,5"], "Paydası 0 olan ifade tanımsızdır.")]) +
               [k1_mutlak, k1_ters, k2_ceviri, k2_devir, k3_buyuk, k3_neg, k4_tam, k4_carp], 20, tavan=3),
 'zor': uret([k1_arasi, k1_tamli, k2_devir_geri, k2_sonlu_hangi, k3_sirala, k3_arasi, k4_top, k4_cik, k4_bol, k4_depo], 20, tavan=3),
 'cokzor': uret([k1_abs_denk, k1_denk, k2_basamak, k2_sonlu_tuzak, k3_kac_tam, k3_sirala, k4_oncelik, k4_para, k4_ifade], 20, tavan=3),
}
