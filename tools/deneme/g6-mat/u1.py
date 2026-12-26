# 6. sınıf Matematik · 1. ünite: Sayılar ve Nicelikler (1)
# K1 Çarpanlar ve katlar · K2 Bölünebilme · K3 Asal sayılar ve asal çarpanlar · K4 EBOB ve EKOK
K = {}
BIL = [12, 18, 20, 24, 28, 30, 32, 36, 40, 42, 44, 45, 48, 50, 54, 56, 60, 63, 64, 66, 70, 72, 75, 78, 80, 84, 88, 90, 96, 98, 100]

# ---------------- K1 Çarpanlar ve katlar ----------------
def k1_bolen_say(R):
    n = R.choice(BIL); d = len(bolen(n))
    return q(f"{ek(n, 'in')} kaç tane pozitif böleni (çarpanı) vardır?", str(d), sec(R, d, yakin(R, d, 4)), f"{ek(n, 'in')} bölenleri: {', '.join(map(str, bolen(n)))} → {d} tane.")
def k1_kat_hangi(R):
    k = R.randint(3, 13); x = k * R.randint(4, 15)
    yan = [x + j for j in range(-6, 7) if (x + j) % k and x + j > 0]
    return q(f"Aşağıdakilerden hangisi {ek(k, 'in')} katıdır?", str(x), sec(R, x, yan), f"{x} = {k} × {x // k} olduğu için {ek(k, 'in')} katıdır.")
def k1_carpan_degil(R):
    n = R.choice(BIL); b = bolen(n); d = R.choice([x for x in range(2, n) if n % x])
    return q(f"Aşağıdakilerden hangisi {ek(n, 'in')} çarpanı değildir?", str(d), sec(R, d, [x for x in b if x > 1]), f"{n} ÷ {d} tam bölünmez; diğerleri {ek(n, 'in')} bölenidir.")
