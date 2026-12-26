"""Özgün soru havuzu: matematik dışındaki bütün derslerde (İnkılap Tarihi, Din Kültürü, İngilizce, Fen, Türkçe, Sosyal)
olgu tablolarından üretilen sorular. Her soru bir tablo satırından kurulur; doğru cevap o satırdır, çeldiriciler
aynı tablonun öteki satırlarıdır. İngilizce kelime ve dil bilgisi tabloları uygulamanın kendi ders içeriğinden
(data/g5-ing.json, data/g6-ing.json) okunur.
Fen 5-8, Türkçe 5-8, Sosyal 5-7, Din 5 ve İngilizce 7-8 tabloları tools/ozgun_bilgi2.py içindedir.
Çıktı: data/ozgun/g<sınıf>-<ders>.json (matematik dışı 20 ders) ve index.json
Kullanım: python3 tools/yaz_ozgun_bilgi.py"""
import json, os, random, re, html

kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{kok}/data/ozgun'
ADET = int(os.environ.get('ADET', 20))
TOHUM = os.environ.get('TOHUM', '')  # haftalık yenileme tohumu (yıl-hafta)
AY = ['', 'Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']

class Atla(Exception): pass

def soru(r, s, dogru, yanlis, c):
    dogru = str(dogru); w = []
    for y in yanlis:
        y = str(y)
        if y != dogru and y not in w: w.append(y)
    if len(w) < 3: raise Atla
    o = [dogru] + r.sample(w, 3); r.shuffle(o)
    return {'s': s, 'o': o, 'd': o.index(dogru), 'c': c}

# ---------------------------------------------------------------- genel kalıplar
def eslestir(tablo, ileri, geri=None, acik='{k}: {v}.'):
    """tablo: [(k, v)], ileri: '{k}' içeren soru (cevap v), geri: '{v}' içeren soru (cevap k)."""
    def f(r):
        k, v = r.choice(tablo)
        if geri and r.random() < .5:
            return soru(r, geri.format(k=k, v=v), k, [a for a, b in tablo if b != v], acik.format(k=k, v=v))
        return soru(r, ileri.format(k=k, v=v), v, [b for a, b in tablo if b != v], acik.format(k=k, v=v))
    return f

def tarih_yaz(t):
    y, m, d = t
    return f'{d} {AY[m]} {y}' if d else (f'{AY[m]} {y}' if m else str(y))

def yil_sor(olaylar):
    """olaylar: [(ad, (y, a, g))]"""
    def f(r):
        ad, t = r.choice(olaylar); y = t[0]
        yan = [str(y + k) for k in (-3, -2, -1, 1, 2, 3)]
        return soru(r, f"{ad} hangi yıla aittir?", str(y), yan, f"{ad}: {tarih_yaz(t)}.")
    return f

def sira_sor(olaylar):
    def f(r):
        sec = r.sample(olaylar, 4)
        if len({t for _, t in sec}) < 4: raise Atla
        ilk = r.random() < .5
        hedef = min(sec, key=lambda x: x[1]) if ilk else max(sec, key=lambda x: x[1])
        sir = sorted(sec, key=lambda x: x[1])
        return soru(r, f"Aşağıdaki olaylardan hangisi diğerlerinden {'önce' if ilk else 'sonra'} gerçekleşmiştir?", hedef[0], [a for a, _ in sec if a != hedef[0]],
                    'Tarih sırası: ' + '; '.join(f'{a} ({tarih_yaz(t)})' for a, t in sir) + '.')
    return f

def uye_sor(gruplar, soru_metni):
    """gruplar: {grup: [üyeler]}; 'hangisi X'in üyesidir' — doğru bir üye, çeldiriciler başka gruplardan."""
    def f(r):
        g = r.choice(list(gruplar)); d = r.choice(gruplar[g])
        diger = [u for h, us in gruplar.items() if h != g for u in us if u not in gruplar[g]]
        return soru(r, soru_metni.format(g=g), d, diger, f"{g}: {', '.join(gruplar[g])}.")
    return f

# ================================================================ 8. SINIF İNKILAP TARİHİ
OLAY = [
    (1, 'Trablusgarp Savaşı\'nın başlaması', (1911, 9, 29)), (1, 'I. Balkan Savaşı\'nın başlaması', (1912, 10, 8)), (1, 'Birinci Dünya Savaşı\'nın başlaması', (1914, 7, 28)),
    (1, 'Mustafa Kemal\'in doğumu (Selanik)', (1881, 0, 0)), (1, 'Mustafa Kemal\'in Harp Akademisinden kurmay yüzbaşı olarak mezun olması', (1905, 1, 11)),
    (2, 'Çanakkale Deniz Savaşı\'nın kazanılması', (1915, 3, 18)), (2, 'Mondros Ateşkes Antlaşması', (1918, 10, 30)), (2, 'İzmir\'in Yunanlar tarafından işgali', (1919, 5, 15)),
    (2, 'Mustafa Kemal\'in Samsun\'a çıkışı', (1919, 5, 19)), (2, 'Amasya Genelgesi', (1919, 6, 22)), (2, 'Erzurum Kongresi\'nin toplanması', (1919, 7, 23)),
    (2, 'Sivas Kongresi\'nin toplanması', (1919, 9, 4)), (2, 'Temsil Heyeti\'nin Ankara\'ya gelişi', (1919, 12, 27)), (2, 'Misak-ı Millî\'nin kabulü', (1920, 1, 28)),
    (2, 'İstanbul\'un resmen işgali', (1920, 3, 16)), (2, 'TBMM\'nin açılışı', (1920, 4, 23)), (2, 'Sevr Antlaşması\'nın imzalanması', (1920, 8, 10)),
    (3, 'Gümrü Antlaşması', (1920, 12, 3)), (3, 'I. İnönü Savaşı', (1921, 1, 10)), (3, 'Teşkilat-ı Esasiye Kanunu\'nun kabulü', (1921, 1, 20)),
    (3, 'İstiklal Marşı\'nın kabulü', (1921, 3, 12)), (3, 'Moskova Antlaşması', (1921, 3, 16)), (3, 'II. İnönü Savaşı', (1921, 4, 1)),
    (3, 'Başkomutanlık Kanunu\'nun çıkarılması', (1921, 8, 5)), (3, 'Sakarya Meydan Muharebesi\'nin kazanılması', (1921, 9, 13)), (3, 'Kars Antlaşması', (1921, 10, 13)),
    (3, 'Fransa ile Ankara Antlaşması', (1921, 10, 20)), (3, 'Büyük Taarruz\'un başlaması', (1922, 8, 26)), (3, 'İzmir\'in kurtuluşu', (1922, 9, 9)),
    (3, 'Mudanya Ateşkes Antlaşması', (1922, 10, 11)), (3, 'Lozan Barış Antlaşması', (1923, 7, 24)),
    (4, 'Saltanatın kaldırılması', (1922, 11, 1)), (4, 'İzmir İktisat Kongresi', (1923, 2, 17)), (4, 'Ankara\'nın başkent olması', (1923, 10, 13)),
    (4, 'Cumhuriyet\'in ilanı', (1923, 10, 29)), (4, 'Halifeliğin kaldırılması ve Tevhid-i Tedrisat Kanunu', (1924, 3, 3)), (4, 'Aşar vergisinin kaldırılması', (1925, 2, 17)),
    (4, 'Şapka Kanunu', (1925, 11, 25)), (4, 'Tekke, zaviye ve türbelerin kapatılması', (1925, 11, 30)), (4, 'Türk Medeni Kanunu\'nun kabulü', (1926, 2, 17)),
    (4, 'Harf İnkılabı (yeni Türk harflerinin kabulü)', (1928, 11, 1)), (4, 'Türk Tarih Kurumu\'nun kurulması', (1931, 4, 12)), (4, 'Türk Dil Kurumu\'nun kurulması', (1932, 7, 12)),
    (4, 'Soyadı Kanunu', (1934, 6, 21)), (4, 'Kadınlara milletvekili seçme ve seçilme hakkının verilmesi', (1934, 12, 5)),
    (5, 'Terakkiperver Cumhuriyet Fırkası\'nın kurulması', (1924, 11, 17)), (5, 'Şeyh Said İsyanı', (1925, 2, 13)), (5, 'Serbest Cumhuriyet Fırkası\'nın kurulması', (1930, 8, 12)),
    (5, 'Menemen Olayı', (1930, 12, 23)),
    (6, 'Musul sorununu çözen Ankara Antlaşması', (1926, 6, 5)), (6, 'Türkiye\'nin Milletler Cemiyeti\'ne üye olması', (1932, 7, 18)), (6, 'Balkan Antantı', (1934, 2, 9)),
    (6, 'Montrö Boğazlar Sözleşmesi', (1936, 7, 20)), (6, 'Sadabat Paktı', (1937, 7, 8)), (6, 'Hatay\'ın anavatana katılması', (1939, 6, 29)),
    (7, 'Atatürk\'ün vefatı', (1938, 11, 10)), (7, 'İkinci Dünya Savaşı\'nın başlaması', (1939, 9, 1)), (7, 'Demokrat Parti\'nin kurulması', (1946, 1, 7)),
    (7, 'Demokrat Parti\'nin iktidara geldiği seçim', (1950, 5, 14)),
]
def olaylar(*u): return [(a, t) for n, a, t in OLAY if n in u]

