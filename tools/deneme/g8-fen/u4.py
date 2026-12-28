# 8. sınıf Fen Bilimleri · 4. ünite: Madde ve Endüstri
K = {}
F1 = [("Periyodik sistem", "Elementlerin artan atom numaralarına göre sıralandığı tablo"), ("Periyot", "Periyodik sistemdeki yatay sıralar"), ("Grup", "Periyodik sistemdeki düşey sütunlar"),
      ("Atom numarası", "Bir atomdaki proton sayısı"), ("Metaller", "Parlak, işlenebilen, ısı ve elektriği iyi ileten elementler"), ("Ametaller", "Mat, kırılgan, ısı ve elektriği iyi iletmeyen elementler (karbon grafit hariç)"),
      ("Yarı metaller", "Hem metal hem ametal özelliği gösteren elementler"), ("Soy gazlar", "8A grubundaki, kararlı yapıda olan ve tepkimeye girmeye isteksiz elementler"), ("Mendeleyev", "Elementleri benzer özelliklerine göre gruplayarak periyodik tabloyu geliştiren bilim insanı"),
      ("Moseley", "Elementleri atom numaralarına göre sıralayan bilim insanı")]
G1 = {"metal": ["Demir (Fe)", "Bakır (Cu)", "Alüminyum (Al)", "Sodyum (Na)", "Magnezyum (Mg)"], "ametal": ["Oksijen (O)", "Azot (N)", "Kükürt (S)", "Karbon (C)", "Klor (Cl)"],
      "yarı metal": ["Silisyum (Si)", "Bor (B)", "Germanyum (Ge)"], "soy gaz": ["Helyum (He)", "Neon (Ne)", "Argon (Ar)"]}
def per(R):
    z = R.randint(1, 18); p = 1 if z <= 2 else (2 if z <= 10 else 3)
    if ('pr', z) in KUL: raise Atla
    KUL.add(('pr', z))
    return q(f"Atom numarası {z} olan element periyodik sistemin kaçıncı periyodundadır?", f"{p}. periyot", sec(R, f"{p}. periyot", ["1. periyot", "2. periyot", "3. periyot", "4. periyot"]), "İlk 20 element: 1. periyotta 2, 2. ve 3. periyotta 8'er element bulunur.")
S1 = [("Periyodik sistemde 7 periyot vardır.", True, ""), ("Aynı gruptaki elementlerin kimyasal özellikleri benzerdir.", True, ""), ("Metaller ısı ve elektriği iyi iletmez.", False, "iyi iletir"),
      ("Soy gazlar periyodik sistemin en sağında bulunur.", True, ""), ("Ametaller tel ve levha hâline getirilebilir.", False, "kırılgandırlar"), ("Periyodik sistemde elementler atom numarasına göre dizilir.", True, ""),
      ("Hidrojen bir metaldir.", False, "ametaldir; 1A grubunda yer alsa da metal değildir"), ("Yarı metaller yarı iletken olarak elektronik sanayisinde kullanılır.", True, ""), ("Metallerin çoğu oda sıcaklığında katıdır.", True, ""),
      ("Periyodik sistemde 18 grup vardır.", True, "")]
K[1] = konu(F1, G1, S1, 'ps', "Periyodik sistem", ekstra=["bileşik"], ekk=[per], ekz=[per],
  gq=("{x} elementi hangi sınıftadır?", "Aşağıdaki elementlerden hangisi {g} sınıfındadır?", "Aşağıdaki elementlerden hangisi {g} sınıfında değildir?"))
F2 = [("Fiziksel değişim", "Maddenin yalnızca dış görünüşünün değiştiği, kimliğinin değişmediği değişim"), ("Kimyasal değişim", "Maddenin kimliğinin değiştiği, yeni madde oluşan değişim"),
      ("Kimyasal tepkime", "Maddelerin etkileşerek yeni maddelere dönüştüğü olay"), ("Girenler (reaktifler)", "Kimyasal tepkimeye giren maddeler"), ("Ürünler", "Kimyasal tepkime sonucunda oluşan maddeler"),
      ("Kütlenin korunumu", "Kimyasal tepkimelerde girenlerin toplam kütlesinin ürünlerin toplam kütlesine eşit olması"), ("Yanma tepkimesi", "Bir maddenin oksijenle tepkimeye girerek ısı ve ışık açığa çıkarması"),
      ("Çökelme tepkimesi", "Çözeltiler karıştırıldığında suda çözünmeyen katı oluşması"), ("Lavoisier", "Kütlenin korunumu yasasını ortaya koyan bilim insanı")]
