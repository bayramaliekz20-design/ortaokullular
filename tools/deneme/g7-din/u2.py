# 7. sınıf Din Kültürü · 2. ünite: Hac, Umre ve Kurban
# K1 Hac ve umre · K2 Kurban ibadeti
K = {}

# ---------------- K1 ----------------
HT = [("İhram", "Hacca ya da umreye niyet edip belirli kıyafete bürünmek"), ("Arafat vakfesi", "Arefe günü Arafat'ta bir süre bulunmak"), ("Ziyaret tavafı", "Kâbe'nin etrafında yedi kez dönmek"),
      ("Sa'y", "Safa ile Merve tepeleri arasında yedi kez gidip gelmek"), ("Şeytan taşlama", "Mina'da cemrelere taş atmak"), ("Telbiye", "“Lebbeyk Allahümme lebbeyk…” diye dua etmek"),
      ("Umre", "Belirli günlerle sınırlı olmadan yapılan Kâbe ziyareti"), ("Mikat", "Hacıların ihrama girdiği sınır noktaları")]
HG = {"haccın farzı": ["İhram", "Arafat vakfesi", "Ziyaret tavafı"], "haccın diğer uygulamaları (vacip ve sünnetler)": ["Sa'y", "Şeytan taşlama", "Telbiye", "Müzdelife vakfesi", "Kurban kesmek (temettu ve kıran haccında)"]}
HU = {"yalnız hacda yapılır": ["Arafat vakfesi", "Şeytan taşlama", "Belirli günlerde (Zilhicce ayında) yapılması", "Müzdelife vakfesi"],
      "hem hacda hem umrede yapılır": ["İhrama girmek", "Kâbe'yi tavaf etmek", "Safa ile Merve arasında sa'y yapmak", "Telbiye getirmek"]}
S1 = [("Hac İslam'ın beş şartından biridir.", True, ""), ("Hac her yıl yapılması gereken bir ibadettir.", False, "gücü yetene ömürde bir kez farzdır"), ("Haccın farzları ihram, Arafat vakfesi ve ziyaret tavafıdır.", True, ""),
      ("Umre yalnızca Zilhicce ayında yapılabilir.", False, "yılın her zamanı yapılabilir"), ("Sa'y Safa ile Merve arasında yapılır.", True, ""), ("Arafat vakfesi umrenin farzıdır.", False, "umrede vakfe yoktur"),
      ("Mikat hacıların ihrama girdiği sınır noktalarıdır.", True, ""), ("Tavaf Kâbe'nin etrafında yedi kez dönmektir.", True, ""), ("Hac, gücü yeten Müslümana farzdır.", True, ""), ("Şeytan taşlama Arafat'ta yapılır.", False, "Mina'da yapılır")]
K1_K = L([("Kâbe'nin etrafında yedi kez dönmeye ne ad verilir?", "Tavaf", ["Sa'y", "Vakfe", "Telbiye"], "Tavaf: Kâbe'nin etrafında yedi şavt.")])
K1_C = L([("Bir Müslüman Ramazan ayında Mekke'ye gidip ihrama girmiş, Kâbe'yi tavaf etmiş ve sa'y yapmıştır. Arafat'ta vakfe yapmamıştır. Bu kişinin yaptığı ibadet hangisidir?", "Umre", ["Hac", "Kurban", "İtikâf"], "Arafat vakfesi olmadan ve hac günleri dışında yapılan ziyaret umredir."),
          ("Hac ibadetinde zengin-fakir herkesin aynı sade ihram kıyafetini giymesi en çok hangi değeri öne çıkarır?", "İnsanların Allah katında eşit olduğu bilincini", ["Zenginliğin üstünlük olduğunu", "Gösterişin önemli olduğunu", "Sadece zenginlerin ibadet edebileceğini"], "İhram eşitlik ve sadeliği simgeler.")])
