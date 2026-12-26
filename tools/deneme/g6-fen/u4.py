# 6. sınıf Fen Bilimleri · 4. ünite: Işığın Yansıması ve Renkler
K = {}

# ---------------- K1 Yansıma ve aynalar ----------------
def k1_aci(R):
    a = R.randint(10, 80)
    return q(f"Düz aynaya gelen ışın ile normal arasındaki açı {a}° ise yansıyan ışın ile normal arasındaki açı kaç derecedir?", f"{a}°", sec(R, f"{a}°", [f"{90 - a}°", f"{180 - a}°", f"{2 * a}°", f"{a + 10}°"]), f"Gelme açısı yansıma açısına eşittir: {a}°.")
def k1_yuzey(R):
    b = R.randint(10, 80)
    return q(f"Düz aynaya gelen ışın ile ayna yüzeyi arasındaki açı {b}° ise yansıma açısı kaç derecedir?", f"{90 - b}°", sec(R, f"{90 - b}°", [f"{b}°", f"{180 - b}°", f"{2 * b}°", f"{90 + b}°"]), f"Açılar normale göre ölçülür: gelme açısı 90° − {b}° = {90 - b}°; yansıma açısı da {90 - b}°.")
def k1_arasi(R):
    a = R.randint(10, 80)
    return q(f"Düz aynada gelme açısı {a}° olan bir ışının gelen ışın ile yansıyan ışın arasındaki açısı kaç derecedir?", f"{2 * a}°", sec(R, f"{2 * a}°", [f"{a}°", f"{90 - a}°", f"{180 - 2 * a}°", f"{2 * a + 10}°"]), f"Gelme {a}° + yansıma {a}° = {2 * a}°.")
def k1_ters(R):
    t = R.choice(range(20, 161, 10))
    return q(f"Düz aynada gelen ışın ile yansıyan ışın arasındaki açı {t}° ise gelme açısı kaç derecedir?", f"{t // 2}°", sec(R, f"{t // 2}°", [f"{t}°", f"{90 - t // 2}°", f"{180 - t}°", f"{t // 2 + 10}°"]), f"Gelme ve yansıma açıları eşit: {t}° ÷ 2 = {t // 2}°.")
def k1_uzak(R):
    d = R.randint(1, 9) * R.choice([10, 20, 50]); m = R.randint(1, 4) * 10
    if m >= d: raise Atla
    return q(f"Düz bir aynanın {d} cm önünde duran bir öğrenci aynaya {m} cm yaklaşıyor. Öğrenci ile görüntüsü arasındaki uzaklık kaç cm olur?", str(2 * (d - m)), sec(R, 2 * (d - m), [d - m, 2 * d, 2 * d - m, d + m, 2 * (d + m)]),
             f"Yeni uzaklık {d} − {m} = {d - m} cm; görüntü de aynanın {d - m} cm arkasında. Toplam {2 * (d - m)} cm.")
AY = {"Düz ayna": ["Banyo aynası", "Kuaför aynası", "Prova kabini aynası", "Periskop içindeki aynalar"], "Çukur ayna": ["Araba farlarının arkasındaki yansıtıcı", "Diş hekiminin muayene aynası", "Makyaj aynası (büyüten)", "El fenerinin yansıtıcısı", "Güneş ocağı"],
      "Tümsek ayna": ["Araçların yan (dikiz) aynaları", "Keskin virajlardaki trafik aynaları", "Mağazalardaki güvenlik aynaları", "Otopark çıkış aynaları"]}
F1 = [("Yansıma", "Işığın bir yüzeye çarpıp geri dönmesi"), ("Düzgün yansıma", "Pürüzsüz yüzeylerde paralel gelen ışınların paralel yansıması"),
      ("Dağınık yansıma", "Pürüzlü yüzeylerde paralel gelen ışınların farklı yönlere yansıması"), ("Normal", "Işığın çarptığı noktada yüzeye dik olarak çizilen hayalî çizgi"),
      ("Gelme açısı", "Gelen ışın ile normal arasındaki açı"), ("Yansıma açısı", "Yansıyan ışın ile normal arasındaki açı"), ("Görüntü", "Aynada görülen, cismin yansıması sonucu oluşan şekil")]
