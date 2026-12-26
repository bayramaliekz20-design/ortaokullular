# 6. sınıf Fen Bilimleri · 1. ünite: Güneş Sistemi ve Tutulmalar
K = {}
GEZ = ["Merkür", "Venüs", "Dünya", "Mars", "Jüpiter", "Satürn", "Uranüs", "Neptün"]
SIRA = {1: "birinci", 2: "ikinci", 3: "üçüncü", 4: "dördüncü", 5: "beşinci", 6: "altıncı", 7: "yedinci", 8: "sekizinci"}

# ---------------- K1 Güneş sistemi ----------------
def sira_s(R):
    n = R.randint(1, 8); KUL.add(('sira', n)) if ('sira', n) not in KUL else (_ for _ in ()).throw(Atla)
    return q(f"Güneş'e uzaklık sırasına göre {SIRA[n]} gezegen hangisidir?", GEZ[n - 1], sec(R, GEZ[n - 1], [g for g in GEZ if g != GEZ[n - 1]]), f"Sıra: {', '.join(GEZ)}.")
def kacinci_s(R):
    n = R.randint(1, 8)
    if ('kac', n) in KUL: raise Atla
    KUL.add(('kac', n))
    return q(f"{GEZ[n - 1]}, Güneş'e uzaklık sırasına göre kaçıncı gezegendir?", f"{n}.", sec(R, f"{n}.", [f"{i}." for i in range(1, 9) if i != n]), f"Sıra: {', '.join(f'{i}. {g}' for i, g in enumerate(GEZ, 1))}.")
def arada_s(R):
    a = R.randint(0, 5); b = R.randint(a + 2, 7)
    if ('ara', a, b) in KUL: raise Atla
    KUL.add(('ara', a, b)); ara = GEZ[a + 1:b]; x = R.choice(ara)
    return q(f"Aşağıdaki gezegenlerden hangisi {GEZ[a]} ile {GEZ[b]} arasında yer alır?", x, sec(R, x, [g for g in GEZ if g not in ara and g not in (GEZ[a], GEZ[b])]), f"{GEZ[a]} ile {GEZ[b]} arasındaki gezegenler: {', '.join(ara)}.")
OZ = [("Merkür", "Güneş'e en yakın ve en küçük gezegendir; uydusu yoktur."), ("Venüs", "Yüzey sıcaklığı en yüksek gezegendir; kendi ekseni etrafında diğerlerine göre ters yönde döner."),
      ("Dünya", "Üzerinde canlı yaşamı bilinen tek gezegendir; yüzeyinin büyük kısmı sularla kaplıdır."), ("Mars", "Yüzeyindeki demir oksit nedeniyle kızıl gezegen olarak bilinir."),
      ("Jüpiter", "Güneş sisteminin en büyük gezegenidir; Büyük Kırmızı Leke adı verilen dev bir fırtınası vardır."), ("Satürn", "Çevresindeki belirgin halkalarıyla tanınır; yoğunluğu sudan küçüktür."),
      ("Uranüs", "Dönme ekseni yan yatmış gibi eğiktir; mavi-yeşil renklidir."), ("Neptün", "Güneş'e en uzak gezegendir; çok güçlü rüzgârları vardır.")]
F1 = [("Yıldız", "Kendi ısı ve ışığını üreten gök cismi"), ("Gezegen", "Bir yıldızın çevresinde dolanan, kendi ışığı olmayan büyük gök cismi"),
      ("Uydu", "Bir gezegenin çevresinde dolanan gök cismi"), ("Yörünge", "Bir gök cisminin başka bir gök cismi çevresinde dolanırken izlediği yol"),
      ("Asteroit kuşağı", "Mars ile Jüpiter arasında bulunan, irili ufaklı kaya parçalarının oluşturduğu bölge"), ("Meteor", "Atmosfere girip sürtünme ile ısınarak ışık saçan gök taşı (halk arasında akan yıldız)"),
      ("Meteorit", "Atmosferde tamamen yanmadan yeryüzüne düşen gök taşı"), ("Kuyruklu yıldız", "Buz, toz ve gazdan oluşan; Güneş'e yaklaştıkça parlak bir kuyruk oluşturan gök cismi")]
