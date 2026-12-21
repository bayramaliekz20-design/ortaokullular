"""ESKİ: Ünite yapısı artık tools/yaz_din_maarif.py ile Maarif programına göre düzenlenir; bu dosyayı yeniden çalıştırmayın.
7. sınıf Din Kültürü ve Ahlak Bilgisi ünite kaynaklarını üretir: icerik/g7-din/uN.json
Resmî taslak plan bulunamadığından 2018 öğretim programının ünite yapısı kullanılmıştır.
DKAB.7.x.y kodları uygulamanın kendi sıra numaralarıdır."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, kn, ex, konu, unite
D = 'g7-din'
def C(u, n): return [f'DKAB.7.{u}.{i}' for i in range(1, n + 1)]

# ---------- Ünite 1: Melek ve Ahiret İnancı ----------
unite(D, 1, 'Melek ve Ahiret İnancı', 14, C(1, 4), [
 konu(1, 'Görünen ve görünmeyen varlıklar; melekler', ['DKAB.7.1.1 Görünen ve görünmeyen varlıkları ayırt eder', 'DKAB.7.1.2 Meleklerin özelliklerini ve görevlerini açıklar'], [
  ('Görünen ve görünmeyen varlıklar', "<p>Evrende duyularımızla algılayabildiğimiz varlıklar (insan, hayvan, bitki) yanında algılayamadığımız varlıklar da vardır. Duyularla algılanamayan âleme <b>gayb</b> denir. Melekler, cinler ve şeytan bu varlıklardandır.</p>" + tablo(['Varlık', 'Özelliği'], ['Melek', 'Nurdan yaratılmış; Allah\'a isyan etmez'], ['Cin', 'Ateşten yaratılmış; iradesi vardır, sorumludur'], ['Şeytan', 'İnsanı kötülüğe çağıran, Allah\'ın rahmetinden kovulmuş varlık'])),
  ('Melekler ve görevleri', "<p>Meleklere iman, imanın şartlarındandır. Melekler yemez, içmez, uyumaz; erkeklik-dişilik özellikleri yoktur.</p>" + tablo(['Melek', 'Görevi'], ['Cebrail', 'Vahiy getirmek'], ['Mikail', 'Tabiat olaylarını yönetmek'], ['İsrafil', 'Sûr\'a üflemek (kıyameti başlatmak)'], ['Azrail', 'Ölüm meleği; canları almak'], ['Kirâmen Kâtibîn', 'İnsanların iyi ve kötü amellerini yazmak'], ['Münker ve Nekir', 'Kabirde sorgulamak'], ['Hafaza melekleri', 'İnsanları korumak']))],
  [ex('Kıyameti başlatmak için Sûr\'a üfleyecek melek kimdir?', ['Sûr\'a üfleme görevi', 'İsrafil'], 'İsrafil'),
   ex('Meleklerin insanlardan farkı nedir? İki özellik yazınız.', ['Nurdan yaratılmışlar', 'Yeme, içme, uyuma ihtiyaçları yok; Allah\'a isyan etmezler'], 'Nurdan yaratılmışlardır ve Allah\'a isyan etmezler; yemez, içmez, uyumazlar.')],
  [mc('Vahiy getiren melek hangisidir?', ['Mikail', 'Cebrail', 'Azrail', 'İsrafil'], 1, 'Cebrail.'),
   mc('İnsanların amellerini yazan meleklere ne denir?', ['Kirâmen Kâtibîn', 'Münker-Nekir', 'Hafaza', 'Mikail'], 0, 'Kirâmen Kâtibîn.'),
   mc('Cinler neyden yaratılmıştır?', ['Nur', 'Ateş', 'Toprak', 'Su'], 1, 'Ateş.'),
   dy('Melekler Allah\'a isyan etmez.', True, 'Melek.'),
   dy('Tabiat olaylarını yöneten melek Azrail\'dir.', False, 'Mikail\'dir.'),
   ka('Duyularla algılanamayan âleme ne denir?', ['gayb', 'gaib', 'gayp'], 'Gayb.')]),
 konu(2, 'Ahiret inancı', ['DKAB.7.1.3 Ahiret hayatının aşamalarını açıklar', 'DKAB.7.1.4 Ahiret inancının insan davranışlarına etkisini yorumlar'], [
  ('Ahiret hayatının aşamaları', tablo(['Aşama', 'Açıklama'], ['Ölüm', 'Dünya hayatının sona ermesi'], ['Kabir (berzah)', 'Ölüm ile yeniden diriliş arasındaki hayat'], ['Kıyamet', 'Evrenin düzeninin bozulup dünya hayatının sona ermesi'], ['Ba\'s (yeniden diriliş)', 'Bütün insanların yeniden diriltilmesi'], ['Haşir', 'İnsanların hesap için toplanması'], ['Mizan', 'Amellerin tartılması'], ['Hesap', 'Dünyada yapılanların sorgulanması'], ['Sırat', 'Cehennem üzerinde kurulu köprü'], ['Cennet / Cehennem', 'Ebedî mutluluk / ceza yurdu'])),
  ('Ahiret inancı ve davranışlarımız', "<p>Ahirete inanan kişi yaptıklarından hesap vereceğini bilir; bu yüzden <b>sorumluluk bilinci</b> gelişir, haksızlıktan kaçınır, iyilik yapmaya yönelir. Ahiret inancı, dünyada cezasız kalan haksızlıkların karşılık bulacağı güvencesini verir ve insana <b>umut</b> aşılar.</p><p class='not'>\"Kim zerre ağırlığınca bir hayır işlerse onu görür. Kim de zerre ağırlığınca bir kötülük işlerse onu görür.\" (Zilzâl suresi, 7-8)</p>")],
  [ex('Ahiret aşamalarını sıralayınız: Mizan – Kabir – Ba\'s – Kıyamet', ['Ölümden sonra kabir', 'Sonra kıyamet ve yeniden diriliş (ba\'s)', 'Sonra amellerin tartılması (mizan)'], 'Kabir – Kıyamet – Ba\'s – Mizan'),
   ex('Zilzâl suresi 7-8. ayetlere göre küçük bir iyiliğin karşılığı var mıdır?', ['"Zerre ağırlığınca hayır işleyen onu görür"', 'Her iyiliğin karşılığı vardır'], 'Evet; zerre kadar iyiliğin bile karşılığı görülecektir.')],
  [mc('Amellerin tartılmasına ne denir?', ['Mizan', 'Sırat', 'Haşir', 'Berzah'], 0, 'Mizan.'),
   mc('İnsanların hesap için bir araya toplanmasına ne denir?', ['Haşir', 'Ba\'s', 'Kıyamet', 'Kabir'], 0, 'Haşir.'),
   mc('Cehennem üzerine kurulmuş köprüye ne denir?', ['Mizan', 'Sırat', 'Sûr', 'Berzah'], 1, 'Sırat.'),
   dy('Ahiret inancı insanda sorumluluk bilinci geliştirir.', True, 'Sorumluluk.'),
   dy('Kabir hayatına "haşir" denir.', False, 'Berzah denir.'),
   ka('Ölümden sonra bütün insanların yeniden diriltilmesine ne denir?', ["ba's", 'bas', 'baas', 'yeniden diriliş', 'diriliş'], "Ba's.")])],
 [ex('"Kirâmen Kâtibîn" ile "mizan" arasında nasıl bir ilişki kurulabilir?', ['Kirâmen Kâtibîn amelleri yazar', 'Mizanda bu ameller tartılır'], 'Kirâmen Kâtibîn\'in yazdığı ameller ahirette mizanda tartılır.'),
  ex('Kimsenin görmediği bir yerde yere atılmış çöpü toplayan öğrencinin davranışını ahiret inancıyla ilişkilendiriniz.', ['Her davranış kaydedilir', 'Zerre kadar iyiliğin karşılığı vardır'], 'Her iyiliğin Allah katında karşılık bulacağına inandığı için görülmese de iyilik yapar.')],
 [mc('Ölüm meleği hangisidir?', ['Azrail', 'Mikail', 'Cebrail', 'İsrafil'], 0, 'Azrail.'),
  mc('Kabirde sorgulama yapan melekler hangileridir?', ['Münker ve Nekir', 'Cebrail ve Mikail', 'Hafaza', 'Kirâmen Kâtibîn'], 0, 'Münker-Nekir.'),
  mc('Hangisi ahiret hayatının aşamalarından değildir?', ['Kıyamet', 'Mizan', 'Hicret', 'Haşir'], 2, 'Hicret.'),
  mc('İnsanı kötülüğe çağıran varlık hangisidir?', ['Melek', 'Şeytan', 'Peygamber', 'Hafaza'], 1, 'Şeytan.'),
  mc('Ölüm ile yeniden diriliş arasındaki hayata ne denir?', ['Berzah', 'Mizan', 'Sırat', 'Cennet'], 0, 'Berzah.'),
  mc('Ahiret inancı hangisine yol açmaz?', ['Sorumluluk bilinci', 'Umut', 'Haksızlığa yönelme', 'İyiliğe yönelme'], 2, 'Haksızlıktan uzaklaştırır.'),
  dy('Meleklere iman imanın şartlarındandır.', True, 'İman esası.'),
  dy('İsrafil vahiy getiren melektir.', False, 'Cebrail getirir.'),
  ka('İnsanları koruyan meleklere ne denir?', ['hafaza', 'hafaza melekleri'], 'Hafaza.'),
  ka('Amellerin tartıldığı ölçüye ne denir?', ['mizan'], 'Mizan.')])

# ---------- Ünite 2: Hac ve Kurban ----------
unite(D, 2, 'Hac ve Kurban', 14, C(2, 4), [
 konu(1, 'Hac ve umre', ['DKAB.7.2.1 Haccın anlamını, şartlarını ve yapılışını açıklar', 'DKAB.7.2.2 Hac ve umre arasındaki farkları ayırt eder'], [
  ('Hac nedir?', "<p><b>Hac</b>; gücü yeten Müslümanın ömründe bir kez, belirli günlerde (Zilhicce ayı) Kâbe'yi ve çevresindeki kutsal yerleri ziyaret etmesidir. İslam'ın beş şartından biridir.</p>" + tablo(['Haccın farzları', 'Açıklama'], ['İhram', 'Hacca niyet edip belirli kıyafete bürünmek'], ['Arafat vakfesi', 'Arefe günü Arafat\'ta bulunmak'], ['Ziyaret tavafı', 'Kâbe\'nin etrafında yedi kez dönmek'])),
  ('Hac terimleri ve umre', tablo(['Terim', 'Anlamı'], ['Sa\'y', 'Safa ile Merve tepeleri arasında yedi kez gidip gelmek'], ['Şeytan taşlama', 'Mina\'da cemrelere taş atmak'], ['Telbiye', '"Lebbeyk Allahümme lebbeyk…" diye dua etmek'], ['Umre', 'Belirli günlerle sınırlı olmadan yapılan Kâbe ziyareti; ihram, tavaf ve sa\'y ile yapılır'], ['Mikat', 'Hacıların ihrama girdiği sınır noktaları'])) ],
  [ex('Hac ile umre arasındaki en önemli fark nedir?', ['Hac belirli günlerde yapılır, farzdır', 'Umre yılın her zamanı yapılabilir, Arafat vakfesi yoktur'], 'Hac belirli günlerde yapılır ve Arafat vakfesi vardır; umre her zaman yapılabilir.'),
   ex('Safa ile Merve arasında gidip gelmek neyi hatırlatır?', ['Hz. Hacer oğlu İsmail için su aramıştı', 'Sa\'y bu olayı anar'], 'Hz. Hacer\'in oğlu İsmail için su aramasını.')],
  [mc('Haccın farzlarından biri hangisidir?', ['Arafat vakfesi', 'Kurban kesmek', 'Şeytan taşlamak', 'Zemzem içmek'], 0, 'Arafat.'),
   mc('Kâbe\'nin etrafında yedi kez dönmeye ne denir?', ['Sa\'y', 'Tavaf', 'Vakfe', 'Telbiye'], 1, 'Tavaf.'),
   mc('Hac hangi ayda yapılır?', ['Ramazan', 'Zilhicce', 'Muharrem', 'Recep'], 1, 'Zilhicce.'),
   dy('Hac, gücü yeten Müslümana ömründe bir kez farzdır.', True, 'Farz.'),
   dy('Umrede Arafat vakfesi yapılır.', False, 'Yapılmaz.'),
   ka('Hacıların ihrama girdiği sınır noktalarına ne denir?', ['mikat', 'mîkat'], 'Mikat.')]),
 konu(2, 'Kurban ibadeti', ['DKAB.7.2.3 Kurbanın anlamını ve kimlere vacip olduğunu açıklar', 'DKAB.7.2.4 Kurbanın bireysel ve toplumsal faydalarını açıklar'], [
  ('Kurban', "<p><b>Kurban</b>; Allah'a yaklaşmak amacıyla, Kurban Bayramı günlerinde belirli hayvanları kesmektir. Hanefi mezhebine göre dinen zengin sayılan Müslümana <b>vaciptir</b>. Kurbanın tarihi <b>Hz. İbrahim ve Hz. İsmail</b>'e dayanır.</p>" + tablo(['Hayvan', 'Kaç kişi adına?'], ['Koyun, keçi', '1 kişi'], ['Sığır, deve', '7 kişiye kadar ortak'])),
  ('Kurbanın faydaları', "<p>Kurban; Allah'a <b>şükür</b> ve <b>teslimiyet</b> bilinci, <b>paylaşma ve yardımlaşma</b>, yoksulların sevindirilmesi gibi faydalar sağlar. Etin üçte biri ailede bırakılır, üçte biri akraba ve komşulara, üçte biri yoksullara dağıtılması tavsiye edilir.</p><p class='not'>\"Onların ne etleri ne de kanları Allah'a ulaşır; fakat O'na sizin takvanız ulaşır.\" (Hac suresi, 37)</p>")],
  [ex('Bir sığır en fazla kaç kişi adına kurban edilebilir?', ['Büyükbaş (sığır, deve)', 'Yedi kişiye kadar ortak'], '7'),
   ex('Hac suresi 37. ayete göre kurbanda asıl önemli olan nedir?', ['Et ve kan Allah\'a ulaşmaz', 'Takva (Allah\'a saygı, samimiyet) ulaşır'], 'Takva, yani samimiyet ve Allah\'a saygı.')],
  [mc('Kurban ibadeti hangi peygamberle ilişkilendirilir?', ['Hz. İbrahim', 'Hz. Nuh', 'Hz. Musa', 'Hz. Yunus'], 0, 'Hz. İbrahim ve İsmail.'),
   mc('Koyun kaç kişi adına kurban edilir?', ['1', '3', '5', '7'], 0, '1.'),
   mc('Kurban etinin dağıtımında tavsiye edilen yaklaşım nedir?', ['Tamamını satmak', 'Üçe bölüp aile, akraba-komşu ve yoksullarla paylaşmak', 'Hiç dağıtmamak', 'Yalnız zenginlere vermek'], 1, 'Paylaşma.'),
   dy('Kurban paylaşma ve yardımlaşma bilinci kazandırır.', True, 'Paylaşma.'),
   dy('Kurban yılın her günü kesilebilir.', False, 'Kurban Bayramı günlerinde.'),
   kn('Bir deve en fazla kaç kişi adına kurban edilebilir?', ['7'], '7.')])],
 [ex('Hac ibadeti insanlara eşitlik bilincini nasıl kazandırır?', ['Herkes aynı sade ihram kıyafetini giyer', 'Zengin-fakir, ırk farkı ortadan kalkar'], 'Herkes aynı ihram kıyafetini giydiği için zengin-fakir, ırk farkı görünmez; eşitlik bilinci gelişir.'),
  ex('Kurban Bayramı\'nda kesilen kurbanın etinden komşularına dağıtan bir aile hangi değerleri yaşatmaktadır?', ['Paylaşma', 'Komşuluk, yardımlaşma'], 'Paylaşma, yardımlaşma ve komşuluk.')],
 [mc('"Lebbeyk Allahümme lebbeyk" diye dua etmeye ne denir?', ['Telbiye', 'Tekbir', 'Tesbih', 'Tahmid'], 0, 'Telbiye.'),
  mc('Şeytan taşlama nerede yapılır?', ['Mina', 'Arafat', 'Medine', 'Kudüs'], 0, 'Mina.'),
  mc('Kurban kimlere vaciptir? (Hanefi mezhebine göre)', ['Dinen zengin sayılanlara', 'Herkese', 'Yalnız hacılara', 'Çocuklara'], 0, 'Zengin.'),
  mc('Arafat vakfesi hangi gün yapılır?', ['Arefe günü', 'Bayramın 3. günü', 'Cuma günü', 'Ramazan\'ın ilk günü'], 0, 'Arefe.'),
  mc('Hangisi haccın farzlarından değildir?', ['İhram', 'Arafat vakfesi', 'Ziyaret tavafı', 'Medine ziyareti'], 3, 'Medine ziyareti farz değildir.'),
  mc('Sa\'y hangi iki tepe arasında yapılır?', ['Safa – Merve', 'Arafat – Mina', 'Uhud – Sevr', 'Hira – Nur'], 0, 'Safa-Merve.'),
  dy('Hac, İslam\'ın beş şartından biridir.', True, 'İslam\'ın şartı.'),
  dy('Hac suresi 37. ayete göre Allah\'a kurbanın eti ve kanı ulaşır.', False, 'Takva ulaşır.'),
  ka('Hacca niyet edip belirli kıyafete bürünmeye ne denir?', ['ihram'], 'İhram.'),
  ka('Belirli günlerle sınırlı olmayan Kâbe ziyaretine ne denir?', ['umre'], 'Umre.')])

# ---------- Ünite 3: Ahlaki Davranışlar ----------
unite(D, 3, 'Ahlaki Davranışlar', 14, C(3, 4), [
 konu(1, 'Güzel ahlak ve kötü davranışlar', ['DKAB.7.3.1 Güzel ahlakın insan hayatındaki önemini açıklar', 'DKAB.7.3.2 Doğruluk, adalet, merhamet gibi güzel davranışları örneklendirir'], [
  ('Ahlak nedir?', "<p><b>Ahlak</b>; insanın iyi ve kötü davranışlarının bütünüdür. Hz. Muhammed: <i>\"Ben güzel ahlakı tamamlamak için gönderildim.\"</i> buyurmuştur.</p>" + tablo(['Güzel davranış', 'Zıddı'], ['Doğruluk', 'Yalan'], ['Adalet', 'Zulüm'], ['Tevazu (alçakgönüllülük)', 'Kibir'], ['Cömertlik', 'Cimrilik'], ['Merhamet', 'Acımasızlık'], ['Sabır', 'Öfke, aceleci olmak'])),
  ('Kaçınılması gereken davranışlar', tablo(['Davranış', 'Anlamı'], ['Gıybet', 'Bir kimsenin arkasından hoşlanmayacağı şekilde konuşmak'], ['Haset', 'Kıskançlık; başkasının nimetinin yok olmasını istemek'], ['İftira', 'Birine yapmadığı bir şeyi yüklemek'], ['Kibir', 'Kendini başkalarından üstün görmek'], ['Alay etmek', 'Başkalarını küçümseyip eğlenmek']) +
   "<p class='not'>\"Ey iman edenler! Bir topluluk diğerini alaya almasın…\" (Hucurât suresi, 11)</p>")],
  [ex('"Ben güzel ahlakı tamamlamak için gönderildim." hadisi neyi gösterir?', ['Peygamberliğin temel amaçlarından biri ahlak', 'Ahlakın İslam\'daki önemi'], 'İslam\'da ahlakın çok önemli olduğunu ve peygamberliğin amaçlarından biri olduğunu.'),
   ex('Arkadaşının yeni ayakkabısını kıskanıp onun ayakkabısının yırtılmasını isteyen bir kişi hangi kötü davranışı sergiliyor?', ['Başkasının nimetinin yok olmasını istemek', 'Haset'], 'Haset (kıskançlık).')],
  [mc('Kendini başkalarından üstün görmeye ne denir?', ['Tevazu', 'Kibir', 'Sabır', 'Adalet'], 1, 'Kibir.'),
   mc('Tevazunun anlamı nedir?', ['Alçakgönüllülük', 'Kıskançlık', 'Öfke', 'Cimrilik'], 0, 'Tevazu.'),
   mc('Birine yapmadığı bir şeyi yüklemek hangisidir?', ['Gıybet', 'İftira', 'Haset', 'İsraf'], 1, 'İftira.'),
   dy('Adaletin zıddı zulümdür.', True, 'Zulüm.'),
   dy('Hucurât suresi 11. ayette başkalarıyla alay etmek yasaklanmıştır.', True, 'Alay.'),
   ka('Birinin arkasından hoşlanmayacağı şekilde konuşmaya ne denir?', ['gıybet', 'giybet'], 'Gıybet.')]),
 konu(2, 'Toplumsal ilişkilerde ahlak', ['DKAB.7.3.3 Kardeşlik, yardımlaşma, sözünde durma gibi değerleri açıklar', 'DKAB.7.3.4 Kötü davranışlardan korunma yollarını açıklar'], [
  ('Toplumsal değerler', tablo(['Değer', 'Örnek'], ['Sözünde durmak', 'Verilen sözü yerine getirmek; "Münafığın alameti: söz verince durmamak" (Hadis)'], ['Emanete riayet', 'Bize bırakılanı korumak'], ['Kardeşlik', '"Müminler ancak kardeştir." (Hucurât, 10)'], ['Hoşgörü', 'Farklı düşünceye saygı'], ['Güler yüz', '"Kardeşini güler yüzle karşılaman sadakadır." (Hadis)'])),
  ('Kötü davranışlardan korunma', "<p>Kötü davranışlardan korunmak için öfke anında sakin kalmak, empati kurmak (kendini başkasının yerine koymak), iyi arkadaş seçmek, hatayı fark edince özür dilemek ve <b>tövbe</b> etmek önemlidir.</p><p>Peygamberimiz: <i>\"Güçlü kimse, öfkelendiğinde kendine hâkim olandır.\"</i></p>")],
  [ex('"Kardeşini güler yüzle karşılaman sadakadır." hadisinden ne anlıyoruz?', ['Sadaka yalnızca maddi değildir', 'Güler yüz de bir iyiliktir'], 'Sadakanın sadece para olmadığını; güler yüzün de bir iyilik ve sadaka olduğunu.'),
   ex('Peygamberimize göre gerçek güçlü kimdir?', ['Hadis: öfkelendiğinde kendine hâkim olan'], 'Öfkelendiğinde kendine hâkim olan kişi.')],
  [mc('"Müminler ancak kardeştir." ayeti hangi suredendir?', ['Hucurât', 'İhlas', 'Fatiha', 'Kevser'], 0, 'Hucurât 10.'),
   mc('Hangisi sözünde durmaya örnektir?', ['Randevuya zamanında gitmek', 'Ödünç kitabı geri vermemek', 'Yalan söylemek', 'Sırrı yaymak'], 0, 'Söz.'),
   mc('Kendini başkasının yerine koymaya ne denir?', ['Empati', 'Kibir', 'Haset', 'Gıybet'], 0, 'Empati.'),
   dy('Güler yüz bir sadaka olarak nitelenmiştir.', True, 'Hadis.'),
   dy('Öfkeye kapılıp kavga eden kişi Peygamberimize göre en güçlü kişidir.', False, 'Kendine hâkim olan güçlüdür.'),
   ka('Hatadan pişman olup Allah\'tan af dilemeye ne denir?', ['tövbe', 'tevbe'], 'Tövbe.')])],
 [ex('Sınıfta bir arkadaşı hata yapınca onunla alay etmeyip yardım eden bir öğrenci hangi ayetin öğüdüne uymuştur?', ['Alay etmeme: Hucurât 11', 'Kardeşlik: Hucurât 10'], 'Hucurât suresindeki alay etmeme (ve kardeşlik) öğüdüne.'),
  ex('Haset ile gıpta arasındaki fark nedir?', ['Haset: başkasının nimetinin yok olmasını istemek', 'Gıpta: o nimetin kendisinde de olmasını istemek, başkasına zarar dilemeden'], 'Haset başkasının nimetinin yok olmasını ister; gıpta ise kimseye zarar dilemeden aynısını kendisi için ister.')],
 [mc('Cömertliğin zıddı hangisidir?', ['Cimrilik', 'Tevazu', 'Sabır', 'Adalet'], 0, 'Cimrilik.'),
  mc('Hangisi güzel ahlak örneğidir?', ['Emanete sahip çıkmak', 'İftira atmak', 'Gıybet etmek', 'Alay etmek'], 0, 'Emanet.'),
  mc('Kıskançlık anlamındaki kavram hangisidir?', ['Haset', 'Tevazu', 'Merhamet', 'Hoşgörü'], 0, 'Haset.'),
  mc('Farklı düşüncelere saygı duymaya ne denir?', ['Hoşgörü', 'Kibir', 'Öfke', 'Haset'], 0, 'Hoşgörü.'),
  mc('"Söz verince durmamak" hangi kişinin alametlerinden sayılmıştır?', ['Münafık', 'Mümin', 'Sabırlı', 'Cömert'], 0, 'Münafık.'),
  mc('Hangisi kötü davranışlardan korunma yolu değildir?', ['Empati kurmak', 'Özür dilemek', 'Öfkeyle hareket etmek', 'İyi arkadaş seçmek'], 2, 'Öfke.'),
  dy('Ahlak, insanın iyi ve kötü davranışlarının bütünüdür.', True, 'Tanım.'),
  dy('Gıybet, kişinin yüzüne karşı söylenen övgüdür.', False, 'Arkasından konuşmaktır.'),
  ka('Alçakgönüllülük anlamına gelen kavram nedir?', ['tevazu', 'tevazû'], 'Tevazu.'),
  ka('Haksızlık ve adaletsizlik anlamına gelen kavram nedir?', ['zulüm', 'zulum'], 'Zulüm.')])

# ---------- Ünite 4: Allah'ın Kulu ve Elçisi Hz. Muhammed ----------
unite(D, 4, 'Allah\'ın Kulu ve Elçisi: Hz. Muhammed', 15, C(4, 4), [
 konu(1, 'Hz. Muhammed\'in insani yönü ve peygamberlik görevleri', ['DKAB.7.4.1 Hz. Muhammed\'in bir insan ve Allah\'ın kulu olduğunu açıklar', 'DKAB.7.4.2 Peygamberlik görevlerini açıklar'], [
  ('Allah\'ın kulu', "<p>Hz. Muhammed de diğer insanlar gibi yemek yer, uyur, hastalanır, sevinir ve üzülürdü. Kur'an'da: <i>\"De ki: Ben de sizin gibi bir insanım; ancak bana vahyolunuyor.\"</i> (Kehf, 110) buyrulur. Peygamberimiz kendisinin aşırı övülmesini istemezdi; <b>Allah'ın kulu ve elçisi</b> olarak anılmayı tercih ederdi.</p>"),
  ('Peygamberlik görevleri', tablo(['Görev', 'Açıklama'], ['Tebliğ', 'Vahyi insanlara eksiksiz ulaştırmak'], ['Tebyin', 'Kur\'an\'ı açıklamak, yorumlamak (Kur\'an\'da namazın emredilmesi, kılınışını Peygamberimizin göstermesi)'], ['Teşri', 'Dinî konularda hüküm koymak (Allah\'ın izniyle)'], ['Örneklik (üsve-i hasene)', 'Davranışlarıyla en güzel örnek olmak'])) ],
  [ex('Namazın Kur\'an\'da emredilip kılınışının Peygamberimiz tarafından gösterilmesi hangi görevine örnektir?', ['Kur\'an\'daki emri açıkladı, uyguladı', 'Tebyin (açıklama)'], 'Tebyin.'),
   ex('Kehf suresi 110. ayetten Hz. Muhammed\'le ilgili hangi sonuç çıkar?', ['"Ben de sizin gibi bir insanım"', 'Ancak vahiy alır'], 'Onun bir insan olduğu, ancak Allah\'tan vahiy aldığı.')],
  [mc('Vahyi insanlara eksiksiz ulaştırma görevi hangisidir?', ['Tebliğ', 'Tebyin', 'Teşri', 'Tefekkür'], 0, 'Tebliğ.'),
   mc('"En güzel örnek" anlamındaki kavram hangisidir?', ['Üsve-i hasene', 'Esmaü\'l-hüsna', 'Hulefa-i Raşidin', 'Ehl-i beyt'], 0, 'Üsve-i hasene.'),
   mc('Peygamberimizin dinî konularda hüküm koyma görevine ne denir?', ['Teşri', 'Tebliğ', 'Tebyin', 'Tevhid'], 0, 'Teşri.'),
   dy('Hz. Muhammed de hastalanır, üzülür ve sevinirdi.', True, 'İnsani yön.'),
   dy('Peygamberimiz kendisinin aşırı övülmesinden hoşlanırdı.', False, 'Hoşlanmazdı.'),
   ka('Kur\'an\'ı açıklama ve yorumlama görevine ne denir?', ['tebyin'], 'Tebyin.')]),
 konu(2, 'Hz. Muhammed\'in örnek ahlakı', ['DKAB.7.4.3 Hz. Muhammed\'in örnek ahlakını olaylarla açıklar', 'DKAB.7.4.4 Peygamberimizin insanlara ve tüm canlılara merhametini açıklar'], [
  ('Örnek ahlak', tablo(['Özellik', 'Olay'], ['Tevazu', 'Ashabıyla birlikte oturur, kendisi için ayağa kalkılmasını istemezdi'], ['Adalet', '"Kızım Fatıma bile hırsızlık yapsa cezasını verirdim" diyerek adalette ayrım gözetmedi'], ['Affedicilik', 'Mekke\'nin fethinde kendisine eziyet edenleri affetti'], ['İstişare', 'Hendek Savaşı\'nda Selman-ı Farisi\'nin hendek kazma önerisini kabul etti'])),
  ('Merhamet', "<p>Peygamberimiz çocuklara, yaşlılara, yetimlere ve hayvanlara merhametliydi. Bir kediyi uyandırmamak için üzerinde uyuduğu elbisesinin eteğini kestiği rivayet edilir. Susuz bir köpeğe su veren kişinin bağışlandığını bildirmiştir.</p><p class='not'>\"Biz seni ancak âlemlere rahmet olarak gönderdik.\" (Enbiyâ suresi, 107)</p>")],
  [ex('Mekke\'nin fethinde Peygamberimizin Mekkelilere tavrı hangi ahlaki özelliğini gösterir?', ['Yıllarca eziyet edenler vardı', 'Hepsini affetti'], 'Affediciliğini.'),
   ex('Hendek Savaşı\'nda Selman-ı Farisi\'nin önerisini kabul etmesi hangi özelliğini gösterir?', ['Danışarak karar verdi'], 'İstişareye önem vermesini.')],
  [mc('"Âlemlere rahmet" ifadesi hangi surede geçer?', ['Enbiyâ', 'İhlas', 'Nas', 'Kevser'], 0, 'Enbiyâ 107.'),
   mc('Hendek kazma önerisini yapan sahabi kimdir?', ['Selman-ı Farisi', 'Bilal-i Habeşi', 'Hz. Ömer', 'Hz. Hamza'], 0, 'Selman-ı Farisi.'),
   mc('"Kızım Fatıma bile hırsızlık yapsa…" sözü hangi değeri vurgular?', ['Adalet', 'Cömertlik', 'Tevazu', 'Sabır'], 0, 'Adalet.'),
   dy('Peygamberimiz hayvanlara karşı da merhametliydi.', True, 'Merhamet.'),
   dy('Peygamberimiz Mekke\'nin fethinde düşmanlarından intikam aldı.', False, 'Affetti.'),
   ka('Peygamberimizin örnek ahlakı için kullanılan "en güzel örnek" ifadesinin Arapça karşılığı nedir? (üsve-i ...)', ['hasene', 'üsve-i hasene', 'usve-i hasene'], 'Üsve-i hasene.')])],
 [ex('Peygamberimizin namazı nasıl kıldığını göstermesi ile "Benim namaz kıldığımı gördüğünüz gibi namaz kılın." sözü arasındaki ilişki nedir?', ['Kur\'an namazı emreder ama kılınışı ayrıntılı anlatmaz', 'Peygamberimiz uygulayarak açıklamıştır (tebyin) ve örnek olmuştur'], 'Peygamberimiz Kur\'an\'daki namaz emrini uygulamasıyla açıklamış (tebyin) ve örnek olmuştur.'),
  ex('Peygamberimizin hayvanlara merhametine bir örnek veriniz.', ['Kedi ve elbise rivayeti', 'Susuz köpeğe su veren kişinin bağışlanması'], 'Susuz köpeğe su veren kişinin bağışlandığını bildirmesi (veya kedi rivayeti).')],
 [mc('Hangisi Peygamberimizin görevlerinden değildir?', ['Tebliğ', 'Tebyin', 'Teşri', 'Ticaret'], 3, 'Ticaret görev değildir.'),
  mc('"Ben de sizin gibi bir insanım" ifadesi hangi surededir?', ['Kehf', 'Fatiha', 'Yasin', 'Mülk'], 0, 'Kehf 110.'),
  mc('Peygamberimiz ashabıyla birlikte otururken onlardan ayırt edilmezdi. Bu durum hangi özelliğini gösterir?', ['Tevazu', 'Kibir', 'Öfke', 'Cimrilik'], 0, 'Tevazu.'),
  mc('Mekke\'nin fethi hangi yıl gerçekleşti?', ['622', '624', '630', '632'], 2, '630.'),
  mc('"Örnek davranışlarıyla model olma" hangi görevi ifade eder?', ['Örneklik', 'Teşri', 'Tebliğ', 'Hicret'], 0, 'Örneklik.'),
  mc('Peygamberimizin merhameti kimleri kapsar?', ['Yalnız Müslümanları', 'Yalnız akrabalarını', 'Tüm insanları ve canlıları', 'Yalnız çocukları'], 2, 'Âlemlere rahmet.'),
  dy('Tebliğ, vahyi insanlara ulaştırma görevidir.', True, 'Tebliğ.'),
  dy('Peygamberimiz hiçbir zaman ashabına danışmazdı.', False, 'İstişare ederdi.'),
  ka('Peygamberimizin vahyi insanlara ulaştırma görevine ne denir?', ['tebliğ', 'teblig'], 'Tebliğ.'),
  ka('Danışarak karar vermeye ne denir?', ['istişare'], 'İstişare.')])

# ---------- Ünite 5: İslam Düşüncesinde Yorumlar ----------
unite(D, 5, 'İslam Düşüncesinde Yorumlar', 15, C(5, 4), [
 konu(1, 'Din anlayışındaki farklılıklar ve sebepleri', ['DKAB.7.5.1 İslam düşüncesinde yorum farklılıklarının sebeplerini açıklar', 'DKAB.7.5.2 Yorum farklılıklarını bir zenginlik olarak değerlendirir'], [
  ('Din ve din anlayışı', "<p><b>Din</b>, Allah'ın gönderdiği ilahi kurallardır; değişmez. <b>Din anlayışı</b> ise insanların dini anlama ve yorumlama biçimidir; farklılık gösterebilir.</p>" + tablo(['Farklılığın sebebi', 'Açıklama'], ['Kur\'an ayetlerinin farklı anlaşılması', 'Bazı kelimelerin birden çok anlamı olması'], ['Hadislere ulaşma farklılığı', 'Bazı âlimlere ulaşan hadislerin diğerlerine ulaşmaması'], ['Bölge ve kültür farkı', 'Farklı coğrafya ve geleneklerin etkisi'], ['İnsanın anlama kapasitesi', 'Bilgi, yetenek ve bakış açısı farkları'])),
  ('Yorum farklılıkları zenginliktir', "<p>Temel inanç ve ibadetlerde (Allah'ın birliği, namaz, oruç, hac, zekât) farklılık yoktur; farklılıklar <b>ayrıntılarda</b>dır. Bu farklılıklar bir <b>zenginlik</b> ve <b>kolaylık</b> olarak görülmüştür. Önemli olan farklılıkların ayrılığa değil, <b>hoşgörü ve kardeşliğe</b> dönüşmesidir.</p><p class='not'>\"Hep birlikte Allah'ın ipine sımsıkı sarılın; parçalanıp bölünmeyin.\" (Âl-i İmrân, 103)</p>")],
  [ex('"Din" ile "din anlayışı" arasındaki fark nedir?', ['Din: ilahi, değişmez', 'Din anlayışı: insanların yorumu, farklılaşabilir'], 'Din Allah\'ın gönderdiği değişmez kurallardır; din anlayışı insanların bu kuralları yorumlama biçimidir.'),
   ex('Âl-i İmrân 103. ayet yorum farklılıklarına bakışta neyi öğütler?', ['Allah\'ın ipine sarılmak', 'Bölünmemek, birlik içinde olmak'], 'Farklılıklara rağmen birlik içinde olmayı ve bölünmemeyi.')],
  [mc('Hangisi yorum farklılıklarının sebeplerinden değildir?', ['Kelimelerin farklı anlamları', 'Bölge ve kültür farkı', 'Allah\'ın birliğinde şüphe', 'Hadislere ulaşma farkı'], 2, 'Temel inançta farklılık yoktur.'),
   mc('Yorum farklılıkları en çok hangi alanda görülür?', ['Ayrıntılarda', 'Allah\'ın birliğinde', 'Namazın farz oluşunda', 'Peygamberin kim olduğunda'], 0, 'Ayrıntılar.'),
   mc('Yorum farklılıklarına nasıl bakılmalıdır?', ['Zenginlik ve hoşgörüyle', 'Düşmanlıkla', 'Küçümseyerek', 'Yok sayarak'], 0, 'Zenginlik.'),
   dy('Din anlayışı farklılık gösterebilir.', True, 'Yorum.'),
   dy('Namazın farz oluşu konusunda mezhepler arasında görüş ayrılığı vardır.', False, 'Temel ibadetlerde ayrılık yoktur.'),
   ka('Farklı düşüncelere saygıyla yaklaşmaya ne denir?', ['hoşgörü', 'hosgoru'], 'Hoşgörü.')]),
 konu(2, 'İtikadi, fıkhi mezhepler ve tasavvufi yorumlar', ['DKAB.7.5.3 İtikadi ve fıkhi mezhepleri tanır', 'DKAB.7.5.4 Tasavvufi yorumları ve Anadolu\'daki temsilcilerini tanır'], [
  ('Mezhepler', tablo(['Tür', 'Konusu', 'Örnekler'], ['İtikadi (inançla ilgili)', 'İnanç esaslarının yorumu', 'Maturidilik (İmam Maturidi), Eş\'arilik (İmam Eş\'ari)'], ['Fıkhi (ibadet ve uygulamayla ilgili)', 'İbadet ve günlük hayatla ilgili hükümler', 'Hanefilik (İmam-ı Azam Ebû Hanife), Şafiilik (İmam Şafii), Malikilik (İmam Malik), Hanbelilik (Ahmed b. Hanbel), Caferilik (Cafer es-Sadık)']) +
   "<p>Türkiye'de Müslümanların çoğunluğu itikatta <b>Maturidi</b>, fıkıhta <b>Hanefi</b>'dir; Doğu ve Güneydoğu Anadolu'da Şafii mezhebi de yaygındır.</p>"),
  ('Tasavvufi yorumlar', "<p><b>Tasavvuf</b>, İslam'ın manevi ve ahlaki boyutunu öne çıkaran yorumdur. Sevgi, hoşgörü ve güzel ahlakı esas alır. Tasavvufi yoldaki gruplara <b>tarikat</b> denir.</p>" + tablo(['Temsilci', 'Bilgi'], ['Ahmed Yesevi', 'Yesevilik; "Divan-ı Hikmet"'], ['Mevlana Celaleddin-i Rumi', 'Mevlevilik; "Mesnevi"'], ['Hacı Bektaş-ı Veli', 'Bektaşilik; "Makâlât"'], ['Yunus Emre', 'İlahileri ve sevgi dolu şiirleri'], ['Alevilik', 'Hz. Ali sevgisi ve Ehl-i beyt muhabbeti; cem, semah, musahiplik']))],
  [ex('Hanefi mezhebinin kurucusu kimdir ve bu mezhep hangi türdendir?', ['İmam-ı Azam Ebû Hanife', 'İbadet ve uygulama → fıkhi mezhep'], 'Ebû Hanife; fıkhi mezheptir.'),
   ex('Mevlana\'nın ünlü eseri hangisidir?', ['Mevlana: Mevlevilik', 'Eseri: Mesnevi'], 'Mesnevi')],
  [mc('Hangisi itikadi mezheptir?', ['Hanefilik', 'Maturidilik', 'Şafiilik', 'Malikilik'], 1, 'Maturidilik.'),
   mc('"Divan-ı Hikmet" kimin eseridir?', ['Ahmed Yesevi', 'Mevlana', 'Yunus Emre', 'Hacı Bektaş-ı Veli'], 0, 'Ahmed Yesevi.'),
   mc('Türkiye\'de çoğunluğun fıkıhta bağlı olduğu mezhep hangisidir?', ['Hanefi', 'Maliki', 'Hanbeli', 'Caferi'], 0, 'Hanefi.'),
   dy('Tasavvuf İslam\'ın manevi ve ahlaki boyutunu öne çıkarır.', True, 'Tasavvuf.'),
   dy('Fıkhi mezhepler yalnızca inanç esaslarıyla ilgilenir.', False, 'İbadet ve uygulamayla ilgilenir.'),
   ka('Hacı Bektaş-ı Veli\'nin eserinin adı nedir?', ['makâlât', 'makalat'], 'Makâlât.')])],
 [ex('Bir Hanefi ile bir Şafii aynı camide yan yana namaz kılabilir mi? Gerekçesini yazınız.', ['Temel ibadette (namaz) birlik var', 'Ayrıntılardaki farklar birliğe engel değil'], 'Evet; temel ibadetlerde birlik vardır, farklılıklar ayrıntılardadır ve zenginlik kabul edilir.'),
  ex('Yunus Emre\'nin "Yaratılanı severiz Yaratandan ötürü" sözü tasavvufun hangi yönünü yansıtır?', ['Tasavvuf sevgi ve hoşgörüyü esas alır'], 'Sevgi ve hoşgörü yönünü.')],
 [mc('Eş\'ariliğin kurucusu kimdir?', ['İmam Eş\'ari', 'İmam Maturidi', 'Ebû Hanife', 'İmam Malik'], 0, 'Eş\'ari.'),
  mc('Tasavvufi yoldaki gruplara ne denir?', ['Tarikat', 'Mezhep', 'Medrese', 'Vakıf'], 0, 'Tarikat.'),
  mc('Cem, semah ve musahiplik hangi yorumla ilişkilidir?', ['Alevilik', 'Hanbelilik', 'Malikilik', 'Eş\'arilik'], 0, 'Alevilik.'),
  mc('Hangisi fıkhi mezhep değildir?', ['Hanefilik', 'Şafiilik', 'Maturidilik', 'Hanbelilik'], 2, 'Maturidilik itikadi.'),
  mc('"Mesnevi" hangi tarikat geleneğiyle ilişkilidir?', ['Mevlevilik', 'Bektaşilik', 'Yesevilik', 'Nakşibendilik'], 0, 'Mevlevilik.'),
  mc('Yorum farklılıkları hangi sonuca yol açmamalıdır?', ['Ayrılık ve düşmanlık', 'Zenginlik', 'Kolaylık', 'Hoşgörü'], 0, 'Ayrılık.'),
  dy('Mezhepler dinin kendisi değil, dinin yorumlarıdır.', True, 'Yorum.'),
  dy('Ahmed Yesevi\'nin eseri Mesnevi\'dir.', False, 'Divan-ı Hikmet.'),
  ka('İmam-ı Azam olarak bilinen fıkıh âliminin adı nedir?', ['ebû hanife', 'ebu hanife', 'ebuhanife', 'imam-ı azam ebu hanife'], 'Ebû Hanife.'),
  ka('Türkiye\'de çoğunluğun itikatta bağlı olduğu mezhep hangisidir?', ['maturidilik', 'maturidi', 'mâtürîdîlik', 'maturidiyye'], 'Maturidilik.')])
