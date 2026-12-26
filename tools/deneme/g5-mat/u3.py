# 5. sınıf Matematik · 3. ünite: Geometrik Nicelikler
# K1 Dikdörtgenin çevre uzunluğu · K2 Alan ve dikdörtgenin alanı · K3 Çevre ve alan problemleri
K = {}
S = sayi

# ---------------- K1 Çevre ----------------
def c_dik(R):
    a, b = R.randint(5, 40), R.randint(2, 30)
    if a == b: raise Atla()
    a, b = max(a, b), min(a, b)
    return q(f"Uzun kenarı {a} cm, kısa kenarı {b} cm olan dikdörtgenin çevresi kaç cm'dir?", str(2 * (a + b)), sec(R, 2 * (a + b), [a + b, a * b, 2 * a + b, 2 * (a + b) + 2]),
             f"Dikdörtgenin çevresi = 2 × (uzun kenar + kısa kenar) = 2 × ({a} + {b}) = {2 * (a + b)} cm.")
def c_kare(R):
    a = R.randint(3, 45)
    return q(f"Bir kenarı {a} cm olan karenin çevresi kaç cm'dir?", str(4 * a), sec(R, 4 * a, [2 * a, a * a, 4 * a + 4, 3 * a]),
             f"Karenin dört kenarı eşittir: 4 × {a} = {4 * a} cm.")
