# 7. sınıf Türkçe · 4. ünite: Türk Sanatı
# K1 Yapı bakımından fiiller · K2 Görselle iletilen anlam ve sanat metinleri
K = {}

# ---------------- K1 Yapı bakımından fiiller ----------------
YP = [("Kardeşim deftere adını <b>yazdı</b>.", "Basit fiil"), ("Çocuklar bahçede <b>koştu</b>.", "Basit fiil"), ("Öğretmen tahtayı <b>sildi</b>.", "Basit fiil"),
      ("Dedem pencereden dışarı <b>baktı</b>.", "Basit fiil"), ("Misafirler akşam <b>geldi</b>.", "Basit fiil"), ("Ali bir bardak su <b>içti</b>.", "Basit fiil"), ("Herkes bu fıkraya <b>güldü</b>.", "Basit fiil"),
      ("Annem pastayı çiçeklerle <b>süsledi</b>.", "Türemiş fiil"), ("Odamızı hep birlikte <b>temizledik</b>.", "Türemiş fiil"), ("Bahar gelince şehir <b>güzelleşti</b>.", "Türemiş fiil"),
      ("Bahçıvan çiçekleri <b>suladı</b>.", "Türemiş fiil"), ("Bu kitap beni çok <b>düşündürdü</b>.", "Türemiş fiil"), ("Haberi duyunca çok <b>sevindik</b>.", "Türemiş fiil"), ("Aşçı yemeği <b>tuzladı</b>.", "Türemiş fiil"),
      ("Arkadaşıma ödevinde <b>yardım ettim</b>.", "Birleşik fiil"), ("Kalabalıkta çocuk bir an <b>kayboldu</b>.", "Birleşik fiil"),
      ("Bu soruyu tek başına <b>çözebildi</b>.", "Birleşik fiil"), ("Gazeteye şöyle bir <b>göz attım</b>.", "Birleşik fiil"), ("Haberi duyunca olduğu yerde <b>bakakaldı</b>.", "Birleşik fiil"),
      ("Merdivenden inerken <b>düşeyazdım</b>.", "Birleşik fiil"), ("Büyüklerin öğütlerine <b>kulak verdi</b>.", "Birleşik fiil")]
YP_K = ["Basit fiil", "Türemiş fiil", "Birleşik fiil", "Fiil değildir"]
YG = {"Basit fiil": ["yazmak", "çizmek", "koşmak", "gelmek", "silmek", "kırmak", "bakmak", "sevmek", "gülmek", "oturmak", "düşmek", "tutmak"],
      "Türemiş fiil": ["süslemek", "temizlemek", "güzelleşmek", "sulamak", "düşündürmek", "yazdırmak", "okutmak", "sevinmek", "tuzlamak", "renklenmek", "kararmak", "yeşermek"],
      "Birleşik fiil": ["yardım etmek", "hissetmek", "kaybolmak", "hasta olmak", "yapabilmek", "yazıvermek", "bakakalmak", "düşeyazmak", "göz atmak", "kulak vermek", "el uzatmak", "affetmek"]}
BT = {"Yardımcı fiille kurulan birleşik fiil": ["yardım etmek", "hissetmek", "kaybolmak", "hasta olmak", "affetmek", "sabretmek", "teşekkür etmek", "namaz kılmak"],
      "Kurallı birleşik fiil": ["yapabilmek", "yazıvermek", "bakakalmak", "düşeyazmak", "gidedurmak", "süregelmek", "okuyabilmek", "uyuyakalmak"],
      "Anlamca kaynaşmış birleşik fiil": ["göz atmak", "kulak vermek", "el uzatmak", "göz yummak", "ayak uydurmak", "içi açılmak", "kafa yormak"]}
KR = [("çözebildi", "Yeterlilik"), ("yapabilirim", "Yeterlilik"), ("okuyabildi", "Yeterlilik"), ("koşabilirsin", "Yeterlilik"),
      ("getiriverdi", "Tezlik"), ("yazıverdim", "Tezlik"), ("bakıverir misin", "Tezlik"), ("açıverdi", "Tezlik"),
      ("bakakaldı", "Sürerlik"), ("gidedursun", "Sürerlik"), ("süregeldi", "Sürerlik"), ("uyuyakaldı", "Sürerlik"),
      ("düşeyazdı", "Yaklaşma"), ("öleyazdı", "Yaklaşma"), ("kaçırayazdım", "Yaklaşma"), ("ağlayayazdı", "Yaklaşma")]
