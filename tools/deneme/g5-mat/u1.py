# 5. sınıf Matematik · 1. ünite: Geometrik Şekiller
# Sabit sorular (kavram) + sayıları değişen şablonlar. Cevaplar program tarafından hesaplanır.
K = {}

def aci_turu(a):
    return 'dar açı' if a < 90 else 'dik açı' if a == 90 else 'geniş açı' if a < 180 else 'doğru açı'

ADLAR = {3: 'üçgen', 4: 'dörtgen', 5: 'beşgen', 6: 'altıgen', 7: 'yedigen', 8: 'sekizgen', 9: 'dokuzgen', 10: 'ongen'}

# ---------------- K1 Temel geometrik kavramlar ----------------
def k1_orta(R):
    L = R.choice(range(6, 41, 2))
    return q(f"Uzunluğu {L} cm olan AB doğru parçasının orta noktası M'dir. |AM| kaç cm'dir?", f"{L // 2}", sec(R, L // 2, [L, L * 2, L // 2 + 1, L // 2 - 1, L - 2]),
             f"Orta nokta doğru parçasını iki eş parçaya ayırır: {L} ÷ 2 = {L // 2} cm.")
def k1_uzun(R):
    a, b = R.randint(3, 25), R.randint(2, 15)
    return q(f"|AB| = {a} cm, |CD| doğru parçası |AB|'den {b} cm uzundur. |CD| kaç cm'dir?", f"{a + b}", sec(R, a + b, [a - b if a > b else a + b + 2, a + b + 1, a * b, a + b - 1]),
             f"“Uzun” toplama gerektirir: {a} + {b} = {a + b} cm.")
def k1_topla(R):
    a, b = R.randint(3, 30), R.randint(3, 30)
    return q(f"A, B ve C noktaları bir doğru üzerinde bu sırayla bulunuyor. |AB| = {a} cm, |BC| = {b} cm ise |AC| kaç cm'dir?", f"{a + b}", sec(R, a + b, [abs(a - b), a + b + 2, a + b - 1, a * 2]),
             f"B noktası A ile C arasında olduğu için |AC| = |AB| + |BC| = {a} + {b} = {a + b} cm.")
def k1_fark(R):
    t = R.randint(15, 60); a = R.randint(4, t - 4)
    return q(f"A, B, C noktaları bu sırayla bir doğru üzerindedir. |AC| = {t} cm ve |AB| = {a} cm ise |BC| kaç cm'dir?", f"{t - a}", sec(R, t - a, [t + a, t - a + 2, t - a - 1, a]),
             f"|BC| = |AC| − |AB| = {t} − {a} = {t - a} cm.")
def k1_parca(R):
    n = R.randint(3, 9)
    return q(f"Bir doğru üzerinde {n} farklı nokta işaretleniyor. Bu noktalarla en çok kaç farklı doğru parçası oluşur?", f"{n * (n - 1) // 2}", sec(R, n * (n - 1) // 2, [n, n * (n - 1), n - 1, n * (n - 1) // 2 + 1, 2 * n]),
             f"Her nokta öteki {n - 1} noktayla birer doğru parçası oluşturur; her parça iki kez sayıldığı için {n} × {n - 1} ÷ 2 = {n * (n - 1) // 2}.")
def k1_isin(R):
    n = R.randint(2, 8)
    return q(f"Bir doğru üzerinde {n} farklı nokta vardır. Başlangıç noktası bu noktalardan biri olan, birbirinden farklı kaç ışın çizilebilir?", f"{2 * n}", sec(R, 2 * n, [n, n + 1, 2 * n - 1, n * (n - 1) // 2 + 3, 2 * n + 2]),
             f"Her noktadan iki yöne birer ışın çıkar: {n} × 2 = {2 * n} ışın.")
def k1_ters_parca(R):
    n = R.randint(4, 9); p = n * (n - 1) // 2
    return q(f"Bir doğru üzerine işaretlenen noktalarla toplam {p} farklı doğru parçası oluşuyor. Doğru üzerinde kaç nokta vardır?", f"{n}", sec(R, n, [n - 1, n + 1, p // 2, n + 2]),
             f"n nokta ile n × (n − 1) ÷ 2 doğru parçası oluşur. {n} × {n - 1} ÷ 2 = {p} olduğu için nokta sayısı {ek(n, 'dir')}.")
def k1_dort(R):
    a, b, c = R.randint(2, 12), R.randint(2, 12), R.randint(2, 12)
    return q(f"A, B, C, D noktaları bu sırayla bir doğru üzerindedir. |AB| = {a} cm, |BC| = {b} cm, |CD| = {c} cm ise |AC| + |BD| kaç cm'dir?", f"{a + 2 * b + c}", sec(R, a + 2 * b + c, [a + b + c, a + b + c + b + 1, 2 * (a + b + c), a + 2 * b + c - 2]),
             f"|AC| = {a} + {b} = {a + b} cm, |BD| = {b} + {c} = {b + c} cm. Toplam {a + b} + {b + c} = {a + 2 * b + c} cm (BC iki kez sayılır).")
def k1_orta2(R):
    a, b = R.choice(range(4, 31, 2)), R.choice(range(4, 31, 2))
    return q(f"A, B, C noktaları bu sırayla bir doğru üzerindedir. |AB| = {a} cm, |BC| = {b} cm'dir. K, AB'nin; L, BC'nin orta noktası ise |KL| kaç cm'dir?", f"{(a + b) // 2}", sec(R, (a + b) // 2, [a + b, (a + b) // 2 + 2, abs(a - b), a // 2 + b]),
             f"|KB| = {a} ÷ 2 = {a // 2} cm, |BL| = {b} ÷ 2 = {b // 2} cm. |KL| = {a // 2} + {b // 2} = {(a + b) // 2} cm.")

def k1_cetvel(R):
    a = R.randint(0, 6); b = R.randint(a + 3, 15)
    return q(f"Bir doğru parçasının uçları cetvelin {a} cm ve {b} cm çizgilerine denk geliyor. Doğru parçasının uzunluğu kaç cm'dir?", f"{b - a}", sec(R, b - a, [b, a + b, b - a + 1, b - a - 1]),
             f"Uzunluk iki ucun gösterdiği değerlerin farkıdır: {b} − {a} = {b - a} cm.")
def k1_kat(R):
    a, k = R.randint(3, 12), R.randint(2, 4)
    return q(f"|AB| = {a} cm'dir. |CD| doğru parçasının uzunluğu |AB|'nin {k} katıdır. |CD| kaç cm'dir?", f"{a * k}", sec(R, a * k, [a + k, a * k + a, a * (k - 1), a * k - 1]),
             f"{k} katı çarpma gerektirir: {a} × {k} = {a * k} cm.")
def k1_kesit(R):
    n = R.randint(3, 7)
    return q(f"Bir düzlemde {n} doğru, hiçbiri birbirine paralel olmayacak ve her üçü aynı noktadan geçmeyecek biçimde çiziliyor. En çok kaç kesişim noktası oluşur?", f"{n * (n - 1) // 2}", sec(R, n * (n - 1) // 2, [n, n * (n - 1), n - 1, n * (n - 1) // 2 + 1, 2 * n]),
             f"Her doğru öteki {n - 1} doğruyla birer kez kesişir; her nokta iki kez sayıldığı için {n} × {n - 1} ÷ 2 = {n * (n - 1) // 2}.")
def k1_ters_orta(R):
    a = R.randint(4, 25)
    return q(f"M noktası AB doğru parçasının orta noktasıdır. |AM| = {a} cm ise |AB| kaç cm'dir?", f"{2 * a}", sec(R, 2 * a, [a, a + 2, 3 * a, 2 * a - 1]),
             f"Orta nokta iki eş parça oluşturur: |AB| = 2 × {a} = {2 * a} cm.")
def k1_dort_ters(R):
    a, b, c = R.randint(3, 12), R.randint(3, 12), R.randint(3, 12)
    return q(f"A, B, C, D noktaları bu sırayla bir doğru üzerindedir. |AD| = {a + b + c} cm, |AC| = {a + b} cm, |BD| = {b + c} cm ise |BC| kaç cm'dir?", f"{b}", sec(R, b, [a, c, a + c, b + 1, abs(a - c) or b + 2]),
             f"|AC| + |BD| = {a + b} + {b + c} = {a + 2 * b + c} cm. Bu toplamda BC iki kez sayılmıştır; |AD| çıkarılırsa {a + 2 * b + c} − {a + b + c} = {b} cm kalır.")

K1_SABIT_K = [
 q("İki farklı noktadan kaç doğru geçer?", "1", ["2", "Sonsuz", "Hiç"], "İki farklı noktadan yalnızca bir doğru geçer."),
 q("AB doğru parçası nasıl gösterilir?", "[AB]", ["AB (üstünde çift yönlü ok)", "[AB (tek köşeli parantez)", "∠AB"], "Doğru parçası köşeli parantezle [AB] biçiminde gösterilir; [AB tek parantezle ışını gösterir."),
 q("İki yönde sonsuza uzayan düz çizgiye ne denir?", "Doğru", ["Işın", "Doğru parçası", "Nokta"], "Doğru iki yönde sonsuza uzar; başı ve sonu yoktur. Işın tek yönde, doğru parçası ise iki ucu belli olacak şekilde sınırlıdır."),
 q("Bir noktadan başlayıp tek yönde sonsuza uzayan çizgiye ne denir?", "Işın", ["Doğru", "Doğru parçası", "Düzlem"], "Işının bir başlangıç noktası vardır ve tek yönde sonsuza uzar."),
 q("İki ucu belli olan, ölçülebilen düz çizgiye ne denir?", "Doğru parçası", ["Doğru", "Işın", "Açı"], "Doğru parçasının iki uç noktası vardır; bu yüzden uzunluğu cetvelle ölçülebilir."),
 q("Birbirini 90°'lik açıyla kesen doğrulara ne denir?", "Dik doğrular", ["Paralel doğrular", "Çakışık doğrular", "Eğik doğrular"], "Kesiştiklerinde dik açı (90°) oluşturan doğrular birbirine diktir."),
 q("Aynı düzlemde olup hiç kesişmeyen doğrulara ne denir?", "Paralel doğrular", ["Dik doğrular", "Kesişen doğrular", "Işınlar"], "Paralel doğrular arasındaki uzaklık her yerde aynıdır ve bu doğrular hiç kesişmez."),
 q("Geometrinin boyutu olmayan, yalnızca bir yeri gösteren temel öğesi hangisidir?", "Nokta", ["Doğru", "Düzlem", "Açı"], "Noktanın eni, boyu, kalınlığı yoktur; yalnızca bir yeri gösterir ve büyük harfle adlandırılır."),
 q("Dik doğru çizmek için en uygun araç hangisidir?", "Gönye", ["Pergel", "Termometre", "Terazi"], "Gönyenin bir köşesi dik açıdır; dik doğru çizmek için kullanılır."),
 q("[AB ışını için hangisi doğrudur?", "A noktasından başlar, B yönünde sonsuza uzar.", ["B noktasından başlar, A yönünde uzar.", "İki ucu bellidir.", "İki yönde sonsuza uzar."], "Işın adlandırılırken ilk yazılan harf başlangıç noktasıdır: [AB ışını A'dan başlar ve B'den geçerek sonsuza uzar."),
 q("Sınıftaki tahtanın yüzeyi hangi geometrik kavrama en iyi örnektir?", "Düzlem", ["Nokta", "Işın", "Doğru"], "Düz ve her yöne uzadığı düşünülen yüzeylere düzlem denir; tahta, masa yüzeyi düzlem modelidir."),
 q("Tren raylarının iki demiri hangi doğru çiftine örnektir?", "Paralel doğrular", ["Dik doğrular", "Kesişen doğrular", "Işınlar"], "Ray demirleri arasındaki uzaklık her yerde aynıdır ve demirler kesişmez; paralel doğru modelidir."),
]
K1_SABIT_Z = [
 q("Bir el fenerinden çıkan ışık hangi geometrik kavrama en iyi modeldir?", "Işın", ["Doğru parçası", "Doğru", "Nokta"], "Işık fenerden (başlangıç noktası) çıkar ve tek yönde ilerler; bu ışın modelidir."),
 q("“AB doğrusu ile CD doğrusu dik kesişiyor.” cümlesine göre oluşan açılardan biri kaç derecedir?", "90", ["45", "180", "60"], "Dik kesişen doğrular dört tane dik açı oluşturur; her biri 90°'dir."),
 q("Aşağıdakilerden hangisinin uzunluğu ölçülebilir?", "Doğru parçası", ["Doğru", "Işın", "Düzlem"], "Doğru ve ışın sonsuza uzadığı için uzunlukları ölçülemez; doğru parçasının iki ucu belli olduğundan ölçülür."),
 q("Bir sayfanın karşılıklı iki kenarı ile komşu iki kenarı arasındaki ilişki sırasıyla nedir?", "Paralel – dik", ["Dik – paralel", "Paralel – paralel", "Dik – dik"], "Dikdörtgen biçimindeki sayfanın karşılıklı kenarları paralel, komşu kenarları birbirine diktir."),
]
K1_SABIT_C = [
 qs("Aşağıdaki ifadelerden hangileri doğrudur?<br>I. İki noktadan yalnızca bir doğru geçer.<br>II. Bir noktadan sonsuz sayıda doğru geçer.<br>III. Işının iki uç noktası vardır.", ["I ve II", "I ve III", "II ve III", "Yalnız III"], 0,
    "İki farklı noktadan tek bir doğru geçer (I), bir noktadan sonsuz doğru geçer (II). Işının yalnızca bir başlangıç noktası vardır (III yanlış)."),
 q("Bir düzlemde birbirine paralel iki doğruyu üçüncü bir doğru dik kesiyor. Üçüncü doğru, paralel doğruların ikisiyle kaç tane dik açı oluşturur?", "8", ["4", "2", "6"], "Kesen doğru her paralel doğruyla 4 dik açı oluşturur: 2 × 4 = 8."),
]

K[1] = {
 'kolay': uret(K1_SABIT_K + [k1_orta, k1_uzun, k1_cetvel], 15),
 'zor': uret(K1_SABIT_Z + [k1_fark, k1_parca, k1_isin, k1_kat, k1_ters_orta], 15),
 'cokzor': uret(K1_SABIT_C + [k1_ters_parca, k1_dort, k1_orta2, k1_kesit, k1_dort_ters, k1_parca], 15),
}

# ---------------- K2 Açılar ve açı ölçme ----------------
def k2_tur(R):
    a = R.choice([R.randint(5, 89), 90, R.randint(91, 179), 180])
    t = aci_turu(a)
    return q(f"Ölçüsü {a}° olan açı hangi tür açıdır?", t.capitalize(), sec(R, t.capitalize(), ['Dar açı', 'Dik açı', 'Geniş açı', 'Doğru açı']),
             f"Dar açı 0° ile 90° arası, dik açı 90°, geniş açı 90° ile 180° arası, doğru açı 180°dir. {a}° → {t}.")
def k2_iletki(R):
    a = R.randrange(0, 90, 5); b = R.randrange(a + 20, 180, 5)
    return q(f"İletkiyle ölçülen bir açının kollarından biri {a}°, öteki {b}° çizgisinden geçiyor. Açının ölçüsü kaç derecedir?", f"{b - a}°", sec(R, f"{b - a}°", [f"{a + b}°", f"{180 - (b - a)}°", f"{b}°", f"{b - a + 10}°"]),
             f"Açının ölçüsü iki kolun gösterdiği değerlerin farkıdır: {b} − {a} = {b - a}°.")
def k2_saat(R):
    h = R.randint(1, 11); a = min(30 * h, 360 - 30 * h)
    return q(f"Saat tam {h}.00'ı gösterdiğinde akrep ile yelkovan arasındaki küçük açı kaç derecedir?", f"{a}°", sec(R, f"{a}°", [f"{h * 10}°", f"{360 - a}°", f"{a + 30}°", f"{abs(a - 30) or 15}°", f"{h * 5}°"]),
             f"Saat kadranı 12 eş parçaya bölünür; her aralık 360 ÷ 12 = 30°dir. {h}.00'da akrep ile yelkovan arasında küçük tarafta {a // 30} aralık vardır: {a // 30} × 30 = {a}°.")
def k2_saat_yarim(R):
    h = R.randint(1, 11); a = abs(30 * h - 165); a = min(a, 360 - a)
    return q(f"Saat {h}.30'u gösterdiğinde akrep ile yelkovan arasındaki küçük açı kaç derecedir?", f"{a}°", sec(R, f"{a}°", [f"{abs(30 * h - 180) or 30}°", f"{a + 15}°", f"{abs(a - 15)}°", f"{a + 30}°"]),
             f"Yelkovan 6'nın üstündedir (180°). Akrep {h} ile {h + 1} arasının tam ortasındadır: {h} × 30 + 15 = {30 * h + 15}°. Aradaki fark {abs(30 * h + 15 - 180)}°; küçük açı {a}°.")
def k2_topla(R):
    a, b = R.randint(15, 80), R.randint(15, 80)
    return q(f"Komşu iki açıdan birinin ölçüsü {a}°, diğerinin ölçüsü {b}°dir. Bu iki açının oluşturduğu büyük açı hangi türdendir?", aci_turu(a + b).capitalize(), sec(R, aci_turu(a + b).capitalize(), ['Dar açı', 'Dik açı', 'Geniş açı', 'Doğru açı']),
             f"Komşu açıların ölçüleri toplanır: {a} + {b} = {a + b}°. Bu da {aci_turu(a + b)}dır.")
def k2_fark(R):
    b = R.randint(20, 70); k = R.randint(10, 60)
    return q(f"İki açının toplamı {2 * b + k}°'dir. Büyük açı, küçük açıdan {k}° büyüktür. Büyük açı kaç derecedir?", f"{b + k}°", sec(R, f"{b + k}°", [f"{b}°", f"{2 * b + k - b}°" if 2 * b + k - b != b + k else f"{b + k + 5}°", f"{b + k + 10}°", f"{b + 2 * k}°"]),
             f"Toplamdan farkı çıkarırsak iki eş küçük açı kalır: ({2 * b + k} − {k}) ÷ 2 = {b}°. Büyük açı {b} + {k} = {b + k}°.")
def k2_dik_parca(R):
    a = R.randint(10, 80)
    return q(f"Bir dik açı, iki komşu açıya ayrılıyor. Açılardan biri {a}° ise diğeri kaç derecedir?", f"{90 - a}°", sec(R, f"{90 - a}°", [f"{180 - a}°", f"{90 + a}°" if a < 90 else "100°", f"{a}°" if a != 45 else "55°", f"{100 - a}°"]),
             f"Dik açı 90°dir: 90 − {a} = {90 - a}°.")

def k2_dogru_parca(R):
    a = R.randint(20, 160)
    return q(f"Bir doğru açı, iki komşu açıya ayrılıyor. Açılardan biri {a}° ise diğeri kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{abs(90 - a) or 10}°", f"{360 - a}°", f"{180 - a + 10}°", f"{a}°" if a != 90 else "80°"]),
             f"Doğru açı 180°dir: 180 − {a} = {180 - a}°.")
def k2_hangi(R):
    tur = R.choice(['dar', 'geniş'])
    if tur == 'dar': d = R.randint(10, 85); y = [R.randint(95, 175), 90, 180, R.randint(95, 175)]
    else: d = R.randint(95, 175); y = [R.randint(10, 85), 90, 180, R.randint(10, 85)]
    return q(f"Aşağıdaki açılardan hangisi {tur} açıdır?", f"{d}°", sec(R, f"{d}°", [f"{v}°" for v in y]),
             f"Dar açı 90°'den küçük, geniş açı 90° ile 180° arasındadır. {d}° bir {tur} açıdır.")
def k2_oran(R):
    a, b = R.choice([(1, 2), (1, 3), (2, 3), (1, 5), (4, 5), (1, 4), (2, 7), (1, 8)])
    if 90 % (a + b): raise Atla()
    u = 90 // (a + b)
    return q(f"Bir dik açı, ölçüleri {a} ve {b} sayılarıyla orantılı iki komşu açıya ayrılıyor. Küçük açı kaç derecedir?", f"{a * u}°", sec(R, f"{a * u}°", [f"{b * u}°", f"{u}°" if a != 1 else f"{u + 5}°", f"{90 - u}°", f"{a * 10}°"]),
             f"90° toplam {a} + {b} = {a + b} eş parçaya bölünür: 90 ÷ {a + b} = {u}°. Küçük açı {a} × {u} = {a * u}°.")
def k2_x(R):
    k = R.randint(2, 5); x = R.randint(10, 40)
    if x * (k + 1) >= 180: raise Atla()
    t = x * (k + 1)
    return q(f"Komşu iki açıdan biri x, diğeri {k}x'tir. Bu iki açının toplamı {t}° ise x kaç derecedir?", f"{x}°", sec(R, f"{x}°", [f"{k * x}°", f"{t // k}°", f"{x + 5}°", f"{x - 5}°"]),
             f"x + {k}x = {k + 1}x = {t}° → x = {t} ÷ {k + 1} = {x}°.")

K2_SABIT_K = [
 q("Açının ölçü birimi nedir?", "Derece", ["Santimetre", "Kilogram", "Litre"], "Açılar derece (°) ile ölçülür; ölçmek için iletki kullanılır."),
 q("Başlangıç noktaları ortak iki ışının oluşturduğu şekle ne denir?", "Açı", ["Doğru", "Çokgen", "Çember"], "İki ışının ortak başlangıç noktası açının köşesi, ışınlar da açının kollarıdır."),
 q("Açı ölçmek için hangi araç kullanılır?", "İletki", ["Pergel", "Cetvel", "Terazi"], "İletkinin merkezi açının köşesine, sıfır çizgisi bir kola konarak açı ölçülür."),
 q("ABC açısının köşesi hangi noktadır?", "B", ["A", "C", "A ve C"], "Üç harfle adlandırılan açılarda ortadaki harf köşeyi gösterir."),
 q("Ölçüsü tam 90° olan açıya ne ad verilir?", "Dik açı", ["Dar açı", "Geniş açı", "Doğru açı"], "Dik açı 90°dir; köşesine küçük bir kare çizilerek gösterilir."),
]
K2_SABIT_C = [
 qs("Bir açı ile ilgili verilenler:<br>• Geniş açıdır.<br>• Ölçüsü 10'un katıdır.<br>• Ölçüsü 170°'den büyüktür.<br>Bu açının ölçüsü kaç derecedir?", ["Böyle bir açı yoktur", "170°", "180°", "175°"], 0,
    "Geniş açı 90° ile 180° arasındadır (180° dahil değildir). 170°'den büyük, 180°'den küçük olup 10'un katı olan bir sayı yoktur: 170° koşulu sağlamaz (büyük değil), 180° doğru açıdır, 175° 10'un katı değildir."),
]

K[2] = {
 'kolay': uret(K2_SABIT_K + [k2_tur, k2_iletki, k2_hangi, k2_dik_parca], 15),
 'zor': uret([k2_iletki, k2_saat, k2_topla, k2_dik_parca, k2_dogru_parca, k2_hangi, k2_tur, k2_x], 15),
 'cokzor': uret(K2_SABIT_C + [k2_saat_yarim, k2_fark, k2_oran, k2_x, k2_saat, k2_topla, k2_dogru_parca, k2_iletki], 15),
}

# ---------------- K3 Doğruların oluşturduğu açılar ----------------
def k3_tumler(R):
    a = R.randint(5, 85)
    return q(f"{a}°'lik açının tümleri kaç derecedir?", f"{90 - a}°", sec(R, f"{90 - a}°", [f"{180 - a}°", f"{a}°" if a != 45 else "50°", f"{90 + a}°", f"{100 - a}°"]),
             f"Tümler açıların toplamı 90°dir: 90 − {a} = {90 - a}°.")
def k3_butunler(R):
    a = R.randint(10, 170)
    return q(f"{a}°'lik açının bütünleri kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{abs(90 - a)}°", f"{180 + a}°", f"{a}°" if a != 90 else "80°", f"{170 - a}°"]),
             f"Bütünler açıların toplamı 180°dir: 180 − {a} = {180 - a}°.")
def k3_ters(R):
    a = R.randint(20, 160)
    return q(f"Kesişen iki doğrunun oluşturduğu açılardan biri {a}°dir. Bu açının ters açısı kaç derecedir?", f"{a}°", sec(R, f"{a}°", [f"{180 - a}°" if a != 90 else "80°", f"{abs(90 - a)}°", f"{360 - a}°", f"{a + 10}°"]),
             "Kesişen iki doğrunun oluşturduğu ters açılar eşittir.")
def k3_komsu(R):
    a = R.randint(20, 160)
    if a == 90: a = 70
    return q(f"Kesişen iki doğrunun oluşturduğu açılardan biri {a}°dir. Bu açının komşusu olan açı kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{a}°", f"{abs(90 - a)}°", f"{360 - a}°", f"{180 - a + 10}°"]),
             f"Kesişen doğrularda komşu açılar bir doğru açı oluşturur; toplamları 180°dir: 180 − {a} = {180 - a}°.")
def k3_paralel(R):
    a = R.randint(25, 155)
    if a == 90: a = 65
    tur = R.choice(['yöndeş', 'iç ters'])
    return q(f"Paralel iki doğruyu bir doğru kesiyor. Oluşan açılardan biri {a}° ise bu açının {tur} açısı kaç derecedir?", f"{a}°", sec(R, f"{a}°", [f"{180 - a}°", f"{abs(90 - a)}°", f"{a + 20}°", f"{360 - a}°"]),
             f"Paralel doğruları kesen bir doğrunun oluşturduğu yöndeş açılar ve iç ters açılar eşittir: {a}°.")
def k3_tb_toplam(R):
    x = R.randint(10, 80)
    return q(f"Bir açının tümleri ile bütünlerinin toplamı {270 - 2 * x}°dir. Bu açı kaç derecedir?", f"{x}°", sec(R, f"{x}°", [f"{x + 10}°", f"{90 - x}°" if 90 - x != x else f"{x + 5}°", f"{180 - x}°", f"{x * 2}°"]),
             f"Açıya x dersek tümleri 90 − x, bütünleri 180 − x olur. (90 − x) + (180 − x) = 270 − 2x = {270 - 2 * x} → 2x = {2 * x} → x = {x}°.")
def k3_kat(R):
    k = R.choice([2, 3, 4, 5, 7, 10]); x = (90 * k - 180) // (k - 1)
    if (90 * k - 180) % (k - 1): raise Atla()
    return q(f"Bir açının bütünleri, tümlerinin {k} katıdır. Bu açı kaç derecedir?", f"{x}°", sec(R, f"{x}°", [f"{90 - x}°", f"{180 - x}°", f"{x + 15}°", f"{x - 10}°"]),
             f"Açıya x dersek: 180 − x = {k} × (90 − x) → 180 − x = {90 * k} − {k}x → {k - 1}x = {90 * k - 180} → x = {x}°. Kontrol: tümleri {90 - x}°, bütünleri {180 - x}° = {k} × {90 - x}.")
def k3_fark_tb(R):
    return q(f"Bir açının bütünleri ile tümleri arasındaki fark kaç derecedir?", "90°", ["180°", "45°", "Açıya göre değişir"],
             "Açıya x dersek (180 − x) − (90 − x) = 90°. Fark açının ölçüsüne bağlı değildir, her zaman 90°dir.")
def k3_kesisen_toplam(R):
    a = R.randint(30, 80)
    return q(f"Kesişen iki doğrunun oluşturduğu iki ters açının toplamı {2 * a}°'dir. Öteki iki açıdan biri kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{a}°", f"{2 * a}°", f"{360 - 2 * a}°", f"{90 - a}°" if a < 90 else "20°"]),
             f"Ters açılar eşit olduğundan her biri {a}°dir. Komşu açılar 180°ye tamamlar: 180 − {a} = {180 - a}°.")

