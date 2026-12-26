# 5. sınıf Sosyal Bilgiler · 1. ünite: Birlikte Yaşamak
K = {}

# ---------------- K1 Gruplar, roller, kültürel özelliklere saygı ----------------
ROL = {"Aile": ["Çocuk", "Kardeş", "Abla", "Torun"], "Sınıf": ["Öğrenci", "Sınıf başkanı", "Nöbetçi öğrenci"], "Spor takımı": ["Oyuncu", "Kaptan", "Yedek oyuncu"],
       "Mahalle": ["Komşu"], "Okul": ["Okul meclisi üyesi", "Kütüphane kolu üyesi"]}
SORUM = [("Ailedeki çocuk", "Ev işlerine yardım etmek"), ("Sınıf başkanı", "Sınıfı temsil etmek"), ("Takım kaptanı", "Takım arkadaşlarını yönlendirmek ve motive etmek"),
         ("Komşu", "Çevreyi temiz tutmak ve komşuluk ilişkilerine özen göstermek"), ("Nöbetçi öğrenci", "Sınıfın düzenine ve temizliğine yardım etmek"), ("Takım oyuncusu", "Antrenmanlara düzenli katılmak")]
def k1_rol(R):
    g = R.choice(list(ROL)); r = R.choice(ROL[g])
    return q(f"“{r}” rolü en çok hangi gruba aittir?", g, sec(R, g, [h for h in ROL if h != g]), f"{r} → {g} grubundaki bir roldür.")
def k1_sorum(R):
    r, s = R.choice(SORUM)
    return q(f"Aşağıdakilerden hangisi “{r.lower()}” rolünün sorumluluklarından biridir?", s, sec(R, s, [x for _, x in SORUM if x != s]), f"{r} → {s.lower()}.")
KULTUR = {"Maddi kültür ögesi": ["Yöresel yemekler", "Geleneksel kıyafetler", "El dokuması halı", "Tarihî evler", "Çini ve seramik işleri"],
          "Manevi kültür ögesi": ["Dil", "İnançlar", "Gelenek ve görenekler", "Türküler", "Atasözleri", "Bayramlaşma geleneği"]}
F1 = [("Grup", "Ortak amaç ve ilgi etrafında bir araya gelen insan topluluğu"), ("Rol", "Bir kişinin grup içinde üstlendiği görev ve konum"),
      ("Kültür", "Bir toplumun dil, gelenek, inanç ve sanat değerlerinin bütünü"), ("Sorumluluk", "Bir rolün gerektirdiği, yerine getirilmesi gereken görevler"),
      ("Hak", "Kişinin sahip olduğu ve kullanabileceği yetki"), ("Hoşgörü", "Farklı düşünce ve yaşam biçimlerine anlayışla yaklaşmak")]
S1 = [("Bir kişi aynı anda birden fazla grupta yer alabilir.", True, ""), ("Her rol hak ve sorumluluk getirir.", True, ""),
      ("Farklı kültürel özelliklere sahip insanlar birlikte yaşayamaz.", False, "saygı ve hoşgörüyle birlikte yaşanır"), ("Kültür yalnızca yemeklerden oluşur.", False, "dil, inanç, gelenek, sanat gibi pek çok öge kapsar"),
      ("Rollerimizi yerine getirmemek grubun düzenini etkiler.", True, ""), ("Bir kişinin yalnızca tek bir rolü olabilir.", False, "aynı anda birden çok rol üstlenilebilir"),
      ("Türküler kültürün manevi ögelerindendir.", True, ""), ("Farklı kültürlere saygı birlikte yaşamanın temelidir.", True, ""),
      ("Farklı şiveyle konuşan biriyle alay etmek hoş görülebilir.", False, "farklılıklara saygı gösterilmelidir"), ("Yöresel kıyafetler kültürün maddi ögesidir.", True, "")]
