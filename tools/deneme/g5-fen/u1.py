# 5. sınıf Fen Bilimleri · 1. ünite: Gökyüzündeki Komşularımız ve Biz
K = {}

# ---------------- K1 Güneş'in yapısı ve hareketi ----------------
F1 = [
 ("Yıldız", "Kendi ışığını ve ısısını üreten gök cismi"),
 ("Dönme hareketi", "Bir gök cisminin kendi ekseni etrafında dönmesi"),
 ("Hidrojen ve helyum", "Güneş'in yapısında en çok bulunan gazlar"),
 ("Fotosentez", "Bitkilerin Güneş ışığını kullanarak besin üretmesi"),
 ("Eksen", "Bir gök cisminin etrafında döndüğü hayalî çizgi"),
 ("Gezegen", "Bir yıldızın etrafında dolanan, kendi ışığı olmayan büyük gök cismi"),
 ("Işık kaynağı", "Kendiliğinden ışık yayan cisim"),
 ("Güneş enerjisi", "Güneş'ten ışık ve ısı olarak Dünya'ya ulaşan enerji"),
]
S1 = [
 ("Güneş bir yıldızdır.", True, ""), ("Güneş'in katı bir yüzeyi vardır.", False, "Güneş gazlardan oluşur"),
 ("Güneş kendi ekseni etrafında döner.", True, ""), ("Güneş ışığı Dünya'ya yaklaşık 8 dakikada ulaşır.", True, ""),
 ("Güneş Dünya'dan küçüktür.", False, "Güneş Dünya'dan çok büyüktür; uzak olduğu için küçük görünür"),
 ("Güneş'e dürbünle bakmak güvenlidir.", False, "Güneş'e asla çıplak gözle ya da dürbünle bakılmaz"),
 ("Güneş kendi ışığını üretir.", True, ""), ("Rüzgâr ve yağmur gibi olaylarda Güneş enerjisinin etkisi vardır.", True, ""),
 ("Güneş'in büyük kısmı demir ve kayadan oluşur.", False, "büyük kısmı hidrojen ve helyumdur"),
 ("Güneş, Dünya'ya en uzak yıldızdır.", False, "Güneş, Dünya'ya en yakın yıldızdır"),
 ("Güneş, canlılar için ısı ve ışık kaynağıdır.", True, ""), ("Güneş ışığı Dünya'ya anında, hiç süre geçmeden ulaşır.", False, "yaklaşık 8 dakika sürer"),
]
K1_K = [
 q("Güneş hangi tür gök cismidir?", "Yıldız", ["Gezegen", "Uydu", "Kuyruklu yıldız"], "Güneş kendi ışığını ve ısısını üreten bir yıldızdır."),
 q("Gökyüzünde bir tabak kadar görünen Güneş'in aslında Dünya'dan çok büyük olduğu bilinir. Bu iki bilgiyi bağdaştıran açıklama hangisidir?", "Dünya'dan çok uzakta olması", ["Dünya'dan küçük olması", "Işığının zayıf olması", "Gece görünmemesi"], "Güneş Dünya'dan çok büyüktür; çok uzakta olduğu için küçük görünür."),
 q("Güneş'i gözlemlemek için hangisi yapılmamalıdır?", "Çıplak gözle ya da dürbünle bakmak", ["Uzmanların hazırladığı belgeselleri izlemek", "Güneş hakkında kitap okumak", "Gölgelerin yönünü gözlemlemek"], "Güneş'e doğrudan bakmak gözde kalıcı hasara yol açabilir."),
 q("Güneş'in Dünya için en önemli faydası hangisidir?", "Isı ve ışık kaynağı olması", ["Dünya'nın uydusu olması", "Gece görünmesi", "Okyanusları oluşturması"], "Güneş canlılar için ısı ve ışık kaynağıdır; bitkiler bu ışıkla fotosentez yapar."),
 q("Dünya'ya en yakın yıldız hangisidir?", "Güneş", ["Kutup Yıldızı", "Ay", "Sirius"], "Güneş, Dünya'ya en yakın yıldızdır. Ay bir yıldız değil, uydudur."),
 q("Aşağıdakilerden hangisi bir yıldızdır?", "Güneş", ["Ay", "Mars", "Dünya"], "Kendi ışığını üreten Güneş bir yıldızdır; Ay uydu, Mars ve Dünya gezegendir."),
]
K1_Z = [
 q("Güneş kendi ekseni etrafındaki bir turunu yaklaşık ne kadar sürede tamamlar?", "25-27 günde", ["24 saatte", "365 günde", "1 saatte"], "Güneş kendi ekseni etrafında yaklaşık 25-27 günde bir tur döner."),
 q("Güneş olmasaydı aşağıdakilerden hangisi gerçekleşmezdi?", "Bitkilerin fotosentez yapması", ["Ay'ın Dünya etrafında dolanması", "Taşların sert olması", "Pusulanın kuzeyi göstermesi"], "Bitkiler fotosentez için Güneş ışığına ihtiyaç duyar."),
 q("Hangisi Güneş'in özelliklerinden biri <b>değildir</b>?", "Dünya'nın uydusudur.", ["Bir yıldızdır.", "Kendi ekseni etrafında döner.", "Kendi ışığını üretir."], "Dünya'nın uydusu Ay'dır; Güneş bir yıldızdır."),
 q("Güneş'te bir patlama olduğunu varsayalım. Bu patlamanın ışığını Dünya'dan yaklaşık ne zaman görürüz?", "Yaklaşık 8 dakika sonra", ["Aynı anda", "1 yıl sonra", "1 gün sonra"], "Güneş ışığının Dünya'ya ulaşması yaklaşık 8 dakika sürer."),
 q("Güneş'in yapısıyla ilgili hangisi doğrudur?", "Büyük kısmı hidrojen ve helyum gazlarından oluşur.", ["Büyük kısmı kayalardan oluşur.", "Dünya gibi katı bir kabuğu vardır.", "Büyük kısmı sudan oluşur."], "Güneş gaz hâlindeki hidrojen ve helyumdan oluşur; katı yüzeyi yoktur."),
]
K1_C = [
 q("Güneş Dünya'dan yaklaşık 1,3 milyon kat büyük (hacimce) olduğu hâlde gökyüzünde küçük bir daire gibi görünür. Bu durum en iyi hangisiyle açıklanır?", "Uzaktaki büyük bir uçağın küçük görünmesi", ["Ayna karşısında görüntümüzün büyümesi", "Suya batırılan kalemin kırık görünmesi", "Gece yıldızların görünmesi"], "Cisimler uzaklaştıkça küçük görünür; Güneş de çok uzakta olduğu için küçük görünür."),
 q("Bir öğrenci “Güneş batınca Güneş'in hareketi durur.” diyor. Bu düşünceyle ilgili hangisi doğrudur?", "Yanlıştır; Güneş'in batışı Dünya'nın kendi ekseni etrafında dönmesinden kaynaklanır.", ["Doğrudur; Güneş gece hareket etmez.", "Doğrudur; Güneş geceleri söner.", "Yanlıştır; Güneş gece Ay'ın arkasına saklanır."], "Gece-gündüz Dünya'nın dönmesiyle oluşur. Güneş kendi ekseni etrafında dönmeye devam eder."),
 q("Gökbilimciler Güneş yüzeyindeki koyu lekelerin (güneş lekeleri) günler içinde yer değiştirdiğini gözlemlemiştir. Bu gözlem en çok hangi sonucu destekler?", "Güneş kendi ekseni etrafında döner.", ["Güneş Dünya etrafında dolanır.", "Güneş'in katı bir yüzeyi vardır.", "Güneş giderek küçülür."], "Lekelerin düzenli olarak yer değiştirmesi, Güneş'in kendi ekseni etrafında döndüğünü gösterir."),
 q("Yazın öğle saatlerinde dışarıda uzun süre kalan birinin şapka takması ve gölgede durması öneriliyor. Bu önerinin bilimsel nedeni hangisidir?", "Güneş'ten gelen ışık ve ısının vücuda zarar verebilmesi", ["Güneş'in öğlen soğuk olması", "Gölgede Güneş ışığının daha güçlü olması", "Şapkanın Güneş'i küçültmesi"], "Güneş enerjisi yaşam için gereklidir; ancak aşırısı güneş çarpmasına ve cilt yanıklarına yol açabilir."),
 q("Güneş'in Dünya'ya olan uzaklığı ikiye katlansaydı aşağıdakilerden hangisi beklenirdi?", "Güneş daha küçük görünür ve Dünya'ya daha az ısı ulaşırdı.", ["Güneş daha büyük görünürdü.", "Dünya daha çok ısınırdı.", "Hiçbir şey değişmezdi."], "Uzaklık arttıkça cisim daha küçük görünür ve ulaşan ışık-ısı azalır."),
]