G1 = {"iç (karasal) gezegen": ["Merkür", "Venüs", "Dünya", "Mars"], "dış (gazsı) gezegen": ["Jüpiter", "Satürn", "Uranüs", "Neptün"]}
S1 = [("Güneş sistemindeki tek yıldız Güneş'tir.", True, ""), ("Gezegenler kendi ışıklarını üretir.", False, "Güneş'ten aldıkları ışığı yansıtırlar"),
      ("İç gezegenler kayaçlardan oluşur.", True, ""), ("Dış gezegenlerin hepsinin halkası vardır.", True, ""), ("Merkür'ün uydusu yoktur.", True, ""),
      ("Asteroit kuşağı Dünya ile Mars arasındadır.", False, "Mars ile Jüpiter arasındadır"), ("Ay, Dünya'nın doğal uydusudur.", True, ""),
      ("Güneş'e en yakın gezegen Venüs'tür.", False, "Merkür'dür"), ("Gezegenler Güneş'in çevresinde yörüngelerde dolanır.", True, ""),
      ("Jüpiter bir iç gezegendir.", False, "dış gezegendir"), ("Dış gezegenler iç gezegenlerden genellikle daha büyüktür.", True, ""),
      ("Meteorlar atmosferde sürtünme ile ısınıp ışık saçar.", True, ""), ("Yıldızlar Güneş sistemindeki gezegenlerin uydularıdır.", False, "yıldızlar kendi ışığını üretir")]
K1_K = L([("Güneş sisteminin merkezinde ne bulunur?", "Güneş", ["Dünya", "Ay", "Jüpiter"], "Gezegenler Güneş'in çevresinde dolanır."),
          ("Güneş sisteminde kaç gezegen vardır?", "8", ["9", "7", "10"], "Merkür'den Neptün'e 8 gezegen."),
          ("“Kızıl gezegen” olarak bilinen gezegen hangisidir?", "Mars", ["Venüs", "Jüpiter", "Merkür"], "Yüzeyindeki demir oksit kızıl renk verir.")])
K1_Z = L([("Dış gezegenlerin ortak özelliği hangisidir?", "Büyük kısmı gazlardan oluşur ve halkaları vardır.", ["Kayaçlardan oluşurlar.", "Uyduları yoktur.", "Güneş'e en yakın gezegenlerdir."], "Jüpiter, Satürn, Uranüs ve Neptün gazsı yapıdadır."),
          ("Bir gezegenin Güneş'e uzaklığı arttıkça Güneş çevresindeki bir turu (yılı) için ne söylenebilir?", "Genellikle uzar.", ["Kısalır.", "Değişmez.", "Sıfır olur."], "Yörünge büyüdükçe dolanma süresi uzar; Neptün'ün bir yılı yaklaşık 165 Dünya yılıdır.")])
K1_C = L([("Gece gökyüzünde gözlenen bir gök cisminin yıldız mı gezegen mi olduğunu ayırt etmede hangisi en belirleyicidir?", "Kendi ışığını üretip üretmemesi", ["Parlaklığı", "Rengi", "Büyüklüğü"], "Yıldızlar ışık üretir; gezegenler yansıtır."),
          ("Venüs Güneş'e Merkür'den daha uzak olduğu hâlde neden daha sıcaktır?", "Kalın ve yoğun atmosferi ısıyı tutar.", ["Güneş'e daha yakındır.", "Kendi ışığını üretir.", "Uyduları onu ısıtır."], "Venüs'ün karbondioksitçe zengin atmosferi sera etkisi yaratır.")])
