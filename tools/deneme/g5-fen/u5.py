# 5. sınıf Fen Bilimleri · 5. ünite: Maddenin Doğası
K = {}

# ---------------- K1 Tanecikli yapı ----------------
HAL = {"Katı": ["Buz küpü", "Demir çivi", "Tahta kalem", "Taş", "Tuz kristali", "Silgi"], "Sıvı": ["Süt", "Zeytinyağı", "Deniz suyu", "Meyve suyu", "Bal", "Kolonya"],
       "Gaz": ["Su buharı", "Balonun içindeki hava", "Oksijen", "Karbondioksit", "Ocak gazı", "Parfüm kokusu"]}
OZ = [("Tanecikler arası boşluk çok az, tanecikler yalnız titreşir", "Katı"), ("Tanecikler birbiri üzerinden kayar, kabın şeklini alır ama hacmi belirlidir", "Sıvı"),
      ("Tanecikler serbest ve hızlı hareket eder, belirli şekli ve hacmi yoktur", "Gaz"), ("Belirli şekli ve hacmi vardır", "Katı"), ("Kolayca sıkıştırılabilir", "Gaz"),
      ("Bulunduğu kabın şeklini alır; dökülebilir ama sıkıştırılamaz", "Sıvı"), ("Tanecikleri en düzenli dizilmiştir", "Katı"), ("Bulunduğu kabın tamamını doldurur", "Gaz")]
def k1_oz(R):
    t, h = R.choice(OZ)
    return q(f"“{t}.” özelliği maddenin hangi hâline aittir?", h, ["Katı", "Sıvı", "Gaz", "Hiçbiri"][:0] + [x for x in ["Katı", "Sıvı", "Gaz"] if x != h] + ["Üç hâle de aittir"], f"{t} → {h}.")
S1 = [("Madde çok küçük taneciklerden oluşur.", True, ""), ("Tanecikler arasında boşluk vardır.", True, ""), ("Katı tanecikleri hiç hareket etmez.", False, "katı tanecikleri titreşir"),
      ("Gazların belirli bir hacmi vardır.", False, "gazların belirli şekli ve hacmi yoktur"), ("Sıvılar bulundukları kabın şeklini alır.", True, ""), ("Gazlar sıkıştırılabilir.", True, ""),
      ("Tanecikler sürekli hareket eder.", True, ""), ("Sıvıların tanecikleri arasındaki boşluk gazlardakinden fazladır.", False, "gazlarda boşluk en fazladır"),
      ("Katıların belirli şekli vardır.", True, ""), ("Su kolayca sıkıştırılabilir.", False, "sıvılar neredeyse sıkıştırılamaz"), ("Gaz tanecikleri en hızlı hareket eden taneciklerdir.", True, ""),
      ("Su ile alkol karışınca toplam hacim artar.", False, "toplam hacim azalır; tanecikler boşluklara yerleşir")]
