# 8. sınıf Fen Bilimleri · 7. ünite: Elektrik Yükleri ve Elektrik Enerjisi
K = {}
F1 = [("Elektriklenme", "Cisimlerin yük dengesinin bozularak elektrik yükü kazanması"), ("Sürtünme ile elektriklenme", "İki cismin birbirine sürtünmesiyle elektron alışverişi yapması"), ("Dokunma ile elektriklenme", "Yüklü bir cismin nötr ya da yüklü bir cisme dokunarak yük aktarması"),
      ("Etki ile elektriklenme", "Yüklü bir cismin dokunmadan yaklaştırılarak başka bir cismin yüklerini kutuplaması"), ("Proton", "Atom çekirdeğinde bulunan, pozitif yüklü tanecik"), ("Elektron", "Çekirdek etrafında bulunan, negatif yüklü ve yer değiştirebilen tanecik"),
      ("Nötr cisim", "Proton ve elektron sayıları eşit olan cisim"), ("Pozitif yüklü cisim", "Proton sayısı elektron sayısından fazla olan cisim"), ("Negatif yüklü cisim", "Elektron sayısı proton sayısından fazla olan cisim"),
      ("İletken", "Elektrik yüklerinin üzerinde kolayca hareket edebildiği madde"), ("Yalıtkan", "Elektrik yüklerinin üzerinde hareket edemediği madde")]
G1 = {"iletken madde": ["Bakır", "Demir", "Alüminyum", "Tuzlu su", "Grafit"], "yalıtkan madde": ["Plastik", "Cam", "Lastik", "Kuru tahta", "Porselen"]}
def yuk(R):
    p = R.randint(5, 30); e = R.randint(5, 30)
    if p == e: v = "Nötr"
    else: v = "Pozitif (+) yüklü" if p > e else "Negatif (−) yüklü"
    if ('yk', p, e) in KUL: raise Atla
    KUL.add(('yk', p, e))
    return q(f"{p} proton ve {e} elektronu bulunan bir cismin elektrik yükü durumu nedir?", v, [x for x in ["Nötr", "Pozitif (+) yüklü", "Negatif (−) yüklü", "Hem pozitif hem negatif yüklü"] if x != v], "Proton fazlaysa pozitif, elektron fazlaysa negatif, eşitse nötrdür.")
def etk(R):
    a, b = R.choice(['+', '−']), R.choice(['+', '−', 'nötr'])
    if ('et', a, b) in KUL: raise Atla
    KUL.add(('et', a, b))
    v = "Birbirini çeker" if b == 'nötr' or a != b else "Birbirini iter"
    return q(f"{a} yüklü bir cisim {b if b == 'nötr' else b + ' yüklü'} bir cisme yaklaştırılırsa ne olur?", v, [x for x in ["Birbirini çeker", "Birbirini iter", "Hiçbir etkileşim olmaz", "Cisimlerin yükü yok olur"] if x != v], "Aynı yükler iter, zıt yükler çeker; yüklü cisim nötr cismi çeker.")
S1 = [("Aynı cins yükler birbirini iter.", True, ""), ("Elektriklenmede protonlar yer değiştirir.", False, "yalnızca elektronlar yer değiştirir"), ("Yüklü bir cisim nötr bir cismi çeker.", True, ""),
      ("Sürtünme ile elektriklenmede cisimler zıt yüklerle yüklenir.", True, ""), ("Dokunma ile elektriklenmede cisimler zıt cins yükle yüklenir.", False, "aynı cins yükle yüklenir"), ("Elektron alan cisim negatif yüklenir.", True, ""),
      ("Yalıtkanlarda yükler sürtünülen bölgede kalır.", True, ""), ("Yük miktarı sürtünmeyle yoktan var edilir.", False, "yükler yer değiştirir, yük korunur"), ("Şimşek ve yıldırım elektrik yüklerinin boşalmasıyla oluşur.", True, "")]
K[1] = konu(F1, G1, S1, 'ey', "Elektriklenme ve elektrik yükleri", ekstra=["yarı iletken"], ekk=[yuk, etk], ekz=[yuk, etk], ekc=[etk],
  gq=("{x} hangi gruptadır?", "Aşağıdakilerden hangisi bir {g}dir?", "Aşağıdakilerden hangisi {g} değildir?"),
  KC=[("Saçını taradıktan sonra tarağın küçük kâğıt parçalarını çektiğini gören bir öğrenci için hangisi doğrudur?", "Tarak sürtünmeyle yüklenmiş, nötr kâğıtları etkiyle kutuplayıp çekmiştir.", ["Tarak nötrdür, kâğıtlar yüklüdür.", "Kâğıtlar tarağa proton aktarmıştır.", "Tarak ile kâğıtlar aynı cins yüklüdür."], "Yüklü cisim nötr cismi çeker.")])
