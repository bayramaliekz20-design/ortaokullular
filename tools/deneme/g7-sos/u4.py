# 7. sınıf Sosyal Bilgiler · 4. ünite: Yaşayan Demokrasimiz
# K1 Türkiye Cumhuriyeti'nin nitelikleri ve yönetim yapısı · K2 Demokrasinin gelişimi ve sorunları
K = {}

# ---------------- K1 Nitelikler ve yönetim ----------------
NT = [("Demokratik devlet", "Egemenliğin kayıtsız şartsız millete ait olduğu, yöneticilerin seçimle belirlendiği devlet"), ("Laik devlet", "Din ve devlet işlerinin birbirinden ayrı tutulduğu, din ve vicdan özgürlüğünün güvence altında olduğu devlet"),
      ("Sosyal devlet", "Vatandaşlarının refahını, sağlığını ve eğitimini gözeten, sosyal güvenlik sağlayan devlet"), ("Hukuk devleti", "Yönetenler dâhil herkesin kanunlara uymak zorunda olduğu, yargı denetimine açık devlet"),
      ("Cumhuriyet", "Milletin kendi kendini seçtiği temsilcilerle yönettiği yönetim biçimi"), ("Anayasa", "Devletin temel yapısını, organlarını ve vatandaşların temel hak ve ödevlerini belirleyen üstün hukuk kuralları")]
OR = {"yasama": ["TBMM'nin kanun yapması", "Kanunların değiştirilmesi ve kaldırılması", "Bütçenin kabul edilmesi", "Uluslararası anlaşmaların onaylanması"],
      "yürütme": ["Cumhurbaşkanının kanunları uygulatması", "Bakanlıkların hizmet yürütmesi", "Valilerin il yönetimi", "Cumhurbaşkanlığı kararnamesi çıkarılması"],
      "yargı": ["Mahkemelerin uyuşmazlıkları çözmesi", "Anayasa Mahkemesinin kanunları denetlemesi", "Yargıtay'ın kararları incelemesi", "Danıştay'ın idari davalara bakması"]}
MY = {"merkezî yönetim": ["Vali", "Kaymakam", "Bakanlıklar", "Cumhurbaşkanı", "İl millî eğitim müdürlüğü"], "yerel yönetim": ["Belediye başkanı", "Belediye meclisi", "Muhtar", "İl genel meclisi", "Köy ihtiyar heyeti"]}
SA = {"seçimle göreve gelir": ["Belediye başkanı", "Muhtar", "Milletvekili", "Cumhurbaşkanı", "Belediye meclis üyesi"], "atamayla göreve gelir": ["Vali", "Kaymakam", "Okul müdürü", "Hâkim", "Bakan"]}
S1 = [("Vali ve kaymakam atamayla göreve gelir.", True, ""), ("Belediye başkanı atamayla göreve gelir.", False, "seçimle göreve gelir"), ("Hukuk devletinde yöneticiler de kanunlara uymak zorundadır.", True, ""),
      ("Yasama yetkisi TBMM'ye aittir.", True, ""), ("Yargı yetkisi Cumhurbaşkanına aittir.", False, "bağımsız mahkemelere aittir"), ("Laiklik din ve vicdan özgürlüğünü güvence altına alır.", True, ""),
      ("Muhtar yerel yönetim birimidir.", True, ""), ("Anayasa diğer kanunlardan üstündür.", True, ""), ("Sosyal devlet vatandaşların refahıyla ilgilenmez.", False, "vatandaşların refahını gözetir"),
      ("Türkiye Cumhuriyeti demokratik, laik ve sosyal bir hukuk devletidir.", True, ""), ("Anayasa Mahkemesi kanunların anayasaya uygunluğunu denetler.", True, "")]
K1_K = L([("Kanun yapma yetkisi hangi kuruma aittir?", "TBMM", ["Cumhurbaşkanlığı", "Yargıtay", "Belediye"], "Yasama yetkisi TBMM'nindir.")])
K1_C = L([("Bir bakanlığın aldığı kararın mahkemede iptal edilebilmesi Türkiye Cumhuriyeti'nin hangi niteliğiyle doğrudan ilgilidir?", "Hukuk devleti", ["Laik devlet", "Sosyal devlet", "Üniter devlet"], "Hukuk devletinde idarenin işlemleri yargı denetimine açıktır."),
          ("Devlet gücünün yasama, yürütme ve yargı olarak ayrılmasının temel amacı nedir?", "Gücün tek elde toplanmasını önleyerek hak ve özgürlükleri korumak", ["Kanun yapımını yavaşlatmak", "Seçimleri kaldırmak", "Mahkemeleri hükûmete bağlamak"], "Kuvvetler ayrılığı demokrasinin güvencesidir.")])