K1_K += [
 q("Güneş'in Dünya'ya göre büyüklüğü için hangisi doğrudur?", "Güneş, Dünya'dan çok büyüktür.", ["Güneş, Dünya'dan küçüktür.", "Güneş ile Dünya aynı büyüklüktedir.", "Güneş, Ay'dan küçüktür."], "Güneş hacimce Dünya'dan yaklaşık 1,3 milyon kat büyüktür."),
 q("Güneş'in yüzeyi ile ilgili hangisi doğrudur?", "Gazlardan oluştuğu için üzerinde durulabilecek katı bir yüzeyi yoktur.", ["Dünya gibi kayalık bir yüzeyi vardır.", "Yüzeyi buzla kaplıdır.", "Yüzeyi sudan oluşur."], "Güneş büyük ölçüde hidrojen ve helyum gazlarından oluşur."),
 q("Bitkilerin besin üretmek için Güneş'ten kullandığı şey hangisidir?", "Işık", ["Ses", "Toprak", "Rüzgâr"], "Bitkiler fotosentezde Güneş ışığını kullanır."),
 q("Güneş'in yaptığı hareket hangisidir?", "Kendi ekseni etrafında döner.", ["Dünya etrafında dolanır.", "Ay etrafında dolanır.", "Hiç hareket etmez."], "Güneş kendi ekseni etrafında döner (dönme hareketi)."),
]
K1_Z += [
 q("Kış aylarında güneşli bir günde camın önündeki odanın ısınmasının nedeni hangisidir?", "Güneş'ten gelen ışık ve ısı", ["Ay'dan yansıyan ışık", "Rüzgârın camı ısıtması", "Odanın Güneş'e uzak olması"], "Güneş enerjisi ışık ve ısı olarak Dünya'ya ulaşır; cama vuran ışık odayı ısıtır."),
 q("Güneş'in kendi ışığını üretmesi onu aşağıdakilerden hangisinden ayırır?", "Ay'dan", ["Kutup Yıldızı'ndan", "Öteki yıldızlardan", "Sirius'tan"], "Yıldızlar ışık üretir; Ay ise yalnızca ışığı yansıtır."),
 q("“Güneş ışığı Dünya'ya yaklaşık 8 dakikada ulaşır.” bilgisi hangi sonucu destekler?", "Güneş Dünya'dan çok uzaktadır.", ["Güneş Dünya'dan küçüktür.", "Güneş ışık üretmez.", "Güneş Dünya etrafında dolanır."], "Işık çok hızlı olduğu hâlde 8 dakika sürmesi uzaklığın çok büyük olduğunu gösterir."),
 q("Rüzgârın oluşmasında Güneş'in rolü hangisidir?", "Yeryüzünü farklı ısıtarak havanın hareket etmesine yol açması", ["Havayı soğutup dondurması", "Ay'ı hareket ettirmesi", "Bulutları oluşturan tuzu üretmesi"], "Güneş yeryüzünü eşit ısıtmaz; ısınan hava yükselir, yerine başka hava gelir ve rüzgâr oluşur."),
]
K1_C += [
 q("Bir öğrenci Güneş'i incelemek için şu önerileri sıralıyor: (1) Dürbünle kısa süre bakmak, (2) Güneş gözlüğüyle bakmak, (3) Özel filtreli teleskopla çekilmiş fotoğrafları incelemek. Hangisi güvenlidir?", "Yalnız 3", ["Yalnız 1", "1 ve 2", "1, 2 ve 3"], "Dürbün ve güneş gözlüğü gözü korumaz; yalnızca uzmanların özel filtreyle çektiği görüntüleri incelemek güvenlidir."),
 q("Güneş bir gün ışık ve ısı üretmeyi bıraksaydı ilk etkilenecek canlılar arasında hangisi olurdu?", "Fotosentez yapan bitkiler", ["Taşlar", "Yalnızca deniz canlıları", "Hiçbir canlı etkilenmezdi"], "Bitkiler besinlerini Güneş ışığıyla üretir; besin zinciri bitkilerle başladığı için tüm canlılar etkilenir."),
 q("Güneş ile Dünya'yı karşılaştıran bir tabloda hangisi yanlış eşleştirilmiştir?", "Işık üretme: Güneş hayır, Dünya evet", ["Dönme hareketi: ikisi de evet", "Yıldız olma: Güneş evet, Dünya hayır", "Katı yüzey: Güneş hayır, Dünya evet"], "Işığı Güneş üretir; Dünya üretmez. Öteki eşleştirmeler doğrudur."),
 q("Güneş'in sabah doğup akşam batıyor gibi görünmesi hangi hareketle açıklanır?", "Dünya'nın kendi ekseni etrafında dönmesi", ["Güneş'in Dünya etrafında dolanması", "Güneş'in kendi ekseni etrafında dönmesi", "Ay'ın Dünya etrafında dolanması"], "Dünya döndükçe bulunduğumuz yer Güneş'e döner ya da Güneş'ten uzaklaşır; bu yüzden Güneş hareket ediyor gibi görünür."),
 q("Güneş Sistemi'ndeki tek yıldızın Güneş olduğu bilinmektedir. Buna göre Güneş Sistemi'nde kendi ışığını üreten kaç gök cismi vardır?", "1", ["0", "8", "Sayısız"], "Güneş Sistemi'ndeki tek yıldız Güneş'tir; gezegenler ve uydular ışığı yansıtır."),
]

