# 6. sınıf Sosyal Bilgiler · 3. ünite: Ortak Mirasımız
K = {}

# ---------------- K1 İlk Türk devletleri ----------------
DV = [("Asya Hun Devleti", "Bilinen ilk Türk devleti; Mete Han ordu teşkilatında onlu sistemi kurdu"), ("Kök Türk Devleti", "“Türk” adını resmî olarak kullanan ilk devlet; Orhun Yazıtları'nı bıraktı"),
      ("Uygur Devleti", "Yerleşik hayata geçen ilk Türk devleti; matbaayı kullandı"), ("Avrupa Hun Devleti", "Kavimler Göçü'ne yol açan, Attila döneminde güçlenen devlet"),
      ("Göktürk Kitabeleri (Orhun Yazıtları)", "Türk adının geçtiği ve Türk tarihinin bilinen ilk yazılı belgeleri")]
KS = [("Mete Han", "Ordu teşkilatında onlu sistemi kuran Asya Hun hükümdarı"), ("Bilge Kağan", "Orhun Yazıtları'nı diktiren Kök Türk hükümdarı"), ("Attila", "Avrupa Hun hükümdarı"),
      ("Bumin Kağan", "Kök Türk Devleti'nin kurucusu"), ("Tonyukuk", "Kök Türk veziri; adına yazıt diktirilen devlet adamı")]
YS_ = {"göçebe yaşamın özelliği": ["Keçe çadırlarda (otağ) yaşamak", "Hayvancılıkla geçinmek", "Atı evcilleştirip usta süvari olmak", "Yaylak ve kışlak arasında göç etmek", "Kımız içmek"],
       "yerleşik yaşamın özelliği": ["Kerpiç ve taş evler yapmak", "Tarım yapmak", "Şehirler kurmak", "Mabetler ve saraylar inşa etmek", "Kütüphaneler kurmak"]}
F1 = [("Kurultay (toy)", "Devlet işlerinin görüşüldüğü meclis"), ("Kut", "Hükümdara yönetme yetkisinin Gök Tanrı tarafından verildiği inancı"),
      ("Töre", "Yazısız Türk hukuk kuralları"), ("Otağ", "Hükümdarın ya da boy beyinin keçe çadırı"), ("Balbal", "Mezarlara dikilen, ölen kişinin öldürdüğü düşman sayısınca taş"),
      ("Onlu sistem", "Orduyu 10, 100, 1000 ve 10 000 kişilik birliklere ayıran düzen"), ("Kavimler Göçü", "Hunların batıya ilerlemesiyle Avrupa'daki toplulukların yer değiştirmesi")]
S1 = [("Türklerin ana yurdu Orta Asya'dır.", True, ""), ("Bilinen ilk Türk devleti Uygurlardır.", False, "Asya Hun Devleti'dir"),
      ("Orhun Yazıtları Kök Türklere aittir.", True, ""), ("Yerleşik hayata geçen ilk Türk devleti Uygurlardır.", True, ""),
      ("Onlu sistemi Bilge Kağan kurmuştur.", False, "Mete Han kurmuştur"), ("Çinliler Türk akınlarına karşı Çin Seddi'ni yapmıştır.", True, ""),
      ("Göçebe Türkler tarımla geçinirdi.", False, "hayvancılıkla geçinirdi"), ("Kurultayda devlet işleri görüşülürdü.", True, ""),
      ("Türk adını resmî olarak kullanan ilk devlet Kök Türklerdir.", True, ""), ("Töre, yazılı hukuk kurallarıdır.", False, "yazısızdır"), ("Atı evcilleştirmek Türklere askerî üstünlük sağlamıştır.", True, "")]
K1_K = L([("Türklerin ana yurdu neresidir?", "Orta Asya", ["Anadolu", "Balkanlar", "Arabistan"], "Ana yurt Orta Asya (Türkistan)'dır."),
          ("Bilinen ilk Türk devleti hangisidir?", "Asya Hun Devleti", ["Kök Türk Devleti", "Uygur Devleti", "Karahanlı Devleti"], "Asya Hunları bilinen ilk Türk devletidir.")])
