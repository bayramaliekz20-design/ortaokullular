# 8. sınıf Matematik · 7. ünite: Doğrusal Denklemler
K = {}
def pol1(a, b, v='x'):
    return pol([a, b], v) if 'pol' in globals() else None
def lin(a, b, v='x'):
    """ax + b metni"""
    if a == 0: return ts(b)
    m = '' if abs(a) == 1 else str(abs(a)); s = (MINUS if a < 0 else '') + m + v
    if b: s += f" {MINUS if b < 0 else '+'} {abs(b)}"
    return s
# ---------------- K1 Birinci dereceden denklemler ----------------
def d_basit(R):
    x = R.randint(-9, 12); a = R.choice([2, 3, 4, 5, 6, 7]); b = R.randint(-15, 15)
    if b == 0: raise Atla
    c = a * x + b
    return q(f"{lin(a, b)} = {ts(c)} denkleminin çözümü kaçtır?", ts(x), sec(R, ts(x), [ts(v) for v in [x + 1, x - 1, -x, (c + b) // a if (c + b) % a == 0 else x + 2, c - b] if v != x]), f"{a}x = {ts(c)} {MINUS if b > 0 else '+'} {abs(b)} = {ts(c - b)} → x = {ts(x)}.")
def d_iki(R):
    x = R.randint(-8, 10); a, c = R.sample(range(2, 9), 2); b = R.randint(-12, 12); d = a * x + b - c * x
    return q(f"{lin(a, b)} = {lin(c, d)} denkleminin çözümü kaçtır?", ts(x), sec(R, ts(x), [ts(v) for v in [x + 1, x - 2, -x, x + 3, 2 * x] if v != x]), f"{a}x − {c}x = {ts(d)} − {pr(b)} → {ts(a - c)}x = {ts(d - b)} → x = {ts(x)}.")
def d_parantez(R):
    x = R.randint(-6, 10); k = R.randint(2, 5); a = R.randint(-6, 6); c = R.randint(1, 9)
    if a == 0: raise Atla
    r = k * (x + a) - c
    return q(f"{k}(x {'+' if a > 0 else MINUS} {abs(a)}) − {c} = {ts(r)} denkleminin çözümü kaçtır?", ts(x), sec(R, ts(x), [ts(v) for v in [x + a, x - a, x + 1, -x, x + 2] if v != x]), f"{k}x {'+' if k * a > 0 else MINUS} {abs(k * a)} − {c} = {ts(r)} → {k}x = {ts(r + c - k * a)} → x = {ts(x)}.")
def d_kesir(R):
    x = R.choice(range(-12, 25)); p = R.choice([2, 3, 4, 5]); b = R.randint(1, 9)
    if x % p: raise Atla
    r = x // p + b
    return q(f"{kes('x', p)} + {b} = {ts(r)} denkleminin çözümü kaçtır?", ts(x), sec(R, ts(x), [ts(v) for v in [r - b, (r + b) * p, x + p, x - p, r * p] if v != x]), f"{kes('x', p)} = {ts(r - b)} → x = {ts(x)}.")
def d_prob(R):
    t = R.choice(['yas', 'ardisik', 'para'])
    if t == 'yas':
        c = R.randint(5, 14); k = R.choice([2, 3, 4]); f = c * k; y = R.randint(3, 15)
        return q(f"Bir annenin yaşı çocuğunun yaşının {k} katıdır. {y} yıl sonra yaşları toplamı {f + c + 2 * y} olacaktır. Çocuğun bugünkü yaşı kaçtır?", str(c), sec(R, str(c), [str(c + 1), str(c - 1), str(f), str(c + y)]), f"x + {k}x + {2 * y} = {f + c + 2 * y} → {k + 1}x = {f + c} → x = {c}.")
    if t == 'ardisik':
        n = R.randint(5, 40); s_ = 3 * n + 3
        return q(f"Ardışık üç doğal sayının toplamı {s_}'tür. En büyük sayı kaçtır?" if s_ % 10 in (3, 4, 5) else f"Ardışık üç doğal sayının toplamı {s_} olduğuna göre en büyük sayı kaçtır?", str(n + 2), sec(R, str(n + 2), [str(n), str(n + 1), str(n + 3), str(s_ // 3)]), f"x + (x + 1) + (x + 2) = {s_} → 3x = {s_ - 3} → x = {n}; en büyük {n + 2}.")
    a = R.randint(3, 9) * 5; b = R.randint(2, 6) * 5; n = R.randint(3, 8); k = R.randint(2, 6); T = a * n + b * k
    return q(f"Bir kırtasiyede defterin tanesi {a} TL, kalemin tanesi {b} TL'dir. Ali {k} kalem ve bir miktar defter alarak {T} TL ödemiştir. Ali kaç defter almıştır?", str(n), sec(R, str(n), [str(n + 1), str(n - 1), str(k), str(T // a)]), f"{a}x + {b * k} = {T} → {a}x = {a * n} → x = {n}.")
NE1 = [("Denklemin iki tarafına aynı sayı eklenirse eşitlik bozulmaz.", True, ""), ("Denklemin iki tarafı sıfır dışında aynı sayıyla çarpılırsa eşitlik bozulmaz.", True, ""), ("2x + 3 = 7 denkleminin çözümü x = 5'tir.", False, "x = 2'dir"),
       ("Birinci dereceden denklemde bilinmeyenin üssü 1'dir.", True, ""), ("Bir terim eşitliğin diğer tarafına işareti değişmeden geçer.", False, "işaret değiştirerek geçer"), ("Çözümü bulduktan sonra denklemde yerine koyarak kontrol edilebilir.", True, ""),
       ("x² + 1 = 5 birinci dereceden bir denklemdir.", False, "ikinci derecedendir"), ("Denklemi sağlayan değere denklemin kökü (çözümü) denir.", True, ""), ("Denklemin iki tarafı 0'a bölünebilir.", False, "0'a bölme tanımsızdır")]
K[1] = {
 'kolay': uret([d_basit, d_kesir, dogru_s(NE1, DS("Birinci dereceden denklemler"))], 15, tavan=6),
 'zor': uret([d_iki, d_parantez, d_prob, d_kesir, dogru_s(NE1, YS("Denklemler"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("{{x − 1/2}} − {{x + 1/3}} = 1 denkleminin çözümü kaçtır?", "11", ["7", "−11", "5"], "Payda 6: 3(x − 1) − 2(x + 1) = 6 → 3x − 3 − 2x − 2 = 6 → x = 11.")]) + [d_prob, d_parantez, d_iki, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Koordinat sistemi ve doğrusal ilişkiler ----------------
def k_bolge(R):
    x, y = R.choice([-1, 1]) * R.randint(1, 9), R.choice([-1, 1]) * R.randint(1, 9)
    b = {(1, 1): "I. bölge", (-1, 1): "II. bölge", (-1, -1): "III. bölge", (1, -1): "IV. bölge"}[(1 if x > 0 else -1, 1 if y > 0 else -1)]
    return q(f"A({ts(x)}, {ts(y)}) noktası koordinat sisteminin hangi bölgesindedir?", b, [z for z in ["I. bölge", "II. bölge", "III. bölge", "IV. bölge"] if z != b], f"x {'pozitif' if x > 0 else 'negatif'}, y {'pozitif' if y > 0 else 'negatif'} → {b}.")
def k_deger(R):
    a, b = R.choice([2, 3, -2, -1, 4, 5]), R.randint(-6, 8); x = R.randint(-4, 6); y = a * x + b
    return q(f"y = {lin(a, b)} doğrusu üzerindeki bir noktanın apsisi {ts(x)} ise ordinatı kaçtır?", ts(y), sec(R, ts(y), [ts(v) for v in [y + a, y - a, -y, a * x - b, x + b] if v != y]), f"y = {ts(a)} · {pr(x)} {'+' if b >= 0 else MINUS} {abs(b)} = {ts(y)}.")
def k_nokta(R):
    a, b = R.choice([2, 3, -2, -1, 1, 4]), R.randint(-6, 6); xs = R.sample(range(-4, 6), 4)
    d = (xs[0], a * xs[0] + b); yan = [(x, a * x + b + R.choice([-2, -1, 1, 2])) for x in xs[1:]]
    return q(f"Aşağıdaki noktalardan hangisi y = {lin(a, b)} doğrusu üzerindedir?", f"({ts(d[0])}, {ts(d[1])})", [f"({ts(x)}, {ts(y)})" for x, y in yan], f"x = {ts(d[0])} için y = {ts(d[1])}.")
def k_eksen(R):
    a = R.choice([1, 2, 3, 4, 5, -1, -2, -3]); b = R.choice([-12, -8, -6, -4, 4, 6, 8, 10, 12])
    if b % a: raise Atla
    tip = R.choice(['x', 'y'])
    if tip == 'y': v = f"(0, {ts(b)})"; yan = [f"({ts(b)}, 0)", f"(0, {ts(-b)})", f"({ts(-b // a)}, 0)"]
    else: v = f"({ts(-b // a)}, 0)"; yan = [f"(0, {ts(b)})", f"({ts(b // a)}, 0)", f"({ts(b)}, 0)"]
    if len(set(yan + [v])) < 4: raise Atla
    return q(f"y = {lin(a, b)} doğrusunun {tip} eksenini kestiği nokta hangisidir?", v, yan, f"{'x = 0 için y bulunur' if tip == 'y' else 'y = 0 için x bulunur'}: {v}.")
def k_tablo(R):
    a, b = R.choice([2, 3, 4, 5, -2, -3]), R.randint(-5, 10); xs = sorted(R.sample(range(0, 6), 3))
    tb = "<table class='t'><tr><th>x</th>" + "".join(f"<td>{x}</td>" for x in xs) + "</tr><tr><th>y</th>" + "".join(f"<td>{ts(a * x + b)}</td>" for x in xs) + "</tr></table>"
    d = f"y = {lin(a, b)}"
    return q(f"Tabloda x ile y arasında doğrusal bir ilişki verilmiştir.{tb}Bu ilişkiyi gösteren denklem hangisidir?", d, sec(R, d, [f"y = {lin(b, a)}" if b else f"y = {lin(a, 1)}", f"y = {lin(a, -b) if b else lin(a, 2)}", f"y = {lin(a + 1, b - xs[0])}", f"y = {lin(-a, b)}"]), f"x 1 artınca y {ts(a)} değişiyor; x = 0 iken y = {ts(b)}.")
def k_problem(R):
    s_ = R.randint(2, 9) * 10; f = R.randint(1, 6) * 5; t = R.randint(3, 12); v = s_ + f * t
    return q(f"Bir taksi açılışta {s_} TL, her kilometre için {f} TL ücret almaktadır. Toplam ücret (y) ile gidilen yol (x) arasındaki ilişkiye göre {t} km yol giden bir yolcu kaç TL öder?", f"{v} TL", sec(R, f"{v} TL", [f"{f * t} TL", f"{(s_ + f) * t} TL", f"{v + f} TL", f"{s_ * t} TL"]), f"y = {f}x + {s_} → y = {f}·{t} + {s_} = {v} TL.")
NE2 = [("Orijin (0, 0) noktasıdır.", True, ""), ("(−3, 5) noktası II. bölgededir.", True, ""), ("Bir noktanın ilk koordinatına ordinat denir.", False, "apsis denir"),
       ("Doğrusal ilişkinin grafiği bir doğrudur.", True, ""), ("x ekseni üzerindeki noktaların ordinatı 0'dır.", True, ""), ("(4, −2) noktası III. bölgededir.", False, "IV. bölgededir"),
       ("y = 2x doğrusu orijinden geçer.", True, ""), ("y ekseni üzerindeki noktaların apsisi 1'dir.", False, "0'dır"), ("Bağımsız değişken genellikle x ile gösterilir.", True, "")]
K[2] = {
 'kolay': uret([k_bolge, k_deger, k_nokta, dogru_s(NE2, DS("Koordinat sistemi"))], 15, tavan=5),
 'zor': uret([k_eksen, k_tablo, k_problem, k_nokta, dogru_s(NE2, YS("Koordinat sistemi"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("y = 2x − 6 doğrusunun eksenlerle oluşturduğu üçgenin alanı kaç birimkaredir?", "9", ["18", "12", "6"], "Eksen kesişimleri (3, 0) ve (0, −6); alan = 3·6 ÷ 2 = 9.")]) + [k_tablo, k_eksen, k_problem, oncul_s(NE2, 4)], 15, tavan=5),
}
# ---------------- K3 Eğim ----------------
def e_iki(R):
    x1, y1 = R.randint(-5, 5), R.randint(-5, 5); dx = R.choice([1, 2, 3, 4, -2, -3]); m = Fr(R.choice([-3, -2, -1, 1, 2, 3, 4]), R.choice([1, 1, 2, 3]))
    dy = m * dx
    if dy.denominator != 1: raise Atla
    x2, y2 = x1 + dx, y1 + int(dy)
    return q(f"A({ts(x1)}, {ts(y1)}) ve B({ts(x2)}, {ts(y2)}) noktalarından geçen doğrunun eğimi kaçtır?", rs(m), sec(R, rs(m), [rs(1 / m), rs(-m), rs(m + 1), rs(-1 / m)]), f"Eğim = (y₂ − y₁) ÷ (x₂ − x₁) = {ts(y2 - y1)} ÷ {pr(x2 - x1)} = {rs(m)}.")
def e_denk(R):
    a, b = R.choice([-4, -3, -2, -1, 2, 3, 5]), R.randint(-7, 7)
    return q(f"y = {lin(a, b)} doğrusunun eğimi kaçtır?", ts(a), sec(R, ts(a), [ts(b) if b != a else ts(a + 1), ts(-a), rs(Fr(1, a)), ts(a + 1)]), f"y = mx + n biçiminde m eğimdir: {ts(a)}.")
def e_rampa(R):
    h, l = R.choice([(1, 4), (2, 5), (3, 4), (1, 2), (3, 10), (2, 8), (1, 5)]); k = R.randint(1, 4); H, Lx = h * k, l * k
    m = Fr(H, Lx)
    return q(f"Bir rampanın yüksekliği {H} m, yatay uzunluğu {Lx} m'dir. Rampanın eğimi kaçtır?", kesF(m), sec(R, kesF(m), [kesF(1 / m), kesF(Fr(H, Lx + H)), kesF(m * 2), kesF(Fr(Lx - H, Lx)) if Lx != H else kes(1, 3)]), f"Eğim = dikey ÷ yatay = {H} ÷ {Lx} = {kesF(m)}.")
def e_tur(R):
    a = R.choice([-5, -3, -2, -1, 0, 1, 2, 4]); b = R.randint(-5, 5)
    v = "Pozitif eğimli (sağa doğru yükselen)" if a > 0 else ("Negatif eğimli (sağa doğru alçalan)" if a < 0 else "Eğimi sıfır (x eksenine paralel)")
    return q(f"y = {lin(a, b) if a else ts(b)} doğrusu için hangisi doğrudur?", v, [z for z in ["Pozitif eğimli (sağa doğru yükselen)", "Negatif eğimli (sağa doğru alçalan)", "Eğimi sıfır (x eksenine paralel)", "Eğimi tanımsız (y eksenine paralel)"] if z != v], f"Eğim {ts(a)}.")
def e_k(R):
    m = R.choice([-3, -2, 2, 3, 4]); x1, y1 = R.randint(-3, 3), R.randint(-4, 4); dx = R.randint(1, 4); k = y1 + m * dx
    return q(f"A({ts(x1)}, {ts(y1)}) ve B({ts(x1 + dx)}, k) noktalarından geçen doğrunun eğimi {ts(m)} olduğuna göre k kaçtır?", ts(k), sec(R, ts(k), [ts(v) for v in [k + 1, y1 - m * dx, m * dx, k - 2] if v != k]), f"(k − {pr(y1)}) ÷ {dx} = {ts(m)} → k = {ts(k)}.")
NE3 = [("Sağa doğru yükselen doğrunun eğimi pozitiftir.", True, ""), ("x eksenine paralel doğrunun eğimi 0'dır.", True, ""), ("y = mx + n doğrusunda eğim n'dir.", False, "eğim m'dir"),
       ("Eğim, dikey değişimin yatay değişime oranıdır.", True, ""), ("Eğimi büyük olan doğru daha diktir.", True, ""), ("Sağa doğru alçalan doğrunun eğimi pozitiftir.", False, "negatiftir"),
       ("y eksenine paralel doğrunun eğimi 0'dır.", False, "tanımsızdır"), ("y = 3x ile y = 3x + 5 doğrularının eğimleri eşittir.", True, ""), ("Rampanın eğimi yükseklik ÷ yatay uzunluktur.", True, "")]
K[3] = {
 'kolay': uret([e_denk, e_rampa, e_tur, dogru_s(NE3, DS("Eğim"))], 15, tavan=5),
 'zor': uret([e_iki, e_rampa, e_tur, e_denk, dogru_s(NE3, YS("Eğim"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("2y − 6x + 4 = 0 doğrusunun eğimi kaçtır?", "3", ["6", "−3", "2"], "2y = 6x − 4 → y = 3x − 2; eğim 3.")]) + [e_k, e_iki, e_rampa, oncul_s(NE3, 4)], 15, tavan=5),
}
NEU = NE1 + NE2 + NE3
U = {
 'kolay': uret([d_basit, d_kesir, k_bolge, k_deger, e_denk, e_rampa], 20, tavan=4),
 'zor': uret([d_iki, d_parantez, k_eksen, k_tablo, e_iki, e_tur, dogru_s(NEU, YS("Doğrusal denklemler"), yanlis=True)], 20, tavan=4),
 'cokzor': uret([d_prob, k_problem, k_tablo, e_k, e_iki, oncul_s(NEU, 4)], 20, tavan=4),
}
