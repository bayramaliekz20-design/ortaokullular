"""Din Kültürü ve Ahlak Bilgisi 5-8: Türkiye Yüzyılı Maarif Modeli öğretim programının ünite yapısına göre düzenleme.
Kaynak: tymm.meb.gov.tr/ogretim-programlari/din-kulturu-ve-ahlak-bilgisi-dersi-temel-egitim/6..9 (ünite adları,
ders saatleri, öğrenme çıktısı kodları ve içerik çerçevesi). Önceki sürümde 2018 programına göre yazılmış üniteler
(ESKI commitindeki icerik/gN-din) uygun yerlerine taşınır, eksik üniteler ve konular burada yazılır.
Sure ve duaların anlamları özet olarak, kendi cümlelerimizle verilmiştir.
Kullanım: python3 tools/yaz_din_maarif.py && for g in 5 6 7 8; do python3 tools/derle.py g$g-din; done"""
import sys, os, json, re, copy, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, ex, konu
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESKI = 'bef21fa'

def eski(g, u):
    return json.loads(subprocess.check_output(['git', '-C', kok, 'show', f'{ESKI}:icerik/g{g}-din/u{u}.json']))

PLAN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'din_maarif_plan.json'), encoding='utf-8'))

def ciktilar(g, no):
    return [f'{c} {t}' for c, t in PLAN[str(g)][no - 1]['ciktilar']]

def kk(g, no, *i):
    """Konu öğrenme çıktıları: ünitenin i. çıktıları (1'den)."""
    c = ciktilar(g, no)
    return [c[j - 1] for j in i if j - 1 < len(c)]

def konu_al(g, u, k, yeni_no, cikti):
    x = copy.deepcopy(eski(g, u)['konular'][k - 1]); x['no'] = yeni_no; x['ciktilar'] = cikti
    return x

def ek_bolum(x, baslik, html, sorular=()):
    x['anlatim'].append({'b': baslik, 'h': html}); x['test'].extend(sorular); return x

def ut_suz(test, yasak):
    return [q for q in test if not re.search(yasak, q['s'] + ' ' + q.get('c', ''), re.I)]

YAZ = {}
def kaydet(g, no, konular, ornekler, test):
    p = PLAN[str(g)][no - 1]
    assert len(test) >= 8, (g, no, len(test))
    YAZ[(g, no)] = {'no': no, 'ad': p['ad'], 'saat': p['saat'], 'ciktilar': ciktilar(g, no), 'konular': konular, 'ornekler': ornekler, 'test': test}

def tasi(g, no, eg, eu, yasak=None, degis=None):
    u = eski(eg, eu)
    for i, k in enumerate(u['konular']):
        n = len(ciktilar(g, no)); yari = (n + 1) // 2
        k['ciktilar'] = kk(g, no, *(range(1, yari + 1) if i == 0 else range(yari + 1, n + 1))) if len(u['konular']) == 2 else kk(g, no, *range(1, n + 1))
    test = ut_suz(u['test'], yasak) if yasak else u['test']
    if degis: degis(u)
    kaydet(g, no, u['konular'], u['ornekler'], test)
    return u

def sure(ad, no, ayet, yer, ozet, ders):
    return (f"<p><b>{ad} suresi</b> Kur'an-ı Kerim'in {no}. suresidir; {ayet} ayettir ve {yer}'de inmiştir.</p>"
            f"<p class='not'><b>Anlamı (özet):</b> {ozet}</p><p><b>Bize öğrettikleri:</b> {ders}</p>")

# ======================================================================= 5. SINIF
# 1. Allah İnancı: önceki 5. sınıf ünitesi (İhlas suresi zaten var)
tasi(5, 1, 5, 1)

# 2. Namaz: önceki 6. sınıf ünitesi + Tahiyyat duası
def _namaz(u):
    ek_bolum(u['konular'][1], 'Bir dua öğreniyorum: Tahiyyat duası',
        "<p>Tahiyyat (Ettehiyyâtü) duası namazda her oturuşta okunur.</p><p class='not'><i>Ettehiyyâtü lillâhi vessalevâtü vettayyibât. Esselâmü aleyke eyyühen-nebiyyü ve rahmetullâhi ve berakâtüh. Esselâmü aleynâ ve alâ ibâdillâhis-sâlihîn. Eşhedü en lâ ilâhe illallâh ve eşhedü enne Muhammeden abdühû ve rasûlüh.</i></p>"
        "<p><b>Anlamı (özet):</b> Bütün saygılar, dualar ve güzel sözler Allah'a aittir. Ey Peygamber, Allah'ın selamı, rahmeti ve bereketi senin üzerine olsun. Selam bizim ve Allah'ın iyi kullarının üzerine olsun. Allah'tan başka ilah olmadığına ve Muhammed'in O'nun kulu ve elçisi olduğuna şahitlik ederim.</p>",
        [mc('Tahiyyat duası namazın hangi bölümünde okunur?', ['Kıyamda', 'Rükûda', 'Oturuşlarda (ka\'de)', 'Secdede'], 2, 'Her oturuşta okunur.')])
tasi(5, 2, 6, 2, degis=_namaz)

# 3. Kur'an-ı Kerim (yeni)
kaydet(5, 3, [
 konu(1, "Kur'an-ı Kerim'in iç düzeni ve temel özellikleri", kk(5, 3, 1, 2), [
  ('İç düzen: ayet, sure, cüz', "<p>Kur'an-ı Kerim'in en küçük bölümüne <b>ayet</b>, ayetlerden oluşan bölümlere <b>sure</b> denir. Mushaf, okumayı kolaylaştırmak için yaklaşık 20 sayfalık 30 eşit parçaya ayrılmıştır; her parçaya <b>cüz</b> denir.</p>" +
   tablo(['Bilgi', 'Açıklama'], ['Sure sayısı', '114'], ['Cüz sayısı', '30'], ['İlk sure', 'Fâtiha suresi'], ['Son sure', 'Nâs suresi'], ['En uzun sure', 'Bakara suresi (286 ayet)'], ['En kısa sure', 'Kevser suresi (3 ayet)']) +
   "<p>Hicretten önce inen surelere <b>Mekki</b>, hicretten sonra inenlere <b>Medeni</b> sureler denir.</p>"),
  ('Temel özellikleri', "<p>Kur'an-ı Kerim; Allah tarafından Cebrail aracılığıyla Hz. Muhammed'e (sav) indirilmiş son ilahi kitaptır.</p>" +
   tablo(['Özellik', 'Açıklama'], ['İnişi', '610 yılında Ramazan ayında, Kadir gecesinde Hira mağarasında başladı; yaklaşık 23 yılda tamamlandı'], ['İlk inen ayetler', 'Alak suresinin ilk 5 ayeti ("Oku!")'], ['Dili', 'Arapça'], ['Korunması', 'Ezberlenmiş, vahiy kâtiplerince yazılmış, Hz. Ebubekir döneminde kitap hâlinde toplanmıştır'], ['Evrenselliği', 'Bütün insanlara ve her döneme seslenir'])),
 ], [ex('Kur\'an-ı Kerim\'de 114 sure ve 30 cüz olduğuna göre bir cüzde ortalama kaç sure düşer? Bu hesap neden yalnızca yaklaşıktır?', ['114 ÷ 30 ≈ 3,8', 'Cüzler sayfa sayısına göre ayrılır; sureler farklı uzunluktadır'], 'Yaklaşık 4 sure; sureler eşit uzunlukta olmadığı için bu sadece ortalamadır.'),
     ex('Bir öğrenci "Kur\'an\'ın ilk inen ayetleri, Mushaf\'taki ilk suredir." diyor. Bu ifade doğru mu?', ['İlk inen ayetler: Alak 1-5', 'Mushaf\'taki ilk sure: Fâtiha'], 'Yanlış; ilk inen ayetler Alak suresindedir, Mushaf Fâtiha ile başlar.')],
 [mc('Kur\'an-ı Kerim\'in en küçük bölümüne ne denir?', ['Sure', 'Ayet', 'Cüz', 'Sayfa'], 1, 'Ayet.'),
  mc('Kur\'an-ı Kerim kaç cüzden oluşur?', ['20', '30', '40', '114'], 1, '30 cüz.'),
  mc('Kur\'an-ı Kerim\'in ilk inen ayetleri hangi suredendir?', ['Fâtiha', 'Alak', 'Bakara', 'Nâs'], 1, 'Alak suresi 1-5.'),
  mc('Kur\'an\'ın vahyedilmesine aracılık eden melek hangisidir?', ['Mikail', 'İsrafil', 'Cebrail', 'Azrail'], 2, 'Cebrail.'),
  dy('Hicretten sonra inen surelere Medeni sureler denir.', True, 'Medeni.'),
  ka('Kur\'an-ı Kerim kaç sureden oluşur? (rakamla)', ['114'], '114.')]),
 konu(2, "Kur'an-ı Kerim'in ana konuları ve Kevser suresi", kk(5, 3, 3, 4), [
  ('Ana konular', "<p>Kur'an-ı Kerim hayatı bütün yönleriyle ele alır. Ana konularını şöyle gruplayabiliriz:</p>" +
   tablo(['Ana konu', 'Örnek'], ['İnanç (iman)', 'Allah\'ın birliği, melekler, ahiret'], ['İbadet', 'Namaz, oruç, zekât, hac'], ['Ahlak', 'Doğruluk, merhamet, adalet'], ['Kıssalar', 'Peygamberlerin ve geçmiş toplumların ibretli hikâyeleri'], ['İnsan ilişkileri (muamelat)', 'Ticarette dürüstlük, aile, komşuluk'], ['Evren ve doğa', 'Gökler, yer, canlılar; düşünmeye davet'])),
  ('Bir sure öğreniyorum: Kevser suresi', sure('Kevser', 108, 3, 'Mekke', 'Şüphesiz biz sana pek çok iyilik ve nimet (kevser) verdik. Öyleyse Rabbin için namaz kıl ve kurban kes. Asıl soyu kesik olan, seni kötüleyendir.', 'Nimetlere şükretmek; şükrün namaz ve kurban gibi ibadetlerle gösterilmesi; kötü sözlere üzülmeyip doğru yolda devam etmek.')),
 ], [ex('"Ticarette ölçü ve tartıyı tam yapın." anlamındaki bir ayet hangi ana konuya girer?', ['Ticaret insanlar arası ilişkidir', 'Dürüstlük ahlakla da ilgilidir'], 'İnsan ilişkileri (muamelat); aynı zamanda ahlak.'),
     ex('Kevser suresine göre nimetlere şükür nasıl gösterilir?', ['Namaz kılmak', 'Kurban kesmek'], 'Namaz kılarak ve kurban keserek.')],
 [mc('Peygamberlerin ve geçmiş toplumların ibretli hikâyelerine ne denir?', ['Kıssa', 'Hadis', 'Dua', 'Tefsir'], 0, 'Kıssa.'),
  mc('Hangisi Kur\'an\'ın ana konularından biri değildir?', ['İnanç', 'İbadet', 'Ahlak', 'Futbol kuralları'], 3, 'Futbol kuralları.'),
  mc('Kevser suresi kaç ayettir?', ['3', '4', '5', '7'], 0, '3 ayet.'),
  mc('Kevser suresinde hangi iki ibadet emredilir?', ['Oruç ve hac', 'Namaz ve kurban', 'Zekât ve oruç', 'Hac ve umre'], 1, 'Namaz ve kurban.'),
  dy('Kevser suresi Kur\'an\'ın en kısa suresidir.', True, '3 ayet.'),
  ka('Kur\'an\'da ibadetler, inanç ve ahlak dışında insanlar arası ilişkileri düzenleyen konulara ne ad verilir?', ['muamelat', 'muâmelât'], 'Muamelat.')])],
 [ex('Mushaf\'ta Fâtiha ile başlayıp Nâs ile biten 114 sure var. Kevser 108., Nâs 114. sure ise Kevser\'den sonra kaç sure gelir?', ['114 − 108 = 6'], '6 sure.'),
  ex('Kur\'an-ı Kerim\'in "hayatı tüm yönleriyle ele alan bir rehber" olduğunu iki ana konu örneğiyle açıklayınız.', ['İbadet: kulluk', 'Muamelat: insan ilişkileri'], 'Hem ibadetleri hem insan ilişkilerini ve ahlakı düzenler.')],
 [mc('Mushaf\'ın ilk suresi hangisidir?', ['Bakara', 'Fâtiha', 'Alak', 'İhlas'], 1, 'Fâtiha.'),
  mc('Kur\'an-ı Kerim ilk olarak nerede inmeye başlamıştır?', ['Sevr mağarası', 'Hira mağarası', 'Medine', 'Taif'], 1, 'Hira.'),
  mc('Kur\'an\'ın kitap hâlinde ilk kez toplanması kimin döneminde olmuştur?', ['Hz. Ebubekir', 'Hz. Ali', 'Hz. Ömer', 'Hz. Hamza'], 0, 'Hz. Ebubekir.'),
  mc('Kur\'an-ı Kerim\'in en uzun suresi hangisidir?', ['Bakara', 'Yasin', 'Kevser', 'Fâtiha'], 0, 'Bakara.'),
  mc('"Kur\'an bütün insanlara ve her döneme seslenir." ifadesi hangi özelliği anlatır?', ['Evrensellik', 'Kısalık', 'Yerellik', 'Değişkenlik'], 0, 'Evrensellik.'),
  mc('"Allah\'ın birliği" hangi ana konuya örnektir?', ['İnanç', 'Kıssa', 'Muamelat', 'Ticaret'], 0, 'İnanç.'),
  dy('Kur\'an-ı Kerim yaklaşık 23 yılda indirilmiştir.', True, '610-632.'),
  dy('Kevser suresi Medine\'de inmiştir.', False, 'Mekke.'),
  ka('Kur\'an\'ın 30 eşit parçasından her birine ne denir?', ['cüz', 'cuz'], 'Cüz.'),
  ka('Hicretten önce inen surelere ne denir?', ['mekki', 'mekkî', 'mekki sure', 'mekki sureler'], 'Mekki.')])