K[1] = {
 'kolay': uret(K1_K + [tn(HT, "“{t}” hangi kavramla ifade edilir?", 'ht', bol=(0, 5)), gs(HU, "“{x}” hangisine örnektir?", ekstra=["yalnız kurban ibadetinde yapılır", "namazın farzıdır"]), dogru_s(S1, DS("Hac ve umre"))], 15, tavan=5),
 'zor': uret([kv(HT, "“{k}” ne demektir?", 'htk'), gs(HG, "“{x}” hangisine girer?", 'hg', ekstra=["orucun farzı", "zekâtın şartı"]), tn(HT, "“{t}” hangi terimin anlamıdır?", 'ht2', bol=(5, None)), dogru_s(S1, YS("Hac ve umre"), yanlis=True), oncul_s(S1, 3)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1, 4), gh(HU, "Aşağıdakilerden hangisi “{g}” grubunda yer almaz?", degil=True, ad='hud'), gh(HG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='hgd'), kv(HT, "Hac ve umrede “{k}” uygulaması nedir?", 'htc'), dogru_s(S1, YS("Hac"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 ----------------
KF = {"kurbanın bireysel ve toplumsal faydası": ["Allah'a şükür bilinci kazandırır", "Teslimiyet duygusunu güçlendirir", "Paylaşma ve yardımlaşmayı artırır", "Yoksulları sevindirir", "Akraba ve komşu ilişkilerini güçlendirir"],
      "kurbanın amacıyla bağdaşmayan davranış": ["Etin tamamını yoksullardan saklamak", "Kurbanı gösteriş için kesmek", "Hayvana eziyet etmek", "Çevreyi kirletecek şekilde kesim yapmak"]}
HY = [("Koyun", "1 kişi adına"), ("Keçi", "1 kişi adına"), ("Sığır", "7 kişiye kadar ortak"), ("Deve", "7 kişiye kadar ortak")]
def hy_s(R):
    h, d = R.choice(HY); s_ = R.choice(["Kurban edilen bir {h} kaç kişi adına kesilebilir?", "Bir {h} kurban olarak kaç kişi adına kesilebilir?"])
    if ('hy', h, s_) in KUL: raise Atla
    KUL.add(('hy', h, s_))
    return q(s_.format(h=h.lower()), d, sec(R, d, ["1 kişi adına", "7 kişiye kadar ortak", "3 kişiye kadar ortak", "10 kişiye kadar ortak"]), "Koyun ve keçi bir kişi; sığır ve deve yedi kişiye kadar ortak kesilebilir.")
KS = [("Kâfirûn suresi Kur'an'ın 109. suresidir.", True, ""), ("Kâfirûn suresi Mekke'de inmiştir.", True, ""), ("Kâfirûn suresi dinde zorlama olmadığını öğretir.", True, ""), ("Kâfirûn suresi 3 ayettir.", False, "6 ayettir")]
S2 = [("Kurbanın tarihi Hz. İbrahim ve Hz. İsmail'e dayanır.", True, ""), ("Hanefi mezhebine göre kurban, dinen zengin sayılan Müslümana vaciptir.", True, ""), ("Kurban Ramazan Bayramı'nda kesilir.", False, "Kurban Bayramı'nda kesilir"),
      ("Etin üçte birinin yoksullara verilmesi tavsiye edilir.", True, ""), ("Bir koyun yedi kişi adına kesilebilir.", False, "bir kişi adına"), ("Hac suresi 37. ayete göre Allah'a ulaşan takvadır.", True, ""),
      ("Kurban paylaşma ve yardımlaşmayı güçlendirir.", True, ""), ("Kurban yalnızca etin satılması amacıyla kesilir.", False, "Allah'a yaklaşmak amacıyla kesilir"), ("Kurban yalnızca Mekke'de kesilebilir.", False, "Müslümanlar bulundukları yerde kesebilir"), ("Kurban kesmek haccın farzlarındandır.", False, "haccın farzları ihram, vakfe ve tavaftır"), ("Kurban Bayramı günlerinde kesilir.", True, "")] + KS
K2_K = L([("Kurban ibadetinin tarihi hangi peygamberlere dayanır?", "Hz. İbrahim ve Hz. İsmail", ["Hz. Musa ve Hz. Harun", "Hz. Nuh ve Hz. Hud", "Hz. Davud ve Hz. Süleyman"], "Kurbanın kökeni Hz. İbrahim'in teslimiyetine dayanır.")])
K2_C = L([("“Onların ne etleri ne de kanları Allah'a ulaşır; fakat O'na sizin takvanız ulaşır.” (Hac, 37) Bu ayete göre kurbanda asıl önemli olan nedir?", "Samimi niyet ve Allah'a saygı (takva)", ["Hayvanın büyüklüğü", "Kesilen hayvan sayısı", "Etin miktarı"], "Ayet, kurbanda niyet ve takvanın önemini vurgular."),
          ("Kurbanını bir hayır kurumu aracılığıyla ihtiyaç sahibi bölgelerde kestiren bir ailenin bu davranışı kurbanın hangi yönünü öne çıkarır?", "Paylaşma ve yardımlaşma", ["Gösteriş", "İsraf", "Ticaret"], "Kurban yoksulların sevindirilmesini amaçlar.")])
K2_C += L([("Kurban etinin üçte birinin ailede bırakılıp üçte birinin akraba ve komşulara, üçte birinin yoksullara dağıtılmasının tavsiye edilmesi neyi amaçlar?", "Kurbanın faydasının toplumun farklı kesimlerine ulaşmasını", ["Etin uzun süre saklanmasını", "Kurbanın satılmasını", "Yalnızca ailenin ihtiyacının karşılanmasını"], "Paylaşım dengesi toplumsal dayanışmayı sağlar.")])
K[2] = {
 'kolay': uret(K2_K + [hy_s, gs(KF, "“{x}” hangisine örnektir?", ekstra=["haccın farzı", "namazın şartı"]), dogru_s(S2, DS("Kurban"))], 15, tavan=5),
 'zor': uret([hy_s, gh(KF, "Aşağıdakilerden hangisi “{g}” kapsamındadır?"), dogru_s(S2, YS("Kurban"), yanlis=True), oncul_s(S2, 3), dogru_s(KS, "Kâfirûn suresiyle ilgili hangisi doğrudur?")], 15, tavan=4),
 'cokzor': uret(K2_C + [oncul_s(S2, 4), gh(KF, "Aşağıdakilerden hangisi “{g}” sayılmaz?", degil=True, ad='kfd'), hy_s, dogru_s(S2, YS("Kurban ibadeti"), yanlis=True)], 15, tavan=5),
}

SU = S1 + S2 + [("Umre yapan kişi Arafat'ta vakfe yapmak zorundadır.", False, "umrede vakfe yoktur"), ("Hac ibadeti Kâbe ve çevresindeki kutsal yerlerde yapılır.", True, ""),
                ("Telbiye kurban keserken okunan duadır.", False, "hac ve umrede “Lebbeyk…” diye yapılan duadır"), ("Sığır kurbanına en fazla yedi kişi ortak olabilir.", True, ""), ("Hac, malî ve bedenî bir ibadettir.", True, "")]
UC = L([("Hac ve kurban ibadetlerinin ortak özelliği aşağıdakilerden hangisidir?", "İkisinin de Kurban Bayramı günleriyle ilişkili olması", ["İkisinin de her gün yapılması", "İkisinin de yalnızca Mekke'de yapılabilmesi", "İkisinin de bedenle yapılan namaz türü olması"], "Hac Zilhicce'de yapılır; kurban da Kurban Bayramı günlerinde kesilir."),
        ("Hz. İbrahim'in Allah'ın emrine boyun eğmesi ve Hz. İsmail'in sabrı, kurban ibadetinde özellikle hangi değeri hatırlatır?", "Allah'a teslimiyet", ["Gösteriş", "Rekabet", "Kibir"], "Kurban teslimiyet bilincini simgeler.")])
U = {
 'kolay': uret([tn(HT, "Açıklama: “{t}”<br>Bu açıklama hangi terime aittir?", 'htU'), gs(HU, "“{x}” hangisidir?", 'huU', ekstra=["yalnız kurban ibadetinde yapılır", "namazın farzıdır"]), gs(KF, "“{x}” hangisidir?", 'kfU', ekstra=["haccın farzı", "namazın şartı"]), dogru_s(SU, DS("Hac, umre ve kurban")), gs(HG, "“{x}” → Bu uygulama hangisidir?", 'hgU0', ekstra=["orucun farzı", "zekâtın şartı"])], 20, tavan=4),
 'zor': uret([kv(HT, "“{k}” hangi uygulamadır?", 'htkU'), gs(HG, "“{x}” hangi gruptadır?", 'hgU', ekstra=["orucun farzı", "zekâtın şartı"]), gh(HU, "Hangisi “{g}”?", ad='huUg'), gh(KF, "Hangisi “{g}” örneğidir?", ad='kfUg'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "Hac, umre ve kurbanla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Hac, umre ve kurban"), yanlis=True), gh(HU, "Hangisi “{g}” değildir?", degil=True, ad='huUd'), gh(HG, "Hangisi “{g}” değildir?", degil=True, ad='hgUd'), gh(KF, "Hangisi “{g}” sayılmaz?", degil=True, ad='kfUd')] + UC, 20, tavan=4),
}
