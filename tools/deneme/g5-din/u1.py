# 5. sınıf Din Kültürü · 1. ünite: Allah İnancı
K = {}

# ---------------- K1 Evrendeki düzen ve Allah'ın varlığı ----------------
DUZEN = [("Dünya'nın Güneş çevresinde dönmesi", "Mevsimlerin oluşması"), ("Dünya'nın kendi ekseni etrafında dönmesi", "Gece ile gündüzün oluşması"),
         ("Bitkilerin fotosentez yapması", "Canlıların oksijen ve besin bulması"), ("Ay'ın Dünya çevresinde dolanması", "Ay'ın evrelerinin oluşması"),
         ("Yağmurun yağması", "Toprağın canlanması ve bitkilerin büyümesi"), ("İnsan vücudundaki sistemlerin uyum içinde çalışması", "Her organın bir görevi olması")]
def duzen_s(R):
    a, b = R.choice(DUZEN)
    return q(f"Evrendeki düzene örnek olan “{a}” neyi sağlar?", b, sec(R, b, [y for x, y in DUZEN if y != b]), f"{a} → {b}. Bu uyum her şeyin bir ölçüyle yaratıldığını gösterir.")
DZ = {"Evrendeki düzene bir örnek": ["Mevsimlerin sırayla gelmesi", "Gece ile gündüzün birbirini izlemesi", "Güneş'in her gün doğudan doğması", "Gezegenlerin yörüngelerinde dönmesi", "Kalbin düzenli atması", "Arıların petek örmesi"],
      "Evrendeki düzenle ilgisi olmayan bir olay": ["Bir öğrencinin ödevini unutması", "Bir arabanın bozulması", "Bir oyunun berabere bitmesi", "Bir kalemin kırılması", "Bir otobüsün geç kalması"]}
F1 = [("Tevhit", "Allah'ın bir ve tek olduğuna inanmak"), ("Şirk", "Allah'a ortak koşmak"), ("İhlas suresi", "Allah'ın birliğini anlatan dört ayetlik sure"),
      ("İman", "Allah'a ve O'nun bildirdiklerine yürekten inanmak"), ("Tefekkür", "Evren ve yaratılış üzerinde derin derin düşünmek"), ("Ayet", "Kur'an'ın en küçük bölümü; ayrıca Allah'ın varlığını gösteren işaret")]
S1 = [("İslam'a göre evrendeki düzen tesadüf değildir.", True, ""), ("Allah'ın eşi, benzeri ve ortağı yoktur.", True, ""), ("Şirk Allah'ın birliğine inanmaktır.", False, "şirk Allah'a ortak koşmaktır"),
      ("İhlas suresi dört ayettir.", True, ""), ("Kur'an insanları evrene bakıp düşünmeye davet eder.", True, ""), ("Tevhit ile şirk aynı anlama gelir.", False, "tevhit birlik, şirk ortak koşmaktır"),
      ("Şirk İslam'da en büyük günahtır.", True, ""), ("Mevsimlerin oluşması Dünya'nın Güneş çevresinde dönmesiyle ilgilidir.", True, ""),
      ("İhlas suresine göre Allah doğmuş ve doğurmuştur.", False, "O doğurmamış ve doğmamıştır"), ("Evrendeki uyum her şeyin bir ölçüyle yaratıldığını gösterir.", True, "")]
