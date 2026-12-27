# 7. sınıf Fen Bilimleri · 2. ünite: Kuvvet ve Enerjiyi Keşfedelim
# K1 İş · K2 Kinetik ve potansiyel enerji; enerji dönüşümü
K = {}

# ---------------- K1 İş ----------------
def is_hes(R):
    F, x = R.choice([5, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100]), R.randint(2, 12)
    if ('ish', F, x) in KUL: raise Atla
    KUL.add(('ish', F, x)); W = F * x
    return q(f"{F} N'luk bir kuvvet, bir cismi kuvvet doğrultusunda {x} m hareket ettiriyor. Yapılan iş kaç joule'dür?", f"{sayi(W)} J", sec(R, f"{sayi(W)} J", [f"{F + x} J", f"{sayi(W * 2)} J", f"{F // x if F % x == 0 else F - x} J", f"{sayi(W + F)} J"]), f"İş = kuvvet × yol = {F} N × {x} m = {sayi(W)} J.")
def is_yol(R):
    F, x = R.choice([5, 10, 15, 20, 25, 30, 40, 50]), R.randint(2, 15)
    if ('isy', F, x) in KUL: raise Atla
    KUL.add(('isy', F, x)); W = F * x
    return q(f"{F} N'luk kuvvetle {sayi(W)} J iş yapılabilmesi için cisim kuvvet doğrultusunda kaç m hareket ettirilmelidir?", f"{x} m", sec(R, f"{x} m", [f"{x + 2} m", f"{x * 2} m", f"{sayi(W - F)} m", f"{x - 1 if x > 2 else x + 3} m"]), f"Yol = iş ÷ kuvvet = {sayi(W)} ÷ {F} = {x} m.")
def is_kuv(R):
    F, x = R.choice([4, 6, 8, 12, 15, 20, 25, 30, 45]), R.choice([2, 3, 4, 5, 6, 8, 10])
    if ('isk', F, x) in KUL: raise Atla
    KUL.add(('isk', F, x)); W = F * x
    return q(f"Bir cisim kuvvet doğrultusunda {x} m hareket ettirildiğinde {sayi(W)} J iş yapılıyor. Uygulanan kuvvet kaç N'dur?", f"{F} N", sec(R, f"{F} N", [f"{F + x} N", f"{F * 2} N", f"{sayi(W * x)} N", f"{F - 2} N"]), f"Kuvvet = iş ÷ yol = {sayi(W)} ÷ {x} = {F} N.")
def is_karsi(R):
    F1, x1 = R.choice([10, 20, 30, 40]), R.randint(2, 6); F2, x2 = R.choice([15, 25, 35, 50]), R.randint(2, 6)
    if F1 * x1 == F2 * x2 or ('isc', F1, x1, F2, x2) in KUL: raise Atla
    KUL.add(('isc', F1, x1, F2, x2)); a, b = F1 * x1, F2 * x2
    d = f"Ece daha fazla iş yapmıştır ({max(a, b)} J)." if b > a else f"Ali daha fazla iş yapmıştır ({max(a, b)} J)."
    return q(f"Ali bir kutuyu {F1} N'luk kuvvetle {x1} m, Ece başka bir kutuyu {F2} N'luk kuvvetle {x2} m itiyor (kuvvetler hareket doğrultusunda). Hangisi doğrudur?", d,
             [f"Ali daha fazla iş yapmıştır ({max(a, b)} J)." if b > a else f"Ece daha fazla iş yapmıştır ({max(a, b)} J).", "İkisi eşit iş yapmıştır.", "Hiçbiri fiziksel anlamda iş yapmamıştır."], f"Ali: {F1}·{x1} = {a} J; Ece: {F2}·{x2} = {b} J.")
