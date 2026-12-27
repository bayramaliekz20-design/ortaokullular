# 7. sınıf Matematik · 9. ünite: Geometrik Nicelikler (2)
# K1 Dairenin ve daire diliminin alanı · K2 Eşkenar dörtgen ve yamuğun alanı  (π = 3 alınır)
K = {}
PI = "(π = 3 alınız.)"

# ---------------- K1 Daire ----------------
def k1_alan(R):
    r = R.randint(2, 15); v = 3 * r * r
    return q(f"Yarıçapı {r} cm olan dairenin alanı kaç cm²dir? {PI}", sayi(v), sec(R, sayi(v), [sayi(6 * r), sayi(3 * r), sayi(12 * r * r), sayi(r * r)]), f"A = π·r² = 3·{r}² = {sayi(v)} cm².")
def k1_cap(R):
    r = R.randint(2, 12); v = 3 * r * r
    return q(f"Çapı {2 * r} cm olan dairenin alanı kaç cm²dir? {PI}", sayi(v), sec(R, sayi(v), [sayi(3 * 4 * r * r), sayi(6 * r), sayi(3 * 2 * r), sayi(v + 3 * r)]), f"Yarıçap {r} cm; 3·{r}² = {sayi(v)} cm².")
def k1_geri(R):
    r = R.randint(2, 12); v = 3 * r * r
    return q(f"Alanı {sayi(v)} cm² olan dairenin yarıçapı kaç cm'dir? {PI}", str(r), sec(R, str(r), [str(2 * r), str(r + 1), str(v // 3), str(r - 1)]), f"3·r² = {sayi(v)} → r² = {r * r} → r = {r} cm.")
def k1_dilim(R):
    r = R.choice([2, 4, 6, 8, 10, 12]); a = R.choice([30, 60, 90, 120, 180, 240, 270, 150, 45])
    v = Fr(3 * r * r * a, 360)
    if v.denominator != 1: raise Atla
    return q(f"Yarıçapı {r} cm ve merkez açısı {a}° olan daire diliminin alanı kaç cm²dir? {PI}", sayi(int(v)), sec(R, sayi(int(v)), [sayi(3 * r * r), sayi(int(v) * 2), sayi(int(Fr(3 * r * r * (360 - a), 360))) if Fr(3 * r * r * (360 - a), 360).denominator == 1 else sayi(int(v) + r), sayi(int(Fr(6 * r * a, 360))) if Fr(6 * r * a, 360).denominator == 1 else sayi(int(v) + 3)]), f"Dilim alanı = π·r²·(α/360) = {3 * r * r} · {kes(a, 360)} = {sayi(int(v))} cm².")
def k1_dilim_aci(R):
    r = R.choice([2, 4, 6, 10]); a = R.choice([30, 60, 90, 120, 180, 240]); v = 3 * r * r * a // 360
    if (3 * r * r * a) % 360: raise Atla
    return q(f"Yarıçapı {r} cm olan bir dairenin bir diliminin alanı {v} cm²dir. Bu dilimin merkez açısı kaç derecedir? {PI}", f"{a}°", sec(R, f"{a}°", [f"{x}°" for x in [30, 45, 60, 90, 120, 180, 240, 270] if x != a]), f"{v} = {3 * r * r} · α/360 → α = {a}°.")
def k1_halka(R):
    r1 = R.randint(2, 8); r2 = r1 + R.randint(1, 6); v = 3 * (r2 * r2 - r1 * r1)
    return q(f"Aynı merkezli iki daireden büyüğünün yarıçapı {r2} cm, küçüğünün yarıçapı {r1} cm'dir. İki daire arasında kalan halkanın alanı kaç cm²dir? {PI}", sayi(v), sec(R, sayi(v), [sayi(3 * (r2 - r1) ** 2), sayi(3 * r2 * r2), sayi(3 * (r2 * r2 + r1 * r1)), sayi(6 * (r2 - r1))]), f"3·{r2}² − 3·{r1}² = {3 * r2 * r2} − {3 * r1 * r1} = {sayi(v)} cm².")
def k1_kare(R):
    r = R.randint(2, 10); v = (2 * r) ** 2 - 3 * r * r
    return q(f"Bir kenarı {2 * r} cm olan karenin içine kenarlarına teğet olacak biçimde en büyük daire çiziliyor. Karenin daire dışında kalan bölgesinin alanı kaç cm²dir? {PI}", sayi(v), sec(R, sayi(v), [sayi(3 * r * r), sayi(4 * r * r), sayi((2 * r) ** 2 - 12 * r * r) if (2 * r) ** 2 > 12 * r * r else sayi(v + r * r), sayi(v * 2)]), f"Kare: {(2 * r) ** 2}; daire (r = {r}): {3 * r * r}; fark {sayi(v)} cm².")
def k1_oran(R):
    k = R.choice([2, 3, 4])
    return q(f"Bir dairenin yarıçapı {k} katına çıkarılırsa alanı kaç katına çıkar?", str(k * k), sec(R, str(k * k), [str(k), str(2 * k), str(k ** 3), str(k * k + 1)]), f"π·({k}r)² = {k * k}·π·r².")
def k1_cim(R):
    r = R.randint(3, 12); f = R.choice([10, 15, 20, 25, 40]); v = 3 * r * r * f
    return q(f"Yarıçapı {r} m olan daire biçimindeki bir bahçeye çim ekilecektir. Çimin m² başına maliyeti {f} TL ise toplam maliyet kaç TL'dir? {PI}", f"{sayi(v)} TL", sec(R, f"{sayi(v)} TL", [f"{sayi(6 * r * f)} TL", f"{sayi(3 * r * r)} TL", f"{sayi(12 * r * r * f)} TL", f"{sayi(v + f * r)} TL"]), f"Alan 3·{r}² = {3 * r * r} m²; {3 * r * r} × {f} = {sayi(v)} TL.")
K1_K = L([("Dairenin alan formülü hangisidir?", "π · r²", ["2 · π · r", "π · r", "2 · r"], "2πr çemberin uzunluğudur."),
          ("Merkez açısı 180° olan daire dilimi dairenin ne kadarıdır?", "Yarısı", ["Çeyreği", "Tamamı", "Üçte biri"], "180/360 = 1/2.")])
K1_C = L([("Çember ile daire arasındaki fark nedir?", "Çember bir eğridir, daire ise çemberin iç bölgesiyle birlikte oluşturduğu düzlemsel bölgedir.", ["Aralarında fark yoktur.", "Daire bir eğri, çember bir bölgedir.", "Çemberin alanı, dairenin ise uzunluğu vardır."], "Çemberin uzunluğu, dairenin alanı vardır.")])
K[1] = {
 'kolay': uret(K1_K + [k1_alan, k1_cap, k1_dilim, k1_cim], 15, tavan=4),
 'zor': uret([k1_geri, k1_dilim, k1_dilim_aci, k1_halka, k1_cap, k1_cim], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_kare, k1_halka, k1_dilim_aci, k1_oran, k1_geri], 15, tavan=4),
}

# ---------------- K2 Eşkenar dörtgen ve yamuk ----------------
def k2_ed(R):
    e, f = 2 * R.randint(2, 12), R.randint(3, 20); v = e * f // 2
    return q(f"Köşegen uzunlukları {e} cm ve {f} cm olan eşkenar dörtgenin alanı kaç cm²dir?", sayi(v), sec(R, sayi(v), [sayi(e * f), sayi(e + f), sayi(2 * (e + f)), sayi(v + e)]), f"A = (e · f) ÷ 2 = {e}·{f} ÷ 2 = {sayi(v)} cm².")
def k2_ed_h(R):
    a, h = R.randint(4, 15), R.randint(3, 14)
    return q(f"Bir kenarı {a} cm ve bu kenara ait yüksekliği {h} cm olan eşkenar dörtgenin alanı kaç cm²dir?", sayi(a * h), sec(R, sayi(a * h), [sayi(a * h // 2) if a * h % 2 == 0 else sayi(a * h + 1), sayi(4 * a), sayi(a * a), sayi(a * h + h)]), f"A = taban × yükseklik = {a}·{h} = {sayi(a * h)} cm².")
def k2_ed_kosegen(R):
    e, f = 2 * R.randint(2, 12), R.randint(3, 20); v = e * f // 2
    return q(f"Alanı {sayi(v)} cm² olan bir eşkenar dörtgenin bir köşegeni {e} cm'dir. Diğer köşegeni kaç cm'dir?", str(f), sec(R, str(f), [str(v // e) if v % e == 0 and v // e != f else str(f + 2), str(2 * f), str(f + 1), str(v - e)]), f"{e}·f ÷ 2 = {sayi(v)} → f = {f} cm.")
def k2_ya(R):
    a, c, h = R.randint(4, 20), R.randint(2, 15), R.randint(2, 12)
    if a == c or (a + c) * h % 2: raise Atla
    v = (a + c) * h // 2
    return q(f"Paralel kenarları {a} cm ve {c} cm, yüksekliği {h} cm olan yamuğun alanı kaç cm²dir?", sayi(v), sec(R, sayi(v), [sayi((a + c) * h), sayi(a * c * h // 2) if a * c * h % 2 == 0 else sayi(v + h), sayi(a * h), sayi(v + h)]), f"A = (a + c) · h ÷ 2 = {a + c}·{h} ÷ 2 = {sayi(v)} cm².")
def k2_ya_h(R):
    a, c, h = R.randint(4, 20), R.randint(2, 15), R.randint(2, 12)
    if a == c or (a + c) * h % 2: raise Atla
    v = (a + c) * h // 2
    return q(f"Alanı {sayi(v)} cm² olan bir yamuğun paralel kenarları {a} cm ve {c} cm'dir. Yamuğun yüksekliği kaç cm'dir?", str(h), sec(R, str(h), [str(2 * h), str(h + 1), str(h - 1) if h > 2 else str(h + 3), str(v // (a + c)) if v // (a + c) != h else str(h + 2)]), f"{a + c}·h ÷ 2 = {sayi(v)} → h = {h} cm.")
def k2_ya_taban(R):
    a, c, h = R.randint(4, 20), R.randint(2, 15), 2 * R.randint(1, 6)
    if a == c: raise Atla
    v = (a + c) * h // 2
    return q(f"Alanı {sayi(v)} cm², yüksekliği {h} cm olan bir yamuğun paralel kenarlarından biri {a} cm'dir. Diğer paralel kenar kaç cm'dir?", str(c), sec(R, str(c), [str(c + 1), str(a + c), str(2 * v // h), str(abs(c - 2)) if c > 2 else str(c + 4)]), f"({a} + c)·{h} ÷ 2 = {sayi(v)} → {a} + c = {a + c} → c = {c} cm.")
def k2_karma(R):
    a, h = R.randint(4, 12), R.randint(3, 10); c = R.randint(a + 2, a + 10); k = (c - a)
    v = a * h + k * h // 2
    if k * h % 2: raise Atla
    return q(f"Bir arsa; bir kenarı {a} m, yüksekliği {h} m olan dikdörtgen bölüm ile buna bitişik dik kenarları {k} m ve {h} m olan dik üçgen bölümden oluşuyor (toplamda paralel kenarları {a} m ve {c} m olan bir dik yamuk). Arsanın alanı kaç m²dir?", sayi(v), sec(R, sayi(v), [sayi(c * h), sayi(a * h), sayi(v + k * h // 2), sayi((a + c) * h)]), f"Dikdörtgen {a * h} + üçgen {k * h // 2} = {sayi(v)} m²; (a + c)·h ÷ 2 = ({a} + {c})·{h} ÷ 2 ile de aynı sonuç çıkar.")
DF = [("Eşkenar dörtgen", "Dört kenarı eş uzunlukta olan dörtgen"), ("Yamuk", "En az iki kenarı paralel olan dörtgen"), ("İkizkenar yamuk", "Paralel olmayan kenarları eş olan yamuk"),
      ("Dik yamuk", "Bir yan kenarı tabanlara dik olan yamuk"), ("Köşegen", "Bir çokgende ardışık olmayan iki köşeyi birleştiren doğru parçası")]
K2_K = L([("Eşkenar dörtgenin köşegenleri birbirini nasıl keser?", "Dik keserler ve birbirini ortalar.", ["Paralel olurlar.", "Kesişmezler.", "Yalnızca biri diğerini ortalar."], "Eşkenar dörtgende köşegenler diktir."),
          ("Yamuğun alan formülü hangisidir?", "(a + c) · h ÷ 2", ["a · c · h", "(a + c) · h", "a · h ÷ 2"], "Paralel kenarların ortalaması × yükseklik.")])
K2_C = L([("Köşegen uzunlukları 6 cm ve 8 cm olan eşkenar dörtgenin bir kenarı 5 cm'dir. Bu eşkenar dörtgenin yüksekliği kaç cm'dir?", "4,8", ["24", "4", "5"], "Alan = 6·8 ÷ 2 = 24; 24 = 5·h → h = 4,8 cm.")])
K[2] = {
 'kolay': uret(K2_K + [k2_ed, k2_ya, k2_ed_h, tn(DF, "“{t}” tanımı hangisine aittir?", 'df')], 15, tavan=4),
 'zor': uret([k2_ed_kosegen, k2_ya_h, k2_ya, k2_ed, k2_ed_h, kv(DF, "“{k}” için doğru tanım hangisidir?", 'dfk')], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_ya_taban, k2_karma, k2_ed_kosegen, k2_ya_h], 15, tavan=4),
}
U = {
 'kolay': uret([k1_alan, k1_cap, k1_dilim, k2_ed, k2_ya, k2_ed_h, k1_cim], 20, tavan=3),
 'zor': uret([k1_geri, k1_dilim_aci, k1_halka, k2_ed_kosegen, k2_ya_h, k2_ya, k1_dilim], 20, tavan=3),
 'cokzor': uret([k1_kare, k1_halka, k1_oran, k2_ya_taban, k2_karma, k2_ed_kosegen, k1_dilim_aci], 20, tavan=3),
}
