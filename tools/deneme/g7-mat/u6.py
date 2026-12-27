# 7. sınıf Matematik · 6. ünite: Sayılar ve Nicelikler (2)
# K1 Oran · K2 Orantı ve doğru orantı
K = {}
URUN = [("kg elma", 20, 60), ("kg domates", 15, 45), ("L süt", 25, 50), ("paket makarna", 12, 30), ("kg peynir", 180, 400), ("defter", 30, 80), ("kalem", 8, 25)]

# ---------------- K1 Oran ----------------
def k1_oran(R):
    k = R.randint(2, 9); a, b = R.randint(1, 9), R.randint(1, 9)
    if gcd(a, b) > 1 or a == b: raise Atla
    x, y = a * k, b * k; ad = R.choice([("kız", "erkek", "öğrenci", "Bir sınıfta"), ("mavi", "kırmızı", "bilye", "Bir torbada"), ("beyaz", "siyah", "koyun", "Bir sürüde")])
    d = f"{a} : {b}"
    return q(f"{ad[3]} {x} {ad[0]} ve {y} {ad[1]} {ad[2]} vardır. {ad[0].capitalize()} {ad[2]} sayısının {ad[1]} {ad[2]} sayısına oranı en sade biçimde hangisidir?", d,
             sec(R, d, [f"{b} : {a}", f"{x} : {x + y}", f"{a} : {a + b}", f"{a + 1} : {b}"]), f"{x} : {y} = {a} : {b} ({k} ile sadeleştirildi).")
def k1_birim(R):
    u, lo, hi = R.choice(URUN); n = R.randint(2, 8); f = R.randint(lo, hi)
    return q(f"{n} {u} {sayi(n * f)} TL ise birim fiyatı (1 {u}) kaç TL'dir?",
             f"{f} TL", sec(R, f"{f} TL", [f"{f + n} TL", f"{n * f} TL", f"{f - 1} TL", f"{f * 2} TL"]), f"{sayi(n * f)} ÷ {n} = {f} TL.")
def k1_hangi_ucuz(R):
    u, lo, hi = R.choice(URUN)
    paket = []
    while len(paket) < 4:
        n = R.choice([2, 3, 4, 5, 6, 8, 10]); f = R.randint(lo, hi)
        if all(f != p[1] for p in paket) and all(n != p[0] for p in paket): paket.append((n, f))
    m = min(paket, key=lambda p: p[1]); g = lambda p: f"{p[0]} {u} {sayi(p[0] * p[1])} TL"
    return q(f"Bir markette aşağıdaki paketler satılmaktadır. Hangisinin birim fiyatı en düşüktür?", g(m), [g(p) for p in paket if p != m], f"Birim fiyatlar: {', '.join(f'{p[1]} TL' for p in paket)}; en düşük {m[1]} TL.")
def k1_hiz(R):
    v = R.choice([40, 50, 60, 70, 80, 90, 100]); t = R.randint(2, 6)
    return q(f"Bir araç {v * t} km yolu {t} saatte gidiyor. Aracın saatteki ortalama hızı kaç km'dir?", f"{v} km/sa", sec(R, f"{v} km/sa", [f"{v + 10} km/sa", f"{v * t} km/sa", f"{v - 10} km/sa", f"{v * 2} km/sa"]), f"Hız = yol ÷ zaman = {v * t} ÷ {t} = {v} km/sa.")
def k1_paylas(R):
    a, b = R.randint(1, 7), R.randint(1, 7)
    if gcd(a, b) > 1 or a == b: raise Atla
    k = R.choice([10, 15, 20, 25, 30, 40, 50]); t = (a + b) * k
    return q(f"{sayi(t)} TL, Ali ve Ece arasında {a} : {b} oranında paylaştırılıyor. Ece kaç TL alır?", f"{sayi(b * k)} TL", sec(R, f"{sayi(b * k)} TL", [f"{sayi(a * k)} TL", f"{sayi(t // 2)} TL" if t % 2 == 0 else f"{sayi(b * k + k)} TL", f"{sayi(b * k + k)} TL", f"{sayi(abs(b - a) * k)} TL"]), f"Toplam {a + b} pay; 1 pay {k} TL; Ece {b} pay = {sayi(b * k)} TL.")