IY = {"fiziksel anlamda iş yapılır": ["Yerdeki çantayı masaya kaldırmak", "Alışveriş arabasını ileri itmek", "Bisiklet pedalını çevirerek ilerlemek", "Kova ile kuyudan su çekmek", "Kapıyı itip açmak",
      "Sandalyeyi bir odadan diğerine sürüklemek", "Merdivenden yukarı çıkmak", "Asansörün yükü yukarı taşıması"],
      "fiziksel anlamda iş yapılmaz": ["Duvarı var gücüyle itip hareket ettirememek", "Elinde çantayla yatay yolda sabit hızla yürümek", "Halteri başının üstünde hareketsiz tutmak",
      "Sınava ders çalışmak", "Kitap okumak", "Bir yükü uzun süre aynı yerde tutmak", "Ağır bir kayayı itip yerinden oynatamamak"]}
F1 = [("İş", "Bir kuvvetin, cismi kendi doğrultusunda hareket ettirmesiyle yapılan fiziksel etki"), ("Joule (J)", "İş ve enerjinin SI birimi"), ("Newton (N)", "Kuvvetin birimi"),
      ("Enerji", "İş yapabilme yeteneği"), ("Dinamometre", "Kuvveti ölçmeye yarayan araç"), ("Yol", "Cismin kuvvet doğrultusunda aldığı mesafe")]
S1 = [("Kuvvet ile hareket doğrultusu birbirine dik ise iş yapılmaz.", True, ""), ("1 J, 1 N'luk kuvvetin cismi kendi doğrultusunda 1 m hareket ettirmesiyle yapılan iştir.", True, ""),
      ("Kuvvet uygulandığı hâlde cisim hareket etmiyorsa iş yapılmış olur.", False, "yol sıfır olduğu için iş yapılmaz"), ("Yorulmak her zaman fiziksel anlamda iş yapıldığını gösterir.", False, "yorulmak iş yapıldığını göstermez"),
      ("Aynı kuvvetle daha uzun yol aldırılırsa daha çok iş yapılır.", True, ""), ("İşin birimi Newton'dur.", False, "joule'dür"), ("Enerjisi olan bir cisim iş yapabilir.", True, ""),
      ("Elinde çantayla yatay yolda yürüyen kişi çantaya karşı fiziksel iş yapmaz.", True, ""), ("İş = kuvvet × yol formülüyle hesaplanır.", True, ""),
      ("Yapılan iş kuvvetten bağımsızdır.", False, "kuvvet arttıkça iş artar")]
K1_K = L([("İşin hesaplanmasında hangi iki büyüklük çarpılır?", "Kuvvet ve yol", ["Kütle ve hız", "Kuvvet ve zaman", "Hız ve zaman"], "İş = kuvvet × yol.")])
K1_Z = L([("Bir öğrenci 40 N ağırlığındaki çantayı yerden 1 m yüksekliğe kaldırıp sonra yatay yolda 20 m taşıyor. Öğrencinin çantaya karşı yaptığı toplam iş kaç J'dir?", "40 J", ["840 J", "800 J", "0 J"], "Kaldırırken 40·1 = 40 J; yatay taşırken kuvvet (yukarı) ile hareket (yatay) dik olduğundan iş yapılmaz.")])
K1_C = L([("Bir halterci 1 200 N'luk halteri 2 m yukarı kaldırıp 5 saniye başının üstünde tutuyor. Bu 5 saniyede yaptığı iş kaç J'dir?", "0 J", ["2 400 J", "6 000 J", "12 000 J"], "Tutarken hareket yoktur; yol sıfır olduğundan iş yapılmaz."),
          ("Aynı yükü aynı yüksekliğe biri merdivenden, biri asansörle çıkaran iki kişinin yüke karşı yaptıkları iş için ne söylenir?", "Eşittir; çünkü kuvvet (ağırlık) ve yükseklik aynıdır.", ["Merdivenden çıkan daha çok iş yapar.", "Asansörle çıkan daha çok iş yapar.", "Hiçbiri iş yapmaz."], "Yük ve kaldırma yüksekliği aynıysa iş aynıdır.")])