def k3_tum_fark(R):
    x = R.randint(10, 40); a = 90 - 2 * x; b = x + a
    return q(f"Tümler iki açıdan biri diğerinden {a}° büyüktür. Büyük açı kaç derecedir?", f"{b}°", sec(R, f"{b}°", [f"{x}°", f"{b + 10}°", f"{180 - b}°", f"{90 - a}°"]),
             f"Toplam 90°dir. Farkı çıkarıp ikiye böleriz: (90 − {a}) ÷ 2 = {x}° küçük açıdır. Büyük açı {x} + {a} = {b}°.")

def k3_but_kat(R):
    k = R.choice([2, 3, 4, 5, 8, 9])
    if 180 % (k + 1): raise Atla()
    x = 180 // (k + 1)
    return q(f"Bütünler iki açıdan biri diğerinin {k} katıdır. Küçük açı kaç derecedir?", f"{x}°", sec(R, f"{x}°", [f"{k * x}°", f"{90 // (k + 1) if 90 % (k + 1) == 0 else x + 5}°", f"{x + 10}°", f"{180 - 2 * x}°" if 180 - 2 * x != k * x else f"{x - 5}°"]),
             f"x + {k}x = 180° → {k + 1}x = 180° → x = {x}°.")
def k3_kesisen_x(R):
    x = R.randint(8, 35); a = R.randint(2, 4); b = a - R.randint(1, a - 1)
    c = R.randint(1, 15); sol = a * x + c; d = sol - b * x
    if not (10 < sol < 170) or d <= 0: raise Atla()
    f1 = f"{a}x" + (f" + {c}" if c else ""); f2 = (f"{b}x" if b > 1 else "x") + f" + {d}"
    return q(f"Kesişen iki doğrunun oluşturduğu ters açılardan biri ({f1})°, diğeri ({f2})°dir. x kaçtır?", f"{x}", sec(R, x, [x + 2, x - 2, sol, 2 * x, x + 5]),
             f"Ters açılar eşittir: {f1} = {f2}. Her iki taraftan {b if b > 1 else ''}x ve {c} çıkarılırsa {a - b if a - b > 1 else ''}x = {d - c} → x = {x}. Kontrol: iki açı da {sol}°.")