def k1_birimli(R):
    a, b = R.choice([(1, 'm', 50, 'cm'), (2, 'kg', 500, 'g'), (1, 'saat', 20, 'dakika'), (3, 'L', 750, 'mL')]), None
    x, u1, y, u2 = a; c = {'m': 100, 'kg': 1000, 'saat': 60, 'L': 1000}[u1]
    p, r = x * c, y; g = gcd(p, r); d = f"{p // g} : {r // g}"
    return q(f"{x} {u1} ile {y} {u2} uzunluk/miktarlarının oranı en sade biçimde hangisidir?".replace("uzunluk/miktarlarının", "büyüklüklerinin"), d, sec(R, d, [f"{x} : {y}", f"{r // g} : {p // g}", f"{p} : {r}" if (p, r) != (p // g, r // g) else f"{p // g + 1} : {r // g}", f"{x * 10} : {y}"]), f"Oran için birimler eşitlenir: {x} {u1} = {p} {u2}; {p} : {y} = {d}.")
def k1_karisim(R):
    a, b = R.randint(1, 5), R.randint(2, 6); k = R.randint(2, 8)
    if gcd(a, b) > 1: raise Atla
    return q(f"Bir şerbette şeker ile suyun oranı {a} : {b}'dır. {b * k} bardak su kullanılırsa kaç bardak şeker gerekir?".replace(f"{a} : {b}'dır", f"{a} : {ek(b, 'dir')}"), str(a * k), sec(R, str(a * k), [str(b * k), str(a * k + 1), str(k), str((a + b) * k)]), f"{b} bardak su → {a} bardak şeker; {b * k} bardak su ({k} katı) → {a * k} bardak şeker.")
K1_K = L([("Aynı ya da farklı birimdeki iki çokluğun bölme yoluyla karşılaştırılmasına ne ad verilir?", "Oran", ["Orantı", "Çarpan", "Fark"], "a : b ya da a/b biçiminde yazılır."),
          ("3 : 5 oranının ikinci terimi kaçtır?", "5", ["3", "8", "15"], "a : b'de b ikinci terimdir.")])
K1_C = L([("Farklı birimdeki iki çokluğun oranı için hangisi doğrudur?", "Oranın birimi olur (ör. km/sa).", ["Birimsizdir.", "Oran yazılamaz.", "Daima 1'den büyüktür."], "Farklı birimli oranlar birimiyle yazılır: hız, birim fiyat gibi.")])
K[1] = {
 'kolay': uret(K1_K + [k1_oran, k1_birim, k1_hiz, k1_karisim], 15, tavan=4),
 'zor': uret([k1_hangi_ucuz, k1_paylas, k1_birimli, k1_karisim, k1_oran, k1_birim], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_hangi_ucuz, k1_paylas, k1_birimli, k1_hiz, k1_karisim], 15, tavan=4),
}

# ---------------- K2 Orantı ----------------
def k2_x(R):
    a, b = R.randint(2, 9), R.randint(2, 9); k = R.randint(2, 6)
    if a == b: raise Atla
    d, ac = (str(b * k), f"x = {a * k}·{b} ÷ {a} = {b * k}")
    return q(f"{kes(a, b)} = {{{{{a * k}/x}}}} orantısında x kaçtır?", d, sec(R, d, [str(a * k), str(b + k), str(b * k + 1), str(a * b)]), f"İçler dışlar çarpımı: {a}·x = {b}·{a * k} → {ac}.")
def k2_dogru(R):
    u, lo, hi = R.choice(URUN); a, b = R.randint(2, 6), R.randint(7, 15); f = R.randint(lo, hi)
    return q(f"{a} {u} {sayi(a * f)} TL ise aynı üründen {b} {u} kaç TL'dir?",
             f"{sayi(b * f)} TL", sec(R, f"{sayi(b * f)} TL", [f"{sayi(a * f + b)} TL", f"{sayi((b - a) * f)} TL", f"{sayi(b * f + f)} TL", f"{sayi(b * f - f)} TL"]), f"Birim fiyat {f} TL; {b} × {f} = {sayi(b * f)} TL.")
def k2_tablo(R):
    k = R.randint(2, 9); xs = sorted(R.sample(range(1, 12), 3)); i = R.randint(0, 2)
    satir = "".join(f"<td>{x}</td>" for x in xs); ys = "".join(f"<td>{'?' if j == i else xs[j] * k}</td>" for j in range(3))
    tab = f"<table class='t'><tr><th>x</th>{satir}</tr><tr><th>y</th>{ys}</tr></table>"
    return q(f"x ile y doğru orantılıdır.{tab}Tablodaki “?” yerine hangi sayı gelmelidir?", str(xs[i] * k), sec(R, str(xs[i] * k), [str(xs[i] * k + k), str(xs[i] + k), str(xs[i] * k - 1), str(xs[i] * (k + 1))]), f"y ÷ x = {k} sabittir (orantı sabiti); {xs[i]} × {k} = {xs[i] * k}.")
def k2_sabit(R):
    k = Fr(R.randint(1, 9), R.choice([1, 2, 3, 4])); x = R.choice([2, 4, 6, 8, 12]); y = k * x
    if y.denominator != 1: raise Atla
    return q(f"Doğru orantılı x ve y çokluklarında x = {x} iken y = {int(y)}'dir. Orantı sabiti (y/x) kaçtır?".replace(f"{int(y)}'dir", ek(int(y), 'dir')), kesF(k), sec(R, kesF(k), [kesF(1 / k), kesF(k + 1), str(x * int(y)), kesF(k * 2)]), f"k = y ÷ x = {int(y)} ÷ {x} = {kesF(k)}.")
def k2_harita(R):
    o = R.choice([100000, 200000, 500000, 1000000, 250000]); c = R.randint(2, 12); km = c * o // 100000
    return q(f"Ölçeği 1 : {sayi(o)} olan bir haritada iki şehir arası {c} cm'dir. Gerçek uzaklık kaç km'dir?", f"{sayi(km)} km", sec(R, f"{sayi(km)} km", [f"{sayi(km * 10)} km", f"{sayi(c * o)} km", f"{sayi(km // 10) if km >= 10 else km + 5} km", f"{sayi(km + c)} km"]), f"{c} cm × {sayi(o)} = {sayi(c * o)} cm = {sayi(km)} km.")
def k2_hangi(R):
    k = R.randint(2, 6); xs = R.sample(range(1, 10), 3)
    d = ", ".join(f"({x}, {x * k})" for x in xs)
    yan = [", ".join(f"({x}, {x + k})" for x in xs), ", ".join(f"({x}, {x * k + 1})" for x in xs), ", ".join(f"({x}, {k * 12 // x if (k * 12) % x == 0 else x * k + x})" for x in xs)]
    return q("Aşağıdaki (x, y) sıralı ikili gruplarından hangisinde x ile y doğru orantılıdır?", d, yan, f"Doğru orantıda y ÷ x sabittir: hepsinde {k}.")
def k2_grafik(R):
    k = R.randint(2, 9); x = R.randint(2, 9); y2 = R.randint(10, 20)
    return q(f"Doğru orantılı iki çokluğun grafiği başlangıç noktasından ve ({x}, {x * k}) noktasından geçen bir doğrudur. Bu doğru üzerinde x = {y2} olan noktanın y değeri kaçtır?", str(y2 * k), sec(R, str(y2 * k), [str(y2 + k), str(y2 * k + k), str(x * k + y2), str(y2 * (k - 1))]), f"Orantı sabiti {x * k} ÷ {x} = {k}; y = {k} · {y2} = {y2 * k}.")
def k2_ters_mi(R):
    return q("Aşağıdakilerden hangisinde çokluklar doğru orantılıdır?", R.choice(["Alınan ekmek sayısı ile ödenen para", "Gidilen yol ile harcanan benzin (sabit hızla)", "Çalışılan saat ile kazanılan ücret (saat ücreti sabit)"]),
             R.sample(["Aynı işi yapan işçi sayısı ile işin bitme süresi", "Sabit yolda hız ile varış süresi", "Bir kişinin yaşı ile boyu", "Sınıftaki öğrenci sayısı ile öğretmenin yaşı"], 3), "Biri kaç katına çıkınca öteki de aynı katına çıkıyorsa doğru orantıdır.")
K2_K = L([("İki oranın eşitliğine ne ad verilir?", "Orantı", ["Oran", "Denklem sistemi", "Birim fiyat"], "a/b = c/d bir orantıdır."),
          ("Doğru orantılı iki çokluğun grafiği nasıldır?", "Başlangıç noktasından geçen bir doğru", ["Yatay bir doğru", "Bir çember", "Başlangıç noktasından geçmeyen bir eğri"], "y = k·x doğrusunun grafiği orijinden geçer.")])
K2_C = L([("x ile y doğru orantılı ve orantı sabiti 3'tür. x 4 artırılırsa y nasıl değişir?", "12 artar.", ["4 artar.", "3 artar.", "Değişmez."], "y = 3x; x 4 artarsa y 3·4 = 12 artar.")])
K[2] = {
 'kolay': uret(K2_K + [k2_x, k2_dogru, k2_tablo, k2_ters_mi], 15, tavan=4),
 'zor': uret([k2_sabit, k2_harita, k2_tablo, k2_hangi, k2_x, k2_dogru], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_grafik, k2_harita, k2_sabit, k2_hangi, k1_paylas], 15, tavan=3),
}
U = {
 'kolay': uret([k1_oran, k1_birim, k1_hiz, k2_x, k2_dogru, k2_tablo, k1_karisim], 20, tavan=3),
 'zor': uret([k1_hangi_ucuz, k1_paylas, k1_birimli, k2_sabit, k2_harita, k2_hangi, k2_tablo], 20, tavan=3),
 'cokzor': uret([k1_hangi_ucuz, k1_paylas, k2_grafik, k2_harita, k2_sabit, k1_birimli, k2_hangi], 20, tavan=3),
}
