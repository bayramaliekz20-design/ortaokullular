# 7. sınıf Sosyal Bilgiler · 3. ünite: Ortak Mirasımız
# K1 Osmanlı'nın cihan devleti olması · K2 Değişen dünya ve Osmanlı yenilikleri · K3 Osmanlı kültür ve medeniyeti
K = {}

# ---------------- K1 Cihan devleti ----------------
PO = [("İstimalet", "Fethedilen yerlerde halka hoşgörü ve adaletle davranarak gönüllerini kazanma politikası"), ("İskân", "Fethedilen bölgelere Türkmen nüfusunun yerleştirilmesi politikası"),
      ("Devşirme", "Hristiyan ailelerin çocuklarının eğitilerek devlet ve orduda görevlendirilmesi sistemi"), ("Tımar sistemi", "Toprakların gelirinin asker yetiştirme karşılığında sipahilere verildiği düzen"),
      ("Gaza ve cihat", "Fetihleri dinî ve manevi bir görev olarak görme anlayışı"), ("Ahilik", "Esnaf ve zanaatkârların dayanışmasını ve iş ahlakını düzenleyen teşkilat")]
FT = [("İstanbul'un fethi", 1453, "Fatih Sultan Mehmet", "Bizans yıkıldı; Orta Çağ kapanıp Yeni Çağ başladı"), ("Mercidabık ve Ridaniye savaşları", 1517, "Yavuz Sultan Selim", "Memlükler yıkıldı; halifelik Osmanlı'ya geçti"),
      ("Mohaç Meydan Muharebesi", 1526, "Kanuni Sultan Süleyman", "Macaristan Osmanlı egemenliğine girdi"), ("Preveze Deniz Savaşı", 1538, "Kanuni Sultan Süleyman", "Akdeniz bir Türk gölü hâline geldi"),
      ("Kosova Savaşı (I.)", 1389, "I. Murat", "Balkanlarda Osmanlı egemenliği güçlendi"), ("Bursa'nın fethi", 1326, "Orhan Bey", "Bursa başkent oldu"), ("Çaldıran Savaşı", 1514, "Yavuz Sultan Selim", "Doğu Anadolu'da Safevi tehdidi azaldı"),
      ("Koyunhisar (Bafeus) Savaşı", 1302, "Osman Bey", "Bizans'a karşı ilk önemli zafer kazanıldı")]
def ft_s(R):
    o, y, p, s = R.choice(FT); tip = R.choice(['p', 's'])
    if ('ft', o, tip) in KUL: raise Atla
    KUL.add(('ft', o, tip))
    if tip == 'p': return q(f"{o} ({y}) hangi Osmanlı padişahı ya da beyi döneminde gerçekleşmiştir?", p, sec(R, p, sorted({x[2] for x in FT if x[2] != p})), f"{o}: {p} dönemi; {s}.")
    return q(f"{o} ({y}) sonucunda hangisi gerçekleşmiştir?", s, sec(R, s, [x[3] for x in FT if x[3] != s]), f"{o}: {s}.")
OL1 = [(1299, "Osmanlı Beyliği'nin kurulması"), (1326, "Bursa'nın fethi"), (1389, "I. Kosova Savaşı"), (1453, "İstanbul'un fethi"), (1514, "Çaldıran Savaşı"), (1517, "Ridaniye Savaşı ve halifeliğin geçmesi"), (1526, "Mohaç Meydan Muharebesi"), (1538, "Preveze Deniz Savaşı")]
S1 = [("Osmanlı Beyliği 1299'da Söğüt-Domaniç çevresinde kuruldu.", True, ""), ("Halifelik Kanuni Sultan Süleyman döneminde Osmanlı'ya geçti.", False, "Yavuz Sultan Selim döneminde geçti"),
      ("İstanbul'un fethiyle Orta Çağ kapandı.", True, ""), ("İstimalet, fethedilen yerlerde halkın gönlünü kazanma politikasıdır.", True, ""), ("İskân politikası gönül kazanma anlamına gelir.", False, "Türkmen nüfusunun yerleştirilmesidir"),
      ("Preveze Deniz Savaşı ile Akdeniz'de Osmanlı üstünlüğü sağlandı.", True, ""), ("Osmanlı Devleti kuruluşundan itibaren bir imparatorluktur.", False, "bir beylikten cihan devletine dönüşmüştür"),
      ("Fatih Sultan Mehmet İstanbul'u fethetmiştir.", True, ""), ("Mohaç Savaşı ile Macaristan Osmanlı egemenliğine girdi.", True, ""), ("Tımar sistemi ordunun ihtiyacı olan atlı askerlerin yetiştirilmesini sağlıyordu.", True, "")]
