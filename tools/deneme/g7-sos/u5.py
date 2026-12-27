# 7. sınıf Sosyal Bilgiler · 5. ünite: Hayatımızdaki Ekonomi
# K1 Millî kalkınma hamleleri · K2 Üretim, dağıtım, tüketim ve gelişmişlik
K = {}

# ---------------- K1 Millî kalkınma ----------------
KH = [("İzmir İktisat Kongresi", "1923'te ekonomik kalkınmanın ilkelerinin belirlendiği ve “misak-ı iktisadi” kararlarının alındığı toplantı"), ("Aşar vergisinin kaldırılması", "1925'te köylünün ürününden alınan ağır verginin kaldırılması"),
      ("Teşvik-i Sanayi Kanunu", "1927'de özel sektörün sanayi yatırımlarını desteklemek için çıkarılan kanun"), ("Birinci Beş Yıllık Sanayi Planı", "1934'te devlet eliyle fabrikaların kurulmasını öngören plan"),
      ("Sümerbank", "Dokuma ve sanayi alanında fabrikalar kurmak için oluşturulan banka (1933)"), ("Etibank", "Madencilik ve enerji alanında yatırım yapmak için kurulan banka (1935)"),
      ("Türkiye İş Bankası", "Atatürk'ün öncülüğünde 1924'te kurulan ilk millî bankalardan biri"), ("Merkez Bankası", "1930'da kurulan, para basma ve para politikasını yönetme yetkisine sahip banka")]
OL = [(1923, "İzmir İktisat Kongresi"), (1924, "Türkiye İş Bankası'nın kurulması"), (1925, "Aşar vergisinin kaldırılması"), (1927, "Teşvik-i Sanayi Kanunu"), (1930, "Merkez Bankası'nın kurulması"), (1933, "Sümerbank'ın kurulması"), (1934, "Birinci Beş Yıllık Sanayi Planı"), (1935, "Etibank'ın kurulması")]
GK = {"günümüz millî kalkınma projesi": ["TOGG (yerli otomobil)", "İnsansız hava araçları", "Millî muharip uçak çalışmaları", "Türksat uyduları", "Akkuyu Nükleer Santrali", "Marmaray", "Osmangazi Köprüsü", "Karadeniz doğal gaz keşfi"],
      "Cumhuriyetin ilk yıllarındaki kalkınma adımı": ["İzmir İktisat Kongresi", "Aşar vergisinin kaldırılması", "Sümerbank'ın kurulması", "Etibank'ın kurulması", "Demir yolu yapımı (“Demir ağlarla ördük”)", "Şeker fabrikalarının kurulması"]}
S1 = [("Etibank madencilik alanında kurulmuştur.", True, ""), ("Sümerbank madencilik alanında kurulmuştur.", False, "dokuma ve sanayi alanında kurulmuştur"), ("İzmir İktisat Kongresi 1923'te toplandı.", True, ""),
      ("Aşar vergisinin kaldırılması köylünün yükünü hafifletti.", True, ""), ("Kalkınma hamleleri dışa bağımlılığı artırmayı amaçlar.", False, "azaltmayı amaçlar"), ("TOGG yerli otomobil projesidir.", True, ""),
      ("Atatürk ekonomik bağımsızlığı siyasi bağımsızlığın tamamlayıcısı olarak görmüştür.", True, ""), ("Cumhuriyet kurulduğunda sanayi çok gelişmişti.", False, "sanayi zayıftı"),
      ("Birinci Beş Yıllık Sanayi Planı devletçilik anlayışıyla hazırlandı.", True, ""), ("Savunma sanayisindeki yerli üretim dışa bağımlılığı azaltır.", True, "")]
K1_K = L([("Cumhuriyetin ilk yıllarında ekonomik kalkınma ilkelerinin belirlendiği toplantı hangisidir?", "İzmir İktisat Kongresi", ["Sivas Kongresi", "Erzurum Kongresi", "Lozan Konferansı"], "1923'te toplandı.")])
K1_C = L([("Atatürk'ün “Siyasi ve askerî zaferler ne kadar büyük olursa olsun, ekonomik zaferlerle taçlandırılmazlarsa kalıcı olamaz.” sözü neyi vurgular?", "Gerçek bağımsızlık için ekonomik bağımsızlığın şart olduğunu", ["Askerî gücün gereksiz olduğunu", "Ekonominin siyasetle ilgisiz olduğunu", "Dış borcun artırılması gerektiğini"], "Ekonomik bağımsızlık tam bağımsızlığın parçasıdır."),
          ("1929 Dünya Ekonomik Bunalımı'ndan sonra Türkiye'de devletin fabrikalar kurmaya başlamasının nedeni nedir?", "Özel sektörün sermayesinin yetersiz kalması", ["Halkın sanayi istememesi", "Yabancı yatırımcıların çok fazla olması", "Tarımın tamamen bırakılması"], "Devletçilik anlayışıyla kamu yatırımları arttı.")])
