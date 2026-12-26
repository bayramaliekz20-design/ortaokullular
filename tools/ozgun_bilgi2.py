"""Haftalık yenilenen özgün havuzlar: Fen 5-8, Türkçe 5-8, Sosyal Bilgiler 5-7, Din Kültürü 5, İngilizce 7-8.
yaz_ozgun_bilgi.py tarafından yüklenir (soru, Atla, eslestir, uye_sor yardımcıları oradan gelir).
Her ünite bir kalıp listesidir: E = eşleştirme tablosu (iki yönlü), U = grup üyeliği, sayısal kalıplar.
Her tablo satırları birbirini dışlayacak biçimde seçildi; çeldiriciler aynı tablonun öteki satırlarıdır."""

class Kucuk:
    """Dört farklı değerden az satırlı tablo: 'Hangisi doğrudur / yanlıştır?' sorularına dönüştürülür."""
    def __init__(self, t): self.t = t

def E(t, ileri, geri=None, acik='{k}: {v}.'):
    if len({v for _, v in t}) < 4: return Kucuk(t)
    return eslestir(t, ileri, geri, acik)

def bilgi(k, v): return f'{k}: {v}.'

def hazirla(birim):
    """birim: {ünite: [kalıp ya da Kucuk]} → {ünite: [kalıp]}. Küçük tablolardan doğru/yanlış bilgi soruları kurulur.
    Yanlış bilgiler yalnızca aynı tablonun satırları çaprazlanarak üretilir; eksik kalırsa aynı sınıfın öteki ünitelerinden alınır."""
    dog, yan = {}, {}
    for u, ks in birim.items():
        for k in ks:
            if isinstance(k, Kucuk):
                dog.setdefault(u, []).extend(bilgi(a, b) for a, b in k.t)
                yan.setdefault(u, []).extend(bilgi(a, b2) for a, b in k.t for _, b2 in k.t if b2 != b)
    for u, ks in birim.items():
        D = dog.get(u, []); Y = yan.get(u, [])
        Dh = D + [x for v, l in dog.items() if v != u for x in l]; Yh = Y + [x for v, l in yan.items() if v != u for x in l]
        yeni = [k for k in ks if not isinstance(k, Kucuk)]
        if D:
            def dogru(r, D=D, Y=Y, Yh=Yh):
                d = r.choice(D); havuz = Y if len(set(Y)) >= 3 else Yh
                return soru(r, 'Aşağıdaki bilgilerden hangisi doğrudur?', d, havuz, d)
            def yanlis(r, D=D, Dh=Dh, Y=Y):
                if not Y: raise Atla
                y = r.choice(Y); havuz = D if len(set(D)) >= 3 else Dh
                q = soru(r, 'Aşağıdaki bilgilerden hangisi yanlıştır?', y, havuz, '')
                q['c'] = 'Doğru olanlar: ' + ' '.join(o for o in q['o'] if o != y)
                return q
            yeni += [dogru, dogru, yanlis] * max(1, len(D) // 3)
        birim[u] = yeni
    return birim

def U(g, metin):
    return uye_sor(g, metin)

def sayi(x):
    s = f'{x:.2f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def say_soru(r, s, dogru, yanlis, c):
    return soru(r, s, sayi(dogru), [sayi(y) for y in yanlis if y > 0 and abs(y - dogru) > 1e-9], c)

# ======================================================================== FEN BİLİMLERİ
def yay(r):
    k = r.choice([2, 3, 4, 5]); F = r.randint(2, 9)
    return say_soru(r, f"Bir yay 1 N'luk kuvvetle {k} cm uzuyor. Bu yaya {F} N'luk kuvvet uygulanırsa kaç cm uzar?", k * F,
                    [k + F, k * F + k, k * F - k, F], f"Uzama kuvvetle doğru orantılıdır: {k} × {F} = {k * F} cm.")

def karisim(r):
    a = r.choice(range(10, 50, 10)); b = r.choice(range(a + 20, 100, 10))
    return say_soru(r, f"Eşit miktarda {a} °C ve {b} °C sular karıştırılıyor. Karışımın son sıcaklığı yaklaşık kaç °C olur?", (a + b) / 2,
                    [a + b, b - a, (a + b) / 2 + 10, (a + b) / 2 - 10], f"Eşit miktarlarda son sıcaklık ortalamadır: ({a} + {b}) ÷ 2 = {sayi((a + b) / 2)} °C.")

def kutle_agirlik(r):
    m = r.randint(2, 12)
    return say_soru(r, f"Kütlesi {m} kg olan bir cismin Dünya'daki ağırlığı yaklaşık kaç N'dur? (1 kg ≈ 10 N alınız.)", m * 10,
                    [m, m * 100, m + 10, m * 5], f"Ağırlık ≈ kütle × 10 = {m} × 10 = {m * 10} N.")

def surat(r):
    v = r.choice([5, 10, 15, 20, 25, 30]); t = r.randint(2, 12)
    if r.random() < .5:
        return say_soru(r, f"Sürati {v} m/s olan bir bisikletli {t} saniyede kaç metre yol alır?", v * t, [v + t, v * t + v, v * t - v, v * t * 2], f"Yol = sürat × süre = {v} × {t} = {v * t} m.")
    return say_soru(r, f"{v * t} metrelik yolu {t} saniyede alan bir koşucunun sürati kaç m/s'dir?", v, [v * 2, v + t, v * t - t, v + 5], f"Sürat = yol ÷ süre = {v * t} ÷ {t} = {v} m/s.")

def bileske(r):
    a, b = r.sample(range(3, 30), 2)
    if r.random() < .5:
        return say_soru(r, f"Bir cisme aynı yönde {a} N ve {b} N'luk iki kuvvet uygulanıyor. Bileşke kuvvet kaç N'dur?", a + b, [abs(a - b), a * b, a + b + 1, max(a, b)], f"Aynı yönlü kuvvetler toplanır: {a} + {b} = {a + b} N.")
    return say_soru(r, f"Bir cisme zıt yönde {a} N ve {b} N'luk iki kuvvet uygulanıyor. Bileşke kuvvet kaç N'dur?", abs(a - b), [a + b, abs(a - b) + 2, max(a, b), min(a, b)], f"Zıt yönlü kuvvetlerde büyükten küçük çıkarılır: |{a} − {b}| = {abs(a - b)} N.")

def yogunluk(r):
    d = r.choice([2, 3, 4, 5, 8, 10]); V = r.choice([5, 10, 20, 25, 50])
    t = r.random()
    if t < .34: return say_soru(r, f"Kütlesi {d * V} g, hacmi {V} cm³ olan bir maddenin yoğunluğu kaç g/cm³'tür?", d, [d * V + V, d + V, d * 2, V], f"d = m ÷ V = {d * V} ÷ {V} = {d} g/cm³.")
    if t < .67: return say_soru(r, f"Yoğunluğu {d} g/cm³ olan bir maddenin {V} cm³'ünün kütlesi kaç g'dır?", d * V, [d + V, V // d if V % d == 0 else V + 1, d * V + d, d * V * 2], f"m = d × V = {d} × {V} = {d * V} g.")
    return say_soru(r, f"Yoğunluğu {d} g/cm³ olan bir maddenin {d * V} g'ının hacmi kaç cm³'tür?", V, [d * V * d, V + d, V * 2, d], f"V = m ÷ d = {d * V} ÷ {d} = {V} cm³.")

def basinc(r):
    F = r.choice([20, 40, 60, 80, 100, 120, 200]); S = r.choice([2, 4, 5, 10])
    if F % S: raise Atla
    return say_soru(r, f"{F} N ağırlığındaki bir cisim yere {S} m²'lik yüzeyle temas ediyor. Yere yaptığı basınç kaç Pa'dır?", F / S, [F * S, F + S, F - S, F / S * 2], f"P = F ÷ S = {F} ÷ {S} = {sayi(F / S)} Pa.")

def kaldirac(r):
    y = r.choice([10, 20, 30, 40, 60]); a, b = r.choice([(1, 2), (1, 3), (1, 4), (2, 3), (1, 5), (2, 5)])
    if (y * a) % b: raise Atla
    F = y * a // b
    return say_soru(r, f"Bir kaldıraçta yük destek noktasına {a} m, kuvvet {b} m uzaklıktadır. {y} N'luk yükü dengelemek için kaç N kuvvet gerekir?", F, [y * b // a, y, y + F, F * 2], f"Yük × yük kolu = kuvvet × kuvvet kolu: {y} × {a} = F × {b} → F = {F} N.")

def is_sor(r):
    F = r.choice([5, 10, 20, 25, 40, 50]); x = r.randint(2, 12)
    if r.random() < .6:
        return say_soru(r, f"Bir kutu {F} N'luk kuvvetle kuvvet doğrultusunda {x} m çekiliyor. Yapılan iş kaç J'dür?", F * x, [F + x, F * x * 2, F * x - F, F // 5 * x + 1], f"İş = kuvvet × yol = {F} × {x} = {F * x} J.")
    return say_soru(r, f"{F} N'luk kuvvetle {F * x} J iş yapılmıştır. Cisim kuvvet doğrultusunda kaç m yol almıştır?", x, [F * x - F, x + F, x * 2, F], f"Yol = iş ÷ kuvvet = {F * x} ÷ {F} = {x} m.")

FEN = {
5: {
 1: [E([('Güneş', 'Kendi ışığını ve ısısını üreten bir yıldızdır'), ('Ay', "Dünya'nın doğal uydusudur"), ('Krater', "Ay yüzeyindeki göktaşı çukurlarıdır"),
        ('Dolunay', "Ay'ın tamamının aydınlık göründüğü evredir"), ('Yeni Ay', "Ay'ın hiç görünmediği evredir"), ('İlk Dördün', "Ay'ın sağ yarısının aydınlık göründüğü evredir"),
        ('Hilal', "Ay'ın ince bir yay gibi göründüğü evredir"), ('Dolanma', 'Bir gök cisminin başka bir gök cismi etrafında dönmesidir')],
       "Aşağıdakilerden hangisi \"{k}\" ile ilgili doğru bir bilgidir?", "\"{v}\" bilgisi hangisi için doğrudur?"),
     E([("Ay'ın Dünya etrafında dolanma süresi", 'yaklaşık 27,3 gün'), ("Ay'ın evrelerinin bir döngüsü", 'yaklaşık 29,5 gün'), ("Güneş ışığının Dünya'ya ulaşma süresi", 'yaklaşık 8 dakika'),
        ("Dünya'nın kendi ekseni etrafında dönme süresi", 'yaklaşık 24 saat'), ("Dünya'nın Güneş etrafında dolanma süresi", 'yaklaşık 365 gün')],
       "{k} ne kadardır?")],
 2: [E([('Kuvvet', 'newton (N)'), ('Kütle', 'kilogram (kg)'), ('Uzunluk', 'metre (m)'), ('Sıcaklık', 'derece Celsius (°C)'), ('Zaman', 'saniye (s)')],
       "{k} hangi birimle ifade edilir?", "\"{v}\" hangi büyüklüğün birimidir?"),
     E([('Dinamometre', 'kuvvet ve ağırlık'), ('Eşit kollu terazi', 'kütle'), ('Termometre', 'sıcaklık'), ('Cetvel', 'uzunluk'), ('Kronometre', 'zaman')],
       "{k} ile ne ölçülür?", "{v} hangi araçla ölçülür?"),
     U({'sürtünmeyi artırma': ['Kışın lastiklere zincir takmak', 'Buzlu yola kum dökmek', 'Ayakkabı tabanlarını tırtıklı yapmak'],
        'sürtünmeyi azaltma': ['Kapı menteşelerini yağlamak', 'Kızakların altını cilalamak', 'Bilyeli rulman kullanmak']},
       "Hangisi {g} amacıyla yapılır?"),
     yay, kutle_agirlik, yay, kutle_agirlik],
 3: [E([('Hücre zarı', 'Madde giriş-çıkışını denetler'), ('Çekirdek', 'Hücrenin yönetim merkezidir'), ('Sitoplazma', 'Yaşamsal olayların gerçekleştiği sıvı kısımdır'),
        ('Hücre duvarı', 'Bitki hücresine şekil ve dayanıklılık verir'), ('Kloroplast', 'Fotosentez yapar ve bitkiye yeşil renk verir'), ('Mitokondri', 'Hücrede enerji üretir')],
       "{k} hücrede hangi görevi yapar?", "\"{v}\" görevini yapan hücre yapısı hangisidir?"),
     E([('Doku', 'Aynı yapı ve görevdeki hücrelerin oluşturduğu topluluk'), ('Organ', 'Dokuların bir araya gelerek oluşturduğu yapı'), ('Sistem', 'Ortak görevi yapan organların oluşturduğu yapı'),
        ('Organizma', 'Sistemlerin bir araya gelmesiyle oluşan canlı'), ('Hücre', 'Canlının en küçük yapı birimi')],
       "Organizasyon basamaklarında \"{k}\" nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     E([('Kafatası', 'yassı kemik'), ('Uyluk kemiği', 'uzun kemik'), ('El bileği kemikleri', 'kısa kemik'), ('Kaburga', 'yassı kemik'), ('Kol kemiği', 'uzun kemik'), ('Ayak bileği kemikleri', 'kısa kemik')],
       "{k} hangi kemik çeşidine örnektir?"),
     E([('Diz', 'oynar eklem'), ('Dirsek', 'oynar eklem'), ('Omurlar arası', 'yarı oynar eklem'), ('Kafatası kemikleri arası', 'oynamaz eklem'), ('Omuz', 'oynar eklem')],
       "{k} hangi eklem türüne örnektir?")],
 4: [U({'doğal ışık kaynağıdır': ['Güneş', 'Yıldızlar', 'Ateş böceği', 'Şimşek'], 'yapay ışık kaynağıdır': ['Ampul', 'Mum', 'El feneri', 'Trafik lambası'],
        'ışık kaynağı değildir': ['Ay', 'Ayna', 'Kitap', 'Pencere camı']}, "Aşağıdakilerden hangisi {g}?"),
     U({'saydam': ['Pencere camı', 'Temiz su', 'Hava', 'Şeffaf poşet'], 'yarı saydam': ['Buzlu cam', 'Yağlı kâğıt', 'Tül perde', 'Aydinger kâğıdı'],
        'opak': ['Tahta', 'Karton', 'Taş', 'Metal kaşık']}, "Aşağıdaki maddelerden hangisi {g} bir maddedir?"),
     E([('Cisim ışık kaynağına yaklaştırılırsa', 'tam gölge büyür'), ('Cisim ışık kaynağından uzaklaştırılırsa', 'tam gölge küçülür'),
        ('Işık kaynağı ile perde arasına saydam bir cisim konursa', 'tam gölge oluşmaz'), ('Öğle vakti güneş tepedeyken', 'gölgeler en kısadır')],
       "{k} ne olur?")],
 5: [E([('Erime', 'katı hâlden sıvı hâle geçiş'), ('Donma', 'sıvı hâlden katı hâle geçiş'), ('Buharlaşma', 'sıvı hâlden gaz hâle geçiş'), ('Yoğuşma', 'gaz hâlden sıvı hâle geçiş')],
       "{k} nedir?", "Maddenin {v} hangi hâl değişimidir?"),
     E([('Katı', 'Tanecikler çok yakın, yalnızca titreşir'), ('Sıvı', 'Tanecikler birbirinin üzerinden kayar'), ('Gaz', 'Tanecikler arası boşluk çok, serbestçe hareket eder')],
       "Maddenin {k} hâlinde tanecikler için hangisi doğrudur?", "\"{v}\" özelliği maddenin hangi hâline aittir?"),
     U({'ısı alarak': ['Buzun erimesi', 'Suyun kaynaması', 'Islak çamaşırın kuruması', 'Tereyağının tavada erimesi'],
        'ısı vererek': ['Suyun donması', 'Soğuk bardakta su damlacığı oluşması', 'Erimiş mumun katılaşması', 'Kırağı oluşması']}, "Hangisi {g} gerçekleşen bir olaydır?"),
     U({'ısıyı iyi iletir': ['Bakır', 'Alüminyum', 'Demir', 'Gümüş'], 'ısı yalıtkanıdır': ['Tahta', 'Köpük', 'Yün', 'Plastik']}, "Aşağıdaki maddelerden hangisi {g}?"),
     karisim, karisim],
 6: [E([('Pil', 'Devreye enerji sağlar'), ('Ampul', 'Elektrik enerjisini ışığa dönüştürür'), ('Anahtar', 'Devreyi açıp kapatır'), ('Bağlantı kablosu', 'Devre elemanlarını birbirine bağlar'), ('Zil', 'Elektrik enerjisini sese dönüştürür')],
       "Elektrik devresinde {k} ne işe yarar?", "\"{v}\" görevini yapan devre elemanı hangisidir?"),
     E([('Pil sayısı artırılırsa', 'ampulün parlaklığı artar'), ('Seri bağlı ampul sayısı artırılırsa', 'her ampulün parlaklığı azalır'), ('Anahtar açılırsa', 'ampul söner'),
        ('Pil bitmişse', 'ampul yanmaz')], "Basit bir devrede {k} ne olur?"),
     U({'elektrik güvenliğine uygundur': ['Fişi tutarak prizden çekmek', 'Prizlere çocuk koruyucusu takmak', 'Hasarlı kabloyu değiştirmek', 'Kuru elle elektrikli alete dokunmak'],
        'tehlikelidir': ['Islak elle prize dokunmak', 'Prize metal çatal sokmak', 'Kabloyu çekerek fişi çıkarmak', 'Bir prize çok sayıda alet takmak']}, "Hangisi {g}?")],
 7: [U({'kâğıt': ['Gazete', 'Karton kutu', 'Defter', 'Dergi'], 'cam': ['Cam şişe', 'Kavanoz', 'Kırık bardak', 'Reçel kavanozu'],
        'plastik': ['Pet şişe', 'Plastik kap', 'Deterjan şişesi', 'Plastik poşet'], 'metal': ['Teneke kutu', 'Konserve kutusu', 'Alüminyum folyo', 'Metal kapak']},
       "Hangisi {g} atık kutusuna atılmalıdır?"),
     E([('Kâğıt', 'mavi'), ('Cam', 'yeşil'), ('Plastik', 'sarı'), ('Metal', 'gri')], "{k} atıklar genellikle hangi renkli kutuya atılır?", "{v} renkli kutuya genellikle hangi atıklar atılır?"),
     E([('Azaltmak', 'Gereksiz ambalajlı ürün almamak'), ('Yeniden kullanmak', 'Cam kavanozu kalemlik yapmak'), ('Geri dönüştürmek', 'Pet şişeleri ayrı toplayıp tesise göndermek'),
        ('Kompost', 'Meyve kabuklarını çürüterek gübre yapmak')], "Hangisi \"{k}\" davranışına örnektir?", "\"{v}\" hangi sürdürülebilir yaşam davranışıdır?")],
},
6: {
 1: [E([('Merkür', "Güneş'e en yakın gezegendir"), ('Venüs', 'En sıcak gezegendir'), ('Dünya', 'Üzerinde yaşam bilinen tek gezegendir'), ('Mars', 'Kızıl gezegen olarak bilinir'),
        ('Jüpiter', 'En büyük gezegendir'), ('Satürn', 'Belirgin halkalarıyla tanınır'), ('Neptün', "Güneş'e en uzak gezegendir")],
       "{k} için hangisi doğrudur?", "\"{v}\" bilgisi hangi gezegene aittir?"),
     E([('Güneş tutulması', 'Güneş – Ay – Dünya'), ('Ay tutulması', 'Güneş – Dünya – Ay')], "{k} sırasında gök cisimlerinin sıralanışı hangisidir?"),
     U({'iç (karasal) gezegen': ['Merkür', 'Venüs', 'Dünya', 'Mars'], 'dış (gaz) gezegen': ['Jüpiter', 'Satürn', 'Uranüs', 'Neptün']}, "Hangisi bir {g}dir?"),
     E([('Güneş tutulması', 'Yeni Ay'), ('Ay tutulması', 'Dolunay')], "{k} Ay'ın hangi evresinde gerçekleşir?"),
     E([('Asteroit kuşağı', 'Mars ile Jüpiter arasında'), ('Güneş', 'Güneş sisteminin merkezinde'), ('Ay', 'Dünya etrafında dolanır')], "{k} nerededir?")],
 2: [bileske, surat, bileske, surat,
     E([('Sürat', 'Birim zamanda alınan yol'), ('Hız', 'Yönü belirtilmiş sürat'), ('Bileşke kuvvet', 'Kuvvetlerin etkisini tek başına yapan kuvvet'), ('Dengelenmiş kuvvet', 'Bileşkesi sıfır olan kuvvetler')],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?")],
 3: [E([('Hipofiz', 'büyüme hormonu salgılar'), ('Tiroit', 'metabolizmayı düzenler, iyot gerektirir'), ('Pankreas', 'insülinle kan şekerini düzenler'), ('Böbrek üstü bezi', 'adrenalin salgılar')],
       "{k} bezi için hangisi doğrudur?", "Hangi iç salgı bezi {v}?"),
     E([('Beyin', 'düşünme, öğrenme ve istemli hareketler'), ('Beyincik', 'vücudun dengesi'), ('Omurilik soğanı', 'kalp atışı ve solunum'), ('Omurilik', 'refleksler')],
       "{k} hangi işlevden sorumludur?", "{v} hangi yapının görevidir?"),
     U({'eşeyli üreme': ['İnsanda üreme', 'Kuşlarda yumurta ile üreme', 'Çiçekli bitkilerde tohumla üreme'], 'eşeysiz üreme': ['Bakterilerin bölünmesi', 'Bira mayasının tomurcuklanması', 'Patatesin yumrusundan çoğalması', 'Deniz yıldızının kopan kolundan yeni birey oluşması']},
       "Hangisi {g} örneğidir?"),
     E([('Bölünme', 'bakteri ve amip'), ('Tomurcuklanma', 'bira mayası ve hidra'), ('Rejenerasyon', 'deniz yıldızı'), ('Vejetatif üreme', 'patates ve çilek')], "{k} ile üremeye örnek canlılar hangileridir?")],
 4: [E([('Düz ayna', 'Boy aynası'), ('Çukur ayna', 'Araba farı ve diş hekimi aynası'), ('Tümsek ayna', 'Araç dikiz aynası ve market güvenlik aynası')],
       "{k} nerede kullanılır?", "{v} hangi ayna türüdür?"),
     U({'düzgün yansıma': ['Durgun göl yüzeyi', 'Ayna', 'Parlak metal tepsi', 'Cilalı mermer'], 'dağınık yansıma': ['Kâğıt', 'Duvar', 'Kumaş', 'Tahta masa']}, "Hangisinde {g} olur?"),
     E([('Kırmızı elma beyaz ışık altında', 'kırmızı görünür'), ('Mavi kitap kırmızı ışık altında', 'siyah görünür'), ('Beyaz gömlek yeşil ışık altında', 'yeşil görünür'),
        ('Siyah çanta beyaz ışık altında', 'siyah görünür')], "{k} hangi renkte görünür?")],
 5: [yogunluk, yogunluk, yogunluk,
     U({'genleşmeyle açıklanır': ['Yazın elektrik tellerinin sarkması', 'Demir yolu raylarının arasına boşluk bırakılması', 'Sıkışan metal kapağın sıcak suyla açılması', 'Termometredeki sıvının yükselmesi'],
        'büzülmeyle açıklanır': ['Kışın elektrik tellerinin gerilmesi', 'Soğukta şişirilmiş balonun küçülmesi', 'Soğuyan fırın tepsisinin daralması', 'Kışın kapı aralıklarının açılması']}, "Hangisi {g}?"),
     U({'ayırt edici özelliktir': ['Yoğunluk', 'Erime noktası', 'Kaynama noktası', 'Donma noktası'], 'ayırt edici özellik değildir': ['Kütle', 'Hacim', 'Renk', 'Sıcaklık']}, "Hangisi saf maddeler için {g}?"),
     U({'suda yüzer': ['Mantar', 'Buz', 'Zeytinyağı', 'Tahta'], 'suda batar': ['Demir bilye', 'Taş', 'Altın yüzük', 'Bakır para']}, "Hangisi {g}?")],
 6: [U({'iletken': ['Bakır', 'Alüminyum', 'Demir', 'Grafit'], 'yalıtkan': ['Plastik', 'Lastik', 'Cam', 'Tahta']}, "Aşağıdakilerden hangisi {g} bir maddedir?"),
     E([('Tel uzatılırsa', 'direnç artar'), ('Tel kalınlaştırılırsa', 'direnç azalır'), ('Direnç artarsa', 'ampul daha sönük yanar'), ('Direnç azalırsa', 'ampul daha parlak yanar')],
       "Bir elektrik devresinde {k} ne olur?"),
     E([('Reosta', 'Ses ve ışık ayarı yapılan ayarlanabilir direnç'), ('Sigorta', 'Aşırı akımda devreyi keserek korur'), ('Topraklama', 'Kaçak akımı toprağa ileterek çarpılmayı önler')],
       "{k} nedir?", "\"{v}\" hangisinin tanımıdır?")],
 7: [E([('Endemik tür', 'Yalnızca belirli bir bölgede yaşayan tür'), ('Biyoçeşitlilik', 'Bir bölgedeki canlı türlerinin çeşitliliği'), ('İstilacı tür', 'Sonradan gelip yerli türlere zarar veren tür'),
        ('Habitat', 'Bir canlının yaşam alanı'), ('Tohum bankası', 'Bitki tohumlarının gelecek için saklandığı yer')],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({"Türkiye'ye özgü endemik bir türdür": ['Van kedisi', 'Ankara keçisi', 'İnci kefali', 'Kangal köpeği'], "Türkiye'ye özgü değildir": ['Kanguru', 'Panda', 'Kutup ayısı', 'Zürafa']}, "Hangisi {g}?"),
     E([('Karbon monoksit', 'renksiz, kokusuz ve zehirli bir gazdır'), ('Asit yağmuru', 'kükürtlü gazların yağmurla birleşmesiyle oluşur'), ('Isı yalıtımı', 'yakıt tüketimini azaltır')],
       "{k} için hangisi doğrudur?")],
},
7: {
 1: [E([('Teleskop', 'uzak gök cisimlerini gözlemlemek'), ('Uydu', 'iletişim, hava durumu ve konum belirlemek'), ('Uzay istasyonu', 'uzayda uzun süre bilimsel araştırma yapmak'),
        ('Uzay mekiği', 'astronotları ve yükleri uzaya taşımak')], "{k} ne amaçla kullanılır?", "{v} amacıyla hangisi kullanılır?"),
     E([('Uzay kirliliği', 'Dünya çevresinde dolaşan işlevini yitirmiş uydu ve roket parçaları'), ('Gök ada (galaksi)', 'Yıldızlardan, gaz ve tozdan oluşan dev sistem'),
        ('Takımyıldız', 'Gökyüzünde belli bir şekil oluşturan yıldız grubu'), ('Samanyolu', "Güneş sistemimizin içinde bulunduğu gök ada")],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     E([('Hubble', 'Dünya yörüngesindeki ünlü uzay teleskobu'), ('Türksat', "Türkiye'nin haberleşme uyduları"), ('Göktürk', "Türkiye'nin yer gözlem uyduları"),
        ('Uluslararası Uzay İstasyonu (ISS)', 'Birçok ülkenin ortaklaşa kullandığı uzay istasyonu'), ('James Webb', 'Kızılötesi gözlem yapan yeni nesil uzay teleskobu')],
       "{k} için hangisi doğrudur?", "\"{v}\" hangisidir?"),
     U({'yıldızdır': ['Güneş', 'Kutup Yıldızı', 'Sirius'], 'gezegendir': ['Mars', 'Venüs', 'Jüpiter', 'Satürn'], 'uydudur': ['Ay', 'Titan', 'Europa']}, "Hangisi bir {g}?")],
 2: [is_sor, is_sor, is_sor,
     E([('İş', 'Kuvvetin cismi kendi doğrultusunda hareket ettirmesi'), ('Kinetik enerji', 'Hareketli cisimlerin sahip olduğu enerji'),
        ('Çekim potansiyel enerjisi', 'Cismin yüksekliği nedeniyle sahip olduğu enerji'), ('Esneklik potansiyel enerjisi', 'Gerilmiş ya da sıkışmış cisimlerin sahip olduğu enerji'),
        ('Joule', 'İş ve enerjinin birimi')], "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'fen bilimleri anlamında iş yapılır': ['Yerdeki çantayı masaya kaldırmak', 'Bir kutuyu yerde iterek kaydırmak', 'Merdiven çıkmak', 'Asansörün yük taşıması'],
        'fen bilimleri anlamında iş yapılmaz': ['Duvarı itip yerinden oynatamamak', 'Elinde çantayla hareketsiz beklemek', 'Kitap okumak', 'Sınava çalışmak']}, "Hangisinde {g}?"),
     E([('Kinetik enerji', 'kütleye ve sürate'), ('Çekim potansiyel enerjisi', 'kütleye ve yüksekliğe'), ('Esneklik potansiyel enerjisi', 'cismin esnekliğine ve ne kadar gerildiğine')], "{k} neye bağlıdır?")],
 3: [E([('Ağız', 'mekanik sindirim ve karbonhidrat sindirimi başlar'), ('Mide', 'protein sindirimi başlar'), ('İnce bağırsak', 'sindirim tamamlanır ve besinler emilir'),
        ('Kalın bağırsak', 'su ve mineraller emilir'), ('Karaciğer', 'safra üretir')], "{k} için hangisi doğrudur?", "Sindirimde \"{v}\" hangi organda gerçekleşir?"),
     E([('Alyuvar', 'oksijen taşır'), ('Akyuvar', 'mikroplarla savaşır'), ('Kan pulcukları', 'kanın pıhtılaşmasını sağlar'), ('Kan plazması', 'besin ve atıkları taşıyan sıvı kısımdır')],
       "Kanda {k} hangi görevi yapar?", "Kanın hangi bileşeni {v}?"),
     E([('Atardamar', 'kalpten vücuda kan taşır'), ('Toplardamar', 'vücuttan kalbe kan taşır'), ('Kılcal damar', 'hücrelerle madde alışverişi yapar')], "{k} için hangisi doğrudur?"),
     E([('Böbrek', 'kanı süzerek idrar oluşturur'), ('Akciğer', 'karbondioksit ve su buharını atar'), ('Deri', 'ter ile su ve tuz atar')], "Boşaltımda {k} hangi görevi yapar?")],
 4: [E([('İnce kenarlı mercek', 'ışığı toplar (yakınsak)'), ('Kalın kenarlı mercek', 'ışığı dağıtır (ıraksak)')], "{k} için hangisi doğrudur?"),
     E([('Hipermetropi', 'ince kenarlı mercekle'), ('Miyopi', 'kalın kenarlı mercekle')], "{k} göz kusuru hangi mercekle düzeltilir?"),
     U({'ince kenarlı mercek': ['Büyüteç', 'Mikroskop', 'Fotoğraf makinesi', 'Hipermetrop gözlüğü'], 'kalın kenarlı mercek': ['Miyop gözlüğü', 'Kapı dürbünü', 'Bazı el fenerlerinin ön camı']},
       "Hangisinde {g} kullanılır?"),
     E([('Işığın kırılması', 'Işığın farklı ortama geçerken doğrultu değiştirmesi'), ('Işığın soğurulması', 'Işığın madde tarafından tutulması'), ('Işığın yansıması', 'Işığın yüzeye çarpıp geri dönmesi')],
       "{k} nedir?", "\"{v}\" hangi olaydır?")],
 5: [E([('H', 'Hidrojen'), ('He', 'Helyum'), ('C', 'Karbon'), ('N', 'Azot'), ('O', 'Oksijen'), ('Na', 'Sodyum'), ('Mg', 'Magnezyum'), ('Al', 'Alüminyum'), ('Fe', 'Demir'), ('Cu', 'Bakır'), ('Ca', 'Kalsiyum'), ('Cl', 'Klor')],
       "\"{k}\" sembolü hangi elemente aittir?", "{v} elementinin sembolü hangisidir?"),
     E([('Democritus', 'Madde bölünemeyen taneciklerden (atomos) oluşur'), ('Dalton', 'Atom içi dolu, berk bir küredir'), ('Thomson', 'Atom üzümlü keke benzer'),
        ('Rutherford', 'Atomun merkezinde pozitif yüklü çekirdek vardır'), ('Bohr', 'Elektronlar belirli enerji katmanlarında dolanır')],
       "{k} adlı bilim insanının atom görüşü hangisidir?", "\"{v}\" görüşü hangi bilim insanına aittir?", '{k}: {v}.'),
     U({'element': ['Demir', 'Oksijen', 'Altın', 'Karbon'], 'bileşik': ['Su', 'Karbondioksit', 'Sofra tuzu', 'Şeker']}, "Hangisi bir {g}tir?"),
     U({'bir karışımdır': ['Tuzlu su', 'Hava', 'Ayran', 'Çorba'], 'saf maddedir': ['Saf su', 'Demir', 'Oksijen', 'Altın']}, "Hangisi {g}?"),
     E([('Süzme', 'kum ve su'), ('Mıknatısla ayırma', 'demir tozu ve kükürt'), ('Buharlaştırma', 'tuz ve su'), ('Ayırma hunisi', 'zeytinyağı ve su'), ('Damıtma', 'alkol ve su')],
       "Hangi karışım \"{k}\" yöntemiyle ayrılabilir?", "{v} karışımı hangi yöntemle ayrılır?"),
     U({'suda çözünür': ['Şeker', 'Tuz', 'Kolonya', 'Toz şeker'], 'suda çözünmez': ['Kum', 'Zeytinyağı', 'Talaş', 'Demir tozu']}, "Hangisi {g}?")],
 6: [E([('Sürtünme ile elektriklenme', 'Yünlü kumaşa sürtülen balonun saçları çekmesi'), ('Dokunma ile elektriklenme', 'Yüklü bir cismin nötr cisme dokunarak onu yüklemesi'),
        ('Etki ile elektriklenme', 'Yüklü cisim yaklaştırılınca nötr cismin yüklerinin ayrışması'), ('Topraklama', 'Fazla yükün toprağa aktarılması')],
       "{k} için hangisi doğru bir örnek ya da açıklamadır?", "\"{v}\" hangisine aittir?"),
     E([('Aynı cins yükler', 'birbirini iter'), ('Zıt cins yükler', 'birbirini çeker'), ('Nötr cisim', 'eşit sayıda pozitif ve negatif yük taşır'),
        ('Elektriklenmede yer değiştiren yükler', 'negatif yüklerdir (elektronlar)')], "{k} için hangisi doğrudur?"),
     U({'elektriklenmeye örnektir': ['Kazağı çıkarırken çıtırtı duyulması', 'Taranan saçların tarağa yapışması', 'Şimşek çakması', 'Arabadan inerken kapıda çarpılmak'],
        'elektriklenmeye örnek değildir': ['Buzun erimesi', 'Demirin paslanması', 'Suyun kaynaması', 'Mıknatısın çiviyi çekmesi']}, "Hangisi {g}?")],
 7: [E([('Üretici', 'Kendi besinini üreten canlı (bitkiler)'), ('Tüketici', 'Besinini dışarıdan hazır alan canlı'), ('Ayrıştırıcı', 'Ölü canlıları parçalayan bakteri ve mantarlar'),
        ('Besin zinciri', 'Canlılar arasındaki beslenme ilişkisi'), ('Enerji piramidi', 'Besin zincirinde basamaklar arası enerji aktarımının gösterimi')],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'üreticidir': ['Ot', 'Buğday', 'Elma ağacı', 'Su yosunu'], 'tüketicidir': ['Tavşan', 'Kartal', 'Aslan', 'Serçe'], 'ayrıştırıcıdır': ['Küf mantarı', 'Çürükçül bakteri', 'Şapkalı mantar']},
       "Besin zincirinde hangisi {g}?"),
     U({'kaynakların tasarruflu kullanımına uygundur': ['Dişlerini fırçalarken musluğu kapatmak', 'Odadan çıkarken ışığı söndürmek', 'Toplu taşıma kullanmak', 'A++ enerji sınıfı cihaz seçmek'],
        'kaynak israfıdır': ['Musluğu açık bırakmak', 'Kullanılmayan cihazları prizde bekleme konumunda bırakmak', 'Pencere açıkken kaloriferi sonuna kadar açmak', 'Yarım dolu çamaşır makinesi çalıştırmak']}, "Hangisi {g}?")],
},
8: {
 1: [E([('21 Haziran', 'Kuzey Yarım Küre\'de en uzun gündüz yaşanır'), ('21 Aralık', 'Kuzey Yarım Küre\'de en uzun gece yaşanır'), ('21 Mart', 'Gece ve gündüz eşittir (ilkbahar ekinoksu)'),
        ('23 Eylül', 'Gece ve gündüz eşittir (sonbahar ekinoksu)')], "{k} tarihinde ne olur?", "\"{v}\" hangi tarihte gerçekleşir?"),
     E([('Hava durumu', 'Kısa süreli atmosfer olayları'), ('İklim', 'Uzun yıllar boyunca görülen ortalama hava koşulları'), ('Meteoroloji', 'Hava olaylarını inceleyen bilim'), ('Klimatoloji', 'İklimi inceleyen bilim')],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     E([('Mevsimlerin oluşması', "Dünya'nın eksen eğikliği ve Güneş etrafında dolanması"), ('Gece ve gündüzün oluşması', "Dünya'nın kendi ekseni etrafında dönmesi")], "{k}nın nedeni hangisidir?")],
 2: [E([('Adenin', 'Timin'), ('Timin', 'Adenin'), ('Guanin', 'Sitozin'), ('Sitozin', 'Guanin')], "DNA'da {k} bazının karşısına hangi baz gelir?"),
     E([('Gen', 'Bir özelliği belirleyen DNA parçası'), ('Kromozom', 'DNA ve proteinden oluşan, hücre bölünmesinde görülen yapı'), ('Nükleotit', 'DNA\'nın yapı birimi'),
        ('Mutasyon', 'DNA\'da kalıtsal değişiklik'), ('Modifikasyon', 'Çevre etkisiyle oluşan kalıtsal olmayan değişiklik'), ('Adaptasyon', 'Canlının ortama uyum sağlayan özelliği')],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'mutasyon': ['Albinizm', 'Orak hücre anemisi', 'Down sendromu'], 'modifikasyon': ['Güneşte bronzlaşma', 'Spor yapanın kaslarının gelişmesi', 'Ortanca çiçeğinin toprağa göre renk değiştirmesi']},
       "Hangisi bir {g} örneğidir?")],
 3: [basinc, basinc,
     E([('Katı basıncı', 'ağırlık ve yüzey alanına'), ('Sıvı basıncı', 'sıvının derinliğine ve yoğunluğuna'), ('Açık hava basıncı', 'yükseltiye')], "{k} neye bağlıdır?"),
     U({'katı basıncını azaltmak': ['Kar ayakkabısının geniş tabanlı olması', 'Tır tekerleklerinin çok sayıda olması', 'Okul çantası askılarının geniş yapılması', 'Develerin ayaklarının geniş olması'],
        'katı basıncını artırmak': ['Bıçağın bilenmesi', 'Raptiyenin ucunun sivri olması', 'Çivinin sivri uçlu yapılması', 'Kramponların dişli olması']}, "Hangisi {g} amacıyla yapılır?"),
     E([('Barajların alt kısmının kalın yapılması', 'derinlik arttıkça sıvı basıncının artması'), ('Yüksek dağlarda suyun daha düşük sıcaklıkta kaynaması', 'yükseklere çıkıldıkça açık hava basıncının azalması'),
        ('Pipetle meyve suyu içilmesi', 'açık hava basıncı')], "{k} hangi olayla açıklanır?")],
 4: [E([('Asit', 'pH değeri 7\'den küçüktür, mavi turnusolu kırmızıya çevirir'), ('Baz', 'pH değeri 7\'den büyüktür, kırmızı turnusolu maviye çevirir'), ('Nötr', 'pH değeri 7\'dir')],
       "{k} maddeler için hangisi doğrudur?"),
     U({'asidik': ['Limon suyu', 'Sirke', 'Portakal suyu', 'Mide öz suyu'], 'bazik': ['Sabun', 'Çamaşır suyu', 'Diş macunu', 'Lavabo açıcı']}, "Hangisi {g} bir maddedir?"),
     E([('Fiziksel değişim', 'Maddenin yalnızca dış görünüşü değişir'), ('Kimyasal değişim', 'Maddenin kimliği değişir, yeni maddeler oluşur'),
        ('Periyodik sistem', 'Elementlerin artan atom numarasına göre dizildiği tablo')], "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'fiziksel değişim': ['Buzun erimesi', 'Kâğıdın yırtılması', 'Şekerin suda çözünmesi', 'Camın kırılması'], 'kimyasal değişim': ['Demirin paslanması', 'Odunun yanması', 'Sütün ekşimesi', 'Ekmeğin küflenmesi']},
       "Hangisi bir {g}dir?")],
 5: [kaldirac, kaldirac,
     U({'kaldıraç': ['Makas', 'Pense', 'Tahterevalli', 'Fındık kıracağı'], 'eğik düzlem': ['Rampa', 'Merdiven', 'Dağ yolu', 'Vida'], 'makara': ['Bayrak direği', 'Kuyu çıkrığının ipi', 'İnşaat vinci', 'Perde mekanizması']},
       "Hangisi bir {g} örneğidir?"),
     E([('Sabit makara', 'kuvvetin yönünü değiştirir, kuvvetten kazanç sağlamaz'), ('Hareketli makara', 'kuvvetten kazanç sağlar'), ('Eğik düzlem', 'yol uzar, kuvvetten kazanç sağlanır')],
       "{k} için hangisi doğrudur?")],
 6: [E([('Fotosentez', 'Bitkilerin ışık enerjisiyle besin ve oksijen üretmesi'), ('Solunum', 'Besinlerdeki enerjinin hücrede açığa çıkarılması'), ('Besin zinciri', 'Canlılar arasındaki beslenme ilişkisi'),
        ('Üretici', 'Kendi besinini üreten canlı'), ('Ayrıştırıcı', 'Ölü canlıları parçalayan bakteri ve mantarlar')], "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'yenilenebilir': ['Güneş', 'Rüzgâr', 'Jeotermal', 'Hidroelektrik'], 'yenilenemez': ['Kömür', 'Petrol', 'Doğal gaz', 'Nükleer yakıt (uranyum)']}, "Hangisi {g} bir enerji kaynağıdır?"),
     E([('Sera etkisi', 'Atmosferdeki gazların ısıyı tutması'), ('Küresel ısınma', 'Dünya\'nın ortalama sıcaklığının artması'), ('Karbon ayak izi', 'Bir kişinin ya da etkinliğin saldığı sera gazı miktarı')],
       "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?")],
 7: [E([('Sürtünme ile elektriklenme', 'Yünlü kumaşa sürtülen balonun saçları çekmesi'), ('Dokunma ile elektriklenme', 'Yüklü bir cismin nötr cisme dokunarak onu yüklemesi'),
        ('Etki ile elektriklenme', 'Yüklü cisim yaklaştırılınca nötr cismin yüklerinin ayrışması')], "Hangisi \"{k}\" örneğidir?", "\"{v}\" hangi elektriklenme çeşididir?"),
     E([('Aynı cins yükler', 'birbirini iter'), ('Zıt cins yükler', 'birbirini çeker')], "{k} birbirine nasıl etki eder?"),
     E([('Elektroskop', 'Bir cismin yüklü olup olmadığını anlamaya yarar'), ('Topraklama', 'Fazla yükün toprağa aktarılması'), ('Paratoner', 'Yıldırımı güvenle toprağa ileten düzenek')],
       "{k} nedir?", "\"{v}\" hangisinin tanımıdır?"),
     U({'ısı': ['Ütü', 'Elektrikli soba', 'Su ısıtıcısı', 'Saç kurutma makinesindeki rezistans'], 'hareket': ['Vantilatör', 'Mikser', 'Çamaşır makinesi', 'Elektrikli süpürge'], 'ışık': ['Ampul', 'Fener', 'LED lamba', 'Floresan lamba']},
       "Hangisi elektrik enerjisini temel olarak {g} enerjisine dönüştürür?")],
}}

YENI = {('fen', g): b for g, b in FEN.items()}

# ======================================================================== TÜRKÇE
ES = [('cevap', 'yanıt'), ('okul', 'mektep'), ('siyah', 'kara'), ('beyaz', 'ak'), ('kırmızı', 'al'), ('misafir', 'konuk'), ('cümle', 'tümce'), ('sözcük', 'kelime'),
      ('şehir', 'kent'), ('hediye', 'armağan'), ('ilim', 'bilim'), ('akıl', 'us'), ('millet', 'ulus'), ('fakir', 'yoksul'), ('hür', 'özgür'), ('sene', 'yıl'), ('doktor', 'hekim'), ('ihtiyar', 'yaşlı')]
ZIT = [('uzun', 'kısa'), ('iyi', 'kötü'), ('kolay', 'zor'), ('cesur', 'korkak'), ('sıcak', 'soğuk'), ('genç', 'yaşlı'), ('zengin', 'yoksul'), ('açık', 'kapalı'), ('ince', 'kalın'),
       ('erken', 'geç'), ('alçak', 'yüksek'), ('ağır', 'hafif'), ('dolu', 'boş'), ('ileri', 'geri'), ('aşağı', 'yukarı'), ('çalışkan', 'tembel')]
DEYIM = [('göz atmak', 'şöyle bir bakmak'), ('kulak vermek', 'dikkatle dinlemek'), ('eli açık', 'cömert'), ('eli sıkı', 'cimri'), ('ağzı kulaklarına varmak', 'çok sevinmek'),
         ('burnu havada', 'kibirli'), ('göze girmek', 'beğenisini kazanmak'), ('dili tutulmak', 'heyecandan konuşamamak'), ('kulak asmamak', 'önemsememek'),
         ('ayağını denk almak', 'dikkatli davranmak'), ('el üstünde tutmak', 'çok değer vermek'), ('göz yummak', 'görmezden gelmek'), ('pabucu dama atılmak', 'gözden düşmek'),
         ('yüreği ağzına gelmek', 'çok korkmak'), ('kafa yormak', 'bir konu üzerinde çok düşünmek'), ('ateş pahası', 'çok pahalı'), ('kılı kırk yarmak', 'çok titiz davranmak'),
         ('içi içine sığmamak', 'sabırsızlanmak')]
ATA = [('Damlaya damlaya göl olur.', 'Küçük birikimler zamanla büyür.'), ('Sakla samanı, gelir zamanı.', 'Gereksiz görünen bir şey bir gün işe yarar.'),
       ('Bir elin nesi var, iki elin sesi var.', 'Birlikte çalışmak başarı getirir.'), ('Ağaç yaşken eğilir.', 'Eğitim küçük yaşta verilmelidir.'), ('İşleyen demir ışıldar.', 'Çalışan kişi gelişir.'),
       ('Tatlı dil yılanı deliğinden çıkarır.', 'Güzel söz herkesi yumuşatır.'), ('Komşu komşunun külüne muhtaçtır.', 'İnsanlar birbirine muhtaçtır.'),
       ('Üzüm üzüme baka baka kararır.', 'İnsanlar çevresinden etkilenir.'), ('Dost kara günde belli olur.', 'Gerçek dost zor zamanda yanında olur.'),
       ('Acele işe şeytan karışır.', 'Aceleyle yapılan işte hata olur.'), ('Ak akçe kara gün içindir.', 'Biriktirilen para zor günler içindir.')]
es_k = E(ES, "\"{k}\" sözcüğünün eş anlamlısı hangisidir?", "\"{v}\" sözcüğünün eş anlamlısı hangisidir?", '{k} = {v}.')
zit_k = E(ZIT, "\"{k}\" sözcüğünün zıt anlamlısı hangisidir?", "\"{v}\" sözcüğünün zıt anlamlısı hangisidir?", '{k} ↔ {v}.')
deyim_k = E(DEYIM, "\"{k}\" deyiminin anlamı hangisidir?", "\"{v}\" anlamına gelen deyim hangisidir?")
ata_k = E(ATA, "\"{k}\" atasözünün anlamı hangisidir?", "\"{v}\" düşüncesini hangi atasözü anlatır?", '{k} → {v}')
NOKTA = [('Nokta', 'Cümle sonuna, kısaltmalara ve sıra sayılarına konur'), ('Virgül', 'Eş görevli sözcükleri ayırır, hitaptan sonra konur'), ('Soru işareti', 'Soru cümlelerinin sonuna konur'),
         ('Ünlem', 'Duygu, seslenme ve emir cümlelerinin sonuna konur'), ('İki nokta', 'Açıklama ve örneklerden önce konur'), ('Kesme işareti', 'Özel adlara gelen ekleri ayırır'),
         ('Tırnak işareti', 'Başkasının sözü aynen aktarılırken kullanılır'), ('Üç nokta', 'Tamamlanmamış cümlelerin ve sayılabilecek örneklerin sonuna konur')]
nokta_k = E(NOKTA, "{k} nerede kullanılır?", "\"{v}\" hangi noktalama işaretinin görevidir?")

TR = {
5: {
 1: [U({'mecaz anlamlı bir sözcük kullanılmıştır': ['Bu sözler bana çok ağır geldi.', 'Tatlı bir gülümsemesi vardı.', 'Bizi soğuk karşıladı.', 'Kırıcı sözleri kalbimi yaraladı.'],
        'sözcükler gerçek anlamda kullanılmıştır': ['Çantası çok ağırdı.', 'Tatlı bir kek yaptık.', 'Bugün hava soğuk.', 'Bardağın kenarı kırıldı.']},
       "Hangi cümlede {g}?"),
     U({'yazımı doğrudur': ['Sen de gel.', 'Okula geldin mi?', 'Duydum ki tatil başlamış.', 'Bahçedeki çiçekler açtı.'],
        'yazımı yanlıştır': ['Sende gel.', 'Okula geldinmi?', 'Duydumki tatil başlamış.', 'Bahçede ki çiçekler açtı.']}, "Hangi cümlenin {g}?"),
     U({'terim anlamlıdır': ['açı', 'ofsayt', 'nota', 'üçgen', 'hücre'], 'terim anlamlı değildir': ['masa', 'kapı', 'sevgi', 'pencere', 'yol']}, "Hangi sözcük {g}?")],
 2: [E([('Dize', 'Şiirdeki her bir satır'), ('Kıta', 'Dört dizeden oluşan bölüm'), ('Uyak', 'Dize sonlarındaki ses benzerliği'), ('Redif', 'Dize sonlarında tekrar eden aynı görevli ek ya da sözcük')],
       "Şiirde \"{k}\" nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'benzetme': ['Kar, pamuk gibi yağıyordu.', 'Gözleri yıldız gibi parlıyordu.', 'Aslan gibi bir askerdi.'], 'kişileştirme': ['Ağaçlar rüzgârla dans etti.', 'Güneş bize gülümsedi.', 'Dağlar sessizce ağladı.']},
       "Hangi cümlede {g} sanatı vardır?"),
     nokta_k, nokta_k],
 3: [E([('Olay', 'Ne oldu?'), ('Kişiler', 'Kimin başından geçti?'), ('Yer', 'Nerede oldu?'), ('Zaman', 'Ne zaman oldu?'), ('Anlatıcı', 'Kim anlatıyor?')],
       "Hikâyede \"{k}\" unsuru hangi soruya cevap verir?", "Hikâyede \"{v}\" sorusunun cevabı hangi unsuru verir?"),
     es_k, zit_k, es_k, zit_k],
 4: [deyim_k, ata_k, deyim_k, ata_k,
     U({'bir deyimdir': ['göz atmak', 'kulak vermek', 'eli açık', 'burnu havada'], 'bir atasözüdür': ['Damlaya damlaya göl olur.', 'Ağaç yaşken eğilir.', 'İşleyen demir ışıldar.', 'Dost kara günde belli olur.']},
       "Aşağıdakilerden hangisi {g}?")],
 5: [U({'özneldir': ['Bu film çok eğlenceliydi.', 'En güzel mevsim ilkbahardır.', 'Bu kitabın kapağı çok sevimli.', 'Pazar günleri insanı mutlu eder.'],
        'nesneldir': ['Film iki saat sürdü.', 'Türkiye\'nin başkenti Ankara\'dır.', 'Bu kitap 120 sayfadır.', 'Bir hafta yedi gündür.']}, "Hangi cümle {g}?"),
     U({'neden-sonuç': ['Yağmur yağdığı için maç ertelendi.', 'Hastalandığından okula gelmedi.', 'Geç kaldığı için otobüsü kaçırdı.'],
        'amaç-sonuç': ['Sınavı kazanmak için çok çalıştı.', 'Kardeşini görmek üzere yola çıktı.', 'Sağlıklı olmak için spor yapıyor.']}, "Hangi cümlede {g} ilişkisi vardır?"),
     E([('okuyorlar', 'oku-'), ('gözlükçü', 'göz'), ('kitaplık', 'kitap'), ('yazarlar', 'yaz-'), ('çiçekçi', 'çiçek'), ('evlerde', 'ev'), ('geldiler', 'gel-'), ('balıkçı', 'balık')],
       "\"{k}\" sözcüğünün kökü hangisidir?")],
 6: [U({'bilgilendirici metindir': ['Ansiklopedi maddesi', 'Kullanım kılavuzu', 'Haber metni', 'Gezi rehberi'], 'öyküleyici ya da şiirsel metindir': ['Masal', 'Fabl', 'Hikâye', 'Şiir']},
       "Hangisi {g}?"),
     E([('ayrıca', 'ekleme'), ('ama', 'karşıtlık'), ('bu yüzden', 'neden-sonuç'), ('örneğin', 'örnekleme'), ('son olarak', 'sıralama'), ('oysa', 'karşıtlık'), ('çünkü', 'neden bildirme')],
       "\"{k}\" bağlantı ifadesi hangi işlevi görür?")],
},
6: {
 1: [U({'ikilemedir': ['yavaş yavaş', 'er geç', 'eski püskü', 'az çok', 'ev bark'], 'yansımadır': ['şırıl şırıl', 'hışırtı', 'miyav', 'çatırtı', 'gürültü']}, "Hangisi bir {g}?"),
     U({'soyut isimdir': ['sevgi', 'umut', 'merak', 'mutluluk', 'cesaret'], 'somut isimdir': ['ses', 'koku', 'rüzgâr', 'taş', 'ağaç']}, "Hangisi {g}?"),
     U({'topluluk ismidir': ['ordu', 'sürü', 'orman', 'takım', 'sınıf'], 'tekil ve topluluk bildirmeyen isimdir': ['asker', 'kuzu', 'ağaç', 'oyuncu', 'öğrenci']}, "Hangisi {g}?")],
 2: [U({'benzetme': ['Gözleri yıldız gibi parlıyordu.', 'Askerler aslan gibi atıldı.', 'Bulutlar pamuk gibiydi.'], 'kişileştirme': ['Bayrak gururla göğe baktı.', 'Ağaçlar rüzgârla dans etti.', 'Güneş bize gülümsedi.'],
        'abartma': ['Bir ömür bekledim seni.', 'Bin kere söyledim.', 'Gözyaşları sel oldu.'], 'konuşturma': ['Toprak fısıldadı: "Bu yurt sizin."', 'Kalem dedi ki: "Beni kullan."', 'Dağ seslendi: "Durun!"']},
       "Hangi cümlede {g} sanatı vardır?"),
     E([('cesur asker', 'niteleme sıfatı'), ('bu ev', 'işaret sıfatı'), ('üç gün', 'asıl sayı sıfatı'), ('birinci sıra', 'sıra sayı sıfatı'), ('beşer kalem', 'üleştirme sayı sıfatı'),
        ('yarım ekmek', 'kesir sayı sıfatı'), ('birkaç kitap', 'belgisiz sıfat'), ('hangi kitap', 'soru sıfatı')], "\"{k}\" sıfat tamlamasındaki sıfat hangi türdendir?")],
 3: [U({'tanımlama': ['Dostluk, insanlar arasındaki sevgi ve güven bağıdır.', 'Kültür, bir toplumun maddi ve manevi değerlerinin bütünüdür.'],
        'karşılaştırma': ['Fil en büyük kara hayvanıdır, fare ise en küçüklerindendir.', 'Mısır sıcak ve kurak, Norveç ise soğuk ve yağışlıdır.'],
        'tanık gösterme': ['Atatürk "Hayatta en hakiki mürşit ilimdir." der.', 'Yunus Emre\'nin dediği gibi "Gelin tanış olalım."'],
        'sayısal veri': ['Türkiye\'de 81 il vardır.', 'Araştırmaya göre öğrencilerin %60\'ı her gün kitap okuyor.'],
        'örnekleme': ['Birçok hayvan kışın uyur; örneğin ayılar.', 'Bazı meyveler C vitamini bakımından zengindir; portakal ve kivi gibi.']},
       "Hangi cümlede {g} yolu kullanılmıştır?"),
     E([('ben', 'kişi zamiri'), ('kendi', 'dönüşlülük zamiri'), ('bunlar', 'işaret zamiri'), ('herkes', 'belgisiz zamir'), ('kim', 'soru zamiri'), ('seninki', 'ilgi zamiri'),
        ('onlar', 'kişi zamiri'), ('hepsi', 'belgisiz zamir'), ('şunlar', 'işaret zamiri'), ('hangisi', 'soru zamiri')], "\"{k}\" hangi zamir türüdür?")],
 4: [E([('Masal', 'Olağanüstü olaylar, belirsiz yer ve zaman'), ('Fabl', 'Hayvanların konuşturulduğu, ders veren kısa hikâye'), ('Anı', 'Yazarın geçmişte kendi yaşadıkları'),
        ('Günlük', 'Her gün tarih atılarak yazılan kişisel notlar'), ('Haber', '5N1K sorularına cevap veren nesnel metin'), ('Talimat', 'Bir işin nasıl yapılacağını adım adım anlatan metin')],
       "\"{k}\" türünün özelliği hangisidir?", "\"{v}\" hangi metin türünün özelliğidir?"),
     U({'belirtili isim tamlamasıdır': ['okulun bahçesi', 'kapının kolu', 'Ayşe\'nin çantası', 'evin çatısı'], 'belirtisiz isim tamlamasıdır': ['okul bahçesi', 'kapı kolu', 'çocuk parkı', 'ev çatısı'],
        'takısız isim tamlamasıdır': ['tahta kaşık', 'demir kapı', 'altın yüzük', 'taş duvar'], 'sıfat tamlamasıdır': ['güzel bahçe', 'kırmızı elma', 'yaşlı adam', 'büyük ev']}, "Hangisi {g}?")],
 5: [U({'öneri': ['Daha iyi uyumak için yatmadan önce ekrana bakmamalısın.', 'Ekran süreni azaltmak için telefonunu başka odada bırakabilirsin.'],
        'eleştiri': ['Kitabın konusu ilginç ama dili ağır.', 'Uygulamanın tasarımı güzel fakat çok fazla reklam var.'],
        'varsayım': ['Diyelim ki Mars\'ta yaşıyoruz.', 'Farz edelim ki internet bir gün tamamen kesildi.'],
        'tahmin': ['Bu akşam herhalde misafir gelecek.', 'Galiba yarın kar yağacak.']}, "Hangi cümle {g} bildirir?"),
     U({'bir edattır': ['gibi', 'için', 'kadar', 'göre', 'rağmen'], 'bir bağlaçtır': ['ve', 'ama', 'çünkü', 'ya da', 'fakat'], 'bir ünlemdir': ['eyvah', 'yaşasın', 'aferin', 'of', 'hey']}, "Hangisi {g}?")],
 6: [E([('Biyografi', 'Başka bir kişinin hayatını 3. kişi ağzından anlatır'), ('Otobiyografi', 'Yazarın kendi hayatını 1. kişi ağzından anlatır'), ('Anı', 'Yazarın tanık olduğu geçmiş olayları anlatır'),
        ('Günlük', 'Yaşanan günün olaylarını tarih atarak anlatır')], "{k} için hangisi doğrudur?", "\"{v}\" hangi türün özelliğidir?"),
     E([('Noktalı virgül', 'Ögeleri virgülle ayrılmış cümleleri birbirinden ayırır'), ('Üç nokta', 'Sayılabilecek örneklerin devamı olduğunu gösterir'), ('Yay ayraç', 'Açıklamaları ve doğum-ölüm tarihlerini içine alır'),
        ('Kısa çizgi', 'Ankara-İstanbul gibi yazımlarda arasında anlamı verir'), ('Kesme işareti', 'Özel adlara gelen ekleri ayırır')], "{k} nerede kullanılır?", "\"{v}\" hangi işaretin görevidir?")],
},
7: {
 1: [U({'iş (kılış) fiilidir': ['yazmak', 'kesmek', 'okumak', 'boyamak', 'yıkamak'], 'oluş fiilidir': ['büyümek', 'sararmak', 'acıkmak', 'paslanmak', 'kızarmak'],
        'durum fiilidir': ['uyumak', 'oturmak', 'beklemek', 'durmak', 'susmak']}, "Hangisi {g}?"),
     E([('geldi', 'görülen geçmiş zaman'), ('gelmiş', 'öğrenilen geçmiş zaman'), ('geliyor', 'şimdiki zaman'), ('gelecek', 'gelecek zaman'), ('gelir', 'geniş zaman'),
        ('okudu', 'görülen geçmiş zaman'), ('okumuş', 'öğrenilen geçmiş zaman'), ('okuyor', 'şimdiki zaman'), ('okuyacak', 'gelecek zaman'), ('okur', 'geniş zaman')],
       "\"{k}\" fiili hangi haber kipiyle çekimlenmiştir?")],
 2: [E([('gelse', 'dilek-şart kipi'), ('gelmeli', 'gereklilik kipi'), ('gele', 'istek kipi'), ('gel', 'emir kipi'), ('yazsa', 'dilek-şart kipi'), ('yazmalı', 'gereklilik kipi'), ('yaza', 'istek kipi'), ('yaz', 'emir kipi')],
       "\"{k}\" fiili hangi dilek kipiyle çekimlenmiştir?"),
     E([('Dilek-şart kipi', '-sa / -se'), ('Gereklilik kipi', '-malı / -meli'), ('İstek kipi', '-a / -e'), ('Gelecek zaman', '-acak / -ecek'), ('Şimdiki zaman', '-yor'), ('Öğrenilen geçmiş zaman', '-mış / -miş')],
       "{k} hangi ekle yapılır?", "\"{v}\" eki hangi kipi oluşturur?"),
     U({'ikna edici': ['Bu sabun mikropların %99\'unu yok eder, ailenizi korur!', 'Kitap okuyan çocuklar daha başarılıdır; siz de hemen başlayın.', 'Uzmanlar her gün 8 bardak su içmeyi öneriyor.'],
        'bilgilendirici': ['Su 100 °C\'de kaynar.', 'Ankara 1923\'te başkent oldu.', 'Bir yılda dört mevsim vardır.']}, "Hangi cümle {g} bir amaç taşır?")],
 3: [U({'ek fiil almış bir isimdir': ['öğrenciydi', 'güzelmiş', 'yorgunsa', 'evdeydi'], 'çekimli bir fiildir': ['geldi', 'okumuş', 'yazarsa', 'koştu']}, "Hangisi {g}?"),
     E([('Yarın sınavımız var, akşam erken yatıyorum.', 'şimdiki zaman, gelecek zaman anlamında'), ('Atatürk 1881\'de Selanik\'te doğar.', 'geniş zaman, geçmiş zaman anlamında'),
        ('Her sabah erkenden kalkıyorum.', 'şimdiki zaman, geniş zaman anlamında'), ('Sen şimdi odana gidiyorsun!', 'şimdiki zaman, emir anlamında')],
       "\"{k}\" cümlesinde hangi anlam kayması vardır?"),
     E([('öğrenciydi', 'hikâye (-dı)'), ('güzelmiş', 'rivayet (-mış)'), ('yorgunsa', 'şart (-sa)'), ('doktordur', 'tanım / genellik (-dır)'), ('evdeyim', 'şimdiki zaman kişi eki (-im)')],
       "\"{k}\" sözcüğündeki ek fiil hangi işlevdedir?"),
     U({'kipte anlam kayması vardır': ['Yarın sınavımız var, erken yatıyorum.', 'Atatürk 1881\'de Selanik\'te doğar.', 'Sen şimdi odana gidiyorsun!', 'Her sabah erkenden kalkıyorum.'],
        'kipte anlam kayması yoktur': ['Şu an kitap okuyorum.', 'Dün erken yattım.', 'Yarın Ankara\'ya gideceğiz.', 'Su 100 derecede kaynar.']}, "Hangi cümlede {g}?")],

 4: [U({'basit fiil': ['gel-', 'oku-', 'yaz-', 'koş-', 'gör-'], 'türemiş fiil': ['başla-', 'yaşa-', 'temizle-', 'sulan-', 'güzelleş-'], 'birleşik fiil': ['yardım et-', 'kabul et-', 'hasta ol-', 'yazıver-', 'düşeyaz-']},
       "Hangisi yapı bakımından {g}dir?"),
     E([('Hat', 'Güzel yazı sanatı'), ('Ebru', 'Su üzerine boyalarla desen oluşturma sanatı'), ('Tezhip', 'Kitap sayfalarını altın ve boyalarla süsleme sanatı'),
        ('Minyatür', 'Kitaplarda yer alan küçük boyutlu resim sanatı'), ('Çini', 'Desenli ve sırlı seramik karo sanatı'), ('Kündekâri', 'Geçmeli ahşap işçiliği')],
       "{k} nedir?", "\"{v}\" hangi geleneksel Türk sanatıdır?")],
 5: [U({'zaman zarfı': ['dün', 'yarın', 'şimdi', 'akşamleyin', 'hâlâ'], 'yer-yön zarfı': ['içeri', 'dışarı', 'ileri', 'geri', 'aşağı'], 'durum zarfı': ['hızlı', 'yavaşça', 'sessizce', 'güzelce', 'koşarak'],
        'miktar zarfı': ['çok', 'az', 'pek', 'en', 'daha']}, "Cümlede kullanıldığında hangisi bir {g} olabilir?"),
     E([('Paragrafın ana düşüncesi', 'Yazarın okura vermek istediği temel mesaj'), ('Paragrafın konusu', 'Paragrafta üzerinde durulan şey'), ('Yardımcı düşünce', 'Ana düşünceyi destekleyen fikir'),
        ('Giriş cümlesi', 'Paragrafın başlangıcı olabilecek, bağlaçla başlamayan cümle')], "\"{k}\" nedir?", "\"{v}\" hangisinin tanımıdır?")],
 6: [E([('Bu konuyu tekrar yeniden anlattı.', 'gereksiz sözcük (tekrar ile yeniden aynı anlamda)'), ('Kesinlikle belki gelirim.', 'anlamca çelişen sözcükler'),
        ('Ağabeyim ve ben sinemaya gitti.', 'özne-yüklem uyumsuzluğu'), ('Sınava çok iyi çalıştığı için başarısız oldu.', 'mantık hatası (neden-sonuç çelişkisi)'),
        ('Yaklaşık beş dakika kadar bekledik.', 'gereksiz sözcük (yaklaşık ile kadar aynı anlamda)')], "\"{k}\" cümlesindeki bozukluğun nedeni hangisidir?"),
     E([('ayrıca', 'ekleme'), ('fakat', 'karşıtlık'), ('bu nedenle', 'sonuç'), ('örneğin', 'örnekleme'), ('öncelikle', 'sıralama'), ('kısacası', 'özetleme')],
       "\"{k}\" geçiş ifadesi hangi işlevi görür?"),
     U({'anlatım bozukluğu vardır': ['Bu konuyu tekrar yeniden anlattı.', 'Yaklaşık beş dakika kadar bekledik.', 'Kesinlikle belki gelirim.', 'Ağabeyim ve ben sinemaya gitti.'],
        'anlatım bozukluğu yoktur': ['Bu konuyu yeniden anlattı.', 'Beş dakika kadar bekledik.', 'Belki gelirim.', 'Ağabeyimle ben sinemaya gittik.']}, "Hangi cümlede {g}?")],
},
8: {
 1: [U({'bir isim-fiildir (-ma, -ış, -mak)': ['okuma', 'yürüyüş', 'yazmak', 'gülüş'], 'bir sıfat-fiildir (-an, -ası, -mez, -ar, -dık, -ecek, -mış)': ['koşan', 'okunacak', 'tükenmez', 'gördüğüm'],
        'bir zarf-fiildir (-ıp, -arak, -ınca, -ken)': ['gelip', 'koşarak', 'görünce', 'okurken']}, "Hangisi {g}?"),
     E([('Öyküleme', 'Olayları belli bir sırayla anlatma'), ('Betimleme', 'Bir varlığı sözle resim çizer gibi anlatma'), ('Açıklama', 'Bir konuda bilgi verme'), ('Tartışma', 'Bir düşünceyi savunup karşı görüşü çürütme')],
       "\"{k}\" anlatım biçimi nedir?", "\"{v}\" hangi anlatım biçimidir?")],
 2: [E([('Kim? Ne?', 'özne'), ('Ne yapıyor? (yargı bildiren)', 'yüklem'), ('Neyi? Ne?', 'nesne'), ('Nereye? Nerede? Nereden?', 'dolaylı tümleç'), ('Nasıl? Ne zaman? Niçin?', 'zarf tümleci')],
       "Cümlede \"{k}\" sorusunun cevabı hangi ögeyi verir?", "Cümlede {v} hangi soruyla bulunur?"),
     U({'benzetme': ['Gözleri yıldız gibi parlıyordu.', 'Askerler aslan gibi atıldı.'], 'kişileştirme': ['Bayrak gururla göğe baktı.', 'Dağlar sessizce ağladı.'],
        'abartma': ['Bir ömür bekledim seni.', 'Siperlerde kan gövdeyi götürüyordu.'], 'konuşturma': ['Toprak fısıldadı: "Bu yurt sizin."', 'Kalem dedi ki: "Beni kullan."']},
       "Hangi cümlede {g} sanatı vardır?"), es_k, zit_k],
 3: [deyim_k, ata_k, deyim_k, ata_k,
     U({'bir özdeyiştir (söyleyeni bellidir)': ['"Hayatta en hakiki mürşit ilimdir." — Atatürk', '"Ne mutlu Türküm diyene!" — Atatürk', '"Gelin tanış olalım." — Yunus Emre'],
        'bir atasözüdür (söyleyeni belli değildir)': ['Damlaya damlaya göl olur.', 'Ağaç yaşken eğilir.', 'İşleyen demir ışıldar.']}, "Hangisi {g}?")],
 4: [U({'etken çatılıdır (özne bellidir)': ['Ali kapıyı açtı.', 'Annem yemek pişirdi.', 'Öğretmen soruyu sordu.'], 'edilgen çatılıdır (özne belli değildir)': ['Kapı açıldı.', 'Yemek pişirildi.', 'Soru soruldu.']},
       "Hangi cümle {g}?"),
     U({'geçişli fiildir (nesne alabilir)': ['okumak', 'yazmak', 'kırmak', 'yıkamak'], 'geçişsiz fiildir (nesne alamaz)': ['uyumak', 'gülmek', 'koşmak', 'gelmek']}, "Hangisi {g}?")],
 5: [U({'isim cümlesidir': ['Bu kitap çok güzel.', 'Hava bugün soğuk.', 'Kardeşim öğrencidir.'], 'fiil cümlesidir': ['Bu kitabı okudum.', 'Hava bugün soğudu.', 'Kardeşim okula gitti.']}, "Hangisi {g}?"),
     U({'olumsuz': ['Bu akşam sinemaya gitmedim.', 'Ödevini henüz bitirmedi.', 'Hava hiç güzel değil.'], 'soru': ['Bu akşam sinemaya gittin mi?', 'Ödevini bitirdi mi?', 'Hava güzel mi?'],
        'ünlem': ['Ne güzel bir gün!', 'Eyvah, otobüsü kaçırdık!', 'Ah, çok yoruldum!']}, "Hangisi anlamına göre {g} bir cümledir?")],
 6: [U({'yazımı doğrudur': ['Sen de bizimle gel.', 'Ödevini yaptın mı?', 'Türk Dil Kurumu', '5 km', 'Ankara\'da'],
        'yazımı yanlıştır': ['Sende bizimle gel.', 'Ödevini yaptınmı?', 'türk dil kurumu', '5 km.', 'Ankarada']}, "Hangisinin {g}?"),
     U({'büyük harf kuralına uygundur': ['Atatürk Ortaokulu', 'Van Gölü', 'Doktor Ayşe Hanım', 'Türkçe dersi', 'Ağrı Dağı'],
        'büyük harf kuralına aykırıdır': ['atatürk ortaokulu', 'Van gölü', 'doktor ayşe hanım', 'türkçe dersi', 'ağrı Dağı']}, "Hangisi {g}?"),
     E([('Duydum ki yarın tatilmiş.', 'bağlaç olan \"ki\" ayrı yazılır'), ('Masadaki kitap benim.', 'sıfat yapan \"-ki\" bitişik yazılır'), ('Sen de gel.', 'bağlaç olan \"de\" ayrı yazılır'),
        ('Evde kimse yok.', 'bulunma eki \"-de\" bitişik yazılır'), ('Geldin mi?', 'soru eki \"mi\" ayrı yazılır')], "\"{k}\" cümlesinde uygulanan yazım kuralı hangisidir?")],
 7: [E([('ayrıca', 'ekleme'), ('fakat', 'karşıtlık'), ('bu nedenle', 'sonuç'), ('örneğin', 'örnekleme'), ('öncelikle', 'sıralama'), ('kısacası', 'özetleme'), ('aynı şekilde', 'benzerlik')],
       "\"{k}\" geçiş ifadesi hangi işlevi görür?"),
     E([('Bu konuyu tekrar yeniden anlattı.', 'gereksiz sözcük kullanımı'), ('Kesinlikle belki gelirim.', 'anlamca çelişen sözcükler'), ('Ağabeyim ve ben sinemaya gitti.', 'özne-yüklem uyumsuzluğu'),
        ('Sınava çok iyi çalıştığı için başarısız oldu.', 'mantık hatası (neden-sonuç çelişkisi)')], "\"{k}\" cümlesindeki bozukluğun nedeni hangisidir?"),
     U({'anlatım bozukluğu vardır': ['Bu konuyu tekrar yeniden anlattı.', 'Yaklaşık beş dakika kadar bekledik.', 'Kesinlikle belki gelirim.', 'Ağabeyim ve ben sinemaya gitti.', 'Bu kitabı mutlaka okuyun, kesinlikle okumanızı öneririm.'],
        'anlatım bozukluğu yoktur': ['Bu konuyu yeniden anlattı.', 'Beş dakika kadar bekledik.', 'Belki gelirim.', 'Ağabeyimle ben sinemaya gittik.', 'Doğayı korumak hepimizin görevidir.']}, "Hangi cümlede {g}?")],
 8: [nokta_k, nokta_k,
     E([('Noktalı virgül', 'Ögeleri virgülle ayrılmış cümleleri ayırır'), ('Yay ayraç', 'Açıklamaları ve doğum-ölüm tarihlerini içine alır'), ('Kısa çizgi', 'Ankara-İstanbul gibi yazımlarda arasında anlamı verir'), ('Eğik çizgi', 'Adres yazımında apartman ve daire numarasını ayırır')],
       "{k} nerede kullanılır?", "\"{v}\" hangi işaretin görevidir?")],
}}
YENI.update({('tr', g): b for g, b in TR.items()})

# ======================================================================== SOSYAL BİLGİLER
KOMSU = [('Bulgaristan', 'Sofya'), ('Yunanistan', 'Atina'), ('Gürcistan', 'Tiflis'), ('Ermenistan', 'Erivan'), ('Azerbaycan', 'Bakü'), ('İran', 'Tahran'), ('Irak', 'Bağdat'), ('Suriye', 'Şam')]
IL_URUN = [('Rize', 'çay'), ('Giresun', 'fındık'), ('Konya', 'buğday'), ('Adana', 'pamuk'), ('Malatya', 'kayısı'), ('Afyonkarahisar', 'haşhaş ve mermer'), ('Antalya', 'turizm ve turunçgil'), ('Erzurum', 'büyükbaş hayvancılık')]
def birikim_sor(r):
    g = r.choice([150, 200, 250, 300, 400]); h = r.choice(range(50, g, 50)); a = r.randint(2, 6)
    return say_soru(r, f"Aylık geliri {g} TL, aylık gideri {h} TL olan bir öğrenci {a} ayda kaç TL biriktirir?", (g - h) * a, [g * a, h * a, g - h, (g - h) * a + 50], f"Birikim = (gelir − gider) × ay = ({g} − {h}) × {a} = {(g - h) * a} TL.")

def kar_sor(r):
    m = r.choice(range(100, 600, 50)); s_ = m + r.choice(range(50, 300, 50)); n = r.randint(2, 5)
    if r.random() < .5:
        return say_soru(r, f"Maliyeti {m} TL olan bir ürün {s_} TL'ye satılıyor. Bir üründen kaç TL kâr edilir?", s_ - m, [s_ + m, m, s_, s_ - m + 50], f"Kâr = satış − maliyet = {s_} − {m} = {s_ - m} TL.")
    return say_soru(r, f"Tanesinin maliyeti {m} TL olan ürünlerden {n} tane üretilip tanesi {s_} TL'den satılıyor. Toplam kâr kaç TL'dir?", (s_ - m) * n, [s_ * n, (s_ - m), m * n, (s_ - m) * n + 100], f"Toplam kâr = ({s_} − {m}) × {n} = {(s_ - m) * n} TL.")

SOS = {
5: {
 1: [U({'kültürün maddi ögesidir': ['Halı', 'Yöresel kıyafet', 'Cami', 'Çini'], 'kültürün manevi ögesidir': ['Dil', 'Bayram gelenekleri', 'İnanç', 'Türküler']}, "Hangisi {g}?"),
     E([('Aile', 'kardeş'), ('Sınıf', 'sınıf başkanı'), ('Spor takımı', 'kaptan'), ('Okul', 'okul meclisi üyesi'), ('Mahalle', 'komşu')], "Hangisi bir kişinin \"{k}\" grubundaki rolü olabilir?"),
     E([('İmece', 'Köyde bir işin herkesçe birlikte yapılması'), ('Ahilik', 'Esnafın dürüstlük ve yardımlaşma ilkeleriyle örgütlenmesi'), ('Vakıf', 'Bir malın gelirinin hayır işine ayrılması'),
        ('Kızılay', 'Afetlerde yardım ve kan bağışı hizmeti veren kuruluş'), ('AFAD', 'Afet ve acil durum yönetiminden sorumlu kurum'), ('TEMA', 'Erozyonla mücadele eden ve ağaçlandırma yapan vakıf')],
       "{k} nedir?", "\"{v}\" hangisidir?")],
 2: [E([('Kuzey ile doğu arası', 'kuzeydoğu'), ('Kuzey ile batı arası', 'kuzeybatı'), ('Güney ile doğu arası', 'güneydoğu'), ('Güney ile batı arası', 'güneybatı')], "{k} hangi ara yöndür?"),
     U({'doğal çevre unsurudur': ['Dağ', 'Ova', 'Akarsu', 'Orman', 'Göl'], 'beşerî çevre unsurudur': ['Köprü', 'Baraj', 'Okul', 'Yol', 'Fabrika']}, "Hangisi {g}?"),
     E(KOMSU, "{k} adlı ülkenin başkenti hangisidir?", "Başkenti {v} olan komşumuz hangisidir?", '{k} → {v}.'),
     E([('Deprem', 'Çök-Kapan-Tutun hareketi yapmak'), ('Sel', 'Dere yataklarına yapı yapmamak'), ('Heyelan', 'Eğimli yamaçları ağaçlandırmak'), ('Orman yangını', 'Ormanda ateş yakmamak, cam şişe bırakmamak'),
        ('Çığ', 'Kışın eğimli karlı yamaçlardan uzak durmak')], "{k} afetine karşı alınacak önlem hangisidir?", "\"{v}\" hangi afete karşı alınan önlemdir?")],
 3: [E([('Göbeklitepe', 'Şanlıurfa'), ('Çatalhöyük', 'Konya'), ('Karain Mağarası', 'Antalya'), ('Hattuşa', 'Çorum'), ('Gordion', 'Ankara'), ('Efes', 'İzmir'), ('Van Kalesi', 'Van')],
       "{k} hangi ilimizdedir?", "Hangisi {v} ilimizde bulunur?"),
     E([('Sümerler', 'Yazıyı (çivi yazısı) buldular'), ('Lidyalılar', 'Parayı ilk kullandılar'), ('Hititler', 'Kadeş Antlaşması\'nı yaptılar'), ('Urartular', 'Su kanalları ve barajlar yaptılar'),
        ('Frigler', 'Tarıma önem verdiler, Gordion\'u başkent yaptılar'), ('İyonlar', 'Bilim ve felsefede ilerlediler')], "{k} hangi gelişmeyle tanınır?", "\"{v}\" bilgisi hangi medeniyete aittir?"),
     U({'somut kültürel mirastır': ['Cami', 'Köprü', 'Kale', 'Höyük', 'Kervansaray'], 'somut olmayan kültürel mirastır': ['Türküler', 'Halk oyunları', 'Masallar', 'Nasreddin Hoca fıkraları', 'Ebru sanatı']}, "Hangisi {g}?")],
 4: [U({'temel haktır': ['Yaşama hakkı', 'Eğitim hakkı', 'Sağlık hakkı', 'Düşünce özgürlüğü', 'Oyun hakkı'], 'sorumluluktur': ['Kurallara uymak', 'Okul eşyalarını korumak', 'Vergi vermek', 'Çevreyi temiz tutmak', 'Ödevlerini yapmak']},
       "Hangisi bir {g}?"),
     E([('Kimlik kartı', 'Nüfus ve Vatandaşlık Müdürlüğü'), ('İkametgâh belgesi', 'Muhtarlık ya da e-Devlet'), ('Kamu hizmetleriyle ilgili şikâyet', 'Kamu Denetçiliği Kurumu'), ('Hastane randevusu', 'MHRS'), ('Pasaport', 'Nüfus ve Vatandaşlık Müdürlüğü')],
       "{k} için nereye başvurulur?"),
     E([('Cumhuriyetin ilanı', '29 Ekim 1923'), ('TBMM\'nin açılışı', '23 Nisan 1920'), ('Çocuk Hakları Sözleşmesi', '1989'), ('Seçimlerde oy kullanma yaşı', '18')], "{k} için hangisi doğrudur?")],
 5: [E(IL_URUN, "{k} hangi ürün ya da ekonomik faaliyetle tanınır?", "\"{v}\" ile tanınan il hangisidir?"),
     U({'ihtiyaçtır': ['Beslenme', 'Barınma', 'Giyinme', 'Sağlık', 'Eğitim'], 'istektir': ['Yeni oyun konsolu', 'Markalı ayakkabı', 'Pahalı telefon', 'Lunapark bileti', 'Yeni oyuncak']}, "Hangisi bir {g}?"),
     E([('Tarım', 'Bitki yetiştirme'), ('Hayvancılık', 'Hayvan yetiştirip süt, et ve yün elde etme'), ('Sanayi', 'Hammaddeyi işleyerek ürün hâline getirme'), ('Ticaret', 'Malların alım ve satımı'),
        ('Turizm', 'Gezi ve dinlenme amaçlı hizmetler'), ('Madencilik', 'Yer altı kaynaklarını çıkarma')], "{k} nedir?", "\"{v}\" hangi ekonomik faaliyettir?"),
     birikim_sor, birikim_sor],
 6: [U({'teknolojinin olumlu etkisidir': ['Uzaktaki yakınlarla görüntülü konuşmak', 'Bilgiye hızlı ulaşmak', 'Hastalıkların erken teşhisi', 'Uzaktan eğitim'],
        'teknolojinin olumsuz etkisidir': ['Hareketsizlik', 'Göz yorgunluğu', 'Yüz yüze iletişimin azalması', 'Uyku düzeninin bozulması']}, "Hangisi {g}?"),
     U({'internette paylaşılmamalıdır': ['Ev adresi', 'Şifre', 'Okulun ve sınıfın adı', 'Telefon numarası'], 'güvenle paylaşılabilir': ['Sevdiği kitabın adı', 'En sevdiği renk', 'Okuduğu bir şiir', 'Bir doğa fotoğrafı (kişisel bilgi içermeyen)']},
       "Hangisi {g}?"),
     E([('Siber zorbalık', 'İnternet üzerinden başkalarını rahatsız etme ve tehdit etme'), ('Telif hakkı', 'Bir eserin sahibine tanınan hak'), ('Dijital ayak izi', 'İnternette bıraktığımız iz ve bilgiler'),
        ('Güçlü şifre', 'Harf, rakam ve işaret içeren tahmin edilmesi zor şifre')], "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?")],
},
6: {
 1: [E([('İstiklal Marşı', 'Mehmet Âkif Ersoy'), ('Nutuk', 'Mustafa Kemal Atatürk'), ('Kutadgu Bilig', 'Yusuf Has Hacib'), ('Divanü Lügati\'t-Türk', 'Kaşgarlı Mahmud'), ('Mesnevi', 'Mevlana')],
       "{k} kimin eseridir?", "Hangisi {v} tarafından yazılmıştır?"),
     E([('Müzakere', 'Tarafların konuşarak ortak çözüme ulaşma süreci'), ('Uzlaşma', 'Tarafların ortak bir noktada buluşması'), ('Ben dili', 'Duyguyu suçlamadan, kendi adına anlatma'),
        ('Empati', 'Kendini başkasının yerine koyma'), ('Kazan-kazan', 'Her iki tarafın da memnun kaldığı çözüm')], "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     U({'ben dili örneğidir': ['Sözüm kesilince üzülüyorum.', 'Bağırınca kendimi kötü hissediyorum.', 'Geç kalınca endişeleniyorum.'], 'sen dili örneğidir': ['Sen hep sözümü kesiyorsun!', 'Sen çok bağırıyorsun!', 'Sen hep geç kalıyorsun!']},
       "Hangisi {g}?")],
 2: [E([('Asya', 'en büyük kıta'), ('Okyanusya (Avustralya)', 'en küçük kıta'), ('Büyük Okyanus (Pasifik)', 'en büyük okyanus'), ('Antarktika', 'güney kutbundaki buzlarla kaplı kıta'), ('Afrika', 'Ekvator\'un her iki yanına yayılan, Sahra Çölü\'nün bulunduğu kıta')],
       "{k} için hangisi doğrudur?", "\"{v}\" hangisidir?"),
     E([('Azerbaycan', 'Bakü'), ('Kazakistan', 'Astana'), ('Kırgızistan', 'Bişkek'), ('Özbekistan', 'Taşkent'), ('Türkmenistan', 'Aşkabat'), ('KKTC', 'Lefkoşa')],
       "{k} adlı Türk devletinin başkenti hangisidir?", "Başkenti {v} olan Türk devleti hangisidir?", '{k} → {v}.'),
     E([('TÜRKSOY', 'Türk kültür ve sanatını korur ve tanıtır'), ('Yunus Emre Enstitüsü', 'Türkçeyi ve Türk kültürünü yurt dışında tanıtır'), ('TİKA', 'Yurt dışında kalkınma ve yardım projeleri yürütür'),
        ('Türk Devletleri Teşkilatı', 'Türk devletleri arasında iş birliğini geliştirir')], "{k} ne iş yapar?", "\"{v}\" hangi kuruluşun görevidir?"),
     U({'nüfusun yoğun olduğu yerlerdir': ['Verimli ovalar', 'Sanayi şehirleri', 'Kıyı bölgeleri', 'Ulaşımı kolay yerler'], 'nüfusun seyrek olduğu yerlerdir': ['Yüksek dağlık alanlar', 'Çöller', 'Çok soğuk bölgeler', 'Bataklıklar']},
       "Hangileri {g}?")],
 3: [E([('Asya Hun Devleti', 'Bilinen ilk Türk devleti'), ('Kök Türkler', 'Türk adını ilk kez devlet adı olarak kullanan devlet'), ('Uygurlar', 'Yerleşik hayata geçen ilk Türk devleti'),
        ('Karahanlılar', 'İslamiyet\'i kabul eden ilk Türk devleti'), ('Büyük Selçuklu Devleti', 'Malazgirt\'te Bizans\'ı yenen devlet'), ('Türkiye Selçukluları', 'Miryokefalon\'da Bizans\'ı yenen devlet')],
       "{k} için hangisi doğrudur?", "\"{v}\" hangisidir?"),
     E([('Dandanakan Savaşı', '1040'), ('Malazgirt Savaşı', '1071'), ('Miryokefalon Savaşı', '1176'), ('Kösedağ Savaşı', '1243')], "{k} hangi yıl yapılmıştır?", "{v} yılında hangi savaş yapılmıştır?"),
     E([('Kurultay', 'Önemli kararların alındığı danışma meclisi'), ('Töre', 'Yazısız hukuk kuralları'), ('Kut', 'Yönetme yetkisinin Tanrı tarafından verildiği inancı'), ('Otağ', 'Hükümdar çadırı')],
       "{k} nedir?", "\"{v}\" hangi kavramdır?"),
     E([('Harezmî', 'Cebirin kurucusu sayılır'), ('İbn-i Sina', 'El-Kanun adlı tıp kitabını yazdı'), ('Farabi', '"İkinci Öğretmen" olarak anılır'), ('Bîrûnî', 'Dünya\'nın döndüğünü savundu'), ('Kaşgarlı Mahmud', 'İlk Türkçe sözlüğü yazdı')],
       "{k} için hangisi doğrudur?", "\"{v}\" bilgisi hangi bilgine aittir?")],
 4: [E([('Yasama', 'TBMM'), ('Yürütme', 'Cumhurbaşkanı ve bakanlar'), ('Yargı', 'Bağımsız mahkemeler')], "{k} yetkisini kim kullanır?"),
     E([('Kanun yapmak', 'yasama'), ('Kanunları uygulamak', 'yürütme'), ('Anlaşmazlıkları çözmek', 'yargı'), ('Kanunları değiştirmek', 'yasama'), ('Ülkeyi yönetmek', 'yürütme'), ('Adaleti sağlamak', 'yargı')],
       "\"{k}\" hangi güce aittir?"),
     U({'siyasi haktır': ['Seçme ve seçilme', 'Dilekçe hakkı', 'Siyasi parti kurma'], 'sosyal ve ekonomik haktır': ['Eğitim hakkı', 'Sağlık hakkı', 'Çalışma hakkı'], 'kişi hakkıdır': ['Yaşama hakkı', 'Düşünce özgürlüğü', 'Konut dokunulmazlığı']},
       "Hangisi bir {g}?"),
     E([('e-Devlet', 'Kamu hizmetlerine internetten ulaşma'), ('e-Nabız', 'Sağlık bilgilerini görme'), ('MHRS', 'Hastane randevusu alma'), ('e-Okul', 'Not ve devamsızlık bilgilerini görme'), ('KVKK', 'Kişisel verilerin korunması')],
       "{k} ne işe yarar?", "\"{v}\" için hangisi kullanılır?")],
 5: [E([('Bor', 'Türkiye\'nin dünyada en zengin olduğu madenlerden biri'), ('Atatürk Barajı', 'Fırat Nehri üzerindeki baraj'), ('HES', 'Akarsulardan elektrik üreten santral'), ('Çukurova', 'Pamuk tarımıyla bilinen ova')],
       "{k} için hangisi doğrudur?", "\"{v}\" hangisidir?"),
     E([('Girişimci', 'Yeni bir fikri ürüne dönüştürüp risk alarak iş kuran kişi'), ('Maliyet', 'Bir ürünü üretmek için yapılan harcamalar'), ('Kâr', 'Satış gelirinin maliyetten fazla olan kısmı'),
        ('Pazarlama', 'Ürünün hedef kitleye tanıtılması ve satılması'), ('Hedef kitle', 'Ürünü alması beklenen kişiler')], "{k} nedir?", "\"{v}\" hangi kavramın tanımıdır?"),
     kar_sor, kar_sor, E(IL_URUN, "{k} hangi ürün ya da ekonomik faaliyetle tanınır?", "\"{v}\" ile tanınan il hangisidir?")],
 6: [E([('Patent', 'Bir icadı koruyan hak'), ('Telif hakkı', 'Bir kitap, şarkı ya da filmi koruyan hak'), ('Marka', 'Bir firmanın adını ve logosunu koruyan hak'), ('Korsan ürün', 'Hak sahibinin izni olmadan çoğaltılan ürün')],
       "{k} nedir?", "\"{v}\" hangi kavramdır?"),
     E([('İpek Yolu', 'Çin\'den Avrupa\'ya uzanan tarihî ticaret yolu'), ('Baharat Yolu', 'Hindistan\'dan baharat taşınan ticaret yolu'), ('Kral Yolu', 'Lidyalıların yaptığı ticaret yolu'),
        ('Küresel köy', 'İletişim teknolojileriyle dünyanın küçülmesini anlatan kavram')], "{k} nedir?", "\"{v}\" hangisidir?"),
     U({'iletişimi hızlandıran modern bir gelişmedir': ['İnternet', 'Cep telefonu', 'Uydu', 'E-posta'], 'eski bir iletişim yoludur': ['Posta güvercini', 'Ulak', 'Duman işareti', 'Menzilhane']}, "Hangisi {g}?")],
},
7: {
 1: [E([('Etkin dinleme', 'Konuşanı sözünü kesmeden, ilgiyle dinlemek'), ('Empati', 'Kendini başkasının yerine koymak'), ('Fırsat eşitliği', 'Herkesin eğitim ve iş imkânlarından eşit yararlanması'),
        ('Önyargı', 'Bir kişi ya da grup hakkında tanımadan olumsuz yargıya varmak'), ('Ben dili', 'Duyguyu suçlamadan kendi adına anlatmak')], "{k} nedir?", "\"{v}\" hangi kavramdır?"),
     U({'etkili iletişime uygundur': ['Göz teması kurmak', 'Karşısındakini dinlemek', 'Ben dili kullanmak', 'Nazik bir dil kullanmak'], 'etkili iletişimi engeller': ['Sözü kesmek', 'Alay etmek', 'Suçlamak', 'Önyargılı davranmak']},
       "Hangisi {g}?")],
 2: [E([('Küreselleşme', 'Ülkeler arasında ekonomik, kültürel ve teknolojik bağların artması'), ('Göç', 'İnsanların yaşadıkları yeri değiştirmesi'), ('Beyin göçü', 'Eğitimli insanların başka ülkelere gitmesi'),
        ('Uluslararası kuruluş', 'Birden çok ülkenin bir araya gelerek kurduğu örgüt')], "{k} nedir?", "\"{v}\" hangi kavramdır?"),
     E([('BM', 'Dünya barışını korumak için kurulan uluslararası kuruluş'), ('NATO', 'Kuzey Atlantik savunma ittifakı'), ('UNESCO', 'Eğitim, bilim ve kültür alanında çalışan BM kuruluşu'),
        ('UNICEF', 'Çocukların haklarını koruyan BM kuruluşu'), ('Dünya Sağlık Örgütü', 'Sağlık alanında çalışan BM kuruluşu')], "{k} nedir?", "\"{v}\" hangi kuruluştur?")],
 3: [E([('İstanbul\'un fethi', '1453'), ('Osmanlı Devleti\'nin kuruluşu', '1299'), ('Mohaç Meydan Muharebesi', '1526'), ('Preveze Deniz Savaşı', '1538'), ('Mısır Seferi (Ridaniye)', '1517'), ('Lale Devri\'nin başlangıcı', '1718')],
       "{k} hangi yıldır?", "{v} yılında hangi olay gerçekleşmiştir?"),
     E([('Fatih Sultan Mehmet', 'İstanbul\'u fethetti'), ('Yavuz Sultan Selim', 'Mısır Seferi ile halifeliği Osmanlı\'ya getirdi'), ('Kanuni Sultan Süleyman', 'Osmanlı\'nın en uzun süre tahtta kalan padişahı'),
        ('Barbaros Hayreddin Paşa', 'Preveze Deniz Savaşı\'nı kazandı'), ('Mimar Sinan', 'Selimiye ve Süleymaniye camilerini yaptı'), ('Piri Reis', 'Kitab-ı Bahriye\'yi yazdı ve dünya haritası çizdi')],
       "{k} için hangisi doğrudur?", "\"{v}\" bilgisi kime aittir?"),
     E([('Divan-ı Hümayun', 'Devlet işlerinin görüşüldüğü meclis'), ('Tımar sistemi', 'Toprağın gelirinin hizmet karşılığı verilmesi'), ('Devşirme sistemi', 'Yetenekli çocukların yetiştirilerek devlet hizmetine alınması'),
        ('Lonca', 'Esnaf ve zanaatkârların meslek örgütü'), ('Matbaa', 'Osmanlı\'da İbrahim Müteferrika\'nın kurduğu basım aracı')], "{k} nedir?", "\"{v}\" hangisidir?")],
 4: [E([('Demokratik devlet', 'Egemenliğin halka ait olduğu devlet'), ('Laik devlet', 'Din ve devlet işlerinin ayrı olduğu devlet'), ('Sosyal devlet', 'Vatandaşlarının refahını gözeten devlet'),
        ('Hukuk devleti', 'Herkesin hukuka bağlı olduğu devlet')], "{k} nedir?", "\"{v}\" hangi niteliktir?"),
     E([('Cumhuriyetin ilanı', '1923'), ('Kadınlara yerel seçimlerde seçme ve seçilme hakkı', '1930'), ('Kadınlara milletvekili seçme ve seçilme hakkı', '1934'), ('Çok partili hayata geçiş', '1946')],
       "{k} hangi yıldır?", "{v} yılında hangi gelişme olmuştur?")],
 5: [E([('Sümerbank', 'Dokuma sanayisini geliştirmek için kurulan banka'), ('Etibank', 'Madencilik ve enerjiyi geliştirmek için kurulan banka'), ('Ziraat Bankası', 'Çiftçiye kredi veren banka'),
        ('İzmir İktisat Kongresi', 'Cumhuriyetin ekonomi politikasının belirlendiği kongre (1923)'), ('Teşvik-i Sanayi Kanunu', 'Sanayi yatırımlarını destekleyen kanun')], "{k} nedir?", "\"{v}\" hangisidir?"),
     E([('Üretim', 'Mal ve hizmet ortaya koyma'), ('Dağıtım', 'Malların tüketiciye ulaştırılması'), ('Tüketim', 'Mal ve hizmetlerin kullanılması'), ('Gelişmişlik', 'Bir ülkenin eğitim, sağlık ve gelir düzeyinin yüksekliği')],
       "{k} nedir?", "\"{v}\" hangi kavramdır?")],
 6: [E([('Tarih', 'Geçmişteki olayları inceler'), ('Coğrafya', 'İnsan ve doğal çevre ilişkisini inceler'), ('Sosyoloji', 'Toplumu inceler'), ('Psikoloji', 'İnsan davranışlarını inceler'),
        ('Ekonomi', 'Üretim, dağıtım ve tüketimi inceler'), ('Arkeoloji', 'Kazılarla geçmiş kültürleri inceler')], "{k} hangi konuyu inceler?", "\"{v}\" hangi bilim dalıdır?"),
     E([('Aziz Sancar', 'Nobel Kimya Ödülü alan Türk bilim insanı'), ('Cahit Arf', 'Matematikteki çalışmalarıyla tanınan Türk bilim insanı'), ('Ali Kuşçu', 'Osmanlı döneminde astronomi çalışmalarıyla tanınan bilgin'),
        ('Uluğ Bey', 'Semerkant\'ta gözlemevi kuran hükümdar ve bilgin'), ('Hezarfen Ahmet Çelebi', 'Galata Kulesi\'nden uçtuğu anlatılan bilgin')], "{k} için hangisi doğrudur?", "\"{v}\" kimdir?")],
}}

YENI.update({('sos', g): b for g, b in SOS.items()})

# ======================================================================== DİN KÜLTÜRÜ 5
DIN5 = {
 1: [E([('Rahman', 'Dünyada bütün varlıklara merhamet eden'), ('Rahîm', 'Ahirette müminlere merhamet eden'), ('Halık', 'Yaratan'), ('Rezzak', 'Rızık veren'), ('Alîm', 'Her şeyi bilen'),
        ('Basîr', 'Her şeyi gören'), ('Semî', 'Her şeyi işiten'), ('Gafur', 'Bağışlayan')], "\"{k}\" isminin anlamı hangisidir?", "\"{v}\" anlamındaki isim hangisidir?", '{k}: {v}.'),
     E([('Tevhit', "Allah'ın bir ve tek olduğuna inanmak"), ('Şirk', "Allah'a ortak koşmak"), ('Esmaü\'l-Hüsna', "Allah'ın güzel isimleri"), ('Şükür', 'Nimetlere teşekkür etmek'),
        ('Besmele', '"Rahman ve Rahîm olan Allah\'ın adıyla" sözü')], "{k} nedir?", "\"{v}\" hangi kavramdır?"),
     U({'evrendeki düzene örnektir': ['Gece ile gündüzün birbirini izlemesi', 'Mevsimlerin sırayla gelmesi', 'Güneş\'in her gün doğudan doğması', 'Ay\'ın düzenli evreler geçirmesi'],
        'evrendeki düzene örnek değildir': ['Bir oyuncağın kırılması', 'Bir kalemin kaybolması', 'Bir kâğıdın yırtılması', 'Bir bardağın devrilmesi']}, "Hangisi {g}?")],
 2: [E([('Sabah namazının farzı', '2 rekâttır'), ('Öğle namazının farzı', '4 rekâttır'), ('İkindi namazının farzı', '4 rekâttır'), ('Akşam namazının farzı', '3 rekâttır'), ('Yatsı namazının farzı', '4 rekâttır')], "{k} kaç rekâttır?"),
     E([('Kıyam', 'Namazda ayakta durmak'), ('Kıraat', 'Namazda ayakta Kur\'an okumak'), ('Rükû', 'Namazda eğilmek'), ('Secde', 'Alnı ve burnu yere koymak'), ('Ka\'de-i ahîre', 'Namazın sonunda oturmak'),
        ('İftitah tekbiri', 'Namaza başlarken "Allahu ekber" demek')], "Namazda \"{k}\" nedir?", "\"{v}\" namazın hangi rüknüdür?"),
     E([('Cenaze namazı', 'Rükû ve secdesi yoktur'), ('Cuma namazı', 'Cemaatle kılınır, hutbe okunur'), ('Teravih namazı', 'Ramazan\'da yatsıdan sonra kılınır'), ('Vitir namazı', 'Üç rekâttır, yatsıdan sonra kılınır'),
        ('Bayram namazı', 'Ramazan ve Kurban bayramlarında kılınır')], "{k} için hangisi doğrudur?", "\"{v}\" bilgisi hangi namaza aittir?"),
     U({'namazın dış şartıdır': ['Abdest almak', 'Kıbleye yönelmek', 'Vaktin girmesi', 'Niyet etmek', 'Avret yerini örtmek'], 'namazın iç şartıdır (rüknüdür)': ['Kıyam', 'Rükû', 'Secde', 'Kıraat', 'İftitah tekbiri']},
       "Hangisi {g}?")],
 3: [E([('Ayet', "Kur'an'ın en küçük bölümü"), ('Sure', 'Ayetlerden oluşan bölüm'), ('Cüz', "Kur'an'ın yaklaşık 20 sayfalık 30 bölümünden her biri"), ('Mushaf', "Kur'an'ın kitap hâline getirilmiş şekli"),
        ('Vahiy', "Allah'ın peygamberlerine bildirdiği mesaj"), ('Kıssa', 'Peygamberlerin ve geçmiş toplumların ibretli hikâyeleri')], "{k} nedir?", "\"{v}\" hangi kavramdır?"),
     E([("Kur'an'daki sure sayısı", '114'), ("Kur'an'daki cüz sayısı", '30'), ('Kevser suresinin ayet sayısı', '3'), ('İhlas suresinin ayet sayısı', '4'), ("Kur'an'ın indirilmeye başladığı yıl", '610'),
        ("Kur'an'ın indirilme süresi (yıl)", '23')], "{k} kaçtır?"),
     E([('Fatiha', 'Mushafta ilk sırada yer alan sure'), ('Nas', 'Mushafta son sırada yer alan sure'), ('Alak', 'İlk inen ayetlerin bulunduğu sure'), ('Kevser', "Kur'an'ın en kısa suresi"), ('İhlas', "Allah'ın birliğini anlatan sure")],
       "{k} suresi için hangisi doğrudur?", "\"{v}\" hangisidir?")],
 4: [E([('Hz. Nuh', 'Tufandan önce gemi yaptı'), ('Hz. Yunus', 'Balığın karnında dua etti'), ('Hz. İbrahim', 'Putlara tapılmasına karşı çıktı'), ('Hz. Musa', 'Firavun\'a karşı tebliğ yaptı'),
        ('Hz. Yusuf', 'Kardeşleri tarafından kuyuya atıldı'), ('Hz. Eyyub', 'Hastalığa sabrıyla tanındı')], "{k} kıssasında anlatılan olay hangisidir?", "\"{v}\" hangi peygamberin kıssasında anlatılır?"),
     E([('Sıdk', 'Doğru sözlü olmak'), ('Emanet', 'Güvenilir olmak'), ('Fetanet', 'Akıllı ve zeki olmak'), ('İsmet', 'Günahtan korunmuş olmak'), ('Tebliğ', "Allah'ın mesajını insanlara iletmek")],
       "Peygamberlerin \"{k}\" özelliği nedir?", "\"{v}\" peygamberlerin hangi özelliğidir?"),
     U({'ülülazm peygamberlerdendir': ['Hz. Nuh', 'Hz. İbrahim', 'Hz. Musa', 'Hz. İsa', 'Hz. Muhammed'], 'ülülazm peygamberlerden değildir': ['Hz. Yunus', 'Hz. Yusuf', 'Hz. Eyyub', 'Hz. Âdem']}, "Hangisi {g}?")],
 5: [E([('Mihrap', 'Kıble yönünü gösteren bölüm'), ('Minber', 'Cuma ve bayramlarda hutbe okunan merdivenli yer'), ('Kürsü', 'Vaaz verilen yükseltilmiş yer'), ('Minare', 'Ezanın okunduğu kule'),
        ('Şadırvan', 'Abdest alınan musluklu yapı'), ('Mahfil', 'Müezzinlerin bulunduğu yüksek bölüm')], "Camide \"{k}\" nedir?", "\"{v}\" caminin hangi bölümüdür?"),
     E([('Selimiye Camii', 'Edirne'), ('Süleymaniye Camii', 'İstanbul'), ('Divriği Ulu Camii', 'Sivas'), ('Bursa Ulu Camii', 'Bursa'), ('Sultanahmet Camii', 'İstanbul'), ('Kocatepe Camii', 'Ankara')],
       "{k} hangi şehirdedir?"),
     E([('Medrese', 'Eğitim verilen bölüm'), ('İmaret', 'Yoksullara yemek verilen bölüm'), ('Darüşşifa', 'Hastaların tedavi edildiği bölüm'), ('Kervansaray', 'Yolcuların konakladığı yapı'), ('Hamam', 'Yıkanma yeri')],
       "Külliyede \"{k}\" nedir?", "\"{v}\" külliyenin hangi bölümüdür?")],
}
YENI[('din', 5)] = DIN5

# ======================================================================== İNGİLİZCE 7-8
def ing_tr(t): return E(t, "\"{k}\" ifadesinin Türkçe karşılığı hangisidir?", "\"{v}\" ifadesinin İngilizce karşılığı hangisidir?", '{k} = {v}.')
V2 = [('go', 'went'), ('see', 'saw'), ('make', 'made'), ('take', 'took'), ('eat', 'ate'), ('write', 'wrote'), ('win', 'won'), ('buy', 'bought'), ('become', 'became'), ('begin', 'began'), ('swim', 'swam'), ('have', 'had')]
V3 = [('go', 'gone'), ('see', 'seen'), ('eat', 'eaten'), ('visit', 'visited'), ('be', 'been'), ('take', 'taken'), ('write', 'written'), ('fly', 'flown'), ('try', 'tried'), ('swim', 'swum')]
KAR = [('tall', 'taller'), ('big', 'bigger'), ('happy', 'happier'), ('good', 'better'), ('bad', 'worse'), ('beautiful', 'more beautiful'), ('heavy', 'heavier'), ('exciting', 'more exciting'), ('hot', 'hotter'), ('dangerous', 'more dangerous')]
UST = [('tall', 'the tallest'), ('big', 'the biggest'), ('happy', 'the happiest'), ('good', 'the best'), ('bad', 'the worst'), ('beautiful', 'the most beautiful'), ('far', 'the farthest'), ('exciting', 'the most exciting'), ('hot', 'the hottest'), ('dangerous', 'the most dangerous')]
v2_k = E(V2, "\"{k}\" fiilinin geçmiş zaman (V2) hâli hangisidir?", "\"{v}\" hangi fiilin geçmiş zaman hâlidir?", '{k} → {v}.')
v3_k = E(V3, "\"{k}\" fiilinin üçüncü hâli (V3) hangisidir?", None, '{k} → {v}.')
kar_k = E(KAR, "\"{k}\" sıfatının karşılaştırma (comparative) hâli hangisidir?", None, '{k} → {v}.')
ust_k = E(UST, "\"{k}\" sıfatının en üstünlük (superlative) hâli hangisidir?", None, '{k} → {v}.')

ING = {
7: {
 1: [ing_tr([('curly', 'kıvırcık'), ('slim', 'zayıf, ince'), ('generous', 'cömert'), ('selfish', 'bencil'), ('honest', 'dürüst'), ('clumsy', 'sakar'), ('freckles', 'çil'), ('beard', 'sakal'), ('moustache', 'bıyık'), ('stubborn', 'inatçı')]),
     kar_k, kar_k],
 2: [ing_tr([('referee', 'hakem'), ('score a goal', 'gol atmak'), ('match', 'maç'), ('team', 'takım'), ('stadium', 'stadyum'), ('champion', 'şampiyon'), ('practise', 'antrenman yapmak'), ('competition', 'yarışma')]),
     E([('always', 'her zaman'), ('usually', 'genellikle'), ('often', 'sık sık'), ('sometimes', 'bazen'), ('rarely', 'nadiren'), ('never', 'asla')], "\"{k}\" sıklık zarfının anlamı hangisidir?", "\"{v}\" anlamındaki sıklık zarfı hangisidir?")],
 3: [v2_k, v2_k, ing_tr([('was born', 'doğdu'), ('graduated', 'mezun oldu'), ('got married', 'evlendi'), ('passed away', 'vefat etti'), ('invented', 'icat etti'), ('discovered', 'keşfetti'), ('biography', 'biyografi')])],
 4: [ing_tr([('habitat', 'yaşam alanı'), ('endangered', 'nesli tükenmekte olan'), ('hunt', 'avlamak'), ('protect', 'korumak'), ('extinct', 'nesli tükenmiş'), ('wildlife', 'yaban hayatı'), ('poacher', 'kaçak avcı')]),
     E([('polar bear', 'the Arctic'), ('camel', 'the desert'), ('dolphin', 'the ocean'), ('monkey', 'the rainforest'), ('penguin', 'Antarctica'), ('kangaroo', 'Australia')], "Where does the {k} live?", "Which animal lives in {v}?")],
 5: [ing_tr([('cartoon', 'çizgi film'), ('news', 'haberler'), ('documentary', 'belgesel'), ('quiz show', 'yarışma programı'), ('soap opera', 'dizi (pembe dizi)'), ('weather forecast', 'hava durumu'), ('channel', 'kanal'), ('remote control', 'kumanda')]),
     E([('I watched a documentary yesterday.', 'Simple Past'), ('I watch the news every evening.', 'Simple Present'), ('I am watching a cartoon now.', 'Present Continuous'), ('I will watch the match tomorrow.', 'Future (will)')],
       "\"{k}\" cümlesinde hangi zaman kullanılmıştır?")],
 6: [ing_tr([('invitation', 'davetiye'), ('decorate', 'süslemek'), ('balloon', 'balon'), ('candle', 'mum'), ('guest', 'misafir'), ('celebrate', 'kutlamak'), ('present', 'hediye'), ('fireworks', 'havai fişek')]),
     E([('Would you like some cake?', 'teklif etme'), ("Yes, please. I'd love to.", 'teklifi kabul etme'), ("No, thanks. I'm full.", 'teklifi reddetme'), ('How much sugar do we need?', 'sayılamayan miktar sorma'), ('How many balloons do we need?', 'sayılabilen miktar sorma')],
       "\"{k}\" cümlesinin işlevi hangisidir?")],
 7: [ing_tr([('dream', 'hayal'), ('future', 'gelecek'), ('robot', 'robot'), ('flying car', 'uçan araba'), ('prediction', 'tahmin'), ('probably', 'muhtemelen'), ('technology', 'teknoloji')]),
     U({'doğru bir \"will\" cümlesidir': ['I think robots will help us.', 'People will live on Mars.', 'She will be a doctor.', 'It will rain tomorrow.'],
        'yanlış bir cümledir': ['I think robots will helps us.', 'People will lives on Mars.', 'She wills be a doctor.', 'It will raining tomorrow.']}, "Hangisi {g}?")],
 8: [ing_tr([('hospital', 'hastane'), ('library', 'kütüphane'), ('post office', 'postane'), ('police station', 'karakol'), ('town hall', 'belediye binası'), ('fire station', 'itfaiye'), ('museum', 'müze'), ('bank', 'banka')]),
     E([('library', 'to borrow books'), ('hospital', 'to see a doctor'), ('post office', 'to send a letter'), ('bank', 'to get money'), ('museum', 'to see old objects'), ('stadium', 'to watch a match')],
       "Why do people go to the {k}?", "People go to the ___ {v}. (Boşluğa hangisi gelir?)")],
 9: [ing_tr([('pollution', 'kirlilik'), ('recycle', 'geri dönüştürmek'), ('waste', 'atık'), ('deforestation', 'ormansızlaşma'), ('global warming', 'küresel ısınma'), ('save energy', 'enerji tasarrufu yapmak'), ('reuse', 'yeniden kullanmak')]),
     E([('must', 'zorunluluk'), ("mustn't", 'yasak'), ("don't have to", 'gereklilik yok'), ('should', 'tavsiye')], "\"{k}\" hangi anlamı verir?")],
 10: [ing_tr([('planet', 'gezegen'), ('orbit', 'yörünge'), ('telescope', 'teleskop'), ('astronaut', 'astronot'), ('gravity', 'yer çekimi'), ('spacecraft', 'uzay aracı'), ('star', 'yıldız')]),
      E([('Mercury', 'the closest planet to the Sun'), ('Venus', 'the hottest planet'), ('Mars', 'the Red Planet'), ('Jupiter', 'the biggest planet'), ('Saturn', 'famous for its rings')], "Which is true about {k}?", "Which planet is {v}?"),
      ust_k],
},
8: {
 1: [ing_tr([('reliable', 'güvenilir'), ('supportive', 'destekleyici'), ('share', 'paylaşmak'), ('trust', 'güvenmek'), ('generous', 'cömert'), ('honest', 'dürüst'), ('get on well', 'iyi anlaşmak'), ('make friends', 'arkadaş edinmek')]),
     E([('Would you like to come to my party?', 'davet etme'), ("Sure, I'd love to.", 'daveti kabul etme'), ("Sorry, I can't. I have to study.", 'daveti reddetme'), ('Thanks for inviting me.', 'teşekkür etme')],
       "\"{k}\" cümlesinin işlevi hangisidir?")],
 2: [ing_tr([('hang out', 'takılmak, vakit geçirmek'), ('can\'t stand', 'dayanamamak'), ('be fond of', 'düşkün olmak'), ('prefer', 'tercih etmek'), ('hate', 'nefret etmek'), ('enjoy', 'zevk almak'), ('teenager', 'genç (ergen)')]),
     E([('always', 'her zaman'), ('usually', 'genellikle'), ('often', 'sık sık'), ('sometimes', 'bazen'), ('rarely', 'nadiren'), ('never', 'asla')], "\"{k}\" sıklık zarfının anlamı hangisidir?", "\"{v}\" anlamındaki sıklık zarfı hangisidir?")],
 3: [ing_tr([('boil', 'kaynatmak'), ('chop', 'doğramak'), ('stir', 'karıştırmak'), ('bake', 'fırında pişirmek'), ('pour', 'dökmek'), ('peel', 'soymak'), ('slice', 'dilimlemek'), ('fry', 'kızartmak')]),
     E([('first', 'ilk olarak'), ('then', 'sonra'), ('next', 'ardından'), ('finally', 'son olarak')], "\"{k}\" sıralama ifadesinin anlamı hangisidir?"),
     U({'edilgen (passive) bir cümledir': ['The eggs are boiled.', 'The onions are chopped.', 'The cake is baked for 30 minutes.', 'The milk is poured into a bowl.'],
        'etken (active) bir cümledir': ['I boil the eggs.', 'She chops the onions.', 'We bake the cake.', 'He pours the milk.']}, "Hangisi {g}?")],
 4: [ing_tr([('hold on', 'hatta kalmak, beklemek'), ('hang up', 'telefonu kapatmak'), ('call back', 'geri aramak'), ('leave a message', 'mesaj bırakmak'), ('speaking', 'benim, konuşuyorum'), ('wrong number', 'yanlış numara')]),
     E([("The phone is ringing. I'll answer it.", 'anlık karar (will)'), ("I'm going to visit my aunt tomorrow. I've bought the ticket.", 'önceden yapılmış plan (be going to)'),
        ('I think it will be sunny tomorrow.', 'düşünceye dayalı tahmin (will)'), ("Look at the clouds! It's going to rain.", 'kanıta dayalı tahmin (be going to)')],
       "\"{k}\" cümlesinde hangi kullanım vardır?")],
 5: [ing_tr([('download', 'indirmek'), ('upload', 'yüklemek'), ('password', 'şifre'), ('browse', 'göz atmak (internette)'), ('cyberbullying', 'siber zorbalık'), ('share', 'paylaşmak'), ('online', 'çevrim içi'), ('log in', 'oturum açmak')]),
     U({'internet güvenliğine uygundur': ['Use a strong password.', "Don't share your address online.", 'Tell an adult about cyberbullying.', 'Log out after using a public computer.'],
        'internet güvenliğine aykırıdır': ['Share your password with friends.', 'Post your home address online.', 'Open links from strangers.', 'Meet online strangers alone.']}, "Hangisi {g}?")],
 6: [ing_tr([('bungee jumping', 'bungee jumping (yüksekten iple atlama)'), ('rafting', 'rafting'), ('scuba diving', 'tüplü dalış'), ('paragliding', 'yamaç paraşütü'), ('thrilling', 'heyecan verici'), ('frightening', 'korkutucu'), ('safe', 'güvenli')]),
     kar_k, ust_k],
 7: [v3_k, v3_k, ing_tr([('sightseeing', 'gezip görme'), ('souvenir', 'hediyelik eşya'), ('accommodation', 'konaklama'), ('tourist attraction', 'turistik yer'), ('guide', 'rehber'), ('passport', 'pasaport'), ('luggage', 'bagaj')])],
 8: [ing_tr([('do the laundry', 'çamaşır yıkamak'), ('do the dishes', 'bulaşık yıkamak'), ('make the bed', 'yatağı toplamak'), ('take out the rubbish', 'çöpü çıkarmak'), ('dust', 'toz almak'), ('vacuum', 'elektrik süpürgesiyle temizlemek'), ('iron', 'ütülemek'), ('feed the pet', 'evcil hayvanı beslemek')]),
     E([('must', 'zorunluluk'), ("mustn't", 'yasak'), ("don't have to", 'gereklilik yok'), ('have to', 'dış zorunluluk, kural')], "\"{k}\" hangi anlamı verir?")],
 9: [ing_tr([('invention', 'icat'), ('discovery', 'keşif'), ('scientist', 'bilim insanı'), ('experiment', 'deney'), ('laboratory', 'laboratuvar'), ('research', 'araştırma')]),
     E([('Alexander Graham Bell', 'the telephone'), ('Thomas Edison', 'the light bulb'), ('Alexander Fleming', 'penicillin'), ('The Wright brothers', 'the aeroplane'), ('Aziz Sancar', 'DNA repair research')],
       "Which one is related to {k}?", "Who is famous for {v}?"),
     v2_k],
 10: [ing_tr([('earthquake', 'deprem'), ('flood', 'sel'), ('drought', 'kuraklık'), ('landslide', 'heyelan'), ('hurricane', 'kasırga'), ('avalanche', 'çığ'), ('wildfire', 'orman yangını'), ('tsunami', 'tsunami (dev dalga)')]),
      E([('because', 'sebep bildirir'), ('so', 'sonuç bildirir'), ('if', 'koşul bildirir'), ('but', 'karşıtlık bildirir')], "\"{k}\" bağlacı ne bildirir?")],
}}
YENI.update({('ing', g): b for g, b in ING.items()})

# ======================================================================== EK: soru sayısı az kalan üniteler
# Var olan havuzlara (yaz_ozgun_bilgi.py içindeki DIN, ing) ve yukarıdaki tablolara eklenir.
EKLE = {
 ('din', 6): {
  2: [U({'orucu bozar': ['Bilerek yemek yemek', 'Bilerek su içmek', 'Bilerek ilaç yutmak'], 'orucu bozmaz': ['Unutarak yemek', 'Diş fırçalamak (su yutmadan)', 'Kan vermek', 'Yıkanmak']},
        "Hangisi {g}?"),
      E([('Kadir Gecesi', "Kur'an'ın indirilmeye başlandığı, bin aydan hayırlı gece"), ('Fitre', 'Ramazan Bayramı\'ndan önce ihtiyaç sahiplerine verilen sadaka'), ('Mukabele', 'Ramazan\'da Kur\'an\'ı baştan sona takip ederek okuma'),
         ('Teravih', 'Ramazan gecelerinde yatsıdan sonra kılınan namaz'), ('Bayram namazı', 'Bayram sabahı cemaatle kılınan namaz'), ('Kaza orucu', 'Tutulamayan oruç yerine sonradan tutulan oruç')],
        "{k} nedir?", "\"{v}\" hangi kavramdır?")],
  3: [E([('Selam vermek', 'Karşılaşınca önce davranıp "Selamün aleyküm" demek'), ('Yemeğe başlarken', 'Besmele çekmek'), ('Yemek bitince', 'Elhamdülillah diyerek şükretmek'),
         ('Konuşma adabı', 'Karşıdakinin sözünü kesmeden, yumuşak bir dille konuşmak'), ('Misafir ağırlamak', 'Gelen konuğa ikramda bulunup güler yüz göstermek'), ('Vatan sevgisi', 'Yaşadığımız toprakları korumak ve onun için çalışmak')],
        "{k} ile ilgili doğru davranış hangisidir?", "\"{v}\" hangi adapla ilgilidir?"),
      U({'güzel ahlaka uygundur': ['Sözünde durmak', 'Yardıma ihtiyacı olana destek olmak', 'Büyüklere saygı göstermek', 'Hayvanlara merhametli davranmak', 'Yalan söylememek'],
         'güzel ahlaka aykırıdır': ['Söz verip tutmamak', 'Başkasıyla alay etmek', 'Gıybet etmek', 'İsraf etmek', 'Kul hakkı yemek']}, "Hangisi {g}?")],
 },
 ('din', 8): {
  1: [E([('Fiziksel yasa', 'Suyun 100 °C\'de kaynaması'), ('Biyolojik yasa', 'Canlıların doğup büyüyüp ölmesi'), ('Toplumsal yasa', 'Adaletin olmadığı toplumların zamanla çökmesi'),
         ('Kimyasal yasa', 'Demirin nemli havada paslanması'), ('Astronomik yasa', 'Dünya\'nın Güneş etrafında düzenli dolanması')], "Hangisi {k} örneğidir?", "\"{v}\" hangi tür yasaya örnektir?"),
      U({'insanın iradesine bağlıdır': ['Ders çalışmak', 'Doğru söylemek', 'Arkadaş seçmek', 'Meslek seçmek', 'Sağlıklı beslenmek'],
         'insanın iradesi dışındadır': ['Doğduğu yer', 'Anne ve babası', 'Göz rengi', 'Doğduğu yıl', 'Boyunun uzunluğu']}, "Hangisi {g}?")],
  3: [E([('Hz. Yusuf', 'Kuyuya atıldı, sonra Mısır\'da yönetici oldu'), ('Asr suresi', 'Zamana yemin ederek iman edip iyi işler yapanların kurtulacağını bildirir'),
         ('Dinin korunmasını istediği beş temel değer', 'Can, akıl, nesil, mal ve din'), ('Yardımlaşma', 'İhtiyaç sahiplerine destek olarak toplumsal dayanışmayı güçlendirmek'),
         ('Hoşgörü', 'Farklı düşüncelere saygı gösterip anlayışla karşılamak')], "{k} için hangisi doğrudur?", "\"{v}\" hangisiyle ilgilidir?"),
      U({'malın korunmasıyla ilgilidir': ['Hırsızlığın yasaklanması', 'Kul hakkı yememek', 'İsraf etmemek'], 'aklın korunmasıyla ilgilidir': ['Alkolün yasaklanması', 'Uyuşturucunun yasaklanması', 'İlim öğrenmenin teşvik edilmesi'],
         'canın korunmasıyla ilgilidir': ['Adam öldürmenin yasaklanması', 'Sağlığa zarar vermemek', 'İntiharın yasaklanması']}, "Hangisi {g}?")],
 },
 ('ing', 5): {
  5: [ing_tr([('bakery', 'fırın'), ('pharmacy', 'eczane'), ('butcher', 'kasap'), ('hospital', 'hastane'), ('bank', 'banka'), ('cinema', 'sinema'), ('restaurant', 'restoran'), ('park', 'park')]),
      ing_tr([('kitchen', 'mutfak'), ('bedroom', 'yatak odası'), ('bathroom', 'banyo'), ('living room', 'oturma odası'), ('sofa', 'kanepe'), ('wardrobe', 'gardırop'), ('fridge', 'buzdolabı'), ('armchair', 'koltuk')]),
      E([('next to', 'yanında'), ('opposite', 'karşısında'), ('between', 'arasında'), ('behind', 'arkasında'), ('in front of', 'önünde'), ('near', 'yakınında')], "\"{k}\" ifadesinin Türkçe karşılığı hangisidir?", "\"{v}\" ifadesinin İngilizce karşılığı hangisidir?")],
 },
 ('ing', 7): {
  9: [E([('Air pollution', 'factories and cars'), ('Water pollution', 'chemicals and waste in rivers'), ('Deforestation', 'cutting down too many trees'), ('Global warming', 'greenhouse gases'), ('Soil pollution', 'pesticides and rubbish in the soil')],
        "What causes {k}?", "Which problem is caused by {v}?"),
      U({'çevreyi korumaya yönelik bir cümledir': ['We should recycle paper.', 'We must save water.', 'We should plant trees.', 'We should use public transport.'],
         'çevreye zarar veren bir cümledir': ['People throw rubbish into the sea.', 'Factories pollute the rivers.', 'People cut down forests.', 'We leave the lights on all day.']}, "Hangisi {g}?")],
 },
 ('ing', 8): {
  4: [E([("Can I speak to Ali, please?", 'birisiyle konuşmak istemek'), ("Who's calling, please?", 'arayanın kim olduğunu sormak'), ("Can I take a message?", 'mesaj almayı teklif etmek'),
         ("I'll call you back later.", 'sonra geri arayacağını söylemek'), ("Sorry, you have the wrong number.", 'yanlış numara olduğunu söylemek'), ("Hold on a moment, please.", 'beklemesini istemek')],
        "\"{k}\" cümlesinin işlevi hangisidir?"),
      U({'anlık bir karardır (will)': ["I'm thirsty. I'll get some water.", "It's cold. I'll close the window.", "The phone is ringing. I'll answer it."],
         'önceden yapılmış bir plandır (be going to)': ["I'm going to visit my grandma next week.", "We're going to have a party on Saturday.", "She's going to study medicine."]}, "Hangisi {g}?")],
 },
 ('tr', 5): {
  6: [E([('Bilgilendirici metin', 'Okura bir konuda bilgi vermek amacıyla yazılır'), ('Grafik', 'Sayısal bilgileri çizgi ya da sütunlarla gösterir'), ('Tablo', 'Bilgileri satır ve sütunlarda düzenler'),
         ('Tartışma', 'Bir düşünceyi gerekçelerle savunma'), ('Görsel okuma', 'Resim ve şekillerdeki bilgiyi yorumlama')], "{k} nedir?", "\"{v}\" hangisidir?"),
      U({'bilgi verir': ['Düzenli uyku büyümeye yardımcı olur.', 'Günde en az beş porsiyon meyve ve sebze yenmelidir.', 'Su, vücudun büyük bölümünü oluşturur.'],
         'kişisel görüş bildirir': ['Bence en lezzetli meyve çilektir.', 'Yüzmek en eğlenceli spordur.', 'Sabah sporu insanı çok mutlu eder.']}, "Hangi cümle {g}?")],
 },
 ('tr', 6): {
  6: [U({'biyografiden alınmıştır': ['Atatürk 1881 yılında Selanik\'te doğdu.', 'Mimar Sinan pek çok eser yaptı; en ünlüsü Selimiye\'dir.', 'Yazar, çocukluğunu Kayseri\'de geçirdi.'],
         'otobiyografiden alınmıştır': ['Ben 1950 yılında küçük bir köyde doğdum.', 'İlk kitabımı yazdığımda yirmi yaşındaydım.', 'Çocukluğumu dedemin bahçesinde geçirdim.']}, "Hangi cümle {g}?"),
      E([('Dr.', 'doktor'), ('vb.', 've benzeri'), ('TBMM', 'Türkiye Büyük Millet Meclisi'), ('km', 'kilometre'), ('Prof.', 'profesör'), ('sf.', 'sayfa')], "\"{k}\" kısaltması neyin kısaltmasıdır?", "\"{v}\" sözcüğünün kısaltması hangisidir?")],
 },
 ('tr', 7): {
  6: [E([('Yaklaşık beş dakika kadar bekledik.', 'gereksiz sözcük kullanımı'), ('Kesinlikle belki gelirim.', 'anlamca çelişen sözcükler'), ('Ağabeyim ve ben sinemaya gitti.', 'özne-yüklem uyumsuzluğu'),
         ('Sınava çok iyi çalıştığı için başarısız oldu.', 'mantık hatası'), ('Bana ve kardeşime çok seviyor.', 'yanlış ek kullanımı (tümleç eksikliği)')], "\"{k}\" cümlesindeki bozukluğun nedeni hangisidir?")],
 },
 ('tr', 8): {
  4: [E([('Kapı açıldı.', 'edilgen çatı'), ('Ali kapıyı açtı.', 'etken çatı'), ('Çocuklar bahçede koştu.', 'etken çatı'), ('Yemekler pişirildi.', 'edilgen çatı'), ('Mektup yazıldı.', 'edilgen çatı'),
         ('Annem çiçekleri suladı.', 'etken çatı')], "\"{k}\" cümlesi özne-yüklem ilişkisine göre hangi çatıdadır?"),
      E([('dönüşlü', 'Kendi kendine yapılan iş (yıkandı, giyindi)'), ('işteş', 'Birlikte ya da karşılıklı yapılan iş (selamlaştı, güreşti)'), ('ettirgen', 'Başkasına yaptırılan iş (yazdırdı, okuttu)'),
         ('oldurgan', 'Geçişsiz fiili geçişli yapan (güldürdü, uyuttu)')], "\"{k}\" fiil türü için hangisi doğrudur?", "\"{v}\" hangi fiil türüdür?"),
      U({'millî kültürümüzün bir unsurudur': ['Bayramlarda büyükleri ziyaret etmek', 'Kına gecesi', 'Halk oyunları', 'Nasreddin Hoca fıkraları', 'Hıdırellez'],
         'millî kültürümüzle ilgili değildir': ['Cadılar Bayramı', 'Şükran Günü hindisi', 'Sevgililer Günü kartı', 'Noel ağacı']}, "Hangisi {g}?")],
  5: [U({'basit cümledir': ['Ali kitabı okudu.', 'Yarın Ankara\'ya gideceğiz.', 'Bahçedeki çiçekler açtı.'], 'birleşik cümledir': ['Okula gelince seni aradım.', 'Ödevini bitirip dışarı çıktı.', 'Yağmur yağınca maç ertelendi.'],
         'sıralı cümledir': ['Eve geldi, yemeğini yedi.', 'Kitabı aldım, okumaya başladım.', 'Hava ısındı; kar eridi.']}, "Hangisi yapısına göre {g}?"),
      E([('Sütun grafik', 'Miktarları dikey ya da yatay çubuklarla karşılaştırır'), ('Çizgi grafik', 'Bir değerin zamana göre değişimini gösterir'), ('Daire grafik', 'Bütünün parçalarını yüzde olarak gösterir'),
         ('Tablo', 'Bilgileri satır ve sütunlarla düzenler'), ('Şema', 'Kavramlar arasındaki ilişkiyi şekillerle gösterir')], "{k} ne işe yarar?", "\"{v}\" hangisidir?")],
 },
 ('sos', 5): {
  4: [U({'çocuk hakkıdır': ['Eğitim almak', 'Oyun oynamak', 'Sağlık hizmeti almak', 'Bir isim ve vatandaşlık sahibi olmak'], 'çocuğun sorumluluğudur': ['Okul kurallarına uymak', 'Ödevlerini zamanında yapmak', 'Arkadaşlarına saygı göstermek', 'Okul eşyalarını korumak']},
        "Hangisi bir {g}?"),
      E([('Muhtar', 'Mahalle ya da köyün yönetiminden sorumlu seçilmiş kişi'), ('Belediye', 'Şehrin temizlik, su ve yol gibi hizmetlerini yürütür'), ('Valilik', 'İlde devleti temsil eden kurum'), ('Kaymakamlık', 'İlçede devleti temsil eden kurum')],
        "{k} nedir?", "\"{v}\" hangisidir?")],
 },
 ('sos', 7): {
  1: [E([('Çanakkale Savaşı', 'Milletin birlik içinde vatanını savunmasının sembolü'), ('Kıbrıs meselesi', 'Kıbrıs Türklerinin haklarının korunması'), ('15 Temmuz', 'Darbe girişimine karşı milletin demokrasiye sahip çıkması'),
         ('Terörle mücadele', 'Ülkenin bölünmez bütünlüğünü koruma'), ('Afetlerde dayanışma', 'Depremzedelere yardım için kampanyalar düzenlenmesi')], "{k} için hangisi doğrudur?", "\"{v}\" hangisiyle ilgilidir?"),
      U({'fırsat eşitliğine örnektir': ['Engelli öğrenciler için rampa yapılması', 'Köy okullarına kütüphane kurulması', 'Başarılı öğrencilere burs verilmesi', 'Taşımalı eğitim'],
         'fırsat eşitliğine aykırıdır': ['İşe alımda torpil yapılması', 'Kız çocuklarının okula gönderilmemesi', 'Bir öğrenciye adı yüzünden not verilmesi']}, "Hangisi {g}?")],
  2: [U({'küreselleşmenin olumlu etkisidir': ['Bilgiye hızlı ulaşım', 'Uluslararası ticaretin artması', 'Kültürlerin birbirini tanıması', 'Bilimsel iş birliği'],
         'küreselleşmenin olumsuz etkisidir': ['Yerel kültürlerin zayıflaması', 'Çevre kirliliğinin yayılması', 'Salgın hastalıkların hızla yayılması', 'Gelir farklarının artması']}, "Hangisi {g}?"),
      E([('Türkiye\'nin jeopolitik konumu', 'Asya ile Avrupa arasında köprü olması'), ('İstanbul ve Çanakkale boğazları', 'Karadeniz ile Akdeniz arasındaki deniz yolu'), ('Bakü-Tiflis-Ceyhan', 'Petrol boru hattı'),
         ('TANAP', 'Doğal gaz boru hattı'), ('Kızılay ve AFAD', 'Dünyadaki afetlere insani yardım ulaştıran kurumlar')], "{k} için hangisi doğrudur?", "\"{v}\" hangisidir?")],
  4: [E([('Kanun-ı Esasi', '1876\'da ilan edilen ilk Osmanlı anayasası'), ('Tanzimat Fermanı', '1839\'da ilan edilen, can ve mal güvenliğini güvenceye alan ferman'), ('Islahat Fermanı', '1856\'da gayrimüslimlere yeni haklar tanıyan ferman'),
         ('Sened-i İttifak', '1808\'de padişahın ayanlarla yaptığı anlaşma'), ('Teşkilat-ı Esasiye', '1921\'de kabul edilen ilk Türkiye anayasası')], "{k} nedir?", "\"{v}\" hangisidir?"),
      U({'demokrasinin bir ilkesidir': ['Hukukun üstünlüğü', 'Çoğulculuk', 'Seçimlerin serbest yapılması', 'Eşitlik', 'Basın özgürlüğü'], 'demokrasiye aykırıdır': ['Sansür', 'Tek kişinin keyfî yönetimi', 'Oy satın alma', 'Ayrımcılık', 'Darbe']},
        "Hangisi {g}?")],
  5: [U({'üretim faaliyetidir': ['Fabrikada kumaş dokumak', 'Tarlada buğday yetiştirmek', 'Fırında ekmek pişirmek'], 'dağıtım faaliyetidir': ['Kamyonla meyve taşımak', 'Kargo ile paket göndermek', 'Malları markete ulaştırmak'],
         'tüketim faaliyetidir': ['Marketten süt almak', 'Ekmek yemek', 'Elektrik kullanmak']}, "Hangisi bir {g}?"),
      E([('Karabük Demir Çelik Fabrikası', 'ağır sanayi'), ('Nazilli Basma Fabrikası', 'dokuma sanayisi'), ('Uşak Şeker Fabrikası', 'şeker sanayisi'), ('Gemlik Suni İpek Fabrikası', 'ipek dokuma'), ('Kayseri Bez Fabrikası', 'pamuklu dokuma')],
        "Cumhuriyetin ilk yıllarında kurulan {k} hangi sanayi koluna aittir?", "Hangisi {v} alanında kurulmuş bir fabrikadır?")],
 },
}
for anah, b in EKLE.items():
    if anah in YENI:
        for u, ks in b.items(): YENI[anah].setdefault(u, []).extend(ks)

# Yeni nesil tablo/grafik/deney yorum soruları
exec(open(f'{kok}/tools/ozgun_yorum.py', encoding='utf-8').read())
