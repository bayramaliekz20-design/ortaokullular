# 6. sınıf Sosyal Bilgiler · 5. ünite: Hayatımızdaki Ekonomi
K = {}

# ---------------- K1 Kaynaklar, ekonomik faaliyetler ve meslekler ----------------
KY = [("Çukurova", "Pamuk ve turunçgil tarımı"), ("Konya Ovası", "Buğday tarımı"), ("Doğu Anadolu", "Büyükbaş hayvancılık"), ("Rize", "Çay tarımı"),
      ("Giresun ve Ordu", "Fındık tarımı"), ("Eskişehir ve Balıkesir", "Bor madenciliği"), ("Zonguldak", "Taş kömürü madenciliği"), ("Antalya", "Deniz turizmi"), ("Kapadokya", "Peri bacalarıyla doğa ve kültür turizmi")]
EF = {"tarım": ["buğday ekimi", "pamuk hasadı", "çay toplama", "seracılık", "fındık üretimi"], "hayvancılık": ["büyükbaş besiciliği", "arıcılık", "kümes hayvancılığı", "küçükbaş yetiştiriciliği"],
      "sanayi": ["otomobil üretimi", "tekstil fabrikası", "demir-çelik üretimi", "gıda işleme"], "hizmet": ["turizm rehberliği", "bankacılık", "öğretmenlik", "sağlık hizmeti", "taşımacılık"]}
MS = [("Ziraat mühendisi", "tarım"), ("Turist rehberi", "turizm"), ("Maden mühendisi", "madencilik"), ("Veteriner hekim", "hayvancılık"), ("Yazılım geliştirici", "bilişim"), ("Balıkçı", "balıkçılık"), ("Orman mühendisi", "ormancılık")]
YM = {"teknolojiyle ortaya çıkan yeni meslek": ["Yapay zekâ uzmanı", "Siber güvenlik uzmanı", "Mobil uygulama geliştirici", "Dron (İHA) operatörü", "Sosyal medya uzmanı", "Veri analisti"],
      "teknolojiyle azalan meslek": ["Daktilograf", "Gişe memuru", "Telgrafçı", "Santral memuru", "Fotoğraf banyocusu"]}
F1 = [("Doğal kaynak", "Doğada kendiliğinden bulunan ve insanların yararlandığı kaynak"), ("HES", "Akarsulardan elektrik üreten santral"), ("Bor", "Türkiye'nin dünyada en zengin olduğu maden"),
      ("Ekonomik faaliyet", "İnsanların ihtiyaçlarını karşılamak için yaptığı üretim, dağıtım ve tüketim etkinlikleri"), ("Meslek", "Belirli bir eğitimle kazanılan ve gelir sağlayan iş"),
      ("Atatürk Barajı", "Fırat Nehri üzerinde kurulu, Türkiye'nin en büyük barajlarından biri"), ("Sanayi", "Hammaddeleri işleyerek ürüne dönüştürme faaliyeti")]
S1 = [("Türkiye bor rezervleri bakımından dünyada çok zengindir.", True, ""), ("Atatürk Barajı Kızılırmak üzerindedir.", False, "Fırat üzerindedir"),
      ("Doğu Anadolu'da hayvancılık yaygındır.", True, ""), ("Akarsulardan elektrik üreten santral HES'tir.", True, ""), ("Çay tarımı en çok İç Anadolu'da yapılır.", False, "Doğu Karadeniz'de (Rize) yapılır"),
      ("Teknoloji bazı meslekleri ortadan kaldırırken yenilerini ortaya çıkarır.", True, ""), ("Ovalar tarım için elverişlidir.", True, ""), ("Turizm bir hizmet faaliyetidir.", True, ""),
      ("Zonguldak bor madeniyle tanınır.", False, "taş kömürüyle tanınır"), ("Ekonomik faaliyetler o bölgedeki meslekleri etkiler.", True, ""), ("Konya Ovası buğday üretiminde öne çıkar.", True, "")]
K1_K = L([("Türkiye'nin dünyada en zengin olduğu maden hangisidir?", "Bor", ["Altın", "Petrol", "Gümüş"], "Dünya bor rezervlerinin büyük kısmı Türkiye'dedir."),
          ("Akarsulardan elektrik üreten santrallere ne ad verilir?", "HES", ["RES", "GES", "Termik santral"], "Hidroelektrik santral.")])