K[1] = {
 'kolay': uret(K1_K + [tn(NT, "“{t}” hangi kavramdır?", 'nt', bol=(0, 4)), gs(MY, "{x} hangi yönetim birimindendir?", ekstra=["uluslararası örgüt", "sivil toplum kuruluşu"]), gs(SA, "{x} göreve nasıl gelir?", 'sa', ekstra=["miras yoluyla", "kura ile"]), dogru_s(S1, DS("Cumhuriyetin nitelikleri"))], 15, tavan=4),
 'zor': uret([kv(NT, "“{k}” için doğru açıklama hangisidir?", 'ntk'), gs(OR, "“{x}” hangi devlet gücüyle ilgilidir?", 'or', ekstra=["denetim", "yerel yönetim"]), gh(MY, "Aşağıdakilerden hangisi “{g}” birimidir?", ad='myg'), gh(SA, "Aşağıdakilerden hangisi “{g}”?", ad='sag'), dogru_s(S1, YS("Cumhuriyetin nitelikleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), gh(OR, "Aşağıdakilerden hangisi “{g}” ile ilgili değildir?", degil=True, ad='ord'), tn(NT, "“{t}” Bu açıklama hangi kavrama aittir?", 'ntc', bol=(4, None)), gh(SA, "Aşağıdakilerden hangisi “{g}” grubunda yer almaz?", degil=True, ad='sad')], 15, tavan=4),
}

# ---------------- K2 Demokrasinin gelişimi ----------------
OL = [(1808, "Sened-i İttifak"), (1839, "Tanzimat Fermanı"), (1856, "Islahat Fermanı"), (1876, "Kanun-ı Esasi ve I. Meşrutiyet"), (1908, "II. Meşrutiyet"), (1920, "TBMM'nin açılması"), (1923, "Cumhuriyetin ilanı"),
      (1930, "Kadınlara belediye seçimlerinde seçme ve seçilme hakkı"), (1934, "Kadınlara milletvekili seçme ve seçilme hakkı"), (1946, "Çok partili hayata geçiş")]
GL = [("Sened-i İttifak", "Padişahın yetkilerinin ilk kez sınırlandırıldığı belge (1808)"), ("Tanzimat Fermanı", "Kanun üstünlüğünün kabul edildiği belge (1839)"), ("Kanun-ı Esasi", "Osmanlı'nın ilk anayasası (1876)"),
      ("TBMM'nin açılması", "Millî egemenliğe dayalı meclisin kurulması (23 Nisan 1920)"), ("Cumhuriyetin ilanı", "Yönetim biçiminin cumhuriyet olarak belirlenmesi (29 Ekim 1923)"),
      ("Kadınlara milletvekili seçme ve seçilme hakkı", "Kadınların ulusal siyasete katılım hakkı kazanması (1934)"), ("Çok partili hayata geçiş", "Birden fazla siyasi partinin seçimlere katılmaya başlaması (1946)")]
SR = {"demokrasinin önündeki sorun": ["Darbe ve darbe girişimleri", "Terör ve şiddet", "Seçimlere düşük katılım", "Dezenformasyon", "Kutuplaşma ve nefret söylemi", "Hak ve özgürlük ihlalleri"],
      "demokrasiyi güçlendiren davranış": ["Seçimlerde oy kullanmak", "Farklı görüşlere saygı göstermek", "Haberleri doğrulayarak paylaşmak", "Sivil toplum kuruluşlarına katılmak", "Hak ve sorumlulukları bilmek", "Sorunları uzlaşma ve diyalogla çözmek"]}
S2 = [("TBMM 1920'de açıldı.", True, ""), ("Cumhuriyet 1920'de ilan edildi.", False, "1923'te ilan edildi"), ("Sened-i İttifak padişahın yetkilerini ilk kez sınırlayan belgedir.", True, ""),
      ("Türk kadını 1934'te milletvekili seçme ve seçilme hakkı kazandı.", True, ""), ("Çok partili hayata 1946'da geçildi.", True, ""), ("Seçimlere katılmamak demokrasiyi güçlendirir.", False, "katılım demokrasiyi güçlendirir"),
      ("15 Temmuz 2016 darbe girişimi halk tarafından engellendi.", True, ""), ("Kanun-ı Esasi Cumhuriyet döneminin ilk anayasasıdır.", False, "Osmanlı'nın ilk anayasasıdır"),
      ("Dezenformasyon demokrasi için bir tehdittir.", True, ""), ("I. Meşrutiyet ile ilk kez meclis açıldı.", True, "")]
K2_K = L([("Türkiye Büyük Millet Meclisi hangi tarihte açılmıştır?", "23 Nisan 1920", ["29 Ekim 1923", "19 Mayıs 1919", "30 Ağustos 1922"], "TBMM 23 Nisan 1920'de açıldı.")])
K2_C = L([("Türk kadınının seçme ve seçilme hakkını birçok Avrupa ülkesinden önce kazanması neyi gösterir?", "Cumhuriyetin eşitlik ve çağdaşlaşmaya verdiği önemi", ["Kadınların siyasete ilgisiz olduğunu", "Seçimlerin yapılmadığını", "Avrupa'nın daha demokratik olduğunu"], "1934'te kadınlara milletvekili seçme ve seçilme hakkı verildi."),
          ("Sened-i İttifak'tan çok partili hayata uzanan süreç bir bütün olarak neyi gösterir?", "Yönetime katılımın ve millî egemenliğin aşamalı olarak genişlediğini", ["Padişah yetkilerinin sürekli arttığını", "Demokrasinin bir anda kurulduğunu", "Halkın yönetime hiç katılmadığını"], "Demokrasi uzun bir gelişim sürecinin ürünüdür.")])
K[2] = {
 'kolay': uret(K2_K + [tn(GL, "“{t}” hangi gelişmedir?", 'gl', bol=(0, 4)), gs(SR, "“{x}” hangisine örnektir?", ekstra=["ekonomik kalkınma hamlesi", "coğrafi keşif"]), dogru_s(S2, DS("Demokrasinin gelişimi"))], 15, tavan=5),
 'zor': uret([kron_s(OL), kv(GL, "“{k}” için doğru açıklama hangisidir?", 'glk'), gh(SR, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S2, YS("Demokrasinin gelişimi"), yanlis=True), oncul_s(S2, 3)], 15, tavan=4),
 'cokzor': uret(K2_C + [kron_s(OL, 'kr2'), oncul_s(S2, 4), gh(SR, "Aşağıdakilerden hangisi “{g}” sayılmaz?", degil=True, ad='srd'), tn(GL, "“{t}” Bu açıklama hangi gelişmeye aittir?", 'glc', bol=(4, None)), dogru_s(S2, YS("Demokrasi"), yanlis=True)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret([tn(NT, "Tanım: “{t}”<br>Bu tanım hangi kavrama aittir?", 'ntU'), tn(GL, "Açıklama: “{t}”<br>Bu açıklama hangi gelişmeyle ilgilidir?", 'glU'), gs(MY, "{x} hangi yönetim birimindendir?", 'myU', ekstra=["uluslararası örgüt", "sivil toplum kuruluşu"]), gs(SA, "{x} göreve nasıl gelir?", 'saU', ekstra=["miras yoluyla", "kura ile"]), dogru_s(SU, DS("Demokrasimiz"))], 20, tavan=4),
 'zor': uret([kron_s(OL, 'krU'), gs(OR, "“{x}” hangi devlet gücüdür?", 'orU', ekstra=["denetim", "yerel yönetim"]), kv(NT, "“{k}” nedir?", 'ntkU'), gh(SR, "Hangisi “{g}” örneğidir?", ad='srU'), kv(GL, "“{k}” nedir?", 'glkU'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([kron_s(OL, 'krU2'), oncul_s(SU, 4, "Demokrasiyle ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Yaşayan demokrasimiz"), yanlis=True), gh(OR, "Hangisi “{g}” ile ilgili değildir?", degil=True, ad='orUd'), gh(SR, "Hangisi “{g}” sayılmaz?", degil=True, ad='srUd'), gh(MY, "Hangisi “{g}” birimi değildir?", degil=True, ad='myUd')], 20, tavan=4),
}
