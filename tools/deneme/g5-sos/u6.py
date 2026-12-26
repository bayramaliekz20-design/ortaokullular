# 5. sınıf Sosyal Bilgiler · 6. ünite: Teknoloji ve Sosyal Bilimler
K = {}

ETKI = {"Teknolojinin olumlu etkisi": ["Uzaktaki yakınlarla görüntülü konuşabilmek", "Bilgiye hızla ulaşabilmek", "Hastalıkların erken teşhis edilmesi", "Uzaktan eğitim yapılabilmesi", "Ulaşımın hızlanması", "Afetlerde erken uyarı sistemleri"],
        "Teknolojinin olumsuz etkisi": ["Ekran bağımlılığı", "Hareketsiz yaşam ve duruş bozuklukları", "Elektronik atıkların çevreyi kirletmesi", "Siber zorbalık", "Yanlış bilginin hızla yayılması", "Göz yorgunluğu"]}
GUV = {"Güvenli internet davranışı": ["Güçlü ve kimseyle paylaşılmayan şifre kullanmak", "Tanımadığı kişilerin arkadaşlık isteklerini kabul etmemek", "Kişisel bilgileri paylaşmamak", "Şüpheli bağlantılara tıklamamak", "Rahatsız edici mesajları ailesine bildirmek", "Bilgiyi birden fazla güvenilir kaynaktan doğrulamak"],
       "Riskli internet davranışı": ["Ev adresini oyunda tanıştığı kişiye vermek", "Şifresini arkadaşlarıyla paylaşmak", "“Hediye kazandınız” bağlantısına tıklamak", "Başkalarının fotoğrafını izinsiz paylaşmak", "Okulunun adını ve saatlerini paylaşmak", "Her bilgiye kaynağına bakmadan inanmak"]}
F = [("Siber zorbalık", "İnternet ve dijital araçlarla başkalarını rahatsız etme, tehdit etme ya da aşağılama"), ("Dijital ayak izi", "İnternette yaptığımız paylaşım ve aramaların bıraktığı kalıcı izler"),
     ("Kişisel bilgi", "Ad-soyad, adres, telefon, kimlik numarası gibi kişiyi tanımlayan bilgiler"), ("Teknoloji bağımlılığı", "Dijital araçları kontrol edilemeyecek kadar uzun süre kullanma"),
     ("Telif hakkı", "Bir eseri üreten kişinin eseri üzerindeki hakkı"), ("Elektronik atık", "Kullanılamaz hâle gelen telefon, bilgisayar, pil gibi elektronik cihazlar"),
     ("İcat", "Daha önce olmayan bir şeyin ilk kez bulunması"), ("Bilgi doğrulama", "Bir bilginin doğruluğunu güvenilir kaynaklardan kontrol etme")]
BUL = [("Matbaa", "Johannes Gutenberg", "Kitapların hızla ve çok sayıda basılmasını sağladı."), ("Telefon", "Graham Bell", "Uzaktaki insanların sesli iletişim kurmasını sağladı."),
       ("Ampul", "Thomas Edison", "Gece aydınlatmayı kolaylaştırdı."), ("Uçak", "Wright Kardeşler", "Uzak mesafelere hızlı ulaşımı sağladı."), ("Penisilin", "Alexander Fleming", "Pek çok enfeksiyon hastalığının tedavisini sağladı.")]
def bul_kim(R):
    b, k, e = R.choice(BUL)
    return q(f"{b} kimin icadı ya da buluşudur?", k, sec(R, k, [x[1] for x in BUL if x[1] != k]), f"{b} → {k}. {e}")
def bul_etki(R):
    b, k, e = R.choice(BUL)
    return q(f"“{e}” Bu cümle hangi buluşun etkisini anlatır?", b, sec(R, b, [x[0] for x in BUL if x[0] != b]), f"{b} ({k}): {e}")
def ekran(R):
    s = R.choice([2, 3, 4, 5]); g = R.choice([5, 6, 7]); t = s * g
    return q(f"Bir öğrenci her gün {s} saat ekran başında vakit geçiriyor. Haftanın {g} günü bunu yaparsa haftada toplam kaç saat ekran karşısında kalır?", f"{t} saat", sec(R, f"{t} saat", [f"{t + s} saat", f"{t - s} saat", f"{s + g} saat", f"{t + 2} saat"]), f"{s} × {g} = {t} saat. Uzmanlar bu çağdaki çocuklar için günlük ekran süresinin sınırlı tutulmasını önerir.")