# 4. Peygamber Kıssaları (yeni)
kaydet(5, 4, [
 konu(1, "Allah'ın elçileri: peygamberler", kk(5, 4, 1, 2), [
  ('Peygamber kimdir?', "<p><b>Peygamber</b>, Allah'ın mesajını insanlara ileten seçilmiş kişidir. Peygamberler bu mesajı insanlara iletir (<b>tebliğ</b>) ve yaşayışlarıyla örnek olur.</p>" +
   tablo(['Özellik', 'Anlamı'], ['Sıdk', 'Doğru sözlü olmak'], ['Emanet', 'Güvenilir olmak'], ['Fetanet', 'Akıllı ve zeki olmak'], ['İsmet', 'Günahtan korunmuş olmak'], ['Tebliğ', 'Allah\'ın mesajını eksiksiz iletmek'])),
  ('Kur\'an\'da adı geçen peygamberler', "<p>Kur'an'da 25 peygamberin adı geçer; ilki <b>Hz. Âdem</b>, sonuncusu <b>Hz. Muhammed</b>'dir (sav). Zorluklar karşısında büyük sabır gösteren beş peygambere <b>ülülazm</b> denir: Hz. Nuh, Hz. İbrahim, Hz. Musa, Hz. İsa ve Hz. Muhammed.</p><p>Peygamberler insanları Allah'a kulluğa ve güzel ahlaka çağırmıştır; bu çağrıya <b>davet</b> denir.</p>"),
 ], [ex('Bir peygamberin hem sıdk hem emanet özelliği taşıması insanlara güven vermesini nasıl sağlar?', ['Sıdk: söyledikleri doğrudur', 'Emanet: güvenilir, sözünde durur'], 'Doğru sözlü ve güvenilir olduğu için insanlar ona inanır ve güvenir.'),
     ex('Ülülazm peygamberleri sayınız.', ['Hz. Nuh, Hz. İbrahim', 'Hz. Musa, Hz. İsa, Hz. Muhammed'], 'Hz. Nuh, Hz. İbrahim, Hz. Musa, Hz. İsa, Hz. Muhammed.')],
 [mc('Allah\'ın mesajını insanlara iletmeye ne denir?', ['Tebliğ', 'İsmet', 'Fetanet', 'Hicret'], 0, 'Tebliğ.'),
  mc('Peygamberlerin günahtan korunmuş olmasına ne denir?', ['Sıdk', 'Emanet', 'İsmet', 'Fetanet'], 2, 'İsmet.'),
  mc('Kur\'an\'da adı geçen ilk peygamber kimdir?', ['Hz. Nuh', 'Hz. Âdem', 'Hz. İbrahim', 'Hz. Musa'], 1, 'Hz. Âdem.'),
  mc('Hangisi ülülazm peygamberlerden biri değildir?', ['Hz. Nuh', 'Hz. Musa', 'Hz. Yunus', 'Hz. İsa'], 2, 'Hz. Yunus.'),
  dy('Kur\'an\'da adı geçen peygamber sayısı 25\'tir.', True, '25.'),
  ka('Peygamberlerin akıllı ve zeki olması hangi kavramla ifade edilir?', ['fetanet', 'fetânet'], 'Fetanet.')]),
 konu(2, "Kur'an'dan öğütler: peygamber kıssaları ve Kureyş suresi", kk(5, 4, 3, 4), [
  ('Kıssalardan dersler', "<p>Kur'an'daki peygamber hikâyelerine <b>kıssa</b> denir. Kıssalar tarih anlatmak için değil, <b>ibret ve öğüt</b> vermek için anlatılır.</p>" +
   tablo(['Peygamber', 'Kıssadan bir olay', 'Öğüt'], ['Hz. Nuh', 'Tufandan önce gemi yapması', 'Sabır ve kararlılık'], ['Hz. İbrahim', 'Putlara tapılmasına karşı çıkması', 'Tek Allah\'a inanmak, cesaret'], ['Hz. Yunus', 'Balığın karnında Allah\'a dua etmesi', 'Hatayı kabul edip tövbe etmek, ümit'], ['Hz. Musa', 'Firavunun zulmüne karşı durması', 'Haksızlığa karşı cesaret'], ['Hz. Yusuf', 'Kardeşlerini affetmesi', 'Affedicilik, iffet'])),
  ('Bir sure öğreniyorum: Kureyş suresi', sure('Kureyş', 106, 4, 'Mekke', 'Kureyş kabilesine kış ve yaz yolculuklarını kolaylaştıran, onları açlıktan doyuran ve korkudan emin kılan bu evin (Kâbe\'nin) Rabbine kulluk etsinler.', 'Nimetlerin Allah\'tan geldiğini bilmek; güven ve bolluk içinde yaşamanın şükrünü kulluk ederek göstermek.')),
 ], [ex('Bir arkadaşı Selin\'e haksızlık etmiş, sonra özür dilemiştir. Selin\'in davranışına hangi peygamber kıssası örnek olabilir?', ['Hz. Yusuf kardeşlerinin kötülüğüne rağmen onları affetti'], 'Hz. Yusuf kıssası: affedicilik.'),
     ex('Kureyş suresinde sayılan iki nimeti yazınız.', ['Açlıktan doyurulmak', 'Korkudan emin kılınmak (güven)'], 'Doyurulmak ve güven içinde olmak.')],
 [mc('Kur\'an\'daki peygamber hikâyelerinin asıl amacı nedir?', ['Eğlendirmek', 'İbret ve öğüt vermek', 'Tarih sınavına hazırlamak', 'Masal anlatmak'], 1, 'İbret ve öğüt.'),
  mc('Balığın karnında dua eden peygamber kimdir?', ['Hz. Nuh', 'Hz. Yunus', 'Hz. Musa', 'Hz. İbrahim'], 1, 'Hz. Yunus.'),
  mc('Tufandan önce gemi yapan peygamber kimdir?', ['Hz. Nuh', 'Hz. Yusuf', 'Hz. İsa', 'Hz. Âdem'], 0, 'Hz. Nuh.'),
  mc('Kureyş suresi kaç ayettir?', ['3', '4', '5', '6'], 1, '4.'),
  dy('Hz. İbrahim putlara tapılmasına karşı çıkmıştır.', True, 'Tevhid.'),
  ka('Kureyş suresinde sözü edilen "ev" hangisidir?', ['kabe', 'kâbe'], 'Kâbe.')])],
 [ex('Hz. Musa ve Hz. İbrahim kıssalarında ortak olan değer nedir?', ['İkisi de haksızlığa ve yanlış inanca karşı durdu'], 'Doğru bildiğini cesaretle savunmak.'),
  ex('Peygamberlerin beş özelliğinden hangisi "Söylediği her şey doğrudur." cümlesiyle anlatılır?', ['Doğru sözlülük'], 'Sıdk.')],
 [mc('Hangisi peygamberlerin özelliklerinden değildir?', ['Sıdk', 'Emanet', 'Kibir', 'Tebliğ'], 2, 'Kibir.'),
  mc('Kardeşlerini affeden peygamber kimdir?', ['Hz. Yusuf', 'Hz. Nuh', 'Hz. Yunus', 'Hz. Musa'], 0, 'Hz. Yusuf.'),
  mc('Firavunun zulmüne karşı duran peygamber kimdir?', ['Hz. Musa', 'Hz. Âdem', 'Hz. Yunus', 'Hz. Nuh'], 0, 'Hz. Musa.'),
  mc('Son peygamber kimdir?', ['Hz. İsa', 'Hz. Muhammed', 'Hz. Musa', 'Hz. İbrahim'], 1, 'Hz. Muhammed (sav).'),
  mc('Hz. Yunus kıssasından çıkarılabilecek ders hangisidir?', ['Ümitsizliğe düşmemek', 'Hatayı gizlemek', 'Öfkelenmek', 'Kimseye güvenmemek'], 0, 'Tövbe ve ümit.'),
  mc('Kureyş suresi hangi şehirde inmiştir?', ['Mekke', 'Medine', 'Kudüs', 'Taif'], 0, 'Mekke.'),
  dy('Peygamberler yalnızca sözle değil yaşayışlarıyla da örnek olmuştur.', True, 'Örneklik.'),
  dy('Kıssalar yalnızca geçmişi anlatır, bugüne ders vermez.', False, 'İbret ve öğüt verir.'),
  ka('Zorluklar karşısında büyük sabır gösteren beş peygambere ne denir?', ['ülülazm', 'ululazm', 'ülü\'l-azm'], 'Ülülazm.'),
  ka('İnsanları Allah\'a kulluğa ve güzel ahlaka çağırmaya ne denir?', ['davet', 'dâvet'], 'Davet.')])