K[1] = {
 'kolay': uret(K1_K + [tn(KH, "“{t}” hangi kalkınma adımıdır?", 'kh', bol=(0, 5)), gs(GK, "“{x}” hangisine örnektir?", ekstra=["Osmanlı dönemi yeniliği", "uluslararası örgüt"]), dogru_s(S1, DS("Millî kalkınma"))], 15, tavan=5),
 'zor': uret([kron_s(OL), kv(KH, "“{k}” için doğru açıklama hangisidir?", 'khk'), gh(GK, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S1, YS("Millî kalkınma"), yanlis=True), oncul_s(S1, 3)], 15, tavan=4),
 'cokzor': uret(K1_C + [kron_s(OL, 'kr2'), oncul_s(S1, 4), gh(GK, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='gkd'), tn(KH, "“{t}” Bu açıklama hangisine aittir?", 'khc', bol=(5, None)), dogru_s(S1, YS("Kalkınma hamleleri"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 Ekonomik döngü ----------------
UD = {"üretim": ["Çiftçinin buğday yetiştirmesi", "Fabrikada kumaş dokunması", "Fırıncının ekmek pişirmesi", "Terzinin elbise dikmesi", "Doktorun hasta muayene etmesi (hizmet üretimi)", "Arıcının bal elde etmesi"],
      "dağıtım": ["Kamyonla meyvelerin markete taşınması", "Ürünlerin depoda saklanması", "Toptancının ürünleri bakkallara ulaştırması", "Kargo şirketinin paketi teslim etmesi", "Gemiyle ürünlerin başka ülkeye ihraç edilmesi"],
      "tüketim": ["Ailenin marketten süt alıp içmesi", "Öğrencinin defterini kullanması", "Elektrik ve suyun evde kullanılması", "Bir kişinin sinemada film izlemesi", "Ayakkabının giyilip eskitilmesi"]}
SK = {"tarım sektörü": ["Buğday yetiştiriciliği", "Hayvancılık", "Balıkçılık", "Meyvecilik", "Arıcılık"], "sanayi sektörü": ["Otomobil üretimi", "Tekstil fabrikası", "Gıda işleme", "Demir-çelik üretimi", "Ev aletleri üretimi"],
      "hizmet sektörü": ["Bankacılık", "Turizm", "Eğitim", "Sağlık", "Ulaştırma"]}
GG = {"gelişmiş ülke özelliği": ["Kişi başına düşen gelirin yüksek olması", "Sanayi ve hizmet sektörünün ağırlıklı olması", "Teknoloji ürünü ihraç etmesi", "Okuma-yazma oranının çok yüksek olması", "Ortalama yaşam süresinin uzun olması", "Bebek ölüm oranının düşük olması"],
      "gelişmekte olan ülke özelliği": ["Tarımda çalışan nüfusun fazla olması", "Hammadde ihraç etmesi", "Kişi başına düşen gelirin düşük olması", "Nüfus artış hızının yüksek olması", "Bebek ölüm oranının yüksek olması"]}
F2 = [("Üretim", "İhtiyaçları karşılamak için mal ve hizmet ortaya koyma"), ("Dağıtım", "Üretilen mal ve hizmetlerin tüketiciye ulaştırılması"), ("Tüketim", "Mal ve hizmetlerin ihtiyaç için kullanılması"),
      ("İhracat", "Bir ülkenin başka ülkelere mal ve hizmet satması"), ("İthalat", "Bir ülkenin başka ülkelerden mal ve hizmet satın alması"), ("Kişi başına düşen millî gelir", "Bir ülkenin yıllık toplam gelirinin nüfusa bölünmesiyle bulunan değer"),
      ("Bilinçli tüketici", "İhtiyacına göre alışveriş yapan, fiş-fatura isteyen ve haklarını bilen tüketici")]
def gelir_s(R):
    n = R.choice([5, 10, 20, 50, 80]); g = R.choice([2, 4, 5, 8, 10, 12, 15]) * n
    if ('gl', n, g) in KUL: raise Atla
    KUL.add(('gl', n, g)); v = g * 1000 // n
    return q(f"Nüfusu {n} milyon olan bir ülkenin yıllık toplam geliri {g} milyar dolardır. Bu ülkede kişi başına düşen millî gelir kaç dolardır?", f"{sayi(v)} dolar", sec(R, f"{sayi(v)} dolar", [f"{sayi(v * 10)} dolar", f"{sayi(v // 10)} dolar", f"{sayi(g * n)} dolar", f"{sayi(v + 1000)} dolar"]), f"{g} milyar ÷ {n} milyon = {sayi(v)} dolar.")
S2 = [("Üretim, dağıtım ve tüketim birbirine bağlıdır.", True, ""), ("Teknoloji ürünü ihraç eden ülkeler genellikle gelişmiş ülkelerdir.", True, ""), ("Fiş ve fatura istemek tüketici haklarını korur.", True, ""),
      ("Hizmetler üretim sayılmaz.", False, "hizmet üretimi de üretimdir"), ("Gelişmekte olan ülkelerde tarımın payı genellikle daha yüksektir.", True, ""), ("Dağıtım aksarsa ürünler tüketiciye ulaşamaz.", True, ""),
      ("Bilinçli tüketici ihtiyacı olmayan ürünleri de indirimde diye alır.", False, "ihtiyacına göre alışveriş yapar"), ("Turizm hizmet sektörüne örnektir.", True, ""), ("Gelişmiş ülkelerde bebek ölüm oranı yüksektir.", False, "düşüktür"),
      ("Kişi başına düşen gelir, gelişmişlik göstergelerinden biridir.", True, "")]
K2_K = L([("Üretilen ürünlerin tüketiciye ulaştırılmasına ne ad verilir?", "Dağıtım", ["Üretim", "Tüketim", "Tasarruf"], "Ulaşım, depolama ve ticaret dağıtımın parçalarıdır.")])
K2_C = L([("Bir ülkenin ham pamuk ihraç edip aynı pamuktan yapılmış hazır giyim ürünlerini daha yüksek fiyata ithal etmesi neyi gösterir?", "Katma değeri yüksek ürün üretemeyip hammadde satan, gelişmekte olan bir ekonomiyi", ["Ülkenin sanayide çok ileri olduğunu", "İhracatın ithalattan daha değerli olduğunu", "Tarımın hiç yapılmadığını"], "Gelişmiş ülkeler işlenmiş ürün ve teknoloji satar."),
          ("Bir ülkenin gelişmişlik düzeyini belirlemede yalnızca kişi başına düşen gelire bakmak neden yeterli değildir?", "Gelirin adil dağılıp dağılmadığını, eğitim ve sağlık düzeyini göstermediği için", ["Gelir hiçbir şey göstermediği için", "Nüfus her ülkede aynı olduğu için", "Gelir hesaplanamadığı için"], "Eğitim, sağlık, yaşam süresi gibi göstergeler birlikte değerlendirilir.")])
K[2] = {
 'kolay': uret(K2_K + [gs(UD, "“{x}” ekonomik döngünün hangi aşamasıdır?", ekstra=["tasarruf"]), tn(F2, "“{t}” hangi kavramdır?", 'f2', bol=(0, 4)), gs(SK, "“{x}” hangi sektördedir?", 'sk', ekstra=["kamu yönetimi"]), dogru_s(S2, DS("Ekonomi"))], 15, tavan=4),
 'zor': uret([gelir_s, gh(UD, "Aşağıdakilerden hangisi “{g}” aşamasına örnektir?"), gs(GG, "“{x}” hangisine aittir?", 'gg', ekstra=["az nüfuslu ülke özelliği", "ada ülkesi özelliği"]), kv(F2, "“{k}” için doğru açıklama hangisidir?", 'f2k'), dogru_s(S2, YS("Ekonomi"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [gelir_s, oncul_s(S2), oncul_s(S2, 4), gh(GG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='ggd'), gh(SK, "Aşağıdakilerden hangisi “{g}” örneği değildir?", degil=True, ad='skd'), tn(F2, "“{t}” Bu açıklama hangi kavrama aittir?", 'f2c', bol=(4, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([tn(KH, "Açıklama: “{t}”<br>Bu hangi kalkınma adımıdır?", 'khU'), gs(GK, "“{x}” hangisidir?", 'gkU', ekstra=["Osmanlı dönemi yeniliği", "uluslararası örgüt"]), gs(UD, "“{x}” hangi aşamadır?", 'udU', ekstra=["tasarruf"]), gs(SK, "“{x}” hangi sektöre girer?", 'skU', ekstra=["kamu yönetimi"]), dogru_s(SU, DS("Hayatımızdaki ekonomi"))], 20, tavan=4),
 'zor': uret([kron_s(OL, 'krU'), gelir_s, kv(KH, "“{k}” nedir?", 'khkU'), gh(UD, "Hangisi “{g}” örneğidir?", ad='udUg'), gs(GG, "“{x}” hangisine aittir?", 'ggU', ekstra=["az nüfuslu ülke özelliği", "ada ülkesi özelliği"]), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([kron_s(OL, 'krU2'), gelir_s, oncul_s(SU, 4, "Ekonomiyle ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Hayatımızdaki ekonomi"), yanlis=True), gh(GG, "Hangisi “{g}” değildir?", degil=True, ad='ggUd'), gh(GK, "Hangisi “{g}” sayılmaz?", degil=True, ad='gkUd'), gh(UD, "Hangisi “{g}” örneği değildir?", degil=True, ad='udUd')], 20, tavan=4),
}