def k3_paralel_komsu(R):
    a = R.randint(25, 155)
    if a == 90: a = 70
    return q(f"Paralel iki doğruyu bir doğru kesiyor. Oluşan açılardan biri {a}° ise bu açının yöndeşinin komşusu olan açı kaç derecedir?", f"{180 - a}°", sec(R, f"{180 - a}°", [f"{a}°", f"{abs(90 - a)}°", f"{360 - a}°", f"{180 - a + 15}°"]),
             f"Yöndeş açı {a}°dir; komşusu ile birlikte doğru açı oluşturur: 180 − {a} = {180 - a}°.")

K3_SABIT_K = [
 q("Kesişen iki doğrunun oluşturduğu ters açılar için hangisi doğrudur?", "Eşittir.", ["Toplamları 90°dir.", "Biri diğerinin iki katıdır.", "Her zaman dik açıdır."], "Kesişen iki doğrunun karşılıklı (ters) açıları her zaman eşittir."),
 q("Ölçüleri toplamı 90° olan iki açıya ne denir?", "Tümler açılar", ["Bütünler açılar", "Ters açılar", "Yöndeş açılar"], "Toplamı 90° olan açılar tümler açılardır."),
 q("Ölçüleri toplamı 180° olan iki açıya ne denir?", "Bütünler açılar", ["Tümler açılar", "Ters açılar", "Dik açılar"], "Toplamı 180° olan açılar bütünler açılardır."),
 q("Kesişen iki doğru kaç açı oluşturur?", "4", ["2", "3", "6"], "Kesişen iki doğru, kesişim noktası etrafında 4 açı oluşturur; karşılıklı olanlar (ters açılar) eşittir."),
]
K3_SABIT_C = [k3_fark_tb(None)]