# 5. Mimarimizde Dinî Motifler (yeni; önceki 5. sınıfın mimari bölümünden yararlanır)
_m = eski(5, 5)['konular'][0]
kaydet(5, 5, [
 konu(1, 'Dinin mimarimize etkisi', kk(5, 5, 1), [
  ('İbadet yerleri ve külliyeler', "<p>İslam'da ibadet için yapılan binalar mimarimizin en güzel örnekleridir. Cuma ve bayram namazlarının kılındığı büyük ibadet yerine <b>cami</b>, daha küçük ve genellikle cuma namazı kılınmayan ibadet yerine <b>mescit</b> denir.</p><p>Caminin çevresinde medrese, kütüphane, aşevi (imaret), hamam ve şifahane gibi yapılarla kurulan yapı topluluğuna <b>külliye</b> denir. Külliyeler ibadetin yanında eğitim, sağlık ve yardımlaşma merkezleriydi.</p>"),
 ] + [(a['b'], a['h']) for a in _m['anlatim'][1:2]], [
  ex('Süleymaniye Külliyesi\'nde cami, medrese, imaret ve şifahane bulunur. Bu yapılar dinin hangi alanlara etkisini gösterir?', ['Cami: ibadet', 'Medrese: eğitim', 'İmaret: yardımlaşma', 'Şifahane: sağlık'], 'İbadet, eğitim, yardımlaşma ve sağlık.'),
  ex('Cami ile mescit arasındaki fark nedir?', ['Cami: cuma ve bayram namazı kılınır, büyüktür', 'Mescit: küçük, genellikle cuma kılınmaz'], 'Cuma ve bayram namazının kılınıp kılınmaması ve büyüklük.')],
 [mc('Cami çevresindeki medrese, imaret, hamam gibi yapı topluluğuna ne denir?', ['Külliye', 'Kervansaray', 'Saray', 'Kale'], 0, 'Külliye.'),
  mc('Genellikle cuma namazı kılınmayan küçük ibadet yerine ne denir?', ['Cami', 'Mescit', 'Medrese', 'Türbe'], 1, 'Mescit.'),
  mc('Külliyelerde yoksullara yemek dağıtılan bölüm hangisidir?', ['İmaret', 'Medrese', 'Minare', 'Mihrap'], 0, 'İmaret.'),
  dy('Külliyeler yalnızca ibadet için kullanılırdı.', False, 'Eğitim, sağlık ve yardımlaşma da.'),
  dy('Mimar Sinan, Osmanlı döneminin ünlü mimarıdır.', True, 'Mimar Sinan.'),
  ka('Külliyelerde hastaların tedavi edildiği bölüme ne denir?', ['şifahane', 'darüşşifa', 'dârüşşifa'], 'Şifahane (darüşşifa).')]),
 konu(2, 'Camileri tanıyalım; kültürümüzden cami örnekleri', kk(5, 5, 2, 3), [
  ('Caminin bölümleri', tablo(['Bölüm', 'Ne işe yarar?'], ['Mihrap', 'Kıble yönünü gösteren, imamın namaz kıldırdığı oyuk'], ['Minber', 'Cuma ve bayramlarda hutbe okunan merdivenli yer'], ['Kürsü', 'Vaaz verilen yükseltilmiş yer'], ['Minare', 'Ezanın okunduğu yüksek kule; şerefe denen balkonları vardır'], ['Kubbe', 'Ana mekânı örten yarım küre biçimli çatı'], ['Şadırvan', 'Avluda abdest alınan musluklu yapı'], ['Son cemaat yeri', 'Caminin girişindeki, namaza geç kalanların da kullandığı bölüm'], ['Müezzin mahfili', 'Müezzinin bulunduğu yüksek bölüm'])),
  ('Cami örnekleri', tablo(['Cami', 'Şehir', 'Öne çıkan özellik'], ['Selimiye Camii', 'Edirne', 'Mimar Sinan\'ın "ustalık eserim" dediği cami; UNESCO Dünya Mirası'], ['Süleymaniye Camii', 'İstanbul', 'Mimar Sinan\'ın "kalfalık eserim" dediği külliye'], ['Sultanahmet Camii', 'İstanbul', 'Altı minaresi ve mavi çinileri'], ['Divriği Ulu Camii ve Darüşşifası', 'Sivas', 'Taş işçiliği; UNESCO Dünya Mirası'], ['Bursa Ulu Camii', 'Bursa', '20 kubbesi ve hat yazıları'])),
 ], [ex('Bir öğrenci camide imamın namaz kıldırdığı bölümle hutbe okunan bölümü karıştırıyor. Doğrusunu yazınız.', ['İmamın namaz kıldırdığı oyuk: mihrap', 'Hutbe okunan merdivenli yer: minber'], 'Mihrap: namaz kıldırılan yer; minber: hutbe okunan yer.'),
     ex('Mimar Sinan\'ın çıraklık, kalfalık ve ustalık eserleri hangileridir?', ['Çıraklık: Şehzade Camii', 'Kalfalık: Süleymaniye', 'Ustalık: Selimiye'], 'Şehzade, Süleymaniye, Selimiye.')],
 [mc('Ezanın okunduğu yüksek kuleye ne denir?', ['Kubbe', 'Minare', 'Mihrap', 'Şadırvan'], 1, 'Minare.'),
  mc('Kıble yönünü gösteren bölüm hangisidir?', ['Minber', 'Mihrap', 'Kürsü', 'Avlu'], 1, 'Mihrap.'),
  mc('Selimiye Camii hangi şehirdedir?', ['Bursa', 'Edirne', 'Konya', 'Sivas'], 1, 'Edirne.'),
  mc('Abdest alınan musluklu yapıya ne denir?', ['Şadırvan', 'Minber', 'Mahfil', 'Şerefe'], 0, 'Şadırvan.'),
  dy('Divriği Ulu Camii UNESCO Dünya Mirası listesindedir.', True, 'Sivas.'),
  ka('Cuma ve bayramlarda hutbe okunan merdivenli yere ne denir?', ['minber'], 'Minber.')])],
 [ex('Bir camiyi gezen öğrenci "kubbe, minare, mihrap, şadırvan" gördüğünü yazıyor. Bunlardan hangisi caminin dışında, avluda bulunur?', ['Kubbe ve mihrap ana mekândadır', 'Minare dışarıdadır ama bina ile bağlıdır', 'Şadırvan avludadır'], 'Şadırvan.'),
  ex('Külliyelerin toplum hayatına iki katkısını yazınız.', ['Eğitim (medrese)', 'Yardımlaşma (imaret) ve sağlık (şifahane)'], 'Eğitim ve yardımlaşma (ayrıca sağlık).')],
 [mc('Sultanahmet Camii\'nin kaç minaresi vardır?', ['2', '4', '6', '8'], 2, '6.'),
  mc('Mimar Sinan\'ın "kalfalık eserim" dediği cami hangisidir?', ['Selimiye', 'Süleymaniye', 'Şehzade', 'Sultanahmet'], 1, 'Süleymaniye.'),
  mc('Vaaz verilen yükseltilmiş yere ne denir?', ['Kürsü', 'Mihrap', 'Şerefe', 'Kubbe'], 0, 'Kürsü.'),
  mc('Minarenin balkonuna ne denir?', ['Şerefe', 'Mahfil', 'Avlu', 'Revak'], 0, 'Şerefe.'),
  mc('20 kubbesiyle bilinen cami hangisidir?', ['Bursa Ulu Camii', 'Selimiye', 'Divriği Ulu Camii', 'Kocatepe'], 0, 'Bursa Ulu Camii.'),
  mc('Külliyede öğrencilerin eğitim gördüğü bölüm hangisidir?', ['Medrese', 'İmaret', 'Hamam', 'Şadırvan'], 0, 'Medrese.'),
  dy('Cami ile mescit aynı büyüklükte olmak zorundadır.', False, 'Mescit daha küçüktür.'),
  dy('Son cemaat yeri caminin giriş bölümündedir.', True, 'Giriş.'),
  ka('Mimar Sinan\'ın "ustalık eserim" dediği cami hangisidir?', ['selimiye', 'selimiye camii'], 'Selimiye.'),
  ka('Ana mekânı örten yarım küre biçimli çatıya ne denir?', ['kubbe'], 'Kubbe.')])

# ======================================================================= 6. SINIF
# 1. Peygamber ve İlahi Kitap İnancı: önceki 6. sınıf + Felak suresi
tasi(6, 1, 6, 1, degis=lambda u: ek_bolum(u['konular'][1], 'Bir sure öğreniyorum: Felak suresi',
    sure('Felak', 113, 5, 'Mekke', 'De ki: Yarattığı şeylerin kötülüğünden, karanlığı çöktüğünde gecenin kötülüğünden, düğümlere üfleyenlerin kötülüğünden ve kıskandığı zaman kıskancın kötülüğünden sabahın Rabbine sığınırım.', 'Her türlü kötülükten Allah\'a sığınmak; kıskançlığın zararını bilmek.'),
    [mc('Felak suresinde kimin kötülüğünden Allah\'a sığınılır?', ['Kıskançlık edenin', 'Yardım edenin', 'Selam verenin', 'Doğru sözlünün'], 0, 'Kıskancın kötülüğünden.')]))

