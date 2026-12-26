# 6. sınıf Matematik · 7. ünite: Geometrik Nicelikler
# K1 Alan ölçme birimleri · K2 Paralelkenar ve üçgenin alanı · K3 Çemberin uzunluğu · K4 Merkez açı ve yay uzunluğu
K = {}
PI = "(π yerine 3 alınız.)"

# ---------------- K1 Alan birimleri ----------------
AB = ["km²", "hm²", "dam²", "m²", "dm²", "cm²", "mm²"]
def adon(x, a, b):  # x a-biriminde → b-biriminde
    i, j = AB.index(a), AB.index(b)
    return x * Fr(100) ** (j - i)
def fs(v):
    v = Fr(v); return sayi(int(v)) if v.denominator == 1 else ond(float(v), 6)
def k1_donustur(R):
    i = R.randint(0, 5); j = R.choice([k for k in range(7) if k != i and abs(k - i) <= 2]); a, b = AB[i], AB[j]
    x = Fr(R.randint(2, 99) * R.choice([1, 10, 100]), R.choice([1, 10]))
    v = adon(x, a, b)
    if v > 10 ** 7 or v < Fr(1, 1000): raise Atla
    yan = [fs(v * 10), fs(v / 10), fs(v * 100) if v * 100 < 10 ** 8 else fs(v / 100), fs(v / 100) if v / 100 >= Fr(1, 10 ** 5) else fs(v * 1000)]
    return q(f"{fs(x)} {a} kaç {b} eder?", fs(v), sec(R, fs(v), yan), f"Alan birimleri 100'er kat değişir: {fs(x)} {a} = {fs(v)} {b}.")
