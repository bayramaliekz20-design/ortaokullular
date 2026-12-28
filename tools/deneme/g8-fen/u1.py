# 8. sınıf Fen Bilimleri · 1. ünite: Mevsimler ve İklim
K = {}
F1 = [("Eksen eğikliği", "Dünya'nın dönme ekseninin yörünge düzlemine göre yaklaşık 23,5° eğik olması"), ("Ekinoks", "Gece ve gündüzün eşit olduğu 21 Mart ve 23 Eylül tarihleri"),
      ("Gün dönümü", "Yılın en uzun ya da en kısa gündüzünün yaşandığı 21 Haziran ve 21 Aralık tarihleri"), ("Yengeç Dönencesi", "21 Haziran'da güneş ışınlarının dik geldiği 23,5° kuzey paraleli"),
      ("Oğlak Dönencesi", "21 Aralık'ta güneş ışınlarının dik geldiği 23,5° güney paraleli"), ("Ekvator", "21 Mart ve 23 Eylül'de güneş ışınlarının öğle vakti dik geldiği 0° paraleli"),
      ("Yörünge", "Dünya'nın Güneş etrafında dolanırken izlediği yol"), ("Gölge boyu", "Güneş ışınlarının geliş açısı küçüldükçe uzayan, cismin arkasında oluşan karanlık bölgenin uzunluğu"),
      ("Birim yüzeye düşen enerji", "Işınlar dik geldikçe artan, sıcaklığı belirleyen enerji miktarı")]
G1 = {"21 Haziran (Kuzey Yarım Küre)": ["Yaz başlangıcıdır.", "En uzun gündüz yaşanır.", "Işınlar Yengeç Dönencesi'ne dik gelir."],
      "21 Aralık (Kuzey Yarım Küre)": ["Kış başlangıcıdır.", "En uzun gece yaşanır.", "Işınlar Oğlak Dönencesi'ne dik gelir."],
      "21 Mart ve 23 Eylül": ["Gece ve gündüz her yerde eşittir.", "Işınlar Ekvator'a dik gelir.", "İlkbahar ve sonbahar başlangıcıdır."]}
S1 = [("Mevsimlerin oluşmasının temel nedeni eksen eğikliği ve Dünya'nın Güneş etrafında dolanmasıdır.", True, ""), ("Mevsimler Dünya'nın Güneş'e uzaklığının değişmesiyle oluşur.", False, "uzaklık değil, eksen eğikliği belirleyicidir"),
      ("Kuzey Yarım Küre'de yaz yaşanırken Güney Yarım Küre'de kış yaşanır.", True, ""), ("Işınların geliş açısı büyüdükçe birim yüzeye düşen enerji artar.", True, ""),
      ("21 Haziran'da Kuzey Yarım Küre'de en uzun gece yaşanır.", False, "en uzun gündüz yaşanır"), ("Ekinoks tarihlerinde gece ve gündüz eşittir.", True, ""),
      ("Eksen eğikliği olmasaydı mevsimler belirgin biçimde oluşmazdı.", True, ""), ("Öğle vakti gölge boyu kışın yazdan daha kısadır.", False, "kışın daha uzundur"), ("Ekvator'da yıl boyunca sıcaklık farkı azdır.", True, ""),
      ("Türkiye'de güneş ışınları yıl içinde hiçbir zaman dik gelmez.", True, ""), ("21 Aralık'ta güneş ışınları Yengeç Dönencesi'ne dik gelir.", False, "Oğlak Dönencesi'ne dik gelir")]
K[1] = konu(F1, G1, S1, 'm', "Mevsimlerin oluşumu", ekstra=["1 Ocak", "15 Temmuz"],
  gq=("“{x}” hangi tarihe aittir?", "Aşağıdakilerden hangisi {g} tarihi için doğrudur?", "Aşağıdakilerden hangisi {g} tarihi için söylenemez?"),
  KK=[("Dünya'nın dönme ekseni yörünge düzlemine göre yaklaşık kaç derece eğiktir?", "23,5°", ["45°", "90°", "12°"], "Eksen eğikliği yaklaşık 23,5°'dir.")],
  KZ=[("Ankara'da bir öğrenci aynı çubuğun öğle vakti gölgesini 21 Haziran ve 21 Aralık'ta ölçüyor. Hangisi doğrudur?", "21 Aralık'taki gölge daha uzundur.", ["21 Haziran'daki gölge daha uzundur.", "İki gölge eşittir.", "21 Aralık'ta gölge oluşmaz."], "Kışın ışınlar daha eğik geldiği için gölge uzundur.")],
  KC=[("Dünya'nın eksen eğikliği 0° olsaydı aşağıdakilerden hangisi gerçekleşirdi?", "Yıl boyunca her yerde gece ve gündüz eşit olur, mevsimler belirgin biçimde oluşmazdı.", ["Kutuplarda sürekli yaz yaşanırdı.", "Dünya Güneş'ten uzaklaşırdı.", "Bir yıl 6 ay sürerdi."], "Eğiklik olmadan ışınların geliş açısı yıl içinde değişmez."),
      ("Ocak ayında Avustralya'da insanlar plajlarda, Türkiye'de ise kar altındadır. Bunun nedeni nedir?", "İki ülkenin farklı yarım kürelerde olması ve eksen eğikliği nedeniyle ışınları farklı açılarla alması", ["Avustralya'nın Güneş'e daha yakın olması", "Türkiye'nin denize kıyısının olmaması", "Avustralya'da gündüzün hiç bitmemesi"], "Yarım küreler zıt mevsimleri yaşar.")])
