# 7. sınıf Matematik · 8. ünite: İşlemlerle Cebirsel Düşünme ve Değişimler
# K1 Cebirsel ifadelerle işlemler · K2 Denklemler ve eşitsizlikler · K3 Sayı özellikleri, ispat, algoritmalar
K = {}
def tr(a, v='x', ilk=False):
    """a·v terimini işaretiyle yaz: ilk terimse '−3x', değilse ' − 3x' / ' + 3x'."""
    if a == 0: return ''
    m = abs(a); g = (v if m == 1 else f"{m}{v}") if v else str(m)
    if ilk: return (MINUS if a < 0 else '') + g
    return f" {MINUS if a < 0 else '+'} {g}"
def ifade(a, b, v='x'):
    s = tr(a, v, True) + tr(b, '', not a)
    return s or '0'

# ---------------- K1 Cebirsel ifadeler ----------------
def k1_topla(R):
    a, b, c, d = [R.choice([i for i in range(-9, 10) if i]) for _ in range(4)]
    v = ifade(a + c, b + d)
    return q(f"({ifade(a, b)}) + ({ifade(c, d)}) işleminin sonucu hangisidir?", v, sec(R, v, [ifade(a + c, b - d), ifade(a - c, b + d), ifade(a * c, b + d), ifade(a + c + b + d, 0), ifade(a + c, b * d)]), f"Benzer terimler toplanır: x'ler {ts(a)} + {pr(c)} = {ts(a + c)}, sabitler {ts(b)} + {pr(d)} = {ts(b + d)}.")
def k1_cikar(R):
    a, b, c, d = [R.choice([i for i in range(-9, 10) if i]) for _ in range(4)]
    v = ifade(a - c, b - d)
    return q(f"({ifade(a, b)}) − ({ifade(c, d)}) işleminin sonucu hangisidir?", v, sec(R, v, [ifade(a - c, b + d), ifade(a + c, b + d), ifade(a - c, d - b), ifade(c - a, b - d)]), f"Çıkarılan ifadenin her teriminin işareti değişir: x'ler {ts(a)} − {pr(c)} = {ts(a - c)}, sabitler {ts(b)} − {pr(d)} = {ts(b - d)}.")
def k1_carp(R):
    k = R.choice([i for i in range(-6, 7) if i not in (0, 1)]); a, b = R.choice([i for i in range(-8, 9) if i]), R.choice([i for i in range(-9, 10) if i])
    v = ifade(k * a, k * b)
    return q(f"{pr(k)} · ({ifade(a, b)}) işleminin sonucu hangisidir?", v, sec(R, v, [ifade(k * a, b), ifade(k * a, -k * b), ifade(k + a, k + b), ifade(-k * a, k * b)]), f"Dağılma özelliği: {pr(k)}·{'(' + tr(a, 'x', True) + ')' if a < 0 else tr(a, 'x', True)} = {tr(k * a, 'x', True)}, {pr(k)}·{pr(b)} = {ts(k * b)}.")
def k1_deger(R):
    a, b = R.choice([i for i in range(-7, 8) if i]), R.randint(-9, 9); x = R.choice([i for i in range(-5, 6) if i])
    v = a * x + b
    return q(f"x = {ts(x)} için {ifade(a, b)} ifadesinin değeri kaçtır?", ts(v), sec(R, ts(v), [ts(-a * x + b), ts(a * x - b), ts(a + x + b), ts(v + 1), ts(v - a)]), f"{ts(a)}·{pr(x)} + {pr(b)} = {ts(a * x)} + {pr(b)} = {ts(v)}.")
def k1_benzer(R):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(1, 9)
    s = f"{a}x + {c} − {b}x + {a}"
    v = ifade(a - b, c + a)
    return q(f"{s} ifadesinin en sade hâli hangisidir?", v, sec(R, v, [ifade(a + b, c + a), ifade(a - b, c - a), ifade(a - b + c + a, 0), ifade(b - a, c + a)]), f"x'li terimler: {a}x − {b}x = {tr(a - b, 'x', True) or '0'}; sabitler: {c} + {a} = {c + a}.")
