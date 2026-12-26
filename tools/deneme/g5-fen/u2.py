# 5. sınıf Fen Bilimleri · 2. ünite: Kuvveti Tanıyalım
K = {}

# ---------------- K1 Kuvvet ve ölçülmesi ----------------
def k1_yay(R):
    a = R.choice([1, 2, 3]); u = R.choice([2, 3, 4, 5]) * a; b = R.choice([x for x in range(2, 11) if x != a])
    soru = R.choice([
        f"Bir dinamometreye {a} N'luk cisim asıldığında yay {u} cm uzuyor. Aynı dinamometreye {b} N'luk cisim asılırsa yay kaç cm uzar?",
        f"Esnek bir yaya {a} N kuvvet uygulandığında yay {u} cm uzamaktadır. {b} N kuvvet uygulanırsa uzama kaç cm olur?",
    ])
    d = u * b // a if u * b % a == 0 else None
    if d is None: raise Atla()
    return q(soru, f"{d}", sec(R, f"{d}", [f"{d + u}", f"{u + b}", f"{max(d - u, 1)}", f"{u * b}", f"{d + a}"]),
             f"Yayın uzaması kuvvetle doğru orantılıdır. 1 N için {ond(u / a, 1) if u % a else u // a} cm; {b} N için {d} cm.")
def k1_yay_ters(R):
    a = R.choice([1, 2]); u = R.choice([2, 3, 4]) * a; m = R.choice([3, 4, 5, 6])
    d = a * m; uz = u * m
    return q(f"Bir dinamometrede {a} N kuvvet yayı {u} cm uzatıyor. Yay {uz} cm uzadığında dinamometreye kaç N kuvvet uygulanmıştır?",
             f"{d} N", sec(R, f"{d} N", [f"{uz} N", f"{d + a} N", f"{d - a} N", f"{uz // a + 1} N"]), f"{uz} ÷ {u} = {m} kat; {a} × {m} = {d} N.")
def k1_sinir(R):
    s = R.choice([10, 20, 50]); y = R.choice([s * 2, s + 15, s * 3])
    return q(f"Ölçme sınırı {s} N olan bir dinamometre ile ağırlığı yaklaşık {y} N olan bir cisim ölçülmek isteniyor. Ne yapılmalıdır?",
             f"Ölçme sınırı {y} N'dan büyük bir dinamometre kullanılmalıdır.", [f"Cisim aynı dinamometreye zorla asılmalıdır.", "Yayın ucu kesilerek ölçek değiştirilmelidir.", "Cisim iki kez asılıp sonuç yarıya bölünmelidir."],
             "Ölçme sınırının üstündeki kuvvet yayı kalıcı olarak bozar; daha büyük sınırlı bir dinamometre seçilir.")
ETKI = {
 "Harekete geçirme": ["Duran bisikletin pedalına basınca bisikletin hareket etmesi", "Masadaki kalemi itince kalemin kaymaya başlaması", "Kale çizgisindeki topa vurunca topun gitmesi"],
 "Durdurma": ["Kalecinin gelen topu tutması", "Fren yapan arabanın durması", "Yuvarlanan bilyenin önüne kitap koyunca bilyenin durması"],
 "Yön değiştirme": ["Tenis raketiyle gelen topa vurulması", "Bilardo topunun banda çarpıp geri dönmesi", "Kafa vuruşuyla topun yönünün değişmesi"],
 "Şekil değiştirme": ["Hamurun sıkılması", "Süngerin bastırılınca ezilmesi", "Gazoz kutusunun ezilmesi"],
 "Sürat değiştirme": ["Kaykaya yokuş aşağı ivme verilmesi", "Salıncaktaki çocuğun itilince daha hızlı sallanması", "Koşan atletin son metrelerde hızlanması"],
}
F1 = [("Kuvvet", "Cisimlere uygulanan itme veya çekme etkisi"), ("Newton (N)", "Kuvvetin birimi"), ("Dinamometre", "Kuvveti ölçmeye yarayan araç"),
      ("Ölçme sınırı", "Bir dinamometrenin ölçebileceği en büyük kuvvet değeri"), ("Yay", "Dinamometrenin içinde, kuvvetle uzayan esnek parça"), ("Ölçek", "Dinamometre üzerindeki, uzamaya göre işaretlenmiş çizgili kısım")]
S1 = [("Kuvvetin birimi newtondur.", True, ""), ("Kuvvet dinamometre ile ölçülür.", True, ""), ("Kuvvet yalnızca duran cisimleri harekete geçirebilir.", False, "durdurur, yön, sürat ve şekil de değiştirir"),
      ("Yayın uzaması uygulanan kuvvetle doğru orantılıdır.", True, ""), ("Dinamometreye ölçme sınırından büyük kuvvet uygulanabilir.", False, "yay bozulur"),
      ("Kuvvet bir itme ya da çekme etkisidir.", True, ""), ("Kuvvetin birimi kilogramdır.", False, "kilogram kütle birimidir; kuvvet birimi N"),
      ("Her dinamometrenin ölçme sınırı vardır.", True, ""), ("Kuvvet cisimlerin şeklini değiştiremez.", False, "hamuru sıkınca şekil değişir"),
      ("Kuvvet ölçmek için terazi kullanılır.", False, "terazi kütle ölçer"), ("Hareket eden bir cismin yönü kuvvetle değiştirilebilir.", True, "")]
