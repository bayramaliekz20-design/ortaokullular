# 7. sınıf Matematik · 4. ünite: Dönüşüm
# K1 Yansıma dönüşümü · K2 Orta dikme ve açıortay inşası
K = {}
def nk(x, y): return f"({ts(x)}, {ts(y)})"
def _nokta(R, sifirsiz=True):
    while True:
        x, y = R.randint(-9, 9), R.randint(-9, 9)
        if not sifirsiz or (x and y): return x, y

# ---------------- K1 Yansıma ----------------
def k1_x(R):
    x, y = _nokta(R); d = nk(x, -y)
    return q(f"A{nk(x, y)} noktasının x eksenine göre yansıması olan noktanın koordinatları nedir?", d, sec(R, d, [nk(-x, y), nk(-x, -y), nk(y, x), nk(x, y)]), f"x eksenine göre yansımada x aynı kalır, y'nin işareti değişir: {d}.")
def k1_y(R):
    x, y = _nokta(R); d = nk(-x, y)
    return q(f"B{nk(x, y)} noktasının y eksenine göre yansıması olan noktanın koordinatları nedir?", d, sec(R, d, [nk(x, -y), nk(-x, -y), nk(-y, x), nk(x, y)]), f"y eksenine göre yansımada y aynı kalır, x'in işareti değişir: {d}.")
def k1_iki(R):
    x, y = _nokta(R); d = nk(-x, -y)
    return q(f"C{nk(x, y)} noktası önce x eksenine, sonra y eksenine göre yansıtılıyor. Son görüntünün koordinatları nedir?", d, sec(R, d, [nk(x, -y), nk(-x, y), nk(y, x), nk(x, y)]), f"x eksenine göre: {nk(x, -y)}; y eksenine göre: {d}.")
def k1_dogru(R):
    x, y = _nokta(R); k = R.randint(-5, 5); eks = R.choice(['x', 'y'])
    if eks == 'x': d = nk(2 * k - x, y); ac = f"x = {ts(k)} doğrusuna uzaklık {abs(x - k)} birim; görüntü x = {ts(2 * k - x)}."; yan = [nk(x, 2 * k - y), nk(-x, y), nk(2 * k + x, y), nk(k - x, y)]
    else: d = nk(x, 2 * k - y); ac = f"y = {ts(k)} doğrusuna uzaklık {abs(y - k)} birim; görüntü y = {ts(2 * k - y)}."; yan = [nk(2 * k - x, y), nk(x, -y), nk(x, 2 * k + y), nk(x, k - y)]
    if (eks == 'x' and x == k) or (eks == 'y' and y == k): raise Atla
    return q(f"D{nk(x, y)} noktasının {eks} = {ts(k)} doğrusuna göre yansıması olan noktanın koordinatları nedir?", d, sec(R, d, yan), ac)