def k1_cift(R):
    n = R.choice(BIL); a = R.choice([x for x in bolen(n) if 1 < x < n])
    return q(f"{n} sayısının çarpan çiftlerinden biri ({a}, ?) ise soru işareti yerine hangi sayı gelmelidir?", str(n // a), sec(R, n // a, yakin(R, n // a, 5) + [n - a]), f"{a} × {n // a} = {n}.")
def k1_aralik(R):
    k = R.randint(3, 12); a = R.randint(10, 60); b = a + R.randint(25, 80)
    c = b // k - a // k - (1 if b % k == 0 else 0)
    return q(f"{a} ile {b} arasında (bu sayılar hariç) {ek(k, 'in')} kaç katı vardır?", str(c), sec(R, c, yakin(R, c, 3)), f"{a} ile {b} arasındaki {ek(k, 'in')} katları {ek(k * (a // k + 1), 'den')} başlar; tek tek sayıldığında {c} tane bulunur.")
def k1_dikdortgen(R):
    n = R.choice(BIL); d = len(bolen(n)); c = (d + 1) // 2
    return q(f"{n} adet eş kare kart kullanılarak, kartların tamamı yan yana ve alt alta dizilerek birbirinden farklı kaç dikdörtgen oluşturulabilir? (3×4 ile 4×3 aynı kabul edilir.)", str(c), sec(R, c, [d, c + 1, c - 1, d - 1, c + 2]),
             f"Her çarpan çifti bir dikdörtgen verir: {', '.join(f'{x}×{n // x}' for x in bolen(n) if x * x <= n)} → {c} dikdörtgen.")
def k1_en_kucuk(R):
    k = R.randint(6, 19); bas = R.choice([2, 3])
    m = 10 ** (bas - 1); x = -(-m // k) * k
    return q(f"{ek(k, 'in')} katı olan {bas} basamaklı en küçük sayı kaçtır?", str(x), sec(R, x, [x + k, x - k if x - k > 0 else x + 2 * k, m, x + 1, x - 1]), f"{m} sayısından büyük ya da eşit ilk {k} katı {x} = {k} × {x // k}.")
def k1_en_buyuk(R):
    k = R.randint(6, 19); x = 99 // k * k
    return q(f"{ek(k, 'in')} katı olan iki basamaklı en büyük sayı kaçtır?", str(x), sec(R, x, [x - k, x + k, 99, 98, x + 1]), f"99 ÷ {k} = {99 // k}, kalan {99 % k}; 99 − {99 % k} = {x}.")
def k1_bolen_top(R):
    n = R.choice([12, 18, 20, 24, 28, 30, 36, 40, 42, 45, 48, 50]); t = sum(bolen(n))
    return q(f"{ek(n, 'in')} pozitif bölenlerinin toplamı kaçtır?", str(t), sec(R, t, yakin(R, t, 6, 2) + [t - n, t - 1]), f"{' + '.join(map(str, bolen(n)))} = {t}.")
def k1_tek_bolen(R):
    n = R.choice([12, 18, 20, 24, 28, 36, 40, 44, 45, 48, 50, 54, 60, 72, 90]); b = [x for x in bolen(n) if x % 2]
    return q(f"{ek(n, 'in')} pozitif bölenlerinden kaç tanesi tek sayıdır?", str(len(b)), sec(R, len(b), yakin(R, len(b), 3) + [len(bolen(n))]), f"Tek bölenler: {', '.join(map(str, b))} → {len(b)} tane.")
def k1_grup(R):
    k = R.randint(4, 9); a = R.randint(3, 8) * 10; b = a + 10
    xs = [x for x in range(a + 1, b) if x % k == 0]
    if len(xs) != 1: raise Atla
    x = xs[0]
    return q(f"Bir sınıftaki öğrenciler {ek(k, 'er')}li gruplara ayrıldığında hiç öğrenci artmıyor. Sınıf mevcudu {a} ile {b} arasında ise sınıfta kaç öğrenci vardır?", str(x), sec(R, x, [x + 1, x - 1, x + 2, x - 2, a + 5]), f"{a} ile {b} arasındaki tek {k} katı {x} = {k} × {x // k}.")
K1_K = L([("Her sayının en küçük pozitif böleni kaçtır?", "1", ["0", "2", "Sayının kendisi"], "1 her sayıyı tam böler."),
          ("Bir sayının katları için hangisi doğrudur?", "Sonsuz tanedir.", ["En çok 10 tanedir.", "Sayıdan küçüktür.", "Hepsi tek sayıdır."], "Katlar sayıyı 1, 2, 3, … ile çarparak bulunur ve sonsuzdur."),
          ("0 sayısı hangi sayıların katıdır?", "Bütün sayıların", ["Hiçbir sayının", "Yalnızca 1'in", "Yalnızca çift sayıların"], "Her sayı × 0 = 0 olduğundan 0 her sayının katıdır.")])
K1_C = L([("Pozitif bölen sayısı tek olan sayılar hangileridir?", "Tam kare sayılar (4, 9, 16…)", ["Asal sayılar", "Çift sayılar", "Tek sayılar"], "Tam karelerde bir çarpan kendisiyle eşleşir (ör. 6 × 6), bu yüzden bölen sayısı tektir.")])
K[1] = {
 'kolay': uret(K1_K + [k1_kat_hangi, k1_carpan_degil, k1_cift, k1_bolen_say], 15, tavan=4),
 'zor': uret([k1_bolen_say, k1_aralik, k1_en_kucuk, k1_en_buyuk, k1_dikdortgen, k1_carpan_degil], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_bolen_top, k1_tek_bolen, k1_grup, k1_dikdortgen, k1_aralik], 15, tavan=4),
}

# ---------------- K2 Bölünebilme ----------------
BK = {2: "son basamağı çift (0, 2, 4, 6, 8) olan", 3: "rakamları toplamı 3'ün katı olan", 4: "son iki basamağı 4'ün katı (ya da 00) olan", 5: "son basamağı 0 ya da 5 olan",
      6: "hem 2'ye hem 3'e bölünebilen", 9: "rakamları toplamı 9'un katı olan", 10: "son basamağı 0 olan"}
def rt(n): return sum(map(int, str(n)))
def k2_hangi(R):
    d = R.choice(list(BK)); x = d * R.randint(120, 1100)
    yan = [x + j for j in range(-9, 10) if (x + j) % d]
    return q(f"Aşağıdaki sayılardan hangisi {ek(d, 'e')} tam bölünür?", sayi(x), sec(R, sayi(x), [sayi(y) for y in yan]), f"{d} ile bölünebilme: {BK[d]} sayılar. {sayi(x)} bu kurala uyar.")
def k2_degil(R):
    d = R.choice([3, 4, 6, 9]); x = R.randint(1000, 9999)
    if x % d == 0: raise Atla
    ys = [y for y in range(x - 40, x + 40) if y % d == 0]
    return q(f"Aşağıdaki sayılardan hangisi {ek(d, 'e')} tam bölünemez?", sayi(x), sec(R, sayi(x), [sayi(y) for y in ys]), f"{d} ile bölünebilme: {BK[d]} sayılar. {sayi(x)} bu kurala uymaz.")
def k2_rakam(R):
    d = R.choice([3, 9]); a, b, c = R.randint(1, 9), R.randint(0, 9), R.randint(0, 9)
    vs = [A for A in range(10) if (a + b + c + A) % d == 0]
    t = sum(vs)
    return q(f"Dört basamaklı {a}{b}A{c} sayısı {ek(d, 'e')} tam bölünebiliyorsa A'nın alabileceği değerlerin toplamı kaçtır?", str(t), sec(R, t, yakin(R, t, 6, 3) + [len(vs)]),
             f"Rakamlar toplamı {a + b + c} + A, {ek(d, 'in')} katı olmalı: A ∈ {{{', '.join(map(str, vs))}}}, toplam {t}.")
def k2_kac_deger(R):
    d = R.choice([3, 4, 6, 9]); a, b = R.randint(1, 9), R.randint(0, 9)
    vs = [A for A in range(10) if int(f"{a}{b}{A}") % d == 0]
    return q(f"Üç basamaklı {a}{b}A sayısı {ek(d, 'e')} tam bölünebiliyorsa A yerine kaç farklı rakam yazılabilir?", str(len(vs)), sec(R, len(vs), [0, 1, 2, 3, 4, 5]),
             f"Denenince A ∈ {{{', '.join(map(str, vs))}}} → {len(vs)} rakam." if vs else "Hiçbir rakam uymaz.")
def k2_kalan(R):
    d = R.choice([3, 5, 9, 10, 4]); x = R.randint(1000, 99999); k = x % d
    return q(f"{sayi(x)} sayısının {ek(d, 'e')} bölümünden kalan kaçtır?", str(k), sec(R, k, [0, 1, 2, 3, 4, 5, 6, 7, 8]),
             {3: f"Rakamlar toplamı {rt(x)}; {rt(x)} ÷ 3 → kalan {k}.", 9: f"Rakamlar toplamı {rt(x)}; {rt(x)} ÷ 9 → kalan {k}.", 5: f"Son basamak {x % 10}; 5'e bölümünden kalan {k}.", 10: f"Son basamak {k}.", 4: f"Son iki basamak {x % 100}; 4'e bölümünden kalan {k}."}[d])
def k2_iki(R):
    a, b = R.randint(1, 9), R.randint(0, 9); d1, d2 = R.choice([(2, 3), (3, 5), (2, 9), (5, 9), (4, 3)])
    vs = [A for A in range(10) if int(f"{a}{b}{A}") % (d1 * d2) == 0]
    if not vs: raise Atla
    t = sum(vs)
    return q(f"Üç basamaklı {a}{b}A sayısı hem {ek(d1, 'e')} hem {ek(d2, 'e')} tam bölünebiliyorsa A'nın alabileceği değerlerin toplamı kaçtır?", str(t), sec(R, t, yakin(R, t, 6) + [t + 10]),
             f"Sayı {ek(d1 * d2, 'in')} katı olmalı: A ∈ {{{', '.join(map(str, vs))}}} → toplam {t}.")
def k2_en_kucuk(R):
    d = R.choice([3, 4, 6, 9]); x = -(-1000 // d) * d
    a = R.randint(1, 8) * 1000 + R.randint(0, 999); y = -(-a // d) * d
    return q(f"{sayi(a)} sayısına en az kaç eklenirse {ek(d, 'e')} tam bölünebilen bir sayı elde edilir?", str(y - a), sec(R, y - a, [0, 1, 2, 3, 4, 5, 6, 7, 8]) if y != a else None,
             f"{ek(a, 'den')} büyük ya da eşit ilk {d} katı {sayi(y)}; fark {y - a}.") if y != a else (_ for _ in ()).throw(Atla)
def k2_iki_bilinmeyen(R):
    a = R.randint(1, 9)
    vs = [(A, B) for A in range(10) for B in range(10) if int(f"{a}{A}{B}") % 10 == 0 and int(f"{a}{A}{B}") % 9 == 0]
    if not vs: raise Atla
    A, B = vs[0]
    return q(f"Üç basamaklı {a}AB sayısı hem 9'a hem 10'a tam bölünebiliyorsa A kaçtır?", str(A), sec(R, A, list(range(10))), f"10'a bölünmesi için B = 0; {a} + A + 0 sayısı 9'un katı olmalı → A = {A}.")
K2_K = L([("Son basamağı 0 olan bir sayı aşağıdakilerden hangisine kesinlikle tam bölünür?", "Hem 2'ye hem 5'e", ["Yalnızca 3'e", "9'a", "4'e"], "Son basamağı 0 olan sayı 10'a, dolayısıyla 2 ve 5'e bölünür."),
          ("3 ile bölünebilme kuralı hangisidir?", "Rakamları toplamı 3'ün katı olmalı", ["Son basamağı 3 olmalı", "Son iki basamağı 3'ün katı olmalı", "Sayı tek olmalı"], "Rakamlar toplamına bakılır.")])
K2_C = L([("9 ile tam bölünebilen bir sayı için hangisi kesinlikle doğrudur?", "3 ile de tam bölünür.", ["6 ile de tam bölünür.", "Çift sayıdır.", "5 ile de tam bölünür."], "9 = 3 × 3 olduğundan 9'un katları 3'ün de katıdır."),
          ("6 ile tam bölünebilen bir sayı için hangisi her zaman doğru değildir?", "12 ile tam bölünür.", ["2 ile tam bölünür.", "3 ile tam bölünür.", "Çift sayıdır."], "Örneğin 18, 6'ya bölünür ama 12'ye bölünmez.")])
K[2] = {
 'kolay': uret(K2_K + [k2_hangi, k2_degil, k2_kalan], 15, tavan=5),
 'zor': uret([k2_rakam, k2_kac_deger, k2_kalan, k2_en_kucuk, k2_hangi, k2_degil], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_iki, k2_iki_bilinmeyen, k2_rakam, k2_en_kucuk, k2_kac_deger], 15, tavan=4),
}

# ---------------- K3 Asal sayılar ----------------
def k3_asal_hangi(R):
    p = R.choice([x for x in range(11, 98) if asal(x)])
    yan = [x for x in range(p - 12, p + 12) if x > 3 and not asal(x) and x % 2]
    return q("Aşağıdakilerden hangisi asal sayıdır?", str(p), sec(R, p, yan), f"{p} yalnızca 1'e ve kendisine bölünür. Diğer şıklar başka sayılara da bölünür.")
def k3_asal_degil(R):
    c = R.choice([x for x in range(15, 99, 2) if not asal(x) and x % 5])
    yan = [x for x in range(c - 20, c + 20) if asal(x) and x > 10]
    f = [d for d in range(3, c) if c % d == 0][0]
    return q("Aşağıdakilerden hangisi asal sayı değildir?", str(c), sec(R, c, yan), f"{c} = {f} × {c // f} olduğu için asal değildir.")
def k3_kac_asal(R):
    a = R.randint(1, 6) * 10; b = a + R.choice([10, 20, 30])
    ps = [x for x in range(a + 1, b) if asal(x)]
    return q(f"{a} ile {b} arasında kaç asal sayı vardır?", str(len(ps)), sec(R, len(ps), yakin(R, len(ps), 3) + [0]), f"Asal sayılar: {', '.join(map(str, ps))} → {len(ps)} tane.")
def k3_yaz(R):
    n = R.choice([x for x in range(24, 361) if len(carpan(x)) >= 2 and max(carpan(x).values()) >= 2]); c = carpan(n)
    yan = []
    for p in list(c):
        d = dict(c); d[p] += 1; yan.append(cstr(d)); d = dict(c); d[p] = max(1, d[p] - 1) if d[p] > 1 else 2; yan.append(cstr(d))
    yan.append(' · '.join(f"{p}{'²' if e > 1 else ''}" for p, e in sorted({p + (1 if p == 2 else 0): e for p, e in c.items()}.items())))
    return q(f"{n} sayısının asal çarpanlarına ayrılmış biçimi hangisidir?", cstr(c), sec(R, cstr(c), [y for y in yan if y != cstr(c)]), f"{n} = {cstr(c)}.")
def k3_ters(R):
    n = R.choice([x for x in range(24, 361) if len(carpan(x)) >= 2]); c = carpan(n)
    return q(f"Asal çarpanlarına ayrılmış biçimi {cstr(c)} olan sayı kaçtır?", str(n), sec(R, n, yakin(R, n, 5, 2) + [n * 2, n // 2]), f"Çarpım yapılır: {cstr(c)} = {n}.")
def k3_fark_top(R):
    n = R.choice([x for x in range(30, 400) if len(carpan(x)) >= 2]); c = carpan(n); t = sum(c)
    return q(f"{ek(n, 'in')} farklı asal çarpanlarının toplamı kaçtır?", str(t), sec(R, t, yakin(R, t, 5) + [sum(p * e for p, e in c.items())]), f"{n} = {cstr(c)}; farklı asal çarpanlar {', '.join(map(str, sorted(c)))} → toplam {t}.")
def k3_en_buyuk(R):
    n = R.choice([x for x in range(30, 500) if len(carpan(x)) >= 2]); c = carpan(n); m = max(c)
    return q(f"{ek(n, 'in')} en büyük asal çarpanı kaçtır?", str(m), sec(R, m, [p for p in range(2, 50) if asal(p) and p != m] + [n // m]), f"{n} = {cstr(c)} → en büyük asal çarpan {m}.")
def k3_kac_carpan(R):
    n = R.choice([x for x in range(30, 1000) if len(carpan(x)) >= 2]); c = carpan(n)
    return q(f"{ek(n, 'in')} kaç farklı asal çarpanı vardır?", str(len(c)), sec(R, len(c), [1, 2, 3, 4, 5, len(c) + 1]), f"{n} = {cstr(c)} → {len(c)} farklı asal çarpan.")
def k3_iki_asal(R):
    t = R.choice(range(20, 61, 2))
    cs = [(p, t - p) for p in range(2, t // 2 + 1) if asal(p) and asal(t - p)]
    return q(f"Toplamı {t} olan iki asal sayının çarpımı en çok kaç olabilir?", str(cs[-1][0] * cs[-1][1]), sec(R, cs[-1][0] * cs[-1][1], [a * b for a, b in cs[:-1]] + [(t // 2) ** 2, cs[-1][0] * cs[-1][1] + 2, cs[-1][0] * cs[-1][1] - 4]),
             f"Toplamı {t} olan asal çiftler: {', '.join(f'{a}+{b}' for a, b in cs)}. Sayılar birbirine ne kadar yakınsa çarpım o kadar büyük: {cs[-1][0]} × {cs[-1][1]} = {cs[-1][0] * cs[-1][1]}.")
K3_K = L([("Tek çift asal sayı hangisidir?", "2", ["4", "0", "1"], "2 dışındaki bütün çift sayılar 2'ye de bölündüğü için asal değildir."),
          ("1 neden asal sayı değildir?", "Yalnızca bir pozitif böleni vardır.", ["Çift sayıdır.", "Tek sayıdır.", "En küçük sayıdır."], "Asal sayının tam olarak iki pozitif böleni olmalıdır; 1'in tek böleni vardır."),
          ("En küçük asal sayı kaçtır?", "2", ["1", "3", "0"], "2, asal sayıların en küçüğüdür.")])
K3_C = L([("İki asal sayının toplamı tek sayı ise bu sayılardan biri kesinlikle kaçtır?", "2", ["3", "5", "1"], "İki tek sayının toplamı çifttir; toplamın tek olması için biri 2 olmalıdır."),
          ("İki basamaklı en büyük asal sayı kaçtır?", "97", ["99", "91", "93"], "99 = 9·11, 91 = 7·13, 93 = 3·31; 97 asaldır.")])
K[3] = {
 'kolay': uret(K3_K + [k3_asal_hangi, k3_asal_degil, k3_ters, k3_kac_carpan], 15, tavan=4),
 'zor': uret([k3_yaz, k3_kac_asal, k3_fark_top, k3_en_buyuk, k3_asal_degil, k3_ters], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_iki_asal, k3_yaz, k3_fark_top, k3_kac_asal, k3_en_buyuk], 15, tavan=4),
}

# ---------------- K4 EBOB - EKOK ----------------
def ikili(R, lo=6, hi=90):
    while True:
        a, b = R.randint(lo, hi), R.randint(lo, hi)
        if a != b and gcd(a, b) > 1: return a, b
def k4_ebob(R):
    a, b = ikili(R); g = gcd(a, b)
    return q(f"{a} ve {b} sayılarının en büyük ortak böleni (EBOB) kaçtır?", str(g), sec(R, g, bolen(a) + bolen(b) + [ekok(a, b)]), f"Ortak bölenlerin en büyüğü: EBOB({a}, {b}) = {g}.")
def k4_ekok(R):
    a, b = ikili(R, 4, 30); e = ekok(a, b)
    return q(f"{a} ve {b} sayılarının en küçük ortak katı (EKOK) kaçtır?", str(e), sec(R, e, [a * b, e * 2, e // 2 if e % 2 == 0 else e + a, gcd(a, b), e + a, e - b]), f"Ortak katların en küçüğü: EKOK({a}, {b}) = {e}.")
def k4_ip(R):
    a, b = ikili(R, 12, 120); g = gcd(a, b); n = a // g + b // g
    return q(f"{a} m ve {b} m uzunluğundaki iki ip, artık kalmayacak biçimde birbirine eşit ve olabildiğince uzun parçalara bölünecektir. Toplam kaç parça elde edilir?", str(n), sec(R, n, yakin(R, n, 5) + [g]),
             f"Parça boyu EBOB({a}, {b}) = {g} m. Parça sayısı {a}÷{g} + {b}÷{g} = {n}.")
def k4_otobus(R):
    a, b = ikili(R, 6, 40); e = ekok(a, b)
    if e > 300: raise Atla
    h = R.choice(range(6 * 60, 10 * 60, 15))
    return q(f"Bir duraktan A otobüsü {a} dakikada bir, B otobüsü {b} dakikada bir kalkıyor. Saat {saat(h)} olduğunda iki otobüs birlikte kalktı. Bundan sonra ilk kez saat kaçta yine birlikte kalkarlar?", saat(h + e),
             sec(R, saat(h + e), [saat(h + a * b), saat(h + e + a), saat(h + e - b), saat(h + gcd(a, b)), saat(h + 2 * e)]), f"EKOK({a}, {b}) = {e} dakika sonra: {saat(h)} + {e} dk = {saat(h + e)}.")
def k4_paket(R):
    a, b = ikili(R, 12, 90); g = gcd(a, b)
    return q(f"{a} elma ve {b} armut, hiç meyve artmayacak ve meyveler karıştırılmayacak biçimde, her pakette eşit sayıda meyve olacak şekilde paketlenecektir. En az kaç paket gerekir?", str(a // g + b // g),
             sec(R, a // g + b // g, yakin(R, a // g + b // g, 5) + [g]), f"Paketteki meyve sayısı EBOB({a}, {b}) = {g}. Paket sayısı {a // g} + {b // g} = {a // g + b // g}.")
def k4_karo(R):
    g = R.randint(2, 9); a, b = g * R.randint(2, 9), g * R.randint(2, 9)
    if a == b or gcd(a, b) != g: raise Atla
    n = (a // g) * (b // g)
    return q(f"Boyutları {a} cm ve {b} cm olan dikdörtgen biçimindeki bir duvar, kesilmeden ve boşluk kalmadan birbirine eş, olabildiğince büyük kare fayanslarla kaplanacaktır. En az kaç fayans gerekir?", str(n), sec(R, n, yakin(R, n, 6) + [a // g + b // g, a * b]),
             f"Kare kenarı EBOB({a}, {b}) = {g} cm. Fayans sayısı ({a}÷{g}) × ({b}÷{g}) = {a // g} × {b // g} = {n}.")
def k4_kalan(R):
    a, b = ikili(R, 4, 15); r = R.randint(1, min(a, b) - 1); e = ekok(a, b) + r
    return q(f"{ek(a, 'e')} de {ek(b, 'e')} de bölündüğünde {r} kalanını veren en küçük pozitif sayı kaçtır? (1'den büyük)", str(e), sec(R, e, [e - r, e + r, a * b + r, e + 1, e - 1]), f"EKOK({a}, {b}) = {e - r}; {r} kalanı için {e - r} + {r} = {e}.")
def k4_carpim(R):
    a, b = ikili(R, 6, 60); g, e = gcd(a, b), ekok(a, b)
    return q(f"İki sayının çarpımı {a * b} ve en büyük ortak böleni {g} ise en küçük ortak katı kaçtır?", str(e), sec(R, e, [a * b // 2, e * 2, e + g, a * b - g, e // 2 if e % 2 == 0 else e + 2]), f"EBOB × EKOK = sayıların çarpımı → EKOK = {a * b} ÷ {g} = {e}.")
def k4_kare(R):
    a, b = ikili(R, 4, 20); e = ekok(a, b); n = (e // a) * (e // b)
    if n > 200: raise Atla
    return q(f"Kenarları {a} cm ve {b} cm olan eş dikdörtgen kartonlar aynı yönde yan yana ve alt alta dizilerek en küçük kare oluşturulacaktır. Kaç karton gerekir?", str(n), sec(R, n, yakin(R, n, 6) + [e, e // a + e // b]),
             f"Kare kenarı EKOK({a}, {b}) = {e} cm. Karton sayısı ({e}÷{a}) × ({e}÷{b}) = {n}.")
K4_K = L([("İki sayının ortak bölenlerinin en büyüğüne ne ad verilir?", "EBOB", ["EKOK", "Asal çarpan", "Kat"], "En Büyük Ortak Bölen."),
          ("Aralarında asal iki sayının EBOB'u kaçtır?", "1", ["0", "Sayıların çarpımı", "Küçük olan sayı"], "Aralarında asal sayıların 1'den başka ortak böleni yoktur.")])
K4_C = L([("Biri diğerinin katı olan iki sayının EKOK'u hangisidir?", "Büyük olan sayı", ["Küçük olan sayı", "Sayıların çarpımı", "1"], "Örneğin EKOK(6, 18) = 18."),
          ("Aralarında asal iki sayının EKOK'u nasıl bulunur?", "İki sayı çarpılır.", ["Büyük sayı alınır.", "Sayılar toplanır.", "Küçük sayı alınır."], "Ortak çarpan olmadığından EKOK = çarpım.")])
K[4] = {
 'kolay': uret(K4_K + [k4_ebob, k4_ekok, k4_otobus], 15, tavan=5),
 'zor': uret([k4_ip, k4_paket, k4_otobus, k4_ebob, k4_ekok, k4_karo], 15, tavan=3),
 'cokzor': uret(K4_C + [k4_karo, k4_kalan, k4_carpim, k4_kare, k4_ip, k4_paket], 15, tavan=3),
}

U = {
 'kolay': uret([k1_kat_hangi, k1_cift, k1_bolen_say, k2_hangi, k2_kalan, k3_asal_hangi, k3_ters, k3_kac_carpan, k4_ebob, k4_ekok], 20, tavan=2),
 'zor': uret([k1_aralik, k1_en_kucuk, k1_dikdortgen, k2_rakam, k2_kac_deger, k2_en_kucuk, k3_yaz, k3_kac_asal, k3_fark_top, k4_ip, k4_paket, k4_otobus], 20, tavan=2),
 'cokzor': uret([k1_bolen_top, k1_tek_bolen, k1_grup, k2_iki, k2_iki_bilinmeyen, k3_iki_asal, k3_en_buyuk, k4_karo, k4_kalan, k4_carpim, k4_kare], 20, tavan=2),
}
