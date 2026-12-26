# 6. sınıf Matematik · 6. ünite: İşlemlerle Cebirsel Düşünme ve Değişimler
# K1 Bilinmeyen nicelikler ve cebirsel ifadeler · K2 Sayı ve şekil örüntüleri · K3 Cebirsel ifadeler ve algoritmalar
K = {}
def ifade(a, b, v="x"):
    """a·v + b biçiminde yazar: 3x + 5, x − 2, 4x"""
    t = (f"{v}" if a == 1 else f"−{v}" if a == -1 else f"{a}{v}") if a else ""
    if b == 0: return t or "0"
    if not t: return str(b)
    return f"{t} + {b}" if b > 0 else f"{t} − {-b}"
KAT = {2: "2 katının", 3: "3 katının", 4: "4 katının", 5: "5 katının", 6: "6 katının", 7: "7 katının"}

# ---------------- K1 ----------------
def k1_sozel(R):
    a, b = R.randint(2, 7), R.randint(1, 12); f = R.choice(["fazlası", "eksiği"]); bb = b if f == "fazlası" else -b
    return q(f"“Bir sayının {KAT[a]} {b} {f}” ifadesinin cebirsel gösterimi hangisidir?", ifade(a, bb), sec(R, ifade(a, bb), [f"{a}(x {'+' if bb > 0 else '−'} {b})", ifade(b, a if bb > 0 else -a), ifade(a, -bb), ifade(a + b, 0), ifade(1, a * bb)]),
             f"Sayı x; {a} katı {a}x; {b} {f} → {ifade(a, bb)}.")
def k1_deger(R):
    a, b, x = R.randint(2, 9), R.randint(-15, 15), R.randint(2, 12)
    if b == 0: raise Atla
    v = a * x + b
    return q(f"x = {x} için {ifade(a, b)} ifadesinin değeri kaçtır?", str(v), sec(R, v, [a + x + b, a * x - b, a * (x + b), v + a, v - 1, int(f"{a}{x}") + b]), f"{a} · {x} {'+' if b > 0 else '−'} {abs(b)} = {v}.")
def k1_katsayi(R):
    a, b = R.randint(2, 15), R.randint(-20, 20)
    if b == 0: raise Atla
    t = R.choice(["katsayı", "sabit"])
    if t == "katsayı":
        return q(f"{ifade(a, b)} cebirsel ifadesinde x'in katsayısı kaçtır?", str(a), sec(R, a, [b, abs(b), a + 1, 1, a * 2]), f"Değişkenin önündeki sayı katsayıdır: {a}.")
    return q(f"{ifade(a, b)} cebirsel ifadesinde sabit terim kaçtır?", str(b), sec(R, str(b), [str(a), str(-b), str(a + b), "0", "x"]), f"Değişken içermeyen terim sabit terimdir: {b}.")
def k1_topla(R):
    a, b, c, d = R.randint(1, 9), R.randint(-9, 9), R.randint(1, 9), R.randint(-9, 9)
    s = f"({ifade(a, b)}) + ({ifade(c, d)})"; d1 = ifade(a + c, b + d)
    return q(f"{s} işleminin sonucu hangisidir?", d1, sec(R, d1, [ifade(a + c + 1, b + d), ifade(a + c, b - d), ifade(a * c, b + d), ifade(a + c + b + d, 0), ifade(a + c, b + d + 1)]), f"Benzer terimler toplanır: ({a} + {c})x + ({b} + {d}) = {d1}.")
def k1_dagil(R):
    a, b, c = R.randint(2, 9), R.randint(1, 9), R.choice([1, -1])
    d1 = ifade(a, a * b * c)
    return q(f"{a}(x {'+' if c > 0 else '−'} {b}) ifadesinin eşiti hangisidir?", d1, sec(R, d1, [ifade(a, b * c), ifade(1, a * b * c), ifade(a, -a * b * c), ifade(a + b, 0), ifade(a * b, c * a)]), f"Dağılma özelliği: {a} · x {'+' if c > 0 else '−'} {a} · {b} = {d1}.")
