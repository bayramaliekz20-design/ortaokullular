# 8. sınıf Matematik · 6. ünite: Cebirsel İfadeler ve Özdeşlikler
K = {}
def pol(c, v='x'):
    """c: [a2, a1, a0] → ax² + bx + c (−, 1 katsayı düzgün)."""
    n = len(c) - 1; out = []
    for i, a in enumerate(c):
        e = n - i
        if a == 0: continue
        m = abs(a); ter = (f"{'' if m == 1 and e else m}{v}" + ("²" if e == 2 else "")) if e else str(m)
        out.append((a < 0, ter))
    if not out: return "0"
    s = (MINUS if out[0][0] else '') + out[0][1]
    for neg, t in out[1:]: s += f" {MINUS if neg else '+'} {t}"
    return s
def bn(a, b, v='x'):
    """(ax + b)"""
    return f"({pol([a, b], v)})"
def carp2(a, b, c, d): return [a * c, a * d + b * c, b * d]
def yanP(R, c):
    a, b, k = c
    return [pol(x) for x in [[a, b, -k], [a, -b, k], [a, b + 1, k], [a, 0, k], [a, b, k + 1], [a + 1, b, k], [0, b, k] if a else [1, b, k]] if x != c]
# ---------------- K1 Cebirsel ifadelerle çarpma ----------------
def c_tek(R):
    a = R.choice([2, 3, 4, 5, -2, -3]); b, c = R.randint(1, 9), R.choice([-7, -5, -3, -2, 2, 3, 4, 6])
    r = [a * b, a * c]
    return q(f"{a if a > 0 else '(' + ts(a) + ')'}x · {bn(b, c)} işleminin sonucu hangisidir?", pol(r + [0]), sec(R, pol(r + [0]), [pol([a * b, c, 0]), pol([a * b, 0, a * c]), pol([b, a * c, 0]), pol([a * b, -a * c, 0]), pol([a + b, a * c, 0])]), f"Dağılma özelliği: {ts(a)}x · {b}x + {ts(a)}x · {pr(c)} = {pol(r + [0])}.")
def c_iki(R):
    a, b = R.choice([1, 1, 2, 3]), R.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]); c, d = R.choice([1, 1, 2]), R.choice([-7, -5, -3, -2, 1, 2, 3, 4, 6])
    r = carp2(a, b, c, d)
    return q(f"{bn(a, b)} · {bn(c, d)} işleminin sonucu hangisidir?", pol(r), sec(R, pol(r), yanP(R, r)), f"Her terim diğer parantezdeki her terimle çarpılır: {pol(r)}.")
def c_alan(R):
    a, b = R.randint(1, 6), R.randint(1, 8); c, d = R.randint(1, 3), R.randint(1, 9)
    r = carp2(1, a, c, d)
    return q(f"Kenar uzunlukları {bn(1, a)} cm ve {bn(c, d)} cm olan bir dikdörtgenin alanını gösteren cebirsel ifade hangisidir?", pol(r), sec(R, pol(r), yanP(R, r)), f"Alan = {bn(1, a)} · {bn(c, d)} = {pol(r)}.")
def c_katsayi(R):
    a, b, c, d = R.choice([1, 2]), R.randint(-6, 6), R.choice([1, 2, 3]), R.randint(-6, 6)
    if b == 0 or d == 0: raise Atla
    r = carp2(a, b, c, d); tip = R.choice(['x’in katsayısı', 'sabit terim'])
    v = r[1] if tip.startswith('x') else r[2]
    return q(f"{bn(a, b)} · {bn(c, d)} çarpımının sonucunda {tip} kaçtır?", ts(v), sec(R, ts(v), [ts(x) for x in [v + 1, v - 1, -v, r[0], b + d, b * d if tip.startswith('x') else b + d] if x != v]), f"Sonuç {pol(r)}; {tip} = {ts(v)}.")
def c_cevre(R):
    a, b = R.randint(1, 5), R.randint(1, 9); c, d = R.randint(1, 4), R.randint(-3, 9)
    if d == 0: raise Atla
    v = [2 * (a + c), 2 * (b + d)]
    return q(f"Kenarları {bn(a, b)} cm ve {bn(c, d)} cm olan dikdörtgenin çevresini gösteren ifade hangisidir?", pol(v), sec(R, pol(v), [pol([a + c, b + d]), pol(carp2(a, b, c, d)), pol([2 * (a + c), b + d]), pol([4 * (a + c), 4 * (b + d)])]), f"Çevre = 2 · ({pol([a, b])} + {pol([c, d])}) = {pol(v)}.")