CEPHE = [('Doğu Cephesi', 'Ermeniler'), ('Güney Cephesi', 'Fransızlar ve desteklediği Ermeni birlikleri'), ('Batı Cephesi', 'Yunanlar')]
def cephe_sor(r):
    k, v = r.choice(CEPHE)
    return soru(r, f"Millî Mücadele'de {k}'nde kimlere karşı savaşılmıştır?", v, [b for a, b in CEPHE if b != v] + ['İtalyanlar', 'Ruslar'],
                'Doğu Cephesi\'nde Ermenilere, Güney Cephesi\'nde Fransızlar ve desteklediği Ermeni birliklerine, Batı Cephesi\'nde Yunanlara karşı savaşıldı.')

INK = {u: [] for u in range(1, 8)}
INK[1] += [yil_sor(olaylar(1)), sira_sor(olaylar(1, 2)),
           eslestir([('Osmanlıcılık', 'Din, dil ve soy farkı gözetmeden bütün halkı Osmanlı kimliği etrafında birleştirmek'), ('İslamcılık', 'Bütün Müslümanları halife etrafında birleştirmek'),
                     ('Türkçülük', 'Türkleri ortak dil ve kültürde birleştirmek, Türk kimliğini öne çıkarmak'), ('Batıcılık', 'Batı\'nın bilim ve teknolojisini örnek alarak devleti güçlendirmek')],
                    '"{k}" fikir akımının amacı hangisidir?', '"{v}" düşüncesini savunan fikir akımı hangisidir?'),
           eslestir([('Selanik Askerî Rüştiyesi', 'Matematik öğretmeni Mustafa Efendi ona ‘Kemal’ adını verdi.'), ('Manastır Askerî İdadisi', 'Edebiyata ve tarihe ilgisi arttı; Namık Kemal\'in şiirlerini okudu.'),
                     ('Şemsi Efendi Okulu', 'Yeni yöntemlerle (usul-i cedit) eğitim veren bir ilkokuldu.'), ('Harp Akademisi', '1905\'te kurmay yüzbaşı olarak mezun oldu.')],
                    'Mustafa Kemal\'in öğrenim hayatında "{k}" ile ilgili doğru bilgi hangisidir?', '"{v}" bilgisi Mustafa Kemal\'in hangi okuluyla ilgilidir?'),
           eslestir([('Trablusgarp', 'Tobruk ve Derne\'de İtalyanlara karşı savaştı.'), ('Çanakkale', 'Anafartalar\'daki başarılarıyla ‘Anafartalar Kahramanı’ olarak tanındı.'),
                     ('Doğu Cephesi (1916)', 'Muş ve Bitlis\'i Ruslardan geri aldı.'), ('Suriye-Filistin Cephesi', 'Yıldırım Orduları Grubu\'na bağlı 7. Ordu\'nun komutanıydı.')],
                    'Mustafa Kemal\'in görev yaptığı "{k}" ile ilgili doğru bilgi hangisidir?', '"{v}" bilgisi Mustafa Kemal\'in hangi görev yeriyle ilgilidir?'),
           uye_sor({'Üçlü İttifak': ['Almanya', 'Avusturya-Macaristan', 'İtalya'], 'Üçlü İtilaf': ['İngiltere', 'Fransa', 'Rusya']}, 'Birinci Dünya Savaşı öncesinde kurulan {g} bloğunda yer alan devlet hangisidir?')]
INK[2] += [yil_sor(olaylar(2)), sira_sor(olaylar(2)),
           eslestir([('Havza Genelgesi', 'İşgallerin protesto edilmesi için mitingler düzenlenmesi istendi.'), ('Amasya Genelgesi', 'Milletin bağımsızlığını yine milletin azim ve kararının kurtaracağı ilk kez belirtildi.'),
                     ('Erzurum Kongresi', 'Manda ve himaye ilk kez kesin olarak reddedildi.'), ('Sivas Kongresi', 'Bütün millî cemiyetler Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti adıyla birleştirildi.'),
                     ('Misak-ı Millî', 'Millî sınırlar ilk kez çizildi; son Osmanlı Mebusan Meclisi tarafından kabul edildi.')],
                    '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangisiyle ilgilidir?'),
           uye_sor({'millî (yararlı) cemiyetler': ['Müdafaa-i Hukuk Cemiyetleri', 'Redd-i İlhak Cemiyeti', 'Kilikyalılar Cemiyeti', 'Trakya Paşaeli Cemiyeti'],
                    'azınlıkların kurduğu (zararlı) cemiyetler': ['Mavri Mira Cemiyeti', 'Etnik-i Eterya Cemiyeti', 'Taşnak Cemiyeti', 'Hınçak Cemiyeti']},
                   'Aşağıdakilerden hangisi {g} arasında yer alır?')]
