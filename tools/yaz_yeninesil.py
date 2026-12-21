"""Özgün yeni nesil soru setleri (LGS ve İOKBS tarzı): tablo, grafik, paragraf ve akıl yürütme.
Her soru bu uygulama için yazıldı; MEB kitapçıklarından soru alınmadı.
Doğru seçenek yazarken ilk sıradadır; seçenekler sabit tohumla karıştırılır.
Çıktı: data/yeninesil.json"""
import json, os, random, hashlib
from yaz_g8_ing_ortak import tablo
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def bars(baslik, etiket, deger, birim=''):
    """Basit sütun grafiği (SVG). deger içinde None, '?' olarak çizilir."""
    W, H, sol, alt = 320, 190, 34, 30
    mx = max(v for v in deger if v is not None)
    ust = (mx // 5 + 1) * 5
    bw = (W - sol - 10) / len(deger)
    g = [f"<svg viewBox='0 0 {W} {H}' width='{W}' role='img' aria-label='{baslik}'>"]
    for t in range(0, ust + 1, max(1, ust // 5)):
        y = H - alt - (H - alt - 14) * t / ust
        g.append(f"<line x1='{sol}' y1='{y:.1f}' x2='{W - 6}' y2='{y:.1f}' stroke='currentColor' stroke-opacity='.15'/>"
                 f"<text x='{sol - 4}' y='{y + 4:.1f}' font-size='10' text-anchor='end' fill='currentColor'>{t}</text>")
    for i, (e, v) in enumerate(zip(etiket, deger)):
        x = sol + i * bw + bw * .2
        if v is None:
            g.append(f"<text x='{x + bw * .3:.1f}' y='{H - alt - 8}' font-size='16' text-anchor='middle' fill='currentColor'>?</text>")
        else:
            h = (H - alt - 14) * v / ust
            g.append(f"<rect x='{x:.1f}' y='{H - alt - h:.1f}' width='{bw * .6:.1f}' height='{h:.1f}' fill='var(--c)' rx='2'/>")
            g.append(f"<text x='{x + bw * .3:.1f}' y='{H - alt - h - 4:.1f}' font-size='11' font-weight='700' text-anchor='middle' fill='currentColor'>{v}</text>")
        g.append(f"<text x='{x + bw * .3:.1f}' y='{H - alt + 14}' font-size='10' text-anchor='middle' fill='currentColor'>{e}</text>")
    g.append(f"<line x1='{sol}' y1='{H - alt}' x2='{W - 6}' y2='{H - alt}' stroke='currentColor'/>")
    if birim: g.append(f"<text x='{sol + 8}' y='10' font-size='10' fill='currentColor'>{birim}</text>")
    g.append('</svg>')
    return f"<div class='fig'><b>{baslik}</b>{''.join(g)}</div>"

def q(s, dogru, yanlis, c):
    return {'s': s, 'o': [dogru] + yanlis, 'c': c}

SET = []
def setle(sinav, sinif, ders, sorular):
    SET.append({'sinav': sinav, 'sinif': sinif, 'ders': ders, 'qs': sorular})

# ---------------------------------------------------------------- LGS 8. sınıf
setle('lgs', '8', 'mat', [
    q("Bir fırıncı 84 simit ve 60 poğaçayı paketleyecektir. Her pakette yalnızca bir çeşit ürün ve bütün paketlerde eşit sayıda ürün olacak, hiç ürün artmayacaktır.<br>Buna göre fırıncı <b>en az</b> kaç paket kullanır?",
      "12", ["10", "14", "24"],
      "En az paket için paketteki ürün sayısı en büyük olmalı: EBOB(84, 60) = 12. Simit paketi 84 ÷ 12 = 7, poğaça paketi 60 ÷ 12 = 5; toplam 7 + 5 = 12 paket."),
    q("Bir veri merkezindeki iki sunucunun depolama kapasiteleri tabloda verilmiştir." + tablo(['Sunucu', 'Kapasite (GB)'], ['A', '3,2 · 10<sup>5</sup>'], ['B', '4,8 · 10<sup>4</sup>']) + "İki sunucunun toplam kapasitesinin bilimsel gösterimi hangisidir?",
      "3,68 · 10<sup>5</sup>", ["8 · 10<sup>9</sup>", "3,68 · 10<sup>4</sup>", "8 · 10<sup>5</sup>"],
      "3,2 · 10⁵ = 320 000 ve 4,8 · 10⁴ = 48 000. Toplam 368 000 = 3,68 · 10⁵. Üsler farklı olduğu için katsayılar doğrudan toplanamaz."),
    q("Alanı 180 m² olan kare şeklindeki bir bahçenin çevresi 3 sıra tel ile çevrilecektir.<br>Kullanılacak telin uzunluğu kaç metredir?",
      "72√5", ["24√5", "36√5", "72√3"],
      "Kenar = √180 = √(36 · 5) = 6√5 m. Çevre = 4 · 6√5 = 24√5 m. Üç sıra: 3 · 24√5 = 72√5 m."),
    q(bars('8. sınıfların bir ayda okuduğu kitap sayısı', ['8-A', '8-B', '8-C', '8-D'], [24, 36, 18, 42]) + "Bu veriler daire grafiğinde gösterilirse 8-C şubesine ait daire diliminin merkez açısı kaç derece olur?",
      "54", ["45", "60", "72"],
      "Toplam kitap 24 + 36 + 18 + 42 = 120. 8-C'nin payı 18/120. Merkez açı = 18/120 · 360° = 54°."),
    q("Bir torbada 4 kırmızı, 6 mavi ve bir miktar yeşil bilye vardır. Torbadan rastgele çekilen bir bilyenin mavi olma olasılığı 3/10'dur.<br>Torbada kaç yeşil bilye vardır?",
      "10", ["6", "8", "20"],
      "Toplam bilye 10 + x olsun. 6 / (10 + x) = 3/10 ⇒ 10 + x = 20 ⇒ x = 10."),
    q("Bir kenarı (x + 5) cm olan kare şeklindeki bir kartondan, bir kenarı x cm olan kare kesilip çıkarılıyor.<br>Kalan parçanın alanını gösteren cebirsel ifade hangisidir?",
      "10x + 25", ["25", "5x + 25", "10x + 5"],
      "(x + 5)² − x² = x² + 10x + 25 − x² = 10x + 25. Tam kare özdeşliği kullanıldı."),
    q("A taksi firması açılış için 30 TL ve her kilometre için 12 TL; B firması açılış ücreti almadan her kilometre için 15 TL istemektedir.<br>Kaç kilometreden <b>uzun</b> yolculuklarda B firması daha pahalıdır?",
      "10", ["8", "12", "15"],
      "A: 12x + 30, B: 15x. B daha pahalı ise 15x > 12x + 30 ⇒ 3x > 30 ⇒ x > 10. 10 km'de iki firma da 150 TL ister."),
    q("Taşıma sınırı 640 kg olan bir yük asansörüne 75 kg'lık bir görevli biniyor. Görevli yanına her biri 20 kg olan kolilerden alacaktır.<br>Görevli asansöre <b>en fazla</b> kaç koli alabilir?",
      "28", ["27", "29", "32"],
      "75 + 20n ≤ 640 ⇒ 20n ≤ 565 ⇒ n ≤ 28,25. Koli sayısı doğal sayı olduğundan en fazla 28."),
    q("10 m uzunluğundaki bir merdiven, ayağı duvardan 6 m uzakta olacak biçimde dik bir duvara dayanmıştır. Merdivenin ayağı duvardan 2 m daha uzaklaştırılıyor.<br>Merdivenin üst ucu kaç metre aşağı kayar?",
      "2", ["1", "3", "4"],
      "Önce: √(10² − 6²) = 8 m yükseklik. Sonra ayak 8 m uzakta: √(10² − 8²) = 6 m. Kayma 8 − 6 = 2 m (Pisagor bağıntısı)."),
    q("Aynı anda, boyu 1,6 m olan bir öğrencinin gölgesi 2 m, okul bahçesindeki bayrak direğinin gölgesi 15 m ölçülüyor.<br>Bayrak direğinin boyu kaç metredir?",
      "12", ["10", "13,6", "18,75"],
      "Güneş ışınları paralel geldiği için oluşan üçgenler benzerdir: 1,6 / 2 = h / 15 ⇒ h = 12 m."),
    q("Koordinat düzleminde A(2, −3) noktası önce x eksenine göre yansıtılıyor, sonra 4 birim sola öteleniyor.<br>Noktanın son konumu hangisidir?",
      "(−2, 3)", ["(6, 3)", "(−2, −3)", "(2, −1)"],
      "x eksenine göre yansımada y'nin işareti değişir: (2, 3). 4 birim sola ötelemede x 4 azalır: (−2, 3)."),
    q("Taban yarıçapı 10 cm, yüksekliği 30 cm olan silindir şeklindeki dolu bir kovadaki suyun tamamı, taban ayrıtları 20 cm ve 25 cm olan boş bir dikdörtgenler prizması akvaryuma boşaltılıyor.<br>Akvaryumdaki suyun yüksekliği kaç cm olur? (π = 3 alınız.)",
      "18", ["12", "15", "20"],
      "Kova hacmi = π r² h = 3 · 100 · 30 = 9000 cm³. Akvaryum tabanı 20 · 25 = 500 cm². Yükseklik = 9000 ÷ 500 = 18 cm."),
])
setle('lgs', '8', 'fen', [
    q("Ağırlığı 60 N olan bir tuğla kuma üç farklı yüzeyi üzerine konuyor." + tablo(['Durum', 'Kuma değen yüzey alanı'], ['I', '0,02 m²'], ['II', '0,04 m²'], ['III', '0,06 m²']) + "Tuğlanın kuma en çok battığı durum ve bu durumdaki basınç hangisidir?",
      "I – 3000 Pa", ["III – 1000 Pa", "II – 1500 Pa", "I – 1200 Pa"],
      "Basınç = Kuvvet ÷ Yüzey alanı. I: 60 ÷ 0,02 = 3000 Pa, II: 1500 Pa, III: 1000 Pa. Alan en küçükken basınç en büyüktür, tuğla en çok batar."),
    q("Özdeş K, L ve M kaplarına aynı sıvıdan sırasıyla 20 cm, 40 cm ve 30 cm yüksekliğinde konuyor.<br>Sıvıların kap tabanına yaptığı basınçlar arasındaki ilişki hangisidir?",
      "L > M > K", ["K > M > L", "K = L = M", "M > L > K"],
      "Sıvı basıncı aynı sıvı için derinlikle doğru orantılıdır. En derin sıvı L'de (40 cm), sonra M (30 cm), en az K (20 cm)."),
    q("Destek noktası arada olan bir kaldıraçta 300 N'luk yük, destek noktasından 0,5 m uzağa konuyor. Kuvvet, destek noktasından 1,5 m uzaktan uygulanıyor.<br>Yükü dengelemek için gereken kuvvet kaç N'dur?",
      "100", ["150", "300", "900"],
      "Yük × yük kolu = Kuvvet × kuvvet kolu: 300 · 0,5 = F · 1,5 ⇒ F = 100 N. Kuvvet kolu uzun olduğu için kuvvetten kazanç vardır."),
    q("Bir sabit ve bir hareketli makaradan oluşan bir sistemle 400 N'luk yük kaldırılıyor. Makara ağırlıkları ve sürtünmeler önemsizdir. İp 2 m çekiliyor.<br>Uygulanan kuvvet ve yükün yükselme miktarı hangisidir?",
      "200 N – 1 m", ["400 N – 2 m", "200 N – 2 m", "100 N – 0,5 m"],
      "Hareketli makara kuvvetten 2 kat kazanç sağlar: 400 ÷ 2 = 200 N. Kuvvetten kazanç, yoldan kayıptır: ip 2 m çekilince yük 1 m yükselir. Sabit makara yalnızca yön değiştirir."),
    q("Bezelyede düz tohum geni (D), buruşuk tohum genine (d) baskındır. Genotipi Dd olan iki bezelye çaprazlanıyor ve 80 tohum elde ediliyor.<br>Bu tohumlardan kaçının buruşuk olması beklenir?",
      "20", ["0", "40", "60"],
      "Dd × Dd çaprazlamasında DD, Dd, Dd, dd oluşur. Buruşuk (dd) olma olasılığı 1/4. 80 · 1/4 = 20 tohum."),
    q("Ankara'da bazı tarihlerde ölçülen yaklaşık gündüz süreleri tabloda verilmiştir." + tablo(['Tarih', 'Gündüz süresi'], ['21 Mart', '12 saat'], ['21 Haziran', '15 saat'], ['23 Eylül', '12 saat'], ['21 Aralık', '9 saat']) + "Buna göre hangisi doğrudur?",
      "21 Haziran'da Güneş ışınları Kuzey Yarım Küre'ye daha dik açıyla gelir.",
      ["21 Haziran'da Dünya Güneş'e en yakın konumda olduğu için gündüz uzundur.", "21 Aralık'ta Güney Yarım Küre'de kış mevsimi başlar.", "21 Mart'ta Kuzey Yarım Küre'de gündüz geceden uzundur."],
      "Mevsimler Dünya'nın eksen eğikliğinden kaynaklanır, Güneş'e uzaklıktan değil. 21 Haziran'da ışınlar Kuzey Yarım Küre'ye en dik gelir; 21 Aralık'ta Güney Yarım Küre'de yaz başlar; 21 Mart'ta gece ve gündüz eşittir."),
    q("Bazı maddelerin pH değerleri tabloda verilmiştir." + tablo(['Madde', 'pH'], ['Limon suyu', '2'], ['Saf su', '7'], ['Sabunlu su', '10'], ['Çamaşır suyu', '12']) + "Buna göre hangisi <b>yanlıştır</b>?",
      "Sabunlu su mavi turnusol kâğıdını kırmızıya çevirir.",
      ["Limon suyu asidik özellik gösterir.", "Saf su nötrdür.", "Çamaşır suyunun bazlık kuvveti sabunlu sudan fazladır."],
      "pH > 7 olan sabunlu su bazdır; bazlar kırmızı turnusolü maviye çevirir. Asitler mavi turnusolü kırmızıya çevirir. pH 7'den uzaklaştıkça bazlık kuvveti artar."),
    q("Nötr bir elektroskobun topuzuna (+) yüklü bir çubuk dokundurulmadan yaklaştırılıyor.<br>Bu durumda ne gözlenir?",
      "Topuz (−), yapraklar (+) yüklenir ve yapraklar açılır.",
      ["Topuz (+), yapraklar (−) yüklenir ve yapraklar kapanır.", "Elektroskop (+) yükle yüklenir ve yapraklar kapanır.", "Hiçbir yük hareketi olmaz, yapraklar kapalı kalır."],
      "(+) çubuk elektronları (−) topuza çeker; yapraklarda elektron azalır ve yapraklar (+) yüklenir. Aynı cins yüklü yapraklar birbirini iter, açılır. Dokunma olmadığı için elektroskobun toplam yükü sıfırdır (etki ile elektriklenme)."),
    q("Bir evde bir günde kullanılan bazı elektrikli araçların güçleri ve kullanım süreleri tabloda verilmiştir." + tablo(['Araç', 'Güç', 'Süre'], ['Ütü', '2000 W', '0,5 saat'], ['Buzdolabı', '150 W', '24 saat'], ['Televizyon', '100 W', '5 saat'], ['Çamaşır makinesi', '1500 W', '2 saat']) + "Bu günde en çok elektrik enerjisi tüketen araç hangisidir?",
      "Buzdolabı", ["Ütü", "Televizyon", "Çamaşır makinesi"],
      "Enerji = Güç × Süre. Ütü 1 kWh, buzdolabı 0,15 · 24 = 3,6 kWh, televizyon 0,5 kWh, çamaşır makinesi 3 kWh. Gücü küçük olsa da uzun süre çalışan buzdolabı en çok enerjiyi tüketir."),
    q("Kapalı bir kapta 12 g magnezyum ile 8 g oksijen artansız tepkimeye girerek magnezyum oksit oluşturuyor.<br>Oluşan magnezyum oksidin kütlesi kaç gramdır?",
      "20", ["4", "12", "96"],
      "Kimyasal tepkimelerde kütle korunur: tepkimeye giren maddelerin toplam kütlesi ürünlerin kütlesine eşittir. 12 + 8 = 20 g."),
])
setle('lgs', '8', 'tr', [
    q("Bir ağacın gölgesinde dinlenen kişi, o ağacı yıllar önce dikenin adını çoğu zaman bilmez. Bugün kullandığımız pek çok imkân da bizden önce yaşamış insanların emeğinin ürünüdür. Bu yüzden biz de yalnızca bugünü değil, bizden sonra geleceklerin yarınını da düşünerek hareket etmeliyiz.<br>Bu metnin ana düşüncesi hangisidir?",
      "İnsan, gelecek kuşakların yararını da gözeterek davranmalıdır.",
      ["Ağaç dikmek doğanın korunması için önemlidir.", "Geçmişte yaşayan insanların adları zamanla unutulur.", "Sıcak günlerde ağaç gölgesi insanı rahatlatır."],
      "Metin ağaç örneğinden yola çıkarak sonuç cümlesinde asıl düşünceyi verir: bizden sonra gelecekleri de düşünmeliyiz. Diğer seçenekler metindeki ayrıntılardır ya da metinde yoktur."),
    q("Aşağıdaki cümlelerin hangisinde fiilimsi <b>yoktur</b>?",
      "Yarınki gezi için bütün hazırlıklar tamamlandı.",
      ["Koşarak gelen çocuk nefes nefese kalmıştı.", "Okumayı çok seven kardeşim kütüphaneden ayrılmıyor.", "Sabah erkenden kalkıp bahçeyi suladık."],
      "'Koşarak, gelen', 'okumayı, seven', 'kalkıp' fiilimsidir. 'Hazırlık' sözcüğü fiilden türemiş kalıcı bir isimdir, fiilimsi değildir."),
    q("Bir okul kütüphanesinde bir haftada ödünç verilen kitaplar tabloda gösterilmiştir." + tablo(['Tür', 'Kitap sayısı'], ['Roman', '42'], ['Hikâye', '30'], ['Bilim', '18'], ['Şiir', '10']) + "Bu tabloya göre aşağıdakilerden hangisine <b>ulaşılamaz</b>?",
      "Ödünç verilen kitapların yarısından fazlası romandır.",
      ["En çok roman türünde kitap ödünç verilmiştir.", "Bilim ve şiir kitaplarının toplamı hikâye kitaplarından azdır.", "En az ödünç verilen tür şiirdir."],
      "Toplam 100 kitabın 42'si romandır; bu yarıdan (50) azdır. Bilim + şiir = 28 < 30 olduğu için B doğrudur; diğerleri de tabloyla uyumludur."),
    q("Aşağıdaki cümlelerin hangisinde kişileştirme sanatı vardır?",
      "Rüzgâr, pencerenin camını hırçınca tıklatıyordu.",
      ["Deniz bugün ayna gibi dümdüzdü.", "Bahçedeki güller kırmızı ve sarıydı.", "Kar, sabaha kadar aralıksız yağdı."],
      "'Hırçınca tıklatmak' insana özgü bir davranıştır ve rüzgâra yüklenmiştir: kişileştirme. 'Ayna gibi' ise benzetmedir."),
    q("<i>Öğretmenimiz, sınav sonuçlarını dün akşam velilere duyurdu.</i><br>Bu cümlenin öğeleri sırasıyla hangisinde doğru verilmiştir?",
      "Özne – belirtili nesne – zarf tümleci – dolaylı tümleç – yüklem",
      ["Özne – dolaylı tümleç – zarf tümleci – belirtili nesne – yüklem", "Özne – belirtisiz nesne – zarf tümleci – dolaylı tümleç – yüklem", "Dolaylı tümleç – belirtili nesne – zarf tümleci – özne – yüklem"],
      "Duyuran kim? Öğretmenimiz (özne). Neyi? Sınav sonuçlarını (belirtili nesne). Ne zaman? Dün akşam (zarf tümleci). Kime? Velilere (dolaylı tümleç). Duyurdu (yüklem)."),
    q("Aşağıdaki cümlelerin hangisinde yazım yanlışı vardır?",
      "Herkes bu konuda birşey söyledi.",
      ["Bu kitabı da okudun mu?", "Toplantı 15 Mayıs Salı günü yapılacak.", "Yarın sizinle birlikte geleceğim."],
      "'Bir şey' her zaman ayrı yazılır. Bağlaç olan 'da' ve soru eki 'mı' ayrı yazılır; belirli bir tarihi bildiren ay ve gün adları büyük harfle başlar."),
    q("Ali, Banu, Can ve Deniz yan yana dizilmiş dört sandalyeye oturacaktır.<br>• Ali en soldaki sandalyeye oturuyor.<br>• Can, Deniz'in hemen sağında oturuyor.<br>• Banu, Can'ın solunda oturmuyor.<br>Buna göre en sağdaki sandalyede kim oturur?",
      "Banu", ["Ali", "Can", "Deniz"],
      "Ali 1. sırada. Deniz–Can ikilisi 2-3 ya da 3-4 olabilir. 3-4 olursa Banu 2. sıraya, yani Can'ın soluna düşer; bu olmaz. O hâlde sıralama: Ali, Deniz, Can, Banu."),
    q("Aşağıdaki cümlelerin hangisinde 'çok sevinmek' anlamında bir deyim kullanılmıştır?",
      "Sınavı kazandığını duyunca etekleri zil çaldı.",
      ["Bu işi bitirmek için hemen kolları sıvadı.", "Arkadaşının uyarılarına hiç kulak asmadı.", "Beklenmedik haberi duyunca dili tutuldu."],
      "'Etekleri zil çalmak' çok sevinmek demektir. 'Kolları sıvamak' bir işe girişmek, 'kulak asmamak' önemsememek, 'dili tutulmak' şaşkınlıktan konuşamamaktır."),
    q("'Sıcak' sözcüğü aşağıdakilerin hangisinde mecaz anlamda kullanılmıştır?",
      "Bizi kapıda çok sıcak bir şekilde karşıladılar.",
      ["Çorbanı soğumadan, sıcakken iç.", "Bugün hava mevsim normallerinden sıcak.", "Ellerini sıcak suyla yıkamalısın."],
      "'Sıcak karşılamak' içten, samimi karşılamak anlamındadır; sözcük gerçek anlamından (ısısı yüksek) uzaklaşmıştır."),
    q("Arılar, çiçekten çiçeğe konarak bitkilerin tozlaşmasını sağlar. Bu sayede pek çok meyve ve sebze oluşur. Ancak tarım ilaçlarının bilinçsiz kullanımı arı sayısını azaltmaktadır. Uzmanlar, arıları korumak için çiçekli alanların artırılması gerektiğini söylüyor.<br>Bu metinde aşağıdakilerin hangisine <b>değinilmemiştir</b>?",
      "Arıların bal üretim sürecine",
      ["Arıların tozlaşmadaki rolüne", "Arı sayısını azaltan bir etkene", "Arıları korumak için yapılabilecek bir şeye"],
      "Metinde tozlaşma, tarım ilaçları ve çiçekli alanların artırılması önerisi var; bal üretiminden hiç söz edilmiyor."),
])
setle('lgs', '8', 'ink', [
    q("Amasya Genelgesi'nde yer alan <i>\"Milletin istiklalini yine milletin azim ve kararı kurtaracaktır.\"</i> ifadesiyle ilk kez aşağıdakilerden hangisi vurgulanmıştır?",
      "Kurtuluşun millet iradesiyle sağlanacağı",
      ["Manda ve himayenin kabul edileceği", "Saltanatın kaldırılacağı", "Yeni bir anayasa hazırlanacağı"],
      "Bu ifade Millî Mücadele'nin amacını, gerekçesini ve yöntemini belirler: bağımsızlık milletin kendi gücü ve kararıyla kazanılacaktır. Bu, millî egemenliğe giden yolun ilk adımıdır."),
    q("Erzurum Kongresi, toplanış biçimi bakımından bölgesel olmasına rağmen aldığı kararlar bakımından ulusal bir kongredir.<br>Aşağıdaki kararlardan hangisi bu yargının kanıtıdır?",
      "Millî sınırlar içinde vatan bir bütündür, parçalanamaz.",
      ["Kongreye doğu illerinden delegeler katılmıştır.", "Mustafa Kemal kongre başkanlığına seçilmiştir.", "Temsil Heyeti oluşturulmuştur."],
      "Bütün vatanı ilgilendiren bir karar, kongreyi kararları bakımından ulusal yapar. Delegelerin yalnızca doğu illerinden gelmesi ise kongrenin bölgesel yanını gösterir."),
    q("Aşağıdaki gelişmeler gerçekleşme sırasına göre hangisinde doğru verilmiştir?<br>I. Cumhuriyetin ilanı<br>II. Halifeliğin kaldırılması<br>III. Saltanatın kaldırılması",
      "III – I – II", ["I – II – III", "III – II – I", "I – III – II"],
      "Saltanat 1 Kasım 1922'de, cumhuriyet 29 Ekim 1923'te ilan edildi; halifelik 3 Mart 1924'te kaldırıldı."),
    q("1 Kasım 1928'de yeni Türk harflerinin kabul edilmesiyle öncelikle aşağıdakilerden hangisi amaçlanmıştır?",
      "Okuma yazma öğrenmeyi kolaylaştırmak",
      ["Arap harflerini yaygınlaştırmak", "Medreseleri yeniden açmak", "Saltanatı güçlendirmek"],
      "Arap harfleri Türkçenin seslerini karşılamakta zorlanıyordu. Latin temelli yeni harfler okuryazar oranını artırmayı kolaylaştırdı; ardından Millet Mektepleri açıldı."),
    q("Mudanya Ateşkes Antlaşması'yla Doğu Trakya ve Edirne savaş yapılmadan geri alınmıştır.<br>Bu durum aşağıdakilerden hangisinin göstergesidir?",
      "Askerî başarının siyasi başarıyla taçlandırıldığının",
      ["İtilaf Devletleri'nin Anadolu'yu işgal ettiğinin", "Kurtuluş Savaşı'nın henüz başlamadığının", "Osmanlı Devleti'nin yeniden güçlendiğinin"],
      "Büyük Taarruz'daki askerî zafer, Mudanya'da diplomasi masasında sonuç verdi; toprak savaşılmadan kazanıldı."),
    q("Türk kadınına tanınan bazı siyasi haklar tabloda verilmiştir." + tablo(['Yıl', 'Hak'], ['1930', 'Belediye seçimlerinde seçme ve seçilme'], ['1933', 'Muhtarlık seçimlerinde seçme ve seçilme'], ['1934', 'Milletvekili seçimlerinde seçme ve seçilme']) + "Bu tabloya göre aşağıdakilerden hangisi söylenebilir?",
      "Kadınlara siyasi haklar aşamalı olarak verilmiştir.",
      ["Kadınlar ilk olarak milletvekili seçimlerine katılmıştır.", "Kadınlara siyasi haklar tek seferde verilmiştir.", "1930'dan önce kadınlar milletvekili seçilebiliyordu."],
      "Haklar yerel seçimlerden (belediye, muhtarlık) başlayıp genel seçimlere (milletvekilliği) doğru basamak basamak verilmiştir."),
])
setle('lgs', '8', 'din', [
    q("Allah, evrendeki her şeyi belli bir ölçü ve düzen içinde yaratmıştır. Güneş'in her gün doğması, mevsimlerin birbirini izlemesi, suyun belli bir sıcaklıkta kaynaması bu düzenin örnekleridir.<br>Bu metin aşağıdaki kavramlardan hangisiyle doğrudan ilgilidir?",
      "Kader", ["Tevekkül", "Ecel", "Rızık"],
      "Kader, Allah'ın olacak her şeyi zamanını, yerini ve ölçüsünü ezelden bilmesi ve belirlemesidir. Evrendeki düzen ve yasalar bunun göstergesidir."),
    q("Bir çiftçi tarlasını sürdü, tohumunu zamanında ekti, sulamasını ve bakımını yaptı. Ardından sonucu Allah'a bırakıp beklemeye başladı.<br>Çiftçinin bu davranışı aşağıdaki kavramlardan hangisine örnektir?",
      "Tevekkül", ["Kaza", "İsraf", "Ecel"],
      "Tevekkül, insanın üzerine düşen bütün çabayı gösterdikten sonra sonucu Allah'a bırakmasıdır. Çaba göstermeden beklemek tevekkül değildir."),
    q("Zekât, belirli bir zenginlik ölçüsüne ulaşan Müslümanın malının bir kısmını hak sahiplerine vermesidir.<br>Zekât aşağıdakilerden hangisine <b>verilemez</b>?",
      "Zekât verecek kişinin annesine ve babasına",
      ["Geçimini sağlayamayan yoksullara", "Borcunu ödeyemeyen borçlulara", "Yolda kalmış yolculara"],
      "Kişi, bakmakla yükümlü olduğu anne, baba, dede, nine ile çocuk ve torunlarına zekât veremez; onlara zaten bakmakla sorumludur. Yoksullar, borçlular ve yolda kalmışlar zekât verilebilecekler arasındadır."),
    q("Sadaka-i cariye, kişi öldükten sonra da insanlara yararı sürmeye devam eden iyiliklerdir.<br>Aşağıdakilerden hangisi sadaka-i cariyeye örnektir?",
      "Bir köye çeşme yaptırmak",
      ["Bir ihtiyaç sahibine bir kez yemek ısmarlamak", "Komşuya selam vermek", "Bayramda tebrik mesajı göndermek"],
      "Çeşme, yaptıran kişi öldükten sonra da yıllarca insanlara su sağlar. Diğer seçenekler güzel davranışlardır ancak yararları süreklilik göstermez."),
    q("Hz. Muhammed (s.a.v.), Hendek Savaşı öncesinde ashabıyla görüşmüş, Selman-ı Farisi'nin şehrin çevresine hendek kazılması önerisini kabul etmiş ve kazı işine kendisi de katılmıştır.<br>Bu olay Hz. Muhammed'in (s.a.v.) hangi özelliğini öne çıkarır?",
      "İstişareye önem vermesini ve birlikte çalışmasını",
      ["Cömertliğini", "Affediciliğini", "Hoşgörüsünü"],
      "Peygamberimiz kararı arkadaşlarına danışarak (istişare) aldı, iyi bir öneriyi kimden gelirse gelsin kabul etti ve işe bizzat katıldı."),
    q("Kur'an-ı Kerim'in temel konuları tabloda verilmiştir." + tablo(['Konu', 'Örnek'], ['İnanç', 'Allah\'a ve ahirete iman'], ['İbadet', 'Namaz, oruç, zekât'], ['Ahlak', 'Doğruluk, adalet'], ['?', 'Geçmiş peygamberlerin ve toplumların hayatları']) + "Tabloda soru işareti ile gösterilen yere hangisi gelmelidir?",
      "Kıssalar", ["Dualar", "Muamelat", "Tefsir"],
      "Kur'an'da geçmiş peygamberlerin ve toplumların hayatlarından ders verici örnekler anlatılır; bunlara kıssa denir."),
])
setle('lgs', '8', 'ing', [
    q("Look at the table about four friends." + tablo(['Name', 'loves', "can't stand"], ['Emma', 'hiking', 'shopping'], ['Jack', 'playing chess', 'jogging'], ['Mia', 'baking cakes', 'watching horror films'], ['Leo', 'jogging', 'playing chess']) + "Which of the following is <b>TRUE</b> according to the table?",
      "Jack and Leo have different opinions about chess.",
      ["Emma enjoys going shopping with her friends.", "Mia is fond of watching horror films.", "Leo and Jack both like jogging."],
      "Jack loves chess but Leo can't stand it, so they have different opinions. Emma hates shopping, Mia can't stand horror films and Jack doesn't like jogging."),
    q("<b>Making pancakes</b><br>1. Mix the flour, milk and eggs in a bowl.<br>2. ________<br>3. Pour some of the mixture into the pan.<br>4. Cook both sides and serve with honey.<br>Which sentence completes step 2?",
      "Heat some oil in a frying pan.", ["Eat the pancakes with your friends.", "Wash the dishes after the meal.", "Buy some flour from the market."],
      "Before pouring the mixture into the pan, the pan must be heated with some oil. The other options happen before step 1 or after step 4."),
    q("<b>Receptionist:</b> Good morning, Star Hotel. How can I help you?<br><b>Tom:</b> Hello, can I speak to Mr. Brown, please?<br><b>Receptionist:</b> I'm afraid he is in a meeting now.<br><b>Tom:</b> ________<br><b>Receptionist:</b> Of course. I'll tell him to call you back.<br>Which sentence completes the dialogue?",
      "Can I leave a message for him?", ["Hold on, please.", "Who is calling, please?", "You have the wrong number."],
      "The receptionist answers 'Of course. I'll tell him to call you back', so Tom wants to leave a message. 'Hold on' and 'Who is calling' are said by the person answering the phone."),
    q(bars("Tom's time online last week", ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], [2, 3, 1, 4, 2], 'hours') + "Which of the following is <b>TRUE</b> according to the chart?",
      "Tom spent the most time online on Thursday.", ["Tom didn't go online on Wednesday.", "Tom spent more time online on Monday than on Tuesday.", "Tom spent four hours online on Friday."],
      "Thursday has the highest bar (4 hours). Wednesday is 1 hour, Monday (2) is less than Tuesday (3), and Friday is 2 hours."),
    q("<b>Sarah:</b> We are going camping this weekend. Would you like to join us?<br><b>Ali:</b> ________ I have to study for my maths exam on Monday.<br>Which sentence completes the dialogue?",
      "I'd love to, but I can't.", ["Sure, why not?", "Yes, I'd be happy to come.", "That sounds great. See you there."],
      "Ali gives a reason for not going (he has to study), so he refuses politely: 'I'd love to, but I can't.' The other options accept the invitation."),
    q("Look at the chore list of the Yılmaz family." + tablo(['Chore', 'Who'], ['do the laundry', 'Mother'], ['take out the rubbish', 'Kerem'], ['feed the cat', 'Ece'], ['do the shopping', 'Father']) + "Who is responsible for giving food to the pet?",
      "Ece", ["Kerem", "Mother", "Father"],
      "'Feed the cat' means giving food to the pet, and Ece does this chore."),
])

# ---------------------------------------------------------------- İOKBS 5-7
setle('iokbs', '5', 'mat', [
    q(bars('5-A sınıfının en sevdiği meyveler', ['Elma', 'Muz', 'Çilek', 'Portakal'], [8, None, 10, 5], 'kişi') + "Sınıftaki 30 öğrencinin her biri tek bir meyve seçmiştir. Grafikte muzun değeri silinmiştir.<br>Muzu seçen öğrenci sayısı kaçtır?",
      "7", ["5", "6", "8"],
      "Elma, çilek ve portakal: 8 + 10 + 5 = 23. Muz: 30 − 23 = 7."),
    q("Kısa kenarı 6 m, uzun kenarı 10 m olan dikdörtgen şeklindeki bir bahçenin çevresi tel ile çevrilecektir. Telin metresi 25 TL'dir.<br>Tel için kaç TL ödenir?",
      "800", ["400", "750", "1500"],
      "Çevre = 2 · (6 + 10) = 32 m. Ücret = 32 · 25 = 800 TL. (1500, alanla yapılan yanlış hesaptır: 60 · 25.)"),
    q("12 eş dilime bölünmüş bir pastanın 1/3'ünü Elif, 1/4'ünü Can yedi.<br>Geriye kaç dilim pasta kaldı?",
      "5", ["4", "6", "7"],
      "12'nin 1/3'ü 4 dilim, 1/4'ü 3 dilim. Yenen 4 + 3 = 7 dilim; kalan 12 − 7 = 5 dilim."),
    q("Etiket fiyatı 80 TL olan bir çanta %25 indirimle satılmaktadır.<br>Çantanın indirimli fiyatı kaç TL'dir?",
      "60", ["20", "55", "75"],
      "80'in %25'i = 80 · 25/100 = 20 TL indirim. İndirimli fiyat 80 − 20 = 60 TL."),
])
setle('iokbs', '5', 'fen', [
    q("Dolunay evresinden sonra Ay'ın ana evreleri hangi sırayla gözlenir?",
      "Son dördün – Yeni ay – İlk dördün", ["İlk dördün – Yeni ay – Son dördün", "Yeni ay – Son dördün – İlk dördün", "İlk dördün – Son dördün – Yeni ay"],
      "Ay'ın ana evreleri sırasıyla yeni ay, ilk dördün, dolunay ve son dördündür. Dolunaydan sonra son dördün, yeni ay ve ilk dördün gelir."),
    q("Özdeş cisimler K, L ve M yaylarına asıldığında yayların uzama miktarları tablodaki gibi oluyor." + tablo(['Yay', 'Uzama'], ['K', '2 cm'], ['L', '4 cm'], ['M', '6 cm']) + "Küçük kuvvetleri en hassas ölçecek dinamometre yapmak için hangi yay seçilmelidir?",
      "M", ["K", "L", "Hepsi aynı hassasiyettedir."],
      "Aynı kuvvetle en çok uzayan yay en hassastır; küçük kuvvet farklarını bile gösterir. Bu yay M'dir."),
    q("Aynı kutu, aynı hızla farklı yüzeylerde itilip bırakıldığında durana kadar aldığı yollar tablodaki gibidir." + tablo(['Yüzey', 'Alınan yol'], ['Buz', '9 m'], ['Parke', '5 m'], ['Beton', '3 m'], ['Halı', '2 m']) + "Kutuya etki eden sürtünme kuvvetinin en büyük olduğu yüzey hangisidir?",
      "Halı", ["Buz", "Parke", "Beton"],
      "Sürtünme hareketi zorlaştırır. Kutu en kısa yolu halıda alıp durduğuna göre sürtünme en çok halıdadır."),
    q("Aşağıdakilerden hangisi ısı yalıtımı amacıyla yapılır?",
      "Binaların dış duvarlarına mantolama yapılması", ["Tencere tabanlarının bakırdan yapılması", "Kışın pencerelerin açık bırakılması", "Ütünün tabanının metalden yapılması"],
      "Mantolama ısının içeriden dışarıya geçişini yavaşlatır. Bakır ve metal taban ise ısıyı hızlı iletmek için seçilir."),
])
setle('iokbs', '5', 'tr', [
    q("Kitap okumak, insana farklı hayatları yaşama fırsatı verir. Bir romanın sayfalarında başka bir ülkeyi gezebilir, bir kahramanla birlikte zorlukları aşabiliriz. Okudukça hayal gücümüz gelişir, kelime hazinemiz zenginleşir.<br>Bu metnin ana fikri hangisidir?",
      "Kitap okumak insanı birçok yönden geliştirir.", ["Romanlar başka ülkeleri anlatır.", "Hayal gücü yalnızca kitapla gelişir.", "Kelime hazinesi okulda zenginleşir."],
      "Metnin tamamı okumanın insana kazandırdıklarını anlatıyor: farklı hayatlar, hayal gücü, kelime hazinesi."),
    q("<i>Babası bisiklet aldığını söyleyince Arda'nın ağzı kulaklarına vardı.</i><br>Bu cümledeki deyimin anlamı hangisidir?",
      "Çok sevinmek", ["Çok şaşırmak", "Çok korkmak", "Çok üzülmek"],
      "'Ağzı kulaklarına varmak' sevinçten yüzü gülmek, çok sevinmek demektir."),
    q("'Tatlı' sözcüğü aşağıdakilerin hangisinde mecaz anlamda kullanılmıştır?",
      "Kardeşimin çok tatlı bir sesi var.", ["Annem bayram için tatlı yaptı.", "Bu karpuz bal gibi tatlı.", "Çayına biraz tatlandırıcı koydu."],
      "'Tatlı ses' hoşa giden ses demektir; tat duyusuyla ilgisi yoktur, mecaz anlamdır."),
    q("Bir sınıfın gezi programı tabloda verilmiştir." + tablo(['Saat', 'Etkinlik'], ['09.00', 'Okuldan hareket'], ['10.00', 'Müze gezisi'], ['12.00', 'Öğle yemeği'], ['13.30', 'Bilim merkezi'], ['16.00', 'Okula dönüş']) + "Bu tabloya göre hangisi <b>yanlıştır</b>?",
      "Öğrenciler bilim merkezini müzeden önce gezecektir.", ["Öğle yemeği müze gezisinden sonradır.", "Okuldan sabah saat dokuzda hareket edilecektir.", "Okula dönüş öğleden sonradır."],
      "Müze 10.00'da, bilim merkezi 13.30'dadır; yani bilim merkezi müzeden sonra gezilecektir."),
])
setle('iokbs', '5', 'sos', [
    q("Aşağıdaki ülkelerden hangisi Türkiye'nin kara komşusu <b>değildir</b>?",
      "Romanya", ["Yunanistan", "Gürcistan", "Irak"],
      "Türkiye'nin kara komşuları: Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Nahçıvan (Azerbaycan), İran, Irak ve Suriye. Romanya ile kara sınırı yoktur; Karadeniz üzerinden deniz komşusudur."),
    q("Deprem sırasında sınıfta bulunan bir öğrencinin yapması gereken doğru davranış hangisidir?",
      "Sırasının yanında çömelip başını ve boynunu koruyarak tutunmak", ["Hemen merdivenlerden aşağı koşmak", "Pencerenin önünde beklemek", "Asansörle binadan çıkmak"],
      "Deprem anında 'Çök – Kapan – Tutun' hareketi yapılır. Koşmak, pencere önünde durmak ve asansör kullanmak tehlikelidir."),
    q("Ali'nin aylık harçlığı ve harcamaları tabloda verilmiştir." + tablo(['', 'TL'], ['Harçlık', '500'], ['Kitap', '120'], ['Ulaşım', '150'], ['Yiyecek', '180']) + "Ali bütün harcamalarını yaptıktan sonra kalan parayı biriktirirse ay sonunda kaç TL birikimi olur?",
      "50", ["30", "70", "100"],
      "Harcamalar 120 + 150 + 180 = 450 TL. Birikim 500 − 450 = 50 TL."),
    q("Satın aldığı ayakkabının birkaç gün içinde bozulduğunu fark eden ve satıcıyla anlaşamayan bir kişi hangi kuruma başvurabilir?",
      "Tüketici Hakem Heyeti", ["Tapu Müdürlüğü", "Nüfus Müdürlüğü", "Meteoroloji Müdürlüğü"],
      "Tüketici hakları ile ilgili sorunlar için Tüketici Hakem Heyetine başvurulur."),
])
setle('iokbs', '6', 'mat', [
    q("İki otobüsten biri duraktan 12 dakikada bir, diğeri 18 dakikada bir kalkmaktadır. İki otobüs saat 08.00'de birlikte kalktı.<br>Bir sonraki birlikte kalkış saat kaçtadır?",
      "08.36", ["08.30", "08.54", "09.12"],
      "EKOK(12, 18) = 36. Otobüsler 36 dakikada bir birlikte kalkar: 08.00 + 36 dk = 08.36."),
    q("120 sayısının farklı asal çarpanlarının toplamı kaçtır?",
      "10", ["8", "12", "15"],
      "120 = 2³ · 3 · 5. Farklı asal çarpanlar 2, 3 ve 5; toplamları 10."),
    q("Bir zar 60 kez atılıyor ve sonuçlar tabloya yazılıyor." + tablo(['Gelen sayı', '1', '2', '3', '4', '5', '6'], ['Kaç kez', '9', '11', '10', '8', '10', '12']) + "Bu deneyde 6 gelmesinin deneysel olasılığı kaçtır?",
      "1/5", ["1/6", "1/10", "1/12"],
      "Deneysel olasılık = 6'nın gelme sayısı ÷ toplam atış = 12/60 = 1/5. 1/6 ise teorik olasılıktır."),
    q("Bir bidonda 12,5 L su vardır. Bidondan 3,75 L su kullanılıyor, sonra bidona 2,4 L su ekleniyor.<br>Bidonda kaç litre su olur?",
      "11,15", ["8,75", "10,35", "18,65"],
      "12,5 − 3,75 = 8,75 L. 8,75 + 2,4 = 11,15 L. Ondalık gösterimlerde virgüller alt alta getirilerek işlem yapılır."),
])
setle('iokbs', '6', 'fen', [
    q("Güneş tutulması sırasında Güneş, Dünya ve Ay'ın diziliş sırası hangisidir?",
      "Güneş – Ay – Dünya", ["Güneş – Dünya – Ay", "Ay – Güneş – Dünya", "Dünya – Güneş – Ay"],
      "Güneş tutulmasında Ay, Güneş ile Dünya'nın arasına girer ve gölgesi Dünya'ya düşer. Ay tutulmasında ise Dünya ortadadır."),
    q("Yatay bir zemindeki kutuya sağa doğru 30 N ve 20 N, sola doğru 15 N büyüklüğünde kuvvetler uygulanıyor.<br>Kutuya etki eden bileşke kuvvet hangisidir?",
      "35 N, sağa doğru", ["65 N, sağa doğru", "15 N, sola doğru", "35 N, sola doğru"],
      "Aynı yöndeki kuvvetler toplanır: 30 + 20 = 50 N sağa. Zıt yöndekiler çıkarılır: 50 − 15 = 35 N, büyük kuvvetin yönünde (sağa)."),
    q("Bir bisikletli 1200 m yolu 4 dakikada alıyor.<br>Bisikletlinin sürati kaç m/s'dir?",
      "5", ["4", "20", "300"],
      "4 dakika = 240 saniye. Sürat = Yol ÷ Zaman = 1200 ÷ 240 = 5 m/s. (300, dakika saniyeye çevrilmeden bulunur.)"),
    q("Bazı katı maddelerin kütle ve hacimleri tabloda verilmiştir." + tablo(['Madde', 'Kütle', 'Hacim'], ['K', '40 g', '20 cm³'], ['L', '30 g', '30 cm³'], ['M', '54 g', '20 cm³'], ['N', '16 g', '20 cm³']) + "Bu maddeler suya (yoğunluk 1 g/cm³) bırakılırsa hangisi yüzer?",
      "N", ["K", "L", "M"],
      "Yoğunluk = kütle ÷ hacim. K: 2, L: 1, M: 2,7, N: 0,8 g/cm³. Sudan daha az yoğun olan N yüzer; L askıda kalır, K ve M batar."),
])
setle('iokbs', '6', 'tr', [
    q("Aşağıdaki cümlelerin hangisinde ikileme vardır?",
      "Misafirler yavaş yavaş gelmeye başladı.", ["Bu yıl okulumuzda yeni bir kütüphane açıldı.", "Kardeşim her sabah süt içer.", "Rüzgâr ağaçların dallarını salladı."],
      "'Yavaş yavaş' aynı sözcüğün tekrarıyla oluşmuş bir ikilemedir."),
    q("Aşağıdaki cümlelerin hangisinde altı çizili sözcük zamirdir (adıldır)?",
      "<u>Bunu</u> masaya kim bıraktı?", ["<u>Bu</u> kitabı çok sevdim.", "<u>Şu</u> ev bizim evimiz.", "<u>Her</u> öğrenci yarışmaya katıldı."],
      "'Bunu' bir varlığın yerini tutuyor, adıl görevindedir. Diğerleri kendinden sonra gelen ismi belirten sıfatlardır (bu kitap, şu ev, her öğrenci)."),
    q("Aşağıdaki cümlelerin hangisinde benzetme sanatı vardır?",
      "Kardeşimin gözleri yıldız gibi parlıyordu.", ["Kardeşim bu sabah erkenden uyandı.", "Gökyüzünde binlerce yıldız vardı.", "Ödevini bitirince dışarı çıktı."],
      "Gözler parlaklık yönüyle yıldıza benzetilmiştir; 'gibi' benzetme edatıdır."),
    q("Teknoloji hayatımızı kolaylaştırsa da bilinçsiz kullanıldığında sorunlara yol açabiliyor. Ekran karşısında uzun süre kalan çocuklarda göz ve duruş bozuklukları görülebiliyor. Bu yüzden ekran süresini sınırlamak ve açık havada daha çok vakit geçirmek gerekiyor.<br>Bu metinde aşağıdakilerden hangisi önerilmektedir?",
      "Ekran başında geçirilen süreyi azaltmak", ["Teknolojiyi hiç kullanmamak", "Yalnızca kapalı alanda oyun oynamak", "Daha çok ekran başında ders çalışmak"],
      "Metnin son cümlesi öneri içerir: ekran süresini sınırlamak ve açık havada vakit geçirmek. Teknolojinin hiç kullanılmaması önerilmiyor."),
])
setle('iokbs', '6', 'sos', [
    q("Türk tarihinin bilinen ilk yazılı belgeleri sayılan Orhun Yazıtları hangi Türk devletinden kalmıştır?",
      "Göktürkler (II. Göktürk Devleti)", ["Uygurlar", "Asya Hun Devleti", "Karahanlılar"],
      "Orhun (Göktürk) Yazıtları 8. yüzyılda II. Göktürk Devleti döneminde Bilge Kağan, Kül Tigin ve Tonyukuk adına dikilmiştir."),
    q("Türkiye topraklarının büyük bölümü Anadolu'da, küçük bir bölümü Trakya'dadır.<br>Buna göre Türkiye hangi iki kıtada toprağı olan bir ülkedir?",
      "Asya ve Avrupa", ["Asya ve Afrika", "Avrupa ve Afrika", "Asya ve Avustralya"],
      "Anadolu Asya kıtasında, Trakya Avrupa kıtasındadır."),
    q("Aşağıdakilerden hangisi güvenli internet kullanımına uygun bir davranıştır?",
      "Şifresini kimseyle paylaşmamak", ["Tanımadığı kişilerin gönderdiği bağlantılara tıklamak", "Ev adresini sosyal medyada paylaşmak", "Bütün uygulamalara her izni vermek"],
      "Şifre kişisel bilgidir ve paylaşılmamalıdır. Diğer davranışlar kişisel bilgilerin ve cihazın güvenliğini tehlikeye atar."),
    q("Bazı illerimiz ve öne çıkan ekonomik faaliyetler eşleştirilmiştir." + tablo(['İl', 'Ekonomik faaliyet'], ['Rize', 'Çay tarımı'], ['Giresun', 'Fındık tarımı'], ['Zonguldak', 'Taş kömürü çıkarımı'], ['Erzurum', 'Muz tarımı']) + "Bu eşleştirmelerden hangisi <b>yanlıştır</b>?",
      "Erzurum – Muz tarımı", ["Rize – Çay tarımı", "Giresun – Fındık tarımı", "Zonguldak – Taş kömürü çıkarımı"],
      "Erzurum soğuk ve yüksek bir ildir; muz tarımı sıcak kıyı bölgelerinde (Anamur, Alanya) yapılır. Erzurum'da hayvancılık öne çıkar."),
])
setle('iokbs', '7', 'mat', [
    q("Ardahan'da bir kış günü sabah sıcaklık −12 °C, öğlen 3 °C ölçülüyor.<br>Sabahtan öğlene sıcaklık kaç derece artmıştır?",
      "15", ["−15", "−9", "9"],
      "Artış = son sıcaklık − ilk sıcaklık = 3 − (−12) = 3 + 12 = 15 °C."),
    q("Bir su deposunun 3/4'ü doludur. Deponun tamamının 2/5'i kadar su kullanılıyor.<br>Deponun ne kadarı dolu kalmıştır?",
      "7/20", ["1/20", "1/4", "13/20"],
      "3/4 − 2/5 = 15/20 − 8/20 = 7/20. Paydalar eşitlenerek çıkarma yapılır."),
    q("Boyutları 20 cm, 15 cm ve 10 cm olan dikdörtgenler prizması şeklindeki bir kutu, bir ayrıtı 5 cm olan küplerle boşluk kalmadan dolduruluyor.<br>Kutuya kaç küp sığar?",
      "24", ["12", "30", "60"],
      "Her boyuta sığan küp sayısı: 20 ÷ 5 = 4, 15 ÷ 5 = 3, 10 ÷ 5 = 2. Toplam 4 · 3 · 2 = 24 küp. (Hacimlerle: 3000 ÷ 125 = 24.)"),
    q("Bir öğrencinin beş sınavdan aldığı notlar 70, 85, 90, 75 ve x'tir. Notlarının aritmetik ortalaması 80'dir.<br>x kaçtır?",
      "80", ["75", "85", "90"],
      "Toplam = 80 · 5 = 400. 70 + 85 + 90 + 75 = 320. x = 400 − 320 = 80."),
])
setle('iokbs', '7', 'fen', [
    q("Aşağıdakilerin hangisinde fen bilimleri anlamında iş yapılmamıştır?",
      "Bir öğrencinin duvarı bütün gücüyle itmesine rağmen duvarın yerinden oynamaması", ["Bir işçinin yerdeki kutuyu masaya kaldırması", "Bir çocuğun oyuncak arabasını ipiyle çekerek ilerletmesi", "Bir annenin bebek arabasını iterek yürütmesi"],
      "Fen bilimlerinde iş için kuvvet uygulanmalı ve cisim kuvvet yönünde yol almalıdır. Duvar yer değiştirmediği için iş yapılmamıştır."),
    q("Bir kaykaycı, rampanın en üst noktasından harekete başlayıp aşağı doğru kayıyor (sürtünmeler önemsiz).<br>Rampanın en alt noktasında kaykaycının hangi enerjisi en büyüktür?",
      "Kinetik enerjisi", ["Çekim potansiyel enerjisi", "Esneklik potansiyel enerjisi", "Isı enerjisi"],
      "Kaykaycı aşağı indikçe yüksekliği azalır, potansiyel enerjisi kinetik enerjiye dönüşür. En alt noktada hızı en büyük olduğu için kinetik enerjisi en büyüktür."),
    q("Uzağı net göremeyen (miyop) bir kişinin gözlüğünde hangi mercek kullanılır?",
      "İnce kenarlı (çukur) mercek", ["Kalın kenarlı (tümsek) mercek", "Düz ayna", "Çukur ayna"],
      "Miyop gözde görüntü ağ tabakanın önüne düşer. Işığı dağıtan ince kenarlı mercek görüntüyü geriye, ağ tabakaya taşır. Hipermetropta kalın kenarlı mercek kullanılır."),
    q("Aşağıdakilerden hangisi bir bileşiktir?",
      "H₂O (su)", ["O₂ (oksijen)", "Fe (demir)", "He (helyum)"],
      "Bileşikler farklı element atomlarının belirli oranlarda birleşmesiyle oluşur. Su, hidrojen ve oksijenden oluşur. O₂, Fe ve He ise elementtir."),
])
setle('iokbs', '7', 'tr', [
    q("Aşağıdaki cümlelerin hangisinde gelecek zaman kipi kullanılmıştır?",
      "Yarın sabah erkenden yola çıkacağız.", ["Dün akşam sinemaya gittik.", "Kardeşim şu anda ders çalışıyor.", "Her yaz köye gideriz."],
      "'-acak/-ecek' eki gelecek zaman kipidir: çıkacağız. Diğerlerinde görülen geçmiş, şimdiki ve geniş zaman var."),
    q("Aşağıdaki cümlelerin hangisinde kipte anlam kayması vardır?",
      "Haftaya İzmir'e gidiyoruz.", ["Şu anda kitap okuyorum.", "Annem mutfakta yemek yapıyor.", "Kuşlar ağaçta ötüyor."],
      "'Gidiyoruz' şimdiki zaman ekiyle yazılmış ama 'haftaya' sözcüğü nedeniyle gelecek zaman anlamı taşıyor."),
    q("Aşağıdaki cümlelerin hangisinde altı çizili sözcük zarftır (belirteçtir)?",
      "Yarışmada çok <u>hızlı</u> koştu.", ["<u>Hızlı</u> tren istasyona girdi.", "<u>Güzel</u> bir gün geçirdik.", "<u>Kırmızı</u> elbiseyi giydi."],
      "'Hızlı koştu' cümlesinde sözcük fiili niteliyor; zarftır. Diğer seçeneklerde sözcükler ismi nitelediği için sıfattır."),
    q("Aşağıdaki cümlelerin hangisinde anlatım bozukluğu vardır?",
      "Pazardan yaklaşık beş kilo kadar elma aldım.", ["Pazardan beş kilo elma aldım.", "Pazardan yaklaşık beş kilo elma aldım.", "Pazardan beş kilo kadar elma aldım."],
      "'Yaklaşık' ve 'kadar' aynı anlamı (tahmin) verdiği için birlikte kullanılması gereksizdir; anlatım bozukluğudur."),
])
setle('iokbs', '7', 'sos', [
    q("1453'te İstanbul'u fethederek Orta Çağ'ın kapanıp Yeni Çağ'ın başlamasına neden olan Osmanlı padişahı kimdir?",
      "Fatih Sultan Mehmet (II. Mehmet)", ["Yavuz Sultan Selim", "Kanuni Sultan Süleyman", "Osman Bey"],
      "İstanbul 29 Mayıs 1453'te II. Mehmet tarafından fethedildi; bu nedenle ona 'Fatih' denir."),
    q("Lale Devri'nde yapılan bazı yenilikler şunlardır:<br>• İbrahim Müteferrika ilk Türk matbaasını kurdu.<br>• Tulumbacı Ocağı (itfaiye) kuruldu.<br>• Avrupa'ya geçici elçiler gönderildi.<br>Bu yenilikler hangi amaca yöneliktir?",
      "Avrupa'daki gelişmeleri tanımak ve yararlı olanları uygulamak", ["Osmanlı'nın topraklarını genişletmek", "Yeniçeri Ocağı'nı güçlendirmek", "Osmanlı'yı Avrupa'dan tamamen uzaklaştırmak"],
      "Lale Devri'nde Avrupa örnek alınmaya başlandı; matbaa, itfaiye ve elçilikler bu yöndeki adımlardır."),
    q("Türkiye Cumhuriyeti'nde kanun yapma (yasama) yetkisi hangisine aittir?",
      "Türkiye Büyük Millet Meclisine", ["Cumhurbaşkanına", "Anayasa Mahkemesine", "Valiliklere"],
      "Anayasa'ya göre yasama yetkisi Türk Milleti adına TBMM'nindir; bu yetki devredilemez. Yürütme Cumhurbaşkanına, yargı bağımsız mahkemelere aittir."),
    q("Aşağıdakilerden hangisi bir ülkenin gelişmiş olduğunu gösteren özelliklerden biri <b>değildir</b>?",
      "Çalışan nüfusun büyük bölümünün tarımda olması", ["Okuryazar oranının yüksek olması", "Kişi başına düşen millî gelirin yüksek olması", "Ortalama yaşam süresinin uzun olması"],
      "Gelişmiş ülkelerde çalışan nüfusun çoğu sanayi ve hizmet sektöründedir. Tarımda çalışan nüfusun fazla olması genellikle gelişmekte olan ülkelerin özelliğidir."),
])

# ---------------------------------------------------------------- karıştır, denetle, yaz
def karistir(s):
    r = random.Random(int(hashlib.md5((s['s'] + s['o'][0]).encode()).hexdigest()[:8], 16))
    idx = list(range(len(s['o']))); r.shuffle(idx)
    return {'s': s['s'], 'o': [s['o'][i] for i in idx], 'd': idx.index(0), 'c': s['c']}

hata = []
for st in SET:
    for i, s in enumerate(st['qs']):
        if len(s['o']) != 4 or len(set(s['o'])) != 4: hata.append(f"{st['sinav']}-{st['sinif']}-{st['ders']} #{i + 1}: seçenek")
    st['qs'] = [karistir(s) for s in st['qs']]
if hata: raise SystemExit('\n'.join(hata))
json.dump({'setler': SET}, open(f'{kok}/data/yeninesil.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(SET), 'set,', sum(len(s['qs']) for s in SET), 'soru; doğru şık dağılımı:',
      {L: sum(1 for st in SET for s in st['qs'] if s['d'] == i) for i, L in enumerate('ABCD')})