K[1] = {
 'kolay': uret(K1_K + [sira_s, tn(OZ, "“{t}”<br>Bu özellik hangi gezegene aittir?", 'oz1'), tanim_s(F1, bol=(0, 5)), gh(G1, "Aşağıdakilerden hangisi bir {g}dir?".replace("{g}dir", "{g} örneğidir"))], 15, tavan=4),
 'zor': uret(K1_Z + [kacinci_s, kv(OZ, "{k} için hangisi doğrudur?", 'oz2'), kavram_s(F1), dogru_s(S1, DS("Güneş sistemi")), arada_s], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), dogru_s(S1, YS("Güneş sistemi"), yanlis=True), arada_s, tanim_s(F1, "“{t}” Bu tanım hangi gök cismine ya da kavrama aittir?", bol=(5, None))], 15, tavan=4),
}

# ---------------- K2 Tutulmalar ----------------
G2 = {"Güneş tutulması": ["Ay, Dünya ile Güneş arasına girer.", "Yeni Ay evresinde gerçekleşir.", "Gündüz gözlenir.", "Çıplak gözle bakılması gözlere zarar verir.", "Ay'ın gölgesi Dünya'ya düşer.", "Dünya'nın dar bir bölgesinden gözlenebilir."],
      "Ay tutulması": ["Dünya, Güneş ile Ay arasına girer.", "Dolunay evresinde gerçekleşir.", "Gece gözlenir.", "Çıplak gözle güvenle izlenebilir.", "Dünya'nın gölgesi Ay'a düşer.", "Ay'ı gören her yerden gözlenebilir.", "Ay kızıl-bakır renginde görünebilir."]}
F2 = [("Güneş tutulması", "Ay'ın, Dünya ile Güneş arasına girerek Güneş'i örtmesi olayı"), ("Ay tutulması", "Dünya'nın, Güneş ile Ay arasına girerek Ay'ın Dünya'nın gölgesinde kalması olayı"),
      ("Tam gölge", "Işık kaynağından hiç ışık almayan karanlık bölge"), ("Yarı gölge", "Işık kaynağının yalnızca bir kısmından ışık alan bölge"),
      ("Tam Güneş tutulması", "Güneş'in tamamının Ay tarafından örtüldüğü tutulma"), ("Parçalı tutulma", "Gök cisminin yalnızca bir kısmının örtüldüğü tutulma"),
      ("Dolunay", "Ay'ın Dünya'dan bakıldığında tamamen aydınlık göründüğü evre"), ("Yeni Ay", "Ay'ın Dünya'dan bakıldığında hiç görünmediği evre")]
S2 = [("Güneş tutulması Yeni Ay evresinde olur.", True, ""), ("Ay tutulması Dolunay evresinde olur.", True, ""), ("Her Dolunay'da Ay tutulması olur.", False, "Ay'ın yörüngesi eğik olduğu için her ay olmaz"),
      ("Güneş tutulmasını çıplak gözle izlemek güvenlidir.", False, "özel gözlük gerekir"), ("Tutulmalar ışığın doğrusal yayılması ile açıklanır.", True, ""),
      ("Ay tutulması gündüz gözlenir.", False, "gece gözlenir"), ("Ay tutulmasında Dünya'nın gölgesi Ay'ın üzerine düşer.", True, ""),
      ("Güneş tutulması sırasında Dünya, Güneş ile Ay arasındadır.", False, "Ay, Dünya ile Güneş arasındadır"), ("Tam gölge bölgesindeki gözlemci tam tutulma görür.", True, ""),
      ("Güneş tutulması Ay tutulmasından daha geniş bir bölgeden izlenir.", False, "Ay tutulması daha geniş bölgeden izlenir"), ("Tutulmalar için Güneş, Dünya ve Ay'ın aynı doğrultuda olması gerekir.", True, ""),
      ("Yarı gölgedeki gözlemci parçalı tutulma görür.", True, "")]