def k1_tarla(R):
    t = R.choice([("ar", 100), ("dönüm", 1000), ("hektar", 10000)]); n = R.randint(2, 40)
    return q(f"{n} {t[0]} kaç m² eder?", sayi(n * t[1]), sec(R, sayi(n * t[1]), [sayi(n * t[1] * 10), sayi(n * t[1] // 10), sayi(n * 100 if t[1] != 100 else n * 10000), sayi(n * t[1] + 100)]), f"1 {t[0]} = {sayi(t[1])} m²; {n} × {sayi(t[1])} = {sayi(n * t[1])} m².")
def k1_tarla_ters(R):
    t = R.choice([("dönüm", 1000), ("hektar", 10000)]); a, b = R.randint(20, 200), R.randint(20, 200); A = a * b
    if A % t[1]: raise Atla
    return q(f"Kenarları {a} m ve {b} m olan dikdörtgen biçimli bir tarlanın alanı kaç {t[0]}dır?".replace("dönümdır", "dönümdür") + "", sayi(A // t[1]), sec(R, sayi(A // t[1]), [sayi(A // 100), sayi(A // t[1] * 10), sayi(A), sayi(A // t[1] + 1)]), f"Alan {a} × {b} = {sayi(A)} m²; {sayi(A)} ÷ {sayi(t[1])} = {A // t[1]} {t[0]}.")
def k1_topla(R):
    a, b = R.randint(2, 9), R.randint(10, 99)
    return q(f"{a} m² + {b} dm² toplamı kaç dm²'dir?", sayi(a * 100 + b), sec(R, sayi(a * 100 + b), [sayi(a * 10 + b), sayi(a + b), sayi(a * 1000 + b), sayi(a * 100 + b * 10)]), f"{a} m² = {a * 100} dm²; {a * 100} + {b} = {a * 100 + b} dm².")
def k1_karo(R):
    k = R.choice([20, 25, 40, 50]); a, b = R.randint(2, 8), R.randint(2, 8); n = (a * 100 // k) * (b * 100 // k)
    return q(f"Boyutları {a} m ve {b} m olan dikdörtgen biçimli bir oda, kenarı {k} cm olan kare fayanslarla kaplanacaktır. Kaç fayans gerekir?", sayi(n), sec(R, sayi(n), [sayi(a * b * 100 // k), sayi(n // 2), sayi(a * b), sayi(n + a * b)]),
             f"Oda {a * 100} cm × {b * 100} cm; bir kenara {a * 100 // k}, diğerine {b * 100 // k} fayans: {a * 100 // k} × {b * 100 // k} = {sayi(n)}.")
K1_K = L([("Alan ölçme birimleri birbirine göre kaçar kat büyür ya da küçülür?", "100", ["10", "1 000", "2"], "km², hm², dam², m², dm², cm², mm² arasında 100'er kat vardır."),
          ("1 km² kaç m²'dir?", "1 000 000", ["1 000", "10 000", "100 000"], "1 km = 1 000 m; 1 000 × 1 000 = 1 000 000 m².")])
K1_C = L([("Kenar uzunlukları 2 katına çıkarılan bir karenin alanı kaç katına çıkar?", "4", ["2", "8", "3"], "Alan = kenar × kenar; (2a) × (2a) = 4a².")])
K[1] = {
 'kolay': uret(K1_K + [k1_donustur, k1_tarla, k1_topla], 15, tavan=5),
 'zor': uret([k1_donustur, k1_tarla, k1_tarla_ters, k1_topla, k1_karo], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_karo, k1_tarla_ters, k1_donustur, k1_tarla], 15, tavan=4),
}

# ---------------- K2 Paralelkenar ve üçgen alanı ----------------
def k2_par(R):
    a, h = R.randint(3, 30), R.randint(2, 20)
    return q(f"Taban uzunluğu {a} cm, bu tabana ait yüksekliği {h} cm olan paralelkenarın alanı kaç cm²'dir?", str(a * h), sec(R, a * h, [a * h // 2 if a * h % 2 == 0 else a * h + 1, 2 * (a + h), a + h, a * h + a]), f"Alan = taban × yükseklik = {a} × {h} = {a * h} cm².")
def k2_ucgen(R):
    a, h = R.randint(3, 30), R.randint(2, 20)
    if a * h % 2: raise Atla
    return q(f"Taban uzunluğu {a} cm, bu tabana ait yüksekliği {h} cm olan üçgenin alanı kaç cm²'dir?", str(a * h // 2), sec(R, a * h // 2, [a * h, a + h, (a + h) // 2, a * h // 2 + h]), f"Alan = (taban × yükseklik) ÷ 2 = ({a} × {h}) ÷ 2 = {a * h // 2} cm².")
def k2_ters_h(R):
    a, h = R.randint(3, 20), R.randint(2, 20); t = R.choice(["paralelkenar", "üçgen"]); A = a * h if t == "paralelkenar" else a * h / 2
    if A != int(A): raise Atla
    A = int(A)
    return q(f"Alanı {A} cm² olan bir {t}in taban uzunluğu {a} cm ise bu tabana ait yükseklik kaç cm'dir?".replace("üçgenin", "üçgenin").replace("paralelkenarin", "paralelkenarın"), str(h), sec(R, h, yakin(R, h, 5) + [A // a]),
             f"{'A = a × h → h' if t == 'paralelkenar' else 'A = (a × h) ÷ 2 → h'} = {'' if t == 'paralelkenar' else '2 × '}{A} ÷ {a} = {h} cm.")
def k2_dik(R):
    a, b = R.randint(3, 24), R.randint(3, 24)
    if a * b % 2: raise Atla
    return q(f"Dik kenarları {a} cm ve {b} cm olan dik üçgenin alanı kaç cm²'dir?", str(a * b // 2), sec(R, a * b // 2, [a * b, a + b, a * b // 4 if a * b % 4 == 0 else a * b // 2 + 2, 2 * (a + b)]), f"Dik kenarlardan biri taban, diğeri yüksekliktir: ({a} × {b}) ÷ 2 = {a * b // 2} cm².")
def k2_kosegen(R):
    a, h = R.randint(4, 24), R.randint(3, 18)
    if a * h % 2: raise Atla
    return q(f"Taban uzunluğu {a} cm ve yüksekliği {h} cm olan bir paralelkenar bir köşegeniyle iki üçgene ayrılıyor. Üçgenlerden birinin alanı kaç cm²'dir?", str(a * h // 2), sec(R, a * h // 2, [a * h, a * h // 4 if a * h % 4 == 0 else a * h // 2 + 3, a + h, a * h - a]), f"Köşegen paralelkenarı iki eş üçgene ayırır: ({a} × {h}) ÷ 2 = {a * h // 2} cm².")
def k2_es(R):
    a, h = R.randint(4, 16), R.randint(4, 16); k = R.randint(2, 4)
    return q(f"Taban uzunluğu {a} cm ve yüksekliği {h} cm olan bir üçgenin taban uzunluğu {k} katına çıkarılır, yüksekliği değiştirilmezse alanı kaç katına çıkar?", str(k), sec(R, k, [k * 2, k + 1, 1, k * k]), f"Alan tabanla doğru orantılıdır: {k} katına çıkar.")
def k2_bilesik(R):
    a, b, h = R.randint(4, 15), R.randint(4, 15), R.randint(4, 12)
    if b * h % 2: raise Atla
    A = a * h + b * h // 2
    return q(f"Bir arsa, taban {a} m ve yükseklik {h} m olan bir paralelkenar ile buna bitişik, taban {b} m ve yükseklik {h} m olan bir üçgenden oluşuyor. Arsanın alanı kaç m²'dir?", str(A), sec(R, A, [a * h + b * h, (a + b) * h // 2 if (a + b) * h % 2 == 0 else A + 3, a * h, A + h, A - h]), f"{a} × {h} + ({b} × {h}) ÷ 2 = {a * h} + {b * h // 2} = {A} m².")
K2_K = L([("Paralelkenarın alanı nasıl hesaplanır?", "Taban × yükseklik", ["Taban × yükseklik ÷ 2", "Kenarlar toplamı", "Taban + yükseklik"], "A = a × h."),
          ("Üçgenin alanı nasıl hesaplanır?", "(Taban × yükseklik) ÷ 2", ["Taban × yükseklik", "Kenarlar toplamı ÷ 2", "Taban + yükseklik"], "Üçgen, aynı taban ve yükseklikteki paralelkenarın yarısıdır.")])
K2_C = L([("Tabanları ve yükseklikleri eşit olan bir paralelkenar ile bir üçgenin alanları arasındaki ilişki nedir?", "Paralelkenarın alanı üçgenin alanının 2 katıdır.", ["Alanları eşittir.", "Üçgenin alanı 2 katıdır.", "Paralelkenarın alanı 4 katıdır."], "Üçgen alanı = (a × h) ÷ 2."),
          ("Bir paralelkenarın tabanı ve yüksekliği aynı kalırsa ama kenarları eğilirse alanı nasıl değişir?", "Değişmez.", ["Artar.", "Azalır.", "İki katına çıkar."], "Alan yalnızca taban ve yüksekliğe bağlıdır.")])
K[2] = {
 'kolay': uret(K2_K + [k2_par, k2_ucgen, k2_dik], 15, tavan=5),
 'zor': uret([k2_ters_h, k2_kosegen, k2_par, k2_ucgen, k2_dik, k2_es], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_bilesik, k2_ters_h, k2_es, k2_kosegen], 15, tavan=4),
}

# ---------------- K3 Çemberin uzunluğu ----------------
def k3_r(R):
    r = R.randint(2, 30)
    return q(f"Yarıçapı {r} cm olan çemberin uzunluğu kaç cm'dir? {PI}", str(6 * r), sec(R, 6 * r, [3 * r, 2 * r, 3 * r * r, 6 * r + 6, 12 * r]), f"Ç = 2πr = 2 · 3 · {r} = {6 * r} cm.")
def k3_cap(R):
    d = R.randint(4, 40)
    return q(f"Çapı {d} cm olan çemberin uzunluğu kaç cm'dir? {PI}", str(3 * d), sec(R, 3 * d, [6 * d, 2 * d, 3 * d + 3, d * d, 3 * d // 2 if d % 2 == 0 else 3 * d + 6]), f"Ç = π · çap = 3 · {d} = {3 * d} cm.")
def k3_ters(R):
    r = R.randint(2, 30)
    return q(f"Uzunluğu {6 * r} cm olan bir çemberin yarıçapı kaç cm'dir? {PI}", str(r), sec(R, r, [2 * r, 3 * r, r + 1, r - 1 if r > 1 else r + 2, 6 * r // 3]), f"2 · 3 · r = {6 * r} → r = {r} cm.")
def k3_tekerlek(R):
    r = R.choice([20, 25, 30, 35, 40, 50]); n = R.randint(10, 200); t = 6 * r * n
    return q(f"Yarıçapı {r} cm olan bir bisiklet tekerleği {n} tur dönüyor. Bisiklet kaç metre yol almıştır? {PI}", ond(t / 100, 2), sec(R, ond(t / 100, 2), [ond(t / 200, 2), ond(t / 10, 1), ond(t / 1000, 3), ond(3 * r * n / 100, 2), ond(t / 100 + 6, 2)]), f"Bir tur 2 · 3 · {r} = {6 * r} cm; {n} tur {sayi(t)} cm = {ond(t / 100, 2)} m.")
def k3_tur(R):
    r = R.choice([10, 15, 20, 25, 30, 40, 50]); n = R.randint(10, 150); t = 6 * r * n
    return q(f"Yarıçapı {r} cm olan bir tekerlek {ond(t / 100, 2)} m yol alıyor. Tekerlek kaç tur dönmüştür? {PI}", str(n), sec(R, n, [2 * n, n // 2 if n % 2 == 0 else n + 3, n + 10, n - 5, 3 * n]), f"Bir tur {6 * r} cm; {sayi(t)} ÷ {6 * r} = {n} tur.")
def k3_pist(R):
    r = R.randint(5, 50)
    return q(f"Yarıçapı {r} m olan çember biçimindeki bir havuzun çevresine, aralarında 1 m boşluk olacak biçimde direk dikilecektir. Kaç direk gerekir? {PI}", str(6 * r), sec(R, 6 * r, [6 * r + 1, 6 * r - 1, 3 * r, 12 * r]), f"Çevre 6r = {6 * r} m; kapalı çizgide direk sayısı = çevre ÷ aralık = {6 * r}.")
def k3_yarim(R):
    r = R.randint(2, 20)
    return q(f"Yarıçapı {r} cm olan yarım çemberin (yay ve çap birlikte) çevresi kaç cm'dir? {PI}", str(3 * r + 2 * r), sec(R, 5 * r, [3 * r, 6 * r, 8 * r, 4 * r, 5 * r + 2]), f"Yarım çember yayı 3 · {r} = {3 * r} cm; çap {2 * r} cm; toplam {5 * r} cm.")
K3_K = L([("Bir çemberin uzunluğunun çapına bölümü hangi sabittir?", "π (pi)", ["2", "r", "360"], "Ç ÷ çap = π ≈ 3,14."),
          ("Çemberin çapı yarıçapının kaç katıdır?", "2", ["3", "π", "4"], "Çap = 2r.")])
K3_C = L([("Bir çemberin yarıçapı 2 katına çıkarılırsa çevresi kaç katına çıkar?", "2", ["4", "3", "Değişmez."], "Ç = 2πr; r iki katına çıkınca Ç de iki katına çıkar.")])
K[3] = {
 'kolay': uret(K3_K + [k3_r, k3_cap, k3_ters], 15, tavan=5),
 'zor': uret([k3_tekerlek, k3_ters, k3_yarim, k3_r, k3_cap], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_tur, k3_pist, k3_tekerlek, k3_yarim], 15, tavan=4),
}

# ---------------- K4 Merkez açı ve yay ----------------
def k4_yay(R):
    r = R.randint(2, 30); a = R.choice([30, 45, 60, 90, 120, 150, 180, 240, 270, 300]); y = Fr(6 * r * a, 360)
    if y.denominator != 1: raise Atla
    y = int(y)
    return q(f"Yarıçapı {r} cm olan bir çemberde {a}°'lik merkez açının gördüğü yayın uzunluğu kaç cm'dir? {PI}", str(y), sec(R, y, [6 * r, y * 2, y // 2 if y % 2 == 0 else y + 3, 6 * r - y, y + r]), f"Yay = 2πr · α/360 = {6 * r} · {a}/360 = {y} cm.")
def k4_aci(R):
    r = R.randint(2, 20); a = R.choice([30, 45, 60, 90, 120, 135, 150, 180, 210, 240]); y = Fr(6 * r * a, 360)
    if y.denominator != 1: raise Atla
    return q(f"Yarıçapı {r} cm olan bir çemberde uzunluğu {int(y)} cm olan yayı gören merkez açı kaç derecedir? {PI}", f"{a}°", sec(R, f"{a}°", [f"{360 - a}°", f"{a // 2}°", f"{a + 30}°", f"{2 * a if 2 * a < 360 else a - 15}°"]), f"{int(y)} / {6 * r} = α / 360 → α = {a}°.")
def k4_kesir(R):
    a = R.choice([30, 36, 40, 45, 60, 72, 90, 120, 135, 150, 180, 240, 270])
    return q(f"{a}°'lik merkez açının gördüğü yay, çemberin kaçta kaçıdır?", kesF(Fr(a, 360)), sec(R, kesF(Fr(a, 360)), [kesF(Fr(360 - a, 360)), kesF(Fr(a, 180)) if a < 180 else kes(1, 5), kesF(Fr(a, 100)) if a < 100 else kes(2, 3), kes(1, 6) if a != 60 else kes(1, 8)]), f"{a}/360 = {kesF(Fr(a, 360))}.")
def k4_dilim(R):
    n = R.choice([3, 4, 5, 6, 8, 9, 10, 12])
    return q(f"Daire biçimindeki bir pasta merkezden {n} eş dilime ayrılıyor. Bir dilimin merkez açısı kaç derecedir?", f"{360 // n}°", sec(R, f"{360 // n}°", [f"{180 // n}°" if 180 % n == 0 else "25°", f"{360 // n + 10}°", f"{n * 10}°", f"{360 // (n + 1)}°" if 360 % (n + 1) == 0 else "35°"]), f"360° ÷ {n} = {360 // n}°.")
def k4_r(R):
    r = R.randint(2, 20); a = R.choice([60, 90, 120, 180, 240, 300]); y = 6 * r * a // 360
    if 6 * r * a % 360: raise Atla
    return q(f"Bir çemberde {a}°'lik merkez açının gördüğü yayın uzunluğu {y} cm ise çemberin yarıçapı kaç cm'dir? {PI}", str(r), sec(R, r, [2 * r, r + 2, r - 1 if r > 2 else r + 3, y, y // 2 if y % 2 == 0 else r + 4]), f"Çemberin tamamı {y} · 360/{a} = {6 * r} cm; 6r = {6 * r} → r = {r} cm.")
def k4_saat(R):
    h = R.randint(1, 11); a = 30 * h if h <= 6 else 360 - 30 * h
    return q(f"Bir saatin akrep ve yelkovanı tam saat {h}'i gösterirken aralarındaki küçük açı kaç derecedir?".replace(f"{h}'i", ek(h, 'i')), f"{a}°", sec(R, f"{a}°", [f"{360 - a}°", f"{a + 30}°", f"{a - 30 if a > 30 else 45}°", f"{h * 6}°"]), f"Saat kadranı 12 eş parça: her biri 30°. Küçük açı {a}°.")
def k4_bolum(R):
    a, b = R.randint(2, 6), R.randint(2, 6)
    if a == b or 360 % (a + b): raise Atla
    k = 360 // (a + b)
    return q(f"Bir çember iki yaya ayrılmıştır. Yayların merkez açıları {a} ile {b} sayılarıyla orantılı ise büyük yayın merkez açısı kaç derecedir?", f"{max(a, b) * k}°", sec(R, f"{max(a, b) * k}°", [f"{min(a, b) * k}°", f"{180}°", f"{max(a, b) * 30}°", f"{max(a, b) * k + 20}°"]), f"360 ÷ {a + b} = {k}; büyük açı {max(a, b)} × {k} = {max(a, b) * k}°.")
K4_K = L([("Köşesi çemberin merkezinde olan açıya ne ad verilir?", "Merkez açı", ["Çevre açı", "Dış açı", "Dik açı"], "Merkez açı çemberin merkezinde oluşur."),
          ("Çemberin tamamını gören merkez açı kaç derecedir?", "360°", ["180°", "90°", "270°"], "Tam tur 360°'dir.")])
K4_C = L([("Aynı çemberde merkez açı iki katına çıkarılırsa gördüğü yayın uzunluğu nasıl değişir?", "İki katına çıkar.", ["Değişmez.", "Yarıya iner.", "Dört katına çıkar."], "Yay uzunluğu merkez açıyla doğru orantılıdır.")])
K[4] = {
 'kolay': uret(K4_K + [k4_dilim, k4_kesir, k4_yay], 15, tavan=5),
 'zor': uret([k4_yay, k4_aci, k4_saat, k4_kesir, k4_dilim], 15, tavan=3),
 'cokzor': uret(K4_C + [k4_r, k4_bolum, k4_aci, k4_yay, k4_saat], 15, tavan=4),
}

U = {
 'kolay': uret([k1_donustur, k1_tarla, k1_topla, k2_par, k2_ucgen, k2_dik, k3_r, k3_cap, k4_dilim, k4_kesir], 20, tavan=2),
 'zor': uret([k1_tarla_ters, k1_karo, k2_ters_h, k2_kosegen, k3_tekerlek, k3_ters, k3_yarim, k4_yay, k4_aci, k4_saat], 20, tavan=2),
 'cokzor': uret([k1_karo, k1_tarla_ters, k2_bilesik, k2_es, k3_tur, k3_pist, k4_r, k4_bolum, k4_aci, k3_tekerlek], 20, tavan=2),
}