K1_Z = L([("Orta Asya'da Türklerin göçebe yaşamasının temel nedeni nedir?", "Kurak iklim nedeniyle hayvancılığın öne çıkması", ["Deniz ticareti", "Sanayileşme", "Şehirlerin kalabalık olması"], "Kurak iklim tarımı zorlaştırmış, hayvancılığı yaygınlaştırmıştır."),
          ("Mete Han'ın kurduğu onlu sistemin günümüzde hâlâ kullanılması neyi gösterir?", "Türk ordu teşkilatının köklü ve kalıcı olduğunu", ["Türklerin tarımla uğraştığını", "Türklerin denizci olduğunu", "Türklerin yazı kullanmadığını"], "Onlu sistem modern ordularda da kullanılır.")])
K1_C = L([("Uygurların yerleşik hayata geçmesinin kültürel sonuçlarından biri hangisidir?", "Mimari, tarım ve matbaa gibi alanlarda gelişme", ["Hayvancılığı tamamen bırakmaları", "Göçebeliğin yaygınlaşması", "Yazıyı terk etmeleri"], "Yerleşik hayat kalıcı eserlerin ortaya çıkmasını sağlar."),
          ("Orhun Yazıtları'nın tarih açısından önemi hangisidir?", "Türk adının geçtiği, Türkçe yazılmış ilk yazılı belgeler olması", ["İlk Türk paralarının üzerinde bulunması", "Arap alfabesiyle yazılması", "Selçuklular tarafından dikilmesi"], "Yazıtlar Kök Türk alfabesiyle yazılmıştır.")])
