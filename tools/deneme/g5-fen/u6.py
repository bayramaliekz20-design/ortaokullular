# 5. sınıf Fen Bilimleri · 6. ünite: Yaşamımızdaki Elektrik
K = {}

def devre(pil=1, ampul=1, acik=False):
    """Basit seri devre şeması (SVG): pil(ler), ampul(ler), anahtar."""
    W = 60 + 40 * (pil + ampul) + 60
    p = [f'<svg viewBox="0 0 {W} 110" width="{min(W * 1.4, 360):.0f}" role="img" aria-label="devre şeması" style="max-width:100%">',
         '<g stroke="currentColor" stroke-width="2" fill="none">']
    p.append(f'<path d="M20 20 H{W - 20} V90 H20 Z"/>')
    x = 40
    for i in range(pil):
        p.append(f'<rect x="{x - 2}" y="10" width="22" height="20" fill="var(--bg,#fff)" stroke="none"/>')
        p.append(f'<line x1="{x}" y1="6" x2="{x}" y2="34" stroke-width="3"/><line x1="{x + 12}" y1="13" x2="{x + 12}" y2="27" stroke-width="5"/>')
        x += 40
    for i in range(ampul):
        p.append(f'<circle cx="{x + 8}" cy="20" r="11" fill="var(--bg,#fff)"/><path d="M{x + 1} 13 L{x + 15} 27 M{x + 15} 13 L{x + 1} 27"/>')
        x += 40
    sx = W // 2
    p.append(f'<rect x="{sx - 18}" y="84" width="36" height="12" fill="var(--bg,#fff)" stroke="none"/>')
    p.append(f'<circle cx="{sx - 16}" cy="90" r="3" fill="currentColor"/><circle cx="{sx + 16}" cy="90" r="3" fill="currentColor"/>')
    p.append(f'<line x1="{sx - 16}" y1="90" x2="{sx + 14}" y2="{72 if acik else 88}"/>')
    p.append('</g></svg>')
    return ''.join(p)

# ---------------- K1 Elektrik devresi ve sembolleri ----------------
ELEMAN = {"Pil": "Elektrik enerjisi kaynağıdır.", "Ampul": "Elektrik enerjisini ışık enerjisine dönüştürür.", "Bağlantı kablosu": "Elektriği devre elemanları arasında iletir.",
          "Anahtar": "Devreyi açıp kapatır.", "Duy": "Ampulü tutar.", "Pil yatağı": "Pili tutar."}
SEMBOL = {"Pil": "Uzun ve kısa iki paralel çizgi", "Ampul": "Daire içinde çarpı", "Bağlantı kablosu": "Düz çizgi", "Anahtar": "Açık ya da kapalı bir kol"}
def k1_gorev(R):
    k = R.choice(list(ELEMAN)); v = ELEMAN[k]
    return q(f"Basit bir elektrik devresinde “{v[0].lower() + v[1:-1]}” görevini yapan eleman hangisidir?", k, sec(R, k, [x for x in ELEMAN if x != k]), f"{k}: {v}")
def k1_sembol(R):
    k = R.choice(list(SEMBOL))
    if R.random() < 0.5:
        return q(f"Devre şemasında “{SEMBOL[k].lower()}” ile gösterilen eleman hangisidir?", k, sec(R, k, [x for x in SEMBOL if x != k] + ["Duy"]), f"{k} → {SEMBOL[k].lower()}.")
    return q(f"Devre şemasında {k.lower()} nasıl gösterilir?", SEMBOL[k], sec(R, SEMBOL[k], [v for x, v in SEMBOL.items() if x != k] + ["Üçgen içinde nokta"]), f"{k} → {SEMBOL[k].lower()}.")