K1_K = [
 q("Maddeyi oluşturan çok küçük yapı birimlerine verilen ad hangisidir?", "Tanecik", ["Hücre", "Doku", "Işın"], "Maddeler gözle görülemeyecek kadar küçük taneciklerden oluşur."),
 q("Bardaktaki suyun bardağın şeklini alması hangi özelliğinden kaynaklanır?", "Sıvı olması", ["Katı olması", "Gaz olması", "Opak olması"], "Sıvılar bulundukları kabın şeklini alır."),
 q("Bir balonun içine üflenen havanın balonun her yerine yayılması hangi hâlin özelliğidir?", "Gaz", ["Katı", "Sıvı", "Hiçbiri"], "Gazlar bulundukları kabı tamamen doldurur."),
 q("Tanecikleri yalnızca titreşim hareketi yapan madde hâli hangisidir?", "Katı", ["Sıvı", "Gaz", "Hepsi"], "Katı tanecikleri yerlerinde titreşir."),
 q("Mutfakta pişen yemeğin kokusunun salona kadar gelmesi neyi gösterir?", "Gaz taneciklerinin hareket edip yayıldığını", ["Taneciklerin hareket etmediğini", "Kokunun bir katı olduğunu", "Havanın opak olduğunu"], "Koku tanecikleri hava içinde hareket ederek yayılır."),
]
K1_Z = [
 q("Şırınganın ucu kapatılıp pistona bastırıldığında içindeki hava sıkışıyor ama su sıkışmıyor. Bunun nedeni hangisidir?", "Gaz tanecikleri arasında çok boşluk olması", ["Suyun taneciklerinin olmaması", "Havanın sıvı olması", "Suyun gaz olması"], "Gazlarda tanecikler arası boşluk çok fazladır; sıvılarda azdır."),
 q("50 mL su ile 50 mL alkol karıştırılınca toplam hacmin 100 mL'den az çıkması neyi gösterir?", "Tanecikler arasında boşluk olduğunu", ["Taneciklerin yok olduğunu", "Suyun buharlaştığını", "Alkolün katı olduğunu"], "Küçük tanecikler büyüklerin arasındaki boşluklara yerleşir."),
 q("Buz küpünün tabakta şeklini korurken suyun yayılması nasıl açıklanır?", "Katı tanecikleri yerinde titreşir, sıvı tanecikleri birbiri üzerinden kayar.", ["Buzun tanecikleri yoktur.", "Suyun tanecikleri hiç hareket etmez.", "Buz bir gazdır."], "Katı taneciklerin yerleri sabittir; sıvı tanecikleri kayarak hareket eder."),
 q("Tanecikler arası boşluğa göre maddenin hâlleri azdan çoğa nasıl sıralanır?", "Katı < Sıvı < Gaz", ["Gaz < Sıvı < Katı", "Sıvı < Katı < Gaz", "Katı < Gaz < Sıvı"], "Boşluk en az katıda, en çok gazdadır."),
]
K1_C = [
 q("Sıcak ve soğuk su dolu iki bardağa aynı anda birer damla mürekkep damlatılıyor. Mürekkep sıcak suda daha hızlı yayılıyor. Bu gözlemden hangi sonuç çıkar?", "Sıcaklık arttıkça tanecikler daha hızlı hareket eder.", ["Sıcak suda tanecik yoktur.", "Mürekkep soğuk suda katılaşır.", "Tanecikler sıcakta yavaşlar."], "Isınan maddenin tanecikleri daha hızlı hareket eder; karışma hızlanır."),
 q("Bisiklet lastiğine pompayla çok fazla hava basılabilmesi hangi özellikle açıklanır?", "Gazların sıkıştırılabilmesi", ["Sıvıların sıkıştırılabilmesi", "Katıların akışkan olması", "Havanın taneciklerinin olmaması"], "Gaz tanecikleri arasında geniş boşluklar vardır; tanecikler birbirine yaklaştırılabilir."),
 q("Kapalı bir şişedeki parfüm kokusu dışarı yayılmazken kapak açılınca odaya yayılıyor. Hangi açıklama doğrudur?", "Parfüm tanecikleri hareket eder; kapak açılınca havaya karışıp yayılır.", ["Parfüm kapak açılınca tanecik üretir.", "Kapalı şişede tanecikler durur.", "Koku tanecikleri yalnızca ışıkta hareket eder."], "Tanecikler her zaman hareket eder; kapak engel olduğu için dışarı çıkamazlar."),
 q("Bir öğrenci “Katıların tanecikleri hareket etmediği için katılar hiç ısınmaz.” diyor. Bu düşüncenin hatası nedir?", "Katı tanecikleri de titreşir ve ısındıkça titreşimleri artar.", ["Katılar gerçekten hiç ısınmaz.", "Katıların taneciği yoktur.", "Katı tanecikleri serbestçe yer değiştirir."], "Katı tanecikleri titreşim hareketi yapar; ısı alınca titreşim hızlanır."),
]
K[1] = {
 'kolay': uret(K1_K + [grup_s(HAL, ["“{x}” maddenin hangi hâlindedir?", "Oda koşullarında “{x}” hangi hâldedir?"], "{x} → {g}.", ekstra=["Plazma"]), k1_oz, dogru_s(S1, DS("Tanecikli yapı"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_oz, grup_hangi_s(HAL, ["Aşağıdakilerden hangisi oda koşullarında {g} hâldedir?"]), dogru_s(S1, YS("Maddenin hâlleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [grup_hangi_s(HAL, ["Aşağıdakilerden hangisi {g} hâlde değildir?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Isı ve sıcaklık ----------------
def k2_karis(R):
    a = R.choice([10, 20, 30, 40]); b = R.choice([x for x in [50, 60, 70, 80, 90] if (x + a) % 2 == 0])
    o = (a + b) // 2; mad = R.choice(["su", "süt"])
    return q(f"Eşit miktarda {a} °C ve {b} °C {mad} karıştırılıyor. Isı kaybı olmadığına göre karışımın son sıcaklığı yaklaşık kaç °C olur?", f"{o} °C",
             sec(R, f"{o} °C", [f"{a + b} °C", f"{b - a} °C", f"{a} °C", f"{b} °C", f"{o + 10} °C"]), f"Eşit miktarlarda son sıcaklık iki sıcaklığın ortalamasıdır: ({a} + {b}) ÷ 2 = {o} °C.")
def k2_yon(R):
    S = R.choice([("sıcak çay", "soğuk metal kaşık"), ("ılık el", "buzlu su"), ("sıcak tencere", "soğuk mutfak tezgâhı"), ("güneşte ısınmış taş", "serin gölge"), ("sıcak süt", "soğuk bardak")])
    return q(f"{S[0].capitalize()} ile {S[1]} temas ediyor. Isı alışverişi nasıl olur?", f"Isı {S[0]}dan {S[1]}ya geçer." if False else f"Isı, {S[0]} tarafından {S[1]} tarafına geçer.",
             [f"Isı, {S[1]} tarafından {S[0]} tarafına geçer.", "Isı alışverişi olmaz.", "İkisi de ısı alır."], "Isı her zaman sıcaklığı yüksek olandan düşük olana akar.")
def k2_sinir(R):
    a = R.choice([5, 10, 15, 20]); b = R.choice([60, 70, 80, 90])
    return q(f"{a} °C'lik bir cisim {b} °C'lik suyun içine bırakılıyor. Isı alışverişi bittiğinde ortak sıcaklık hangi aralıkta olabilir?", f"{a} °C ile {b} °C arasında",
             [f"{a} °C'den düşük", f"{b} °C'den yüksek", f"Tam olarak {a + b} °C"], "Son sıcaklık iki başlangıç sıcaklığının arasında olur.")
F2 = [("Isı", "Sıcaklık farkı nedeniyle bir maddeden diğerine aktarılan enerji"), ("Sıcaklık", "Bir maddenin ne kadar sıcak ya da soğuk olduğunun ölçüsü"), ("Termometre", "Sıcaklığı ölçmeye yarayan araç"),
      ("Isı alışverişi", "Sıcaklıkları farklı maddeler arasında enerjinin aktarılması"), ("Derece Celsius", "Sıcaklık birimi (°C)"), ("Joule", "Isının birimi"), ("Kalorimetre kabı", "Isı ölçümünde kullanılan araç")]
S2 = [("Isı sıcak maddeden soğuk maddeye akar.", True, ""), ("Isı alışverişi sıcaklıklar eşitlenince durur.", True, ""), ("Isı alışverişi soğuktan sıcağa doğrudur.", False, "sıcaktan soğuğa doğrudur"),
      ("Sıcaklık termometreyle ölçülür.", True, ""), ("Isı alan maddenin sıcaklığı genellikle artar.", True, ""), ("Isı ve sıcaklık aynı kavramdır.", False, "ısı bir enerji, sıcaklık bir ölçümdür"),
      ("Isının birimi derece Celsius'tur.", False, "°C sıcaklık birimidir; ısının birimi joule ve kaloridir"), ("Isı bir enerji türüdür.", True, ""), ("Isı veren maddenin sıcaklığı artar.", False, "ısı veren maddenin sıcaklığı azalır"),
      ("Sıcaklık madde miktarına bağlı değildir.", True, ""), ("Isı madde miktarına bağlı değildir.", False, "ısı madde miktarına bağlıdır")]
K2_K = [
 q("Ateşimizi ölçmek için hangi araç kullanılır?", "Termometre", ["Dinamometre", "Terazi", "Mikroskop"], "Termometre sıcaklık ölçer."),
 q("Soğuk bir günde sıcak çayın bardağını tutan ellerimizin ısınmasının nedeni hangisidir?", "Bardaktan ellerimize ısı geçmesi", ["Ellerimizden bardağa ısı geçmesi", "Bardağın ışık yayması", "Çayın soğuk olması"], "Isı sıcak bardaktan daha soğuk ellere geçer."),
 q("Sıcaklık hangi birimle ifade edilir?", "Derece Celsius (°C)", ["Newton (N)", "Kilogram (kg)", "Metre (m)"], "Sıcaklık °C ile ifade edilir."),
 q("Buzdolabına konan ılık suyun soğumasının nedeni hangisidir?", "Suyun ısı vermesi", ["Suyun ısı alması", "Suyun kütlesinin artması", "Suyun ışık alması"], "Ilık su, daha soğuk ortama ısı verir ve sıcaklığı düşer."),
 q("Isı alışverişi ne zaman sona erer?", "Maddelerin sıcaklıkları eşitlendiğinde", ["Maddelerden biri tükendiğinde", "Hiçbir zaman", "Maddeler buzdolabına konduğunda"], "Sıcaklık farkı kalmayınca ısı akışı durur."),
]
K2_Z = [
 q("Bir bardak ve bir kova kaynar su aynı sıcaklıktadır. Hangisi doğrudur?", "Sıcaklıkları aynı, kovadaki suyun ısısı daha fazladır.", ["İkisinin ısısı aynıdır.", "Bardaktaki suyun sıcaklığı daha yüksektir.", "Kovadaki suyun sıcaklığı daha yüksektir."], "Sıcaklık madde miktarına bağlı değildir; ısı (enerji) ise miktar arttıkça artar."),
 q("Elimizi buzlu suya soktuğumuzda üşümemizin nedeni hangisidir?", "Elimizden suya ısı geçmesi", ["Sudan elimize soğuk geçmesi", "Suyun elimize ısı vermesi", "Elimizin sıcaklığının artması"], "“Soğuk” geçmez; elimiz ısı kaybeder ve üşürüz."),
 q("Yazın güneşte kalan bir metal bankın elimizi yakmasının nedeni hangisidir?", "Bankın sıcaklığının elimizden yüksek olması ve ısının elimize geçmesi", ["Bankın ışık kaynağı olması", "Metalin soğuk olması", "Elimizin banka ısı vermesi"], "Isı sıcak olandan soğuk olana akar."),
]
K2_C = [
 q("60 °C'lik 1 litre su ile 20 °C'lik 3 litre su karıştırılıyor. Son sıcaklık için hangisi doğrudur?", "40 °C'den düşük olur; çünkü soğuk su daha fazladır.", ["Tam 40 °C olur.", "40 °C'den yüksek olur.", "60 °C olur."], "Miktarı fazla olan suyun sıcaklığına daha yakın bir son sıcaklık oluşur: (60 + 3·20) ÷ 4 = 30 °C."),
 q("Sıcaklıkları 80 °C olan büyük bir tencere çorba ile küçük bir kâse çorba aynı odaya bırakılıyor. Hangisi daha çabuk soğur?", "Küçük kâsedeki çorba", ["Büyük tenceredeki çorba", "İkisi aynı anda soğur", "Hiçbiri soğumaz"], "Az miktardaki maddenin verecek ısısı azdır; daha çabuk soğur."),
 q("Isı alışverişiyle ilgili deneyde termometrenin sıcak suya konunca değerinin önce yükselip sonra sabit kalması neyi gösterir?", "Termometre ile su arasındaki ısı alışverişi bitmiş ve sıcaklıklar eşitlenmiştir.", ["Termometre bozulmuştur.", "Su ısı almaya başlamıştır.", "Isı soğuktan sıcağa geçmiştir."], "Termometre de ısı alır; sıcaklığı suyunkine eşitlenince değer sabitlenir."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_yon, tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Isı ve sıcaklık"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_karis, k2_sinir, kavram_s(F2, bol=(3, None)), dogru_s(S2, YS("Isı ve sıcaklık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_karis, k2_sinir, k2_yon, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

# ---------------- K3 Hâl değişimi, ısı iletimi, yalıtım ----------------
HD = {"Erime": ["Dondurmanın güneşte akması", "Tereyağının sıcak tavada sıvılaşması", "Karların ilkbaharda yok olması", "Mumun alev yanında akması"],
      "Donma": ["Kışın su borusundaki suyun buz olması", "Buzluğa konan meyve suyunun katılaşması", "Göl yüzeyinin buz tutması"],
      "Buharlaşma": ["Islak çamaşırın kuruması", "Yağmurdan sonra su birikintisinin kaybolması", "Kaynayan suyun azalması", "Islak saçın kuruması"],
      "Yoğuşma": ["Soğuk bardağın dışının terlemesi", "Banyo aynasının buğulanması", "Sabah çimenlerde çiy oluşması", "Kışın cam içinde su damlacıkları oluşması"],
      "Süblimleşme": ["Naftalinin zamanla küçülmesi", "Kuru buzun duman çıkararak yok olması"]}
ISIAL = {"Erime": "alır", "Buharlaşma": "alır", "Süblimleşme": "alır", "Donma": "verir", "Yoğuşma": "verir"}
GECIS = {"Erime": "Katı → sıvı", "Donma": "Sıvı → katı", "Buharlaşma": "Sıvı → gaz", "Yoğuşma": "Gaz → sıvı", "Süblimleşme": "Katı → gaz"}
ILET = {"İyi iletken": ["Bakır", "Alüminyum", "Demir", "Gümüş", "Çelik"], "Yalıtkan (kötü iletken)": ["Tahta", "Plastik", "Yün", "Köpük", "Cam", "Hava", "Mantar"]}
def k3_isi(R):
    h = R.choice(list(ISIAL)); d = f"Isı {ISIAL[h]}"
    return q(f"{h} sırasında madde ısı alır mı, verir mi?", d, sec(R, d, ["Isı alır", "Isı verir", "Isı alışverişi olmaz", "Önce alır, sonra verir"]), f"{h} ({GECIS[h]}): ısı {ISIAL[h]}.")
def k3_gecis(R):
    h = R.choice(list(GECIS))
    return q(f"“{GECIS[h]}” hâl değişimine ne ad verilir?", h, sec(R, h, [x for x in GECIS if x != h]), f"{GECIS[h]}: {h}.")
S3 = [("Erime sırasında madde ısı alır.", True, ""), ("Donma sırasında madde ısı alır.", False, "donmada ısı verilir"), ("Yoğuşma gaz hâlden sıvı hâle geçiştir.", True, ""),
      ("Metaller ısıyı iyi iletir.", True, ""), ("Tahta ısıyı metalden daha iyi iletir.", False, "tahta yalıtkandır"), ("Yalıtım enerji tasarrufu sağlar.", True, ""),
      ("Buharlaşma sırasında madde ısı verir.", False, "buharlaşmada ısı alınır"), ("Çift camlı pencereler ısı kaybını azaltır.", True, ""), ("Hava kötü bir ısı iletkenidir.", True, ""),
      ("Tencere sapları ısıyı iyi ileten metalden yapılmalıdır.", False, "sap yalıtkandan yapılır ki eli yakmasın"), ("Naftalinin küçülmesi süblimleşmedir.", True, ""),
      ("Yün giysiler vücut ısısının kaybını azaltır.", True, ""), ("Yoğuşma ısı alarak gerçekleşir.", False, "yoğuşmada ısı verilir")]
K3_K = [
 q("Buzun erimesi hangi hâl değişimine örnektir?", "Katıdan sıvıya", ["Sıvıdan katıya", "Sıvıdan gaza", "Gazdan sıvıya"], "Erime katı → sıvı geçişidir."),
 q("Aşağıdakilerden hangisi ısıyı en iyi iletir?", "Bakır tel", ["Tahta kaşık", "Plastik bardak", "Yün eldiven"], "Metaller iyi iletkendir."),
 q("Tencerelerin gövdesinin metal yapılmasının nedeni hangisidir?", "Isıyı yemeğe çabuk iletmesi", ["Isıyı hiç iletmemesi", "Hafif olması", "Işık geçirmesi"], "Metal ısıyı iyi iletir; yemek çabuk pişer."),
 q("Kışın yün kazak giymemizin amacı nedir?", "Vücut ısısının kaybını azaltmak", ["Vücudu soğutmak", "Isıyı dışarı iletmek", "Ağırlığımızı artırmak"], "Yün yalıtkandır; ısı kaybını azaltır."),
 q("Kışın evlerin dış duvarlarına yalıtım levhası kaplanmasının amacı nedir?", "Isı kaybını azaltarak enerji tasarrufu sağlamak", ["Evi daha soğuk yapmak", "Duvarları ısı iletken yapmak", "Işığı içeri almak"], "Mantolama ısı yalıtımıdır."),
]
K3_Z = [
 q("Buzdolabından çıkarılan soğuk şişenin dışında su damlacıkları oluşmasının nedeni hangisidir?", "Havadaki su buharının soğuk şişeye değince yoğuşması", ["Şişenin içindeki suyun dışarı sızması", "Şişenin erimesi", "Havanın donması"], "Su buharı soğuk yüzeyde ısı verip sıvıya dönüşür."),
 q("Termosun çift cidarlı olup aradaki havasının boşaltılmasının amacı nedir?", "Isı iletimini azaltıp içeceğin sıcaklığını korumak", ["Isıyı daha hızlı iletmek", "Termosu ağırlaştırmak", "İçeceği soğutmak"], "Boşluk ısıyı neredeyse iletmez; içerideki sıcaklık uzun süre korunur."),
 q("Metal kaşık ile tahta kaşık aynı anda sıcak çorbaya konuyor. Kısa süre sonra hangisinin sapı daha çok ısınır?", "Metal kaşığın", ["Tahta kaşığın", "İkisi aynı ısınır", "Hiçbiri ısınmaz"], "Metal ısıyı iyi iletir; tahta yalıtkandır."),
 q("Kışın göllerin yüzeyinin donması sırasında su çevresine ne yapar?", "Isı verir.", ["Isı alır.", "Isı alışverişi yapmaz.", "Işık yayar."], "Donma sırasında madde ısı verir."),
]
K3_C = [
 q("Yaz aylarında testideki suyun serin kalmasının nedeni hangisidir?", "Testinin gözeneklerinden sızan suyun buharlaşırken ısı alması", ["Toprağın ısıyı iyi iletmesi", "Testinin suyu dondurması", "Suyun yoğuşarak ısı alması"], "Buharlaşma ısı alarak gerçekleşir; testideki su ısı kaybedip serinler."),
 q("Bir ailenin kış faturası çok yüksek geliyor. Aşağıdakilerden hangisi ısı yalıtımıyla faturayı düşürmeye <b>yardımcı olmaz</b>?", "Pencereleri gün boyu açık bırakmak", ["Tek camları çift camla değiştirmek", "Dış duvarlara mantolama yaptırmak", "Kapı aralıklarına fitil çekmek"], "Açık pencereler ısının dışarı kaçmasına yol açar."),
 q("Kutuplarda yaşayan hayvanların kalın kürk ve yağ tabakasına sahip olması hangi kavramla açıklanır?", "Isı yalıtımı", ["Isı iletimi", "Yoğuşma", "Erime"], "Kürk ve yağ, vücut ısısının dışarı kaçmasını engelleyen yalıtkanlardır."),
 q("Dışarıda −5 °C hava varken bir öğrenci eldivenle tuttuğu metal korkuluğun soğuk gelmediğini, çıplak elle tutunca çok soğuk geldiğini fark ediyor. Bunun nedeni hangisidir?", "Eldivenin yalıtkan olup elden metale ısı geçişini yavaşlatması", ["Eldivenin metali ısıtması", "Metalin eldivenle temas edince ısınması", "Eldivenin soğuğu iletmesi"], "Metal elden hızla ısı çeker; yalıtkan eldiven bu ısı akışını yavaşlatır."),
]
K[3] = {
 'kolay': uret(K3_K + [k3_gecis, grup_s(HD, ["“{x}” hangi hâl değişimine örnektir?"], "{x} → {g}."), dogru_s(S3, DS("Hâl değişimi ve ısı iletimi"))], 15, tavan=3),
 'zor': uret(K3_Z + [k3_isi, grup_s(HD, ["Günlük yaşamdaki “{x}” olayı hangi hâl değişimidir?"], "{x} → {g}."), grup_hangi_s(ILET, ["Aşağıdakilerden hangisi {g} bir maddedir?"]), dogru_s(S3, YS("Hâl değişimi, iletim ve yalıtım"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_isi, grup_hangi_s(HD, ["Aşağıdakilerden hangisi {g} örneği değildir?"], degil=True), grup_hangi_s(ILET, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S3), oncul_s(S3, 4)], 15, tavan=3),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([
   q("Maddenin üç hâli hangi seçenekte doğru verilmiştir?", "Katı, sıvı, gaz", ["Katı, sıvı, ışık", "Sıcak, ılık, soğuk", "Saydam, opak, yarı saydam"], "Madde doğada katı, sıvı ve gaz hâlinde bulunur."),
   q("Su kaynatılınca oluşan buhar hangi hâldedir?", "Gaz", ["Katı", "Sıvı", "Hiçbiri"], "Su buharı gaz hâlindedir."),
   q("Isı kavramını doğru açıklayan ifade hangisidir?", "Bir enerji türüdür.", ["Termometreyle ölçülür.", "Birimi °C'dir.", "Soğuktan sıcağa akar."], "Isı enerjidir; termometre sıcaklık ölçer."),
   q("Sıcak çorbayı karıştırırken elimizin yanmaması için hangi kaşık kullanılmalıdır?", "Tahta kaşık", ["Alüminyum kaşık", "Demir kaşık", "Bakır kaşık"], "Tahta yalıtkandır."),
   q("Sıvıların hangi özelliği vardır?", "Belirli hacimleri vardır ama kabın şeklini alırlar.", ["Belirli şekilleri vardır.", "Kolayca sıkıştırılırlar.", "Bulundukları kabın tamamını doldururlar."], "Sıvıların şekli kaba göre değişir, hacmi değişmez."),
   q("Erime sırasında buzun yaptığı nedir?", "Isı alır.", ["Isı verir.", "Işık verir.", "Kütlesini yitirir."], "Erime ısı alarak gerçekleşir."),
   q("Sıcaklığı ölçmek için kullanılan birim hangisidir?", "°C", ["N", "kg", "cm"], "Sıcaklık birimi derece Celsius'tur."),
   q("Isının sıcak maddeden soğuk maddeye geçmesine ne ad verilir?", "Isı alışverişi", ["Yoğuşma", "Yalıtım", "Süblimleşme"], "Sıcaklık farkı olan maddeler arasında ısı alışverişi olur."),
   q("Kış aylarında çift camlı pencere kullanmak ne sağlar?", "Isı kaybını azaltır.", ["Isı kaybını artırır.", "Evin ışığını keser.", "Camların donmasını sağlar."], "İki cam arasındaki hava ısıyı kötü iletir."),
   q("Islak çamaşırların rüzgârlı ve güneşli havada çabuk kurumasının nedeni hangisidir?", "Buharlaşmanın hızlanması", ["Yoğuşmanın hızlanması", "Donmanın hızlanması", "Erimenin hızlanması"], "Sıcaklık ve rüzgâr buharlaşmayı hızlandırır."),
   q("Gaz taneciklerinin hareketi için hangisi doğrudur?", "Serbest ve hızlıdır.", ["Yalnızca titreşimdir.", "Hiç hareket etmezler.", "Katılardan yavaştır."], "Gaz tanecikleri en serbest ve en hızlı hareket eden taneciklerdir."),
   q("Hangisi ısı yalıtımı amacıyla kullanılır?", "Köpük levha", ["Bakır levha", "Demir levha", "Alüminyum folyo levha"], "Köpük yalıtkandır; metaller iyi iletkendir."),
   q("Tereyağının sıcak tavada sıvılaşması hangi olaydır?", "Erime", ["Donma", "Yoğuşma", "Buharlaşma"], "Katı → sıvı erimedir."),
   k2_karis, dogru_s(SU, DS("Madde ve ısı")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir şişedeki suyun tamamen donunca şişeyi çatlatabilmesi neyi gösterir?", "Su donarken hacmi artar.", ["Su donarken hacmi azalır.", "Buz sıvı hâldedir.", "Donma ısı alarak olur."], "Su, donduğunda genleşen ender maddelerdendir; bu yüzden kışın su boruları patlayabilir."),
   q("Kaynayan suyun üzerinde tutulan soğuk bir tabakta su damlaları oluşuyor. Bu olaylar sırasıyla hangi hâl değişimleridir?", "Buharlaşma, yoğuşma", ["Erime, donma", "Yoğuşma, buharlaşma", "Donma, erime"], "Su ısı alıp buharlaşır; buhar soğuk tabakta ısı verip yoğuşur."),
   q("Sıcaklık ile tanecik hareketi arasındaki ilişki hangisidir?", "Sıcaklık arttıkça tanecikler daha hızlı hareket eder.", ["Sıcaklık arttıkça tanecikler durur.", "İkisi arasında ilişki yoktur.", "Sıcaklık azaldıkça tanecikler hızlanır."], "Isı alan maddenin tanecikleri hızlanır, sıcaklığı artar."),
   q("Bir öğrenci aynı miktarda suyu metal ve plastik iki kapta ısıtıyor. Hangi kaptaki su daha çabuk ısınır?", "Metal kaptaki", ["Plastik kaptaki", "İkisi aynı anda ısınır", "Hiçbiri ısınmaz"], "Metal ısıyı iyi ilettiği için ocaktaki ısı suya daha hızlı geçer."),
   q("Hangisi ısı vererek gerçekleşen bir hâl değişimidir?", "Yoğuşma", ["Erime", "Buharlaşma", "Süblimleşme"], "Donma ve yoğuşma ısı vererek gerçekleşir."),
   q("Gaz, sıvı ve katı maddelerin sıkıştırılabilirliği için hangisi doğrudur?", "En kolay gazlar sıkıştırılır.", ["En kolay katılar sıkıştırılır.", "Sıvılar gazlardan kolay sıkıştırılır.", "Hiçbiri sıkıştırılamaz."], "Gazlarda tanecikler arası boşluk en fazladır."),
   q("Kış aylarında araba camlarının iç yüzeyinin buğulanmasının nedeni hangisidir?", "Araç içindeki su buharının soğuk camda yoğuşması", ["Camın erimesi", "Dışarıdaki karın buharlaşması", "Camın ısı alması"], "Sıcak ve nemli iç havadaki buhar, soğuk camda sıvıya döner."),
   q("Eşit miktarda 20 °C ve 80 °C su karıştırılıyor. Hangi süreç yaşanır?", "Sıcak su ısı verir, soğuk su ısı alır; son sıcaklık yaklaşık 50 °C olur.", ["Soğuk su ısı verir; son sıcaklık 100 °C olur.", "Isı alışverişi olmaz.", "İki su da ısı alır."], "Isı sıcaktan soğuğa akar; eşit miktarlarda ortalama sıcaklık oluşur."),
   q("Yalıtkan bir maddenin ev duvarında kullanılması yazın ne sağlar?", "Dışarıdaki sıcağın eve girmesini azaltır.", ["Evin daha çok ısınmasını sağlar.", "Hiçbir etkisi yoktur.", "Yalnızca kışın işe yarar."], "Yalıtım hem ısı kaybını hem ısı kazancını azaltır."),
   q("Bir sıvının ısı alarak gaza dönüşmesinde taneciklerin durumu nasıl değişir?", "Tanecikler hızlanır ve aralarındaki boşluk artar.", ["Tanecikler yavaşlar ve birbirine yaklaşır.", "Tanecikler yok olur.", "Taneciklerin sayısı artar."], "Gaz hâlinde tanecikler en hızlı ve en uzaktır."),
   k3_isi, k3_gecis, k2_sinir, dogru_s(SU, YS("Madde ve ısı"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci üç özdeş bardağa eşit miktarda sıcak su koyup birini yün atkıyla, birini alüminyum folyoyla sarıyor, birini açık bırakıyor. 20 dakika sonra en sıcak suyun yünle sarılı bardakta olduğunu gözlüyor. Bu deneyde bağımsız değişken hangisidir?", "Bardağı saran malzeme", ["Suyun son sıcaklığı", "Bardağın türü", "Suyun miktarı"], "Değiştirilen malzemedir; ölçülen son sıcaklık bağımlı değişkendir."),
   q("Aynı deneyden çıkarılabilecek en doğru sonuç hangisidir?", "Yün, ısıyı alüminyumdan daha kötü ilettiği için iyi bir yalıtkandır.", ["Alüminyum en iyi yalıtkandır.", "Bardakları sarmak ısı kaybını artırır.", "Yün ısı üretir."], "Isıyı en az kaybeden bardak en iyi yalıtılmış olandır."),
   q("Bir tencere suyun kaynadığı sırada ocağın altı açık kalmasına rağmen suyun sıcaklığı 100 °C'de sabit kalıyor. Alınan ısı ne için kullanılmaktadır?", "Suyun buharlaşması (hâl değişimi) için", ["Suyun sıcaklığını 200 °C'ye çıkarmak için", "Tencerenin donması için", "Isı kaybolmaktadır, hiçbir işe yaramaz"], "Hâl değişimi sırasında alınan ısı, maddenin hâlini değiştirmek için kullanılır; sıcaklık sabit kalır."),
   q("Kokulu bir oda spreyi önce sıvı hâlde çıkıp sonra kokusu bütün odaya yayılıyor. Bu süreçte hangi olaylar yaşanır?", "Buharlaşma ve gaz taneciklerinin yayılması", ["Yoğuşma ve donma", "Erime ve donma", "Süblimleşme ve yoğuşma"], "Sıvı damlacıklar buharlaşır; gaz tanecikleri serbestçe hareket ederek yayılır."),
   q("Bir metal çubuğun bir ucu ateşe tutuluyor. Öteki ucun da zamanla ısınması nasıl açıklanır?", "Isınan uçtaki tanecikler hızlanıp çarpışarak enerjiyi komşu taneciklere aktarır.", ["Ateşin ışığı çubuktan geçer.", "Çubuğun tanecikleri ateşe doğru akar.", "Soğuk uç ısı üretir."], "İletimde enerji tanecikten taneciğe aktarılır; metallerde bu hızlıdır."),
   q("Bir kapta bulunan suya buz atılıyor; buz eriyor ve su soğuyor. Buz ile su için hangisi doğrudur?", "Buz ısı alır, su ısı verir.", ["Buz ısı verir, su ısı alır.", "İkisi de ısı alır.", "İkisi de ısı verir."], "Sıcaklığı yüksek olan su, buza ısı verir; buz bu ısıyla erir."),
   q("Kışın sabah arabaların camlarında oluşan buz, Güneş doğunca önce eriyip su, sonra da kaybolup buhar oluyor. Bu olaylar sırasında cam üzerindeki su ne yapar?", "İki olayda da ısı alır.", ["İki olayda da ısı verir.", "Erirken ısı verir, buharlaşırken alır.", "Hiç ısı alışverişi olmaz."], "Erime ve buharlaşma ısı alarak gerçekleşir."),
   q("50 g buz ile 500 g buz aynı ortamda eriyor. Hangisi doğrudur?", "500 g buzun erimesi için daha fazla ısı gerekir.", ["İkisi için aynı ısı gerekir.", "50 g buz daha fazla ısı ister.", "Erime için ısı gerekmez."], "Isı madde miktarına bağlıdır; miktar arttıkça gereken ısı artar."),
   q("Şırıngaya önce hava, sonra su, sonra kum doldurulup piston itiliyor. Hangisinde piston en fazla ilerler?", "Hava", ["Su", "Kum", "Üçünde de eşit"], "Gaz tanecikleri arasındaki boşluk fazladır; sıkıştırılabilir. Kum taneleri arasında da hava vardır ama tanelerin kendisi sıkışmaz."),
   q("Bir evde kalorifer peteğinin pencere altına yerleştirilmesinin ve pencerenin çift camlı olmasının ortak amacı nedir?", "Odanın sıcaklığını korumak ve ısı kaybını azaltmak", ["Pencereyi soğutmak", "Isıyı dışarı aktarmak", "Işığın içeri girmesini engellemek"], "Petek soğuk havayı ısıtır, çift cam ısının dışarı kaçmasını azaltır."),
   oncul_s(SU), oncul_s(SU, 4), k2_karis,
  ], 20, tavan=3),
}
