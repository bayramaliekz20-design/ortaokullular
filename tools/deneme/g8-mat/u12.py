# 8. sınıf Matematik · 12. ünite: Geometrik Cisimler (π = 3 alınacaktır)
K = {}
TAB = {3: "üçgen", 4: "kare", 5: "beşgen", 6: "altıgen", 8: "sekizgen"}
# ---------------- K1 Prizmalar ----------------
def p_sayi(R):
    n = R.choice(list(TAB)); tip = R.choice(['yüz', 'köşe', 'ayrıt']); v = {'yüz': n + 2, 'köşe': 2 * n, 'ayrıt': 3 * n}[tip]
    return q(f"Tabanı {TAB[n]} olan dik prizmanın kaç {tip}ı vardır?" if tip != 'köşe' else f"Tabanı {TAB[n]} olan dik prizmanın kaç köşesi vardır?", str(v), sec(R, str(v), [str(n + 2), str(2 * n), str(3 * n), str(n + 1), str(4 * n)]), f"n = {n}: yüz n + 2 = {n + 2}, köşe 2n = {2 * n}, ayrıt 3n = {3 * n}.")
def p_kare_hacim(R):
    a, h = R.randint(2, 10), R.randint(3, 15)
    return q(f"Taban ayrıtı {a} cm, yüksekliği {h} cm olan kare dik prizmanın hacmi kaç cm³tür?", str(a * a * h), sec(R, str(a * a * h), [str(a * h), str(2 * a * a + 4 * a * h), str(a * a * h * 2), str(a * a + h)]), f"V = taban alanı × yükseklik = {a * a} · {h} = {a * a * h} cm³.")
def p_kare_alan(R):
    a, h = R.randint(2, 10), R.randint(3, 15); v = 2 * a * a + 4 * a * h
    return q(f"Taban ayrıtı {a} cm, yüksekliği {h} cm olan kare dik prizmanın yüzey alanı kaç cm²dir?", str(v), sec(R, str(v), [str(a * a * h), str(a * a + 4 * a * h), str(2 * a * a + 2 * a * h), str(v + 2 * a * a)]), f"2 · {a}² + 4 · {a} · {h} = {2 * a * a} + {4 * a * h} = {v} cm².")
def p_dik(R):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(2, 12); tip = R.choice(['hacmi', 'yüzey alanı'])
    v = a * b * c if tip == 'hacmi' else 2 * (a * b + a * c + b * c); bir = "cm³" if tip == 'hacmi' else "cm²"
    return q(f"Boyutları {a} cm, {b} cm ve {c} cm olan dikdörtgenler prizmasının {tip} kaç {bir}dir?", str(v), sec(R, str(v), [str(a * b * c if tip != 'hacmi' else 2 * (a * b + a * c + b * c)), str(a * b + a * c + b * c), str(a + b + c), str(v + 2 * a * b)]), f"{'V = ' + str(a) + '·' + str(b) + '·' + str(c) if tip == 'hacmi' else 'A = 2(' + str(a * b) + ' + ' + str(a * c) + ' + ' + str(b * c) + ')'} = {v} {bir}.")
