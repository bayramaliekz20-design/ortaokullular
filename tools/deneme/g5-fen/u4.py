# 5. sınıf Fen Bilimleri · 4. ünite: Işığın Dünyası
K = {}

# ---------------- K1 Işığın yayılması, maddelerle etkileşimi ----------------
KAYNAK = {"Doğal ışık kaynağı": ["Güneş", "Yıldızlar", "Ateş böceği", "Şimşek", "Yanardağdan akan lav", "Bazı derin deniz balıkları"],
          "Yapay ışık kaynağı": ["Ampul", "Mum", "El feneri", "Gaz lambası", "Araba farı", "Deniz feneri", "Televizyon ekranı"],
          "Işık kaynağı değildir": ["Ay", "Ayna", "Bulut", "Masa", "Elmas yüzük", "Kedi gözü (yansıtır)"]}
GECIR = {"Saydam": ["Pencere camı", "Temiz su", "Hava", "Şeffaf poşet", "Gözlük camı", "Akvaryum camı"],
         "Yarı saydam": ["Buzlu cam", "Yağlı kâğıt", "Tül perde", "Aydınger kâğıdı", "Bulanık su", "İnce kumaş"],
         "Opak": ["Tahta", "Metal kapak", "Karton", "Taş", "Kalın kitap", "Tuğla duvar"]}
S1 = [("Işık doğrusal yayılır.", True, ""), ("Işık bir kaynaktan her yöne yayılır.", True, ""), ("Ay bir ışık kaynağıdır.", False, "Ay ışığı yansıtır"),
      ("Opak maddeler ışığı geçirmez.", True, ""), ("Yağlı kâğıt saydam bir maddedir.", False, "yağlı kâğıt yarı saydamdır"), ("Saydam maddelerin arkası net görülür.", True, ""),
      ("Işık eğri bir yol izleyerek ilerler.", False, "ışık doğrusal yayılır"), ("Ateş böceği doğal ışık kaynağıdır.", True, ""), ("Yarı saydam maddelerin arkası net görülür.", False, "bulanık görülür"),
      ("Mum yapay bir ışık kaynağıdır.", True, ""), ("Işık kaynağından yalnızca tek bir yöne yayılır.", False, "her yöne yayılır"), ("Buzlu cam ışığın bir kısmını geçirir.", True, "")]
def k1_kaynak(R):
    g = R.choice(list(KAYNAK)); x = R.choice(KAYNAK[g])
    return q(f"“{x}” için aşağıdakilerden hangisi doğrudur?", g, [h for h in KAYNAK if h != g] + ["Yarı saydam bir maddedir"], f"{x} → {g}.")
