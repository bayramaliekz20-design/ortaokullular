# 8. sınıf Matematik · 9. ünite: Üçgenler
K = {}
# ---------------- K1 Yardımcı elemanlar, kenar ve açı ilişkileri ----------------
def u_esitsiz(R):
    a, b = R.randint(3, 15), R.randint(3, 15); lo, hi = abs(a - b) + 1, a + b - 1; v = hi - lo + 1
    return q(f"Bir üçgenin iki kenarının uzunluğu {a} cm ve {b} cm'dir. Üçüncü kenarın uzunluğu cm cinsinden bir tam sayı ise kaç farklı değer alabilir?", str(v), sec(R, str(v), [str(v + 1), str(v + 2), str(v - 1), str(a + b)]), f"{abs(a - b)} < x < {a + b} → x = {lo}, …, {hi}: {v} değer.")
def u_olur(R):
    a, b = R.randint(3, 12), R.randint(3, 12); c = R.randint(abs(a - b) + 1, a + b - 1)
    yan = [(a, b, a + b), (a, b, a + b + R.randint(1, 5)), (a, b, abs(a - b)) if a != b else (a, b, 2 * a + 3), (1, 2, 3 + R.randint(0, 3))]
    yan = [t for t in yan if not (t[0] + t[1] > t[2] and t[0] + t[2] > t[1] and t[1] + t[2] > t[0])]
    if len(yan) < 3: raise Atla
    f = lambda t: f"{t[0]} cm, {t[1]} cm, {t[2]} cm"
    return q("Aşağıdaki uzunluklardan hangileriyle bir üçgen oluşturulabilir?", f((a, b, c)), [f(t) for t in yan[:3]], f"Her kenar diğer ikisinin toplamından küçük, farkından büyük olmalıdır: {f((a, b, c))} uygundur.")
def u_aci_kenar(R):
    A, B = R.sample(range(30, 100), 2); C = 180 - A - B
    if C <= 10 or len({A, B, C}) < 3: raise Atla
    ac = {'a': A, 'b': B, 'c': C}; tip = R.choice(['en uzun', 'en kısa'])
    k = max(ac, key=ac.get) if tip == 'en uzun' else min(ac, key=ac.get)
    d = {'a': "[BC]", 'b': "[AC]", 'c': "[AB]"}
    return q(f"ABC üçgeninde m(Â) = {A}°, m(B̂) = {B}°'dir. Bu üçgenin {tip} kenarı hangisidir?", d[k], [x for x in d.values() if x != d[k]] + ["Belirlenemez"], f"m(Ĉ) = {C}°. Büyük açının karşısında büyük kenar bulunur; {tip} kenar {d[k]}.")
def u_sira(R):
    A, B = R.sample(range(25, 110), 2); C = 180 - A - B
    if C <= 10 or len({A, B, C}) < 3: raise Atla
    ks = sorted([(A, 'a'), (B, 'b'), (C, 'c')]); d = " < ".join(x[1] for x in ks)
    tum = ["a < b < c", "a < c < b", "b < a < c", "b < c < a", "c < a < b", "c < b < a"]
    return q(f"ABC üçgeninde m(Â) = {A}°, m(B̂) = {B}°'dir. Kenar uzunlukları a, b, c (sırasıyla A, B, C köşelerinin karşısındaki kenarlar) için hangi sıralama doğrudur?", d, R.sample([t for t in tum if t != d], 3), f"m(Ĉ) = {C}°; açılar sıralaması kenarlar sıralamasıyla aynıdır: {d}.")
