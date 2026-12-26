# 6. sınıf Din Kültürü · 3. ünite: Ahlaki Davranışlar
K = {}

# ---------------- K1 Doğru sözlü ve merhametli olmak ----------------
DG = {"doğruluk örneği": ["Hatasını kabul etmek", "Sınavda kendi bilgisiyle cevap vermek", "Verdiği sözü tutmak", "Bulduğu cüzdanı sahibine ulaştırmak", "Alışverişte fazla verilen para üstünü geri vermek", "Bilmediği konuda “bilmiyorum” demek"],
      "doğruluğa aykırı davranış": ["Suçu başkasına atmak", "Kopya çekmek", "Sözünden dönmek", "Bozuk malı sağlam diye satmak", "Ödevi yapmadığı hâlde yaptım demek", "Olayları abartarak anlatmak"]}
MR = {"merhamet örneği": ["Sokak hayvanlarına su ve mama bırakmak", "Hasta komşuyu ziyaret etmek", "Yaşlılara yardım etmek", "Ağaçlara ve çiçeklere zarar vermemek", "Üzgün arkadaşını teselli etmek", "Depremzedelere yardım göndermek"],
      "merhametle bağdaşmayan davranış": ["Hayvanlara eziyet etmek", "Zor durumdaki birine gülmek", "Ağaç dallarını kırmak", "Arkadaşıyla alay etmek", "Yardım isteyeni geri çevirmek"]}
F1 = [("Doğruluk", "Sözde, davranışta ve işte dürüst olmak"), ("Merhamet", "Başkalarının acısını hissedip onlara iyilik yapmak"), ("el-Emîn", "Peygamberimize gençliğinde verilen “güvenilir” anlamındaki lakap"),
      ("Yalan", "Gerçeğe aykırı söz söylemek"), ("Güven", "İnsanlar arasında doğrulukla oluşan inanç ve huzur"), ("Şefkat", "Sevgi ve acıma duygusuyla yaklaşmak")]
S1 = [("Peygamberimiz gençliğinde el-Emîn diye anılmıştır.", True, ""), ("Yalan güveni yok eder.", True, ""), ("Merhamet yalnızca insanlara gösterilir.", False, "hayvanlara ve doğaya da gösterilir"),
      ("Hatayı kabul etmek doğruluğun göstergesidir.", True, ""), ("Kopya çekmek doğrulukla bağdaşır.", False, "doğruluğa aykırıdır"), ("Susuz köpeğe su veren kişinin bağışlandığı hadiste anlatılır.", True, ""),
      ("Doğruluk yalnızca sözde olur.", False, "sözde, davranışta ve işte olur"), ("Merhamet toplumda dayanışmayı artırır.", True, ""), ("Verdiği sözü tutmak doğruluktur.", True, ""), ("Doğruluk insanlar arasında güveni artırır.", True, "")]
K1_K = L([("Peygamberimize gençliğinde verilen “güvenilir kişi” anlamındaki lakap hangisidir?", "el-Emîn", ["Hâtemü'l-Enbiyâ", "Habibullah", "Halilullah"], "el-Emîn = güvenilir."),
          ("Başkalarının acısını hissedip onlara iyilik yapmaya ne ad verilir?", "Merhamet", ["Kibir", "İsraf", "Gıybet"], "Merhamet = acıma ve iyilik.")])
K1_Z = L([("Peygamberimizin susuz kalan köpeğe su veren kişinin bağışlandığını anlatması neyi gösterir?", "Merhametin hayvanlara da gösterilmesi gerektiğini", ["Köpeklerin kutsal olduğunu", "Suyun değersiz olduğunu", "Merhametin yalnızca insanlara gösterildiğini"], "Merhamet tüm canlılara gösterilir."),
          ("Kırdığı vazoyu kardeşinin üstüne atmayıp annesine itiraf eden Can hangi değeri göstermiştir?", "Doğruluk", ["Cömertlik", "Sabır", "Tasarruf"], "Hatasını kabul etmek doğruluktur.")])
K1_C = L([("Bir esnafın tartıda hile yapmaması ve malının kusurunu müşteriye söylemesi hem kendisine hem topluma ne kazandırır?", "Güven ve huzur", ["Haksız kazanç", "Kavga", "Kuşku"], "Doğruluk ticarette güven sağlar."),
          ("“Merhamet etmeyene merhamet olunmaz.” hadisi bize ne öğretir?", "İyilik ve merhametin karşılıklı olduğunu", ["Merhametin gereksiz olduğunu", "Yalnızca akrabalara merhamet edileceğini", "Merhametin zayıflık olduğunu"], "Merhamet eden merhamet görür.")])