def k1_cevre(R):
    a, b, c, d = R.randint(1, 5), R.randint(1, 9), R.randint(1, 5), R.randint(1, 9)
    v = ifade(2 * (a + c), 2 * (b + d))
    return q(f"Kenar uzunlukları ({ifade(a, b)}) cm ve ({ifade(c, d)}) cm olan dikdörtgenin çevre uzunluğunu gösteren ifade hangisidir?", v, sec(R, v, [ifade(a + c, b + d), ifade(4 * (a + c), b + d), ifade(2 * (a + c), b + d), ifade(a * c, b * d)]), f"Çevre = 2·(({ifade(a, b)}) + ({ifade(c, d)})) = 2·({ifade(a + c, b + d)}) = {v}.")
def k1_model(R):
    a, b = R.randint(2, 9), R.randint(5, 50)
    yaz = R.choice([(f"Bir sayının {a} katının {b} fazlası", ifade(a, b)), (f"Bir sayının {a} katının {b} eksiği", ifade(a, -b)), (f"Bir sayının {b} fazlasının {a} katı", f"{a}(x + {b})"), (f"Bir sayının {b} eksiğinin {a} katı", f"{a}(x {MINUS} {b})")])
    yan = [ifade(a, b), ifade(a, -b), f"{a}(x + {b})", f"{a}(x {MINUS} {b})", ifade(b, a)]
    return q(f"“{yaz[0]}” ifadesinin cebirsel gösterimi hangisidir? (Sayı: x)", yaz[1], sec(R, yaz[1], [y for y in yan if y != yaz[1]]), "Önce yapılan işlem parantez içinde yazılır; “katı” çarpma, “fazlası” toplama, “eksiği” çıkarmadır.")
TE = [("Terim", "Cebirsel ifadede + ya da − işaretleriyle ayrılan her bir parça"), ("Katsayı", "Bir terimde değişkenle çarpılan sayı"), ("Sabit terim", "Değişken içermeyen terim"),
      ("Benzer terimler", "Değişkenleri ve üsleri aynı olan terimler"), ("Değişken", "Farklı değerler alabilen, harfle gösterilen bilinmeyen")]
K1_K = L([("3x − 5 ifadesinde x'in katsayısı kaçtır?", "3", ["−5", "x", "−2"], "Değişkenle çarpılan sayı katsayıdır."),
          ("2a + 7 ifadesinde sabit terim hangisidir?", "7", ["2", "a", "2a"], "Değişken içermeyen terim sabit terimdir.")])
K1_C = L([("3x + 2y − x + 4y ifadesinin en sade hâli hangisidir?", "2x + 6y", ["4x + 6y", "2x + 2y", "8xy"], "x'ler: 3x − x = 2x; y'ler: 2y + 4y = 6y.")])
K[1] = {
 'kolay': uret(K1_K + [k1_topla, k1_deger, k1_benzer, tn(TE, "“{t}” hangi kavramdır?", 'te')], 15, tavan=4),
 'zor': uret([k1_cikar, k1_carp, k1_model, k1_deger, k1_topla, kv(TE, "“{k}” için doğru açıklama hangisidir?", 'tek')], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_cevre, k1_model, k1_carp, k1_cikar], 15, tavan=4),
}

# ---------------- K2 Denklemler ve eşitsizlikler ----------------
def k2_bir(R):
    a = R.choice([i for i in range(-9, 10) if i not in (0, 1)]); x = R.randint(-9, 9); b = R.randint(-15, 15); c = a * x + b
    return q(f"{ifade(a, b)} = {ts(c)} denkleminin çözümü hangisidir?", f"x = {ts(x)}", sec(R, f"x = {ts(x)}", [f"x = {ts(-x)}" if x else "x = 1", f"x = {ts(x + 1)}", f"x = {ts(c - b)}", f"x = {ts(c + b)}"]), f"{ifade(a, 0)} = {ts(c)} − {pr(b)} = {ts(c - b)} → x = {ts(c - b)} ÷ {pr(a)} = {ts(x)}.")
def k2_iki(R):
    a, c = R.randint(2, 9), R.randint(1, 8)
    if a == c: raise Atla
    x = R.randint(-8, 8); b = R.randint(-12, 12); d = a * x + b - c * x
    return q(f"{ifade(a, b)} = {ifade(c, d)} denkleminin çözümü hangisidir?", f"x = {ts(x)}", sec(R, f"x = {ts(x)}", [f"x = {ts(-x)}" if x else "x = 2", f"x = {ts(x + 1)}", f"x = {ts(x - 1)}", f"x = {ts(d - b)}"]), f"x'ler bir tarafa: {ifade(a - c, 0)} = {ts(d)} − {pr(b)} = {ts(d - b)} → x = {ts(x)}.")