K2_K = L([("Güneş tutulmasında hangi gök cismi ortada bulunur?", "Ay", ["Dünya", "Güneş", "Mars"], "Sıralama: Güneş – Ay – Dünya."),
          ("Ay tutulmasında hangi gök cismi ortada bulunur?", "Dünya", ["Ay", "Güneş", "Venüs"], "Sıralama: Güneş – Dünya – Ay."),
          ("Tutulmaların oluşmasını sağlayan ışık özelliği hangisidir?", "Işığın doğrusal yayılması", ["Işığın renklere ayrılması", "Işığın ses çıkarması", "Işığın ısınması"], "Önüne cisim gelen ışık doğrusal yayıldığı için gölge oluşur."),
          ("Güneş tutulması günün hangi zamanında gözlenebilir?", "Gündüz", ["Gece", "Yalnızca gece yarısı", "Yalnızca kışın"], "Güneş'in gökyüzünde olması gerekir.")])
K2_Z = L([("Güneş tutulmasını izlemek için hangisi kullanılmalıdır?", "Özel tutulma gözlüğü", ["Normal güneş gözlüğü", "Dürbün", "Renkli cam"], "Normal gözlük ve dürbün gözlere kalıcı zarar verebilir."),
          ("Ay her ay Dünya çevresindeki turunu tamamladığı hâlde neden her ay tutulma olmaz?", "Ay'ın yörüngesi Dünya'nın yörüngesine göre biraz eğiktir.", ["Ay çok yavaş döner.", "Güneş her ay yer değiştirir.", "Dünya'nın gölgesi yoktur."], "Üç gök cismi her ay aynı doğrultuya gelmez.")])
K2_C = L([("Türkiye'de Güneş tutulmasını görebilen bir öğrencinin arkadaşı başka bir kıtada aynı anda tutulmayı göremiyor. Bunun nedeni nedir?", "Ay'ın gölgesi Dünya'nın yalnızca küçük bir bölgesine düşer.", ["Tutulma yalnızca Türkiye'de olur.", "Arkadaşında gece olduğu için Güneş tutulması daha iyi görülür.", "Dünya'nın gölgesi Ay'ı örtmüştür."], "Ay küçük olduğundan gölgesi dar bir alanı kaplar."),
          ("Ay tutulması sırasında Ay'ın tamamen kaybolmayıp kızıl renkte görünmesinin nedeni nedir?", "Dünya atmosferinden kırılarak geçen kırmızı ışığın Ay'a ulaşması", ["Ay'ın kendi ışığını üretmesi", "Güneş'in kızarması", "Ay'ın yüzeyinin kırmızıya boyanması"], "Atmosfer mavi ışığı saçar, kırmızı ışık Ay'a ulaşır."),
          ("Ay'ın Güneş'ten yaklaşık 400 kat küçük olmasına rağmen Güneş'i tamamen örtebilmesinin nedeni nedir?", "Ay'ın Dünya'ya Güneş'ten yaklaşık 400 kat daha yakın olması", ["Ay'ın Güneş'ten daha parlak olması", "Güneş'in tutulma sırasında küçülmesi", "Ay'ın kendi ışığını kapatması"], "Yakın olan küçük cisim uzaktaki büyük cismi örtebilir; ikisi gökyüzünde yaklaşık aynı büyüklükte görünür."),
          ("Bir gözlemci Güneş tutulması sırasında Ay'ın yarı gölgesinde bulunuyorsa ne gözler?", "Parçalı Güneş tutulması", ["Tam Güneş tutulması", "Ay tutulması", "Hiçbir şey göremez, gece olur."], "Yarı gölgeye Güneş'in bir kısmından ışık gelir.")])