# 2. Ramazan ve Oruç: önceki 5. sınıf + iftar duası
tasi(6, 2, 5, 2, degis=lambda u: ek_bolum(u['konular'][1], 'Bir dua öğreniyorum: İftar duası',
    "<p class='not'><i>Allâhümme leke sumtü ve bike âmentü ve aleyke tevekkeltü ve alâ rızkıke eftartü.</i></p><p><b>Anlamı (özet):</b> Allah'ım, senin rızan için oruç tuttum, sana inandım, sana güvendim ve senin verdiğin rızıkla orucumu açtım.</p><p>İftar duası, orucun Allah rızası için tutulduğunu ve rızkın O'ndan geldiğini hatırlatır.</p>",
    [mc('İftar duasında "senin verdiğin rızıkla orucumu açtım" ifadesi neyi hatırlatır?', ['Rızkın Allah\'tan geldiğini', 'Orucun zor olduğunu', 'Sahuru', 'Teravihi'], 0, 'Rızık Allah\'tandır.')]))

# 3. Ahlaki Davranışlar (önceki 5. sınıf adap konusu + yeni konular)
kaydet(6, 3, [
 konu(1, 'Doğru sözlü ve merhametli olmak', kk(6, 3, 1, 2), [
  ('Doğru sözlülük', "<p><b>Doğruluk</b>; sözde, davranışta ve işte dürüst olmaktır. Peygamberimiz gençliğinde bile <b>el-Emîn</b> (güvenilir) diye anılmıştır. Yalan, güveni yok eder; doğruluk ise insanlar arasında güveni ve huzuru artırır.</p>" + tablo(['Doğruluk örneği', 'Doğruluğa aykırı'], ['Hatasını kabul etmek', 'Suçu başkasına atmak'], ['Sınavda kendi bilgisiyle cevap vermek', 'Kopya çekmek'], ['Verdiği sözü tutmak', 'Sözünden dönmek'])),
  ('Merhamet', "<p><b>Merhamet</b>; başkalarının acısını hissetmek ve onlara iyilik yapmaktır. Merhamet yalnız insanlara değil hayvanlara ve doğaya da gösterilir. Peygamberimiz, susuz kalan bir köpeğe su veren kişinin bu iyiliği sayesinde bağışlandığını anlatmıştır.</p>"),
 ], [ex('Ali top oynarken komşunun camını kırıyor ve kimse görmüyor. Doğru sözlü biri olarak ne yapmalıdır?', ['Olanı komşusuna anlatır', 'Özür diler, zararı karşılamaya çalışır'], 'Hatasını kabul edip özür dilemeli ve zararı telafi etmeli.'),
     ex('Merhametin hayvanlara yönelik iki örneğini yazınız.', ['Sokak hayvanlarına su ve mama bırakmak', 'Hayvanlara eziyet etmemek'], 'Su-mama bırakmak, eziyet etmemek.')],
 [mc('Peygamberimizin gençliğinde "güvenilir" anlamında aldığı ad nedir?', ['el-Emîn', 'Halil', 'Kelim', 'Sıddık'], 0, 'el-Emîn.'),
  mc('Hangisi doğruluğa aykırıdır?', ['Kopya çekmek', 'Sözünü tutmak', 'Hatasını kabul etmek', 'Emaneti korumak'], 0, 'Kopya.'),
  mc('Başkalarının acısını hissedip iyilik yapmaya ne denir?', ['Merhamet', 'Kibir', 'Haset', 'İsraf'], 0, 'Merhamet.'),
  dy('Merhamet yalnızca insanlara gösterilir.', False, 'Hayvanlara ve doğaya da.'),
  dy('Yalan insanlar arasındaki güveni azaltır.', True, 'Güven.'),
  ka('Sözde, davranışta ve işte dürüst olmaya ne denir?', ['doğruluk', 'dürüstlük', 'sıdk'], 'Doğruluk.')]),
 konu_al(5, 3, 1, 2, kk(6, 3, 3)),
 konu(3, 'Vatanımızı sevmek; Kunut duaları', kk(6, 3, 4, 5), [
  ('Vatan sevgisi', "<p><b>Vatan</b>, üzerinde özgürce yaşadığımız, ibadet ettiğimiz topraklardır. Vatanı sevmek; onu korumak, temiz tutmak, kurallara uymak ve ülkemize faydalı olmakla gösterilir. Vatan uğruna canını verene <b>şehit</b>, savaşa katılıp sağ dönene <b>gazi</b> denir. Şehitlerimizi rahmetle anar, gazilerimize saygı duyarız.</p>"),
  ('Bir dua öğreniyorum: Kunut duaları', "<p>Kunut duaları <b>vitir namazının</b> üçüncü rekâtında okunur. İki duadan oluşur; birincisi <i>\"Allâhümme innâ nesteînüke…\"</i> diye başlar.</p><p class='not'><b>Anlamı (özet):</b> Allah'ım! Senden yardım ister, bağışlanma diler, sana inanır ve güveniriz. Bize verdiğin nimetler için sana şükreder, nankörlük etmeyiz. Yalnız sana kulluk eder, rahmetini umar ve azabından korkarız.</p>"),
 ], [ex('Vatan sevgisini gösteren iki günlük davranış yazınız.', ['Parkı, okulu temiz tutmak', 'Kurallara uymak, kamu malını korumak'], 'Çevreyi temiz tutmak ve kamu malını korumak.'),
     ex('Şehit ile gazi arasındaki fark nedir?', ['Şehit: vatan uğruna hayatını kaybeden', 'Gazi: savaşa katılıp sağ dönen'], 'Şehit can verir, gazi sağ döner.')],
 [mc('Kunut duaları hangi namazda okunur?', ['Vitir', 'Sabah', 'Cuma', 'Bayram'], 0, 'Vitir namazı.'),
  mc('Vatan uğruna savaşa katılıp sağ dönen kişiye ne denir?', ['Şehit', 'Gazi', 'Muhacir', 'Ensar'], 1, 'Gazi.'),
  mc('Hangisi vatan sevgisinin göstergesi değildir?', ['Kamu malına zarar vermek', 'Çevreyi korumak', 'Kurallara uymak', 'Ülkesine faydalı olmak'], 0, 'Zarar vermek.'),
  dy('Kunut duaları iki duadan oluşur.', True, 'İki dua.'),
  dy('Vatan, yalnızca haritadaki bir çizgidir; duygusal değeri yoktur.', False, 'Vatan değerlidir.'),
  ka('Vatan uğruna hayatını kaybeden kişiye ne denir?', ['şehit', 'şehid'], 'Şehit.')])],
 [ex('Sınıfta kaybolan bir kalemi bulan Zeynep, kalemi sahibine veriyor; teneffüste de yaşlı bir bekçiye yardım ediyor. Zeynep hangi iki ahlaki davranışı gösteriyor?', ['Kalemi vermek: dürüstlük, emanete saygı', 'Bekçiye yardım: merhamet'], 'Doğruluk ve merhamet.'),
  ex('"Selam vermek, teşekkür etmek, izin istemek" hangi kavramın örnekleridir?', ['Bunlar görgü kurallarıdır'], 'Adap ve nezaket.')],
 [mc('Hangisi merhamete örnektir?', ['Yaralı bir kuşu veterinere götürmek', 'Hayvanlara taş atmak', 'Arkadaşıyla alay etmek', 'Sıra kavgası yapmak'], 0, 'Merhamet.'),
  mc('Vitir namazının kaçıncı rekâtında kunut duaları okunur?', ['Birinci', 'İkinci', 'Üçüncü', 'Dördüncü'], 2, 'Üçüncü.'),
  mc('Hangisi nezaket kurallarından biridir?', ['Konuşanın sözünü kesmek', 'İzin isteyerek odaya girmek', 'Yüksek sesle bağırmak', 'Teşekkür etmemek'], 1, 'İzin istemek.'),
  mc('"Sözünde durmak" hangi değerle ilgilidir?', ['Doğruluk', 'Cimrilik', 'Kibir', 'İsraf'], 0, 'Doğruluk.'),
  mc('Kunut dualarında Allah\'a karşı hangi tutumdan uzak durulacağı söylenir?', ['Nankörlük', 'Şükür', 'Güven', 'Umut'], 0, 'Nankörlük.'),
  mc('Şehitleri anmak hangi değeri gösterir?', ['Vefa', 'Bencillik', 'İsraf', 'Haset'], 0, 'Vefa.'),
  dy('Kopya çekmek doğruluk ilkesine aykırıdır.', True, 'Dürüstlük.'),
  dy('Gazi, vatan için savaşa katılıp sağ dönen kişidir.', True, 'Gazi.'),
  ka('Görgü, incelik ve güzel davranış kurallarına ne denir?', ['adap', 'âdap', 'adab'], 'Adap.'),
  ka('Başkalarının acısını hissedip iyilik yapma duygusuna ne denir?', ['merhamet'], 'Merhamet.')])