def k1_sekil(R):
    p = R.choice([1, 2, 3]); a = R.choice([1, 2, 3]); ac = R.random() < 0.5
    d = "Ampul yanmaz; çünkü anahtar açıktır ve devre tamamlanmamıştır." if ac else "Ampul yanar; çünkü devre kapalıdır."
    yan = ["Ampul yanar; çünkü pil vardır.", "Ampul yanmaz; çünkü pil ters bağlanmıştır.", "Ampul yanar; anahtarın durumu önemli değildir.", "Ampul yanmaz; çünkü devrede kablo yoktur."]
    if not ac: yan = ["Ampul yanmaz; çünkü anahtar açıktır.", "Ampul yanmaz; çünkü devrede pil yoktur.", "Ampul yanmaz; çünkü kablo elektriği iletmez."]
    if a > 1:
        d = d.replace("Ampul yan", "Ampuller yan"); yan = [y.replace("Ampul yan", "Ampuller yan") for y in yan]
    return q(f"{devre(p, a, ac)}<br>Yukarıdaki devre şemasında ({p} pil, {a} ampul) anahtar {'açık' if ac else 'kapalı'} görünmektedir. Hangisi doğrudur?", d, R.sample(yan, 3), "Ampulün yanması için devrenin kapalı olması gerekir.")
S1 = [("Ampulün yanması için devrenin kapalı olması gerekir.", True, ""), ("Pil devrede enerji kaynağıdır.", True, ""), ("Anahtar açıkken devreden akım geçer.", False, "anahtar açıkken devre açıktır, akım geçmez"),
      ("Duyun devre şemasında sembolü vardır.", False, "duy ve pil yatağının sembolü yoktur"), ("Kablolar elektriği iletir.", True, ""), ("Daire içindeki çarpı ampulü gösterir.", True, ""),
      ("Kablo devrede enerji kaynağıdır.", False, "enerji kaynağı pildir"), ("Anahtar devreyi açıp kapatmaya yarar.", True, ""), ("Pil sembolündeki uzun çizgi + kutbu gösterir.", True, ""),
      ("Ampul elektrik enerjisini ses enerjisine dönüştürür.", False, "ışık (ve ısı) enerjisine dönüştürür"), ("Açık devrede ampul yanar.", False, "açık devrede ampul yanmaz")]