def p_ucgen(R):
    a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13)]); h = R.randint(4, 12)
    tip = R.choice(['hacim', 'alan'])
    if tip == 'hacim':
        v = a * b // 2 * h if a * b % 2 == 0 else None
        return q(f"Tabanı dik kenarları {a} cm ve {b} cm olan dik üçgen, yüksekliği {h} cm olan dik üçgen prizmanın hacmi kaç cm³tür?", str(v), sec(R, str(v), [str(a * b * h), str((a + b + c) * h), str(v + h), str(a * b // 2 + h)]), f"Taban alanı {a}·{b} ÷ 2 = {a * b // 2}; V = {a * b // 2} · {h} = {v} cm³.")
    v = a * b + (a + b + c) * h
    return q(f"Tabanı kenarları {a}, {b}, {c} cm olan dik üçgen ve yüksekliği {h} cm olan dik üçgen prizmanın yüzey alanı kaç cm²dir?", str(v), sec(R, str(v), [str((a + b + c) * h), str(a * b // 2 + (a + b + c) * h), str(a * b * h // 2), str(v + a * b)]), f"2 taban: 2 · {a * b // 2} = {a * b}; yanal alan: ({a} + {b} + {c}) · {h} = {(a + b + c) * h}; toplam {v} cm².")
def p_su(R):
    a, b = R.randint(2, 6) * 10, R.randint(2, 5) * 10; h = R.randint(2, 8) * 5; L_ = a * b * h // 1000
    if a * b * h % 1000: raise Atla
    return q(f"Taban boyutları {a} cm ve {b} cm olan dikdörtgenler prizması biçimindeki bir akvaryuma {h} cm yüksekliğinde su konuluyor. Akvaryumdaki su kaç litredir? (1 L = 1000 cm³)", f"{L_} L", sec(R, f"{L_} L", [f"{L_ * 10} L", f"{a * b * h} L", f"{L_ // 2 if L_ % 2 == 0 else L_ + 1} L", f"{L_ + 5} L"]), f"{a}·{b}·{h} = {sayi(a * b * h)} cm³ = {L_} L.")
NE1 = [("Küp, bütün ayrıtları eşit olan kare prizmadır.", True, ""), ("Prizmanın hacmi taban alanı ile yüksekliğin çarpımıdır.", True, ""), ("Üçgen prizmanın 5 köşesi vardır.", False, "6 köşesi vardır"),
       ("Dik prizmaların yan yüzleri dikdörtgendir.", True, ""), ("Altıgen prizmanın 12 ayrıtı vardır.", False, "18 ayrıtı vardır"), ("Prizmanın tabanları birbirine eş ve paraleldir.", True, ""),
       ("Yüzey alanı, açınımdaki tüm yüzlerin alanları toplamıdır.", True, ""), ("Kare prizmanın bütün yüzleri karedir.", False, "yalnızca küpte öyledir"), ("1 dm³ = 1 L'dir.", True, "")]
K[1] = {
 'kolay': uret([p_sayi, p_kare_hacim, p_dik, dogru_s(NE1, DS("Prizmalar"))], 15, tavan=5),
 'zor': uret([p_kare_alan, p_ucgen, p_dik, p_su, dogru_s(NE1, YS("Prizmalar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Bir ayrıtı 6 cm olan küp biçimindeki kutuya, ayrıtı 2 cm olan küp şekerlerden en fazla kaç tane sığar?", "27", ["9", "36", "18"], "(6 ÷ 2)³ = 27.")]) + [p_ucgen, p_su, p_kare_alan, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Silindir ----------------
def s_hacim(R):
    r, h = R.randint(1, 10), R.randint(2, 15); v = 3 * r * r * h
    return q(f"Taban yarıçapı {r} cm, yüksekliği {h} cm olan dik dairesel silindirin hacmi kaç cm³tür? (π = 3)", sayi(v), sec(R, sayi(v), [sayi(3 * 2 * r * h), sayi(3 * r * h), sayi(v * 2), sayi(3 * r * r + h)]), f"V = π r² h = 3 · {r * r} · {h} = {sayi(v)} cm³.")
def s_yanal(R):
    r, h = R.randint(1, 10), R.randint(2, 15); v = 2 * 3 * r * h
    return q(f"Taban yarıçapı {r} cm, yüksekliği {h} cm olan silindirin yanal alanı kaç cm²dir? (π = 3)", sayi(v), sec(R, sayi(v), [sayi(3 * r * r * h), sayi(3 * r * h), sayi(v + 2 * 3 * r * r), sayi(2 * r * h)]), f"Yanal alan = 2πrh = 2 · 3 · {r} · {h} = {sayi(v)} cm².")
def s_yuzey(R):
    r, h = R.randint(1, 8), R.randint(2, 12); v = 2 * 3 * r * r + 2 * 3 * r * h
    return q(f"Taban yarıçapı {r} cm, yüksekliği {h} cm olan silindirin yüzey alanı kaç cm²dir? (π = 3)", sayi(v), sec(R, sayi(v), [sayi(2 * 3 * r * h), sayi(3 * r * r + 2 * 3 * r * h), sayi(3 * r * r * h), sayi(v + 6)]), f"2πr² + 2πrh = {6 * r * r} + {6 * r * h} = {sayi(v)} cm².")
def s_acinim(R):
    r = R.randint(2, 10); h = R.randint(3, 15); u = 2 * 3 * r
    return q(f"Taban yarıçapı {r} cm olan bir silindirin açınımındaki dikdörtgenin kenarlarından biri {h} cm'dir. Diğer kenarı kaç cm'dir? (π = 3)", str(u), sec(R, str(u), [str(3 * r), str(3 * r * r), str(u + h), str(2 * r)]), f"Dikdörtgenin diğer kenarı taban çevresidir: 2πr = {u} cm.")
def s_h(R):
    r, h = R.randint(1, 8), R.randint(2, 12); v = 3 * r * r * h
    return q(f"Hacmi {sayi(v)} cm³ ve taban yarıçapı {r} cm olan silindirin yüksekliği kaç cm'dir? (π = 3)", str(h), sec(R, str(h), [str(h + 1), str(h * 2), str(v // (3 * r)) if v % (3 * r) == 0 else str(h + 3), str(h - 1) if h > 1 else str(h + 4)]), f"h = V ÷ (π r²) = {sayi(v)} ÷ {3 * r * r} = {h} cm.")
def s_kat(R):
    k = R.choice([2, 3]); tip = R.choice(['yarıçap', 'yükseklik'])
    v = k * k if tip == 'yarıçap' else k
    return q(f"Bir silindirin yalnızca {tip}ı {k} katına çıkarılırsa hacmi kaç katına çıkar?", str(v), sec(R, str(v), [str(k), str(k * k), str(k ** 3), str(2 * k)]), f"V = π r² h; {'r karesiyle' if tip == 'yarıçap' else 'h ile doğru'} orantılıdır → {v} katı.")
NE2 = [("Silindirin hacmi π r² h ile bulunur.", True, ""), ("Silindirin açınımında iki daire ve bir dikdörtgen bulunur.", True, ""), ("Silindirin köşesi vardır.", False, "köşesi yoktur"),
       ("Açınımdaki dikdörtgenin bir kenarı taban çevresine eşittir.", True, ""), ("Silindirin yanal alanı π r h'dir.", False, "2π r h'dir"), ("Silindirin iki tabanı eş dairelerdir.", True, ""),
       ("Yarıçap iki katına çıkarsa hacim iki katına çıkar.", False, "dört katına çıkar"), ("Silindirin yüksekliği, tabanlar arasındaki dik uzaklıktır.", True, "")]
K[2] = {
 'kolay': uret([s_hacim, s_yanal, s_acinim, dogru_s(NE2, DS("Silindir"))], 15, tavan=5),
 'zor': uret([s_yuzey, s_h, s_hacim, s_kat, dogru_s(NE2, YS("Silindir"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Taban yarıçapı 5 cm, yüksekliği 20 cm olan silindir biçimindeki bir bardak tamamen doludur. Bu su, taban yarıçapı 10 cm olan silindir biçimindeki bir kaba boşaltılırsa su kaç cm yükselir? (π = 3)", "5", ["10", "4", "2,5"], "V = 3 · 25 · 20 = 1500; 1500 ÷ (3 · 100) = 5 cm.")]) + [s_h, s_yuzey, s_kat, oncul_s(NE2, 4)], 15, tavan=5),
}
# ---------------- K3 Piramit ve koni ----------------
def py_sayi(R):
    n = R.choice(list(TAB)); tip = R.choice(['yüz', 'köşe', 'ayrıt']); v = {'yüz': n + 1, 'köşe': n + 1, 'ayrıt': 2 * n}[tip]
    return q(f"Tabanı {TAB[n]} olan piramidin kaç {'köşesi' if tip == 'köşe' else tip + 'ı'} vardır?", str(v), sec(R, str(v), [str(n + 2), str(2 * n), str(3 * n), str(n), str(n + 1)]), f"n = {n}: yüz n + 1 = {n + 1}, köşe n + 1 = {n + 1}, ayrıt 2n = {2 * n}.")
CK = {"piramit": ["Yan yüzleri üçgendir", "Tabanı bir çokgendir ve tepe noktası vardır", "Ayrıt sayısı taban kenar sayısının 2 katıdır"],
      "koni": ["Tabanı dairedir ve bir tepe noktası vardır", "Açınımında bir daire ve bir daire dilimi bulunur", "Ana doğruları tepe noktasında birleşir"],
      "prizma": ["İki tabanı eş ve paralel çokgenlerdir", "Dik olanlarında yan yüzler dikdörtgendir", "Ayrıt sayısı taban kenar sayısının 3 katıdır"],
      "silindir": ["İki tabanı eş ve paralel dairelerdir", "Açınımında iki daire ve bir dikdörtgen bulunur", "Köşesi ve ayrıtı yoktur"]}
def py_ana(R):
    r, h, l = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]); tip = R.choice(['l', 'h'])
    if tip == 'l':
        return q(f"Taban yarıçapı {r} cm, yüksekliği {h} cm olan dik dairesel koninin ana doğrusunun uzunluğu kaç cm'dir?", str(l), sec(R, str(l), [str(r + h), str(l + 1), str(h), str(l - 1)]), f"Ana doğru = √({r}² + {h}²) = {l} cm.")
    return q(f"Ana doğrusu {l} cm, taban yarıçapı {r} cm olan dik koninin yüksekliği kaç cm'dir?", str(h), sec(R, str(h), [str(l - r), str(h + 1), str(r), str(l + r)]), f"h = √({l}² − {r}²) = {h} cm.")
def py_kare(R):
    a = R.randint(2, 10); hy = R.randint(3, 12)
    if (a * hy) % 1: raise Atla
    v = a * a + 4 * a * hy // 2
    return q(f"Taban ayrıtı {a} cm, yan yüzlerinin yüksekliği (yan yüz yüksekliği) {hy} cm olan kare piramidin yüzey alanı kaç cm²dir?", str(v), sec(R, str(v), [str(a * a + 4 * a * hy), str(4 * a * hy // 2), str(a * a + a * hy), str(v + a * a)]), f"Taban {a * a} + 4 üçgen · ({a} · {hy} ÷ 2) = {a * a} + {2 * a * hy} = {v} cm².")
NE3 = [("Koninin bir tepe noktası vardır.", True, ""), ("Piramidin yan yüzleri dikdörtgendir.", False, "üçgendir"), ("Koninin açınımında bir daire dilimi bulunur.", True, ""),
       ("Kare piramidin 5 yüzü vardır.", True, ""), ("Koninin tabanı bir çokgendir.", False, "dairedir"), ("Dik konide yükseklik, yarıçap ve ana doğru bir dik üçgen oluşturur.", True, ""),
       ("Üçgen piramidin 6 ayrıtı vardır.", True, ""), ("Piramidin iki tabanı vardır.", False, "bir tabanı vardır")]
K[3] = {
 'kolay': uret([py_sayi, gs(CK, "“{x}” özelliği hangi cisme aittir?", ekstra=["küre"]), dogru_s(NE3, DS("Piramit ve koni"))], 15, tavan=5),
 'zor': uret([py_ana, py_kare, py_sayi, gh(CK, "Aşağıdakilerden hangisi {g} için söylenir?"), dogru_s(NE3, YS("Piramit ve koni"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Bir piramidin ayrıt sayısı 16'dır. Bu piramidin kaç yüzü vardır?", "9", ["8", "10", "16"], "2n = 16 → n = 8 (sekizgen taban); yüz n + 1 = 9.")]) + [py_kare, py_ana, gh(CK, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True), oncul_s(NE3, 4)], 15, tavan=5),
}
NEU = NE1 + NE2 + NE3
U = {
 'kolay': uret([p_sayi, p_kare_hacim, s_hacim, s_yanal, py_sayi, p_dik], 20, tavan=4),
 'zor': uret([p_kare_alan, p_ucgen, s_yuzey, s_h, py_ana, py_kare, p_dik, dogru_s(NEU, DS("Geometrik cisimler"))], 20, tavan=4),
 'cokzor': uret([p_su, s_kat, s_h, py_kare, p_ucgen, oncul_s(NEU, 4)], 20, tavan=4),
}