F2 = [("Elektroskop", "Bir cismin yüklü olup olmadığını ve yükünün cinsini anlamaya yarayan araç"), ("Elektroskop topuzu", "Elektroskobun üst kısmındaki, cisimlerin dokundurulduğu metal top"), ("Elektroskop yaprakları", "Yüklendiğinde birbirini iterek açılan ince metal levhalar"),
      ("Topraklama", "Yüklü bir cismin yükünü toprağa aktararak nötr hâle getirilmesi"), ("Paratoner (yıldırımsavar)", "Yıldırımın zarar vermeden toprağa iletilmesini sağlayan sivri uçlu iletken"),
      ("Topraklama hattı", "Elektrikli ev aletlerindeki kaçak yükleri toprağa ileten kablo"), ("Statik elektrik", "Cisimler üzerinde biriken durgun elektrik yükü"), ("Elektrik boşalması", "Biriken yüklerin bir anda başka bir cisme ya da toprağa akması")]
G2 = {"elektroskop yapraklarının açılması": ["Topuza yüklü bir cisim dokundurulması", "Topuza yüklü bir cisim yaklaştırılması", "Aynı cins yükle yüklü elektroskoba aynı cins yük eklenmesi"],
      "topraklama örneği": ["Akaryakıt tankerlerinin arkasındaki zincirin yere değmesi", "Binalara paratoner takılması", "Çamaşır makinesinin topraklı prize takılması", "Uçak tekerleklerinin iletken lastikten yapılması"]}
def els(R):
    d = R.choice(['+', '−']); c = R.choice(['+', '−', 'nötr'])
    if ('el', d, c) in KUL: raise Atla
    KUL.add(('el', d, c))
    if c == 'nötr': v = "Yapraklar biraz kapanır."; ac = "Nötr cisim elektroskobun yükünün bir kısmını paylaşır."
    elif c == d: v = "Yapraklar daha çok açılır."; ac = "Aynı cins yük eklenince yük miktarı artar."
    else: v = "Yapraklar kapanır ya da önce kapanıp sonra yeniden açılabilir."; ac = "Zıt yük elektroskobun yükünü azaltır."
    s = f"{d} yüklü bir elektroskobun topuzuna {c if c == 'nötr' else c + ' yüklü'} bir iletken küre dokundurulursa yapraklarda ne gözlenir?"
    return q(s, v, [x for x in ["Yapraklar biraz kapanır.", "Yapraklar daha çok açılır.", "Yapraklar kapanır ya da önce kapanıp sonra yeniden açılabilir.", "Yapraklarda hiçbir değişiklik olmaz."] if x != v], ac)
S2 = [("Nötr elektroskobun yaprakları kapalıdır.", True, ""), ("Elektroskop yalnızca pozitif yükleri gösterir.", False, "her iki cins yükü de gösterir"), ("Topraklanan yüklü cisim nötr hâle gelir.", True, ""),
      ("Paratonerler binaları yıldırımdan korur.", True, ""), ("Elektroskobun yaprakları zıt yüklendiği için açılır.", False, "aynı cins yükle yüklendiği için birbirini iter"), ("Topraklama elektrik çarpmalarını önlemeye yardımcı olur.", True, ""),
      ("Yüklü bir elektroskop elimizle topuzuna dokunursak boşalır.", True, ""), ("Paratonerler yalıtkan malzemeden yapılır.", False, "iletken malzemeden yapılır"), ("Yaprakların açılma miktarı yük miktarı hakkında bilgi verir.", True, "")]
K[2] = konu(F2, G2, S2, 'es', "Elektroskop ve topraklama", ekstra=["iletkenlik"], ekz=[els], ekc=[els], ekk=[els],
  gq=("“{x}” hangisine örnektir?", "Aşağıdakilerden hangisi {g} olarak gösterilebilir?", "Aşağıdakilerden hangisi {g} olarak gösterilemez?"))