# 4. Peygamberliğinden Önce Hz. Muhammed (yeni konu + önceki 5. sınıfın çocukluk-gençlik konusu)
kaydet(6, 4, [
 konu(1, "Hz. Muhammed'in (sav) doğduğu çevre ve Fil suresi", kk(6, 4, 1), [
  ('Cahiliye Dönemi', "<p>Hz. Muhammed'in (sav) doğduğu dönemde Arap Yarımadası'nda yaşanan inanç ve ahlak bozulmasına <b>Cahiliye Dönemi</b> denir.</p>" + tablo(['Alan', 'Durum'], ['İnanç', 'Kâbe\'nin çevresine putlar konmuştu; çoğu kişi putlara tapıyordu'], ['Toplum', 'Kabileler arasında kan davaları ve savaşlar vardı'], ['Kadın ve çocuk', 'Kız çocuklarına ve kadınlara değer verilmiyordu'], ['Ekonomi', 'Ticaret önemliydi; panayırlarda alışveriş ve şiir yarışmaları yapılırdı'])),
  ('Kâbe ve Fil olayı', "<p><b>Kâbe</b>, Hz. İbrahim ve oğlu Hz. İsmail tarafından tek Allah'a ibadet için inşa edilmiştir. Peygamberimizin doğduğu yıl (571) Ebrehe adlı komutan Kâbe'yi yıkmak için fillerle Mekke'ye gelmiş, ancak Allah onları ebabil kuşlarıyla durdurmuştur. Bu yüzden o yıla <b>Fil Yılı</b> denir.</p>" +
   sure('Fil', 105, 5, 'Mekke', 'Rabbin fil sahiplerine ne yaptı, görmedin mi? Onların tuzaklarını boşa çıkarmadı mı? Üzerlerine sürü sürü kuşlar gönderdi; kuşlar onlara pişmiş çamurdan taşlar attı ve onları yenmiş ekin yaprağı gibi yaptı.', 'Allah\'ın Kâbe\'yi koruduğunu; güce ve kibre güvenen zalimlerin sonunun iyi olmadığını.')),
 ], [ex('Peygamberimizin doğduğu yıla neden "Fil Yılı" denmiştir?', ['Ebrehe fillerle Kâbe\'yi yıkmaya geldi', 'Allah ebabil kuşlarıyla onları durdurdu', 'Aynı yıl Peygamberimiz doğdu'], 'Ebrehe\'nin fil ordusunun Kâbe\'ye saldırdığı yıl olduğu için.'),
     ex('Cahiliye Dönemi\'nin iki özelliğini yazınız.', ['Putperestlik', 'Kabile kavgaları, kız çocuklarına değer verilmemesi'], 'Putlara tapılması ve kabile kavgaları.')],
 [mc('Kâbe\'yi kim inşa etmiştir?', ['Hz. Nuh ve Hz. Sam', 'Hz. İbrahim ve Hz. İsmail', 'Hz. Musa ve Hz. Harun', 'Ebrehe'], 1, 'Hz. İbrahim ve Hz. İsmail.'),
  mc('Kâbe\'yi yıkmak için fillerle gelen komutan kimdir?', ['Ebrehe', 'Ebu Cehil', 'Ebu Talip', 'Abdulmuttalib'], 0, 'Ebrehe.'),
  mc('Fil suresi kaç ayettir?', ['3', '4', '5', '6'], 2, '5.'),
  mc('Hangisi Cahiliye Dönemi\'nin özelliklerinden biri değildir?', ['Putperestlik', 'Kabile kavgaları', 'Kadınlara değer verilmesi', 'Kan davaları'], 2, 'Kadınlara değer verilmiyordu.'),
  dy('Peygamberimiz 571 yılında doğmuştur.', True, 'Fil Yılı.'),
  ka('Peygamberimizin doğduğu yıla ne ad verilir?', ['fil yılı', 'fil yili'], 'Fil Yılı.')]),
 konu_al(5, 4, 1, 2, kk(6, 4, 2, 3)),
], [ex('Hz. Muhammed\'in gençliğinde Hilfulfudul\'a katılması, Cahiliye Dönemi\'nin hangi sorununa karşı bir tutumdur?', ['Hilfulfudul: haksızlığa uğrayanları koruma topluluğu', 'Cahiliye\'de güçlüler zayıflara haksızlık ediyordu'], 'Haksızlık ve zulme karşı.'),
    ex('Peygamberimiz annesini kaç yaşında kaybetmiş, sonra kimin yanında büyümüştür?', ['6 yaşında annesi Hz. Amine\'yi kaybetti', 'Önce dedesi Abdulmuttalib, sonra amcası Ebu Talip baktı'], '6 yaşında; dedesi Abdulmuttalib ve amcası Ebu Talip.')],
 [mc('Peygamberimiz hangi şehirde doğmuştur?', ['Medine', 'Mekke', 'Taif', 'Kudüs'], 1, 'Mekke.'),
  mc('Peygamberimizin annesinin adı nedir?', ['Hz. Hatice', 'Hz. Amine', 'Hz. Halime', 'Hz. Fatıma'], 1, 'Hz. Amine.'),
  mc('Haksızlığa uğrayanları korumak için kurulan topluluk hangisidir?', ['Hilfulfudul', 'Ensar', 'Muhacir', 'Ashab-ı Suffa'], 0, 'Hilfulfudul.'),
  mc('Kâbe hakemliği olayında Peygamberimiz Hacerü\'l-Esved\'i nasıl yerine koydu?', ['Kendisi tek başına taşıdı', 'Örtünün üzerine koyup kabile temsilcileriyle birlikte taşıdı', 'Taşı bıraktı', 'Kura çekti'], 1, 'Herkesin katılımıyla barış sağladı.'),
  mc('Fil suresinde Ebrehe\'nin ordusunu durduran nedir?', ['Sel', 'Ebabil kuşları', 'Fırtına', 'Deprem'], 1, 'Ebabil kuşları.'),
  mc('Peygamberimiz gençliğinde hangi işle geçimini sağlamıştır?', ['Çobanlık ve ticaret', 'Denizcilik', 'Demircilik', 'Çiftçilik yapmamıştır'], 0, 'Çobanlık ve ticaret.'),
  dy('Peygamberimiz gençliğinde dürüstlüğü nedeniyle el-Emîn olarak anılmıştır.', True, 'el-Emîn.'),
  dy('Cahiliye Dönemi\'nde Kâbe\'nin çevresinde putlar yoktu.', False, 'Putlar vardı.'),
  ka('Peygamberimizin sütannesinin adı nedir?', ['halime', 'hz. halime', 'halime hatun'], 'Hz. Halime.'),
  ka('Peygamberimizin doğduğu dönemde Arap toplumundaki inanç ve ahlak bozulmasına ne ad verilir?', ['cahiliye', 'cahiliye dönemi', 'câhiliye'], 'Cahiliye.')])

# 5. Kültürümüzdeki Dinî Motifler (önceki 5. sınıfın gelenek konusu + edebiyat-musiki)
kaydet(6, 5, [
 konu_al(5, 5, 2, 1, kk(6, 5, 1)),
 konu(2, 'Edebiyatımızda ve musikimizde dinin izleri', kk(6, 5, 2, 3), [
  ('Edebiyatımızda', tablo(['Tür / eser', 'Açıklama'], ['İlahi', 'Allah sevgisini anlatan, ezgiyle okunan şiir; Yunus Emre\'nin ilahileri çok sevilir'], ['Mevlit', 'Peygamberimizin doğumunu anlatan eser; en ünlüsü Süleyman Çelebi\'nin Vesîletü\'n-Necât\'ıdır'], ['Naat', 'Peygamberimizi övmek için yazılan şiir'], ['Münacat', 'Allah\'a yalvarma ve dua şiiri'], ['Tevhit', 'Allah\'ın birliğini anlatan şiir'])),
  ('Musikimizde ve şehir hayatında', "<p><b>Ezan</b> günde beş kez farklı makamlarla okunur; namaz vaktini bildirir. Cuma günü ve cenazelerden önce minareden <b>sala</b> verilir. Peygamberimize dua etmeye ve onu saygıyla anmaya <b>salavat</b> denir.</p><p>Ramazan'da iki minare arasına gerilen ışıklı yazılara <b>mahya</b> denir; bu gelenek bizim kültürümüze özgüdür.</p>"),
 ], [ex('Bir arkadaşınız "Vesîletü\'n-Necât" adını duyuyor. Ona bu eseri iki bilgiyle tanıtınız.', ['Süleyman Çelebi yazmıştır', 'Peygamberimizin doğumunu anlatan mevlittir'], 'Süleyman Çelebi\'nin yazdığı, Peygamberimizin doğumunu anlatan mevlit.'),
     ex('Mahya nedir, ne zaman asılır?', ['İki minare arasına gerilen ışıklı yazı', 'Ramazan ayında'], 'Ramazan\'da minareler arasına gerilen ışıklı yazı.')],
 [mc('Peygamberimizi öven şiire ne denir?', ['Naat', 'Münacat', 'Tevhit', 'Mersiye'], 0, 'Naat.'),
  mc('Allah\'a yalvarma ve dua şiirine ne denir?', ['Münacat', 'Naat', 'Mevlit', 'Destan'], 0, 'Münacat.'),
  mc('Ramazan\'da minareler arasına gerilen ışıklı yazıya ne denir?', ['Mahya', 'Hat', 'Ebru', 'Tezhip'], 0, 'Mahya.'),
  mc('İlahileriyle tanınan Anadolu şairi kimdir?', ['Yunus Emre', 'Mimar Sinan', 'Piri Reis', 'Evliya Çelebi'], 0, 'Yunus Emre.'),
  dy('Ezan namaz vaktini bildirmek için okunur.', True, 'Ezan.'),
  ka('Peygamberimizi saygıyla anıp ona dua etmeye ne denir?', ['salavat', 'salâvat', 'salavat getirmek'], 'Salavat.')])],
 [ex('"Bayramlaşma, kandil simidi, ilahiler, mahya" örneklerini gelenek, edebiyat ve musiki başlıklarına ayırınız.', ['Gelenek: bayramlaşma, kandil simidi, mahya', 'Edebiyat ve musiki: ilahiler'], 'Gelenek: bayramlaşma, kandil simidi, mahya; edebiyat/musiki: ilahiler.'),
  ex('Ezan ve sala arasındaki farkı yazınız.', ['Ezan: beş vakit namaza çağrı', 'Sala: cuma ve cenazelerden önce verilen duyuru'], 'Ezan namaza çağırır; sala cuma ve cenazeleri duyurur.')],
 [mc('Süleyman Çelebi\'nin ünlü eseri hangisidir?', ['Vesîletü\'n-Necât', 'Divan', 'Seyahatname', 'Mesnevi'], 0, 'Vesîletü\'n-Necât.'),
  mc('Allah\'ın birliğini anlatan şiire ne denir?', ['Tevhit', 'Naat', 'Mersiye', 'Koşma'], 0, 'Tevhit.'),
  mc('Cuma ve cenazelerden önce minareden yapılan duyuruya ne denir?', ['Sala', 'Ezan', 'Kamet', 'Mahya'], 0, 'Sala.'),
  mc('Hangisi dinin dilimize yansımasına örnektir?', ['"Maşallah" demek', 'Futbol oynamak', 'Bilgisayar kullanmak', 'Bisiklet sürmek'], 0, 'Maşallah.'),
  mc('Mevlit hangi konuyu anlatır?', ['Peygamberimizin doğumunu', 'Kurban\'ı', 'Haccı', 'Fil olayını'], 0, 'Doğum.'),
  mc('Hangisi vakıf eserine örnektir?', ['Çeşme', 'Alışveriş merkezi', 'Otopark', 'Fabrika'], 0, 'Çeşme.'),
  dy('Mahya geleneği bizim kültürümüze özgüdür.', True, 'Mahya.'),
  dy('İlahiler yalnızca düz yazı olarak okunur.', False, 'Ezgiyle okunur.'),
  ka('Allah sevgisini anlatan, ezgiyle okunan dinî şiire ne denir?', ['ilahi', 'ilâhi', 'ilahî'], 'İlahi.'),
  ka('Peygamberimizi öven şiire ne denir?', ['naat', 'na\'t'], 'Naat.')])

