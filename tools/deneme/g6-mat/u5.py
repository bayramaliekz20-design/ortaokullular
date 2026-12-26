# 6. sınıf Matematik · 5. ünite: Geometrik Şekiller
# K1 Paralel iki doğru ve bir kesen · K2 Dörtgenler ve köşegenleri · K3 Üçgen ve dörtgenlerde açı problemleri
K = {}

# ---------------- K1 Paralel doğrular ve kesen ----------------
ESIT = ["yöndeş", "iç ters", "dış ters", "ters"]
BUT = ["karşı durumlu (aynı taraftaki iç)", "karşı durumlu (aynı taraftaki dış)", "komşu bütünler"]
def k1_esit(R):
    a = R.randint(25, 155)
    if a == 90: raise Atla
    t = R.choice(ESIT)
    return q(f"Paralel iki doğru bir kesenle kesiliyor. Oluşan açılardan biri {a}° ölçüsündedir. Bu açının {t} açısı kaç derecedir?", f"{a}°", sec(R, f"{a}°", [f"{180 - a}°", f"{90 - a if a < 90 else a - 90}°", f"{360 - a}°", f"{a + 10}°"]),
             f"{t.capitalize()} açılar eşittir: {a}°.")
def k1_but(R):
    a = R.randint(25, 155)
    if a == 90: raise Atla
    t = R.choice(BUT)
    return q(f"Paralel iki doğru bir kesenle kesiliyor. Oluşan açılardan biri {a}° ölçüsündedir. Bu açının {t} açısı kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{a}°", f"{360 - a}°", f"{abs(90 - a)}°", f"{180 - a + 10}°"]),
             f"Bu açılar bütünlerdir; toplamları 180°: 180° − {a}° = {180 - a}°.")