KR_K = ["Yeterlilik", "Tezlik", "Sürerlik", "Yaklaşma"]
YZ = {"bitişik yazılan birleşik fiil": ["hissetmek", "kaybolmak", "affetmek", "sabretmek", "emretmek", "reddetmek", "halletmek", "seyretmek"],
      "ayrı yazılan birleşik fiil": ["yardım etmek", "teşekkür etmek", "hasta olmak", "kabul etmek", "ziyaret etmek", "dans etmek", "memnun olmak", "telefon etmek"]}
F1 = [("Basit fiil", "Yapım eki almamış, kök hâlindeki fiil"), ("Türemiş fiil", "İsim ya da fiil köküne yapım eki getirilerek oluşan fiil"),
      ("Birleşik fiil", "Birden fazla sözcüğün birleşmesiyle oluşan fiil"), ("Kurallı birleşik fiil", "İki fiilin -a, -e, -ı, -i ekleriyle birleşmesiyle oluşan fiil"),
      ("Yeterlilik fiili", "-ebil- ile kurulan, bir işi yapabilme gücünü bildiren fiil"), ("Tezlik fiili", "-ıver- ile kurulan, işin çabuk yapıldığını bildiren fiil"),
      ("Yaklaşma fiili", "-ayaz- ile kurulan, işin olmasına çok az kaldığını bildiren fiil"), ("Anlamca kaynaşmış birleşik fiil", "Deyim niteliğinde, gerçek anlamından uzaklaşmış birleşik fiil")]
S1 = [("“Süslemek” türemiş bir fiildir.", True, ""), ("“Yazmak” türemiş bir fiildir.", False, "yapım eki almamıştır; basit fiildir"), ("Ses olayı olan birleşik fiiller bitişik yazılır.", True, ""),
      ("“Yardım etmek” bitişik yazılır.", False, "ses olayı olmadığı için ayrı yazılır"), ("“Yapabilmek” yeterlilik bildiren kurallı birleşik fiildir.", True, ""),
      ("“Göz atmak” anlamca kaynaşmış birleşik fiildir.", True, ""), ("“Düşeyazmak” tezlik bildirir.", False, "yaklaşma bildirir"), ("“Hissetmek” sözcüğünde ses türemesi vardır.", True, ""),
      ("Türemiş fiiller yapım eki almaz.", False, "yapım eki alarak oluşur"), ("“Getirivermek” tezlik bildirir.", True, ""), ("“Kaybolmak” sözcüğünde ses düşmesi vardır.", True, ""),
      ("Basit fiiller yalnızca tek heceli olur.", False, "birden çok heceli de olabilir: otur-, oku-")]