K[1] = {
 'kolay': uret(K1_K + [is_hes, gs(IY, "“{x}” durumu için hangisi doğrudur?", ekstra=["yalnızca enerji harcanır, kuvvet uygulanmaz", "kuvvet uygulanmaz"]), tn(F1, "“{t}” hangi kavramın tanımıdır?", 'f1'), dogru_s(S1, DS("İş"))], 15, tavan=4),
 'zor': uret(K1_Z + [is_yol, is_kuv, is_hes, gh(IY, "Aşağıdakilerden hangisinde {g}?"), dogru_s(S1, YS("İş"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [is_karsi, is_yol, is_kuv, oncul_s(S1), gh(IY, "Aşağıdaki durumlardan hangisi “{g}” grubunda yer almaz?", degil=True, ad='iyd')], 15, tavan=3),
}

# ---------------- K2 Enerji ----------------
EN = {"kinetik enerji": ["Yokuş aşağı inen bisiklet", "Esen rüzgâr", "Akan nehir suyu", "Koşan bir çocuk", "Yuvarlanan top", "Uçan bir kuş"],
      "çekim potansiyel enerjisi": ["Raftaki kitap", "Barajda biriken su", "Ağaç dalındaki elma", "Tepede duran kaya", "Balkondaki saksı", "Asılı duran avize"],
      "esneklik potansiyel enerjisi": ["Gerilmiş sapan", "Kurulmuş oyuncak arabanın yayı", "Sıkıştırılmış yay", "Gerilmiş yay (ok atmaya hazır)", "Gerilmiş lastik bant", "Bükülmüş cetvel"]}
BAG = {"kinetik enerji": ["cismin kütlesi", "cismin sürati"], "çekim potansiyel enerjisi": ["cismin kütlesi", "cismin yerden yüksekliği"], "esneklik potansiyel enerjisi": ["cismin esneklik özelliği (cinsi)", "sıkıştırılma ya da gerilme miktarı"]}
DON = [("Yukarı atılan top yükselirken", "kinetik enerji → çekim potansiyel enerjisi"), ("Ağaçtan düşen elma", "çekim potansiyel enerjisi → kinetik enerji"),
       ("Sapandan fırlatılan taş", "esneklik potansiyel enerjisi → kinetik enerji"), ("Barajdan düşen suyun türbini çevirmesi", "çekim potansiyel enerjisi → kinetik enerji"),
       ("Trambolinde aşağı inip yaya basan çocuk", "kinetik enerji → esneklik potansiyel enerjisi"), ("Kurulmuş oyuncak arabanın hareket etmesi", "esneklik potansiyel enerjisi → kinetik enerji"),
       ("Lunaparkta yokuş çıkan vagon", "kinetik enerji → çekim potansiyel enerjisi"), ("Yayından çıkan okun hareketi", "esneklik potansiyel enerjisi → kinetik enerji"),
       ("Kaykayla rampadan aşağı kayan çocuk", "çekim potansiyel enerjisi → kinetik enerji"), ("Sırıkla atlayan sporcunun sırığı bükmesi", "kinetik enerji → esneklik potansiyel enerjisi"),
       ("Kaydıraktan kayan çocuk", "çekim potansiyel enerjisi → kinetik enerji"), ("Tahterevallide yükselen çocuk (itilerek)", "kinetik enerji → çekim potansiyel enerjisi"),
       ("Bükülen cetvelin bırakılınca silgiyi fırlatması", "esneklik potansiyel enerjisi → kinetik enerji"), ("Yere çarpan topun bir an sıkışması", "kinetik enerji → esneklik potansiyel enerjisi")]
def don_s(R):
    x, d = R.choice(_bos(DON, lambda x: ('don', x[0]))); KUL.add(('don', x))
    return q(f"“{x}” olayında gerçekleşen temel enerji dönüşümü hangisidir?", d, sec(R, d, sorted({y for _, y in DON if y != d})), f"{x}: {d}.")
def kar_s(R):
    tip = R.choice(['k', 'p']); m1, m2 = R.sample([1, 2, 3, 4, 5, 6], 2); v1, v2 = R.sample([2, 3, 4, 5, 6, 8], 2)
    if tip == 'k':
        if (m1 > m2) == (v1 > v2): ac = "Kütlesi ve sürati büyük olanın kinetik enerjisi daha büyüktür."; b = "K" if m1 > m2 else "L"; d = f"{b} cisminin kinetik enerjisi daha büyüktür."
        else: raise Atla
        s = f"K cisminin kütlesi {m1} kg ve sürati {v1} m/s, L cisminin kütlesi {m2} kg ve sürati {v2} m/s'dir. Hangisi doğrudur?"
        yan = [f"{'L' if b == 'K' else 'K'} cisminin kinetik enerjisi daha büyüktür.", "İkisinin kinetik enerjisi eşittir.", "Kinetik enerji kütleye bağlı değildir."]
    else:
        if (m1 > m2) == (v1 > v2): b = "K" if m1 > m2 else "L"; ac = "Kütlesi ve yüksekliği büyük olanın çekim potansiyel enerjisi daha büyüktür."; d = f"{b} cisminin çekim potansiyel enerjisi daha büyüktür."
        else: raise Atla
        s = f"K cismi {m1} kg ve yerden {v1} m yükseklikte, L cismi {m2} kg ve yerden {v2} m yükseklikte duruyor. Hangisi doğrudur?"
        yan = [f"{'L' if b == 'K' else 'K'} cisminin çekim potansiyel enerjisi daha büyüktür.", "İkisinin enerjisi eşittir.", "Duran cisimlerin enerjisi yoktur."]
    if ('kar', s) in KUL: raise Atla
    KUL.add(('kar', s))
    return q(s, d, yan, ac)
F2 = [("Kinetik enerji", "Hareket eden cisimlerin sahip olduğu enerji"), ("Çekim potansiyel enerjisi", "Cisimlerin yerden yüksekliklerinden dolayı sahip olduğu enerji"),
      ("Esneklik potansiyel enerjisi", "Esnek cisimlerin sıkıştırıldığında ya da gerildiğinde depoladığı enerji"), ("Enerjinin korunumu", "Enerjinin yoktan var, vardan yok edilemeyip yalnızca dönüşmesi"),
      ("Mekanik enerji", "Bir cismin kinetik ve potansiyel enerjilerinin toplamı"), ("Sürtünme", "Hareketi zorlaştıran ve enerjinin bir kısmının ısıya dönüşmesine yol açan kuvvet")]
S2 = [("Kinetik enerji cismin yüksekliğine bağlı değildir.", True, ""), ("Duran bir cismin kinetik enerjisi sıfırdır.", True, ""), ("Çekim potansiyel enerjisi cismin süratine bağlıdır.", False, "kütle ve yüksekliğe bağlıdır"),
      ("Sürtünmeli ortamda mekanik enerjinin bir kısmı ısıya dönüşür.", True, ""), ("Enerji yok olabilir.", False, "yalnızca dönüşür"), ("Yay ne kadar çok sıkıştırılırsa o kadar çok enerji depolar.", True, ""),
      ("Aynı hızla giden kamyon ile otomobilden kamyonun kinetik enerjisi daha büyüktür.", True, ""), ("Yere düşen topun sekme yüksekliği her seferinde azalır; bunun nedeni sürtünme ve çarpmadır.", True, ""),
      ("Yerde duran bir taşın çekim potansiyel enerjisi en büyüktür.", False, "yer seviyesinde en küçüktür"), ("Yukarı atılan top en yüksek noktada en büyük kinetik enerjiye sahiptir.", False, "en yüksek noktada potansiyel enerjisi en büyüktür")]
K2_K = L([("Hareket hâlindeki her cisimde hangi enerji vardır?", "Kinetik enerji", ["Esneklik potansiyel enerjisi", "Kimyasal enerji yalnızca", "Hiç enerji yoktur."], "Hareket eden cismin kinetik enerjisi vardır.")])
K2_Z = L([("Sürtünmesiz bir ortamda serbest bırakılan sarkacın en alt noktadaki enerjisi için hangisi doğrudur?", "Kinetik enerjisi en büyüktür.", ["Potansiyel enerjisi en büyüktür.", "Hiç enerjisi yoktur.", "Kinetik enerjisi sıfırdır."], "En altta yükseklik en az, sürat en fazladır.")])
K2_C = L([("Sürtünmeli bir yüzeyde kayan kutu bir süre sonra duruyor. Kutunun kinetik enerjisine ne olmuştur?", "Isı enerjisine dönüşmüştür.", ["Yok olmuştur.", "Potansiyel enerjiye dönüşmüştür.", "Kutuda depolanmıştır."], "Enerji korunur; sürtünme ile ısıya dönüşür."),
          ("Bir lunapark treninde vagon ilk tepeden daha yüksek bir tepeye neden çıkamaz?", "Sürtünme nedeniyle mekanik enerjinin bir kısmı ısıya dönüşür.", ["Vagonun kütlesi artar.", "Enerji yoktan var olur.", "Kinetik enerji sabit kalır."], "Toplam mekanik enerji ilk tepedeki potansiyel enerjiyi aşamaz; üstelik sürtünme ile azalır.")])
K[2] = {
 'kolay': uret(K2_K + [gs(EN, "“{x}” örneğinde öne çıkan enerji türü hangisidir?", ekstra=["ses enerjisi"]), tn(F2, "“{t}” hangi kavramın tanımıdır?", 'f2'), don_s, dogru_s(S2, DS("Enerji"))], 15, tavan=4),
 'zor': uret(K2_Z + [gh(EN, "Aşağıdakilerden hangisi {g} örneğidir?"), don_s, kar_s, kv(F2, "“{k}” için doğru açıklama hangisidir?", 'f2k'), dogru_s(S2, YS("Enerji"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), kar_s, gh(EN, "Aşağıdakilerden hangisi {g} örneği değildir?", degil=True, ad='end'), gs({k: v for k, v in BAG.items()}, "Bir cismin “{x}” değeri arttığında hangi enerji türü kesinlikle artar?", 'bag', ekstra=["ses enerjisi", "ışık enerjisi"])], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret([is_hes, gs(IY, "“{x}” için hangisi doğrudur?", 'iyU', ekstra=["kuvvet uygulanmaz", "yalnızca enerji harcanır, kuvvet uygulanmaz"]), gs(EN, "“{x}” örneğindeki enerji türü hangisidir?", 'enU', ekstra=["ses enerjisi"]), don_s, tn(F1 + F2, "“{t}” neyin tanımıdır?", 'fU'), dogru_s(SU, DS("İş ve enerji"))], 20, tavan=4),
 'zor': uret([is_yol, is_kuv, kar_s, don_s, gh(IY, "Hangisinde {g}?", ad='iyUg'), gh(EN, "Hangisi {g} örneğidir?", ad='enUg'), kv(F1 + F2, "“{k}” nedir?", 'fkU'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret(L([("Bir vinç 500 N'luk yükü 10 m yukarı kaldırıp sonra yükü aynı yükseklikte 4 m yatay taşıyor. Vincin yüke karşı yaptığı toplam iş kaç J'dir?", "5 000 J", ["7 000 J", "2 000 J", "0 J"], "Kaldırma: 500·10 = 5 000 J; yatay taşımada kuvvet yukarı, hareket yatay olduğundan iş yapılmaz."),
                    ("Yüksekten bırakılan bir topun yere çarpmadan hemen önceki enerjisi için hangisi doğrudur? (Hava direnci önemsiz)", "Başlangıçtaki potansiyel enerjinin tamamı kinetik enerjiye dönüşmüştür.", ["Enerjisinin yarısı yok olmuştur.", "Potansiyel enerjisi en büyüktür.", "Kinetik enerjisi sıfırdır."], "Enerji korunur; yükseklik azaldıkça potansiyel enerji kinetik enerjiye dönüşür."),
                    ("Kütleleri eşit iki topdan biri 2 m, diğeri 6 m yükseklikteki raflarda duruyor. Çekim potansiyel enerjileri için hangisi doğrudur?", "6 m'deki topun enerjisi daha büyüktür.", ["2 m'deki topun enerjisi daha büyüktür.", "Eşittir.", "Duran cisimlerin enerjisi olmaz."], "Kütle eşitse yüksekliği fazla olanın potansiyel enerjisi fazladır.")]) + [is_karsi, kar_s, oncul_s(SU, 4, "İş ve enerjiyle ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("İş ve enerji"), yanlis=True), gh(EN, "Hangisi {g} örneği sayılmaz?", degil=True, ad='enUd'), is_yol], 20, tavan=4),
}