# ======================================================================= 7. SINIF
tasi(7, 1, 7, 1, degis=lambda u: ek_bolum(u['konular'][1], 'Bir sure öğreniyorum: Nâs suresi',
    sure('Nâs', 114, 6, 'Mekke', 'De ki: İnsanların Rabbine, insanların hükümdarına, insanların ilahına sığınırım; sinsi vesvesecinin, insanların kalplerine kötü düşünceler fısıldayanın kötülüğünden. O vesveseci cinlerden de olabilir, insanlardan da.', 'Kötü düşüncelerden ve kötü telkinlerden Allah\'a sığınmak; çevremizdeki kötü yönlendirmelere karşı dikkatli olmak.'),
    [mc('Nâs suresi Kur\'an\'ın kaçıncı suresidir?', ['1', '108', '112', '114'], 3, 'Son sure, 114.')]))
tasi(7, 2, 7, 2, degis=lambda u: ek_bolum(u['konular'][1], 'Bir sure öğreniyorum: Kâfirûn suresi',
    sure('Kâfirûn', 109, 6, 'Mekke', 'De ki: Ey inkâr edenler! Ben sizin taptıklarınıza tapmam; siz de benim kulluk ettiğime kulluk etmiyorsunuz. Sizin dininiz size, benim dinim banadır.', 'İnançta zorlama olmaması; kendi inancına bağlı kalırken başkalarıyla saygı içinde yaşamak.'),
    [mc('"Sizin dininiz size, benim dinim banadır." ifadesi hangi surededir?', ['Kâfirûn', 'Kevser', 'Fil', 'Asr'], 0, 'Kâfirûn.')]))
tasi(7, 3, 7, 5)
tasi(7, 4, 6, 4, degis=lambda u: ek_bolum(u['konular'][1], 'Bir sure öğreniyorum: Nasr suresi',
    sure('Nasr', 110, 3, 'Medine', 'Allah\'ın yardımı ve zafer gelip insanların akın akın Allah\'ın dinine girdiğini gördüğünde Rabbini överek tesbih et ve O\'ndan bağışlanma dile. O, tövbeleri çok kabul edendir.', 'Başarı ve zaferin Allah\'ın yardımıyla geldiğini bilmek; başarıda kibre kapılmayıp şükretmek ve tövbe etmek.'),
    [mc('Nasr suresine göre zafer kazanıldığında ne yapılmalıdır?', ['Allah\'ı övüp bağışlanma dilemek', 'Övünmek', 'Ganimeti saklamak', 'İntikam almak'], 0, 'Tesbih ve istiğfar.')]))

# 5. Yaşayan Dünya Dinleri (yeni)
kaydet(7, 5, [
 konu(1, 'Yahudilik ve Hristiyanlık', kk(7, 5, 1, 2), [
  ('Yahudilik', tablo(['Konu', 'Bilgi'], ['Peygamber', 'Hz. Musa'], ['Kutsal kitap', 'Tevrat (Tanah\'ın ilk bölümü)'], ['İbadet yeri', 'Sinagog (havra)'], ['Din adamı', 'Haham'], ['Kutsal gün', 'Şabat (cuma akşamından cumartesi akşamına)'], ['Bazı bayramlar', 'Pesah (Hamursuz), Yom Kippur (Kefaret günü)']) +
   "<p>Yahudilik tek Tanrı inancına dayanır. Yahudiler, Hz. Musa'ya verilen On Emir'i önemli sayar.</p>"),
  ('Hristiyanlık', tablo(['Konu', 'Bilgi'], ['Peygamber', 'Hz. İsa'], ['Kutsal kitap', 'Kitab-ı Mukaddes (Eski Ahit ve Yeni Ahit; dört İncil Yeni Ahit\'tedir)'], ['İbadet yeri', 'Kilise'], ['Din adamı', 'Papaz, rahip'], ['Kutsal gün', 'Pazar'], ['Bazı bayramlar', 'Noel, Paskalya'], ['Başlıca mezhepler', 'Katolik, Ortodoks, Protestan']) +
   "<p>Hristiyanlar Tanrı'yı Baba, Oğul ve Kutsal Ruh olarak üçlü bir birlik içinde düşünür; buna <b>teslis</b> denir. İslam ise Hz. İsa'yı Allah'ın peygamberi olarak kabul eder.</p>"),
 ], [ex('Bir turist rehberi "Bu yapı bir sinagogdur." diyor. Bu bilgiden yapının hangi dine ait olduğunu ve orada kimin görev yaptığını çıkarınız.', ['Sinagog: Yahudilerin ibadet yeri', 'Din adamı: haham'], 'Yahudilik; haham.'),
     ex('Yahudilik ve Hristiyanlığın kutsal günlerini karşılaştırınız.', ['Yahudilik: Şabat (cumartesi)', 'Hristiyanlık: pazar'], 'Yahudilikte cumartesi (Şabat), Hristiyanlıkta pazar.')],
 [mc('Yahudilerin ibadet yerine ne denir?', ['Kilise', 'Sinagog', 'Tapınak', 'Pagoda'], 1, 'Sinagog.'),
  mc('Hristiyanlığın kutsal günü hangisidir?', ['Cuma', 'Cumartesi', 'Pazar', 'Pazartesi'], 2, 'Pazar.'),
  mc('Hangisi Hristiyanlığın mezheplerinden biri değildir?', ['Katolik', 'Ortodoks', 'Protestan', 'Şabat'], 3, 'Şabat, Yahudilikte kutsal gündür.'),
  mc('Yahudilikte din adamına ne denir?', ['Haham', 'Papaz', 'Keşiş', 'Brahman'], 0, 'Haham.'),
  dy('Noel ve Paskalya Hristiyanların bayramlarıdır.', True, 'Bayramlar.'),
  ka('Yahudilerin kutsal kitabının adı nedir?', ['tevrat', 'tora', 'tanah'], 'Tevrat.')]),
 konu(2, 'Hinduizm ve Budizm', kk(7, 5, 3, 4), [
  ('Hinduizm', "<p>Hinduizm Hindistan'da ortaya çıkmıştır; belirli bir kurucusu yoktur. Kutsal metinleri <b>Vedalar</b>dır. Ganj Nehri kutsal sayılır.</p>" + tablo(['Kavram', 'Anlamı'], ['Karma', 'Kişinin yaptıklarının sonucunu bu ya da sonraki hayatta göreceği inancı'], ['Samsara (reenkarnasyon)', 'Ruhun ölümden sonra başka bir bedende yeniden doğduğu inancı'], ['Kast sistemi', 'Toplumu doğuştan belirlenen sınıflara ayıran düzen'], ['Diwali', 'Işık bayramı'])),
  ('Budizm', "<p>Budizm, <b>Siddhartha Gautama</b> (Buda, \"aydınlanmış\") tarafından Hindistan'da kurulmuştur. Acıdan kurtulmayı amaçlar.</p>" + tablo(['Kavram', 'Anlamı'], ['Dört Yüce Gerçek', 'Hayatta acı vardır; acının sebebi arzudur; acı sona erdirilebilir; bunun yolu Sekiz Dilimli Yol\'dur'], ['Sekiz Dilimli Yol', 'Doğru görüş, doğru söz, doğru davranış gibi sekiz ilke'], ['Nirvana', 'Arzulardan ve acıdan kurtularak ulaşılan huzur hâli'], ['Kutsal metin', 'Tripitaka (Üç Sepet)'], ['İbadet yeri', 'Tapınak (pagoda); din adamı: keşiş'])),
 ], [ex('Karma ve samsara inançları arasında nasıl bir ilişki vardır?', ['Karma: yapılanların sonucu', 'Samsara: yeniden doğuş', 'Hinduizme göre kişinin yeni hayatı karmasına göre belirlenir'], 'Hinduizme göre yeniden doğuşun nasıl olacağını karma belirler.'),
     ex('Budizmin kurucusunun asıl adı nedir, "Buda" ne demektir?', ['Siddhartha Gautama', 'Buda: aydınlanmış'], 'Siddhartha Gautama; aydınlanmış.')],
 [mc('Hinduizmin kutsal metinlerine ne denir?', ['Vedalar', 'Tripitaka', 'İncil', 'Tevrat'], 0, 'Vedalar.'),
  mc('Budizmde arzulardan ve acıdan kurtularak ulaşılan huzur hâline ne denir?', ['Karma', 'Nirvana', 'Kast', 'Şabat'], 1, 'Nirvana.'),
  mc('Toplumu doğuştan sınıflara ayıran düzen hangi dinle ilişkilidir?', ['Hinduizm', 'Budizm', 'Hristiyanlık', 'Yahudilik'], 0, 'Kast sistemi, Hinduizm.'),
  mc('Hinduizmde kutsal sayılan nehir hangisidir?', ['Nil', 'Ganj', 'Fırat', 'Tuna'], 1, 'Ganj.'),
  dy('Hinduizmin belirli bir kurucusu yoktur.', True, 'Kurucusu belli değil.'),
  ka('Budizmin kutsal metninin adı nedir?', ['tripitaka', 'üç sepet'], 'Tripitaka.')])],
 [ex('Tabloyu tamamlayınız: Kilise – ? ; Sinagog – ? ; Pagoda – ?', ['Kilise: Hristiyanlık', 'Sinagog: Yahudilik', 'Pagoda: Budizm'], 'Hristiyanlık, Yahudilik, Budizm.'),
  ex('Farklı dinlere mensup insanlarla bir arada yaşarken nasıl davranmalıyız?', ['İnançlara saygı', 'Kâfirûn suresi: inançta zorlama yoktur', 'Ortak değerler: dürüstlük, yardımlaşma'], 'İnançlarına saygı göstererek, zorlamadan, ortak değerlerde birleşerek.')],
 [mc('Hz. Musa\'nın getirdiği din hangisidir?', ['Yahudilik', 'Hristiyanlık', 'Budizm', 'Hinduizm'], 0, 'Yahudilik.'),
  mc('Kitab-ı Mukaddes hangi dinin kutsal kitabıdır?', ['Hristiyanlık', 'Hinduizm', 'Budizm', 'Şintoizm'], 0, 'Hristiyanlık.'),
  mc('Budizmin kurucusu kimdir?', ['Siddhartha Gautama', 'Konfüçyüs', 'Zerdüşt', 'Lao Tzu'], 0, 'Siddhartha Gautama.'),
  mc('Ruhun ölümden sonra başka bir bedende yeniden doğduğu inancına ne denir?', ['Samsara', 'Nirvana', 'Teslis', 'Şabat'], 0, 'Samsara.'),
  mc('Hangisi Yahudilikte bir bayramdır?', ['Pesah', 'Noel', 'Diwali', 'Paskalya'], 0, 'Pesah.'),
  mc('Hristiyanlıkta din adamına ne denir?', ['Papaz', 'Haham', 'Keşiş', 'Brahman'], 0, 'Papaz (rahip).'),
  dy('Diwali Hinduların ışık bayramıdır.', True, 'Diwali.'),
  dy('Budizm acıdan kurtulmayı amaçlamaz.', False, 'Amaç acıdan kurtulmaktır.'),
  ka('Hristiyanların ibadet yerine ne denir?', ['kilise'], 'Kilise.'),
  ka('Kişinin yaptıklarının sonucunu göreceği Hindu inancına ne denir?', ['karma'], 'Karma.')])