S = [("İnternetteki her bilgi doğru değildir.", True, ""), ("Şifremizi en yakın arkadaşımızla paylaşabiliriz.", False, "şifre kimseyle paylaşılmamalıdır"),
     ("Eski piller ve elektronik atıklar özel toplama kutularına atılmalıdır.", True, ""), ("Siber zorbalığa uğrayan kişi bunu ailesine ve öğretmenine bildirmelidir.", True, ""),
     ("İnternette paylaşılan bir fotoğraf tamamen silinebilir ve hiç iz bırakmaz.", False, "dijital ayak izi kalıcıdır"), ("Teknoloji doğru kullanılırsa hayatımızı kolaylaştırır.", True, ""),
     ("Uzun süre ekrana bakmak göz yorgunluğuna yol açabilir.", True, ""), ("Tanımadığımız kişilere adresimizi verebiliriz.", False, "kişisel bilgiler paylaşılmamalıdır"),
     ("Başkasının eserini izinsiz kopyalamak telif hakkı ihlalidir.", True, ""), ("Teknolojik ürünlerin yalnızca olumlu etkileri vardır.", False, "olumsuz etkileri de vardır"),
     ("Matbaa bilginin yayılmasını hızlandırmıştır.", True, ""), ("Bilginin kaynağını kontrol etmek gereksizdir.", False, "güvenilir kaynaktan doğrulanmalıdır"), ("Elektronik atıklar çöpe atılırsa toprağı ve suyu kirletebilir.", True, "")]
