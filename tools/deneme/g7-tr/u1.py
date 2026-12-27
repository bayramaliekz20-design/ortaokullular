# 7. sınıf Türkçe · 1. ünite: Hayat Boyu Gelişim
# K1 Fiiller ve anlam özellikleri · K2 Haber (bildirme) kipleri
K = {}

# ---------------- K1 Fiillerin anlam özellikleri ----------------
FA = [("Annem perdeleri <b>yıkadı</b>.", "İş fiili"), ("Kardeşim bardağı <b>kırdı</b>.", "İş fiili"), ("Babam bahçe kapısını <b>boyadı</b>.", "İş fiili"),
      ("Öğretmen tahtayı <b>sildi</b>.", "İş fiili"), ("Dedem odun <b>kesti</b>.", "İş fiili"), ("Ayşe mektubu <b>yazdı</b>.", "İş fiili"), ("Çocuklar oyuncakları <b>topladı</b>.", "İş fiili"),
      ("Bahçıvan fidanları <b>dikti</b>.", "İş fiili"), ("Ali kitabı bir günde <b>okudu</b>.", "İş fiili"),
      ("Bebek beşiğinde mışıl mışıl <b>uyuyor</b>.", "Durum fiili"), ("Çocuklar parkta neşeyle <b>koştu</b>.", "Durum fiili"), ("Dedem bütün gün bahçede <b>oturdu</b>.", "Durum fiili"),
      ("Bu fıkraya herkes çok <b>güldü</b>.", "Durum fiili"), ("Kardeşim filmin sonunda <b>ağladı</b>.", "Durum fiili"), ("Misafirler akşam erkenden <b>gitti</b>.", "Durum fiili"),
      ("Otobüsü durakta yarım saat <b>bekledik</b>.", "Durum fiili"), ("Kedi kanepenin üstünde <b>yatıyor</b>.", "Durum fiili"),
      ("Bahar gelince ağaçlar <b>yeşerdi</b>.", "Oluş fiili"), ("Dedemin saçları yıllar içinde <b>ağardı</b>.", "Oluş fiili"), ("Bahçedeki çiçekler sıcaktan <b>soldu</b>.", "Oluş fiili"),
      ("Demir kapı yağmurdan <b>paslandı</b>.", "Oluş fiili"), ("Ekmek iki günde <b>bayatladı</b>.", "Oluş fiili"), ("Küçük fidan birkaç yılda <b>büyüdü</b>.", "Oluş fiili"),
      ("Akşam olunca hava <b>karardı</b>.", "Oluş fiili"), ("Sonbaharda yapraklar <b>sarardı</b>.", "Oluş fiili"), ("Elmalar dalında <b>kızardı</b>.", "Oluş fiili")]
FA_K = ["İş fiili", "Durum fiili", "Oluş fiili", "Fiil değildir"]
FG = {"İş fiili": ["okumak", "yazmak", "kırmak", "boyamak", "silmek", "yıkamak", "kesmek", "toplamak", "dikmek", "taşımak", "ütülemek", "açmak"],
      "Durum fiili": ["uyumak", "gülmek", "oturmak", "ağlamak", "koşmak", "yatmak", "beklemek", "gitmek", "durmak", "yürümek", "uzanmak"],
      "Oluş fiili": ["yeşermek", "ağarmak", "solmak", "paslanmak", "büyümek", "kararmak", "sararmak", "acıkmak", "yaşlanmak", "bayatlamak", "eskimek", "olgunlaşmak"]}
FY = {"Fiil": ["koşmak", "düşünmek", "sevinmek", "okumak", "uyumak", "çalışmak", "anlatmak", "solmak"],
      "Fiil olmayan sözcük": ["yemek (sofradaki)", "kaymak (sütün üstündeki)", "çakmak (ateş yakan araç)", "ekmek (fırından alınan)", "sevgi", "bilgi", "çalışkan", "düşünce"]}
F1 = [("Fiil", "İş, oluş, hareket ya da durum bildiren sözcük"), ("İş fiili", "Bir nesneyi etkileyen, “onu” sorusuna cevap veren fiil"),
      ("Durum fiili", "Nesne almayan, öznenin içinde bulunduğu durumu bildiren fiil"), ("Oluş fiili", "Zamanla kendiliğinden gerçekleşen değişimi bildiren fiil"),
      ("Mastar", "Fiil köklerine getirilen -mak/-mek eki"), ("Yüklem", "Cümlede yargı bildiren temel öge")]
