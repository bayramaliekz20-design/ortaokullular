# 6. sınıf Fen Bilimleri · 5. ünite: Maddenin Ayırt Edici Özellikleri
K = {}

# ---------------- K1 Genleşme, büzülme; erime, donma, kaynama noktası ----------------
GB = {"genleşme": ["Yazın elektrik tellerinin sarkması", "Sıcak suya tutulan sıkı metal kapağın kolay açılması", "Termometredeki sıvının ısınınca yükselmesi", "Güneşte kalan şişirilmiş balonun büyümesi", "Demir yolu raylarının yazın uzaması"],
      "büzülme": ["Kışın elektrik tellerinin gerilmesi", "Buzdolabına konan balonun küçülmesi", "Soğuyan termometre sıvısının alçalması", "Soğuk havada araç lastiklerinin inik görünmesi", "Sıcak çayın döküldüğü bardağın soğuyunca daralması"]}
ON = [("Su", 0, 100), ("Etil alkol", -114, 78), ("Demir", 1538, 2862), ("Bakır", 1085, 2562), ("Kurşun", 327, 1749), ("Cıva", -39, 357), ("Altın", 1064, 2856)]
def k1_hal(R):
    ad, e, k = R.choice(ON); t = R.choice([e - 20, (e + k) // 2, k + 30])
    h = "katı" if t < e else "sıvı" if t < k else "gaz"
    if ('hal', ad, h) in KUL: raise Atla
    KUL.add(('hal', ad, h))
    return q(f"Erime noktası {e} °C, kaynama noktası {k} °C olan {kucuk1(ad)} {t} °C sıcaklıkta hangi hâldedir?", h, sec(R, h, ["katı", "sıvı", "gaz", "plazma"]), f"{t} °C, erime noktasının {'altında' if h == 'katı' else 'üstünde ve kaynama noktasının altında' if h == 'sıvı' else 'kaynama noktasının üstünde'} → {h}.")
def k1_tanima(R):
    ad, e, k = R.choice(ON)
    if ('tan', ad) in KUL: raise Atla
    KUL.add(('tan', ad))
    return q(f"Saf bir madde {e} °C'de eriyor ve {k} °C'de kaynıyor. Bu madde aşağıdakilerden hangisi olabilir?", ad, sec(R, ad, [a for a, _, _ in ON if a != ad]), f"Erime ve kaynama noktaları maddeler için ayırt edicidir: {ad} ({e} °C, {k} °C).")
def k1_sivi(R):
    t = R.choice([-50, -20, 20, 50, 90, 200, 500])
    sv = [a for a, e, k in ON if e < t < k]; ds = [a for a, e, k in ON if not e < t < k]
    if not sv or len(ds) < 3: raise Atla
    x = R.choice(sv)
    if ('sv', t, x) in KUL: raise Atla
    KUL.add(('sv', t, x))
    tab = "<br>".join(f"{a}: erime {e} °C, kaynama {k} °C" for a, e, k in ON)
    return q(f"Tabloya göre aşağıdaki maddelerden hangisi {t} °C'de sıvı hâldedir?<br>{tab}", x, R.sample(ds, 3), f"{t} °C erime noktası ile kaynama noktası arasında olan madde sıvıdır: {x}.")
F1 = [("Genleşme", "Isı alan maddelerin hacminin artması"), ("Büzülme", "Isı veren maddelerin hacminin azalması"), ("Erime noktası", "Katı bir maddenin sıvı hâle geçtiği sabit sıcaklık"),
      ("Donma noktası", "Sıvı bir maddenin katı hâle geçtiği sabit sıcaklık"), ("Kaynama noktası", "Sıvı bir maddenin her yerinden gaz hâline geçtiği sabit sıcaklık"),
      ("Ayırt edici özellik", "Bir maddeyi diğer maddelerden ayırmaya yarayan, o maddeye özgü özellik"), ("Genleşme aralığı", "Isınan maddelerin rahatça genleşebilmesi için yapılarda bırakılan boşluk")]
S1 = [("Saf maddelerin erime ve donma noktaları aynıdır.", True, ""), ("Kaynama sırasında saf bir sıvının sıcaklığı sürekli artar.", False, "kaynama boyunca sabit kalır"),
      ("Erime noktası maddeler için ayırt edici bir özelliktir.", True, ""), ("Gazlar sıvılardan, sıvılar katılardan daha çok genleşir.", True, ""),
      ("Kütle ayırt edici bir özelliktir.", False, "kütle maddenin miktarına bağlıdır"), ("Köprülerde genleşme aralıkları bırakılır.", True, ""),
      ("Isı alan maddeler büzülür.", False, "genleşir"), ("Farklı katı maddelerin genleşme miktarları farklıdır.", True, ""), ("Kaynama noktası maddenin miktarına bağlı değildir.", True, ""),
      ("Hacim ayırt edici bir özelliktir.", False, "miktara bağlıdır"), ("Termometreler sıvıların genleşmesi esasına göre çalışır.", True, "")]
K1_K = L([("Isınan maddelerin hacminin artmasına ne denir?", "Genleşme", ["Büzülme", "Yoğunlaşma", "Donma"], "Isı alan maddeler genleşir."),
          ("Suyun deniz seviyesindeki kaynama noktası kaç °C'dir?", "100 °C", ["0 °C", "50 °C", "80 °C"], "Saf su 100 °C'de kaynar.")])
K1_Z = L([("Sıkışmış metal kavanoz kapağını açmak için kapak sıcak suya tutulur. Bunun nedeni nedir?", "Metal kapak camdan daha çok genleşir.", ["Kapak büzülür.", "Cam genleşip kapağı iter.", "Su kapağı yumuşatır."], "Metaller camdan daha fazla genleşir."),
          ("Hangisi bir maddenin ayırt edici özelliğidir?", "Kaynama noktası", ["Kütle", "Hacim", "Sıcaklık"], "Kütle ve hacim miktara bağlıdır; kaynama noktası maddeye özgüdür.")])
K1_C = L([("Aynı ocakta ısıtılan 1 L ve 2 L saf suyun kaynama noktaları ve kaynamaya başlama süreleri için ne söylenebilir?", "Kaynama noktaları aynı; 2 L su daha geç kaynar.", ["2 L suyun kaynama noktası daha yüksektir.", "İkisi aynı anda kaynar.", "1 L suyun kaynama noktası daha düşüktür."], "Kaynama noktası miktara bağlı değildir; ısıtma süresi miktara bağlıdır."),
          ("Bir maddeyi tanımak için yalnızca sıcaklığını ölçmek neden yeterli değildir?", "Sıcaklık ayırt edici bir özellik değildir; farklı maddeler aynı sıcaklıkta olabilir.", ["Sıcaklık ölçülemez.", "Sıcaklık yalnızca katılarda ölçülür.", "Sıcaklık maddenin kütlesidir."], "Erime/kaynama noktası gibi özellikler ayırt edicidir.")])
K[1] = {
 'kolay': uret(K1_K + [gs(GB, "“{x}” hangi olaya örnektir?", ekstra=["erime", "yoğunlaşma"]), tanim_s(F1, bol=(0, 5)), k1_hal, dogru_s(S1, DS("Genleşme ve büzülme"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(GB, "Aşağıdakilerden hangisi {g} olayına örnektir?"), k1_tanima, k1_hal, kavram_s(F1), dogru_s(S1, YS("Maddenin ayırt edici özellikleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_sivi, oncul_s(S1), oncul_s(S1, 4), k1_tanima], 15, tavan=4),
}

# ---------------- K2 Yoğunluk ----------------
YO = [("Su", 1), ("Zeytinyağı", 0.9), ("Buz", 0.92), ("Alüminyum", 2.7), ("Demir", 7.9), ("Kurşun", 11.3), ("Mantar", 0.24), ("Altın", 19.3), ("Cıva", 13.6), ("Etil alkol", 0.79)]
def k2_hesap(R):
    v = R.randint(2, 40); d = R.choice([2, 3, 4, 5, 8, 0.5]); m = v * d
    if m != int(m): raise Atla
    return q(f"Kütlesi {int(m)} g, hacmi {v} cm³ olan bir maddenin yoğunluğu kaç g/cm³'tür?", ond(d, 2), sec(R, ond(d, 2), [ond(m * v, 1), ond(v / m, 2), ond(d + 1, 2), ond(d * 2, 2), ond(m - v, 1)]), f"Yoğunluk = kütle ÷ hacim = {int(m)} ÷ {v} = {ond(d, 2)} g/cm³.")
def k2_kutle(R):
    v = R.randint(2, 30); d = R.choice([2, 3, 4, 5, 7, 8])
    return q(f"Yoğunluğu {d} g/cm³ olan bir maddenin {v} cm³'ünün kütlesi kaç gramdır?", str(d * v), sec(R, d * v, [d + v, v // d if v % d == 0 else d * v + d, d * v + v, d * (v - 1), d * v * 2]), f"Kütle = yoğunluk × hacim = {d} × {v} = {d * v} g.")
def k2_hacim(R):
    d = R.choice([2, 4, 5, 8, 10]); v = R.randint(2, 25); m = d * v
    return q(f"Yoğunluğu {d} g/cm³ olan bir cismin kütlesi {m} g ise hacmi kaç cm³'tür?", str(v), sec(R, v, [m * d, m - d, v + d, v * 2, d]), f"Hacim = kütle ÷ yoğunluk = {m} ÷ {d} = {v} cm³.")
def k2_tasirma(R):
    v1, dv = R.choice(range(20, 81, 10)), R.choice(range(5, 31, 5)); m = R.choice([2, 3, 4, 5, 6]) * dv
    return q(f"Dereceli silindirde {v1} mL su vardır. Kütlesi {m} g olan bir taş silindire atıldığında su seviyesi {v1 + dv} mL'ye çıkıyor. Taşın yoğunluğu kaç g/cm³'tür?", ond(m / dv, 2), sec(R, ond(m / dv, 2), [ond(m / (v1 + dv), 2), ond(m / v1, 2), ond(dv / m, 2), ond(m / dv + 1, 2)]),
             f"Taşın hacmi {v1 + dv} − {v1} = {dv} cm³; yoğunluk {m} ÷ {dv} = {ond(m / dv, 2)} g/cm³.")
def k2_yuzer(R):
    a = R.choice(YO)
    if a[0] == "Su": raise Atla
    if ('yz', a[0]) in KUL: raise Atla
    KUL.add(('yz', a[0])); y = "yüzer" if a[1] < 1 else "batar"
    return q(f"Yoğunluğu {ond(a[1], 2)} g/cm³ olan {kucuk1(a[0])} suya (1 g/cm³) bırakılırsa ne olur?", y, ["yüzer" if y == "batar" else "batar", "suda çözünür", "askıda kalır"], f"Yoğunluğu sudan {'küçük' if y == 'yüzer' else 'büyük'} olan madde suda {y}.")
def k2_kiyas(R):
    xs = R.sample(YO, 3); i = R.randrange(3); t = R.choice(["en büyük", "en küçük"])
    v = [x[1] for x in xs]; j = v.index(max(v) if t == "en büyük" else min(v))
    tab = "<br>".join(f"{a}: {ond(d, 2)} g/cm³" for a, d in xs)
    return q(f"Yoğunlukları verilen maddeler:<br>{tab}<br>Aynı kütlede alınan bu maddelerden hangisinin hacmi {t}tür?", xs[v.index(min(v)) if t == 'en büyük' else v.index(max(v))][0], [a for k, (a, _) in enumerate(xs) if k != (v.index(min(v)) if t == 'en büyük' else v.index(max(v)))] + ["Hacimleri eşittir."],
             "Aynı kütlede yoğunluğu küçük olanın hacmi büyük, yoğunluğu büyük olanın hacmi küçüktür.")
def k2_karisim(R):
    xs = R.sample([("Bal", 1.4), ("Su", 1), ("Zeytinyağı", 0.9), ("Etil alkol", 0.79), ("Gliserin", 1.26), ("Cıva", 13.6)], 3)
    s = sorted(xs, key=lambda x: x[1]); d = " – ".join(a for a, _ in s)
    yan = [" – ".join(a for a, _ in p) for p in [s[::-1], [s[1], s[0], s[2]], [s[0], s[2], s[1]], [s[2], s[0], s[1]]]]
    return q(f"Birbirine karışmayan {', '.join(f'{a} ({ond(x, 2)} g/cm³)' for a, x in xs)} aynı kaba konuluyor. Sıvıların yukarıdan aşağıya doğru sıralanışı hangisidir?", d, sec(R, d, [y for y in yan if y != d]), f"Yoğunluğu en küçük olan en üstte: {d}.")
F2 = [("Yoğunluk", "Birim hacimdeki madde miktarı (kütle ÷ hacim)"), ("g/cm³", "Yoğunluk birimi"), ("Dereceli silindir", "Sıvıların ve düzensiz cisimlerin hacmini ölçmeye yarayan kap"),
      ("Eşit kollu terazi", "Kütle ölçmeye yarayan araç"), ("Taşırma kabı", "Düzensiz cisimlerin hacmini taşan sıvı yardımıyla ölçmeye yarayan kap")]
S2 = [("Yoğunluk ayırt edici bir özelliktir.", True, ""), ("Yoğunluk = kütle × hacim bağıntısıyla bulunur.", False, "kütle ÷ hacim"), ("Yoğunluğu sudan küçük olan maddeler suda yüzer.", True, ""),
      ("Buzun yoğunluğu sudan küçük olduğu için buz suda yüzer.", True, ""), ("Aynı maddenin farklı miktarlarının yoğunlukları farklıdır.", False, "yoğunluk miktara bağlı değildir"),
      ("Su donarken hacmi artar.", True, ""), ("Karışmayan sıvılarda yoğunluğu büyük olan altta toplanır.", True, ""), ("Demir bir çivi suda yüzer.", False, "demirin yoğunluğu sudan büyüktür; batar"),
      ("Kışın göllerin yüzeyi donarken alttaki su sıvı kalabilir.", True, ""), ("Bir cismi ikiye bölmek yoğunluğunu yarıya indirir.", False, "yoğunluk değişmez")]
K2_K = L([("Yoğunluk nasıl hesaplanır?", "Kütle ÷ hacim", ["Kütle × hacim", "Hacim ÷ kütle", "Kütle + hacim"], "d = m / V."),
          ("Suyun yoğunluğu yaklaşık kaç g/cm³'tür?", "1", ["0,5", "2", "10"], "Saf suyun yoğunluğu 1 g/cm³'tür.")])
K2_Z = L([("Buz dağlarının büyük kısmının su altında kalmasına rağmen yüzmesinin nedeni nedir?", "Buzun yoğunluğu sudan biraz küçüktür.", ["Buz sudan ağırdır.", "Buzun yoğunluğu sudan büyüktür.", "Rüzgâr buzu taşır."], "Buz (0,92) sudan (1) az yoğundur; büyük kısmı batık yüzer."),
          ("Bir öğrenci 100 g'lık demir çiviyi ikiye kesiyor. Her parçanın yoğunluğu için ne söylenebilir?", "İlk çivinin yoğunluğuna eşittir.", ["Yarıya iner.", "İki katına çıkar.", "Sıfır olur."], "Yoğunluk miktara bağlı değildir.")])
K2_C = L([("Kışın su boruları neden patlayabilir?", "Su donarken hacmi artar ve boruya baskı yapar.", ["Su donarken büzülür.", "Buzun yoğunluğu sudan büyüktür.", "Borular soğukta genleşir."], "Su donunca hacmi yaklaşık %9 artar."),
          ("Kütleleri eşit olan bir demir küp ile bir alüminyum küpten hangisinin hacmi daha büyüktür?", "Alüminyum küpün", ["Demir küpün", "Eşittir", "Bilinemez"], "Aynı kütlede yoğunluğu küçük olanın (alüminyum 2,7) hacmi daha büyüktür.")])
K[2] = {
 'kolay': uret(K2_K + [k2_hesap, k2_kutle, k2_yuzer, tanim_s(F2, bol=(0, 3))], 15, tavan=4),
 'zor': uret(K2_Z + [k2_hacim, k2_tasirma, k2_yuzer, k2_kiyas, dogru_s(S2, DS("Yoğunluk"))], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_karisim, k2_tasirma, k2_kiyas, oncul_s(S2), dogru_s(S2, YS("Yoğunluk"), yanlis=True)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Kütle ölçmek için kullanılan araç hangisidir?", "Eşit kollu terazi", ["Termometre", "Dinamometre", "Dereceli silindir"], "Terazi kütle ölçer."),
                  ("Yazın elektrik tellerinin sarkmasının nedeni nedir?", "Isınan tellerin genleşmesi", ["Tellerin büzülmesi", "Tellerin erimesi", "Rüzgâr"], "Isınan metal uzar.")]) +
               [k2_hesap, k2_kutle, k1_hal, gs(GB, "“{x}” olayı neyin sonucudur?", 'gbU', ekstra=["erime", "buharlaşma"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU')], 20, tavan=4),
 'zor': uret([k2_hacim, k2_tasirma, k2_kiyas, k1_tanima, k1_sivi, gh(GB, "Hangisi {g} olayına bir örnektir?", ad='ghU'), oncul_s(SU, 3, "Maddenin özellikleriyle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=3),
 'cokzor': uret(L([("Erime noktası 327 °C olan kurşun ile 1538 °C olan demir aynı fırında 800 °C'ye kadar ısıtılıyor. Bu sıcaklıkta maddelerin hâlleri nedir?", "Kurşun sıvı, demir katı", ["İkisi de sıvı", "İkisi de katı", "Kurşun katı, demir sıvı"], "800 °C kurşunun erime noktasının üstünde, demirinkinin altındadır.")]) +
                [k2_karisim, k2_tasirma, k1_sivi, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), dogru_s(SU, YS("Maddenin ayırt edici özellikleri"), yanlis=True)], 20, tavan=4),
}