S1 = [("Gelme açısı yansıma açısına eşittir.", True, ""), ("Gelen ışın, yansıyan ışın ve normal aynı düzlemdedir.", True, ""), ("Dağınık yansımada yansıma kuralları geçerli değildir.", False, "her ışın için kurallar geçerlidir"),
      ("Düz aynada görüntü cisimle aynı büyüklüktedir.", True, ""), ("Düz aynada sağ ve sol yer değiştirmiş görünür.", True, ""), ("Tümsek aynalar görüş alanını daraltır.", False, "genişletir"),
      ("Çukur aynalar ışığı bir noktada toplayabilir.", True, ""), ("Pürüzsüz yüzeylerde dağınık yansıma olur.", False, "düzgün yansıma olur"), ("Açılar ayna yüzeyine göre ölçülür.", False, "normale göre ölçülür"),
      ("Düz aynada görüntünün aynaya uzaklığı cismin aynaya uzaklığına eşittir.", True, ""), ("Tümsek aynada görüntü cisimden küçük görünür.", True, "")]
K1_K = L([("Işığın bir yüzeye çarparak geri dönmesine ne ad verilir?", "Yansıma", ["Soğurulma", "Kırılma", "Gölge"], "Yansıma."),
          ("Araçların yan aynalarında hangi ayna türü kullanılır?", "Tümsek ayna", ["Düz ayna", "Çukur ayna", "Hiçbiri"], "Tümsek ayna geniş görüş alanı sağlar.")])
K1_Z = L([("Durgun göl yüzeyinde ağaçların görüntüsünün net görülmesi hangi yansımaya örnektir?", "Düzgün yansıma", ["Dağınık yansıma", "Soğurulma", "Kırılma"], "Durgun su pürüzsüz bir yüzey gibi davranır."),
          ("Sınıftaki herkesin tahtayı her yerden görebilmesi hangi olayla açıklanır?", "Dağınık yansıma", ["Düzgün yansıma", "Soğurma", "Işığın kırılması"], "Pürüzlü yüzeyden ışık her yöne yansır.")])
K1_C = L([("Bir ışın birbirine dik iki düz aynadan art arda yansıyor. Son yansıyan ışın ilk gelen ışına göre nasıl ilerler?", "Paralel ve ters yönde", ["Aynı yönde", "Dik olarak", "Rastgele"], "Dik aynalar ışını geldiği yöne paralel olarak geri gönderir (köşe yansıtıcı)."),
          ("Ambulansların önüne “AMBULANS” yazısının ters yazılmasının nedeni nedir?", "Öndeki sürücüler dikiz aynasında yazıyı düz okuyabilsin diye", ["Daha dikkat çekici olsun diye", "Yazı daha az yer kaplasın diye", "Gece parlasın diye"], "Düz aynada sağ-sol yer değiştirir.")])
K[1] = {
 'kolay': uret(K1_K + [k1_aci, k1_arasi, tanim_s(F1, bol=(0, 4)), gs(AY, "“{x}” için hangi ayna türü kullanılır?", ekstra=["Prizma"])], 15, tavan=4),
 'zor': uret(K1_Z + [k1_yuzey, k1_ters, k1_uzak, gh(AY, "Aşağıdakilerden hangisinde {g} kullanılır?"), dogru_s(S1, DS("Işığın yansıması"))], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_uzak, k1_yuzey, oncul_s(S1), dogru_s(S1, YS("Yansıma ve aynalar"), yanlis=True), kavram_s(F1)], 15, tavan=3),
}

# ---------------- K2 Soğurma ve renkler ----------------
def renk_s(R):
    c = R.choice(["kırmızı", "yeşil", "mavi"]); isik = R.choice(["beyaz", c])
    gor = c
    return q(f"{c.capitalize()} bir elma {isik} ışık altında hangi renkte görünür?", gor, sec(R, gor, ["siyah", "beyaz", "sarı"] + [x for x in ["kırmızı", "yeşil", "mavi"] if x != c]), f"Cisim kendi rengindeki ışığı yansıtır; {isik} ışıkta {c} ışık bulunduğu için {gor} görünür.")
def siyah_s(R):
    c, l = R.sample(["kırmızı", "yeşil", "mavi"], 2)
    return q(f"{c.capitalize()} renkli bir kalem yalnızca {l} ışıkla aydınlatılan karanlık bir odada hangi renkte görünür?", "siyah", sec(R, "siyah", [c, l, "beyaz", "sarı"]), f"{c.capitalize()} cisim {l} ışığı soğurur, yansıtacak {c} ışık yoktur; siyah görünür.")
