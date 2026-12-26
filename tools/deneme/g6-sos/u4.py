# 6. sınıf Sosyal Bilgiler · 4. ünite: Yaşayan Demokrasimiz
K = {}

# ---------------- K1 Yönetim ve karar alma ----------------
GC = {"Yasama": ["Kanun yapmak", "Kanunları değiştirmek veya kaldırmak", "Bütçeyi kabul etmek", "Savaş ilanına karar vermek", "Milletlerarası antlaşmaları onaylamak"],
      "Yürütme": ["Kanunları uygulamak", "Ülkeyi yönetmek", "Bakanları atamak", "Cumhurbaşkanlığı kararnamesi çıkarmak", "Valileri atamak"],
      "Yargı": ["Anlaşmazlıkları çözmek", "Suçluları yargılamak", "Bağımsız mahkemelerde karar vermek", "Kanunların Anayasa'ya uygunluğunu denetlemek"]}
KU = [("TBMM", "Yasama yetkisini kullanan, 600 milletvekilinden oluşan meclis"), ("Cumhurbaşkanı", "Yürütme yetkisini kullanan, devletin başı"), ("Bağımsız mahkemeler", "Türk milleti adına yargı yetkisini kullanan kurumlar"),
      ("Anayasa Mahkemesi", "Kanunların Anayasa'ya uygun olup olmadığını denetleyen yüksek mahkeme"), ("Yüksek Seçim Kurulu", "Seçimlerin düzenli ve güvenli yapılmasını yöneten kurul"),
      ("Belediye", "Şehrin su, yol, temizlik gibi yerel hizmetlerini yürüten kurum"), ("Muhtarlık", "Mahalle ve köylerin en küçük yönetim birimi")]
EU = {"karar alma sürecini etkileyen unsur": ["Seçimler", "Kamuoyu", "Medya", "Sivil toplum kuruluşları", "Siyasi partiler", "Baskı grupları"],
      "karar alma sürecini etkilemeyen unsur": ["Kişinin boyu", "En sevdiği renk", "Hava sıcaklığı", "Ayakkabı numarası"]}
STK = {"sivil toplum kuruluşu": ["Kızılay", "TEMA Vakfı", "LÖSEV", "Türkiye Diyanet Vakfı", "AKUT", "Darüşşafaka"], "devlet kurumu": ["Valilik", "Millî Eğitim Bakanlığı", "Emniyet Genel Müdürlüğü", "Sağlık Bakanlığı", "Kaymakamlık"]}
F1 = [("Demokrasi", "Halkın yönetime seçimlerle katıldığı yönetim biçimi"), ("Güçler ayrılığı", "Yasama, yürütme ve yargı yetkilerinin farklı organlarca kullanılması"),
      ("Kamuoyu", "Toplumun bir konudaki ortak görüşü"), ("Sivil toplum kuruluşu", "Gönüllülerin kurduğu, devlete bağlı olmayan dernek ve vakıflar"), ("Milletvekili", "Halkı TBMM'de temsil etmek için seçilen kişi"),
      ("Anayasa", "Devletin temel yapısını, hak ve özgürlükleri belirleyen en üstün kanun"), ("Seçme hakkı", "Vatandaşın oy kullanarak yöneticileri belirleme hakkı")]
S1 = [("Kanun yapma yetkisi TBMM'ye aittir.", True, ""), ("Yargı yetkisini Cumhurbaşkanı kullanır.", False, "bağımsız mahkemeler kullanır"),
      ("TBMM 600 milletvekilinden oluşur.", True, ""), ("Sivil toplum kuruluşları devlet kurumudur.", False, "gönüllülerce kurulur"), ("Güçler ayrılığı demokrasinin temel şartıdır.", True, ""),
      ("Medya kamuoyunun oluşmasında etkilidir.", True, ""), ("Yürütme yetkisi Cumhurbaşkanına aittir.", True, ""), ("Mahkemeler kararlarını Türk milleti adına verir.", True, ""),
      ("Kanunlar Anayasa'ya aykırı olabilir.", False, "Anayasa'ya aykırı olamaz"), ("Seçimlerde oy kullanmak bir vatandaşlık görevidir.", True, ""), ("Belediyeler yerel hizmetleri yürütür.", True, "")]