INK[3] += [yil_sor(olaylar(3)), sira_sor(olaylar(3)),
           eslestir([('Gümrü Antlaşması', 'Ermenistan'), ('Moskova Antlaşması', 'Sovyet Rusya'), ('Ankara Antlaşması (1921)', 'Fransa'),
                     ('Kars Antlaşması', 'Kafkas cumhuriyetleri (Ermenistan, Gürcistan, Azerbaycan)'), ('Mudanya Ateşkes Antlaşması', 'İngiltere, Fransa ve İtalya')],
                    '{k} TBMM ile hangi taraf arasında imzalanmıştır?', 'TBMM ile "{v}" arasında imzalanan antlaşma hangisidir?'),
           eslestir([('I. İnönü Savaşı', 'Kazanılmasının ardından Teşkilat-ı Esasiye Kanunu kabul edildi.'), ('II. İnönü Savaşı', 'Mustafa Kemal, İsmet Paşa\'ya ‘milletin makûs talihini de yendiniz’ diye telgraf çekti.'),
                     ('Kütahya-Eskişehir Savaşları', 'Ordu Sakarya Nehri\'nin doğusuna çekildi; Başkomutanlık Kanunu çıkarıldı.'), ('Sakarya Meydan Muharebesi', 'Mustafa Kemal\'e mareşallik rütbesi ve gazi unvanı verildi.'),
                     ('Büyük Taarruz', 'Yunan ordusu yenildi ve 9 Eylül 1922\'de İzmir kurtarıldı.')],
                    '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangi savaşla ilgilidir?'),
           cephe_sor,
           eslestir([('İstiklal Marşı', 'Mehmet Akif Ersoy'), ('Ateşten Gömlek', 'Halide Edip Adıvar'), ('Yaban', 'Yakup Kadri Karaosmanoğlu'),
                     ('Kuvâyi Milliye Destanı', 'Nâzım Hikmet'), ('Çankaya', 'Falih Rıfkı Atay')],
                    'Millî Mücadele\'yi anlatan "{k}" adlı eserin yazarı kimdir?', '{v} tarafından yazılan ve Millî Mücadele\'yi konu alan eser hangisidir?'),
           eslestir([('Şahin Bey', 'Antep'), ('Sütçü İmam', 'Maraş'), ('Ali Saip Bey', 'Urfa'), ('Hasan Tahsin', 'İzmir')],
                    'Millî Mücadele kahramanı {k} hangi şehrin savunmasıyla anılır?', None)]
ALAN = [('Saltanatın kaldırılması', 'Siyasi alan'), ('Cumhuriyet\'in ilanı', 'Siyasi alan'), ('Halifeliğin kaldırılması', 'Siyasi alan'),
        ('Türk Medeni Kanunu', 'Hukuk alanı'), ('Türk Ceza Kanunu', 'Hukuk alanı'), ('Borçlar Kanunu', 'Hukuk alanı'),
        ('Tevhid-i Tedrisat Kanunu', 'Eğitim ve kültür alanı'), ('Harf İnkılabı', 'Eğitim ve kültür alanı'), ('Millet Mektepleri\'nin açılması', 'Eğitim ve kültür alanı'), ('Türk Tarih Kurumu\'nun kurulması', 'Eğitim ve kültür alanı'),
        ('Şapka Kanunu', 'Toplumsal alan'), ('Soyadı Kanunu', 'Toplumsal alan'), ('Uluslararası saat ve takvimin kabulü', 'Toplumsal alan'), ('Ölçüler Kanunu', 'Toplumsal alan'),
        ('Aşar vergisinin kaldırılması', 'Ekonomi alanı'), ('Kabotaj Kanunu', 'Ekonomi alanı'), ('Teşvik-i Sanayi Kanunu', 'Ekonomi alanı'), ('İzmir İktisat Kongresi', 'Ekonomi alanı')]
def alan_sor(r):
    k, v = r.choice(ALAN)
    return soru(r, f"{k} hangi alanda yapılan bir inkılaptır?", v, sorted({b for _, b in ALAN} - {v}), f"{k}: {v.lower()}.")
INK[4] += [yil_sor(olaylar(4)), sira_sor(olaylar(4)), alan_sor,
           eslestir([('Cumhuriyetçilik', 'Yönetimin, halkın seçtiği temsilciler aracılığıyla millet egemenliğine dayanması'), ('Milliyetçilik', 'Türk milletinin bağımsızlığını, birlik ve beraberliğini esas alması'),
                     ('Halkçılık', 'Kanun önünde eşitlik; hiçbir kişiye, aileye ya da sınıfa ayrıcalık tanınmaması'), ('Devletçilik', 'Özel girişimin yetersiz kaldığı alanlarda devletin ekonomiye yön vermesi'),
                     ('Laiklik', 'Din ve devlet işlerinin birbirinden ayrılması, din ve vicdan özgürlüğü'), ('İnkılapçılık', 'Yapılan inkılapların korunması ve çağdaşlaşmanın sürdürülmesi')],
                    '{k} ilkesinin temel düşüncesi hangisidir?', '"{v}" anlayışı hangi Atatürk ilkesiyle ilgilidir?')]
PARTI = [('Cumhuriyet Halk Fırkası', 'Mustafa Kemal Atatürk'), ('Terakkiperver Cumhuriyet Fırkası', 'Kâzım Karabekir ve arkadaşları'),
         ('Serbest Cumhuriyet Fırkası', 'Ali Fethi Okyar'), ('Demokrat Parti', 'Celal Bayar ve arkadaşları')]
INK[5] += [yil_sor(olaylar(5)), sira_sor(olaylar(4, 5)),
           eslestir(PARTI, '{k} kimin öncülüğünde kurulmuştur?', '{v} öncülüğünde kurulan parti hangisidir?'),
           eslestir([('Şeyh Said İsyanı', 'Takrir-i Sükûn Kanunu çıkarıldı ve Terakkiperver Cumhuriyet Fırkası kapatıldı.'), ('Menemen Olayı', 'Yedek subay öğretmen Kubilay şehit edildi; laiklik karşıtı bir ayaklanmaydı.'),
                     ('İzmir Suikast Girişimi', 'Mustafa Kemal\'e yönelik suikast planı 1926\'da ortaya çıkarıldı.'), ('Serbest Cumhuriyet Fırkası', 'Kurucusu Ali Fethi Okyar tarafından 1930\'da kapatıldı.')],
                    '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangisiyle ilgilidir?')]