def k1_yas(R):
    n = R.randint(2, 9); ad = R.sample(["Ali", "Ece", "Can", "Deniz", "Elif", "Mert"], 2); f = R.choice(["büyük", "küçük"]); k = n if f == "büyük" else -n
    return q(f"{ad[0]} x yaşındadır. {ad[1]} ondan {n} yaş {f}tür. İkisinin yaşları toplamını gösteren ifade hangisidir?",
             ifade(2, k), sec(R, ifade(2, k), [ifade(1, k), ifade(2, -k), ifade(n, 1), ifade(2, 0), ifade(1, 2 * k)]), f"{ad[1]}: {ifade(1, k)}. Toplam x + ({ifade(1, k)}) = {ifade(2, k)}.")
def k1_cevre(R):
    a, b = R.randint(1, 9), R.randint(1, 4)
    return q(f"Kısa kenarı x cm, uzun kenarı kısa kenarından {a} cm uzun olan dikdörtgenin çevresini gösteren cebirsel ifade hangisidir?", ifade(4, 2 * a), sec(R, ifade(4, 2 * a), [ifade(2, a), ifade(4, a), ifade(2, 2 * a), ifade(1, a), ifade(4, 4 * a)]), f"Kenarlar x ve x + {a}; çevre 2(x + x + {a}) = {ifade(4, 2 * a)}.")
def k1_para(R):
    a, b, c = R.randint(5, 30), R.randint(5, 30), R.randint(50, 300)
    return q(f"Tanesi {a} TL olan defterlerden x tane ve tanesi {b} TL olan kalemlerden x tane alan bir öğrenci kasaya {c} TL veriyor. Para üstünü gösteren ifade hangisidir?", f"{c} − {a + b}x", sec(R, f"{c} − {a + b}x", [f"{a + b}x − {c}", f"{c} − {a}x", f"{c} + {a + b}x", f"{c - a - b}x", f"{c} − {a * b}x"]), f"Harcama {a}x + {b}x = {a + b}x; para üstü {c} − {a + b}x.")
K1_K = L([("Değeri bilinmeyen ve harfle gösterilen niceliğe ne ad verilir?", "Değişken (bilinmeyen)", ["Katsayı", "Sabit terim", "Terim sayısı"], "x, a, n gibi harfler değişkeni gösterir."),
          ("“3x + 7” ifadesi kaç terimlidir?", "2", ["1", "3", "4"], "3x ve 7 olmak üzere iki terim vardır.")])
K1_C = L([("“x sayısının yarısının 4 eksiği” hangi ifadeyle gösterilir?", "{{x/2}} − 4", ["(x − 4) ÷ 2", "2x − 4", "4 − {{x/2}}"], "Önce yarısı alınır, sonra 4 çıkarılır."),
          ("2x + 3x − x ifadesinin sadeleşmiş hâli hangisidir?", "4x", ["6x", "5x", "4"], "(2 + 3 − 1)x = 4x.")])
K[1] = {
 'kolay': uret(K1_K + [k1_sozel, k1_deger, k1_katsayi], 15, tavan=5),
 'zor': uret([k1_topla, k1_dagil, k1_yas, k1_sozel, k1_deger, k1_katsayi], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_cevre, k1_para, k1_dagil, k1_topla, k1_yas], 15, tavan=4),
}

