"""ESKİ: Ünite yapısı artık tools/yaz_din_maarif.py ile Maarif programına göre düzenlenir; bu dosyayı yeniden çalıştırmayın.
6. sınıf Din Kültürü ve Ahlak Bilgisi ünite kaynaklarını üretir: icerik/g6-din/uN.json
Resmî taslak plan bulunamadığından 2018 öğretim programının ünite yapısı kullanılmıştır.
DKAB.6.x.y kodları uygulamanın kendi sıra numaralarıdır."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, kn, ex, konu, unite
D = 'g6-din'
def C(u, n): return [f'DKAB.6.{u}.{i}' for i in range(1, n + 1)]

# ---------- Ünite 1: Peygamber ve İlahi Kitaplara İman ----------
unite(D, 1, 'Peygamber ve İlahi Kitaplara İman', 14, C(1, 4), [
 konu(1, 'Peygamberlere iman', ['DKAB.6.1.1 Allah\'ın insanlara peygamber göndermesinin amaçlarını açıklar', 'DKAB.6.1.2 Peygamberlerin özelliklerini ve görevlerini açıklar'], [
  ('Peygamber ve vahiy', "<p><b>Peygamber (nebi, resul)</b>, Allah'ın mesajlarını insanlara ileten seçkin kişidir. Allah'ın peygamberlerine bildirdiği mesaja <b>vahiy</b> denir; vahyi getiren melek <b>Cebrail</b>'dir.</p><p>Kur'an'da adı geçen peygamber sayısı <b>25</b>'tir. İlki <b>Hz. Âdem</b>, sonuncusu <b>Hz. Muhammed</b>'dir.</p>"),
  ('Peygamberlerin özellikleri', tablo(['Özellik', 'Anlamı'], ['Sıdk', 'Doğru sözlü olmak'], ['Emanet', 'Güvenilir olmak'], ['İsmet', 'Günah işlemekten korunmuş olmak'], ['Fetanet', 'Akıllı ve zeki olmak'], ['Tebliğ', 'Allah\'ın emirlerini eksiksiz iletmek']) +
   "<p>Peygamberler insanlara doğru yolu gösterir, örnek olur ve Allah'ın emirlerini açıklar.</p>")],
  [ex('Peygamberlerin "tebliğ" sıfatı ne anlama gelir?', ['Tebliğ: iletmek, bildirmek', 'Vahyi eksiksiz ve değiştirmeden iletmek'], 'Allah\'ın emirlerini eksiksiz insanlara iletmek.'),
   ex('Vahiy hangi melek aracılığıyla peygamberlere ulaştırılmıştır?', ['Vahiy meleği Cebrail\'dir'], 'Cebrail')],
  [mc('Kur\'an\'da adı geçen peygamber sayısı kaçtır?', ['10', '25', '40', '124'], 1, '25.'),
   mc('İlk peygamber kimdir?', ['Hz. Nuh', 'Hz. Âdem', 'Hz. İbrahim', 'Hz. Musa'], 1, 'Hz. Âdem.'),
   mc('Peygamberlerin günah işlemekten korunmuş olmasına ne denir?', ['Sıdk', 'İsmet', 'Fetanet', 'Emanet'], 1, 'İsmet.'),
   dy('Fetanet akıllı ve zeki olmak demektir.', True, 'Fetanet.'),
   dy('Son peygamber Hz. İsa\'dır.', False, 'Hz. Muhammed\'dir.'),
   ka('Allah\'ın peygamberlerine bildirdiği mesaja ne denir?', ['vahiy', 'vahy'], 'Vahiy.')]),
 konu(2, 'İlahi kitaplar ve sahifeler', ['DKAB.6.1.3 İlahi kitapları ve gönderildikleri peygamberleri eşleştirir', 'DKAB.6.1.4 Kur\'an\'ın korunmuşluğunu açıklar'], [
  ('Dört büyük kitap', tablo(['Kitap', 'Peygamber'], ['Tevrat', 'Hz. Musa'], ['Zebur', 'Hz. Davud'], ['İncil', 'Hz. İsa'], ['Kur\'an-ı Kerim', 'Hz. Muhammed']) +
   "<p>Bazı peygamberlere küçük kitapçıklar olan <b>sahifeler</b> gönderilmiştir (Hz. Âdem, Hz. Şit, Hz. İdris, Hz. İbrahim).</p>"),
  ('Kur\'an\'ın korunmuşluğu', "<p>Kur'an-ı Kerim <b>610</b>'da indirilmeye başlamış, yaklaşık <b>23 yılda</b> tamamlanmıştır. Vahiy kâtipleri tarafından yazılmış, Hz. Ebû Bekir döneminde <b>kitap hâline (mushaf)</b> getirilmiş, Hz. Osman döneminde çoğaltılmıştır.</p><p class='not'>\"Kur'an'ı biz indirdik, onu koruyacak olan da biziz.\" (Hicr suresi, 9)</p>")],
  [ex('Zebur hangi peygambere indirilmiştir?', ['Dört büyük kitaptan biri', 'Hz. Davud'], 'Hz. Davud'),
   ex('Kur\'an hangi halife döneminde kitap hâline getirilmiştir?', ['İlk halife Hz. Ebû Bekir', 'Mushaf hâline getirildi'], 'Hz. Ebû Bekir döneminde.')],
  [mc('Tevrat hangi peygambere gönderilmiştir?', ['Hz. Musa', 'Hz. İsa', 'Hz. Davud', 'Hz. Nuh'], 0, 'Hz. Musa.'),
   mc('İncil hangi peygambere gönderilmiştir?', ['Hz. Musa', 'Hz. İsa', 'Hz. Muhammed', 'Hz. İbrahim'], 1, 'Hz. İsa.'),
   mc('Kur\'an yaklaşık kaç yılda indirilmiştir?', ['10', '23', '40', '63'], 1, '23 yıl.'),
   dy('Sahifeler küçük kitapçıklardır.', True, 'Sahife.'),
   dy('Kur\'an Hz. Osman döneminde ilk kez yazılmaya başlamıştır.', False, 'Vahiy kâtipleri yazıyordu; Hz. Osman çoğalttı.'),
   ka('Kur\'an\'ın kitap hâline getirilmiş şekline ne denir?', ['mushaf', 'mushâf'], 'Mushaf.')])],
 [ex('Bir peygamberin yalan söylemesi mümkün müdür? Hangi sıfatla açıklarsınız?', ['Peygamberler doğru sözlüdür', 'Sıdk sıfatı'], 'Hayır; peygamberler sıdk (doğruluk) sıfatına sahiptir.'),
  ex('Hicr suresi 9. ayet Kur\'an hakkında neyi bildirir?', ['"Onu koruyacak olan da biziz"', 'Allah Kur\'an\'ı koruma altına almıştır'], 'Kur\'an\'ın Allah tarafından korunduğunu.')],
 [mc('Hangisi peygamberlerin sıfatlarından değildir?', ['Sıdk', 'Emanet', 'Kibir', 'Tebliğ'], 2, 'Kibir.'),
  mc('Son ilahi kitap hangisidir?', ['Tevrat', 'Zebur', 'İncil', 'Kur\'an-ı Kerim'], 3, 'Kur\'an.'),
  mc('Kur\'an\'ı çoğaltarak farklı bölgelere gönderen halife kimdir?', ['Hz. Ebû Bekir', 'Hz. Ömer', 'Hz. Osman', 'Hz. Ali'], 2, 'Hz. Osman.'),
  mc('Peygamberlerin güvenilir olmasını ifade eden sıfat hangisidir?', ['Emanet', 'Fetanet', 'İsmet', 'Tebliğ'], 0, 'Emanet.'),
  mc('Vahiy meleği kimdir?', ['Mikail', 'Cebrail', 'İsrafil', 'Azrail'], 1, 'Cebrail.'),
  mc('Kur\'an\'ın indirilmeye başladığı yıl hangisidir?', ['571', '610', '622', '632'], 1, '610.'),
  dy('Hz. Âdem\'e sahife gönderilmiştir.', True, 'Sahife.'),
  dy('Peygamberler insanlar için örnek alınacak kişilerdir.', True, 'Örnek.'),
  ka('Doğru sözlü olmak anlamına gelen peygamber sıfatı nedir?', ['sıdk', 'sidk'], 'Sıdk.'),
  kn('Kur\'an\'da adı geçen peygamber sayısını rakamla yazınız.', ['25'], '25.')])

# ---------- Ünite 2: Namaz ----------
unite(D, 2, 'Namaz', 14, C(2, 4), [
 konu(1, 'Namazın önemi ve hazırlık', ['DKAB.6.2.1 Namazın anlamını ve önemini açıklar', 'DKAB.6.2.2 Namaza hazırlık olarak abdest ve temizliğin önemini açıklar'], [
  ('Namaz', "<p><b>Namaz</b>; belirli vakitlerde, belirli hareket ve sözlerle Allah'a yapılan ibadettir. Günde <b>beş vakit</b> kılınır ve İslam'ın beş şartından biridir. Peygamberimiz namazı \"dinin direği\" olarak nitelemiştir.</p>" + tablo(['Vakit', 'Farz rekât'], ['Sabah', '2'], ['Öğle', '4'], ['İkindi', '4'], ['Akşam', '3'], ['Yatsı', '4'])),
  ('Namazın şartları', tablo(['Dış şartlar (namazdan önce)', 'İç şartlar (namazın içinde)'], ['Hadesten taharet (abdest)', 'İftitah tekbiri'], ['Necasetten taharet (temizlik)', 'Kıyam (ayakta durmak)'], ['Setr-i avret (örtünme)', 'Kıraat (Kur\'an okumak)'], ['İstikbal-i kıble (kıbleye yönelme)', 'Rükû'], ['Vakit', 'Secde'], ['Niyet', 'Ka\'de-i ahîre (son oturuş)']))],
  [ex('Günde kılınan beş vakit namazın farz rekâtları toplamı kaçtır?', ['2+4+4+3+4', '17'], '17'),
   ex('Kıbleye yönelmek namazın dış şartı mıdır, iç şartı mı?', ['Namaza başlamadan önce sağlanır', 'Dış şart (istikbal-i kıble)'], 'Dış şartıdır.')],
  [mc('Akşam namazının farzı kaç rekâttır?', ['2', '3', '4', '5'], 1, '3.'),
   mc('Hangisi namazın iç şartlarındandır?', ['Abdest', 'Rükû', 'Vakit', 'Niyet'], 1, 'Rükû.'),
   mc('Peygamberimiz namazı neye benzetmiştir?', ['Dinin direği', 'Kalbin ışığı', 'Hayatın tuzu', 'Yolun sonu'], 0, 'Dinin direği.'),
   dy('Namaz günde beş vakit kılınır.', True, 'Beş vakit.'),
   dy('Sabah namazının farzı 4 rekâttır.', False, '2 rekât.'),
   kn('Öğle namazının farzı kaç rekâttır?', ['4'], '4.')]),
 konu(2, 'Namaz çeşitleri ve namazın kazandırdıkları', ['DKAB.6.2.3 Namaz çeşitlerini tanır', 'DKAB.6.2.4 Namazın bireye ve topluma kazandırdıklarını açıklar'], [
  ('Namaz çeşitleri', tablo(['Namaz', 'Hükmü / Özelliği'], ['Beş vakit namaz', 'Farz'], ['Cuma namazı', 'Erkeklere farz; cemaatle kılınır, hutbe okunur'], ['Cenaze namazı', 'Farz-ı kifâye; rükû ve secdesi yoktur'], ['Bayram namazları', 'Vacip; Ramazan ve Kurban bayramlarında kılınır'], ['Vitir namazı', 'Vacip; yatsıdan sonra 3 rekât'], ['Teravih', 'Sünnet; Ramazan\'da kılınır'])),
  ('Namazın kazandırdıkları', "<p>Namaz; Allah'a yakınlık, <b>zaman bilinci</b> ve <b>düzen</b>, beden ve ruh <b>temizliği</b>, kötülüklerden uzaklaşma, cemaatle kılındığında <b>birlik ve kardeşlik</b> duygusu kazandırır.</p><p class='not'>\"Namaz, insanı hayâsızlıktan ve kötülükten alıkoyar.\" (Ankebût suresi, 45)</p>")],
  [ex('Cenaze namazının diğer namazlardan farkı nedir?', ['Ayakta kılınır', 'Rükû ve secde yoktur'], 'Rükû ve secdesi yoktur; ayakta kılınır.'),
   ex('Cemaatle namaz kılmanın topluma katkısı nedir?', ['İnsanlar bir araya gelir', 'Birlik, beraberlik, kardeşlik'], 'Birlik ve kardeşlik duygusunu güçlendirir.')],
  [mc('Rükû ve secdesi olmayan namaz hangisidir?', ['Cuma', 'Cenaze', 'Bayram', 'Teravih'], 1, 'Cenaze.'),
   mc('Hutbe okunan namaz hangisidir?', ['Vitir', 'Cuma', 'Teravih', 'Sabah'], 1, 'Cuma.'),
   mc('Vitir namazı kaç rekâttır?', ['2', '3', '4', '8'], 1, '3.'),
   dy('Namaz zamanı iyi kullanma alışkanlığı kazandırır.', True, 'Zaman bilinci.'),
   dy('Teravih namazı Kurban Bayramı\'nda kılınır.', False, 'Ramazan\'da.'),
   ka('Ramazan ayında yatsıdan sonra kılınan namaz hangisidir?', ['teravih', 'teravih namazı'], 'Teravih.')])],
 [ex('Bir öğrenci her gün beş vakit namazını kılmak için gününü planlıyor. Namaz ona hangi alışkanlığı kazandırmaktadır?', ['Belirli vakitlere göre plan', 'Zaman bilinci, düzen'], 'Zamanı planlama ve düzenli olma alışkanlığı.'),
  ex('Ankebût suresi 45. ayete göre namazın insana etkisi nedir?', ['"Hayâsızlıktan ve kötülükten alıkoyar"'], 'Namaz insanı kötülükten alıkoyar.')],
 [mc('Yatsı namazının farzı kaç rekâttır?', ['2', '3', '4', '6'], 2, '4.'),
  mc('Hangisi namazın dış şartıdır?', ['Kıyam', 'Secde', 'Abdest (hadesten taharet)', 'Kıraat'], 2, 'Abdest.'),
  mc('Bayram namazının hükmü nedir?', ['Farz', 'Vacip', 'Sünnet', 'Mubah'], 1, 'Vacip.'),
  mc('Namazda Kur\'an okumaya ne denir?', ['Kıraat', 'Kıyam', 'Rükû', 'Tekbir'], 0, 'Kıraat.'),
  mc('Namaza "Allahu Ekber" diyerek başlamaya ne denir?', ['İftitah tekbiri', 'Selam', 'Kamet', 'Tesbih'], 0, 'İftitah.'),
  mc('Hangisi namazın kazandırdıklarından biri değildir?', ['Temizlik', 'Düzen', 'Tembellik', 'Kardeşlik'], 2, 'Tembellik.'),
  dy('Cuma namazı cemaatle kılınır.', True, 'Cemaat.'),
  dy('Necasetten taharet, beden, elbise ve namaz yerinin temiz olmasıdır.', True, 'Temizlik.'),
  ka('Namazda ayakta durmaya ne denir?', ['kıyam', 'kiyam'], 'Kıyam.'),
  kn('Beş vakit namazın farz rekâtları toplamı kaçtır?', ['17'], '17.')])

# ---------- Ünite 3: Zararlı Alışkanlıklar ----------
unite(D, 3, 'Zararlı Alışkanlıklar', 14, C(3, 4), [
 konu(1, 'İslam\'ın yasakladığı zararlı alışkanlıklar', ['DKAB.6.3.1 İslam\'ın sağlığı korumaya verdiği önemi açıklar', 'DKAB.6.3.2 Sigara, alkol, uyuşturucu ve kumarın zararlarını açıklar'], [
  ('İslam ve sağlık', "<p>İslam'ın korumayı amaçladığı beş temel değer: <b>can, akıl, din, nesil ve mal</b>. Bu değerlere zarar veren her şey yasaklanmıştır.</p><p class='not'>\"Kendi ellerinizle kendinizi tehlikeye atmayın.\" (Bakara suresi, 195)</p>"),
  ('Zararlı alışkanlıklar', tablo(['Alışkanlık', 'Zararı'], ['Sigara', 'Akciğer ve kalp hastalıkları, bağımlılık, israf'], ['Alkol', 'Aklı ve iradeyi zayıflatır, kazalara ve şiddete yol açar'], ['Uyuşturucu', 'Beyne zarar verir, ölüme yol açabilir'], ['Kumar', 'Malı yok eder, aile bağlarını koparır, düşmanlık doğurur']) +
   "<p>Kur'an'da içki ve kumar \"şeytan işi pislikler\" olarak nitelenmiştir (Mâide suresi, 90).</p>")],
  [ex('Kumar, İslam\'ın korumayı amaçladığı hangi temel değere doğrudan zarar verir?', ['Kumar malı yok eder', 'Mal'], 'Mal (ve aile/nesil).'),
   ex('Alkol neden "aklı korumak" ilkesiyle çelişir?', ['Alkol aklı ve iradeyi zayıflatır', 'Akıl korunması gereken temel değerdir'], 'Alkol aklı ve iradeyi zayıflattığı için.')],
  [mc('Hangisi İslam\'ın korumayı amaçladığı beş temel değerden biri değildir?', ['Can', 'Akıl', 'Mal', 'Şöhret'], 3, 'Şöhret.'),
   mc('Akciğer hastalıklarına en çok yol açan alışkanlık hangisidir?', ['Sigara', 'Spor', 'Kitap okumak', 'Uyumak'], 0, 'Sigara.'),
   mc('Kur\'an\'da "şeytan işi pislik" olarak nitelenenler hangileridir?', ['İçki ve kumar', 'Oruç ve namaz', 'Ticaret ve tarım', 'Spor ve sanat'], 0, 'Mâide 90.'),
   dy('İslam, insanın kendine zarar vermesini yasaklar.', True, 'Bakara 195.'),
   dy('Kumar aile bağlarını güçlendirir.', False, 'Koparır.'),
   ka('Bir maddeye veya davranışa karşı konulamaz istek duymaya ne denir?', ['bağımlılık', 'bagimlilik'], 'Bağımlılık.')]),
 konu(2, 'Kötü alışkanlıklardan korunma', ['DKAB.6.3.3 Zararlı alışkanlıklardan korunma yollarını açıklar', 'DKAB.6.3.4 Teknoloji bağımlılığı, israf ve kötü söz gibi alışkanlıklara karşı tutum geliştirir'], [
  ('Korunma yolları', tablo(['Yol', 'Açıklama'], ['"Hayır" diyebilmek', 'Arkadaş baskısına karşı kararlı olmak'], ['İyi arkadaş seçmek', 'Doğru yolda olan arkadaşlarla birlikte olmak'], ['Boş zamanı değerlendirmek', 'Spor, sanat, kitap okuma'], ['Aileyle iletişim', 'Sorunları aileyle ve öğretmenlerle paylaşmak'], ['Yardım istemek', 'ALO 191 Uyuşturucu Danışma Hattı gibi kurumlara başvurmak'])),
  ('Diğer kötü alışkanlıklar', "<p><b>Teknoloji bağımlılığı</b> (aşırı oyun, sosyal medya), <b>israf</b>, <b>yalan</b>, <b>kötü söz ve küfür</b>, <b>gıybet</b> (birinin arkasından konuşmak) da insana ve topluma zarar verir.</p><p>Peygamberimiz: <i>\"İki nimet vardır ki insanların çoğu onların kıymetini bilmez: sağlık ve boş vakit.\"</i></p>")],
  [ex('Arkadaşı Kerem\'e sigara teklif ediyor. Kerem ne yapmalıdır?', ['Kararlı biçimde "hayır" demeli', 'Gerekirse ortamdan uzaklaşmalı, ailesine anlatmalı'], 'Kararlı bir şekilde "hayır" demeli ve ortamdan uzaklaşmalıdır.'),
   ex('"Sağlık ve boş vakit" hadisi bize ne öğütler?', ['İki büyük nimet', 'Kıymetini bilip doğru kullanmak'], 'Sağlığımızı ve boş zamanımızı iyi değerlendirmemizi.')],
  [mc('Hangisi zararlı alışkanlıklardan korunma yolu değildir?', ['Spor yapmak', 'İyi arkadaş seçmek', 'Merak edip denemek', 'Aileyle konuşmak'], 2, 'Denemek risklidir.'),
   mc('Birinin arkasından hoşlanmayacağı şekilde konuşmaya ne denir?', ['Gıybet', 'Şükür', 'Tevazu', 'Sabır'], 0, 'Gıybet.'),
   mc('Gece geç saatlere kadar telefonla oyun oynamak hangi alışkanlığa örnektir?', ['Teknoloji bağımlılığı', 'Cömertlik', 'Yardımseverlik', 'Tasarruf'], 0, 'Teknoloji bağımlılığı.'),
   dy('Boş zamanı spor ve sanatla değerlendirmek kötü alışkanlıklardan korur.', True, 'Korunma.'),
   dy('Arkadaş baskısıyla yapılan zararlı davranış sorumluluk doğurmaz.', False, 'Kişi kendi davranışından sorumludur.'),
   kn('Uyuşturucu ile ilgili danışma hattının numarası nedir? (ALO ...)', ['191'], 'ALO 191.')])],
 [ex('Bir öğrenci harçlığının çoğunu şans oyunlarına harcıyor. Bu durumu İslam\'ın temel değerleri açısından değerlendiriniz.', ['Şans oyunu kumar türüdür', 'Malı korumak ilkesine aykırıdır'], 'Kumar türü olduğundan yasaktır ve malı koruma ilkesine aykırıdır.'),
  ex('Sigara içmenin israfla ilişkisini açıklayınız.', ['Sigaraya para harcanır', 'Sağlık da kaybedilir'], 'Hem para hem sağlık boşa harcanır; bu israftır.')],
 [mc('Hangisi canı korumaya yöneliktir?', ['Emniyet kemeri takmak', 'Sigara içmek', 'Uyuşturucu kullanmak', 'Alkollü araç kullanmak'], 0, 'Can güvenliği.'),
  mc('Bakara suresi 195. ayette ne yasaklanır?', ['Kendini tehlikeye atmak', 'Ticaret', 'Yolculuk', 'Spor'], 0, 'Tehlike.'),
  mc('İçki ve kumarın yasaklandığı sure hangisidir?', ['Mâide', 'İhlas', 'Fatiha', 'Kevser'], 0, 'Mâide 90.'),
  mc('Kötü alışkanlığı olan bir arkadaşa nasıl yardım edilir?', ['Onu dışlayarak', 'Güvendiği bir büyüğe ulaşmasını sağlayarak', 'Alay ederek', 'Görmezden gelerek'], 1, 'Destek.'),
  mc('Hangisi israfa örnektir?', ['Yemeği bitirmek', 'Gereksiz yere ışık yakmak', 'Kıyafeti tamir etmek', 'Suyu kapatmak'], 1, 'İsraf.'),
  mc('Kötü söz ve küfür hangi değere zarar verir?', ['Toplumsal ilişkiler ve saygı', 'Hava durumu', 'Ticaret', 'Tarım'], 0, 'İlişkiler.'),
  dy('Uyuşturucu beyne kalıcı zarar verebilir.', True, 'Zarar.'),
  dy('Sigara yalnızca içen kişiye zarar verir.', False, 'Pasif içicilere de zarar verir.'),
  ka('İslam\'ın korumayı amaçladığı beş değerden biri olan "düşünme yetisi"ne ne denir?', ['akıl', 'akil'], 'Akıl.'),
  ka('Bir şeyi gereksiz yere harcamaya ne denir?', ['israf'], 'İsraf.')])

# ---------- Ünite 4: Hz. Muhammed'in Hayatı ----------
unite(D, 4, 'Hz. Muhammed\'in Hayatı', 15, C(4, 4), [
 konu(1, 'Peygamberlik ve Mekke dönemi', ['DKAB.6.4.1 Hz. Muhammed\'e peygamberliğin gelişini açıklar', 'DKAB.6.4.2 Mekke döneminde yaşanan olayları özetler'], [
  ('Peygamberlik', "<p>Hz. Muhammed <b>40 yaşında</b> (610), Hira mağarasında tefekkür ederken Cebrail'in getirdiği ilk vahyi aldı. İlk ayetler <b>Alak suresinin ilk beş ayeti</b>dir; ilk emir <b>\"Oku!\"</b>dur.</p>" + tablo(['İlk Müslümanlar', ''], ['Hz. Hatice', 'İlk iman eden kadın'], ['Hz. Ebû Bekir', 'İlk iman eden yetişkin erkek'], ['Hz. Ali', 'İlk iman eden çocuk'], ['Zeyd b. Hârise', 'İlk iman eden azatlı köle'])),
  ('Mekke dönemi', "<p>İlk üç yıl davet gizli yapıldı; sonra açık davete geçildi. Müşrikler Müslümanlara baskı yaptı. Bazı Müslümanlar <b>Habeşistan</b>'a hicret etti. <b>Boykot</b> yılları ve ardından Hz. Hatice ile Ebû Tâlib'in vefat ettiği <b>Hüzün Yılı</b> yaşandı. Peygamberimiz Taif'e gitti, burada taşlandı ama beddua etmedi. <b>İsra ve Miraç</b> olayı yaşandı; beş vakit namaz farz kılındı.</p>")],
  [ex('İlk vahiy nerede ve hangi sureden gelmiştir?', ['Hira mağarası', 'Alak suresinin ilk beş ayeti'], 'Hira mağarasında, Alak suresinin ilk beş ayeti.'),
   ex('Hz. Hatice ve Ebû Tâlib\'in vefat ettiği yıla neden "Hüzün Yılı" denmiştir?', ['Peygamberimiz en büyük iki destekçisini kaybetti', 'Bu yüzden çok üzüldü'], 'Peygamberimiz en büyük destekçilerini kaybettiği için.')],
  [mc('Hz. Muhammed\'e ilk vahiy kaç yaşında geldi?', ['25', '40', '53', '63'], 1, '40.'),
   mc('İlk iman eden çocuk kimdir?', ['Hz. Ali', 'Hz. Ömer', 'Hz. Osman', 'Zeyd'], 0, 'Hz. Ali.'),
   mc('İlk inen ayetlerde verilen ilk emir hangisidir?', ['Oku', 'Yaz', 'Git', 'Bekle'], 0, 'Oku.'),
   dy('Beş vakit namaz Miraç\'ta farz kılınmıştır.', True, 'Miraç.'),
   dy('Peygamberimiz Taif\'te kendisini taşlayanlara beddua etmiştir.', False, 'Beddua etmedi.'),
   ka('Müslümanların ilk hicret ettiği ülke hangisidir?', ['habeşistan', 'habesistan', 'etiyopya'], 'Habeşistan.')]),
 konu(2, 'Medine dönemi', ['DKAB.6.4.3 Hicretin ve Medine döneminin önemini açıklar', 'DKAB.6.4.4 Peygamberimizin vefatını ve Veda Hutbesi\'ni özetler'], [
  ('Hicret ve Medine', "<p><b>622</b>'de Mekke'den Medine'ye yapılan göçe <b>hicret</b> denir; hicri takvim bu olayla başlar. Medine'de <b>Mescid-i Nebevi</b> yapıldı. Mekkeli göçmenlere <b>muhacir</b>, onlara kucak açan Medinelilere <b>ensar</b> denir; aralarında <b>kardeşlik</b> kuruldu. Eğitim için <b>Suffa</b> kuruldu.</p>"),
  ('Önemli olaylar', tablo(['Yıl', 'Olay'], ['624', 'Bedir Savaşı'], ['625', 'Uhud Savaşı'], ['627', 'Hendek Savaşı'], ['628', 'Hudeybiye Antlaşması'], ['630', 'Mekke\'nin fethi'], ['632', 'Veda Haccı, Veda Hutbesi ve Peygamberimizin vefatı']) +
   "<p>Veda Hutbesi'nde can, mal ve namus dokunulmazlığı, kadın haklarına saygı, insanların eşitliği vurgulandı.</p>")],
  [ex('Hicri takvim hangi olayı başlangıç kabul eder?', ['Mekke\'den Medine\'ye göç', '622 yılı'], 'Hicreti (622).'),
   ex('Ensar ve muhacir arasında kurulan kardeşlik neyi gösterir?', ['Medineliler malını paylaştı', 'Yardımlaşma ve dayanışma'], 'Yardımlaşma ve dayanışmayı.')],
  [mc('Mekke\'den Medine\'ye göç eden Müslümanlara ne denir?', ['Ensar', 'Muhacir', 'Ashab-ı Suffa', 'Müşrik'], 1, 'Muhacir.'),
   mc('Mekke hangi yıl fethedildi?', ['622', '624', '630', '632'], 2, '630.'),
   mc('Veda Hutbesi hangi olay sırasında okundu?', ['Veda Haccı', 'Bedir Savaşı', 'Hicret', 'Miraç'], 0, 'Veda Haccı.'),
   dy('Suffa, Medine\'de kurulan ilk eğitim yeridir.', True, 'Suffa.'),
   dy('Peygamberimiz 622 yılında vefat etmiştir.', False, '632.'),
   ka('Muhacirlere kucak açan Medineli Müslümanlara ne denir?', ['ensar', 'ensâr'], 'Ensar.')])],
 [ex('Peygamberimizin hayatını sırayla yazınız: Hicret – İlk vahiy – Mekke\'nin fethi – Doğum', ['Doğum 571', 'İlk vahiy 610', 'Hicret 622', 'Fetih 630'], 'Doğum (571) – İlk vahiy (610) – Hicret (622) – Mekke\'nin fethi (630)'),
  ex('Veda Hutbesi\'nde "Hiçbir Arap\'ın Arap olmayana üstünlüğü yoktur" ifadesi hangi ilkeyi vurgular?', ['Irk ve soy üstünlük sebebi değildir', 'İnsanların eşitliği'], 'İnsanların eşitliği ilkesini.')],
 [mc('İlk iman eden yetişkin erkek kimdir?', ['Hz. Ebû Bekir', 'Hz. Ali', 'Hz. Ömer', 'Hz. Hamza'], 0, 'Hz. Ebû Bekir.'),
  mc('Medine\'de yapılan ilk mescit hangisidir?', ['Mescid-i Haram', 'Mescid-i Nebevi', 'Mescid-i Aksa', 'Kubbetü\'s-Sahra'], 1, 'Mescid-i Nebevi.'),
  mc('Bedir Savaşı hangi yıl yapıldı?', ['624', '625', '627', '630'], 0, '624.'),
  mc('Peygamberimiz kaç yaşında vefat etti?', ['40', '53', '63', '70'], 2, '63.'),
  mc('Hangisi Mekke döneminde yaşanmıştır?', ['Hendek Savaşı', 'Taif yolculuğu', 'Mekke\'nin fethi', 'Hudeybiye'], 1, 'Taif.'),
  mc('İlk vahiy hangi mağarada geldi?', ['Sevr', 'Hira', 'Uhud', 'Kâbe'], 1, 'Hira.'),
  dy('Hudeybiye bir barış antlaşmasıdır.', True, 'Antlaşma.'),
  dy('Veda Hutbesi kadın haklarına saygıyı öğütler.', True, 'Kadın hakları.'),
  ka('Peygamberimizin bir gecede Mekke\'den Kudüs\'e, oradan göklere yükseltilmesine ne denir? (İsra ve ...)', ['miraç', 'mirac', 'isra ve miraç'], 'Miraç.'),
  kn('Hicret hangi yıl gerçekleşti?', ['622'], '622.')])

# ---------- Ünite 5: Temel Değerlerimiz ----------
unite(D, 5, 'Temel Değerlerimiz', 15, C(5, 4), [
 konu(1, 'Din ve temel değerler', ['DKAB.6.5.1 Dinin temel değerlerle ilişkisini açıklar', 'DKAB.6.5.2 Vatan sevgisi, bayrak ve istiklal değerlerinin önemini açıklar'], [
  ('Değer nedir?', "<p><b>Değer</b>, bir topluluğun doğru ve önemli kabul ettiği ilke ve inançlardır. İslam; <b>adalet, dürüstlük, merhamet, saygı, sevgi, sorumluluk, yardımlaşma</b> gibi değerleri öğütler.</p>" + tablo(['Değer', 'Ayet / hadisten örnek'], ['Adalet', '"Adaletli olun; bu takvaya daha yakındır." (Mâide, 8)'], ['Dürüstlük', '"Doğruluk iyiliğe götürür." (Hadis)'], ['Merhamet', '"Merhamet etmeyene merhamet edilmez." (Hadis)'])),
  ('Vatan, bayrak, istiklal', "<p><b>Vatan</b>; üzerinde yaşadığımız, bağımsızlığımızı koruduğumuz topraklardır. <b>Bayrak</b> bağımsızlığın, <b>ezan</b> ise İslam'ın sembolüdür. İstiklal Marşı'nda bayrak, ezan ve vatan sevgisi birlikte işlenir.</p><p class='not'>\"Şehit\": Allah yolunda, vatanı ve milleti için canını feda eden kişi. \"Gazi\": Bu uğurda savaşıp hayatta kalan kişi.</p>")],
  [ex('Bir öğrencinin bulduğu cüzdanı sahibine teslim etmesi hangi değere örnektir?', ['Başkasının hakkına saygı', 'Dürüstlük ve emanete riayet'], 'Dürüstlük (emanete riayet).'),
   ex('"Şehit" ile "gazi" arasındaki farkı açıklayınız.', ['Şehit: vatan için canını feda eden', 'Gazi: savaşıp hayatta kalan'], 'Şehit vatan için canını veren, gazi ise bu uğurda savaşıp hayatta kalan kişidir.')],
  [mc('Mâide suresi 8. ayette hangi değer öğütlenir?', ['Adalet', 'Cömertlik', 'Sabır', 'Temizlik'], 0, 'Adalet.'),
   mc('Bağımsızlığımızın sembolü hangisidir?', ['Bayrak', 'Saat', 'Kalem', 'Kitap'], 0, 'Bayrak.'),
   mc('"Merhamet etmeyene merhamet edilmez" hadisi hangi değerle ilgilidir?', ['Merhamet', 'Temizlik', 'Tasarruf', 'Çalışkanlık'], 0, 'Merhamet.'),
   dy('Vatan sevgisi temel değerlerimizdendir.', True, 'Vatan sevgisi.'),
   dy('Gazi, savaşta canını feda eden kişidir.', False, 'Bu şehittir.'),
   ka('Allah yolunda vatanı için canını feda eden kişiye ne denir?', ['şehit', 'sehit', 'şehid'], 'Şehit.')]),
 konu(2, 'Aile, yardımlaşma ve sorumluluk', ['DKAB.6.5.3 Aile ve akraba ilişkilerinin önemini açıklar', 'DKAB.6.5.4 Yardımlaşma, sorumluluk ve hak kavramlarını örneklerle açıklar'], [
  ('Aile ve akraba', "<p>İslam anne-babaya iyiliği Allah'a ibadetten hemen sonra anar: <i>\"Rabbin, yalnız kendisine ibadet etmenizi ve anne-babaya iyilik etmenizi emretti.\"</i> (İsrâ, 23). Akrabayı ziyaret etmeye ve gözetmeye <b>sıla-i rahim</b> denir.</p>"),
  ('Yardımlaşma ve hak', tablo(['Kavram', 'Açıklama'], ['Yardımlaşma', 'İhtiyaç sahiplerine maddi ve manevi destek olmak'], ['Sorumluluk', 'Üstlendiği görevi yerine getirmek'], ['Kul hakkı', 'Başkalarının hakları; sahibi helal etmedikçe affedilmez'], ['Komşu hakkı', '"Komşusu açken tok yatan bizden değildir." (Hadis)'])) ],
  [ex('Bayramda akrabaları ziyaret etmek hangi kavramla ifade edilir?', ['Akrabayı ziyaret etmek, gözetmek', 'Sıla-i rahim'], 'Sıla-i rahim'),
   ex('Okul kantininden aldığı ürünün parasını eksik ödeyen biri hangi hakkı çiğnemiş olur?', ['Başkasının hakkı', 'Kul hakkı'], 'Kul hakkını.')],
  [mc('Akraba ziyaretine ne denir?', ['Sıla-i rahim', 'Zekât', 'Sadaka', 'İtikâf'], 0, 'Sıla-i rahim.'),
   mc('İsrâ suresi 23. ayette Allah\'a ibadetten sonra ne emredilir?', ['Anne-babaya iyilik', 'Ticaret', 'Yolculuk', 'Spor'], 0, 'Anne-baba.'),
   mc('Hangisi kul hakkına örnektir?', ['Sıra bekleyenlerin önüne geçmek', 'Namaz kılmak', 'Oruç tutmak', 'Kitap okumak'], 0, 'Başkalarının hakkı.'),
   dy('Komşu hakkı İslam\'da önemlidir.', True, 'Komşu.'),
   dy('Kul hakkı, hak sahibi helal etmese de kendiliğinden affedilir.', False, 'Hak sahibinin helal etmesi gerekir.'),
   ka('Başkalarının hakkına ne ad verilir? (... hakkı)', ['kul hakkı', 'kul'], 'Kul hakkı.')])],
 [ex('İstiklal Marşı\'nda "Şüheda fışkıracak toprağı sıksan, şüheda!" dizesinde hangi değer vurgulanır?', ['Şüheda: şehitler', 'Vatan toprağı şehit kanıyla korunmuştur'], 'Vatan sevgisi ve şehitlik.'),
  ex('Sınıf başkanı olan Ayşe görevlerini aksatmadan yapıyor. Hangi değeri gösteriyor?', ['Üstlendiği görevi yerine getirmek'], 'Sorumluluk.')],
 [mc('Hangisi yardımlaşmaya örnektir?', ['Depremzedelere bağış yapmak', 'Sırayı bozmak', 'Yalan söylemek', 'Alay etmek'], 0, 'Yardımlaşma.'),
  mc('"Komşusu açken tok yatan bizden değildir." hadisi neyi vurgular?', ['Komşu hakkı ve yardımlaşma', 'Ticaret', 'Temizlik', 'Bilim'], 0, 'Komşu.'),
  mc('Hangisi İslam\'ın öğütlediği bir değer değildir?', ['Adalet', 'Kibir', 'Merhamet', 'Dürüstlük'], 1, 'Kibir.'),
  mc('İstiklal Marşı\'nın şairi kimdir?', ['Mehmet Âkif Ersoy', 'Yunus Emre', 'Namık Kemal', 'Ziya Gökalp'], 0, 'Mehmet Âkif.'),
  mc('Üstlendiği görevi yerine getirmek hangi değerdir?', ['Sorumluluk', 'Cömertlik', 'Sabır', 'Tevazu'], 0, 'Sorumluluk.'),
  mc('Anne-babaya iyilik ile ilgili ayet hangi suredendir?', ['İsrâ', 'Fatiha', 'Kevser', 'Nas'], 0, 'İsrâ 23.'),
  dy('Ezan, İslam\'ın sembollerindendir.', True, 'Ezan.'),
  dy('Değerler toplumun önemli ve doğru kabul ettiği ilkelerdir.', True, 'Değer.'),
  ka('Vatanı için savaşıp hayatta kalan kişiye ne denir?', ['gazi'], 'Gazi.'),
  ka('Bir topluluğun doğru ve önemli kabul ettiği ilkelere ne denir?', ['değer', 'değerler', 'deger'], 'Değer.')])
