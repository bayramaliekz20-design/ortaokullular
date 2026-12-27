# 7. sınıf Matematik · 5. ünite: Geometrik Şekiller
# K1 Üçgende kenarortay, açıortay ve yükseklik
K = {}
UC = {"kenarortay": ["Bir köşeyi karşı kenarın orta noktasına birleştiren doğru parçası", "Karşı kenarı iki eş parçaya ayıran doğru parçası", "Üç tanesi üçgenin ağırlık merkezinde kesişen doğru parçaları"],
      "açıortay": ["Bir iç açıyı iki eş açıya ayıran doğru parçası", "Üzerindeki noktaları açının kollarına eşit uzaklıkta olan doğru parçası", "Üç tanesi iç teğet çemberin merkezinde kesişen doğru parçaları"],
      "yükseklik": ["Bir köşeden karşı kenara (ya da uzantısına) çizilen dik doğru parçası", "Alan hesabında tabana dik uzunluk olarak kullanılan doğru parçası", "Geniş açılı üçgende ikisi üçgenin dışında kalabilen doğru parçaları"]}
def k_kenar(R):
    a = 2 * R.randint(3, 20); t = R.choice(['BD', 'DC'])
    return q(f"ABC üçgeninde [AD], BC kenarına ait kenarortaydır. |BC| = {a} cm ise |{t}| kaç cm'dir?", str(a // 2), sec(R, str(a // 2), [str(a), str(a // 2 + 1), str(a // 2 - 1), str(a * 2)]), f"Kenarortay karşı kenarı iki eş parçaya böler: {a} ÷ 2 = {a // 2} cm.")
def k_kenar_geri(R):
    a = R.randint(3, 20)
    return q(f"ABC üçgeninde [AD] kenarortaydır ve |BD| = {a} cm'dir. |BC| kaç cm'dir?", str(2 * a), sec(R, str(2 * a), [str(a), str(a + 2), str(3 * a), str(2 * a + 1)]), f"|BC| = 2 · |BD| = {2 * a} cm.")
def k_kenar_x(R):
    x = R.randint(2, 10); b1 = R.randint(1, 15); a2 = R.randint(3, 6)
    v = 2 * x + b1
    if a2 * x == v: raise Atla
    return q(f"ABC üçgeninde [AD] kenarortaydır. |BD| = 2x + {b1} ve |DC| = {a2}x − {a2 * x - v} birim olduğuna göre |BC| kaç birimdir?" if a2 * x - v > 0 else f"ABC üçgeninde [AD] kenarortaydır. |BD| = 2x + {b1} ve |DC| = {a2}x + {v - a2 * x} birim olduğuna göre |BC| kaç birimdir?",
             str(2 * v), sec(R, str(2 * v), [str(v), str(x), str(2 * v + 2), str(2 * x)]), f"|BD| = |DC| → x = {x}; |BD| = {v}; |BC| = {2 * v} birim.")
def k_aci(R):
    a = 2 * R.randint(15, 60)
    return q(f"ABC üçgeninde [AD], A açısının açıortayıdır. m(BAC) = {a}° ise m(DAC) kaç derecedir?", f"{a // 2}°", sec(R, f"{a // 2}°", [f"{a}°", f"{90 - a // 2}°", f"{180 - a}°", f"{a // 2 + 10}°"]), f"Açıortay açıyı iki eş açıya böler: {a // 2}°.")
def k_aci_ucgen(R):
    b, c = R.randint(30, 80), R.randint(30, 80); a = 180 - b - c
    if a < 20 or a % 2: raise Atla
    v = 180 - c - a // 2
    return q(f"ABC üçgeninde m(B̂) = {b}°, m(Ĉ) = {c}°'dir. A açısının açıortayı [BC]'yi D noktasında kesiyor. m(ADC) kaç derecedir?", f"{v}°", sec(R, f"{v}°", [f"{x}°" for x in [a // 2, 180 - b - a // 2, a, 90, v + 10] if x != v]), f"m(Â) = 180° − {b}° − {c}° = {a}°; m(DAC) = {a // 2}°; ADC üçgeninde m(ADC) = 180° − {c}° − {a // 2}° = {v}°.")
def k_yuk_alan(R):
    a, h = R.randint(4, 20), R.randint(3, 16)
    if a * h % 2: raise Atla
    return q(f"Bir üçgende taban {a} cm ve bu tabana ait yükseklik {h} cm'dir. Üçgenin alanı kaç cm²dir?", str(a * h // 2), sec(R, str(a * h // 2), [str(a * h), str(a + h), str(a * h // 4) if a * h % 4 == 0 else str(a * h // 2 + 2), str(2 * (a + h))]), f"Alan = taban × yükseklik ÷ 2 = {a}·{h} ÷ 2 = {a * h // 2} cm².")
def k_yuk_iki(R):
    a, b = R.randint(4, 16), R.randint(4, 16); ha = R.randint(3, 12); A2 = a * ha
    if A2 % b or a == b: raise Atla
    hb = A2 // b
    return q(f"Bir üçgende |BC| = {a} cm ve A köşesinden çizilen yükseklik {ha} cm'dir. |AC| = {b} cm ise B köşesinden [AC]'ye çizilen yüksekliğin uzunluğu kaç cm'dir?", str(hb), sec(R, str(hb), [str(ha), str(hb + 1), str(hb + 2), str(a * ha // 2)]), f"Alan = {a}·{ha} ÷ 2 = {A2 // 2 if A2 % 2 == 0 else od(Fr(A2, 2))}; {b}·h ÷ 2 aynı alan → h = {hb} cm.")
def k_yuk_aci(R):
    b = R.randint(25, 70)
    return q(f"ABC üçgeninde [AH], [BC]'ye diktir (yüksekliktir). m(ABC) = {b}° ise m(BAH) kaç derecedir?", f"{90 - b}°", sec(R, f"{90 - b}°", [f"{b}°", f"{180 - b}°", f"{90 + b}°" if 90 + b < 180 else f"{b // 2}°", f"{90 - b + 10}°"]), f"ABH dik üçgeninde: 180° − 90° − {b}° = {90 - b}°.")
def k_agirlik(R):
    a = 3 * R.randint(2, 12); tip = R.choice(['AG', 'GD'])
    v = 2 * a // 3 if tip == 'AG' else a // 3
    return q(f"ABC üçgeninde [AD] kenarortay ve G ağırlık merkezidir. |AD| = {a} cm ise |{tip}| kaç cm'dir?", str(v), sec(R, str(v), [str(a // 3 if tip == 'AG' else 2 * a // 3), str(a // 2) if a % 2 == 0 else str(v + 1), str(a), str(v + 2)]), f"Ağırlık merkezi kenarortayı köşeden itibaren 2 : 1 oranında böler: |AG| = {2 * a // 3}, |GD| = {a // 3}.")
def k_kenar_alan(R):
    a, h = 2 * R.randint(3, 12), R.randint(3, 14)
    return q(f"ABC üçgeninde [AD] kenarortaydır. ABC üçgeninin alanı {a * h} cm² ise ABD üçgeninin alanı kaç cm²dir?", str(a * h // 2), sec(R, str(a * h // 2), [str(a * h), str(a * h // 3) if a * h % 3 == 0 else str(a * h // 2 + 3), str(a * h // 4) if a * h % 4 == 0 else str(a * h // 2 - 2), str(2 * a * h)]), "Kenarortay üçgeni alanları eşit iki üçgene ayırır (tabanları eşit, yükseklikleri ortak).")
NE = [("Üçgenin her türünde üç kenarortay üçgenin içinde kesişir.", True, ""), ("Dik üçgende iki yükseklik dik kenarların kendisidir.", True, ""),
      ("Geniş açılı üçgende tüm yükseklikler üçgenin içindedir.", False, "ikisi dışarıda kalır"), ("Eşkenar üçgende bir köşeden çizilen kenarortay, açıortay ve yükseklik çakışır.", True, ""),
      ("Kenarortay her zaman karşı kenara diktir.", False, "yalnızca bazı üçgenlerde diktir"), ("Açıortay karşı kenarı her zaman iki eş parçaya böler.", False, "bu kenarortayın özelliğidir"),
      ("İkizkenar üçgende tepe açısından çizilen açıortay aynı zamanda yüksekliktir.", True, ""), ("Bir üçgenin alanı hangi kenar ve ona ait yükseklik kullanılırsa kullanılsın aynıdır.", True, "")]
KK = L([("Bir köşeyi karşı kenarın orta noktasına birleştiren doğru parçası nedir?", "Kenarortay", ["Açıortay", "Yükseklik", "Orta dikme"], "Kenarortay karşı kenarı ortalar."),
        ("Bir köşeden karşı kenara çizilen dik doğru parçasına ne ad verilir?", "Yükseklik", ["Kenarortay", "Açıortay", "Köşegen"], "Yükseklik karşı kenara diktir.")])
KC = L([("Hangi üçgende her köşeden çizilen kenarortay, açıortay ve yükseklik aynı doğru parçasıdır?", "Eşkenar üçgen", ["Dik üçgen", "Çeşitkenar üçgen", "Geniş açılı üçgen"], "Eşkenar üçgende tümü çakışır."),
        ("Bir dik üçgende yüksekliklerin kesim noktası nerededir?", "Dik açının bulunduğu köşede", ["Hipotenüsün orta noktasında", "Üçgenin dışında", "Üçgenin içinde, köşelerden uzakta"], "İki yükseklik dik kenarlardır; dik köşede kesişirler.")])
K[1] = {
 'kolay': uret(KK + [k_kenar, k_kenar_geri, k_aci, k_yuk_alan, gs(UC, "“{x}” tanımı hangisine aittir?", ekstra=["orta dikme", "köşegen"])], 15, tavan=4),
 'zor': uret([k_aci_ucgen, k_yuk_aci, k_kenar_x, k_agirlik, k_kenar_alan, dogru_s(NE, DS("Üçgenin yardımcı elemanları")), gh(UC, "Aşağıdakilerden hangisi “{g}” için söylenir?")], 15, tavan=3),
 'cokzor': uret(KC + [k_yuk_iki, k_aci_ucgen, k_kenar_x, k_agirlik, oncul_s(NE), dogru_s(NE, YS("Üçgenin yardımcı elemanları"), yanlis=True)], 15, tavan=3),
}
U = {
 'kolay': uret([k_kenar, k_kenar_geri, k_aci, k_yuk_alan, k_yuk_aci, gs(UC, "“{x}” hangi yardımcı elemandır?", 'ucU', ekstra=["orta dikme", "köşegen"])], 20, tavan=4),
 'zor': uret([k_aci_ucgen, k_yuk_aci, k_kenar_x, k_agirlik, k_kenar_alan, k_yuk_iki, gh(UC, "Hangisi “{g}” özelliğidir?", ad='ucUg')], 20, tavan=4),
 'cokzor': uret([k_yuk_iki, k_aci_ucgen, k_kenar_x, k_agirlik, k_kenar_alan, oncul_s(NE, 4), gh(UC, "Hangisi “{g}” özelliği değildir?", degil=True, ad='ucUd')], 20, tavan=4),
}