def k1_x_esit(R):
    k = R.randint(2, 5); x = R.randint(8, 30); b = R.randint(-10, 20); a = k * x + b
    if not 20 < a < 160 or a == 90: raise Atla
    t = R.choice(["yöndeş", "iç ters", "dış ters"])
    bs = f"+ {b}" if b > 0 else f"− {-b}" if b < 0 else ""
    return q(f"Paralel iki doğrunun bir kesenle oluşturduğu {t} açılardan biri ({k}x {bs})°, diğeri {a}° ölçüsündedir. x kaçtır?".replace(" )", ")"), str(x), sec(R, x, yakin(R, x, 5) + [(180 - a - b) // k if (180 - a - b) % k == 0 else x + 7]),
             f"{t.capitalize()} açılar eşittir: {k}x {bs} = {a} → x = {x}.".replace("  ", " "))
def k1_x_but(R):
    k = R.randint(2, 6); x = R.randint(8, 30); a = k * x
    if not 20 < a < 160: raise Atla
    t = R.choice(["karşı durumlu", "komşu bütünler"])
    return q(f"Paralel iki doğru ve bir kesenle oluşan {t} iki açıdan biri {k}x, diğeri {180 - a}° ise x kaçtır?", str(x), sec(R, x, yakin(R, x, 5) + [(180 - a) // k if (180 - a) % k == 0 else x + 9]),
             f"Bu açılar bütünlerdir: {k}x + {180 - a} = 180 → {k}x = {a} → x = {x}.")
def k1_oran(R):
    a, b = R.choice([(1, 2), (1, 3), (2, 3), (1, 4), (1, 5), (2, 7), (4, 5), (1, 8), (3, 7)])
    k = Fr(180, a + b)
    if k.denominator != 1: raise Atla
    k = int(k)
    return q(f"Paralel iki doğru bir kesenle kesildiğinde oluşan karşı durumlu iki açının ölçüleri oranı {kes(a, b)} ise küçük açı kaç derecedir?", f"{a * k}°", sec(R, f"{a * k}°", [f"{b * k}°", f"{a * k + 10}°", f"{180 // (a + b + 1)}°", f"{90 - a * k if a * k < 90 else a * k - 20}°"]),
             f"Toplam 180°; 180 ÷ ({a} + {b}) = {k}; küçük açı {a} × {k} = {a * k}°.")
def k1_toplam(R):
    a = R.randint(30, 150)
    if a == 90: raise Atla
    n = R.choice([2, 3, 4])
    return q(f"Paralel iki doğru bir kesenle kesildiğinde oluşan dar açılardan biri {min(a, 180 - a)}° ölçüsündedir. Oluşan 8 açıdan geniş olanların ölçüleri toplamı kaç derecedir?", f"{4 * max(a, 180 - a)}°", sec(R, f"{4 * max(a, 180 - a)}°", [f"{4 * min(a, 180 - a)}°", "360°", "720°", f"{2 * max(a, 180 - a)}°", f"{3 * max(a, 180 - a)}°"]),
             f"8 açının 4'ü dar ({min(a, 180 - a)}°), 4'ü geniştir ({max(a, 180 - a)}°). Toplam 4 × {max(a, 180 - a)} = {4 * max(a, 180 - a)}°.")
def k1_iki_kesen(R):
    a, b = R.randint(30, 80), R.randint(30, 80)
    return q(f"d₁ ∥ d₂ doğrularının arasında bir K noktası vardır. K noktasından doğrulara çizilen iki doğru parçasının d₁ ile yaptığı açı {a}°, d₂ ile yaptığı açı {b}° ölçüsündedir (açılar K'ye doğru açılan iç açılar). K noktasındaki açı kaç derecedir?",
             f"{a + b}°", sec(R, f"{a + b}°", [f"{abs(a - b)}°", f"{180 - a - b}°", f"{360 - a - b}°", f"{a + b + 10}°"]), f"Paralel doğrular arasındaki kırık çizgide (Z kuralı) K açısı = {a}° + {b}° = {a + b}°.")
K1_K = L([("Paralel iki doğru bir kesenle kesildiğinde yöndeş açılar için hangisi doğrudur?", "Ölçüleri eşittir.", ["Toplamları 180 derecedir.", "Toplamları 90 derecedir.", "Biri diğerinin iki katıdır."], "Yöndeş açılar eşittir."),
          ("Paralel iki doğru bir kesenle kesildiğinde kaç açı oluşur?", "8", ["4", "6", "12"], "Her kesişim noktasında 4 açı oluşur: 2 × 4 = 8.")])
K1_C = L([("Paralel iki doğrunun bir kesenle oluşturduğu açılardan biri 90° ise diğer açılar için ne söylenebilir?", "Hepsi 90 derecedir.", ["Hepsi 45 derecedir.", "Dördü 90, dördü 180 derecedir.", "Karşılaştırılamaz."], "Eş ve bütünler açılar 90° olur; kesen iki doğruya da diktir.")])
K[1] = {
 'kolay': uret(K1_K + [k1_esit, k1_but], 15, tavan=7),
 'zor': uret([k1_x_esit, k1_x_but, k1_esit, k1_but, k1_oran], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_toplam, k1_iki_kesen, k1_oran, k1_x_esit, k1_x_but], 15, tavan=4),
}

# ---------------- K2 Dörtgenler ----------------
DOR = [("Kare", "Dört kenarı eşit, dört açısı dik olan; köşegenleri eşit ve birbirini dik ortalayan dörtgen"),
       ("Dikdörtgen", "Karşılıklı kenarları eşit ve paralel, dört açısı dik; köşegenleri eşit uzunlukta olan dörtgen"),
       ("Paralelkenar", "Karşılıklı kenarları paralel ve eşit, köşegenleri birbirini ortalayan dörtgen"),
       ("Eşkenar dörtgen", "Dört kenarı eşit, köşegenleri birbirini dik ortalayan ama açıları dik olmak zorunda olmayan dörtgen"),
       ("Yamuk", "Yalnızca bir çift karşılıklı kenarı paralel olan dörtgen")]
def k2_dikd(R):
    d = R.randint(6, 40) * 2
    return q(f"ABCD dikdörtgeninin köşegenleri O noktasında kesişiyor. |AC| = {d} cm ise |OB| kaç cm'dir?", str(d // 2), sec(R, d // 2, [d, d * 2, d // 2 + 2, d // 4 if d % 4 == 0 else d // 2 - 3]), f"Dikdörtgende köşegenler eşittir ve birbirini ortalar: |BD| = {d}, |OB| = {d // 2} cm.")
def k2_parx(R):
    x = R.randint(2, 15); a, b = R.randint(2, 5), R.randint(1, 9); c = a * x + b - x  # (a)x + b = x + c
    if c <= 0: raise Atla
    return q(f"ABCD paralelkenarının köşegenleri O noktasında kesişiyor. |AO| = ({a}x + {b}) cm ve |OC| = (x + {c}) cm ise |AC| kaç cm'dir?", str(2 * (x + c)), sec(R, 2 * (x + c), [x + c, x, 2 * x, 2 * (x + c) + 2, 4 * (x + c)]),
             f"Paralelkenarda köşegenler birbirini ortalar: {a}x + {b} = x + {c} → x = {x}; |AO| = {x + c}, |AC| = {2 * (x + c)} cm.")
def k2_eskenar(R):
    a = R.randint(4, 30); t = R.choice(["Eşkenar dörtgen", "Kare"])
    return q(f"Bir kenarı {a} cm olan karenin çevresi kaç cm'dir?" if t == "Kare" else f"Bir kenarı {a} cm olan eşkenar dörtgenin çevresi kaç cm'dir?", str(4 * a), sec(R, 4 * a, [2 * a, a * a, 4 * a + 4, 3 * a]), f"Dört kenar eşit: 4 × {a} = {4 * a} cm.")
def k2_parcevre(R):
    a, b = R.randint(3, 25), R.randint(3, 25)
    if a == b: raise Atla
    return q(f"Kenar uzunlukları {a} cm ve {b} cm olan paralelkenarın çevresi kaç cm'dir?", str(2 * (a + b)), sec(R, 2 * (a + b), [a + b, a * b, 2 * a + b, 4 * a, 2 * (a + b) + 2]), f"Karşılıklı kenarlar eşit: 2 × ({a} + {b}) = {2 * (a + b)} cm.")
def k2_ters_cevre(R):
    a = R.randint(3, 20); b = R.randint(a + 1, 30); c = 2 * (a + b)
    return q(f"Çevresi {c} cm olan bir dikdörtgenin kısa kenarı {a} cm ise uzun kenarı kaç cm'dir?", str(b), sec(R, b, [c - a, c // 2, c - 2 * a, b + a, b - 1]), f"{c} ÷ 2 = {a + b}; {a + b} − {a} = {b} cm.")
def k2_kare_kos(R):
    x = R.randint(3, 15); a = R.randint(2, 4); b = R.randint(1, 10); c = (a - 1) * x + b
    return q(f"Bir karenin köşegenlerinden birinin uzunluğu ({a}x + {b}) cm, diğerinin uzunluğu (x + {c}) cm ise x kaçtır?", str(x), sec(R, x, yakin(R, x, 5)), f"Karede köşegenler eşittir: {a}x + {b} = x + {c} → {a - 1}x = {c - b} → x = {x}.")
K2_K = L([("Karşılıklı kenarları paralel olan dörtgenlerin genel adı nedir?", "Paralelkenar", ["Yamuk", "Üçgen", "Çember"], "Kare, dikdörtgen ve eşkenar dörtgen de birer paralelkenardır."),
          ("Bir dörtgenin kaç köşegeni vardır?", "2", ["1", "4", "3"], "Karşılıklı köşeler birleştirilerek iki köşegen çizilir.")])
K2_C = L([("Hangisi her zaman doğrudur?", "Her kare bir eşkenar dörtgendir.", ["Her eşkenar dörtgen bir karedir.", "Her paralelkenar bir dikdörtgendir.", "Her yamuk bir paralelkenardır."], "Karenin dört kenarı eşittir; eşkenar dörtgenin açıları dik olmayabilir."),
          ("Köşegenleri eşit uzunlukta olan ama birbirine dik olmayan paralelkenar hangisidir?", "Dikdörtgen (kare olmayan)", ["Eşkenar dörtgen", "Kare", "Yamuk"], "Dikdörtgende köşegenler eşittir ama genelde dik değildir."),
          ("Köşegenleri birbirine dik olan ama eşit olmayan paralelkenar hangisidir?", "Eşkenar dörtgen (kare olmayan)", ["Dikdörtgen", "Kare", "Yamuk"], "Eşkenar dörtgende köşegenler dik keser; eşit olmaları için kare olmalıdır.")])
K[2] = {
 'kolay': uret(K2_K + [tanim_s(DOR, "“{t}”<br>Bu özellikler hangi dörtgene aittir?"), k2_eskenar, k2_parcevre, k2_dikd], 15, tavan=4),
 'zor': uret([kavram_s(DOR, "{k} için hangisi doğrudur?"), k2_dikd, k2_ters_cevre, k2_parx, k2_parcevre, k2_eskenar], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_parx, k2_kare_kos, k2_ters_cevre, k2_dikd], 15, tavan=4),
}

# ---------------- K3 Açı problemleri ----------------
def k3_ucgen(R):
    a, b = R.randint(20, 90), R.randint(20, 90)
    if a + b >= 170: raise Atla
    return q(f"Bir üçgenin iki iç açısı {a}° ve {b}° ölçüsündedir. Üçüncü açı kaç derecedir?", f"{180 - a - b}°", sec(R, f"{180 - a - b}°", [f"{360 - a - b}°", f"{a + b}°", f"{180 - a - b + 10}°", f"{90 - b if b < 90 else 20}°"]), f"180° − ({a}° + {b}°) = {180 - a - b}°.")
def k3_dortgen(R):
    a, b, c = R.randint(50, 130), R.randint(50, 130), R.randint(50, 130); d = 360 - a - b - c
    if not 30 < d < 170: raise Atla
    return q(f"Bir dörtgenin üç iç açısı {a}°, {b}° ve {c}° ölçüsündedir. Dördüncü açı kaç derecedir?", f"{d}°", sec(R, f"{d}°", [f"{180 - (a + b + c) % 180}°", f"{d + 10}°", f"{d - 10}°", f"{a + b + c - 180}°"]), f"Dörtgenin iç açıları toplamı 360°: 360° − {a + b + c}° = {d}°.")
def k3_ikiz(R):
    t = R.randint(20, 140)
    if t % 2: raise Atla
    return q(f"Bir ikizkenar üçgenin tepe açısı {t}° ise taban açılarından biri kaç derecedir?", f"{(180 - t) // 2}°", sec(R, f"{(180 - t) // 2}°", [f"{180 - t}°", f"{t // 2}°", f"{(180 - t) // 2 + 10}°", f"{90 - t // 2 + 5}°"]), f"(180° − {t}°) ÷ 2 = {(180 - t) // 2}°.")
def k3_dis(R):
    a, b = R.randint(25, 80), R.randint(25, 80)
    return q(f"Bir üçgenin iki iç açısı {a}° ve {b}° ölçüsündedir. Üçüncü açının dışında oluşan dış açı kaç derecedir?", f"{a + b}°", sec(R, f"{a + b}°", [f"{180 - a - b}°", f"{360 - a - b}°", f"{abs(a - b)}°", f"{a + b + 10}°"]), f"Dış açı, kendisine komşu olmayan iki iç açının toplamıdır: {a}° + {b}° = {a + b}°.")
def k3_oran(R):
    r = R.choice([(1, 2, 3), (2, 3, 4), (1, 1, 2), (3, 4, 5), (1, 3, 5), (2, 3, 5), (4, 5, 6), (1, 2, 6)]); k = Fr(180, sum(r))
    if k.denominator != 1: raise Atla
    k = int(k)
    return q(f"Bir üçgenin iç açılarının ölçüleri {r[0]}, {r[1]} ve {r[2]} sayılarıyla orantılıdır. En büyük açı kaç derecedir?", f"{r[2] * k}°", sec(R, f"{r[2] * k}°", [f"{r[0] * k}°", f"{r[1] * k}°", f"{r[2] * 10}°", f"{r[2] * k + 10}°"]), f"180 ÷ {sum(r)} = {k}; en büyük açı {r[2]} × {k} = {r[2] * k}°.")
def k3_paralel(R):
    a = R.randint(40, 140)
    if a == 90: raise Atla
    return q(f"ABCD paralelkenarında m(Â) = {a}° ise m(B̂) kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{a}°", f"{360 - a}°", f"{90 - a if a < 90 else a - 90}°", f"{180 - a + 10}°"]), f"Paralelkenarda komşu açılar bütünlerdir: 180° − {a}° = {180 - a}°.")
def k3_x(R):
    x = R.randint(10, 30); a, b = R.randint(1, 3), R.randint(1, 3); c = 180 - (a + b) * x
    if not 20 < c < 140: raise Atla
    return q(f"Bir üçgenin iç açıları {a}x, {b}x ve {c}° ise x kaçtır?".replace("1x", "x"), str(x), sec(R, x, yakin(R, x, 5) + [c]), f"{a + b}x + {c} = 180 → {a + b}x = {180 - c} → x = {x}.")
def k3_dortgen_x(R):
    x = R.randint(10, 40); a = R.randint(40, 130); b = R.randint(40, 130); k = R.randint(2, 4); c = 360 - a - b - k * x
    if not 30 < c < 170 or not 20 < k * x < 170: raise Atla
    return q(f"Bir dörtgenin iç açıları {a}°, {b}°, {c}° ve {k}x'tir. x kaçtır?", str(x), sec(R, x, yakin(R, x, 5) + [k * x]), f"{a} + {b} + {c} + {k}x = 360 → {k}x = {k * x} → x = {x}.")
def k3_dik(R):
    a = R.randint(15, 75)
    return q(f"Bir dik üçgenin dar açılarından biri {a}° ise diğer dar açısı kaç derecedir?", f"{90 - a}°", sec(R, f"{90 - a}°", [f"{180 - a}°", f"{a}°", f"{90 - a + 10}°", f"{90 + a}°"]), f"Dar açılar toplamı 90°: 90° − {a}° = {90 - a}°.")
K3_K = L([("Bir üçgenin iç açılarının ölçüleri toplamı kaç derecedir?", "180°", ["360°", "90°", "270°"], "Üçgenin iç açıları toplamı 180° ölçüsündedir."),
          ("Bir dörtgenin iç açılarının ölçüleri toplamı kaç derecedir?", "360°", ["180°", "540°", "270°"], "Dörtgen bir köşegenle iki üçgene ayrılır: 2 × 180° = 360°.")])
K3_C = L([("Bir üçgende en çok kaç tane geniş açı bulunabilir?", "1", ["2", "3", "0"], "İki geniş açının toplamı 180°'yi aşacağı için en çok bir geniş açı olabilir."),
          ("Eşkenar üçgenin bir dış açısı kaç derecedir?", "120°", ["60°", "90°", "180°"], "İç açı 60°, dış açı 180° − 60° = 120°.")])
K[3] = {
 'kolay': uret(K3_K + [k3_ucgen, k3_dortgen, k3_dik, k3_ikiz], 15, tavan=4),
 'zor': uret([k3_ikiz, k3_dis, k3_paralel, k3_x, k3_ucgen, k3_dortgen], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_oran, k3_dortgen_x, k3_x, k3_dis, k3_paralel], 15, tavan=4),
}

U = {
 'kolay': uret([k1_esit, k1_but, k2_eskenar, k2_parcevre, k2_dikd, k3_ucgen, k3_dortgen, k3_dik], 20, tavan=3),
 'zor': uret([k1_x_esit, k1_x_but, k1_oran, k2_ters_cevre, k2_parx, k3_ikiz, k3_dis, k3_paralel, k3_x], 20, tavan=3),
 'cokzor': uret([k1_toplam, k1_iki_kesen, k1_oran, k2_kare_kos, k2_parx, k3_oran, k3_dortgen_x, k3_x, k3_dis], 20, tavan=3),
}