def k1_uzak(R):
    x, y = _nokta(R); eks = R.choice(['x', 'y']); v = 2 * abs(y) if eks == 'x' else 2 * abs(x)
    return q(f"E{nk(x, y)} noktası ile bu noktanın {eks} eksenine göre yansıması arasındaki uzaklık kaç birimdir?", str(v), sec(R, str(v), [str(v // 2), str(abs(x) + abs(y)), str(v + 2), str(2 * (abs(x) if eks == 'x' else abs(y)))]), f"Nokta eksene {v // 2} birim uzaklıktadır; görüntü de aynı uzaklıkta, karşı taraftadır: {v} birim.")
def k1_ucgen(R):
    pts = [_nokta(R) for _ in range(3)]; eks = R.choice(['x', 'y']); i = R.randint(0, 2); ad = "KLM"[i]
    x, y = pts[i]; d = nk(x, -y) if eks == 'x' else nk(-x, y)
    return q(f"Köşeleri K{nk(*pts[0])}, L{nk(*pts[1])}, M{nk(*pts[2])} olan üçgen {eks} eksenine göre yansıtılıyor. {ad} köşesinin görüntüsü olan {ad}' noktasının koordinatları nedir?", d,
             sec(R, d, [nk(-x, y) if eks == 'x' else nk(x, -y), nk(-x, -y), nk(y, x), nk(x, y)]), f"{eks} eksenine göre yansıma: {ad}{nk(x, y)} → {ad}'{d}.")
def k1_geri(R):
    x, y = _nokta(R); eks = R.choice(['x', 'y']); g = nk(x, -y) if eks == 'x' else nk(-x, y); d = nk(x, y)
    return q(f"Bir noktanın {eks} eksenine göre yansıması {g} noktasıdır. Bu noktanın kendisi hangisidir?", d, sec(R, d, [nk(-x, -y), nk(-x, y) if eks == 'x' else nk(x, -y), nk(y, x), g]), f"Yansımanın yansıması noktanın kendisidir: {d}.")
HS = {"dikey simetri ekseni olan harf": ["A", "H", "M", "O", "T", "U", "V", "W", "Y"], "dikey simetri ekseni olmayan harf": ["F", "G", "J", "L", "N", "P", "R", "S", "Z"]}
K1_K = L([("Yansıma dönüşümünde şekil ile görüntüsü için hangisi doğrudur?", "Eştirler; yalnızca yönleri ters döner.", ["Görüntü her zaman daha büyüktür.", "Biçimleri değişir.", "Görüntü yansıma doğrusuna daha yakındır."], "Yansıma boyutu ve biçimi korur."),
          ("Bir nokta ile yansıma görüntüsünü birleştiren doğru parçası yansıma doğrusuyla nasıl bir açı yapar?", "Dik açı", ["Dar açı", "Geniş açı", "Doğru açı"], "Doğru parçası yansıma doğrusuna diktir.")])
K1_C = L([("Bir nokta ile görüntüsünü birleştiren doğru parçasının orta dikmesi neyi verir?", "Yansıma doğrusunu", ["Noktanın x koordinatını", "Görüntünün kendisini", "Koordinat eksenlerinin kesişimini"], "Yansıma doğrusu, nokta-görüntü doğru parçasının orta dikmesidir.")])
K[1] = {
 'kolay': uret(K1_K + [k1_x, k1_y, k1_uzak, gh(HS, "Aşağıdaki harflerden hangisi “{g}” olarak gösterilebilir?")], 15, tavan=4),
 'zor': uret([k1_iki, k1_ucgen, k1_dogru, k1_uzak, k1_geri, k1_x, k1_y], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_dogru, k1_ucgen, k1_geri, k1_iki, gh(HS, "Aşağıdaki harflerden hangisi “{g}” değildir?", degil=True)], 15, tavan=4),
}

# ---------------- K2 Orta dikme ve açıortay ----------------
def k2_od_uzak(R):
    a = R.randint(4, 20)
    return q(f"P noktası [AB] doğru parçasının orta dikmesi üzerindedir. |PA| = {a} cm ise |PB| kaç cm'dir?", str(a), sec(R, str(a), [str(2 * a), str(a // 2) if a > 2 else str(a + 3), str(a + 1), str(a - 1)]), "Orta dikme üzerindeki her nokta doğru parçasının uçlarına eşit uzaklıktadır.")
def k2_od_orta(R):
    a = 2 * R.randint(3, 15)
    return q(f"|AB| = {a} cm olan bir doğru parçasının orta dikmesi [AB]'yi M noktasında kesiyor. |AM| kaç cm'dir?", str(a // 2), sec(R, str(a // 2), [str(a), str(a // 4) if a % 4 == 0 else str(a // 2 + 2), str(a // 2 + 1), str(a // 2 - 1)]), "Orta dikme doğru parçasını iki eş parçaya böler.")
def k2_ao_aci(R):
    a = 2 * R.randint(15, 80)
    return q(f"Ölçüsü {a}° olan bir açının açıortayı, açıyı ölçüleri kaçar derece olan iki açıya ayırır?", f"{a // 2}°", sec(R, f"{a // 2}°", [f"{a}°", f"{180 - a}°", f"{a // 2 + 10}°", f"{a // 4}°" if a % 4 == 0 else f"{a // 2 - 5}°"]), "Açıortay açıyı iki eş açıya böler.")
def k2_ao_uzak(R):
    a = R.randint(3, 15)
    return q(f"P noktası AOB açısının açıortayı üzerindedir. P'nin [OA] koluna uzaklığı {a} cm ise [OB] koluna uzaklığı kaç cm'dir?", str(a), sec(R, str(a), [str(2 * a), str(a + 2), str(a - 1), str(90 - a)]), "Açıortay üzerindeki her nokta açının kollarına eşit uzaklıktadır.")
def k2_koord(R):
    y = R.randint(-6, 6); a = R.randint(-9, 3); b = a + 2 * R.randint(2, 6); m = (a + b) // 2
    d = f"x = {ts(m)}"
    return q(f"A{nk(a, y)} ve B{nk(b, y)} noktalarını birleştiren doğru parçasının orta dikmesinin denklemi hangisidir?", d, sec(R, d, [f"y = {ts(y)}", f"x = {ts(b - a)}", f"y = {ts(m)}", f"x = {ts(m + 1)}"]), f"Orta nokta ({ts(m)}, {ts(y)}); [AB] yatay olduğundan orta dikme dikey doğrudur: x = {ts(m)}.")
def k2_ucgen_ao(R):
    a = 2 * R.randint(20, 50); b = R.randint(30, 150 - a); c = 180 - a - b
    if c <= 10: raise Atla
    if R.random() < .5:
        v = a // 2; ac = f"Açıortay Â'yı iki eş parçaya böler: {a} ÷ 2 = {v}°."; ist = "m(BAD)"
    else:
        v = 180 - b - a // 2; ac = f"m(BAD) = {a // 2}°; ABD üçgeninde m(ADB) = 180° − {b}° − {a // 2}° = {v}°."; ist = "m(ADB)"
    return q(f"ABC üçgeninde m(Â) = {a}° ve m(B̂) = {b}°'dir. A köşesinden çizilen açıortay [BC] kenarını D noktasında kesiyor. {ist} kaç derecedir?", f"{v}°",
             sec(R, f"{v}°", [f"{x}°" for x in [a // 2, 180 - b - a // 2, 180 - c - a // 2, a, 180 - b - a, v + 10] if x != v and x > 0]), ac)
IN = [("Pergeli doğru parçasının yarısından fazla açmak", "Orta dikme inşası"), ("Doğru parçasının iki ucunu merkez alarak eş yaylar çizmek", "Orta dikme inşası"),
      ("Yayların kesiştiği iki noktayı birleştirmek", "Orta dikme inşası"), ("Açının köşesini merkez alarak kolları kesen bir yay çizmek", "Açıortay inşası"),
      ("Kollardaki iki noktayı merkez alarak eş yaylar çizmek", "Açıortay inşası"), ("Köşe ile yayların kesişim noktasını birleştirmek", "Açıortay inşası")]
F2 = [("Orta dikme", "Bir doğru parçasını iki eş parçaya bölen ve ona dik olan doğru"), ("Açıortay", "Bir açıyı iki eş açıya bölen ışın"), ("Pergel", "Yay ve çember çizmeye yarayan araç"),
      ("Orta nokta", "Doğru parçasını iki eş parçaya ayıran nokta"), ("Yansıma doğrusu", "Bir şeklin aynadaki görüntüsünün alındığı doğru; simetri ekseni")]
K2_K = L([("Orta dikme inşasında hangi araçlar kullanılır?", "Pergel ve cetvel", ["Açıölçer ve gönye", "Yalnızca açıölçer", "Hesap makinesi"], "Geometrik inşada pergel ve çizgisiz cetvel kullanılır.")])
K2_C = L([("Bir açının kolları açıortaya göre birbirinin nesidir?", "Yansımasıdır.", ["Paralelidir.", "Dikmesidir.", "Uzantısıdır."], "Açıortay, kollar için bir simetri eksenidir."),
          ("A ve B noktalarına eşit uzaklıktaki tüm noktalar nerede bulunur?", "[AB]'nin orta dikmesi üzerinde", ["[AB] doğru parçası üzerinde", "A merkezli çember üzerinde", "B'den geçen dik doğru üzerinde"], "Orta dikme, uçlara eşit uzaklıktaki noktaların kümesidir.")])
K[2] = {
 'kolay': uret(K2_K + [k2_od_uzak, k2_od_orta, k2_ao_aci, tn(F2, "“{t}” hangi kavramın tanımıdır?", 'f2')], 15, tavan=4),
 'zor': uret([k2_ao_uzak, k2_koord, k2_ao_aci, k2_od_uzak, gs({a: [x for x, b in IN if b == a] for a in ["Orta dikme inşası", "Açıortay inşası"]}, "“{x}” adımı hangi inşaya aittir?", ekstra=["Kenarortay inşası", "Yükseklik inşası"]), kv(F2, "{k} için doğru tanım hangisidir?", 'f2k')], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_koord, k2_ucgen_ao, k2_ao_uzak, k1_dogru, k2_od_orta], 15, tavan=3),
}

U = {
 'kolay': uret([k1_x, k1_y, k1_uzak, k2_od_uzak, k2_ao_aci, k2_od_orta, gh(HS, "Hangi harf “{g}” olarak gösterilebilir?", ad='hsU')], 20, tavan=3),
 'zor': uret([k1_iki, k1_ucgen, k1_geri, k2_koord, k2_ao_uzak, k1_dogru, kv(F2, "“{k}” nedir?", 'f2U')], 20, tavan=3),
 'cokzor': uret([k1_dogru, k1_ucgen, k2_koord, k2_ucgen_ao, k1_geri, k1_iki, gh(HS, "Hangi harf “{g}” sayılmaz?", degil=True, ad='hsUd')], 20, tavan=3),
}