K1_K = [
 q("Işığın bir kaynaktan çıkıp nasıl yayıldığını en iyi anlatan ifade hangisidir?", "Her yöne ve doğrusal olarak", ["Tek yöne ve eğri olarak", "Yalnızca yukarı doğru", "Yalnızca aşağı doğru"], "Işık her yöne doğrusal yayılır."),
 q("Işığın izlediği yolu göstermek için kullanılan oklara ne ad verilir?", "Işın", ["Gölge", "Kaynak", "Ayna"], "Işığın doğrultusu ışın denen oklarla gösterilir."),
 q("Işığı hiç geçirmeyen maddelere ne ad verilir?", "Opak madde", ["Saydam madde", "Yarı saydam madde", "Işık kaynağı"], "Opak maddeler ışığı geçirmez; arkaları görülmez."),
 q("Gece gökyüzünde Ay'ı görebilmemizin nedeni hangisidir?", "Güneş ışığını yansıtması", ["Kendi ışığını üretmesi", "Ampul gibi yanması", "Yıldızları aydınlatması"], "Ay ışık kaynağı değildir; yansıtır."),
 q("Banyo pencerelerinde buzlu cam kullanılmasının amacı nedir?", "Işığın bir kısmını geçirip arkasının net görünmesini engellemek", ["Işığı tamamen geçirmek", "Işığı tamamen engellemek", "Işık üretmek"], "Buzlu cam yarı saydamdır."),
]
K1_Z = [
 q("Üç kartonun ortasındaki delikler aynı hizadayken mum alevi görülüyor, kartonlardan biri kaydırılınca görülmüyor. Bu deney neyi gösterir?", "Işığın doğrusal yayıldığını", ["Işığın eğri yayıldığını", "Kartonların saydam olduğunu", "Mumun ışık kaynağı olmadığını"], "Işık yalnızca düz bir çizgi boyunca ilerleyebildiği için delikler hizalı olmalıdır."),
 q("Karanlık bir odada el fenerinin ışığı tozlu havada düz bir çizgi gibi görünür. Bu gözlem neyi destekler?", "Işığın doğrusal yayıldığını", ["Havanın opak olduğunu", "Tozların ışık kaynağı olduğunu", "Işığın yalnızca karanlıkta yayıldığını"], "Işık demeti düz çizgi boyunca ilerler; tozlar bu yolu görünür kılar."),
 q("Cam, yağlı kâğıt ve tahta ışığı geçirme durumuna göre çoktan aza sıralanırsa hangisi doğrudur?", "Cam > Yağlı kâğıt > Tahta", ["Tahta > Cam > Yağlı kâğıt", "Yağlı kâğıt > Cam > Tahta", "Cam > Tahta > Yağlı kâğıt"], "Saydam > yarı saydam > opak."),
 q("Ayna ve Ay'ın ortak özelliği hangisidir?", "Işığı yansıtmaları", ["Işık üretmeleri", "Opak olmamaları", "Işığı tamamen yutmaları"], "İkisi de ışık kaynağı değildir; ışığı yansıtır."),
]
K1_C = [
 q("Karanlık bir sahnede bir oyuncunun yüzü yalnızca projektörle aydınlatıldığında görülebiliyor. Bu durum hangi bilgiyle açıklanır?", "Cisimleri, üzerlerine düşen ışığın gözümüze gelmesiyle görürüz.", ["Gözümüz ışık üretir.", "Yüz bir ışık kaynağıdır.", "Işık eğri yayılır."], "Işık kaynağı olmayan cisimler ancak ışık aldıklarında ve bu ışığı gözümüze yansıttıklarında görülür."),
 q("Bir öğrenci ışık geçirme deneyinde cam, tül perde ve karton kullanıyor. Hangisi deneyin bağımlı değişkenidir?", "Maddenin arkasından geçen ışık miktarı", ["Kullanılan madde türü", "Işık kaynağının türü", "Deneyin yapıldığı oda"], "Değiştirilen madde türü bağımsız, gözlenen ışık geçirme bağımlı değişkendir."),
 q("Uzayda bir astronot, Güneş ışığının geldiği hâlde etrafın karanlık göründüğünü fark ediyor. En olası açıklama hangisidir?", "Uzayda ışığı yansıtıp gözümüze getirecek tanecik (hava, toz) çok azdır.", ["Uzayda ışık yoktur.", "Güneş uzayda ışık vermez.", "Işık uzayda geri döner."], "Işık yalnızca bir yüzeye çarpıp gözümüze yansıdığında görülür; uzay boşluğunda bu yüzey yok denecek kadar azdır."),
 q("Gece bir caddede araba farının ışığı hem önündeki yayayı hem de yanındaki apartmanın duvarını aydınlatıyor. Bu durum ışığın hangi özelliğini gösterir?", "Bir kaynaktan çıkan ışığın her yöne yayılması", ["Işığın tek yönde yayılması", "Işığın opak maddeleri geçmesi", "Işığın eğri yayılması"], "Işık kaynaktan her doğrultuda yayılır."),
]
K[1] = {
 'kolay': uret(K1_K + [grup_s(GECIR, ["“{x}” ışığı geçirme durumuna göre hangi gruba girer?", "“{x}” nasıl bir maddedir?"], "{x} → {g}.", ekstra=["Işık kaynağı"]), k1_kaynak, dogru_s(S1, DS("Işığın yayılması"))], 15, tavan=3),
 'zor': uret(K1_Z + [grup_hangi_s(GECIR, ["Aşağıdakilerden hangisi {g} bir maddedir?"]), grup_hangi_s(KAYNAK, ["Aşağıdakilerden hangisi {g} örneğidir?"]), dogru_s(S1, YS("Işık ve maddeler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [grup_hangi_s(GECIR, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), grup_hangi_s(KAYNAK, ["Aşağıdakilerden hangisi {g} grubunda yer almaz?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Tam gölge ----------------
DEG = [("Cisim ışık kaynağına yaklaştırılırsa", "Büyür"), ("Cisim ışık kaynağından uzaklaştırılırsa", "Küçülür"), ("Cisim perdeye yaklaştırılırsa", "Küçülür"),
       ("Perde cisimden uzaklaştırılırsa", "Büyür"), ("Işık kaynağı cisme yaklaştırılırsa", "Büyür"), ("Işık kaynağı cisimden uzaklaştırılırsa", "Küçülür")]
def k2_deg(R):
    d, g = R.choice(DEG)
    c = R.choice(["bir top", "bir oyuncak ayı", "bir kitap", "bir kibrit kutusu", "bir elma"])
    return q(f"El feneri, {c} ve duvardan oluşan bir düzenekte {d[0].lower() + d[1:]} duvardaki gölge nasıl değişir?", g, sec(R, g, ["Büyür", "Küçülür", "Değişmez", "Kaybolur", "Renkli olur"]),
             "Cisim kaynağa yaklaştıkça (ya da kaynak cisme yaklaştıkça, perde uzaklaştıkça) gölge büyür; tersinde küçülür.")
RENK = ["kırmızı", "mavi", "sarı", "yeşil", "turuncu", "mor", "pembe"]
def k2_renk(R):
    r = R.choice(RENK); c = R.choice(["top", "kutu", "şemsiye", "balon", "araba", "kalem"])
    return q(f"{r.capitalize()} renkli opak bir {c} el fenerinin önüne konuyor. Duvarda oluşan gölge hangi renktedir?", "Koyu (karanlık)", [r.capitalize(), "Beyaz", "Cismin renginin açık tonu"],
             "Gölge ışık almayan bölgedir; cismin rengi ne olursa olsun karanlıktır.")
SEKIL = [("bir top", "Daire"), ("bir küp (yüzü fenere bakarken)", "Kare"), ("bir silindir kalem kutusu (tabanı fenere bakarken)", "Daire"), ("bir kitap (kapağı fenere bakarken)", "Dikdörtgen"),
         ("bir üçgen karton", "Üçgen"), ("bir silindir kalem kutusu (yan yüzü fenere bakarken)", "Dikdörtgen")]
def k2_sekil(R):
    c, g = R.choice(SEKIL)
    return q(f"El fenerinin önüne {c} konuyor. Duvarda oluşan gölgenin şekli hangisine benzer?", g, sec(R, g, ["Daire", "Kare", "Dikdörtgen", "Üçgen"]),
             "Gölgenin şekli cismin ışığa dönük yüzünün şekline benzer.")
S2 = [("Saydam cisimler gölge oluşturmaz.", True, ""), ("Gölgenin rengi cismin rengindedir.", False, "gölge her zaman karanlıktır"), ("Gölgeler öğle vakti en kısadır.", True, ""),
      ("Gölge oluşması için opak bir cisim gerekir.", True, ""), ("Cisim kaynağa yaklaştıkça gölgesi küçülür.", False, "gölge büyür"), ("Gölge, ışığın doğrusal yayılmasının sonucudur.", True, ""),
      ("Gölge oluşumu için ışık kaynağı gerekmez.", False, "ışık kaynağı gereklidir"), ("Gölgenin şekli cismin ışığa dönük yüzüne benzer.", True, ""), ("Sabah gölgeler öğleden daha uzundur.", True, ""),
      ("Perde cisimden uzaklaşırsa gölge küçülür.", False, "gölge büyür"), ("Tam gölge ışık almayan karanlık bölgedir.", True, "")]
K2_K = [
 q("Gölge oluşabilmesi için hangi üç şey gereklidir?", "Işık kaynağı, opak cisim, perde", ["Ayna, saydam cisim, perde", "Işık kaynağı, saydam cisim, ayna", "Yalnızca ışık kaynağı"], "Işık kaynağı, ışığı engelleyen opak cisim ve gölgenin düştüğü yüzey gerekir."),
 q("Pencere camının önüne geçtiğimiz hâlde camın gölgesinin oluşmamasının nedeni hangisidir?", "Camın saydam olması", ["Camın opak olması", "Camın ışık kaynağı olması", "Camın çok büyük olması"], "Saydam maddeler ışığı geçirir; tam gölge oluşturmaz."),
 q("Gün içinde gölgeler ne zaman en kısa olur?", "Öğle vakti", ["Sabah erken", "Akşamüstü", "Gün batımında"], "Güneş öğlen gökyüzünde en yüksektedir; gölgeler en kısadır."),
 q("Gölge nasıl oluşur?", "Opak bir cismin ışığın yolunu kesmesiyle", ["Işığın cisimden geçmesiyle", "Cismin ışık üretmesiyle", "Işığın eğri yayılmasıyla"], "Işık doğrusal yayıldığı için opak cismin arkasına geçemez."),
]
K2_Z = [
 q("Bir kamp ateşinin batısında oturan çocuğun gölgesi hangi yöne düşer?", "Batıya", ["Doğuya", "Kuzeye", "Ateşin üzerine"], "Gölge, ışık kaynağının ters tarafına düşer; ateş doğuda kaldığı için gölge batıya uzanır."),
 q("Akşamüstü Güneş batıdayken bir direğin gölgesi hangi yöne düşer?", "Doğuya", ["Batıya", "Güneye", "Kuzeye"], "Gölge her zaman ışık kaynağının karşı tarafına düşer."),
 q("Gölge oyununda el ile duvarda kuş şekli yapan bir çocuk, şekli büyütmek için elini nasıl hareket ettirmelidir?", "Lambaya yaklaştırmalıdır.", ["Duvara yaklaştırmalıdır.", "Hiç hareket ettirmemelidir.", "Lambayı söndürmelidir."], "Cisim kaynağa yaklaştıkça gölge büyür."),
]
K2_C = [
 q("Güneş saati, bir çubuğun gölgesine bakarak zamanı gösterir. Güneş saatinin çalışma ilkesi hangisidir?", "Güneş'in gökyüzündeki konumu değiştikçe gölgenin yönünün ve boyunun değişmesi", ["Çubuğun ışık üretmesi", "Gölgenin renginin değişmesi", "Çubuğun saydam olması"], "Güneş'in konumu gün içinde değişir; gölgenin yönü ve boyu da buna bağlı olarak değişir."),
 q("Bir öğrenci, cisim ile perde arasındaki uzaklığı sabit tutup el fenerini cisme yavaş yavaş yaklaştırıyor. Hangisi gözlenir?", "Gölge büyür.", ["Gölge küçülür.", "Gölge kaybolur.", "Gölgenin rengi değişir."], "Işık kaynağı cisme yaklaşınca daha geniş bir alandan ışık engellenir; gölge büyür."),
 q("Aynı yükseklikteki iki direkten biri saat 09.00'da, öteki 12.00'de gözleniyor. Gölgeleri için hangisi doğrudur?", "Saat 09.00'daki gölge daha uzundur.", ["Saat 12.00'deki gölge daha uzundur.", "İkisi de aynı uzunluktadır.", "Saat 12.00'de gölge oluşmaz."], "Güneş yükseldikçe gölge kısalır; öğle saatinde en kısadır."),
 q("Bir sahnede iki ayrı lamba aynı cismi farklı yönlerden aydınlatırsa ne gözlenir?", "Cismin arkasında iki farklı gölge oluşur.", ["Hiç gölge oluşmaz.", "Tek ve daha koyu bir gölge oluşur.", "Gölge renkli olur."], "Her ışık kaynağı cismin arkasında kendi gölgesini oluşturur."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_renk, k2_sekil, dogru_s(S2, DS("Tam gölge"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_deg, k2_sekil, k2_renk, dogru_s(S2, YS("Gölge"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_deg, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([
   q("Aşağıdakilerden hangisi ışık kaynağıdır?", "Yanan mum", ["Ay", "Ayna", "Pencere camı"], "Yanan mum ışık üretir; öteki seçenekler üretmez."),
   q("Işık geçirmeyen cisimlerin arkasında oluşan karanlık bölgeye ne ad verilir?", "Tam gölge", ["Işın", "Yansıma", "Saydamlık"], "Opak cismin arkasında ışık almayan bölge tam gölgedir."),
   q("Hangisi doğal bir ışık kaynağıdır?", "Güneş", ["Ampul", "El feneri", "Mum"], "Güneş doğal; ampul, el feneri ve mum yapaydır."),
   q("Saydam bir maddenin arkası nasıl görünür?", "Net", ["Bulanık", "Hiç görünmez", "Renkli"], "Saydam maddeler ışığı geçirir; arkası net görülür."),
   q("Tül perde ışığı geçirme bakımından hangi gruba girer?", "Yarı saydam", ["Saydam", "Opak", "Işık kaynağı"], "Tül perde ışığın bir kısmını geçirir."),
   q("Bir cismin gölgesi neden her zaman karanlıktır?", "Gölge ışık almayan bölge olduğu için", ["Cisim siyah olduğu için", "Işık gölgeye sürekli çarptığı için", "Gölge bir ışık kaynağı olduğu için"], "Gölgede ışık yoktur; bu yüzden koyu görünür."),
   q("Işığın yayılma biçimi hangi seçenekte doğru verilmiştir?", "Doğrusal", ["Dalgalı", "Eğri", "Dairesel"], "Işık doğrusal yayılır."),
   q("Gece karanlık bir odada eşyaları görememizin nedeni hangisidir?", "Eşyalara ışık düşmemesi", ["Eşyaların opak olmaması", "Gözümüzün ışığa alışık olmaması", "Eşyaların gölgesinin olmaması"], "Cisimleri görebilmek için üzerlerine ışık düşmeli ve bu ışık gözümüze gelmelidir."),
   q("Gölgenin oluşmadığı durum hangisidir?", "Işık kaynağının önüne şeffaf poşet konması", ["Işık kaynağının önüne kitap konması", "Işık kaynağının önüne el konması", "Işık kaynağının önüne taş konması"], "Şeffaf poşet saydamdır; ışığı geçirir."),
   q("Öğle vakti bahçedeki bir ağacın gölgesi için hangisi doğrudur?", "Gün içindeki en kısa hâlindedir.", ["En uzun hâlindedir.", "Hiç oluşmaz.", "Ağacın renginde olur."], "Güneş öğlen en yüksektedir; gölge en kısadır."),
   q("Araba farı hangi tür ışık kaynağıdır?", "Yapay", ["Doğal", "Işık kaynağı değildir", "Yarı saydam"], "İnsanlar tarafından yapılmış ışık kaynakları yapaydır."),
   q("Işığı geçirmeyen maddelere örnek hangisidir?", "Tahta kapı", ["Pencere camı", "Temiz su", "Buzlu cam"], "Tahta opaktır."),
   q("Duvardaki gölgenin şekli neye bağlıdır?", "Cismin ışığa dönük yüzünün şekline", ["Cismin rengine", "Duvarın rengine", "Odanın büyüklüğüne"], "Gölge, cismin ışığa bakan yüzünün şeklini alır."),
   k2_renk, k1_kaynak, dogru_s(SU, DS("Işık ve gölge")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir öğrenci el fenerini kartonun deliğinden geçirip duvara tutuyor. Deliğin önüne buzlu cam koyunca duvardaki ışık nasıl değişir?", "Daha sönük ve dağınık olur.", ["Daha parlak olur.", "Tamamen kaybolur.", "Hiç değişmez."], "Buzlu cam yarı saydamdır; ışığın bir kısmını geçirir."),
   q("Yolda yürüyen birinin gölgesi önündeyse Güneş nerededir?", "Arkasında", ["Önünde", "Tam tepesinde", "Ayaklarının altında"], "Gölge ışık kaynağının karşı tarafına düşer."),
   q("Tiyatroda gölge oyunu için en uygun malzeme hangisidir?", "Kartondan kesilmiş figürler", ["Şeffaf plastik figürler", "Cam figürler", "Tül perdeden figürler"], "Karton opaktır; net bir gölge oluşturur."),
   q("Bir cismin gölgesini küçültmek için hangisi yapılmalıdır?", "Cismi perdeye yaklaştırmak", ["Cismi ışık kaynağına yaklaştırmak", "Perdeyi cisimden uzaklaştırmak", "Işık kaynağını cisme yaklaştırmak"], "Cisim perdeye yaklaştıkça (kaynaktan uzaklaştıkça) gölge küçülür."),
   q("Işık kaynağı olmayan bir cismi görebilmemiz için ne gereklidir?", "Cisme ışık düşmesi ve bu ışığın gözümüze yansıması", ["Cismin ısınması", "Cismin opak olmaması", "Gözümüzün ışık üretmesi"], "Işık kaynağı olmayan cisimleri yansıttıkları ışık sayesinde görürüz."),
   q("Bulutlu bir günde gölgelerin belirgin olmamasının nedeni hangisidir?", "Bulutların Güneş ışığını dağıtması", ["Güneş'in o gün ışık üretmemesi", "Cisimlerin saydamlaşması", "Bulutların ışık kaynağı olması"], "Bulutlar ışığı dağıtır; ışık her yönden gelir ve keskin gölge oluşmaz."),
   q("Duvara düşen bir gölge ile ilgili hangisi gölgenin büyüklüğünü <b>etkilemez</b>?", "Cismin rengi", ["Cismin kaynağa uzaklığı", "Perdenin cisme uzaklığı", "Cismin büyüklüğü"], "Renk gölgenin boyutunu etkilemez; uzaklıklar ve cismin boyutu etkiler."),
   q("Güneşin doğuşundan batışına kadar bir bayrak direğinin gölgesi nasıl değişir?", "Önce kısalır, öğlen en kısa olur, sonra uzar.", ["Sürekli uzar.", "Sürekli kısalır.", "Hiç değişmez."], "Güneş yükseldikçe gölge kısalır, alçaldıkça uzar."),
   q("Bir cisim saydamdan opağa doğru değiştirildikçe arkasında oluşan gölge nasıl değişir?", "Gölge belirginleşir ve koyulaşır.", ["Gölge kaybolur.", "Gölge renk değiştirir.", "Gölge hiç değişmez."], "Opak madde ışığı tamamen engeller; en belirgin gölge opak cisimlerde oluşur."),
   q("Doğal ve yapay ışık kaynaklarını ayıran özellik hangisidir?", "Yapay kaynakların insanlar tarafından yapılmış olması", ["Doğal kaynakların ışığının daha az olması", "Yapay kaynakların ışığı yansıtması", "Doğal kaynakların yalnızca gece görülmesi"], "Doğal kaynaklar doğada kendiliğinden bulunur; yapaylar insan yapımıdır."),
   k2_deg, k2_sekil, grup_hangi_s(GECIR, ["Hangisi {g} olarak sınıflandırılır?"]), dogru_s(SU, YS("Işık ve gölge"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci aynı el fenerini ve aynı topu kullanıyor; top ile fener arasındaki uzaklığı 20 cm, 40 cm ve 60 cm yapıp duvardaki gölgeyi ölçüyor. Bu deneyin bağımsız değişkeni hangisidir?", "Top ile fener arasındaki uzaklık", ["Gölgenin büyüklüğü", "Topun rengi", "Fenerin türü"], "Değiştirilen uzaklık bağımsız, ölçülen gölge büyüklüğü bağımlı değişkendir."),
   q("Aynı deneyde hangi sonuç beklenir?", "Uzaklık arttıkça gölge küçülür.", ["Uzaklık arttıkça gölge büyür.", "Gölge hiç değişmez.", "Gölgenin rengi değişir."], "Cisim kaynaktan uzaklaşıp perdeye yaklaştıkça gölge küçülür."),
   q("Ay tutulmasında Ay kısa bir süre kararır. Bu olay en iyi hangi bilgiyle açıklanır?", "Dünya'nın Güneş ışığını engelleyip gölgesini Ay'ın üzerine düşürmesi", ["Ay'ın ışık üretmeyi bırakması", "Ay'ın saydamlaşması", "Güneş'in sönmesi"], "Dünya opak bir cisimdir; Güneş ile Ay arasına girince gölgesi Ay'ın üzerine düşer."),
   q("Güneş tutulmasında gündüz kısa süre kararır. Bu sırada hangi gök cismi Güneş ile Dünya arasındadır?", "Ay", ["Mars", "Bir bulut", "Hiçbiri"], "Ay, Güneş ile Dünya arasına girer ve gölgesi Dünya'ya düşer."),
   q("Bir sınıfta perdeler kapatılınca içerisi karanlık, tül perdeler kapatılınca loş oluyor. Bu iki perdenin sınıflandırması hangisidir?", "Kalın perde opak, tül perde yarı saydamdır.", ["İkisi de saydamdır.", "Kalın perde saydam, tül perde opaktır.", "İkisi de ışık kaynağıdır."], "Işığı hiç geçirmeyen opak, kısmen geçiren yarı saydamdır."),
   q("Bir cismin gölgesinin boyunun cismin boyundan uzun olduğu bir anda Güneş için ne söylenebilir?", "Ufka yakın (alçakta)dır; sabah ya da akşamüstüdür.", ["Tam tepededir; öğle vaktidir.", "Güneş yoktur.", "Güneş cismin arkasındadır ve çok yüksektedir."], "Güneş alçaktayken ışınlar eğik gelir ve gölge uzun olur."),
   q("Işığın doğrusal yayılmadığı hayalî bir dünyada aşağıdakilerden hangisi beklenirdi?", "Opak cisimlerin arkasında net gölge oluşmazdı.", ["Gölgeler daha keskin olurdu.", "Saydam maddeler opak olurdu.", "Güneş ışık üretmezdi."], "Gölge, ışığın doğrusal yayılmasının sonucudur; ışık eğri yayılsaydı cismin arkasına dolanırdı."),
   q("El fenerinin önüne sırayla cam, yağlı kâğıt ve metal kapak konuyor. Duvardaki aydınlık için hangisi doğrudur?", "Camda en aydınlık, metal kapakta en karanlık olur.", ["Metal kapakta en aydınlık olur.", "Üçünde de aynı aydınlık olur.", "Yağlı kâğıtta hiç ışık geçmez."], "Saydam > yarı saydam > opak sırasıyla geçen ışık azalır."),
   q("Bir öğrenci gece sokak lambasının altında yürürken gölgesinin önce kısa, sonra uzadığını fark ediyor. Bunun nedeni hangisidir?", "Lambadan uzaklaştıkça ışığın daha eğik gelmesi", ["Lambanın söndürülmesi", "Öğrencinin boyunun uzaması", "Gölgenin renk değiştirmesi"], "Işık kaynağı tepedeyken gölge kısa, ışık eğik geldikçe gölge uzundur."),
   q("Yan yana duran bir cam bardak ve seramik kupa el feneriyle aydınlatılıyor. Duvarda ne gözlenir?", "Kupanın belirgin gölgesi, bardağın ise çok silik bir izi", ["İkisinin de aynı koyulukta gölgesi", "Yalnızca bardağın gölgesi", "Hiç gölge"], "Seramik opaktır; cam saydamdır ve ışığın çoğunu geçirir."),
   oncul_s(SU), oncul_s(SU, 4), k2_deg,
  ], 20, tavan=3),
}
