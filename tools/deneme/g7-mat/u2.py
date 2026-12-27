# 7. sınıf Matematik · 2. ünite: Geometrik Nicelikler (1)
# K1 Eş küplerle yapılar · K2 Yüzey alanı · K3 Hacim ve birimler · K4 Yüzey alanı ve hacim problemleri
K = {}

# ---------------- K1 Eş küplerle yapılar ----------------
def _izgara(R, sat=2, sut=3):
    while True:
        g = [[R.randint(0, 3) for _ in range(sut)] for _ in range(sat)]
        if all(any(g[r][c] for r in range(sat)) for c in range(sut)) and all(any(row) for row in g) and sum(map(sum, g)) >= 5: return g
def _tablo(g):
    sat = ["Arka sıra", "Orta sıra", "Ön sıra"][-len(g):] if len(g) < 3 else ["Arka sıra", "Orta sıra", "Ön sıra"]
    bas = "".join(f"<th>{h}</th>" for h in ["", "Sol", "Orta", "Sağ"][:len(g[0]) + 1]) if len(g[0]) == 3 else "<th></th>" + "".join(f"<th>{i + 1}. sütun</th>" for i in range(len(g[0])))
    satir = "".join(f"<tr><td>{sat[i]}</td>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for i, row in enumerate(g))
    return f"<table class='t'><tr>{bas}</tr>{satir}</table>"
def _gir(g): return "Eş küplerle yapılan bir yapının üstten görünümünde her kareye o noktadaki küp sayısı yazılmıştır:" + _tablo(g)
def k1_toplam(R):
    g = _izgara(R, R.choice([2, 3])); t = sum(map(sum, g))
    return q(_gir(g) + "Bu yapıda kaç küp vardır?", str(t), sec(R, str(t), [str(t + 1), str(t - 1), str(t + 2), str(len(g) * len(g[0]))]), f"Tüm kareler toplanır: {t} küp.")
def k1_onden(R):
    g = _izgara(R, R.choice([2, 3])); s = [max(g[r][c] for r in range(len(g))) for c in range(len(g[0]))]; t = sum(s)
    return q(_gir(g) + "Bu yapıya önden bakıldığında kaç kare görünür?", str(t), sec(R, str(t), [str(sum(map(sum, g))), str(t + 1), str(t - 1), str(sum(g[-1]))]), f"Önden her sütunun en yüksek değeri görünür: {' + '.join(map(str, s))} = {t}.")
def k1_sagdan(R):
    g = _izgara(R, R.choice([2, 3])); s = [max(row) for row in g]; t = sum(s)
    return q(_gir(g) + "Bu yapıya sağdan bakıldığında kaç kare görünür?", str(t), sec(R, str(t), [str(sum(map(sum, g))), str(t + 1), str(t - 1), str(sum(r[-1] for r in g))]), f"Sağdan her sıranın en yüksek değeri görünür: {' + '.join(map(str, s))} = {t}.")
def k1_ustten(R):
    g = _izgara(R, R.choice([2, 3])); t = sum(1 for row in g for v in row if v)
    return q(_gir(g) + "Bu yapıya üstten bakıldığında kaç kare görünür?", str(t), sec(R, str(t), [str(sum(map(sum, g))), str(t + 1), str(t - 1), str(len(g) * len(g[0]))]), f"Üstten, üzerinde en az bir küp olan her kare görünür: {t}.")
def k1_onden_sutun(R):
    g = _izgara(R, 3); s = [max(g[r][c] for r in range(3)) for c in range(3)]
    d = ", ".join(map(str, s))
    yan = [", ".join(map(str, g[-1])), ", ".join(map(str, g[0])), ", ".join(map(str, s[::-1])), ", ".join(str(sum(g[r][c] for r in range(3))) for c in range(3))]
    return q(_gir(g) + "Bu yapının önden görünümünde soldan sağa sütunların yükseklikleri sırasıyla kaçtır?", d, sec(R, d, yan), f"Her sütunun en büyük değeri: {d}.")
def k1_tamamla(R):
    a = R.choice([2, 3]); g = _izgara(R, a, a); t = sum(map(sum, g)); h = max(3, max(map(max, g)))
    v = a * a * h - t
    if v <= 0: raise Atla
    return q(_gir(g) + f"Bu yapıya en az kaç küp eklenirse tabanı {a}×{a} ve yüksekliği {h} olan bir dikdörtgenler prizması elde edilir?", str(v), sec(R, str(v), [str(a * a * h), str(t), str(v + 1), str(v - 1)]), f"Prizmada {a}·{a}·{h} = {a * a * h} küp olmalı; {a * a * h} − {t} = {v}.")
def k1_kup(R):
    n = R.choice([2, 3, 4]); t = n ** 3; k = R.randint(1, t // 3)
    return q(f"Kenar uzunluğu 1 birim olan {t - k} eş küp vardır. Bunlarla bir kenarı {n} birim olan büyük bir küp oluşturmak için en az kaç küp daha gerekir?", str(k), sec(R, str(k), [str(t), str(k + 1), str(k - 1), str(n * n)]), f"{n} birimlik küpte {n}³ = {t} birim küp vardır; {t} − {t - k} = {k}.")
K1_K = L([("Eş küplerden oluşan bir yapının arkadan görünümü, önden görünümünün neyidir?", "Aynadaki (simetrik) görüntüsü", ["Aynısı", "Üstten görünümü", "Sağdan görünümü"], "Arkadan bakınca sağ ve sol yer değiştirir.")])
K1_C = L([("Önden ve sağdan görünümleri 2×2 kare olan bir yapı en az kaç eş küpten oluşur?", "4", ["8", "2", "6"], "Her sütun ve sırada yükseklik 2 olmalı; çapraz iki konuma ikişer küp koymak yeterlidir: 2 + 2 = 4.")])
K[1] = {
 'kolay': uret(K1_K + [k1_toplam, k1_ustten, k1_onden, k1_kup], 15, tavan=4),
 'zor': uret([k1_onden, k1_sagdan, k1_onden_sutun, k1_toplam, k1_ustten], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_tamamla, k1_onden_sutun, k1_sagdan, k1_onden, k1_kup], 15, tavan=3),
}

# ---------------- K2 Yüzey alanı ----------------
def _abc(R, mx=12):
    return R.randint(2, mx), R.randint(2, mx), R.randint(2, mx)
def ya(a, b, c): return 2 * (a * b + a * c + b * c)
def k2_ya(R):
    a, b, c = _abc(R); v = ya(a, b, c)
    return q(f"Ayrıt uzunlukları {a} cm, {b} cm ve {c} cm olan dikdörtgenler prizmasının yüzey alanı kaç cm²dir?", sayi(v), sec(R, sayi(v), [sayi(a * b * c), sayi(v // 2), sayi(a * b + a * c + b * c + a * b), sayi(v + 2 * a)]), f"2 · ({a}·{b} + {a}·{c} + {b}·{c}) = 2 · {a * b + a * c + b * c} = {v} cm².")
def k2_kup(R):
    a = R.randint(2, 15); v = 6 * a * a
    return q(f"Bir ayrıtı {a} cm olan küpün yüzey alanı kaç cm²dir?", sayi(v), sec(R, sayi(v), [sayi(a ** 3), sayi(4 * a * a), sayi(6 * a), sayi(12 * a)]), f"Küpün 6 eş kare yüzü vardır: 6 · {a}² = {v} cm².")
def k2_kup_geri(R):
    a = R.randint(2, 12); v = 6 * a * a
    return q(f"Yüzey alanı {sayi(v)} cm² olan bir küpün bir ayrıtı kaç cm'dir?", str(a), sec(R, str(a), [str(a + 1), str(a - 1), str(v // 6), str(a * 2)]), f"{sayi(v)} ÷ 6 = {a * a}; {a * a} = {a}² → ayrıt {a} cm.")
def k2_acik(R):
    a, b, c = _abc(R); v = ya(a, b, c) - a * b
    return q(f"Taban ayrıtları {a} cm ve {b} cm, yüksekliği {c} cm olan üstü açık bir kutunun dış yüzey alanı kaç cm²dir?", sayi(v), sec(R, sayi(v), [sayi(ya(a, b, c)), sayi(v - a * b), sayi(a * b * c), sayi(v + a * c)]), f"Kapalı kutu: {ya(a, b, c)} cm²; üst yüz ({a}·{b} = {a * b}) çıkarılır: {v} cm².")
def k2_boya(R):
    a, b, c = R.randint(3, 8), R.randint(3, 8), R.randint(2, 4); f = R.choice([5, 10, 15, 20])
    alan = 2 * (a * c + b * c) + a * b
    return q(f"Boyutları {a} m, {b} m ve yüksekliği {c} m olan bir odanın 4 duvarı ve tavanı boyanacaktır. Boyanın m² başına maliyeti {f} TL ise toplam maliyet kaç TL'dir? (Kapı ve pencereler dikkate alınmayacaktır.)", f"{sayi(alan * f)} TL",
             sec(R, f"{sayi(alan * f)} TL", [f"{sayi(ya(a, b, c) * f)} TL", f"{sayi(2 * (a * c + b * c) * f)} TL", f"{sayi(a * b * c * f)} TL", f"{sayi((alan + a * b) * f)} TL"]), f"Duvarlar: 2·({a}·{c} + {b}·{c}) = {2 * (a * c + b * c)}; tavan: {a * b}; toplam {alan} m² × {f} = {sayi(alan * f)} TL.")
def k2_eksik(R):
    a, b, c = _abc(R, 10); v = ya(a, b, c)
    return q(f"Yüzey alanı {v} cm² olan bir dikdörtgenler prizmasının taban ayrıtları {a} cm ve {b} cm'dir. Prizmanın yüksekliği kaç cm'dir?", str(c), sec(R, str(c), [str(c + 1), str(c - 1), str(c + 2), str(v // (a * b))]), f"{v} = 2·({a * b} + {a}·h + {b}·h) → {v // 2} − {a * b} = {a + b}·h → h = {c} cm.")
def k2_birlestir(R):
    a = R.randint(2, 8); n = R.choice([2, 3])
    v = 2 * (a * a * n + a * a * n + a * a)
    return q(f"Bir ayrıtı {a} cm olan {n} eş küp yan yana yapıştırılarak bir dikdörtgenler prizması oluşturuluyor. Oluşan prizmanın yüzey alanı kaç cm²dir?", sayi(v), sec(R, sayi(v), [sayi(n * 6 * a * a), sayi(v - 2 * a * a), sayi(v + 2 * a * a), sayi(n * a ** 3)]), f"Prizma {n * a}×{a}×{a}: 2·({n * a}·{a} + {n * a}·{a} + {a}·{a}) = {v} cm².")
K2_K = L([("Dikdörtgenler prizmasının kaç yüzü vardır?", "6", ["4", "8", "12"], "Karşılıklı üç çift eş dikdörtgen yüz vardır."),
          ("Prizmanın yüzeylerinin düzleme serilmiş hâline ne ad verilir?", "Açınım", ["Hacim", "Taban", "Ayrıt"], "Yüzey alanı açınımın alanına eşittir.")])
K2_C = L([("Bir küpün ayrıt uzunluğu 2 katına çıkarılırsa yüzey alanı kaç katına çıkar?", "4", ["2", "6", "8"], "6·(2a)² = 4 · 6a².")])
K[2] = {
 'kolay': uret(K2_K + [k2_ya, k2_kup, k2_kup_geri], 15, tavan=5),
 'zor': uret([k2_ya, k2_acik, k2_kup_geri, k2_boya, k2_kup], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_eksik, k2_birlestir, k2_boya, k2_acik], 15, tavan=4),
}

# ---------------- K3 Hacim ve birimler ----------------
def k3_hacim(R):
    a, b, c = _abc(R); v = a * b * c
    return q(f"Ayrıtları {a} cm, {b} cm ve {c} cm olan dikdörtgenler prizmasının hacmi kaç cm³tür?", sayi(v), sec(R, sayi(v), [sayi(ya(a, b, c)), sayi(a + b + c), sayi(a * b + c), sayi(v + a * b)]), f"{a} · {b} · {c} = {sayi(v)} cm³.")
def k3_kup(R):
    a = R.randint(2, 12); v = a ** 3
    return q(f"Bir ayrıtı {a} cm olan küpün hacmi kaç cm³tür?", sayi(v), sec(R, sayi(v), [sayi(6 * a * a), sayi(3 * a), sayi(a * a), sayi(v + a)]), f"{a}³ = {sayi(v)} cm³.")
def k3_yuk(R):
    a, b, c = _abc(R); v = a * b * c
    return q(f"Hacmi {sayi(v)} cm³ olan bir dikdörtgenler prizmasının taban ayrıtları {a} cm ve {b} cm'dir. Yüksekliği kaç cm'dir?", str(c), sec(R, str(c), [str(c + 1), str(c - 1), str(v // a), str(c * 2)]), f"{sayi(v)} ÷ ({a}·{b}) = {c} cm.")
BIR = [("m³", "dm³", 1000), ("dm³", "cm³", 1000), ("dm³", "L", 1), ("L", "cm³", 1000), ("m³", "L", 1000), ("cm³", "mL", 1)]
def k3_birim(R):
    u1, u2, k = R.choice(BIR); x = R.choice([Fr(R.randint(1, 9), 1), Fr(R.randint(11, 99), 10), Fr(R.randint(1, 9), 4)])
    v = x * k
    if v.denominator != 1: raise Atla
    xs = od(x, 2)
    return q(f"{xs} {u1} kaç {u2} eder?", sayi(int(v)), sec(R, sayi(int(v)), [sayi(int(v * 10)), sayi(int(v / 10)) if (v / 10).denominator == 1 else sayi(int(v) + 100), sayi(int(x * 100)) if (x * 100).denominator == 1 else sayi(int(v) * 2), sayi(int(v) + 1)]), f"1 {u1} = {sayi(k)} {u2}; {xs} × {sayi(k)} = {sayi(int(v))} {u2}.")
def k3_litre(R):
    a, b, c = R.choice([20, 30, 40, 50, 60, 80]), R.choice([20, 25, 30, 40, 50]), R.choice([20, 30, 40, 50])
    v = a * b * c // 1000
    if a * b * c % 1000: raise Atla
    return q(f"İç boyutları {a} cm, {b} cm ve {c} cm olan bir akvaryum en çok kaç litre su alır?", f"{v} L", sec(R, f"{v} L", [f"{v * 10} L", f"{a * b * c} L", f"{v * 100} L", f"{v + 10} L"]), f"{a}·{b}·{c} = {sayi(a * b * c)} cm³ = {v} dm³ = {v} L.")
def k3_oran(R):
    k = R.choice([2, 3]); a = R.randint(2, 6); v = (k * a) ** 3 // a ** 3
    return q(f"Bir küpün ayrıt uzunluğu {k} katına çıkarılırsa hacmi kaç katına çıkar?", str(v), sec(R, str(v), [str(k), str(k * k), str(3 * k), str(6 * k)]), f"({k}a)³ = {v}a³.")
def k3_taban(R):
    t, h = R.randint(10, 80), R.randint(3, 15)
    return q(f"Taban alanı {t} cm² ve yüksekliği {h} cm olan dikdörtgenler prizmasının hacmi kaç cm³tür?", sayi(t * h), sec(R, sayi(t * h), [sayi(t + h), sayi(2 * t * h), sayi(t * h // 2), sayi(t * h + t)]), f"Hacim = taban alanı × yükseklik = {t} · {h} = {sayi(t * h)} cm³.")
K3_K = L([("1 dm³ kaç litredir?", "1", ["10", "100", "1000"], "1 dm³ = 1 L."), ("Hacim birimleri birbirine kaçar kaçar dönüşür?", "1000'er", ["10'ar", "100'er", "60'ar"], "1 m³ = 1000 dm³, 1 dm³ = 1000 cm³.")])
K3_C = L([("Hacimleri eşit olan iki prizmadan birinin taban alanı diğerinin 2 katıdır. Bu prizmanın yüksekliği diğerinin kaç katıdır?", "{{1/2}}", ["2", "4", "{{1/4}}"], "V = taban alanı × yükseklik; taban 2 katı ise yükseklik yarısıdır.")])
K[3] = {
 'kolay': uret(K3_K + [k3_hacim, k3_kup, k3_taban, k3_birim], 15, tavan=4),
 'zor': uret([k3_yuk, k3_birim, k3_litre, k3_hacim, k3_taban], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_oran, k3_litre, k3_yuk, k3_birim], 15, tavan=4),
}

# ---------------- K4 Problemler ----------------
def k4_sigdir(R):
    k = R.choice([5, 10, 4, 6]); a, b, c = k * R.randint(2, 8), k * R.randint(2, 6), k * R.randint(2, 5)
    v = (a // k) * (b // k) * (c // k)
    return q(f"İç boyutları {a} cm, {b} cm ve {c} cm olan bir kutuya bir ayrıtı {k} cm olan küplerden en çok kaç tane yerleştirilebilir?", str(v), sec(R, str(v), [str(v * 2), str(v // 2), str((a * b * c) // k), str(v + a // k)]), f"Her boyutta: {a // k}, {b // k}, {c // k}; {a // k}·{b // k}·{c // k} = {v} küp.")
def k4_yukseklik(R):
    a, b = R.choice([20, 25, 40, 50]), R.choice([20, 30, 40, 50]); L_ = R.randint(4, 20)
    h = Fr(L_ * 1000, a * b)
    if h.denominator != 1: raise Atla
    return q(f"Taban ayrıtları {a} cm ve {b} cm olan dikdörtgenler prizması biçimindeki boş bir kaba {L_} litre su konuyor. Suyun yüksekliği kaç cm olur?", f"{int(h)} cm", sec(R, f"{int(h)} cm", [f"{int(h) * 10} cm", f"{int(h) + 2} cm", f"{L_} cm", f"{int(h) - 1 if h > 1 else int(h) + 3} cm"]), f"{L_} L = {L_ * 1000} cm³; {L_ * 1000} ÷ ({a}·{b}) = {int(h)} cm.")
def k4_ambalaj(R):
    a, b, c = _abc(R, 10); n = R.randint(2, 6); v = ya(a, b, c) * n
    return q(f"Boyutları {a} cm, {b} cm ve {c} cm olan {n} hediye kutusunun her biri, tüm yüzeyleri tam kaplanacak biçimde ambalaj kâğıdıyla kaplanacaktır. En az kaç cm² ambalaj kâğıdı gerekir?", sayi(v), sec(R, sayi(v), [sayi(a * b * c * n), sayi(ya(a, b, c)), sayi(v // 2), sayi(v + n * a * b)]), f"Bir kutu: {ya(a, b, c)} cm²; {n} kutu: {sayi(v)} cm².")
def k4_doldur(R):
    a, b, c = R.choice([30, 40, 50, 60]), R.choice([20, 30, 40]), R.choice([20, 30, 40, 50]); s = R.choice([2, 4, 5, 8])
    hac = a * b * c // 1000
    if (a * b * c) % 1000 or hac % s: raise Atla
    return q(f"İç boyutları {a} cm, {b} cm ve {c} cm olan boş bir akvaryum, {s} litrelik bir kovayla doldurulacaktır. Akvaryumu tamamen doldurmak için kova en az kaç kez doldurulup boşaltılmalıdır?", str(hac // s), sec(R, str(hac // s), [str(hac), str(hac // s + 1), str(hac * s), str(hac // s - 1)]), f"Akvaryum {hac} L; {hac} ÷ {s} = {hac // s} kova.")
def k4_tas(R):
    a, b = R.choice([10, 20, 25]), R.choice([10, 20, 40]); h = R.randint(1, 6)
    v = a * b * h
    return q(f"Taban ayrıtları {a} cm ve {b} cm olan bir kapta su vardır. İçine bir taş atılınca su seviyesi {h} cm yükseliyor ve su taşmıyor. Taşın hacmi kaç cm³tür?", sayi(v), sec(R, sayi(v), [sayi(a * b), sayi(v * 2), sayi(a * h + b * h), sayi(v + a * b)]), f"Yükselen suyun hacmi taşın hacmine eşittir: {a}·{b}·{h} = {sayi(v)} cm³.")
def k4_boya_kup(R):
    n = R.choice([3, 4, 5])
    tip = R.choice([('hiç boyalı yüzü olmayan', (n - 2) ** 3), ('yalnızca bir yüzü boyalı olan', 6 * (n - 2) ** 2), ('üç yüzü boyalı olan', 8)])
    return q(f"Dış yüzeyi tamamen boyanmış {n}×{n}×{n} boyutlarındaki bir küp, {n ** 3} eş birim küpe ayrılıyor. Bu birim küplerden {tip[0]} kaç tane vardır?", str(tip[1]), sec(R, str(tip[1]), [str(v) for v in [(n - 2) ** 3, 6 * (n - 2) ** 2, 8, 12 * (n - 2), n * n] if v != tip[1]]),
             f"İç küp: ({n}−2)³ = {(n - 2) ** 3}; bir yüzü boyalı: 6·({n}−2)² = {6 * (n - 2) ** 2}; köşeler (üç yüz): 8.")
K4_K = L([("Bir kutunun ne kadar su alacağı sorulduğunda hangi büyüklük hesaplanır?", "Hacim", ["Yüzey alanı", "Çevre", "Taban alanı"], "Doldurma → hacim."),
          ("Bir kutunun dışını kaplamak için gereken kâğıt miktarı hangi büyüklükle bulunur?", "Yüzey alanı", ["Hacim", "Çevre", "Yükseklik"], "Kaplama → yüzey alanı.")])
K[4] = {
 'kolay': uret(K4_K + [k4_sigdir, k4_ambalaj, k4_tas], 15, tavan=5),
 'zor': uret([k4_yukseklik, k4_doldur, k4_sigdir, k4_tas, k4_ambalaj], 15, tavan=3),
 'cokzor': uret([k4_boya_kup, k4_yukseklik, k4_doldur, k4_tas, k1_tamamla, k2_eksik], 15, tavan=3),
}

U = {
 'kolay': uret([k1_toplam, k1_ustten, k2_ya, k2_kup, k3_hacim, k3_birim, k4_sigdir, k3_taban], 20, tavan=3),
 'zor': uret([k1_onden, k1_sagdan, k2_acik, k2_kup_geri, k3_yuk, k3_litre, k4_yukseklik, k4_ambalaj, k4_tas], 20, tavan=3),
 'cokzor': uret([k1_tamamla, k1_onden_sutun, k2_eksik, k2_birlestir, k3_oran, k4_boya_kup, k4_doldur, k2_boya], 20, tavan=3),
}
