"""ESKİ: Ünite yapısı artık tools/yaz_din_maarif.py ile Maarif programına göre düzenlenir; bu dosyayı yeniden çalıştırmayın.
5. sınıf Din Kültürü ve Ahlak Bilgisi ünite kaynaklarını üretir: icerik/g5-din/uN.json
5-7. sınıflar için resmî taslak plan bulunamadığından 2018 öğretim programının ünite yapısı kullanılmıştır.
DKAB.5.x.y kodları uygulamanın kendi sıra numaralarıdır."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, kn, ex, konu, unite
D = 'g5-din'
def C(u, n): return [f'DKAB.5.{u}.{i}' for i in range(1, n + 1)]

# ---------- Ünite 1: Allah İnancı ----------
unite(D, 1, 'Allah İnancı', 14, C(1, 4), [
 konu(1, 'Evrendeki düzen ve Allah\'ın varlığı', ['DKAB.5.1.1 Evrendeki düzen ile Allah\'ın varlığı ve birliği arasında ilişki kurar', 'DKAB.5.1.2 Allah\'ın her şeyi yaratan olduğunu fark eder'], [
  ('Evrendeki düzen', "<p>Güneş her gün doğudan doğar, mevsimler sırayla gelir, gece ile gündüz birbirini izler. Evrendeki bu <b>düzen ve uyum</b>, her şeyin bir ölçüye göre yaratıldığını gösterir.</p>" + tablo(['Düzen örneği', 'Ne gösterir?'], ['Dünya\'nın Güneş çevresinde dönmesi', 'Mevsimlerin oluşması'], ['Bitkilerin fotosentez yapması', 'Canlıların oksijen ve besin bulması'], ['İnsan vücudundaki sistemler', 'Her organın bir görevi olması']) +
   "<p>İslam'a göre bu düzeni kuran ve koruyan <b>Allah</b>'tır. Kur'an'da insanlar evrene bakıp düşünmeye davet edilir.</p>"),
  ('Allah\'ın birliği (tevhid)', "<p>Allah'ın bir ve tek olduğuna inanmaya <b>tevhid</b> denir. Allah'ın eşi, benzeri, ortağı yoktur. Bu inanç <b>İhlas suresinde</b> şöyle anlatılır:</p><p class='not'>\"De ki: O Allah birdir. Allah her şeyden müstağnidir, her şey O'na muhtaçtır. O doğurmamış ve doğmamıştır. Hiçbir şey O'na denk değildir.\" (İhlas suresi, 1-4)</p><p>Allah'a ortak koşmaya <b>şirk</b> denir; İslam'da en büyük günahtır.</p>")],
  [ex('Mevsimlerin düzenli olarak birbirini izlemesi neyi gösterir?', ['Mevsimler belli bir sırayla gelir', 'Bu düzen rastgele değildir', 'İslam\'a göre düzenin yaratıcısı Allah\'tır'], 'Evrende bir düzen olduğunu ve bu düzenin bir yaratıcısı bulunduğunu gösterir.'),
   ex('İhlas suresi hangi inanç esasını anlatır?', ['"O Allah birdir" ifadesi', 'Allah\'ın tekliği → tevhid'], 'Allah\'ın birliğini (tevhid).')],
  [mc('Allah\'ın bir ve tek olduğuna inanmaya ne denir?', ['Şirk', 'Tevhid', 'İbadet', 'Ahlak'], 1, 'Tevhid.'),
   mc('Allah\'a ortak koşmaya ne ad verilir?', ['Şirk', 'Tevhid', 'Hamd', 'Şükür'], 0, 'Şirk.'),
   mc('Hangisi evrendeki düzene örnek değildir?', ['Gece ile gündüzün oluşması', 'Mevsimlerin sırayla gelmesi', 'Bir öğrencinin ödevini unutması', 'Ay\'ın Dünya çevresinde dönmesi'], 2, 'Bireysel bir unutkanlık düzen örneği değildir.'),
   dy('İhlas suresi Allah\'ın birliğini anlatır.', True, 'Tevhid.'),
   dy('İslam\'a göre evrendeki düzen tesadüfen oluşmuştur.', False, 'Allah tarafından yaratılmıştır.'),
   ka('Allah\'ın birliğini anlatan, dört ayetlik sure hangisidir?', ['ihlas', 'ihlas suresi', 'ihlâs'], 'İhlas suresi.')]),
 konu(2, 'Allah\'ın isim ve sıfatları, Allah sevgisi', ['DKAB.5.1.3 Allah\'ın bazı isim ve sıfatlarını açıklar', 'DKAB.5.1.4 Allah\'ın sevgisini ve merhametini örneklerle açıklar'], [
  ('Esmaü\'l-Hüsna', "<p>Allah'ın güzel isimlerine <b>Esmaü'l-Hüsna</b> denir.</p>" + tablo(['İsim', 'Anlamı'], ['Rahman', 'Dünyada bütün varlıklara merhamet eden'], ['Rahîm', 'Ahirette müminlere merhamet eden'], ['Halık', 'Yaratan'], ['Rezzak', 'Rızık veren'], ['Alîm', 'Her şeyi bilen'], ['Basîr', 'Her şeyi gören'], ['Semî', 'Her şeyi işiten'], ['Vedûd', 'Çok seven, sevilmeye layık olan'])),
  ('Allah\'ın sevgisi ve merhameti', "<p>Allah'ın bize verdiği nimetler (sağlık, aile, yiyecekler, doğa) O'nun sevgi ve merhametinin işaretleridir. Müslümanlar her işe <b>besmele</b> ile başlar: <i>\"Bismillâhirrahmânirrahîm\"</i> (Rahman ve Rahîm olan Allah'ın adıyla).</p><p>Nimetlere karşı teşekkür etmeye <b>şükür</b> denir. Şükür; sözle (Elhamdülillah), davranışla (nimeti israf etmemek) ve ibadetle yapılır.</p>")],
  [ex('Besmeledeki "Rahman" ve "Rahîm" isimlerinin anlamlarını yazınız.', ['Rahman: dünyada bütün canlılara merhamet eden', 'Rahîm: ahirette müminlere merhamet eden'], 'Rahman: dünyada her varlığa; Rahîm: ahirette müminlere merhamet eden.'),
   ex('Ekmeği israf etmemek hangi kavramla ilgilidir?', ['Nimetin kıymetini bilmek', 'Davranışla teşekkür'], 'Şükür (davranışla şükür).')],
  [mc('"Rezzak" isminin anlamı nedir?', ['Yaratan', 'Rızık veren', 'Gören', 'İşiten'], 1, 'Rızık veren.'),
   mc('Allah\'ın güzel isimlerine ne denir?', ['Esmaü\'l-Hüsna', 'Hadis', 'Sünnet', 'Besmele'], 0, 'Esmaü\'l-Hüsna.'),
   mc('"Her şeyi bilen" anlamındaki isim hangisidir?', ['Basîr', 'Alîm', 'Halık', 'Semî'], 1, 'Alîm.'),
   dy('Besmele "Rahman ve Rahîm olan Allah\'ın adıyla" demektir.', True, 'Besmele.'),
   dy('Şükür yalnızca sözle yapılır.', False, 'Davranış ve ibadetle de yapılır.'),
   ka('"Elhamdülillah" diyerek nimetlere teşekkür etmeye ne denir?', ['şükür', 'sukur'], 'Şükür.')])],
 [ex('"Hiçbir şey O\'na denk değildir." ayeti ile "Halık" ismi arasında nasıl bir ilişki kurulabilir?', ['Allah her şeyin yaratıcısıdır (Halık)', 'Yaratılanlar yaratıcıya denk olamaz', 'Bu, tevhid inancını destekler'], 'Her şeyi yaratan Allah\'tır; yaratılmış hiçbir şey O\'na denk olamaz.'),
  ex('Bir öğrenci her sabah kahvaltıdan önce besmele çekiyor, sonra "Elhamdülillah" diyor. Bu davranışlar neyi gösterir?', ['Besmele: işe Allah\'ın adıyla başlamak', 'Elhamdülillah: şükür'], 'Allah\'ı anarak işe başlamayı ve nimete şükretmeyi.')],
 [mc('"Her şeyi gören" anlamındaki isim hangisidir?', ['Basîr', 'Semî', 'Alîm', 'Vedûd'], 0, 'Basîr.'),
  mc('Tevhid inancının karşıtı hangisidir?', ['Şirk', 'Şükür', 'Merhamet', 'Sabır'], 0, 'Şirk.'),
  mc('Hangisi davranışla şükre örnektir?', ['Suyu boşa akıtmamak', 'Yemeği israf etmek', 'Kitabı yırtmak', 'Işıkları açık bırakmak'], 0, 'Nimeti korumak.'),
  mc('"Vedûd" isminin anlamı hangisidir?', ['Çok seven', 'Rızık veren', 'Yaratan', 'Bilen'], 0, 'Vedûd.'),
  mc('İhlas suresine göre hangisi yanlıştır?', ['Allah birdir.', 'Allah doğurmamıştır.', 'Allah\'ın bir benzeri vardır.', 'Her şey O\'na muhtaçtır.'], 2, 'Hiçbir şey O\'na denk değildir.'),
  mc('Kur\'an insanları evrene bakarak ne yapmaya davet eder?', ['Düşünmeye', 'Unutmaya', 'Korkmaya', 'Uyumaya'], 0, 'Tefekkür.'),
  dy('"Halık" yaratan demektir.', True, 'Halık.'),
  dy('Rahîm ismi, Allah\'ın ahirette müminlere merhamet etmesini ifade eder.', True, 'Rahîm.'),
  ka('Allah\'ın her şeyi işittiğini bildiren isim nedir?', ['semi', 'semî', 'es-semi'], 'Semî.'),
  ka('Allah\'ın her şeyi yarattığını bildiren isim nedir?', ['halik', 'halık', 'hâlık', 'el-halik'], 'Halık.')])

# ---------- Ünite 2: Ramazan ve Oruç ----------
unite(D, 2, 'Ramazan ve Oruç', 14, C(2, 4), [
 konu(1, 'Oruç ibadeti', ['DKAB.5.2.1 Orucun anlamını, farz oluşunu ve hikmetlerini açıklar', 'DKAB.5.2.2 Orucu bozan ve bozmayan durumları ayırt eder'], [
  ('Oruç nedir?', "<p><b>Oruç</b>; imsak vaktinden iftar vaktine kadar yemeden, içmeden ve orucu bozan şeylerden uzak durmaktır. Ramazan orucu, İslam'ın beş şartından biridir ve <b>farz</b>dır.</p>" + tablo(['Kavram', 'Anlamı'], ['Sahur', 'İmsaktan önce yenen yemek'], ['İmsak', 'Orucun başladığı vakit (tan yeri ağarması)'], ['İftar', 'Güneş batınca orucun açılması'], ['Fidye', 'Oruç tutamayacak durumdaki yaşlı/hastanın bir yoksulu doyurması'], ['Kaza', 'Tutulamayan orucun sonra tutulması'])),
  ('Orucun hikmetleri', "<p>Oruç; <b>sabrı ve iradeyi</b> güçlendirir, açların hâlini anlamayı sağlar, <b>yardımlaşmayı</b> artırır, nimetlerin değerini hatırlatır ve sağlığa katkı sunar.</p><p class='not'>Hasta, yolcu, hamile kişiler oruç tutmayabilir; tutamadıkları günleri daha sonra <b>kaza</b> ederler. Unutarak yiyip içmek orucu bozmaz.</p>")],
  [ex('Oruçlu biri unutarak su içerse orucu bozulur mu?', ['Unutarak yiyip içmek orucu bozmaz', 'Hatırlayınca hemen bırakır ve oruca devam eder'], 'Hayır, bozulmaz; hatırlayınca bırakıp oruca devam eder.'),
   ex('Hastalığı nedeniyle Ramazan\'da 3 gün oruç tutamayan biri ne yapmalıdır?', ['Hasta oruç tutmayabilir', 'İyileşince 3 günü kaza eder'], 'İyileşince 3 günü kaza etmelidir.')],
  [mc('İmsaktan önce yenen yemeğe ne denir?', ['İftar', 'Sahur', 'Fidye', 'Kaza'], 1, 'Sahur.'),
   mc('Orucun açıldığı vakte ne ad verilir?', ['İmsak', 'İftar', 'Teravih', 'Kadir'], 1, 'İftar.'),
   mc('Hangisi orucun hikmetlerinden biri değildir?', ['Sabrı artırmak', 'Açların hâlini anlamak', 'İsrafı artırmak', 'İradeyi güçlendirmek'], 2, 'Oruç israfı azaltır.'),
   dy('Ramazan orucu farzdır.', True, 'Farz.'),
   dy('Unutarak yemek yemek orucu bozar.', False, 'Bozmaz.'),
   ka('Tutulamayan orucun sonradan tutulmasına ne denir?', ['kaza'], 'Kaza.')]),
 konu(2, 'Ramazan ayı ve bayram', ['DKAB.5.2.3 Ramazan ayının önemini ve Kadir Gecesi\'ni açıklar', 'DKAB.5.2.4 Fıtır sadakası ve Ramazan Bayramı\'nın anlamını kavrar'], [
  ('Ramazan ayı', "<p>Ramazan, <b>Kur'an-ı Kerim'in indirilmeye başlandığı</b> aydır. Bu ayda <b>teravih namazı</b> kılınır, <b>mukabele</b> okunur (Kur'an'ın baştan sona okunup takip edilmesi).</p><p><b>Kadir Gecesi</b>: Kur'an'ın indirilmeye başlandığı gecedir. Kadir suresinde \"bin aydan daha hayırlı\" olduğu bildirilir.</p>"),
  ('Fıtır sadakası ve bayram', tablo(['Kavram', 'Açıklama'], ['Fıtır sadakası (fitre)', 'Ramazan Bayramı namazından önce ihtiyaç sahiplerine verilen sadaka'], ['Ramazan Bayramı', 'Oruç ibadetinin tamamlanmasının sevinciyle kutlanan bayram; 3 gün sürer'], ['Bayramlaşma', 'Büyükleri ziyaret, küslerin barışması, çocukların sevindirilmesi'])) ],
  [ex('Kadir Gecesi neden önemlidir?', ['Kur\'an bu gecede indirilmeye başlanmıştır', 'Kadir suresine göre bin aydan hayırlıdır'], 'Kur\'an\'ın indirilmeye başlandığı ve bin aydan hayırlı olan gece olduğu için.'),
   ex('Fitre ne zaman verilmelidir?', ['Ramazan içinde', 'En geç bayram namazından önce'], 'Ramazan Bayramı namazından önce.')],
  [mc('Kur\'an\'ın indirilmeye başlandığı gece hangisidir?', ['Kandil', 'Kadir Gecesi', 'Arefe', 'Miraç'], 1, 'Kadir.'),
   mc('Ramazan\'da yatsıdan sonra kılınan namaz hangisidir?', ['Teravih', 'Bayram', 'Cuma', 'Cenaze'], 0, 'Teravih.'),
   mc('Kur\'an\'ın baştan sona okunup dinleyenlerce takip edilmesine ne denir?', ['Mukabele', 'Hatim duası', 'Ezan', 'Kamet'], 0, 'Mukabele.'),
   dy('Ramazan Bayramı\'nda küslerin barışması tavsiye edilir.', True, 'Bayramlaşma.'),
   dy('Fıtır sadakası bayram namazından sonra verilmelidir.', False, 'Önce verilir.'),
   ka('Ramazan Bayramı\'ndan önce verilen sadakanın kısa adı nedir?', ['fitre', 'fıtır sadakası', 'fitır sadakası'], 'Fitre.')])],
 [ex('Elif, Ramazan\'da komşusundaki yaşlı teyzeye iftarlık götürüyor ve bayramda büyüklerinin elini öpüyor. Bu davranışlar Ramazan\'ın hangi yönlerini gösterir?', ['İftarlık götürmek: yardımlaşma ve paylaşma', 'El öpmek: bayramlaşma, büyüklere saygı'], 'Yardımlaşma-paylaşma ve bayramlaşma (saygı, sevgi).'),
  ex('İmsak 04.30, iftar 19.45 ise oruç süresi ne kadardır?', ['19.45 − 04.30', '15 saat 15 dakika'], '15 saat 15 dakika')],
 [mc('Orucun başladığı vakit hangisidir?', ['İmsak', 'İftar', 'Öğle', 'Akşam'], 0, 'İmsak.'),
  mc('Hangisi orucu bozar?', ['Unutarak su içmek', 'Bilerek yemek yemek', 'Diş fırçalarken su yutmadan ağzı çalkalamak', 'Kitap okumak'], 1, 'Bilerek yemek.'),
  mc('Ramazan Bayramı kaç gündür?', ['1', '2', '3', '4'], 2, '3 gün.'),
  mc('Kadir suresine göre Kadir Gecesi kaç aydan hayırlıdır?', ['Yüz', 'Bin', 'On', 'Elli'], 1, 'Bin ay.'),
  mc('Oruç tutamayacak kadar yaşlı biri ne yapar?', ['Fidye verir', 'Hiçbir şey yapmaz', 'Kurban keser', 'Hacca gider'], 0, 'Fidye.'),
  mc('Oruç hangi duygu ve özelliği özellikle geliştirir?', ['Sabır', 'Kıskançlık', 'Bencillik', 'Öfke'], 0, 'Sabır.'),
  dy('Ramazan ayı Kur\'an\'ın indirilmeye başlandığı aydır.', True, 'Ramazan.'),
  dy('Yolcular Ramazan\'da oruç tutmazsa kaza etmez.', False, 'Kaza eder.'),
  ka('Oruç İslam\'ın kaç şartından biridir? (rakamla)', ['5', 'beş'], '5.'),
  ka('Güneş batınca orucun açılmasına ne denir?', ['iftar'], 'İftar.')])

# ---------- Ünite 3: Adap ve Nezaket ----------
unite(D, 3, 'Adap ve Nezaket', 14, C(3, 4), [
 konu(1, 'Selamlaşma, konuşma ve yeme-içme adabı', ['DKAB.5.3.1 Selamlaşma ve konuşma adabına uygun davranır', 'DKAB.5.3.2 Yeme-içme adabını açıklar'], [
  ('Selamlaşma ve konuşma adabı', "<p><b>Adap</b>, bir işi yaparken uyulması gereken güzel davranış kurallarıdır; <b>nezaket</b> ise incelik ve kibarlıktır.</p>" + tablo(['Adap', 'Örnek davranış'], ['Selamlaşma', '"Esselamü aleyküm" – "Ve aleyküm selam"; tanıdık-tanımadık herkese selam vermek'], ['Konuşma', 'Sözü kesmemek, yüksek sesle konuşmamak, doğru ve güzel söz söylemek'], ['Dinleme', 'Karşıdakinin yüzüne bakmak, dikkatle dinlemek']) +
   "<p>Hz. Muhammed: <i>\"Selamı aranızda yayınız.\"</i></p>"),
  ('Yeme-içme adabı', "<p>Yemeğe <b>besmele</b> ile başlanır, sağ elle yenir, önümüzden yenir, israf edilmez, yemek sonunda <b>şükredilir</b> (\"Elhamdülillah\"). Yemeğin aşırısından kaçınılır; Peygamberimiz midenin üçte birini yemeğe, üçte birini suya, üçte birini nefese ayırmayı tavsiye etmiştir.</p>")],
  [ex('Bir arkadaşınız "Esselamü aleyküm" dediğinde nasıl karşılık verirsiniz?', ['Selama karşılık vermek bir görevdir', '"Ve aleyküm selam"'], 'Ve aleyküm selam.'),
   ex('Tabağına yiyebileceğinden fazla yemek alan bir öğrenci hangi adaba uymamıştır?', ['Fazla alınan yemek israf olur', 'Yeme-içme adabı israfı yasaklar'], 'Yeme-içme adabına (israf etmemek).')],
  [mc('Hangisi konuşma adabına uygundur?', ['Sözü kesmek', 'Bağırarak konuşmak', 'Karşıdakini dikkatle dinlemek', 'Alay etmek'], 2, 'Dinlemek.'),
   mc('Yemeğe nasıl başlanır?', ['Besmele ile', 'Şikâyetle', 'Telefonla oynayarak', 'Ayakta'], 0, 'Besmele.'),
   mc('"Adap" kavramının anlamı nedir?', ['Güzel davranış kuralları', 'Yasaklar listesi', 'İbadet türü', 'Bayram'], 0, 'Adap.'),
   dy('Yemek sonunda şükretmek yeme-içme adabındandır.', True, 'Şükür.'),
   dy('Selam yalnızca tanıdıklara verilir.', False, 'Tanıdık-tanımadık herkese.'),
   ka('Selama verilen karşılık nedir? (Ve aleyküm ...)', ['selam', 've aleyküm selam'], 'Ve aleyküm selam.')]),
 konu(2, 'Misafirlik, ziyaret ve camide adap', ['DKAB.5.3.3 Misafirlik ve ziyaret adabını açıklar', 'DKAB.5.3.4 Mescit ve camide uyulması gereken kuralları açıklar'], [
  ('Misafirlik ve ziyaret', tablo(['Misafir olarak', 'Ev sahibi olarak'], ['Ziyaretten önce haber vermek', 'Misafiri güler yüzle karşılamak'], ['Uygun saatte gitmek, ziyareti uzatmamak', 'İkramda bulunmak'], ['Kapıyı çalıp izin istemek', 'Misafire saygı göstermek']) +
   "<p>Hasta ziyareti, bayram ziyareti ve taziye ziyareti toplumsal bağları güçlendirir.</p>"),
  ('Cami ve mescit adabı', "<p>Camiye <b>temiz</b> ve <b>abdestli</b> gidilir, ayakkabılar çıkarılır, içeri sağ ayakla girilir, yüksek sesle konuşulmaz, cep telefonu kapatılır, namaz kılanın önünden geçilmez.</p><p class='not'>Cami: Cuma namazı kılınan büyük ibadet yeri. Mescit: Cuma namazı kılınmayan küçük ibadet yeri.</p>")],
  [ex('Camide namaz kılan birinin önünden geçmek neden doğru değildir?', ['Namaz kılanın dikkatini dağıtır', 'Cami adabına aykırıdır'], 'Namaz kılanın dikkatini dağıttığı ve cami adabına aykırı olduğu için.'),
   ex('Hasta bir arkadaşınızı ziyaret ederken nelere dikkat edersiniz? İki örnek veriniz.', ['Kısa tutmak', 'Moral vermek, sessiz olmak'], 'Ziyareti kısa tutmak ve moral verici konuşmak.')],
  [mc('Camiye girerken hangisi yapılmaz?', ['Ayakkabıları çıkarmak', 'Telefonu kapatmak', 'Yüksek sesle konuşmak', 'Abdest almak'], 2, 'Sessiz olunur.'),
   mc('Misafirliğe giderken hangisi adaba uygundur?', ['Habersiz ve gece yarısı gitmek', 'Önceden haber vermek', 'Ziyareti çok uzatmak', 'Kapıyı çalmadan girmek'], 1, 'Haber vermek.'),
   mc('Cuma namazı kılınmayan küçük ibadet yerine ne denir?', ['Cami', 'Mescit', 'Medrese', 'Türbe'], 1, 'Mescit.'),
   dy('Camiye temiz ve abdestli gidilmelidir.', True, 'Temizlik.'),
   dy('Ev sahibi misafire ikramda bulunmamalıdır.', False, 'İkram güzel davranıştır.'),
   ka('Cuma namazı kılınan büyük ibadet yerine ne denir?', ['cami', 'camii'], 'Cami.')])],
 [ex('Ahmet bayram sabahı camiden çıkınca cemaatle selamlaştı, sonra dedesini ziyaret etti; masada sağ eliyle yedi ve sonunda "Elhamdülillah" dedi. Ahmet hangi adaplara uymuştur?', ['Selamlaşma adabı', 'Ziyaret adabı', 'Yeme-içme adabı (sağ el, şükür)'], 'Selamlaşma, ziyaret ve yeme-içme adabına.'),
  ex('"Nezaket" kavramını bir örnekle açıklayınız.', ['Nezaket: incelik, kibarlık', 'Örn. otobüste yaşlılara yer vermek'], 'İnce ve kibar davranmak; örneğin otobüste yaşlıya yer vermek.')],
 [mc('Hangisi nezaket örneğidir?', ['Teşekkür etmek', 'Sıraya girmemek', 'Bağırmak', 'Söz kesmek'], 0, 'Teşekkür.'),
  mc('Yemek hangi elle yenir?', ['Sağ', 'Sol', 'İki elle', 'Fark etmez'], 0, 'Sağ el.'),
  mc('Camiye hangi ayakla girilmesi tavsiye edilir?', ['Sağ', 'Sol', 'İkisi birden', 'Fark etmez'], 0, 'Sağ ayak.'),
  mc('Hangisi israfa örnektir?', ['Tabaktaki yemeği bitirmek', 'Musluğu açık bırakmak', 'Ekmeği değerlendirmek', 'Işığı söndürmek'], 1, 'Su israfı.'),
  mc('Taziye ziyareti hangi durumda yapılır?', ['Düğünde', 'Vefat durumunda', 'Bayramda', 'Doğum gününde'], 1, 'Vefat.'),
  mc('Konuşma adabına aykırı olan hangisidir?', ['Doğru söylemek', 'Gıybet etmek', 'Güzel söz söylemek', 'Dinlemek'], 1, 'Gıybet.'),
  dy('Selamı yaymak Peygamberimizin tavsiyelerindendir.', True, 'Hadis.'),
  dy('Ziyaretlerin uzun tutulması her zaman tavsiye edilir.', False, 'Uzatmamak tavsiye edilir.'),
  ka('İncelik ve kibarlık anlamına gelen kavram nedir?', ['nezaket'], 'Nezaket.'),
  ka('Bir işi yaparken uyulması gereken güzel davranış kurallarına ne denir?', ['adap', 'âdâp', 'adab'], 'Adap.')])

# ---------- Ünite 4: Hz. Muhammed ve Aile Hayatı ----------
unite(D, 4, 'Hz. Muhammed ve Aile Hayatı', 15, C(4, 4), [
 konu(1, 'Hz. Muhammed\'in çocukluğu ve gençliği', ['DKAB.5.4.1 Hz. Muhammed\'in çocukluk ve gençlik yıllarını özetler', 'DKAB.5.4.2 Hz. Muhammed\'in güvenilir kişiliğini örneklerle açıklar'], [
  ('Çocukluk yılları', tablo(['Olay', 'Bilgi'], ['Doğum', '571 yılında Mekke\'de doğdu.'], ['Babası', 'Abdullah; Peygamberimiz doğmadan vefat etti.'], ['Annesi', 'Âmine; Peygamberimiz 6 yaşındayken vefat etti.'], ['Süt annesi', 'Halime; çölde, Benî Sa\'d yurdunda büyüdü.'], ['Dedesi', 'Abdülmuttalip; 8 yaşına kadar ona baktı.'], ['Amcası', 'Ebû Tâlib; dedesinin vefatından sonra yanında büyüdü.'])),
  ('Gençlik yılları ve el-Emîn', "<p>Gençliğinde çobanlık ve ticaret yaptı. Dürüstlüğü sebebiyle halk ona <b>\"el-Emîn\"</b> (güvenilir kişi) dedi. Haksızlığa uğrayanları korumak için kurulan <b>Hilfu'l-Fudûl</b> (Erdemliler Topluluğu) cemiyetinde yer aldı.</p><p>Kâbe onarımında <b>Hacerü'l-Esved</b>'in yerine konması konusundaki anlaşmazlığı, taşı bir örtünün ortasına koyup kabile temsilcilerine taşıtarak barışla çözdü.</p>")],
  [ex('Peygamberimize "el-Emîn" denmesinin sebebi nedir?', ['el-Emîn = güvenilir', 'Doğruluğu ve dürüstlüğü herkesçe bilinirdi'], 'Dürüst ve güvenilir olduğu için.'),
   ex('Hacerü\'l-Esved olayında Hz. Muhammed\'in davranışı hangi özelliğini gösterir?', ['Anlaşmazlığı herkesi memnun edecek şekilde çözdü', 'Adalet ve barışçı kişilik'], 'Adaletli, barışçı ve problem çözen kişiliğini.')],
  [mc('Hz. Muhammed hangi yıl doğmuştur?', ['571', '610', '622', '632'], 0, '571.'),
   mc('Peygamberimizin süt annesi kimdir?', ['Âmine', 'Halime', 'Hatice', 'Fatıma'], 1, 'Halime.'),
   mc('Dedesinin vefatından sonra Peygamberimizi kim yanına aldı?', ['Ebû Tâlib', 'Abdullah', 'Ebû Leheb', 'Hz. Ebû Bekir'], 0, 'Amcası.'),
   dy('Hz. Muhammed gençliğinde ticaretle uğraşmıştır.', True, 'Ticaret.'),
   dy('Peygamberimizin annesi o 20 yaşındayken vefat etmiştir.', False, '6 yaşındayken.'),
   ka('"Güvenilir kişi" anlamına gelen ve Peygamberimize verilen lakap nedir?', ['el-emin', 'emin', 'el-emîn', 'muhammedülemin'], 'el-Emîn.')]),
 konu(2, 'Hz. Muhammed\'in aile hayatı', ['DKAB.5.4.3 Hz. Muhammed\'in eşleri ve çocuklarıyla ilişkilerini örneklerle açıklar', 'DKAB.5.4.4 Aile içinde sevgi, saygı ve yardımlaşmanın önemini fark eder'], [
  ('Aile hayatı', "<p>Peygamberimiz 25 yaşında <b>Hz. Hatice</b> ile evlendi. Çocukları: <b>Kasım, Zeynep, Rukiye, Ümmü Gülsüm, Fatıma, Abdullah ve İbrahim</b>. Erkek çocukları küçük yaşta vefat etti.</p><p>Evde ev işlerine yardım eder, söküğünü diker, ayakkabısını tamir ederdi. Kızı Fatıma geldiğinde ayağa kalkar, onu sevgiyle karşılardı.</p>"),
  ('Aile içi ilişkiler', tablo(['Değer', 'Peygamberimizden örnek'], ['Sevgi', 'Torunları Hz. Hasan ve Hz. Hüseyin\'i sevip öperdi.'], ['Saygı', 'Eşlerine ve çocuklarına nazik davranırdı.'], ['Yardımlaşma', 'Ev işlerinde aile bireylerine yardım ederdi.'], ['İstişare', 'Önemli konularda eşlerine danışırdı.']) +
   "<p class='not'>Hadis: \"Sizin en hayırlınız, ailesine karşı en hayırlı olanınızdır.\"</p>")],
  [ex('"Sizin en hayırlınız, ailesine karşı en hayırlı olanınızdır." hadisinden nasıl bir sonuç çıkarılabilir?', ['İyilik önce aileden başlar', 'Aile içi davranışlar insanın değerini gösterir'], 'İyi insan olmanın aile bireylerine iyi davranmakla başladığı sonucu.'),
   ex('Evde bulaşık yıkamaya yardım eden bir öğrenci, Peygamberimizin hangi örnek davranışını uygulamıştır?', ['Peygamberimiz ev işlerine yardım ederdi'], 'Aile içinde yardımlaşma.')],
  [mc('Peygamberimizin ilk eşi kimdir?', ['Hz. Hatice', 'Hz. Fatıma', 'Hz. Âmine', 'Hz. Halime'], 0, 'Hz. Hatice.'),
   mc('Hangisi Peygamberimizin kızlarından biri değildir?', ['Zeynep', 'Fatıma', 'Rukiye', 'Halime'], 3, 'Halime süt annesidir.'),
   mc('Peygamberimizin torunları kimlerdir?', ['Hasan ve Hüseyin', 'Kasım ve İbrahim', 'Ali ve Ömer', 'Ebû Bekir ve Osman'], 0, 'Hasan ve Hüseyin.'),
   dy('Peygamberimiz ev işlerine yardım ederdi.', True, 'Yardımlaşma.'),
   dy('Peygamberimiz önemli kararlarda kimseye danışmazdı.', False, 'İstişare ederdi.'),
   ka('Peygamberimizin Hz. Ali ile evlenen ve Hasan ile Hüseyin\'in annesi olan kızı kimdir?', ['fatıma', 'fatima', 'hz. fatıma', 'hz fatıma'], 'Fatıma.')])],
 [ex('Peygamberimizin çocukluğunda annesini, babasını ve dedesini kaybetmesi; onun yetimlere karşı tutumunu nasıl etkilemiş olabilir?', ['Yetim büyüdü, yalnızlığı yaşadı', 'Bu yüzden yetimlere özel ilgi gösterdi, onları korumayı tavsiye etti'], 'Yetimlere karşı çok merhametli olmasında etkili olmuştur.'),
  ex('Danışarak karar vermeye ne denir? Peygamberimiz ailesinde bunu uygular mıydı?', ['Danışma = istişare', 'Eşlerine danışırdı'], 'İstişare; evet, eşlerine danışırdı.')],
 [mc('Peygamberimiz kaç yaşında Hz. Hatice ile evlendi?', ['20', '25', '40', '53'], 1, '25.'),
  mc('Peygamberimizin babasının adı nedir?', ['Abdullah', 'Abdülmuttalip', 'Ebû Tâlib', 'Hamza'], 0, 'Abdullah.'),
  mc('Haksızlığa uğrayanları korumak için kurulan topluluk hangisidir?', ['Hilfu\'l-Fudûl', 'Dâru\'n-Nedve', 'Suffa', 'Ensar'], 0, 'Erdemliler topluluğu.'),
  mc('Peygamberimizin aile hayatında öne çıkan değer hangisi değildir?', ['Sevgi', 'Saygı', 'Kibir', 'Yardımlaşma'], 2, 'Kibir.'),
  mc('Peygamberimiz hangi şehirde doğmuştur?', ['Medine', 'Mekke', 'Taif', 'Kudüs'], 1, 'Mekke.'),
  mc('Kızı Fatıma geldiğinde Peygamberimiz ne yapardı?', ['Ayağa kalkıp sevgiyle karşılardı', 'İlgilenmezdi', 'Kızardı', 'Odadan çıkardı'], 0, 'Sevgi.'),
  dy('Peygamberimiz Kâbe onarımındaki anlaşmazlığı barışla çözmüştür.', True, 'Hacerü\'l-Esved.'),
  dy('Peygamberimiz gençliğinde hiç çalışmamıştır.', False, 'Çobanlık ve ticaret yaptı.'),
  ka('Peygamberimizin annesinin adı nedir?', ['âmine', 'amine', 'hz. amine'], 'Âmine.'),
  ka('Danışarak karar vermeye ne denir?', ['istişare'], 'İstişare.')])

# ---------- Ünite 5: Çevremizde Dinin İzleri ----------
unite(D, 5, 'Çevremizde Dinin İzleri', 15, C(5, 4), [
 konu(1, 'Dinin mimari ve sanata yansımaları', ['DKAB.5.5.1 Dinin mimariye ve sanata etkilerini örneklerle açıklar', 'DKAB.5.5.2 Cami, minare ve diğer dinî yapıları tanır'], [
  ('Dinî mimari', tablo(['Yapı', 'Açıklama'], ['Cami', 'Müslümanların toplu ibadet yeri'], ['Minare', 'Ezanın okunduğu yüksek kule'], ['Mihrap', 'İmamın namaz kıldırdığı, kıbleyi gösteren bölüm'], ['Minber', 'Cuma ve bayramda hutbe okunan merdivenli kürsü'], ['Kürsü', 'Vaaz verilen yer'], ['Şadırvan', 'Abdest alınan çeşme']) +
   "<p>Ünlü eserler: <b>Selimiye Camii</b> (Edirne, Mimar Sinan), <b>Süleymaniye Camii</b> (İstanbul), <b>Divriği Ulu Camii</b> (Sivas, UNESCO listesinde).</p>"),
  ('Dinin sanata etkisi', "<p>Dinin etkisiyle gelişen sanatlar: <b>hat</b> (güzel yazı), <b>tezhip</b> (süsleme), <b>ebru</b>, <b>çini</b>, <b>minyatür</b> ve <b>ahşap oymacılığı</b>. Edebiyatta Allah'ı öven şiirlere <b>tevhid</b> ve <b>münacat</b>, Peygamberimizi övenlere <b>naat</b> denir. Süleyman Çelebi'nin <b>Mevlid</b>'i ve Yunus Emre'nin <b>ilahileri</b> önemli örneklerdir.</p>")],
  [ex('Camide imamın namaz kıldırdığı ve kıble yönünü gösteren bölüme ne denir?', ['Kıble yönündeki niş', 'Mihrap'], 'Mihrap'),
   ex('Hat sanatı ile tezhip sanatı arasındaki farkı açıklayınız.', ['Hat: harflerle güzel yazı', 'Tezhip: altın ve boyalarla süsleme'], 'Hat güzel yazı sanatı; tezhip ise yazı ve sayfaları süsleme sanatıdır.')],
  [mc('Ezanın okunduğu yüksek kuleye ne denir?', ['Minber', 'Minare', 'Mihrap', 'Kubbe'], 1, 'Minare.'),
   mc('Selimiye Camii hangi şehirdedir?', ['İstanbul', 'Edirne', 'Bursa', 'Konya'], 1, 'Edirne.'),
   mc('Peygamberimizi öven şiirlere ne ad verilir?', ['Naat', 'Münacat', 'Tevhid', 'Mevlid'], 0, 'Naat.'),
   dy('Hat sanatı güzel yazı sanatıdır.', True, 'Hat.'),
   dy('Minber, abdest alınan çeşmedir.', False, 'Şadırvandır.'),
   ka('Abdest alınan çeşmeye ne denir?', ['şadırvan', 'sadirvan'], 'Şadırvan.')]),
 konu(2, 'Dinin gündelik hayata ve kültüre yansımaları', ['DKAB.5.5.3 Günlük dilde ve geleneklerde dinin izlerini fark eder', 'DKAB.5.5.4 Dinî motifli sosyal yardım kurumlarını tanır'], [
  ('Dildeki ve geleneklerdeki izler', tablo(['Söz / gelenek', 'Ne zaman söylenir/yapılır?'], ['Bismillah', 'Bir işe başlarken'], ['Elhamdülillah', 'Şükrederken'], ['İnşallah', 'Gelecekte yapılacak bir iş için'], ['Maşallah', 'Beğenilen bir şey karşısında'], ['Allah kabul etsin', 'İbadet yapan birine'], ['Hayırlı olsun', 'Yeni bir işte']) +
   "<p>Doğumda kulağa ezan okunması, düğünde dua, vefatta mevlit, bayramlarda ziyaret dinin hayata yansımalarıdır.</p>"),
  ('Vakıf ve yardım kurumları', "<p><b>Vakıf</b>; bir malın gelirinin sürekli olarak bir hayır işine ayrılmasıdır. Osmanlı'da <b>imaret</b> (aşevi), <b>kervansaray</b>, <b>çeşme</b>, <b>sebil</b>, <b>darüşşifa</b> (hastane) ve <b>medrese</b>ler vakıflarla yaşatıldı.</p><p>Günümüzde Türkiye Diyanet Vakfı, Kızılay gibi kurumlar yardımlaşma kültürünü sürdürür.</p>")],
  [ex('Bir arkadaşınız yeni bisikletini gösterdi. Beğeninizi dinî bir ifadeyle nasıl dile getirirsiniz?', ['Beğenilen şey karşısında', '"Maşallah"'], 'Maşallah.'),
   ex('Osmanlı\'da imaretlerin işlevi neydi?', ['İmaret = aşevi', 'Yoksullara, yolculara ücretsiz yemek'], 'Yoksullara ve yolculara ücretsiz yemek vermek.')],
  [mc('Bir işe başlarken hangi söz söylenir?', ['Bismillah', 'Maşallah', 'Allah kabul etsin', 'Başınız sağ olsun'], 0, 'Besmele.'),
   mc('Bir malın gelirinin sürekli bir hayır işine ayrılmasına ne denir?', ['Vakıf', 'Vergi', 'Ticaret', 'Kervan'], 0, 'Vakıf.'),
   mc('Osmanlı\'da hastanelere ne ad verilirdi?', ['Darüşşifa', 'İmaret', 'Kervansaray', 'Sebil'], 0, 'Darüşşifa.'),
   dy('"İnşallah" gelecekte yapılacak bir iş için söylenir.', True, 'İnşallah.'),
   dy('Kervansaraylar yolcuların konakladığı yapılardır.', True, 'Kervansaray.'),
   ka('Osmanlı\'da yoksullara yemek verilen aşevine ne denirdi?', ['imaret'], 'İmaret.')])],
 [ex('Mimar Sinan\'ın "ustalık eserim" dediği cami hangisidir ve hangi şehirdedir?', ['Mimar Sinan: Şehzade çıraklık, Süleymaniye kalfalık, Selimiye ustalık', 'Selimiye Edirne\'dedir'], 'Selimiye Camii, Edirne.'),
  ex('Bir mahallede bulunan çeşme, cami ve aşevi; dinin hangi alanlara yansıdığını gösterir?', ['Çeşme ve aşevi: sosyal yardım', 'Cami: ibadet ve mimari'], 'Mimariye, ibadete ve sosyal yardımlaşmaya.')],
 [mc('Cuma hutbesi nerede okunur?', ['Mihrap', 'Minber', 'Minare', 'Şadırvan'], 1, 'Minber.'),
  mc('Kâğıdı su üzerine boyalarla desen yaparak süsleme sanatı hangisidir?', ['Ebru', 'Hat', 'Çini', 'Minyatür'], 0, 'Ebru.'),
  mc('Süleyman Çelebi\'nin ünlü eseri hangisidir?', ['Mevlid', 'Divan', 'Mesnevi', 'Risale'], 0, 'Mevlid.'),
  mc('Namaz kılan birine ne denir?', ['Allah kabul etsin', 'Maşallah', 'Geçmiş olsun', 'Kolay gelsin'], 0, 'Kabul.'),
  mc('Hangisi vakıf eseri değildir?', ['Çeşme', 'Kervansaray', 'İmaret', 'Fabrika bacası'], 3, 'Fabrika.'),
  mc('UNESCO Dünya Mirası listesindeki Divriği Ulu Camii hangi ildedir?', ['Sivas', 'Konya', 'Bursa', 'Erzurum'], 0, 'Sivas.'),
  dy('Yunus Emre ilahileriyle tanınan bir şairdir.', True, 'Yunus Emre.'),
  dy('Çini sanatı dinî yapılarda hiç kullanılmamıştır.', False, 'Camilerde yaygındır.'),
  ka('Güzel yazı sanatına ne denir?', ['hat', 'hat sanatı', 'hüsnühat'], 'Hat.'),
  ka('Beğenilen bir şey karşısında söylenen dinî ifade nedir?', ['maşallah', 'masallah'], 'Maşallah.')])