def beyaz_s(R):
    l = R.choice(["kırmızı", "yeşil", "mavi", "sarı"])
    return q(f"Beyaz bir kâğıt {l} ışık altında hangi renkte görünür?", l, sec(R, l, ["beyaz", "siyah"] + [x for x in ["kırmızı", "yeşil", "mavi", "sarı"] if x != l]), f"Beyaz cisim üzerine düşen bütün ışıkları yansıtır; {l} ışıkta {l} görünür.")
def gor(c, l):
    if c == "siyah": return "siyah"
    if c == "beyaz": return l
    return c if l in (c, "beyaz") else "siyah"
def karma_s(R):
    c1, c2 = R.sample(["kırmızı", "yeşil", "mavi", "beyaz", "siyah"], 2); l = R.choice(["kırmızı", "yeşil", "mavi"]); a, b = R.sample(["şapka", "eldiven", "atkı", "çanta", "ayakkabı", "tişört"], 2)
    d = f"{a.capitalize()} {gor(c1, l)}, {b} {gor(c2, l)}"
    al = [f"{a.capitalize()} {x}, {b} {y}" for x in ["kırmızı", "yeşil", "mavi", "beyaz", "siyah"] for y in ["kırmızı", "yeşil", "mavi", "beyaz", "siyah"] if (x, y) != (gor(c1, l), gor(c2, l))]
    yak = [f"{a.capitalize()} {c1}, {b} {c2}", f"{a.capitalize()} {l}, {b} {l}", f"{a.capitalize()} siyah, {b} siyah"]
    return q(f"Karanlık bir odada {c1} bir {a} ile {c2} bir {b} yalnızca {l} ışıkla aydınlatılıyor. Bu eşyalar hangi renklerde görünür?", d, sec(R, d, [y for y in yak if y != d] + R.sample(al, 4)),
             f"Renkli cisim yalnızca kendi rengindeki ışığı yansıtır, beyaz cisim gelen ışığın rengini alır, siyah cisim hepsini soğurur: {d}.")
SG = {"Koyu renkli (siyah) yüzey": ["Işığı daha çok soğurur.", "Güneş altında daha çabuk ısınır.", "Güneş kolektörlerinin boyandığı renktir.", "Kışın tercih edilen giysi rengidir."],
      "Açık renkli (beyaz) yüzey": ["Işığı daha çok yansıtır.", "Güneş altında daha geç ısınır.", "Sıcak bölgelerde evlerin boyandığı renktir.", "Yazın tercih edilen giysi rengidir."]}
F2 = [("Soğurma", "Işığın bir maddeye çarptığında madde tarafından tutulması"), ("Beyaz ışık", "Gökkuşağı renklerinin hepsini içeren ışık"),
      ("Prizma", "Beyaz ışığı renklerine ayıran saydam cisim"), ("Gökkuşağı", "Güneş ışığının yağmur damlalarında renklerine ayrılmasıyla oluşan görüntü"),
      ("Güneş kolektörü", "Güneş ışığını soğurarak suyu ısıtan düzenek"), ("Güneş paneli (pil)", "Güneş ışığını doğrudan elektrik enerjisine dönüştüren düzenek")]
S2 = [("Beyaz ışık farklı renklerdeki ışıkların karışımıdır.", True, ""), ("Siyah cisimler bütün ışıkları yansıtır.", False, "bütün ışıkları soğurur"), ("Beyaz cisimler bütün ışıkları yansıtır.", True, ""),
      ("Bir cisim kendi rengindeki ışığı yansıtır.", True, ""), ("Koyu renkli yüzeyler açık renkli yüzeylere göre daha çabuk ısınır.", True, ""),
      ("Soğurulan ışık ısı enerjisine dönüşebilir.", True, ""), ("Kırmızı bir cisim mavi ışık altında kırmızı görünür.", False, "siyah görünür"),
      ("Güneş panelleri ışık enerjisini elektrik enerjisine dönüştürür.", True, ""), ("Prizma beyaz ışığı renklerine ayırır.", True, ""),
      ("Yazın siyah giysi giymek serin tutar.", False, "siyah ışığı soğurup ısınır")]