K1_K = [
 q("Bir öğrenci okulda aşağıdaki gruplardan hangisinin üyesidir?", "Sınıfının", ["Bir köyün muhtarlığının", "Bir bakanlığın", "Bir şirketin yönetiminin"], "Öğrenci okulda sınıfının bir üyesidir."),
 q("Aile grubunda bir çocuğun rolü hangisi olabilir?", "Kardeş", ["Kaptan", "Sınıf başkanı", "Muhtar"], "Kardeş aile içindeki bir roldür."),
 q("Futbol takımında kaptanlık hangi gruptaki bir roldür?", "Spor takımı", ["Aile", "Mahalle", "Sınıf"], "Kaptan spor takımında bir roldür."),
 q("Farklı kültürden gelen bir arkadaşımıza karşı tutumumuz nasıl olmalıdır?", "Saygılı ve hoşgörülü", ["Alaycı", "Dışlayıcı", "İlgisiz"], "Farklılıklar zenginliktir; saygı göstermeliyiz."),
 q("Aşağıdakilerden hangisi bir grup değildir?", "Tek başına kitap okuyan bir kişi", ["Okul korosu", "Mahalledeki komşular", "Bir basketbol takımı"], "Grup, birden çok kişinin ortak amaçla bir araya gelmesidir."),
]
K1_Z = [
 q("Elif evde abla, okulda sınıf başkanı, voleybol takımında kaptandır. Bu durum neyi gösterir?", "Bir kişinin aynı anda birden fazla rolü olabileceğini", ["Bir kişinin tek rolü olduğunu", "Rollerin sorumluluk getirmediğini", "Grupların gereksiz olduğunu"], "İnsan farklı gruplarda farklı roller üstlenir."),
 q("Sınıf başkanı sınıf toplantısına katılmazsa ne olabilir?", "Sınıfın istekleri okul yönetimine iletilemez.", ["Hiçbir şey değişmez.", "Sınıf daha düzenli olur.", "Okul tatil olur."], "Rolün gereği yapılmazsa grup etkilenir."),
 q("“Bayramlarda büyüklerin elinin öpülmesi” kültürün hangi ögesine örnektir?", "Gelenek ve görenekler", ["Maddi kültür", "Yöresel yemekler", "Mimari"], "Bayramlaşma bir gelenektir ve manevi kültür ögesidir."),
]
K1_C = [
 q("Bir sınıfta Karadeniz'den, Doğu Anadolu'dan ve Ege'den gelen öğrenciler var; her biri kendi yöresinin yemeğini tanıtıyor. Bu etkinliğin en önemli kazanımı hangisidir?", "Farklı kültürleri tanıyıp kültürel zenginliğe saygı duymak", ["Yemek tariflerini ezberlemek", "Bir yörenin üstün olduğunu göstermek", "Sınıfı bölmek"], "Kültürel çeşitlilik bir zenginliktir; tanıdıkça saygı artar."),
 q("Takım kaptanı olan bir öğrenci antrenmanlara gelmeyip arkadaşlarını eleştiriyor. Bu durumda hangi sorun yaşanır?", "Rolün sorumluluğu yerine getirilmediği için takımın uyumu bozulur.", ["Kaptanın hakları artar.", "Takım daha başarılı olur.", "Diğer oyuncuların sorumluluğu kalmaz."], "Roller sorumluluk gerektirir; yerine getirilmezse grup zarar görür."),
 q("Bir öğrenci “Ailemde de, sınıfımda da aynı kişiyim; o yüzden davranışlarım hiç değişmez.” diyor. Bu düşünceyle ilgili hangisi doğrudur?", "Kişi aynı olsa da farklı gruplardaki rolleri farklı davranışlar ve sorumluluklar gerektirir.", ["Doğrudur; roller davranışı etkilemez.", "Doğrudur; gruplar arasında fark yoktur.", "Yanlıştır; kişi farklı gruplarda başka biri olur."], "Abla olarak kardeşine, öğrenci olarak öğretmenine karşı farklı sorumluluklar taşırız."),
]
K[1] = {
 'kolay': uret(K1_K + [k1_rol, tanim_s(F1, bol=(0, 3)), dogru_s(S1, DS("Gruplar ve roller"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_sorum, grup_hangi_s(KULTUR, ["Aşağıdakilerden hangisi {g} örneğidir?"]), kavram_s(F1, bol=(3, None)), dogru_s(S1, YS("Gruplar, roller ve kültür"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_sorum, grup_hangi_s(KULTUR, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Yardımlaşma ve dayanışma ----------------
KURUM = [("Türk Kızılay", "Afet ve savaşlarda insani yardım yapar, kan bağışı toplar."), ("AFAD", "Afet ve acil durum yönetiminden sorumludur."),
         ("TEMA Vakfı", "Erozyonla mücadele eder, ağaçlandırma yapar."), ("LÖSEV", "Lösemili çocuklara ve ailelerine destek olur."),
         ("Darüşşafaka", "Babasını ya da annesini kaybetmiş çocukların eğitimine destek olur."), ("Türkiye Diyanet Vakfı", "Eğitim ve sosyal yardım çalışmaları yapar."),
         ("Yeşilay", "Bağımlılıklarla mücadele eder."), ("Türkiye Omurilik Felçlileri Derneği", "Engelli bireylerin yaşamını kolaylaştırmaya çalışır.")]
GELENEK = [("İmece", "Köyde bir işin (ev yapımı, hasat) herkesçe birlikte yapılması"), ("Ahilik", "Esnafın dürüstlük ve yardımlaşma ilkeleriyle örgütlenmesi"),
           ("Vakıf", "Bir malın gelirinin hayır işine ayrılmasıyla kurulan kurum"), ("Askıda ekmek", "Fırında ihtiyaç sahipleri için önceden ekmek parasının ödenmesi"),
           ("Kermes", "Yardım amacıyla ürünlerin satıldığı etkinlik"), ("Sadaka taşı", "Yardım edenle alanın birbirini görmeden yardımlaştığı taş")]
def k2_kurum(R):
    k, g = R.choice(KURUM)
    if R.random() < 0.5:
        return q(f"“{g}” Bu görev hangi kuruluşa aittir?", k, sec(R, k, [x for x, _ in KURUM if x != k]), f"{k}: {g}")
    return q(f"{k} hangi alanda çalışır?", g, sec(R, g, [y for _, y in KURUM if y != g]), f"{k}: {g}")
S2 = [("Vakıflar çeşme, aşevi ve okul gibi hayır kurumları yaptırmıştır.", True, ""), ("Yardımlaşma yalnızca büyük kurumların görevidir.", False, "herkes yardımlaşmaya katkı sağlayabilir"),
      ("Ahilik esnaf ve sanatkârların teşkilatıdır.", True, ""), ("İmece şehirlerde fabrikaların birlikte çalışmasıdır.", False, "köyde bir işin herkesçe birlikte yapılmasıdır"),
      ("AFAD afet ve acil durum yönetiminden sorumludur.", True, ""), ("TEMA Vakfı kan bağışı toplar.", False, "TEMA erozyonla mücadele eder; kan bağışını Kızılay toplar"),
      ("Kızılay afetlerde insani yardım yapar.", True, ""), ("Yardımlaşma ve dayanışma Türk toplumunda köklü bir gelenektir.", True, ""),
      ("Askıda ekmek bir yardımlaşma uygulamasıdır.", True, ""), ("Öğrenciler yardımlaşma etkinliklerine katılamaz.", False, "kermes, kitap toplama gibi etkinliklere katılabilirler")]
K2_K = [
 q("Aşağıdakilerden hangisi bir yardımlaşma davranışıdır?", "Depremzedeler için battaniye toplamak", ["Sırasını başkasına vermemek", "Okul eşyalarına zarar vermek", "Arkadaşını dışlamak"], "İhtiyaç sahiplerine destek olmak yardımlaşmadır."),
 q("Okulda ihtiyaç sahibi öğrenciler için kermes düzenlemek neye örnektir?", "Yardımlaşma ve dayanışma", ["Yarışma", "Rekabet", "İsraf"], "Kermes geliri ihtiyaç sahiplerine ulaşır."),
 q("Kan bağışı kampanyalarını düzenleyen kuruluş hangisidir?", "Türk Kızılay", ["TEMA Vakfı", "Yeşilay", "Darüşşafaka"], "Kızılay kan bağışı toplar."),
 q("Ağaçlandırma çalışmalarına katılmak isteyen bir öğrenci hangi vakfa başvurabilir?", "TEMA Vakfı", ["LÖSEV", "AFAD", "Darüşşafaka"], "TEMA erozyonla mücadele ve ağaçlandırma yapar."),
]
K2_Z = [
 q("Tarihte kervansaray, aşevi ve çeşme gibi yapıların halka ücretsiz hizmet vermesini sağlayan kurum hangisidir?", "Vakıf", ["Ahilik", "İmece", "Kermes"], "Vakıflar gelirlerini hayır işlerine ayırmıştır."),
 q("Ahilik teşkilatının esnafa kazandırdığı temel değer hangisidir?", "Dürüstlük ve yardımlaşma", ["Hile yapmak", "Yalnız kâr düşünmek", "Rekabette her yolu denemek"], "Ahilik dürüst ticaret ve dayanışma ilkelerine dayanır."),
 q("6 Şubat 2023 depremlerinden sonra yurdun her yerinden yardım gönderilmesi hangi değeri gösterir?", "Dayanışma", ["Bencillik", "Rekabet", "Kayıtsızlık"], "Zor günlerde birbirine destek olmak dayanışmadır."),
]
K2_C = [
 q("Sadaka taşında zengin parayı bırakır, ihtiyaç sahibi gerektiği kadar alırdı; ikisi birbirini görmezdi. Bu uygulamanın amacı neydi?", "Yardım alan kişinin onurunu korumak", ["Yardımı zorlaştırmak", "Paranın kaybolmasını sağlamak", "Yardımı herkese duyurmak"], "Yardımda gizlilik, alanın incinmemesi içindir."),
 q("Bir köyde yaşlı bir çiftçinin hasadı komşuları tarafından birlikte toplanıyor. Bu gelenek ile günümüzdeki hangi uygulama benzerdir?", "Afet bölgesine gönüllü olarak yardıma gitmek", ["Tek başına alışveriş yapmak", "Bir yarışmada birinci olmak", "Kendi işini başkasına yaptırmak"], "İmece gibi gönüllü yardım da birlikte iş görme ve dayanışmadır."),
 q("Bir sınıf, ihtiyaç sahibi öğrencilere kitap toplamak, kermes yapmak ve ağaç dikmek istiyor. Bu etkinliklerin ortak özelliği hangisidir?", "Topluma katkı sağlayan gönüllü dayanışma etkinlikleri olmaları", ["Para kazanmak için yapılmaları", "Zorunlu ders olmaları", "Yalnız bir kişiye fayda sağlamaları"], "Üçü de topluma ve çevreye gönüllü katkıdır."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_kurum, tanim_s(GELENEK, bol=(0, 3)), dogru_s(S2, DS("Yardımlaşma ve dayanışma"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_kurum, kavram_s(GELENEK, bol=(3, None)), tanim_s(GELENEK, "“{t}” Bu açıklama hangi yardımlaşma geleneğini anlatır?", bol=(3, None)), dogru_s(S2, YS("Yardımlaşma kurumları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_kurum, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret([
   q("İnsanların bir arada yaşamasını kolaylaştıran değer hangisidir?", "Saygı", ["Bencillik", "Kıskançlık", "Öfke"], "Saygı birlikte yaşamanın temelidir."),
   q("Bir kişinin grup içindeki görev ve konumuna ne ad verilir?", "Rol", ["Kültür", "Vakıf", "İmece"], "Rol, grup içindeki konum ve görevdir."),
   q("Afet anında arama-kurtarma ve acil durum yönetimini üstlenen kurum hangisidir?", "AFAD", ["TEMA", "LÖSEV", "Yeşilay"], "AFAD afet ve acil durum yönetiminden sorumludur."),
   q("Kültürün ögelerinden biri hangisidir?", "Dil", ["Hava durumu", "Dağların yüksekliği", "Deniz suyunun tuzu"], "Dil kültürün en önemli ögelerindendir."),
   q("Mahallede komşuların birbirine yardım etmesi neye örnektir?", "Dayanışma", ["Rekabet", "Yarışma", "Bencillik"], "Komşuluk dayanışması birlikte yaşamayı güçlendirir."),
   q("Okul meclisi üyeliği hangi gruptaki bir roldür?", "Okul", ["Aile", "Spor takımı", "Mahalle"], "Okul meclisi okul grubuna aittir."),
   q("Lösemili çocuklara destek olan kuruluş hangisidir?", "LÖSEV", ["AFAD", "TEMA", "Darüşşafaka"], "LÖSEV lösemili çocuklara ve ailelerine destek olur."),
   q("Bir ailenin bayramda akrabalarını ziyaret etmesi neye örnektir?", "Geleneklerimize", ["Teknolojiye", "Ekonomik faaliyete", "Doğal afete"], "Bayram ziyaretleri kültürel bir gelenektir."),
   q("Kardeşine ödevinde yardım eden bir çocuk hangi grubunda rolünü yerine getirmektedir?", "Ailesinde", ["Takımında", "Mahallesinde", "Okul korosunda"], "Kardeşlik aile içindeki bir roldür."),
   q("Esnafın birbirine destek olduğu ve dürüst ticareti esas alan teşkilat hangisidir?", "Ahilik", ["İmece", "Kızılay", "Vakıf"], "Ahilik esnaf ve sanatkârların teşkilatıdır."),
   q("Bir arkadaşımız farklı bir şiveyle konuşuyorsa ne yapmalıyız?", "Saygı göstermeli, kültürel zenginlik olarak görmeliyiz.", ["Taklit edip gülmeliyiz.", "Onunla konuşmamalıyız.", "Şivesini değiştirmesini istemeliyiz."], "Farklılıklara saygı göstermeliyiz."),
   q("Hangisi kültürün maddi ögesine örnektir?", "Halı ve kilim", ["Atasözleri", "İnançlar", "Türküler"], "Elle tutulur kültür ürünleri maddi ögedir."),
   q("Çeşme, aşevi ve kervansaray yaptıran hayır kurumlarına ne ad verilir?", "Vakıf", ["Ahilik", "AFAD", "Kooperatif"], "Vakıflar hayır amaçlı kurumlardır."),
   k1_rol, dogru_s(SU, DS("Birlikte yaşamak")),
  ], 20, tavan=3),
 'zor': uret([
   q("Sınıf kurallarını herkesin birlikte belirlemesinin en önemli faydası hangisidir?", "Herkesin kurallara daha kolay uyması ve sorumluluk alması", ["Kuralların hiç uygulanmaması", "Yalnız öğretmenin söz sahibi olması", "Sınıfta düzensizlik çıkması"], "Birlikte alınan kararlar benimsenir."),
   q("Bir öğrencinin hem kardeş hem öğrenci hem de oyuncu olması aşağıdakilerden hangisini kanıtlar?", "İnsanın aynı anda farklı gruplarda yer aldığını", ["İnsanın tek bir gruba ait olduğunu", "Rollerin değişmez olduğunu", "Grupların birbirine düşman olduğunu"], "İnsan pek çok gruba dâhildir."),
   q("Hangisi yardımlaşma ve dayanışma için kurulmuş bir sivil toplum kuruluşudur?", "TEMA Vakfı", ["Belediye", "Valilik", "Nüfus müdürlüğü"], "TEMA gönüllülerin kurduğu bir vakıftır."),
   q("Bir köyde yeni evlenen çift için köylülerin birlikte ev yapması hangi geleneğimizi yansıtır?", "İmece", ["Ahilik", "Askıda ekmek", "Kermes"], "İmece köyde bir işin herkesçe yapılmasıdır."),
   q("Farklı kültürlere sahip insanların bir arada yaşaması için en önemli şart hangisidir?", "Karşılıklı saygı ve hoşgörü", ["Herkesin aynı yemeği yemesi", "Herkesin aynı kıyafeti giymesi", "Farklılıkların yok edilmesi"], "Farklılıklarla birlikte yaşamak saygıyı gerektirir."),
   q("Kızılay ile AFAD'ın ortak noktası hangisidir?", "Afet zamanlarında halka yardım etmeleri", ["Ağaç dikmeleri", "Bağımlılıkla mücadele etmeleri", "Okul binası yapmaları"], "İkisi de afetlerde görev alır."),
   q("Bir takımın kaptanı sakatlanınca yerine başka bir oyuncunun kaptanlık yapması neyi gösterir?", "Rollerin değişebileceğini", ["Rollerin hiç değişmediğini", "Takımın dağıldığını", "Kaptanlığın sorumluluk getirmediğini"], "Roller zamanla ve duruma göre değişebilir."),
   q("Geleneksel yardımlaşma kurumları ile günümüzdeki kuruluşlar eşleştirildiğinde hangisi en uygundur?", "Vakıf aşevleri – Günümüzde sosyal yardım vakıfları", ["İmece – Bankalar", "Ahilik – AFAD", "Sadaka taşı – Nüfus müdürlüğü"], "Vakıf geleneği günümüzde sosyal yardım vakıflarıyla sürer."),
   q("“Komşu komşunun külüne muhtaçtır.” atasözü hangi değeri vurgular?", "Dayanışma ve yardımlaşma", ["Rekabet", "Bencillik", "Tembellik"], "İnsanlar her zaman birbirine ihtiyaç duyar."),
   q("Bir öğrencinin sınıf grubundaki hakkı ve sorumluluğu sırasıyla hangisidir?", "Eğitim almak – Derslere hazırlıklı gelmek", ["Ders çalışmamak – Kopya çekmek", "Sınıfı kirletmek – Temizlemek", "Oyun oynamak – Dersi bölmek"], "Her hak bir sorumlulukla birlikte gelir."),
   q("Bir öğrencinin sınıfta başkan seçilmesi onun hangi özelliğini değiştirir?", "Sınıf grubundaki rolünü ve sorumluluklarını", ["Ailesindeki kardeşlik rolünü", "Doğum yerini", "Kültürünü"], "Yeni bir rol yeni sorumluluklar getirir; diğer gruplardaki rolleri değişmez."),
   q("Kültürel mirasın yeni kuşaklara aktarılmasında en etkili yol hangisidir?", "Aile büyüklerinin gelenekleri, masalları ve türküleri çocuklara anlatıp yaşatması", ["Gelenekleri unutmak", "Yalnızca yabancı kültürleri öğrenmek", "Eski eşyaları atmak"], "Kültür, yaşanarak ve anlatılarak aktarılır."),
   q("Darüşşafaka'nın temel amacı hangisidir?", "Maddi desteğe ihtiyaç duyan, anne ya da babasını kaybetmiş çocukların eğitimine destek olmak", ["Ağaç dikmek", "Kan bağışı toplamak", "Deprem binaları yapmak"], "Darüşşafaka eğitim alanında dayanışma örneğidir."),
   q("Bir öğrencinin kendi kültürünü tanıtırken diğer kültürleri küçümsemesi hangi değere aykırıdır?", "Hoşgörü", ["Çalışkanlık", "Dakiklik", "Tasarruf"], "Kendi kültürümüzü sevmek, başkalarınınkini küçümsemeyi gerektirmez."),
   q("Yeşilay hangi alanda çalışan bir kuruluştur?", "Bağımlılıklarla mücadele", ["Ağaçlandırma", "Afet yönetimi", "Kan bağışı"], "Yeşilay sigara, alkol ve teknoloji bağımlılığıyla mücadele eder."),
   k1_sorum, k2_kurum, dogru_s(SU, YS("Birlikte yaşamak"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir apartmanda yaşlı bir komşunun alışverişini sırayla diğer komşuların yapması hangi iki değerle birlikte açıklanır?", "Yardımlaşma ve sorumluluk", ["Rekabet ve kıskançlık", "Bencillik ve tembellik", "Öfke ve kayıtsızlık"], "Komşular hem yardım eder hem de bunu bir sorumluluk olarak paylaşır."),
   q("Osmanlı döneminde bazı vakıfların göçmen kuşların tedavisi için bile gelir ayırdığı bilinmektedir. Bu bilgi vakıflarla ilgili hangi yargıyı destekler?", "Vakıfların yardım anlayışı yalnızca insanlarla sınırlı değildi.", ["Vakıflar yalnızca zenginlere hizmet ederdi.", "Vakıflar ticaret yapan şirketlerdi.", "Vakıflar yalnızca cami yaptırırdı."], "Vakıflar canlıların tamamına merhameti amaçlamıştır."),
   q("Bir sınıfta grup çalışmasında bir öğrenci hiçbir görev almıyor. Bu durumun sonucu en çok hangisi olur?", "İş yükü diğer üyelere biner ve grubun başarısı azalır.", ["Grup daha hızlı çalışır.", "Grubun başarısı artar.", "Diğer üyelerin sorumluluğu azalır."], "Her üyenin rolünü yerine getirmesi grubun başarısı için gereklidir."),
   q("Ahilik teşkilatında “Eline, beline, diline sahip ol.” öğüdü verilirdi. Bu öğüt hangi davranışları teşvik eder?", "Hırsızlık yapmamak, ahlaklı olmak ve kötü söz söylememek", ["Çok para kazanmak", "Herkesle tartışmak", "İşini başkasına yaptırmak"], "Öğüt dürüstlük, ahlak ve nezaket ilkelerini vurgular."),
   q("Farklı kültürlerden insanların bir arada yaşadığı bir şehirde aşağıdaki durumlardan hangisi kültürel zenginliğe örnektir?", "Farklı yörelerin yemeklerinin aynı festivalde tanıtılması", ["Herkesin tek bir dili konuşmaya zorlanması", "Yöresel kıyafetlerin yasaklanması", "Farklı geleneklerin küçümsenmesi"], "Farklılıkların bir arada yaşatılması kültürel zenginliktir."),
   q("Bir öğrenci “Ben bir kişiyim, yardım etsem de bir şey değişmez.” diyor. Bu düşünceye en güçlü karşı görüş hangisidir?", "Küçük katkılar bir araya gelince büyük dayanışma oluşur.", ["Yardımlaşma yalnızca devletin işidir.", "Yardım etmek kişiye zarar verir.", "Yalnızca zenginler yardım edebilir."], "Herkesin küçük katkısı birleşince büyük fark yaratır."),
   q("Günümüzde imece geleneğinin yerini kısmen hangi uygulama almıştır?", "Gönüllülük faaliyetleri ve sivil toplum kuruluşları", ["Bankacılık", "Kişisel bilgisayar oyunları", "Tek kişilik işler"], "Gönüllü kuruluşlar birlikte iş görme geleneğini sürdürür."),
   q("Bir öğrenci voleybol takımındaki maçla aile düğününün aynı güne denk geldiğini fark ediyor. Bu durum neyi örnekler?", "Farklı gruplardaki rollerin bazen çatışabileceğini", ["Rollerin hiç önemli olmadığını", "Grupların tamamen aynı olduğunu", "Rollerin sorumluluk getirmediğini"], "Rol çatışmasında kişi öncelik belirlemek zorunda kalır."),
   q("Bir sınıf yurt dışından gelen yeni öğrencinin uyum sağlaması için Türkçe öğretiyor, o da kendi ülkesinin oyunlarını tanıtıyor. Bu durumda hangisi gerçekleşmiştir?", "Karşılıklı kültürel paylaşım ve dayanışma", ["Tek taraflı kültür dayatması", "Rekabet", "Dışlanma"], "İki taraf da birbirinden öğrenmiştir."),
   q("Askıda ekmek, kermes ve kan bağışının ortak özelliği hangisidir?", "Gönüllü yardımlaşmaya dayanmaları", ["Zorunlu vergi olmaları", "Kâr amacı taşımaları", "Yalnızca devletin yapması"], "Üçü de gönüllü dayanışma örneğidir."),
   q("Bir mahallede parkı temizlemek için gönüllüler bir araya geliyor; biri malzeme getiriyor, biri çocukları organize ediyor, biri fotoğraf çekip duyuruyor. Bu durum gruplarla ilgili hangi yargıyı destekler?", "Grup üyelerinin farklı rolleri ortak amaca hizmet eder.", ["Grupta herkes aynı işi yapmalıdır.", "Gruplar ortak amaç olmadan kurulur.", "Bir grupta yalnızca lider çalışır."], "İş bölümü ve farklı roller grubun amacına ulaşmasını kolaylaştırır."),
   q("“Bir elin nesi var, iki elin sesi var.” atasözü ile Kızılay'ın afet bölgesinde gönüllülerle çalışması arasındaki ortak düşünce hangisidir?", "Birlikte hareket etmek sonucu güçlendirir.", ["Tek başına çalışmak daha verimlidir.", "Yardım etmek gereksizdir.", "Afetler önlenemez."], "Dayanışma bireysel çabadan daha büyük sonuçlar doğurur."),
   oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