K[2] = {
 'kolay': uret(K2_K + [gs(G2, "“{x}” ifadesi hangi tutulma için söylenebilir?", ekstra=["Her iki tutulma için de", "Hiçbir tutulma için"]), tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Tutulmalar"))], 15, tavan=4),
 'zor': uret(K2_Z + [gh(G2, "Aşağıdakilerden hangisi {g} için söylenebilir?"), kavram_s(F2), dogru_s(S2, YS("Tutulmalar"), yanlis=True), tanim_s(F2, bol=(4, None))], 15, tavan=4),
 'cokzor': uret(K2_C + [gh(G2, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Güneş sistemindeki en büyük gezegen hangisidir?", "Jüpiter", ["Satürn", "Dünya", "Neptün"], "Jüpiter en büyük gezegendir."),
                  ("Ay tutulması hangi Ay evresinde olur?", "Dolunay", ["Yeni Ay", "İlk dördün", "Son dördün"], "Dünya ortadayken Ay tam aydınlık yüzünü bize döner."),
                  ("Belirgin halkalarıyla tanınan gezegen hangisidir?", "Satürn", ["Mars", "Merkür", "Venüs"], "Satürn'ün halkaları buz ve kaya parçalarındandır.")]) +
               [sira_s, kacinci_s, tn(OZ, "“{t}”<br>Hangi gezegen bu özelliği taşır?", 'ozU'), gs(G2, "“{x}” hangi tutulmanın özelliğidir?", 'gsU', ekstra=["Her iki tutulma için de", "Hiçbir tutulma için"]), gs(G1, "{x} hangi gezegen grubundadır?", 'gsU1', ekstra=["cüce gezegen", "uydu"])], 20, tavan=4),
 'zor': uret(L([("Güneş tutulması sırasında Ay'ın gölgesinin tam gölge bölgesinde bulunan gözlemci ne görür?", "Tam Güneş tutulması", ["Parçalı Güneş tutulması", "Ay tutulması", "Hiçbir değişiklik"], "Tam gölgeye Güneş'ten hiç ışık gelmez."),
                ("Hangi gezegen iç gezegenlerden biri değildir?", "Jüpiter", ["Mars", "Venüs", "Merkür"], "Jüpiter dış gezegendir.")]) +
             [arada_s, kv(OZ, "Aşağıdakilerden hangisi {k} gezegeni için doğrudur?", 'ozU2'), gh(G2, "Hangisi {g} olayının bir özelliğidir?", ad='ghU'), oncul_s(SU, 3, "Güneş sistemi ve tutulmalarla ilgili verilenlerden hangileri doğrudur?"), tn(F1 + F2, "“{t}” Bu açıklama hangi kavramı tanımlar?", 'tnU')], 20, tavan=4),
 'cokzor': uret(L([("Bir öğrenci “Güneş tutulması gece, Ay tutulması gündüz olur.” diyor. Bu ifadeyi düzeltmek için ne söylenmelidir?", "Güneş tutulması gündüz, Ay tutulması gece gözlenir.", ["İkisi de gece gözlenir.", "İkisi de gündüz gözlenir.", "İfade doğrudur."], "Güneş'in görünmesi için gündüz, Ay'ın görünmesi için gece olmalıdır."),
                  ("Asteroit kuşağı Güneş sisteminin hangi iki gezegeni arasında bir sınır gibidir?", "Mars ile Jüpiter (iç ve dış gezegenler arasında)", ["Dünya ile Mars", "Jüpiter ile Satürn", "Uranüs ile Neptün"], "İç ve dış gezegenleri ayırır.")]) +
               [oncul_s(SU, 4, "Aşağıdaki ifadelerden hangileri doğrudur?"), oncul_s(SU, 3, "Verilen bilgilerden hangileri doğrudur?"), gh(G2, "Aşağıdakilerden hangisi {g} için doğru değildir?", degil=True, ad='ghUd'), kv(F1 + F2, "{k} için hangi açıklama doğrudur?", 'kvU'), arada_s, dogru_s(SU, YS("Güneş sistemi ve tutulmalar"), yanlis=True)], 20, tavan=4),
}