K2_K = L([("Beyaz ışığı renklerine ayıran saydam cisim hangisidir?", "Prizma", ["Düz ayna", "Tümsek ayna", "Tahta blok"], "Prizma ışığı kırarak renklerine ayırır."),
          ("Bütün ışıkları soğuran cisim hangi renkte görünür?", "Siyah", ["Beyaz", "Kırmızı", "Mavi"], "Hiç ışık yansıtmayan cisim siyah görünür.")])
K2_Z = L([("Sıcak iklimlerde evlerin dış cephelerinin genellikle beyaza boyanmasının nedeni nedir?", "Beyaz renk ışığı yansıtarak evin daha az ısınmasını sağlar.", ["Beyaz boya daha ucuzdur.", "Beyaz renk ışığı soğurur.", "Beyaz renk gece parlar."], "Açık renkler ışığı yansıtır."),
          ("Güneş enerjili su ısıtıcılarındaki kolektörlerin iç yüzeyi neden siyaha boyanır?", "Siyah renk ışığı daha çok soğurarak suyun daha iyi ısınmasını sağlar.", ["Siyah renk ışığı yansıtır.", "Siyah boya paslanmayı önler.", "Siyah renk suyu soğutur."], "Soğurulan ışık ısıya dönüşür.")])
K2_C = L([("Bir sahnede yeşil ışık altında duran bir oyuncunun kırmızı şapkası ve beyaz tişörtü hangi renklerde görünür?", "Şapka siyah, tişört yeşil", ["Şapka kırmızı, tişört beyaz", "Şapka yeşil, tişört siyah", "Şapka siyah, tişört beyaz"], "Kırmızı cisim yeşili soğurur; beyaz cisim yeşili yansıtır."),
          ("Aynı sürede güneşte bırakılan siyah, beyaz ve gri üç özdeş kutudaki suyun sıcaklıkları için hangisi beklenir?", "Siyah > gri > beyaz", ["Beyaz > gri > siyah", "Hepsi eşit", "Gri > siyah > beyaz"], "Koyu renk daha çok ışık soğurur ve daha çok ısınır.")])
K[2] = {
 'kolay': uret(K2_K + [renk_s, beyaz_s, tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Işığın soğurulması"))], 15, tavan=4),
 'zor': uret(K2_Z + [siyah_s, beyaz_s, gs(SG, "“{x}” hangi yüzey için söylenebilir?", ekstra=["Her ikisi için de", "Hiçbiri için"]), kavram_s(F2), dogru_s(S2, YS("Işık ve renkler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [siyah_s, karma_s, oncul_s(S2), oncul_s(S2, 4), gh(SG, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Işığın çarptığı noktada yüzeye dik çizilen hayalî çizgiye ne denir?", "Normal", ["Işın", "Ayna", "Prizma"], "Açılar normale göre ölçülür."),
                  ("Beyaz bir cisim üzerine düşen ışıkları ne yapar?", "Hepsini yansıtır.", ["Hepsini soğurur.", "Yalnızca kırmızıyı yansıtır.", "Işığı yok eder."], "Beyaz cisimler bütün renkleri yansıtır.")]) +
               [k1_aci, k1_arasi, renk_s, beyaz_s, gs(AY, "“{x}” hangi ayna türüyle yapılır?", 'ayU', ekstra=["Prizma"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU')], 20, tavan=3),
 'zor': uret([k1_yuzey, k1_ters, k1_uzak, siyah_s, gh(AY, "Hangisinde {g} kullanılması uygundur?", ad='ghU'), gh(SG, "Hangisi {g} için doğrudur?", ad='sgU'), oncul_s(SU, 3, "Işıkla ilgili verilenlerden hangileri doğrudur?")], 20, tavan=3),
 'cokzor': uret(L([("Bir öğrenci kırmızı filtre takılmış bir el feneriyle mavi bir kitabı ve beyaz bir defteri aydınlatıyor. Kitap ve defter hangi renkte görünür?", "Kitap siyah, defter kırmızı", ["Kitap mavi, defter beyaz", "İkisi de kırmızı", "Kitap mor, defter kırmızı"], "Mavi cisim kırmızıyı soğurur; beyaz cisim kırmızıyı yansıtır.")]) +
                [k1_uzak, k1_yuzey, karma_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(SG, "Hangisi {g} için doğru değildir?", degil=True, ad='sgUd'), dogru_s(SU, YS("Işık"), yanlis=True)], 20, tavan=3),
}
