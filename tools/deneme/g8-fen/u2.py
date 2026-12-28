# 8. sınıf Fen Bilimleri · 2. ünite: DNA ve Genetik Kod
K = {}
F1 = [("Nükleotid", "DNA'nın yapı birimi; fosfat, şeker ve organik bazdan oluşur"), ("Gen", "Bir özelliğin ortaya çıkmasını sağlayan DNA parçası"), ("DNA", "Kalıtsal bilgiyi taşıyan, çift zincirli sarmal molekül"),
      ("Kromozom", "DNA'nın proteinlerle birlikte kısalıp kalınlaşmış hâli"), ("Deoksiriboz", "DNA nükleotidinde bulunan beş karbonlu şeker"), ("Adenin–Timin", "DNA'da karşılıklı eşleşen baz çiftlerinden biri"),
      ("Guanin–Sitozin", "DNA'da karşılıklı eşleşen diğer baz çifti"), ("DNA eşlenmesi", "Hücre bölünmesinden önce DNA'nın kendini kopyalaması"), ("Çekirdek", "Ökaryot hücrelerde DNA'nın bulunduğu yapı"),
      ("Watson ve Crick", "DNA'nın çift sarmal modelini ortaya koyan bilim insanları")]
G1 = {"büyükten küçüğe doğru sıralamada önce gelen yapı": ["Kromozom DNA'dan büyüktür.", "DNA genden büyüktür.", "Gen nükleotidden büyüktür."],
      "DNA nükleotidinin yapısında bulunan madde": ["Fosfat", "Deoksiriboz şekeri", "Organik baz (A, T, G, C)"]}
def baz(R):
    s_ = "".join(R.choice("ATGC") for _ in range(6))
    if ('bz', s_) in KUL: raise Atla
    KUL.add(('bz', s_)); e = {"A": "T", "T": "A", "G": "C", "C": "G"}; d = "".join(e[c] for c in s_)
    yan = ["".join({"A": "G", "G": "A", "T": "C", "C": "T"}[c] for c in s_), s_, d[::-1]]
    if len(set(yan + [d])) < 4: raise Atla
    return q(f"Bir DNA zincirindeki baz dizilimi {s_} ise karşı zincirdeki dizilim hangisidir?", d, yan, "A–T ve G–C eşleşir.")
