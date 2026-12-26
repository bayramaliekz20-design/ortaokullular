# 5. sınıf Fen Bilimleri · 3. ünite: Canlıların Yapısına Yolculuk
K = {}

# ---------------- K1 Hücre ----------------
YAPI = {"Hücre zarı": "madde giriş-çıkışını denetler", "Sitoplazma": "yaşamsal olayların gerçekleştiği sıvı kısımdır", "Çekirdek": "hücreyi yönetir ve kalıtsal bilgiyi taşır",
        "Hücre duvarı": "bitki hücresini dıştan sarar, koruma ve şekil verir", "Kloroplast": "fotosentez yapar ve bitkiye yeşil renk verir", "Koful": "su ve maddeleri depolar"}
F1 = [(k, v[0].upper() + v[1:]) for k, v in YAPI.items()] + [("Hücre", "Canlıların yapısını oluşturan en küçük yapı birimi"), ("Mikroskop", "Hücre gibi çok küçük yapıları büyüterek göstermeye yarayan araç")]
BH = {"yalnız bitki hücresinde bulunan": ["Hücre duvarı", "Kloroplast"], "hem bitki hem hayvan hücresinde bulunan": ["Hücre zarı", "Sitoplazma", "Çekirdek", "Koful"]}
def k1_gorev(R):
    k = R.choice(list(YAPI)); v = YAPI[k]
    return q(f"Hücrede “{v}” görevini yapan yapı hangisidir?", k, sec(R, k, [x for x in YAPI if x != k]), f"{k} {v}.")
def k1_gozlem(R):
    D = R.choice([("hücre duvarı ve kloroplast görülüyor", "Bitki hücresi", "Hücre duvarı ve kloroplast yalnızca bitki hücresinde bulunur."),
                  ("hücre duvarı ve kloroplast görülmüyor, şekli yuvarlak ve düzensiz", "Hayvan hücresi", "Hücre duvarı ve kloroplastın olmaması, yuvarlak şekil hayvan hücresinin özelliğidir."),
                  ("köşeli bir şekil ve tek büyük koful görülüyor", "Bitki hücresi", "Bitki hücrelerinin şekli köşelidir ve kofulları büyük, az sayıdadır."),
                  ("çok sayıda küçük koful görülüyor ve hücre duvarı yok", "Hayvan hücresi", "Hayvan hücrelerinde koful küçük ve çok sayıdadır; hücre duvarı yoktur.")])
    org = R.choice(["Bir öğrenci mikroskopta incelediği bir hücrede", "Laboratuvarda gözlenen bir hücre örneğinde", "Mikroskop görüntüsündeki hücrede"])
    return q(f"{org} {D[0]}. Bu hücre hangisidir?", D[1], ["Bitki hücresi" if D[1] != "Bitki hücresi" else "Hayvan hücresi", "Hücre değildir", "Bitki ve hayvan hücresinden hangisi olduğu anlaşılamaz"], D[2])
S1 = [("Hayvan hücresinde hücre duvarı yoktur.", True, ""), ("Bitki hücresinde kloroplast bulunur.", True, ""), ("Hücre çıplak gözle kolayca görülür.", False, "hücreler mikroskopla görülür"),
      ("Çekirdek hücreyi yönetir.", True, ""), ("Hayvan hücresinde kloroplast bulunur.", False, "kloroplast yalnızca bitki hücresinde bulunur"), ("Hücre zarı madde giriş-çıkışını denetler.", True, ""),
      ("Bitki hücresinin kofulu büyük ve az sayıdadır.", True, ""), ("Hayvan hücreleri köşeli ve belirli şekillidir.", False, "hayvan hücreleri yuvarlak ve değişken şekillidir"),
      ("Sitoplazma hücrenin dış kılıfıdır.", False, "sitoplazma hücrenin içindeki sıvı kısımdır"), ("Hücre duvarı yalnızca bitki hücresinde bulunur.", True, ""),
      ("Hücre canlıların en küçük yapı birimidir.", True, ""), ("Hücre zarı yalnızca bitki hücresinde bulunur.", False, "hücre zarı her iki hücrede de vardır")]