INK[6] += [yil_sor(olaylar(6)), sira_sor(olaylar(6)),
           eslestir([('Musul sorunu', '1926 Ankara Antlaşması ile Musul Irak\'a bırakıldı.'), ('Boğazlar sorunu', '1936 Montrö Boğazlar Sözleşmesi ile Boğazlar Türk egemenliğine geçti.'),
                     ('Hatay sorunu', 'Hatay 1939\'da TBMM kararıyla anavatana katıldı.'), ('Nüfus mübadelesi sorunu', '1930 Türk-Yunan Dostluk Antlaşması ile çözüldü.'),
                     ('Yabancı okullar sorunu', 'Okullar Türk kanunlarına ve denetimine bağlandı.')],
                    '{k} nasıl çözülmüştür?', '"{v}" hangi sorunun çözümüdür?'),
           uye_sor({'Balkan Antantı': ['Türkiye', 'Yunanistan', 'Romanya', 'Yugoslavya'], 'Sadabat Paktı': ['Türkiye', 'İran', 'Irak', 'Afganistan']},
                   '{g} üyesi olan devletlerden biri hangisidir?')]
INK[7] += [yil_sor(olaylar(7)), sira_sor(olaylar(5, 6, 7)), eslestir(PARTI, '{k} kimin öncülüğünde kurulmuştur?', '{v} öncülüğünde kurulan parti hangisidir?'),
           eslestir([('Nutuk', 'Millî Mücadele\'yi ve Cumhuriyet\'in ilk yıllarını anlattığı eser (1927)'), ('Geometri kitabı', 'Matematik terimlerini Türkçeleştirdiği eser'),
                     ('Medeni Bilgiler', 'Vatandaşlık ve demokrasiyi anlattığı eser'), ('Gençliğe Hitabe', 'Cumhuriyet\'i Türk gençliğine emanet ettiği metin')],
                    'Atatürk\'ün "{k}" adlı eseri için hangisi doğrudur?', '"{v}" hangisidir?')]
INK_AD = {u['no']: u['ad'] for u in json.load(open(f'{kok}/data/g8-ink.json'))['uniteler']}

# ================================================================ DİN KÜLTÜRÜ 6-8
DIN = {6: {}, 7: {}, 8: {}}
DIN[6][1] = [eslestir([('Tevrat', 'Hz. Musa'), ('Zebur', 'Hz. Davud'), ('İncil', 'Hz. İsa'), ('Kur\'an-ı Kerim', 'Hz. Muhammed (s.a.v.)')],
                      '{k} hangi peygambere indirilmiştir?', '{v} ile ilişkilendirilen ilahi kitap hangisidir?'),
             eslestir([('Sıdk', 'Doğru sözlü olmak'), ('Emanet', 'Güvenilir olmak'), ('Fetanet', 'Akıllı ve zeki olmak'), ('İsmet', 'Günah işlemekten korunmuş olmak'), ('Tebliğ', 'Vahyi insanlara eksiksiz iletmek')],
                      'Peygamberlerin "{k}" sıfatının anlamı hangisidir?', 'Peygamberlerin "{v}" özelliğini anlatan sıfat hangisidir?'),
             uye_sor({'Ülü\'l-azm peygamberler': ['Hz. Nuh', 'Hz. İbrahim', 'Hz. Musa', 'Hz. İsa', 'Hz. Muhammed (s.a.v.)'], 'öteki peygamberler': ['Hz. Yusuf', 'Hz. Şuayb', 'Hz. Yunus', 'Hz. Salih', 'Hz. Hud']},
                     'Aşağıdakilerden hangisi {g} arasında yer alır?')]
DIN[6][2] = [eslestir([('Sahur', 'İmsaktan önce yenen yemek'), ('İftar', 'Akşam ezanıyla orucun açılması'), ('İmsak', 'Orucun başladığı vakit'), ('Fidye', 'Oruç tutamayacak durumdaki hasta ve yaşlının yoksulu doyurması'),
                       ('Kaza', 'Tutulamayan farz orucun sonra tutulması'), ('Fitre', 'Ramazan bayramından önce ihtiyaç sahiplerine verilen sadaka'), ('Teravih', 'Ramazan gecelerinde yatsıdan sonra kılınan namaz'),
                       ('Mukabele', 'Ramazanda Kur\'an\'ın bir kişi okurken diğerlerinin takip etmesi'), ('Kadir Gecesi', 'Kur\'an-ı Kerim\'in indirilmeye başlandığı gece')],
                      '"{k}" kavramının anlamı hangisidir?', '"{v}" ifadesi hangi kavramın tanımıdır?')]
DIN[6][3] = [eslestir([('Doğruluk', 'Sözde, davranışta ve niyette dürüst olmak'), ('Merhamet', 'Başkalarının acısını hissedip ona yardım etme duygusu'), ('Emanet', 'Korunmak üzere bırakılanı sahibine eksiksiz teslim etmek'),
                       ('Vefa', 'Sevgi ve dostluğu sürdürmek, iyiliği unutmamak'), ('Adap', 'Toplumda benimsenen güzel davranış kuralları'), ('Selam', 'Karşılaşınca ‘Esenlik sizin üzerinize olsun’ diye iyi dilekte bulunmak'),
                       ('Vatan sevgisi', 'Üzerinde yaşadığımız toprakları ve değerlerini korumayı görev bilmek'), ('Kunut duaları', 'Vitir namazının üçüncü rekâtında okunan dualar')],
                      '"{k}" kavramıyla en uygun ifade hangisidir?', '"{v}" ifadesi hangi kavramla ilgilidir?')]
DIN[6][4] = [eslestir([('Abdullah', 'Babası; Hz. Muhammed doğmadan vefat etti.'), ('Âmine', 'Annesi; Hz. Muhammed altı yaşındayken Ebva\'da vefat etti.'), ('Halime', 'Sütannesi'),
                       ('Abdülmuttalip', 'Dedesi; annesinin vefatından sonra ona baktı.'), ('Ebu Talip', 'Amcası; dedesinin vefatından sonra onu himaye etti.'), ('Hz. Hatice', 'Hz. Muhammed\'in 25 yaşında evlendiği eşi')],
                      'Hz. Muhammed\'in hayatında "{k}" ile ilgili doğru bilgi hangisidir?', '"{v}" kimdir?'),
             eslestir([('Fil Olayı', 'Ebrehe\'nin Kâbe\'yi yıkmak için geldiği yıl yaşandı; Fil suresinde anlatılır.'), ('Hılfu\'l-fudûl', 'Haksızlığa uğrayanları korumak için kurulan erdemliler topluluğuna Hz. Muhammed de katıldı.'),
                       ('Hacerülesved\'in yerine konması', 'Kâbe onarımında çıkan anlaşmazlıkta Hz. Muhammed\'in hakemliğine başvuruldu.'), ('Muhammedü\'l-Emîn', 'Mekkelilerin, güvenilirliği nedeniyle Hz. Muhammed\'e verdiği unvan')],
                      '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangisiyle ilgilidir?')]