S1 = [("Fiil köklerine -mak/-mek eki getirilebilir.", True, ""), ("“Kırmak” bir iş fiilidir.", True, ""), ("“Uyumak” nesne aldığı için iş fiilidir.", False, "nesne almaz; durum fiilidir"),
      ("Oluş fiillerinde değişim zamanla kendiliğinden olur.", True, ""), ("“Sararmak” bir oluş fiilidir.", True, ""), ("“Onu güldü” denebildiği için “gülmek” iş fiilidir.", False, "“onu güldü” denemez; durum fiilidir"),
      ("“Paslanmak” bir durum fiilidir.", False, "oluş fiilidir"), ("İş fiilleri bir nesneyi etkiler.", True, ""), ("“Sevgi” bir fiildir.", False, "-mek getirilemez; isimdir"),
      ("Fiiller kip ve kişi eki alarak yüklem olur.", True, ""), ("“Koşmak” bir durum fiilidir.", True, ""), ("Oluş fiilleri nesne alır.", False, "nesne almaz")]
K1_K = L([
 ("Aşağıdakilerden hangisi bir fiildir?", "yürümek", ["yürüyüş", "yürüyen", "yürüyüşçü"], "Yürü- köküne -mek getirilmiştir; iş/hareket bildirir."),
 ("“Onu …” sorusuna cevap veren fiillere ne ad verilir?", "İş fiili", ["Durum fiili", "Oluş fiili", "Ek fiil"], "İş fiilleri bir nesneyi etkiler: onu okudu."),
 ("Hangi fiil zamanla kendiliğinden gerçekleşen bir değişimi anlatır?", "olgunlaşmak", ["silmek", "oturmak", "yazmak"], "Olgunlaşmak oluş fiilidir."),
])
K1_Z = L([
 ("“Yağmurdan sonra bahçedeki otlar hızla <b>uzadı</b>.” cümlesindeki koyu fiil hangi özelliktedir?", "Zamanla kendiliğinden gerçekleşen bir değişimi bildirir.", ["Bir nesneyi etkiler.", "Öznenin anlık durumunu bildirir.", "Fiil değildir."], "Otların uzaması kendiliğinden olan bir değişimdir; oluş fiili."),
 ("Aşağıdaki cümlelerin hangisinde fiil, nesne alabildiği hâlde nesnesiz kullanılmıştır?", "Kardeşim bütün akşam okudu.", ["Kardeşim bütün akşam uyudu.", "Kardeşim bütün akşam güldü.", "Kardeşim bütün akşam bekledi."], "“Okumak” iş fiilidir (onu okudu); cümlede nesnesi söylenmemiştir."),
 ("“Annem ekmeği <b>kesti</b>, ekmek de kısa sürede <b>bayatladı</b>.” cümlesindeki koyu fiiller sırasıyla hangisidir?", "İş – oluş", ["Durum – oluş", "Oluş – iş", "İş – durum"], "Kesmek nesneyi etkiler (iş); bayatlamak kendiliğinden olur (oluş)."),
])
K1_C = L([
 ("I. Çocuklar bahçede koştu.<br>II. Babam arabayı yıkadı.<br>III. Bahçedeki elmalar kızardı.<br>IV. Bebek ağladı.<br>Numaralı cümlelerin hangilerinde durum fiili kullanılmıştır?", "I ve IV", ["II ve III", "I ve II", "III ve IV"], "Koşmak ve ağlamak durum; yıkamak iş; kızarmak oluş fiilidir."),
 ("“Kızarmak” fiili “Utancından yüzü kızardı.” ve “Elmalar dalında kızardı.” cümlelerinde kullanılmıştır. Bu iki kullanım için hangisi söylenebilir?", "İkisinde de oluş bildirir; ikincisinde değişim zamana yayılmıştır.", ["Birincisi iş, ikincisi durum fiilidir.", "İkisi de iş fiilidir.", "İkisi de nesne almıştır."], "Kızarmak kendiliğinden oluşan bir değişimdir; nesne almaz."),
 ("Aşağıdaki sözcüklerden hangisi, sesteş olduğu için bir cümlede fiil, başka bir cümlede isim olarak kullanılabilir?", "yazmak (yazı yazmak / başa örtülen yazma)", ["koşmak", "düşünmek", "sevinmek"], "“Yazma” baş örtüsü anlamında isimdir; diğerleri yalnız fiildir."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(FA, ["“{x}” cümlesindeki koyu fiil anlam bakımından hangi türdendir?"], FA_K), grup_s(FG, "“{x}” fiili anlamına göre hangi gruptadır?", ekstra=["Fiil değildir"]),
                       tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("Fiiller"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(FA, ["“{x}” cümlesinde koyu yazılan fiilin anlam özelliği hangisidir?"], FA_K, ad='tur2'), bul_s(FA, ["Aşağıdaki cümlelerin hangisinde koyu fiil {k}dir?"], {"İş fiili": "bir iş fiili", "Durum fiili": "bir durum fiili", "Oluş fiili": "bir oluş fiili"}),
                     grup_hangi_s(FG, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), kavram_s(F1), dogru_s(S1, YS("Fiiller"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(FA, ["Aşağıdaki cümlelerin hangisinde koyu fiil {k} değildir?"], {"İş fiili": "bir iş fiili", "Durum fiili": "bir durum fiili", "Oluş fiili": "bir oluş fiili"}, degil=True, ad='buld'),
                        grup_hangi_s(FG, "Aşağıdakilerden hangisi {g} değildir?", degil=True), grup_hangi_s(FY, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Haber kipleri ----------------
KP = [("Dün akşam erkenden <b>uyudum</b>.", "Görülen geçmiş zaman"), ("Maçı televizyondan <b>izledik</b>.", "Görülen geçmiş zaman"), ("Teyzem bize kek <b>getirdi</b>.", "Görülen geçmiş zaman"),
      ("Öğretmen sınav kâğıtlarını <b>dağıttı</b>.", "Görülen geçmiş zaman"), ("Geçen yaz Kapadokya'yı <b>gezdik</b>.", "Görülen geçmiş zaman"),
      ("Komşumuz yeni bir ev <b>almış</b>.", "Öğrenilen geçmiş zaman"), ("Dedem gençliğinde köyde <b>yaşamış</b>.", "Öğrenilen geçmiş zaman"),
      ("Ali sınavdan yüz <b>almış</b>.", "Öğrenilen geçmiş zaman"), ("Gece kar <b>yağmış</b>, sabah her yer bembeyazdı.", "Öğrenilen geçmiş zaman"), ("Kardeşim okulda düşüp dizini <b>yaralamış</b>.", "Öğrenilen geçmiş zaman"),
      ("Şu anda ödevimi <b>yapıyorum</b>.", "Şimdiki zaman"), ("Annem mutfakta yemek <b>pişiriyor</b>.", "Şimdiki zaman"), ("Bak, kuşlar ağaçta <b>ötüyor</b>.", "Şimdiki zaman"),
      ("Çocuklar şu an bahçede top <b>oynuyor</b>.", "Şimdiki zaman"), ("Dışarıda yağmur <b>yağıyor</b>.", "Şimdiki zaman"),
      ("Gelecek ay dedemleri <b>ziyaret edeceğiz</b>.", "Gelecek zaman"), ("Yarın erkenden yola <b>çıkacağız</b>.", "Gelecek zaman"), ("Kardeşim önümüzdeki yıl okula <b>başlayacak</b>.", "Gelecek zaman"),
      ("Bu akşam sana yardım <b>edeceğim</b>.", "Gelecek zaman"), ("Hafta sonu müzeye <b>gideceksiniz</b>.", "Gelecek zaman"),
      ("Babam her sabah gazete <b>okur</b>.", "Geniş zaman"), ("Kuşlar kışın sıcak ülkelere <b>göç eder</b>.", "Geniş zaman"), ("Su yüz derecede <b>kaynar</b>.", "Geniş zaman"),
      ("Annem akşamları kitap <b>okur</b>.", "Geniş zaman"), ("Dedem yemekten sonra çay <b>içer</b>.", "Geniş zaman")]
KP_K = ["Görülen geçmiş zaman", "Öğrenilen geçmiş zaman", "Şimdiki zaman", "Gelecek zaman", "Geniş zaman"]
EK = {"Görülen geçmiş zaman eki": ["-dı", "-di", "-du", "-tü"], "Öğrenilen geçmiş zaman eki": ["-mış", "-miş", "-muş", "-müş"],
      "Şimdiki zaman eki": ["-yor"], "Gelecek zaman eki": ["-acak", "-ecek"], "Geniş zaman eki": ["-r", "-ar", "-er", "-ir"]}
KI = [("geldim", "1. tekil kişi (ben)"), ("geldin", "2. tekil kişi (sen)"), ("geldi", "3. tekil kişi (o)"), ("geldik", "1. çoğul kişi (biz)"), ("geldiniz", "2. çoğul kişi (siz)"),
      ("geldiler", "3. çoğul kişi (onlar)"), ("okuyorum", "1. tekil kişi (ben)"), ("okuyorsun", "2. tekil kişi (sen)"), ("okuyoruz", "1. çoğul kişi (biz)"), ("okuyorsunuz", "2. çoğul kişi (siz)"),
      ("yazacaklar", "3. çoğul kişi (onlar)"), ("gezmişsin", "2. tekil kişi (sen)"), ("görürüz", "1. çoğul kişi (biz)")]
KI_K = ["1. tekil kişi (ben)", "2. tekil kişi (sen)", "3. tekil kişi (o)", "1. çoğul kişi (biz)", "2. çoğul kişi (siz)", "3. çoğul kişi (onlar)"]
F2 = [("Kip", "Fiilin zamanını ya da dilek anlamını bildiren ek"), ("Haber kipi", "Fiilin yapıldığı zamanı bildiren kip"), ("Görülen geçmiş zaman", "Konuşanın tanık olduğu geçmişteki iş (-dı)"),
      ("Öğrenilen geçmiş zaman", "Başkasından duyulan ya da sonradan fark edilen geçmişteki iş (-mış)"), ("Şimdiki zaman", "Konuşma anında süren iş (-yor)"),
      ("Gelecek zaman", "Henüz yapılmamış, ileride yapılacak iş (-acak/-ecek)"), ("Geniş zaman", "Her zaman yapılan, alışkanlık ya da genel gerçek bildiren iş (-r, -ar, -er)"),
      ("Kişi eki", "Fiili kimin yaptığını gösteren ek")]
S2 = [("-mış eki başkasından duyulan geçmişi bildirir.", True, ""), ("-dı eki konuşanın tanık olduğu geçmişi bildirir.", True, ""), ("Geniş zamanın olumsuzu -maz/-mez ile yapılır.", True, ""),
      ("“Gidiyor” sözcüğünde gelecek zaman eki vardır.", False, "şimdiki zaman eki (-yor) vardır"), ("“Gördük” sözcüğündeki -k 1. çoğul kişi ekidir.", True, ""),
      ("“Su yüz derecede kaynar.” cümlesi genel bir gerçeği geniş zamanla anlatır.", True, ""), ("“Okumuş” sözcüğünde görülen geçmiş zaman eki vardır.", False, "öğrenilen geçmiş zaman eki vardır"),
      ("Haber kipleri zaman bildirir.", True, ""), ("“Yazacaklar” sözcüğü 3. tekil kişiyle çekimlenmiştir.", False, "3. çoğul kişiyle çekimlenmiştir"),
      ("Gelecek zaman eki -acak/-ecek'tir.", True, ""), ("“Geldiniz” sözcüğü 2. çoğul kişiyle çekimlenmiştir.", True, ""), ("Geniş zaman yalnızca konuşma anındaki işi anlatır.", False, "alışkanlık ve genel gerçekleri anlatır")]
K2_K = L([
 ("“Gel-iyor” sözcüğündeki “-iyor” eki hangi kipi bildirir?", "Şimdiki zaman", ["Geniş zaman", "Gelecek zaman", "Görülen geçmiş zaman"], "-yor şimdiki zaman ekidir."),
 ("Hangi sözcükte gelecek zaman eki vardır?", "okuyacak", ["okudu", "okumuş", "okur"], "-acak gelecek zaman ekidir."),
 ("“Koştum” sözcüğünde hangi kişi eki vardır?", "1. tekil kişi (ben)", ["2. tekil kişi (sen)", "1. çoğul kişi (biz)", "3. tekil kişi (o)"], "-m 1. tekil kişi ekidir."),
])
K2_Z = L([
 ("“Komşumuzun kedisi dün gece kaybolmuş.” cümlesindeki yüklem için hangisi söylenebilir?", "Konuşan, olayı başkasından duymuştur.", ["Konuşan, olaya tanık olmuştur.", "Olay şu anda sürmektedir.", "Olay ileride gerçekleşecektir."], "-mış eki duyulan geçmişi bildirir."),
 ("Aşağıdaki cümlelerin hangisinde yüklem, alışkanlık bildiren bir zamanla çekimlenmiştir?", "Annem her sabah erkenden kalkar.", ["Annem bu sabah erkenden kalktı.", "Annem şu an kalkıyor.", "Annem yarın erkenden kalkacak."], "Geniş zaman alışkanlık bildirir."),
 ("“Yazmaz” sözcüğü ile ilgili hangisi doğrudur?", "Geniş zamanın olumsuz biçimidir.", ["Şimdiki zamanın olumsuzudur.", "Gelecek zamanın olumludur.", "Öğrenilen geçmiş zamandır."], "Geniş zamanın olumsuzu -maz/-mez ile yapılır."),
])
K2_C = L([
 ("“Sabah kalktığımda bahçeye baktım; gece kar yağmış.” cümlesinde “-mış” ekinin kullanılmasının sebebi nedir?", "Konuşanın karın yağışını görmeyip sonradan fark etmesi", ["Karın şu anda yağıyor olması", "Karın her kış yağması", "Konuşanın yağışa tanık olması"], "-mış, sonradan fark edilen geçmişi de bildirir."),
 ("I. Dün markete gittim.<br>II. Kardeşim yarın gelecek.<br>III. Kediler süt içer.<br>IV. Annem şimdi telefonla konuşuyor.<br>Numaralı cümlelerin yüklemleri sırasıyla hangi kiplerle çekimlenmiştir?", "Görülen geçmiş – gelecek – geniş – şimdiki", ["Öğrenilen geçmiş – gelecek – şimdiki – geniş", "Görülen geçmiş – geniş – gelecek – şimdiki", "Gelecek – görülen geçmiş – geniş – şimdiki"], "-dı, -ecek, -r, -yor."),
 ("“Okumuşsunuz” sözcüğü için hangisi doğrudur?", "Öğrenilen geçmiş zamanın 2. çoğul kişisidir.", ["Görülen geçmiş zamanın 2. çoğul kişisidir.", "Öğrenilen geçmiş zamanın 1. çoğul kişisidir.", "Geniş zamanın 2. çoğul kişisidir."], "-muş öğrenilen geçmiş, -sunuz 2. çoğul kişi."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(KP, ["“{x}” cümlesindeki koyu yüklem hangi kiple çekimlenmiştir?"], KP_K, ad='kp'), grup_s(EK, "“{x}” eki hangi kipin ekidir?"), tanim_s(F2, bol=(2, 7)), dogru_s(S2, DS("Haber kipleri"))], 15, tavan=4),
 'zor': uret(K2_Z + [tur_s(KP, ["“{x}” cümlesinde koyu yazılan fiilin kipi hangisidir?"], KP_K, ad='kp2'), tur_s(KI, ["“{x}” fiili hangi kişiyle çekimlenmiştir?"], KI_K, ad='ki'),
                     bul_s(KP, ["Hangi cümlenin yüklemi {k} ile çekimlenmiştir?"], ad='kpb'), kavram_s(F2), dogru_s(S2, YS("Haber kipleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(KP, ["Aşağıdaki cümlelerin hangisinin yüklemi {k} ile çekimlenmemiştir?"], degil=True, ad='kpd'), tur_s(KI, ["“{x}” sözcüğündeki kişi eki hangi kişiyi bildirir?"], KI_K, ad='ki2'),
                        oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(0, 2))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Aşağıdakilerden hangisi bir durum fiilidir?", "uyumak", ["silmek", "kırmak", "sararmak"], "Uyumak nesne almaz, öznenin durumunu bildirir."),
   ("“Gidecek” sözcüğünde hangi zaman eki vardır?", "Gelecek zaman", ["Şimdiki zaman", "Geniş zaman", "Görülen geçmiş zaman"], "-ecek gelecek zaman ekidir."),
   ("Hangi sözcük fiil değildir?", "çiçek", ["çizmek", "çalışmak", "çıkmak"], "Çiçek bir isimdir."),
   ("“Yaz-dı-k” sözcüğündeki “-k” eki neyi bildirir?", "1. çoğul kişiyi", ["Zamanı", "Olumsuzluğu", "2. tekil kişiyi"], "-k 1. çoğul kişi ekidir."),
 ]) + [tur_s(FA, ["“{x}” cümlesindeki koyu fiil hangi türdendir?"], FA_K, ad='turU'), tur_s(KP, ["“{x}” cümlesinde yüklemin kipi hangisidir?"], KP_K, ad='kpU'),
       grup_s(FG, "“{x}” hangi tür fiildir?", ekstra=["Fiil değildir"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), grup_s(EK, "“{x}” hangi kipin ekidir?")], 20, tavan=4),
 'zor': uret(L([
   ("“Bahçıvan sabah fidanları <b>suladı</b>; öğleye doğru fidanlar biraz daha <b>büyümüş</b>.” cümlesindeki koyu fiillerle ilgili hangisi doğrudur?", "Birincisi iş fiili ve görülen geçmiş, ikincisi oluş fiili ve öğrenilen geçmiştir.", ["İkisi de iş fiilidir.", "Birincisi durum fiilidir.", "İkisi de görülen geçmiş zamanla çekimlenmiştir."], "Sulamak (iş, -dı), büyümek (oluş, -müş)."),
   ("Hangi cümlede yüklem genel bir gerçeği bildirmektedir?", "Dünya Güneş'in çevresinde döner.", ["Dün Güneş erken battı.", "Güneş şu an parlıyor.", "Yarın güneşli olacak."], "Genel gerçekler geniş zamanla anlatılır."),
 ]) + [tur_s(KI, ["“{x}” fiilinin kişisi hangisidir?"], KI_K, ad='kiU'), bul_s(FA, ["Hangi cümlede koyu fiil {k}dir?"], {"İş fiili": "bir iş fiili", "Durum fiili": "bir durum fiili", "Oluş fiili": "bir oluş fiili"}, ad='bulU'),
       bul_s(KP, ["Hangi cümlede yüklem {k} ile çekimlenmiştir?"], ad='kpbU'), grup_hangi_s(FG, "Hangisi {g} olarak gösterilebilir?"), kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), dogru_s(SU, YS("Fiiller ve haber kipleri"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([
   ("“Çocukluğumda dedem bize her akşam masal <u>anlatırdı</u>; o masalları sonradan annemden de <u>dinlemiştim</u>.” cümlesindeki altı çizili fiillerle ilgili hangisi doğrudur?", "İkisi de iş fiilidir.", ["İkisi de durum fiilidir.", "Birincisi oluş fiilidir.", "İkisi de tek kipli fiildir."], "Anlatmak ve dinlemek nesne alır (onu anlattı, onu dinledi)."),
   ("“Kış gelince göl donar, çocuklar üstünde kayar, akşam olunca da evlerine döner.” cümlesindeki fiiller için hangisi söylenemez?", "Hepsi iş fiilidir.", ["Hepsi geniş zamanla çekimlenmiştir.", "“Donmak” oluş fiilidir.", "“Kaymak” durum fiilidir."], "Donmak oluş, kaymak ve dönmek durum fiilidir; iş fiili yoktur."),
   ("Bir öğrenci “sarardı, uyudu, kırdı, eskidi” fiillerini anlam özelliklerine göre gruplandırmak istiyor. Doğru gruplama hangisidir?", "Oluş: sarardı, eskidi – Durum: uyudu – İş: kırdı", ["Oluş: sarardı – Durum: uyudu, eskidi – İş: kırdı", "Oluş: kırdı – Durum: uyudu – İş: sarardı, eskidi", "Oluş: uyudu – Durum: sarardı – İş: kırdı, eskidi"], "Sararmak ve eskimek zamanla kendiliğinden olur."),
 ]) + [bul_s(FA, ["Hangi cümlede koyu fiil {k} değildir?"], {"İş fiili": "bir iş fiili", "Durum fiili": "bir durum fiili", "Oluş fiili": "bir oluş fiili"}, degil=True, ad='bulUd'),
       bul_s(KP, ["Hangi cümlenin yüklemi {k} ile çekimlenmemiştir?"], degil=True, ad='kpUd'), grup_hangi_s(FG, "Hangisi {g} sayılmaz?", degil=True), oncul_s(SU), oncul_s(SU, 4), dogru_s(SU, YS("Fiiller ve kipler"), yanlis=True)], 20, tavan=4),
}