def c_cikar(R):
    a, b, c, d = 1, R.randint(1, 6), 1, R.randint(1, 6); k = R.randint(2, 5)
    r1 = carp2(a, b, c, d); r = [r1[0] - 0, r1[1] - k, r1[2]]
    return q(f"{bn(a, b)} · {bn(c, d)} − {k}x ifadesinin en sade biçimi hangisidir?", pol(r), sec(R, pol(r), [pol(r1), pol([1, r1[1] + k, r1[2]]), pol([1, r[1], r1[2] - k]), pol([1 - k, r1[1], r1[2]])]), f"{pol(r1)} − {k}x = {pol(r)}.")
NE1 = [("Çarpmada dağılma özelliği kullanılır.", True, ""), ("x · x = 2x'tir.", False, "x²'dir"), ("Benzer terimler toplanabilir.", True, ""), ("3x ile 3x² benzer terimdir.", False, "üsleri farklıdır"),
       ("(x + 2)(x + 3) = x² + 5x + 6'dır.", True, ""), ("Sabit terim, değişken içermeyen terimdir.", True, ""), ("2(x + 4) = 2x + 4'tür.", False, "2x + 8'dir"), ("Bir cebirsel ifadede katsayı, değişkenin önündeki sayıdır.", True, ""),
       ("(x − 1)(x + 1) çarpımında x'in katsayısı 2'dir.", False, "0'dır: x² − 1")]