K1_K = L([("Kanun yapma yetkisi hangi kuruma aittir?", "TBMM", ["Cumhurbaşkanı", "Anayasa Mahkemesi", "Valilik"], "Yasama yetkisi TBMM'dedir."),
          ("Türkiye Büyük Millet Meclisi kaç milletvekilinden oluşur?", "600", ["450", "550", "500"], "TBMM'de 600 milletvekili vardır.")])
K1_Z = L([("Yasama, yürütme ve yargı yetkilerinin farklı organlarca kullanılmasının temel amacı nedir?", "Yetkilerin tek elde toplanmasını önleyip hak ve özgürlükleri korumak", ["Kararları geciktirmek", "Seçimleri kaldırmak", "Yalnızca bir organı güçlendirmek"], "Güçler ayrılığı keyfî yönetimi engeller."),
          ("Bir mahalledeki parkın yıkılmasına karşı imza toplayan bir dernek hangi unsura örnektir?", "Sivil toplum kuruluşu", ["Yürütme organı", "Yargı organı", "Yasama organı"], "STK'lar görüş ve öneri sunarak kararları etkiler.")])
K1_C = L([("Bir kanunun Anayasa'ya aykırı olduğu iddiasıyla iptal edilmesi hangi organın yetkisidir ve bu neyi gösterir?", "Yargı organının (Anayasa Mahkemesi); güçlerin birbirini denetlediğini", ["Yürütme organının; tek kişinin karar verdiğini", "Yasama organının; mahkemelerin olmadığını", "Belediyenin; yerel yönetimin üstün olduğunu"], "Denge ve denetim demokrasinin gereğidir."),
          ("Bir televizyon kanalında trafik kazalarıyla ilgili haberlerin artması sonrası hız sınırlarının düşürülmesi hangi süreci örneklendirir?", "Medyanın kamuoyunu, kamuoyunun da yönetimin kararlarını etkilemesi", ["Yargının kanun yapması", "Seçimlerin iptal edilmesi", "STK'ların devlet kurumu olması"], "Medya → kamuoyu → karar.")])