F3 = [("Elektrik enerjisi", "Elektrik akımının taşıdığı, başka enerji türlerine kolayca dönüşebilen enerji"), ("Santral", "Başka enerji türlerini elektrik enerjisine dönüştüren tesis"), ("Jeneratör", "Hareket enerjisini elektrik enerjisine dönüştüren düzenek"),
      ("Hidroelektrik santrali", "Barajda biriken suyun hareket enerjisiyle elektrik üreten santral"), ("Termik santral", "Kömür, doğal gaz gibi yakıtları yakarak elektrik üreten santral"), ("Rüzgâr santrali", "Rüzgârın türbinleri döndürmesiyle elektrik üreten santral"),
      ("Güneş santrali", "Güneş panelleriyle ışık enerjisini elektriğe dönüştüren santral"), ("Jeotermal santral", "Yer altındaki sıcak su ve buharla elektrik üreten santral"), ("Nükleer santral", "Atom çekirdeğinin parçalanmasıyla açığa çıkan ısıyla elektrik üreten santral"),
      ("Güç (W)", "Birim zamanda harcanan enerji"), ("Kilovatsaat (kWh)", "Elektrik faturalarında kullanılan enerji birimi")]
G3 = {"elektrik enerjisinin ısı enerjisine dönüştüğü araç": ["Ütü", "Elektrikli ısıtıcı", "Su ısıtıcısı (kettle)", "Saç kurutma makinesi"], "elektrik enerjisinin hareket enerjisine dönüştüğü araç": ["Vantilatör", "Mikser", "Çamaşır makinesi", "Elektrikli süpürge"],
      "elektrik enerjisinin ışık enerjisine dönüştüğü araç": ["Ampul", "LED lamba", "El feneri", "Floresan lamba"], "elektrik enerjisinin ses enerjisine dönüştüğü araç": ["Hoparlör", "Kapı zili", "Kulaklık", "Radyo"]}
def guc(R):
    P = R.choice([100, 200, 500, 1000, 1500, 2000, 2500]); t = R.randint(1, 6); k = R.choice([2, 3, 4, 5])
    E = Fr(P * t, 1000)
    if E.denominator not in (1, 2, 4, 10, 5): raise Atla
    Es = ond(float(E)); TL = ond(float(E) * k)
    tip = R.choice(['E', 'TL'])
    if tip == 'E': return q(f"Gücü {sayi(P)} W olan bir elektrikli araç {t} saat çalıştırılırsa kaç kWh enerji harcar?", f"{Es} kWh", sec(R, f"{Es} kWh", [f"{sayi(P * t)} kWh", f"{ond(float(E) * 2)} kWh", f"{ond(float(E) / 2)} kWh", f"{sayi(P + t)} kWh"]), f"E = P · t = {ond(P / 1000)} kW · {t} h = {Es} kWh.")
    return q(f"Gücü {sayi(P)} W olan bir ısıtıcı {t} saat çalışıyor. Elektriğin 1 kWh'i {k} TL ise ödenecek tutar kaç TL'dir?", f"{TL} TL", sec(R, f"{TL} TL", [f"{Es} TL", f"{ond(float(E) * k * 2)} TL", f"{sayi(P * t * k)} TL", f"{ond(float(E) + k)} TL"]), f"E = {Es} kWh; {Es} · {k} = {TL} TL.")
S3 = [("Hidroelektrik santralleri yenilenebilir enerji kaynağı kullanır.", True, ""), ("Termik santraller çevreye hiç zarar vermez.", False, "hava kirliliğine ve sera gazı salımına neden olur"), ("Jeneratörler hareket enerjisini elektrik enerjisine dönüştürür.", True, ""),
      ("Elektrik enerjisi ütüde ısı enerjisine dönüşür.", True, ""), ("Gücü büyük olan araç aynı sürede daha az enerji harcar.", False, "daha çok enerji harcar"), ("Enerji verimliliği yüksek (A sınıfı) cihazlar daha az enerji tüketir.", True, ""),
      ("Rüzgâr santralleri fosil yakıt kullanır.", False, "rüzgâr enerjisi kullanır"), ("Kullanılmayan elektrikli aletlerin fişini çekmek enerji tasarrufu sağlar.", True, ""), ("Türkiye jeotermal enerji bakımından zengin bir ülkedir.", True, "")]
K[3] = konu(F3, G3, S3, 'ee', "Elektrik enerjisinin dönüşümü ve santraller", ekstra=["elektrik enerjisinin kimyasal enerjiye dönüştüğü araç"], ekk=[guc], ekz=[guc], ekc=[guc],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi {g} örneğidir?", "Aşağıdakilerden hangisi {g} örneği değildir?"))
SU = S1 + S2 + S3
U = unite([(F1, G1), (F2, G2), (F3, G3)], SU, "Elektrik yükleri ve elektrik enerjisi", ekstra=["besin zinciri"], ek=[yuk, etk, els, guc])