G2 = {"fiziksel değişim": ["Buzun erimesi", "Kâğıdın yırtılması", "Şekerin suda çözünmesi", "Camın kırılması", "Suyun buharlaşması"],
      "kimyasal değişim": ["Kâğıdın yanması", "Demirin paslanması", "Sütten yoğurt yapılması", "Elmanın kararması", "Hamurun mayalanması"]}
def kutle(R):
    a, b = R.randint(5, 40), R.randint(5, 40); tip = R.choice(['ürün', 'giren'])
    if tip == 'ürün':
        return q(f"Bir kimyasal tepkimede {a} g A maddesi ile {b} g B maddesi tamamen tepkimeye girerek yalnızca C maddesini oluşturuyor. Oluşan C kaç gramdır?", f"{a + b} g", sec(R, f"{a + b} g", [f"{abs(a - b)} g", f"{a * b} g", f"{a + b + 5} g", f"{max(a, b)} g"]), f"Kütle korunur: {a} + {b} = {a + b} g.")
    c = a + b
    return q(f"A + B → C tepkimesinde {a} g A ile yeterince B tepkimeye girerek {c} g C oluşuyor. Tepkimeye giren B kaç gramdır?", f"{b} g", sec(R, f"{b} g", [f"{c} g", f"{a} g", f"{c + a} g", f"{b + 5} g"]), f"{c} − {a} = {b} g.")
S2 = [("Kimyasal tepkimelerde kütle korunur.", True, ""), ("Fiziksel değişimlerde yeni madde oluşur.", False, "yeni madde oluşmaz"), ("Paslanma kimyasal bir değişimdir.", True, ""),
      ("Hâl değişimleri fiziksel değişimdir.", True, ""), ("Kimyasal tepkimelerde atom sayısı ve türü değişir.", False, "atomların sayısı ve türü korunur, düzenleri değişir"), ("Renk değişimi, gaz çıkışı kimyasal değişim belirtisi olabilir.", True, ""),
      ("Yanma tepkimesi için oksijen gereklidir.", True, ""), ("Şekerin suda çözünmesi kimyasal değişimdir.", False, "fizikseldir"), ("Açık kapta yapılan yanma deneyinde kütle azalmış görünebilir çünkü gaz ürünler kaçar.", True, "")]
K[2] = konu(F2, G2, S2, 'fk', "Fiziksel ve kimyasal değişimler", ekstra=["çekirdek değişimi", "mekanik değişim"], ekz=[kutle], ekc=[kutle], ekk=[kutle],
  gq=("“{x}” hangi tür değişimdir?", "Aşağıdakilerden hangisi {g}dir?", "Aşağıdakilerden hangisi {g} değildir?"))
F3 = [("Asit", "Suda çözündüğünde ortama H⁺ iyonu veren madde"), ("Baz", "Suda çözündüğünde ortama OH⁻ iyonu veren madde"), ("pH", "Bir çözeltinin asitlik ya da bazlık derecesini gösteren 0–14 arası ölçek"),
      ("Nötr", "pH değeri 7 olan, asidik ya da bazik olmayan durum"), ("Turnusol kâğıdı", "Asitte kırmızıya, bazda maviye dönen ayıraç"), ("Nötralleşme", "Asit ile bazın tepkimeye girerek tuz ve su oluşturması"),
      ("İndikatör (ayıraç)", "Asit ve bazları renk değişimiyle ayırt etmeye yarayan madde"), ("Asit yağmuru", "Havaya karışan kükürt ve azot oksitlerin yağmur suyuyla birleşmesiyle oluşan asidik yağış"),
      ("Mor lahana suyu", "Doğal bir indikatör olarak kullanılabilen bitkisel çözelti")]
