# 6. sınıf Türkçe · 3. ünite: Farklı Dünyalar
# K1 Düşünceyi geliştirme yolları · K2 Zamirler
K = {}

# ---------------- K1 ----------------
DGY = [("Ada, dört tarafı sularla çevrili kara parçasıdır.", "Tanımlama"), ("Göç, insanların bir yerden başka bir yere yerleşmek amacıyla gitmesidir.", "Tanımlama"),
       ("Gelenek, kuşaktan kuşağa aktarılan alışkanlıkların bütünüdür.", "Tanımlama"), ("Çöl, yağışın çok az olduğu kurak bölgedir.", "Tanımlama"), ("Ekvator, Dünya'yı iki eşit parçaya ayıran hayalî çizgidir.", "Tanımlama"),
       ("Bazı hayvanlar soğuk iklime uyum sağlamıştır; örneğin kutup ayısının derisinin altında kalın bir yağ tabakası vardır.", "Örnekleme"),
       ("Her ülkenin kendine özgü bir yemeği vardır: İtalya'da makarna, Japonya'da suşi gibi.", "Örnekleme"), ("Birçok ülkede farklı selamlaşma biçimleri vardır; mesela Japonlar eğilerek selamlaşır.", "Örnekleme"),
       ("Bazı kuşlar kışın sıcak bölgelere göç eder; leylekler bunlardan biridir.", "Örnekleme"),
       ("Sahra Çölü kavurucu sıcakken Antarktika baştan sona buzlarla kaplıdır.", "Karşılaştırma"), ("Köy hayatı sakindir, şehir hayatı ise oldukça hareketlidir.", "Karşılaştırma"),
       ("Eskiden mektuplar günlerce yolda kalırdı; bugün mesajlar saniyeler içinde ulaşıyor.", "Karşılaştırma"), ("Kartal yalnız avlanırken kurtlar sürü hâlinde avlanır.", "Karşılaştırma"),
       ("Atatürk “Yurtta sulh, cihanda sulh.” diyerek barışın önemini vurgulamıştır.", "Tanık gösterme"), ("Hacı Bektaş Veli “Okunacak en büyük kitap insandır.” der.", "Tanık gösterme"),
       ("Yunus Emre'nin “Gelin tanış olalım, işi kolay kılalım.” dizesi dostluğa çağırır.", "Tanık gösterme"), ("Ziya Paşa'nın dediği gibi “Âyinesi iştir kişinin lafa bakılmaz.”", "Tanık gösterme"),
       ("Türkiye'nin yüz ölçümü yaklaşık 780 bin kilometrekaredir.", "Sayısal veri"), ("Okyanuslar Dünya yüzeyinin yaklaşık yüzde 71'ini kaplar.", "Sayısal veri"),
       ("Ankete katılan öğrencilerin yüzde 60'ı kitap okumayı sevdiğini söyledi.", "Sayısal veri"), ("Everest Dağı'nın yüksekliği yaklaşık 8849 metredir.", "Sayısal veri"),
       ("Dünya, farklı renklerde çiçeklerin açtığı büyük bir bahçe gibidir.", "Benzetme"), ("Kültürler, birbirini tamamlayan yapboz parçaları gibidir.", "Benzetme"),
       ("Kitaplar, bizi başka dünyalara taşıyan gemiler gibidir.", "Benzetme")]
DGY_K = ["Tanımlama", "Örnekleme", "Karşılaştırma", "Tanık gösterme", "Sayısal veri", "Benzetme"]
AMAC = [("Tanımlama", "Bir kavramın ne olduğunu açıklamak"), ("Örnekleme", "Düşünceyi somut örneklerle açık hâle getirmek"), ("Karşılaştırma", "İki varlığın benzer ya da farklı yönlerini ortaya koymak"),
        ("Tanık gösterme", "Düşünceyi ünlü bir kişinin sözüyle desteklemek"), ("Sayısal veri", "Düşünceyi rakam ve istatistiklerle inandırıcı kılmak"), ("Benzetme", "Düşünceyi bir benzetmeyle daha anlaşılır kılmak")]