K1_K = L([("Osmanlı Beyliği'nin kurucusu kimdir?", "Osman Bey", ["Orhan Bey", "Ertuğrul Gazi", "I. Murat"], "1299'da Osman Bey kurdu.")])
K1_C = L([("Osmanlı'nın fethettiği yerlerde halkı dinî inançlarında serbest bırakması ve adaletli yönetmesi hangi sonucu doğurmuştur?", "Yerel halkın Osmanlı yönetimini benimsemesi ve devletin kalıcı olması", ["Halkın sürekli isyan etmesi", "Fethedilen toprakların hemen kaybedilmesi", "Ticaretin durması"], "İstimalet politikası kalıcılığı sağladı."),
          ("İstanbul'un fethinin dünya tarihi açısından önemi hangisidir?", "Orta Çağ'ın kapanıp Yeni Çağ'ın başlaması", ["Coğrafi Keşiflerin sona ermesi", "Osmanlı'nın kurulması", "Haçlı Seferlerinin başlaması"], "1453 bir çağ dönüm noktası kabul edilir.")])
K[1] = {
 'kolay': uret(K1_K + [tn(PO, "“{t}” hangi Osmanlı politikası ya da kurumudur?", 'po', bol=(0, 4)), ft_s, dogru_s(S1, DS("Osmanlı'nın yükselişi"))], 15, tavan=5),
 'zor': uret([ft_s, kv(PO, "“{k}” için doğru açıklama hangisidir?", 'pok'), kron_s(OL1), dogru_s(S1, YS("Osmanlı'nın yükselişi"), yanlis=True), oncul_s(S1, 3)], 15, tavan=4),
 'cokzor': uret(K1_C + [kron_s(OL1, 'kr1c'), oncul_s(S1, 4), ft_s, tn(PO, "“{t}” Bu açıklama hangisine aittir?", 'poc', bol=(4, None)), dogru_s(S1, YS("Osmanlı Devleti"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 Yenilikler ----------------
YN = [("Lale Devri", "İbrahim Müteferrika'nın ilk Türk matbaasını kurması; Avrupa'ya geçici elçiler gönderilmesi"), ("III. Selim", "Nizam-ı Cedit ordusunun kurulması; Avrupa başkentlerinde daimi elçilikler açılması"),
      ("II. Mahmut", "Yeniçeri Ocağı'nın kaldırılması (1826); ilk resmî gazete Takvim-i Vekayi'nin çıkarılması"), ("Tanzimat Fermanı (1839)", "Kanun üstünlüğünün kabul edilmesi; can, mal ve namus güvencesi"),
      ("I. Meşrutiyet (1876)", "İlk anayasa Kanun-ı Esasi'nin ilan edilmesi ve meclisin açılması"), ("Sened-i İttifak (1808)", "Padişahın yetkilerinin ilk kez sınırlandırılması")]
AV = [("Coğrafi Keşifler", "Ticaret yollarının değişmesi ve sömürgeciliğin başlaması"), ("Rönesans", "Bilim ve sanatta yeniden doğuş; özgür düşüncenin gelişmesi"), ("Reform", "Avrupa'da kilisenin otoritesinin sarsılması ve mezhep ayrılıkları"),
      ("Sanayi Devrimi", "Makineli üretime geçilmesi; hammadde ve pazar ihtiyacının artması"), ("Fransız İhtilali", "Milliyetçilik, eşitlik ve özgürlük fikirlerinin yayılması"), ("Matbaanın yaygınlaşması", "Bilginin hızla çoğaltılıp yayılması")]
YA = {"askerî alanda yenilik": ["Nizam-ı Cedit ordusu", "Asakir-i Mansure-i Muhammediye", "Mühendishane-i Bahr-i Hümayun", "Humbaracı Ocağı"],
      "eğitim ve kültür alanında yenilik": ["İlk Türk matbaası", "Takvim-i Vekayi gazetesi", "Mekteb-i Tıbbiye", "Rüştiyeler"],
      "yönetim ve hukuk alanında yenilik": ["Sened-i İttifak", "Tanzimat Fermanı", "Kanun-ı Esasi", "Daimi elçilikler"]}
OL2 = [(1727, "İlk Türk matbaasının kurulması"), (1793, "Nizam-ı Cedit ordusunun kurulması"), (1808, "Sened-i İttifak"), (1826, "Yeniçeri Ocağı'nın kaldırılması"), (1831, "Takvim-i Vekayi'nin yayımlanması"), (1839, "Tanzimat Fermanı"), (1856, "Islahat Fermanı"), (1876, "Kanun-ı Esasi ve I. Meşrutiyet")]
S2 = [("Nizam-ı Cedit III. Selim döneminde kurulmuştur.", True, ""), ("Yeniçeri Ocağı'nı III. Selim kaldırmıştır.", False, "II. Mahmut kaldırmıştır"), ("İlk Türk matbaasını İbrahim Müteferrika kurmuştur.", True, ""),
      ("Sanayi Devrimi Avrupa'da hammadde ve pazar ihtiyacını artırmıştır.", True, ""), ("Fransız İhtilali ile yayılan milliyetçilik çok uluslu Osmanlı'yı olumsuz etkilemiştir.", True, ""),
      ("Kanun-ı Esasi Osmanlı'nın ilk anayasasıdır.", True, ""), ("Coğrafi Keşifler Osmanlı ekonomisini güçlendirmiştir.", False, "ticaret yollarının değişmesiyle olumsuz etkilemiştir"),
      ("Tanzimat Fermanı kanun üstünlüğünü kabul etmiştir.", True, ""), ("Lale Devri'nde Avrupa'ya daimi elçilikler açılmıştır.", False, "geçici elçiler gönderilmiştir; daimi elçilikler III. Selim dönemindedir"), ("Sened-i İttifak padişahın yetkilerini ilk kez sınırlamıştır.", True, "")]
K2_K = L([("Yeniçeri Ocağı'nı kaldıran Osmanlı padişahı kimdir?", "II. Mahmut", ["III. Selim", "Fatih Sultan Mehmet", "Kanuni Sultan Süleyman"], "1826'da kaldırıldı (Vaka-i Hayriye).")])
K2_C = L([("Osmanlı Devleti'nin 18. yüzyıldan itibaren Avrupa'yı örnek alan yenilikler yapmasının temel nedeni nedir?", "Avrupa karşısında askerî ve ekonomik açıdan geri kalmaya başlaması", ["Avrupa'dan yardım istemesi", "Toprak kazanmak istememesi", "Halkın yenilik istememesi"], "Yenilikler devletin güçlenmesi amacını taşır."),
          ("Matbaanın Osmanlı'ya Avrupa'dan yaklaşık 250 yıl sonra gelmesinin en önemli sonucu hangisidir?", "Bilginin yayılmasının gecikmesi ve bilimsel gelişmede geri kalınması", ["Hattatlığın tamamen yok olması", "Avrupa'nın gerilemesi", "Osmanlı'nın sanayileşmesi"], "Basılı kitap bilgiyi hızlı yayar.")])
K[2] = {
 'kolay': uret(K2_K + [tn(YN, "“{t}” hangi dönem ya da gelişmeyle ilgilidir?", 'yn', bol=(0, 4)), gs(YA, "“{x}” hangisine örnektir?", ekstra=["tarım alanında yenilik"]), tn(AV, "“{t}” Avrupa'daki hangi gelişmenin sonucudur?", 'av', bol=(0, 4)), dogru_s(S2, DS("Osmanlı yenilikleri"))], 15, tavan=4),
 'zor': uret([kv(YN, "“{k}” ile ilgili hangisi doğrudur?", 'ynk'), kv(AV, "“{k}” gelişmesinin sonucu hangisidir?", 'avk'), kron_s(OL2), gh(YA, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S2, YS("Osmanlı yenilikleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [kron_s(OL2, 'kr2c'), oncul_s(S2), oncul_s(S2, 4), gh(YA, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='yad'), tn(YN, "“{t}” Bu gelişme hangisine aittir?", 'ync', bol=(4, None)), tn(AV, "“{t}” hangi gelişmeyle ilgilidir?", 'avc', bol=(4, None))], 15, tavan=3),
}

# ---------------- K3 Kültür ve medeniyet ----------------
SN = [("Hat", "Arap harfleriyle yapılan güzel yazı sanatı"), ("Tezhip", "Kitap sayfalarını altın yaldız ve boyayla süsleme sanatı"), ("Ebru", "Su üzerine serpilen boyaların kâğıda aktarılmasıyla yapılan süsleme sanatı"),
      ("Minyatür", "Kitaplarda olayları anlatan küçük boyutlu resim sanatı"), ("Çini", "Seramik üzerine desen yapılarak sırlanması sanatı (İznik ve Kütahya ünlüdür)"), ("Kaligrafi", "Yazıyı estetik biçimde yazma sanatının genel adı"),
      ("Karagöz", "Deriden yapılmış tasvirlerin perdeye yansıtılmasıyla oynanan gölge oyunu"), ("Meddah", "Tek kişinin hikâye anlattığı geleneksel halk tiyatrosu")]
KS = [("Mimar Sinan", "Osmanlı'nın en büyük mimarı; Süleymaniye ve Selimiye camileri"), ("Piri Reis", "Kitab-ı Bahriye ve Amerika'yı gösteren dünya haritası (1513)"), ("Evliya Çelebi", "Seyahatname adlı gezi eseri"),
      ("Katip Çelebi", "Keşfü'z-Zünun ve Cihannüma adlı bilim ve coğrafya eserleri"), ("Ali Kuşçu", "Fatih döneminde astronomi ve matematik çalışmaları"), ("Hezarfen Ahmet Çelebi", "Galata Kulesi'nden uçma denemesi"),
      ("Matrakçı Nasuh", "Şehirleri ayrıntılı gösteren minyatürleri ve matematik çalışmaları"), ("Takiyüddin", "İstanbul'da gözlemevi kuran astronom")]
ES = {"Mimar Sinan'ın eseri": ["Selimiye Camii (Edirne)", "Süleymaniye Camii (İstanbul)", "Şehzade Camii", "Mihrimah Sultan Camii", "Sokullu Mehmet Paşa Camii"],
      "Mimar Sinan'a ait olmayan yapı": ["Sultanahmet Camii (Mimar Mehmet Ağa)", "Topkapı Sarayı", "Dolmabahçe Sarayı", "Yeşil Cami (Bursa)", "Ayasofya (Bizans yapısı)"]}
VK = {"vakıf hizmeti": ["İmaret (aşevi)", "Darüşşifa (hastane)", "Kervansaray", "Çeşme ve sebil", "Medrese", "Kütüphane", "Köprü"], "ticari yapı": ["Bedesten", "Han", "Arasta"]}
S3 = [("Selimiye Camii Edirne'dedir.", True, ""), ("Süleymaniye Camii Edirne'dedir.", False, "İstanbul'dadır"), ("Ebru su üzerinde boyayla yapılır.", True, ""), ("Tezhip, altın yaldızlı süslemedir.", True, ""),
      ("Mimar Sinan Selimiye Camii'ni ustalık eseri olarak görmüştür.", True, ""), ("Piri Reis Seyahatname'nin yazarıdır.", False, "Seyahatname Evliya Çelebi'nindir"), ("Vakıflar eğitim, sağlık ve sosyal yardım hizmeti sunmuştur.", True, ""),
      ("Karagöz bir gölge oyunudur.", True, ""), ("Osmanlı'da medreseler eğitim kurumudur.", True, ""), ("Çini sanatında İznik ve Kütahya önemli merkezlerdir.", True, ""), ("Minyatür büyük duvar resmidir.", False, "küçük boyutlu kitap resmidir")]
K3_K = L([("Osmanlı'nın en büyük mimarı olarak bilinen ve Selimiye Camii'ni yapan kişi kimdir?", "Mimar Sinan", ["Piri Reis", "Evliya Çelebi", "Katip Çelebi"], "Selimiye onun ustalık eseridir.")])
K3_C = L([("Osmanlı'da vakıfların yol, köprü, çeşme ve aşevi yaptırması hangi anlayışın ürünüdür?", "Toplumsal dayanışma ve yardımlaşma", ["Askerî fetih", "Vergi toplama", "Sömürgecilik"], "Vakıflar kamu hizmetini gönüllü olarak üstlenmiştir."),
          ("Piri Reis'in 1513 tarihli haritasının bugün bile önemli sayılmasının nedeni nedir?", "Amerika kıtasını gösteren en eski haritalardan biri olması", ["İlk Türk matbaasında basılması", "Yalnızca Anadolu'yu göstermesi", "Hiç yanlışı olmaması"], "Harita döneminin coğrafi bilgisini yansıtır.")])
K[3] = {
 'kolay': uret(K3_K + [tn(SN, "“{t}” hangi geleneksel sanattır?", 'sn', bol=(0, 5)), tn(KS, "“{t}” kime aittir?", 'ks', bol=(0, 4)), gs(ES, "{x} için hangisi doğrudur?", 'es', ekstra=["Selçuklu kervansarayı", "Cumhuriyet dönemi yapısı"]), dogru_s(S3, DS("Osmanlı kültürü"))], 15, tavan=4),
 'zor': uret([kv(SN, "“{k}” sanatı için doğru açıklama hangisidir?", 'snk'), kv(KS, "{k} ile ilgili hangisi doğrudur?", 'ksk'), gs(VK, "“{x}” hangisine örnektir?", 'vk', ekstra=["askerî kurum", "saray birimi"]), gh(ES, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S3, YS("Osmanlı kültürü"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K3_C + [oncul_s(S3), oncul_s(S3, 4), tn(SN, "“{t}” Bu açıklama hangi sanata aittir?", 'snc', bol=(5, None)), tn(KS, "“{t}” Bu katkı kime aittir?", 'ksc', bol=(4, None)), gh(VK, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='vkd')], 15, tavan=4),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([ft_s, tn(PO, "“{t}” hangisidir?", 'poU'), tn(YN, "“{t}” hangi dönemle ilgilidir?", 'ynU'), tn(SN, "“{t}” hangi sanattır?", 'snU'), tn(KS, "“{t}” kime aittir?", 'ksU'), dogru_s(SU, DS("Osmanlı Devleti"))], 20, tavan=4),
 'zor': uret([ft_s, kron_s(OL1 + OL2, 'krU'), kv(AV, "“{k}” gelişmesinin sonucu hangisidir?", 'avU'), gh(YA, "Hangisi “{g}” örneğidir?", ad='yaU'), gh(ES, "Hangisi “{g}” örneğidir?", ad='esU'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([kron_s(OL1 + OL2, 'krU2'), oncul_s(SU, 4, "Osmanlı Devleti ile ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Ortak mirasımız"), yanlis=True), gh(YA, "Hangisi “{g}” değildir?", degil=True, ad='yaUd'), tn(SN, "“{t}” Bu açıklama hangi sanata aittir?", 'snUc'), gh(VK, "Hangisi “{g}” değildir?", degil=True, ad='vkUd'), ft_s], 20, tavan=4),
}