# ---------------- K2 Örüntüler ----------------
def k2_sonraki(R):
    a, d = R.randint(1, 30), R.randint(2, 12); xs = [a + d * i for i in range(4)]
    return q(f"{', '.join(map(str, xs))}, … sayı örüntüsünde bir sonraki terim kaçtır?", str(a + 4 * d), sec(R, a + 4 * d, [a + 4 * d + 1, a + 5 * d, a + 4 * d - d // 2 if d > 2 else a + 4 * d + 2, xs[-1] + 1, a + 4 * d - 2]), f"Örüntü {d}'şer artıyor: {xs[-1]} + {d} = {a + 4 * d}.".replace(f"{d}'şer", f"{ek(d, 'er')}"))
def k2_terim(R):
    a, b, n = R.randint(2, 9), R.randint(-5, 10), R.randint(8, 40)
    return q(f"Kuralı {ifade(a, b, 'n')} olan sayı örüntüsünün {n}. terimi kaçtır?", str(a * n + b), sec(R, a * n + b, [a * n, a * (n + b), a * n + b + a, a * (n - 1) + b, n + a + b]), f"n = {n}: {a} · {n} {'+' if b >= 0 else '−'} {abs(b)} = {a * n + b}.")
def k2_kural(R):
    a, b = R.randint(2, 9), R.randint(-5, 10); xs = [a * n + b for n in range(1, 5)]
    if xs[0] <= 0: raise Atla
    d = ifade(a, b, 'n')
    return q(f"{', '.join(map(str, xs))}, … sayı örüntüsünün genel kuralı hangisidir?", d, sec(R, d, [ifade(a, b + a, 'n'), ifade(b if b > 1 else a + 1, a, 'n'), ifade(a, b - 1, 'n'), ifade(1, a, 'n'), ifade(a + 1, b - 1, 'n')]),
             f"Örüntü {ek(a, 'er')} artıyor → {a}n; ilk terim {xs[0]} için {a} · 1 + ({b}) = {xs[0]} → {d}.")
def k2_kacinci(R):
    a, b, n = R.randint(2, 9), R.randint(-5, 10), R.randint(10, 60); v = a * n + b
    return q(f"Kuralı {ifade(a, b, 'n')} olan örüntünün kaçıncı terimi {v}'dir?".replace(f"{v}'dir", ek(v, 'dir')), str(n), sec(R, n, yakin(R, n, 5) + [v // a]), f"{ifade(a, b, 'n')} = {v} → {a}n = {v - b} → n = {n}.")
def k2_kibrit(R):
    t = R.choice([("kare", 3, 1), ("üçgen", 2, 1), ("altıgen", 5, 1)]); ad, a, b = t; n = R.randint(5, 25)
    return q(f"Kibrit çöpleriyle yan yana {ad}ler oluşturuluyor: 1 {ad} için {a + b}, 2 {ad} için {2 * a + b}, 3 {ad} için {3 * a + b} çöp kullanılıyor. {n} {ad} için kaç çöp gerekir?", str(a * n + b), sec(R, a * n + b, [(a + b) * n, a * n, a * n + b + a, (a + b) * n - 1, a * (n - 1) + b]),
             f"Her yeni {ad} için {a} çöp eklenir: kural {a}n + {b}; {a} · {n} + {b} = {a * n + b}.")
def k2_fark(R):
    a, b = R.randint(2, 9), R.randint(0, 10); m, n = sorted(R.sample(range(5, 40), 2))
    return q(f"Kuralı {ifade(a, b, 'n')} olan örüntünün {n}. terimi ile {m}. terimi arasındaki fark kaçtır?", str(a * (n - m)), sec(R, a * (n - m), [n - m, a * (n - m) + b, a * n, a * (n - m) - a, a * (n - m) + a]), f"Her adımda {a} artar; {n - m} adımda {a} × {n - m} = {a * (n - m)}.")
def k2_azalan(R):
    a, d = R.randint(60, 120), R.randint(3, 9); xs = [a - d * i for i in range(4)]; n = R.randint(6, 12); v = a - d * (n - 1)
    if v <= 0: raise Atla
    return q(f"{', '.join(map(str, xs))}, … örüntüsünün {n}. terimi kaçtır?", str(v), sec(R, v, [v - d, v + d, a - d * n, a - n, v - 1]), f"Her adımda {d} azalır: {a} − {d} × {n - 1} = {v}.")
K2_K = L([("Belirli bir kurala göre devam eden sayı ya da şekil dizisine ne ad verilir?", "Örüntü", ["Terim", "Kesir", "Katsayı"], "Örüntü bir kurala göre tekrarlanır ya da değişir."),
          ("Bir örüntüdeki her bir sayıya ne ad verilir?", "Terim", ["Kural", "Değişken", "Katsayı"], "Örüntünün elemanları terimdir.")])
K2_C = L([("2, 4, 8, 16, … örüntüsünün bir sonraki terimi kaçtır?", "32", ["18", "24", "20"], "Her terim bir öncekinin 2 katıdır: 16 × 2 = 32."),
          ("1, 4, 9, 16, … örüntüsünün 10. terimi kaçtır?", "100", ["40", "25", "81"], "Terimler n² kuralıyla gider: 10² = 100.")])
K[2] = {
 'kolay': uret(K2_K + [k2_sonraki, k2_terim, k2_azalan], 15, tavan=5),
 'zor': uret([k2_kural, k2_kibrit, k2_terim, k2_sonraki, k2_kacinci, k2_azalan], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_kacinci, k2_fark, k2_kibrit, k2_kural], 15, tavan=4),
}

# ---------------- K3 Algoritmalar ----------------
ISL = [("2 ile çarp", lambda x: 2 * x, "2x"), ("3 ile çarp", lambda x: 3 * x, "3x"), ("5 ekle", lambda x: x + 5, "x + 5"), ("4 çıkar", lambda x: x - 4, "x − 4"), ("4 ile çarp", lambda x: 4 * x, "4x"), ("7 ekle", lambda x: x + 7, "x + 7")]
def k3_cikti(R):
    a, b = R.sample(ISL, 2); x = R.randint(3, 20); y = b[1](a[1](x))
    return q(f"Bir algoritmanın adımları:<br>1. Bir sayı seç.<br>2. {a[0].capitalize()}.<br>3. {b[0].capitalize()}.<br>4. Sonucu yaz.<br>Seçilen sayı {x} ise sonuç kaçtır?", str(y), sec(R, y, [a[1](b[1](x)), a[1](x), b[1](x), y + 1, y - 2]), f"{x} → {a[1](x)} → {y}.")
def k3_girdi(R):
    a, b = R.randint(2, 6), R.randint(1, 15); x = R.randint(3, 25); y = a * x + b
    return q(f"Bir sayı makinesi girilen sayıyı önce {ek(a, 'e')} çarpıp sonra {b} ekliyor. Makineden {y} çıktığına göre makineye hangi sayı girilmiştir?".replace(f"{ek(a, 'e')} çarpıp", f"{a} ile çarpıp"), str(x), sec(R, x, [y // a, (y + b) // a, y - b, x + 1, x - 1]),
             f"Tersten işlem: ({y} − {b}) ÷ {a} = {x}.")
def k3_ifade(R):
    a, b = R.randint(2, 7), R.randint(1, 12); s = R.choice(["ekle", "çıkar"]); bb = b if s == "ekle" else -b
    return q(f"“Bir sayı seç → {a} ile çarp → {b} {s}” algoritmasının çıktısını gösteren cebirsel ifade hangisidir? (Seçilen sayı n)", ifade(a, bb, 'n'), sec(R, ifade(a, bb, 'n'), [f"{a}(n {'+' if bb > 0 else '−'} {b})", ifade(b, a, 'n'), ifade(a, -bb, 'n'), ifade(1, a + bb, 'n')]),
             f"n → {a}n → {ifade(a, bb, 'n')}.")
def k3_ifade2(R):
    a, b = R.randint(1, 9), R.randint(2, 5)
    d1 = ifade(b, a * b, 'n')
    return q(f"“Bir sayı seç → {a} ekle → {b} ile çarp” algoritmasının çıktısını gösteren ifadenin sadeleşmiş hâli hangisidir? (Seçilen sayı n)", d1, sec(R, d1, [ifade(b, a, 'n'), ifade(1, a * b, 'n'), ifade(a, b, 'n'), ifade(b, a + b, 'n')]), f"(n + {a}) · {b} = {d1}.")
def k3_tablo(R):
    a, b = R.randint(2, 6), R.randint(-5, 9); xs = R.sample(range(1, 10), 3); x4 = R.randint(11, 30)
    t = "<br>".join(f"Girdi {x} → Çıktı {a * x + b}" for x in xs)
    return q(f"Bir makinenin girdi ve çıktıları:<br>{t}<br>Girdi {x4} olursa çıktı kaç olur?", str(a * x4 + b), sec(R, a * x4 + b, [a * x4, x4 + a + b, a * x4 + b + a, (a + 1) * x4 + b, a * x4 - b]), f"Kural {ifade(a, b)}: {a} · {x4} {'+' if b >= 0 else '−'} {abs(b)} = {a * x4 + b}.")
def k3_dongu(R):
    x, a, n = R.randint(1, 10), R.randint(2, 9), R.randint(3, 7)
    return q(f"Bir algoritma {x} sayısıyla başlıyor ve “sayıya {a} ekle” adımını {n} kez tekrarlıyor. Son sayı kaçtır?", str(x + a * n), sec(R, x + a * n, [x + a * (n - 1), x * a * n, x + a + n, x + a * (n + 1), a * n]), f"{x} + {n} × {a} = {x + a * n}.")
def k3_kosul(R):
    x = R.randint(5, 60); a, b = R.randint(2, 5), R.randint(3, 15)
    y = x // 2 if x % 2 == 0 else a * x + b
    return q(f"Bir algoritma: “Sayı çiftse 2'ye böl; tekse {a} ile çarpıp {b} ekle.” Bu algoritmaya {x} girilirse çıktı kaç olur?", str(y), sec(R, y, [x // 2 if x % 2 else a * x + b, x * 2, y + 1, a * x, x + b]), f"{x} {'çift' if x % 2 == 0 else 'tek'} olduğu için → {y}.")
K3_K = L([("Bir problemi çözmek için izlenen, sırası belli adımlar dizisine ne ad verilir?", "Algoritma", ["Örüntü", "Terim", "Grafik"], "Algoritma adım adım bir çözüm yoludur."),
          ("Bir algoritmada adımların sırası değiştirilirse ne olabilir?", "Sonuç değişebilir.", ["Sonuç her zaman aynı kalır.", "Algoritma kısalır.", "Hiçbir şey olmaz."], "Örneğin önce çarpıp sonra eklemek, önce ekleyip sonra çarpmaktan farklı sonuç verir.")])
K3_C = L([("“Bir sayı seç, 2 ile çarp, 6 ekle, 2'ye böl, ilk seçtiğin sayıyı çıkar.” algoritmasının sonucu için ne söylenebilir?", "Her zaman 3'tür.", ["Her zaman seçilen sayıdır.", "Her zaman 0'dır.", "Seçilen sayının 2 katıdır."], "(2n + 6) ÷ 2 − n = n + 3 − n = 3.")])
K[3] = {
 'kolay': uret(K3_K + [k3_cikti, k3_dongu, k3_tablo], 15, tavan=5),
 'zor': uret([k3_girdi, k3_ifade, k3_kosul, k3_cikti, k3_tablo, k3_dongu], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_ifade2, k3_girdi, k3_kosul, k3_ifade, k3_tablo], 15, tavan=4),
}

U = {
 'kolay': uret([k1_sozel, k1_deger, k1_katsayi, k2_sonraki, k2_terim, k2_azalan, k3_cikti, k3_dongu], 20, tavan=3),
 'zor': uret([k1_topla, k1_dagil, k1_yas, k2_kural, k2_kibrit, k2_kacinci, k3_girdi, k3_ifade, k3_kosul, k3_tablo], 20, tavan=2),
 'cokzor': uret([k1_cevre, k1_para, k1_dagil, k2_fark, k2_kacinci, k2_kibrit, k3_ifade2, k3_girdi, k3_kosul], 20, tavan=3),
}
