# 8. sınıf Matematik · 1. ünite: Çarpanlar ve Katlar
K = {}
SAY = [n for n in range(12, 400) if not asal(n) and len(carpan(n)) >= 2]
def bs(n):
    r = 1
    for e in carpan(n).values(): r *= e + 1
    return r
# ---------------- K1 Çarpanlar ve asal çarpanlar ----------------
def c_bolen(R):
    n = R.choice([x for x in SAY if x < 100]); b = bolen(n)
    return q(f"{n} sayısının pozitif bölenleri aşağıdakilerden hangisinde doğru verilmiştir?", ", ".join(map(str, b)),
             sec(R, ", ".join(map(str, b)), [", ".join(map(str, b[:-1])), ", ".join(map(str, b[1:])), ", ".join(map(str, [x for x in b if x != b[len(b) // 2]])), ", ".join(map(str, b + [n * 2]))]),
             f"{n}'i kalansız bölen sayılar: {', '.join(map(str, b))}.") if len(b) > 3 else (_ for _ in ()).throw(Atla())
def c_asal(R):
    n = R.choice(SAY); ap = sorted(carpan(n))
    yan = [", ".join(map(str, x)) for x in [ap + [1], [p for p in bolen(n) if 1 < p < n][:len(ap)], ap[:-1] if len(ap) > 1 else [n], [p * 2 for p in ap]]]
    return q(f"{n} sayısının asal çarpanları hangileridir?", ", ".join(map(str, ap)), sec(R, ", ".join(map(str, ap)), yan), f"{n} = {cstr(carpan(n))}; asal çarpanlar: {', '.join(map(str, ap))}.")
def c_gos(R):
    n = R.choice([x for x in SAY if max(carpan(x).values()) > 1]); c = carpan(n)
    yan = []
    for p in list(c):
        d = dict(c); d[p] += 1; yan.append(cstr(d))
        if d[p] > 2: d[p] -= 2; yan.append(cstr(d))
    yan.append(' · '.join(str(p) for p in sorted(c)))
    return q(f"{n} sayısının asal çarpanlarına ayrılmış (üslü) gösterimi hangisidir?", cstr(c), sec(R, cstr(c), yan), f"{n} = {cstr(c)}.")
def c_say(R):
    n = R.choice([x for x in SAY if x > 30]); v = bs(n)
    return q(f"{n} sayısının kaç tane pozitif böleni vardır?", str(v), sec(R, str(v), yakin(R, v, 4)), f"{n} = {cstr(carpan(n))}; bölen sayısı = " + " · ".join(f"({e}+1)" for e in carpan(n).values()) + f" = {v}.")
def c_say2(R):
    ps = R.sample([2, 3, 5, 7], 2); es = [R.randint(1, 4), R.randint(1, 3)]; n = ps[0] ** es[0] * ps[1] ** es[1]; v = (es[0] + 1) * (es[1] + 1)
    g = f"{ps[0]}<sup>{es[0]}</sup> · {ps[1]}<sup>{es[1]}</sup>"
    return q(f"A = {g} olduğuna göre A sayısının pozitif bölen sayısı kaçtır?", str(v), sec(R, str(v), [str(es[0] * es[1]), str(es[0] + es[1]), str(v + 1), str(v - 1), str(es[0] + es[1] + 2)]), f"Üsleri birer artırıp çarparız: ({es[0]}+1)·({es[1]}+1) = {v}.")
def c_enb(R):
    n = R.choice(SAY); p = max(carpan(n)); s_ = sum(carpan(n))
    tip = R.choice(['en büyük', 'toplamı'])
    if tip == 'en büyük':
        return q(f"{n} sayısının en büyük asal çarpanı kaçtır?", str(p), sec(R, str(p), [str(x) for x in bolen(n) if x != p][1:] + [str(n)]), f"{n} = {cstr(carpan(n))}.")
    return q(f"{n} sayısının farklı asal çarpanlarının toplamı kaçtır?", str(s_), sec(R, str(s_), yakin(R, s_, 5)), f"{n} = {cstr(carpan(n))}; {' + '.join(map(str, sorted(carpan(n))))} = {s_}.")
def c_dik(R):
    n = R.choice([x for x in range(12, 100) if len(bolen(x)) >= 6]); v = len(bolen(n))
    v2 = (v + 1) // 2
    return q(f"Alanı {n} cm² olan ve kenar uzunlukları cm cinsinden doğal sayı olan kaç farklı dikdörtgen çizilebilir? (a × b ile b × a aynı sayılır.)", str(v2), sec(R, str(v2), yakin(R, v2, 3) + [str(v)]), f"{n}'in bölen çiftleri: " + ", ".join(f"{a}×{n // a}" for a in bolen(n) if a * a <= n) + f" → {v2} dikdörtgen.")
def c_eksik(R):
    ps = R.sample([2, 3, 5, 7], 3); a, b, c = ps; n = a * a * b * c
    return q(f"Bir sayının asal çarpanlarına ayrılmış biçimi {a}<sup>2</sup> · {b} · □ şeklindedir. Sayı {n} olduğuna göre □ yerine hangi sayı gelmelidir?", str(c), sec(R, str(c), [str(x) for x in [2, 3, 5, 7, 11, c * c, a * b] if x != c]), f"{n} ÷ ({a * a}·{b}) = {c}.")
NE1 = [("1 asal sayı değildir.", True, ""), ("2 en küçük ve tek çift asal sayıdır.", True, ""), ("Her doğal sayının en az iki pozitif böleni vardır.", False, "1'in yalnızca bir böleni vardır"),
       ("Asal sayıların yalnızca iki pozitif böleni vardır.", True, ""), ("Bir sayının asal çarpanlarına ayrılışı tektir (sıralama hariç).", True, ""), ("Tüm tek sayılar asaldır.", False, "9, 15 gibi tek sayılar asal değildir"),
       ("Bir sayının en küçük pozitif böleni 1'dir.", True, ""), ("Asal sayılar sonsuz çoklukta değildir.", False, "sonsuz çokluktadır"), ("Bir sayı kendisinin bir böleni ve bir katıdır.", True, ""),
       ("12 sayısının pozitif bölen sayısı 5'tir.", False, "6'dır: 1, 2, 3, 4, 6, 12"), ("Asal çarpan gösteriminde 1 de yazılır.", False, "1 asal değildir, yazılmaz")]
KK1 = L([("Aşağıdakilerden hangisi asal sayıdır?", "29", ["27", "33", "39"], "29'un yalnızca 1 ve kendisi bölenidir.")])
KC1 = L([("A = 2<sup>a</sup> · 3<sup>2</sup> sayısının pozitif bölen sayısı 15 olduğuna göre a kaçtır?", "4", ["3", "5", "2"], "(a + 1)·(2 + 1) = 15 → a + 1 = 5 → a = 4."),
         ("Üç basamaklı en küçük asal sayı hangisidir?", "101", ["100", "103", "111"], "100 çift; 101'in 1 ve kendisinden başka böleni yoktur.")])
K[1] = {
 'kolay': uret(KK1 + [c_bolen, c_asal, c_enb, dogru_s(NE1, DS("Çarpanlar ve asal sayılar"))], 15, tavan=5),
 'zor': uret([c_gos, c_say, c_dik, c_enb, c_say2, dogru_s(NE1, YS("Çarpanlar ve asal sayılar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(KC1 + [c_say2, c_eksik, c_dik, c_say, oncul_s(NE1, 4)], 15, tavan=4),
}

# ---------------- K2 EBOB, EKOK ----------------
def e_ebob(R):
    g = R.randint(2, 15); a, b = R.sample(range(2, 13), 2)
    if gcd(a, b) != 1: raise Atla
    A, B = g * a, g * b; tip = R.choice(['EBOB', 'EKOK'])
    v = g if tip == 'EBOB' else A * B // g
    return q(f"{A} ve {B} sayılarının {tip}'u kaçtır?", str(v), sec(R, str(v), [str(x) for x in [g, A * B // g, A * B, g * 2, A, B, g * a] if x != v]), f"{A} = {cstr(carpan(A))}, {B} = {cstr(carpan(B))} → EBOB = {g}, EKOK = {A * B // g}.")
def e_aa(R):
    ad = R.sample(range(6, 40), 8); ad = [(x, y) for x, y in zip(ad[::2], ad[1::2])]
    ok = [p for p in ad if gcd(*p) == 1]; no = [p for p in ad if gcd(*p) != 1]
    if not ok or len(no) < 3:
        raise Atla
    a = R.choice(ok); y = R.sample(no, 3)
    return q("Aşağıdaki sayı çiftlerinden hangisi aralarında asaldır?", f"{a[0]} ve {a[1]}", [f"{x} ve {z}" for x, z in y], f"{a[0]} ile {a[1]}'in 1'den başka ortak böleni yoktur; öteki çiftlerin ortak bölenleri vardır.")
def e_fayans(R):
    g = R.choice([10, 12, 15, 20, 25, 30, 40, 50]); a, b = R.sample(range(2, 9), 2)
    if gcd(a, b) != 1: raise Atla
    A, B = g * a, g * b; tip = R.choice(['kenar', 'adet'])
    if tip == 'kenar':
        return q(f"Kenar uzunlukları {A} cm ve {B} cm olan dikdörtgen biçimindeki bir duvar, hiç boşluk kalmadan eş kare fayanslarla kaplanacaktır. Kullanılabilecek en büyük fayansın bir kenarı kaç cm'dir?", str(g), sec(R, str(g), [str(g // 2) if g % 2 == 0 else str(g + 5), str(2 * g), str(A * B // g), str(g + 10)]), f"En büyük kare için EBOB({A}, {B}) = {g} cm.")
    return q(f"Kenarları {A} cm ve {B} cm olan dikdörtgen bir alan, en büyük eş kare fayanslarla kaplanırsa kaç fayans gerekir?", str(a * b), sec(R, str(a * b), [str(a + b), str(a * b * 2), str(g), str(a * b + 1)]), f"Kare kenarı EBOB = {g}; ({A} ÷ {g})·({B} ÷ {g}) = {a}·{b} = {a * b}.")
def e_zil(R):
    a, b = R.sample([6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30], 2); k = a * b // gcd(a, b); h = R.randint(8, 10)
    if k > 180: raise Atla
    son = saat(h * 60 + k)
    return q(f"İki otobüs aynı duraktan sırasıyla {a} dakikada ve {b} dakikada bir kalkmaktadır. İki otobüs saat {h:02d}.00'da birlikte kalktıktan sonra ilk kez saat kaçta yine birlikte kalkar?", son, sec(R, son, [saat(h * 60 + x) for x in [a * b, a + b, gcd(a, b), k * 2, k // 2]]), f"EKOK({a}, {b}) = {k} dakika sonra: {son}.")
def e_carp(R):
    g = R.randint(2, 12); a, b = R.sample(range(2, 10), 2)
    if gcd(a, b) != 1: raise Atla
    A, B = g * a, g * b; ek_ = A * B // g
    return q(f"İki doğal sayının EBOB'u {g}, EKOK'u {ek_}'dir. Sayılardan biri {A} ise diğeri kaçtır?", str(B), sec(R, str(B), [str(ek_ // A), str(g * a * b), str(B + g), str(A)]), f"A · B = EBOB · EKOK → B = {g}·{ek_} ÷ {A} = {B}.")
def e_kalan(R):
    a, b = R.sample([4, 5, 6, 8, 9, 10, 12], 2); k = a * b // gcd(a, b); r = R.randint(1, min(a, b) - 1)
    v = k + r
    return q(f"Bir sınıftaki öğrenciler {a}'erli ya da {b}'erli gruplara ayrıldığında her seferinde {r} öğrenci artıyor. Sınıfta en az kaç öğrenci vardır? (Öğrenci sayısı {r}'den büyüktür.)", str(v), sec(R, str(v), [str(k), str(k - r), str(a * b + r), str(v + k)]), f"EKOK({a}, {b}) = {k}; en az {k} + {r} = {v} öğrenci.")
def e_ip(R):
    g = R.choice([3, 4, 5, 6, 8, 10, 12]); xs = R.sample(range(2, 10), 3)
    if gcd(gcd(xs[0], xs[1]), xs[2]) != 1: raise Atla
    L_ = [g * x for x in xs]; n = sum(xs)
    return q(f"Uzunlukları {L_[0]} cm, {L_[1]} cm ve {L_[2]} cm olan üç tel, hiç artmayacak biçimde eşit uzunlukta en büyük parçalara ayrılıyor. Toplam kaç parça elde edilir?", str(n), sec(R, str(n), [str(g), str(n + 1), str(n * 2), str(sum(L_) // 2)]), f"Parça boyu EBOB = {g} cm; {L_[0] // g} + {L_[1] // g} + {L_[2] // g} = {n} parça.")
NE2 = [("Aralarında asal iki sayının EBOB'u 1'dir.", True, ""), ("İki sayının çarpımı EBOB ile EKOK'un çarpımına eşittir.", True, ""), ("EKOK, sayıların her birinden küçüktür.", False, "en büyük sayıdan küçük olamaz"),
       ("EBOB, sayıların her birinden büyük olabilir.", False, "en küçük sayıdan büyük olamaz"), ("Ardışık iki doğal sayı aralarında asaldır.", True, ""), ("Aralarında asal sayıların ikisi de asal olmak zorundadır.", False, "8 ve 9 asal değildir ama aralarında asaldır"),
       ("Bir sayı diğerinin katıysa EKOK büyük olan sayıdır.", True, ""), ("Eş kare fayans problemleri EBOB ile çözülür.", True, ""), ("İki çift sayı aralarında asal olabilir.", False, "ikisi de 2'ye bölünür"),
       ("Birlikte tekrar etme (zil, otobüs) problemleri EKOK ile çözülür.", True, ""), ("EBOB(a, b) her zaman EKOK(a, b)'yi tam böler.", True, "")]
KK2 = L([("8 ve 12 sayılarının EBOB'u kaçtır?", "4", ["2", "24", "8"], "Ortak bölenler 1, 2, 4 → EBOB = 4.")])
KC2 = L([("a ve b aralarında asal iki doğal sayıdır. EKOK(a, b) = 36 ve a < b olduğuna göre a + b toplamı en çok kaçtır?", "37", ["13", "20", "15"], "a · b = 36 ve EBOB 1: (1, 36), (4, 9). En büyük toplam 1 + 36 = 37.")])
K[2] = {
 'kolay': uret(KK2 + [e_ebob, e_aa, e_fayans, dogru_s(NE2, DS("EBOB ve EKOK"))], 15, tavan=5),
 'zor': uret([e_zil, e_fayans, e_carp, e_kalan, e_ebob, dogru_s(NE2, YS("EBOB ve EKOK"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(KC2 + [e_ip, e_kalan, e_carp, e_zil, oncul_s(NE2, 4)], 15, tavan=4),
}
NEU = NE1 + NE2
U = {
 'kolay': uret([c_bolen, c_asal, c_enb, e_ebob, e_aa, e_fayans, dogru_s(NEU, DS("Çarpanlar ve katlar"))], 20, tavan=4),
 'zor': uret([c_gos, c_say, c_dik, e_zil, e_carp, e_kalan, oncul_s(NEU)], 20, tavan=4),
 'cokzor': uret([c_say2, c_eksik, e_ip, e_kalan, e_carp, oncul_s(NEU, 4), dogru_s(NEU, YS("Çarpanlar ve katlar"), yanlis=True)], 20, tavan=4),
}