def baz_say(R):
    n = R.randint(20, 60) * 2; a = R.randint(5, n // 2 - 5); g = n // 2 - a
    tip = R.choice(['G', 'T'])
    v = g if tip == 'G' else a
    return q(f"{n} nükleotidden oluşan çift zincirli bir DNA molekülünde {a} adet adenin bulunmaktadır. Bu DNA'da kaç {'guanin' if tip == 'G' else 'timin'} vardır?", str(v), sec(R, str(v), [str(n - a), str(n // 2), str(a + g // 2), str(2 * a), str(n - 2 * a)]), f"A = T = {a}; G = C = ({n} − 2·{a}) ÷ 2 = {g}.")
S1 = [("DNA'da adenin her zaman timinle eşleşir.", True, ""), ("Bir DNA molekülünde adenin sayısı guanin sayısına eşittir.", False, "adenin timine, guanin sitozine eşittir"), ("Genler kromozomların üzerinde bulunur.", True, ""),
      ("DNA'nın yapısında riboz şekeri bulunur.", False, "deoksiriboz bulunur"), ("İnsanın vücut hücrelerinde 46 kromozom bulunur.", True, ""), ("DNA eşlenmesi hücre bölünmesinden önce gerçekleşir.", True, ""),
      ("Nükleotidin çeşidini organik baz belirler.", True, ""), ("Kromozom sayısı canlının gelişmişliğini gösterir.", False, "kromozom sayısı gelişmişlik göstergesi değildir"), ("DNA çift zincirli sarmal bir yapıdır.", True, ""),
      ("Gen, nükleotidden daha küçük bir yapıdır.", False, "gen pek çok nükleotidden oluşur")]
K[1] = konu(F1, G1, S1, 'd', "DNA ve genetik kod", ekstra=["hücre zarı", "ribozom"], ekz=[baz, baz_say], ekc=[baz_say], ekk=[baz],
  gq=("“{x}” hangi gruba girer?", "Aşağıdakilerden hangisi {g} olarak verilmiştir?", "Aşağıdakilerden hangisi {g} olarak verilemez?"))
F2 = [("Kalıtım", "Özelliklerin anne babadan yavrulara aktarılması"), ("Genetik", "Kalıtımı inceleyen bilim dalı"), ("Baskın gen", "Etkisini her durumda gösteren, büyük harfle gösterilen gen"),
      ("Çekinik gen", "Yalnızca homozigot (aa) olduğunda etkisini gösteren gen"), ("Homozigot (saf döl)", "Bir özelliği belirleyen iki genin aynı olması (AA ya da aa)"), ("Heterozigot (melez döl)", "Bir özelliği belirleyen iki genin farklı olması (Aa)"),
      ("Genotip", "Bir canlının gen yapısı"), ("Fenotip", "Genlerin dış görünüşe yansıyan özelliği"), ("Mendel", "Bezelyelerle çalışarak kalıtımın temel ilkelerini ortaya koyan bilim insanı"), ("Soy ağacı", "Bir özelliğin kuşaklar boyunca nasıl aktarıldığını gösteren şema")]
G2 = {"homozigot baskın": ["AA", "BB", "SS"], "homozigot çekinik": ["aa", "bb", "ss"], "heterozigot": ["Aa", "Bb", "Ss"]}
def capraz(R):
    p1, p2 = R.choice([("Aa", "Aa"), ("Aa", "aa"), ("AA", "aa"), ("AA", "Aa")]); ks = [a + b for a in p1 for b in p2]
    tip = R.choice(['baskın', 'çekinik']); n = sum(1 for k in ks if ('A' in k) == (tip == 'baskın'))
    v = f"%{n * 25}"
    if ('cp', p1, p2, tip) in KUL: raise Atla
    KUL.add(('cp', p1, p2, tip))
    return q(f"Bezelyede sarı tohum (A) yeşil tohuma (a) baskındır. {p1} × {p2} çaprazlamasında oluşacak bireylerin {'sarı' if tip == 'baskın' else 'yeşil'} tohumlu olma olasılığı yüzde kaçtır?", v, sec(R, v, ["%0", "%25", "%50", "%75", "%100"]), f"Olası genotipler: {', '.join(ks)} → {n}/4 = {v}.")
def genotip(R):
    p1, p2 = R.choice([("Aa", "Aa"), ("Aa", "aa"), ("AA", "aa"), ("AA", "Aa")]); ks = sorted({''.join(sorted(a + b)) for a in p1 for b in p2})
    if ('gt', p1, p2) in KUL: raise Atla
    KUL.add(('gt', p1, p2)); d = ", ".join(ks); hepsi = ["AA", "Aa", "aa", "AA, Aa", "Aa, aa", "AA, Aa, aa", "AA, aa"]
    return q(f"{p1} × {p2} çaprazlamasında oluşabilecek genotipler hangileridir?", d, R.sample([h for h in hepsi if h != d], 3), f"Gametler birleştirilir: {d}.")
S2 = [("Baskın gen büyük harfle gösterilir.", True, ""), ("Çekinik özellik heterozigot bireylerde görülür.", False, "yalnızca homozigot çekinik (aa) bireylerde görülür"), ("Fenotip, dış görünüşe yansıyan özelliktir.", True, ""),
      ("Aa × Aa çaprazlamasında çekinik fenotipli birey oluşma olasılığı %25'tir.", True, ""), ("Her özellik tek bir gen çifti tarafından belirlenir ve çevreden etkilenmez.", False, "bazı özellikler çevreden etkilenir"),
      ("Mendel çalışmalarında bezelye bitkisini kullanmıştır.", True, ""), ("İki heterozigot bireyden homozigot yavru oluşamaz.", False, "AA ve aa yavrular oluşabilir"), ("Genotip, canlının gen yapısını ifade eder.", True, ""),
      ("Akraba evlilikleri çekinik genlerle taşınan hastalıkların görülme olasılığını artırır.", True, ""), ("AA ve Aa bireylerin fenotipi aynıdır.", True, "")]
K[2] = konu(F2, G2, S2, 'k', "Kalıtım", ekstra=["baskın fenotip", "mutant"], ekk=[capraz], ekz=[capraz, genotip], ekc=[genotip],
  gq=("“{x}” genotipi hangi gruba girer?", "Aşağıdaki genotiplerden hangisi “{g}” grubundadır?", "Aşağıdaki genotiplerden hangisi “{g}” grubunda değildir?"))
F3 = [("Mutasyon", "DNA'da meydana gelen, kalıtsal olabilen kalıcı değişiklik"), ("Modifikasyon", "Çevre etkisiyle oluşan, genlere yansımadığı için kalıtsal olmayan değişiklik"),
      ("Adaptasyon", "Canlının yaşadığı ortamda hayatta kalma ve üreme şansını artıran kalıtsal özellik"), ("Varyasyon", "Aynı türün bireyleri arasındaki farklılıklar"),
      ("Doğal seçilim", "Ortama uyum sağlayan bireylerin daha çok hayatta kalıp ürediği süreç"), ("Mutajen", "Mutasyona neden olan radyasyon, bazı kimyasallar gibi etkenler"),
      ("Albinizm", "Mutasyon sonucu vücutta renk maddesi (pigment) üretilmemesi"), ("Down sendromu", "Kromozom sayısındaki değişiklik nedeniyle oluşan bir mutasyon örneği")]
G3 = {"mutasyon": ["Albino (pigmentsiz) bir tavşanın doğması", "Radyasyon etkisiyle DNA'nın bozulması", "Kromozom sayısının değişmesiyle oluşan Down sendromu", "Dört yapraklı yonca oluşması"],
      "modifikasyon": ["Güneşte kalan kişinin teninin bronzlaşması", "Spor yapan kişinin kaslarının gelişmesi", "Ortanca bitkisinin toprağın asitliğine göre farklı renkte çiçek açması", "Bal yiyen arı larvasının ana arı olması"],
      "adaptasyon": ["Kutup ayısının kalın yağ tabakası ve beyaz kürkü", "Kaktüslerin yapraklarının diken şeklinde olması", "Develerin hörgüçlerinde yağ depolaması", "Bukalemunun renk değiştirebilmesi"]}
S3 = [("Mutasyonlar üreme hücrelerinde olursa kalıtsaldır.", True, ""), ("Modifikasyonlar yavrulara aktarılır.", False, "kalıtsal değildir"), ("Adaptasyonlar kalıtsaldır.", True, ""),
      ("Mutasyonların hepsi zararlıdır.", False, "bazıları yararlı ya da etkisiz olabilir"), ("Radyasyon mutasyona neden olabilir.", True, ""), ("Modifikasyon çevre etkisiyle oluşur.", True, ""),
      ("Bir canlı ihtiyaç duyduğu için kendi isteğiyle adaptasyon geliştirir.", False, "adaptasyonlar uzun sürede doğal seçilimle ortaya çıkar"), ("Varyasyonlar doğal seçilimin temelini oluşturur.", True, ""),
      ("Vücut hücrelerinde oluşan mutasyonlar yavrulara aktarılmaz.", True, "")]
K[3] = konu(F3, G3, S3, 'mt', "Mutasyon, modifikasyon ve adaptasyon", ekstra=["varyasyon"],
  gq=("“{x}” hangisine örnektir?", "Aşağıdakilerden hangisi {g} örneğidir?", "Aşağıdakilerden hangisi {g} örneği değildir?"),
  KC=[("Aynı genetik yapıya sahip iki ortanca fidanından biri asidik, diğeri bazik toprağa dikiliyor ve farklı renkte çiçek açıyor. Bu değişim için hangisi doğrudur?", "Modifikasyondur, yavrulara aktarılmaz.", ["Mutasyondur, yavrulara aktarılır.", "Adaptasyondur, kısa sürede oluşur.", "Kalıtsal bir değişimdir."], "Genler aynı; çevre etkisiyle oluşan değişim modifikasyondur.")])
F4 = [("Genetik mühendisliği", "Genlerin yapısını değiştirme ya da bir canlıdan diğerine aktarma çalışmaları"), ("Biyoteknoloji", "Canlıları ve onların ürünlerini kullanarak yeni ürün ve yöntemler geliştirme"),
      ("Gen aktarımı", "Bir canlıya ait genin başka bir canlıya yerleştirilmesi"), ("GDO", "Genetiği değiştirilmiş organizma"), ("Klonlama", "Bir canlının genetik olarak aynısının elde edilmesi"),
      ("Gen tedavisi", "Hastalığa neden olan bozuk genin sağlamıyla değiştirilmesi amacıyla yapılan çalışma"), ("Islah", "İstenen özelliklere sahip canlıların seçilip çaprazlanarak verimli türler elde edilmesi"),
      ("DNA parmak izi", "Kişiye özgü DNA dizilimiyle kimlik belirleme yöntemi")]
G4 = {"biyoteknolojinin yararlı uygulaması": ["İnsülin hormonunun bakterilere ürettirilmesi", "Kuraklığa dayanıklı bitki geliştirilmesi", "Suçluların DNA parmak iziyle bulunması", "Aşı üretimi"],
      "biyoteknolojiyle ilgili endişe": ["GDO'lu ürünlerin uzun vadeli etkilerinin tam bilinmemesi", "Biyolojik çeşitliliğin azalma riski", "Etik tartışmalara yol açması", "Doğal türlerle kontrolsüz karışma ihtimali"]}
S4 = [("Bakterilere insan insülin geni aktarılarak insülin üretilebilir.", True, ""), ("Klonlama ile elde edilen canlı genetik olarak farklıdır.", False, "genetik olarak aynıdır"), ("Dolly ilk klonlanan memeli hayvandır.", True, ""),
      ("Islah çalışmalarında gen aktarımı mutlaka yapılır.", False, "ıslah seçme ve çaprazlama ile yapılır"), ("DNA parmak izi adli olaylarda kullanılır.", True, ""), ("Biyoteknolojinin hiçbir olumsuz yönü yoktur.", False, "etik ve çevresel endişeler vardır"),
      ("Genetik mühendisliği tıp, tarım ve endüstride kullanılır.", True, ""), ("GDO'lu ürünlerin etiketlenmesi tüketicinin bilgilenmesi açısından önemlidir.", True, ""), ("Gen tedavisi kalıtsal hastalıkların tedavisi için umut verir.", True, "")]
K[4] = konu(F4, G4, S4, 'b', "Genetik mühendisliği ve biyoteknoloji", ekstra=["mutasyon", "modifikasyon"],
  gq=("“{x}” hangisine örnektir?", "Aşağıdakilerden hangisi “{g}” başlığına örnektir?", "Aşağıdakilerden hangisi “{g}” başlığına örnek değildir?"))
SU = S1 + S2 + S3 + S4 + [("Kromozom, gen ve nükleotid büyükten küçüğe doğru sıralanmıştır.", True, ""), ("Modifikasyonlar DNA'yı değiştirir.", False, "DNA değişmez")]
U = unite([(F1, G1), (F2, G2), (F3, G3), (F4, G4)], SU, "DNA ve genetik kod", ekstra=["iklim"], ek=[capraz, baz_say])
