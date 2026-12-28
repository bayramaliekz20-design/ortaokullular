# 8. sınıf Matematik · 10. ünite: Eşlik ve Benzerlik
K = {}
def b_oran(R):
    k = Fr(R.choice([2, 3, 4, 5, 3, 5]), R.choice([1, 2, 3])); a, b = R.randint(2, 9), R.randint(2, 9)
    if k == 1 or (a * k).denominator != 1 or (b * k).denominator != 1: raise Atla
    A, B = int(a * k), int(b * k)
    return q(f"Kenarları {a} cm ve {b} cm olan bir dikdörtgen ile kenarları {A} cm ve {B} cm olan bir dikdörtgen benzerdir. Benzerlik oranı (büyüğün küçüğe oranı) kaçtır?", kesF(k), sec(R, kesF(k), [kesF(1 / k), kesF(k + 1), kesF(k * k), kesF(k - Fr(1, 2))]), f"{A} ÷ {a} = {kesF(k)}.")
def b_kenar(R):
    k = R.choice([2, 3, 4, Fr(3, 2), Fr(5, 2)]); a, b = R.randint(2, 10), R.randint(2, 10)
    if (a * k).denominator != 1 or (b * k).denominator != 1 or a == b: raise Atla
    A, B = int(a * k), int(b * k)
    return q(f"ABC ∼ DEF üçgenlerinde |AB| = {a} cm, |BC| = {b} cm ve |DE| = {A} cm'dir. |EF| kaç cm'dir?", str(B), sec(R, str(B), [str(b + A - a), str(B + 1), str(B - 1) if B > 1 else str(B + 2), str(a * b)]), f"Oran {A}/{a} = {kesF(k)}; |EF| = {b} · {kesF(k)} = {B}.")
def b_cevre(R):
    k = R.choice([2, 3, 4, 5]); c = R.randint(8, 30)
    return q(f"Benzerlik oranı {k} olan iki benzer çokgenden küçüğünün çevresi {c} cm'dir. Büyüğünün çevresi kaç cm'dir?", str(c * k), sec(R, str(c * k), [str(c * k * k), str(c + k), str(c * k + k), str(c * 2 * k)]), f"Çevreler benzerlik oranıyla orantılıdır: {c} · {k} = {c * k}.")
def b_alan(R):
    k = R.choice([2, 3, 4]); A = R.randint(3, 20)
    return q(f"Benzerlik oranı {k} olan iki benzer üçgenden küçüğünün alanı {A} cm² ise büyüğünün alanı kaç cm²dir?", str(A * k * k), sec(R, str(A * k * k), [str(A * k), str(A * k * k * k), str(A + k * k), str(A * 2 * k)]), f"Alanlar oranı benzerlik oranının karesidir: {A} · {k * k} = {A * k * k}.")