K[3] = {
 'kolay': uret(K3_SABIT_K + [k3_tumler, k3_butunler, k3_ters, k3_paralel, k3_komsu], 15),
 'zor': uret([k3_komsu, k3_paralel, k3_kesisen_toplam, k3_tum_fark, k3_but_kat, k3_paralel_komsu, k3_tumler, k3_butunler], 15),
 'cokzor': uret(K3_SABIT_C + [k3_tb_toplam, k3_kat, k3_kesisen_x, k3_but_kat, k3_tum_fark, k3_kesisen_toplam, k3_paralel_komsu, k3_paralel], 15),
}

# ---------------- K4 Çokgenler ----------------
def ın(w):
    """Tamlayan eki: kare → karenin, beşgen → beşgenin."""
    return w + ('nin' if w[-1] in 'aeıioöuü' else 'in')
DUZGUN = {3: 'eşkenar üçgen', 4: 'kare', 5: 'düzgün beşgen', 6: 'düzgün altıgen', 8: 'düzgün sekizgen', 10: 'düzgün ongen'}
def k4_ad(R):
    n = R.choice(list(ADLAR))
    return q(f"{n} kenarlı çokgene ne ad verilir?", ADLAR[n].capitalize(), sec(R, ADLAR[n].capitalize(), [v.capitalize() for v in ADLAR.values()]),
             f"Çokgenler kenar sayılarına göre adlandırılır: {n} kenar → {ADLAR[n]}.")