K1_Z = L([("Doğu Anadolu'da hayvancılığın yaygın olmasının temel nedeni nedir?", "Yaz yağışlarıyla gür çayır ve meraların bulunması", ["Ovaların çok geniş olması", "Kışların ılık geçmesi", "Deniz kıyısında olması"], "Çayır ve meralar hayvancılığa uygundur."),
          ("Antalya'da turizmin gelişmesinin doğal nedenlerinden biri hangisidir?", "Uzun ve sıcak yaz mevsimi ile deniz kıyısı", ["Bor madenleri", "Çay bahçeleri", "Taş kömürü yatakları"], "Akdeniz iklimi deniz turizmini destekler.")])
K1_C = L([("Bir bölgede baraj yapılıp sulamalı tarıma geçildikten sonra ziraat mühendislerine olan ihtiyacın artması neyi gösterir?", "Ekonomik faaliyetlerdeki değişimin meslekleri etkilediğini", ["Mesleklerin hiç değişmediğini", "Barajların tarımı azalttığını", "Teknolojinin meslekleri yok ettiğini"], "Ekonomik faaliyetler meslek ihtiyacını belirler."),
          ("Bankalarda gişe memuru sayısı azalırken mobil bankacılık uygulaması geliştiren uzmanların artması neyin sonucudur?", "Teknolojik gelişmelerin meslekleri dönüştürmesinin", ["Nüfusun azalmasının", "Tarımın gelişmesinin", "Madenlerin tükenmesinin"], "Teknoloji meslekleri değiştirir.")])
K[1] = {
 'kolay': uret(K1_K + [kv(KY, "{k} hangi ekonomik faaliyetle öne çıkar?", 'ky'), gs(EF, "“{x}” hangi ekonomik faaliyete örnektir?"), tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("Kaynaklar ve ekonomik faaliyetler"))], 15, tavan=4),
 'zor': uret(K1_Z + [tn(KY, "“{t}” hangi yöremizle ilgilidir?", 'ky2'), kv(MS, "{k} en çok hangi alanda çalışır?", 'ms'), gh(YM, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), kavram_s(F1), dogru_s(S1, YS("Kaynaklar ve meslekler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(YM, "Aşağıdakilerden hangisi {g} değildir?", degil=True), gh(EF, "Aşağıdakilerden hangisi {g} faaliyeti değildir?", degil=True, ad='efd'), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangisine aittir?", bol=(4, None))], 15, tavan=3),
}

# ---------------- K2 Girişimcilik: yatırım ve pazarlama ----------------
URUN = ["bilekliklerden", "kurabiyelerden", "defterlerden", "kalemliklerden", "sabunlardan", "anahtarlıklardan", "kupalardan", "tişörtlerden"]
def kar_s(R):
    u = R.choice(URUN); n = R.choice([20, 25, 30, 40, 50]); f = R.randint(8, 25); m = R.randint(3, f - 2)
    k = n * (f - m)
    return q(f"Bir öğrenci tanesi {m} TL'ye mal ettiği {u} {n} tanesini {f} TL'den satıyor. Öğrencinin toplam kârı kaç TL'dir?", str(k), sec(R, k, [n * f, n * m, k + n, f - m, n * (f + m)]), f"Kâr = satış − maliyet = {n}×{f} − {n}×{m} = {n * f} − {n * m} = {k} TL.")
def maliyet_s(R):
    h, i, kr = R.randint(2, 9) * 50, R.randint(1, 6) * 50, R.randint(1, 4) * 100
    t = h + i + kr
    return q(f"Küçük bir atölye kuran girişimcinin bir aylık giderleri: hammadde {h} TL, işçilik {i} TL, kira {kr} TL. Toplam maliyet kaç TL'dir?", str(t), sec(R, t, [h + i, h + kr, i + kr, t + 100, t - 50]), f"Maliyet = {h} + {i} + {kr} = {t} TL.")