K1_K = [
 q("İnternette kişisel bilgi olarak paylaşılmaması gereken hangisidir?", "Ev adresi", ["Sevdiği kitabın adı", "Okuduğu bir masal", "Sevdiği renk"], "Adres kişisel bir bilgidir."),
 q("Teknolojik bir ürün hangisidir?", "Bilgisayar", ["Ağaç", "Taş", "Nehir"], "Bilgisayar insan yapımı teknolojik üründür."),
 q("Bilgisayar kullanırken nasıl oturulmalıdır?", "Sırt dik, ekran göz hizasında ve belli bir uzaklıkta", ["Yatarak", "Ekrana çok yakın", "Kambur şekilde"], "Doğru duruş sağlığı korur."),
 q("Kullanılmayan elektronik cihazlar ne yapılmalıdır?", "Elektronik atık toplama noktalarına verilmelidir.", ["Ormana atılmalıdır.", "Denize atılmalıdır.", "Yakılmalıdır."], "Elektronik atıklar geri dönüştürülür."),
 q("İnternette oyun oynarken biri seni tehdit ederse ne yapmalısın?", "Ailene ve öğretmenine haber vermelisin.", ["Sen de onu tehdit etmelisin.", "Kimseye söylememelisin.", "İstediğini yapmalısın."], "Güvendiğimiz büyüklerden yardım istemeliyiz."),
 q("Okulda bilgisayar laboratuvarını kullanırken hangisine dikkat edilmelidir?", "Araçları özenle kullanmak ve kurallara uymak", ["Kabloları çekiştirmek", "Klavyeye su dökmek", "Başkasının dosyasını silmek"], "Ortak araçlar özenle kullanılır."),
]
K1_Z = [
 q("Bir haberin doğruluğundan emin olmak için ilk yapılması gereken hangisidir?", "Haberi resmî kurumların ve güvenilir kaynakların sitelerinden kontrol etmek", ["Hemen herkese paylaşmak", "Başlığına bakıp inanmak", "Yorumlara bakmak"], "Bilgi doğrulama, güvenilir kaynaklardan yapılır."),
 q("Bir öğrenci ödevini internetten bulduğu bir yazıyı olduğu gibi kopyalayarak hazırlıyor. Bu davranışın sorunu nedir?", "Başkasının emeğini kendi emeği gibi göstermek ve öğrenmeyi engellemek", ["Hiçbir sorunu yoktur.", "Ödevi daha uzun yapar.", "Bilgisayara zarar verir."], "Kaynak belirterek ve kendi cümlelerimizle yazmalıyız."),
 q("Uzaktan eğitim teknolojisi hangi durumda büyük kolaylık sağlamıştır?", "Okulların kapalı olduğu salgın döneminde derslerin sürmesinde", ["Yalnızca oyun oynamada", "Okul binası yapımında", "Tarım ürünlerinin hasadında"], "Uzaktan eğitim eğitimin kesintisiz sürmesini sağladı."),
 q("Gutenberg'in matbaayı geliştirmesinden önce kitaplar nasıl çoğaltılıyordu?", "Elle yazılarak", ["Bilgisayarla", "Fotokopiyle", "Yazıcıyla"], "Kitaplar elle yazıldığı için az ve pahalıydı."),
]
K1_C = [
 q("Bir öğrencinin sosyal medyada paylaştığı bir şaka, sınıf arkadaşının üzülmesine ve alay konusu olmasına yol açıyor. Bu durum için hangisi söylenebilir?", "Paylaşım siber zorbalığa dönüşmüştür; silinmeli ve arkadaşından özür dilenmelidir.", ["Şaka olduğu için sorun yoktur.", "Arkadaşı fazla hassastır.", "Paylaşım daha çok kişiye gönderilmelidir."], "Başkasını incitecek paylaşım yapmamalıyız; hata düzeltilmelidir."),
 q("Bir öğrenci “Akıllı telefonun hiçbir zararı yok.” derken diğeri “Telefon tamamen zararlı, hiç kullanılmamalı.” diyor. En doğru görüş hangisidir?", "Teknoloji doğru ve sınırlı kullanılırsa faydalı, yanlış kullanılırsa zararlıdır.", ["Birinci öğrenci haklıdır.", "İkinci öğrenci haklıdır.", "Telefonun hiçbir etkisi yoktur."], "Teknolojinin etkisi kullanım biçimine bağlıdır."),
 q("Bir öğrenciye “Telefonuna ödül kazandın, kimlik numaranı ve annenin kart bilgilerini gönder.” diye mesaj geliyor. Doğru davranış hangisidir?", "Bilgileri vermeden mesajı ailesine göstermek ve engellemek", ["Hemen bilgileri göndermek", "Arkadaşlarına da göndermek", "Bağlantıya tıklayıp ödülü almak"], "Bu tür mesajlar dolandırıcılıktır; kişisel bilgiler paylaşılmaz."),
 q("Yeni bir teknolojik ürün geliştiren bir mucidin ürününü izinsiz kopyalayıp satmak hangi hakkın ihlalidir?", "Fikrî mülkiyet (telif ve patent) hakkı", ["Seçme hakkı", "Seyahat hakkı", "Eğitim hakkı"], "Buluşlar ve eserler sahiplerinin hakkıdır."),
]
K[1] = {
 'kolay': uret(K1_K + [grup_hangi_s(ETKI, ["Aşağıdakilerden hangisi {g}dir?"]), grup_hangi_s(GUV, ["Aşağıdakilerden hangisi {g}dır?"]), tanim_s(F, bol=(0, 4)), dogru_s(S, DS("Teknoloji"))], 15, tavan=3),
 'zor': uret(K1_Z + [bul_kim, ekran, kavram_s(F, bol=(4, None)), grup_s(GUV, ["“{x}” davranışı hangi gruba girer?"], "{x} → {g}.", ekstra=["Teknolojinin olumlu etkisi", "Teknolojinin olumsuz etkisi"]), dogru_s(S, YS("Teknolojinin bilinçli kullanımı"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_etki, grup_hangi_s(GUV, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), grup_hangi_s(ETKI, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S), oncul_s(S, 4)], 15, tavan=3),
}

SU = S + [("Telefon Graham Bell'in buluşudur.", True, ""), ("Penisilini Thomas Edison bulmuştur.", False, "Alexander Fleming bulmuştur"), ("Ampulü Thomas Edison geliştirmiştir.", True, ""),
          ("Wright Kardeşler ilk motorlu uçağı uçurmuştur.", True, ""), ("Gece yatmadan önce uzun süre ekrana bakmak uykuyu olumsuz etkileyebilir.", True, ""),
          ("Herkese açık hesaplardaki paylaşımları yalnızca arkadaşlarımız görür.", False, "herkes görebilir"), ("Bilim insanlarının buluşları önceki bilgilere dayanır.", True, "")]
U = {
 'kolay': uret([
   q("Matbaayı geliştiren kişi kimdir?", "Johannes Gutenberg", ["Graham Bell", "Thomas Edison", "Alexander Fleming"], "Gutenberg 15. yüzyılda matbaayı geliştirdi."),
   q("Hangisi teknolojinin sağlık alanındaki faydasıdır?", "Hastalıkların tomografi gibi cihazlarla erken teşhis edilmesi", ["Ekran bağımlılığı", "Göz yorgunluğu", "Hareketsizlik"], "Tıbbi cihazlar teşhisi kolaylaştırır."),
   q("Şifre oluştururken hangisine dikkat edilmelidir?", "Harf, rakam ve işaretlerden oluşan, tahmin edilmesi zor bir şifre seçmek", ["Doğum tarihini kullanmak", "“123456” yazmak", "Adını yazmak"], "Güçlü şifre hesabı korur."),
   q("Siber zorbalığa uğradığını fark eden bir öğrenci önce kime haber vermelidir?", "Ailesine ya da öğretmenine", ["Zorbaya", "Tanımadığı birine", "Kimseye"], "Güvendiğimiz yetişkinler yardım eder."),
   q("Telefonu icat eden kişi kimdir?", "Graham Bell", ["Wright Kardeşler", "Gutenberg", "Fleming"], "Graham Bell 1876'da telefonu buldu."),
   q("Hangisi teknolojinin ulaşıma katkısıdır?", "Hızlı trenler ve uçaklarla yolculuk süresinin kısalması", ["Ekran bağımlılığı", "Elektronik atık", "Gürültü"], "Ulaşım araçları zamandan tasarruf sağlar."),
   q("Bilgisayar başında uzun süre oturan bir öğrenci ne yapmalıdır?", "Belirli aralıklarla mola verip hareket etmelidir.", ["Hiç kalkmamalıdır.", "Ekrana daha da yaklaşmalıdır.", "Uyumadan oynamaya devam etmelidir."], "Mola göz ve vücut sağlığı için gereklidir."),
   q("İnternette gördüğü bir bilgiye hemen inanmak yerine ne yapılmalıdır?", "Güvenilir kaynaklardan kontrol edilmelidir.", ["Herkese gönderilmelidir.", "Ezberlenmelidir.", "Yorum yazılmalıdır."], "Bilgi doğrulanmalıdır."),
   q("Kitapların çok sayıda basılmasını sağlayan buluş hangisidir?", "Matbaa", ["Telefon", "Ampul", "Uçak"], "Matbaa bilginin yayılmasını hızlandırdı."),
   q("Teknolojik ürünleri kullanırken hangisi doğru bir davranıştır?", "Kullanım süresini sınırlamak", ["Gece geç saatlere kadar kullanmak", "Yemek yerken sürekli bakmak", "Ders çalışırken oyun oynamak"], "Sınırlı kullanım sağlığı korur."),
   q("Penisilini bulan bilim insanı kimdir?", "Alexander Fleming", ["Thomas Edison", "Graham Bell", "Gutenberg"], "Fleming 1928'de penisilini buldu."),
   q("Hangisi elektronik atıktır?", "Bozuk cep telefonu", ["Muz kabuğu", "Gazete", "Cam şişe"], "Elektronik cihaz atıkları özel toplanır."),
   q("Tanımadığın birinden gelen e-postadaki eki açmak neden tehlikelidir?", "Virüs bulaşabilir ve bilgiler çalınabilir.", ["Ek her zaman faydalıdır.", "Hiçbir tehlikesi yoktur.", "Bilgisayarı hızlandırır."], "Şüpheli ekler zararlı yazılım taşıyabilir."),
   q("Ampulün icadı insanların yaşamını nasıl etkilemiştir?", "Gece de çalışıp okumayı kolaylaştırmıştır.", ["Ulaşımı hızlandırmıştır.", "Kitap basımını sağlamıştır.", "Hastalıkları tedavi etmiştir."], "Elektrikli aydınlatma gece yaşamını değiştirdi."),
   bul_kim, ekran, dogru_s(SU, DS("Teknoloji ve sosyal bilimler")),
  ], 20, tavan=3),
 'zor': uret([
   q("Teknolojinin gelişmesiyle bazı mesleklerin ortadan kalkıp yeni mesleklerin ortaya çıkması neyi gösterir?", "Teknolojinin toplumsal ve ekonomik yaşamı değiştirdiğini", ["Teknolojinin hiçbir etkisinin olmadığını", "Mesleklerin hiç değişmediğini", "Teknolojinin yalnızca eğlence için kullanıldığını"], "Örneğin daktilocu azaldı, yazılımcı arttı."),
   q("Matbaanın icadı ile internetin yaygınlaşmasının ortak sonucu hangisidir?", "Bilginin daha hızlı ve geniş kitlelere yayılması", ["Okumanın azalması", "Kitapların yasaklanması", "İletişimin yavaşlaması"], "İki buluş da bilgiye erişimi kolaylaştırdı."),
   q("Bir öğrencinin internette paylaştığı bir yorumun yıllar sonra bile bulunabilmesi hangi kavramla açıklanır?", "Dijital ayak izi", ["Telif hakkı", "İcat", "Elektronik atık"], "İnternette bıraktığımız izler kalıcıdır."),
   q("Afetlerde teknolojinin hayat kurtarıcı kullanımına örnek hangisidir?", "Enkaz altındaki kişilerin cep telefonu sinyalleriyle bulunması", ["Sosyal medyada yanlış haber yaymak", "Afet bölgesinde selfie çekmek", "Telefon oyunları oynamak"], "Teknoloji arama-kurtarmada kullanılır."),
   q("Bir bilginin güvenilir olup olmadığını anlamak için hangi soru sorulmaz?", "Bilgiyi paylaşan kişinin kaç takipçisi var?", ["Bilgi hangi kaynaktan geliyor?", "Başka güvenilir kaynaklarda da aynı bilgi var mı?", "Bilgi ne zaman yayımlanmış?"], "Takipçi sayısı doğruluğun ölçüsü değildir."),
   q("Teknoloji bağımlılığının belirtilerinden biri hangisidir?", "Telefonu elinden bırakamamak ve ödevlerini aksatmak", ["Ödevlerini zamanında yapmak", "Arkadaşlarıyla dışarıda oynamak", "Kitap okumak"], "Bağımlılık günlük sorumlulukları aksatır."),
   q("Elektronik atıkların geri dönüştürülmesinin en önemli faydası hangisidir?", "İçindeki değerli metallerin yeniden kazanılması ve çevrenin korunması", ["Daha çok çöp oluşması", "Toprağın kirlenmesi", "Yeni cihazların pahalanması"], "Elektronik atıklarda altın, bakır gibi metaller bulunur."),
   q("Bir bilim insanının buluşunu başka bilim insanlarının geliştirmesi bilimin hangi özelliğini gösterir?", "Bilimin birikimli olarak ilerlediğini", ["Bilimin değişmediğini", "Bilimin yalnızca bir kişiye ait olduğunu", "Bilimin yanlış olduğunu"], "Her buluş öncekilerin üzerine inşa edilir."),
   q("Okulun sosyal medya hesabında öğrencilerin fotoğrafları paylaşılmadan önce velilerden izin alınmasının nedeni nedir?", "Kişisel verilerin ve özel hayatın korunması", ["Fotoğrafların güzel görünmesi", "Paylaşımın hızlanması", "Takipçi sayısının artması"], "Kişinin görüntüsü izinsiz paylaşılmaz."),
   q("Wright Kardeşlerin buluşu bugün hangi alanda büyük kolaylık sağlamaktadır?", "Kıtalar arası hızlı yolculuk", ["Kitap basımı", "Gece aydınlatması", "Sesli iletişim"], "Uçak uzak mesafeleri kısaltmıştır."),
   bul_etki, tanim_s(F, bol=(4, None)), ekran, dogru_s(SU, YS("Teknoloji ve sosyal bilimler"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci sınıf grubunda “Yarın okul tatil!” mesajını görüp hemen başka gruplara gönderiyor; sonra haberin yanlış olduğu anlaşılıyor. Öğrencinin yapması gereken neydi?", "Haberi okulun ve resmî kurumların açıklamalarından doğrulamadan paylaşmamak", ["Haberi daha çok kişiye göndermek", "Sadece arkadaşına sormak", "Haberin altına yorum yazmak"], "Doğrulanmamış bilgi paylaşılmaz."),
   q("Bir ülkede herkesin akıllı telefonu varken bazı köylerde internet erişimi yok. Bu durum hangi sorunu ortaya çıkarır?", "Teknolojiye erişimde eşitsizlik (dijital uçurum)", ["Herkesin eşit imkâna sahip olması", "Teknolojinin bedava olması", "İnternetin gereksiz olması"], "Erişim farkı eğitim ve iş imkânlarında eşitsizlik yaratır."),
   q("Bir oyunda tanıştığı kişi öğrenciden okulunun adını ve fotoğrafını istiyor, “Kimseye söyleme.” diyor. Bu durumda öğrenci neyi fark etmelidir?", "Sır tutması istenen bu tür istekler tehlike işaretidir; hemen ailesine söylemelidir.", ["Yeni bir arkadaş edindiğini", "Fotoğraf göndermenin zararsız olduğunu", "Okul adını vermenin sakıncası olmadığını"], "Gizlilik istenen talepler çevrim içi tehlikenin göstergesidir."),
   q("Matbaa, telefon ve internetin insanlık tarihindeki ortak etkisi en iyi hangi ifadeyle açıklanır?", "İnsanlar arasındaki iletişimi ve bilgi paylaşımını hızlandırmışlardır.", ["İnsanları birbirinden uzaklaştırmışlardır.", "Yalnızca eğlence için kullanılmışlardır.", "Bilginin yayılmasını engellemişlerdir."], "Üçü de iletişim devrimidir."),
   q("Bir öğrenci haftada 35 saat ekran başında kalıyor ve bunu günlük 2 saate düşürmek istiyor. Haftada kaç saat azaltmış olur?", "21 saat", ["14 saat", "33 saat", "7 saat"], "Günde 2 saat × 7 = 14 saat; 35 − 14 = 21 saat azalır."),
   q("Teknolojik bir ürün tasarlayan bir öğrencinin önce “Bu ürün hangi sorunu çözecek?” sorusunu sorması neden önemlidir?", "İcatlar insanların ihtiyaçlarına ve sorunlarına çözüm bulmak için yapılır.", ["İcatlar yalnızca para kazanmak içindir.", "Sorunlar icatları engeller.", "Tasarımda soru sorulmaz."], "İhtiyaç, buluşun çıkış noktasıdır."),
   q("Bir öğrenci kendi çektiği fotoğrafı internette paylaşıyor; başka biri fotoğrafı kendi adıyla bir yarışmaya gönderiyor. Bu durumda öğrencinin hangi hakkı çiğnenmiştir?", "Telif hakkı", ["Seçme hakkı", "Sağlık hakkı", "Seyahat hakkı"], "Eser sahibinin izni olmadan eser kullanılamaz."),
   q("Bilimsel bir buluşun hem faydalı hem zararlı amaçlarla kullanılabilmesi neyi gösterir?", "Teknolojinin etkisinin onu kullanan insanların tercihlerine bağlı olduğunu", ["Bilimin her zaman zararlı olduğunu", "Buluşların gereksiz olduğunu", "Teknolojinin kendi kendine karar verdiğini"], "Bilim ve teknolojinin etik kullanımı insanlara bağlıdır."),
   q("Bir sınıf, teknolojinin olumsuz etkilerini azaltmak için kampanya düzenleyecek. Hangisi en uygun etkinliktir?", "“Ekransız bir gün” etkinliği ve okulda elektronik atık toplama kutusu kurmak", ["Okulda herkese yeni telefon dağıtmak", "Ders saatlerinde oyun turnuvası yapmak", "Eski pilleri bahçeye gömmek"], "Hem bağımlılık hem e-atık sorununa çözüm üretir."),
   q("Bir öğrenci ödevi için internette üç farklı site buluyor; ikisi aynı bilgiyi, biri farklı bilgiyi veriyor. En doğru davranış hangisidir?", "Kaynakların güvenilirliğini karşılaştırıp resmî ya da bilimsel kaynağa öncelik vermek", ["İlk açtığı siteye inanmak", "Farklı bilgiyi veren siteyi seçmek", "Ödevi yapmamak"], "Kaynak güvenilirliği karşılaştırılarak bilgi seçilir."),
   q("Cep telefonları ve bilgisayarlar çöpe atıldığında içlerindeki bazı maddeler toprağa ve suya karışabilir. Bu bilgiden hangi sonuç çıkarılır?", "Elektronik atıklar insan ve çevre sağlığı için tehlikelidir; ayrı toplanmalıdır.", ["Elektronik atıklar doğada hemen yok olur.", "Elektronik atıklar toprağı verimli hâle getirir.", "Elektronik cihazlar hiç atılmamalıdır."], "Ağır metaller çevreyi kirletir."),
   q("Bir öğrencinin sosyal medyada paylaştığı fotoğrafta evinin önündeki sokak tabelası ve kapı numarası görünüyor. Bu paylaşımın riski nedir?", "Ev adresinin tanımadık kişilerce öğrenilebilmesi", ["Fotoğrafın bulanık çıkması", "Hiçbir riski yoktur.", "Fotoğrafın beğenilmemesi"], "Fotoğraftaki detaylar da kişisel bilgi taşır."),
   oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