K[1] = {
 'kolay': uret(K1_K + [tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("Güneş"))], 15, tavan=3),
 'zor': uret(K1_Z + [kavram_s(F1, bol=(4, None)), dogru_s(S1, YS("Güneş"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4)], 15, tavan=2),
}

# ---------------- K2 Ay'ın özellikleri ve hareketleri ----------------
F2 = [
 ("Uydu", "Bir gezegenin etrafında dolanan gök cismi"),
 ("Krater", "Ay yüzeyindeki çukurlar"),
 ("Dolanma hareketi", "Bir gök cisminin başka bir gök cismi etrafında dolanması"),
 ("Atmosfer", "Bir gök cismini saran gaz tabakası"),
 ("Yansıtma", "Ay'ın Güneş'ten aldığı ışığı geri göndermesi"),
 ("Yapay uydu", "İnsanların yaptığı ve uzaya fırlatıp bir gezegen etrafında dolandırdığı araç"),
 ("Teleskop", "Uzaktaki gök cisimlerini büyüterek incelemeye yarayan araç"),
 ("Astronot", "Uzay yolculuğu yapmak için eğitilmiş kişi"),
]
S2 = [
 ("Ay, Dünya'nın doğal uydusudur.", True, ""), ("Ay'ın kendi ışığı vardır.", False, "Ay Güneş'ten aldığı ışığı yansıtır"),
 ("Ay'ın atmosferi yoktur.", True, ""), ("Ay'da ses iletilebilir.", False, "atmosfer olmadığı için ses iletilmez"),
 ("Ay'ın yüzeyinde kraterler vardır.", True, ""), ("Ay, Dünya'dan büyüktür.", False, "Ay Dünya'dan yaklaşık 50 kat küçüktür"),
 ("Ay'ın dönme ve dolanma süreleri eşittir.", True, "ikisi de yaklaşık 27,3 gün"), ("Ay'ın Dünya'dan her zaman farklı yüzü görülür.", False, "hep aynı yüzü görülür"),
 ("Ay'da gökyüzü siyah görünür.", True, "atmosfer olmadığı için"), ("Ay kendi ekseni etrafında dönmez.", False, "Ay da kendi ekseni etrafında döner"),
 ("Ay'da gece ile gündüz arasındaki sıcaklık farkı çok büyüktür.", True, ""), ("Ay'da rüzgâr ve yağmur olur.", False, "atmosfer olmadığı için olmaz"),
]
K2_K = [
 q("Ay, Dünya'nın nesidir?", "Doğal uydusu", ["Yapay uydusu", "Yıldızı", "Gezegeni"], "Ay, Dünya'nın tek doğal uydusudur."),
 q("Ay'ın ışığı nereden gelir?", "Güneş'ten aldığı ışığı yansıtır.", ["Kendi ışığını üretir.", "Dünya'dan gelen ışığı üretir.", "Yıldızlardan gelen ışığı yakar."], "Ay ışık kaynağı değildir; Güneş ışığını yansıtır."),
 q("Teleskopla Ay'a bakan bir öğrenci yüzeyde yuvarlak çukurlar görüyor. Bu yapıların adı nedir?", "Krater", ["Volkan", "Okyanus", "Vadi"], "Ay yüzeyindeki çukurlara krater denir."),
 q("Ay'ın Dünya etrafında bir tur dolanması yaklaşık ne kadar sürer?", "27,3 gün", ["24 saat", "365 gün", "7 gün"], "Ay, Dünya etrafındaki dolanmasını yaklaşık 27,3 günde tamamlar."),
 q("Ay'ın büyüklüğü Dünya ile karşılaştırıldığında hangisi doğrudur?", "Ay, Dünya'dan yaklaşık 50 kat küçüktür.", ["Ay, Dünya'dan büyüktür.", "Ay ile Dünya aynı büyüklüktedir.", "Ay, Güneş'ten büyüktür."], "Ay Dünya'dan küçüktür; hacimce yaklaşık 50 kat küçüktür."),
 q("Dünya'nın kaç tane doğal uydusu vardır?", "1", ["2", "3", "Hiç yoktur"], "Dünya'nın tek doğal uydusu Ay'dır."),
]
K2_Z = [
 q("Ay'da sesin iletilememesinin nedeni nedir?", "Atmosferinin olmaması", ["Kraterlerinin olması", "Çok soğuk olması", "Kendi ışığının olmaması"], "Ses iletmek için madde (hava) gerekir; Ay'da atmosfer yoktur."),
 q("Ay'ın arka yüzünün Dünya'dan hiç görülememesinin, ancak uzay araçlarıyla fotoğraflanabilmesinin nedeni hangisidir?", "Ay'ın dönme ve dolanma sürelerinin eşit olması", ["Ay'ın kendi ekseni etrafında dönmemesi", "Ay'ın atmosferinin olmaması", "Ay'ın Güneş'ten uzak olması"], "Ay kendi etrafında bir tur dönerken Dünya etrafında da bir tur dolanır; bu yüzden hep aynı yüzü bize dönüktür."),
 q("Ay'da gökyüzünün gündüz bile siyah görünmesinin nedeni nedir?", "Atmosferinin olmaması", ["Güneş'in Ay'ı aydınlatmaması", "Ay'ın küçük olması", "Kraterlerin gölgesi"], "Dünya'da gökyüzünün mavi görünmesi atmosferle ilgilidir; Ay'da atmosfer yoktur."),
 q("Ay ile ilgili hangi bilgi “Ay ışık kaynağı değildir.” yargısını destekler?", "Ay, Güneş'ten aldığı ışığı yansıtır.", ["Ay'da kraterler vardır.", "Ay, Dünya etrafında dolanır.", "Ay'ın atmosferi yoktur."], "Işık kaynakları ışığı kendileri üretir; Ay ise yalnızca yansıtır."),
 q("Ay'ın dönme süresi yaklaşık ne kadardır?", "27,3 gün", ["24 saat", "1 hafta", "1 yıl"], "Ay kendi ekseni etrafındaki dönüşünü yaklaşık 27,3 günde tamamlar; bu süre dolanma süresine eşittir."),
]
K2_C = [
 q("Ay'da bir astronot yanındaki arkadaşına bağırıyor ama arkadaşı onu duymuyor; yalnızca kaskları birbirine değdiğinde sesi belli belirsiz duyuyor. Bu gözlem neyi gösterir?", "Sesin yayılması için madde gerekir; Ay'da hava yoktur.", ["Ay'da yer çekimi yoktur.", "Ay'da ses ışıktan hızlıdır.", "Kasklar sesi yok eder."], "Ay'da atmosfer yoktur; ses havada yayılamaz. Kasklar değince ses katı madde üzerinden iletilir."),
 q("Ay'da gündüz sıcaklık yaklaşık 120 °C'ye çıkarken gece −170 °C'ye düşer. Bu büyük farkın temel nedeni hangisidir?", "Isıyı tutacak bir atmosferin olmaması", ["Ay'ın kendi ışığının olmaması", "Kraterlerin derin olması", "Ay'ın Dünya etrafında dolanması"], "Atmosfer ısıyı tutar ve dağıtır; Ay'da atmosfer olmadığı için sıcaklık farkı çok büyüktür."),
 q("Ay'daki kraterlerin milyonlarca yıl boyunca bozulmadan kalmasının nedeni hangisidir?", "Rüzgâr ve yağmur gibi aşındırıcı olayların olmaması", ["Ay'ın çok sıcak olması", "Ay'ın kendi ışığının olması", "Ay'ın Dünya'ya yakın olması"], "Atmosfer olmadığı için rüzgâr, yağmur, akarsu yoktur; kraterler aşınmaz."),
 q("Ay'a ilk ayak basan astronotların bıraktığı ayak izlerinin bugün hâlâ duruyor olması beklenir. Bunun nedeni hangisidir?", "Ay'da izleri silecek rüzgâr ve yağmur olmaması", ["Ay'ın toprağının taş gibi sert olması", "Ay'ın çok küçük olması", "Ay'da hiç ışık olmaması"], "Atmosfer olmadığından izleri bozacak hava olayları yoktur."),
 q("Bir öğrenci “Ay'ın arka yüzü hiç aydınlanmaz, hep karanlıktır.” diyor. Bu düşünceyle ilgili hangisi doğrudur?", "Yanlıştır; arka yüz de Güneş'ten ışık alır, yalnızca Dünya'dan görünmez.", ["Doğrudur; arka yüz Güneş'i hiç görmez.", "Doğrudur; arka yüzde krater yoktur.", "Yanlıştır; arka yüz kendi ışığını üretir."], "Ay döndüğü için her yüzü Güneş'ten ışık alır. Dönme ve dolanma süreleri eşit olduğu için Dünya'dan hep aynı yüz görülür."),
]