def durum_s(R):
    g, m = R.randint(4, 20) * 100, R.randint(4, 20) * 100
    if g == m: raise Atla
    d = f"{g - m} TL kâr" if g > m else f"{m - g} TL zarar"
    yan = [f"{abs(g - m)} TL {'zarar' if g > m else 'kâr'}", f"{g + m} TL kâr", f"{abs(g - m) + 100} TL {'kâr' if g > m else 'zarar'}", "Ne kâr ne zarar"]
    return q(f"Bir girişimcinin satış geliri {g} TL, toplam maliyeti {m} TL'dir. Girişimcinin durumu nedir?", d, sec(R, d, yan), f"Gelir {'>' if g > m else '<'} maliyet → {d}.")
def fiyat_s(R):
    m = R.randint(4, 20); k = R.choice([2, 3, 4, 5]); n = R.choice([10, 20, 25, 50])
    return q(f"Tanesi {m} TL'ye mal edilen bir üründen tanesi başına {k} TL kâr edilmek isteniyor. {n} ürün satıldığında toplam satış geliri kaç TL olur?", str(n * (m + k)), sec(R, n * (m + k), [n * m, n * k, m + k, n * (m + k) + n, n * m * k]), f"Satış fiyatı {m}+{k} = {m + k} TL; gelir {n}×{m + k} = {n * (m + k)} TL.")
ADIM = ["İhtiyacı belirlemek", "Ürünü tasarlamak", "Maliyeti hesaplamak", "Satış fiyatını belirlemek", "Ürünü pazarlamak"]
def adim_s(R):
    i = R.randrange(5)
    if ('gad', i) in KUL: raise Atla
    KUL.add(('gad', i)); s = ["ilk", "ikinci", "üçüncü", "dördüncü", "son"][i]
    return q(f"Bir ürünü piyasaya sunma sürecinde {s} adım hangisidir?", ADIM[i], R.sample([a for j, a in enumerate(ADIM) if j != i], 3), "Adımlar: " + " → ".join(ADIM) + ".")
PZ = {"doğru pazarlama davranışı": ["Ürünün özelliklerini doğru anlatmak", "Hedef kitleyi belirlemek", "Akılda kalıcı bir marka ve ambalaj tasarlamak", "Sosyal medyada tanıtım yapmak", "Müşteri görüşlerini dikkate almak"],
      "yanlış pazarlama davranışı": ["Reklamda ürün hakkında yanlış bilgi vermek", "Başka bir markanın logosunu kopyalamak", "Bozuk ürünü sağlam diye satmak", "Fiyatı gizleyip sonradan artırmak", "Rakip ürünü haksız yere kötülemek"]}
F2 = [("Girişimci", "Yeni bir fikri ürüne dönüştürüp risk alarak iş kuran kişi"), ("Maliyet", "Bir ürünü üretmek için yapılan harcamaların toplamı"), ("Kâr", "Satış gelirinin maliyetten fazla olan kısmı"),
      ("Zarar", "Satış gelirinin maliyetten az olması durumu"), ("Pazarlama", "Ürünün hedef kitleye tanıtılıp satılması süreci"), ("Hedef kitle", "Ürünü satın alması beklenen kişiler"), ("Yatırım", "Gelecekte kazanç elde etmek için sermaye harcamak")]
S2 = [("Kâr, satış gelirinden maliyetin çıkarılmasıyla bulunur.", True, ""), ("Gelir maliyetten azsa kâr edilir.", False, "zarar edilir"),
      ("Hammadde, işçilik ve kira maliyete girer.", True, ""), ("Reklamda ürün hakkında yanlış bilgi verilebilir.", False, "dürüstlük esastır"), ("Girişimci risk alır.", True, ""),
      ("Pazarlamada hedef kitleyi belirlemek önemlidir.", True, ""), ("Bir ürünün maliyeti satış fiyatından her zaman yüksektir.", False, "kâr için satış fiyatı maliyetten yüksek olmalıdır"),
      ("Ambalaj ve marka ürünün tanınmasına yardım eder.", True, ""), ("İhtiyaç belirlemeden ürün geliştirmek başarı şansını azaltır.", True, ""), ("Girişimciler ekonomiye ve istihdama katkı sağlar.", True, "")]
