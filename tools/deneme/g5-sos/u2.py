# 5. sınıf Sosyal Bilgiler · 2. ünite: Evimiz Dünya
K = {}

# ---------------- K1 İlin konumu ve çevresi ----------------
YON = ["Kuzey", "Kuzeydoğu", "Doğu", "Güneydoğu", "Güney", "Güneybatı", "Batı", "Kuzeybatı"]
def k1_arayon(R):
    i = R.choice([0, 2, 4, 6]); j = (i + 2) % 8; a = YON[(i + 1) % 8]
    return q(f"{YON[i]} ile {YON[j].lower()} arasındaki ara yön hangisidir?", a, sec(R, a, [y for y in YON if y not in (a,)]), f"{YON[i]} ile {YON[j].lower()} arasında {a.lower()} vardır.")
def k1_arayon2(R):
    i = R.choice([1, 3, 5, 7]); a, b = YON[i - 1], YON[(i + 1) % 8]
    d = f"{a} ile {b.lower()}"
    return q(f"{YON[i]} ara yönü hangi iki ana yönün arasındadır?", d, sec(R, d, [f"{YON[j]} ile {YON[(j + 2) % 8].lower()}" for j in (0, 2, 4, 6) if YON[j] != a] + ["Kuzey ile güney"]), f"{YON[i]}: {d} arası.")
def k1_ters(R):
    i = R.randrange(8); d = YON[(i + 4) % 8]
    return q(f"Pusulada {YON[i].lower()} yönünün tam karşısında hangi yön bulunur?", d, sec(R, d, [y for y in YON if y not in (d, YON[i])]), f"{YON[i]} ile {d.lower()} birbirinin tam karşısıdır.")
def k1_don(R):
    i = R.choice([0, 2, 4, 6]); t = R.choice([2, 4, 6]); yon = R.choice(["saat yönünde", "saat yönünün tersine"])
    j = (i + t) % 8 if yon == "saat yönünde" else (i - t) % 8
    ac = {2: "90", 4: "180", 6: "270"}[t]
    DAT = {"Kuzey": "kuzeye", "Doğu": "doğuya", "Güney": "güneye", "Batı": "batıya"}
    return q(f"Yüzü {DAT[YON[i]]} dönük duran bir öğrenci {yon} {ac} derece dönerse yüzü hangi yöne bakar?", YON[j], sec(R, YON[j], [y for y in YON if y != YON[j]]), f"{ac}° = {t // 2} ana yön; {YON[i]} → {YON[j]}.")
CEVRE = {"Doğal çevre unsuru": ["Dağ", "Ova", "Akarsu", "Göl", "Orman", "Plato", "Vadi"], "Beşerî çevre unsuru": ["Baraj", "Köprü", "Fabrika", "Tarla", "Okul binası", "Kara yolu", "Liman"]}
DEGIS = [("Ovaya fabrikalar kurulması", "Tarım alanları azalır, hava ve su kirliliği artabilir."), ("Akarsuya baraj yapılması", "Baraj gölü oluşur, bazı yerleşim yerleri sular altında kalabilir."),
         ("Şehirlerin hızla büyümesi", "Yeşil alanlar ve tarım arazileri azalabilir."), ("Orman alanlarının kesilmesi", "Erozyon ve sel riski artar."), ("Kıyılara oteller yapılması", "Kıyıların doğal görünümü değişir, turizm gelişir.")]
def k1_degis(R):
    a, b = R.choice(DEGIS)
    return q(f"“{a}” sonucunda çevrede hangi değişiklik beklenir?", b, sec(R, b, [y for x, y in DEGIS if y != b]), f"{a} → {b}")
S1 = [("Haritada üst taraf genellikle kuzeyi gösterir.", True, ""), ("Baraj doğal çevre unsurudur.", False, "insan yapımıdır, beşerî unsurdur"), ("Çevre zamanla değişebilir.", True, ""),
      ("Göreceli konum bir yerin çevresindeki yerlere göre anlatılmasıdır.", True, ""), ("Doğal çevre unsurlarını insanlar yapar.", False, "doğal unsurlar insan eli değmeden oluşur"),
      ("Şehirleşme tarım alanlarını azaltabilir.", True, ""), ("Kuzeydoğu bir ana yöndür.", False, "kuzeydoğu ara yöndür"), ("Göreceli konum anlatılırken komşu iller ve denizler kullanılır.", True, ""),
      ("Dağlar beşerî çevre unsurudur.", False, "dağlar doğal unsurdur"), ("Güney ile batı arasındaki ara yön güneybatıdır.", True, "")]