K1_K = [
 q("Soğan zarı hücrelerini incelemek isteyen bir öğrenci hangi aracı kullanmalıdır?", "Mikroskop", ["Teleskop", "Dürbün", "Dinamometre"], "Hücreler çok küçüktür; mikroskopla incelenir."),
 q("Bitkilere yeşil rengini veren yapı hangisidir?", "Kloroplast", ["Çekirdek", "Hücre zarı", "Sitoplazma"], "Kloroplast fotosentez yapar ve yeşil renk verir."),
 q("Bitki hücresinin en dışında bulunan yapı hangisidir?", "Hücre duvarı", ["Hücre zarı", "Çekirdek", "Koful"], "Bitki hücresinde hücre duvarı hücre zarının dışındadır."),
 q("Hayvan hücresinin en dışında bulunan yapı hangisidir?", "Hücre zarı", ["Hücre duvarı", "Kloroplast", "Çekirdek"], "Hayvan hücresinde hücre duvarı yoktur; en dıştaki yapı hücre zarıdır."),
 q("Bir hücrenin temel üç kısmı hangi seçenekte doğru verilmiştir?", "Hücre zarı, sitoplazma, çekirdek", ["Hücre duvarı, kloroplast, koful", "Kalp, mide, akciğer", "Doku, organ, sistem"], "Bütün hücrelerde ortak üç temel kısım hücre zarı, sitoplazma ve çekirdektir."),
 q("Hayvan hücrelerinin şekli genellikle nasıldır?", "Yuvarlak ve değişken", ["Köşeli ve belirli", "Her zaman kare", "Üçgen"], "Hayvan hücrelerinde hücre duvarı olmadığı için şekilleri yuvarlak ve değişkendir."),
]
K1_Z = [
 q("Hayvan hücrelerinde fotosentez yapılamamasının nedeni hangisidir?", "Kloroplast bulunmaması", ["Çekirdek bulunmaması", "Hücre zarı bulunmaması", "Sitoplazma bulunmaması"], "Fotosentez kloroplastta yapılır; hayvan hücresinde kloroplast yoktur."),
 q("Bitki hücrelerinin köşeli ve belirli bir şekle sahip olmasını sağlayan yapı hangisidir?", "Hücre duvarı", ["Kloroplast", "Çekirdek", "Sitoplazma"], "Hücre duvarı bitki hücresine şekil ve dayanıklılık verir."),
 q("Bir hücrenin çekirdeği zarar görürse ilk olarak hangisi beklenir?", "Hücrenin yönetimi ve çalışması bozulur.", ["Hücre daha hızlı çoğalır.", "Hücre fotosentez yapmaya başlar.", "Hücre duvarı kalınlaşır."], "Çekirdek hücrenin yönetim merkezidir."),
 q("Hem bitki hem hayvan hücresinde ortak olan yapılar hangi seçenekte birlikte verilmiştir?", "Hücre zarı ve çekirdek", ["Hücre duvarı ve kloroplast", "Kloroplast ve çekirdek", "Hücre duvarı ve hücre zarı"], "Hücre zarı, sitoplazma ve çekirdek her iki hücrede de vardır."),
]
K1_C = [
 q("Bir bitkinin kökünden alınan hücrelerde kloroplast görülmemiştir. Bu gözlemle ilgili hangisi doğrudur?", "Kök toprak altında ışık almadığı için kloroplast bulunmayabilir; yine de bitki hücresidir.", ["Bu hücreler hayvan hücresidir.", "Bu hücrelerin çekirdeği yoktur.", "Bu hücreler fotosentez yapar."], "Kloroplast ışık alan yeşil kısımlarda bulunur. Hücre duvarı varsa hücre yine bitki hücresidir."),
 q("Bir öğrenci “Bitki hücresi hücre duvarı ile korunduğu için hücre zarına ihtiyacı yoktur.” diyor. Bu düşünceyle ilgili hangisi doğrudur?", "Yanlıştır; hücre zarı madde giriş-çıkışını denetler, bu görevi hücre duvarı yapmaz.", ["Doğrudur; bitki hücresinde hücre zarı yoktur.", "Doğrudur; hücre duvarı her şeyi denetler.", "Yanlıştır; bitki hücresinde hücre duvarı yoktur."], "Bitki hücresinde hem hücre duvarı hem hücre zarı vardır; görevleri farklıdır."),
 q("Tuzlu suya bırakılan marul yapraklarının kısa sürede pörsümesi hücrenin hangi yapısının görevini gösterir?", "Hücre zarının madde (su) giriş-çıkışını denetlemesi", ["Kloroplastın fotosentez yapması", "Çekirdeğin kalıtsal bilgi taşıması", "Hücre duvarının yeşil renk vermesi"], "Hücreden dışarı su çıkışı hücre zarı aracılığıyla olur; kofuldaki su azalınca yaprak pörsür."),
 q("Mikroskopta 400 kat büyütülen bir hücre ekranda 4 mm görünüyor. Hücrenin gerçek büyüklüğü yaklaşık ne kadardır?", "0,01 mm", ["4 mm", "1 mm", "0,4 mm"], "Gerçek boy = görünen boy ÷ büyütme = 4 ÷ 400 = 0,01 mm."),
]
K[1] = {
 'kolay': uret(K1_K + [k1_gorev, tanim_s(F1, bol=(6, None)), grup_hangi_s(BH, ["Aşağıdakilerden hangisi {g} bir yapıdır?"]), dogru_s(S1, DS("Hücre"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_gozlem, kavram_s(F1, bol=(0, 6), soru="“{k}” ile ilgili verilen bilgilerden hangisi doğrudur?"), dogru_s(S1, YS("Bitki ve hayvan hücreleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_gozlem, grup_hangi_s(BH, ["Aşağıdakilerden hangisi {g} yapılardan biri değildir?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Hücreden organizmaya ----------------
BASAMAK = ["Hücre", "Doku", "Organ", "Sistem", "Organizma"]
ORNEK = {"Hücre": ["Kas hücresi", "Sinir hücresi", "Kemik hücresi", "Deri hücresi"], "Doku": ["Kas dokusu", "Kan", "Sinir dokusu", "Kemik dokusu"],
         "Organ": ["Kalp", "Mide", "Akciğer", "Beyin", "Böbrek"], "Sistem": ["Dolaşım sistemi", "Sindirim sistemi", "Solunum sistemi", "Destek ve hareket sistemi"],
         "Organizma": ["İnsan", "Kedi", "Elma ağacı", "Kurbağa"]}
SIS = {"Sindirim sistemi": ["Mide", "Bağırsak", "Yemek borusu"], "Dolaşım sistemi": ["Kalp", "Damarlar"], "Solunum sistemi": ["Akciğer", "Soluk borusu"], "Destek ve hareket sistemi": ["Kemikler", "Kaslar", "Eklemler"]}
def k2_sonra(R):
    i = R.randrange(4); yon = R.choice(["sonra", "önce"])
    if yon == "önce": i += 1
    d = BASAMAK[i + 1] if yon == "sonra" else BASAMAK[i - 1]
    return q(f"Canlılardaki yapılanma basamaklarında “{BASAMAK[i]}” basamağından hemen {yon} hangisi gelir?", d, sec(R, d, [b for b in BASAMAK if b != d and b != BASAMAK[i]]),
             "Sıralama: Hücre → Doku → Organ → Sistem → Organizma.")
def k2_buyuk(R):
    a, b = R.sample(BASAMAK, 2); oa, ob = R.choice(ORNEK[a]), R.choice(ORNEK[b])
    if BASAMAK.index(a) < BASAMAK.index(b): a, b, oa, ob = b, a, ob, oa
    return q(f"“{oa}” ile “{ob}” karşılaştırıldığında hangisi doğrudur?", f"{oa}, {ob}'dan daha büyük (üst) bir basamaktır." if False else f"{oa} daha üst bir yapılanma basamağıdır.",
             [f"{ob} daha üst bir yapılanma basamağıdır.", "İkisi aynı basamaktadır.", "İkisi de hücre basamağındadır."], f"{oa} → {a}, {ob} → {b}. Sıra: Hücre → Doku → Organ → Sistem → Organizma.")
S2 = [("Doku, aynı yapı ve görevdeki hücrelerin topluluğudur.", True, ""), ("Kalp bir organdır.", True, ""), ("Kan bir organdır.", False, "kan bir dokudur"),
      ("Organlar bir araya gelerek sistemleri oluşturur.", True, ""), ("Sistem, organdan küçük bir basamaktır.", False, "sistem organdan büyüktür"), ("Sistemler bir araya gelerek organizmayı oluşturur.", True, ""),
      ("Mide sindirim sisteminde yer alır.", True, ""), ("Doku, organdan büyük bir basamaktır.", False, "doku organı oluşturur, organdan küçüktür"), ("En küçük yapı birimi hücredir.", True, ""),
      ("Akciğer dolaşım sisteminin organıdır.", False, "akciğer solunum sistemindedir"), ("Bir organda birden çok doku bulunabilir.", True, "")]
K2_K = [
 q("Canlılarda yapılanma basamaklarının doğru sıralaması hangisidir?", "Hücre → Doku → Organ → Sistem → Organizma", ["Organ → Doku → Hücre → Sistem → Organizma", "Hücre → Organ → Doku → Sistem → Organizma", "Doku → Hücre → Organ → Organizma → Sistem"], "Küçükten büyüğe sıra budur."),
 q("Ortak görevi yapan organların oluşturduğu yapıya ne ad verilir?", "Sistem", ["Doku", "Hücre", "Organizma"], "Ortak görev yapan organlar sistemi oluşturur."),
 q("Aşağıdakilerden hangisi bir sistemdir?", "Dolaşım sistemi", ["Kalp", "Kas dokusu", "Sinir hücresi"], "Kalp organ, kas dokusu doku, sinir hücresi hücredir."),
 q("Kalbin bulunduğu sistem hangisidir?", "Dolaşım sistemi", ["Sindirim sistemi", "Solunum sistemi", "Boşaltım sistemi"], "Kalp kanı pompalar; dolaşım sisteminin organıdır."),
 q("Yapılanma basamaklarının en büyüğü hangisidir?", "Organizma", ["Sistem", "Organ", "Doku"], "Sistemler bir araya gelerek canlıyı yani organizmayı oluşturur."),
]
K2_Z = [
 q("Mide; kas, sinir ve epitel dokularından oluşur. Bu bilgi aşağıdakilerden hangisini destekler?", "Organlar farklı dokuların bir araya gelmesiyle oluşur.", ["Mide bir hücredir.", "Doku organdan büyüktür.", "Bir organda yalnız bir tür doku bulunur."], "Organ, birden çok dokunun bir araya gelmesiyle oluşur."),
 q("Kanın bir doku olarak kabul edilmesinin nedeni hangisidir?", "Benzer yapı ve görevdeki hücrelerden oluşması", ["Bir organın içinde olması", "Sıvı olması", "Kırmızı renkli olması"], "Doku, aynı yapı ve görevdeki hücrelerin topluluğudur; kan da böyledir."),
 q("Bir kas hücresinden insana giden yolda “kas dokusu → ? → dolaşım sistemi” boşluğuna ne gelmelidir?", "Kalp", ["Kan", "Akciğer", "Sinir hücresi"], "Kalp kası dokusu kalbi oluşturur; kalp dolaşım sisteminin organıdır."),
]
K2_C = [
 q("Tek hücreli bir canlı (örneğin amip) için hangisi söylenebilir?", "Tek hücresiyle bütün yaşamsal olayları yapar; doku, organ ve sistem basamakları yoktur.", ["Doku ve organları vardır.", "Canlı sayılmaz.", "Sistemleri vardır ama hücresi yoktur."], "Tek hücrelilerde organizma tek bir hücreden oluşur."),
 q("Bir öğrenci “Kalp bir sistemdir çünkü kanı bütün vücuda pompalar.” diyor. Bu düşüncenin hatası nedir?", "Kalp tek başına bir organdır; damarlar ve kanla birlikte dolaşım sistemini oluşturur.", ["Kalp bir dokudur.", "Kalp bir hücredir.", "Kalbin görevi kan pompalamak değildir."], "Sistem, ortak görevi yapan birden çok organdan oluşur."),
 q("Aşağıdaki eşleştirmelerden hangisi <b>yanlıştır</b>?", "Akciğer – Doku", ["Sinir hücresi – Hücre", "Kemik dokusu – Doku", "Sindirim sistemi – Sistem"], "Akciğer bir organdır; solunum sisteminde yer alır."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_sonra, grup_s(ORNEK, ["“{x}” hangi yapılanma basamağına örnektir?"], "{x} → {g}."), dogru_s(S2, DS("Hücreden organizmaya"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_buyuk, grup_s(SIS, ["“{x}” hangi sistemde yer alır?"], "{x} → {g}."), grup_s(ORNEK, ["Aşağıdaki yapılardan “{x}” hangi basamakta yer alır?"], "{x} → {g}."), dogru_s(S2, YS("Organizasyon basamakları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_buyuk, k2_sonra, grup_hangi_s(ORNEK, ["Aşağıdakilerden hangisi {g} basamağına örnek değildir?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

# ---------------- K3 Destek ve hareket sistemi ----------------
KEMIK = {"Uzun kemik": ["Uyluk kemiği", "Kol kemiği", "Kaval kemiği"], "Kısa kemik": ["El bilek kemikleri", "Ayak bilek kemikleri"], "Yassı kemik": ["Kafatası kemikleri", "Kaburga", "Kürek kemiği", "Göğüs kemiği"]}
EKLEM = {"Oynar eklem": ["Diz", "Dirsek", "Omuz", "Kalça"], "Yarı oynar eklem": ["Omurlar arası"], "Oynamaz eklem": ["Kafatası kemikleri arası"]}
KAS = {"İskelet (çizgili) kası": ["Kol kasları", "Bacak kasları", "Yüz kasları"], "Düz kas": ["Mide kasları", "Bağırsak kasları", "Damar kasları"], "Kalp kası": ["Kalbin duvarındaki kaslar"]}
S3 = [("Kafatası beyni korur.", True, ""), ("Kaburgalar kalbi ve akciğerleri korur.", True, ""), ("Diz bir oynamaz eklemdir.", False, "diz oynar eklemdir"),
      ("Kemik iliği kan hücresi üretir.", True, ""), ("Düz kaslar isteğimizle çalışır.", False, "düz kaslar isteğimiz dışında çalışır"), ("Kalp kası düzenli ve sürekli çalışır.", True, ""),
      ("İskelet kasları isteğimizle çalışır.", True, ""), ("Kafatası kemikleri arasındaki eklemler oynar eklemdir.", False, "oynamaz eklemdir"), ("Kalsiyum kemik sağlığı için önemlidir.", True, ""),
      ("Uyluk kemiği yassı kemiktir.", False, "uyluk kemiği uzun kemiktir"), ("İskelet; kemik, kıkırdak ve eklemlerden oluşur.", True, ""), ("Kalp kası isteğimizle çalışır.", False, "kalp kası isteğimiz dışında çalışır")]
GOREV = [("Vücuda destek ve şekil vermek", "İskelet"), ("İç organları korumak", "İskelet"), ("Kan hücresi üretmek", "Kemik iliği"), ("Kemikleri hareket ettirmek", "Kaslar"), ("Kemikleri birbirine bağlayıp hareketi kolaylaştırmak", "Eklemler")]
K3_K = [
 q("Destek ve hareket sistemini oluşturan yapılar hangileridir?", "İskelet ve kaslar", ["Kalp ve damarlar", "Mide ve bağırsak", "Akciğer ve soluk borusu"], "Destek ve hareket sistemi iskelet ve kaslardan oluşur."),
 q("Beyni koruyan kemik yapı hangisidir?", "Kafatası", ["Kaburga", "Uyluk kemiği", "Omurga"], "Kafatası beyni korur."),
 q("Kemiklerin sağlığı için hangi besinler tüketilmelidir?", "Süt, yoğurt, peynir", ["Gazlı içecek, cips", "Şeker, şekerleme", "Yalnızca ekmek"], "Süt ürünleri kalsiyum içerir; kalsiyum kemikleri güçlendirir."),
 q("Kemiklerin birleştiği yerlere ne ad verilir?", "Eklem", ["Kas", "Doku", "Kıkırdak"], "Kemiklerin birleşme yerleri eklemdir."),
 q("Kolumuzu kaldırmamızı sağlayan kaslar hangi türdür?", "İskelet (çizgili) kası", ["Düz kas", "Kalp kası", "Hiçbiri"], "Kol kasları isteğimizle çalışan iskelet kaslarıdır."),
]
K3_Z = [
 q("Uzun süre yanlış oturmak ve ağır çantayı tek omuzda taşımak en çok hangisine zarar verir?", "Omurgaya", ["Kalbe", "Mideye", "Kafatasına"], "Duruş bozukluğu omurga eğriliklerine yol açabilir."),
 q("Güneş ışığından yararlanmanın kemik sağlığına katkısı nedir?", "Vücutta D vitamini oluşmasına yardım eder.", ["Kemikleri yumuşatır.", "Kas sayısını artırır.", "Eklemleri kilitler."], "D vitamini kalsiyumun kemiklerde kullanılmasına yardım eder; güneş ışığı D vitamini oluşumunu sağlar."),
 q("Uyurken bile midemizin çalışmaya devam etmesi hangi kas türüyle ilgilidir?", "Düz kas", ["İskelet kası", "Çizgili kas", "Kol kası"], "Mide düz kaslardan oluşur; isteğimiz dışında çalışır."),
]
K3_C = [
 q("Bir sporcu dizini sakatlayınca bacağını bükmekte zorlanıyor ama kalçası rahatça hareket ediyor. Bu durum için hangisi doğrudur?", "Diz ve kalça ayrı oynar eklemlerdir; yalnız diz eklemi etkilenmiştir.", ["Diz oynamaz bir eklemdir.", "Kalça bir kemik değil kastır.", "Dizdeki kaslar isteğimiz dışında çalışır."], "Diz ve kalça oynar eklemdir; biri zarar görünce öteki çalışmaya devam eder."),
 q("Omurlar arasındaki eklemlerin yarı oynar olması bize ne sağlar?", "Gövdeyi bir miktar eğip bükebilmemizi ama omuriliğin korunmasını", ["Kolumuzu her yöne çevirebilmemizi", "Kafatasının hiç hareket etmemesini", "Kalbin düzenli çalışmasını"], "Yarı oynar eklemler sınırlı hareket sağlar; hem esneklik hem koruma olur."),
 q("Kalp kası ile iskelet kasını ortak ve farklı yönleriyle karşılaştıran hangisi doğrudur?", "İkisi de çizgili görünür; ama kalp kası isteğimiz dışında, iskelet kası isteğimizle çalışır.", ["İkisi de isteğimizle çalışır.", "İkisi de yavaş ve düz görünür.", "Kalp kası isteğimizle, iskelet kası isteğimiz dışında çalışır."], "Kalp kası çizgili görünse de isteğimiz dışında, sürekli çalışır."),
]
def k3_gorev(R):
    g, y = R.choice(GOREV)
    return q(f"“{g}” görevi destek ve hareket sisteminin hangi yapısına aittir?", y, sec(R, y, ["İskelet", "Kemik iliği", "Kaslar", "Eklemler", "Kıkırdak"]), f"{g} → {y}.")
K[3] = {
 'kolay': uret(K3_K + [grup_s(KEMIK, ["“{x}” hangi kemik türüne örnektir?"], "{x} → {g}.", ekstra=["Kemik değildir, kastır"]), grup_s(EKLEM, ["“{x}” hangi eklem türüne örnektir?"], "{x} → {g}.", ekstra=["Eklem değildir"]), dogru_s(S3, DS("Destek ve hareket sistemi"))], 15, tavan=3),
 'zor': uret(K3_Z + [k3_gorev, grup_s(KAS, ["“{x}” hangi kas türüne örnektir?"], "{x} → {g}.", ekstra=["Kas değildir, kemiktir"]), grup_hangi_s(KEMIK, ["Aşağıdakilerden hangisi {g} örneğidir?"]), dogru_s(S3, YS("Kemik, eklem ve kaslar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_gorev, grup_hangi_s(KEMIK, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), grup_hangi_s(EKLEM, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), grup_hangi_s(KAS, ["Aşağıdakilerden hangisi {g} örneği değildir?"], degil=True), oncul_s(S3), oncul_s(S3, 4)], 15, tavan=3),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([
   q("Canlıların en küçük yapı birimi hangisidir?", "Hücre", ["Doku", "Organ", "Kemik"], "Bütün canlılar hücrelerden oluşur."),
   q("Kloroplast hangi canlıların hücrelerinde bulunur?", "Bitkilerin", ["Kedilerin", "İnsanların", "Kuşların"], "Kloroplast yalnızca bitki hücrelerinde bulunur."),
   q("Kas dokusu hangi basamakta yer alır?", "Doku", ["Hücre", "Organ", "Sistem"], "Kas dokusu, kas hücrelerinin oluşturduğu dokudur."),
   q("Kaburgalar hangi organları korur?", "Kalp ve akciğerler", ["Beyin ve gözler", "Mide ve bağırsak", "Böbrekler"], "Kaburgalar göğüs boşluğundaki kalp ve akciğerleri korur."),
   q("Yürürken bacağımızı bükmemizi sağlayan eklem hangisidir?", "Diz", ["Kafatası", "Omurlar", "Kaburga"], "Diz bir oynar eklemdir."),
   q("Aşağıdakilerden hangisi bir organdır?", "Mide", ["Kan", "Kas hücresi", "Sindirim sistemi"], "Mide bir organdır; kan doku, kas hücresi hücre, sindirim sistemi sistemdir."),
   q("Hücrenin içindeki, yaşamsal olayların gerçekleştiği sıvı kısma ne ad verilir?", "Sitoplazma", ["Çekirdek", "Hücre duvarı", "Kloroplast"], "Sitoplazma hücrenin sıvı kısmıdır."),
   q("Kemikleri hareket ettiren yapı hangisidir?", "Kaslar", ["Damarlar", "Sinirler", "Kıkırdaklar"], "Kaslar kasılıp gevşeyerek kemikleri hareket ettirir."),
   q("Kafatasının en önemli görevi hangisidir?", "Beyni korumak", ["Kan pompalamak", "Besinleri sindirmek", "Yürümemizi sağlamak"], "Kafatası yassı kemiklerden oluşur ve beyni korur."),
   q("Hücreler ile ilgili hangisi doğrudur?", "Hücreler mikroskopla görülebilecek kadar küçüktür.", ["Hücreler çıplak gözle kolayca görülür.", "Yalnızca hayvanlar hücrelerden oluşur.", "Hücrelerin hiçbirinde çekirdek bulunmaz."], "Hücreler mikroskopla incelenir; bitkiler de hayvanlar da hücrelerden oluşur."),
   q("Uyluk kemiği hangi kemik türüne örnektir?", "Uzun kemik", ["Kısa kemik", "Yassı kemik", "Kıkırdak"], "Uyluk kemiği vücudumuzun en uzun kemiğidir."),
   q("Sindirim sistemine ait bir organ hangisidir?", "Bağırsak", ["Kalp", "Akciğer", "Beyin"], "Bağırsak, mide ve yemek borusu sindirim sistemindedir."),
   q("Spor yapmanın destek ve hareket sistemine faydası hangisidir?", "Kasları ve kemikleri güçlendirmesi", ["Kemikleri kırılgan yapması", "Eklemleri kilitlemesi", "Kasların sayısını azaltması"], "Düzenli spor kas ve kemikleri güçlendirir."),
   q("Kalbin duvarını oluşturan kas türü hangisidir?", "Kalp kası", ["Düz kas", "İskelet kası", "Kol kası"], "Kalp, kendine özgü kalp kasından oluşur ve hiç durmadan çalışır."),
   q("Omurgayı oluşturan kemiklere ne ad verilir?", "Omur", ["Kaburga", "Kürek", "Bilek"], "Omurga, üst üste dizilmiş omurlardan oluşur."),
   q("Doku ile ilgili hangisi doğrudur?", "Aynı yapı ve görevdeki hücrelerden oluşur.", ["Tek bir hücreden oluşur.", "Organlardan oluşur.", "Sistemlerden büyüktür."], "Doku, benzer hücrelerin topluluğudur."),
   q("Hücre duvarı ile hücre zarından hangisi hayvan hücresinde bulunur?", "Yalnızca hücre zarı", ["Yalnızca hücre duvarı", "İkisi de", "Hiçbiri"], "Hayvan hücresinde hücre duvarı yoktur; hücre zarı vardır."),
   dogru_s(SU, DS("Canlıların yapısı")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bitki hücresini hayvan hücresinden ayırt etmek için mikroskopta hangi yapıya bakmak yeterlidir?", "Hücre duvarına", ["Çekirdeğe", "Sitoplazmaya", "Hücre zarına"], "Hücre duvarı yalnızca bitki hücresinde bulunur."),
   q("Kalp kası hücreleri → kalp kası dokusu → kalp → dolaşım sistemi → insan sıralamasında “kalp” hangi basamaktadır?", "Organ", ["Doku", "Sistem", "Hücre"], "Kalp, dokuların oluşturduğu bir organdır."),
   q("Kırılan bir kolun alçıya alınmasının amacı hangisidir?", "Kemiğin hareket etmeden kaynamasını sağlamak", ["Kasları çalıştırmak", "Kemiği uzatmak", "Eklemi oynamaz yapmak için kalıcı olarak sabitlemek"], "Kemikler canlıdır ve kendini onarır; hareketsiz tutulursa düzgün kaynar."),
   q("Bir yaprağın yeşil olmasını sağlayan yapı ile hücrenin yönetim merkezi sırasıyla hangileridir?", "Kloroplast – Çekirdek", ["Çekirdek – Kloroplast", "Hücre zarı – Sitoplazma", "Koful – Hücre duvarı"], "Yeşil rengi kloroplast verir; çekirdek hücreyi yönetir."),
   q("İstemli ve istemsiz hareketlerimizi karşılaştıran hangisi doğrudur?", "Top atmak istemli (iskelet kası), sindirim istemsiz (düz kas) bir harekettir.", ["İkisi de iskelet kasıyla yapılır.", "Sindirim isteğimizle yapılır.", "Top atmak düz kaslarla yapılır."], "İskelet kasları isteğe bağlı, düz kaslar isteğe bağlı olmadan çalışır."),
   q("Kemik iliğinin görevi hangisidir?", "Kan hücresi üretmek", ["Beyni korumak", "Besinleri sindirmek", "Kemikleri birbirine bağlamak"], "Kemiklerin içindeki ilik kan hücresi üretir."),
   q("Vücudumuzdaki organlar ve hücreleri karşılaştırıldığında hangisi doğrudur?", "Bir organda çok sayıda ve farklı türde hücre bulunur.", ["Bir organ tek bir hücreden oluşur.", "Organlar hücrelerden küçüktür.", "Organlarda hücre bulunmaz."], "Organlar dokulardan, dokular hücrelerden oluşur."),
   q("Yaşlılıkta kemiklerin kırılganlaşmasını geciktirmek için hangisi önerilir?", "Kalsiyumlu beslenmek ve düzenli hareket etmek", ["Hiç hareket etmemek", "Yalnızca şekerli besinler tüketmek", "Güneş ışığından tamamen uzak durmak"], "Kalsiyum, D vitamini ve hareket kemik sağlığını korur."),
   q("Bitki hücresindeki büyük kofulun görevi hangisidir?", "Su ve maddeleri depolamak", ["Fotosentez yapmak", "Hücreyi yönetmek", "Hücreye şekil vermek"], "Koful depolama görevi yapar; bitki hücresinde büyük ve az sayıdadır."),
   q("Bir öğrenci mikroskopta hücre incelerken görüntü bulanık. Önce ne yapmalıdır?", "Ayar vidalarıyla netlik ayarı yapmak", ["Lamı kırmak", "Mikroskobu Güneş'e çevirmek", "Mercekleri parmağıyla silmek"], "Mikroskopta netlik ayar vidalarıyla sağlanır."),
   k1_gorev, k2_sonra, k3_gorev, dogru_s(SU, YS("Canlıların yapısı"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir öğrenci elinde üç hücre çizimi tutuyor: I. Hücre duvarı ve kloroplast var. II. Hücre duvarı var, kloroplast yok. III. Hücre duvarı ve kloroplast yok. Bu hücrelerden hangileri bitki hücresi olabilir?", "I ve II", ["Yalnız I", "Yalnız III", "I, II ve III"], "Hücre duvarı bitki hücresinin belirtisidir; kloroplast ışık almayan kısımlarda bulunmayabilir."),
   q("Bir insanda hücre sayısının yaklaşık 37 trilyon olduğu tahmin edilmektedir. Bu bilgiye göre hangisi söylenebilir?", "İnsan çok hücreli bir canlıdır ve hücreleri doku, organ ve sistemleri oluşturur.", ["İnsan tek hücrelidir.", "İnsanın hücreleri çıplak gözle görülür.", "Her organ yalnızca bir hücreden oluşur."], "Çok sayıda hücre gruplaşarak üst basamakları oluşturur."),
   q("Bir sporcunun koşarken bacak kasları, kalbi ve mide kasları çalışmaktadır. Bu kaslardan hangileri sporcunun isteğiyle çalışır?", "Yalnız bacak kasları", ["Yalnız kalp", "Bacak kasları ve mide kasları", "Hepsi"], "Bacak kasları iskelet kasıdır; kalp ve mide kasları isteğimiz dışında çalışır."),
   q("Aşağıdakilerden hangisi bir organ ya da hücre değil, bir dokudur?", "Kan", ["Kalp", "Sinir hücresi", "Mide"], "Kan bir dokudur; kalp ve mide organ, sinir hücresi hücredir."),
   q("Bir bitkinin yaprağında, gövdesinde ve kökünde hücre duvarı bulunurken yalnızca yaprağında çok sayıda kloroplast görülüyor. Buna göre hangisi söylenebilir?", "Fotosentez en çok yapraklarda gerçekleşir.", ["Kök hücreleri hayvan hücresidir.", "Gövdede hücre bulunmaz.", "Kloroplast her hücrede eşit sayıdadır."], "Kloroplast fotosentez yapar; en çok ışık alan yapraklarda bulunur."),
   q("Kafatası, omurlar ve diz eklemleri hareket yeteneğine göre çoktan aza sıralanırsa hangisi doğrudur?", "Diz > Omurlar > Kafatası", ["Kafatası > Omurlar > Diz", "Omurlar > Diz > Kafatası", "Diz > Kafatası > Omurlar"], "Diz oynar, omurlar yarı oynar, kafatası oynamaz eklemdir."),
   q("Bir bilim insanı “Bütün canlılar hücrelerden oluşur.” sonucuna ulaşmak için hangi çalışmayı yapmış olmalıdır?", "Pek çok farklı bitki ve hayvanın dokularını mikroskopla incelemek", ["Yalnızca bir kedinin kalbini incelemek", "Teleskopla gökyüzünü gözlemek", "Taşların içini incelemek"], "Genel bir sonuca ulaşmak için çok sayıda farklı canlı incelenmelidir."),
   q("Bir canlının kalbi durursa dolaşım sistemi çalışamaz ve bütün organizma etkilenir. Bu durum hangi düşünceyi destekler?", "Sistemler birlikte çalışır; birindeki bozukluk organizmanın tamamını etkiler.", ["Her sistem diğerlerinden bağımsızdır.", "Organlar sistem oluşturmaz.", "Kalp bir dokudur."], "Sistemler birbirine bağlı çalışarak organizmayı yaşatır."),
   q("Bir öğrenci soğan zarı (bitki) ve yanak içi (hayvan) hücrelerini inceliyor. Hangi gözlem <b>beklenmez</b>?", "Yanak hücresinde hücre duvarı görülmesi", ["Soğan hücresinde hücre duvarı görülmesi", "İki hücrede de çekirdek görülmesi", "Yanak hücresinin daha yuvarlak görünmesi"], "Hayvan hücresinde hücre duvarı yoktur."),
   q("Bir doktor kırık kemiğin röntgenine bakarak “Bu yassı bir kemik ve beyni korur.” diyor. Hangi kemik kırılmıştır?", "Kafatası kemiği", ["Uyluk kemiği", "El bilek kemiği", "Kaburga"], "Beyni koruyan yassı kemikler kafatası kemikleridir."),
   k1_gozlem, k2_buyuk, oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
