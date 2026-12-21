"""ESKİ: Ünite yapısı artık tools/yaz_din_maarif.py ile Maarif programına göre düzenlenir; bu dosyayı yeniden çalıştırmayın.
8. sınıf Din Kültürü ve Ahlak Bilgisi (2018 programı) ünite kaynaklarını üretir: icerik/g8-din/uN.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yaz_g8_ing_ortak import tablo, mc, dy, ka, ex
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(f'{kok}/icerik/g8-din', exist_ok=True)
def kaydet(u):
    json.dump(u, open(f"{kok}/icerik/g8-din/u{u['no']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------- Ünite 1: Kader İnancı ----------------
kaydet({'no': 1, 'ad': 'Kader İnancı', 'saat': 7,
 'ciktilar': ['DKAB.8.1.1', 'DKAB.8.1.2', 'DKAB.8.1.3', 'DKAB.8.1.4', 'DKAB.8.1.5', 'DKAB.8.1.6'],
 'konular': [
  {'no': 1, 'ad': 'Kader, kaza ve evrendeki yasalar', 'ciktilar': ['DKAB.8.1.1 Kader ve kaza kavramlarını açıklar', 'DKAB.8.1.2 Evrendeki yasalar ile kader arasında ilişki kurar'],
   'anlatim': [
    {'b': 'Kader ve kaza', 'h': tablo(['Kavram', 'Anlamı'], ['Kader', "Allah'ın, olacak her şeyin zamanını, yerini ve özelliklerini ezelden bilmesi ve belirlemesi"], ['Kaza', "Kaderde belirlenen şeylerin zamanı gelince gerçekleşmesi"]) +
     "<p>Kader inancı, İslam'ın <b>iman esaslarından</b> biridir. Kaza kelimesi günlük dildeki \"trafik kazası\" anlamında değil, <b>gerçekleşme</b> anlamındadır.</p>"},
    {'b': 'Evrendeki yasalar', 'h': "<p>Allah evreni belli bir ölçü ve düzen içinde yaratmıştır. Bu düzeni sağlayan yasalara <b>sünnetullah</b> (Allah'ın yasaları) denir.</p>" + tablo(['Yasa türü', 'Örnek'], ['Fiziki yasalar', 'Yer çekimi, suyun 100 °C\'de kaynaması, gece ile gündüzün oluşması'], ['Biyolojik yasalar', 'Canlıların doğması, büyümesi, yaşlanması; bitkilerin fotosentez yapması'], ['Toplumsal yasalar', 'Adaletin toplumları ayakta tutması, haksızlığın toplumları çökertmesi'], ['Psikolojik yasalar', 'İnsanın sevinmesi, üzülmesi, korkması, öfkelenmesi']) +
     "<p>Bu yasalar değişmez; bilim insanları evreni bu düzen sayesinde inceleyebilir.</p>"}],
   'ornekler': [
    ex('"Su deniz seviyesinde 100 °C\'de kaynar." Bu örnek hangi tür yasaya girer?', ['Maddenin fiziksel davranışıyla ilgili', 'Değişmeyen doğa olayı'], 'Fiziki yasa'),
    ex('Kader ile kaza arasındaki ilişkiyi bir cümleyle açıklayınız.', ['Kader: Allah\'ın ezelde bilmesi ve belirlemesi', 'Kaza: zamanı gelince gerçekleşmesi'], 'Kaderde belirlenen şeyin zamanı gelince gerçekleşmesine kaza denir.')],
   'test': [
    mc("Allah'ın olacak her şeyi ezelden bilip belirlemesine ne denir?", ['Kaza', 'Kader', 'Tevekkül', 'Ecel'], 1, 'Tanım kadere aittir.'),
    mc('Hangisi <b>biyolojik</b> bir yasaya örnektir?', ['Yer çekimi', 'Bitkilerin fotosentez yapması', 'Adaletin toplumu ayakta tutması', 'Mevsimlerin oluşması'], 1, 'Canlılarla ilgili yasa biyolojiktir.'),
    mc('"Haksızlığın yaygınlaştığı toplumlar zamanla çöker." Bu cümle hangi yasayla ilgilidir?', ['Fiziki', 'Biyolojik', 'Toplumsal', 'Kimyasal'], 2, 'Toplum hayatıyla ilgili yasadır.'),
    dy('Kader inancı İslam\'ın iman esaslarından biridir.', True, 'Âmentü\'de "kadere, hayır ve şerrin Allah\'tan olduğuna iman" yer alır.'),
    dy('Kaza kavramı din kültüründe "trafik kazası" anlamında kullanılır.', False, 'Kaza, kaderin gerçekleşmesi anlamındadır.'),
    ka("Evrendeki değişmeyen yasalara verilen ad nedir? (Allah'ın yasaları)", ['sünnetullah', 'sunnetullah'], 'Sünnetullah = Allah\'ın evrendeki yasaları.')]},
  {'no': 2, 'ad': 'İnsan iradesi ve kaderle ilgili kavramlar', 'ciktilar': ['DKAB.8.1.3 İnsanın ihtiyari davranışları ile kader arasında ilişki kurar', 'DKAB.8.1.4 Kaderle ilgili kavramları açıklar'],
   'anlatim': [
    {'b': 'İnsanın iradesi', 'h': "<p>Allah insana akıl ve <b>irade</b> (seçme özgürlüğü) vermiştir. İnsan, kendi isteğiyle yaptığı davranışlardan sorumludur.</p>" + tablo(['Kavram', 'Açıklama'], ["Külli irade", "Allah'ın her şeyi kapsayan sınırsız iradesi"], ["Cüz'i irade", "İnsana verilmiş sınırlı seçme gücü"], ["İhtiyari davranış", "İnsanın kendi isteğiyle yaptığı davranış (ders çalışmak, yalan söylememek)"], ["Iztırari davranış", "İnsanın elinde olmayan durum (boy, göz rengi, doğduğu yer, kalp atışı)"]) +
     "<p>İnsan yalnızca <b>ihtiyari</b> davranışlarından sorumludur. \"Kaderimde varmış\" diyerek kötü davranışlarını kadere yüklemek doğru değildir.</p>"},
    {'b': 'Kaderle ilgili kavramlar', 'h': tablo(['Kavram', 'Anlamı'], ['Ecel', 'Canlının hayatının sona ermesi, ölüm vakti'], ['Ömür', 'Doğumla ölüm arasındaki süre'], ['Rızık', "Allah'ın canlılara verdiği her türlü nimet (yiyecek, bilgi, sağlık…)"], ['Tevekkül', "Gereken bütün çabayı gösterdikten sonra sonucu Allah'a bırakmak"], ['Hayır / Şer', 'İyilik / kötülük'], ['Afet', 'Deprem, sel gibi büyük zararlara yol açan olaylar']) +
     "<p class='not'>Tevekkül, çalışmadan beklemek değildir. Önce <b>çaba</b>, sonra <b>dua ve tevekkül</b> gelir. \"Deveni bağla, sonra tevekkül et.\" (Hadis)</p>"}],
   'ornekler': [
    ex('Hangisi ihtiyari davranıştır: göz rengimiz mi, kitap okumamız mı?', ['Göz rengi elimizde değil → ıztırari', 'Kitap okumak isteğimize bağlı → ihtiyari'], 'Kitap okumak ihtiyari davranıştır.'),
    ex('Sınava hiç çalışmayan Emre "Allah\'a tevekkül ettim" diyor. Bu davranış doğru mu?', ['Tevekkül, çabadan sonra gelir', 'Emre gereken çabayı göstermemiş'], 'Doğru değil; tevekkül çalıştıktan sonra sonucu Allah\'a bırakmaktır.')],
   'test': [
    mc('Hangisi <b>ıztırari</b> (insanın elinde olmayan) bir durumdur?', ['Ders çalışmak', 'Yardım etmek', 'Kalbin atması', 'Doğru söylemek'], 2, 'Kalp atışı insanın iradesine bağlı değildir.'),
    mc('"Gereken bütün çabayı gösterip sonucu Allah\'a bırakmak" hangi kavramdır?', ['Rızık', 'Tevekkül', 'Ecel', 'Afet'], 1, 'Tevekkülün tanımıdır.'),
    mc("İnsanın sınırlı seçme gücüne ne ad verilir?", ["Külli irade", "Cüz'i irade", 'Kaza', 'Ömür'], 1, "Cüz'i irade: sınırlı irade."),
    dy('İnsan, iradesi dışında gerçekleşen olaylardan sorumlu tutulmaz.', True, 'Sorumluluk yalnızca ihtiyari davranışlar içindir.'),
    dy('Rızık yalnızca yiyecek ve içecekten ibarettir.', False, 'Bilgi, sağlık, aile gibi tüm nimetler rızıktır.'),
    ka('Canlının hayatının sona erdiği vakte ne denir?', ['ecel'], 'Ecel = ölüm vakti.')]},
  {'no': 3, 'ad': 'Hz. Musa (a.s.) ve Ayetel Kürsi', 'ciktilar': ['DKAB.8.1.5 Hz. Musa\'nın hayatını ana hatlarıyla tanır', 'DKAB.8.1.6 Ayetel Kürsi\'yi okur, anlamını yorumlar'],
   'anlatim': [
    {'b': 'Hz. Musa (a.s.)', 'h': "<ul><li>Mısır'da doğdu. Firavun'un İsrailoğullarına zulmettiği bir dönemde yaşadı.</li><li>Allah ona <b>Tur Dağı</b>'nda peygamberlik verdi; kardeşi <b>Hz. Harun</b> da ona yardımcı oldu.</li><li>Kendisine <b>Tevrat</b> indirildi.</li><li>Firavun'u tek Allah'a imana çağırdı; asasının yılana dönüşmesi gibi mucizeler gösterdi.</li><li>İsrailoğullarını Mısır'dan çıkardı; deniz yarıldı, Firavun ve ordusu boğuldu.</li></ul><p>Kıssadan çıkan dersler: zulme karşı sabır, Allah'a güven (tevekkül), hakkı korkmadan söylemek.</p>"},
    {'b': 'Ayetel Kürsi (Bakara suresi, 255. ayet)', 'h': "<p>Ayetel Kürsi, Allah'ın sıfatlarını anlatan önemli bir ayettir. Anlamından bazı bölümler:</p><ul><li>Allah, O'ndan başka ilah yoktur. Diridir (<b>Hay</b>), her şeyi ayakta tutandır (<b>Kayyum</b>).</li><li>O'nu ne uyuklama ne de uyku tutar.</li><li>Göklerde ve yerde ne varsa O'nundur.</li><li>O, kullarının önündekileri ve arkalarındakileri bilir.</li><li>O'nun kürsüsü gökleri ve yeri kaplar; onları korumak O'na ağır gelmez.</li></ul><p>Ana fikir: Allah'ın bilgisi, gücü ve hükümranlığı sınırsızdır; bu durum kader inancıyla ilişkilidir.</p>"}],
   'ornekler': [
    ex('Ayetel Kürsi hangi surede ve kaçıncı ayettir?', ['Kur\'an\'ın en uzun suresi Bakara\'dadır', '255. ayet'], 'Bakara suresi, 255. ayet'),
    ex('Hz. Musa\'nın kıssasından çıkarılabilecek bir değer yazınız.', ['Firavun\'un zulmüne karşı hakkı savundu', 'Allah\'a güvendi ve sabretti'], 'Zulme karşı sabretmek ve Allah\'a güvenmek (tevekkül).')],
   'test': [
    mc('Hz. Musa\'ya indirilen kutsal kitap hangisidir?', ['Zebur', 'İncil', 'Tevrat', "Kur'an-ı Kerim"], 2, 'Hz. Musa\'ya Tevrat indirilmiştir.'),
    mc('Hz. Musa\'nın peygamberlik görevinde ona yardımcı olan kardeşi kimdir?', ['Hz. Harun', 'Hz. Yusuf', 'Hz. Şuayb', 'Hz. Yakup'], 0, 'Kardeşi Hz. Harun\'dur.'),
    mc('Ayetel Kürsi\'de Allah\'ın "her şeyi ayakta tutan" anlamındaki ismi hangisidir?', ['Hay', 'Kayyum', 'Rahman', 'Kerim'], 1, 'Kayyum: her şeyi ayakta tutan, yöneten.'),
    dy('Ayetel Kürsi\'de Allah\'ı uyuklama ve uykunun tutmadığı bildirilir.', True, 'Ayetin anlamında geçer.'),
    mc('Hz. Musa\'nın mücadele ettiği zalim hükümdar kimdir?', ['Nemrut', 'Firavun', 'Ebu Cehil', 'Karun'], 1, 'Hz. Musa Firavun\'a karşı mücadele etti.'),
    ka('Ayetel Kürsi Bakara suresinin kaçıncı ayetidir? (rakamla)', ['255'], 'Bakara 255.')]}],
 'ornekler': [
  ex('"Okula geç kalan Ali, \'Kaderimde geç kalmak varmış\' diyor." Bu düşünceyi değerlendiriniz.', ['Geç kalmak, Ali\'nin iradesine bağlı (ihtiyari) bir durumdur', 'İnsan ihtiyari davranışlarından sorumludur', 'Kendi hatasını kadere yüklemek yanlıştır'], 'Yanlıştır; Ali kendi iradesiyle yaptığı davranıştan sorumludur.'),
  ex('Evrendeki düzen ile bilimsel çalışmalar arasında nasıl bir ilişki vardır?', ['Evrendeki yasalar değişmez', 'Bilim insanları bu yasaları gözlemleyip keşfeder', 'Düzen olmasaydı bilim yapılamazdı'], 'Evrendeki değişmeyen yasalar sayesinde bilim insanları doğayı inceleyip keşifler yapabilir.')],
 'test': [
  mc('Hangisi kaza kavramını doğru açıklar?', ['Allah\'ın her şeyi ezelden bilmesi', 'Kaderde belirlenenlerin zamanı gelince gerçekleşmesi', 'İnsanın seçme gücü', 'Ölüm vakti'], 1, 'Kaza: gerçekleşme.'),
  mc('Hangisi insanın <b>sorumlu tutulduğu</b> bir davranıştır?', ['Boyunun uzun olması', 'Doğduğu şehir', 'Arkadaşına yalan söylemesi', 'Göz renginin kahverengi olması'], 2, 'Yalan söylemek ihtiyari bir davranıştır.'),
  mc('"Deveni bağla, sonra tevekkül et." hadisi hangi tutumu öğütler?', ['Hiç çalışmadan beklemeyi', 'Önce tedbir alıp sonra Allah\'a güvenmeyi', 'Her şeyi şansa bırakmayı', 'Sorumluluktan kaçmayı'], 1, 'Önce çaba, sonra tevekkül.'),
  mc('"Mevsimlerin düzenli olarak birbirini izlemesi" hangi yasaya örnektir?', ['Fiziki', 'Toplumsal', 'Psikolojik', 'Ahlaki'], 0, 'Dünyanın hareketleriyle ilgili fiziki bir yasadır.'),
  dy('Deprem gibi afetlerden korunmak için tedbir almak kader inancına aykırıdır.', False, 'Tedbir almak İslam\'ın öğüdüdür; sağlam bina yapmak bir sorumluluktur.'),
  mc('Hz. Musa\'ya peygamberlik hangi dağda verilmiştir?', ['Hira', 'Sevr', 'Tur', 'Uhud'], 2, 'Tur Dağı.'),
  mc('Hangisi rızık kapsamına <b>girmez</b>?', ['Sağlık', 'Bilgi', 'Yiyecek', 'Başkasının hakkı'], 3, 'Haksız yere alınan başkasının hakkı helal rızık değildir.'),
  mc('Ayetel Kürsi\'nin ana konusu nedir?', ['Allah\'ın sıfatları ve hükümranlığı', 'Namazın kılınışı', 'Peygamber kıssaları', 'Zekâtın verileceği yerler'], 0, 'Ayet, Allah\'ın sıfatlarını anlatır.'),
  ka("Allah'ın sınırsız iradesine ne ad verilir? (iki kelime)", ['külli irade', 'kulli irade'], 'Külli irade.'),
  dy('İnsanın iyi veya kötü davranışı seçme özgürlüğü vardır.', True, "Allah insana cüz'i irade vermiştir.")]})

# ---------------- Ünite 2: Zekât ve Sadaka ----------------
kaydet({'no': 2, 'ad': 'Zekât ve Sadaka', 'saat': 7,
 'ciktilar': ['DKAB.8.2.1', 'DKAB.8.2.2', 'DKAB.8.2.3', 'DKAB.8.2.4', 'DKAB.8.2.5', 'DKAB.8.2.6'],
 'konular': [
  {'no': 1, 'ad': "İslam'ın paylaşma ve yardımlaşmaya verdiği önem; zekât", 'ciktilar': ['DKAB.8.2.1 İslam\'ın paylaşma ve yardımlaşmaya önem verdiğini fark eder', 'DKAB.8.2.2 Zekâtın kimlere farz olduğunu ve şartlarını açıklar'],
   'anlatim': [
    {'b': 'Zekât nedir?', 'h': "<p><b>Zekât</b>, dinen zengin sayılan Müslümanın malının belli bir kısmını, Allah rızası için ihtiyaç sahiplerine vermesidir. İslam'ın beş şartından biridir ve <b>mali bir ibadettir</b>.</p><p>Kelime anlamı: <i>artma, bereket, temizlenme</i>.</p>"},
    {'b': 'Zekâtın farz olmasının şartları', 'h': tablo(['Şart', 'Açıklama'], ['Müslüman olmak', 'Gayrimüslime zekât farz değildir'], ['Akıllı ve ergen (buluğ çağına girmiş) olmak', 'Akıl hastası ve çocuklar sorumlu değildir (Hanefi görüşü)'], ['Nisap miktarı mala sahip olmak', 'Temel ihtiyaçlar ve borçlar dışında en az 80,18 g altın veya değerinde mal'], ['Malın üzerinden bir yıl geçmesi', 'Kameri (hicri) takvime göre'], ['Malın artıcı (nema) özellikte olması', 'Para, altın, ticaret malı, hayvan gibi']) +
     "<p>Para, altın ve ticaret mallarının zekâtı <b>kırkta bir</b> ({{1/40}}), yani <b>%2,5</b> oranındadır. Toprak ürünlerinin zekâtına <b>öşür</b> denir.</p>"}],
   'ornekler': [
    ex('Nisap miktarının üstünde 40 000 TL birikimi olan ve üzerinden bir yıl geçen bir kişi ne kadar zekât verir?', ['Oran kırkta birdir', '40 000 ÷ 40 = 1000'], '1000 TL'),
    ex('Zekât neden "mali ibadet" olarak adlandırılır?', ['Namaz bedenle yapılır', 'Zekât malla yapılır'], 'Çünkü mal ile yerine getirilir.')],
   'test': [
    mc('Para ve ticaret mallarının zekât oranı nedir?', ['Onda bir', 'Yirmide bir', 'Kırkta bir', 'Yüzde bir'], 2, 'Kırkta bir = %2,5.'),
    mc('Toprak ürünlerinden verilen zekâta ne ad verilir?', ['Fitre', 'Öşür', 'Sadaka-i cariye', 'Kurban'], 1, 'Öşür toprak ürünlerinin zekâtıdır.'),
    mc('Hangisi zekâtın farz olma şartlarından <b>değildir</b>?', ['Müslüman olmak', 'Nisap miktarı mala sahip olmak', 'Malın üzerinden bir yıl geçmesi', 'Hacca gitmiş olmak'], 3, 'Hac zekât için şart değildir.'),
    dy('Zekât İslam\'ın beş şartından biridir.', True, 'Kelime-i şehadet, namaz, oruç, zekât, hac.'),
    mc('"Zekât" kelimesinin sözlük anlamı hangisidir?', ['Bereket, artma, temizlenme', 'Dua etmek', 'Yolculuk', 'Bağışlanma'], 0, 'Zekât: artma, temizlenme.'),
    ka('80 000 TL için verilmesi gereken zekât kaç TL\'dir? (kırkta bir)', ['2000'], '80 000 ÷ 40 = 2000.')]},
  {'no': 2, 'ad': 'Zekât verilecek yerler, sadaka ve fitre', 'ciktilar': ['DKAB.8.2.3 Zekâtın verileceği yerleri açıklar', 'DKAB.8.2.4 Sadakanın önemini ve çeşitlerini fark eder'],
   'anlatim': [
    {'b': 'Zekât kimlere verilir? (Tevbe suresi, 60. ayet)', 'h': "<ol><li>Fakirler</li><li>Yoksullar (miskinler)</li><li>Zekât toplamakla görevli olanlar</li><li>Kalpleri İslam'a ısındırılmak istenenler</li><li>Esaret altında olanlar (köleler)</li><li>Borçlular</li><li>Allah yolunda olanlar</li><li>Yolda kalmışlar</li></ol><p class='not'>Kişi zekâtını <b>anne-babasına, dede-ninesine, çocuklarına, torunlarına ve eşine</b> veremez; çünkü bunların bakımı zaten onun sorumluluğundadır. <b>Kardeşlere</b> ve diğer akrabalara verilebilir.</p>"},
    {'b': 'Sadaka ve fitre', 'h': tablo(['Kavram', 'Açıklama'], ['Sadaka', "Allah rızası için gönüllü olarak yapılan her türlü yardım. Güler yüz, yoldaki engeli kaldırmak da sadakadır."], ['Sadaka-i cariye', 'Sevabı sürekli devam eden sadaka: çeşme, okul, kütüphane yaptırmak, faydalı bilgi bırakmak'], ['Fitre (sadaka-i fıtr)', 'Ramazan ayında, bayram namazından önce verilmesi gereken sadaka; durumu iyi olan her Müslüman kendisi ve bakmakla yükümlü olduğu kişiler için verir'])}],
   'ornekler': [
    ex('Ayşe Hanım zekâtını kardeşine verebilir mi, annesine verebilir mi?', ['Kardeşe zekât verilebilir', 'Anne-babaya verilemez; onların bakımı zaten çocukların sorumluluğundadır'], 'Kardeşine verebilir, annesine veremez.'),
    ex('Bir köye okul yaptıran kişinin bu davranışı hangi kavramla ilgilidir?', ['Okuldan insanlar yıllarca faydalanır', 'Sevabı süren sadaka'], 'Sadaka-i cariye')],
   'test': [
    mc('Zekât verilecek yerler hangi surede bildirilmiştir?', ['Fatiha', 'Tevbe', 'Asr', 'Kâfirûn'], 1, 'Tevbe suresi 60. ayet.'),
    mc('Kişi zekâtını aşağıdakilerden hangisine <b>verebilir</b>?', ['Babasına', 'Eşine', 'Kardeşine', 'Çocuğuna'], 2, 'Kardeşe zekât verilebilir.'),
    mc('Ramazan bayramı namazından önce verilmesi gereken sadakaya ne denir?', ['Öşür', 'Fitre', 'Kurban', 'Nisap'], 1, 'Fitre (sadaka-i fıtr).'),
    dy('Güler yüz göstermek de bir sadakadır.', True, 'Hadis: "Kardeşine güler yüz göstermen sadakadır."'),
    mc('Hangisi sadaka-i cariyeye örnektir?', ['Bir yoksula yemek vermek', 'Halkın kullanacağı bir çeşme yaptırmak', 'Komşuya selam vermek', 'Oruç tutmak'], 1, 'Çeşme yıllarca kullanılır; sevabı devam eder.'),
    ka('Zekât verilecek yerlerin sayısı kaçtır? (rakamla)', ['8'], 'Tevbe 60\'ta sekiz sınıf sayılır.')]},
  {'no': 3, 'ad': 'Hz. Şuayb (a.s.) ve Mâûn suresi', 'ciktilar': ['DKAB.8.2.5 Hz. Şuayb\'ın hayatını ana hatlarıyla tanır', 'DKAB.8.2.6 Mâûn suresini okur, anlamını yorumlar'],
   'anlatim': [
    {'b': 'Hz. Şuayb (a.s.)', 'h': "<p>Hz. Şuayb, <b>Medyen</b> halkına gönderilmiş bir peygamberdir. Medyen halkı ticaretle uğraşıyor, <b>ölçü ve tartıda hile</b> yapıyordu.</p><p>Hz. Şuayb onları tek Allah'a inanmaya, <b>ölçüyü ve tartıyı tam yapmaya</b>, insanların hakkını yememeye çağırdı. Halk onu dinlemedi ve helak oldu.</p><p>Ders: Ticarette dürüstlük, kul hakkına saygı.</p>"},
    {'b': 'Mâûn suresi (107. sure, 7 ayet)', 'h': "<p>Anlamı: \"Dini yalanlayanı gördün mü? İşte o, yetimi itip kakar. Yoksulu doyurmaya teşvik etmez. Yazıklar olsun o namaz kılanlara ki onlar namazlarını ciddiye almazlar. Onlar gösteriş yaparlar ve <b>en küçük yardımı</b> bile engellerler.\"</p><p>Ana fikir: Gerçek inanç, ibadetle birlikte <b>yardımlaşmayı</b> ve <b>ihtiyaç sahiplerini gözetmeyi</b> gerektirir.</p>"}],
   'ornekler': [
    ex('Mâûn suresine göre dini yalanlayan kişinin iki özelliğini yazınız.', ['Yetimi itip kakar', 'Yoksulu doyurmaya teşvik etmez'], 'Yetimi itip kakar; yoksulu doyurmaya teşvik etmez.'),
    ex('Bir manavın terazisini eksik tartacak şekilde ayarlaması hangi peygamberin uyarısıyla ilgilidir?', ['Ölçü ve tartıda hile', 'Medyen halkı bu hatayı yapıyordu'], 'Hz. Şuayb')],
   'test': [
    mc('Hz. Şuayb hangi topluma gönderilmiştir?', ['Medyen', 'Mısır', 'Ad', 'Semud'], 0, 'Medyen halkına.'),
    mc('Medyen halkının en belirgin kötü davranışı neydi?', ['Ölçü ve tartıda hile yapmak', 'Puta tapmamak', 'Çok yardım etmek', 'Tarım yapmak'], 0, 'Ticarette hile yapıyorlardı.'),
    mc('Mâûn suresinin ana konusu hangisidir?', ['Yardımlaşma ve ihtiyaç sahiplerini gözetme', 'Kâbe\'nin yapılışı', 'Ahiret günü', 'Abdestin alınışı'], 0, 'Sure yardımlaşmayı vurgular.'),
    dy('Mâûn suresinde gösteriş için ibadet edenler eleştirilir.', True, '"Onlar gösteriş yaparlar."'),
    mc('Mâûn suresi kaç ayettir?', ['3', '5', '6', '7'], 3, 'Mâûn suresi 7 ayettir.'),
    ka('Mâûn suresi Kur\'an\'ın kaçıncı suresidir? (rakamla)', ['107'], '107. sure.')]}],
 'ornekler': [
  ex('Zekât ve sadakanın topluma iki faydasını yazınız.', ['Zengin ile yoksul arasındaki uçurumu azaltır', 'Kardeşlik ve dayanışma duygularını güçlendirir'], 'Gelir farkını azaltır; toplumda sevgi ve dayanışmayı artırır.'),
  ex('Zekât ile sadaka arasındaki fark nedir?', ['Zekât: şartları taşıyan kişiye farz, oranı belli', 'Sadaka: gönüllü, miktarı ve kişisi sınırsız'], 'Zekât belirli şartlarda farzdır ve oranı bellidir; sadaka gönüllüdür ve herkes verebilir.')],
 'test': [
  mc('Hangisi zekâtın topluma faydalarından <b>biri değildir</b>?', ['Yardımlaşmayı artırması', 'Kıskançlığı azaltması', 'Gelir farkını azaltması', 'Bencilliği artırması'], 3, 'Zekât bencilliği azaltır.'),
  mc('Zekât verilecek yerlerden "yolda kalmış" ifadesi neyi anlatır?', ['Memleketinde zengin olsa da yolculukta parasız kalan kişi', 'Hiç malı olmayan kişi', 'Zekât memuru', 'Borçlu kişi'], 0, 'İbnüssebil: yolda kalmış kişi.'),
  mc('Fitre ne zaman verilir?', ['Kurban bayramında', 'Ramazan ayında, bayram namazından önce', 'Hicri yılbaşında', 'Kandil gecelerinde'], 1, 'Ramazan bayramından önce verilir.'),
  mc('"İki gününü eşit geçiren zarardadır." Hangi değerle ilgilidir?', ['Zamanı iyi değerlendirmek', 'Zekât', 'Ölçü ve tartı', 'Fitre'], 0, 'Kendini sürekli geliştirmeyi öğütler.'),
  dy('Zekât yalnızca para olarak verilebilir.', False, 'Zekât para dışında mal olarak da verilebilir.'),
  mc('Hz. Şuayb kıssasından çıkarılabilecek temel ders hangisidir?', ['Ticarette dürüstlük', 'Denizde yolculuk', 'Rüya yorumu', 'Hendek kazmak'], 0, 'Ölçü ve tartıyı tam yapmak.'),
  mc('Nisap miktarı mala sahip olan kişi için hangisi söylenebilir?', ['Dinen zengin sayılır', 'Fakirdir', 'Zekât alabilir', 'Borçludur'], 0, 'Nisaba sahip olan dinen zengindir.'),
  mc('Mâûn suresinde "en küçük yardımı engelleyenler" ifadesiyle anlatılmak istenen nedir?', ['Paylaşmaktan kaçınan cimrilik', 'Çok çalışmak', 'Namaz kılmak', 'Ticaret yapmak'], 0, 'Cimrilik eleştirilir.'),
  ka('Toprak ürünlerinden verilen zekâtın adı nedir?', ['öşür', 'ösür', 'osur'], 'Öşür.'),
  dy('Kişi zekâtını torununa veremez.', True, 'Torunlara zekât verilmez.')]})

# ---------------- Ünite 3: Din ve Hayat ----------------
kaydet({'no': 3, 'ad': 'Din ve Hayat', 'saat': 7,
 'ciktilar': ['DKAB.8.3.1', 'DKAB.8.3.2', 'DKAB.8.3.3', 'DKAB.8.3.4'],
 'konular': [
  {'no': 1, 'ad': 'Din, birey ve toplum; dinin korunmasını istediği temel değerler', 'ciktilar': ['DKAB.8.3.1 Dinin bireysel ve toplumsal etkilerini fark eder', 'DKAB.8.3.2 Dinin korunmasını emrettiği temel değerleri açıklar'],
   'anlatim': [
    {'b': 'Dinin bireye ve topluma etkisi', 'h': "<ul><li><b>Bireye</b>: Hayatı anlamlandırır, iç huzur ve güven verir, ahlaklı olmaya yönlendirir, zorluklara karşı sabır ve umut kazandırır.</li><li><b>Topluma</b>: Yardımlaşma ve dayanışmayı artırır, toplumsal barışı güçlendirir; bayramlar, düğünler, cenazeler gibi ortak değerler oluşturur.</li></ul>"},
    {'b': 'Beş temel değer', 'h': "<p>İslam dini, insanın ve toplumun mutluluğu için beş temel değerin korunmasını ister:</p>" + tablo(['Değer', 'Korunması için örnek davranış', 'Zarar veren davranış'], ['Can', 'Sağlığa dikkat etmek, trafik kurallarına uymak', 'Cana kıymak, şiddet'], ['Akıl', 'Okumak, öğrenmek', 'Alkol, uyuşturucu, kumar'], ['Nesil (aile)', 'Aileyi korumak, evliliğe önem vermek', 'Aileyi dağıtan davranışlar'], ['Mal', 'Helal kazanç, israf etmemek', 'Hırsızlık, gasp, rüşvet'], ['Din', 'İnanç ve ibadet özgürlüğüne saygı', 'İnancından dolayı birini dışlamak'])}],
   'ornekler': [
    ex('"Emniyet kemeri takmak" hangi temel değerin korunmasıyla ilgilidir?', ['Kazalarda hayatı korur', 'Can'], 'Can (hayat)'),
    ex('Uyuşturucunun yasaklanması öncelikle hangi değeri korumaya yöneliktir?', ['Uyuşturucu zihni ve bilinci bozar', 'Akıl'], 'Akıl')],
   'test': [
    mc('Hangisi dinin korunmasını emrettiği beş temel değerden <b>biri değildir</b>?', ['Can', 'Akıl', 'Mal', 'Şöhret'], 3, 'Şöhret bu değerler arasında yer almaz.'),
    mc('Hırsızlığın yasaklanması hangi değeri korur?', ['Mal', 'Nesil', 'Akıl', 'Din'], 0, 'Başkasının malını korur.'),
    mc('Hangisi dinin <b>topluma</b> etkilerinden biridir?', ['Yardımlaşmayı artırması', 'İnsanı yalnızlaştırması', 'Paylaşmayı azaltması', 'Kavgaları artırması'], 0, 'Din dayanışmayı güçlendirir.'),
    dy('Din, insanın hayatı anlamlandırmasına yardımcı olur.', True, 'Bireysel etkilerinden biridir.'),
    mc('Kitap okumak ve öğrenmek hangi değeri geliştirir?', ['Akıl', 'Mal', 'Nesil', 'Can'], 0, 'Akıl beslenir ve gelişir.'),
    ka('Dinin korunmasını istediği temel değer sayısı kaçtır? (rakamla)', ['5'], 'Din, can, akıl, nesil, mal.')]},
  {'no': 2, 'ad': 'Hz. Yusuf (a.s.) ve Asr suresi', 'ciktilar': ['DKAB.8.3.3 Hz. Yusuf\'un hayatını ana hatlarıyla tanır', 'DKAB.8.3.4 Asr suresini okur, anlamını yorumlar'],
   'anlatim': [
    {'b': 'Hz. Yusuf (a.s.)', 'h': "<ul><li>Babası <b>Hz. Yakup</b>'tur. Kardeşleri onu kıskanıp <b>kuyuya</b> attı.</li><li>Bir kervan onu buldu ve <b>Mısır</b>'a götürdü.</li><li>Haksız yere suçlanarak <b>zindana</b> atıldı; orada da dürüstlüğünü ve sabrını korudu.</li><li><b>Rüya yorumlama</b> yeteneği sayesinde hükümdarın rüyasını yorumladı (7 bolluk, 7 kıtlık yılı).</li><li>Mısır'ın hazinesinden sorumlu yönetici oldu; kıtlık yıllarında halkı açlıktan kurtardı.</li><li>Kardeşlerini <b>affetti</b> ve ailesine kavuştu.</li></ul><p>Kur'an bu kıssayı \"kıssaların en güzeli\" (<b>ahsenü'l-kasas</b>) olarak anar.</p>"},
    {'b': 'Asr suresi (103. sure, 3 ayet)', 'h': "<p>Anlamı: \"Asra (zamana) yemin olsun ki insan gerçekten ziyandadır. Ancak iman edenler, salih amel işleyenler, birbirlerine <b>hakkı</b> tavsiye edenler ve birbirlerine <b>sabrı</b> tavsiye edenler başka.\"</p>" + tablo(['Ziyandan kurtulmanın yolları'], ['İman etmek'], ['Salih amel (iyi işler) yapmak'], ['Hakkı tavsiye etmek'], ['Sabrı tavsiye etmek'])}],
   'ornekler': [
    ex('Hz. Yusuf\'un kardeşlerine karşı tutumundan hangi değeri öğreniriz?', ['Kardeşleri ona kötülük etmişti', 'O ise onları affetti'], 'Affedici olmak (bağışlama)'),
    ex('Asr suresine göre insanı ziyandan kurtaran dört özellik nedir?', ['Suredeki "ancak" ifadesinden sonra sayılanlar'], 'İman, salih amel, hakkı tavsiye, sabrı tavsiye')],
   'test': [
    mc('Hz. Yusuf\'un babası kimdir?', ['Hz. Yakup', 'Hz. İbrahim', 'Hz. Musa', 'Hz. Şuayb'], 0, 'Babası Hz. Yakup\'tur.'),
    mc('Hz. Yusuf\'un sahip olduğu özel yetenek hangisidir?', ['Rüya yorumlamak', 'Demiri yumuşatmak', 'Gemi yapmak', 'Hayvanlarla konuşmak'], 0, 'Rüya yorumladı.'),
    mc('Asr suresinde kendisine yemin edilen şey nedir?', ['Zaman', 'Güneş', 'Ay', 'İncir'], 0, 'Asr = zaman, çağ.'),
    dy('Kur\'an, Hz. Yusuf kıssasını "kıssaların en güzeli" olarak anar.', True, 'Ahsenü\'l-kasas.'),
    mc('Hz. Yusuf hükümdarın rüyasını nasıl yorumladı?', ['7 yıl bolluk, ardından 7 yıl kıtlık olacak', 'Savaş çıkacak', 'Deniz yarılacak', 'Tufan olacak'], 0, 'Bolluk ve kıtlık yılları.'),
    ka('Asr suresi kaç ayettir? (rakamla)', ['3'], 'Asr suresi 3 ayettir.')]}],
 'ornekler': [
  ex('"Okul bahçesindeki ağaçlara zarar vermemek" davranışını dinin temel değerleri ve toplumsal sorumlulukla ilişkilendiriniz.', ['Ağaçlar herkesin ortak malıdır', 'Ortak mala zarar vermek kul hakkıdır', 'Mal değerinin korunmasıyla ilgilidir'], 'Ortak malı korumak "mal" değerinin korunmasıdır ve kul hakkına saygıdır.'),
  ex('Hz. Yusuf\'un hayatında sabrın önemini gösteren iki olay yazınız.', ['Kuyuya atılması', 'Haksız yere zindana atılması'], 'Kuyuya atıldığında ve haksız yere zindana atıldığında sabretmesi.')],
 'test': [
  mc('Kumarın yasaklanması öncelikle hangi değeri korumaya yöneliktir?', ['Mal', 'Din', 'Nesil', 'Can'], 0, 'Kumar malın haksız yere kaybına yol açar.'),
  mc('Hz. Yusuf\'u kuyuya atanlar kimlerdi?', ['Kardeşleri', 'Firavun\'un askerleri', 'Medyen halkı', 'Kervancılar'], 0, 'Onu kıskanan kardeşleri.'),
  mc('Asr suresine göre hangisi ziyandan kurtulmanın yollarından <b>değildir</b>?', ['İman etmek', 'Salih amel işlemek', 'Sabrı tavsiye etmek', 'Çok mal biriktirmek'], 3, 'Mal biriktirmek suredeki dört özellik arasında yoktur.'),
  mc('Dinin bireye etkileri için hangisi söylenemez?', ['Hayata anlam katar', 'Umut verir', 'Kişiyi ahlaklı olmaya yönlendirir', 'Kişiyi sorumluluktan uzaklaştırır'], 3, 'Din sorumluluk bilincini artırır.'),
  dy('Asr suresi 103. suredir.', True, 'Asr 103. suredir.'),
  mc('Hz. Yusuf Mısır\'da hangi görevi üstlendi?', ['Hazinenin ve ambarların yönetimi', 'Ordu komutanlığı', 'Gemi kaptanlığı', 'Çobanlık'], 0, 'Ülkenin hazinesinden sorumlu oldu.'),
  mc('"Evlilik ve ailenin korunması" hangi temel değerle ilgilidir?', ['Nesil', 'Akıl', 'Mal', 'Din'], 0, 'Neslin korunması.'),
  mc('Asr suresinde geçen "salih amel" ne demektir?', ['İyi ve yararlı işler', 'Zaman', 'Kötü davranış', 'Yolculuk'], 0, 'Salih amel: iyi iş.'),
  dy('Başkasının inancına saygı göstermek "din" değerinin korunmasıyla ilgilidir.', True, 'İnanç özgürlüğüne saygı.'),
  ka('Hz. Yusuf\'u bulup Mısır\'a götüren yolcu topluluğuna ne denir?', ['kervan', 'kafile'], 'Kervan.')]})

# ---------------- Ünite 4: Hz. Muhammed'in Örnekliği ----------------
kaydet({'no': 4, 'ad': "Hz. Muhammed'in Örnekliği", 'saat': 7,
 'ciktilar': ['DKAB.8.4.1', 'DKAB.8.4.2', 'DKAB.8.4.3', 'DKAB.8.4.4'],
 'konular': [
  {'no': 1, 'ad': 'Hz. Muhammed (s.a.v.): Allah\'ın kulu ve elçisi; güvenilirliği ve merhameti', 'ciktilar': ['DKAB.8.4.1 Hz. Muhammed\'in örnek kişiliğini fark eder', 'DKAB.8.4.2 Hz. Muhammed\'in güvenilirliğine ve merhametine örnekler verir'],
   'anlatim': [
    {'b': 'En güzel örnek', 'h': "<p>Kur'an'da şöyle buyrulur: \"Andolsun, Allah'ın Resulünde sizin için <b>güzel bir örnek</b> vardır.\" (Ahzâb, 21). Hz. Muhammed (s.a.v.) hem Allah'ın <b>kulu</b> hem de <b>elçisidir</b>. O da diğer insanlar gibi yer, içer, uyur, hastalanırdı; ancak kendisine vahiy gelmesi yönüyle diğer insanlardan ayrılırdı.</p>"},
    {'b': 'Güvenilirliği', 'h': "<ul><li>Peygamberlikten önce bile <b>Muhammedü'l-Emin</b> (güvenilir Muhammed) olarak anılırdı.</li><li>Kâbe onarılırken <b>Hacerü'l-Esved</b>'i yerine koyma konusunda çıkan anlaşmazlığı herkesi memnun edecek şekilde çözdü: taşı bir örtünün üzerine koydu, her kabileden birine örtünün ucundan tutturdu.</li><li>Hicret ederken, kendisine düşman olan müşriklerin bile emanetlerini sahiplerine vermesi için Hz. Ali'yi görevlendirdi.</li></ul>"},
    {'b': 'Merhameti', 'h': "<ul><li>Kendisini taşlayan <b>Taif</b> halkına beddua etmedi, onlar için hidayet diledi.</li><li>Çocukları sever, onlara selam verirdi.</li><li>Hayvanlara bile merhametli davranılmasını isterdi.</li><li>\"<i>Merhamet etmeyene merhamet olunmaz.</i>\" (Hadis)</li></ul>"}],
   'ornekler': [
    ex('Hz. Muhammed\'e peygamberlikten önce verilen lakap nedir ve neyi gösterir?', ['Lakap: Muhammedü\'l-Emin', 'Emin = güvenilir'], 'Muhammedü\'l-Emin; güvenilir bir kişi olduğunu gösterir.'),
    ex('Hacerü\'l-Esved olayı Hz. Muhammed\'in hangi özelliğini öne çıkarır?', ['Kabileler arası kavga çıkabilecekti', 'Herkesi memnun eden adil bir çözüm buldu'], 'Adaletini, güvenilirliğini ve barışçılığını.')],
   'test': [
    mc('"Allah\'ın Resulünde sizin için güzel bir örnek vardır." ayeti hangi suredendir?', ['Ahzâb', 'Asr', 'Mâûn', 'Fatiha'], 0, 'Ahzâb suresi 21. ayet.'),
    mc('Hz. Muhammed\'in, kendisini taşlayan halka beddua etmediği şehir hangisidir?', ['Taif', 'Medine', 'Kudüs', 'Şam'], 0, 'Taif halkı.'),
    mc('Hicret sırasında emanetleri sahiplerine vermekle görevlendirilen kimdir?', ['Hz. Ali', 'Hz. Ebubekir', 'Hz. Ömer', 'Hz. Osman'], 0, 'Hz. Ali görevlendirildi.'),
    dy('Hz. Muhammed peygamber olduğu için yemek yemez, uyumazdı.', False, 'O da bir insandı; yer, içer, uyurdu.'),
    mc('"Merhamet etmeyene merhamet olunmaz." sözü hangi değeri öne çıkarır?', ['Merhamet', 'Cesaret', 'Cömertlik', 'Temizlik'], 0, 'Merhamet.'),
    ka('"Muhammedü\'l-Emin" lakabındaki "Emin" kelimesinin anlamı nedir?', ['güvenilir', 'guvenilir'], 'Emin = güvenilir.')]},
  {'no': 2, 'ad': 'Adaleti, istişareye önemi ve Kâfirûn suresi', 'ciktilar': ['DKAB.8.4.3 Hz. Muhammed\'in adaletine ve istişareye verdiği öneme örnekler verir', 'DKAB.8.4.4 Kâfirûn suresini okur, anlamını yorumlar'],
   'anlatim': [
    {'b': 'Adalet ve hakkaniyet', 'h': "<ul><li>Peygamberlikten önce haksızlığa uğrayanları korumak için kurulan <b>Hilfü'l-Fudûl</b> (Erdemliler Topluluğu) cemiyetinde yer aldı.</li><li>Zengin-yoksul, güçlü-zayıf ayrımı yapmadan herkese eşit davrandı.</li><li>\"Kızım Fatıma bile hırsızlık yapsa cezasını verirdim\" diyerek adaletin herkese eşit uygulanması gerektiğini vurguladı.</li></ul>"},
    {'b': 'İstişare (danışma)', 'h': "<p>Hz. Muhammed önemli kararları arkadaşlarına danışarak alırdı.</p><ul><li><b>Uhud</b> Savaşı öncesinde savaşın şehir dışında mı içinde mi yapılacağını danıştı; çoğunluğun görüşüne uydu.</li><li><b>Hendek</b> Savaşı'nda <b>Selman-ı Farisi</b>'nin önerisiyle Medine'nin çevresine hendek kazıldı.</li></ul><p>Kur'an: \"…İş hakkında onlarla <b>istişare</b> et…\" (Âl-i İmrân, 159)</p>"},
    {'b': 'Kâfirûn suresi (109. sure, 6 ayet)', 'h': "<p>Anlamı: \"De ki: Ey kâfirler! Ben sizin tapmakta olduklarınıza tapmam. Siz de benim ibadet ettiğime ibadet edecek değilsiniz… <b>Sizin dininiz size, benim dinim bana.</b>\"</p><p>Ana fikir: İnançta taviz verilmez; aynı zamanda din ve vicdan özgürlüğüne saygı gösterilir, kimse inancından dolayı zorlanmaz.</p>"}],
   'ornekler': [
    ex('Hendek Savaşı\'nda hendek kazma fikri kime aittir ve bu olay hangi ilkeyi gösterir?', ['Öneriyi yapan: Selman-ı Farisi', 'Peygamberimiz öneriyi dinleyip uyguladı'], 'Selman-ı Farisi; istişare ilkesini gösterir.'),
    ex('"Sizin dininiz size, benim dinim bana." ayeti hangi surededir ve ne anlatır?', ['Kâfirûn suresinin son ayeti', 'İnançta zorlama olmadığını anlatır'], 'Kâfirûn suresi; din ve vicdan özgürlüğünü anlatır.')],
   'test': [
    mc('Haksızlığa uğrayanları korumak için kurulan ve Hz. Muhammed\'in de katıldığı topluluk hangisidir?', ['Hilfü\'l-Fudûl', 'Ensar', 'Muhacir', 'Ehl-i Suffe'], 0, 'Erdemliler Topluluğu.'),
    mc('Hendek kazılması önerisi kime aittir?', ['Selman-ı Farisi', 'Hz. Hamza', 'Hz. Bilal', 'Hz. Ömer'], 0, 'Selman-ı Farisi.'),
    mc('Kâfirûn suresinin ana fikri hangisidir?', ['Din ve vicdan özgürlüğü', 'Zekâtın önemi', 'Ahiret günü', 'Peygamber kıssaları'], 0, '"Sizin dininiz size, benim dinim bana."'),
    dy('Hz. Muhammed Uhud Savaşı öncesinde arkadaşlarıyla istişare etmiştir.', True, 'Çoğunluğun görüşüne uydu.'),
    mc('İstişare ne demektir?', ['Danışarak karar vermek', 'Tek başına karar vermek', 'Yardım etmek', 'Oruç tutmak'], 0, 'İstişare = danışma.'),
    ka('Kâfirûn suresi kaç ayettir? (rakamla)', ['6'], '6 ayet.')]}],
 'ornekler': [
  ex('Sınıf başkanı Elif, sınıf gezisinin yerine kendisi karar vermek yerine arkadaşlarının fikrini alıyor. Bu davranış Peygamberimizin hangi örnekliğine uygundur?', ['Fikir almak = danışmak', 'Peygamberimiz Uhud ve Hendek\'te danıştı'], 'İstişare (danışma) örnekliğine.'),
  ex('Hz. Muhammed\'in güvenilirliğini gösteren iki olay yazınız.', ['Peygamberlikten önce "Muhammedü\'l-Emin" denmesi', 'Hicrette düşmanlarının emanetlerini iade ettirmesi'], 'Muhammedü\'l-Emin lakabı; hicrette emanetleri iade ettirmesi.')],
 'test': [
  mc('Hz. Muhammed\'in Hacerü\'l-Esved olayında gösterdiği tutum hangisidir?', ['Anlaşmazlığı adil ve barışçı bir yolla çözmek', 'Taşı tek başına yerleştirmek', 'Kabileleri cezalandırmak', 'Olayı ertelemek'], 0, 'Herkesi memnun eden bir çözüm buldu.'),
  mc('Hangisi Peygamberimizin <b>merhametine</b> örnektir?', ['Taif halkına beddua etmemesi', 'Hendek kazdırması', 'Hilfü\'l-Fudûl\'e katılması', 'Ticaret yapması'], 0, 'Kendisini taşlayanlara bile beddua etmedi.'),
  mc('"İş hakkında onlarla istişare et." ayeti hangi surededir?', ['Âl-i İmrân', 'Bakara', 'Tevbe', 'Asr'], 0, 'Âl-i İmrân 159.'),
  dy('Hz. Muhammed adaleti uygularken yakınlarına ayrıcalık tanımıştır.', False, '"Kızım Fatıma bile hırsızlık yapsa…" sözü bunun tersini gösterir.'),
  mc('Kâfirûn suresi Kur\'an\'ın kaçıncı suresidir?', ['103', '107', '109', '112'], 2, 'Kâfirûn 109. suredir.'),
  mc('"Hz. Muhammed hem Allah\'ın kulu hem de elçisidir." Bu ifade neyi vurgular?', ['Onun bir insan olduğunu ve vahiy aldığını', 'Onun melek olduğunu', 'Onun ölümsüz olduğunu', 'Onun hiç hata yapmadığını'], 0, 'İnsan ve peygamber yönü.'),
  mc('Hangisi istişarenin faydalarından biri <b>değildir</b>?', ['Doğru karara ulaşmayı kolaylaştırır', 'Sorumluluğu paylaştırır', 'Bencilliği artırır', 'Birlik duygusunu güçlendirir'], 2, 'İstişare bencilliği azaltır.'),
  mc('Peygamberimizin çocuklara selam vermesi hangi özelliğini gösterir?', ['Sevgi ve merhameti', 'Ticaretteki başarısını', 'Savaş stratejisini', 'Hitabetini'], 0, 'Çocuklara sevgi ve merhamet.'),
  ka('Peygamberimizin "güzel örnek" olduğunu bildiren ayet Ahzâb suresinin kaçıncı ayetidir? (rakamla)', ['21'], 'Ahzâb 21.'),
  dy('Kâfirûn suresinde inanç konusunda zorlama yapılmaması gerektiği vurgulanır.', True, 'Din ve vicdan özgürlüğü.')]})

# ---------------- Ünite 5: Kur'an-ı Kerim ve Özellikleri ----------------
kaydet({'no': 5, 'ad': "Kur'an-ı Kerim ve Özellikleri", 'saat': 7,
 'ciktilar': ['DKAB.8.5.1', 'DKAB.8.5.2', 'DKAB.8.5.3', 'DKAB.8.5.4'],
 'konular': [
  {'no': 1, 'ad': "Kur'an-ı Kerim'in inişi, korunması ve temel özellikleri", 'ciktilar': ['DKAB.8.5.1 Kur\'an-ı Kerim\'in temel özelliklerini açıklar', 'DKAB.8.5.2 Kur\'an-ı Kerim\'in korunmuşluğunu fark eder'],
   'anlatim': [
    {'b': 'Temel bilgiler', 'h': tablo(['Bilgi', 'Açıklama'], ['İlk inen ayetler', "Alak suresinin ilk 5 ayeti (\"Oku…\")"], ['İlk indiği yer ve zaman', "Hira mağarası, 610 yılı, Ramazan ayı, Kadir gecesi"], ['İniş süresi', 'Yaklaşık 23 yıl'], ['Sure sayısı', '114'], ['Cüz sayısı', '30'], ['İlk sure / son sure (sıralamada)', 'Fâtiha / Nâs'], ['Vahiy meleği', 'Cebrail (a.s.)'])},
    {'b': 'Kur\'an\'ın korunması', 'h': "<ul><li>Peygamberimiz döneminde ayetler hem <b>ezberlendi</b> hem de <b>vahiy kâtipleri</b> tarafından yazıldı.</li><li><b>Hz. Ebubekir</b> döneminde Kur'an tek bir kitap (mushaf) hâlinde <b>toplandı</b>.</li><li><b>Hz. Osman</b> döneminde <b>çoğaltılarak</b> İslam şehirlerine gönderildi.</li><li>Allah, Kur'an'ı koruyacağını bildirmiştir (Hicr, 9).</li></ul>"},
    {'b': 'Temel özellikleri', 'h': "<ul><li>Son ilahi kitaptır; bütün insanlığa gönderilmiştir (<b>evrensel</b>).</li><li>Aslı korunmuştur, değiştirilmemiştir.</li><li>Ana konuları: <b>inanç</b> (iman esasları), <b>ibadet</b>, <b>ahlak</b> ve <b>kıssalar</b> (geçmiş toplumların hikâyeleri).</li><li>İnsanı düşünmeye, akletmeye ve evreni incelemeye çağırır.</li></ul>"}],
   'ornekler': [
    ex('Kur\'an-ı Kerim\'in kitap hâlinde toplanması ve çoğaltılması hangi halifeler döneminde gerçekleşmiştir?', ['Toplama (cem): Hz. Ebubekir', 'Çoğaltma (istinsah): Hz. Osman'], 'Toplanma Hz. Ebubekir, çoğaltılma Hz. Osman döneminde.'),
    ex('Kur\'an\'ın ana konularından dördünü yazınız.', ['İnanç esasları', 'İbadetler', 'Ahlak', 'Kıssalar'], 'İnanç, ibadet, ahlak, kıssalar')],
   'test': [
    mc('Kur\'an-ı Kerim\'in ilk inen ayetleri hangi surededir?', ['Fâtiha', 'Alak', 'Bakara', 'Nâs'], 1, 'Alak suresinin ilk 5 ayeti.'),
    mc('Kur\'an-ı Kerim kaç sureden oluşur?', ['30', '99', '114', '120'], 2, '114 sure.'),
    mc('Kur\'an-ı Kerim hangi halife döneminde çoğaltılmıştır?', ['Hz. Ebubekir', 'Hz. Ömer', 'Hz. Osman', 'Hz. Ali'], 2, 'İstinsah Hz. Osman döneminde.'),
    dy('Kur\'an-ı Kerim yaklaşık 23 yılda indirilmiştir.', True, '610-632 yılları arasında.'),
    mc('Kur\'an\'ın ilk inmeye başladığı gece hangisidir?', ['Kadir gecesi', 'Miraç gecesi', 'Berat gecesi', 'Regaip gecesi'], 0, 'Kadir gecesi.'),
    ka('Kur\'an-ı Kerim kaç cüzdür? (rakamla)', ['30'], '30 cüz.')]},
  {'no': 2, 'ad': 'Yasin suresi 78-83. ayetler', 'ciktilar': ['DKAB.8.5.3 Yasin suresinin 78-83. ayetlerini okur, anlamını yorumlar', 'DKAB.8.5.4 Ahiret inancı ile ilgili çıkarımlarda bulunur'],
   'anlatim': [
    {'b': 'Ayetlerin anlamı (özet)', 'h': "<p>İnkârcı biri çürümüş bir kemiği ufalayarak \"<b>Çürümüş kemikleri kim diriltecek?</b>\" diye sorar. Ayetlerde şöyle cevap verilir:</p><ul><li>\"De ki: Onları ilk defa yaratan diriltecektir. O, her yaratılanı hakkıyla bilir.\"</li><li>\"O, size yeşil ağaçtan ateş çıkarandır.\"</li><li>\"Gökleri ve yeri yaratan, onların benzerini yaratmaya kadir değil midir?\"</li><li>\"Bir şeyi dilediğinde O'nun emri sadece \"<b>Ol!</b>\" demektir; o da hemen oluverir.\"</li><li>\"Her şeyin hükümranlığı elinde olan Allah'ın şanı yücedir. Siz O'na döndürüleceksiniz.\"</li></ul>"},
    {'b': 'Çıkarımlar', 'h': "<ul><li>Ölümden sonra <b>diriliş</b> (ahiret) gerçektir.</li><li>İlk kez yaratan, tekrar yaratmaya da güç yetirir.</li><li>Evrendeki düzen ve canlılık, Allah'ın kudretinin delilidir.</li><li>İnsan sonunda Allah'a dönecektir; bu yüzden sorumluluk bilinciyle yaşamalıdır.</li></ul>"}],
   'ornekler': [
    ex('"Çürümüş kemikleri kim diriltecek?" sorusuna ayetlerde verilen cevap nedir?', ['Cevap: Onları ilk defa yaratan'], 'Onları ilk defa yaratan Allah diriltecektir.'),
    ex('Yasin suresinin bu ayetleri hangi iman esasıyla ilgilidir?', ['Ölümden sonra diriliş anlatılıyor'], 'Ahirete iman')],
   'test': [
    mc('Yasin suresinin 78-83. ayetlerinin ana konusu hangisidir?', ['Ölümden sonra diriliş', 'Zekât', 'Ticaret ahlakı', 'Hz. Yusuf kıssası'], 0, 'Ahiret ve diriliş.'),
    mc('Ayetlere göre insanları tekrar diriltecek olan kimdir?', ['Onları ilk defa yaratan Allah', 'Melekler', 'Peygamberler', 'Doğa'], 0, 'İlk defa yaratan.'),
    mc('"Bir şeyi dilediğinde O\'nun emri sadece \'Ol!\' demektir." ifadesi neyi vurgular?', ['Allah\'ın sınırsız gücünü', 'İnsanın gücünü', 'Doğanın kendiliğinden oluştuğunu', 'Zamanın önemini'], 0, 'Allah\'ın kudreti.'),
    dy('Bu ayetlerde yeşil ağaçtan ateş çıkarılmasından söz edilir.', True, 'Ayet 80.'),
    mc('Bu ayetlerden çıkarılabilecek bir sonuç hangisidir?', ['İnsan yaptıklarından sorumlu olarak Allah\'a dönecektir', 'Ölümle her şey biter', 'Kemikler kendiliğinden dirilir', 'Ahiret yoktur'], 0, 'İnsan Allah\'a döndürülecektir.'),
    ka('Kur\'an-ı Kerim\'i Peygamberimize getiren melek kimdir?', ['cebrail', 'cebrâil', 'hz. cebrail'], 'Cebrail (a.s.).')]}],
 'ornekler': [
  ex('Kur\'an\'ın günümüze kadar değişmeden gelmesini sağlayan iki etkeni yazınız.', ['Ayetlerin hem ezberlenmesi hem yazılması', 'Hz. Ebubekir döneminde toplanması, Hz. Osman döneminde çoğaltılması'], 'Ezberlenip yazılması; mushaf hâlinde toplanıp çoğaltılması.'),
  ex('"Kur\'an evrenseldir." ifadesini açıklayınız.', ['Belli bir topluma değil bütün insanlığa gönderilmiştir', 'Her çağa hitap eder'], 'Kur\'an bütün insanlığa ve her çağa hitap eden son ilahi kitaptır.')],
 'test': [
  mc('Kur\'an-ı Kerim\'in ilk sırasındaki sure hangisidir?', ['Fâtiha', 'Bakara', 'Alak', 'Nâs'], 0, 'Mushafta ilk sure Fâtiha\'dır.'),
  mc('Hz. Ebubekir döneminde Kur\'an ile ilgili yapılan çalışma hangisidir?', ['Tek bir mushaf hâlinde toplanması', 'Çoğaltılıp şehirlere gönderilmesi', 'Harekelenmesi', 'Türkçeye çevrilmesi'], 0, 'Cem (toplama) Hz. Ebubekir döneminde.'),
  mc('Hangisi Kur\'an\'ın ana konularından <b>biri değildir</b>?', ['İnanç', 'İbadet', 'Ahlak', 'Spor müsabakaları'], 3, 'Spor müsabakaları Kur\'an\'ın ana konusu değildir.'),
  mc('Kur\'an-ı Kerim ilk olarak nerede inmeye başlamıştır?', ['Hira mağarası', 'Sevr mağarası', 'Kâbe', 'Mescid-i Nebevi'], 0, 'Hira mağarası.'),
  dy('Kur\'an-ı Kerim\'in son suresi Nâs suresidir.', True, 'Mushaftaki sıralamada son sure Nâs\'tır.'),
  mc('Peygamberimiz döneminde vahyi yazan kişilere ne ad verilir?', ['Vahiy kâtipleri', 'Hafızlar', 'Müezzinler', 'Muhacirler'], 0, 'Vahiy kâtipleri.'),
  mc('Yasin suresi 78-83. ayetlerde inkârcının sorusu nedir?', ['Çürümüş kemikleri kim diriltecek?', 'Zekât kime verilir?', 'Namaz kaç vakittir?', 'Kâbe\'yi kim yaptı?'], 0, 'Diriliş hakkında soru.'),
  mc('"Gökleri ve yeri yaratan, onların benzerini yaratmaya kadir değil midir?" ayetinde hangi akıl yürütme vardır?', ['Büyüğü yaratan, benzerini yaratmaya da güç yetirir', 'Evren kendiliğinden oluşmuştur', 'Diriliş imkânsızdır', 'İnsan evreni yaratmıştır'], 0, 'Kudret delili.'),
  ka('Kur\'an-ı Kerim kaç sureden oluşur? (rakamla)', ['114'], '114 sure.'),
  dy('Kur\'an-ı Kerim yalnızca Arap toplumuna gönderilmiştir.', False, 'Kur\'an evrenseldir, bütün insanlığa gönderilmiştir.')]})
print('g8-din u1-u5 yazıldı')