# ======================================================================= 8. SINIF
# 1. Kader İnancı: Hz. Musa/Ayetelkürsi konusu 4. üniteye geçer; yerine Tebbet suresi
def _kader(u):
    u['konular'] = u['konular'][:2]
    ek_bolum(u['konular'][1], 'Bir sure öğreniyorum: Tebbet suresi',
        sure('Tebbet', 111, 5, 'Mekke', 'Ebu Leheb\'in elleri kurusun, kurudu da. Malı ve kazandıkları ona fayda vermedi. O alevli bir ateşe girecek; karısı da odun taşıyıcı olarak. Boynunda hurma lifinden bir ip olacak.', 'İnsanın sonucunun malına değil, inanç ve davranışlarına bağlı olduğunu; hakka karşı çıkanın kendi yaptıklarının sonucunu göreceğini.'),
        [mc('Tebbet suresinde kimin malının kendisine fayda vermediği bildirilir?', ['Ebu Leheb', 'Ebu Talip', 'Ebrehe', 'Firavun'], 0, 'Ebu Leheb.')])
tasi(8, 1, 8, 1, yasak=r'musa|kürsi|kürsî|firavun', degis=_kader)
YAZ[(8, 1)]['test'] += [
  mc('Tebbet suresinin ana mesajı hangisidir?', ['İnsanı malı değil inanç ve davranışları kurtarır', 'Zenginlik her şeyi çözer', 'Kader insanı sorumluluktan kurtarır', 'Çalışmak gereksizdir'], 0, 'Mal fayda vermez; yapılanlar önemlidir.'),
  dy('Kader inancı, insanı tembelliğe değil çalışıp sonra Allah\'a güvenmeye (tevekkül) yöneltir.', True, 'Önce emek, sonra tevekkül.')]
tasi(8, 2, 8, 2)
tasi(8, 3, 8, 3)

# 4. Kur'an ve İnsan (yeni konu + önceki Hz. Muhammed'in örnekliği konusu + önceki Ayetelkürsi bölümü)
_ak = [a for a in eski(8, 1)['konular'][2]['anlatim'] if 'Kürsi' in a['b']]
kaydet(8, 4, [
 konu(1, "Kur'an-ı Kerim'de insan ve Kur'an'ın rehberliği", kk(8, 4, 1, 2), [
  ('Kur\'an\'da insanın özellikleri', "<p>Kur'an'a göre insan, en güzel biçimde yaratılmış, <b>akıl ve irade</b> verilmiş, yaptıklarından <b>sorumlu</b> bir varlıktır. İnsan hem iyiliğe hem kötülüğe yönelebilir; seçimini kendisi yapar.</p>" +
   tablo(['Özellik', 'Açıklama'], ['Akıl', 'Doğruyu yanlıştan ayırma gücü'], ['İrade', 'Seçme ve karar verme özgürlüğü'], ['Sorumluluk', 'Yaptıklarının hesabını verecek olmak'], ['Uyarılan zaaflar', 'Acelecilik, nankörlük, cimrilik gibi eğilimler'])),
  ('Kur\'an\'ın rehberliği', "<p>Kur'an-ı Kerim insanı doğru yola iletir; buna <b>hidayet</b> denir. Kur'an inanç, ibadet ve ahlakın yanında insanlar arası ilişkilere (<b>muamelat</b>) de yön verir: alışverişte dürüstlük, borcun yazılması, komşu hakkı, aile içi sevgi ve saygı gibi.</p>"),
 ], [ex('Kur\'an\'a göre insanın sorumlu olmasının iki temel şartı nedir?', ['Akıl: doğruyu yanlıştan ayırır', 'İrade: seçme özgürlüğü'], 'Akıl ve irade.'),
     ex('"Borç verdiğinizde bunu yazın." anlamındaki bir ayet Kur\'an\'ın hangi alandaki rehberliğine örnektir?', ['Borç ilişkisi insanlar arası ilişkidir'], 'Muamelat (insan ilişkileri).')],
 [mc('Kur\'an\'ın insanı doğru yola iletmesine ne denir?', ['Hidayet', 'Kader', 'Hicret', 'Tevekkül'], 0, 'Hidayet.'),
  mc('Kur\'an\'a göre insanı sorumlu kılan özellikler hangileridir?', ['Akıl ve irade', 'Boy ve kilo', 'Zenginlik ve şöhret', 'Yaş ve meslek'], 0, 'Akıl ve irade.'),
  mc('Hangisi muamelat alanına örnektir?', ['Alışverişte dürüstlük', 'Namaz', 'Oruç', 'Melek inancı'], 0, 'Alışveriş.'),
  dy('Kur\'an\'a göre insan yalnızca kötülüğe yatkın yaratılmıştır.', False, 'Hem iyiliğe hem kötülüğe yönelebilir.'),
  dy('İnsan seçimlerinden sorumludur.', True, 'Sorumluluk.'),
  ka('İnsanın seçme ve karar verme özgürlüğüne ne denir?', ['irade', 'cüzi irade', 'cüzî irade'], 'İrade.')]),
 konu_al(8, 4, 1, 2, kk(8, 4, 3)),
 konu(3, "Hz. Lokman'dan öğütler; Ayetelkürsi", kk(8, 4, 4, 5), [
  ('Hz. Lokman\'ın oğluna öğütleri', "<p>Lokman suresinde (12-19. ayetler) bilge bir kişi olan Hz. Lokman'ın oğluna verdiği öğütler anlatılır:</p>" +
   tablo(['Öğüt', 'Alan'], ['Allah\'a ortak koşma', 'İnanç'], ['Anne babana iyilik et, onlara teşekkür et', 'Aile'], ['Namazı kıl', 'İbadet'], ['İyiliği öğütle, kötülükten sakındır', 'Toplum'], ['Başına gelenlere sabret', 'Ahlak'], ['İnsanları küçümseme, kibirlenerek yürüme', 'Ahlak'], ['Yürüyüşünde ölçülü ol, sesini alçalt', 'Görgü'])),
 ] + [(a['b'], a['h']) for a in _ak], [
  ex('Hz. Lokman\'ın öğütlerinden ikisini günümüz okul hayatına uyarlayınız.', ['Sesini alçalt: sınıfta bağırmadan konuşmak', 'İnsanları küçümseme: arkadaşlarıyla alay etmemek'], 'Sınıfta sakin konuşmak ve kimseyi küçümsememek.'),
  ex('Ayetelkürsi\'de Allah\'ın hangi özellikleri anlatılır? İki tanesini yazınız.', ['Diridir, her şeyi ayakta tutar', 'Uyuklamaz ve uyumaz; bilgisi her şeyi kuşatır'], 'Diri olması, uyumaması, bilgisinin her şeyi kuşatması.')],
 [mc('Hz. Lokman\'ın öğütleri hangi surededir?', ['Lokman', 'Yasin', 'Bakara', 'Kevser'], 0, 'Lokman suresi.'),
  mc('Hangisi Hz. Lokman\'ın öğütlerinden biri değildir?', ['Anne babaya iyilik etmek', 'Sesini alçaltmak', 'İnsanları küçümsemek', 'Sabretmek'], 2, 'Küçümsememeyi öğütler.'),
  mc('Ayetelkürsi hangi surenin ayetidir?', ['Bakara', 'Fâtiha', 'Yasin', 'Mülk'], 0, 'Bakara 255.'),
  mc('"Kibirlenerek yürüme" öğüdü hangi alanla ilgilidir?', ['Ahlak', 'Ticaret', 'Sağlık', 'Spor'], 0, 'Ahlak.'),
  dy('Ayetelkürsi\'ye göre Allah uyuklamaz ve uyumaz.', True, 'Bakara 255.'),
  ka('Ayetelkürsi Bakara suresinin kaçıncı ayetidir? (rakamla)', ['255'], '255.')])],
 [ex('"Kur\'an hem Hz. Muhammed\'i örnek gösterir hem Hz. Lokman\'ın öğütlerini aktarır." Bu iki örneğin ortak amacı nedir?', ['Güzel ahlakı somut örneklerle öğretmek'], 'İnsana güzel ahlakı örneklerle öğretmek ve yol göstermek.'),
  ex('Akıl ve iradesi olan insanın Kur\'an\'ın rehberliğine neden ihtiyaç duyduğunu açıklayınız.', ['Akıl her zaman doğruyu tek başına bulamaz', 'Zaaflar (acelecilik, cimrilik) insanı yanıltabilir', 'Kur\'an yol gösterir (hidayet)'], 'Zaaflarına rağmen doğru yolu bulması için.')],
 [mc('Peygamberimizin "güzel örnek" olduğunu anlatan kavram hangisidir?', ['Üsve-i hasene', 'Muamelat', 'Hidayet', 'Kader'], 0, 'Üsve-i hasene.'),
  mc('Hz. Lokman oğluna ilk olarak neyi öğütler?', ['Allah\'a ortak koşmamayı', 'Ticaret yapmayı', 'Yolculuğa çıkmayı', 'Ev yapmayı'], 0, 'Şirk koşmamak.'),
  mc('Hangisi Kur\'an\'da insanın uyarıldığı zaaflardan biridir?', ['Acelecilik', 'Sabır', 'Şükür', 'Merhamet'], 0, 'Acelecilik.'),
  mc('Peygamberimizin sözleri, davranışları ve onayladıklarının bütününe ne denir?', ['Sünnet', 'Ayet', 'Cüz', 'Sure'], 0, 'Sünnet.'),
  mc('Ayetelkürsi\'ye göre göklerde ve yerde olanlar kime aittir?', ['Allah\'a', 'Meleklere', 'Peygamberlere', 'Krallara'], 0, 'Allah\'a.'),
  mc('Hidayet ne demektir?', ['Doğru yola iletilmek', 'Göç etmek', 'Yardımlaşmak', 'Oruç tutmak'], 0, 'Doğru yol.'),
  dy('Hz. Lokman oğluna anne babasına iyilik etmesini öğütler.', True, 'Lokman 14.'),
  dy('Kur\'an yalnızca ibadetlerle ilgili hükümler içerir.', False, 'Ahlak ve muamelat da.'),
  ka('Kur\'an\'ın insanı doğru yola iletmesine ne denir?', ['hidayet'], 'Hidayet.'),
  ka('"En güzel örnek" anlamına gelen kavram nedir?', ['üsve-i hasene', 'üsvetün hasene', 'usve-i hasene', 'üsveihasene'], 'Üsve-i hasene.')])