def c_kare_ters(R):
    a = R.randint(3, 40)
    return q(f"Çevresi {4 * a} cm olan karenin bir kenarı kaç cm'dir?", str(a), sec(R, a, [2 * a, a + 2, 4 * a // 2 + 1, a - 1]),
             f"Kenar = çevre ÷ 4 = {4 * a} ÷ 4 = {a} cm.")
def c_dik_ters(R):
    a, b = R.randint(8, 40), R.randint(2, 20)
    if b >= a: raise Atla()
    return q(f"Çevresi {2 * (a + b)} cm olan dikdörtgenin uzun kenarı {a} cm'dir. Kısa kenarı kaç cm'dir?", str(b), sec(R, b, [2 * (a + b) - a, a + b, 2 * (a + b) - 2 * a + 1, b + 2]),
             f"Çevrenin yarısı uzun kenar + kısa kenardır: {2 * (a + b)} ÷ 2 = {a + b}. Kısa kenar {a + b} − {a} = {b} cm.")
def c_yarim(R):
    a, b = R.randint(8, 40), R.randint(2, 20)
    return q(f"Bir dikdörtgenin uzun kenarı ile kısa kenarının toplamı {a + b} cm'dir. Dikdörtgenin çevresi kaç cm'dir?", str(2 * (a + b)), sec(R, 2 * (a + b), [a + b, 4 * (a + b), 2 * (a + b) + 2, a * b]),
             f"Çevre, iki uzun ve iki kısa kenarın toplamıdır: 2 × {a + b} = {2 * (a + b)} cm.")
def c_kat(R):
    b, k = R.randint(3, 15), R.randint(2, 5)
    a = b * k
    return q(f"Bir dikdörtgenin kısa kenarı {b} cm, uzun kenarı kısa kenarın {k} katıdır. Çevresi kaç cm'dir?", str(2 * (a + b)), sec(R, 2 * (a + b), [a + b, a * b, 2 * a, 2 * (a + b) + b]),
             f"Uzun kenar {b} × {k} = {a} cm. Çevre 2 × ({a} + {b}) = {2 * (a + b)} cm.")
def c_fazla(R):
    b, f = R.randint(4, 20), R.randint(3, 15)
    a = b + f
    return q(f"Bir dikdörtgenin uzun kenarı kısa kenarından {f} cm fazladır. Kısa kenar {b} cm ise çevre kaç cm'dir?", str(2 * (a + b)), sec(R, 2 * (a + b), [2 * b + f, a + b, 4 * b, 2 * (a + b) - f]),
             f"Uzun kenar {b} + {f} = {a} cm. Çevre 2 × ({a} + {b}) = {2 * (a + b)} cm.")
def c_esit(R):
    a, b = R.randint(5, 25), R.randint(3, 25)
    if (a + b) % 2 or a == b: raise Atla()
    k = (a + b) // 2
    return q(f"Kenarları {a} cm ve {b} cm olan dikdörtgen ile bir karenin çevreleri eşittir. Karenin bir kenarı kaç cm'dir?", str(k), sec(R, k, [a + b, 2 * (a + b), k + 1, abs(a - b)]),
             f"Dikdörtgenin çevresi 2 × ({a} + {b}) = {2 * (a + b)} cm. Karenin kenarı {2 * (a + b)} ÷ 4 = {k} cm.")
def c_ucgen(R):
    a, b, c = R.randint(3, 20), R.randint(3, 20), R.randint(3, 20)
    if not (a + b > c and a + c > b and b + c > a): raise Atla()
    return q(f"Kenarları {a} cm, {b} cm ve {c} cm olan üçgenin çevresi kaç cm'dir?", str(a + b + c), sec(R, a + b + c, [a + b, a * b, a + b + c + 2, 2 * (a + b)]),
             f"Çevre, bütün kenarların toplamıdır: {a} + {b} + {c} = {a + b + c} cm.")
def c_birim(R):
    a, b = R.randint(2, 9), R.randint(10, 90)
    return q(f"Uzun kenarı {a} m, kısa kenarı {b} cm olan dikdörtgenin çevresi kaç cm'dir?", str(2 * (100 * a + b)), sec(R, 2 * (100 * a + b), [2 * (a + b), 2 * (10 * a + b), 100 * a + b, 2 * (100 * a + b) + 100]),
             f"Önce birimler eşitlenir: {a} m = {100 * a} cm. Çevre 2 × ({100 * a} + {b}) = {2 * (100 * a + b)} cm.")
def c_kare_kes(R):
    a = R.randint(3, 15); n = R.choice([2, 3, 4])
    return q(f"Bir kenarı {a} cm olan {n} eş kare yan yana birleştirilerek bir dikdörtgen oluşturuluyor. Dikdörtgenin çevresi kaç cm'dir?", str(2 * (n * a + a)), sec(R, 2 * (n * a + a), [n * 4 * a, 2 * n * a, 2 * (n * a + a) + 2 * a, n * a + a]),
             f"Dikdörtgenin kenarları {n} × {a} = {n * a} cm ve {a} cm olur. Çevre 2 × ({n * a} + {a}) = {2 * (n * a + a)} cm. (Birleşen kenarlar çevreye katılmaz; bu yüzden {n} × 4 × {a} değildir.)")

C_SABIT = [
 q("Bir şeklin bütün kenar uzunluklarının toplamına ne denir?", "Çevre uzunluğu", ["Alan", "Hacim", "Açı"], "Çevre, şeklin etrafındaki kenarların toplam uzunluğudur."),
 q("Aşağıdakilerden hangisi çevre uzunluğuna örnektir?", "Bahçenin etrafına çekilen tel", ["Odaya serilen halı", "Duvara sürülen boya", "Masaya örtülen örtü"], "Kenar boyunca uzanan tel, çevre uzunluğunu gösterir. Halı, boya ve örtü yüzeyi kaplar; alanla ilgilidir."),
 q("Dikdörtgenin çevresini veren ifade hangisidir?", "2 × (uzun kenar + kısa kenar)", ["uzun kenar × kısa kenar", "4 × uzun kenar", "uzun kenar + kısa kenar"], "Dikdörtgenin karşılıklı kenarları eşittir; iki uzun ve iki kısa kenar toplanır."),
]

K[1] = {
 'kolay': uret(C_SABIT + [c_dik, c_kare, c_ucgen, c_yarim, c_kare_ters], 15),
 'zor': uret([c_dik_ters, c_kat, c_fazla, c_kare_ters, c_birim, c_ucgen, c_dik], 15),
 'cokzor': uret([c_esit, c_kare_kes, c_birim, c_kat, c_fazla, c_dik_ters, c_esit], 15),
}

# ---------------- K2 Alan ----------------
def a_dik(R):
    a, b = R.randint(4, 30), R.randint(2, 20)
    if a == b: raise Atla()
    a, b = max(a, b), min(a, b)
    return q(f"Uzun kenarı {a} cm, kısa kenarı {b} cm olan dikdörtgenin alanı kaç cm²'dir?", str(a * b), sec(R, a * b, [2 * (a + b), a + b, a * b + a, a * (b - 1)]),
             f"Dikdörtgenin alanı = uzun kenar × kısa kenar = {a} × {b} = {a * b} cm².")
def a_kare(R):
    a = R.randint(2, 25)
    return q(f"Bir kenarı {a} cm olan karenin alanı kaç cm²'dir?", str(a * a), sec(R, a * a, [4 * a, 2 * a, a * a + a, (a + 1) * (a + 1)]),
             f"Karenin alanı = kenar × kenar = {a} × {a} = {a * a} cm².")
def a_birim_kare(R):
    a, b = R.randint(2, 9), R.randint(2, 9)
    return q(f"Bir dikdörtgen, {a} sıra ve her sırada {b} birim kare olacak biçimde birim karelerle tam olarak kaplanıyor. Dikdörtgenin alanı kaç birim karedir?", str(a * b), sec(R, a * b, [a + b, 2 * (a + b), a * b + 1, a * (b + 1)]),
             f"Birim kare sayısı = sıra sayısı × her sıradaki kare sayısı = {a} × {b} = {a * b} birim kare.")
def a_ters(R):
    a, b = R.randint(3, 25), R.randint(2, 20)
    return q(f"Alanı {a * b} cm² olan dikdörtgenin bir kenarı {a} cm'dir. Diğer kenarı kaç cm'dir?", str(b), sec(R, b, [a * b - a, a, b + 1, 2 * b]) if a != b else sec(R, b, [a * b - a, b + 1, 2 * b, b + 2]),
             f"Diğer kenar = alan ÷ bilinen kenar = {a * b} ÷ {a} = {b} cm.")
def a_kare_ters(R):
    a = R.randint(2, 15)
    return q(f"Alanı {a * a} cm² olan karenin bir kenarı kaç cm'dir?", str(a), sec(R, a, [a * a // 4 if a * a // 4 != a else a + 3, 2 * a, a + 1, a * a // 2]),
             f"Kenar × kenar = {a * a} olan sayı {ek(a, 'dir')}: {a} × {a} = {a * a}.")
def a_cevreden(R):
    a = R.randint(2, 15)
    return q(f"Çevresi {4 * a} cm olan karenin alanı kaç cm²'dir?", str(a * a), sec(R, a * a, [4 * a, 16 * a, a * a + 4, 2 * a * a]),
             f"Önce kenar: {4 * a} ÷ 4 = {a} cm. Alan {a} × {a} = {a * a} cm².")
def a_dik_cevreden(R):
    a, b = R.randint(6, 25), R.randint(2, 15)
    if b >= a: raise Atla()
    return q(f"Çevresi {2 * (a + b)} cm ve uzun kenarı {a} cm olan dikdörtgenin alanı kaç cm²'dir?", str(a * b), sec(R, a * b, [2 * (a + b), a * (a + b), a + b, a * (b + 1)]),
             f"Kısa kenar: {2 * (a + b)} ÷ 2 − {a} = {b} cm. Alan {a} × {b} = {a * b} cm².")
def a_karsilastir(R):
    a = R.randint(4, 12); b, c = R.randint(2, 20), R.randint(2, 20)
    if b * c == a * a or b == c: raise Atla()
    fark = abs(a * a - b * c)
    return q(f"Bir kenarı {a} cm olan kare ile kenarları {b} cm ve {c} cm olan dikdörtgenin alanları farkı kaç cm²'dir?", str(fark), sec(R, fark, [abs(4 * a - 2 * (b + c)), a * a + b * c, fark + 2, abs(a - b) * abs(a - c)]),
             f"Kare: {a} × {a} = {a * a} cm². Dikdörtgen: {b} × {c} = {b * c} cm². Fark {fark} cm².")
def a_iki_kat(R):
    a, b = R.randint(2, 10), R.randint(2, 10)
    return q(f"Kenarları {a} cm ve {b} cm olan dikdörtgenin her iki kenarı 2 katına çıkarılırsa alanı kaç cm² olur?", str(4 * a * b), sec(R, 4 * a * b, [2 * a * b, a * b, 2 * a * b + 4, 8 * a * b]),
             f"Yeni kenarlar {2 * a} cm ve {2 * b} cm. Alan {2 * a} × {2 * b} = {4 * a * b} cm². Kenarlar 2 katına çıkınca alan 4 katına çıkar.")
def a_m2(R):
    a, b = R.randint(2, 12), R.randint(2, 12)
    return q(f"Boyutları {a} m ve {b} m olan dikdörtgen biçimindeki bir odanın taban alanı kaç m²'dir?", str(a * b), sec(R, a * b, [2 * (a + b), a + b, a * b * 100, a * b + 1]),
             f"Alan = {a} × {b} = {a * b} m².")
def a_ayni_cevre(R):
    t = R.randint(6, 14)  # yarı çevre
    secim = [(x, t - x) for x in range(1, t // 2 + 1)]
    x, y = R.choice(secim[:-1]) if len(secim) > 1 else secim[0]
    return q(f"Çevresi {2 * t} cm olan dikdörtgenlerden, kenar uzunlukları doğal sayı olanların en büyük alanı kaç cm²'dir?", str((t // 2) * (t - t // 2)), sec(R, (t // 2) * (t - t // 2), [x * y if x * y != (t // 2) * (t - t // 2) else x * y - 1, 2 * t, t * t, t - 1]),
             f"Kenarların toplamı {t} cm'dir. Kenarlar birbirine ne kadar yakınsa alan o kadar büyük olur: {t // 2} × {t - t // 2} = {(t // 2) * (t - t // 2)} cm².")

A_SABIT = [
 q("Bir yüzeyin kapladığı yerin büyüklüğüne ne denir?", "Alan", ["Çevre", "Uzunluk", "Açı"], "Alan, yüzeyin büyüklüğüdür; birim karelerle ölçülür."),
 q("Aşağıdakilerden hangisi alan birimidir?", "cm²", ["cm", "kg", "L"], "cm² (santimetrekare) alan birimidir; cm uzunluk, kg kütle, L hacim birimidir."),
 q("Aşağıdakilerden hangisini hesaplarken alan bulunur?", "Bir duvarı boyamak için gereken boya miktarı", ["Bir bahçenin etrafına çekilecek tel", "Bir resmin çerçevesi için gereken çıta", "Bir parkın etrafında koşulan yol"], "Boya duvarın yüzeyini kaplar; bu yüzden alan hesaplanır. Öteki seçenekler kenar boyunca uzandığı için çevreyle ilgilidir."),
]
A_SABIT_C = [
 qs("Alanı 36 cm² olan, kenar uzunlukları doğal sayı olan dikdörtgenlerle ilgili hangisi doğrudur?", ["En küçük çevreli olan, kenarı 6 cm olan karedir.", "Hepsinin çevresi eşittir.", "En büyük çevre 26 cm'dir.", "Kenarları 4 cm ve 8 cm olabilir."], 0,
    "Olası kenarlar: 1×36, 2×18, 3×12, 4×9, 6×6. Çevreler: 74, 40, 30, 26, 24 cm. En küçük çevre 24 cm ile 6×6 karededir. 4 × 8 = 32 olduğu için 4 ve 8 olamaz; en büyük çevre 74 cm'dir."),
]

K[2] = {
 'kolay': uret(A_SABIT + [a_dik, a_kare, a_birim_kare, a_m2, a_ters], 15),
 'zor': uret([a_ters, a_kare_ters, a_cevreden, a_dik_cevreden, a_m2, a_dik, a_birim_kare], 15),
 'cokzor': uret(A_SABIT_C + [a_karsilastir, a_iki_kat, a_ayni_cevre, a_dik_cevreden, a_cevreden, a_kare_ters], 15),
}

# ---------------- K3 Problemler ----------------
def p_tel(R):
    a, b, n = R.randint(10, 40), R.randint(5, 30), R.randint(2, 4)
    return q(f"Uzun kenarı {a} m, kısa kenarı {b} m olan dikdörtgen biçimindeki bir bahçenin etrafı {n} sıra tel ile çevrilecektir. Kaç m tel gerekir?", str(n * 2 * (a + b)), sec(R, n * 2 * (a + b), [2 * (a + b), n * a * b, n * (a + b), 2 * (a + b) + n]),
             f"Bir sıra tel çevre kadardır: 2 × ({a} + {b}) = {2 * (a + b)} m. {n} sıra: {n} × {2 * (a + b)} = {n * 2 * (a + b)} m.")
def p_hali(R):
    a, b, f = R.randint(2, 8), R.randint(2, 6), R.choice([150, 200, 250, 300, 400])
    return q(f"Boyutları {a} m ve {b} m olan bir odanın tabanının tamamına metrekaresi {f} TL olan halı döşenecektir. Halı için kaç TL ödenir?", S(a * b * f), sec(R, S(a * b * f), [S(2 * (a + b) * f), S((a + b) * f), S(a * b * f + f), S(a * b * f // 2)]),
             f"Taban alanı {a} × {b} = {a * b} m². Ücret {a * b} × {f} = {S(a * b * f)} TL.")
def p_fayans(R):
    k = R.choice([20, 25, 50]); a, b = R.randint(2, 8) * k, R.randint(2, 6) * k
    n = (a // k) * (b // k)
    return q(f"Boyutları {a} cm ve {b} cm olan bir yüzey, bir kenarı {k} cm olan kare fayanslarla boşluk kalmadan kaplanacaktır. Kaç fayans gerekir?", str(n), sec(R, n, [a // k + b // k, 2 * (a // k + b // k), n * 2, n + a // k]),
             f"Bir kenara {a} ÷ {k} = {a // k}, diğer kenara {b} ÷ {k} = {b // k} fayans sığar. Toplam {a // k} × {b // k} = {n} fayans.")
def p_cerceve(R):
    a, b, f = R.randint(20, 60), R.randint(15, 45), R.choice([2, 3, 5])
    return q(f"Boyutları {a} cm ve {b} cm olan dikdörtgen biçimindeki bir resmin kenarlarına çerçeve yapılacaktır. Çerçevenin santimetresi {f} TL ise çerçeve kaç TL tutar?", S(2 * (a + b) * f), sec(R, S(2 * (a + b) * f), [S(a * b * f), S((a + b) * f), S(2 * (a + b) * f + f), S(2 * (a + b))]),
             f"Çerçeve kenar boyunca uzanır, çevre hesaplanır: 2 × ({a} + {b}) = {2 * (a + b)} cm. Ücret {2 * (a + b)} × {f} = {S(2 * (a + b) * f)} TL.")
def p_birlesik(R):
    a, b, c, d = R.randint(6, 15), R.randint(6, 15), R.randint(2, 5), R.randint(2, 5)
    if c >= a or d >= b: raise Atla()
    alan = a * b - c * d
    return q(f"Kenarları {a} cm ve {b} cm olan dikdörtgen biçimindeki bir kartonun bir köşesinden, kenarları {c} cm ve {d} cm olan dikdörtgen bir parça kesilip atılıyor. Kalan kartonun alanı kaç cm²'dir?", str(alan), sec(R, alan, [a * b, a * b + c * d, 2 * (a + b), alan - c]),
             f"Büyük dikdörtgen {a} × {b} = {a * b} cm², kesilen parça {c} × {d} = {c * d} cm². Kalan {a * b} − {c * d} = {alan} cm².")
def p_birlesik_cevre(R):
    a, b, c, d = R.randint(6, 15), R.randint(6, 15), R.randint(2, 5), R.randint(2, 5)
    if c >= a or d >= b: raise Atla()
    return q(f"Kenarları {a} cm ve {b} cm olan dikdörtgen bir kartonun bir köşesinden, kenarları {c} cm ve {d} cm olan dikdörtgen bir parça kesiliyor. Kalan şeklin çevresi kaç cm'dir?", str(2 * (a + b)), sec(R, 2 * (a + b), [2 * (a + b) - 2 * (c + d), 2 * (a + b) + 2 * (c + d), a * b - c * d, 2 * (a + b) - c]),
             f"Köşeden kesilen parçanın içe giren iki kenarı ({c} cm ve {d} cm), dışarıda kaybolan kenar parçalarına eşittir. Bu yüzden çevre değişmez: 2 × ({a} + {b}) = {2 * (a + b)} cm.")
def p_yol(R):
    a, b, t = R.randint(30, 120), R.randint(20, 80), R.randint(2, 6)
    return q(f"Uzun kenarı {a} m, kısa kenarı {b} m olan dikdörtgen biçimindeki bir parkın etrafında {t} tur koşan Mert kaç metre koşmuş olur?", S(t * 2 * (a + b)), sec(R, S(t * 2 * (a + b)), [S(2 * (a + b)), S(t * a * b), S(t * (a + b)), S(t * 2 * (a + b) + a)]),
             f"Bir tur çevre kadardır: 2 × ({a} + {b}) = {2 * (a + b)} m. {t} tur: {t} × {2 * (a + b)} = {S(t * 2 * (a + b))} m.")
def p_boya(R):
    a, h, k = R.randint(3, 8), R.randint(2, 3), R.choice([2, 3, 4])
    alan = a * h
    if alan % k: raise Atla()
    return q(f"Uzunluğu {a} m, yüksekliği {h} m olan bir duvar boyanacaktır. 1 kutu boya {k} m² yeri boyuyorsa kaç kutu boya gerekir?", str(alan // k), sec(R, alan // k, [alan, 2 * (a + h) // k, alan // k + 1, alan * k]),
             f"Duvarın alanı {a} × {h} = {alan} m². Kutu sayısı {alan} ÷ {k} = {alan // k}.")
def p_kare_bahce(R):
    a, f = R.randint(5, 30), R.choice([10, 15, 20, 25])
    return q(f"Alanı {a * a} m² olan kare biçimindeki bir bahçenin etrafına metresi {f} TL olan çit yapılacaktır. Çit kaç TL tutar?", S(4 * a * f), sec(R, S(4 * a * f), [S(a * a * f), S(2 * a * f), S(4 * a * f + f), S(a * f)]),
             f"Kenar: {a} × {a} = {a * a} olduğundan {a} m. Çevre 4 × {a} = {4 * a} m. Ücret {4 * a} × {f} = {S(4 * a * f)} TL.")
def p_ici_yol(R):
    a, b, w = R.randint(10, 30), R.randint(8, 20), R.randint(1, 3)
    if a - 2 * w <= 0 or b - 2 * w <= 0: raise Atla()
    ic = (a - 2 * w) * (b - 2 * w); yol = a * b - ic
    return q(f"Boyutları {a} m ve {b} m olan dikdörtgen biçimindeki bir bahçenin kenarları boyunca içeride {w} m genişliğinde bir yürüyüş yolu yapılıyor. Yolun alanı kaç m²'dir?", str(yol), sec(R, yol, [ic, 2 * (a + b) * w, a * b, yol + 4 * w * w]),
             f"Bahçe {a} × {b} = {a * b} m². İçte kalan çim alan ({a} − {2 * w}) × ({b} − {2 * w}) = {a - 2 * w} × {b - 2 * w} = {ic} m². Yol {a * b} − {ic} = {yol} m².")
def p_cevre_alan_karar(R):
    d = R.choice([("Bir sınıfın tabanına parke döşemek", "Alan"), ("Bir masanın kenarına şerit yapıştırmak", "Çevre"), ("Bir futbol sahasına çim ekmek", "Alan"), ("Bir havuzun etrafına korkuluk yapmak", "Çevre"), ("Bir tablonun arkasını kâğıtla kaplamak", "Alan"), ("Bir pastanın kenarını kurdeleyle süslemek", "Çevre"), ("Bir bahçeye gübre serpmek", "Alan"), ("Bir arsanın sınırına duvar örmek", "Çevre")])
    return q(f"“{d[0]}” için hangisinin hesaplanması gerekir?", d[1], sec(R, d[1], ["Alan" if d[1] == "Çevre" else "Çevre", "Açı", "Kütle", "Sıcaklık"]),
             "Kenar boyunca uzanan işler (çit, şerit, kurdele, korkuluk) çevre; yüzeyi kaplayan işler (parke, çim, kâğıt, gübre) alan gerektirir.")

P_SABIT_C = [
 qs("Kenarları 8 cm ve 4 cm olan dikdörtgen ile kenarı 6 cm olan kare için hangisi doğrudur?", ["Çevreleri eşit, karenin alanı daha büyüktür.", "Alanları eşit, çevreleri farklıdır.", "Hem çevre hem alan eşittir.", "Dikdörtgenin alanı daha büyüktür."], 0,
    "Dikdörtgen: çevre 2 × (8 + 4) = 24 cm, alan 32 cm². Kare: çevre 4 × 6 = 24 cm, alan 36 cm². Çevreler eşit; karenin alanı 4 cm² daha büyüktür."),
]

K[3] = {
 'kolay': uret([p_cevre_alan_karar, p_tel, p_hali, p_cerceve, p_yol, p_boya, p_fayans], 15, tavan=3),
 'zor': uret([p_fayans, p_birlesik, p_kare_bahce, p_boya, p_tel, p_hali, p_cerceve, p_yol], 15),
 'cokzor': uret(P_SABIT_C + [p_birlesik_cevre, p_ici_yol, p_kare_bahce, p_birlesik, p_fayans, a_ayni_cevre, c_kare_kes], 15),
}

U = {
 'kolay': uret([c_dik, c_kare, c_ucgen, a_dik, a_kare, a_birim_kare, a_m2, p_cevre_alan_karar, p_tel, p_hali, c_yarim], 20),
 'zor': uret([c_dik_ters, c_kat, c_birim, a_ters, a_kare_ters, a_cevreden, a_dik_cevreden, p_fayans, p_birlesik, p_kare_bahce, p_boya], 20),
 'cokzor': uret([c_esit, c_kare_kes, a_karsilastir, a_iki_kat, a_ayni_cevre, p_birlesik_cevre, p_ici_yol, p_kare_bahce, a_dik_cevreden, c_birim], 20),
}