K1_K = L([
 ("Aşağıdakilerden hangisi basit fiildir?", "çizmek", ["çizdirmek", "çizgilemek", "çizebilmek"], "Çiz- köküne yapım eki gelmemiştir."),
 ("Hangi fiil isim köküne yapım eki getirilerek türetilmiştir?", "temizlemek", ["yazmak", "bakmak", "yardım etmek"], "Temiz + -le-."),
 ("“Yardım etmek” fiili yapı bakımından hangisidir?", "Birleşik fiil", ["Basit fiil", "Türemiş fiil", "Fiil değildir"], "İsim + yardımcı fiil."),
])
K1_Z = L([
 ("“Sınavdan önce notlarıma şöyle bir göz attım.” cümlesindeki birleşik fiilin türü hangisidir?", "Anlamca kaynaşmış birleşik fiil", ["Yardımcı fiille kurulan birleşik fiil", "Kurallı birleşik fiil", "Türemiş fiil"], "Göz atmak gerçek anlamından uzaklaşmıştır."),
 ("Hangi birleşik fiilin yazımı yanlıştır?", "yardımetmek", ["hissetmek", "kaybolmak", "teşekkür etmek"], "Ses olayı olmadığı için “yardım etmek” ayrı yazılır."),
 ("“Kitabı bir solukta okuyuverdi.” cümlesindeki fiil hangi anlamı katar?", "İşin çabuk yapıldığını", ["İşi yapabilme gücünü", "İşin olmasına az kaldığını", "İşin sürüp gittiğini"], "-ıver- tezlik bildirir."),
])
K1_C = L([
 ("I. Annem çiçekleri suladı.<br>II. Kardeşim yolda düşeyazdı.<br>III. Misafirler erkenden geldi.<br>IV. Bize yardım ettiler.<br>Numaralı cümlelerdeki yüklemler yapı bakımından sırasıyla hangisidir?", "Türemiş – birleşik – basit – birleşik", ["Basit – türemiş – basit – birleşik", "Türemiş – türemiş – basit – birleşik", "Birleşik – birleşik – türemiş – basit"], "Sula- (su+la), düşeyaz- (kurallı), gel- (kök), yardım et- (yardımcı fiil)."),
 ("“Emretmek, reddetmek, halletmek” sözcüklerinin bitişik yazılmasının ortak sebebi nedir?", "Birleşirken ses türemesi olması", ["Birleşirken ses düşmesi olması", "Anlamca kaynaşmış olmaları", "Kurallı birleşik fiil olmaları"], "Emir+etmek → emretmek: “r” türemiştir."),
 ("Aşağıdaki cümlelerin hangisinde hem türemiş hem birleşik fiil vardır?", "Odayı temizledikten sonra annemize yardım ettik.", ["Çocuklar bahçede koştu ve güldü.", "Kitabı okudum, sonra uyudum.", "Mektubu yazdı ve postaya attı."], "Temizle- türemiş, yardım et- birleşik."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(YP, ["“{x}” cümlesindeki koyu fiil yapı bakımından hangisidir?"], YP_K, ad='yp'), grup_s(YG, "“{x}” fiili yapı bakımından hangisidir?", ekstra=["Fiil değildir"]), tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("Yapı bakımından fiiller"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(YP, ["“{x}” cümlesinde koyu yazılan fiilin yapısı hangisidir?"], YP_K, ad='yp2'), grup_s(BT, "“{x}” hangi tür birleşik fiildir?", ekstra=["Türemiş fiil"]), tur_s(KR, ["“{x}” kurallı birleşik fiili hangi anlamı katar?"], KR_K, ad='kr'),
                     grup_hangi_s(YZ, "Aşağıdakilerden hangisi {g}dir?"), kavram_s(F1), dogru_s(S1, YS("Yapı bakımından fiiller"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(YP, ["Hangi cümledeki koyu fiil {k} değildir?"], degil=True, ad='ypd'), grup_hangi_s(BT, "Aşağıdakilerden hangisi {g} değildir?", degil=True), tur_s(KR, ["“{x}” fiilinde hangi kurallı birleşik fiil türü vardır?"], KR_K, ad='kr2'),
                        oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Görsel okuma ve sanat metinleri ----------------
GT = [("Afiş", "Bir etkinliği, kampanyayı ya da düşünceyi duyurmak için hazırlanan, büyük yazı ve dikkat çekici görselli duyuru"), ("Karikatür", "Mizah yoluyla çoğunlukla bir durumu eleştiren çizim"),
      ("Minyatür", "Derinlik (perspektif) kullanılmayan, önemli kişilerin büyük çizildiği küçük boyutlu resim"), ("İnfografik", "Bilgiyi ve sayısal verileri görsellerle özetleyen anlatım"),
      ("Fotoğraf", "Bir anı gerçeğe uygun olarak kaydeden görüntü"), ("Ebru", "Kitreli suyun üzerine boyalar serpilerek kâğıda aktarılan geleneksel süsleme sanatı"),
      ("Hat", "Arap harfleriyle güzel yazı yazma sanatı"), ("Tezhip", "Kitap sayfalarını altın yaldız ve boyalarla süsleme sanatı")]
SB = [("Beyaz güvercin", "Barış"), ("Terazi", "Adalet"), ("Ampul", "Fikir"), ("Kum saati", "Zamanın geçişi"), ("Zincir", "Esaret, bağımlılık"),
      ("Koçboynuzu (kilim deseni)", "Güç, kahramanlık"), ("Elibelinde (kilim deseni)", "Bereket, annelik"), ("Kalp", "Sevgi"), ("Fener", "Yol gösterme, aydınlatma")]
GO = [("Ne görüyorum?", "Betimleme"), ("Görsel ne anlatıyor?", "Yorumlama"), ("Hangi duyguyu uyandırıyor?", "Duyguyu bulma"), ("Hangi mesajı veriyor?", "Mesajı çıkarma")]
AO = [("“Kilimdeki her desenin bir anlamı vardı.”", "Açık anlam"), ("“Koçboynuzu deseni gücü simgeler.”", "Açık anlam"), ("“Ebru, suyun üzerinde yapılan bir sanattır.”", "Açık anlam"),
      ("“Usta, hattat olmak için yıllarca çalıştı.”", "Açık anlam"), ("“Minyatürlerde derinlik kullanılmaz.”", "Açık anlam"),
      ("“Dokuyan kadın konuşmazdı belki ama ilmekleri onun yerine konuşurdu.”", "Örtük anlam"), ("“Fırçası değdiği her yüzeye can veriyordu.”", "Örtük anlam"),
      ("“Ustanın elleri, sözlerinden daha çok şey anlatırdı.”", "Örtük anlam"), ("“Ebru teknesindeki renkler, sanatçının gönlündeki fırtınayı anlatıyordu.”", "Örtük anlam"),
      ("“Her çini, ustasının sabrını taşıyan sessiz bir mektuptu.”", "Örtük anlam")]
F2 = [("Görsel okuma", "Bir görseldeki renk, sembol, yerleşim ve yazıları yorumlayarak mesajı çıkarma"), ("Sembol", "Bir düşünceyi ya da kavramı temsil eden işaret veya şekil"),
      ("Açık anlam", "Metinde doğrudan söylenen anlam"), ("Örtük anlam", "Doğrudan söylenmeyip sezdirilen anlam"), ("Perspektif", "Resimde derinlik ve uzaklık duygusu verme tekniği"),
      ("Mizah", "Güldürü yoluyla düşündürme")]
S2 = [("Minyatürlerde derinlik (perspektif) yoktur.", True, ""), ("Karikatür çoğunlukla mizahla eleştiri yapar.", True, ""), ("İnfografik bilgiyi görsellerle özetler.", True, ""),
      ("Görsel yorumlanırken önce mesaj çıkarılır, sonra betimleme yapılır.", False, "önce görülen betimlenir, sonra yorum yapılır"), ("Minyatürlerde önemli kişiler daha büyük çizilir.", True, ""),
      ("Örtük anlam metinde doğrudan söylenir.", False, "sezdirilir"), ("Renkler görselde anlam iletmenin bir yoludur.", True, ""), ("Afişler yalnızca süsleme amacıyla hazırlanır.", False, "bir etkinliği ya da düşünceyi duyurmak için hazırlanır"),
      ("Beyaz güvercin barışı simgeler.", True, ""), ("Ebru, kitreli su üzerine boya serpilerek yapılır.", True, ""), ("Karikatürde yazı hiç kullanılamaz.", False, "kullanılabilir"),
      ("Tezhip, kitap sayfalarını altın yaldızla süsleme sanatıdır.", True, "")]
K2_K = L([
 ("Mizah yoluyla bir durumu eleştiren çizimlere ne ad verilir?", "Karikatür", ["Minyatür", "İnfografik", "Afiş"], "Karikatür güldürürken düşündürür."),
 ("Bir görseli yorumlarken ilk adım hangisidir?", "Görüleni betimlemek", ["Mesajı çıkarmak", "Duyguyu bulmak", "Başlık koymak"], "Önce “Ne görüyorum?” sorusu sorulur."),
 ("Terazi sembolü genellikle hangi kavramı temsil eder?", "Adalet", ["Barış", "Sevgi", "Zaman"], "Terazi adaletin simgesidir."),
])
K2_Z = L([
 ("Bir afişte koyu gri dumanlar arasında solmuş bir çiçek ve altında “Nefes alamıyoruz!” yazısı vardır. Bu afişin mesajı en çok hangisidir?", "Hava kirliliği canlıların yaşamını tehdit etmektedir.", ["Çiçekler en çok sonbaharda solar.", "Gri renk en güzel renktir.", "Bahçe bakımı zordur."], "Duman ve solmuş çiçek kirliliğin zararını simgeler."),
 ("Minyatürlerde padişahın diğer kişilerden daha büyük çizilmesi neyi gösterir?", "Önemli kişinin vurgulandığını", ["Padişahın öne oturduğunu", "Ressamın ölçü hatası yaptığını", "Derinlik verilmek istendiğini"], "Minyatürde büyüklük önemi gösterir; derinlik yoktur."),
 ("“Ustanın elleri, sözlerinden daha çok şey anlatırdı.” cümlesinin örtük anlamı nedir?", "Usta, düşüncelerini en iyi eserleriyle ifade ederdi.", ["Usta hiç konuşmazdı.", "Ustanın elleri çok büyüktü.", "Usta çok konuşkandı."], "Eser, sanatçının dili olarak sezdirilmiştir."),
])
K2_C = L([
 ("Bir infografikte “Türkiye'de kişi başı yıllık kitap okuma” başlığı altında üç kitap simgesi, yanında “Japonya: 25” yazısı ve yirmi beş kitap simgesi yer almaktadır. Bu infografikten çıkarılabilecek en doğru yargı hangisidir?", "İki ülke arasında okuma alışkanlığında büyük fark vardır.", ["Japonya'da kitaplar daha ucuzdur.", "Türkiye'de hiç kitap okunmaz.", "Kitap simgeleri süsleme amacıyla kullanılmıştır."], "Simge sayıları karşılaştırma yapar; neden belirtilmez."),
 ("“Kilimdeki her desen bir dilekti: koçboynuzu güç, elibelinde bereket, yıldız mutluluk. Dokuyan kadın konuşmazdı belki ama ilmekleri onun yerine konuşurdu.” metniyle ilgili hangisi söylenemez?", "Metinde yalnızca açık anlam vardır.", ["Desenlerin anlamları açıkça verilmiştir.", "Kilimin kadınlar için bir anlatım aracı olduğu sezdirilmiştir.", "Kişileştirme yapılmıştır."], "Son cümle örtük anlam taşır; ilmeklere konuşma özelliği verilmiştir."),
 ("Bir karikatürde, ellerindeki telefona bakan dört kişinin aynı masada oturduğu, masanın ortasında ise “Aile sohbeti” yazılı bir tabela görülmektedir. Karikatürün eleştirdiği durum hangisidir?", "Teknolojinin aile içi iletişimi azaltması", ["Telefonların pahalı olması", "Masaların küçük olması", "Ailelerin birlikte yemek yememesi"], "Tabela ile davranış arasındaki çelişki mizahla eleştiri yapar."),
])
K[2] = {
 'kolay': uret(K2_K + [tn(GT, "“{t}” Bu tanım hangi görsel türüne aittir?", 'gt'), tn(SB, "Görsellerde “{t}” kavramını temsil etmek için hangi sembol kullanılır?", 'sb'), tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Görsel okuma"))], 15, tavan=4),
 'zor': uret(K2_Z + [kv(SB, "Bir görselde yer alan “{k}” sembolü genellikle neyi temsil eder?", 'sb2'), tur_s(AO, ["{x}<br>Bu cümlede hangi tür anlam ön plandadır?"], ["Açık anlam", "Örtük anlam", "Terim anlam", "Yan anlam"], ad='ao'),
                     kv(GT, "{k} için hangisi doğrudur?", 'gt2'), kavram_s(F2), dogru_s(S2, YS("Görsel okuma"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(AO, ["Aşağıdaki cümlelerin hangisinde {k} ön plandadır?"], ad='aob'), tn(GO, "Görsel okumada “{t}” adımında hangi soru sorulur?", 'go'), oncul_s(S2), oncul_s(S2, 4),
                        tn(GT, "“{t}” Bu açıklama hangisini tanımlar?", 'gt3')], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Kaybolmak” sözcüğü neden bitişik yazılır?", "Birleşirken ses düşmesi olduğu için", ["Basit fiil olduğu için", "Türemiş fiil olduğu için", "Anlamca kaynaşmış olduğu için"], "Kayıp + olmak → kaybolmak: ünlü düşmüştür."),
   ("Hangisi bir görsel sanat türü değildir?", "Roman", ["Minyatür", "Ebru", "Karikatür"], "Roman yazılı bir edebî türdür."),
 ]) + [tur_s(YP, ["“{x}” cümlesindeki koyu fiilin yapısı nedir?"], YP_K, ad='ypU'), grup_s(YG, "“{x}” yapı bakımından ne tür bir fiildir?", ekstra=["Fiil değildir"]), tn(GT, "“{t}” hangisidir?", 'gtU'),
       tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), tn(SB, "“{t}” kavramını hangi sembol temsil eder?", 'sbU')], 20, tavan=4),
 'zor': uret(L([
   ("“Torunuyla vedalaşırken dedenin gözleri doluverdi.” cümlesindeki “doluvermek” fiili için hangisi doğrudur?", "Tezlik bildiren kurallı birleşik fiildir.", ["Yeterlilik bildiren kurallı birleşik fiildir.", "Basit fiildir.", "Anlamca kaynaşmış birleşik fiildir."], "-ıver- tezlik bildirir."),
 ]) + [grup_s(BT, "“{x}” birleşik fiilinin türü nedir?", ekstra=["Türemiş fiil"]), tur_s(KR, ["“{x}” fiili hangi anlamı taşır?"], KR_K, ad='krU'), tur_s(AO, ["{x}<br>Bu cümlede hangi anlam türü vardır?"], ["Açık anlam", "Örtük anlam", "Terim anlam", "Yan anlam"], ad='aoU'),
       grup_hangi_s(YZ, "Hangisi {g}dir?"), kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), dogru_s(SU, YS("Fiiller ve görsel okuma"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([
   ("“Usta, çiniyi fırından çıkarınca renklerin parlaklığı karşısında bakakaldı; yıllardır süregelen emeğinin karşılığını almıştı.” cümlesinde aşağıdakilerden hangisi yoktur?", "Tezlik fiili", ["Sürerlik fiili", "Türemiş fiil", "Basit fiil"], "Bakakal- ve süregel- sürerlik; çıkar- türemiş (çık+ar); al- basit."),
   ("Bir okul afişinde, kitap sayfalarından yükselen bir merdivenin tepesinde parlayan bir yıldız çizilmiştir. Afişin vermek istediği mesaj en çok hangisidir?", "Okumak insanı hedeflerine ulaştırır.", ["Merdivenler tehlikelidir.", "Yıldızlar geceleri görünür.", "Kitaplar ağırdır."], "Merdiven ilerleme, yıldız hedef ya da başarı sembolüdür."),
   ("“Ressamın fırçası tuvale değdiğinde renkler konuşmaya başlardı. O, gördüklerini değil, hissettiklerini çizerdi.” metniyle ilgili hangisi doğrudur?", "Sanatçının eserlerinde duygularını yansıttığı örtük biçimde anlatılmıştır.", ["Metin bir infografiktir.", "Metinde yalnızca basit fiiller vardır.", "Metinde sanatçının hiç duygusu yoktur."], "Renklerin konuşması kişileştirmedir; örtük anlam taşır."),
 ]) + [bul_s(YP, ["Hangi cümledeki koyu fiil {k} değildir?"], degil=True, ad='ypUd'), grup_hangi_s(BT, "Hangisi {g} sayılmaz?", degil=True), bul_s(AO, ["Hangi cümlede {k} yoktur?"], degil=True, ad='aoUd'),
       oncul_s(SU), oncul_s(SU, 4), dogru_s(SU, YS("Türk sanatı ünitesi"), yanlis=True)], 20, tavan=4),
}