DIN[6][5] = [eslestir([('Na\'t', 'Hz. Muhammed\'i öven şiir'), ('Münacat', 'Allah\'a yakarış ve dua şiiri'), ('Tevhid', 'Allah\'ın birliğini anlatan şiir'), ('Mevlid', 'Hz. Muhammed\'in doğumunu anlatan eser'),
                       ('Hilye', 'Hz. Muhammed\'in dış görünüşünü ve ahlakını anlatan eser'), ('İlahi', 'Allah sevgisini anlatan, makamla okunan dinî şiir'), ('Mihrap', 'Camide imamın namaz kıldırdığı, kıble yönündeki bölüm'),
                       ('Minber', 'Camide cuma ve bayram hutbelerinin okunduğu merdivenli yer'), ('Kürsü', 'Camide vaaz verilen yer'), ('Hat', 'Yazıyı güzel yazma sanatı'), ('Tezhip', 'Kitap ve levhaları altın yaldızla süsleme sanatı')],
                      '"{k}" ne demektir?', '"{v}" aşağıdakilerden hangisidir?'),
             eslestir([('Süleyman Çelebi', 'Mevlid (Vesîletü\'n-Necât)'), ('Yunus Emre', 'İlahileri ve Divan\'ı'), ('Itrî', 'Bayram tekbiri bestesi'), ('Fuzûlî', 'Su Kasidesi (na\'t)')],
                      '{k} hangi eseriyle tanınır?', '"{v}" kime aittir?')]
HZM = [('Hz. Muhammed\'in doğumu', (571, 0, 0)), ('İlk vahyin gelmesi (Hira Mağarası)', (610, 0, 0)), ('Habeşistan\'a hicret', (615, 0, 0)), ('Hüzün yılı (Hz. Hatice ve Ebu Talip\'in vefatı)', (619, 0, 0)),
       ('Medine\'ye hicret', (622, 0, 0)), ('Bedir Savaşı', (624, 0, 0)), ('Uhud Savaşı', (625, 0, 0)), ('Hendek Savaşı', (627, 0, 0)), ('Hudeybiye Antlaşması', (628, 0, 0)),
       ('Mekke\'nin fethi', (630, 0, 0)), ('Veda Haccı ve Hz. Muhammed\'in vefatı', (632, 0, 0))]
DIN[7][1] = [eslestir([('Cebrail', 'Vahiy getirmekle görevli melek'), ('Mikail', 'Tabiat olaylarını yönetmekle görevli melek'), ('İsrafil', 'Sur\'a üflemekle görevli melek'), ('Azrail', 'Ölüm meleği; canları almakla görevli'),
                       ('Kiramen Kâtibîn', 'İnsanların yaptıklarını yazan melekler'), ('Hafaza melekleri', 'İnsanları koruyan melekler'), ('Münker ve Nekir', 'Kabirde soru soran melekler')],
                      '{k} hangi görevle anılır?', '"{v}" hangisidir?'),
             eslestir([('Kıyamet', 'Evrendeki düzenin bozulup dünya hayatının sona ermesi'), ('Ba\'s', 'Ölümden sonra yeniden diriliş'), ('Haşir', 'Dirilen insanların hesap için bir yerde toplanması'),
                       ('Mizan', 'Amellerin tartılması'), ('Sırat', 'Cehennem üzerine kurulan köprü'), ('Berzah', 'Ölümden kıyamete kadar geçen kabir hayatı'), ('Mahşer', 'İnsanların toplanacağı yer')],
                      'Ahiret inancıyla ilgili "{k}" kavramının anlamı hangisidir?', '"{v}" hangi kavramla ifade edilir?')]
DIN[7][2] = [eslestir([('İhram', 'Hac ve umre için girilen, bazı şeylerin yasaklandığı durum ve giyilen örtü'), ('Vakfe', 'Arafat\'ta bir süre durmak'), ('Tavaf', 'Kâbe\'nin etrafında yedi kez dönmek'),
                       ('Sa\'y', 'Safa ile Merve tepeleri arasında yedi kez gidip gelmek'), ('Şeytan taşlama', 'Mina\'da cemrelere taş atmak'), ('Telbiye', '‘Lebbeyk Allahümme lebbeyk’ diye başlayan duayı okumak')],
                      'Hacla ilgili "{k}" ne demektir?', '"{v}" hangi hac ibadetidir?'),
             eslestir([('Hac', 'Belli günlerde yapılır; Arafat vakfesi vardır; gücü yetene ömürde bir kez farzdır.'), ('Umre', 'Yılın her zamanında yapılabilir; Arafat vakfesi yoktur.'),
                       ('Kurban', 'Kurban Bayramı\'nda, Allah\'a yakınlaşmak amacıyla belirli hayvanları kesmek'), ('Akika', 'Doğan çocuk için şükür amacıyla kesilen kurban'), ('Adak kurbanı', 'Bir dileğin gerçekleşmesi hâlinde kesileceği söz verilen kurban')],
                      '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangisiyle ilgilidir?')]
DIN[7][3] = [eslestir([('Hanefilik', 'Ebu Hanife'), ('Şafiilik', 'İmam Şafii'), ('Malikilik', 'İmam Malik'), ('Hanbelilik', 'Ahmed bin Hanbel'), ('Caferilik', 'Cafer es-Sadık'),
                       ('Maturidilik', 'Ebu Mansur el-Maturidi'), ('Eş\'arilik', 'Ebu\'l-Hasan el-Eş\'ari')], '{k} mezhebinin kurucusu kabul edilen âlim kimdir?', '{v} hangi mezhebin kurucusu kabul edilir?'),
             eslestir([('Yesevilik', 'Ahmet Yesevi'), ('Mevlevilik', 'Mevlana Celaleddin Rumi'), ('Nakşibendilik', 'Bahaeddin Nakşibend'), ('Kadirilik', 'Abdulkadir Geylani'), ('Alevilik-Bektaşilik', 'Hacı Bektaş-ı Veli')],
                      '{k} hangi gönül insanının adıyla anılan tasavvufi yorumdur?', '{v} ile anılan tasavvufi yorum hangisidir?'),
             uye_sor({'itikadi mezhepler': ['Maturidilik', 'Eş\'arilik'], 'fıkhi mezhepler': ['Hanefilik', 'Şafiilik', 'Malikilik', 'Hanbelilik', 'Caferilik'], 'tasavvufi yorumlar': ['Yesevilik', 'Mevlevilik', 'Nakşibendilik', 'Kadirilik']},
                     'Aşağıdakilerden hangisi {g} arasında yer alır?')]