K1_K = [
 q("Dört ana yön hangi seçenekte doğru verilmiştir?", "Kuzey, güney, doğu, batı", ["Kuzeydoğu, güneybatı, doğu, batı", "Sağ, sol, ön, arka", "Yukarı, aşağı, sağ, sol"], "Ana yönler kuzey, güney, doğu ve batıdır."),
 q("Aşağıdakilerden hangisi doğal çevre unsurudur?", "Göl", ["Köprü", "Fabrika", "Bina"], "Göl insan eli değmeden oluşmuştur."),
 q("Bir yerin çevresindeki yerlere göre anlatılan konumuna ne ad verilir?", "Göreceli konum", ["Mutlak konum", "Yükselti", "İklim"], "Bu konum, yerin çevresine göre tanımlanır."),
 q("Haritalarda genellikle üst taraf hangi yönü gösterir?", "Kuzey", ["Güney", "Doğu", "Batı"], "Haritalarda üst taraf kuzeydir."),
]
K1_Z = [
 q("“Ankara, İç Anadolu'da, Kırıkkale'nin batısındadır.” ifadesi neye örnektir?", "Göreceli konum", ["Doğal çevre", "Beşerî çevre", "Afet"], "Çevresindeki yerlere göre anlatılmıştır."),
 q("Göreceli konum anlatırken aşağıdakilerden hangisi kullanılmaz?", "Kişinin en sevdiği yemek", ["Komşu iller", "Denizler", "Yönler"], "Göreceli konum yer, yön ve çevre unsurlarıyla anlatılır."),
 q("Bir ilde ormanların kesilip yerine yerleşim alanları yapılması hangisine örnektir?", "İnsanların doğal çevreyi değiştirmesine", ["Doğal çevrenin korunmasına", "Ara yönlere", "Mutlak konuma"], "İnsan etkinlikleri çevreyi değiştirir."),
]
K1_C = [
 q("Bir öğrenci okulunun konumunu “Belediye binasının kuzeyinde, parkın doğusunda, köprüye 200 m uzaklıkta” diye anlatıyor. Bu anlatımda hangi kavramlar kullanılmıştır?", "Göreceli konum ve yönler", ["Mutlak konum ve iklim", "Doğal afetler", "Ekonomik faaliyetler"], "Yer, çevresindeki yapılara ve yönlere göre anlatılmıştır."),
 q("Bir şehrin eski fotoğraflarında geniş tarlalar görülürken bugünkü fotoğraflarda yüksek binalar görülüyor. Bu değişimin en önemli nedeni hangisi olabilir?", "Nüfus artışı ve şehirleşme", ["Depremlerin azalması", "Dağların yükselmesi", "İklimin tamamen değişmesi"], "Nüfus arttıkça konut ihtiyacı artar; tarım alanları yerleşime açılır."),
 q("Bir ova hem verimli tarım alanı hem de yeni sanayi bölgesi olarak planlanıyor. Çevre açısından en doğru karar hangisidir?", "Sanayiyi verimsiz alanlara kurup tarım arazisini korumak", ["Tüm ovayı fabrikalarla doldurmak", "Tarımı tamamen bırakmak", "Akarsuları kurutmak"], "Verimli toprak yeniden üretilemez; korunmalıdır."),
]
K[1] = {
 'kolay': uret(K1_K + [k1_arayon, k1_arayon2, grup_s(CEVRE, ["“{x}” doğal mı, beşerî mi bir çevre unsurudur?"], "{x} → {g}.", ekstra=["Ekonomik faaliyet", "Afet"]), dogru_s(S1, DS("Konum ve çevre"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_ters, k1_degis, grup_hangi_s(CEVRE, ["Aşağıdakilerden hangisi {g}dur?"]), dogru_s(S1, YS("Konum ve çevre"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_don, k1_degis, grup_hangi_s(CEVRE, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Afetler ve afet bilinci ----------------
AFET = {"Deprem": ["fay hatları üzerindeki yerler", "sağlam bina yapmak, eşyaları sabitlemek"], "Sel": ["akarsu yatakları ve yoğun yağışlı yerler", "dere yataklarına yapı yapmamak"],
        "Heyelan": ["Karadeniz gibi eğimli ve yağışlı yerler", "ağaçlandırma yapmak, istinat duvarı örmek"], "Çığ": ["kışın karlı, eğimli dağlık yerler", "çığ uyarılarına uymak, ağaçlandırma yapmak"],
        "Orman yangını": ["sıcak ve kuru yaz mevsiminde Akdeniz ve Ege", "ormanda ateş yakmamak, cam ve izmarit atmamak"]}
def k2_yer(R):
    a = R.choice(list(AFET))
    return q(f"Daha çok “{AFET[a][0]}” görülen afet hangisidir?", a, sec(R, a, [x for x in AFET if x != a]), f"{a}: {AFET[a][0]}.")
def k2_onlem(R):
    a = R.choice(list(AFET)); o = AFET[a][1]
    return q(f"“{o[0].upper() + o[1:]}” hangi afetin zararını azaltmaya yöneliktir?", a, sec(R, a, [x for x in AFET if x != a]), f"{a} → {o}.")
CANTA = {"Afet çantasında bulunması gereken bir malzeme": ["Su", "Konserve", "El feneri", "Yedek pil", "Düdük", "İlk yardım malzemesi", "Kimlik fotokopisi"],
         "Afet çantası için gereksiz bir malzeme": ["Oyun konsolu", "Ağır ansiklopedi", "Cam süs eşyası", "Masa lambası", "Bilgisayar monitörü"]}
S2 = [("Afetleri tamamen önleyemesek de zararlarını azaltabiliriz.", True, ""), ("Çığ en çok yaz aylarında ovalarda görülür.", False, "kışın karlı ve eğimli dağlık yerlerde görülür"),
      ("Türkiye'nin büyük bölümü deprem riski taşır.", True, ""), ("Deprem anında asansörle inilmelidir.", False, "asansör kullanılmaz"), ("Acil durumlarda 112 aranır.", True, ""),
      ("Dere yataklarına ev yapmak sel zararını artırır.", True, ""), ("Heyelan en çok düz ve kurak arazilerde görülür.", False, "eğimli ve yağışlı yerlerde görülür"),
      ("Depremde Çök-Kapan-Tutun hareketi yapılır.", True, ""), ("Ağaçlandırma heyelan ve çığ riskini azaltır.", True, ""), ("Ormanda piknik ateşini söndürmeden bırakmak güvenlidir.", False, "orman yangınına yol açabilir")]
K2_K = [
 q("Deprem anında yapılması gereken hareket hangisidir?", "Çök-Kapan-Tutun", ["Koş-Kaç-Atla", "Asansöre bin", "Balkondan atla"], "Çök-Kapan-Tutun hayat kurtarır."),
 q("Afet ve acil durumlarda aranacak numara hangisidir?", "112", ["155", "110", "177"], "112 acil çağrı numarasıdır."),
 q("Aşağıdakilerden hangisi doğal afettir?", "Sel", ["Trafik sıkışıklığı", "Elektrik faturası", "Sınav"], "Sel doğal bir afettir."),
 q("Afet çantasında neden düdük bulunur?", "Enkaz altında kalınırsa yerimizi bildirmek için", ["Müzik yapmak için", "Kuşları çağırmak için", "Süs olarak"], "Düdük sesi az enerjiyle uzaklara duyulur."),
]
K2_Z = [
 q("Karadeniz Bölgesi'nde heyelanın sık görülmesinin nedeni hangisidir?", "Bol yağış almasının ve eğimli arazilerinin olması", ["Kurak olması", "Düz ovalarının olması", "Kar yağmaması"], "Yağış toprağı ağırlaştırır, eğim kaymayı kolaylaştırır."),
 q("Deprem anında sınıfta bulunan öğrenciler ne yapmalıdır?", "Sıranın yanına çöküp başını korumalı, sıranın ayağından tutmalıdır.", ["Koridora koşmalıdır.", "Pencereden atlamalıdır.", "Asansöre binmelidir."], "Panik yapmadan Çök-Kapan-Tutun uygulanır."),
 q("Orman yangınları en çok hangi mevsimde ve bölgelerde görülür?", "Yazın Akdeniz ve Ege'de", ["Kışın Doğu Anadolu'da", "İlkbaharda Karadeniz'de", "Sonbaharda İç Anadolu'da"], "Sıcak ve kuru yaz mevsimi yangın riskini artırır."),
]
K2_Z += [
 q("Deprem sonrası binadan çıkarken hangisi yapılmamalıdır?", "Asansör kullanmak", ["Merdivenleri kullanmak", "Ayakkabı giymek", "Toplanma alanına gitmek"], "Depremden sonra elektrik kesilebilir; asansör kullanılmaz."),
 q("Afet sonrası toplanma alanlarının önceden bilinmesinin faydası hangisidir?", "Aile üyelerinin güvenli bir yerde buluşabilmesi", ["Afetin hiç olmaması", "Binaların sağlamlaşması", "Elektriğin kesilmemesi"], "Toplanma alanları güvenli buluşma noktalarıdır."),
 q("Sel tehlikesi olan bir bölgede yaşayanlar için en doğru davranış hangisidir?", "Yağışlı havalarda dere yataklarından uzak durmak", ["Dere kenarında piknik yapmak", "Selde araçla dereden geçmeye çalışmak", "Uyarıları dikkate almamak"], "Sel çok hızlı gelir; dere yataklarından uzak durulmalıdır."),
 q("Bir binanın depreme dayanıklılığını en çok ne belirler?", "Sağlam zemine ve kurallara uygun yapılması", ["Rengi", "Kat sayısının fazla olması", "Penceresinin büyüklüğü"], "Zemin ve yapı kalitesi depremde belirleyicidir."),
]
K2_C = [
 q("Bir ailenin evindeki dolaplar ve kitaplık duvara sabitlenmemiş. Deprem açısından bu durumun riski nedir ve ne yapılmalıdır?", "Devrilip yaralanmaya yol açabilir; dolaplar duvara sabitlenmelidir.", ["Hiçbir riski yoktur.", "Dolaplar balkona taşınmalıdır.", "Kitaplık boşaltılıp atılmalıdır."], "Sabitlenmemiş eşyalar depremde en büyük tehlikelerdendir."),
 q("Bir köyün dere yatağına yakın evleri her yıl sel nedeniyle zarar görüyor. Kalıcı çözüm hangisidir?", "Evleri dere yatağından uzak, güvenli alanlara taşımak", ["Evlerin önüne kum torbası koymak ve beklemek", "Dereye çöp dökmek", "Ağaçları kesmek"], "Sel riskini azaltmanın en etkili yolu dere yatağına yapı yapmamaktır."),
 q("Afetleri “doğal olay” ve “afet” olarak ayıran durum hangisidir?", "Doğal olayın insanlara can ve mal kaybı yaşatması", ["Olayın gündüz olması", "Olayın kısa sürmesi", "Olayın televizyonda gösterilmesi"], "İnsansız bir bölgedeki deprem doğal olaydır; can ve mal kaybı yaşanınca afet olur."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_yer, grup_hangi_s(CANTA, ["Aşağıdakilerden hangisi {g}dir?"]), dogru_s(S2, DS("Afetler"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_onlem, k2_yer, dogru_s(S2, YS("Afetler ve afet bilinci"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [k2_onlem, grup_hangi_s(CANTA, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

# ---------------- K3 Kara komşuları ----------------
KOM = [("Bulgaristan", "Sofya", "Kuzeybatı"), ("Yunanistan", "Atina", "Batı"), ("Gürcistan", "Tiflis", "Kuzeydoğu"), ("Ermenistan", "Erivan", "Doğu"),
       ("Azerbaycan (Nahçıvan)", "Bakü", "Doğu"), ("İran", "Tahran", "Doğu"), ("Irak", "Bağdat", "Güneydoğu"), ("Suriye", "Şam", "Güney")]
KAPI = [("Kapıkule", "Bulgaristan"), ("Sarp", "Gürcistan"), ("Gürbulak", "İran"), ("Habur", "Irak"), ("Cilvegözü", "Suriye"), ("İpsala", "Yunanistan"), ("Dilucu", "Azerbaycan (Nahçıvan)")]
DEGIL = ["Rusya", "Mısır", "Ukrayna", "Romanya", "Suudi Arabistan", "İtalya", "Kazakistan"]
GEN = {"Bulgaristan": "Bulgaristan'ın", "Yunanistan": "Yunanistan'ın", "Gürcistan": "Gürcistan'ın", "Ermenistan": "Ermenistan'ın", "Azerbaycan (Nahçıvan)": "Azerbaycan'ın",
       "İran": "İran'ın", "Irak": "Irak'ın", "Suriye": "Suriye'nin"}
def k3_baskent(R):
    u, b, _ = R.choice(KOM)
    if R.random() < 0.5:
        return q(f"Kara komşumuz {GEN[u]} başkenti hangisidir?", b, sec(R, b, [x[1] for x in KOM if x[1] != b]), f"{u} → {b}.")
    return q(f"Başkenti {b} olan kara komşumuz hangisidir?", u, sec(R, u, [x[0] for x in KOM if x[0] != u]), f"{b}, {GEN[u]} başkentidir.")
def k3_kapi(R):
    k, u = R.choice(KAPI)
    return q(f"{k} sınır kapısı hangi ülkeye açılır?", u, sec(R, u, [x[0] for x in KOM if x[0] != u]), f"{k} → {u}.")
def k3_degil(R):
    d = R.choice(DEGIL); yan = R.sample([x[0] for x in KOM], 3)
    return q("Aşağıdakilerden hangisi Türkiye'nin kara komşularından biri değildir?", d, yan, f"{d} kara komşumuz değildir. Kara komşularımız: Bulgaristan, Yunanistan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak, Suriye.")
def k3_yon(R):
    u, _, y = R.choice([k for k in KOM if k[2] in ("Kuzeybatı", "Batı", "Kuzeydoğu", "Güney", "Güneydoğu")])
    return q(f"{u} Türkiye'nin hangi yönündedir?", y, sec(R, y, ["Kuzeybatı", "Batı", "Kuzeydoğu", "Doğu", "Güneydoğu", "Güney"]), f"{u} → Türkiye'nin {y.lower()} komşusu.")
S3 = [("Türkiye'nin 8 kara komşusu vardır.", True, ""), ("Türkiye'nin en uzun kara sınırı Suriye iledir.", True, ""), ("Kapıkule sınır kapısı İran'a açılır.", False, "Bulgaristan'a açılır"),
      ("Türkiye'nin en kısa kara sınırı Nahçıvan iledir.", True, ""), ("Rusya Türkiye'nin kara komşusudur.", False, "Rusya ile kara sınırımız yoktur"), ("Gürcistan'ın başkenti Tiflis'tir.", True, ""),
      ("Azerbaycan ile aynı soydan geliriz.", True, "bir millet iki devlet"), ("Yunanistan Türkiye'nin doğusundadır.", False, "batısındadır"), ("Sınır kapıları ticaret ve ulaşımı kolaylaştırır.", True, ""),
      ("Irak'ın başkenti Şam'dır.", False, "Irak'ın başkenti Bağdat'tır; Şam Suriye'nin başkentidir")]
K3_K = [
 q("Türkiye'nin kara yoluyla sınır komşusu olan ülkelerin sayısı kaçtır?", "8", ["5", "6", "10"], "Türkiye'nin 8 kara komşusu vardır."),
 q("Türkiye'nin batısındaki kara komşularından biri hangisidir?", "Yunanistan", ["İran", "Irak", "Gürcistan"], "Yunanistan batıdadır."),
 q("“Bir millet iki devlet” sözüyle anlatılan kardeş ülke hangisidir?", "Azerbaycan", ["Bulgaristan", "Yunanistan", "Irak"], "Azerbaycan ile aynı soydan geliriz."),
]
K3_Z = [
 q("Türkiye'nin güneydoğusundaki kara komşusu hangisidir?", "Irak", ["Gürcistan", "Bulgaristan", "Yunanistan"], "Irak güneydoğudadır."),
 q("Türkiye'nin kara sınırı en kısa olan komşusu hangisidir?", "Azerbaycan (Nahçıvan)", ["Suriye", "İran", "Bulgaristan"], "En kısa sınır Nahçıvan iledir."),
 q("Komşu ülkelerle iyi ilişkiler kurmanın Türkiye'ye faydası hangisidir?", "Ticaret, turizm ve kültürel iş birliğinin artması", ["Sınırların kapanması", "Ticaretin durması", "Turistlerin azalması"], "İyi komşuluk ekonomik ve kültürel kazanç sağlar."),
]
K3_C = [
 q("Bir tır şoförü İstanbul'dan Gürcistan'a mal götürecek. Hangi sınır kapısını kullanması en uygundur?", "Sarp", ["Kapıkule", "Habur", "Cilvegözü"], "Sarp sınır kapısı Gürcistan'a açılır."),
 q("Türkiye'nin kara komşuları batıdan doğuya doğru sıralanırsa ilk iki ülke hangileri olur?", "Yunanistan ve Bulgaristan", ["İran ve Irak", "Gürcistan ve Ermenistan", "Suriye ve Irak"], "Trakya'da batıda Yunanistan ve Bulgaristan vardır."),
 q("Aşağıdaki ülkelerden hangisinin Türkiye ile hem kara sınırı vardır hem de bu ülke Türkiye'nin güneyindedir?", "Suriye", ["Gürcistan", "Bulgaristan", "Mısır"], "Suriye güney komşumuzdur; Mısır ile kara sınırımız yoktur."),
]
K[3] = {
 'kolay': uret(K3_K + [k3_baskent, k3_degil, k3_yon, dogru_s(S3, DS("Kara komşularımız"))], 15, tavan=3),
 'zor': uret(K3_Z + [k3_kapi, k3_baskent, k3_yon, dogru_s(S3, YS("Kara komşularımız"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_kapi, k3_degil, oncul_s(S3), oncul_s(S3, 4)], 15, tavan=3),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([
   q("Kuzey ile batı arasındaki ara yön hangisidir?", "Kuzeybatı", ["Kuzeydoğu", "Güneybatı", "Güneydoğu"], "Kuzey ve batının arası kuzeybatıdır."),
   q("Köprü hangi çevre unsuruna örnektir?", "Beşerî", ["Doğal", "Afet", "Yön"], "İnsan yapımı unsurlar beşerîdir."),
   q("Deprem sırasında güvenli bir davranış hangisidir?", "Sağlam bir masanın yanına çöküp başı korumak", ["Merdivenlerden koşarak inmek", "Pencerenin önünde durmak", "Asansöre binmek"], "Çök-Kapan-Tutun uygulanır."),
   q("Bulgaristan'ın başkenti hangisidir?", "Sofya", ["Atina", "Tiflis", "Bakü"], "Sofya Bulgaristan'ın başkentidir."),
   q("Afetlerin zararlarını azaltmak için ne yapılmalıdır?", "Önceden hazırlık yapılmalı ve bilinçli olunmalıdır.", ["Hiçbir şey yapılmamalıdır.", "Afetler beklenip sonra düşünülmelidir.", "Afet çantası hazırlanmamalıdır."], "Hazırlık zararı azaltır."),
   q("Türkiye'nin kuzeydoğusundaki kara komşusu hangisidir?", "Gürcistan", ["Suriye", "Yunanistan", "Irak"], "Gürcistan kuzeydoğudadır."),
   q("Kışın karlı ve eğimli dağlarda görülen afet hangisidir?", "Çığ", ["Orman yangını", "Sel", "Kuraklık"], "Çığ, karın eğimli yamaçtan kaymasıdır."),
   q("Doğal çevre unsurlarına örnek hangisidir?", "Orman ve akarsu", ["Fabrika ve köprü", "Okul ve hastane", "Yol ve baraj"], "Orman ve akarsu doğaldır."),
   q("Gürbulak sınır kapısıyla gidilen komşu ülkenin başkenti hangisidir?", "Tahran", ["Bağdat", "Şam", "Erivan"], "Gürbulak İran'a açılır; İran'ın başkenti Tahran'dır."),
   q("Afet çantasında hangisi bulunmalıdır?", "El feneri", ["Oyuncak araba", "Kalın roman", "Cam vazo"], "El feneri elektrik kesildiğinde gereklidir."),
   q("Güney ile doğu arasındaki ara yön hangisidir?", "Güneydoğu", ["Güneybatı", "Kuzeydoğu", "Kuzeybatı"], "Güney ve doğunun arası güneydoğudur."),
   q("Türkiye'nin güneyindeki kara komşusu hangisidir?", "Suriye", ["Bulgaristan", "Gürcistan", "Yunanistan"], "Suriye güneydedir."),
   q("İnsanlar tarafından yapılmış çevre unsurlarına ne ad verilir?", "Beşerî çevre", ["Doğal çevre", "İklim", "Yer şekli"], "Bina, yol, köprü beşerî çevredir."),
   q("Ermenistan'ın başkenti hangisidir?", "Erivan", ["Tiflis", "Bakü", "Sofya"], "Erivan Ermenistan'ın başkentidir."),
   q("Bir yerin haritada nerede olduğunu bulmak için hangisi en çok işe yarar?", "Yönleri ve çevresindeki yerleri bilmek", ["Nüfusunu bilmek", "Yemeklerini bilmek", "Tarihini bilmek"], "Yön ve çevre bilgisi konumu belirlemeye yardım eder."),
   q("Ağaçlandırma hangi afetlere karşı koruyucudur?", "Heyelan, sel ve çığ", ["Yalnızca deprem", "Yalnızca kuraklık", "Hiçbiri"], "Ağaçlar toprağı ve karı tutar, suyu emer."),
   k2_yer, dogru_s(SU, DS("Evimiz Dünya")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir öğrenci evinin konumunu “Camiinin güneyinde, pazar yerinin doğusunda” diye anlatıyor. Öğrencinin evi camiye göre nerededir?", "Güneyinde", ["Kuzeyinde", "Doğusunda", "Batısında"], "Anlatıma göre ev caminin güneyindedir."),
   q("Bir haritada okul merkezde, park okulun tam kuzeyinde, hastane parkın tam doğusunda ise hastane okula göre hangi yöndedir?", "Kuzeydoğu", ["Kuzeybatı", "Güneydoğu", "Batı"], "Kuzeye sonra doğuya gidilen yer kuzeydoğudadır."),
   q("Sel ve heyelanın ortak önlemi hangisidir?", "Ağaçlandırma yapmak", ["Ormanları kesmek", "Dere yataklarına ev yapmak", "Yamaçları kazmak"], "Ağaçlar toprağı tutar ve suyu emer."),
   q("Habur sınır kapısının açıldığı ülkenin başkenti hangisidir?", "Bağdat", ["Şam", "Tahran", "Tiflis"], "Habur Irak'a açılır; başkenti Bağdat'tır."),
   q("Bir okulda deprem tatbikatı yapılmasının amacı hangisidir?", "Gerçek bir depremde doğru ve hızlı davranmayı alışkanlık hâline getirmek", ["Dersleri iptal etmek", "Öğrencileri korkutmak", "Binayı test etmek"], "Tatbikat panik olmadan doğru davranmayı sağlar."),
   q("Bir ildeki baraj gölü yapımı sonucunda bazı köylerin taşınması neyi gösterir?", "Beşerî faaliyetlerin çevreyi ve yerleşmeyi değiştirdiğini", ["Doğal çevrenin hiç değişmediğini", "Baraj yapımının doğal afet olduğunu", "Köylerin doğal unsur olduğunu"], "İnsanlar çevreyi değiştirir; bu değişim yaşamı da etkiler."),
   q("Doğu Anadolu'da çığ, Karadeniz'de heyelan sık görülür. Bu durum afetlerle ilgili hangi yargıyı destekler?", "Afetlerin görülme sıklığı bölgenin iklim ve yer şekillerine bağlıdır.", ["Afetler her yerde aynı sıklıkta görülür.", "Afetler yalnızca kışın olur.", "Afetler insan yapımıdır."], "Coğrafi özellikler afet türünü belirler."),
   q("Türkiye'nin doğusundaki kara komşularının tamamı hangi seçenekte verilmiştir?", "Ermenistan, Azerbaycan (Nahçıvan), İran", ["Irak, Suriye, İran", "Bulgaristan, Yunanistan, Gürcistan", "Gürcistan, Irak, Suriye"], "Doğu komşularımız Ermenistan, Nahçıvan ve İran'dır."),
   q("Bir ailenin afet planı hazırlarken öncelikle yapması gereken hangisidir?", "Afet sonrası buluşma noktası belirlemek ve iletişim bilgilerini paylaşmak", ["Afet çantasını bodruma kilitlemek", "Plan yapmayı ertelemek", "Yalnızca bir kişinin planı bilmesi"], "Aile üyelerinin birbirini bulabilmesi için buluşma noktası şarttır."),
   q("Bir yeri çevresindeki dağ, deniz, il gibi unsurlarla anlatmanın amacı nedir?", "O yerin nerede olduğunu kolayca anlatabilmek", ["Yerin nüfusunu öğrenmek", "Yerin tarihini anlatmak", "Yerin ekonomisini açıklamak"], "Göreceli konum yeri tanıtmayı kolaylaştırır."),
   q("Kapıkule ve İpsala sınır kapılarının ortak özelliği hangisidir?", "İkisi de Trakya'da, Edirne ilindedir.", ["İkisi de İran'a açılır.", "İkisi de Karadeniz kıyısındadır.", "İkisi de Suriye sınırındadır."], "Kapıkule Bulgaristan'a, İpsala Yunanistan'a açılır; ikisi de Edirne'dedir."),
   q("Bir köyde fabrika kurulduktan sonra derede balıkların azaldığı görülüyor. En olası neden hangisidir?", "Fabrika atıklarının dereyi kirletmesi", ["Derenin doğal olarak ısınması", "Balıkların göç mevsimi", "Köyde nüfusun azalması"], "Beşerî faaliyetler doğal çevreyi olumsuz etkileyebilir."),
   q("Deprem çantasındaki suyun ve konservenin belirli aralıklarla değiştirilmesinin nedeni nedir?", "Son kullanma tarihlerinin geçmemesi", ["Çantanın ağırlaşması", "Renklerinin solması", "Çantanın küçülmesi"], "Bozulan yiyecek ve su afet anında işe yaramaz."),
   q("Türkiye ile kara sınırı olmayan, ancak deniz yoluyla komşu sayılabilecek ülke hangisidir?", "Rusya", ["Bulgaristan", "Gürcistan", "İran"], "Rusya ile Karadeniz üzerinden komşuyuz; kara sınırımız yoktur."),
   q("Aynı il içinde bir ilçenin dağlık, diğerinin ovalık olması hangi kavramla ilgilidir?", "Doğal çevrenin yerden yere farklılık göstermesi", ["Beşerî çevrenin aynı olması", "Afetlerin her yerde aynı olması", "Ara yönlerin değişmesi"], "Doğal çevre yer şekilleri ve iklime göre değişir."),
   k1_ters, k3_kapi, k2_onlem, dogru_s(SU, YS("Evimiz Dünya"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci sabah Güneş'in doğduğu tarafa bakarak duruyor. Sağ eli hangi yönü gösterir?", "Güney", ["Kuzey", "Batı", "Doğu"], "Güneş doğudan doğar; doğuya bakan kişinin sağı güney, solu kuzeydir."),
   q("Akşam Güneş'in battığı tarafa bakan bir öğrencinin sırtı hangi yöne dönüktür?", "Doğu", ["Batı", "Kuzey", "Güney"], "Güneş batıda batar; batıya bakanın arkası doğudur."),
   q("Bir köyde ormanlık yamaçlar kesilip tarla yapılıyor; birkaç yıl sonra yağışlı mevsimde toprak kayması yaşanıyor. Bu olaylar arasındaki ilişki hangisidir?", "Ağaçların kesilmesi toprağı tutan kökleri ortadan kaldırıp heyelan riskini artırmıştır.", ["Heyelanın ağaçlarla ilgisi yoktur.", "Tarla yapmak heyelanı önler.", "Heyelan yalnızca depremle olur."], "Bitki örtüsü toprağı tutar; yok edilince heyelan kolaylaşır."),
   q("Türkiye'nin komşularıyla ilişkileri açısından sınır kapılarının sayısının artırılması en çok hangi alanı olumlu etkiler?", "Ticaret ve turizm", ["Deprem riski", "İklim", "Yer şekilleri"], "Sınır kapıları mal ve insan geçişini kolaylaştırır."),
   q("Bir haritada A kenti B'nin batısında, C kenti de A'nın güneyindedir. C kenti B'ye göre hangi yöndedir?", "Güneybatı", ["Kuzeydoğu", "Güneydoğu", "Kuzeybatı"], "Batıya sonra güneye gidilen yer güneybatıdır."),
   q("Bir şehirde yapılan yeni binaların depreme dayanıklı olması için hangi uygulama en etkilidir?", "Zemin etüdü yapılması ve yönetmeliklere uygun inşaat yapılması", ["Binaların daha yüksek yapılması", "Bina sayısının artırılması", "Binaların renkli boyanması"], "Sağlam zemin ve kurallara uygun yapı can kaybını azaltır."),
   q("Türkiye'nin kara komşularından hangisiyle hem kara sınırımız vardır hem de bu ülkenin başkenti Kafkasya'dadır?", "Gürcistan", ["Irak", "Yunanistan", "Suriye"], "Tiflis Kafkasya'da bulunan Gürcistan'ın başkentidir."),
   q("Akdeniz kıyısında yazın çıkan orman yangınlarının sayısını azaltmak için hangi önlem öncelikli olmalıdır?", "Ormanlarda ateş yakmayı yasaklamak ve halkı bilinçlendirmek", ["Ormanları tamamen kesmek", "Yangın söndürme uçaklarını kaldırmak", "Ormanlara çöp bırakmak"], "Yangınların çoğu insan kaynaklıdır; önlem bilinçle başlar."),
   q("Bir öğrenci “Yaşadığım ilde deprem olmaz, hazırlığa gerek yok.” diyor. Bu düşünceye en uygun cevap hangisidir?", "Türkiye'nin büyük bölümü deprem riski taşır; her yerde hazırlıklı olmak gerekir.", ["Doğrudur, deprem yalnızca büyük şehirlerde olur.", "Depremde hazırlığın faydası yoktur.", "Yalnızca okullar hazırlıklı olmalıdır."], "Türkiye deprem kuşağındadır; hazırlık her yerde gereklidir."),
   q("Bir yerin göreceli konumu zamanla değişebilir mi? En doğru açıklama hangisidir?", "Evet; çevresine yeni yapılar, yollar ya da barajlar eklendikçe anlatım değişebilir.", ["Hayır; göreceli konum hiç değişmez.", "Evet; yer kendi kendine yer değiştirir.", "Hayır; göreceli konum yalnızca iklimle ilgilidir."], "Göreceli konum çevredeki unsurlara bağlıdır; çevre değişince anlatım da değişir."),
   q("Türkiye'nin 8 kara komşusundan kaç tanesi doğu yönündedir?", "3", ["1", "2", "5"], "Ermenistan, Azerbaycan (Nahçıvan) ve İran doğudadır."),
   oncul_s(SU), oncul_s(SU, 4), k1_don,
  ], 20, tavan=3),
}