K1_K = L([
 ("Güneş'in her gün doğudan doğup batıdan batması neyi gösterir?", "Evrende bir düzen olduğunu", ["Evrenin düzensiz olduğunu", "Güneş'in yer değiştirmediğini", "Her şeyin tesadüfen olduğunu"], "Bu düzenli tekrar evrendeki düzenin işaretidir."),
 ("İhlas suresi kaç ayettir?", "4", ["3", "5", "7"], "İhlas suresi 4 ayettir."),
 ("Müslümanların inancına göre evrendeki düzeni kuran ve koruyan kimdir?", "Allah", ["İnsanlar", "Melekler", "Tesadüf"], "İslam'a göre düzeni kuran ve koruyan Allah'tır."),
 ("“O doğurmamış ve doğmamıştır.” ayeti hangi surede yer alır?", "İhlas", ["Fâtiha", "Kevser", "Nâs"], "Bu ayet İhlas suresinin 3. ayetidir."),
])
K1_Z = L([
 ("İhlas suresinin “Hiçbir şey O'na denk değildir.” ayeti hangi inancı vurgular?", "Allah'ın eşi ve benzeri olmadığını", ["Allah'ın doğduğunu", "Allah'ın ortağı olduğunu", "Evrenin tesadüfen oluştuğunu"], "Bu ayet tevhidi vurgular."),
 ("“Allah her şeyden müstağnidir, her şey O'na muhtaçtır.” ifadesi ne anlama gelir?", "Allah hiçbir şeye ihtiyaç duymaz; bütün varlıklar O'na muhtaçtır.", ["Allah'ın yardıma ihtiyacı vardır.", "Varlıklar Allah'a muhtaç değildir.", "Allah yalnızca insanlarla ilgilenir."], "Müstağni: hiçbir şeye ihtiyacı olmayan."),
 ("Kur'an'da insanların gökleri, yeri ve canlıları düşünmeye davet edilmesinin amacı nedir?", "Allah'ın varlığını ve kudretini evrendeki düzenden anlamaları", ["Bilimden uzaklaşmaları", "Doğayı tahrip etmeleri", "Yalnızca ezber yapmaları"], "Tefekkür, Allah'ı tanımanın yollarındandır."),
])
K1_C = L([
 ("Bir öğrenci “Saatin parçaları kendiliğinden bir araya gelip çalışmaya başlamaz; mutlaka bir saatçi vardır.” diyor. Bu benzetmeyle hangi düşünceyi anlatmak istemektedir?", "Evrendeki kusursuz düzenin bir yaratıcısı olduğunu", ["Saatlerin önemli olduğunu", "Evrenin tesadüfen oluştuğunu", "Saatçilerin her şeyi bildiğini"], "Düzenli bir eser, onu yapanı gösterir."),
 ("Bir kişi hem Allah'a inandığını söylüyor hem de bir puttan yardım bekliyor. Bu davranış hangi kavramla açıklanır?", "Şirk", ["Tevhit", "Şükür", "Tefekkür"], "Allah'tan başka bir varlığa ilahlık özelliği vermek şirktir."),
 ("Mevsimlerin oluşması, yağmurun yağması ve bitkilerin büyümesi birbirine bağlı olaylardır. Bu durum hangi sonucu destekler?", "Evrendeki varlıklar birbirleriyle uyum içinde ve bir amaca göre yaratılmıştır.", ["Evrendeki olaylar birbirinden bağımsızdır.", "Doğada hiçbir düzen yoktur.", "Bitkiler yağmur olmadan da büyür."], "Birbirine bağlı olaylar düzen ve amacı gösterir."),
])
K[1] = {
 'kolay': uret(K1_K + [duzen_s, grup_hangi_s(DZ, ["Aşağıdakilerden hangisi {g} olarak gösterilebilir?"]), tanim_s(F1, bol=(0, 3)), dogru_s(S1, DS("Evrendeki düzen"))], 15, tavan=3),
 'zor': uret(K1_Z + [duzen_s, kavram_s(F1, bol=(3, None)), tanim_s(F1, "“{t}” Bu tanım hangi kavrama aittir?", bol=(3, None)), dogru_s(S1, YS("Allah'ın varlığı ve birliği"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [grup_hangi_s(DZ, ["Aşağıdakilerden hangisi {g} olarak gösterilemez?"], degil=True), oncul_s(S1), oncul_s(S1, 4), duzen_s], 15, tavan=3),
}

# ---------------- K2 Allah'ın isim ve sıfatları, Allah sevgisi ----------------
ESMA = [("Rahman", "Dünyada bütün varlıklara merhamet eden"), ("Rahîm", "Ahirette müminlere merhamet eden"), ("Halık", "Yaratan"), ("Rezzak", "Rızık veren"), ("Alîm", "Her şeyi bilen"),
        ("Basîr", "Her şeyi gören"), ("Semî", "Her şeyi işiten"), ("Vedûd", "Çok seven, sevilmeye layık olan"), ("Gafûr", "Günahları çokça bağışlayan"), ("Kadîr", "Her şeye gücü yeten"),
        ("Adl", "Mutlak adalet sahibi"), ("Hakîm", "Her işi yerinde ve hikmetli olan")]
DURUM = [("Yağmurun yağması, toprağın ürün vermesi ve canlıların besin bulması", "Rezzak"), ("Allah'ın gizli açık her şeyi bilmesi", "Alîm"), ("Allah'ın yaptığımız her şeyi görmesi", "Basîr"),
         ("Allah'ın kalbimizden geçenleri ve dualarımızı işitmesi", "Semî"), ("Allah'ın her şeyi yoktan var etmesi", "Halık"), ("Allah'ın tövbe eden kullarını bağışlaması", "Gafûr"),
         ("Allah'ın dünyada iyi-kötü ayırmadan herkese merhamet etmesi", "Rahman"), ("Allah'ın her şeye gücünün yetmesi", "Kadîr")]
def durum_s(R):
    t, d = R.choice(DURUM)
    return q(f"“{t}” Bu durum Allah'ın hangi ismiyle ilgilidir?", d, sec(R, d, [x for x, _ in ESMA if x != d]), f"{d}: {dict(ESMA)[d].lower()}.")
SUKUR = {"Sözle şükür": ["“Elhamdülillah” demek", "Yemekten sonra dua etmek", "Nimetler için Allah'a teşekkür etmek"],
         "Davranışla şükür": ["Ekmeği israf etmemek", "Suyu tasarruflu kullanmak", "Sağlığımızı korumak", "İhtiyaç sahiplerine yardım etmek", "Eşyalarımızı özenle kullanmak"]}
S2 = [("Allah'ın güzel isimlerine Esmaü'l-Hüsna denir.", True, ""), ("Şükür yalnızca sözle yapılır.", False, "davranışla ve ibadetle de yapılır"), ("Basîr her şeyi gören demektir.", True, ""),
      ("Semî her şeyi bilen demektir.", False, "her şeyi işiten demektir; her şeyi bilen Alîm'dir"), ("Besmele “Rahman ve Rahîm olan Allah'ın adıyla” demektir.", True, ""),
      ("Nimetleri israf etmemek davranışla şükürdür.", True, ""), ("Rezzak yaratan demektir.", False, "rızık veren demektir; yaratan Halık'tır"), ("Müslümanlar her işe besmele ile başlar.", True, ""),
      ("Rahîm ahirette müminlere merhamet eden demektir.", True, ""), ("Allah'ın nimetleri O'nun sevgi ve merhametinin işaretleridir.", True, "")]
K2_K = L([
 ("Müslümanlar bir işe başlarken ne söyler?", "Bismillâhirrahmânirrahîm", ["Elhamdülillah", "Âmin", "Maşallah"], "Her işe besmeleyle başlanır."),
 ("Aşağıdakilerden hangisi Allah'ın isimlerinden biridir?", "Halık", ["Cebrail", "Kevser", "Mescit"], "Halık: yaratan."),
 ("Nimetlere teşekkür etmeye ne ad verilir?", "Şükür", ["Şirk", "Tefekkür", "Tebliğ"], "Teşekkür etmek şükürdür."),
])
K2_Z = L([
 ("Rahman ile Rahîm isimleri arasındaki fark hangisidir?", "Rahman dünyada herkese, Rahîm ahirette müminlere merhamet edendir.", ["İkisi tamamen aynı anlamdadır.", "Rahman yaratan, Rahîm rızık verendir.", "Rahman işiten, Rahîm görendir."], "Rahman dünyada, Rahîm ahirette merhamet eden."),
 ("Allah'ın her şeyi gördüğünü bilen bir öğrenci kimse görmese de kopya çekmiyor. Bu davranış Allah'ın hangi ismine inanmanın sonucudur?", "Basîr", ["Rezzak", "Halık", "Vedûd"], "Basîr: her şeyi gören."),
 ("“Vedûd” isminin anlamı hangisidir?", "Çok seven, sevilmeye layık olan", ["Rızık veren", "Her şeyi işiten", "Yaratan"], "Vedûd: çok seven."),
])
K2_C = L([
 ("Bir öğrenci “Allah beni duyuyor mu?” diye düşünüyor. Öğretmeni ona Allah'ın hangi isimlerini hatırlatarak cevap verebilir?", "Semî ve Alîm", ["Halık ve Rezzak", "Rahman ve Kadîr", "Adl ve Gafûr"], "Semî her şeyi işiten, Alîm her şeyi bilendir; Allah dualarımızı işitir ve bilir."),
 ("Bir aile sofradan kalkarken hem dua ediyor hem de artan yemekleri ihtiyaç sahiplerine veriyor. Bu davranışlar şükrün hangi yollarını gösterir?", "Sözle ve davranışla şükür", ["Yalnızca sözle şükür", "Yalnızca ibadetle şükür", "Şükürle ilgisi yoktur"], "Dua sözle, paylaşmak davranışla şükürdür."),
 ("“Allah'ın Rezzak olduğuna inanan bir kişi” için hangisi söylenemez?", "Rızkı için hiç çalışmaz, her şeyi hazır bekler.", ["Rızkın Allah'tan geldiğini bilir.", "Kazancını helal yoldan sağlamaya çalışır.", "Nimetlere şükreder."], "Rızık Allah'tandır; ama insan çalışmakla sorumludur."),
])
K[2] = {
 'kolay': uret(K2_K + [tanim_s(ESMA, ["“{t}” anlamına gelen isim hangisidir?"], bol=(0, 6)), grup_hangi_s(SUKUR, ["Aşağıdakilerden hangisi {g} örneğidir?"]), dogru_s(S2, DS("Allah'ın isimleri"))], 15, tavan=3),
 'zor': uret(K2_Z + [durum_s, kavram_s(ESMA, ["“{k}” isminin anlamı hangisidir?"], bol=(6, None)), grup_s(SUKUR, ["“{x}” şükrün hangi yoluna örnektir?"], "{x} → {g}.", ekstra=["İbadetle şükür değil, israftır", "Şükürle ilgisi yoktur"]), dogru_s(S2, YS("Allah'ın isim ve sıfatları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [durum_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2 + [("Gafûr günahları çokça bağışlayan demektir.", True, ""), ("Kadîr her şeye gücü yeten demektir.", True, ""), ("Tefekkür evreni düşünmeden yaşamaktır.", False, "evren ve yaratılış üzerinde derin düşünmektir"),
                 ("Halık rızık veren demektir.", False, "yaratan demektir"), ("Allah'ın nimetlerini paylaşmak da bir şükürdür.", True, ""), ("Adl mutlak adalet sahibi demektir.", True, "")]
U = {
 'kolay': uret(L([
   ("Allah'ın bir ve tek olduğunu anlatan sure hangisidir?", "İhlas", ["Kevser", "Kureyş", "Fâtiha"], "İhlas suresi tevhidi anlatır."),
   ("Gece ile gündüzün birbirini izlemesi neye örnektir?", "Evrendeki düzene", ["Tesadüfe", "Şirke", "Düzensizliğe"], "Bu düzenli tekrar evrendeki düzene örnektir."),
   ("Her şeyi yoktan var eden anlamındaki isim hangisidir?", "Halık", ["Rezzak", "Basîr", "Semî"], "Halık: yaratan."),
   ("“Elhamdülillah” demek neye örnektir?", "Sözle şükre", ["Şirke", "Davranışla şükre", "Tefekküre"], "Elhamdülillah: hamd Allah'a mahsustur; sözle şükürdür."),
   ("İslam'da en büyük günah kabul edilen davranış hangisidir?", "Şirk", ["Şükür", "Tevhit", "Tefekkür"], "Allah'a ortak koşmak (şirk) en büyük günahtır."),
   ("Esmaü'l-Hüsna ne demektir?", "Allah'ın güzel isimleri", ["Peygamberlerin isimleri", "Surelerin isimleri", "Meleklerin isimleri"], "Esmaü'l-Hüsna: en güzel isimler."),
   ("Suyu israf etmemek neye örnektir?", "Davranışla şükre", ["Sözle şükre", "Şirke", "Tebliğe"], "Nimeti doğru kullanmak davranışla şükürdür."),
   ("Hangisi canlılardaki düzene bir örnektir?", "Kalbin düzenli atması", ["Bir arabanın bozulması", "Kalemin kırılması", "Topun kaybolması"], "Vücudumuzdaki sistemler düzen içinde çalışır."),
   ("Besmele çekmenin anlamı nedir?", "Rahman ve Rahîm olan Allah'ın adıyla başlamak", ["İşi bitirmek", "Teşekkür etmek", "Özür dilemek"], "Bismillâhirrahmânirrahîm."),
   ("Allah'ın yaptığımız her şeyi görmesini anlatan isim hangisidir?", "Basîr", ["Semî", "Alîm", "Halık"], "Basîr: her şeyi gören."),
   ("Bütün canlılara rızık veren anlamındaki isim hangisidir?", "Rezzak", ["Halık", "Vedûd", "Adl"], "Rezzak: rızık veren."),
   ("Kur'an insanları neye davet eder?", "Evrene bakıp düşünmeye", ["Doğayı tahrip etmeye", "Düşünmemeye", "İsrafa"], "Kur'an tefekküre davet eder."),
   ("Allah'ın birliğine inanmak hangi kavramla ifade edilir?", "Tevhit", ["Şirk", "Şükür", "Kıssa"], "Tevhit: birlemek."),
   ("Her şeye gücü yeten anlamındaki isim hangisidir?", "Kadîr", ["Semî", "Rahîm", "Vedûd"], "Kadîr: her şeye gücü yeten."),
   ("Yemekten sonra dua etmek hangi davranışa örnektir?", "Şükre", ["Şirke", "İsrafa", "Tebliğe"], "Nimet için dua etmek şükürdür."),
   ("Arıların düzgün altıgen petekler örmesi neyi gösterir?", "Canlılardaki düzen ve uyumu", ["Doğadaki karmaşayı", "Arıların tesadüfen çalıştığını", "Peteklerin gereksiz olduğunu"], "Canlılardaki ölçülü yapı düzene örnektir."),
   ("“Günahları çokça bağışlayan” anlamındaki isim hangisidir?", "Gafûr", ["Halık", "Basîr", "Rezzak"], "Gafûr: çok bağışlayan."),
 ]) + [duzen_s, dogru_s(SU, DS("Allah inancı"))], 20, tavan=3),
 'zor': uret(L([
   ("İhlas suresinde Allah ile ilgili hangisi yer almaz?", "Allah'ın bir oğlu olduğu", ["Allah'ın bir olduğu", "Her şeyin O'na muhtaç olduğu", "Hiçbir şeyin O'na denk olmadığı"], "İhlas: O doğurmamış ve doğmamıştır."),
   ("Allah'ın Gafûr ismini bilen bir kişi hata yaptığında ne yapar?", "Pişman olup tövbe eder ve bağışlanmayı umar.", ["Hatasını sürdürür.", "Umutsuzluğa kapılır.", "Hatasını başkasına yükler."], "Gafûr: günahları çokça bağışlayan."),
   ("“Allah'ın her şeyi bildiğine inanan biri” için hangisi beklenir?", "Gizli de olsa kötü davranışlardan kaçınır.", ["Kimse görmezse kural çiğner.", "Dua etmeyi gereksiz görür.", "Yalnızca insanlar varken iyi davranır."], "Alîm ismine iman davranışlarımızı etkiler."),
   ("Bitkilerin fotosentez yapması evrendeki düzen açısından neyi gösterir?", "Canlıların birbirine bağlı ve uyum içinde yaratıldığını", ["Bitkilerin gereksiz olduğunu", "Canlıların birbirinden bağımsız olduğunu", "Doğanın düzensiz olduğunu"], "Bitkiler oksijen ve besin üretir; diğer canlılar bundan yararlanır."),
   ("Şükrün ibadetle yapılmasına örnek hangisidir?", "Namaz kılmak", ["“Teşekkürler” demek", "Ekmeği çöpe atmamak", "Suyu kapatmak"], "İbadet de Allah'a şükrün bir yoludur."),
   ("Tevhit inancına sahip bir kişi aşağıdakilerden hangisini yapmaz?", "Allah'tan başka bir varlıktan yaratıcı gibi yardım beklemek", ["Allah'a dua etmek", "Allah'a şükretmek", "Evreni düşünmek"], "Allah'tan başkasına ilahlık vermek şirktir."),
   ("Allah'ın Kadîr ismi ne anlatır?", "Her şeye gücünün yettiğini", ["Rızık verdiğini", "Her şeyi işittiğini", "Adaletli olduğunu"], "Kadîr: her şeye gücü yeten."),
   ("Yağmur, güneş ve toprağın birlikte çalışarak ürün oluşturması Allah'ın hangi isimleriyle ilişkilendirilebilir?", "Rezzak ve Hakîm", ["Semî ve Basîr", "Gafûr ve Adl", "Vedûd ve Semî"], "Rızık veren ve her işi hikmetli olan."),
   ("Bir öğrenci Allah'ı sevdiğini söylüyor. Bu sevgisini en iyi hangi davranışla gösterir?", "Allah'ın emirlerine uyup yarattıklarına iyilik yaparak", ["Kimseye yardım etmeyerek", "Nimetleri israf ederek", "Doğaya zarar vererek"], "Sevgi davranışla gösterilir."),
   ("Allah'ın Hakîm ismi neyi ifade eder?", "Her işinin yerinde ve hikmetli olduğunu", ["Rızık verdiğini", "Her şeyi işittiğini", "Günahları bağışladığını"], "Hakîm: her işi hikmetli olan."),
   ("Bir öğrencinin bayramda harçlığının bir kısmını ihtiyaç sahibi bir arkadaşıyla paylaşması neye örnektir?", "Davranışla şükre", ["Sözle şükre", "Şirke", "İsrafa"], "Nimeti paylaşmak davranışla şükürdür."),
   ("Kur'an'da “Göklerin ve yerin yaratılışında, gece ile gündüzün birbiri ardınca gelişinde akıl sahipleri için deliller vardır.” buyrulur. Bu ayet insanları neye çağırır?", "Evrendeki düzeni düşünerek Allah'ı tanımaya", ["Evreni görmezden gelmeye", "Geceleri uyumamaya", "Gökyüzüne bakmamaya"], "Ayet tefekküre davettir."),
   ("Bir kişinin “Elhamdülillah” dedikten sonra yemeğini çöpe atması için ne söylenebilir?", "Sözle şükretmiş ama davranışıyla şükre aykırı hareket etmiştir.", ["Tam anlamıyla şükretmiştir.", "Hiç şükretmemiştir, çünkü dua etmemiştir.", "İbadetle şükretmiştir."], "Şükür söz ve davranışla birlikte tamamlanır."),
   ("Evrendeki düzen ile ilgili İslam'ın görüşü hangisidir?", "Düzen, Allah'ın yaratmasıyla ve belli bir ölçüyle kurulmuştur.", ["Düzen kendiliğinden ve tesadüfen oluşmuştur.", "Evrende hiçbir düzen yoktur.", "Düzeni insanlar kurmuştur."], "İslam'a göre düzen tesadüf değildir."),
 ]) + [durum_s, kavram_s(F1, bol=(0, 3)), dogru_s(SU, YS("Allah inancı"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Bir öğrenci “Gözümle göremediğim bir şeye inanmam.” diyor. Öğretmeni “Rüzgârı görmüyoruz ama ağaçların sallanmasından onun varlığını anlıyoruz.” cevabını veriyor. Öğretmen bu örnekle neyi anlatmak istemiştir?", "Allah'ın varlığının yarattığı eserlerden anlaşılabileceğini", ["Rüzgârın çok güçlü olduğunu", "Ağaçların önemli olduğunu", "Görmediğimiz şeylerin var olmadığını"], "Eserler, onları yaratanı gösterir."),
   ("İhlas suresinin bir adının da “Tevhid suresi” olmasının nedeni nedir?", "Allah'ın birliğini ve eşsizliğini anlatması", ["Namazı anlatması", "Peygamber kıssası anlatması", "Kurbanı emretmesi"], "Sure baştan sona tevhidi anlatır."),
   ("Bir kişi “Rızkımı veren Allah'tır.” diyerek hiç çalışmıyor. Bu düşüncenin yanlışı nedir?", "Rızık Allah'tandır ama insan helal yoldan çalışmakla sorumludur.", ["Rızık insanların kendi eseridir.", "Allah rızık vermez.", "Çalışmak şirktir."], "Tevekkül, çalışıp sonucu Allah'a bırakmaktır."),
   ("Allah'ın Basîr ve Semî isimlerine inanan bir öğrencinin internetteki davranışı nasıl olmalıdır?", "Kimse bilmese bile kötü söz yazmaz, zararlı paylaşım yapmaz.", ["Adını gizleyerek istediğini yazar.", "Kimse görmezse kural tanımaz.", "Başkalarını rahatlıkla kırar."], "Allah her şeyi görür ve işitir."),
   ("Aşağıdakilerden hangisi şükrün üç yolunun (söz, davranış, ibadet) hepsini birlikte gösterir?", "Yemekten sonra dua edip artan yemeği paylaşan ve namazını kılan bir kişi", ["Yalnızca “teşekkürler” diyen bir kişi", "Yemeği israf eden bir kişi", "Namaz kılıp ekmeği çöpe atan bir kişi"], "Dua (söz), paylaşma (davranış), namaz (ibadet)."),
   ("“Ey insanlar! Rabbinize kulluk edin. O, sizi ve sizden öncekileri yaratandır.” (Bakara, 21) ayeti Allah'ın hangi ismini öne çıkarır?", "Halık", ["Rezzak", "Semî", "Gafûr"], "Yaratan → Halık."),
   ("Mevsimlerin her yıl aynı sırayla gelmesi ve insanın buna göre tarım yapabilmesi neyi gösterir?", "Evrendeki düzenin insan hayatını kolaylaştıracak biçimde kurulduğunu", ["Mevsimlerin insanla ilgisi olmadığını", "Tarımın tesadüfe bağlı olduğunu", "Düzenin zararlı olduğunu"], "Düzen insanın yararınadır."),
   ("“Allah'a ortak koşmak” ile “Allah'ın yarattıklarını sevmek” arasındaki fark nedir?", "Ortak koşmak bir varlığa ilahlık vermektir; yaratılanı sevmek ise Allah'ın eserine saygıdır.", ["İkisi de şirktir.", "İkisi de aynı anlamdadır.", "Yaratılanları sevmek yasaktır."], "Sevgi ilahlaştırma değildir."),
   ("Bir öğrenci çiçekleri incelerken her birinin farklı renk ve kokuda olduğunu fark ediyor ve “Ne güzel yaratılmış!” diyor. Bu öğrenci ne yapmaktadır?", "Tefekkür etmektedir.", ["Şirk koşmaktadır.", "İsraf etmektedir.", "Tebliğ yapmaktadır."], "Yaratılışı düşünmek tefekkürdür."),
   ("Allah'ın Adl ismi insanlara hangi sorumluluğu hatırlatır?", "Herkese karşı adaletli davranmayı", ["Yalnızca güçlüleri korumayı", "Haksızlık karşısında susmayı", "Yalnız kendini düşünmeyi"], "Adl: mutlak adalet sahibi."),
 ]) + [durum_s, kavram_s(ESMA, ["Allah'ın “{k}” ismi hangi anlamı taşır?"], bol=(0, 6)), oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