# 5. Müslümanların Bilim ve Kültüre Katkısı (yeni)
kaydet(8, 5, [
 konu(1, "İslam kültür ve medeniyetinin esasları; İslam'da bilimin önemi", kk(8, 5, 1, 2), [
  ('Bilime verilen önem', "<p>Kur'an'ın ilk inen ayeti <b>\"Oku!\"</b> emriyle başlar. Kur'an insanı evreni gözlemlemeye ve düşünmeye çağırır. Peygamberimiz ilim öğrenmeyi her Müslümana görev saymıştır. Bu anlayış Müslümanları bilim yapmaya yöneltmiştir.</p>"),
  ('Bilim ve kültür kurumları', tablo(['Kurum', 'Yer ve özellik'], ['Beytü\'l-Hikme', 'Bağdat (Abbasiler): çeviri, araştırma ve kütüphane merkezi'], ['Nizamiye Medreseleri', 'Selçuklular döneminde kurulan düzenli eğitim kurumları'], ['Endülüs (Kurtuba)', 'Büyük kütüphaneleri ve üniversiteleriyle Avrupa\'yı etkileyen merkez'], ['Rasathaneler', 'Merağa, Semerkand (Uluğ Bey), İstanbul (Takiyüddin) gözlemevleri'], ['Vakıflar', 'Medrese, kütüphane, şifahane gibi kurumları ayakta tutan yardım kuruluşları'])),
 ], [ex('Beytü\'l-Hikme\'de Yunanca, Farsça ve Hintçe eserlerin Arapçaya çevrilmesi bilimin gelişmesine nasıl katkı sağlamıştır?', ['Farklı medeniyetlerin bilgisi bir araya geldi', 'Müslüman bilginler bu bilgileri geliştirip yeni buluşlar yaptı'], 'Bilgiler bir araya getirilip geliştirildi.'),
     ex('Vakıfların bilim hayatına katkısını açıklayınız.', ['Medrese ve kütüphaneleri finanse ettiler', 'Öğrencilerin ve hocaların ihtiyaçlarını karşıladılar'], 'Eğitim kurumlarının sürekli çalışmasını sağladılar.')],
 [mc('Kur\'an\'ın ilk inen ayeti hangi emirle başlar?', ['Oku', 'Yaz', 'Koş', 'Bekle'], 0, 'Oku.'),
  mc('Abbasiler döneminde Bağdat\'ta kurulan çeviri ve araştırma merkezi hangisidir?', ['Beytü\'l-Hikme', 'Nizamiye', 'Darüşşifa', 'Ahilik'], 0, 'Beytü\'l-Hikme.'),
  mc('Nizamiye Medreseleri hangi devlet döneminde kurulmuştur?', ['Selçuklu', 'Emevi', 'Osmanlı', 'Endülüs'], 0, 'Büyük Selçuklu.'),
  mc('Semerkand\'da rasathane kurduran hükümdar-bilgin kimdir?', ['Uluğ Bey', 'Harezmî', 'Farabi', 'Piri Reis'], 0, 'Uluğ Bey.'),
  dy('Vakıflar medrese ve kütüphanelerin yaşamasına katkı sağlamıştır.', True, 'Vakıf.'),
  ka('Gök cisimlerinin gözlendiği yapıya ne denir?', ['rasathane', 'gözlemevi'], 'Rasathane.')]),
 konu(2, 'Müslüman bilim insanları', kk(8, 5, 3), [
  ('Bilim insanları ve katkıları', tablo(['Bilim insanı', 'Alan', 'Katkısı'], ['Harezmî', 'Matematik', 'Cebirin kurucusu; "algoritma" kelimesi onun adından gelir'], ['İbn Sina', 'Tıp, felsefe', 'El-Kanun fi\'t-Tıb yüzyıllarca tıp kitabı olarak okutuldu'], ['Biruni', 'Astronomi, coğrafya', 'Dünya\'nın çevresini hesapladı'], ['Farabi', 'Felsefe, musiki', '"Muallim-i Sani" (İkinci Öğretmen) olarak anılır'], ['İbn Heysem', 'Fizik (optik)', 'Görmenin ışıkla nasıl oluştuğunu açıkladı'], ['Cezerî', 'Mekanik', 'Otomatik çalışan makineler tasarladı; sibernetiğin öncülerinden'], ['Piri Reis', 'Denizcilik, harita', '1513 tarihli dünya haritası ve Kitab-ı Bahriye'], ['Akşemseddin', 'Tıp', 'Hastalıklara gözle görülmeyen canlıların yol açtığını ileri sürdü'], ['Ali Kuşçu', 'Astronomi, matematik', 'İstanbul\'da astronomi ve matematik dersleri verdi'], ['İbn Haldun', 'Tarih, toplum bilimi', 'Mukaddime adlı eseriyle sosyolojinin öncüsü sayılır'])),
 ], [ex('Bilgisayar programlarının temelinde "algoritma" vardır. Bu kelimenin Müslüman bilim tarihindeki kökeni nedir?', ['Harezmî\'nin adı Latincede "Algoritmi" diye yazıldı'], 'Harezmî\'nin adından gelir.'),
     ex('Piri Reis\'in iki eserini yazınız.', ['1513 dünya haritası', 'Kitab-ı Bahriye'], 'Dünya haritası ve Kitab-ı Bahriye.')],
 [mc('Cebirin kurucusu sayılan bilgin kimdir?', ['Harezmî', 'İbn Sina', 'Farabi', 'Cezerî'], 0, 'Harezmî.'),
  mc('El-Kanun fi\'t-Tıb adlı eserin yazarı kimdir?', ['İbn Sina', 'Biruni', 'İbn Haldun', 'Ali Kuşçu'], 0, 'İbn Sina.'),
  mc('Otomatik makineler tasarlayan bilgin kimdir?', ['Cezerî', 'Piri Reis', 'Farabi', 'Akşemseddin'], 0, 'Cezerî.'),
  mc('"Muallim-i Sani" olarak anılan bilgin kimdir?', ['Farabi', 'Harezmî', 'İbn Heysem', 'Biruni'], 0, 'Farabi.'),
  dy('İbn Haldun, Mukaddime adlı eseriyle tanınır.', True, 'Mukaddime.'),
  ka('1513 tarihli dünya haritasını çizen denizci kimdir?', ['piri reis'], 'Piri Reis.')])],
 [ex('Tabloyu eşleştiriniz: Optik – ? ; Tıp – ? ; Coğrafya – ?', ['Optik: İbn Heysem', 'Tıp: İbn Sina / Akşemseddin', 'Coğrafya: Biruni'], 'İbn Heysem, İbn Sina, Biruni.'),
  ex('"Oku!" emri ile Müslümanların bilim alanındaki başarıları arasında nasıl bir ilişki kurulabilir?', ['Dinin ilme önem vermesi', 'Kurumlar (Beytü\'l-Hikme, medreseler) ve bilginler'], 'İlme verilen önem bilim kurumlarını ve bilginleri ortaya çıkardı.')],
 [mc('Görmenin ışıkla nasıl gerçekleştiğini açıklayan bilgin kimdir?', ['İbn Heysem', 'Harezmî', 'Uluğ Bey', 'Piri Reis'], 0, 'İbn Heysem.'),
  mc('Dünya\'nın çevresini hesaplayan bilgin kimdir?', ['Biruni', 'Farabi', 'Cezerî', 'İbn Haldun'], 0, 'Biruni.'),
  mc('Hastalıklara gözle görülmeyen canlıların yol açtığını ileri süren bilgin kimdir?', ['Akşemseddin', 'Ali Kuşçu', 'Harezmî', 'Farabi'], 0, 'Akşemseddin.'),
  mc('Kitab-ı Bahriye hangi alanla ilgilidir?', ['Denizcilik', 'Tıp', 'Musiki', 'Fıkıh'], 0, 'Denizcilik.'),
  mc('Endülüs\'ün önemli bilim merkezi hangi şehirdir?', ['Kurtuba', 'Bağdat', 'Semerkand', 'Konya'], 0, 'Kurtuba.'),
  mc('Sosyolojinin öncüsü sayılan bilgin kimdir?', ['İbn Haldun', 'İbn Sina', 'Cezerî', 'Biruni'], 0, 'İbn Haldun.'),
  dy('Beytü\'l-Hikme İstanbul\'da kurulmuştur.', False, 'Bağdat.'),
  dy('"Algoritma" kelimesi Harezmî\'nin adından gelir.', True, 'Harezmî.'),
  ka('İstanbul\'da rasathane kuran Osmanlı astronomu kimdir?', ['takiyüddin', 'takiyuddin', 'takiyyüddin'], 'Takiyüddin.'),
  ka('Abbasiler döneminde Bağdat\'taki çeviri ve bilim merkezinin adı nedir?', ['beytü\'l-hikme', 'beytülhikme', 'beyt-ül hikme', 'beytül hikme'], 'Beytü\'l-Hikme.')])

# ======================================================================= yaz
for g in (5, 6, 7, 8):
    d = f'{kok}/icerik/g{g}-din'
    for f in glob.glob(f'{d}/u*.json'): os.remove(f)
    for no in range(1, 6):
        u = YAZ[(g, no)]
        for i, k in enumerate(u['konular'], 1): k['no'] = i
        json.dump(u, open(f'{d}/u{no}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
kat = json.load(open(f'{kok}/data/katalog.json', encoding='utf-8'))
for g in (5, 6, 7, 8):
    kat['siniflar'][str(g)]['dersler']['din']['uniteler'] = [YAZ[(g, n)]['ad'] for n in range(1, 6)]
json.dump(kat, open(f'{kok}/data/katalog.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for g in (5, 6, 7, 8): print(g, [(YAZ[(g, n)]['ad'], YAZ[(g, n)]['saat'], len(YAZ[(g, n)]['konular']), len(YAZ[(g, n)]['test'])) for n in range(1, 6)])
