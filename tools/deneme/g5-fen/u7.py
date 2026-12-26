# 5. sınıf Fen Bilimleri · 7. ünite: Sürdürülebilir Yaşam ve Geri Dönüşüm
K = {}

# ---------------- K1 Atıklar ve geri dönüşüm ----------------
ATIK = {"Kâğıt-karton": ["Eski gazete", "Boş ayakkabı kutusu", "Biten defter", "Karton koli", "Dergi"], "Plastik": ["Su şişesi", "Şampuan kutusu", "Plastik ambalaj", "Yoğurt kabı", "Deterjan şişesi"],
        "Cam": ["Reçel kavanozu", "Cam şişe", "Kırık cam bardak", "Kolonya şişesi"], "Metal": ["Konserve kutusu", "İçecek kutusu", "Metal kapak", "Alüminyum folyo"],
        "Organik atık": ["Elma kabuğu", "Patates kabuğu", "Çay posası", "Yumurta kabuğu", "Kuru yapraklar"]}
OZEL = ["Atık pil", "Bitmiş ilaç", "Bozuk cep telefonu", "Eski şarj aleti", "Kullanılmış kızartma yağı", "Floresan lamba"]
ADIM = {"Azaltma": ["Alışverişe giderken bez çanta götürmek", "İhtiyaç kadar yemek almak", "Ambalajsız ürünleri tercih etmek", "Tek kullanımlık bardak yerine matara kullanmak"],
        "Yeniden kullanma": ["Cam kavanozu baharat kabı yapmak", "Eski tişörtten toz bezi yapmak", "Defterin boş sayfalarını müsvedde olarak kullanmak", "Kartondan oyuncak yapmak"],
        "Geri dönüştürme": ["Plastik şişeyi geri dönüşüm kutusuna atmak", "Eski gazeteleri kâğıt toplama noktasına götürmek", "İçecek kutularını metal kutusuna atmak", "Cam şişeleri cam kumbarasına atmak"]}
S1 = [("Kâğıt, cam, plastik ve metal geri dönüştürülebilir.", True, ""), ("Atık piller evsel çöpe atılabilir.", False, "özel kutulara atılmalıdır; toprağa ve suya zarar verir"),
      ("Sıfır Atık anlayışında ilk adım azaltmaktır.", True, ""), ("Organik atıklardan kompost yapılabilir.", True, ""), ("Geri dönüşüm enerji tasarrufu sağlar.", True, ""),
      ("Meyve kabukları plastik kutusuna atılmalıdır.", False, "organik atıktır; kompost yapılabilir"), ("Geri dönüşüm doğal kaynakları korur.", True, ""),
      ("Geri dönüşüm, Sıfır Atık anlayışında ilk yapılması gerekendir.", False, "önce azalt, sonra yeniden kullan, en son geri dönüştür"), ("Kirli peçete geri dönüştürülemez.", True, ""),
      ("Elektronik atıklar özel olarak toplanmalıdır.", True, ""), ("Geri dönüşüm çöp miktarını artırır.", False, "çöp miktarını azaltır"), ("1 ton atık kâğıt yaklaşık 17 ağacı kurtarır.", True, "")]