def k4_kose(R):
    n = R.choice(list(ADLAR))
    return q(f"Bir {ADLAR[n]}in kaç köşesi vardır?", f"{n}", sec(R, n, [n - 1, n + 1, 2 * n, n + 2]),
             f"Çokgenlerde köşe sayısı kenar sayısına eşittir: {ADLAR[n]} {n} kenarlı, {n} köşelidir.")
def k4_ucgen(R):
    a, b = R.randint(20, 100), R.randint(20, 100)
    if a + b >= 170: raise Atla()
    c = 180 - a - b
    return q(f"Bir üçgenin iki iç açısı {a}° ve {b}°dir. Üçüncü iç açısı kaç derecedir?", f"{c}°", sec(R, f"{c}°", [f"{a + b}°", f"{360 - a - b}°", f"{c + 10}°", f"{abs(90 - a - b) or 15}°"]),
             f"Üçgenin iç açıları toplamı 180°dir: 180 − ({a} + {b}) = {c}°.")
def k4_duzgun_cevre(R):
    n = R.choice(list(DUZGUN)); a = R.randint(3, 15)
    return q(f"Bir kenarı {a} cm olan {ın(DUZGUN[n])} çevresi kaç cm'dir?", f"{n * a}", sec(R, n * a, [a * (n - 1), a * (n + 1), a + n, a * a]),
             f"{ın(DUZGUN[n]).capitalize()} {n} kenarı da eşittir: {n} × {a} = {n * a} cm.")
