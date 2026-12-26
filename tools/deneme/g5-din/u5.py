# 5. sınıf Din Kültürü · 5. ünite: Mimarimizde Dinî Motifler
K = {}

# ---------------- K1 Dinin mimarimize etkisi ----------------
KUL = [("Medrese", "Külliyede eğitim verilen bölüm"), ("İmaret", "Külliyede yoksullara yemek verilen bölüm (aşevi)"), ("Darüşşifa", "Külliyede hastaların tedavi edildiği bölüm (şifahane)"),
       ("Kütüphane", "Külliyede kitapların saklandığı ve okunduğu bölüm"), ("Hamam", "Külliyede temizlik için yapılan yıkanma yeri"), ("Kervansaray", "Yolcuların ve kervanların konakladığı yapı")]
SANAT = [("Hat", "Güzel yazı sanatı"), ("Tezhip", "Altın yaldız ve boyalarla süsleme sanatı"), ("Ebru", "Su üzerine boyalarla desen yapıp kâğıda aktarma sanatı"), ("Çini", "Renkli desenli, sırlı seramik süsleme"),
         ("Minyatür", "Kitaplarda küçük resim yapma sanatı"), ("Naat", "Peygamberimizi öven şiir"), ("Münacat", "Allah'a yakarış şiiri"), ("Mevlid", "Süleyman Çelebi'nin Peygamberimizin doğumunu anlatan eseri")]
YAP = {"Külliyede yer alan bir yapı": ["Medrese", "İmaret", "Darüşşifa", "Kütüphane", "Hamam"], "Dinin etkisiyle gelişen bir sanat dalı": ["Hat", "Tezhip", "Ebru", "Çini", "Minyatür"]}
S1 = [("Külliyeler yalnızca ibadet için kullanılırdı.", False, "eğitim, sağlık ve sosyal yardım için de kullanılırdı"), ("Mimar Sinan Osmanlı döneminin ünlü mimarıdır.", True, ""),
      ("Mescitte genellikle cuma namazı kılınmaz.", True, ""), ("İmaret hastaların tedavi edildiği yerdir.", False, "yoksullara yemek verilen yerdir; tedavi darüşşifada yapılır"),
      ("Süleymaniye Camii Mimar Sinan'ın eseridir.", True, ""), ("Hat güzel yazı sanatıdır.", True, ""), ("Medrese külliyede eğitim verilen bölümdür.", True, ""),
      ("Naat Allah'a yakarış şiiridir.", False, "Peygamberimizi öven şiirdir; Allah'a yakarış münacattır"), ("Selimiye Camii Mimar Sinan'ın ustalık eseridir.", True, ""),
      ("Darüşşifa külliyede hastaların tedavi edildiği bölümdür.", True, "")]