K[1] = {
 'kolay': uret(K1_K + [tn(DV, "“{t}”<br>Bu bilgi hangisine aittir?", 'dv'), tanim_s(F1, bol=(0, 4)), tn(KS, "“{t}” Bu kişi kimdir?", 'ks'), dogru_s(S1, DS("İlk Türk devletleri"))], 15, tavan=4),
 'zor': uret(K1_Z + [kv(DV, "{k} için hangisi doğrudur?", 'dv2'), gh(YS_, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), kavram_s(F1), dogru_s(S1, YS("İlk Türk devletleri"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [gh(YS_, "Aşağıdakilerden hangisi {g} değildir?", degil=True), oncul_s(S1), oncul_s(S1, 4), kv(KS, "{k} için hangisi söylenebilir?", 'ks2'), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=3),
}

# ---------------- K2 İslam medeniyeti ve Türklerin İslamiyet'i kabulü ----------------
BI = [("Harezmî", "Cebirin kurucusu sayılan, sıfırı kullanan matematikçi"), ("İbn-i Sina", "El-Kanun adlı tıp kitabıyla tanınan bilgin"), ("Bîrûnî", "Dünya'nın döndüğünü savunan, coğrafya ve astronomi bilgini"),
      ("Farabi", "“Muallim-i Sani” (ikinci öğretmen) olarak bilinen filozof"), ("Uluğ Bey", "Semerkant'ta gözlemevi kuran Türk hükümdar ve astronom")]
ES = [("Kutadgu Bilig", "Yusuf Has Hacib'in yazdığı, “mutluluk veren bilgi” anlamına gelen eser"), ("Divanü Lügati't-Türk", "Kaşgarlı Mahmud'un Araplara Türkçeyi öğretmek için yazdığı sözlük"),
      ("Atabetü'l-Hakayık", "Edip Ahmet Yükneki'nin ahlak ve öğüt kitabı"), ("Divan-ı Hikmet", "Ahmet Yesevi'nin dinî-tasavvufi şiirleri")]
DG = {"İslamiyet'in kabulüyle Türk kültüründe görülen değişim": ["Arap alfabesinin kullanılmaya başlanması", "Cami ve medreselerin yapılması", "İslami isimlerin kullanılması", "Kurban yerine yuğ törenlerinin terk edilmesi", "Kervansarayların yapılması"],
      "İslamiyet'ten önce de var olan Türk geleneği": ["Kurultay toplanması", "Atı evcilleştirmek", "Onlu ordu sistemi", "Töre", "Kımız içmek"]}
F2 = [("Beytü'l-Hikme", "Bağdat'ta kurulan bilim ve çeviri merkezi"), ("Nizamiye Medreseleri", "Büyük Selçuklu veziri Nizamülmülk'ün kurduğu eğitim kurumları"),
      ("Talas Savaşı", "751'de Türklerin İslamiyet'le yakınlaşmasına yol açan savaş"), ("Karahanlılar", "İslamiyet'i kabul eden ilk Türk devleti"), ("Medrese", "İslam dünyasında yükseköğretim kurumu")]
S2 = [("İslamiyet'i kabul eden ilk Türk devleti Karahanlılardır.", True, ""), ("Kutadgu Bilig'i Kaşgarlı Mahmud yazmıştır.", False, "Yusuf Has Hacib yazmıştır"),
      ("Talas Savaşı Türklerin İslamiyet'le yakınlaşmasını sağlamıştır.", True, ""), ("Harezmî cebir alanında çalışmalar yapmıştır.", True, ""),
      ("İlk Müslüman Türk devleti Büyük Selçuklulardır.", False, "Karahanlılardır"), ("Divanü Lügati't-Türk Araplara Türkçeyi öğretmek amacıyla yazılmıştır.", True, ""),
      ("İslamiyet'in kabulüyle Arap alfabesi kullanılmaya başlanmıştır.", True, ""), ("Beytü'l-Hikme İstanbul'da kurulmuştur.", False, "Bağdat'ta kurulmuştur"),
      ("İbn-i Sina tıp alanında eserler vermiştir.", True, ""), ("Satuk Buğra Han Müslüman olan Karahanlı hükümdarıdır.", True, "")]
K2_K = L([("Satuk Buğra Han hangi Türk devletinin hükümdarıdır?", "Karahanlılar", ["Büyük Selçuklular", "Uygurlar", "Kök Türkler"], "Satuk Buğra Han döneminde kabul edildi."),
          ("Kutadgu Bilig adlı eserin yazarı kimdir?", "Yusuf Has Hacib", ["Kaşgarlı Mahmud", "Ahmet Yesevi", "Edip Ahmet Yükneki"], "Kutadgu Bilig ‘mutluluk veren bilgi’ demektir.")])
K2_Z = L([("Kaşgarlı Mahmud'un Divanü Lügati't-Türk'ü yazma amacı nedir?", "Araplara Türkçeyi öğretmek ve Türkçenin zenginliğini göstermek", ["Türklere Arapça öğretmek", "Bir tıp kitabı hazırlamak", "Savaş taktiklerini anlatmak"], "Eser Türkçe–Arapça bir sözlüktür."),
          ("Türklerin İslamiyet'le yakınlaşmasında hangi savaş etkili olmuştur?", "Talas Savaşı", ["Malazgirt Savaşı", "Dandanakan Savaşı", "Miryokefalon Savaşı"], "751 Talas'ta Türkler Abbasilere yardım etti.")])
K2_C = L([("Karahanlılar döneminde hem Türkçe eserlerin yazılması hem de cami ve medrese yapılması neyi gösterir?", "Türklerin İslamiyet'i kabul ederken kendi dil ve kültürlerini de korudukları", ["Türklerin Türkçeyi bıraktığı", "İslamiyet'in Türklerce benimsenmediği", "Medreselerin yalnızca Araplara ait olduğu"], "Türk-İslam kültürü iki kaynağın birleşimidir."),
          ("Bağdat'taki Beytü'l-Hikme'de eski Yunan ve Hint eserlerinin Arapçaya çevrilmesi İslam medeniyetine nasıl katkı sağlamıştır?", "Farklı kültürlerin bilgisi aktarılarak bilimsel gelişme hızlanmıştır.", ["Bilimsel çalışmalar durmuştur.", "Yalnızca edebiyat gelişmiştir.", "Çeviriler yasaklanmıştır."], "Çeviri faaliyetleri bilim birikimini artırmıştır.")])
K[2] = {
 'kolay': uret(K2_K + [tn(BI, "“{t}” Bu bilgin kimdir?", 'bi'), tn(ES, "“{t}” Bu eser hangisidir?", 'es'), tanim_s(F2, bol=(0, 3)), dogru_s(S2, DS("İslam medeniyeti ve Türkler"))], 15, tavan=4),
 'zor': uret(K2_Z + [kv(BI, "{k} için hangisi doğrudur?", 'bi2'), kv(ES, "{k} için hangisi söylenebilir?", 'es2'), gh(DG, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kavram_s(F2), dogru_s(S2, YS("İslam medeniyeti ve Türkler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [gh(DG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangisine aittir?", bol=(3, None))], 15, tavan=4),
}

# ---------------- K3 Anadolu'nun Türkleşmesi ----------------
OL = [("Dandanakan Savaşı", 1040, "Büyük Selçuklu Devleti kuruldu."), ("Malazgirt Savaşı", 1071, "Anadolu'nun kapıları Türklere açıldı."), ("Türkiye Selçuklu Devleti'nin kuruluşu", 1075, "Başkent İznik oldu."),
      ("Haçlı Seferlerinin başlaması", 1096, "Avrupalılar Kudüs'ü almak için sefere çıktı."), ("Miryokefalon Savaşı", 1176, "Anadolu'nun Türk yurdu olduğu kesinleşti."), ("Kösedağ Savaşı", 1243, "Türkiye Selçukluları Moğol egemenliğine girdi.")]
def yil_s(R):
    a, y, _ = R.choice(OL)
    if ('yl', a) in KUL: raise Atla
    KUL.add(('yl', a))
    return q(f"{a} hangi yılda gerçekleşmiştir?", str(y), sec(R, y, [o[1] for o in OL if o[1] != y]), f"{a}: {y}.")
def sonuc_s(R):
    a, y, s = R.choice(OL)
    if ('sn', a) in KUL: raise Atla
    KUL.add(('sn', a))
    return q(f"{a} ({y}) sonucunda ne olmuştur?", s, sec(R, s, [o[2] for o in OL if o[2] != s]), f"{a}: {s}")
def sira_s(R):
    xs = R.sample(OL, 3); s = sorted(xs, key=lambda x: x[1]); d = " → ".join(a for a, _, _ in s)
    yan = [" → ".join(a for a, _, _ in p) for p in [s[::-1], [s[1], s[0], s[2]], [s[0], s[2], s[1]], [s[2], s[0], s[1]]]]
    return q(f"{', '.join(a for a, _, _ in R.sample(xs, 3))} olaylarının eskiden yeniye doğru sıralanışı hangisidir?", d, sec(R, d, [y for y in yan if y != d]), " → ".join(f"{a} ({y})" for a, y, _ in s) + ".")
BY = [("Saltuklular", "Erzurum"), ("Mengücekliler", "Erzincan ve Divriği"), ("Danişmentliler", "Sivas, Tokat ve Amasya"), ("Artuklular", "Diyarbakır ve Mardin"), ("Çaka Beyliği", "İzmir")]
F3 = [("Çaka Bey", "İzmir'de ilk Türk donanmasını kuran bey"), ("Alparslan", "Malazgirt Savaşı'nı kazanan Büyük Selçuklu sultanı"), ("Süleyman Şah", "Türkiye Selçuklu Devleti'nin kurucusu"),
      ("Haçlı Seferleri", "Avrupalıların Kudüs'ü almak amacıyla düzenlediği seferler"), ("Kervansaray", "Ticaret yolları üzerinde tüccarların konakladığı yapı"), ("Ahilik", "Esnaf ve sanatkârları dürüstlük ilkeleriyle örgütleyen teşkilat")]
S3 = [("Malazgirt Savaşı Anadolu'nun kapılarını Türklere açmıştır.", True, ""), ("İlk Türk donanmasını Çaka Bey kurmuştur.", True, ""),
      ("Miryokefalon Savaşı Anadolu'nun kapılarını açmıştır.", False, "Anadolu'nun Türk yurdu olduğunu kesinleştirmiştir"), ("Danişmentliler Sivas ve çevresinde kurulmuştur.", True, ""),
      ("Türkiye Selçuklu Devleti'nin kurucusu Alparslan'dır.", False, "Süleyman Şah'tır"), ("Kervansaraylar ticareti kolaylaştırmıştır.", True, ""),
      ("Haçlı Seferleri Kudüs'ü almak amacıyla yapılmıştır.", True, ""), ("Büyük Selçuklu Devleti Malazgirt Savaşı ile kurulmuştur.", False, "Dandanakan Savaşı ile kurulmuştur"),
      ("Ahilik teşkilatı esnafı örgütlemiştir.", True, ""), ("Kösedağ Savaşı'ndan sonra Türkiye Selçukluları Moğol egemenliğine girmiştir.", True, "")]
K3_K = L([("Sultan Alparslan'ın 1071'de Bizans'ı yendiği savaş hangisidir?", "Malazgirt Savaşı", ["Talas Savaşı", "Kösedağ Savaşı", "Miryokefalon Savaşı"], "1071 Malazgirt, Sultan Alparslan."),
          ("İlk Türk donanmasını kim kurmuştur?", "Çaka Bey", ["Alparslan", "Süleyman Şah", "Tuğrul Bey"], "Çaka Bey İzmir'de donanma kurdu.")])
K3_Z = L([("Malazgirt ile Miryokefalon savaşları arasındaki fark nedir?", "Malazgirt Anadolu'nun kapılarını açtı; Miryokefalon Anadolu'nun Türk yurdu olduğunu kesinleştirdi.", ["İkisi de Haçlılara karşı yapıldı.", "Malazgirt Moğollara karşı yapıldı.", "Miryokefalon Anadolu'yu Bizans'a bıraktı."], "1071 kapı açtı, 1176 kesinleştirdi."),
          ("Türkiye Selçuklularının ticaret yolları üzerine kervansaraylar yaptırmasının amacı nedir?", "Ticareti güvenli hâle getirip canlandırmak", ["Orduyu barındırmak", "Medrese sayısını azaltmak", "Göçebeliği yaygınlaştırmak"], "Kervansaraylar tüccarlara konaklama ve güvenlik sağladı.")])
K3_C = L([("Malazgirt Savaşı'ndan sonra Anadolu'da kısa sürede pek çok Türk beyliğinin kurulması neyi gösterir?", "Türklerin Anadolu'ya hızla yerleşerek burayı yurt edinmeye başladığını", ["Bizans'ın güçlendiğini", "Türklerin Anadolu'dan çekildiğini", "Haçlı Seferlerinin başarılı olduğunu"], "Beylikler Türkleşmeyi hızlandırdı."),
          ("Çaka Bey'in donanma kurması hangi gelişmenin göstergesidir?", "Türklerin denizcilik alanında da güç kazanmaya başlamasının", ["Türklerin denizden çekilmesinin", "Bizans'la ittifak kurulmasının", "Türklerin Orta Asya'ya dönmesinin"], "İlk Türk donanması Ege'de Bizans'a karşı kuruldu.")])
K[3] = {
 'kolay': uret(K3_K + [yil_s, sonuc_s, tn(F3, "“{t}” Bu açıklama kime ya da neye aittir?", 'f3'), dogru_s(S3, DS("Anadolu'nun Türkleşmesi"))], 15, tavan=4),
 'zor': uret(K3_Z + [sira_s, tn(BY, "Hangi Türk beyliği {t} çevresinde kurulmuştur?".replace("“", ""), 'by'), sonuc_s, kv(F3, "{k} için hangisi doğrudur?", 'f32'), dogru_s(S3, YS("Anadolu'nun Türkleşmesi"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K3_C + [sira_s, kv(BY, "{k} hangi bölgede kurulmuştur?", 'by2'), oncul_s(S3), oncul_s(S3, 4)], 15, tavan=4),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret(L([("Tarım yapıp şehirler kuran, matbaayı kullanan Türk devleti hangisidir?", "Uygurlar", ["Asya Hunları", "Kök Türkler", "Avrupa Hunları"], "Uygurlar tarım ve şehircilikle uğraştı."),
                  ("Büyük Selçuklu Devleti hangi savaşla kurulmuştur?", "Dandanakan Savaşı", ["Malazgirt Savaşı", "Talas Savaşı", "Kösedağ Savaşı"], "1040 Dandanakan, Gaznelilere karşı."),
                  ("Türkiye Selçuklu Devleti'nin ilk başkenti neresidir?", "İznik", ["Konya", "Kayseri", "Sivas"], "Başkent önce İznik, sonra Konya oldu."),
                  ("Orhun Yazıtları hangi alfabeyle yazılmıştır?", "Kök Türk alfabesi", ["Arap alfabesi", "Latin alfabesi", "Uygur alfabesi"], "Yazıtlar 38 harfli Kök Türk alfabesiyle yazılmıştır.")]) +
               [tn(DV, "“{t}” Bu bilgi hangisine aittir?", 'dvU'), tn(ES, "“{t}” Bu hangi eserdir?", 'esU'), yil_s, tn(F1 + F2 + F3, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), tn(BI, "“{t}” Bu kimdir?", 'biU'), tn(KS, "“{t}” Bu tarihî kişi kimdir?", 'ksUk'), tn(BY, "{t} çevresinde kurulan ilk Türk beyliği hangisidir?", 'byU')], 20, tavan=4),
 'zor': uret([sira_s, sonuc_s, kv(KS, "{k} için doğru bilgi hangisidir?", 'ksU'), gh(YS_, "Hangisi {g} olarak gösterilebilir?", ad='ysU'), gh(DG, "Hangisi “{g}” olarak gösterilebilir?", ad='dgU'), oncul_s(SU, 3, "Türk tarihiyle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Asya Hunları, Kök Türkler, Karahanlılar ve Selçuklular dönemlerine bakıldığında Türk tarihinde hangi süreklilik görülür?", "Kurultay, töre ve ordu teşkilatı gibi devlet geleneklerinin sürmesi", ["Hep aynı başkentin kullanılması", "Hep aynı alfabenin kullanılması", "Göçebeliğin hiç değişmemesi"], "Devlet gelenekleri kuşaktan kuşağa aktarılmıştır."),
                  ("Kösedağ Savaşı'ndan sonra Anadolu'da Türkiye Selçuklu otoritesinin zayıflaması hangi sonuca yol açmıştır?", "Anadolu'da yeni Türk beyliklerinin ortaya çıkmasına", ["Haçlı Seferlerinin başlamasına", "Malazgirt Savaşı'nın yapılmasına", "Uygurların yerleşik hayata geçmesine"], "Moğol egemenliği döneminde Anadolu beylikleri kuruldu (Osmanlı Beyliği dâhil)."),
                  ("Ahmet Yesevi'nin Divan-ı Hikmet'i Türkçe yazması ve sade bir dil kullanması hangi amaca yöneliktir?", "İslamiyet'in Türk halkı arasında kolayca anlaşılıp yayılmasına", ["Araplara Türkçe öğretmeye", "Bir tıp kitabı hazırlamaya", "Devlet kanunlarını yazmaya"], "Yesevi Türkler arasında İslamiyet'in yayılmasında etkili oldu.")]) +
                [sira_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(DG, "Hangisi “{g}” sayılmaz?", degil=True, ad='dgUd'), dogru_s(SU, YS("Ortak mirasımız"), yanlis=True)], 20, tavan=4),
}
