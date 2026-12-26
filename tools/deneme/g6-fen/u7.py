# 6. sınıf Fen Bilimleri · 7. ünite: Sürdürülebilir Yaşam ve Etkileşim
K = {}

# ---------------- K1 Biyoçeşitlilik ve tehditler ----------------
TH = {"biyoçeşitliliği tehdit eden etken": ["Ormanların yakılması ve yok edilmesi", "Kaçak avcılık", "Sulak alanların kurutulması", "Tarım ilaçlarının aşırı kullanılması", "Yabancı türlerin doğaya bırakılması", "Plansız kentleşme", "Su kirliliği"],
      "biyoçeşitliliği koruyan uygulama": ["Millî park ilan etmek", "Ağaçlandırma çalışmaları", "Tohum gen bankaları kurmak", "Av yasaklarına uymak", "Yaban hayatı koruma alanları oluşturmak", "Atıkları geri dönüştürmek", "Sulak alanları koruma altına almak"]}
ET = [("Ankara keçisi (tiftik keçisi)", "Ankara ve çevresine özgü, uzun ve parlak tüyleriyle bilinen bir hayvan"), ("Van kedisi", "Farklı renkteki gözleri ve suyu sevmesiyle bilinen, Van yöresine özgü kedi"),
      ("Kelaynak", "Birecik'te koruma altına alınan, nesli tehlike altındaki kuş"), ("Caretta caretta", "Akdeniz kıyılarımızdaki kumsallara yumurta bırakan deniz kaplumbağası"),
      ("Akdeniz foku", "Nesli tükenme tehlikesi altındaki, kıyı mağaralarında yaşayan deniz memelisi"), ("Anadolu parsı", "Anadolu'da yaşamış, nesli tükenmiş olduğu kabul edilen yaban kedisi"),
      ("Sığla ağacı", "Muğla çevresinde yetişen, reçinesi değerli, endemik bir ağaç")]
F1 = [("Biyoçeşitlilik", "Bir bölgede yaşayan canlı türlerinin çeşitliliği ve zenginliği"), ("Endemik tür", "Yalnızca belirli bir bölgede doğal olarak yaşayan tür"),
      ("Nesli tükenmiş tür", "Yeryüzünde hiçbir bireyi kalmamış tür"), ("Nesli tehlikedeki tür", "Birey sayısı çok azalmış, yok olma tehlikesi taşıyan tür"),
      ("Millî park", "Doğal ve kültürel değerleri korumak için ayrılmış koruma alanı"), ("Gen bankası", "Tohum ve genetik materyalin gelecek için saklandığı merkez"),
      ("Ekosistem", "Bir bölgedeki canlıların birbirleriyle ve cansız çevreyle oluşturduğu bütün")]
S1 = [("Türkiye biyoçeşitlilik açısından zengin bir ülkedir.", True, ""), ("Endemik türler dünyanın her yerinde yaşar.", False, "yalnızca belirli bir bölgede yaşar"),
      ("Kaçak avcılık biyoçeşitliliği azaltır.", True, ""), ("Sulak alanların kurutulması canlıların yaşam alanlarını yok eder.", True, ""),
      ("Bir türün nesli tükenirse besin zinciri etkilenebilir.", True, ""), ("Tarım ilaçlarının aşırı kullanımı faydalı böcekleri de öldürebilir.", True, ""),
      ("Biyoçeşitlilik yalnızca hayvanları kapsar.", False, "bitki, mantar ve mikroorganizmaları da kapsar"), ("Gen bankaları türlerin korunmasına katkı sağlar.", True, ""),
      ("Yabancı türlerin doğaya bırakılması yerli türlere zarar verebilir.", True, ""), ("Nesli tükenen bir tür yeniden doğada kendiliğinden ortaya çıkar.", False, "geri getirilemez"),
      ("Ormanlar pek çok canlıya yaşam alanı sağlar.", True, "")]