K1_K = L([
 ("Mimar Sinan hangi devletin mimarıdır?", "Osmanlı Devleti", ["Selçuklu Devleti", "Emevi Devleti", "Abbasi Devleti"], "Mimar Sinan Osmanlı mimarıdır."),
 ("Cuma ve bayram namazlarının kılındığı büyük ibadet yerine ne denir?", "Cami", ["Mescit", "Medrese", "İmaret"], "Büyük ibadet yeri camidir."),
 ("Süleyman Çelebi'nin Peygamberimizin doğumunu anlatan eseri hangisidir?", "Mevlid", ["Mesnevi", "Divan", "Kutadgu Bilig"], "Süleyman Çelebi Mevlid'i yazmıştır."),
])
K1_Z = L([
 ("Külliyelerin topluma sağladığı hizmetler hangi seçenekte doğru verilmiştir?", "İbadet, eğitim, sağlık ve yardımlaşma", ["Yalnızca ibadet", "Yalnızca ticaret", "Savunma ve savaş"], "Külliyeler çok amaçlı yapı topluluklarıdır."),
 ("Mimar Sinan'ın “kalfalık eserim” dediği yapı hangisidir?", "Süleymaniye Camii", ["Selimiye Camii", "Şehzade Camii", "Sultanahmet Camii"], "Çıraklık Şehzade, kalfalık Süleymaniye, ustalık Selimiye."),
 ("Yunus Emre'nin ilahileri hangi alanda dinin etkisini gösterir?", "Edebiyat", ["Mimari", "Tıp", "Ticaret"], "İlahiler dinî edebiyat örnekleridir."),
])
K1_C = L([
 ("Bir külliyede bir öğrenci medresede ders görüyor, öğle yemeğini imarette yiyor, hastalanınca darüşşifada tedavi oluyor. Bu durum külliyelerin hangi özelliğini gösterir?", "Toplumun pek çok ihtiyacını bir arada karşılamasını", ["Yalnızca ibadet yeri olmasını", "Yalnızca zenginlere hizmet etmesini", "Sadece eğitim yeri olmasını"], "Külliye bir sosyal merkezdir."),
 ("Mimar Sinan'ın eserleri sırasıyla çıraklık, kalfalık ve ustalık olarak hangi seçenekte doğru verilmiştir?", "Şehzade – Süleymaniye – Selimiye", ["Selimiye – Süleymaniye – Şehzade", "Süleymaniye – Şehzade – Selimiye", "Sultanahmet – Selimiye – Süleymaniye"], "Mimar Sinan'ın kendi değerlendirmesi."),
 ("Camilerin iç süslemesinde hat, çini ve tezhip sanatlarının birlikte kullanılması neyi gösterir?", "Dinin farklı sanat dallarının gelişmesine katkı sağladığını", ["Sanatların birbirinden bağımsız olduğunu", "Camilerin süslenmemesi gerektiğini", "Sanatın dinle ilgisi olmadığını"], "Din, sanatların gelişimini etkilemiştir."),
])
K[1] = {
 'kolay': uret(K1_K + [tanim_s(KUL, bol=(0, 4)), grup_hangi_s(YAP, ["Aşağıdakilerden hangisi {g}dır?"]), tanim_s(SANAT, bol=(0, 4)), dogru_s(S1, DS("Dinin mimariye etkisi"))], 15, tavan=3),
 'zor': uret(K1_Z + [kavram_s(KUL, bol=(2, None)), kavram_s(SANAT, bol=(4, None)), grup_s(YAP, ["“{x}” aşağıdakilerden hangisidir?"], "{x} → {g}.", ekstra=["Bir ibadet çeşidi", "Bir namaz vakti"]), dogru_s(S1, YS("Külliye ve dinî sanatlar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tanim_s(SANAT, ["“{t}” Bu tanım hangisine aittir?"], bol=(4, None)), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Caminin bölümleri ve cami örnekleri ----------------
BOL = [("Mihrap", "Kıble yönünü gösteren, imamın namaz kıldırdığı oyuk"), ("Minber", "Cuma ve bayramlarda hutbe okunan merdivenli yer"), ("Kürsü", "Vaaz verilen yükseltilmiş yer"),
       ("Minare", "Ezanın okunduğu yüksek kule"), ("Kubbe", "Ana mekânı örten yarım küre biçimli çatı"), ("Şadırvan", "Avluda abdest alınan musluklu yapı"),
       ("Son cemaat yeri", "Caminin girişindeki, namaza geç kalanların da kullandığı bölüm"), ("Müezzin mahfili", "Müezzinin bulunduğu yüksek bölüm"), ("Şerefe", "Minaredeki balkon")]
CAMI = [("Selimiye Camii", "Edirne"), ("Süleymaniye Camii", "İstanbul"), ("Divriği Ulu Camii", "Sivas"), ("Bursa Ulu Camii", "Bursa"), ("Sultanahmet Camii", "İstanbul")]
OZC = [("Mimar Sinan'ın “ustalık eserim” dediği, UNESCO Dünya Mirası listesindeki cami", "Selimiye Camii"), ("Altı minaresi ve mavi çinileriyle tanınan cami", "Sultanahmet Camii"),
       ("Taş işçiliğiyle ünlü, darüşşifasıyla birlikte UNESCO Dünya Mirası listesindeki cami", "Divriği Ulu Camii"), ("20 kubbesi ve hat yazılarıyla tanınan cami", "Bursa Ulu Camii"),
       ("Mimar Sinan'ın “kalfalık eserim” dediği külliyenin camisi", "Süleymaniye Camii")]
def cami_s(R):
    c, s = R.choice(CAMI)
    return q(f"{c} hangi şehrimizdedir?", s, sec(R, s, ["Edirne", "İstanbul", "Sivas", "Bursa", "Konya", "Kayseri"]), f"{c} → {s}.")
def ozc_s(R):
    t, d = R.choice(OZC)
    return q(f"{t} hangisidir?", d, sec(R, d, [y for _, y in OZC if y != d]), f"{t}: {d}.")
S2 = [("Hutbe minberde okunur.", True, ""), ("Vaaz minberde verilir.", False, "vaaz kürsüde verilir"), ("Mihrap kıble yönünü gösterir.", True, ""), ("Şadırvan abdest almak için kullanılır.", True, ""),
      ("Selimiye Camii İstanbul'dadır.", False, "Edirne'dedir"), ("Divriği Ulu Camii UNESCO Dünya Mirası listesindedir.", True, ""), ("Minarede ezan okunur.", True, ""),
      ("Sultanahmet Camii altı minaresiyle tanınır.", True, ""), ("Kubbe caminin abdest alınan bölümüdür.", False, "ana mekânı örten çatıdır"), ("Minaredeki balkonlara şerefe denir.", True, "")]
K2_K = L([
 ("Camide ezanın okunduğu bölüm hangisidir?", "Minare", ["Mihrap", "Kubbe", "Kürsü"], "Ezan minareden okunur."),
 ("Divriği Ulu Camii en çok neyiyle ünlüdür?", "Taş işçiliğiyle", ["Altı minaresiyle", "Mavi çinileriyle", "Yirmi kubbesiyle"], "Divriği taş süslemeleriyle ünlüdür."),
 ("Sultanahmet Camii'nin kaç minaresi vardır?", "6", ["2", "4", "8"], "Sultanahmet Camii altı minarelidir."),
])
K2_Z = L([
 ("Hutbe ile vaaz arasındaki fark hangisidir?", "Hutbe minberde cuma ve bayramlarda okunur; vaaz kürsüde verilir.", ["İkisi de kürsüde verilir.", "Hutbe kürsüde, vaaz minberde verilir.", "İkisi aynı şeydir."], "Hutbe minber, vaaz kürsü."),
 ("Namaza geç kalan bir kişi caminin hangi bölümünde de namaz kılabilir?", "Son cemaat yeri", ["Şadırvan", "Minare", "Şerefe"], "Son cemaat yeri caminin girişindedir."),
 ("Camiye gelen bir kişi namazdan önce abdest almak için hangi bölüme gider?", "Şadırvan", ["Mihrap", "Minber", "Kürsü"], "Şadırvan avludadır."),
])
K2_C = L([
 ("Bir öğrenci camiye giriyor: önce avludaki musluklarda abdest alıyor, sonra girişteki bölümden geçip içeride imamın önündeki oyuğa bakıyor. Öğrencinin gördüğü bölümler sırasıyla hangileridir?", "Şadırvan – son cemaat yeri – mihrap", ["Minare – kubbe – kürsü", "Mihrap – minber – şadırvan", "Kürsü – şadırvan – minare"], "Avlu: şadırvan; giriş: son cemaat yeri; kıble oyuğu: mihrap."),
 ("UNESCO Dünya Mirası listesindeki iki cami hangi seçenekte birlikte verilmiştir?", "Selimiye Camii ve Divriği Ulu Camii", ["Sultanahmet Camii ve Bursa Ulu Camii", "Bursa Ulu Camii ve Süleymaniye Camii", "Şehzade Camii ve Bursa Ulu Camii"], "Selimiye ve Divriği listede yer alır."),
 ("Mihrap ile kıble arasındaki ilişki hangisidir?", "Mihrap, cemaatin kıble yönünü bulmasını sağlar.", ["Mihrap kıblenin tersini gösterir.", "Mihrabın kıbleyle ilgisi yoktur.", "Mihrap ezanın okunduğu yerdir."], "Mihrap kıble duvarındadır."),
])
K[2] = {
 'kolay': uret(K2_K + [cami_s, tanim_s(BOL, bol=(0, 5)), dogru_s(S2, DS("Caminin bölümleri"))], 15, tavan=3),
 'zor': uret(K2_Z + [ozc_s, kavram_s(BOL, ["Camideki “{k}” ne işe yarar?"], bol=(3, None)), cami_s, dogru_s(S2, YS("Camiler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [ozc_s, tanim_s(BOL, ["“{t}” Bu açıklama caminin hangi bölümüne aittir?"], bol=(4, None)), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2 + [("Çini renkli desenli seramik süslemedir.", True, ""), ("Bursa Ulu Camii 20 kubbelidir.", True, ""), ("Mescit cami ile aynı büyüklüktedir ve hep cuma namazı kılınır.", False, "mescit daha küçüktür ve genellikle cuma namazı kılınmaz"),
                ("Ebru su üzerine boyalarla desen yapma sanatıdır.", True, ""), ("Medrese yoksullara yemek verilen yerdir.", False, "eğitim verilen yerdir")]
U = {
 'kolay': uret(L([
   ("Külliyelerde öğrencilerin ders gördüğü yapı hangisidir?", "Medrese", ["İmaret", "Hamam", "Şadırvan"], "Medrese eğitim yeridir."),
   ("Caminin ana mekânını örten yarım küre biçimli çatıya ne denir?", "Kubbe", ["Minare", "Mihrap", "Şerefe"], "Kubbe."),
   ("Selimiye Camii'nin mimarı kimdir?", "Mimar Sinan", ["Mimar Kemaleddin", "Sedefkâr Mehmet Ağa", "Davut Ağa"], "Selimiye Mimar Sinan'ın eseridir."),
   ("Bursa Ulu Camii'nin kaç kubbesi vardır?", "20", ["6", "10", "1"], "Bursa Ulu Camii 20 kubbelidir."),
   ("Güzel yazı sanatına ne ad verilir?", "Hat", ["Ebru", "Çini", "Tezhip"], "Hat: güzel yazı."),
   ("Camide imamın namaz kıldırdığı oyuk hangisidir?", "Mihrap", ["Minber", "Kürsü", "Şadırvan"], "Mihrap kıble yönündedir."),
   ("Külliyelerin aşevi olarak kullanılan bölümü hangisidir?", "İmaret", ["Medrese", "Darüşşifa", "Kütüphane"], "İmaret aşevidir."),
   ("Peygamberimizi öven şiirlere ne ad verilir?", "Naat", ["Münacat", "Tevhid", "Mersiye"], "Naat Peygamberimizi över."),
   ("Mavi çinileriyle tanınan, altı minareli cami hangisidir?", "Sultanahmet Camii", ["Selimiye Camii", "Divriği Ulu Camii", "Bursa Ulu Camii"], "Sultanahmet Camii."),
   ("Minaredeki balkonlara ne denir?", "Şerefe", ["Kubbe", "Mihrap", "Kürsü"], "Şerefe."),
   ("Cami merkezli yapı topluluğuna ne ad verilir?", "Külliye", ["Kervansaray", "Saray", "Kale"], "Külliye."),
   ("Camide müezzinin bulunduğu yüksek bölüm hangisidir?", "Müezzin mahfili", ["Mihrap", "Şadırvan", "Son cemaat yeri"], "Müezzin mahfili."),
   ("Kitaplarda küçük resim yapma sanatına ne denir?", "Minyatür", ["Hat", "Ebru", "Çini"], "Minyatür."),
 ("Su üzerine boyalarla desen yapılıp kâğıda aktarılan sanat hangisidir?", "Ebru", ["Hat", "Tezhip", "Minyatür"], "Ebru."),
   ("Divriği'de camiyle birlikte yapılan hastanenin adı nedir?", "Darüşşifa", ["İmaret", "Medrese", "Kervansaray"], "Divriği Ulu Camii ve Darüşşifası."),
   ("Mimar Sinan'ın İstanbul'daki en ünlü külliyesi hangisidir?", "Süleymaniye", ["Selimiye", "Divriği", "Bursa Ulu"], "Süleymaniye Külliyesi İstanbul'dadır."),
   ("Renkli desenli, sırlı seramik süslemelere ne ad verilir?", "Çini", ["Ebru", "Hat", "Minyatür"], "Çini."),
   ("Peygamberimizin doğumunu anlatan Mevlid'in yazarı kimdir?", "Süleyman Çelebi", ["Yunus Emre", "Mimar Sinan", "Mevlana"], "Mevlid: Süleyman Çelebi."),
 ]) + [cami_s, ozc_s, dogru_s(SU, DS("Mimarimizde dinî motifler"))], 20, tavan=3),
 'zor': uret(L([
   ("Darüşşifa ile imaret arasındaki fark hangisidir?", "Darüşşifada hastalar tedavi edilir, imarette yoksullara yemek verilir.", ["İkisi de eğitim yeridir.", "Darüşşifa aşevi, imaret hastanedir.", "İkisi de ibadet yeridir."], "Şifa: sağlık; imaret: aşevi."),
   ("Cami ile mescit arasındaki fark hangisidir?", "Camide cuma ve bayram namazları kılınır; mescit daha küçüktür ve genellikle cuma kılınmaz.", ["Mescit camiden büyüktür.", "Camide namaz kılınmaz.", "İkisi tamamen aynıdır."], "Büyüklük ve cuma namazı farkı."),
   ("Tezhip sanatı ne ile ilgilidir?", "Altın yaldız ve boyalarla süsleme", ["Su üzerine desen yapma", "Taş oyma", "Seramik pişirme"], "Tezhip: altınla süsleme."),
   ("Mimar Sinan'ın “çıraklık eserim” dediği cami hangisidir?", "Şehzade Camii", ["Selimiye Camii", "Süleymaniye Camii", "Sultanahmet Camii"], "Şehzade çıraklık eseridir."),
   ("Allah'a yakarış ve dua içeren şiirlere ne ad verilir?", "Münacat", ["Naat", "Mevlid", "Kaside"], "Münacat: yakarış."),
   ("Divriği Ulu Camii ve Darüşşifası hangi özelliğiyle diğer camilerden ayrılır?", "Cami ile hastanenin aynı yapı topluluğunda olması ve taş işçiliği", ["Altı minaresi olması", "Yirmi kubbesi olması", "Ahşaptan yapılması"], "Divriği'de cami ve darüşşifa bir aradadır."),
   ("Külliyelerin şehirlerin gelişmesindeki rolü nedir?", "Çevresinde yerleşim ve sosyal hayatın gelişmesine öncülük etmiştir.", ["Şehirleri boşaltmıştır.", "Yalnızca savunma için kullanılmıştır.", "Şehir hayatına etkisi olmamıştır."], "Külliyeler şehrin merkezi olmuştur."),
   ("Camiye giren bir kişinin kıble yönünü öğrenmek için bakacağı yer hangisidir?", "Mihrap", ["Minare", "Şadırvan", "Kubbe"], "Mihrap kıbleyi gösterir."),
   ("Cuma hutbesinin minberden okunması ve vaazın kürsüden verilmesi neyi gösterir?", "Caminin her bölümünün belirli bir işlevi olduğunu", ["Bölümlerin rastgele kullanıldığını", "Hutbe ile vaazın aynı olduğunu", "Kürsünün gereksiz olduğunu"], "Her bölüm bir görev üstlenir."),
   ("Ebru sanatının diğer süsleme sanatlarından farkı nedir?", "Desenlerin su üzerinde oluşturulup kâğıda aktarılması", ["Taş üzerine oyulması", "Altınla yazılması", "Seramik üzerine fırınlanması"], "Ebru suda yapılır."),
 ("Kervansarayların temel işlevi neydi?", "Yolcuların ve kervanların güvenle konaklamasını sağlamak", ["Hastaları tedavi etmek", "Öğrencilere ders vermek", "Namaz kılmak"], "Kervansaray yolculara hizmet eder."),
   ("Mimar Sinan'ın camilerinde büyük kubbelere önem vermesi hangi amaca hizmet eder?", "Geniş ve tek parça bir ibadet mekânı oluşturmak", ["Camiyi karanlık yapmak", "Cemaati bölmek", "Minareyi kısaltmak"], "Büyük kubbe geniş iç mekân sağlar."),
   ("Bir camideki hat yazılarında genellikle neler yazılır?", "Allah'ın ve Peygamberimizin isimleri ile ayetler", ["Reklam yazıları", "Şehir haritaları", "Hesap tabloları"], "Hat levhalarında ayet ve isimler yer alır."),
 ]) + [ozc_s, kavram_s(KUL, ["Külliyedeki “{k}” ne işe yarardı?"], bol=(0, 3)), kavram_s(BOL, ["“{k}” caminin hangi bölümüdür?"], bol=(0, 3)), dogru_s(SU, YS("Mimarimizde dinî motifler"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Bir şehirde cami, medrese, imaret, darüşşifa ve hamamdan oluşan bir yapı topluluğu var. Bu yapı topluluğunun şehre katkıları hangi seçenekte eksiksiz verilmiştir?", "İbadet, eğitim, beslenme, sağlık ve temizlik", ["Yalnızca ibadet ve eğitim", "Yalnızca sağlık", "Ticaret ve savunma"], "Her yapı bir ihtiyaca karşılık gelir."),
   ("Aşağıdaki eşleştirmelerden hangisi yanlıştır?", "Kürsü – hutbe okunan yer", ["Minber – hutbe okunan yer", "Mihrap – kıbleyi gösteren oyuk", "Şadırvan – abdest alınan yer"], "Kürsüde vaaz verilir."),
   ("Mimar Sinan'ın eserlerini “çıraklık, kalfalık, ustalık” diye sınıflandırması neyi gösterir?", "Sanatında sürekli kendini geliştirdiğini", ["Eserlerinden memnun olmadığını", "Tek bir eser yaptığını", "Eserlerinin aynı olduğunu"], "Gelişim ve ustalaşma."),
   ("Bir öğrenci okul gezisinde Edirne'de UNESCO listesindeki bir camiyi, Sivas'ta taş işçiliğiyle ünlü bir camiyi ziyaret ediyor. Ziyaret ettiği camiler sırasıyla hangileridir?", "Selimiye Camii – Divriği Ulu Camii", ["Sultanahmet Camii – Bursa Ulu Camii", "Süleymaniye Camii – Selimiye Camii", "Divriği Ulu Camii – Selimiye Camii"], "Edirne: Selimiye; Sivas: Divriği."),
   ("Hat, tezhip ve ebru sanatlarının çoğunlukla Kur'an nüshaları ve dinî eserlerde kullanılması neyi gösterir?", "Dinin bu sanatların gelişmesine kaynaklık ettiğini", ["Bu sanatların dinle ilgisi olmadığını", "Kur'an'ın süslenmemesi gerektiğini", "Sanatların yalnızca saraylarda yapıldığını"], "Din sanatı etkilemiştir."),
   ("Bir öğrenci “Camiler yalnızca namaz kılınan yerlerdir.” diyor. Bu düşünceyi en iyi hangi bilgi çürütür?", "Camilerde vaaz verilir, Kur'an öğretilir ve külliyelerle eğitim, sağlık, yardım hizmeti sunulurdu.", ["Camilerde namaz kılınır.", "Camilerin minaresi vardır.", "Camiler kubbelidir."], "Camiler çok yönlü merkezlerdir."),
   ("Caminin bölümlerinden hangileri dış mekândadır?", "Şadırvan ve minare", ["Mihrap ve minber", "Kürsü ve mihrap", "Minber ve müezzin mahfili"], "Şadırvan avluda, minare dışarıdadır."),
   ("Süleymaniye ve Selimiye camilerinin ortak özelliği hangisidir?", "İkisi de Mimar Sinan'ın eseridir.", ["İkisi de Edirne'dedir.", "İkisi de altı minarelidir.", "İkisi de Selçuklu dönemindendir."], "İkisi de Sinan'ın eseridir."),
   ("Bir caminin mihrabının yanlış yöne yapılması hangi soruna yol açar?", "Cemaatin kıbleye yönelme şartını yerine getirememesi", ["Ezanın duyulmaması", "Abdest alınamaması", "Hutbenin okunamaması"], "Mihrap kıbleyi gösterir; istikbal-i kıble şarttır."),
   ("Mevlid, naat ve ilahiler hangi alanda dinin etkisine örnektir?", "Edebiyat ve müzik", ["Mimari ve şehircilik", "Tıp ve sağlık", "Ticaret"], "Dinî edebiyat ve musiki örnekleridir."),
 ("Bir caminin bölümleri işlevleriyle eşleştiriliyor: “Ezan – ?, Abdest – ?, Hutbe – ?” Boşluklara sırasıyla ne gelmelidir?", "Minare – Şadırvan – Minber", ["Mihrap – Minare – Kürsü", "Kürsü – Mihrap – Şadırvan", "Şadırvan – Minber – Minare"], "Ezan minarede, abdest şadırvanda, hutbe minberde."),
   ("Bir külliyede imaretin bulunması toplumda hangi değerin yaşatıldığını gösterir?", "Yardımlaşma ve paylaşma", ["Bencillik", "Savurganlık", "Rekabet"], "İmaret yoksulları doyururdu."),
   ("Yunus Emre ilahileri ile Mimar Sinan camileri arasındaki ortak nokta hangisidir?", "İkisi de dinin kültür ve sanata etkisini gösterir.", ["İkisi de mimari eserdir.", "İkisi de aynı yüzyıldadır.", "İkisi de Edirne'dedir."], "Biri edebiyatta, diğeri mimaride dinin etkisi."),
 ]) + [ozc_s, cami_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