K2_K = L([("Bir girişimcinin kârını bulmak için hangi işlem yapılır?", "Satış geliri − Maliyet", ["Maliyet − Satış geliri", "Satış geliri + Maliyet", "Maliyet × Satış geliri"], "Kâr = gelir − maliyet."),
          ("Okulda geri dönüştürülmüş kâğıttan defter yapıp satmaya başlayan bir öğrenci hangi role örnektir?", "Girişimci", ["Tüketici", "Memur", "Seçmen"], "Girişimci yenilik yapan kişidir.")])
K2_Z = L([("Okul kermesinde kurabiye satmak isteyen öğrencilerin önce kimlerin, ne kadar alacağını araştırması hangi adıma örnektir?", "İhtiyacı ve hedef kitleyi belirleme", ["Fiyat belirleme", "Maliyet hesaplama", "Ürünü tasarlama"], "Önce ihtiyaç ve alıcılar belirlenir."),
          ("Bir girişimcinin ürününü tanıtmak için afiş hazırlayıp sosyal medyada paylaşması hangi sürecin parçasıdır?", "Pazarlama", ["Üretim", "Maliyet hesabı", "Hammadde temini"], "Tanıtım pazarlamanın parçasıdır.")])
K2_C = L([("Maliyeti artan bir girişimci satış fiyatını değiştirmezse ne olur?", "Ürün başına kârı azalır, hatta zarar edebilir.", ["Kârı artar.", "Maliyet kendiliğinden azalır.", "Hiçbir şey değişmez."], "Kâr = fiyat − maliyet; maliyet artarsa kâr düşer."),
          ("Bir girişimci aynı ürünü rakibinden daha ucuza satabilmek için ne yapabilir?", "Hammaddeyi daha uygun fiyata alıp israfı azaltarak maliyeti düşürmek", ["Ürün hakkında yanlış bilgi vermek", "Rakibin logosunu kullanmak", "Ürünün kalitesini gizlemek"], "Maliyeti düşürmek dürüst rekabet yoludur.")])
K[2] = {
 'kolay': uret(K2_K + [kar_s, maliyet_s, tanim_s(F2, bol=(0, 4)), adim_s, dogru_s(S2, DS("Girişimcilik"))], 15, tavan=4),
 'zor': uret(K2_Z + [durum_s, fiyat_s, kar_s, gh(PZ, "Aşağıdakilerden hangisi {g} örneğidir?"), kavram_s(F2), adim_s], 15, tavan=3),
 'cokzor': uret(K2_C + [durum_s, fiyat_s, gh(PZ, "Aşağıdakilerden hangisi {g} değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), dogru_s(S2, YS("Girişimcilik ve pazarlama"), yanlis=True)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Türkiye'nin en büyük barajlarından Atatürk Barajı hangi nehir üzerine kurulmuştur?", "Fırat", ["Kızılırmak", "Sakarya", "Dicle"], "Atatürk Barajı Fırat Nehri üzerindedir."),
                  ("Bir ürünü üretmek için yapılan harcamaların toplamına ne denir?", "Maliyet", ["Kâr", "Gelir", "Vergi"], "Maliyet = toplam gider.")]) +
               [kar_s, maliyet_s, gs(EF, "“{x}” hangi faaliyet türüdür?", 'efU'), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), kv(KY, "{k} hangi faaliyetiyle tanınır?", 'kyU')], 20, tavan=4),
 'zor': uret([durum_s, fiyat_s, kv(MS, "{k} hangi alanda çalışır?", 'msU'), gh(YM, "Hangisi {g} olarak gösterilebilir?", ad='ymU'), gh(PZ, "Hangisi {g} olarak gösterilebilir?", ad='pzU'), oncul_s(SU, 3, "Ekonomiyle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bor madeninin ham olarak değil, işlenerek ürüne dönüştürülüp satılması ülke ekonomisine nasıl katkı sağlar?", "Ürünün değeri artar, daha fazla gelir ve iş imkânı oluşur.", ["Gelir azalır.", "İş imkânları ortadan kalkar.", "Madenler hızla yenilenir."], "İşlenmiş ürün katma değer yaratır.")]) +
                [durum_s, fiyat_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(PZ, "Hangisi {g} sayılmaz?", degil=True, ad='pzUd'), gh(YM, "Hangisi {g} sayılmaz?", degil=True, ad='ymUd')], 20, tavan=4),
}