K2_K += [
 q("Ay'ın atmosferi ile ilgili hangisi doğrudur?", "Ay'ın atmosferi yoktur.", ["Ay'ın kalın bir atmosferi vardır.", "Ay'ın atmosferi Dünya'nınkiyle aynıdır.", "Ay'ın atmosferi sudan oluşur."], "Ay'da atmosfer olmadığı için hava, rüzgâr ve yağmur yoktur."),
 q("Ay'ın yaptığı hareketler hangileridir?", "Kendi ekseni etrafında döner ve Dünya etrafında dolanır.", ["Yalnızca Dünya etrafında dolanır.", "Hiç hareket etmez.", "Yalnızca Güneş etrafında döner."], "Ay hem dönme hem dolanma hareketi yapar."),
 q("Ay'ı inceleyen bir öğrencinin kullanacağı en uygun araç hangisidir?", "Teleskop", ["Mikroskop", "Termometre", "Dinamometre"], "Teleskop uzaktaki gök cisimlerini yakınlaştırır."),
]
K2_Z += [
 q("Ay'da bir astronot topu havaya attığında top düşerken hangisi gözlenmez?", "Topun rüzgârla yön değiştirmesi", ["Topun yere düşmesi", "Topun Güneş ışığını yansıtması", "Topun gölgesinin oluşması"], "Ay'da atmosfer olmadığı için rüzgâr yoktur."),
 q("Ay'ın Dünya'dan bakıldığında parlak görünmesi hangi özelliğiyle ilgilidir?", "Güneş ışığını yansıtması", ["Sıcak olması", "Kraterlerinin olması", "Atmosferinin olmaması"], "Ay'ın parlaklığı Güneş'ten aldığı ışığı yansıtmasından kaynaklanır."),
 q("Ay'ın yüzeyinde yürüyen bir astronotun gördüğü gökyüzü için hangisi doğrudur?", "Gündüz bile gökyüzü siyahtır.", ["Gökyüzü Dünya'daki gibi mavidir.", "Gökyüzü bulutlarla kaplıdır.", "Gökyüzü sürekli kırmızıdır."], "Atmosfer olmadığı için ışık saçılmaz ve gökyüzü siyah görünür."),
]
K2_C += [
 q("Bir öğrenci “Ay'ın kendi ışığı olsaydı evreleri görülmezdi.” diyor. Bu düşünceyle ilgili hangisi doğrudur?", "Doğrudur; ışık kendinden olsaydı Ay her zaman tamamen parlak görünürdü.", ["Yanlıştır; evreler yine aynı olurdu.", "Yanlıştır; Ay hiç görünmezdi.", "Doğrudur; Ay Dünya'dan büyük olurdu."], "Evreler, Güneş'in aydınlattığı yarının farklı kısımlarını görmemizden oluşur; kendi ışığını üretseydi tamamı her zaman parlak görünürdü."),
 q("Ay'daki bir astronotun Dünya'yı gözlemesiyle ilgili hangisi söylenebilir?", "Dünya da Güneş ışığını yansıttığı için Ay'dan parlak görünür.", ["Dünya kendi ışığını ürettiği için parlak görünür.", "Dünya Ay'dan hiç görünmez.", "Dünya Ay'dan bakıldığında yıldız gibi ışık üretir."], "Dünya da Ay gibi ışığı yansıtır; kendi ışığını üretmez."),
 q("Dünya'da bir meteor genellikle atmosferde sürtünerek yanar ve yere ulaşmadan yok olur. Ay'da ise kraterler çok fazladır. Bu farkın nedeni hangisidir?", "Ay'da meteorları yakacak bir atmosferin olmaması", ["Ay'ın Dünya'dan büyük olması", "Ay'ın kendi ışığının olması", "Ay'ın Güneş'e daha uzak olması"], "Dünya'nın atmosferi bir kalkan gibidir; Ay'da bu kalkan olmadığı için gök taşları yüzeye çarpar."),
 q("Ay'ın dönme süresi 27,3 gün değil de 1 gün olsaydı hangisi gerçekleşirdi?", "Dünya'dan Ay'ın farklı yüzleri görülürdü.", ["Ay kendi ışığını üretirdi.", "Ay'ın atmosferi olurdu.", "Ay'ın evreleri hiç görülmezdi."], "Dönme ve dolanma süreleri eşit olmasaydı Ay'ın Dünya'ya bakan yüzü değişirdi."),
]

