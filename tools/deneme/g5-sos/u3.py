# 5. sınıf Sosyal Bilgiler · 3. ünite: Ortak Mirasımız
K = {}

# ---------------- K1 Ortak miras ve ilk yerleşimler ----------------
MIRAS = {"Somut kültürel miras": ["Selimiye Camii", "Galata Kulesi", "Sümela Manastırı", "Kervansaraylar", "Ahşap Safranbolu evleri", "Tarihî köprüler", "Höyükler"],
         "Somut olmayan kültürel miras": ["Halk oyunları", "Türküler", "Masallar", "Ebru sanatı", "Nevruz kutlamaları", "Türk kahvesi kültürü", "Karagöz ve Hacivat"]}
YER = [("Karain Mağarası", "Antalya", "İnsanların ilk yaşadığı yerlerden biri olan mağara"), ("Çatalhöyük", "Konya", "Evlerin bitişik olduğu ve damdan girildiği yerleşim"),
       ("Göbeklitepe", "Şanlıurfa", "Bilinen en eski tapınak alanı"), ("Hattuşa", "Çorum", "Hititlerin başkenti"), ("Efes", "İzmir", "UNESCO listesindeki antik kent"),
       ("Gordion", "Ankara", "Friglerin başkenti")]
def k1_il(R):
    y, il, a = R.choice(YER)
    return q(f"{y} hangi ilimizdedir?" if R.random() < 0.5 else f"“{a}” olarak bilinen {y} hangi ildedir?", il, sec(R, il, [x[1] for x in YER if x[1] != il] + ["Trabzon", "Erzurum"]), f"{y} → {il}.")
def k1_tanim(R):
    y, il, a = R.choice(YER[:3])
    return q(f"“{a}” hangisidir?", y, sec(R, y, [x[0] for x in YER if x[0] != y]), f"{y} ({il}): {a.lower()}.")
S1 = [("Tarımın başlaması yerleşik hayata geçişi sağlamıştır.", True, ""), ("Tarihî eserlere yazı yazmak ortak mirası korumaktır.", False, "eserlere zarar verir"),
      ("Türküler somut olmayan kültürel mirasımızdandır.", True, ""), ("Göbeklitepe Şanlıurfa'dadır.", True, ""), ("Çatalhöyük'te evlere kapıdan girilirdi.", False, "evlere damdan girilirdi"),
      ("Karain Mağarası Antalya'dadır.", True, ""), ("Ortak mirası korumak yalnızca devletin görevidir.", False, "hepimizin görevidir"), ("Göbeklitepe UNESCO Dünya Mirası Listesi'ndedir.", True, ""),
      ("Halk oyunları somut kültürel mirastır.", False, "somut olmayan mirastır"), ("Kervansaraylar somut kültürel mirastır.", True, ""), ("İnsanlar avcılık ve toplayıcılık döneminde göçebe yaşardı.", True, "")]