K[1] = {
 'kolay': uret([c_tek, c_alan, c_iki, dogru_s(NE1, DS("Cebirsel ifadelerle çarpma"))], 15, tavan=5),
 'zor': uret([c_iki, c_katsayi, c_cevre, c_alan, dogru_s(NE1, YS("Cebirsel ifadeler"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Bir kenarı (x + 3) cm olan kareden, kenarları x cm ve 2 cm olan dikdörtgen kesilip çıkarılıyor. Kalan şeklin alanını gösteren ifade hangisidir?", "x² + 4x + 9", ["x² + 6x + 9", "x² + 2x + 9", "x² + 4x + 3"], "(x + 3)² − 2x = x² + 6x + 9 − 2x = x² + 4x + 9.")])
                + [c_cikar, c_katsayi, c_cevre, c_iki, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Özdeşlikler ve çarpanlara ayırma ----------------
def o_kare(R):
    a = R.choice([1, 1, 2, 3]); b = R.choice([-7, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
    r = [a * a, 2 * a * b, b * b]
    return q(f"{bn(a, b)}² ifadesinin özdeşi hangisidir?", pol(r), sec(R, pol(r), [pol([a * a, 0, b * b]), pol([a * a, a * b, b * b]), pol([a * a, -2 * a * b, b * b]), pol([a * a, 2 * a * b, -b * b])]), f"(a ± b)² = a² ± 2ab + b²: {pol(r)}.")
def o_fark(R):
    a = R.choice([1, 2, 3]); b = R.randint(1, 9)
    r = [a * a, 0, -b * b]
    return q(f"{bn(a, -b)} · {bn(a, b)} çarpımı hangisine eşittir?", pol(r), sec(R, pol(r), [pol([a * a, 0, b * b]), pol([a * a, -2 * a * b, -b * b]), pol([a * a, 2 * a * b, b * b]), pol([a, 0, -b])]), f"İki kare farkı: (a − b)(a + b) = a² − b² → {pol(r)}.")
def o_ayir_fark(R):
    a = R.choice([1, 2, 3, 4]); b = R.randint(1, 10)
    if gcd(a, b) != 1: raise Atla
    t = pol([a * a, 0, -b * b]); c = f"{bn(a, -b)}{bn(a, b)}"
    return q(f"{t} ifadesinin çarpanlarına ayrılmış biçimi hangisidir?", c, sec(R, c, [f"{bn(a, -b)}²", f"{bn(a, b)}²", f"{bn(a * a, -b)}{bn(1, b)}", f"{bn(a, -b * b)}{bn(a, 1)}"]), f"İki kare farkı: {c}.")
def o_ayir_kare(R):
    a = R.choice([1, 1, 2, 3]); b = R.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6])
    if gcd(a, abs(b)) != 1: raise Atla
    t = pol([a * a, 2 * a * b, b * b]); c = f"{bn(a, b)}²"
    return q(f"{t} ifadesi hangi özdeşliğe eşittir?", c, sec(R, c, [f"{bn(a, -b)}²", f"{bn(a, -b)}{bn(a, b)}", f"{bn(a, 2 * b)}²", f"{bn(a * a, b)}²"]), f"Tam kare özdeşliği: {c}.")
def o_ortak(R):
    k = R.choice([2, 3, 4, 5, 6]); a, b = R.randint(1, 5), R.randint(1, 7)
    if gcd(a, b) != 1: raise Atla
    t = pol([k * a, k * b]); c = f"{k}{bn(a, b)}"
    return q(f"{t} ifadesinin ortak çarpan parantezine alınmış biçimi hangisidir?", c, sec(R, c, [f"{k}{bn(a, k * b)}", f"{k * a}{bn(1, b)}", f"{k}x{bn(a, b)}", f"{k + 1}{bn(a, b)}"]), f"Ortak çarpan {k}: {c}.")
def o_ortak_x(R):
    a, b = R.randint(1, 6), R.choice([-7, -5, -3, -2, 2, 3, 5, 7]); k = R.randint(2, 5)
    if gcd(a, abs(b)) != 1: raise Atla
    t = pol([k * a, k * b, 0]); c = f"{k}x{bn(a, b)}"
    return q(f"{t} ifadesinin çarpanlarına ayrılmış biçimi hangisidir?", c, sec(R, c, [f"{k}{bn(a, b)}", f"x{bn(k * a, b)}", f"{k}x{bn(a, -b)}", f"{k}x²{bn(a, b)}"]), f"Ortak çarpan {k}x: {c}.")
def o_sayi(R):
    n = R.choice([99, 101, 98, 102, 49, 51, 199, 201, 999, 1001]); m = 100 if n < 150 else (50 if n < 60 else (200 if n < 300 else 1000)); d = n - m
    v = n * n
    return q(f"Özdeşlikleri kullanarak {n}² işleminin sonucunu bulunuz.", sayi(v), sec(R, sayi(v), [sayi(v + 2 * abs(d) * m // abs(d) if False else m * m + d * d), sayi(v + 100), sayi(v - 2 * d), sayi(v + 1)]), f"({m} {'+' if d > 0 else MINUS} {abs(d)})² = {sayi(m * m)} {'+' if d > 0 else MINUS} {sayi(2 * m * abs(d))} + {d * d} = {sayi(v)}.")
def o_fark_sayi(R):
    a = R.randint(30, 90); b = R.randint(5, a - 10)
    v = a * a - b * b
    return q(f"{a}² − {b}² işleminin sonucu kaçtır?", sayi(v), sec(R, sayi(v), [sayi((a - b) ** 2), sayi(v + a + b), sayi(a * a + b * b), sayi((a - b) * (a + b + 1))]), f"İki kare farkı: ({a} − {b})({a} + {b}) = {a - b} · {a + b} = {sayi(v)}.")
def o_deger(R):
    s_, p = R.randint(3, 12), R.randint(2, 20); v = s_ * s_ - 2 * p
    if v <= 0: raise Atla
    return q(f"a + b = {s_} ve a · b = {p} olduğuna göre a² + b² kaçtır?", str(v), sec(R, str(v), [str(s_ * s_), str(s_ * s_ + 2 * p), str(s_ * s_ - p), str(v + 2)]), f"(a + b)² = a² + 2ab + b² → a² + b² = {s_ * s_} − {2 * p} = {v}.")
NE2 = [("(a + b)² = a² + b²'dir.", False, "a² + 2ab + b²'dir"), ("(a − b)(a + b) = a² − b²'dir.", True, ""), ("x² − 9 = (x − 3)(x + 3)'tür.", True, ""), ("Özdeşlik, değişkenin her değeri için doğru olan eşitliktir.", True, ""),
       ("(x − 2)² = x² − 4'tür.", False, "x² − 4x + 4'tür"), ("x² + 6x + 9 = (x + 3)²'dir.", True, ""), ("x² + 4 iki kare farkıdır.", False, "toplamdır, çarpanlarına bu yolla ayrılmaz"),
       ("Denklem ile özdeşlik aynı şeydir.", False, "denklem yalnızca bazı değerler için doğrudur"), ("101² = 100² + 2·100 + 1'dir.", True, ""), ("3x + 6 = 3(x + 2)'dir.", True, "")]
K[2] = {
 'kolay': uret([o_kare, o_fark, o_ortak, dogru_s(NE2, DS("Özdeşlikler"))], 15, tavan=5),
 'zor': uret([o_ayir_fark, o_ayir_kare, o_ortak_x, o_sayi, o_fark_sayi, dogru_s(NE2, YS("Özdeşlikler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(L([("x − y = 4 ve x² − y² = 48 olduğuna göre x kaçtır?", "8", ["12", "4", "6"], "x² − y² = (x − y)(x + y) → 48 = 4(x + y) → x + y = 12; x = (12 + 4) ÷ 2 = 8.")])
                + [o_deger, o_fark_sayi, o_ayir_kare, o_sayi, oncul_s(NE2, 4)], 15, tavan=4),
}
NEU = NE1 + NE2
U = {
 'kolay': uret([c_tek, c_iki, c_alan, o_kare, o_fark, o_ortak], 20, tavan=4),
 'zor': uret([c_katsayi, c_cevre, o_ayir_fark, o_ayir_kare, o_ortak_x, o_sayi, dogru_s(NEU, YS("Cebirsel ifadeler"), yanlis=True)], 20, tavan=3),
 'cokzor': uret([c_cikar, o_deger, o_fark_sayi, o_ayir_kare, c_katsayi, oncul_s(NEU, 4)], 20, tavan=4),
}