K[1] = {
 'kolay': uret(K1_K + [gs(GC, "“{x}” hangi güce (yetkiye) aittir?", ekstra=["Denetim"]), tn(KU, "“{t}”<br>Bu açıklama hangi kuruma aittir?", 'ku'), tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("Yönetim ve karar alma"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(GC, "Aşağıdakilerden hangisi {g} yetkisi kapsamındadır?", ad='gc2'), gs(STK, "“{x}” için hangisi doğrudur?", 'stk', ekstra=["uluslararası kuruluş", "siyasi parti"]), kv(KU, "{k} için hangisi doğrudur?", 'ku2'), kavram_s(F1), dogru_s(S1, YS("Yönetim ve karar alma"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(EU, "Aşağıdakilerden hangisi {g} değildir?", degil=True), gh(STK, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='stkd'), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=3),
}

# ---------------- K2 Haklar, sorumluluklar ve dijital vatandaşlık ----------------
HK = {"kişi hakkı": ["Yaşama hakkı", "Düşünce ve ifade özgürlüğü", "Konut dokunulmazlığı", "Kişi dokunulmazlığı", "Din ve vicdan özgürlüğü", "Haberleşme özgürlüğü"],
      "sosyal ve ekonomik hak": ["Eğitim hakkı", "Sağlık hakkı", "Çalışma hakkı", "Mülkiyet hakkı", "Sosyal güvenlik hakkı"],
      "siyasi hak": ["Seçme ve seçilme hakkı", "Dilekçe hakkı", "Siyasi parti kurma hakkı", "Kamu hizmetine girme hakkı"]}
DH = [("e-Devlet", "Belge alma, başvuru ve sorgulama yapılan devlet hizmet kapısı"), ("e-Nabız", "Kişisel sağlık kayıtlarına erişim sistemi"), ("MHRS", "Hastanelerden randevu alma sistemi"),
      ("e-Okul", "Öğrencinin not ve devamsızlık bilgilerinin takip edildiği sistem"), ("CİMER", "Vatandaşın şikâyet, istek ve önerilerini ilettiği iletişim merkezi")]
DV_ = {"dijital vatandaşlıkta doğru davranış": ["Şifreleri kimseyle paylaşmamak", "Bilgilerin doğruluğunu kaynaktan kontrol etmek", "Başkalarının özel fotoğraflarını izinsiz paylaşmamak", "Sosyal medyada saygılı dil kullanmak", "Telif haklarına saygı göstermek"],
       "dijital vatandaşlıkta yanlış davranış": ["Doğruluğu bilinmeyen haberleri yaymak", "e-Devlet şifresini arkadaşına vermek", "Başkasının adına sahte hesap açmak", "İnternette kişisel adresini herkesle paylaşmak", "Siber zorbalık yapmak"]}
F2 = [("Hak", "Kişilere hukuk tarafından tanınan yetki"), ("Özgürlük", "Başkalarına zarar vermeden istediğini yapabilme"), ("Sorumluluk", "Kişinin yerine getirmesi gereken görevler"),
      ("Dijital vatandaşlık", "Teknolojiyi bilinçli, güvenli ve sorumlu kullanma"), ("Dilekçe hakkı", "Vatandaşın istek ve şikâyetlerini yetkililere yazılı olarak bildirmesi"), ("Siber zorbalık", "İnternet ortamında başkasını rahatsız etme, tehdit ya da aşağılama")]
S2 = [("Eğitim hakkı sosyal ve ekonomik bir haktır.", True, ""), ("Seçme ve seçilme hakkı bir kişi hakkıdır.", False, "siyasi haktır"),
      ("e-Devlet şifresi kimseyle paylaşılmamalıdır.", True, ""), ("Vergi vermek bir vatandaşlık sorumluluğudur.", True, ""), ("Özgürlükler sınırsızdır.", False, "başkalarının haklarıyla sınırlıdır"),
      ("Anayasa temel hak ve özgürlükleri güvence altına alır.", True, ""), ("Konut dokunulmazlığı kişi haklarındandır.", True, ""), ("MHRS ile not ve devamsızlık bilgisi öğrenilir.", False, "hastane randevusu alınır"),
      ("Doğruluğu belirsiz haberleri paylaşmak sorumlu bir davranıştır.", False, "önce doğrulanmalıdır"), ("Haklarımızı kullanırken başkalarının haklarına saygı göstermeliyiz.", True, "")]
K2_K = L([("Sağlık ve çalışma hakları hangi hak grubunda yer alır?", "Sosyal ve ekonomik haklar", ["Kişi hakları", "Siyasi haklar", "Doğal haklar"], "Eğitim, sağlık, çalışma sosyal-ekonomik haklardır."),
          ("Hastaneden randevu almak için kullanılan sistem hangisidir?", "MHRS", ["e-Okul", "CİMER", "e-Nabız"], "Merkezi Hekim Randevu Sistemi.")])
K2_Z = L([("Bir öğrencinin, okul yönetimine kantin fiyatlarıyla ilgili yazılı başvuru yapması hangi hakkını kullandığını gösterir?", "Dilekçe hakkı", ["Konut dokunulmazlığı", "Mülkiyet hakkı", "Yaşama hakkı"], "İstek ve şikâyetleri yazılı bildirmek dilekçe hakkıdır."),
          ("“Herkes yüksek sesle müzik dinleyebilir.” diyerek gece komşularını rahatsız eden biri için hangisi söylenebilir?", "Özgürlüğünü başkalarının haklarını çiğneyecek şekilde kullanmaktadır.", ["Hakkını doğru kullanmaktadır.", "Siyasi hakkını kullanmaktadır.", "Bir sorumluluğu yerine getirmektedir."], "Özgürlük başkasının hakkının başladığı yerde biter.")])
K2_C = L([("Sosyal medyada “Okullar yarın tatil!” mesajı gören bir öğrencinin yapması gereken en doğru davranış hangisidir?", "Valilik ya da MEB gibi resmî kaynaklardan doğrulamak", ["Hemen herkese iletmek", "Mesajı yazana hakaret etmek", "Ertesi gün okula gitmemek"], "Bilgi resmî kaynaktan doğrulanmalıdır."),
          ("Devlet hizmetlerinin e-Devlet üzerinden sunulmasının vatandaşa sağladığı en önemli yarar hangisidir?", "Zaman ve emekten tasarruf ederek haklara kolay erişim", ["Hiçbir şifreye gerek kalmaması", "Vergilerin kaldırılması", "Seçimlerin yapılmaması"], "Dijitalleşme hizmetleri hızlandırır.")])
K[2] = {
 'kolay': uret(K2_K + [gs(HK, "“{x}” hangi hak grubundadır?", ekstra=["ekonomik sorumluluk"]), tn(DH, "“{t}” Bu hizmet hangisidir?", 'dh'), tanim_s(F2, bol=(0, 3)), dogru_s(S2, DS("Haklar ve sorumluluklar"))], 15, tavan=4),
 'zor': uret(K2_Z + [gh(HK, "Aşağıdakilerden hangisi bir {g}dır?".replace("{g}dır", "{g} örneğidir"), ad='hk2'), gh(DV_, "Aşağıdakilerden hangisi {g} örneğidir?"), kv(DH, "{k} ne için kullanılır?", 'dh2'), kavram_s(F2), dogru_s(S2, YS("Haklar ve dijital vatandaşlık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [gh(DV_, "Aşağıdakilerden hangisi {g} değildir?", degil=True), gh(HK, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='hkd'), oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(3, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Kanunları uygulama yetkisi hangi güce aittir?", "Yürütme", ["Yasama", "Yargı", "Medya"], "Yürütme kanunları uygular."),
                  ("Sağlık kayıtlarına erişmek için kullanılan sistem hangisidir?", "e-Nabız", ["e-Okul", "MHRS", "CİMER"], "e-Nabız kişisel sağlık kayıt sistemidir.")]) +
               [gs(GC, "“{x}” hangi yetki kapsamındadır?", 'gcU', ekstra=["Denetim"]), gs(HK, "“{x}” hangi grupta yer alır?", 'hkU', ekstra=["ekonomik sorumluluk"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), tn(KU, "“{t}” Bu hangi kurumdur?", 'kuU'), tn(DH, "“{t}” Bu hangi sistemdir?", 'dhU')], 20, tavan=4),
 'zor': uret(L([("Yerel yönetimlerin yöneticilerinin halk tarafından seçilmesi hangi ilkeyle ilgilidir?", "Demokrasi", ["Güçler birliği", "Monarşi", "Tek parti yönetimi"], "Seçim demokrasinin temelidir.")]) +
             [gh(GC, "Hangisi {g} yetkisine örnektir?", ad='gcU2'), gh(HK, "Hangisi bir {g} örneğidir?", ad='hkU2'), gh(DV_, "Hangisi {g} örneğidir?", ad='dvU'), gh(EU, "Hangisi {g} olarak gösterilebilir?", ad='euU'), kv(F1 + F2, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Demokrasiyle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Seçimlerde oy kullanmak hem hak hem sorumluluk olarak görülür. Bunun nedeni nedir?", "Oy vermek, vatandaşa tanınan bir yetkidir ve ülkenin geleceği için yerine getirilmesi gereken bir görevdir.", ["Oy vermek zorunlu bir vergidir.", "Oy vermek yalnızca yöneticilerin görevidir.", "Oy vermek yargı yetkisidir."], "Seçme hakkı siyasi bir haktır; kullanmak vatandaşlık sorumluluğudur."),
                  ("Bir sivil toplum kuruluşunun deprem bölgesine yardım toplaması ile valiliğin yardım koordinasyonu yapması arasındaki temel fark nedir?", "STK gönüllülük esasına dayanır; valilik bir devlet kurumudur.", ["İkisi de devlet kurumudur.", "Valilik gönüllülerce kurulmuştur.", "STK kanun yapar."], "STK'lar devlete bağlı değildir.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(GC, "Hangisi {g} yetkisine örnek değildir?", degil=True, ad='gcUd'), gh(DV_, "Hangisi {g} sayılmaz?", degil=True, ad='dvUd'), gh(HK, "Hangisi {g} değildir?", degil=True, ad='hkUd'), dogru_s(SU, YS("Yaşayan demokrasimiz"), yanlis=True)], 20, tavan=4),
}