K1_K = [
 q("Aşağıdakilerden hangisi geri dönüştürülebilir bir atıktır?", "Boş cam kavanoz", ["Kirli peçete", "Kullanılmış ıslak mendil", "Kırık seramik tabak"], "Cam geri dönüştürülebilir; ötekiler dönüştürülemez."),
 q("Organik atıkların çürütülerek toprağa gübre olarak kazandırılmasına ne ad verilir?", "Kompost", ["Geri dönüşüm kutusu", "Yalıtım", "Yoğuşma"], "Kompost doğal bir gübredir."),
 q("Sıfır Atık anlayışında doğru sıralama hangisidir?", "Azalt → Yeniden kullan → Geri dönüştür", ["Geri dönüştür → Azalt → Yeniden kullan", "Yeniden kullan → Geri dönüştür → Azalt", "Azalt → Geri dönüştür → Yeniden kullan"], "Önce azaltmak, sonra yeniden kullanmak, en son geri dönüştürmek gerekir."),
 q("Oyuncağının bitmiş pillerini değiştiren bir çocuk eski pilleri nereye atmalıdır?", "Atık pil toplama kutusuna", ["Çöp kutusuna", "Toprağa gömülmeli", "Lavaboya"], "Piller zararlı maddeler içerir; özel kutularda toplanır."),
 q("Geri dönüşümün faydalarından biri hangisidir?", "Doğal kaynakların korunması", ["Çöp miktarının artması", "Enerji tüketiminin artması", "Ağaçların daha çok kesilmesi"], "Geri dönüşüm kaynak ve enerji tasarrufu sağlar."),
]
K1_Z = [
 q("Atık pillerin toprağa atılmasının zararı hangisidir?", "İçlerindeki zararlı maddelerin toprağa ve yer altı sularına karışması", ["Toprağı verimli yapması", "Bitkilerin daha hızlı büyümesi", "Hiçbir zararının olmaması"], "Pillerdeki ağır metaller toprak ve suyu kirletir."),
 q("Alüminyum içecek kutusunun geri dönüştürülmesi neden çok faydalıdır?", "Yeniden üretmek, cevherden üretmekten çok daha az enerji harcar.", ["Alüminyum doğada sınırsızdır.", "Kutular çürüyerek gübre olur.", "Geri dönüşüm enerji harcatır."], "Alüminyumun geri dönüşümü büyük enerji tasarrufu sağlar."),
 q("Bir aile her gün plastik poşet alıyor. Sıfır Atık anlayışına göre önce ne yapmalıdır?", "Bez çanta kullanarak poşet tüketimini azaltmak", ["Poşetleri geri dönüşüme atmak", "Poşetleri yakmak", "Daha çok poşet almak"], "İlk adım azaltmaktır."),
]
K1_C = [
 q("Bir okulda her hafta 50 kg atık kâğıt çöpe gidiyor. 1 ton kâğıdın yaklaşık 17 ağacı kurtardığı bilindiğine göre, bu kâğıtlar 20 hafta boyunca geri dönüştürülse yaklaşık kaç ağaç kurtarılır?", "17", ["50", "170", "1000"], "50 × 20 = 1000 kg = 1 ton → yaklaşık 17 ağaç."),
 q("Bir mahallede ayrı toplanan atıkların büyük kısmının yine karışık hâlde çöpe gittiği fark ediliyor. Bunun en olası nedeni hangisidir?", "Atıkların kaynağında doğru ayrıştırılmaması (kirli ya da karışık atılması)", ["Geri dönüşümün imkânsız olması", "Atıkların çok temiz olması", "Kutuların renkli olması"], "Kirli ya da karışık atıklar geri dönüşüm tesisinde ayrılamaz."),
 q("Bir öğrenci, kullanılmış kızartma yağını lavaboya döken annesine bunun yerine ne yapmasını önermelidir?", "Yağı bir şişede biriktirip atık yağ toplama noktasına vermesini", ["Yağı toprağa dökmesini", "Yağı çöpe dökmesini", "Yağı tuvalete dökmesini"], "Atık yağ suyu çok kirletir; ayrıca toplanır ve geri kazanılır."),
]
K[1] = {
 'kolay': uret(K1_K + [grup_s(ATIK, ["“{x}” hangi atık grubuna girer?", "“{x}” geri dönüşümde hangi gruba ayrılır?"], "{x} → {g}."), grup_hangi_s(ADIM, ["Hangisi Sıfır Atık anlayışındaki “{g}” adımına örnektir?"]), dogru_s(S1, DS("Atıklar ve geri dönüşüm"))], 15, tavan=3),
 'zor': uret(K1_Z + [grup_s(ADIM, ["“{x}” Sıfır Atık anlayışının hangi adımına örnektir?"], "{x} → {g}.", ekstra=["Çöpe atma"]),
   q("Aşağıdakilerden hangisi özel olarak toplanması gereken bir atıktır?", "Bozuk cep telefonu", ["Eski gazete", "Boş cam şişe", "Patates kabuğu"], "Elektronik atıklar zararlı maddeler içerir; özel toplanır."),
   q("Hangisi geri dönüştürülemez ya da geri dönüşüm kutusuna atılmamalıdır?", "Kullanılmış ıslak mendil", ["Temiz karton koli", "Konserve kutusu", "Plastik su şişesi"], "Islak mendil ve kirli peçete geri dönüştürülemez."),
   grup_hangi_s(ATIK, ["Aşağıdakilerden hangisi {g} grubundadır?"]), dogru_s(S1, YS("Atıklar ve geri dönüşüm"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [grup_hangi_s(ADIM, ["Aşağıdakilerden hangisi “{g}” adımına örnek değildir?"], degil=True), grup_hangi_s(ATIK, ["Aşağıdakilerden hangisi {g} grubunda değildir?"], degil=True),
   q("Aşağıdaki atıklardan hangisi diğerlerinden farklı olarak özel toplama gerektirir?", "Floresan lamba", ["Reçel kavanozu", "Eski dergi", "Yoğurt kabı"], "Floresan lambalar zararlı maddeler içerir."),
   oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Atık yönetimi ve sürdürülebilir yaşam ----------------
KUTU = {"Mavi": "Kâğıt-karton", "Sarı": "Plastik", "Yeşil": "Cam", "Gri": "Metal", "Kahverengi": "Organik atık"}
def k2_kutu(R):
    r = R.choice(list(KUTU))
    if R.random() < 0.5:
        return q(f"Yaygın renk kodlamasına göre {r.lower()} renkli geri dönüşüm kutusuna hangi atık atılır?", KUTU[r], sec(R, KUTU[r], [v for k, v in KUTU.items() if k != r]), f"{r} → {KUTU[r].lower()}.")
    a = R.choice(ATIK[KUTU[r]])
    return q(f"“{a}” yaygın renk kodlamasına göre hangi renkli kutuya atılmalıdır?", r, sec(R, r, [k for k in KUTU if k != r]), f"{a} → {KUTU[r].lower()} → {r.lower()} kutu.")
SURD = {"Sürdürülebilir davranış": ["Dişlerini fırçalarken musluğu kapatmak", "Kâğıdın iki yüzünü kullanmak", "Kısa mesafeleri yürüyerek gitmek", "Bozulan eşyayı onarmak", "İhtiyaç fazlası kıyafetleri bağışlamak", "Boş odalarda ışığı kapatmak"],
        "Sürdürülebilirliğe aykırı davranış": ["Her gün yeni plastik şişe almak", "Çamaşır makinesini yarım dolu çalıştırmak", "Yemek artıklarını çöpe atmak", "Kullanılmayan şarj aletini prizde bırakmak", "Kısa mesafeye bile araçla gitmek", "Ağacı gereksiz yere kesmek"]}
S2 = [("Atıkların kaynağında ayrı toplanması geri dönüşümü kolaylaştırır.", True, ""), ("Sürdürülebilir yaşam yalnızca bugünü düşünmektir.", False, "gelecek nesilleri de düşünmektir"),
      ("Bez çanta kullanmak sürdürülebilir bir davranıştır.", True, ""), ("Cam atıklar genellikle yeşil kutuya atılır.", True, ""), ("Kâğıt atıklar genellikle sarı kutuya atılır.", False, "kâğıt mavi kutuya atılır"),
      ("Suyu ve elektriği tasarruflu kullanmak sürdürülebilirliğe katkı sağlar.", True, ""), ("Eşyaları onarıp yeniden kullanmak israfı azaltır.", True, ""),
      ("Plastik atıklar doğada birkaç günde yok olur.", False, "yüzlerce yıl yok olmaz"), ("Metal atıklar genellikle gri kutuya atılır.", True, ""), ("Atık yönetimi yalnızca atıkların yakılmasıdır.", False, "ayrı toplama, taşıma, geri kazanma ve uygun bertarafı kapsar")]
K2_K = [
 q("Bugünün ihtiyaçlarını gelecek nesillerin kaynaklarını tüketmeden karşılamaya ne ad verilir?", "Sürdürülebilir yaşam", ["Atık", "Kompost", "Yalıtım"], "Sürdürülebilirlik gelecek nesilleri de düşünmektir."),
 q("Atıkların ayrı toplanması, taşınması, geri kazanılması ve uygun şekilde yok edilmesinin tamamına ne ad verilir?", "Atık yönetimi", ["Geri dönüşüm kutusu", "Hâl değişimi", "Sürtünme"], "Bu sürecin tamamı atık yönetimidir."),
 q("Hangisi okulda yapılabilecek sürdürülebilir bir davranıştır?", "Sınıfta ayrı atık kutuları kullanmak", ["Defterlerin boş sayfalarını yırtıp atmak", "Işıkları sürekli açık bırakmak", "Musluğu açık unutmak"], "Ayrı toplama geri dönüşümün ilk adımıdır."),
 q("Organik atıklar için kullanılan kutunun rengi genellikle hangisidir?", "Kahverengi", ["Mavi", "Yeşil", "Sarı"], "Organik atıklar kahverengi kutuda toplanır."),
]
K2_Z = [
 q("Plastik poşetlerin doğada yüzlerce yıl kalabilmesi neden önemli bir sorundur?", "Toprağı, denizleri kirletir ve canlılara zarar verir.", ["Toprağı verimli yapar.", "Hızla çürüyüp gübre olur.", "Canlılar için besin olur."], "Plastikler kolay çözünmez; deniz canlıları ve toprak zarar görür."),
 q("Atıkların karışık toplanması yerine kaynağında ayrı toplanmasının en önemli faydası hangisidir?", "Geri dönüşümün daha kolay ve verimli olması", ["Çöplerin daha ağır olması", "Daha çok çöp kamyonu gerekmesi", "Atıkların karışması"], "Ayrı toplanan atık temiz kalır ve kolay işlenir."),
 q("Dişlerini fırçalarken musluğu açık bırakan biri her seferinde yaklaşık 10 L su harcıyor. Günde 2 kez dişini fırçalayan bu kişi musluğu kapatsa 30 günde yaklaşık en çok kaç L su tasarruf edebilir?", "600 L", ["60 L", "300 L", "20 L"], "10 × 2 × 30 = 600 L."),
]
K2_C = [
 q("Bir şehirde nüfus artarken su kaynakları azalıyor. Sürdürülebilirlik açısından en uygun çözüm hangisidir?", "Tasarruflu kullanım, yağmur suyu toplama ve sızıntıları onarma", ["Daha çok su kullanmak", "Barajları boşaltmak", "Yeraltı sularını hızla tüketmek"], "Kaynakları korumak ve verimli kullanmak sürdürülebilir çözümdür."),
 q("Bir öğrenci “Ben geri dönüşüm yapıyorum, o yüzden ne kadar tüketirsem tüketeyim sorun olmaz.” diyor. Bu düşüncenin hatası nedir?", "Geri dönüşüm de enerji harcar; önce tüketimi azaltmak gerekir.", ["Geri dönüşüm hiç enerji harcamaz.", "Tüketim çevreyi hiç etkilemez.", "Geri dönüşüm en önemli ve ilk adımdır."], "Sıfır Atık sıralamasında ilk adım azaltmaktır."),
 q("Bir sınıf, kantinde tek kullanımlık bardak yerine herkesin kendi kupasını getirmesini sağlıyor. Bir ayda 600 bardak daha az atık çıkıyor. Bu uygulama Sıfır Atık adımlarından hangilerine örnektir?", "Azaltma ve yeniden kullanma", ["Yalnızca geri dönüştürme", "Yalnızca çöpe atma", "Kompost"], "Atık oluşmadan önlenmiş (azaltma) ve kupalar defalarca kullanılmıştır (yeniden kullanma)."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_kutu, grup_hangi_s(SURD, ["Aşağıdakilerden hangisi {g} örneğidir?"]), dogru_s(S2, DS("Atık yönetimi ve sürdürülebilir yaşam"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_kutu, grup_hangi_s(SURD, ["Hangisi {g} olarak gösterilebilir?"]), dogru_s(S2, YS("Sürdürülebilir yaşam"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [k2_kutu, grup_hangi_s(SURD, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([
   q("Geri dönüşüm kutusuna atılabilecek atık hangisidir?", "Gazete", ["Kirli peçete", "Islak mendil", "Atık pil"], "Gazete kâğıt atıktır; pil ise özel kutuya atılır."),
   q("Bez çanta kullanmak hangi soruna çözüm olur?", "Plastik poşet atığının azalmasına", ["Elektrik tüketiminin artmasına", "Su tüketiminin artmasına", "Hava kirliliğinin artmasına"], "Bez çanta plastik poşet kullanımını azaltır."),
   q("Cam şişeler hangi renkli kutuya atılır?", "Yeşil", ["Mavi", "Sarı", "Gri"], "Cam atıklar yeşil kutuda toplanır."),
   q("Hangisi sürdürülebilir bir davranıştır?", "Kâğıdın iki yüzünü de kullanmak", ["Su şişesini bir kez kullanıp atmak", "Işıkları açık bırakmak", "Yemek artıklarını çöpe atmak"], "Kaynakları tasarruflu kullanmak sürdürülebilirdir."),
   q("Bozulan oyuncağı atmak yerine tamir etmek hangi Sıfır Atık adımına örnektir?", "Yeniden kullanma", ["Geri dönüştürme", "Çöpe atma", "Kompost"], "Eşyayı onarıp kullanmaya devam etmek yeniden kullanmadır."),
   q("Kompost hangi atıklardan yapılır?", "Organik atıklardan", ["Plastik atıklardan", "Metal atıklardan", "Cam atıklardan"], "Meyve-sebze kabukları gibi organik atıklar kompost olur."),
   q("Konserve kutusu hangi atık grubundadır?", "Metal", ["Plastik", "Cam", "Kâğıt"], "Konserve kutuları metaldir."),
   q("Geri dönüşüm neden önemlidir?", "Doğal kaynakların ve enerjinin korunmasını sağlar.", ["Çöpleri artırır.", "Ağaçların kesilmesini artırır.", "Hiçbir faydası yoktur."], "Geri dönüşüm kaynak ve enerji tasarrufu sağlar."),
   q("Okulda kullanılmayan kitapları kütüphaneye bağışlamak hangi davranışa örnektir?", "Yeniden kullanma", ["Geri dönüştürme", "Atık oluşturma", "Kompost yapma"], "Kitaplar başkaları tarafından yeniden kullanılır."),
   q("Plastik atıklar hangi renkli kutuya atılır?", "Sarı", ["Yeşil", "Mavi", "Kahverengi"], "Plastik atıklar sarı kutuda toplanır."),
   q("Hangisi geri dönüştürülemeyen bir atıktır?", "Kırık seramik tabak", ["Plastik şişe", "Gazete", "Alüminyum kutu"], "Seramik geri dönüşüm kutularına atılmaz."),
   q("Elektrik ve suyu tasarruflu kullanmak neyi destekler?", "Sürdürülebilir yaşamı", ["İsrafı", "Çevre kirliliğini", "Atık miktarının artmasını"], "Tasarruf, kaynakları gelecek nesillere bırakmamızı sağlar."),
   q("Sıfır Atık anlayışına göre en son başvurulması gereken adım hangisidir?", "Geri dönüştürme", ["Azaltma", "Yeniden kullanma", "Onarma"], "Sıralama: azalt → yeniden kullan → geri dönüştür."),
   k2_kutu, dogru_s(SU, DS("Geri dönüşüm ve sürdürülebilirlik")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir ailenin çöpünün büyük kısmı meyve-sebze kabuklarından oluşuyor. Bu atıkları değerlendirmenin en iyi yolu hangisidir?", "Kompost yapıp bahçede gübre olarak kullanmak", ["Plastik kutusuna atmak", "Yakmak", "Lavaboya dökmek"], "Organik atıklar kompostla toprağa geri kazandırılır."),
   q("Bir marketin her ürünü ayrı ayrı plastik ambalajla satması Sıfır Atık anlayışına göre neden yanlıştır?", "Gereksiz ambalaj atığı üretir; azaltma adımına aykırıdır.", ["Ürünleri daha temiz yapar.", "Plastik çabuk çürür.", "Ambalaj geri dönüşümü gereksiz kılar."], "İlk adım atığı oluşmadan önlemektir."),
   q("Atık elektronik eşyaların özel toplanmasının nedeni hangisidir?", "İçlerindeki zararlı maddelerin çevreyi kirletmesi ve değerli metallerin geri kazanılabilmesi", ["Çok ağır olmaları", "Kolay çürümeleri", "Kompost olabilmeleri"], "Elektronik atıklar hem zararlı hem değerli maddeler içerir."),
   q("Bir okulda “atık kâğıt kampanyası” ile 2 ton kâğıt toplanıyor. 1 ton kâğıt yaklaşık 17 ağaç kurtardığına göre kaç ağaç kurtarılmıştır?", "34", ["17", "2", "170"], "2 × 17 = 34 ağaç."),
   q("Sürdürülebilir yaşam ile ilgili hangisi doğrudur?", "Bugünün ve gelecek nesillerin ihtiyaçlarını birlikte gözetir.", ["Yalnızca bugünün ihtiyaçlarını karşılar.", "Kaynakları hızla tüketmeyi savunur.", "Yalnızca zengin ülkeleri ilgilendirir."], "Sürdürülebilirlik geleceği de düşünmektir."),
   q("Bir evde kullanılmayan cihazların fişte bırakılması neden israftır?", "Bekleme modunda da elektrik harcarlar.", ["Fişte dururken elektrik üretirler.", "Hiç elektrik harcamazlar.", "Cihazlar soğur."], "Bekleme modundaki cihazlar da enerji tüketir."),
   q("Plastik şişeyi kalemlik yapmak ile geri dönüşüm kutusuna atmak arasındaki fark hangisidir?", "Birincisi yeniden kullanma, ikincisi geri dönüştürmedir.", ["İkisi de geri dönüştürmedir.", "İkisi de azaltmadır.", "Birincisi çöpe atmadır."], "Eşyayı başka amaçla kullanmak yeniden kullanmadır; geri dönüşümde madde işlenip yeni ürüne dönüşür."),
   q("Atıkların renkli kutularda ayrı toplanması kimin görevidir?", "Hepimizin; atık kaynağında (evde, okulda) ayrılmalıdır.", ["Yalnızca belediyenin", "Yalnızca fabrikaların", "Hiç kimsenin"], "Ayrı toplama atığın oluştuğu yerde başlar."),
   q("Hangisi sürdürülebilirliğe aykırıdır?", "Yemekten artanları her gün çöpe atmak", ["İhtiyaç kadar yemek pişirmek", "Artan ekmekten kızarmış ekmek yapmak", "Sebze kabuklarından kompost yapmak"], "Gıda israfı kaynakların boşa harcanmasıdır."),
   q("Bir çocuğun “Metal kutuyu yeşil kutuya atarım, nasılsa hepsi geri dönüşüyor.” demesindeki yanlışlık nedir?", "Yanlış kutuya atılan atık ayrıştırmayı zorlaştırır; metal gri kutuya atılmalıdır.", ["Yanlışlık yoktur.", "Metal hiç geri dönüştürülemez.", "Metal kahverengi kutuya atılmalıdır."], "Her atık kendi kutusuna atılmalıdır."),
   q("Kâğıt atıkların geri dönüştürülmesi hangi doğal kaynağın korunmasına en çok katkı sağlar?", "Ormanların", ["Denizlerin", "Petrolün", "Kumun"], "Kâğıt ağaçtan üretilir; geri dönüşüm ağaç kesimini azaltır."),
   q("Cam atıkların geri dönüşümü için hangisi doğrudur?", "Cam defalarca eritilip yeniden şekillendirilebilir.", ["Cam yalnızca bir kez kullanılabilir.", "Cam çürüyerek gübre olur.", "Cam organik atıktır."], "Cam özelliğini kaybetmeden tekrar tekrar geri dönüştürülebilir."),
   q("Hangisi atık miktarını kaynağında azaltan bir davranıştır?", "Doldurulabilir ürünleri tercih etmek", ["Tek kullanımlık tabak almak", "Her ürünü ayrı poşete koymak", "Kullanmadığımız ürünleri almak"], "Doldurulabilir ürünler ambalaj atığını azaltır."),
   k2_kutu, grup_s(ATIK, ["Geri dönüşüm tesisinde “{x}” hangi bölüme ayrılır?"], "{x} → {g}."), dogru_s(SU, YS("Geri dönüşüm ve sürdürülebilirlik"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir belediyenin verilerine göre ayda 100 ton evsel atığın 30 tonu organik, 25 tonu plastik, 20 tonu kâğıt, 10 tonu cam, 15 tonu diğerdir. Organik atıklardan kompost yapılırsa çöp miktarı yüzde kaç azalır?", "%30", ["%25", "%20", "%70"], "30 ton / 100 ton = %30."),
   q("Aynı veriye göre kâğıt, plastik ve cam atıkların tamamı geri dönüştürülürse depolama alanına giden atık kaç ton azalır?", "55", ["45", "30", "100"], "20 + 25 + 10 = 55 ton."),
   q("Bir öğrenci, ailesinin bir haftada çıkardığı atıkları türlerine göre tartıp grafik çiziyor. Bu çalışmanın amacı en çok hangisi olabilir?", "Hangi atığın en çok çıktığını belirleyip azaltma planı yapmak", ["Atıkları daha çok artırmak", "Atıkları karıştırmak", "Grafiğin rengini seçmek"], "Veri toplamak, sorunun kaynağını görüp çözüm üretmeye yarar."),
   q("Bir ürünün ambalajında üçgen biçimli üç okun bulunduğu bir işaret var. Bu işaret ne anlama gelir?", "Ürünün ya da ambalajın geri dönüştürülebilir olduğu", ["Ürünün zehirli olduğu", "Ürünün yalnızca bir kez kullanılacağı", "Ürünün yanıcı olduğu"], "Döngü biçimindeki üç ok geri dönüşüm işaretidir."),
   q("Bir okul elektrik faturasını düşürmek için üç öneri sunuyor: I. Tüm ampulleri LED ile değiştirmek, II. Teneffüslerde boş sınıfların ışıklarını kapatmak, III. Gündüz perdeleri açıp güneş ışığından yararlanmak. Hangileri sürdürülebilir çözümdür?", "I, II ve III", ["Yalnız I", "I ve II", "II ve III"], "Üçü de enerji tasarrufu sağlar."),
   q("Bir köydeki dere, yakındaki fabrikanın atıkları yüzünden kirleniyor ve balıklar ölüyor. Bu durum sürdürülebilirlikle nasıl ilişkilendirilir?", "Bugünkü üretim, doğal kaynağı gelecek nesillerin kullanamayacağı şekilde bozmuştur.", ["Bu durum sürdürülebilirliğe uygundur.", "Fabrika yalnızca bugünü düşündüğü için doğru davranmıştır.", "Balıkların ölmesi çevreyi etkilemez."], "Kaynakları kirletmek geleceğin ihtiyaçlarını tehlikeye atar."),
   q("Bir alüminyum kutunun geri dönüşümle yeniden üretilmesi, yeni üretime göre enerjinin yaklaşık %95'ini tasarruf ettiriyorsa, 100 birim enerjiyle yeni üretilen bir kutu geri dönüşümle yaklaşık kaç birim enerjiyle üretilir?", "5", ["95", "50", "100"], "100'ün %95'i tasarruf edilirse 100 − 95 = 5 birim harcanır."),
   q("Bir öğrenci “Kâğıt geri dönüşebiliyor, o hâlde defterimin yarısını boş bırakıp atabilirim.” diyor. Bu düşünce hangi ilkeye aykırıdır?", "Önce azaltma ve yeniden kullanma ilkesine", ["Geri dönüşüm ilkesine", "Kompost ilkesine", "Ayrı toplama ilkesine"], "Boş sayfalar kullanılmadan geri dönüşüme gönderilmemelidir."),
   q("Bir apartmanda atık pil kutusu konduktan sonra çöpe giden pil sayısının azaldığı görülüyor. Bu durum hangi sonucu destekler?", "Uygun toplama noktaları, doğru atık davranışını kolaylaştırır.", ["İnsanlar pil kullanmayı bırakmıştır.", "Piller zararsızdır.", "Kutunun rengi pili değiştirmiştir."], "Toplama imkânı sunulduğunda insanlar atıkları doğru yere atar."),
   q("Bir sınıf; azaltma, yeniden kullanma ve geri dönüştürme için birer örnek yazıyor. Hangi eşleştirme <b>yanlıştır</b>?", "Azaltma – Plastik şişeyi geri dönüşüm kutusuna atmak", ["Azaltma – Matara kullanmak", "Yeniden kullanma – Kavanozu kalemlik yapmak", "Geri dönüştürme – Gazeteleri kâğıt kutusuna atmak"], "Şişeyi kutuya atmak geri dönüştürmedir, azaltma değildir."),
   oncul_s(SU), oncul_s(SU, 4), k2_kutu,
  ], 20, tavan=3),
}