K1_K = L([("Yalnızca belirli bir bölgede doğal olarak yaşayan türlere ne ad verilir?", "Endemik tür", ["Yabancı tür", "Evcil tür", "Göçmen tür"], "Türkiye endemik bitki türleri bakımından zengindir."),
          ("Bir bölgedeki canlı türlerinin çeşitliliğine ne denir?", "Biyoçeşitlilik", ["Ekoloji", "Kirlilik", "Erozyon"], "Biyoçeşitlilik = canlı çeşitliliği.")])
K1_Z = L([("Türkiye'nin biyoçeşitlilik bakımından zengin olmasının nedenlerinden biri hangisidir?", "Farklı iklim ve yer şekillerine sahip olması", ["Yalnızca tek bir iklimin görülmesi", "Ormanlarının olmaması", "Denizlerle çevrili olmaması"], "Farklı ortamlar farklı canlılara yaşam alanı sunar."),
          ("Bir bölgede arıların sayısı hızla azalırsa aşağıdakilerden hangisi beklenir?", "Tozlaşmanın azalmasıyla meyve ve tohum veriminin düşmesi", ["Meyve veriminin artması", "Bitkilerin daha hızlı büyümesi", "Hiçbir değişiklik olmaması"], "Arılar tozlaşmada çok önemli rol oynar.")])
K1_C = L([("Bir göle dışarıdan getirilip bırakılan bir balık türü kısa sürede çoğalıp göldeki yerli balıkları azaltıyor. Bu durum için en doğru yorum hangisidir?", "Yabancı tür, besin ve yaşam alanı için yerli türlerle rekabet ederek biyoçeşitliliği azaltmıştır.", ["Biyoçeşitlilik artmıştır.", "Yerli türler bu durumdan yararlanmıştır.", "Gölün ekosistemi etkilenmemiştir."], "Yabancı türler dengeleri bozabilir."),
          ("Kelaynak kuşlarının Birecik'te koruma altına alınması hangi amaca hizmet eder?", "Nesli tehlikedeki bir türün yok olmasını önlemek", ["Kuşları evcilleştirmek", "Kuş sayısını azaltmak", "Turizmi engellemek"], "Koruma alanları türlerin devamını sağlar.")])