def k2_parantez(R):
    k = R.randint(2, 6); a = R.randint(1, 9); x = R.randint(-6, 9); c = k * (x - a)
    return q(f"{k}(x {MINUS} {a}) = {ts(c)} denkleminin çözümü hangisidir?", f"x = {ts(x)}", sec(R, f"x = {ts(x)}", [f"x = {ts(x - 2 * a)}", f"x = {ts(c // k - a)}", f"x = {ts(c - a)}", f"x = {ts(x + 1)}", f"x = {ts(x + 2)}"]), f"{k}x − {k * a} = {ts(c)} → {k}x = {ts(c + k * a)} → x = {ts(x)}.")
def k2_problem(R):
    tip = R.randint(0, 2)
    if tip == 0:
        x = R.randint(5, 30); a = R.randint(2, 5); b = R.randint(3, 20)
        s = f"Bir sayının {a} katının {b} fazlası {a * x + b}'dir.".replace(f"{a * x + b}'dir", ek(a * x + b, 'dir')) + " Bu sayı kaçtır?"; v = x; ac = f"{a}x + {b} = {a * x + b} → x = {x}."
    elif tip == 1:
        x = R.randint(5, 20); d = R.randint(2, 10)
        s = f"Ali'nin yaşı Ayşe'nin yaşından {d} fazladır. İkisinin yaşları toplamı {2 * x + d} ise Ayşe kaç yaşındadır?"; v = x; ac = f"x + (x + {d}) = {2 * x + d} → 2x = {2 * x} → x = {x}."
    else:
        x = R.randint(10, 40); n = R.randint(3, 6); k = R.randint(2, 4) * 5
        s = f"Bir kalem x TL ve bir defter kalemden {k} TL pahalıdır. {n} kalem ve 1 defter {n * x + x + k} TL ise bir kalem kaç TL'dir?"; v = x; ac = f"{n}x + x + {k} = {n * x + x + k} → {n + 1}x = {(n + 1) * x} → x = {x}."
    return q(s, str(v), sec(R, str(v), [str(v + 1), str(v - 1), str(v + 2), str(2 * v)]), ac)
def k2_esitsiz(R):
    a = R.randint(2, 6); x = R.randint(-5, 8); b = R.randint(-10, 10); c = a * x + b; op = R.choice(['<', '>', '≤', '≥'])
    d = f"x {op} {ts(x)}"; ters = {'<': '>', '>': '<', '≤': '≥', '≥': '≤'}[op]
    return q(f"{ifade(a, b)} {op} {ts(c)} eşitsizliğinin çözümü hangisidir?", d, sec(R, d, [f"x {ters} {ts(x)}", f"x {op} {ts(-x)}" if x else f"x {op} 1", f"x {op} {ts(c - b)}", f"x {op} {ts(x + 1)}"]), f"{ifade(a, 0)} {op} {ts(c - b)} → x {op} {ts(x)} (pozitif sayıya bölünce yön değişmez).")
def k2_esitsiz_neg(R):
    a = -R.randint(2, 6); x = R.randint(-5, 8); b = R.randint(-10, 10); c = a * x + b; op = R.choice(['<', '>'])
    ters = {'<': '>', '>': '<'}[op]; d = f"x {ters} {ts(x)}"
    return q(f"{ifade(a, b)} {op} {ts(c)} eşitsizliğinin çözümü hangisidir?", d, sec(R, d, [f"x {op} {ts(x)}", f"x {ters} {ts(-x)}" if x else f"x {ters} 1", f"x {op} {ts(-x)}" if x else f"x {op} 2", f"x {ters} {ts(x + 1)}"]), f"{ifade(a, 0)} {op} {ts(c - b)}; negatif sayıya ({ts(a)}) bölünce eşitsizlik yön değiştirir: {d}.")
def k2_en(R):
    a = R.randint(2, 6); b = R.randint(1, 15); m = R.randint(15, 60); x = (m - b) // a
    if (m - b) % a == 0: x -= 1
    return q(f"{a}x + {b} < {m} eşitsizliğini sağlayan en büyük tam sayı kaçtır?", str(x), sec(R, str(x), [str(x + 1), str(x - 1), str((m - b)), str(x + 2)]), f"{a}x < {m - b} → x < {od(Fr(m - b, a), 2)}; en büyük tam sayı {x}.")