DIN[7][4] = [yil_sor(HZM), sira_sor(HZM),
             eslestir([('Hz. Hatice', 'İlk Müslüman kadın'), ('Hz. Ebubekir', 'Hür erkekler arasında ilk Müslüman'), ('Hz. Ali', 'Çocuklar arasında ilk Müslüman'), ('Zeyd bin Harise', 'Azatlı köleler arasında ilk Müslüman')],
                      '{k} hangi özelliğiyle bilinir?', '"{v}" kimdir?'),
             eslestir([('Medine Sözleşmesi', 'Medine\'deki toplulukların birlikte yaşama kurallarını belirleyen anlaşma'), ('Kardeşleştirme', 'Mekkeli muhacirler ile Medineli ensarın kardeş ilan edilmesi'),
                       ('Suffe', 'Mescid-i Nebevi yanında eğitim yapılan yer; ilk eğitim kurumu'), ('Akabe Biatları', 'Medinelilerin Hz. Muhammed\'e bağlılık sözü vermesi')],
                      '{k} nedir?', '"{v}" hangisidir?')]
DIN[7][5] = [eslestir([('Yahudilik', 'Tevrat'), ('Hristiyanlık', 'İncil (Kitab-ı Mukaddes)'), ('Hinduizm', 'Vedalar'), ('Budizm', 'Tripitaka')], '{k} dininin kutsal metni hangisidir?', '{v} hangi dinin kutsal metnidir?'),
             eslestir([('Yahudilik', 'Sinagog (havra)'), ('Hristiyanlık', 'Kilise'), ('İslam', 'Cami'), ('Budizm', 'Tapınak (pagoda)')], '{k} mensuplarının ibadethanesi hangisidir?', '{v} hangi dinin ibadethanesidir?'),
             eslestir([('Budizm', 'Siddhartha Gautama (Buda)'), ('Hristiyanlık', 'Hz. İsa'), ('Yahudilik', 'Hz. Musa')] + [('Hinduizm', 'Belirli bir kurucusu yoktur')], '{k} hangi kişiyle ilişkilendirilir?', '"{v}" hangi din için söylenir?')]
DIN[8][1] = [eslestir([('Kader', 'Allah\'ın her şeyi önceden bilmesi ve belirlemesi'), ('Kaza', 'Allah\'ın takdirinin zamanı gelince gerçekleşmesi'), ('Tevekkül', 'Gereken her şeyi yaptıktan sonra sonucu Allah\'a bırakmak'),
                       ('Ecel', 'Her canlının ömrünün sona erdiği an'), ('Rızık', 'Canlıların yararlandığı her türlü nimet'), ('Cüz\'i irade', 'İnsanın seçme ve tercih etme gücü'),
                       ('Sünnetullah', 'Allah\'ın evrene koyduğu değişmez yasalar')], '"{k}" kavramının anlamı hangisidir?', '"{v}" hangi kavramın tanımıdır?'),
             eslestir([(b, a) for a, b in [('Fiziksel yasa', 'Suyun deniz seviyesinde 100 °C\'de kaynaması'), ('Biyolojik yasa', 'Canlıların doğup büyümesi ve ölmesi'), ('Toplumsal yasa', 'Adaletin olmadığı toplumların zamanla çözülmesi'), ('Ahlaki yasa', 'İyiliğin karşılığının iyilik olarak bulunması')]],
                      '"{k}" evrendeki yasalardan hangisine örnektir?', None)]
DIN[8][2] = [eslestir([('Nisap', 'Zekât vermekle yükümlü olmak için gereken asgari zenginlik ölçüsü'), ('Zekât oranı', 'Ticaret malı ve paranın kırkta biri (%2,5)'), ('Öşür', 'Toprak ürünlerinden verilen zekât'),
                       ('Fitre', 'Ramazan bayramından önce verilen sadaka'), ('Sadaka', 'Allah rızası için yapılan her türlü iyilik ve yardım'), ('İnfak', 'Malı Allah yolunda harcamak')],
                      '"{k}" ne demektir?', '"{v}" hangi kavramla ifade edilir?'),
             uye_sor({'zekât verilebilecek kişiler': ['Fakirler', 'Borçlular', 'Yolda kalmışlar', 'Miskinler'], 'zekât verilemeyecek kişiler': ['Anne ve baba', 'Kendi çocukları', 'Eşi', 'Dede ve nine']},
                     'Aşağıdakilerden hangisi {g} arasında yer alır?'),
             eslestir([('Hz. Şuayb', 'Medyen halkını ölçü ve tartıda hile yapmamaya çağırdı.'), ('Mâûn suresi', 'Yetimi itip kakanları ve yardımı engelleyenleri kınar.'), ('Hz. Yusuf', 'Kuyuya atıldı, Mısır\'da hazinelerden sorumlu oldu.'), ('Asr suresi', 'Zamana yemin ederek iman, salih amel, hak ve sabrı tavsiye etmeyi öğütler.')],
                      '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangisiyle ilgilidir?')]
DIN[8][3] = [eslestir([('Canın korunması', 'İnsan hayatına kastetmenin yasaklanması'), ('Aklın korunması', 'Sarhoş edici maddelerin yasaklanması'), ('Neslin korunması', 'Ailenin korunması ve evliliğin teşvik edilmesi'),
                       ('Malın korunması', 'Hırsızlık ve haksız kazancın yasaklanması'), ('Dinin korunması', 'İnanç ve ibadet özgürlüğünün güvence altına alınması')],
                      'Dinin korunmasını istediği temel değerlerden "{k}" ile ilgili örnek hangisidir?', '"{v}" hangi temel değerin korunmasıyla ilgilidir?'),
             DIN[8][2][2]]
DIN[8][4] = [eslestir([('Şirk koşmamak', 'Allah\'a hiçbir şeyi ortak koşma.'), ('Anne babaya iyilik', 'Anne ve babana iyilikle davran.'), ('Namaz', 'Namazı dosdoğru kıl.'), ('İyiliği emretmek', 'İyiliği emret, kötülükten alıkoy.'),
                       ('Tevazu', 'İnsanlara karşı yüz çevirip büyüklenme.'), ('Ölçülülük', 'Yürüyüşünde ölçülü ol, sesini alçalt.')],
                      'Lokman suresinde Hz. Lokman\'ın oğluna verdiği öğütlerden "{k}" ile ilgili ifade hangisidir?', '"{v}" öğüdü hangi değerle ilgilidir?'),
             eslestir([('Ayetelkürsi', 'Bakara suresinin 255. ayeti; Allah\'ın sıfatlarını anlatır.'), ('Fatiha suresi', 'Kur\'an\'ın ilk suresi; her rekâtta okunur.'), ('İhlas suresi', 'Allah\'ın bir ve eşsiz olduğunu anlatır.'), ('Asr suresi', 'Zamanın değerini ve kurtuluşun yolunu anlatır.')],
                      '{k} ile ilgili hangi bilgi doğrudur?', '"{v}" bilgisi hangisiyle ilgilidir?')]