G3 = {"asidik": ["Limon suyu", "Sirke", "Mide öz suyu", "Domates suyu", "Portakal suyu"], "bazik": ["Sabunlu su", "Çamaşır suyu", "Diş macunu", "Kabartma tozu çözeltisi", "Lavabo açıcı"], "nötr": ["Saf su", "Tuzlu su (yemek tuzu çözeltisi)", "Şekerli su"]}
def ph(R):
    p = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 7])
    if ('ph', p) in KUL: raise Atla
    KUL.add(('ph', p)); v = "Asidik" if p < 7 else ("Bazik" if p > 7 else "Nötr")
    return q(f"pH değeri {p} olan bir çözelti için hangisi doğrudur?", v, [x for x in ["Asidik", "Bazik", "Nötr", "Hem asidik hem bazik"] if x != v], "pH < 7 asidik, pH = 7 nötr, pH > 7 baziktir.")
S3 = [("Asitlerin tadı ekşidir.", True, ""), ("Bazlar mavi turnusolü kırmızıya çevirir.", False, "kırmızı turnusolü maviye çevirir"), ("Bazların suda çözeltileri ele kayganlık hissi verir.", True, ""),
      ("pH değeri küçüldükçe asitlik artar.", True, ""), ("Asit ve bazlar tanımadığımız durumlarda tadılarak ayırt edilebilir.", False, "asla tadılmaz, koklanmaz, dokunulmaz"), ("Asitler bazı metalleri aşındırır.", True, ""),
      ("Asit yağmurları tarihi yapılara ve ormanlara zarar verir.", True, ""), ("pH = 7 olan çözelti baziktir.", False, "nötrdür"), ("Mide ekşimesinde bazik özellikteki ilaçlar kullanılabilir.", True, "")]
K[3] = konu(F3, G3, S3, 'ab', "Asitler ve bazlar", ekstra=["tuz"], ekk=[ph], ekz=[ph], ekc=[ph],
  gq=("“{x}” hangi özelliktedir?", "Aşağıdakilerden hangisi {g} özellik gösterir?", "Aşağıdakilerden hangisi {g} özellik göstermez?"))
F4 = [("Isı", "Sıcaklıkları farklı maddeler arasında aktarılan enerji"), ("Sıcaklık", "Maddedeki taneciklerin ortalama hareket enerjisinin göstergesi"), ("Öz ısı", "1 g maddenin sıcaklığını 1 °C artırmak için gereken ısı"),
      ("Erime", "Katının ısı alarak sıvı hâle geçmesi"), ("Donma", "Sıvının ısı vererek katı hâle geçmesi"), ("Buharlaşma", "Sıvının her sıcaklıkta yüzeyden gaz hâline geçmesi"),
      ("Kaynama", "Sıvının belirli bir sıcaklıkta her yerinden gaz hâline geçmesi"), ("Yoğuşma", "Gazın ısı vererek sıvı hâle geçmesi"), ("Süblimleşme", "Katının doğrudan gaz hâline geçmesi"),
      ("Kırağılaşma", "Gazın doğrudan katı hâle geçmesi"), ("Kalorimetre kabı", "Isı alışverişini ölçmede kullanılan yalıtılmış kap")]
G4 = {"ısı alan hâl değişimi": ["Erime", "Buharlaşma", "Kaynama", "Süblimleşme"], "ısı veren hâl değişimi": ["Donma", "Yoğuşma", "Kırağılaşma"]}
def isi(R):
    m = R.randint(1, 10) * 50; c = R.choice([(1, "su"), (0.5, "zeytinyağı"), (0.9, "alüminyum"), (0.45, "demir")]); dt = R.randint(2, 8) * 5
    Q = m * c[0] * dt
    if Q != int(Q): raise Atla
    Q = int(Q)
    return q(f"{m} g {c[1]}ın sıcaklığını {dt} °C artırmak için kaç kalori ısı gerekir? (Öz ısı: {ond(c[0])} cal/g·°C, Q = m · c · ΔT)", f"{sayi(Q)} cal", sec(R, f"{sayi(Q)} cal", [f"{sayi(m * dt)} cal" if c[0] != 1 else f"{sayi(Q * 2)} cal", f"{sayi(int(Q / 2))} cal", f"{sayi(Q + m)} cal", f"{sayi(m + dt)} cal"]), f"Q = {m} · {ond(c[0])} · {dt} = {sayi(Q)} cal.")