K[1] = {
 'kolay': uret(K1_K + [gs(DG, "“{x}” nasıl bir davranıştır?", ekstra=["ibadet çeşidi", "bayram geleneği"]), gs(MR, "“{x}” için hangisi söylenebilir?", 'mr', ekstra=["ibadet çeşidi", "bayram geleneği"]), tanim_s(F1, bol=(0, 3)), dogru_s(S1, DS("Doğruluk ve merhamet"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(DG, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), gh(MR, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", ad='mr2'), kavram_s(F1), dogru_s(S1, YS("Doğruluk ve merhamet"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [gh(DG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), gh(MR, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='mrd'), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(3, None))], 15, tavan=3),
}

# ---------------- K2 Selamlaşma, konuşma ve yeme-içme adabı ----------------
AD = {"Selamlaşma adabı": ["“Esselamü aleyküm” diyerek selam vermek", "Selama “Ve aleyküm selam” diye karşılık vermek", "Tanıdık-tanımadık herkese selam vermek", "Bir ortama girerken önce selam vermek"],
      "Konuşma adabı": ["Karşısındakinin sözünü kesmemek", "Yüksek sesle konuşmamak", "Doğru ve güzel söz söylemek", "Konuşurken karşısındakinin yüzüne bakmak"],
      "Yeme-içme adabı": ["Yemeğe besmeleyle başlamak", "Sağ elle yemek", "Önünden yemek", "Yemeği israf etmemek", "Yemek sonunda şükretmek"]}
F2 = [("Adap", "Bir işi yaparken uyulması gereken güzel davranış kuralları"), ("Nezaket", "İncelik ve kibarlık"), ("Besmele", "“Bismillahirrahmanirrahim” diyerek bir işe başlamak"),
      ("Şükür", "Nimetlerin Allah'tan geldiğini bilip teşekkür etmek"), ("İsraf", "Bir şeyi gereğinden fazla ve boşuna harcamak"), ("Selam", "Karşılaşınca esenlik dileme")]
S2 = [("Selam yalnızca tanıdıklara verilir.", False, "herkese verilir"), ("Yemeğe besmeleyle başlanır.", True, ""), ("Yemekte israf etmemek adabın parçasıdır.", True, ""),
      ("Konuşurken karşıdakinin sözünü kesmek nezakettir.", False, "söz kesilmez"), ("“Selamı aranızda yayınız.” bir hadistir.", True, ""), ("Yemek sonunda şükredilir.", True, ""),
      ("Peygamberimiz midenin tamamını yemekle doldurmayı tavsiye etmiştir.", False, "üçte birini yemeğe, üçte birini suya, üçte birini nefese ayırmayı tavsiye etmiştir"), ("Nezaket incelik ve kibarlıktır.", True, ""),
      ("Yüksek sesle konuşmamak konuşma adabıdır.", True, ""), ("Selama karşılık vermek güzel bir davranıştır.", True, "")]
K2_K = L([("“Esselamü aleyküm” diyen birine nasıl karşılık verilir?", "Ve aleyküm selam", ["Hoş geldiniz", "Elhamdülillah", "İnşallah"], "Selama “Ve aleyküm selam” ile karşılık verilir."),
          ("Bir işi yaparken uyulması gereken güzel davranış kurallarına ne ad verilir?", "Adap", ["İsraf", "Kibir", "Fidye"], "Adap = davranış kuralları.")])
K2_Z = L([("Peygamberimizin midenin üçte birini yemeğe, üçte birini suya, üçte birini nefese ayırmayı tavsiye etmesi hangi tutumu öğütler?", "Ölçülü yemeyi", ["Hiç yememeyi", "Çok yemeyi", "Hızlı yemeyi"], "Ölçülülük yeme-içme adabıdır."),
          ("Sınıfa giren öğrencinin önce selam vermesi hangi adaba örnektir?", "Selamlaşma adabı", ["Yeme-içme adabı", "Giyinme adabı", "Uyku adabı"], "Bir ortama girerken selam verilir.")])
K2_C = L([("Bir aile yemekte telefonla ilgilenmeden sohbet ediyor, tabaklarını bitiriyor ve yemek sonunda “Elhamdülillah” diyor. Bu davranışlar hangi değerleri birlikte yansıtır?", "Aile bağı, israftan kaçınma ve şükür", ["Bencillik ve israf", "Kibir ve öfke", "Yalnızlık ve sessizlik"], "Yeme-içme adabı ve şükür bir aradadır."),
          ("“Selamı aranızda yayınız.” hadisi toplum hayatına ne kazandırır?", "İnsanlar arasında sevgi, yakınlık ve barış", ["Rekabet ve kıskançlık", "Yalnızlık", "Tartışma"], "Selam gönülleri yakınlaştırır.")])
K[2] = {
 'kolay': uret(K2_K + [gs(AD, "“{x}” hangi adaba örnektir?", ekstra=["Uyku adabı"]), tanim_s(F2, bol=(0, 3)), dogru_s(S2, DS("Adap"))], 15, tavan=5),
 'zor': uret(K2_Z + [gh(AD, "Aşağıdakilerden hangisi “{g}” kapsamındadır?"), kavram_s(F2), dogru_s(S2, YS("Adap"), yanlis=True), tanim_s(F2, "“{t}” hangi kavramdır?", bol=(3, None))], 15, tavan=4),
 'cokzor': uret(K2_C + [gh(AD, "Aşağıdakilerden hangisi “{g}” kapsamında değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), kv(F2, "{k} için doğru açıklama hangisidir?", 'f2k')], 15, tavan=4),
}

# ---------------- K3 Vatanımızı sevmek; Kunut duaları ----------------
VS = {"vatan sevgisini gösteren davranış": ["Çevreyi temiz tutmak", "Kurallara uymak", "Kamu malını korumak", "Şehitleri rahmetle anmak", "Gazilere saygı göstermek", "İyi bir eğitim alıp ülkesine faydalı olmak"],
      "vatan sevgisiyle bağdaşmayan davranış": ["Kamu malına zarar vermek", "Parktaki banklara yazı yazmak", "Çöpleri yere atmak", "Vergi kaçırmak", "Ormanda ateş yakıp söndürmeden gitmek"]}
F3 = [("Vatan", "Üzerinde özgürce yaşadığımız, ibadet ettiğimiz topraklar"), ("Şehit", "Vatan uğruna canını veren kişi"), ("Gazi", "Savaşa katılıp sağ dönen kişi"),
      ("Kunut duaları", "Vitir namazının üçüncü rekâtında okunan iki dua"), ("Vitir namazı", "Yatsı namazından sonra kılınan, üç rekâtlı namaz"), ("Kamu malı", "Herkesin ortak kullanımına ait mal ve hizmetler")]
S3 = [("Kunut duaları vitir namazında okunur.", True, ""), ("Kunut duaları sabah namazının ilk rekâtında okunur.", False, "vitir namazının üçüncü rekâtında okunur"), ("Vatan uğruna canını verene şehit denir.", True, ""),
      ("Savaşa katılıp sağ dönene gazi denir.", True, ""), ("Kamu malına zarar vermek vatan sevgisiyle bağdaşır.", False, "bağdaşmaz"), ("Kunut duaları iki duadan oluşur.", True, ""),
      ("Birinci Kunut duası “Allâhümme innâ nesteînüke…” diye başlar.", True, ""), ("Vatanı sevmek yalnızca savaş zamanında gösterilir.", False, "her zaman; temiz tutmak, kurallara uymak ve faydalı olmakla gösterilir"),
      ("Kunut dualarında Allah'tan yardım ve bağışlanma dilenir.", True, ""), ("Şehitlerimizi rahmetle anarız.", True, "")]
K3_K = L([("Vatan uğruna canını veren kişiye ne ad verilir?", "Şehit", ["Gazi", "Hafız", "Mümin"], "Şehit = vatan uğruna canını veren."),
          ("Kunut duaları hangi namazda okunur?", "Vitir namazı", ["Sabah namazı", "Bayram namazı", "Cuma namazı"], "Kunut duaları vitir namazında okunur.")])
K3_Z = L([("Kunut dualarındaki “Bize verdiğin nimetler için sana şükreder, nankörlük etmeyiz.” ifadesi hangi değeri öne çıkarır?", "Şükür", ["İsraf", "Kibir", "Öfke"], "Nimetlere şükür."),
          ("Okul bahçesindeki ağaçları sulayan ve sıraları çizmeyen öğrenciler hangi değeri davranışa dönüştürmüştür?", "Vatan sevgisi ve kamu malına saygı", ["Bencillik", "İsraf", "Tembellik"], "Kamu malını korumak vatan sevgisidir.")])
K3_C = L([("Bir öğrencinin “Vatanımı seviyorum.” deyip parktaki oyuncaklara zarar vermesi için ne söylenebilir?", "Sözü ile davranışı çelişmektedir; vatan sevgisi davranışla gösterilir.", ["Vatan sevgisini doğru göstermektedir.", "Parklar vatanın parçası değildir.", "Bu davranış kamu malına saygıdır."], "Vatan sevgisi kamu malını korumayı gerektirir."),
          ("Kunut dualarında “Yalnız sana kulluk eder, rahmetini umar ve azabından korkarız.” denmesi neyi gösterir?", "Kulun yalnızca Allah'a ibadet edip O'na güvendiğini", ["Kulun Allah'tan başkasına da ibadet ettiğini", "Duanın yalnızca bayramda okunduğunu", "Duanın namazla ilgisi olmadığını"], "Tevhid ve tevekkül.")])
K[3] = {
 'kolay': uret(K3_K + [gs(VS, "“{x}” nasıl bir davranıştır?", ekstra=["ibadet çeşidi", "yeme-içme adabı"]), tanim_s(F3, bol=(0, 4)), dogru_s(S3, DS("Vatan sevgisi ve Kunut duaları"))], 15, tavan=5),
 'zor': uret(K3_Z + [gh(VS, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kavram_s(F3), dogru_s(S3, YS("Vatan sevgisi ve Kunut duaları"), yanlis=True), tanim_s(F3, "“{t}” hangi kavramdır?", bol=(4, None))], 15, tavan=4),
 'cokzor': uret(K3_C + [gh(VS, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S3), oncul_s(S3, 4), kv(F3, "{k} için doğru açıklama hangisidir?", 'f3k')], 15, tavan=4),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret(L([("Savaşa katılıp sağ dönen kişiye ne ad verilir?", "Gazi", ["Şehit", "Hafız", "İmam"], "Gazi = savaştan sağ dönen."),
                  ("Yemeğe nasıl başlanır?", "Besmeleyle", ["Şükürle", "Selamla", "Duasız"], "Yemeğe besmeleyle başlanır.")]) +
               [gs(DG, "“{x}” hangi gruptadır?", 'dgU', ekstra=["ibadet çeşidi", "bayram geleneği"]), gs(AD, "“{x}” hangi adaptır?", 'adU', ekstra=["Uyku adabı"]), gs(VS, "“{x}” hangi gruptadır?", 'vsU', ekstra=["ibadet çeşidi", "yeme-içme adabı"]), tn(F1 + F2 + F3, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(MR, "“{x}” hangi gruptadır?", 'mrUk', ekstra=["ibadet çeşidi", "bayram geleneği"])], 20, tavan=4),
 'zor': uret(L([("Doğru sözlü olmak ile güven arasındaki ilişki nasıldır?", "Doğruluk arttıkça güven de artar.", ["Doğruluk güveni azaltır.", "İkisi arasında ilişki yoktur.", "Güven yalanla kazanılır."], "Doğruluk güvenin temelidir.")]) +
             [gh(MR, "Hangisi “{g}” olarak gösterilebilir?", ad='mrU'), gh(AD, "Hangisi “{g}” kapsamındadır?", ad='adU2'), gh(VS, "Hangisi “{g}” olarak gösterilebilir?", ad='vsU2'), kv(F1 + F2 + F3, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Ahlaki davranışlarla ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bir öğrenci, yolda bulduğu parayı sahibine ulaştırıyor, sokak kedilerine su bırakıyor ve parktaki çöpleri topluyor. Bu davranışlar sırasıyla hangi değerleri yansıtır?", "Doğruluk – merhamet – vatan sevgisi", ["Merhamet – doğruluk – israf", "Vatan sevgisi – kibir – merhamet", "Doğruluk – israf – nezaket"], "Emanete sadakat, canlılara şefkat, çevreyi korumak."),
                  ("Peygamberimizin hem el-Emîn diye anılması hem de hayvanlara merhameti öğütlemesi, onun ahlakı hakkında neyi gösterir?", "Doğruluğu ve merhameti bir arada yaşadığını", ["Yalnızca ticaretle ilgilendiğini", "Yalnızca insanlara değer verdiğini", "Ahlaka önem vermediğini"], "Peygamberimiz güzel ahlakın örneğidir.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(DG, "Hangisi “{g}” sayılmaz?", degil=True, ad='dgUd'), gh(VS, "Hangisi “{g}” sayılmaz?", degil=True, ad='vsUd'), gh(AD, "Hangisi “{g}” kapsamında değildir?", degil=True, ad='adUd'), dogru_s(SU, YS("Ahlaki davranışlar"), yanlis=True)], 20, tavan=4),
}