def k4_ters_cevre(R):
    n = R.choice([3, 4, 5, 6, 8]); a = R.randint(3, 14)
    return q(f"Çevresi {n * a} cm olan bir {ın(DUZGUN[n])} bir kenarı kaç cm'dir?", f"{a}", sec(R, a, [a + 1, a - 1, n * a // 2, n]),
             f"Düzgün çokgende çevre = kenar sayısı × bir kenar: {n * a} ÷ {n} = {a} cm.")
def k4_eksik_kenar(R):
    k = [R.randint(3, 12) for _ in range(4)]
    return q(f"Kenarları {k[0]} cm, {k[1]} cm, {k[2]} cm ve x cm olan bir dörtgenin çevresi {sum(k)} cm'dir. x kaçtır?", f"{k[3]}", sec(R, k[3], [k[3] + 1, k[3] + 2, sum(k) - k[3], abs(k[3] - 1) or 5]),
             f"x = {sum(k)} − ({k[0]} + {k[1]} + {k[2]}) = {sum(k)} − {k[0] + k[1] + k[2]} = {k[3]} cm.")
def k4_ikiz(R):
    t = R.randint(20, 160)
    if t % 2: t += 1
    if t >= 180: raise Atla()
    return q(f"İkizkenar bir üçgenin tepe açısı {t}°dir. Taban açılarından biri kaç derecedir?", f"{(180 - t) // 2}°", sec(R, f"{(180 - t) // 2}°", [f"{180 - t}°", f"{t}°", f"{(180 - t) // 2 + 10}°", f"{90 - t // 2 + 5}°"]),
             f"İkizkenar üçgende taban açıları eşittir: (180 − {t}) ÷ 2 = {(180 - t) // 2}°.")
def k4_oran(R):
    k = R.choice([(1, 2, 3), (2, 3, 4), (1, 1, 2), (1, 3, 5), (2, 3, 5), (1, 2, 6), (3, 4, 5), (1, 4, 7)])
    t = sum(k);
    if 180 % t: raise Atla()
    u = 180 // t; buyuk = max(k) * u
    return q(f"Bir üçgenin iç açıları {k[0]}, {k[1]} ve {k[2]} sayılarıyla orantılıdır. En büyük açı kaç derecedir?", f"{buyuk}°", sec(R, f"{buyuk}°", [f"{u}°", f"{180 - buyuk}°", f"{buyuk + u}°", f"{max(k) * 10}°"]),
             f"Açılar {k[0]} + {k[1]} + {k[2]} = {t} eş parçaya bölünür: 180 ÷ {t} = {u}°. En büyük açı {max(k)} × {u} = {buyuk}°.")
def k4_eskenar_cevre(R):
    a = R.randint(4, 15); b = R.randint(2, 9)
    return q(f"Kenarı {a} cm olan eşkenar üçgen ile kenarı {a + b} cm olan karenin çevreleri farkı kaç cm'dir?", f"{4 * (a + b) - 3 * a}", sec(R, 4 * (a + b) - 3 * a, [b, 4 * b, 3 * a, 4 * (a + b) - 3 * a + 4]),
             f"Kare: 4 × {a + b} = {4 * (a + b)} cm, eşkenar üçgen: 3 × {a} = {3 * a} cm. Fark {4 * (a + b)} − {3 * a} = {4 * (a + b) - 3 * a} cm.")

def k4_dortgen_aci(R):
    a, b, c = R.randint(60, 120), R.randint(60, 120), R.randint(50, 110)
    d = 360 - a - b - c
    if not (30 <= d <= 170): raise Atla()
    return q(f"Bir dörtgenin üç iç açısı {a}°, {b}° ve {c}°dir. Dördüncü iç açısı kaç derecedir?", f"{d}°", sec(R, f"{d}°", [f"{180 - (a + b + c) % 180}°", f"{d + 10}°", f"{d - 10}°", f"{360 - d}°"]),
             f"Dörtgenin iç açıları toplamı 360°dir: 360 − ({a} + {b} + {c}) = 360 − {a + b + c} = {d}°.")
def k4_esit_cevre(R):
    n1, n2 = R.sample([3, 4, 5, 6, 8], 2)
    a = R.randint(2, 9) * n2
    if (n1 * a) % n2: raise Atla()
    b = n1 * a // n2
    return q(f"Bir kenarı {a} cm olan {DUZGUN[n1]} ile {ın(DUZGUN[n2])} çevreleri eşittir. {ın(DUZGUN[n2]).capitalize()} bir kenarı kaç cm'dir?", f"{b}", sec(R, b, [a, n1 * a, b + 1, b + 2, abs(b - 2) or 1]),
             f"{ın(DUZGUN[n1]).capitalize()} çevresi {n1} × {a} = {n1 * a} cm. {DUZGUN[n2].capitalize()} {n2} kenarlı olduğundan bir kenarı {n1 * a} ÷ {n2} = {b} cm.")
def k4_dik_ucgen(R):
    a = R.randint(15, 75)
    return q(f"Dik açılı bir üçgende dar açılardan biri {a}° ise diğer dar açı kaç derecedir?", f"{90 - a}°", sec(R, f"{90 - a}°", [f"{180 - a}°", f"{90 + a}°", f"{a}°" if a != 45 else "55°", f"{100 - a}°"]),
             f"Dik açı 90° olduğundan öteki iki açının toplamı 180 − 90 = 90°dir: 90 − {a} = {90 - a}°.")
def k4_dis_aci(R):
    a, b = R.randint(30, 80), R.randint(30, 80)
    return q(f"Bir üçgenin iki iç açısı {a}° ve {b}°dir. Üçüncü köşedeki iç açının bütünleri kaç derecedir?", f"{a + b}°", sec(R, f"{a + b}°", [f"{180 - a - b}°", f"{abs(a - b) or 10}°", f"{a + b + 10}°", f"{360 - a - b}°"]),
             f"Üçüncü açı 180 − ({a} + {b}) = {180 - a - b}°. Bütünleri 180 − {180 - a - b} = {a + b}°dir; yani verilen iki açının toplamına eşittir.")

K4_SABIT_K = [
 q("Dörtgenin iç açılarının toplamı kaç derecedir?", "360°", ["180°", "90°", "270°"], "Bir köşegen dörtgeni iki üçgene ayırır: 2 × 180 = 360°."),
 q("Doğru parçalarıyla sınırlanmış kapalı düzlemsel şekle ne denir?", "Çokgen", ["Çember", "Işın", "Açı"], "Çokgenler yalnızca doğru parçalarından oluşan kapalı şekillerdir. Çember eğri olduğu için çokgen değildir."),
 q("Üçgenin iç açılarının toplamı kaç derecedir?", "180°", ["90°", "360°", "270°"], "Her üçgenin iç açıları toplamı 180°dir."),
 q("Aşağıdakilerden hangisi çokgen <b>değildir</b>?", "Daire", ["Üçgen", "Kare", "Beşgen"], "Daire eğri bir çizgiyle (çember) sınırlıdır; çokgenler yalnızca doğru parçalarıyla sınırlanır."),
 q("Karenin bir iç açısı kaç derecedir?", "90°", ["60°", "180°", "45°"], "Karenin dört açısı da dik açıdır: 360 ÷ 4 = 90°."),
]
K4_SABIT_C = [
 qs("Aşağıdaki ifadelerden hangileri doğrudur?<br>I. Bir üçgende iki dik açı bulunabilir.<br>II. Bir üçgende en fazla bir geniş açı bulunabilir.<br>III. Eşkenar üçgen aynı zamanda ikizkenar üçgendir.", ["II ve III", "I ve II", "I ve III", "Yalnız I"], 0,
    "İki dik açının toplamı 180° olur ve üçüncü açıya yer kalmaz (I yanlış). İki geniş açının toplamı 180°'yi geçer; bu yüzden en fazla bir geniş açı olabilir (II doğru). Eşkenar üçgenin en az iki kenarı eşit olduğu için ikizkenardır (III doğru)."),
]

K[4] = {
 'kolay': uret(K4_SABIT_K + [k4_ad, k4_kose, k4_ucgen, k4_duzgun_cevre], 15),
 'zor': uret([k4_ucgen, k4_ters_cevre, k4_eksik_kenar, k4_ikiz, k4_dik_ucgen, k4_dortgen_aci, k4_duzgun_cevre], 15),
 'cokzor': uret(K4_SABIT_C + [k4_oran, k4_eskenar_cevre, k4_esit_cevre, k4_dis_aci, k4_dortgen_aci, k4_ikiz, k4_eksik_kenar], 15),
}

# ---------------- K5 Çember ve üçgen inşası ----------------
def k5_cap(R):
    r = R.randint(2, 30)
    return q(f"Yarıçapı {r} cm olan bir çemberin çapı kaç cm'dir?", f"{2 * r}", sec(R, 2 * r, [r, r + 2, 4 * r, r // 2 or 1, 2 * r + 1]),
             f"Çap, yarıçapın iki katıdır: 2 × {r} = {2 * r} cm.")
def k5_yari(R):
    r = R.randint(2, 30)
    return q(f"Çapı {2 * r} cm olan çemberin yarıçapı kaç cm'dir?", f"{r}", sec(R, r, [2 * r, 4 * r, r + 1, r - 1]),
             f"Yarıçap, çapın yarısıdır: {2 * r} ÷ 2 = {r} cm.")
def k5_tur(R):
    a, b = R.randint(15, 120), R.randint(15, 120)
    c = 180 - a - b
    if c < 5: raise Atla()
    m = max(a, b, c); t = 'dar açılı' if m < 90 else 'dik açılı' if m == 90 else 'geniş açılı'
    return q(f"İki iç açısı {a}° ve {b}° olan üçgen açılarına göre hangi türdendir?", t.capitalize() + " üçgen", sec(R, t.capitalize() + " üçgen", ["Dar açılı üçgen", "Dik açılı üçgen", "Geniş açılı üçgen", "Eşkenar üçgen"]),
             f"Üçüncü açı 180 − ({a} + {b}) = {c}°. En büyük açı {m}° olduğu için üçgen {t}dır.")
def k5_kenar_tur(R):
    k = R.choice([(5, 5, 5), (6, 6, 4), (7, 4, 7), (3, 4, 5), (8, 6, 9), (9, 9, 9), (5, 8, 8), (4, 6, 7)])
    t = 'Eşkenar üçgen' if len(set(k)) == 1 else 'İkizkenar üçgen' if len(set(k)) == 2 else 'Çeşitkenar üçgen'
    return q(f"Kenar uzunlukları {k[0]} cm, {k[1]} cm ve {k[2]} cm olan üçgen kenarlarına göre hangi türdendir?", t, sec(R, t, ['Eşkenar üçgen', 'İkizkenar üçgen', 'Çeşitkenar üçgen', 'Dik açılı üçgen']),
             "Üç kenarı eşitse eşkenar, iki kenarı eşitse ikizkenar, kenarlarının hepsi farklıysa çeşitkenar üçgendir.")
def k5_esitsizlik(R):
    a, b = R.randint(3, 12), R.randint(3, 12)
    alt, ust = abs(a - b) + 1, a + b - 1
    dogru = R.randint(alt, ust)
    yanlis = [a + b, a + b + 1, a + b + 3, abs(a - b), abs(a - b) - 1 if abs(a - b) > 1 else a + b + 5]
    return q(f"İki kenarı {a} cm ve {b} cm olan bir üçgen çizilecektir. Üçüncü kenar aşağıdakilerden hangisi olabilir?", f"{dogru} cm", sec(R, f"{dogru} cm", [f"{y} cm" for y in yanlis if not (alt <= y <= ust)]),
             f"Bir üçgende her kenar, öteki iki kenarın toplamından küçük, farkından büyük olmalıdır: {abs(a - b)} < üçüncü kenar < {a + b}. {dogru} cm bu koşulu sağlar.")
def k5_merkez(R):
    r = R.randint(3, 20); d = R.randint(1, 3 * r)
    yer = 'çemberin iç bölgesinde' if d < r else 'çemberin üzerinde' if d == r else 'çemberin dış bölgesinde'
    return q(f"Yarıçapı {r} cm olan bir çemberin merkezine {d} cm uzaklıktaki bir nokta nerededir?", yer.capitalize(), sec(R, yer.capitalize(), ['Çemberin iç bölgesinde', 'Çemberin üzerinde', 'Çemberin dış bölgesinde', 'Merkezin üzerinde']),
             f"Merkeze uzaklık yarıçaptan küçükse iç bölgede, eşitse çemberin üzerinde, büyükse dış bölgededir. {d} ile {r} karşılaştırılır → {yer}.")
def k5_pergel(R):
    r = R.randint(2, 9)
    return q(f"Pergelin açıklığı {r} cm ayarlanarak çizilen çemberin çapı kaç cm olur?", f"{2 * r}", sec(R, 2 * r, [r, r + 2, 3 * r, 2 * r + 2]),
             f"Pergelin açıklığı çemberin yarıçapıdır. Çap = 2 × {r} = {2 * r} cm.")
def k5_cembers(R):
    r1, r2 = R.randint(2, 9), R.randint(2, 9)
    return q(f"Yarıçapları {r1} cm ve {r2} cm olan iki çember, merkezlerini birleştiren doğru üzerinde dıştan birbirine değiyor. Merkezler arası uzaklık kaç cm'dir?", f"{r1 + r2}", sec(R, r1 + r2, [abs(r1 - r2) or r1 + r2 + 2, 2 * (r1 + r2), r1 + r2 + 1, r1 * r2]),
             f"Dıştan değen çemberlerin merkezleri arası uzaklık yarıçapların toplamıdır: {r1} + {r2} = {r1 + r2} cm.")
def k5_kare_ici(R):
    a = R.randint(4, 30)
    return q(f"Kenarı {2 * a} cm olan bir karenin içine kenarlarına değecek biçimde en büyük çember çiziliyor. Çemberin yarıçapı kaç cm'dir?", f"{a}", sec(R, a, [2 * a, 4 * a, a + 2, a // 2 or 1]),
             f"Çemberin çapı karenin kenarına eşit olur: {2 * a} cm. Yarıçap {2 * a} ÷ 2 = {a} cm.")

def k5_esit_cember(R):
    r = R.randint(2, 12); n = R.randint(2, 5)
    return q(f"Yarıçapı {r} cm olan {n} eş çember, merkezleri bir doğru üzerinde olacak ve yan yana dıştan değecek biçimde diziliyor. İlk çemberin en solundan son çemberin en sağına kadar uzunluk kaç cm'dir?", f"{2 * r * n}", sec(R, 2 * r * n, [r * n, 2 * r * n - r, 2 * r * (n - 1), 2 * r * n + 2 * r]),
             f"Her çemberin çapı 2 × {r} = {2 * r} cm. {n} çap yan yana: {n} × {2 * r} = {2 * r * n} cm.")
def k5_merkez_uzak(R):
    r = R.randint(3, 12)
    return q(f"Merkezi O, yarıçapı {r} cm olan bir çemberin üzerindeki A ve B noktaları ile O noktası aynı doğru üzerindedir (O, A ile B arasındadır). |AB| kaç cm'dir?", f"{2 * r}", sec(R, 2 * r, [r, r + 2, 3 * r, r * r]),
             f"O merkez olduğundan |OA| = |OB| = {r} cm. AB çaptır: {r} + {r} = {2 * r} cm.")
def k5_cevre_ucgen(R):
    r = R.randint(3, 12)
    return q(f"O merkezli, yarıçapı {r} cm olan çemberin üzerindeki A ve B noktaları için |AB| = {r} cm'dir. OAB üçgeni kenarlarına göre hangi türdendir?", "Eşkenar üçgen", sec(R, "Eşkenar üçgen", ["Çeşitkenar üçgen", "Dik açılı üçgen", "Geniş açılı üçgen"]),
             f"|OA| ve |OB| yarıçaptır ({r} cm); |AB| de {r} cm verilmiştir. Üç kenar eşit olduğu için eşkenar üçgendir.")

K5_SABIT_K = [
 q("Merkezden çember üzerindeki bir noktaya çizilen doğru parçasına ne denir?", "Yarıçap", ["Çap", "Merkez", "Kiriş"], "Merkezi çember üzerindeki bir noktaya birleştiren doğru parçası yarıçaptır."),
 q("Bir düzlemde sabit bir noktaya eşit uzaklıktaki noktaların oluşturduğu kapalı eğriye ne denir?", "Çember", ["Daire", "Çokgen", "Açı"], "Bu sabit nokta çemberin merkezidir; merkezden çembere olan uzaklık yarıçaptır."),
 q("Çember ile iç bölgesinin birleşimine ne denir?", "Daire", ["Çap", "Yarıçap", "Merkez"], "Çember yalnızca eğridir; çember ve iç bölgesi birlikte daireyi oluşturur."),
 q("Çember çizmek için hangi araç kullanılır?", "Pergel", ["Gönye", "İletki", "Termometre"], "Pergelin sivri ucu merkeze konur, açıklığı yarıçap olarak ayarlanır."),
]
K5_SABIT_C = [
 qs("Kenar uzunlukları aşağıda verilen üçlülerden hangisiyle bir üçgen çizilemez?", ["3 cm, 4 cm, 9 cm", "5 cm, 5 cm, 8 cm", "6 cm, 7 cm, 8 cm", "4 cm, 4 cm, 4 cm"], 0,
    "3 + 4 = 7 cm, 9 cm'den küçüktür; kısa iki kenar uzun kenara yetişemez. Üçgen çizilebilmesi için her iki kenarın toplamı üçüncü kenardan büyük olmalıdır."),
]

K[5] = {
 'kolay': uret(K5_SABIT_K + [k5_cap, k5_yari, k5_kenar_tur, k5_pergel], 15),
 'zor': uret([k5_tur, k5_merkez, k5_kenar_tur, k5_merkez_uzak, k5_cap, k5_yari], 15),
 'cokzor': uret(K5_SABIT_C + [k5_esitsizlik, k5_cembers, k5_kare_ici, k5_esit_cember, k5_cevre_ucgen, k5_tur], 15),
}

U = {
 'kolay': uret([k1_topla, k2_tur, k3_tumler, k3_butunler, k4_ad, k4_ucgen, k5_cap, k2_iletki, k1_orta, k4_kose], 20),
 'zor': uret([k1_parca, k2_saat, k3_komsu, k3_paralel, k4_ikiz, k4_ters_cevre, k5_tur, k5_merkez, k1_fark, k4_eksik_kenar], 20),
 'cokzor': uret([k1_dort, k2_saat_yarim, k3_kat, k3_tb_toplam, k4_oran, k5_esitsizlik, k5_cembers, k2_fark, k4_eskenar_cevre, k1_ters_parca, k5_kare_ici], 20),
}