F2 = [("Hava durumu", "Kısa süreli ve dar bir alanda görülen atmosfer olayları"), ("İklim", "Geniş bir bölgede uzun yıllar boyunca gözlenen hava olaylarının ortalaması"),
      ("Meteoroloji", "Hava olaylarını inceleyen bilim dalı"), ("Klimatoloji", "İklimi inceleyen bilim dalı"), ("Klimatolog", "İklim bilimci"), ("Meteorolog", "Hava olaylarını inceleyen uzman"),
      ("Rüzgâr", "Yüksek basınç alanından alçak basınç alanına doğru olan yatay hava hareketi"), ("Yüksek basınç", "Soğuk havanın alçalarak yere yığıldığı, havanın genellikle açık olduğu alan"),
      ("Alçak basınç", "Isınan havanın yükseldiği, bulut ve yağışın görülebildiği alan"), ("Nem", "Havadaki su buharı miktarı")]
G2 = {"hava durumu": ["Yarın İstanbul'da sağanak yağış bekleniyor.", "Bugün Ankara'da hava 5 °C.", "Hafta sonu Karadeniz'de kuvvetli rüzgâr olacak.", "Öğleden sonra sis kalkacak."],
      "iklim": ["Akdeniz bölgesinde yazlar sıcak ve kurak, kışlar ılık ve yağışlıdır.", "Karadeniz kıyıları her mevsim yağış alır.", "İç Anadolu'da karasal iklim görülür.", "Ekvator çevresinde yıl boyunca sıcak ve yağışlı bir hava görülür."]}
S2 = [("Hava durumu kısa sürede değişebilir.", True, ""), ("İklim birkaç gün içinde değişir.", False, "uzun yıllar boyunca belirlenir"), ("Rüzgâr yüksek basınçtan alçak basınca doğru eser.", True, ""),
      ("Isınan hava yükselir ve alçak basınç alanı oluşturur.", True, ""), ("Yüksek basınç alanlarında genellikle hava kapalı ve yağışlıdır.", False, "genellikle açık ve kurudur"), ("Basınç farkı arttıkça rüzgârın hızı artar.", True, ""),
      ("Hava tahminleri uydular ve meteoroloji istasyonlarının verileriyle yapılır.", True, ""), ("Klimatoloji hava durumunu inceler.", False, "iklimi inceler"), ("İklim, bitki örtüsünü ve tarımı etkiler.", True, ""),
      ("Gece kara rüzgârı, gündüz deniz meltemi esmesinin nedeni karanın ve denizin farklı ısınmasıdır.", True, "")]
K[2] = konu(F2, G2, S2, 'i', "İklim ve hava hareketleri", ekstra=["mevsim", "basınç"],
  gq=("“{x}” ifadesi hangi kavramla ilgilidir?", "Aşağıdakilerden hangisi {g} ile ilgili bir ifadedir?", "Aşağıdakilerden hangisi {g} ile ilgili bir ifade değildir?"),
  KK=[("Hava olaylarını inceleyen bilim dalı hangisidir?", "Meteoroloji", ["Klimatoloji", "Jeoloji", "Astronomi"], "Meteoroloji hava olaylarını inceler.")],
  KZ=[("Gündüz kıyıda rüzgâr denizden karaya doğru eser. Bunun nedeni nedir?", "Kara daha çabuk ısınır; üzerindeki hava yükselir ve alçak basınç oluşur.", ["Deniz karadan daha çabuk ısınır.", "Karada yüksek basınç oluşur.", "Rüzgâr her zaman denizden eser."], "Rüzgâr yüksek basınçlı denizden alçak basınçlı karaya eser.")],
  KC=[("I. Yarın Rize'de yağmur bekleniyor.<br>II. Rize her mevsim bol yağış alır.<br>III. Bu sabah Erzurum'da sıcaklık −15 °C'ydi.<br>Bu ifadelerden hangileri iklimle ilgilidir?", "Yalnız II", ["I ve III", "Yalnız I", "II ve III"], "Uzun yılların ortalaması iklimi anlatır; I ve III hava durumudur."),
      ("Birbirine yakın iki şehirden A'nın basıncı yüksek, B'nin basıncı alçaktır. Basınç farkı artarsa ne olur?", "Rüzgâr A'dan B'ye doğru daha hızlı eser.", ["Rüzgâr B'den A'ya doğru eser.", "Rüzgâr durur.", "İki şehirde de yağış kesilir."], "Rüzgâr yüksek basınçtan alçak basınca eser; fark arttıkça hızlanır.")])
SU = S1 + S2 + [("Mevsimler bütün gezegenlerde aynı sürede yaşanır.", False, "her gezegenin yörünge süresi ve eksen eğikliği farklıdır")]
U = unite([(F1, G1), (F2, G2)], SU, "Mevsimler ve iklim", ekstra=["deprem", "gel-git"],
  UC=[("Kuzey Yarım Küre'de 21 Aralık'tan 21 Haziran'a kadar geçen sürede aşağıdakilerden hangisi gerçekleşir?", "Gündüz süresi giderek uzar.", ["Gece süresi giderek uzar.", "Öğle vakti gölge boyları uzar.", "Işınların geliş açısı giderek küçülür."], "Kıştan yaza geçerken ışınlar dikleşir, gündüzler uzar, gölgeler kısalır.")])