DIN[8][5] = [eslestir([('Harezmi', 'Cebirin kurucusu; adı ‘algoritma’ kavramına kaynaklık etti.'), ('İbn Sina', 'El-Kanun fi\'t-Tıb adlı tıp eseri yüzyıllarca okutuldu.'), ('Biruni', 'Dünya\'nın çevresini hesapladı; astronomi ve coğrafya çalıştı.'),
                       ('Farabi', 'Felsefe ve musiki çalıştı; ‘Muallim-i Sani’ (İkinci Öğretmen) diye anılır.'), ('Cezeri', 'Otomatik makineler tasarladı; robotik biliminin öncülerindendir.'), ('İbn Heysem', 'Optik (ışık ve görme) alanında çalıştı.'),
                       ('Uluğ Bey', 'Semerkant\'ta rasathane kurdurdu; yıldız cetveli hazırladı.'), ('Ali Kuşçu', 'Astronomi ve matematik alanında çalıştı; Fatih döneminde İstanbul\'a geldi.'), ('Piri Reis', 'Kitab-ı Bahriye adlı denizcilik eserini yazdı; dünya haritası çizdi.'),
                       ('İbn Haldun', 'Mukaddime adlı eserinde toplumların yapısını inceledi.'), ('Akşemseddin', 'Hastalıkların gözle görülmeyen canlılarla bulaştığını ileri sürdü.'), ('Kâtip Çelebi', 'Cihannüma adlı coğrafya eserini yazdı.')],
                      '{k} hangi çalışmasıyla tanınır?', '"{v}" bilgisi hangi bilim insanıyla ilgilidir?'),
             eslestir([('Beytü\'l-Hikme', 'Bağdat\'ta kurulan çeviri ve araştırma merkezi'), ('Nizamiye Medreseleri', 'Selçuklu veziri Nizamülmülk\'ün kurduğu medreseler'), ('Kütüphane', 'Kitapların toplandığı ve okunduğu yer'), ('Rasathane', 'Gök cisimlerinin gözlendiği yer')],
                      '{k} nedir?', '"{v}" hangisidir?')]
DIN_AD = {g: {u['no']: u['ad'] for u in json.load(open(f'{kok}/data/g{g}-din.json'))['uniteler']} for g in (6, 7, 8)}