S4 = [("Hâl değişimi sırasında saf maddelerin sıcaklığı sabit kalır.", True, ""), ("Isı ve sıcaklık aynı kavramdır.", False, "ısı enerjidir, sıcaklık ölçülen büyüklüktür"), ("Öz ısısı büyük olan madde geç ısınır, geç soğur.", True, ""),
      ("Isı her zaman soğuk maddeden sıcak maddeye geçer.", False, "sıcaktan soğuğa geçer"), ("Erime sırasında madde ısı alır.", True, ""), ("Öz ısı maddeler için ayırt edici bir özelliktir.", True, ""),
      ("Kaynama noktası dış basınca bağlıdır.", True, ""), ("Yoğuşma sırasında madde ısı alır.", False, "ısı verir"), ("Kıyı bölgelerinde gece-gündüz sıcaklık farkı suyun öz ısısının büyük olması nedeniyle azdır.", True, "")]
K[4] = konu(F4, G4, S4, 'is', "Maddenin ısı ile etkileşimi", ekstra=["hâl değişimi değildir", "kimyasal değişim"], ekz=[isi], ekc=[isi],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi {g}dir?", "Aşağıdakilerden hangisi {g} değildir?"))
F5 = [("Kimya endüstrisi", "Ham maddeleri kimyasal süreçlerle işleyerek ürün üreten sanayi kolu"), ("Petrokimya", "Petrol ve doğal gazdan plastik, lastik gibi ürünler üreten sanayi"), ("Gübre sanayisi", "Tarımda kullanılan gübreleri üreten sanayi"),
      ("İlaç sanayisi", "Sağlık için ilaç ve aşı üreten sanayi"), ("Bor", "Türkiye'nin dünya rezervlerinin büyük bölümüne sahip olduğu yarı metal"), ("Kimya mühendisi", "Kimyasal üretim süreçlerini tasarlayan ve yöneten meslek sahibi"),
      ("Ham madde", "Üretimde işlenerek ürüne dönüştürülen doğal kaynak"), ("Geri kazanım", "Atık maddelerin yeniden işlenerek ekonomiye kazandırılması")]
G5 = {"kimya endüstrisi ürünü": ["Deterjan", "Plastik", "Boya", "Yapay gübre", "İlaç"], "kimya sektöründe çalışan meslek": ["Kimya mühendisi", "Kimyager", "Eczacı", "Metalurji mühendisi"]}
S5 = [("Türkiye dünya bor rezervlerinin büyük bölümüne sahiptir.", True, ""), ("Kimya endüstrisi yalnızca ilaç üretir.", False, "plastik, gübre, boya, deterjan gibi pek çok ürün üretir"), ("Petrokimya ürünleri arasında plastikler yer alır.", True, ""),
      ("Kimya endüstrisi ülke ekonomisine katkı sağlar.", True, ""), ("Kimyasal atıkların doğaya bırakılması zararsızdır.", False, "çevreye zarar verir"), ("Bor; cam, seramik ve deterjan üretiminde kullanılır.", True, ""),
      ("Kimya endüstrisinde iş güvenliği kurallarına uymak önemlidir.", True, ""), ("Kimya mühendisleri üretim süreçlerinde görev alır.", True, ""), ("Türkiye'de kimya endüstrisi hiç ihracat yapmaz.", False, "kimya ürünleri önemli ihracat kalemleridir"),
      ("Ham maddelerin işlenmeden satılması ekonomiye daha çok katkı sağlar.", False, "işlenerek katma değer kazandırılması daha çok katkı sağlar"), ("Bor ham madde olarak satılmak yerine işlenmiş ürünlere dönüştürülmelidir.", True, "")]
K[5] = konu(F5, G5, S5, 'ke', "Türkiye'de kimya endüstrisi", ekstra=["tarım ürünü", "maden"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?"))
SU = S1 + S2 + S3 + S4 + S5
U = unite([(F1, G1), (F2, G2), (F3, G3), (F4, G4), (F5, G5)], SU, "Madde ve endüstri", ekstra=["canlı"], ek=[per, kutle, ph, isi])