def k2_kac(R):
    lo, hi = R.randint(-6, 2), R.randint(3, 9); a = R.randint(2, 4); b = R.randint(-5, 5)
    n = hi - lo + 1
    return q(f"{ts(a * lo + b)} ≤ {ifade(a, b)} ≤ {ts(a * hi + b)} eşitsizliğini sağlayan kaç x tam sayısı vardır?", str(n), sec(R, str(n), [str(n - 1), str(n + 1), str(n - 2), str(a * (hi - lo))]), f"Her taraftan {ts(b)} çıkar, {a}'ye böl: {ts(lo)} ≤ x ≤ {ts(hi)} → {n} tam sayı.")
K2_K = L([("Eşitsizliğin her iki tarafı negatif bir sayıyla çarpıldığında ne olur?", "Eşitsizlik yön değiştirir.", ["Hiçbir şey değişmez.", "Eşitsizlik eşitliğe dönüşür.", "Çözüm kümesi boş olur."], "Örnek: −x < 3 → x > −3."),
          ("x + 5 = 12 denkleminin çözümü kaçtır?", "7", ["17", "−7", "60"], "x = 12 − 5 = 7.")])
K2_C = L([("Bir eşitsizliğin çözümü sayı doğrusunda içi boş daireyle gösteriliyorsa bu ne anlama gelir?", "O sayı çözüme dahil değildir.", ["O sayı çözüme dahildir.", "Çözüm yoktur.", "Tüm sayılar çözümdür."], "< ve > için boş, ≤ ve ≥ için dolu daire kullanılır.")])
K[2] = {
 'kolay': uret(K2_K + [k2_bir, k2_parantez, k2_esitsiz, k2_problem], 15, tavan=4),
 'zor': uret([k2_iki, k2_parantez, k2_problem, k2_esitsiz, k2_esitsiz_neg, k2_bir], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_esitsiz_neg, k2_en, k2_kac, k2_iki, k2_problem], 15, tavan=3),
}

# ---------------- K3 Sayı özellikleri, ispat, algoritmalar ----------------
def k3_ardisik(R):
    n = R.choice([3, 4, 5]); bas = R.randint(-10, 30); t = sum(range(bas, bas + n))
    tip = R.choice(['en küçüğü', 'en büyüğü'])
    v = bas if tip == 'en küçüğü' else bas + n - 1
    return q(f"Ardışık {n} tam sayının toplamı {ts(t)} ise bu sayıların {tip} kaçtır?", ts(v), sec(R, ts(v), [ts(bas + 1), ts(bas + n - 2) if n > 2 else ts(v + 2), ts(v + 1), ts(v - 1), ts(bas + n)]), f"x + (x + 1) + … = {n}x + {n * (n - 1) // 2} = {ts(t)} → x = {ts(bas)}; sayılar {', '.join(ts(i) for i in range(bas, bas + n))}.")
def k3_cift(R):
    tip = R.choice([("İki çift sayının toplamı", "her zaman çifttir", "2a + 2b = 2(a + b)"), ("İki tek sayının toplamı", "her zaman çifttir", "(2a + 1) + (2b + 1) = 2(a + b + 1)"),
                    ("Bir tek ve bir çift sayının toplamı", "her zaman tektir", "2a + (2b + 1) = 2(a + b) + 1"), ("İki tek sayının çarpımı", "her zaman tektir", "(2a + 1)(2b + 1) = 2(2ab + a + b) + 1"),
                    ("Bir çift sayı ile herhangi bir tam sayının çarpımı", "her zaman çifttir", "2a · b = 2(ab)"), ("Ardışık iki tam sayının çarpımı", "her zaman çifttir", "biri mutlaka çifttir"),
                    ("Ardışık üç tam sayının toplamı", "her zaman 3'ün katıdır", "x + (x + 1) + (x + 2) = 3(x + 1)")])
    sec_ = ["her zaman çifttir", "her zaman tektir", "her zaman 3'ün katıdır", "bazen tek bazen çifttir"]
    return q(f"“{tip[0]} …” cümlesini doğru tamamlayan seçenek hangisidir?", tip[1], [s for s in sec_ if s != tip[1]], f"Gösterim: {tip[2]}.")
def k3_algo(R):
    x = R.randint(2, 9); a, b, c = R.randint(2, 5), R.randint(1, 9), R.randint(2, 4)
    v = ((x * a) + b) * c
    return q(f"Aşağıdaki algoritma uygulanıyor:<br>1. Bir sayı seç: {x}<br>2. Sayıyı {a} ile çarp.<br>3. Sonuca {b} ekle.<br>4. Çıkan sonucu {c} ile çarp.<br>5. Sonucu yaz.<br>Yazılan sonuç kaçtır?", str(v), sec(R, str(v), [str(x * a + b * c), str((x + b) * a * c), str(x * a * c), str(v + c)]), f"{x}·{a} = {x * a}; + {b} = {x * a + b}; ·{c} = {v}.")