# ================================================================ İNGİLİZCE 5-6 (ders içeriğinden)
def temiz(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()

PAIR_TUR = {  # (başlık0, başlık1) -> tür
    'Comparative': 'comp', 'Superlative': 'sup', 'Milliyet': 'nat', 'Dil': 'lang', 'Geçmiş': 'past', 'İş yeri': 'work',
    'Nesne zamiri': 'obj', 'Nesne': 'obj', 'İyelik sıfatı': 'poss', 'Dönüşlü zamir': 'refl', 'Sıklık': 'freq', 'Anlam': 'anl',
    'Yaşam alanı (habitat)': 'hab', 'Etkinlik': 'club', 'Özellik': 'gez',
}
SORU_ING = {
    'tr': ("\"{k}\" ifadesinin Türkçe karşılığı hangisidir?", "\"{v}\" ifadesinin İngilizce karşılığı hangisidir?"),
    'comp': ("\"{k}\" sıfatının karşılaştırma (comparative) hâli hangisidir?", None),
    'sup': ("\"{k}\" sıfatının en üstünlük (superlative) hâli hangisidir?", None),
    'nat': ("Someone from {k} is ___ . (Boşluğa hangisi gelmelidir?)", "\"{v}\" milliyetindeki biri hangi ülkedendir?"),
    'lang': ("People in {k} speak ___ . (Boşluğa hangisi gelmelidir?)", None),
    'past': ("\"{k}\" fiilinin geçmiş zaman (V2) hâli hangisidir?", "\"{v}\" hangi fiilin geçmiş zaman hâlidir?"),
    'work': ("Where does {k} work?", None),
    'obj': ("\"{k}\" öznesinin nesne hâli (object pronoun) hangisidir?", None),
    'poss': ("\"{k}\" zamirinin iyelik sıfatı (possessive adjective) hangisidir?", None),
    'refl': ("\"{k}\" zamirinin dönüşlü hâli (reflexive pronoun) hangisidir?", None),
    'freq': ("\"{k}\" sıklık zarfının anlamı hangisidir?", None),
    'anl': ("\"{k}\" ifadesinin anlamı hangisidir?", None),
    'hab': ("Where does the {k} live?", "Which animal lives in the {v}?"),
    'club': ("\"{v}\" hangi kulübün etkinliğidir?", None),
    'gez': ("Hangi gezegen için \"{v}\" bilgisi doğrudur?", None),
    'saat': ("Saat {k} İngilizce nasıl söylenir?", None),
    'sayi': ("\"{k}\" sayısının İngilizce okunuşu hangisidir?", None),
}

def ing_tablolar(g):
    """Ünite no -> {tür: [(k, v)]}"""
    out = {}
    for u in json.load(open(f'{kok}/data/g{g}-ing.json'))['uniteler']:
        d = out.setdefault(u['no'], {})
        for k in u['konular']:
            for s in k['anlatim']:
                for t in re.findall(r"<table class='t'>(.*?)</table>", s['h']):
                    rows = re.findall(r'<tr>(.*?)</tr>', t)
                    hd = [temiz(x) for x in re.findall(r'<th>(.*?)</th>', rows[0])]
                    data = [[temiz(x) for x in re.findall(r'<td>(.*?)</td>', rw)] for rw in rows[1:]]
                    ciftler = []
                    for i in range(len(hd) - 1):
                        h0, h1 = hd[i], hd[i + 1]
                        if h1 == 'Türkçe': ciftler.append((i, i + 1, 'tr'))
                        elif h0 in ('Saat',) and h1 == 'İngilizce': ciftler.append((i, i + 1, 'saat'))
                        elif h0 in ('Sayı', 'Sıra sayısı') and h1 == 'İngilizce': ciftler.append((i, i + 1, 'sayi'))
                        elif h1 in PAIR_TUR and h0 not in ('Simple Present', 'Örnek'):
                            j0 = 0 if h1 in ('Superlative', 'Dil') else i
                            ciftler.append((j0, i + 1, PAIR_TUR[h1]))
                    for a, b, tur in ciftler:
                        for rw in data:
                            if len(rw) <= max(a, b) or not rw[a] or not rw[b] or rw[a] == '…': continue
                            ka, vb = rw[a], rw[b]
                            if tur in ('comp',): vb = vb.replace(' than', '')
                            if tur == 'hab':
                                for hay in ka.split(','): d.setdefault(tur, []).append((hay.strip(), vb))
                                continue
                            if tur == 'work':
                                ka = re.sub(r'\s*\(.*?\)', '', ka); ka = ('an ' if ka[0] in 'aeiou' else 'a ') + ka
                            d.setdefault(tur, []).append((ka, vb))
    return out

def say_yaz(n):
    bir = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen']
    on = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']
    def iki(n): return bir[n] if n < 20 else on[n // 10] + ('-' + bir[n % 10] if n % 10 else '')
    if n < 100: return iki(n)
    return bir[n // 100] + ' hundred' + (' and ' + iki(n % 100) if n % 100 else '')

def saat_yaz(h, m):
    nh = h % 12 + 1
    hh = lambda x: say_yaz(12 if x % 12 == 0 else x % 12)
    if m == 0: return f"It's {hh(h)} o'clock."
    if m == 15: return f"It's quarter past {hh(h)}."
    if m == 30: return f"It's half past {hh(h)}."
    if m == 45: return f"It's quarter to {hh(nh)}."
    if m < 30: return f"It's {say_yaz(m)} past {hh(h)}."
    return f"It's {say_yaz(60 - m)} to {hh(nh)}."

def saat_sor(r):
    h, m = r.randint(1, 12), r.choice(range(0, 60, 5))
    dog = saat_yaz(h, m)
    yan = [saat_yaz(h + 1, m), saat_yaz(h, (60 - m) % 60) if m not in (0, 30) else saat_yaz(h - 1, m), saat_yaz(h - 1, m), saat_yaz(h, (m + 15) % 60)]
    return soru(r, f"Saat {h:02d}.{m:02d} İngilizce nasıl söylenir?", dog, yan, f"{h:02d}.{m:02d} → {dog} (30 dakikaya kadar \"past\", sonrası bir sonraki saate göre \"to\" ile söylenir).")

def sayi_sor(r):
    n = r.randint(101, 999)
    dog = say_yaz(n)
    yan = [say_yaz(n + 10) if n < 990 else say_yaz(n - 20), say_yaz(n // 100 * 100 + (n % 10) * 10 + n // 10 % 10) if n % 10 and n // 10 % 10 and n % 10 != n // 10 % 10 else say_yaz(n + 1), say_yaz(n - 100) if n > 199 else say_yaz(n + 100), say_yaz(n + 1)]
    return soru(r, f"\"{n}\" sayısının İngilizce okunuşu hangisidir?", dog, yan, f"{n} = {dog}.")

def ing_kaliplar(g):
    tab = ing_tablolar(g); havuz = {}
    for u, d in tab.items():
        for tur, ps in d.items(): havuz.setdefault(tur, []).extend(ps)
    out = {}
    for u, d in tab.items():
        fs = []
        for tur, ps in d.items():
            if tur not in SORU_ING: continue
            ileri, geri = SORU_ING[tur]
            def f(r, ps=ps, tur=tur, ileri=ileri, geri=geri):
                k, v = r.choice(ps)
                yanv = [b for a, b in ps if b != v]; yank = [a for a, b in ps if a != k]
                if len(set(yanv)) < 3: yanv += [b for a, b in havuz[tur] if b != v]
                if len(set(yank)) < 3: yank += [a for a, b in havuz[tur] if a != k]
                if tur in ('club', 'gez'): return soru(r, ileri.format(k=k, v=v), k, yank, f"{k}: {v}.")
                if geri and r.random() < .5: return soru(r, geri.format(k=k, v=v), k, yank, f"{k} = {v}.")
                return soru(r, ileri.format(k=k, v=v), v, yanv, f"{k} → {v}.")
            fs += [f] * (2 if len(ps) >= 6 else 1)
        out[u] = fs
    if g == 5: out[2] = out.get(2, []) + [saat_sor, saat_sor]
    if g == 6: out[2] = out.get(2, []) + [sayi_sor, sayi_sor]
    return out
ING_AD = {g: {u['no']: u['ad'] for u in json.load(open(f'{kok}/data/g{g}-ing.json'))['uniteler']} for g in (5, 6)}

# ================================================================ üret
def uret(G, adlar, tohum):
    konular = []
    for no in sorted(G):
        kal = G[no]; ad = f"{no}. {adlar[no]}"
        r = random.Random(f'{TOHUM}{tohum}-{no}')
        qs, gor, dene = [], set(), 0
        while len(qs) < ADET and dene < 3000:
            dene += 1
            try: q = r.choice(kal)(r)
            except Atla: continue
            anah = (q['s'], q['o'][q['d']])
            if anah in gor: continue
            assert len(q['o']) == 4 and len(set(q['o'])) == 4, (ad, q)
            gor.add(anah); qs.append(q)
        assert len(qs) >= 12, (ad, len(qs))
        konular.append({'ad': ad, 'qs': qs})
    return konular

def kaydet(g, d, k):
    json.dump({'konular': k}, open(f'{OUT}/g{g}-{d}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(g, d, sum(len(x['qs']) for x in k), 'soru', [(x['ad'][:25], len(x['qs'])) for x in k if len(x['qs']) < ADET])

def index_yaz():
    """data/ozgun içindeki bütün havuzlardan index.json (sınıf, sonra katalog ders sırası)."""
    sira = list(json.load(open(f'{kok}/data/katalog.json'))['dersler'])
    idx = []
    for f in os.listdir(OUT):
        m = re.match(r'g(\d)-([a-z]+)\.json$', f)
        if not m: continue
        k = json.load(open(f'{OUT}/{f}'))['konular']
        e = {'sinif': m.group(1), 'ders': m.group(2), 'soru': sum(len(x['qs']) for x in k), 'konular': [[x['ad'], len(x['qs'])] for x in k]}
        if TOHUM: e['uretim'] = __import__('datetime').date.today().strftime('%d.%m.%Y')
        idx.append(e)
    idx.sort(key=lambda e: (e['sinif'], sira.index(e['ders'])))
    json.dump({'kaynak': 'Ortaokullular', 'dersler': idx}, open(f'{OUT}/index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

if __name__ == '__main__':
    exec(open(f'{kok}/tools/ozgun_bilgi2.py', encoding='utf-8').read())
    def ekle(birim, anah):  # ozgun_bilgi2.py'deki EKLE tablolarını eski havuzlara katar
        for u, ks in hazirla({u: list(ks) for u, ks in EKLE.get(anah, {}).items()}).items(): birim.setdefault(u, []).extend(ks)
        return birim
    kaydet(8, 'ink', uret(INK, INK_AD, 'ink8'))
    for g in (6, 7, 8): kaydet(g, 'din', uret(ekle(DIN[g], ('din', g)), DIN_AD[g], f'din{g}'))
    for g in (5, 6): kaydet(g, 'ing', uret(ekle(ing_kaliplar(g), ('ing', g)), ING_AD[g], f'ing{g}'))
    for (d, g), birim in YENI.items():
        adlar = {u['no']: u['ad'] for u in json.load(open(f'{kok}/data/g{g}-{d}.json'))['uniteler']}
        kaydet(g, d, uret(hazirla(birim), adlar, f'{d}{g}'))
    index_yaz()