K[1] = {
 'kolay': uret(K1_K + [gs(TH, "“{x}” biyoçeşitlilik için nasıl bir durumdur?", ekstra=["biyoçeşitlilikle ilgisi olmayan durum", "yalnızca iklimi etkileyen durum"]), tanim_s(F1, bol=(0, 4)), tn(ET, "“{t}”<br>Bu açıklama hangi canlıya aittir?", 'et'), dogru_s(S1, DS("Biyoçeşitlilik"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(TH, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), kavram_s(F1), kv(ET, "{k} için hangisi doğrudur?", 'et2'), dogru_s(S1, YS("Biyoçeşitlilik"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [gh(TH, "Aşağıdakilerden hangisi {g} olarak gösterilemez?", degil=True), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=4),
}

# ---------------- K2 Yakıtlar ve çözümler ----------------
YK = {"katı yakıt": ["kömür", "odun", "linyit", "tezek", "pelet"], "sıvı yakıt": ["fuel-oil", "gazyağı", "mazot (motorin)", "benzin"], "gaz yakıt": ["doğal gaz", "LPG (tüp gaz)", "biyogaz"]}
YE = {"yenilenebilir enerji kaynağı": ["güneş enerjisi", "rüzgâr enerjisi", "jeotermal enerji", "hidroelektrik (su) enerjisi", "biyokütle enerjisi"], "yenilenemez enerji kaynağı": ["kömür", "petrol", "doğal gaz", "linyit"]}
CZ = {"hava kirliliğini azaltan davranış": ["Toplu taşıma araçlarını kullanmak", "Evlerde ısı yalıtımı yaptırmak", "Kaliteli ve uygun yakıt kullanmak", "Kısa mesafeleri yürüyerek gitmek", "Bacalara filtre takmak", "Ağaç dikmek"],
      "hava kirliliğini artıran davranış": ["Kalitesiz kömür yakmak", "Bacaları temizletmemek", "Kısa mesafelerde bile araba kullanmak", "Çöpleri açıkta yakmak", "Pencereleri açık bırakıp ısıtıcıyı sürekli çalıştırmak"]}
F2 = [("Fosil yakıt", "Milyonlarca yılda canlı kalıntılarından oluşan kömür, petrol ve doğal gaz gibi yakıtlar"), ("Yenilenebilir enerji", "Tükenmeyen ya da kısa sürede kendini yenileyen enerji kaynakları"),
      ("Isı yalıtımı", "Binalarda ısı kaybını azaltmak için yapılan uygulama"), ("Sera etkisi", "Atmosferdeki bazı gazların ısının uzaya kaçmasını engellemesi"),
      ("Küresel ısınma", "Yeryüzünün ortalama sıcaklığının artması"), ("Asit yağmuru", "Hava kirliliğine yol açan gazların yağmur suyuyla birleşerek yeryüzüne inmesi"),
      ("Karbonmonoksit zehirlenmesi", "Yanma tam olmadığında oluşan renksiz, kokusuz gazın solunmasıyla oluşan tehlikeli durum")]
S2 = [("Fosil yakıtlar yenilenebilir enerji kaynağıdır.", False, "yenilenemez"), ("Doğal gaz kömüre göre havayı daha az kirletir.", True, ""), ("Isı yalıtımı yakıt tasarrufu sağlar.", True, ""),
      ("Kömür sobası kullanılan evlerde baca temizliği önemlidir.", True, ""), ("Yakıtların yanması sonucu çıkan gazlar sera etkisini artırabilir.", True, ""),
      ("Güneş enerjisi tükenebilir bir kaynaktır.", False, "yenilenebilir"), ("Karbonmonoksit renksiz ve kokusuz bir gazdır.", True, ""),
      ("Odun gaz yakıttır.", False, "katı yakıttır"), ("Toplu taşıma kullanmak hava kirliliğini azaltır.", True, ""), ("Asit yağmurları ormanlara ve tarihî yapılara zarar verebilir.", True, ""),
      ("Isınmada kullanılan yakıtın türü hava kalitesini etkilemez.", False, "yakıt türü hava kalitesini çok etkiler")]
K2_K = L([("Hangisi bir fosil yakıttır?", "Kömür", ["Güneş", "Rüzgâr", "Su"], "Kömür canlı kalıntılarından milyonlarca yılda oluşur."),
          ("Binalarda ısı kaybını azaltan uygulamaya ne ad verilir?", "Isı yalıtımı", ["Havalandırma", "Topraklama", "Sulama"], "Yalıtım yakıt tüketimini azaltır.")])
K2_Z = L([("Kışın kömür sobası kullanılan evlerde soba borularının iyi kontrol edilmesinin nedeni nedir?", "Karbonmonoksit zehirlenmesini önlemek", ["Sobayı daha güzel göstermek", "Kömürü daha çabuk bitirmek", "Evin nemini artırmak"], "Bozuk bacadan sızan karbonmonoksit ölümcül olabilir."),
          ("Büyük şehirlerde kışın hava kirliliğinin artmasının temel nedeni hangisidir?", "Isınma amaçlı yakıtların yoğun kullanımı", ["Yağmurların artması", "Ağaçların yaprak dökmesi", "Günlerin kısalması"], "Kalitesiz yakıtlar havaya zararlı gazlar ve is salar.")])
K2_C = L([("Bir aile evinde ısı yalıtımı yaptırıp kömür yerine doğal gaz kullanmaya başlıyor. Bu değişikliğin sonuçları için hangisi söylenebilir?", "Yakıt tüketimi ve havaya salınan kirletici miktarı azalır.", ["Yakıt tüketimi artar.", "Hava kirliliği artar.", "Evin ısınması zorlaşır."], "Yalıtım ısı kaybını, doğal gaz ise kirletici salımını azaltır."),
          ("Güneş ve rüzgâr enerjisinin fosil yakıtlara göre en önemli üstünlüğü hangisidir?", "Yenilenebilir olmaları ve havayı kirletmemeleri", ["Her zaman ve her yerde aynı miktarda elde edilmeleri", "Hiç yatırım gerektirmemeleri", "Taşınabilir olmaları"], "Tükenmez ve temiz kaynaklardır.")])
K[2] = {
 'kolay': uret(K2_K + [gs(YK, "“{x}” hangi yakıt türündendir?", ekstra=["yakıt değildir", "nükleer yakıt"]), tanim_s(F2, bol=(0, 4)), gs(YE, "“{x}” nasıl bir enerji kaynağıdır?", 'ye', ekstra=["enerji kaynağı değildir", "yalnızca gece kullanılan kaynak"]), dogru_s(S2, DS("Yakıtlar ve çevre"))], 15, tavan=4),
 'zor': uret(K2_Z + [gh(CZ, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), gh(YK, "Aşağıdakilerden hangisi bir {g}tır?".replace("{g}tır", "{g} örneğidir"), ad='yk'), kavram_s(F2), dogru_s(S2, YS("Isınma amaçlı yakıtlar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [gh(CZ, "Aşağıdakilerden hangisi {g} sayılmaz?", degil=True), gh(YE, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='yed'), oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Kömür, petrol ve doğal gaz gibi yakıtlara genel olarak ne ad verilir?", "Fosil yakıt", ["Yenilenebilir enerji", "Biyogaz", "Nükleer enerji"], "Canlı kalıntılarından oluşmuşlardır."),
                  ("Hangisi biyoçeşitliliği korumaya yönelik bir çalışmadır?", "Ağaçlandırma", ["Orman yakmak", "Kaçak avlanmak", "Sulak alan kurutmak"], "Ağaçlandırma canlılara yaşam alanı sağlar.")]) +
               [gs(TH, "“{x}” hangi gruba girer?", 'thU', ekstra=["biyoçeşitlilikle ilgisi olmayan durum", "yalnızca iklimi etkileyen durum"]), gs(YK, "“{x}” hangi yakıt türüne girer?", 'ykU', ekstra=["yakıt değildir", "nükleer yakıt"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), tn(ET, "“{t}” Bu hangi canlıdır?", 'etU'), gs(CZ, "“{x}” nasıl bir davranıştır?", 'czU', ekstra=["çevreyle ilgisi olmayan davranış", "yalnızca suyu kirleten davranış"])], 20, tavan=4),
 'zor': uret([gh(TH, "Hangisi {g} olarak gösterilebilir?", ad='thU2'), gh(CZ, "Hangisi {g} olarak gösterilebilir?", ad='czU2'), gh(YE, "Hangisi {g} olarak gösterilebilir?", ad='yeU'), kv(F1 + F2, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Sürdürülebilir yaşamla ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bir şehirde hem hava kirliliğini azaltmak hem de biyoçeşitliliği korumak için en uygun uygulama hangisidir?", "Şehir çevresinde ağaçlandırma yapmak ve yeşil alanları korumak", ["Ormanlık alanlara fabrika kurmak", "Sulak alanları kurutup konut yapmak", "Kalitesiz kömür kullanımını artırmak"], "Ağaçlar havayı temizler ve canlılara yaşam alanı sağlar."),
                  ("Fosil yakıtların aşırı kullanımının küresel ölçekteki en önemli sonucu hangisidir?", "Sera etkisinin artmasıyla küresel ısınma", ["Ozon tabakasının kalınlaşması", "Yağışların her yerde eşit artması", "Biyoçeşitliliğin artması"], "Yanma sonucu çıkan karbondioksit sera etkisini güçlendirir."),
                  ("Endemik bir bitkinin yetiştiği tek vadiye baraj yapılması planlanıyor. Bu durumun en büyük riski nedir?", "Bitkinin neslinin tamamen tükenmesi", ["Bitkinin başka ülkelere yayılması", "Bitkinin daha hızlı çoğalması", "Bitkinin yeni bir türe dönüşmesi"], "Endemik tür başka yerde doğal olarak yaşamadığından yaşam alanının kaybı neslini tüketebilir.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(TH, "Hangisi {g} olarak gösterilemez?", degil=True, ad='thUd'), gh(CZ, "Hangisi {g} sayılamaz?", degil=True, ad='czUd'), dogru_s(SU, YS("Sürdürülebilir yaşam"), yanlis=True)], 20, tavan=4),
}