def k3_algo_geri(R):
    x = R.randint(2, 15); a, b = R.randint(2, 6), R.randint(1, 15); v = a * x - b
    return q(f"Bir algoritmada seçilen sayı önce {a} ile çarpılıyor, sonra sonuçtan {b} çıkarılıyor. Çıktı {v} ise seçilen sayı kaçtır?", str(x), sec(R, str(x), [str(x + 1), str((v - b) // a) if (v - b) % a == 0 and (v - b) // a != x else str(x - 1), str(v + b), str(x + 2)]), f"Ters işlemler: {v} + {b} = {v + b}; {v + b} ÷ {a} = {x}.")
def k3_oruntu(R):
    a, d = R.randint(-5, 10), R.choice([i for i in range(-6, 8) if i])
    n = R.randint(10, 30); s = [a + d * i for i in range(5)]
    v = a + d * (n - 1); kural = ifade(d, a - d, 'n')
    return q(f"{', '.join(ts(x) for x in s)}, … örüntüsünün {n}. terimi kaçtır?", ts(v), sec(R, ts(v), [ts(v + d), ts(v - d), ts(a * n), ts(d * n)]), f"Genel terim {kural}; n = {n} için {ts(v)}.")
def k3_kural(R):
    a, d = R.randint(-5, 10), R.choice([i for i in range(-6, 8) if i not in (0, 1)])
    s = [a + d * i for i in range(4)]; v = ifade(d, a - d, 'n')
    return q(f"{', '.join(ts(x) for x in s)}, … örüntüsünün genel terimi (n. terim) hangisidir?", v, sec(R, v, [ifade(d, a, 'n'), ifade(a, d, 'n'), ifade(d, a + d, 'n'), ifade(-d, a - d, 'n')]), f"Ardışık terimler farkı {ts(d)} → {ts(d)}n; n = 1 için {ts(a)} olması için sabit {ts(a - d)}.")
IS = [("Bir tam sayının iki katı her zaman çifttir.", True, ""), ("İki tek sayının toplamı tektir.", False, "çifttir"), ("Ardışık iki tam sayıdan biri çifttir.", True, ""),
      ("Bir örnekte doğru olan önerme her zaman doğrudur.", False, "tek örnek ispat sayılmaz"), ("Bir önermenin yanlışlığını göstermek için bir karşı örnek yeterlidir.", True, ""),
      ("Çift sayıların karesi çifttir.", True, ""), ("Her asal sayı tektir.", False, "2 çift asal sayıdır"), ("Algoritma, bir problemi çözmek için izlenen sıralı adımlardır.", True, "")]
K3_K = L([("Bir problemi çözmek için izlenen sıralı ve açık adımlara ne ad verilir?", "Algoritma", ["Denklem", "Eşitsizlik", "Terim"], "Algoritma adım adım yönergedir."),
          ("“Her asal sayı tektir.” önermesini çürüten karşı örnek hangisidir?", "2", ["3", "9", "1"], "2 çift ve asaldır.")])
K[3] = {
 'kolay': uret(K3_K + [k3_algo, k3_oruntu, k3_cift, dogru_s(IS, DS("Sayı özellikleri"))], 15, tavan=4),
 'zor': uret([k3_ardisik, k3_algo_geri, k3_kural, k3_cift, k3_algo, dogru_s(IS, YS("Sayı özellikleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret([k3_ardisik, k3_kural, k3_algo_geri, k3_oruntu, oncul_s(IS), oncul_s(IS, 4), k2_en], 15, tavan=3),
}
U = {
 'kolay': uret([k1_topla, k1_deger, k1_benzer, k2_bir, k2_esitsiz, k3_algo, k3_oruntu], 20, tavan=3),
 'zor': uret([k1_cikar, k1_carp, k1_model, k2_iki, k2_parantez, k2_problem, k3_ardisik, k3_algo_geri, k3_cift], 20, tavan=3),
 'cokzor': uret([k1_cevre, k2_esitsiz_neg, k2_en, k2_kac, k3_kural, k3_ardisik, k3_algo_geri, oncul_s(IS, 4)], 20, tavan=3),
}