def u_kenarortay(R):
    a = 2 * R.randint(3, 20)
    return q(f"ABC üçgeninde [AD] kenarortaydır. |BC| = {a} cm ise |BD| kaç cm'dir?", str(a // 2), sec(R, str(a // 2), [str(a), str(a // 2 + 1), str(a // 2 - 1), str(a * 2)]), f"Kenarortay karşı kenarı ikiye böler: {a // 2} cm.")
def u_aciortay(R):
    b, c = R.randint(30, 80), R.randint(30, 80); a = 180 - b - c
    if a < 20 or a % 2: raise Atla
    v = 180 - c - a // 2
    return q(f"ABC üçgeninde m(B̂) = {b}°, m(Ĉ) = {c}°'dir. A açısının açıortayı [BC]'yi D noktasında kesiyor. m(ADC) kaç derecedir?", f"{v}°", sec(R, f"{v}°", [f"{x}°" for x in [a // 2, 180 - b - a // 2, a, v + 10] if x != v and x > 0]), f"m(Â) = {a}°; m(DAC) = {a // 2}°; m(ADC) = 180° − {c}° − {a // 2}° = {v}°.")
def u_yukseklik(R):
    b = R.randint(25, 70)
    return q(f"ABC üçgeninde [AH] yüksekliktir. m(ABC) = {b}° ise m(BAH) kaç derecedir?", f"{90 - b}°", sec(R, f"{90 - b}°", [f"{b}°", f"{180 - b}°", f"{90 + b}°" if 90 + b < 180 else f"{b // 2}°", f"{100 - b}°"]), f"ABH dik üçgeninde 180° − 90° − {b}° = {90 - b}°.")
def u_dis(R):
    a, b = R.randint(30, 80), R.randint(30, 80)
    if a + b >= 170: raise Atla
    return q(f"Bir üçgenin iki iç açısı {a}° ve {b}°'dir. Üçüncü köşedeki dış açı kaç derecedir?", f"{a + b}°", sec(R, f"{a + b}°", [f"{180 - a - b}°", f"{180 - a}°", f"{180 - b}°", f"{a + b + 10}°"]), f"Dış açı, kendisine komşu olmayan iki iç açının toplamıdır: {a + b}°.")
NE1 = [("Bir üçgende büyük açının karşısında büyük kenar bulunur.", True, ""), ("Üçgenin bir kenarı diğer iki kenarın toplamından büyük olabilir.", False, "toplamından küçük olmalıdır"),
       ("Kenarortay karşı kenarı iki eş parçaya ayırır.", True, ""), ("Açıortay karşı kenara her zaman diktir.", False, "bu yüksekliğin özelliğidir"), ("Üçgenin iç açıları toplamı 180°'dir.", True, ""),
       ("Dış açı, komşu olmayan iki iç açının toplamına eşittir.", True, ""), ("3 cm, 4 cm, 8 cm uzunluklarıyla üçgen çizilebilir.", False, "3 + 4 < 8 olduğu için çizilemez"), ("Eşkenar üçgende tüm açılar 60°'dir.", True, ""),
       ("Yükseklik, köşeden karşı kenara çizilen dik doğru parçasıdır.", True, ""), ("Bir üçgende en küçük kenarın karşısında en büyük açı bulunur.", False, "en küçük açı bulunur")]
K[1] = {
 'kolay': uret([u_kenarortay, u_dis, u_aci_kenar, dogru_s(NE1, DS("Üçgende kenar ve açı"))], 15, tavan=5),
 'zor': uret([u_esitsiz, u_olur, u_aciortay, u_yukseklik, u_aci_kenar, dogru_s(NE1, YS("Üçgenler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(L([("Bir ikizkenar üçgenin iki kenarı 4 cm ve 9 cm'dir. Bu üçgenin çevresi kaç cm'dir?", "22", ["17", "26", "13"], "Kenarlar 4, 4, 9 olamaz (4 + 4 < 9); 9, 9, 4 olmalı → çevre 22 cm.")]) + [u_sira, u_esitsiz, u_aciortay, u_olur, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Üçgen inşası ve Pisagor ----------------
PIS = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (12, 16, 20), (15, 20, 25), (20, 21, 29), (9, 40, 41), (10, 24, 26), (12, 35, 37)]
def p_hip(R):
    a, b, c = R.choice(PIS)
    return q(f"Dik kenarları {a} cm ve {b} cm olan dik üçgenin hipotenüsü kaç cm'dir?", str(c), sec(R, str(c), [str(a + b), str(c + 1), str(c - 1), str(b + 1)]), f"{a}² + {b}² = {a * a} + {b * b} = {c * c} → {c} cm.")
def p_dik(R):
    a, b, c = R.choice(PIS)
    return q(f"Bir dik üçgende hipotenüs {c} cm, dik kenarlardan biri {a} cm'dir. Diğer dik kenar kaç cm'dir?", str(b), sec(R, str(b), [str(c - a), str(b + 1), str(b - 1), str(c + a)]), f"{c}² − {a}² = {c * c - a * a} → {b} cm.")
def p_merdiven(R):
    a, b, c = R.choice(PIS); k = R.choice([1, 1, 2]) if c < 15 else 1
    if c * k > 30: raise Atla
    return q(f"{c * k} m uzunluğundaki bir merdiven, alt ucu duvardan {a * k} m uzakta olacak biçimde duvara dayanıyor. Merdivenin üst ucu yerden kaç m yüksektedir?", str(b * k), sec(R, str(b * k), [str((c - a) * k), str(b * k + 1), str(c * k + a * k), str(b * k - 1)]), f"{c * k}² − {a * k}² = {(b * k) ** 2} → {b * k} m.")
def p_dikmi(R):
    t = R.choice(PIS); u = list(t); u[R.randrange(3)] += R.choice([-1, 1])
    yan = []
    while len(yan) < 3:
        x = list(R.choice(PIS)); x[R.randrange(3)] += R.choice([-2, -1, 1, 2])
        if x[0] ** 2 + x[1] ** 2 != x[2] ** 2 and tuple(x) not in [tuple(y) for y in yan]: yan.append(x)
    f = lambda x: f"{x[0]}, {x[1]}, {x[2]}"
    return q("Aşağıdaki uzunluklardan hangisi bir dik üçgenin kenar uzunlukları olabilir?", f(t), [f(x) for x in yan], f"{t[0]}² + {t[1]}² = {t[2]}² sağlanır.")
def p_kosegen(R):
    a, b, c = R.choice(PIS)
    return q(f"Kenarları {a} cm ve {b} cm olan dikdörtgenin köşegeni kaç cm'dir?", str(c), sec(R, str(c), [str(a + b), str(c + 2), str(c - 2), str(2 * c)]), f"Köşegen hipotenüstür: √({a}² + {b}²) = {c} cm.")
def p_kok(R):
    a, b = R.randint(1, 7), R.randint(1, 7)
    n = a * a + b * b; k, m = kare_ay(n)
    if m == 1: raise Atla
    v = kok_s(n)
    return q(f"Dik kenarları {a} birim ve {b} birim olan dik üçgenin hipotenüsü kaç birimdir?", v, sec(R, v, [kok(n + 1), str(a + b), kok(a + b), kok(n - 1)]), f"{a}² + {b}² = {n} → hipotenüs {v}.")
def p_koordinat(R):
    a, b, c = R.choice(PIS[:6]); x1, y1 = R.randint(-4, 4), R.randint(-4, 4); sx, sy = R.choice([1, -1]), R.choice([1, -1])
    x2, y2 = x1 + sx * a, y1 + sy * b
    return q(f"Koordinat düzleminde A({ts(x1)}, {ts(y1)}) ve B({ts(x2)}, {ts(y2)}) noktaları arasındaki uzaklık kaç birimdir?", str(c), sec(R, str(c), [str(a + b), str(c + 1), str(c - 1), str(abs(x2 - x1) + abs(y2 - y1) - 1)]), f"Yatay {a}, dikey {b} birim → √({a}² + {b}²) = {c}.")
def p_insa(R):
    t = R.choice([("üç kenar uzunluğu", True), ("iki kenar ve bu kenarlar arasındaki açı", True), ("bir kenar ve bu kenara komşu iki açı", True), ("yalnızca üç açı", False), ("yalnızca iki kenar", False), ("bir kenar ve bir açı", False)])
    if ('pi', t[0]) in KUL: raise Atla
    KUL.add(('pi', t[0]))
    v = "Tek bir üçgen çizilebilir" if t[1] else "Tek bir üçgen belirlenemez"
    return q(f"Bir üçgenin {t[0]} verildiğinde ne söylenebilir?", v, ["Tek bir üçgen çizilebilir" if not t[1] else "Tek bir üçgen belirlenemez", "Hiçbir üçgen çizilemez", "Her zaman eşkenar üçgen oluşur"], f"{t[0].capitalize()} verilirse: {v.lower()}.")
NE2 = [("Dik üçgende hipotenüs en uzun kenardır.", True, ""), ("Pisagor bağıntısı her üçgende geçerlidir.", False, "yalnızca dik üçgenlerde geçerlidir"), ("a² + b² = c² ise üçgen dik üçgendir.", True, ""),
       ("Hipotenüs dik açının karşısındaki kenardır.", True, ""), ("3, 4, 5 bir Pisagor üçlüsüdür.", True, ""), ("Üç açısı verilen üçgen tek türlü çizilir.", False, "benzer sonsuz üçgen çizilebilir"),
       ("Dik kenarları 6 ve 8 olan üçgenin hipotenüsü 14'tür.", False, "10'dur"), ("İki kenarı ve aralarındaki açısı verilen üçgen tek türlü çizilir.", True, ""), ("Bir Pisagor üçlüsünün katları da Pisagor üçlüsüdür.", True, "")]
K[2] = {
 'kolay': uret([p_hip, p_dik, p_kosegen, dogru_s(NE2, DS("Pisagor bağıntısı"))], 15, tavan=5),
 'zor': uret([p_merdiven, p_dikmi, p_insa, p_kok, p_hip, dogru_s(NE2, YS("Pisagor"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(L([("Bir gemi limandan çıkıp 12 km doğuya, sonra 9 km kuzeye, sonra 4 km doğuya gidiyor. Gemi limandan kuşbakışı kaç km uzaktadır?", "√337", ["25", "√225", "17"], "Toplam doğu 16, kuzey 9 km: √(16² + 9²) = √(256 + 81) = √337 km.")])
                + [p_koordinat, p_kok, p_merdiven, p_dikmi, oncul_s(NE2, 4)], 15, tavan=4),
}
NEU = NE1 + NE2
U = {
 'kolay': uret([u_kenarortay, u_dis, p_hip, p_dik, p_kosegen, u_aci_kenar], 20, tavan=4),
 'zor': uret([u_esitsiz, u_olur, u_aciortay, p_merdiven, p_dikmi, p_insa, dogru_s(NEU, YS("Üçgenler"), yanlis=True)], 20, tavan=3),
 'cokzor': uret([u_sira, p_koordinat, p_kok, u_esitsiz, u_aciortay, oncul_s(NEU, 4)], 20, tavan=4),
}