K1_K = [
 q("Bir elektrik devresinde elektrik enerjisini sağlayan eleman hangisidir?", "Pil", ["Ampul", "Anahtar", "Duy"], "Pil enerji kaynağıdır."),
 q("Ampulün yanıp sönmesini kontrol etmek için devreye hangi eleman eklenir?", "Anahtar", ["Duy", "Pil yatağı", "İkinci ampul"], "Anahtar devreyi açar ya da kapatır."),
 q("Elektrik akımının devrede kesintisiz dolaştığı devreye ne ad verilir?", "Kapalı devre", ["Açık devre", "Kısa devre", "Kopuk devre"], "Kapalı devrede akım pilin bir ucundan çıkıp diğerine döner."),
 q("Aşağıdakilerden hangisinin devre şemasında sembolü yoktur?", "Pil yatağı", ["Pil", "Ampul", "Anahtar"], "Duy ve pil yatağı devre şemasında gösterilmez."),
 q("Devre şeması çizmenin en önemli faydası hangisidir?", "Devreyi herkesin anlayacağı ortak sembollerle kısa ve açık göstermek", ["Devreyi daha parlak yapmak", "Pilin ömrünü uzatmak", "Ampulü değiştirmek"], "Semboller sayesinde devreler kolay çizilir ve okunur."),
]
K1_Z = [
 q("Bir öğrencinin kurduğu devrede pil, ampul ve anahtar var; anahtar kapalı olduğu hâlde ampul yanmıyor. Aşağıdakilerden hangisi bunun nedeni <b>olamaz</b>?", "Anahtarın kapalı olması", ["Pilin bitmiş olması", "Ampulün yanmış olması", "Bir kablonun kopuk olması"], "Kapalı anahtar akımı geçirir; ampulün yanmamasının nedeni başka bir kopukluktur."),
 q("Kablolarda bakır telin dışının plastikle kaplanmasının nedeni hangisidir?", "Plastiğin elektriği iletmemesi ve bizi korumasıdır.", ["Plastiğin elektriği iyi iletmesi", "Kablonun daha parlak görünmesi", "Bakırın elektriği iletmemesi"], "Bakır iletken, plastik yalıtkandır; yalıtkan kaplama çarpılmayı önler."),
 q("El fenerinde düğmeye basınca ampulün yanması, düğmenin hangi devre elemanı görevi yaptığını gösterir?", "Anahtar", ["Pil", "Ampul", "Duy"], "Düğme devreyi kapatıp açan anahtardır."),
]
K1_C = [
 q("Pili bitmiş bir el fenerinde ampul yanmıyor. Yeni pil takılınca ampul yanıyor. Bu durum hangi sonucu destekler?", "Ampulün yanması için devrede enerji kaynağı gereklidir.", ["Ampul yalnızca gündüz yanar.", "Pil ampulü tutmaya yarar.", "Ampul enerji kaynağıdır."], "Pil enerji sağlar; bitince devrede enerji kalmaz."),
 q("Bir devrede iki kablo bağlantısından biri gevşek kalınca ampul yanıp sönmeye başlıyor. Bunun nedeni hangisidir?", "Devrenin aralıklarla açılıp kapanması", ["Pilin şarj olması", "Ampulün renginin değişmesi", "Kablonun ısı üretmesi"], "Gevşek bağlantı devreyi zaman zaman keser."),
 q("Bir öğrenci pil, ampul ve kabloyu devre şemasına göre bağlıyor ama anahtar yerine bir tahta çubuk koyuyor. Ampul neden yanmaz?", "Tahta elektriği iletmez; devre açık kalır.", ["Tahta pili boşaltır.", "Tahta ampulü bozar.", "Tahta çok iyi iletken olduğu için kısa devre olur."], "Anahtarın yerinde iletken bir malzeme olmalıdır; tahta yalıtkandır."),
]
K[1] = {
 'kolay': uret(K1_K + [k1_gorev, k1_sembol, k1_sekil, dogru_s(S1, DS("Elektrik devresi"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_gorev, k1_sembol, k1_sekil, dogru_s(S1, YS("Elektrik devresi"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_sekil, k1_sembol, oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Ampul parlaklığı, değişkenler, güvenlik ----------------
def k2_kars(R):
    p1, a1 = R.choice([1, 2, 3]), R.choice([1, 2, 3])
    p2, a2 = R.choice([(p1 + 1, a1), (p1, a1 + 1), (max(p1 - 1, 1), a1), (p1, max(a1 - 1, 1))])
    if (p1, a1) == (p2, a2): raise Atla()
    r1, r2 = p1 / a1, p2 / a2
    d = "I. devredeki ampuller daha parlak yanar." if r1 > r2 else "II. devredeki ampuller daha parlak yanar." if r2 > r1 else "İki devredeki ampuller aynı parlaklıkta yanar."
    return q(f"I. devre: {p1} pil, {a1} ampul (seri). II. devre: {p2} pil, {a2} ampul (seri). Piller ve ampuller özdeştir. Ampullerin parlaklığı için hangisi doğrudur?",
             d, [x for x in ["I. devredeki ampuller daha parlak yanar.", "II. devredeki ampuller daha parlak yanar.", "İki devredeki ampuller aynı parlaklıkta yanar."] if x != d] + ["Hiçbir devrede ampul yanmaz."],
             "Pil sayısı arttıkça parlaklık artar; seri bağlı ampul sayısı arttıkça parlaklık azalır.")
def k2_deg(R):
    D = R.choice([("pil sayısının ampul parlaklığına etkisi", "Pil sayısı", "Ampulün parlaklığı", "Ampul sayısı ve türü"),
                  ("ampul sayısının ampul parlaklığına etkisi", "Ampul sayısı", "Ampulün parlaklığı", "Pil sayısı ve türü"),
                  ("kablo uzunluğunun ampul parlaklığına etkisi", "Kablo uzunluğu", "Ampulün parlaklığı", "Pil ve ampul sayısı")])
    t = R.choice([("bağımsız değişken", D[1]), ("bağımlı değişken", D[2]), ("kontrol edilen değişken", D[3])])
    return q(f"Bir öğrenci “{D[0]}” konulu bir deney yapıyor. Bu deneyde {t[0]} hangisidir?", t[1], sec(R, t[1], [D[1], D[2], D[3], "Deneyin yapıldığı gün"]),
             f"Bağımsız: {D[1].lower()}; bağımlı: {D[2].lower()}; kontrol edilen: {D[3].lower()}.")
GUV = {"Güvenli davranış": ["Kullanılmayan cihazı fişten çekmek", "Prizlere çocuk koruyucu takmak", "Islak elleri kuruladıktan sonra cihaz kullanmak", "Kabloyu tutup değil fişi tutup prizden çıkarmak", "Tasarruflu LED ampul kullanmak"],
       "Tehlikeli davranış": ["Prize metal tel sokmak", "Islak elle saç kurutma makinesi kullanmak", "Bir prize çok sayıda alet bağlamak", "Yıpranmış kabloyu kullanmaya devam etmek", "Fişi kablosundan çekmek"]}
S2 = [("Pil sayısı artarsa ampul daha parlak yanar.", True, ""), ("Seri bağlı ampul sayısı artarsa ampuller daha parlak yanar.", False, "her ampul daha sönük yanar"),
      ("Kontrollü deneyde yalnız bir değişken değiştirilir.", True, ""), ("Islak elle prize dokunmak tehlikelidir.", True, ""), ("Deneylerde şehir elektriği kullanılabilir.", False, "deneylerde yalnız pil kullanılır"),
      ("Bağımlı değişken ölçtüğümüz ya da gözlediğimiz değişkendir.", True, ""), ("Bağımsız değişken sabit tuttuğumuz değişkendir.", False, "bağımsız değişken değiştirdiğimizdir"),
      ("LED ampuller enerji tasarrufu sağlar.", True, ""), ("Bir prize çok sayıda alet bağlamak güvenlidir.", False, "aşırı yük yangına yol açabilir"), ("Pil sayısı azalırsa parlaklık azalır.", True, "")]
K2_K = [
 q("Bir devreye özdeş ikinci bir pil eklenirse ampulün parlaklığı nasıl değişir?", "Artar", ["Azalır", "Değişmez", "Ampul söner"], "Pil sayısı arttıkça ampul daha parlak yanar."),
 q("Bir devrede seri bağlı ampul sayısı artırılırsa her bir ampulün parlaklığı nasıl değişir?", "Azalır", ["Artar", "Değişmez", "İki katına çıkar"], "Seri ampul sayısı arttıkça her ampul daha sönük yanar."),
 q("Bir deneyde araştırmacının bilerek değiştirdiği etkene ne ad verilir?", "Bağımsız değişken", ["Bağımlı değişken", "Kontrol edilen değişken", "Sabit değişken"], "Değiştirdiğimiz değişken bağımsız değişkendir."),
 q("Hangisi elektriği güvenli kullanmaya örnektir?", "Prize metal cisim sokmamak", ["Islak elle prize dokunmak", "Kabloları çekerek fişi çıkarmak", "Bir prize çok alet bağlamak"], "Prize metal sokmak çarpılmaya yol açar."),
 q("Okulda devre deneyleri hangi enerji kaynağıyla yapılmalıdır?", "Pil", ["Şehir elektriği (priz)", "Akü", "Jeneratör"], "Şehir elektriği tehlikelidir; deneylerde pil kullanılır."),
]
K2_Z = [
 q("Pil sayısının ampul parlaklığına etkisini inceleyen bir öğrenci hangisini sabit tutmalıdır?", "Ampul sayısını ve türünü", ["Pil sayısını", "Ampulün parlaklığını", "Hiçbirini"], "Yalnız pil sayısı değişmeli; ampuller aynı kalmalıdır."),
 q("İki pil ve iki ampulden oluşan seri devreden bir ampul çıkarılıp yerine kablo bağlanırsa kalan ampulün parlaklığı nasıl değişir?", "Artar", ["Azalır", "Değişmez", "Ampul söner"], "Ampul sayısı azalınca kalan ampul daha parlak yanar."),
 q("Seri bağlı üç ampulden biri yanarsa (bozulursa) öteki ampuller için ne olur?", "Onlar da söner; devre açılmıştır.", ["Daha parlak yanar.", "Hiçbir şey olmaz.", "Yalnız biri yanar."], "Seri devrede akım tek yoldan gider; bir ampul bozulunca devre kesilir."),
]
K2_C = [
 q("Bir öğrenci 1, 2 ve 3 pille aynı ampulün parlaklığını gözlüyor ve parlaklığın arttığını görüyor. Ardından 4 pil bağlayınca ampul patlıyor. Bu sonuçtan hangisi çıkarılır?", "Ampulün dayanabileceği bir sınır vardır; fazla pil ampulü bozabilir.", ["Pil sayısı parlaklığı etkilemez.", "Dördüncü pil ters takılmıştır.", "Ampuller sınırsız enerji alabilir."], "Her ampulün belirli bir dayanma sınırı vardır."),
 q("Bir sınıfta iki grup deney yapıyor: A grubu pil sayısını, B grubu aynı anda hem pil hem ampul sayısını değiştiriyor. Hangi grubun sonucu daha güvenilirdir ve neden?", "A grubu; çünkü tek bir değişkeni değiştirmiştir.", ["B grubu; çünkü daha çok değişken denemiştir.", "İkisi de aynı güvenilirliktedir.", "Hiçbiri; çünkü pil kullanmışlardır."], "Kontrollü deneyde yalnız bir değişken değiştirilir; aksi hâlde sonucun nedeni bilinemez."),
 q("Bir öğrencinin devresinde 2 pil ve 2 ampul var. Ampullerin daha parlak yanmasını istiyor ama elinde fazla pil yok. Ne yapabilir?", "Ampullerden birini çıkarıp yerine kablo bağlamak", ["Bir ampul daha eklemek", "Pillerden birini çıkarmak", "Kabloları uzatmak"], "Seri ampul sayısı azalınca kalan ampul daha parlak yanar."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_kars, grup_hangi_s(GUV, ["Aşağıdakilerden hangisi elektrik kullanımında {g} örneğidir?"]), dogru_s(S2, DS("Ampul parlaklığı ve elektrik güvenliği"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_kars, k2_deg, grup_hangi_s(GUV, ["Hangisi {g} olarak değerlendirilir?"]), dogru_s(S2, YS("Ampul parlaklığı ve değişkenler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_kars, k2_deg, grup_hangi_s(GUV, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([
   q("Basit bir elektrik devresinde bulunması gereken en temel elemanlar hangileridir?", "Pil, ampul, kablo", ["Mıknatıs, ayna, cam", "Termometre, ampul, tahta", "Pil, plastik çubuk, cam"], "Enerji kaynağı, alıcı ve iletken kablo temel elemanlardır."),
   q("Ampul hangi enerjiyi ışık enerjisine dönüştürür?", "Elektrik enerjisini", ["Ses enerjisini", "Hareket enerjisini", "Rüzgâr enerjisini"], "Ampul elektrik enerjisini ışık enerjisine dönüştürür."),
   q("Evde elektrikle ilgili güvenli bir davranış hangisidir?", "Fişi prizden tutarak çıkarmak", ["Prize çatal sokmak", "Islak elle lamba yakmak", "Kabloyu çekerek fişi çıkarmak"], "Fiş tutularak çıkarılmalıdır."),
   q("Devredeki anahtar açıldığında ne olur?", "Ampul söner.", ["Ampul daha parlak yanar.", "Pil şarj olur.", "Kablo ısınır."], "Anahtar açılınca devre açılır, akım geçmez."),
   q("Bir devre şemasında ışık veren elemanın sembolü hangisidir?", "Daire içinde çarpı", ["Uzun ve kısa iki paralel çizgi", "Açık ya da kapalı bir kol", "Düz çizgi"], "Ampul sembolü daire içinde çarpıdır."),
   q("Hangisi elektrik enerjisinden tasarruf etmek için yapılır?", "Odadan çıkarken ışığı kapatmak", ["Gündüz lambaları açık bırakmak", "Televizyonu açık bırakıp uyumak", "Buzdolabının kapağını açık tutmak"], "Gereksiz yere çalışan cihazlar enerji harcar."),
   q("Bir devrede özdeş pil sayısı 1'den 2'ye çıkarılırsa ne gözlenir?", "Ampul daha parlak yanar.", ["Ampul söner.", "Ampul daha sönük yanar.", "Hiçbir değişiklik olmaz."], "Pil sayısı artınca parlaklık artar."),
   q("Kablonun dışındaki plastik kaplamanın görevi nedir?", "Elektrik çarpmasını önlemek", ["Elektriği daha iyi iletmek", "Kabloyu ağırlaştırmak", "Ampulü yakmak"], "Plastik yalıtkandır; insanları korur."),
   q("Deneyde ölçtüğümüz ya da gözlediğimiz değişkene ne ad verilir?", "Bağımlı değişken", ["Bağımsız değişken", "Kontrol edilen değişken", "Sabit"], "Ölçülen sonuç bağımlı değişkendir."),
   q("Hangisi devrede elektriği ileten elemandır?", "Bağlantı kablosu", ["Duy", "Pil yatağı", "Plastik kaplama"], "Kablo içindeki metal tel elektriği iletir."),
   q("Bir devrede kablonun kopması hangi sonuca yol açar?", "Devre açılır, ampul yanmaz.", ["Ampul daha parlak yanar.", "Pil dolar.", "Hiçbir şey olmaz."], "Kopuk kablo akımın yolunu keser."),
   q("Hangisi elektrikli bir alet değildir?", "Kurşun kalem", ["Saç kurutma makinesi", "Buzdolabı", "Elektrikli süpürge"], "Kurşun kalem elektrikle çalışmaz."),
   q("Pil sembolünde uzun çizgi hangi kutbu gösterir?", "Artı (+) kutup", ["Eksi (−) kutup", "Anahtarı", "Ampulü"], "Uzun çizgi + kutbu gösterir."),
   q("Bir el fenerinin içinde hangi devre elemanları bulunur?", "Pil, ampul, anahtar ve iletken bağlantılar", ["Yalnızca ampul", "Termometre ve pil", "Mıknatıs ve ayna"], "El feneri basit bir elektrik devresidir."),
   q("Islak elle prize dokunmanın sonucu ne olabilir?", "Elektrik çarpması", ["Prizin soğuması", "Elektriğin kesilmesi ve hiçbir tehlike olmaması", "Ampulün daha parlak yanması"], "Islak el elektriği iletir; çarpılma tehlikesi vardır."),
   q("Devre şemasında düz çizgiyle gösterilen eleman hangisidir?", "Bağlantı kablosu", ["Pil", "Ampul", "Duy"], "Kablolar düz çizgiyle gösterilir."),
   k1_sekil, dogru_s(SU, DS("Elektrik")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir öğrenci 3 pil ve 1 ampulle kurduğu devredeki ampulü, 1 pil ve 1 ampulle kurduğu devredeki ampulle karşılaştırıyor. Hangisi doğrudur?", "3 pilli devredeki ampul daha parlak yanar.", ["1 pilli devredeki ampul daha parlak yanar.", "İkisi aynı parlaklıktadır.", "3 pilli devrede ampul yanmaz."], "Pil sayısı arttıkça parlaklık artar."),
   q("Bir oyuncak arabanın pili zayıfladığında arabanın farları sönük yanmaya başlıyor. Bunun nedeni hangisidir?", "Pilin sağladığı enerjinin azalması", ["Ampulün sayısının artması", "Kabloların uzaması", "Anahtarın açılması"], "Zayıf pil daha az enerji sağlar."),
   q("Devre elemanlarından hangisi devre şemasında gösterilmez?", "Duy", ["Ampul", "Pil", "Anahtar"], "Duy ve pil yatağı tutucudur; sembolleri yoktur."),
   q("Hangi deneyde bağımsız değişken “ampul sayısı”dır?", "Ampul sayısı değiştirilip parlaklığın gözlendiği deney", ["Pil sayısı değiştirilip parlaklığın gözlendiği deney", "Kablo rengi değiştirilen deney", "Anahtar türü değiştirilen deney"], "Bağımsız değişken deneyde değiştirilen etkendir."),
   q("Bir evdeki uzatma kablosuna ısıtıcı, ütü ve çamaşır makinesi aynı anda bağlanıyor. Bu durum neden tehlikelidir?", "Kablo aşırı yüklenip ısınır ve yangına yol açabilir.", ["Cihazlar daha az enerji harcar.", "Kablo soğur.", "Hiçbir tehlikesi yoktur."], "Bir prize çok sayıda güçlü alet bağlamak aşırı ısınmaya yol açar."),
   q("Anahtarın devredeki yeri değiştirilirse (pilin hemen yanına alınırsa) ampulün çalışması nasıl etkilenir?", "Etkilenmez; anahtar kapalıysa ampul yine yanar.", ["Ampul hiç yanmaz.", "Ampul daha parlak yanar.", "Pil ters çalışır."], "Seri devrede anahtar hangi noktada olursa olsun devreyi açıp kapatabilir."),
   q("Bir öğrencinin el feneri çalışmıyor. Ampulü yeni ampulle değiştirince fener çalışıyor. Sorun neydi?", "Ampul bozuktu.", ["Pil bitmişti.", "Anahtar açıktı.", "Kablolar kopuktu."], "Yalnız ampul değiştirilince sorun çözüldüyse bozuk olan ampuldür."),
   q("Elektrik enerjisini ışığa dönüştürürken daha az enerji harcayan ampul türü hangisidir?", "LED ampul", ["Eski tip akkor ampul", "Mum", "Gaz lambası"], "LED ampuller tasarrufludur."),
   q("Islak elle elektrikli alet kullanmanın tehlikeli olmasının nedeni hangisidir?", "Suyun elektriği iletip çarpılmaya yol açabilmesi", ["Suyun aleti soğutması", "Suyun elektriği tamamen kesmesi", "Ellerin kaygan olması dışında bir tehlike olmaması"], "Su (içindeki tuzlarla) elektriği iletir; vücuda akım geçebilir."),
   q("Seri bağlı iki ampulün olduğu devrede ampullerin parlaklığını artırmak için hangisi yapılabilir?", "Devreye özdeş bir pil daha eklemek", ["Devreye üçüncü bir ampul eklemek", "Pillerden birini çıkarmak", "Anahtarı açmak"], "Pil sayısı artınca parlaklık artar."),
   k2_kars, k2_deg, k1_sembol, dogru_s(SU, YS("Elektrik"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci aynı ampulle 1, 2 ve 3 pilli devreler kurup parlaklığı “az, orta, çok” olarak not ediyor. Bu deneyde bağımlı ve bağımsız değişkenler sırasıyla hangileridir?", "Parlaklık – Pil sayısı", ["Pil sayısı – Parlaklık", "Ampul türü – Pil sayısı", "Parlaklık – Ampul türü"], "Gözlenen parlaklık bağımlı, değiştirilen pil sayısı bağımsızdır."),
   q("I: 2 pil 1 ampul, II: 2 pil 2 ampul, III: 1 pil 2 ampul. Özdeş elemanlarla kurulan seri devrelerde ampul parlaklıkları büyükten küçüğe nasıl sıralanır?", "I > II > III", ["III > II > I", "II > I > III", "I = II > III"], "Pil/ampul oranı: I = 2, II = 1, III = 0,5."),
   q("Bir evde sigorta sık sık atıyor. Elektrikçi “Bir hatta çok cihaz bağlamışsınız.” diyor. Sigortanın görevi hangisidir?", "Aşırı yükte devreyi açarak yangın ve çarpılmayı önlemek", ["Cihazlara daha çok enerji vermek", "Elektriği depolamak", "Lambaları daha parlak yakmak"], "Sigorta güvenlik elemanıdır; tehlikeli durumda devreyi keser."),
   q("Bir öğrenci devre kurarken kabloların uçlarındaki plastik kaplamayı soymadan bağlıyor. Ampul neden yanmaz?", "Plastik yalıtkandır; elektrik metal uçlar birbirine değmeden geçemez.", ["Plastik pili boşaltır.", "Plastik ampulü ısıtır.", "Kablolar çok kısa olmuştur."], "Bağlantı noktalarında iletken metal teller temas etmelidir."),
   q("Bir devredeki ampulün parlaklığını “sönük, orta, parlak” diye değerlendiren iki öğrenci farklı sonuçlar yazıyor. Daha güvenilir ölçüm için ne önerilir?", "Parlaklığı ölçen bir araç (ışık ölçer) kullanmak ve deneyi tekrarlamak", ["Deneyi bir kez yapmak", "Daha az gözlem yapmak", "Tahminle sonuç yazmak"], "Ölçüm aracı ve tekrar sonuçların güvenilirliğini artırır."),
   q("Bir oyuncakçı, aynı oyuncağa 2 pil yerine 4 pil takınca motorun daha hızlı döndüğünü görüyor. Bu durum hangi genellemeyle açıklanır?", "Devreye verilen enerji arttıkça alıcıdan elde edilen etki artar.", ["Pil sayısı arttıkça enerji azalır.", "Motor pilden bağımsız çalışır.", "Pil sayısı yalnızca ampulleri etkiler."], "Pil sayısı arttıkça devreye sağlanan enerji artar."),
   q("Seri bağlı 3 ampullü bir devrede ampullerden biri duyundan çıkarılıyor. Ne gözlenir?", "Bütün ampuller söner.", ["Kalan iki ampul daha parlak yanar.", "Yalnız çıkarılan ampul söner.", "Hiçbir değişiklik olmaz."], "Seri devrede tek yol vardır; ampulün çıkarılması devreyi açar."),
   q("Bir öğrenci şehir elektriğiyle deney yapmak istiyor. Öğretmeninin bunu yasaklamasının nedeni hangisidir?", "Şehir elektriğinin çok yüksek enerjili olup ölümcül çarpılmalara yol açabilmesi", ["Şehir elektriğinin ampul yakamaması", "Pilin daha güçlü olması", "Şehir elektriğinin ücretsiz olmaması"], "Prizdeki elektrik pile göre çok tehlikelidir."),
   q("Aynı devreye kablo uzunluğu 2 katına çıkarılarak bağlanıyor ve ampulün parlaklığında fark gözlenmiyor. Hangi sonuç çıkarılabilir?", "Bu deneyde kablo uzunluğu parlaklığı belirgin şekilde etkilememiştir.", ["Kablo uzunluğu parlaklığı her zaman artırır.", "Pil sayısı parlaklığı etkilemez.", "Ampul sayısı parlaklığı etkilemez."], "Deney yalnızca kablo uzunluğu için bir sonuç verir; diğer değişkenler hakkında bilgi vermez."),
   q("Bir öğrenci ampulün yanması için “pilin artı ucundan çıkan kablonun ampule, ampulden çıkan kablonun yine artı uca bağlanması yeterlidir.” diyor. Bu düşüncenin hatası nedir?", "Devrenin tamamlanması için kablonun pilin öteki (eksi) ucuna dönmesi gerekir.", ["Ampule tek kablo yeterlidir.", "Pilin artı ucu elektrik vermez.", "Ampul pile doğrudan değmelidir, kablo gereksizdir."], "Akım pilin bir ucundan çıkıp devreyi dolaşarak öteki ucuna dönmelidir."),
   k2_kars, oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