K[2] = {
 'kolay': uret(K2_K + [tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Ay"))], 15, tavan=3),
 'zor': uret(K2_Z + [kavram_s(F2, bol=(4, None)), dogru_s(S2, YS("Ay"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4)], 15, tavan=2),
}

# ---------------- K3 Ay'ın evreleri ve model ----------------
EVRE = ["Yeni Ay", "İlk Dördün", "Dolunay", "Son Dördün"]
S3 = [
 ("Yeni Ay evresinde Ay görünmez.", True, ""), ("Dolunayda Ay'ın tamamı aydınlık görünür.", True, ""),
 ("Ay'ın evreleri, Dünya'nın gölgesinin Ay'a düşmesiyle oluşur.", False, "aydınlık yüzün farklı kısımlarını görmemizle oluşur"),
 ("Ana evreler arasında yaklaşık 1 hafta vardır.", True, ""), ("Bir evre döngüsü yaklaşık 29,5 gün sürer.", True, ""),
 ("Büyüklük sırası Güneş > Dünya > Ay'dır.", True, ""), ("Ay, Dünya'dan büyüktür.", False, "Ay Dünya'dan küçüktür"),
 ("Ay yalnızca Dünya etrafında dolanır; Güneş etrafında dolanmaz.", False, "Dünya ile birlikte Güneş etrafında da dolanır"),
 ("İlk dördünde Ay'ın sağ yarısı aydınlık görünür.", True, "Kuzey Yarım Küre'den bakıldığında"), ("Hilal ve şişkin ay ara evrelerdir.", True, ""),
 ("Ay'ın evreleri bir yılda bir kez tekrarlanır.", False, "yaklaşık her 29,5 günde bir tekrarlanır"),
 ("Son dördünde Ay'ın tamamı aydınlık görünür.", False, "son dördünde yarısı aydınlıktır"),
]
def k3_sonraki(R):
    i = R.randrange(4); d = R.choice([1, 2])
    soru = {1: "bir sonraki ana evre", 2: "iki sonraki ana evre"}[d]
    return q(f"Ay {EVRE[i]} evresindeyken {soru} hangisidir?", EVRE[(i + d) % 4], sec(R, EVRE[(i + d) % 4], [e for e in EVRE if e != EVRE[(i + d) % 4]]),
             "Ana evrelerin sırası: Yeni Ay → İlk Dördün → Dolunay → Son Dördün → Yeni Ay.")
def k3_gun(R):
    i = R.randrange(4); h = R.choice([1, 2, 3])
    return q(f"Bugün Ay {EVRE[i]} evresindedir. Yaklaşık {h} hafta sonra Ay hangi evrede görülür?", EVRE[(i + h) % 4], sec(R, EVRE[(i + h) % 4], [e for e in EVRE if e != EVRE[(i + h) % 4]]),
             f"Ana evreler arasında yaklaşık 1 hafta vardır. {EVRE[i]} evresinden {h} evre ilerlenir: {EVRE[(i + h) % 4]}.")
K3_K = [
 q("Ay'ın Dünya'ya bakan yüzünün tamamının aydınlandığı evreye ne ad verilir?", "Dolunay", ["Yeni Ay", "İlk Dördün", "Son Dördün"], "Dolunayda Ay'ın Dünya'ya bakan yüzünün tamamı aydınlıktır."),
 q("Gökyüzü açık olduğu hâlde bir gece boyunca Ay hiç görülmüyorsa Ay hangi evrededir?", "Yeni Ay", ["Dolunay", "İlk Dördün", "Şişkin Ay"], "Yeni Ay evresinde Ay'ın aydınlık yüzü Dünya'ya dönük değildir."),
 q("Güneş, Dünya ve Ay'ın büyükten küçüğe sıralanışı hangisidir?", "Güneş > Dünya > Ay", ["Dünya > Güneş > Ay", "Ay > Dünya > Güneş", "Güneş > Ay > Dünya"], "Güneş en büyük, Ay en küçüktür."),
 q("Ay'ın bir evre döngüsü yaklaşık kaç gün sürer?", "29,5", ["7", "15", "365"], "Bir tam evre döngüsü yaklaşık 29,5 gün (bir ay) sürer."),
 q("Ana evreler arasında yaklaşık ne kadar süre vardır?", "1 hafta", ["1 gün", "1 ay", "1 yıl"], "Yeni Ay, İlk Dördün, Dolunay ve Son Dördün arasında yaklaşık birer hafta vardır."),
 q("Aşağıdakilerden hangisi Ay'ın ara evrelerinden biridir?", "Hilal", ["Dolunay", "Yeni Ay", "İlk Dördün"], "Ara evreler hilal ve şişkin aydır; öteki seçenekler ana evrelerdir."),
]
K3_Z = [
 q("Ay'ın evrelerinin oluşma nedeni hangisidir?", "Ay'ın Dünya etrafında dolanırken aydınlık yüzünün farklı kısımlarını görmemiz", ["Dünya'nın gölgesinin Ay'ın üzerine düşmesi", "Ay'ın kendi ışığını açıp kapatması", "Bulutların Ay'ı kapatması"], "Güneş Ay'ın her zaman yarısını aydınlatır; Ay dolandıkça bu aydınlık yarının farklı kısımlarını görürüz."),
 q("Güneş bir basketbol topu büyüklüğünde olsaydı Dünya ve Ay hangi büyüklükte olurdu?", "Dünya toplu iğne başı, Ay kum tanesi", ["Dünya futbol topu, Ay tenis topu", "Dünya portakal, Ay ceviz", "Dünya ve Ay basketbol topu"], "Güneş Dünya'dan çok çok büyüktür; Ay ise Dünya'dan da küçüktür."),
 q("Ay hangi gök cisimlerinin etrafında dolanır?", "Hem Dünya'nın hem de Dünya ile birlikte Güneş'in", ["Yalnızca Güneş'in", "Yalnızca Dünya'nın", "Hiçbirinin"], "Ay Dünya etrafında dolanır; Dünya Güneş etrafında dolandığı için Ay da Dünya ile birlikte Güneş etrafında dolanır."),
 q("Kuzey Yarım Küre'den bakıldığında Ay'ın sağ yarısının aydınlık göründüğü evre hangisidir?", "İlk Dördün", ["Son Dördün", "Dolunay", "Yeni Ay"], "İlk dördünde sağ yarı, son dördünde sol yarı aydınlık görünür."),
]
K3_C = [
 q("Bir öğrenci bir akşam Ay'ı Dolunay evresinde gözlemliyor. Yaklaşık 3 hafta sonra aynı gözlemi yaptığında Ay'ı hangi evrede görür?", "İlk Dördün", ["Son Dördün", "Yeni Ay", "Dolunay"], "Dolunay → (1 hafta) Son Dördün → (2 hafta) Yeni Ay → (3 hafta) İlk Dördün."),
 q("Ay'ın evrelerini sınıfta model ile göstermek isteyen bir öğrenci el fenerini, bir topu ve kendi başını kullanıyor. Bu modelde sırasıyla hangi gök cisimleri temsil edilir?", "El feneri: Güneş, top: Ay, baş: Dünya", ["El feneri: Ay, top: Güneş, baş: Dünya", "El feneri: Dünya, top: Ay, baş: Güneş", "El feneri: Güneş, top: Dünya, baş: Ay"], "Işık kaynağı Güneş'i, top Ay'ı, gözlemcinin başı Dünya'yı temsil eder."),
 q("Bir model çalışmasında Güneş için 1 m çapında bir top kullanılıyor. Dünya için en uygun model hangisidir?", "1 cm'den küçük bir boncuk", ["1 m'lik ikinci bir top", "Bir futbol topu", "Bir karpuz"], "Güneş'in çapı Dünya'nınkinin yaklaşık 109 katıdır; 1 m'lik Güneş için Dünya yaklaşık 1 cm olur."),
]

K3_K += [
 q("Ay'ın ana evreleri hangi seçenekte doğru sırayla verilmiştir?", "Yeni Ay → İlk Dördün → Dolunay → Son Dördün", ["Dolunay → Yeni Ay → İlk Dördün → Son Dördün", "İlk Dördün → Son Dördün → Yeni Ay → Dolunay", "Yeni Ay → Dolunay → Son Dördün → İlk Dördün"], "Ana evreler Yeni Ay'dan başlayarak bu sırayla gelir."),
 q("Ay'ın yarısının aydınlık göründüğü evreler hangileridir?", "İlk Dördün ve Son Dördün", ["Yeni Ay ve Dolunay", "Hilal ve Dolunay", "Yalnızca Dolunay"], "Dördün evrelerinde Ay'ın yarısı aydınlık görünür."),
 q("Üç gök cisminden en büyüğü hangisidir?", "Güneş", ["Dünya", "Ay", "Üçü eşittir"], "Büyüklük sırası Güneş > Dünya > Ay'dır."),
]
K3_Z += [
 q("Dolunaydan yaklaşık 1 hafta sonra Ay hangi evrede görülür?", "Son Dördün", ["İlk Dördün", "Yeni Ay", "Dolunay"], "Dolunay → (1 hafta) → Son Dördün."),
 q("Ay'ın evreleri sırasında Ay'ın gerçek şekli için hangisi doğrudur?", "Ay'ın şekli değişmez; yalnızca aydınlık kısmın görünen bölümü değişir.", ["Ay her hafta küçülüp büyür.", "Ay'ın bir kısmı Dünya'nın gölgesinde kırılır.", "Ay yalnızca dolunayda yuvarlaktır."], "Ay her zaman küre şeklindedir; değişen, Dünya'dan gördüğümüz aydınlık bölümdür."),
 q("Ay'ın evrelerinin bir döngüsü ile takvimdeki hangi süre yaklaşık olarak eşittir?", "Bir ay", ["Bir gün", "Bir hafta", "Bir yıl"], "Bir evre döngüsü yaklaşık 29,5 gündür; bu yaklaşık bir aydır."),
]
K3_C += [
 q("Bir öğrencinin gözlem defterinde 3 Mart: Dolunay, 10 Mart: Son Dördün yazıyor. Aynı ay içinde Yeni Ay hangi tarih civarında görülür?", "17 Mart", ["24 Mart", "6 Mart", "31 Mart"], "Ana evreler arasında yaklaşık 1 hafta vardır: 10 Mart Son Dördün → 17 Mart Yeni Ay."),
 q("Bir modelde Güneş'i temsil eden lamba sabit, Dünya'yı temsil eden öğrenci ortada, Ay'ı temsil eden top öğrencinin arkasında (lambanın tam karşı tarafında) duruyor. Öğrenci topu nasıl görür?", "Tamamı aydınlık (Dolunay)", ["Karanlık (Yeni Ay)", "Yarısı aydınlık (İlk Dördün)", "İnce hilal"], "Ay, Dünya'nın Güneş'e göre karşı tarafındaysa aydınlık yüzü tamamen Dünya'ya bakar: Dolunay."),
 q("Ay'ın evrelerine bakarak takvim oluşturan eski toplumlar bir “ay”ı yaklaşık kaç gün kabul etmiş olabilir?", "29 ya da 30", ["7", "24", "365"], "Bir evre döngüsü 29,5 gündür; bu yüzden ay takvimlerinde aylar 29 ya da 30 gündür."),
 q("Ay'ın büyüklüğü iki katına çıksaydı aşağıdakilerden hangisi <b>değişmezdi</b>?", "Evrelerin sırası", ["Ay'ın gökyüzünde görünen büyüklüğü", "Ay'ın kütlesi", "Dünya'dan görünen parlak alanın büyüklüğü"], "Evrelerin sırası Ay'ın dolanmasına bağlıdır; büyüklüğe bağlı değildir."),
]

K[3] = {
 'kolay': uret(K3_K + [k3_sonraki, dogru_s(S3, DS("Ay'ın evreleri"))], 15, tavan=3),
 'zor': uret(K3_Z + [k3_gun, dogru_s(S3, YS("Ay'ın evreleri"), yanlis=True), k3_sonraki], 15, tavan=3),
 'cokzor': uret(K3_C + [oncul_s(S3), oncul_s(S3, 4), k3_gun], 15, tavan=2),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([
   q("Aşağıdakilerden hangisi kendi ışığını üretir?", "Güneş", ["Ay", "Dünya", "Mars"], "Güneş bir yıldızdır; kendi ışığını üretir. Ay ve gezegenler ışığı yansıtır."),
   q("Hem kendi ekseni etrafında dönen hem de Dünya etrafında dolanan gök cismi hangisidir?", "Ay", ["Güneş", "Kutup Yıldızı", "Jüpiter"], "Ay hem kendi ekseni etrafında döner hem de Dünya etrafında dolanır."),
   q("Güneş ile Ay'ın ortak özelliği hangisidir?", "Kendi ekseni etrafında dönmeleri", ["Kendi ışıklarını üretmeleri", "Atmosferlerinin olmaması", "Dünya etrafında dolanmaları"], "İkisi de kendi ekseni etrafında döner. Işık üreten yalnızca Güneş'tir; Dünya etrafında dolanan yalnızca Ay'dır."),
   q("Gece gökyüzünde Ay'ı görebilmemizi sağlayan nedir?", "Güneş ışığının Ay'dan yansıması", ["Ay'ın kendi ışığı", "Yıldızların ışığı", "Dünya'nın ışığı"], "Ay, Güneş'ten aldığı ışığı yansıtır."),
   q("Güneş, Dünya ve Ay'dan hangisi en küçüktür?", "Ay", ["Güneş", "Dünya", "Üçü eşittir"], "Büyükten küçüğe: Güneş > Dünya > Ay."),
   q("Gökyüzünde Ay'ın tam yuvarlak ve parlak göründüğü geceye ne denir?", "Dolunay", ["Yeni Ay", "Hilal", "Tutulma"], "Ay'ın Dünya'ya bakan yüzünün tamamı aydınlık olduğunda dolunay görülür."),
   q("Gökyüzündeki cisimleri gözlemlemek için kullanılan araç hangisidir?", "Teleskop", ["Termometre", "Dinamometre", "Mikroskop"], "Teleskop uzaktaki gök cisimlerini büyütür. Mikroskop ise çok küçük cisimleri inceler."),
   q("Ay'ın yüzeyinde aşağıdakilerden hangisi bulunur?", "Kraterler", ["Okyanuslar", "Ormanlar", "Bulutlar"], "Ay'da su, bitki ve atmosfer yoktur; yüzeyinde kraterler vardır."),
   q("Güneş'ten Dünya'ya ulaşan iki şey hangisidir?", "Işık ve ısı", ["Su ve hava", "Ses ve rüzgâr", "Toprak ve taş"], "Güneş enerjisi Dünya'ya ışık ve ısı olarak ulaşır."),
   q("Güneş ışığı olmasaydı aşağıdakilerden hangisini göremezdik?", "Ay'ı", ["Güneş'i", "Kutup Yıldızı'nı", "Yanan bir ampulü"], "Ay ışık kaynağı değildir; Güneş ışığı olmasa göremezdik. Yıldızlar ve ampul kendi ışığını üretir."),
   q("Ay'ın evreleri kaç günde bir tekrarlanır?", "Yaklaşık 29,5 günde", ["Her gün", "Her hafta", "Her yıl"], "Bir evre döngüsü yaklaşık 29,5 gündür."),
   q("Ay'da neden yaşam yoktur? Aşağıdakilerden hangisi bunun nedenlerinden biridir?", "Solunacak havanın (atmosferin) olmaması", ["Ay'ın yuvarlak olması", "Ay'ın Güneş'e çok yakın olması", "Ay'ın kendi ışığının olması"], "Atmosfer olmadığı için soluyacak hava, sıvı su ve uygun sıcaklık yoktur."),
   q("Güneş'e bakmanın güvenli yolu hangisidir?", "Hiçbir zaman doğrudan bakmamak, uzmanların özel araçlarla çektiği görüntüleri izlemek", ["Güneş gözlüğüyle uzun süre bakmak", "Dürbünle bakmak", "Öğle saatinde çıplak gözle bakmak"], "Güneş'e doğrudan bakmak, güneş gözlüğüyle bile, gözde kalıcı hasar yapabilir."),
   q("Ay'ı kendi ışığı olmayan bir gök cismi olarak tanımlayan özellik hangisidir?", "Güneş ışığını yansıtması", ["Kraterlerinin olması", "Dünya'dan küçük olması", "Atmosferinin olmaması"], "Işığını yansıtma yoluyla veren cisimler ışık kaynağı değildir."),
   q("Bir yıl boyunca gözlem yapan bir öğrenci kaç kez Dolunay görebilir?", "12 ya da 13", ["1", "4", "52"], "Bir evre döngüsü yaklaşık 29,5 gündür; 365 günde yaklaşık 12 ya da 13 dolunay olur."),
   dogru_s(SU, DS("Güneş ve Ay")),
   oncul_s(SU),
  ], 20, tavan=3),
 'zor': uret([
   q("Güneş ile Ay'ı karşılaştıran hangi ifade doğrudur?", "Güneş ışık kaynağıdır, Ay ise ışığı yansıtır.", ["İkisi de ışık kaynağıdır.", "Ay ışık kaynağıdır, Güneş yansıtır.", "İkisi de ışığı yansıtır."], "Güneş kendi ışığını üretir; Ay yalnızca yansıtır."),
   q("Evre döngüsü (29,5 gün) ile Ay'ın Dünya etrafındaki dolanma süresi (27,3 gün) arasındaki farkın nedeni hangisidir?", "Bu sürede Dünya'nın da Güneş etrafında yol alması", ["Ay'ın yavaşlaması", "Ay'ın kendi ışığının değişmesi", "Güneş'in Ay'ın etrafında dolanması"], "Ay dolanırken Dünya da Güneş etrafında ilerler; aynı evreyi görmek için Ay'ın biraz daha yol alması gerekir."),
   q("Güneş'in ve Ay'ın gökyüzünde yaklaşık aynı büyüklükte görünmesinin nedeni hangisidir?", "Güneş Ay'dan çok büyük ama çok daha uzaktadır.", ["Güneş ile Ay gerçekte aynı büyüklüktedir.", "Ay Güneş'ten büyüktür.", "İkisi de Dünya'ya aynı uzaklıktadır."], "Güneş Ay'dan yaklaşık 400 kat büyük ve yaklaşık 400 kat daha uzaktır; bu yüzden benzer büyüklükte görünürler."),
   q("Dünya'da bir yer gece iken Ay'ı görmemiz ama Güneş'i görmememiz nasıl açıklanır?", "Dünya'nın o yüzü Güneş'e dönük değildir; Ay ise Güneş ışığını yansıtarak görünür.", ["Güneş gece söner.", "Ay gece Güneş'in önüne geçer.", "Ay kendi ışığını gece üretir."], "Gece, Dünya'nın Güneş'e dönük olmayan yüzündedir. Ay Güneş ışığını yansıttığı için görülebilir."),
   q("Bir astronot Ay'da bir tüy ile çekici aynı anda bırakıyor. Hangisi doğrudur?", "İkisi aynı anda yere düşer.", ["Önce çekiç düşer.", "Tüy havada asılı kalır.", "Önce tüy düşer."], "Ay'da hava (atmosfer) olmadığı için hava direnci yoktur; tüy ve çekiç aynı anda düşer."),
   q("Ay'ın yüzeyini yakından incelemek için gönderilen araçlarla ilgili hangisi doğrudur?", "Yapay uydu ve uzay araçları insan yapımıdır.", ["Ay da bir yapay uydudur.", "Yapay uydular kendi ışığını üreten yıldızlardır.", "Uzay araçları Ay'da ses dalgalarıyla haberleşir."], "Ay doğal uydudur; yapay uydu ve uzay araçlarını insanlar üretir."),
   q("Dünya'dan bakıldığında Ay'ın Yeni Ay evresinde görünmemesinin nedeni hangisidir?", "Ay'ın Güneş ile Dünya arasında olması ve aydınlık yüzünün Güneş'e dönük olması", ["Ay'ın o gün Güneş'in arkasına geçmesi", "Ay'ın ışığını kapatması", "Bulutların her zaman Ay'ı kapatması"], "Yeni Ay'da Ay, Güneş ile Dünya arasındadır; aydınlık yarısı Güneş'e, karanlık yarısı Dünya'ya bakar."),
   q("Dolunay evresinde Güneş, Dünya ve Ay'ın konumu nasıldır?", "Dünya, Güneş ile Ay'ın arasındadır.", ["Ay, Güneş ile Dünya'nın arasındadır.", "Güneş, Dünya ile Ay'ın arasındadır.", "Üçü dik açı oluşturur."], "Dolunayda Ay, Dünya'nın Güneş'e göre arka tarafındadır; aydınlık yüzünün tamamı Dünya'ya bakar."),
   q("Gökyüzünde Ay'ın gün gün görünümü “ince hilal → yarım → dolgun” biçiminde değişiyor. Bu sırada Ay hangi evreye doğru ilerlemektedir?", "Dolunaya", ["Yeni Ay'a", "Son Dördün'e", "Hiçbir evreye"], "Aydınlık kısım büyüyorsa Ay Yeni Ay'dan Dolunay'a doğru ilerler."),
   q("Güneş'in kendi ekseni etrafında dönme süresi (25-27 gün) ile Ay'ın dönme süresi (27,3 gün) karşılaştırıldığında hangisi söylenebilir?", "İki süre birbirine yakındır; ikisi de yaklaşık bir ay sürer.", ["Güneş 1 günde, Ay 1 yılda döner.", "Yalnızca Ay kendi ekseni etrafında döner.", "Yalnızca Güneş kendi ekseni etrafında döner."], "İkisi de kendi ekseni etrafında döner ve süreleri yaklaşık bir aydır."),
   q("Dünya'da gün ışığının olmasını sağlayan, Ay'da ise sıcaklığın gündüz 120 °C'ye çıkmasına neden olan ortak etken hangisidir?", "Güneş'ten gelen ışık ve ısı", ["Ay'ın kraterleri", "Dünya'nın atmosferi", "Ay'ın dolanma hareketi"], "Güneş hem Dünya'yı hem Ay'ı aydınlatır ve ısıtır."),
   q("Bir öğrenci “Ay'ı gece görürüz, gündüz asla göremeyiz.” diyor. Bu düşünceyle ilgili hangisi doğrudur?", "Yanlıştır; Ay bazı evrelerde gündüz de gökyüzünde görülebilir.", ["Doğrudur; Ay gündüz söner.", "Doğrudur; Ay gündüz Dünya'nın arkasına geçer.", "Yanlıştır; Ay yalnızca gündüz görülür."], "Ay gökyüzünde olduğu sürece Güneş ışığını yansıtır; özellikle dördün evrelerinde gündüz de görülebilir."),
   dogru_s(SU, YS("Güneş ve Ay"), yanlis=True),
   oncul_s(SU, 4),
   k3_gun,
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci “Ay'ın evreleri, Dünya'nın gölgesinin Ay'ın üzerine düşmesiyle oluşur.” diyor. Bu düşüncenin yanlış olduğunu gösteren gözlem hangisidir?", "Dolunayda Dünya, Güneş ile Ay arasında olduğu hâlde Ay'ın tamamı aydınlık görünür.", ["Ay'da kraterler vardır.", "Ay'ın atmosferi yoktur.", "Ay, Dünya'dan küçüktür."], "Evreler gölgeden değil, Ay'ın aydınlık yarısını farklı açılardan görmemizden oluşur."),
   q("Ay'da olan bir astronot Dünya'yı gökyüzünde izliyor. Dünya'nın Ay'dan bakıldığında da evreler gösterdiği bilinmektedir. Bunun nedeni hangisidir?", "Dünya da Güneş ışığını yansıtır ve aydınlık yüzünün farklı kısımları görülür.", ["Dünya kendi ışığını üretir.", "Ay'ın gölgesi Dünya'ya düşer.", "Dünya'nın atmosferi ışığı söndürür."], "Dünya da ışığı yansıtan bir gök cismidir; Ay'dan bakıldığında aydınlık kısmı değişir."),
   q("Ay'da Dünya'dan bakıldığında Dolunay görüldüğü bir anda, Ay'daki bir astronot Dünya'yı hangi evrede görür?", "“Yeni Dünya” (karanlık)", ["“Dolu Dünya” (tamamı aydınlık)", "İlk dördün", "Son dördün"], "Dolunayda Dünya, Güneş ile Ay arasındadır; Dünya'nın Ay'a bakan yüzü Güneş'e dönük değildir, bu yüzden karanlık görünür."),
   q("Aşağıdaki gözlemlerden hangisi Ay'ın Dünya etrafında dolandığının kanıtıdır?", "Ay'ın gökyüzündeki konumunun ve görünüşünün günden güne değişmesi", ["Ay'da kraterlerin bulunması", "Ay'ın ışığını Güneş'ten alması", "Ay'da ses iletilmemesi"], "Evrelerin ve konumun düzenli değişmesi Ay'ın Dünya etrafında dolandığını gösterir."),
   q("Bir öğrenci 1 Ocak'ta Dolunayı görmüştür. Yaklaşık olarak bir sonraki Dolunay hangi tarihte görülür?", "30 Ocak civarında", ["8 Ocak", "15 Ocak", "1 Mart"], "Bir evre döngüsü yaklaşık 29,5 gün sürer; 1 + 29,5 ≈ 30 Ocak."),
   q("Güneş'in ışığı Dünya'ya 8 dakikada, Ay'dan yansıyan ışık ise yaklaşık 1 saniyede ulaşır. Bu bilgiden hangi sonuç çıkarılır?", "Ay, Dünya'ya Güneş'ten çok daha yakındır.", ["Ay, Güneş'ten daha büyüktür.", "Ay'ın ışığı Güneş'inkinden daha güçlüdür.", "Ay ışık kaynağıdır."], "Işığın daha kısa sürede gelmesi uzaklığın daha az olduğunu gösterir."),
   q("Gök cisimleri hakkında bir öğrencinin yaptığı sınıflandırma hangisinde doğrudur?", "Işık kaynağı: Güneş, yıldızlar · Işığı yansıtan: Ay, gezegenler", ["Işık kaynağı: Güneş, Ay · Işığı yansıtan: yıldızlar", "Işık kaynağı: Ay, gezegenler · Işığı yansıtan: Güneş", "Işık kaynağı: Dünya · Işığı yansıtan: Güneş"], "Yıldızlar (Güneş dahil) ışık üretir; Ay ve gezegenler Güneş ışığını yansıtır."),
   q("“Ay Dünya'ya hep aynı yüzünü gösterir.” bilgisi ile “Ay kendi ekseni etrafında döner.” bilgisi birbiriyle çelişir mi?", "Çelişmez; dönme ve dolanma süreleri eşit olduğu için Ay döndüğü hâlde aynı yüzü görülür.", ["Çelişir; Ay dönmüyor olmalıdır.", "Çelişir; Ay'ın iki yüzü aynıdır.", "Çelişmez; Ay yalnızca gece döner."], "Bir tur dolanırken bir tur döndüğü için Dünya'ya bakan yüzü değişmez."),
   q("Bir sınıf Ay modeli kuruyor: Lamba sabit, top bir öğrencinin elinde, öğrenci kendi etrafında dönüyor. Öğrenci lambaya bakarken top lamba ile öğrencinin arasında ise öğrenci topu nasıl görür?", "Karanlık (Yeni Ay)", ["Tamamen aydınlık (Dolunay)", "Sağ yarısı aydınlık", "Sol yarısı aydınlık"], "Top (Ay), lamba (Güneş) ile öğrenci (Dünya) arasında ise aydınlık yüz lambaya bakar; öğrenci karanlık yüzü görür."),
   q("Işığın saniyede yaklaşık 300 000 km yol aldığı ve Güneş ışığının Dünya'ya yaklaşık 500 saniyede ulaştığı biliniyor. Buna göre Güneş ile Dünya arasındaki uzaklık yaklaşık kaç km'dir?", "150 milyon km", ["15 milyon km", "1,5 milyar km", "300 bin km"], "300 000 × 500 = 150 000 000 km, yani yaklaşık 150 milyon km."),
   q("Ay'da bir astronot Güneş'in gökyüzünde doğup batmasını izlemek istiyor. Ay'da bir “gün” (bir gündoğumundan ötekine) yaklaşık ne kadar sürer?", "Yaklaşık 1 ay", ["24 saat", "1 saat", "1 yıl"], "Ay kendi ekseni etrafında yaklaşık 27-29 günde döndüğü için Ay'da gün-gece döngüsü yaklaşık bir ay sürer."),
   q("Dünya'dan bakan bir gözlemci akşam batı ufkunda ince bir hilal görüyor; birkaç gün sonra hilalin kalınlaştığını fark ediyor. Bu gözlem dizisinin bir sonraki ana evresi hangisidir?", "İlk Dördün", ["Son Dördün", "Yeni Ay", "Dolunay"], "Yeni Ay'dan sonra büyüyen hilal görülür; ardından gelen ilk ana evre İlk Dördün'dür."),
   oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