K1_K = [
 q("Geçmişten günümüze ulaşan ve toplumun ortak değeri olan eserlere ne ad verilir?", "Ortak miras", ["Beşerî çevre", "Ekonomik faaliyet", "Doğal afet"], "Bu eserler ortak mirasımızdır."),
 q("Aşağıdakilerden hangisi somut kültürel mirasa örnektir?", "Tarihî bir köprü", ["Bir türkü", "Bir masal", "Bir halk oyunu"], "Elle tutulur eserler somut mirastır."),
 q("Ortak mirası korumak için hangisi yapılmalıdır?", "Tarihî eserleri temiz tutmak ve zarar vermemek", ["Eserlerin üzerine isim yazmak", "Taşlarını hatıra olarak almak", "Çöp atmak"], "Ortak mirası korumak hepimizin görevidir."),
 q("İnsanların yerleşik hayata geçmesinde en önemli etken hangisidir?", "Tarımın başlaması", ["Paranın bulunması", "Tekerleğin icadı", "Yazının bulunması"], "Tarım yapan insanlar toprağın başında kalmak zorundaydı."),
]
K1_Z = [
 q("Çatalhöyük'te evlerin bitişik yapılıp damdan girilmesinin nedeni ne olabilir?", "Vahşi hayvanlardan ve dış saldırılardan korunmak", ["Sokakların çok geniş olması", "Kapı yapmayı bilmemeleri", "Evlerin hiç çatısının olmaması"], "Bitişik evler savunmayı kolaylaştırırdı."),
 q("Göbeklitepe'nin önemi nedir?", "Bilinen en eski tapınak alanı olması", ["Hititlerin başkenti olması", "İlk paranın basıldığı yer olması", "İlk yazılı antlaşmanın yapıldığı yer olması"], "Göbeklitepe yaklaşık 12 bin yıllık tapınak alanıdır."),
 q("UNESCO Dünya Mirası Listesi'ne giren eserlerle ilgili hangisi doğrudur?", "Tüm insanlığın ortak mirası kabul edilir.", ["Yalnızca bir ailenin malıdır.", "Yıkılmasına izin verilir.", "Sadece turistler korur."], "Bu eserler bütün insanlık için değerlidir."),
]
K1_C = [
 q("Göbeklitepe'nin tarımın ve yerleşik hayatın başlamasından önce yapıldığı düşünülmektedir. Bu bilgi hangi düşünceyi destekler?", "İnanç ve ortak ibadet, insanların bir araya gelmesinde önemli rol oynamış olabilir.", ["İnsanlar yerleşik hayata hiç geçmemiştir.", "Tapınaklar yalnızca şehirlerde yapılır.", "Tarım yazıdan sonra başlamıştır."], "Göbeklitepe yerleşik hayat öncesine aittir; bu, inancın toplanmada etkili olduğunu düşündürür."),
 q("Bir öğrenci “Nevruz kutlamaları elle tutulamaz, o yüzden miras sayılmaz.” diyor. Bu düşüncenin hatası nedir?", "Somut olmayan miras da kuşaktan kuşağa aktarılan ortak değerdir.", ["Nevruz bir eserdir.", "Nevruz yalnızca bir ülkeye aittir.", "Miras yalnızca binalardan oluşur."], "Gelenekler, müzik, oyunlar somut olmayan kültürel mirastır."),
 q("Bir köyde yapılan yol çalışmasında tarihî eser bulunuyor. En doğru davranış hangisidir?", "Çalışmayı durdurup müze müdürlüğüne ya da yetkililere haber vermek", ["Eserleri satmak", "Eserleri parçalayıp yolu tamamlamak", "Eserleri eve götürmek"], "Tarihî eserler devletindir; yetkililere bildirilmelidir."),
]
K[1] = {
 'kolay': uret(K1_K + [k1_il, grup_s(MIRAS, ["“{x}” hangi tür mirasa örnektir?"], "{x} → {g}.", ekstra=["Doğal çevre unsuru", "Ekonomik faaliyet"]), dogru_s(S1, DS("Ortak miras"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_tanim, k1_il, grup_hangi_s(MIRAS, ["Aşağıdakilerden hangisi {g} örneğidir?"]), dogru_s(S1, YS("Ortak miras ve ilk yerleşimler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [grup_hangi_s(MIRAS, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S1), oncul_s(S1, 4), k1_tanim], 15, tavan=3),
}

# ---------------- K2 Mezopotamya ve Anadolu medeniyetleri ----------------
MED = [("Sümerler", "Yazıyı (çivi yazısı) buldular."), ("Sümerler", "Ziggurat denen çok katlı tapınaklar yaptılar."), ("Sümerler", "İlk yazılı kanunları oluşturdular."),
       ("Babiller", "Hammurabi Kanunları'nı hazırladılar."), ("Asurlar", "Kültepe'de (Kaniş) Anadolu ile ticaret yaptılar ve yazıyı Anadolu'ya getirdiler."),
       ("Hititler", "Bilinen ilk yazılı antlaşma olan Kadeş Antlaşması'nı yaptılar."), ("Hititler", "Pankuş adlı meclisleri vardı."),
       ("Frigler", "Tarıma önem verip tarım aletini kırana ölüm cezası verdiler."), ("Lidyalılar", "Parayı ilk kullandılar."), ("Lidyalılar", "Kral Yolu'nu yaptılar."),
       ("Urartular", "Su kanalları ve barajlar yaptılar."), ("İyonlar", "Bilim ve felsefede ilerlediler.")]
def k2_med(R):
    m, g = R.choice(MED)
    return q(f"“{g}” Bu bilgi hangi medeniyete aittir?", m, sec(R, m, list({x for x, _ in MED} - {m})), f"{m}: {g}")
def k2_katki(R):
    m, g = R.choice(MED)
    yan = [y for x, y in MED if x != m]
    return q(f"Aşağıdakilerden hangisi {m} ile ilgili doğru bir bilgidir?", g, sec(R, g, yan), f"{m}: {g}")
MERKEZ = [("Hititler", "Hattuşa (Çorum)"), ("Frigler", "Gordion (Ankara)"), ("Lidyalılar", "Sard (Manisa)"), ("Urartular", "Tuşpa (Van)")]
def k2_merkez(R):
    m, c = R.choice(MERKEZ)
    return q(f"{m} medeniyetinin merkezi hangisidir?", c, sec(R, c, [y for _, y in MERKEZ if y != c]), f"{m} → {c}.")
S2 = [("Mezopotamya Fırat ve Dicle nehirleri arasındadır.", True, ""), ("Urartular su kanalları ve barajlar yapmıştır.", True, ""), ("Sümerler çivi yazısını bulmuştur.", True, ""),
      ("Parayı ilk kullananlar Hititlerdir.", False, "parayı ilk Lidyalılar kullandı"), ("Kadeş Antlaşması'nı Frigler yapmıştır.", False, "Hititler ile Mısırlılar yaptı"),
      ("Kral Yolu'nu Lidyalılar yapmıştır.", True, ""), ("Hammurabi Kanunları Babillere aittir.", True, ""), ("Zigguratlar Urartulara aittir.", False, "zigguratlar Sümer tapınaklarıdır"),
      ("Asurlar yazıyı Anadolu'ya getirmiştir.", True, ""), ("Frigler tarıma önem vermemiştir.", False, "tarım aletini kırana ölüm cezası verirlerdi"), ("Hattuşa Hititlerin başkentidir.", True, "")]
K2_K = [
 q("Mezopotamya hangi iki nehir arasında yer alır?", "Fırat ve Dicle", ["Kızılırmak ve Sakarya", "Nil ve Fırat", "Dicle ve Seyhan"], "Mezopotamya “iki nehir arası” demektir."),
 q("Bilinen ilk yazılı antlaşmanın adı nedir?", "Kadeş Antlaşması", ["Hammurabi Kanunları", "Kral Yolu", "Ziggurat"], "Kadeş Antlaşması Hititler ile Mısırlılar arasında yapıldı."),
 q("Sümerlerin bulduğu yazı türü hangisidir?", "Çivi yazısı", ["Latin alfabesi", "Göktürk alfabesi", "Arap alfabesi"], "Sümerler kil tabletlere çivi yazısı yazdı."),
]
K2_Z = [
 q("Lidyalıların bulduğu ödeme aracı ticarette hangi değişikliği sağlamıştır?", "Takas zorluğunu ortadan kaldırıp alışverişi kolaylaştırdı.", ["Ticareti tamamen durdurdu.", "Yalnızca tarımı etkiledi.", "Hiçbir etkisi olmadı."], "Para ortak değer ölçüsü olunca ticaret hızlandı."),
 q("Kadeş Savaşı'ndan sonra imzalanan barış antlaşmasının tarafları kimlerdir?", "Hititler ve Mısırlılar", ["Sümerler ve Babiller", "Lidyalılar ve Frigler", "Urartular ve Asurlar"], "Antlaşma Hititler ile Mısırlılar arasındadır."),
 q("Urartuların su kanalları ve barajlar yapmasının en önemli nedeni hangisidir?", "Dağlık ve engebeli Doğu Anadolu'da tarım için suyu yönetmek", ["Denizcilikte ilerlemek", "Para basmak", "Yazı yazmak"], "Su kanalları tarım arazilerini sulamayı sağladı."),
]
K2_Z += [
 q("Sümerlerin bulduğu tekerlek hangi alanda büyük kolaylık sağlamıştır?", "Taşımacılık ve ulaşım", ["Para basımı", "Yazı yazma", "İbadet"], "Tekerlek yük ve insan taşımayı kolaylaştırdı."),
 q("Mezopotamya'da ilk yazılı kanunların ortaya çıkması toplum yaşamına nasıl katkı sağlamıştır?", "Kuralların herkesçe bilinmesini ve keyfî uygulamaların azalmasını", ["Herkesin istediği gibi davranmasını", "Ticaretin yasaklanmasını", "Yazının unutulmasını"], "Yazılı kurallar adaleti güçlendirir."),
 q("İyonların günümüze en önemli katkısı hangi alandadır?", "Bilim ve felsefe", ["Para", "Su kanalları", "Çivi yazısı"], "Batı Anadolu kıyılarındaki İyonlar bilim ve felsefede ilerledi."),
]
K2_C = [
 q("Hammurabi Kanunları'nda “göze göz, dişe diş” anlayışı vardı. Bu kanunlar için hangisi söylenebilir?", "Cezalar suça denk ve serttir.", ["Hiç ceza yoktur.", "Yalnızca ödül verilir.", "Kanunlar yazılı değildir."], "Kısas anlayışına dayanan sert cezalardır."),
 q("Asurlu tüccarların Kültepe'de ticaret yapması Anadolu'ya en önemli hangi katkıyı sağlamıştır?", "Yazının Anadolu'ya gelmesi ve tarih çağlarının başlaması", ["Paranın bulunması", "Barajların yapılması", "Kral Yolu'nun yapılması"], "Asur ticaret kolonileriyle yazı Anadolu'ya geldi."),
 q("Sümerlerin bulduğu yazı ile Lidyalıların bulduğu para karşılaştırıldığında ortak sonuçları hangisidir?", "İkisi de insanların günlük yaşamını ve ticaretini kolaylaştırmıştır.", ["İkisi de savaşları başlatmıştır.", "İkisi de yalnızca dinle ilgilidir.", "İkisi de bugün kullanılmamaktadır."], "Yazı kayıt tutmayı, para alışverişi kolaylaştırdı."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_med, k2_merkez, dogru_s(S2, DS("İlk medeniyetler"))], 15, tavan=4),
 'zor': uret(K2_Z + [k2_med, k2_katki, k2_merkez, dogru_s(S2, YS("Mezopotamya ve Anadolu medeniyetleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_katki, k2_med, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([
   q("Sard şehrini merkez yapan medeniyet hangisidir?", "Lidyalılar", ["Sümerler", "Hititler", "Urartular"], "Sard (Manisa) Lidyalıların merkezidir."),
   q("Kültürel mirasımızı korumak kimin görevidir?", "Hepimizin", ["Yalnızca müzelerin", "Yalnızca turistlerin", "Hiç kimsenin"], "Ortak miras hepimize aittir."),
   q("Somut olmayan kültürel mirasa örnek hangisidir?", "Masallar", ["Kaleler", "Camiler", "Köprüler"], "Masallar elle tutulamaz."),
   q("Hititlerin başkenti hangisidir?", "Hattuşa", ["Gordion", "Sard", "Tuşpa"], "Hattuşa Çorum'dadır."),
   q("İnsanlar ilk olarak hangi yerlerde yaşamıştır?", "Mağaralarda", ["Apartmanlarda", "Saraylarda", "Gökdelenlerde"], "İlk insanlar mağaralarda barınmıştır."),
   q("Sümerlerin çok katlı tapınaklarına ne ad verilir?", "Ziggurat", ["Höyük", "Kervansaray", "Kale"], "Ziggurat hem tapınak hem gözlem yeriydi."),
   q("Hangisi tarihî eserlere zarar veren bir davranıştır?", "Duvarlarına yazı yazmak", ["Fotoğrafını çekmek", "Rehberi dinlemek", "Çevresini temiz tutmak"], "Yazı yazmak eserlere kalıcı zarar verir."),
   q("Tarım aletini kırana ölüm cezası veren medeniyet hangisidir?", "Frigler", ["Lidyalılar", "Sümerler", "Asurlar"], "Frigler tarıma büyük önem verirdi."),
   q("Konya'da bulunan, dünyanın bilinen en eski yerleşim yerlerinden biri hangisidir?", "Çatalhöyük", ["Göbeklitepe", "Efes", "Hattuşa"], "Çatalhöyük Konya'dadır."),
   q("Urartular hangi bölgede yaşamıştır?", "Doğu Anadolu (Van çevresi)", ["Ege kıyıları", "Trakya", "Karadeniz kıyıları"], "Urartuların merkezi Van'daki Tuşpa'dır."),
   q("Ebru sanatı hangi tür mirasımızdır?", "Somut olmayan kültürel miras", ["Somut kültürel miras", "Doğal miras", "Ekonomik faaliyet"], "Ebru bir sanat ustalığıdır."),
   q("Yazının bulunmasıyla ne başlamıştır?", "Tarih çağları", ["Taş devri", "Avcılık", "Göçebelik"], "Yazı ile tarih çağları başlar."),
   q("Kral Yolu'nu yapan medeniyet hangisidir?", "Lidyalılar", ["Hititler", "Frigler", "Urartular"], "Kral Yolu Lidyalılarındır."),
   k1_il, dogru_s(SU, DS("Ortak mirasımız")),
  ], 20, tavan=3),
 'zor': uret([
   q("Göbeklitepe, Çatalhöyük ve Efes'in ortak özelliği hangisidir?", "UNESCO Dünya Mirası Listesi'nde yer almaları", ["Aynı ilde bulunmaları", "Aynı dönemde yapılmaları", "Hititlere ait olmaları"], "Üçü de insanlığın ortak mirası kabul edilir."),
   q("Yerleşik hayata geçişle birlikte hangisi ortaya çıkmıştır?", "Köyler ve tarım", ["Mağara yaşamı", "Avcılık", "Göçebelik"], "Tarımla birlikte kalıcı köyler kuruldu."),
   q("Hititlerin Pankuş meclisinin varlığı hangi düşünceyi destekler?", "Yönetimde kralın yetkilerinin sınırlandırılmaya çalışıldığını", ["Hititlerin yazıyı bilmediğini", "Hititlerin parayı bulduğunu", "Hititlerin göçebe olduğunu"], "Pankuş, kralın yetkisini denetleyen bir danışma meclisidir."),
   q("Ziggurat ile Göbeklitepe arasındaki ortak nokta hangisidir?", "İkisinin de inançla ilgili yapılar olması", ["İkisinin de Anadolu'da olması", "İkisinin de ticaret merkezi olması", "İkisinin de Lidyalılara ait olması"], "İkisi de tapınak işlevi görmüştür."),
   q("Bir müze görevlisi tarihî bir kil tableti incelerken çivi yazısı görüyor. Tablet en çok hangi medeniyetle ilişkilidir?", "Sümerler", ["Lidyalılar", "Frigler", "Urartular"], "Çivi yazısını Sümerler bulmuştur."),
   q("Kral Yolu'nun yapılması ticarete nasıl katkı sağlamıştır?", "Doğu ile batı arasındaki ulaşımı ve ticareti kolaylaştırmıştır.", ["Ticareti yasaklamıştır.", "Yalnızca savaşta kullanılmıştır.", "Denizyolunu kapatmıştır."], "Yol, Sard'dan Mezopotamya'ya uzanıyordu."),
   q("Somut kültürel mirası korumak için devletin yaptığı uygulamalardan biri hangisidir?", "Tarihî eserleri restore etmek ve müzelerde sergilemek", ["Eserleri yıkmak", "Kazıları yasaklamak", "Eserleri yurt dışına satmak"], "Restorasyon ve müzecilik koruma yollarıdır."),
   q("Mezopotamya'da medeniyetlerin erken gelişmesinin en önemli nedeni hangisidir?", "Fırat ve Dicle'nin suladığı verimli topraklar", ["Çok soğuk iklimi", "Dağlık arazisi", "Denize uzak olması"], "Verimli topraklar tarım ve yerleşmeyi kolaylaştırdı."),
   q("Bir öğrencinin dedesinden öğrendiği türküyü sınıfta söylemesi neye katkı sağlar?", "Somut olmayan kültürel mirasın yeni kuşaklara aktarılmasına", ["Somut mirasın yok olmasına", "Türkülerin unutulmasına", "Ekonomik faaliyetlere"], "Kültür, aktarıldıkça yaşar."),
   q("Hammurabi Kanunları ile Sümer kanunlarının ortak özelliği hangisidir?", "İkisinin de yazılı kanunlar olması", ["İkisinin de Anadolu'da yazılması", "İkisinde de hiç ceza olmaması", "İkisinin de Latin harfleriyle yazılması"], "Mezopotamya'da ilk yazılı kanunlar ortaya çıktı."),
   q("Safranbolu evlerinin UNESCO listesinde yer almasının ülkemize katkısı hangisidir?", "Turizmin gelişmesi ve kültürümüzün dünyaya tanıtılması", ["Evlerin yıkılması", "Nüfusun azalması", "Tarımın durması"], "Dünya mirası olan yerler ilgi çeker ve korunur."),
   q("Avcı-toplayıcı insanlar ile tarım yapan insanlar karşılaştırıldığında hangisi doğrudur?", "Avcı-toplayıcılar göçebe, tarım yapanlar yerleşik yaşamıştır.", ["İkisi de yerleşik yaşamıştır.", "Avcı-toplayıcılar köylerde yaşamıştır.", "Tarım yapanlar sürekli göç etmiştir."], "Tarım, toprağa bağlı yerleşik yaşamı getirdi."),
   q("Asurluların Anadolu'da kurduğu ticaret merkezi hangisidir?", "Kültepe (Kaniş)", ["Gordion", "Hattuşa", "Tuşpa"], "Kültepe, Kayseri yakınlarındadır."),
   q("Lidyalılar hangi bölgede yaşamıştır?", "Batı Anadolu (Manisa çevresi)", ["Doğu Anadolu", "Güneydoğu Anadolu", "Karadeniz"], "Lidyalıların merkezi Sard (Manisa) idi."),
   q("Bir kazıda bulunan altın sikkeler en çok hangi medeniyetin ticaret anlayışını hatırlatır?", "Lidyalılar", ["Sümerler", "Urartular", "Hititler"], "Parayı ilk kullananlar Lidyalılardır."),
   q("Mezopotamya'daki Asurluların Ninova'da kurduğu yapı hangisidir?", "Kütüphane", ["Ziggurat", "Kervansaray", "Baraj"], "Ninova kütüphanesi binlerce kil tablet içerir."),
   q("Kültürel mirasımızın kaybolmaması için okullarda yapılabilecek etkinlik hangisidir?", "Yöresel oyun, türkü ve el sanatlarını tanıtan şenlikler düzenlemek", ["Gelenekleri yasaklamak", "Müze gezilerini iptal etmek", "Eski eşyaları yok etmek"], "Tanıtmak ve yaşatmak mirası korur."),
   q("Hitit, Frig, Lidya ve Urartu medeniyetlerinin ortak özelliği hangisidir?", "Anadolu'da kurulmuş olmaları", ["Mezopotamya'da kurulmuş olmaları", "Parayı birlikte bulmaları", "Aynı başkenti kullanmaları"], "Dördü de Anadolu medeniyetidir."),
   q("Bir müzede “Gordion düğümü” efsanesi anlatılıyor. Bu efsane hangi medeniyetin başkentiyle ilgilidir?", "Frigler", ["Hititler", "Lidyalılar", "Urartular"], "Gordion Friglerin başkentidir."),
   q("Somut olmayan kültürel mirasın yaşatılması için hangisi gereklidir?", "Ustaların bilgi ve becerilerini gençlere öğretmesi", ["Eserlerin cam vitrine konması", "Binaların boyanması", "Müzelerin kapatılması"], "Bu miras usta-çırak ilişkisiyle yaşar."),
   k1_tanim, k2_merkez, dogru_s(SU, YS("Ortak mirasımız"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir medeniyet hakkında şu bilgiler veriliyor: Merkezi Çorum'dadır, bilinen ilk yazılı antlaşmayı yapmıştır, Pankuş meclisi vardır. Bu medeniyet hangisidir?", "Hititler", ["Frigler", "Lidyalılar", "Sümerler"], "Hattuşa (Çorum), Kadeş, Pankuş → Hititler."),
   q("Bir medeniyet hakkında: Van çevresinde yaşamıştır, dağlık arazide su kanalları ve barajlar yapmıştır. Bu medeniyet hangisidir?", "Urartular", ["Asurlar", "Babiller", "İyonlar"], "Tuşpa (Van) ve su kanalları → Urartular."),
   q("Takas yönteminde bir çiftçinin buğdayını ayakkabıyla değiştirmek için, ayakkabıcının da buğdaya ihtiyacı olması gerekirdi. Bu sorunu çözen buluş hangisidir ve kime aittir?", "Para – Lidyalılar", ["Yazı – Sümerler", "Tekerlek – Hititler", "Kanun – Babiller"], "Para ortak değer ölçüsü olunca takas zorluğu ortadan kalktı."),
   q("Çatalhöyük'te duvar resimleri ve ana tanrıça heykelcikleri bulunmuştur. Bu buluntular bize hangi konuda bilgi verir?", "O dönem insanlarının inançları ve sanat anlayışları", ["Paranın kullanımı", "Yazılı kanunlar", "Ticaret yolları"], "Sanat eserleri inanç ve yaşam hakkında ipucu verir."),
   q("Bir öğrenci “Yazıdan önceki dönemler hakkında hiçbir şey bilemeyiz.” diyor. Bu düşünceye en uygun cevap hangisidir?", "Yanlıştır; mağara resimleri, aletler ve yapı kalıntıları gibi buluntularla bilgi ediniriz.", ["Doğrudur; yazı olmadan bilgi edinilemez.", "Doğrudur; o dönemde insan yaşamamıştır.", "Yanlıştır; o dönemde de kitaplar vardı."], "Arkeolojik buluntular yazısız dönemleri aydınlatır."),
   q("Sümerlerin 12 aylık takvimi, Lidyalıların parası, Hititlerin antlaşması ve Urartuların barajları günümüzde neyin kanıtıdır?", "Anadolu ve Mezopotamya medeniyetlerinin insanlığın ortak mirasına katkısının", ["Bu medeniyetlerin hiçbir iz bırakmadığının", "Yalnızca savaşların önemli olduğunun", "Bu buluşların bugün kullanılmadığının"], "Bu katkılar günümüz yaşamını da etkilemektedir."),
   q("Frigler tarım aletini kırana ölüm cezası verirken Lidyalılar ticarete önem vermiştir. Bu farkın en olası nedeni hangisidir?", "Yaşadıkları coğrafyanın ve geçim kaynaklarının farklı olması", ["İki medeniyetin aynı yerde yaşaması", "İkisinin de yazıyı bilmemesi", "Lidyalıların tarımı yasaklaması"], "Coğrafya ekonomik faaliyetleri belirler."),
   q("Bir ilde kazı sırasında höyük bulunuyor. Höyüğün katmanları neyi gösterir?", "Aynı yerde farklı dönemlerde üst üste yerleşim kurulduğunu", ["Yerin hiç yerleşim görmediğini", "Yerin bir dağ olduğunu", "Yalnızca bir kez yerleşildiğini"], "Höyükler, üst üste kurulan yerleşimlerin oluşturduğu tepeciklerdir."),
   q("Bir kasabada eski bir han yıkılıp yerine otopark yapılması planlanıyor. Ortak mirası korumak açısından en uygun öneri hangisidir?", "Hanı restore edip kültür merkezi olarak kullanmak", ["Hanı yıkıp taşlarını satmak", "Hanı kendi hâline bırakmak", "Hanın duvarlarına reklam asmak"], "Tarihî yapı korunur ve yeniden işlev kazanır."),
   q("Kadeş Antlaşması'nın bir kopyasının Birleşmiş Milletler binasında sergilenmesinin nedeni ne olabilir?", "Barışın ve diplomasinin bilinen en eski yazılı örneklerinden biri olması", ["En eski para olması", "En eski tapınak olması", "İlk kanun olması"], "Antlaşma barış için yapılmış ilk yazılı belgedir."),
   q("Somut mirasla somut olmayan miras arasındaki fark hangisidir?", "Somut miras elle tutulabilir; somut olmayan miras gelenek, bilgi ve beceri olarak yaşar.", ["Somut miras yalnızca yurt dışındadır.", "Somut olmayan miras yalnızca binalardır.", "İkisi aynı anlama gelir."], "Cami somut, türkü somut olmayan mirastır."),
   q("Bir öğrenci Sümer, Babil ve Asurların ortak özelliğini araştırıyor. Bulacağı en doğru sonuç hangisidir?", "Üçü de Mezopotamya'da kurulmuş ve yazıyı kullanmış medeniyetlerdir.", ["Üçü de Anadolu'da kurulmuştur.", "Üçü de parayı bulmuştur.", "Üçü de yazıyı hiç kullanmamıştır."], "Bu üç medeniyet Mezopotamya'dadır ve çivi yazısını kullanmıştır."),
   oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