K1_K = [
 q("Kapıyı açmak için kolu kendimize doğru çekeriz. Bu hareket kuvvetin hangi türüne örnektir?", "Çekme", ["İtme", "Sürtünme", "Yansıma"], "Kendimize doğru uyguladığımız kuvvet çekmedir."),
 q("Alışveriş arabasını önümüze doğru sürmek hangi kuvvete örnektir?", "İtme", ["Çekme", "Ağırlık", "Yansıma"], "Cismi kendimizden uzaklaştıran kuvvet itmedir."),
 q("Kuvvet hangi birimle ifade edilir?", "Newton", ["Kilogram", "Metre", "Derece"], "Kuvvetin birimi newtondur (N)."),
 q("Dinamometrenin çalışması hangi parçanın uzamasına dayanır?", "Yay", ["Mıknatıs", "Ampul", "Pil"], "Asılan kuvvet büyüdükçe yay daha çok uzar."),
 q("Aşağıdakilerden hangisi bir çekme kuvveti örneğidir?", "Kovayı kuyudan ip ile yukarı almak", ["Topa tekme atmak", "Duvarı itmek", "Bebek arabasını önümüzde sürmek"], "İple kovayı kendimize doğru almak çekmedir; öteki seçenekler itmedir."),
 q("Aşağıdakilerden hangisi bir itme kuvveti örneğidir?", "Çekmeceyi kapatmak", ["Çekmeceyi açmak", "Halat çekmek", "Köpeğin tasmasını çekmek"], "Çekmeceyi kapatırken onu kendimizden uzaklaştırırız: itme."),
 q("Basit bir dinamometre yapmak isteyen öğrenci hangi malzemeye ihtiyaç duymaz?", "Ampul", ["Lastik ya da yay", "Karton ölçek", "Kanca"], "Basit dinamometre için yay ya da lastik, ölçek ve kanca yeterlidir."),
 q("Hamuru elimizle sıkınca şeklinin değişmesi neyin sonucudur?", "Hamura kuvvet uygulanması", ["Hamurun ısınması", "Hamurun ışığı yansıtması", "Hamurun kütlesinin artması"], "Kuvvet cisimlerin şeklini değiştirebilir."),
]
K1_Z = [
 q("Dinamometrenin ölçeği çizilirken eşit ağırlıklar eklendikçe yayın uzaması nasıl değişir?", "Her ağırlık eklendiğinde eşit miktarda artar.", ["Hiç değişmez.", "Önce artar sonra azalır.", "Her seferinde iki katına çıkar."], "Uzama kuvvetle doğru orantılı olduğu için eşit kuvvet artışı eşit uzama artışı yapar."),
 q("Aynı kuvvetle çekildiğinde biri 2 cm, öteki 6 cm uzayan iki dinamometreden hangisi küçük kuvvetleri daha hassas ölçer?", "6 cm uzayan", ["2 cm uzayan", "İkisi aynı hassasiyettedir", "Hiçbiri kuvvet ölçemez"], "Aynı kuvvetle daha çok uzayan yayın ölçeğindeki çizgiler daha aralıklıdır; küçük farklar daha kolay okunur."),
 q("Bir cisme kuvvet uygulandığında aşağıdakilerden hangisi kesinlikle <b>değişmez</b>?", "Cismin kütlesi", ["Cismin hızı", "Cismin hareket yönü", "Cismin şekli"], "Kuvvet hareket, yön, sürat ve şekli değiştirebilir; kütle (madde miktarı) değişmez."),
 q("Bir öğrencinin yaptığı lastikli dinamometrede lastik kopmadan önce uzaması düzensizleşiyor. Bunun nedeni hangisidir?", "Ölçme sınırının aşılması", ["Kuvvetin çok küçük olması", "Ölçeğin kartondan yapılması", "Kancanın metal olması"], "Ölçme sınırının üstünde yay ya da lastik bozulur, uzama orantılı olmaktan çıkar."),
]
K1_C = [
 q("Futbol maçında oyuncu, kendisine doğru gelen topu göğsüyle durdurup ardından hafifçe vurarak arkadaşına gönderiyor. Bu süreçte kuvvetin hangi etkileri görülür?", "Durdurma, harekete geçirme ve yön değiştirme", ["Yalnızca şekil değiştirme", "Yalnızca harekete geçirme", "Hiçbir etki görülmez"], "Önce top durdurulur, sonra harekete geçirilir; gönderilen yön de gelen yönden farklıdır."),
 q("Bir dinamometreye sırasıyla 1, 2, 3 ve 4 N asıldığında yay 2, 4, 6 ve 9 cm uzuyor. Bu verilerle ilgili hangisi söylenebilir?", "4 N'da ölçme sınırı aşılmış olabilir; uzama artık orantılı değildir.", ["Yay her zaman düzgün çalışmaktadır.", "Dinamometre kütle ölçmektedir.", "Uzama kuvvetle ters orantılıdır."], "1-3 N arasında her 1 N için 2 cm uzama var; 4 N'da 8 cm yerine 9 cm olması yayın sınırı aştığını gösterir."),
 q("Aynı büyüklükteki iki kuvvet, bir masaya zıt yönlerden aynı anda uygulanıyor ve masa hareket etmiyor. Bu durumla ilgili hangisi doğrudur?", "Masaya kuvvet uygulanmıştır ama kuvvetler birbirini dengelemiştir.", ["Masaya hiç kuvvet uygulanmamıştır.", "Kuvvetler masanın kütlesini azaltmıştır.", "Masa ancak tek kuvvetle hareket etmez."], "Kuvvetler dengelendiğinde cisim hareket etmeyebilir; bu kuvvet olmadığı anlamına gelmez."),
 q("Bir sporcu yayı germekte zorlanırken bir öğrenci aynı yayı kolayca geriyor. Bu durum için hangisi en olası açıklamadır?", "Sporcunun yayı daha kalın ve sert bir yaydır; aynı uzama için daha büyük kuvvet gerekir.", ["Öğrenci kuvvet uygulamamıştır.", "Yaylar kuvvetle uzamaz.", "Sporcu kütlesini kaybetmiştir."], "Yaylar farklı sertlikte olabilir; sert yay aynı uzama için daha büyük kuvvet ister."),
]
K[1] = {
 'kolay': uret(K1_K + [tanim_s(F1, bol=(0, 3)), grup_s(ETKI, ["“{x}” örneğinde kuvvetin hangi etkisi görülür?", "“{x}” durumunda kuvvet cisme ne yapmıştır?"], "{x}: kuvvetin etkisi → {g}."), dogru_s(S1, DS("Kuvvet"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_yay, kavram_s(F1, bol=(3, None)), dogru_s(S1, YS("Kuvvet ve dinamometre"), yanlis=True), grup_s(ETKI, ["“{x}” durumunda kuvvetin etkisi aşağıdakilerden hangisidir?"])], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_yay, k1_yay_ters, k1_sinir, oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Kütle ve ağırlık ----------------
def k2_ay(R):
    m = R.choice([30, 36, 42, 48, 54, 60, 66, 72, 84, 90]); W = m * 10; a = W // 6
    if W % 6: raise Atla()
    s = R.choice([
        f"Dünya'da kütlesi {m} kg olan bir astronotun ağırlığı yaklaşık {W} N'dur. Bu astronotun Ay'daki ağırlığı yaklaşık kaç N olur?",
        f"Dünya'daki ağırlığı yaklaşık {W} N olan bir uzay aracı Ay'a indiriliyor. Ay'daki ağırlığı yaklaşık kaç N olur?",
    ])
    return q(s, f"{a} N", sec(R, f"{a} N", [f"{W} N", f"{W * 6} N", f"{m} N", f"{a * 2} N", f"{W // 2} N"]), f"Ay'daki ağırlık Dünya'dakinin yaklaşık {{{{1/6}}}}'sıdır: {W} ÷ 6 = {a} N.")
def k2_ay_kutle(R):
    m = R.choice([25, 32, 40, 45, 55, 70])
    return q(f"Dünya'da kütlesi {m} kg olan bir çocuk Ay'a gitseydi Ay'daki kütlesi kaç kg olurdu?", f"{m} kg",
             sec(R, f"{m} kg", [f"{ond(m / 6, 1)} kg", f"{m * 6} kg", f"{m // 2} kg", f"{m * 10} kg"]), "Kütle madde miktarıdır; yerden yere değişmez.")
def k2_donus(R):
    if R.random() < 0.5:
        g = R.choice([250, 500, 750, 1500, 2500, 3200]); d = ond(g / 1000, 2).rstrip('0').rstrip(',')
        return q(f"Kütlesi {sayi(g)} g olan bir paket kaç kg'dır?", f"{d} kg", sec(R, f"{d} kg", [f"{sayi(g * 1000)} kg", f"{ond(g / 100, 1).rstrip('0').rstrip(',')} kg", f"{ond(g / 10000, 3).rstrip('0').rstrip(',')} kg", f"{g} kg"]), f"1 kg = 1000 g; {sayi(g)} ÷ 1000 = {d} kg.")
    k = R.choice([2, 3, 5, 4]); h = R.choice([0, 250, 500])
    g = k * 1000 + h
    return q(f"{k} kg {h} g kaç gramdır?" if h else f"{k} kg kaç gramdır?", f"{sayi(g)} g", sec(R, f"{sayi(g)} g", [f"{sayi(k * 1000 - h)} g" if h else f"{k * 100} g", f"{sayi(k * 100 + h)} g", f"{sayi(k * 10000 + h)} g", f"{sayi(g + 1000)} g"]), f"1 kg = 1000 g; {k} kg = {sayi(k * 1000)} g{(' ve ' + str(h) + ' g eklenir') if h else ''}.")
OLC = {"Eşit kollu terazi": ["kütle", "bir elmanın madde miktarı", "pirincin kaç gram olduğu"], "Dinamometre": ["ağırlık", "bir çantaya etki eden yer çekimi kuvveti", "bir cismin kaç newton çektiği"]}
F2 = [("Kütle", "Bir cismin içerdiği madde miktarı"), ("Ağırlık", "Bir cisme etki eden yer çekimi kuvveti"), ("Yer çekimi", "Dünya'nın cisimleri kendine doğru çekmesi"),
      ("Eşit kollu terazi", "Kütleyi ölçmeye yarayan araç"), ("Kilogram", "Kütlenin birimi"), ("Newton", "Ağırlığın birimi")]
S2 = [("Kütle yerden yere değişmez.", True, ""), ("Ağırlık yerden yere değişir.", True, ""), ("Ağırlık eşit kollu terazi ile ölçülür.", False, "ağırlık dinamometre ile ölçülür"),
      ("Ay'da bir cismin ağırlığı Dünya'dakinden azdır.", True, ""), ("Ay'da bir cismin kütlesi azalır.", False, "kütle değişmez"), ("Ağırlık bir kuvvettir.", True, ""),
      ("Kütlenin birimi newtondur.", False, "kütle birimi kg ve g'dır"), ("Günlük dilde ‘kilom 40’ derken aslında kütlemizi söyleriz.", True, ""),
      ("Ağırlığın birimi kilogramdır.", False, "ağırlık birimi N'dur"), ("Kütle dinamometre ile ölçülür.", False, "kütle eşit kollu terazi ile ölçülür")]
K2_K = [
 q("Bir cismin içerdiği madde miktarına ne ad verilir?", "Kütle", ["Ağırlık", "Kuvvet", "Hacim"], "Madde miktarı kütledir; birimi kg ya da g."),
 q("Manavda domatesi tartan eşit kollu terazi hangi büyüklüğü ölçer?", "Kütle", ["Ağırlık", "Sıcaklık", "Kuvvet"], "Eşit kollu terazi kütleyi ölçer."),
 q("Bir cismin ağırlığı hangi araçla ölçülür?", "Dinamometre", ["Termometre", "Cetvel", "Eşit kollu terazi"], "Ağırlık bir kuvvettir; dinamometreyle ölçülür."),
 q("Yer çekiminin Ay'da Dünya'dakinden az olması hangi büyüklüğü azaltır?", "Ağırlığı", ["Kütleyi", "Hacmi", "Uzunluğu"], "Çekim azaldıkça ağırlık azalır; kütle değişmez."),
 q("Aşağıdakilerden hangisi kütle birimidir?", "Gram", ["Newton", "Metre", "Litre"], "Gram ve kilogram kütle birimidir."),
 q("Ağırlığın birimi aşağıdakilerden hangisidir?", "Newton", ["Gram", "Kilogram", "Santimetre"], "Ağırlık bir kuvvet olduğu için birimi newtondur."),
]
K2_Z = [
 q("Aynı cismin Dünya'da ve Ay'da ölçülen değerleri için hangisi doğrudur?", "Kütleleri aynı, ağırlıkları farklıdır.", ["Kütleleri farklı, ağırlıkları aynıdır.", "İkisi de aynıdır.", "İkisi de farklıdır."], "Kütle yerden yere değişmez; ağırlık çekim kuvvetine bağlıdır."),
 q("Eşit kollu terazinin Ay'da da Dünya'daki gibi aynı sonucu vermesinin nedeni hangisidir?", "İki kefe de aynı oranda daha az çekildiği için denge değişmez.", ["Ay'da yer çekimi yoktur.", "Terazi ağırlık ölçer.", "Ay'da cisimlerin kütlesi artar."], "Terazi iki kütleyi karşılaştırır; çekim iki kefeye de aynı oranda etki eder."),
 q("Bir dinamometre Dünya'da bir cisim için 60 N gösteriyor. Aynı cisim aynı dinamometreyle Ay'da ölçülürse ne gözlenir?", "Daha küçük bir değer (yaklaşık 10 N) gösterir.", ["Yine 60 N gösterir.", "360 N gösterir.", "Hiç değer göstermez."], "Ay'daki çekim yaklaşık {{1/6}} olduğu için ağırlık 60 ÷ 6 = 10 N olur."),
]
K2_C = [
 q("Bir astronot Ay'da, Dünya'da zorlukla kaldırdığı bir taşı kolayca kaldırıyor. Bu durumun nedeni hangisidir?", "Taşın Ay'daki ağırlığının daha az olması", ["Taşın Ay'daki kütlesinin daha az olması", "Astronotun Ay'da daha güçlü olması", "Ay'da hiç yer çekimi olmaması"], "Ay'da çekim az olduğu için ağırlık azalır; kütle aynıdır. Ay'da yer çekimi vardır ama azdır."),
 q("Dünya'da 600 N gelen bir cisim bir gezegende 1500 N geliyor. Bu gezegenle ilgili hangisi söylenebilir?", "Çekim kuvveti Dünya'dakinden büyüktür; cismin kütlesi ise aynıdır.", ["Cismin kütlesi artmıştır.", "Gezegenin çekim kuvveti Dünya'dakinden küçüktür.", "Cismin kütlesi azalmıştır."], "Ağırlık arttıysa çekim büyüktür; kütle hiçbir yerde değişmez."),
 q("Bir öğrenci “Uzay istasyonunda süzülen astronotun kütlesi sıfırdır.” diyor. Bu yargı için hangisi doğrudur?", "Yanlıştır; astronot süzülse de madde miktarı yani kütlesi aynıdır.", ["Doğrudur; süzülen cisimlerin kütlesi yoktur.", "Doğrudur; uzayda madde kaybolur.", "Yanlıştır; astronotun kütlesi uzayda artar."], "Kütle madde miktarıdır ve değişmez; süzülme ağırlığın hissedilmemesiyle ilgilidir."),
]
K[2] = {
 'kolay': uret(K2_K + [tanim_s(F2, bol=(0, 3)), k2_donus, dogru_s(S2, DS("Kütle ve ağırlık"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_ay, k2_ay_kutle, kavram_s(F2, bol=(3, None)), dogru_s(S2, YS("Kütle ve ağırlık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_ay, k2_donus, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

# ---------------- K3 Sürtünme kuvveti ----------------
YAR = {"sürtünmenin yararı": ["Yürürken kaymadan ilerleyebilmemiz", "Bisikletin fren yapabilmesi", "Kibritin sürtülünce yanması", "Elimizdeki bardağı kaydırmadan tutabilmemiz", "Kalemle kâğıda yazı yazabilmemiz"],
       "sürtünmenin zararı": ["Ayakkabı tabanlarının aşınması", "Araba lastiklerinin zamanla incelmesi", "Makine parçalarının ısınması", "Halının sürtünmeden yıpranması", "Hareket eden parçalarda enerji kaybı"]}
AZ = {"sürtünmeyi azaltma": ["Bisiklet zincirinin yağlanması", "Kapı menteşesine yağ damlatılması", "Ağır bir dolabın altına tekerlek takılması", "Parkenin cilalanması", "Makinelerde rulman kullanılması"],
      "sürtünmeyi artırma": ["Kışın araç lastiklerine zincir takılması", "Spor ayakkabıların tabanının tırtıllı yapılması", "Buzlu merdivene kum dökülmesi", "Kaleci eldivenlerinin pütürlü yapılması", "Banyoya kaymaz paspas serilmesi"]}
F3 = [("Sürtünme kuvveti", "Temas eden yüzeyler arasında harekete zıt yönde oluşan kuvvet"), ("Hava direnci", "Havada hareket eden cisimlere etki eden sürtünme"),
      ("Su direnci", "Suda hareket eden cisimlere etki eden sürtünme"), ("Yağlama", "Yüzeyler arasına yağ sürerek sürtünmeyi azaltma"),
      ("Rulman", "Dönen parçalarda sürtünmeyi azaltan bilyeli parça"), ("Pürüzlü yüzey", "Sürtünmenin fazla olduğu, girintili çıkıntılı yüzey")]
S3 = [("Sürtünme kuvveti harekete zıt yöndedir.", True, ""), ("Pürüzlü yüzeylerde sürtünme fazladır.", True, ""), ("Sürtünme yalnızca katılarda oluşur.", False, "havada ve suda da oluşur"),
      ("Sürtünme ısı açığa çıkarır.", True, "elleri ovuşturunca ısınır"), ("Paraşüt hava direncini azaltır.", False, "hava direncini artırır"), ("Yağlama sürtünmeyi azaltır.", True, ""),
      ("Buz zeminde sürtünme halıdakinden fazladır.", False, "buz pürüzsüzdür; sürtünme azdır"), ("Sürtünme olmasaydı yürüyemezdik.", True, ""),
      ("Sürtünme hareketi kolaylaştırır.", False, "hareketi zorlaştırır"), ("Balıkların şekli su direncini azaltacak biçimdedir.", True, ""), ("Sürtünme kuvveti hareket yönündedir.", False, "harekete zıt yöndedir")]
def k3_zemin(R):
    Z = [("buz", 1), ("cam", 2), ("tahta", 3), ("beton", 4), ("halı", 5), ("kum", 6)]
    sec3 = R.sample(Z, 3); sec3.sort(key=lambda x: x[1])
    en = R.choice(['en uzağa', 'en kısa mesafe'])
    d = sec3[0][0] if en == 'en uzağa' else sec3[-1][0]
    adlar = [x[0] for x in sec3]; R.shuffle(adlar)
    return q(f"Aynı oyuncak araba {', '.join(adlar)} zeminlerde aynı kuvvetle itiliyor. Araba hangi zeminde {en} gider?", d.capitalize() if False else d,
             sec(R, d, [x[0] for x in Z if x[0] != d]), f"Pürüzlü yüzeyde sürtünme fazla, pürüzsüz yüzeyde azdır. Sürtünme sırası: {' < '.join(x[0] for x in sec3)}.")
K3_K = [
 q("Sürtünme kuvveti hareket eden bir cisme hangi yönde etki eder?", "Harekete zıt yönde", ["Hareketle aynı yönde", "Yukarı doğru", "Her zaman aşağı doğru"], "Sürtünme hareketi zorlaştırır; harekete zıt yöndedir."),
 q("Ellerimizi birbirine sürttüğümüzde ısınmasının nedeni hangisidir?", "Sürtünmenin ısı açığa çıkarması", ["Ellerin ışık yayması", "Kanın donması", "Havanın soğuması"], "Sürtünme sırasında ısı açığa çıkar."),
 q("Aşağıdaki yüzeylerden hangisinde sürtünme en azdır?", "Buz", ["Halı", "Asfalt", "Kum"], "Buz pürüzsüzdür; sürtünme azdır."),
 q("Kayak yaparken kayakların altına mum sürülmesinin amacı nedir?", "Sürtünmeyi azaltmak", ["Sürtünmeyi artırmak", "Kayakları ağırlaştırmak", "Karı eritmek"], "Mum yüzeyi pürüzsüzleştirir, sürtünmeyi azaltır."),
 q("Uçakların, arabaların ve balıkların sivri burunlu olmasının ortak amacı nedir?", "Hava ya da su direncini azaltmak", ["Daha ağır olmak", "Sürtünmeyi artırmak", "Daha çok ısınmak"], "Sivri şekil havanın ya da suyun kolay yarılmasını sağlar."),
]
K3_Z = [
 q("Paraşütle atlayan birinin yavaş inmesini sağlayan nedir?", "Paraşütün hava direncini artırması", ["Paraşütün kütlesini azaltması", "Paraşütün yer çekimini yok etmesi", "Paraşütün sürtünmeyi azaltması"], "Geniş yüzeyli paraşüt hava direncini artırır; düşüş yavaşlar."),
 q("Yüzücülerin özel, vücuda yapışan mayolar ve bone kullanmasının amacı nedir?", "Su direncini azaltmak", ["Su direncini artırmak", "Suyu ısıtmak", "Daha ağır olmak"], "Pürüzsüz ve dar giysiler su direncini azaltır, sporcu daha hızlı yüzer."),
 q("Sürtünme kuvveti tamamen ortadan kalksaydı aşağıdakilerden hangisi gerçekleşebilirdi?", "Yürümeye başlayan biri ayaklarını yere basamadan kayar, ilerleyemezdi.", ["Arabalar daha kolay fren yapardı.", "Kibritler daha kolay yanardı.", "Kalemle daha rahat yazardık."], "Yürüme, fren ve yazı yazma sürtünme sayesinde olur."),
]
K3_C = [
 q("Yağmurlu havada araçların fren mesafesinin uzamasının nedeni hangisidir?", "Islak yolda lastik ile yol arasındaki sürtünmenin azalması", ["Islak yolda sürtünmenin artması", "Yağmurun aracın kütlesini artırması", "Suyun lastiği sertleştirmesi"], "Su, yüzeyler arasında kayganlık oluşturur; sürtünme azalınca araç geç durur."),
 q("Bir öğrenci aynı tahta bloğu önce düz tarafından, sonra üzerine zımpara yapıştırılmış tarafından masada çekiyor. Dinamometre ikinci durumda daha büyük değer gösteriyor. Bu deneyde değiştirilen değişken hangisidir?", "Yüzeyin pürüzlülüğü", ["Bloğun kütlesi", "Dinamometrenin türü", "Masanın büyüklüğü"], "Yalnızca temas eden yüzeyin pürüzlülüğü değiştirilmiştir; sürtünme pürüzlü yüzeyde daha büyüktür."),
 q("Uzay boşluğundan Dünya'ya dönen uzay araçlarının dış yüzeyinin ısıya dayanıklı malzemeyle kaplanmasının nedeni hangisidir?", "Atmosfere girerken hava ile sürtünmenin çok yüksek ısı oluşturması", ["Uzayın çok sıcak olması", "Güneş'in araçları yakması", "Aracın ağırlığının azalması"], "Hızla atmosfere giren araç hava ile sürtünür ve çok ısınır."),
 q("Bir tır şoförü yokuş aşağı inerken frene sürekli basınca frenlerin ısınıp tuttuğunun azaldığını fark ediyor. Bu durumla ilgili hangisi doğrudur?", "Sürtünme ısı açığa çıkarır; aşırı ısınma frenin etkisini azaltabilir.", ["Frenlerde sürtünme oluşmaz.", "Isınma sürtünmeyi her zaman artırır.", "Fren ısınınca tırın kütlesi azalır."], "Fren sürtünme ile çalışır ve ısı üretir; parçalar aşırı ısınırsa fren etkisi zayıflar."),
]
K[3] = {
 'kolay': uret(K3_K + [tanim_s(F3, bol=(0, 3)), grup_hangi_s(YAR, ["Aşağıdakilerden hangisi {g} örneğidir?", "Hangisi {g} olarak gösterilebilir?"]), dogru_s(S3, DS("Sürtünme kuvveti"))], 15, tavan=3),
 'zor': uret(K3_Z + [k3_zemin, kavram_s(F3, bol=(3, None)), grup_hangi_s(AZ, ["Aşağıdaki uygulamalardan hangisi {g} amacıyla yapılır?", "Hangisi {g} için yapılan bir uygulamadır?"]), dogru_s(S3, YS("Sürtünme kuvveti"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_zemin, grup_hangi_s(AZ, ["Aşağıdakilerden hangisi {g} amacıyla yapılmaz?"], degil=True), grup_hangi_s(YAR, ["Aşağıdakilerden hangisi {g} örneği değildir?"], degil=True), oncul_s(S3, 4)], 15, tavan=3),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([
   q("Kuvvet, kütle ve ağırlıktan hangileri newton ile ölçülür?", "Kuvvet ve ağırlık", ["Yalnız kütle", "Kütle ve ağırlık", "Üçü de"], "Ağırlık bir kuvvettir; ikisinin birimi N'dur. Kütle kg ile ölçülür."),
   q("Dinamometre ile ölçülebilen büyüklük hangisidir?", "Ağırlık", ["Kütle", "Sıcaklık", "Uzunluk"], "Dinamometre kuvvet ölçer; ağırlık da bir kuvvettir."),
   q("Kışın buzlu yollarda yürürken düşmemek için hangisi yapılmalıdır?", "Tabanı tırtıllı ayakkabı giymek", ["Tabanı düz ve kaygan ayakkabı giymek", "Koşmak", "Ayakkabı tabanını yağlamak"], "Tırtıllı taban sürtünmeyi artırır, kaymayı önler."),
   q("Bir cismin Ay'da azalan özelliği hangisidir?", "Ağırlığı", ["Kütlesi", "Madde miktarı", "Hacmi"], "Ay'da çekim az olduğu için ağırlık azalır."),
   q("Halat çekme oyununda takımlar ipe hangi tür kuvvet uygular?", "Çekme", ["İtme", "Sürtünme", "Hava direnci"], "Her takım ipi kendine doğru çeker."),
   q("Bisiklet zinciri yağlandığında ne olur?", "Sürtünme azalır, pedal çevirmek kolaylaşır.", ["Sürtünme artar.", "Bisiklet ağırlaşır.", "Zincir daha çok ısınır."], "Yağlama sürtünmeyi azaltır."),
   q("Yerden bir kitabı kaldırmamız neyi yenmemiz gerektiğini gösterir?", "Kitabın ağırlığını", ["Kitabın sürtünmesini", "Kitabın rengini", "Kitabın hacmini"], "Kitabı yukarı kaldırmak için yer çekimi kuvvetine (ağırlığa) karşı kuvvet uygularız."),
   q("Aşağıdakilerden hangisi kuvvetin etkisiyle şekil değişikliğine örnektir?", "Basılan süngerin ezilmesi", ["Işığın camdan geçmesi", "Buzun güneşte erimesi", "Ay'ın evre değiştirmesi"], "Süngere kuvvet uygulayınca şekli değişir."),
   q("Bir pazarcı elmaları tartarken hangi büyüklüğü ölçer?", "Kütle", ["Ağırlık", "Kuvvet", "Sürtünme"], "Pazarda terazi ile kütle ölçülür; birimi kg."),
   q("Hareket eden bir topun zamanla durmasının nedeni hangisidir?", "Sürtünme kuvveti", ["Kütlesinin azalması", "Işığın etkisi", "Topun ısınması"], "Sürtünme harekete zıt yönde etki eder ve topu yavaşlatır."),
   q("Buz pateni yapan birinin kolayca kaymasının nedeni hangisidir?", "Buz yüzeyinde sürtünmenin az olması", ["Buzun sıcak olması", "Paten ile buz arasında sürtünmenin fazla olması", "Patencinin kütlesinin az olması"], "Buz pürüzsüzdür, sürtünme azdır."),
   q("Kütlesi 1 kg olan bir cismin Dünya'daki ağırlığı yaklaşık kaç N'dur?", "10 N", ["1 N", "100 N", "1000 N"], "Dünya'da 1 kg kütleye yaklaşık 10 N ağırlık karşılık gelir."),
   q("Hangisi hem kuvvet hem sürtünmeyle ilgili bir günlük yaşam örneğidir?", "Kaygan zeminde ağır dolabı iterken zorlanmak", ["Ay'ı izlemek", "Termometreyle ateş ölçmek", "Lambayı yakmak"], "İtme bir kuvvettir; dolap ile zemin arasındaki sürtünme itmeyi zorlaştırır."),
   k2_donus, dogru_s(SU, DS("Kuvvet, kütle ve sürtünme")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir öğrenci ağır bir kutuyu itmekte zorlanıyor. Aşağıdakilerden hangisi kutuyu itmeyi kolaylaştırır?", "Kutunun altına tekerlekli bir taşıyıcı koymak", ["Zemine kum dökmek", "Kutuyu halının üzerine almak", "Kutunun içine taş koymak"], "Tekerlek sürtünmeyi azaltır; kum ve halı artırır, taş ise kutuyu ağırlaştırır."),
   q("Bir dinamometreye asılan cisim için hangi ifade doğrudur?", "Dinamometre cismin ağırlığını gösterir; bu değer Ay'da azalır.", ["Dinamometre kütleyi gösterir; bu değer her yerde aynıdır.", "Dinamometre sıcaklığı gösterir.", "Dinamometre Ay'da daha büyük değer gösterir."], "Dinamometre ağırlık ölçer; ağırlık çekime bağlıdır."),
   q("Kibrit çöpünün kutunun yan yüzüne sürtülünce yanması sürtünmenin hangi özelliğiyle ilgilidir?", "Isı açığa çıkarması", ["Harekete aynı yönde olması", "Kütleyi değiştirmesi", "Işık yansıtması"], "Sürtünme ısı oluşturur; kibritin ucu bu ısıyla tutuşur."),
   q("Yağmurdan sonra futbol sahasında oyuncuların kramponlu ayakkabı giymesinin amacı nedir?", "Sürtünmeyi artırarak kaymayı önlemek", ["Sürtünmeyi azaltmak", "Ayakkabıları hafifletmek", "Topa daha az kuvvet uygulamak"], "Kramponlar zemine tutunmayı, yani sürtünmeyi artırır."),
   q("Bir paket Dünya'da 30 N geliyor. Bu paketin Ay'daki ağırlığı ve kütlesi için hangisi doğrudur?", "Ağırlığı yaklaşık 5 N olur, kütlesi değişmez.", ["Ağırlığı değişmez, kütlesi azalır.", "Ağırlığı 180 N olur.", "Ağırlığı ve kütlesi sıfır olur."], "Ay'da ağırlık 30 ÷ 6 = 5 N olur; kütle aynı kalır."),
   q("Bisikletin frenine basıldığında bisikletin durmasında hangi kuvvet rol oynar?", "Fren balatası ile tekerlek arasındaki sürtünme", ["Hava direnci azalması", "Bisikletin ağırlığının azalması", "Tekerleğin ısıyı yansıtması"], "Fren, tekerleğe sürtünerek harekete zıt kuvvet oluşturur."),
   q("Tenis topu rakete çarptığında kısa bir süre basıklaşıp ters yöne gider. Bu olayda kuvvetin hangi etkileri birlikte görülür?", "Şekil değiştirme ve yön değiştirme", ["Yalnızca durdurma", "Yalnızca sürat azaltma", "Kütle değiştirme"], "Top hem biçim değiştirir hem de ters yöne gönderilir."),
   q("Aynı kütledeki iki kutudan biri buzda biri betonda aynı kuvvetle itiliyor. Hangisi doğrudur?", "Buzdaki kutu daha uzağa gider.", ["Betondaki kutu daha uzağa gider.", "İki kutu aynı yere kadar gider.", "Buzdaki kutu hiç hareket etmez."], "Buzda sürtünme az olduğu için kutu daha az yavaşlar ve daha uzağa gider."),
   q("Gökten düşen yağmur damlalarının çok hızlanmadan yere inmesinin nedeni hangisidir?", "Hava direnci", ["Su direnci", "Kütlelerinin sıfır olması", "Yer çekiminin olmaması"], "Düşen cisimlere hava direnci etki eder ve hızlarını sınırlar."),
   q("Bir öğrencinin kendi yaptığı dinamometrede ölçek hangi yöntemle çizilmelidir?", "Bilinen eşit ağırlıklar eklenip her uzama işaretlenerek", ["Cetvelle rastgele çizgiler çekilerek", "Yayın rengine bakılarak", "Yay ısıtılarak"], "Eşit ağırlıklar eklendikçe uzamalar işaretlenir; böylece eşit aralıklı bir ölçek elde edilir."),
   q("Bir kamyon boşken mi doluyken mi daha geç durur? (Aynı hızda ve aynı yolda)", "Doluyken daha geç durur.", ["Boşken daha geç durur.", "İkisi de aynı anda durur.", "Doluyken hiç duramaz."], "Kütlesi büyük olan cismi durdurmak daha zordur; aynı fren kuvvetiyle dolu kamyon daha uzun yolda durur."),
   k1_yay, k2_ay, k3_zemin, dogru_s(SU, YS("Kuvvet, kütle ve sürtünme"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci aynı ayakkabıyı halı, parke ve fayans zeminde dinamometreyle sabit hızla çekiyor. Dinamometre değerleri 8 N, 5 N ve 3 N oluyor. Bu sonuçlara göre hangisi söylenebilir?", "Halı en pürüzlü zemindir; sürtünme en çok orada oluşur.", ["Fayans en pürüzlü zemindir.", "Sürtünme zemine bağlı değildir.", "Ayakkabının kütlesi zemine göre değişmiştir."], "Sabit hızla çekerken gereken kuvvet sürtünmeye eşittir; en büyük değer halıdadır."),
   q("Aynı deneyde kontrol edilmesi (sabit tutulması) gereken değişken hangisidir?", "Ayakkabının kütlesi", ["Zemin türü", "Dinamometredeki değer", "Sürtünme kuvveti"], "Zemin türü değiştirilen, dinamometre değeri ölçülen değişkendir; ayakkabı aynı kalmalıdır."),
   q("Dünya'da 120 N gelen bir cisim, Ay'a götürüldüğünde eşit kollu terazi ve dinamometre ile ölçülüyor. Hangi sonuçlar beklenir?", "Terazi Dünya'dakiyle aynı kütleyi, dinamometre yaklaşık 20 N gösterir.", ["İkisi de daha küçük değer gösterir.", "Terazi daha küçük, dinamometre aynı değeri gösterir.", "İkisi de aynı değeri gösterir."], "Terazi kütleyi karşılaştırır, değişmez. Dinamometre ağırlığı ölçer: 120 ÷ 6 = 20 N."),
   q("Bir paraşütçü paraşütünü açtıktan sonra yavaşlıyor. Bu olaydan çıkarılabilecek en doğru sonuç hangisidir?", "Paraşüt, hareket yönüne zıt yönde büyük bir hava direnci oluşturur.", ["Paraşüt yer çekimini ortadan kaldırır.", "Paraşüt açılınca paraşütçünün kütlesi azalır.", "Hava direnci hareketle aynı yöndedir."], "Hava direnci de bir sürtünmedir ve harekete zıt yöndedir; yüzey büyüdükçe artar."),
   q("Sürtünmenin olmadığı hayalî bir dünyada aşağıdakilerden hangisi <b>gerçekleşmezdi</b>?", "Bir araba fren yaparak durabilirdi.", ["Makine parçaları ısınmazdı.", "Ayakkabılar aşınmazdı.", "Kaydırılan bir kutu durmadan kayardı."], "Fren sürtünmeyle çalışır; sürtünme olmasaydı araba duramazdı."),
   q("Bir yay 2 N'luk kuvvetle 3 cm uzuyor. Aynı yaya önce 4 N, sonra 6 N kuvvet uygulanıyor. İki uzama arasındaki fark kaç cm'dir?", "3", ["6", "9", "2"], "4 N için 6 cm, 6 N için 9 cm; fark 3 cm."),
   q("Ay'da ağırlığı 15 N olan bir cismin Dünya'daki ağırlığı yaklaşık kaç N'dur?", "90", ["15", "2,5", "60"], "Dünya'daki ağırlık Ay'dakinin yaklaşık 6 katıdır: 15 × 6 = 90 N."),
   q("Aşağıdaki olayların hangisinde sürtünmenin istenmeyen bir sonucunu azaltmak için önlem alınmıştır?", "Motor parçalarına motor yağı konması", ["Lastiklere kışın zincir takılması", "Merdiven basamaklarına kaydırmaz bant yapıştırılması", "Kalecinin pütürlü eldiven giymesi"], "Motor yağı aşınmayı ve ısınmayı (zarar) azaltır; öteki seçeneklerde sürtünme artırılmıştır."),
   q("Kütleleri eşit iki kardeşten biri Dünya'da, öteki Ay'da tartılıyor (dinamometreyle). Sonuçlar için hangisi doğrudur?", "Dünya'daki kardeşin ağırlığı yaklaşık 6 kat daha büyük çıkar.", ["İkisinin ağırlığı aynı çıkar.", "Ay'daki kardeşin ağırlığı daha büyük çıkar.", "Ay'daki kardeşin kütlesi daha küçük çıkar."], "Kütleleri eşittir; ağırlık çekime bağlıdır ve Dünya'da yaklaşık 6 kat büyüktür."),
   q("Yüzme havuzunda yürümenin, havada yürümekten daha zor olmasının nedeni hangisidir?", "Su direncinin hava direncinden büyük olması", ["Suda yer çekiminin artması", "Suyun kütlemizi artırması", "Havada sürtünmenin hiç olmaması"], "Su, havadan daha yoğundur; harekete karşı daha büyük direnç gösterir."),
   k1_yay_ters, oncul_s(SU, 4), k1_sinir, k2_ay,
  ], 20, tavan=3),
}