S1 = [("Sayısal veri kullanmak metnin inandırıcılığını artırır.", True, ""), ("Örnekleme düşünceyi somutlaştırır.", True, ""), ("Tanımlama cümleleri genellikle “-dır/-dir” ekiyle biter.", True, ""),
      ("Ünlü birinin sözünü aktarmak örneklemedir.", False, "tanık göstermedir"), ("Karşılaştırmada iki varlığın benzer ya da farklı yönleri ortaya konur.", True, ""),
      ("Bir paragrafta yalnızca bir düşünceyi geliştirme yolu kullanılabilir.", False, "birden çok yol bir arada kullanılabilir"), ("“Örneğin, mesela” sözcükleri örneklemenin ipuçlarıdır.", True, ""),
      ("Sayısal veri metni öznel yapar.", False, "inandırıcılığı ve nesnelliği artırır"), ("Tanık gösterilen kişi konuyla ilgili güvenilir biri olmalıdır.", True, ""),
      ("Benzetme düşünceyi geliştirme yollarından biri değildir.", False, "benzetme de bir düşünceyi geliştirme yoludur")]
K1_K = L([
 ("“Örneğin, mesela, söz gelimi” sözleri hangi düşünceyi geliştirme yolunun ipuçlarıdır?", "Örnekleme", ["Tanımlama", "Karşılaştırma", "Sayısal veri"], "Bu sözler örnek verileceğini gösterir."),
 ("Bir metinde rakam ve istatistik kullanmak metne ne kazandırır?", "İnandırıcılık", ["Belirsizlik", "Öznellik", "Karmaşa"], "Sayısal veriler inandırıcılığı artırır."),
 ("“… daha …, … ise …” kalıbı en çok hangi düşünceyi geliştirme yolunda kullanılır?", "Karşılaştırma", ["Tanımlama", "Tanık gösterme", "Örnekleme"], "İki şey arasında fark ortaya konur."),
])
K1_Z = L([
 ("“Kültür, bir toplumun yaşayış biçimidir. Örneğin Japonlar eve ayakkabıyla girmez. Bizim kültürümüzde de misafire ikram çok önemlidir.” paragrafında hangi yol kullanılmamıştır?", "Sayısal veri", ["Tanımlama", "Örnekleme", "Karşılaştırma"], "Tanım, örnek ve iki kültürün karşılaştırması vardır; rakam yoktur."),
 ("Tanık göstermenin metne kattığı en önemli özellik hangisidir?", "Düşünceyi güvenilir birinin sözüyle güçlendirmesi", ["Metni kısaltması", "Metni öznel yapması", "Kavramı tanımlaması"], "Tanık gösterme inandırıcılığı artırır."),
 ("Bir öğrenci “Kutup bölgelerinin soğuk olduğunu” anlatırken “Antarktika'da sıcaklık −80 °C'ye kadar düşebilir.” cümlesini kullanıyor. Öğrenci hangi yoldan yararlanmıştır?", "Sayısal veri", ["Tanımlama", "Tanık gösterme", "Benzetme"], "Bir ölçüm değeri verilmiştir."),
])
K1_C = L([
 ("(I) Göç, insanların yaşadıkları yeri değiştirmesidir. (II) Dünyada her yıl milyonlarca kişi göç eder. (III) Örneğin bazı aileler iş bulmak için köyden şehre taşınır. (IV) Köyde hayat yavaş akarken şehirde her şey hızlıdır.<br>Bu paragrafta numaralı cümlelerde sırasıyla hangi yollar kullanılmıştır?", "Tanımlama – sayısal veri – örnekleme – karşılaştırma", ["Örnekleme – tanımlama – karşılaştırma – sayısal veri", "Tanımlama – örnekleme – sayısal veri – tanık gösterme", "Karşılaştırma – sayısal veri – örnekleme – tanımlama"], "Her cümlenin işlevine bakılır."),
 ("“Milyonlarca” sözcüğünü içeren bir cümle her zaman sayısal veri sayılabilir mi?", "Hayır; kesin bir rakam ya da istatistik verilmiyorsa güçlü bir sayısal veri değildir.", ["Evet, her sayı sözcüğü sayısal veridir.", "Evet, çünkü abartma yapılmıştır.", "Hayır, çünkü tanımlamadır."], "Sayısal veri ölçülebilir, kesin bilgiler içerir."),
 ("Aşağıdakilerden hangisi tanımlama cümlesi değildir?", "Kitap okumak insanı mutlu eder.", ["Ansiklopedi, birçok konuda bilgi veren başvuru kitabıdır.", "Atlas, haritalardan oluşan kitaptır.", "Sözlük, bir dilin sözcüklerini anlamlarıyla veren kitaptır."], "Bu cümle bir kavramı tanımlamaz, bir görüş bildirir."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(DGY, ["“{x}” cümlesinde hangi düşünceyi geliştirme yolu kullanılmıştır?"], DGY_K), tanim_s(AMAC, ["“{t}” amacıyla kullanılan düşünceyi geliştirme yolu hangisidir?"]), dogru_s(S1, DS("Düşünceyi geliştirme yolları"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(DGY, ["“{x}” cümlesine hangi düşünceyi geliştirme yolu hâkimdir?"], DGY_K, ad='tur2'), bul_s(DGY, ["Hangi cümlede {k} yoluna başvurulmuştur?"], {k: kucuk1(k) for k in DGY_K}),
                     kavram_s(AMAC, ["{k} yolunun amacı nedir?"]), dogru_s(S1, YS("Düşünceyi geliştirme yolları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(DGY, ["Hangi cümlede {k} yolu kullanılmamıştır?"], {k: kucuk1(k) for k in DGY_K}, degil=True, ad='buld'), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Zamirler ----------------
ZAM = [("<b>Biz</b> yarın müzeye gideceğiz.", "Kişi zamiri"), ("<b>Onlar</b> parkta top oynuyor.", "Kişi zamiri"), ("Bu hediyeyi <b>sana</b> aldım.", "Kişi zamiri"), ("<b>Siz</b> de bizimle gelin.", "Kişi zamiri"),
       ("Öğretmen <b>beni</b> tahtaya kaldırdı.", "Kişi zamiri"),
       ("Ödevimi <b>kendim</b> yaptım.", "Dönüşlülük zamiri"), ("<b>Kendine</b> iyi bak.", "Dönüşlülük zamiri"), ("Kardeşim odasını <b>kendisi</b> topladı.", "Dönüşlülük zamiri"), ("Yemeğinizi <b>kendiniz</b> hazırlayın.", "Dönüşlülük zamiri"),
       ("<b>Şunlar</b> benim kitaplarım.", "İşaret zamiri"), ("<b>Bunu</b> annem ördü.", "İşaret zamiri"), ("<b>Öteki</b> daha güzel görünüyor.", "İşaret zamiri"), ("<b>Bunlar</b> çok eski fotoğraflar.", "İşaret zamiri"),
       ("<b>Herkes</b> sınıfa girdi.", "Belgisiz zamir"), ("<b>Birisi</b> kapıyı çaldı.", "Belgisiz zamir"), ("<b>Bazıları</b> erken gitti.", "Belgisiz zamir"), ("<b>Hepsi</b> sınavı geçti.", "Belgisiz zamir"),
       ("Bugün <b>kimse</b> gelmedi.", "Belgisiz zamir"),
       ("<b>Kim</b> geldi?", "Soru zamiri"), ("Çantanda <b>ne</b> var?", "Soru zamiri"), ("<b>Hangisini</b> seçtin?", "Soru zamiri"), ("<b>Neresi</b> daha güzel?", "Soru zamiri"), ("Kitapların <b>kaçını</b> okudun?", "Soru zamiri"),
       ("Benim kalemim mavi, <b>seninki</b> kırmızı.", "İlgi zamiri"), ("Bizim okul büyük, <b>onlarınki</b> küçük.", "İlgi zamiri"), ("Benim çantam eski, <b>Ayşe'ninki</b> yeni.", "İlgi zamiri")]
ZAM_K = ["Kişi zamiri", "Dönüşlülük zamiri", "İşaret zamiri", "Belgisiz zamir", "Soru zamiri", "İlgi zamiri"]
ZS = [("<b>Bu</b> kitap çok güzel.", "Sıfat"), ("<b>Bazı</b> öğrenciler geldi.", "Sıfat"), ("<b>Hangi</b> ülkeyi gezdin?", "Sıfat"), ("<b>Şu</b> tepeye çıkalım.", "Sıfat"), ("<b>Her</b> çocuk oyun sever.", "Sıfat"),
      ("<b>Bu</b> çok güzel.", "Zamir"), ("<b>Bazıları</b> geldi.", "Zamir"), ("<b>Hangisini</b> gezdin?", "Zamir"), ("<b>Şuraya</b> çıkalım.", "Zamir"), ("<b>Herkes</b> oyun sever.", "Zamir")]
ZG = {"Kişi zamiri": ["ben", "sen", "o", "biz", "siz", "onlar"], "Belgisiz zamir": ["herkes", "biri", "hepsi", "kimse", "bazıları", "birkaçı"],
      "Soru zamiri": ["kim", "ne", "hangisi", "neresi", "kaçı"], "İşaret zamiri": ["bunlar", "şunlar", "öteki", "beriki"]}
F2 = [("Zamir", "İsmin yerini tutan sözcük"), ("Kişi zamiri", "Kişilerin yerini tutan zamir (ben, sen, o…)"), ("Dönüşlülük zamiri", "“kendi” sözcüğüyle yapılan zamir"),
      ("İşaret zamiri", "Varlıkların yerini işaret yoluyla tutan zamir"), ("Belgisiz zamir", "Varlıkların yerini belirsiz olarak tutan zamir"), ("Soru zamiri", "Varlıkların yerini soru yoluyla tutan zamir"),
      ("İlgi zamiri", "“-ki” ekiyle yapılan, bir ismin yerini tutan zamir")]
S2 = [("Zamirler ismin yerini tutar.", True, ""), ("“Hangi kitabı okudun?” cümlesinde “hangi” soru zamiridir.", False, "ardından isim geldiği için soru sıfatıdır"),
      ("“Kendi” dönüşlülük zamiridir.", True, ""), ("Ardından isim gelen işaret sözcüğü zamirdir.", False, "sıfattır"), ("“Seninki” sözcüğündeki -ki ilgi zamiridir.", True, ""),
      ("“Herkes” belgisiz zamirdir.", True, ""), ("Kişi zamirleri yalnızca tekil olur.", False, "biz, siz, onlar çoğuldur"), ("“Kim” soru zamiridir.", True, ""),
      ("“Bunları” sözcüğü işaret zamiridir.", True, ""), ("Zamirler hâl eki alamaz.", False, "bana, onu, bizde gibi hâl ekleri alır")]
K2_K = L([
 ("İsmin yerini tutan sözcüklere ne ad verilir?", "Zamir", ["Sıfat", "Edat", "Bağlaç"], "Zamir (adıl) ismin yerini tutar."),
 ("Aşağıdakilerden hangisi kişi zamiri değildir?", "kendi", ["ben", "siz", "onlar"], "Kendi dönüşlülük zamiridir."),
 ("“<b>Sen</b> de bizimle gel.” cümlesinde koyu yazılan sözcük nedir?", "Kişi zamiri", ["Sıfat", "Edat", "Ünlem"], "Sen ikinci tekil kişi zamiridir."),
])
K2_Z = L([
 ("“Senin defterin yeni, benimki eski.” cümlesinde “benimki” sözcüğü neyin yerini tutar?", "Benim defterim", ["Senin defterin", "Yeni defter", "Eski kitap"], "-ki eki ismin (defter) yerini tutar."),
 ("Hangi cümlede “o” sözcüğü zamirdir?", "O, okulun en çalışkan öğrencisidir.", ["O kitabı okudum.", "O ev çok eski.", "O yolu bilmiyorum."], "Ardından isim gelmediğinde kişi zamiridir."),
 ("“Kimse bu soruyu çözemedi.” cümlesindeki zamir türü hangisidir?", "Belgisiz zamir", ["Kişi zamiri", "Soru zamiri", "Dönüşlülük zamiri"], "Kimse belirsiz kişileri karşılar."),
])
K2_C = L([
 ("“Bunu kendin mi yaptın, yoksa birileri mi yardım etti?” cümlesinde hangi zamir türü yoktur?", "İlgi zamiri", ["İşaret zamiri", "Dönüşlülük zamiri", "Belgisiz zamir"], "Bunu (işaret), kendin (dönüşlülük), birileri (belgisiz)."),
 ("I. Bu çanta kimin?<br>II. Bu kimin?<br>III. Hangi yol daha kısa?<br>IV. Hangisi daha kısa?<br>Hangi cümlelerde ilk sözcük zamir görevindedir?", "II ve IV", ["I ve III", "I ve II", "III ve IV"], "Ardından isim gelmeyen “bu” ve “hangisi” zamirdir."),
 ("“Onlar kendi işlerini kendileri yapar; bizimkiler ise hep başkasından yardım bekler.” cümlesindeki zamirlerle ilgili hangisi yanlıştır?", "“bizimkiler” işaret zamiridir.", ["“Onlar” kişi zamiridir.", "“kendileri” dönüşlülük zamiridir.", "“başkasından” belgisiz zamirdir."], "“Bizimkiler” -ki ekiyle kurulmuş ilgi zamiridir."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(ZAM, ["“{x}” cümlesinde koyu yazılan sözcük hangi zamir türündendir?"], ZAM_K), grup_s(ZG, ["“{x}” hangi zamir türüne girer?"]), tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Zamirler"))], 15, tavan=3),
 'zor': uret(K2_Z + [tur_s(ZAM, ["“{x}” cümlesindeki koyu yazılan zamirin türü nedir?"], ZAM_K, ad='tur2'), tur_s(ZS, ["“{x}” cümlesinde koyu yazılan sözcük sıfat mı zamir mi?"], ["Sıfat", "Zamir", "Edat", "Bağlaç"]),
                     kavram_s(F2, bol=(3, None)), dogru_s(S2, YS("Zamirler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(ZAM, ["Hangi cümlede {k} yoktur?"], {k: kucuk1(k) for k in ZAM_K}, degil=True, ad='buld'), bul_s(ZS, ["Hangi cümlede koyu yazılan sözcük {k}?"], {"Sıfat": "sıfat görevindedir", "Zamir": "zamir görevindedir"}),
                        oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Atatürk, ‘Hayatta en hakiki mürşit ilimdir.’ demiştir.” gibi cümleler hangi yola örnektir?", "Tanık gösterme", ["Tanımlama", "Örnekleme", "Sayısal veri"], "Ünlü birinin sözüne başvurulmuştur."),
   ("“<b>Ben</b> her sabah erken kalkarım.” cümlesindeki zamir türü hangisidir?", "Kişi zamiri", ["Belgisiz zamir", "İşaret zamiri", "Soru zamiri"], "Ben birinci tekil kişi zamiridir."),
   ("Tanımlama cümlelerinde sıkça hangi ek kullanılır?", "-dır/-dir", ["-ken", "-ince", "-erek"], "“Ada, … kara parçasıdır.”"),
   ("Aşağıdakilerden hangisi belgisiz zamirdir?", "birkaçı", ["kendi", "onlar", "kim"], "Birkaçı belirsiz sayıda varlığın yerini tutar."),
   ("“Bunlar kimin kitapları?” cümlesinde işaret zamiri hangisidir?", "Bunlar", ["kimin", "kitapları", "hiçbiri"], "Bunlar işaret zamiridir."),
   ("İki farklı ülkenin iklimini anlatırken benzerlik ve farklılıkları ortaya koymak hangi yoldur?", "Karşılaştırma", ["Tanımlama", "Tanık gösterme", "Benzetme"], "Karşılaştırma."),
   ("“Kendi” sözcüğü hangi zamir türündendir?", "Dönüşlülük zamiri", ["Kişi zamiri", "Soru zamiri", "İlgi zamiri"], "Kendi dönüşlülük zamiridir."),
   ("Bir düşünceyi örneklerle somutlaştırmaya ne denir?", "Örnekleme", ["Tanımlama", "Karşılaştırma", "Sayısal veri"], "Örnekleme."),
   ("“<b>Ne</b> yiyelim?” cümlesindeki zamir türü hangisidir?", "Soru zamiri", ["Belgisiz zamir", "İşaret zamiri", "Kişi zamiri"], "Ne, soru zamiridir."),
   ("Hangisi bir sayısal veri içerir?", "Okulumuzda 640 öğrenci var.", ["Okulumuz çok kalabalık.", "Okulumuz güzeldir.", "Okulumuzu seviyorum."], "640 kesin bir sayıdır."),
   ("“Onunki benimkinden daha büyük.” cümlesinde kaç ilgi zamiri vardır?", "2", ["1", "3", "0"], "Onunki ve benimki."),
 ]) + [tur_s(DGY, ["“{x}” cümlesinde kullanılan düşünceyi geliştirme yolu hangisidir?"], DGY_K, ad='turU'), tur_s(ZAM, ["“{x}” cümlesindeki koyu yazılan zamir hangi türdür?"], ZAM_K, ad='turU'),
       grup_s(ZG, ["“{x}” sözcüğü hangi zamir türüdür?"]), dogru_s(SU, DS("Düşünceyi geliştirme yolları ve zamirler"))], 20, tavan=3),
 'zor': uret(L([
   ("“Kitaplar insana yeni ufuklar açar. Örneğin ‘Küçük Prens’ çocuklara dostluğu anlatır. Bu kitap 300'den fazla dile çevrilmiştir.” paragrafında hangi yollar kullanılmıştır?", "Örnekleme ve sayısal veri", ["Tanımlama ve tanık gösterme", "Karşılaştırma ve benzetme", "Tanımlama ve karşılaştırma"], "Örneğin ... (örnekleme), 300'den fazla dil (sayısal veri)."),
   ("“Kimi insanlar kendini düşünür, kimileri herkesi.” cümlesinde hangi zamir türleri vardır?", "Belgisiz ve dönüşlülük zamiri", ["Kişi ve soru zamiri", "İşaret ve ilgi zamiri", "Soru ve dönüşlülük zamiri"], "Kimi/kimileri/herkes belgisiz, kendi dönüşlülük."),
   ("Bir metinde yazar konuyu bir uzmanın sözleriyle desteklemek istiyorsa hangi yolu seçmelidir?", "Tanık gösterme", ["Benzetme", "Tanımlama", "Karşılaştırma"], "Güvenilir birinin sözü tanık göstermedir."),
   ("“Hangisi” sözcüğü hangi cümlede soru zamiri olarak kullanılmıştır?", "Bu iki elbiseden hangisini beğendin?", ["Hangi elbiseyi beğendin?", "Hangi gün geleceksin?", "Hangi renk daha güzel?"], "Hangisi ismin yerini tutar; diğerlerinde “hangi” sıfattır."),
   ("“Dünya küçük bir köy gibidir; artık her ülke birbirine çok yakın.” cümlesinde hangi yol kullanılmıştır?", "Benzetme", ["Tanımlama", "Sayısal veri", "Tanık gösterme"], "Dünya bir köye benzetilmiştir."),
   ("“Siz kendinize güvenin; bizimkiler de size destek olacak.” cümlesinde hangi zamir türü yoktur?", "Soru zamiri", ["Kişi zamiri", "Dönüşlülük zamiri", "İlgi zamiri"], "Siz/size (kişi), kendinize (dönüşlülük), bizimkiler (ilgi)."),
 ]) + [bul_s(DGY, ["Hangi cümlede {k} yolundan yararlanılmıştır?"], {k: kucuk1(k) for k in DGY_K}, ad='bulU'), tur_s(ZS, ["“{x}” cümlesindeki koyu yazılan sözcüğün görevi hangisidir?"], ["Sıfat", "Zamir", "Edat", "Bağlaç"], ad='turU'),
       bul_s(ZAM, ["Hangi cümlede {k} kullanılmıştır?"], {k: kucuk1(k) for k in ZAM_K}, ad='bulU'), kavram_s(AMAC, ["“{k}” yolu hangi amaçla kullanılır?"]), dogru_s(SU, YS("Düşünceyi geliştirme yolları ve zamirler"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("(I) Deve, çöl iklimine uyum sağlamış bir hayvandır. (II) Bir deve bir seferde 100 litreden fazla su içebilir. (III) Deve, kumların üzerinde ağır ağır yüzen bir gemi gibidir. (IV) At hızlı koşar, deve ise uzun yol yürür.<br>Bu paragrafla ilgili hangisi yanlıştır?", "IV. cümlede tanık gösterme vardır.", ["I. cümlede tanımlama vardır.", "II. cümlede sayısal veri vardır.", "III. cümlede benzetme vardır."], "IV. cümlede karşılaştırma vardır."),
   ("“Bizimkiler bunu kendileri hazırlamış; kimse yardım etmemiş.” cümlesinde aşağıdaki zamirlerden hangisi yoktur?", "Soru zamiri", ["İlgi zamiri", "İşaret zamiri", "Belgisiz zamir"], "Bizimkiler (ilgi), bunu (işaret), kendileri (dönüşlülük), kimse (belgisiz)."),
   ("Bir öğrenci “Japon kültürü” hakkında yazdığı paragrafı daha inandırıcı yapmak istiyor. Hangi ekleme en uygun olur?", "Japonya'da yaşayan insanların yaklaşık yüzde 80'inin her gün toplu taşıma kullandığını belirten bir istatistik", ["Japonya'yı çok sevdiğini söylemek", "Japonya'nın güzel bir ülke olduğunu yazmak", "Japonya'yı hayal ettiği bir ülkeye benzetmek"], "Sayısal veri inandırıcılığı artırır."),
   ("I. Kim geldi?<br>II. Kim gelecekse gelsin.<br>III. Kimin kitabı bu?<br>“kim” sözcüğü hangilerinde soru zamiri olarak kullanılmıştır?", "I ve III", ["Yalnız I", "Yalnız II", "II ve III"], "II'de soru anlamı yoktur, belirsizlik bildirir."),
 ]) + [bul_s(DGY, ["Hangi cümlede {k} yoluna başvurulmamıştır?"], {k: kucuk1(k) for k in DGY_K}, degil=True, ad='bulUd'), bul_s(ZS, ["Hangi cümlede koyu yazılan sözcük {k}?"], {"Sıfat": "sıfattır", "Zamir": "zamirdir"}, ad='bulU2'),
       bul_s(ZAM, ["Hangi cümlede {k} bulunmaz?"], {k: kucuk1(k) for k in ZAM_K}, degil=True, ad='bulUd'), oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