def b_golge(R):
    h, g = R.randint(2, 6) * 10, R.randint(1, 5) * 10; G = R.randint(2, 9) * g
    H = Fr(h * G, g)
    if H.denominator != 1: raise Atla
    return q(f"Boyu {h} cm olan bir çubuğun gölgesi {g} cm iken aynı anda bir ağacın gölgesi {G} cm'dir. Ağacın boyu kaç cm'dir?", sayi(int(H)), sec(R, sayi(int(H)), [sayi(G), sayi(int(H) + h), sayi(h * g), sayi(int(H) // 2)]), f"Benzer üçgenler: {h}/{g} = x/{G} → x = {sayi(int(H))} cm.")
def b_es(R):
    a, b, c = R.sample(range(30, 100), 2) + [0]; c = 180 - a - b
    if c <= 10: raise Atla
    return q(f"ABC ≅ DEF üçgenlerinde m(Â) = {a}° ve m(B̂) = {b}°'dir. m(F̂) kaç derecedir?", f"{c}°", sec(R, f"{c}°", [f"{a}°", f"{b}°", f"{180 - a}°", f"{c + 10}°"]), f"Eş üçgenlerde karşılık açılar eşittir: m(F̂) = m(Ĉ) = 180° − {a}° − {b}° = {c}°.")
def b_harita(R):
    o = R.choice([1000, 2000, 5000, 10000, 50000, 100000]); cm = R.randint(2, 15); m = cm * o / 100
    v = sayi(int(m)) + " m" if m < 1000 else od(m / 1000) + " km"
    yan = [sayi(int(m * 10)) + " m" if m * 10 < 1000 else od(m / 100) + " km", sayi(int(m / 10)) + " m", od(m / 1000 * 100) + " km" if m >= 1000 else sayi(int(m * 100)) + " m", sayi(cm * o) + " m"]
    return q(f"Ölçeği 1 : {sayi(o)} olan bir haritada iki şehir arası {cm} cm'dir. Gerçek uzaklık kaçtır?", v, sec(R, v, yan), f"{cm} · {sayi(o)} = {sayi(cm * o)} cm = {v}.")
GE = {"Eş şekiller": ["Aynı kalıptan çıkmış iki madeni para", "Bir kâğıttan aynı anda kesilen iki yaprak", "Karşılıklı kenarları ve açıları eşit iki üçgen"],
      "Benzer (eş olmayan) şekiller": ["Bir fotoğraf ve onun büyütülmüş baskısı", "Bir harita ve gösterdiği bölge", "Bir maket ile gerçek bina"]}
NE = [("Eş şekiller aynı zamanda benzerdir.", True, ""), ("Benzer şekiller her zaman eştir.", False, "benzerlik oranı 1 ise eştir"), ("Benzer çokgenlerde karşılıklı açılar eşittir.", True, ""),
      ("Benzer çokgenlerde karşılıklı kenarlar orantılıdır.", True, ""), ("Bütün kareler birbirine benzerdir.", True, ""), ("Bütün dikdörtgenler birbirine benzerdir.", False, "kenar oranları farklı olabilir"),
      ("Bütün eşkenar üçgenler birbirine benzerdir.", True, ""), ("Benzerlik oranı 2 ise alanlar oranı da 2'dir.", False, "alanlar oranı 4'tür"), ("Eş üçgenlerin çevreleri eşittir.", True, ""), ("Benzer iki üçgenin açıları farklı olabilir.", False, "açıları eşittir")]
K[1] = {
 'kolay': uret([b_oran, b_kenar, b_cevre, b_es, gs(GE, "“{x}” için hangisi söylenebilir?", ekstra=["Ne eş ne benzer şekiller", "Simetrik olmayan şekiller"]), dogru_s(NE, DS("Eşlik ve benzerlik"))], 15, tavan=4),
 'zor': uret([b_golge, b_kenar, b_alan, b_harita, dogru_s(NE, YS("Eşlik ve benzerlik"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Kenarları 6, 8 ve 10 cm olan bir üçgene benzer bir üçgenin çevresi 60 cm'dir. Bu üçgenin en uzun kenarı kaç cm'dir?", "25", ["20", "30", "15"], "Çevre 24 → oran 60/24 = 5/2; en uzun kenar 10 · 5/2 = 25 cm.")]) + [b_alan, b_golge, b_harita, oncul_s(NE, 4), b_cevre], 15, tavan=4),
}
U = {
 'kolay': uret([b_oran, b_kenar, b_cevre, b_es, gs(GE, "Durum: “{x}”<br>Bu şekiller için hangisi doğrudur?", 'geU', ekstra=["Ne eş ne benzer şekiller", "Simetrik olmayan şekiller"])], 20, tavan=4),
 'zor': uret([b_golge, b_alan, b_harita, b_kenar, b_oran, dogru_s(NE, YS("Benzerlik"), yanlis=True)], 20, tavan=4),
 'cokzor': uret([b_golge, b_alan, b_harita, b_cevre, b_kenar, oncul_s(NE)], 20, tavan=4),
}
