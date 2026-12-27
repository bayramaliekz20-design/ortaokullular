# 7. sınıf Fen Bilimleri · 3. ünite: Vücudumuzdaki Sistemler
# K1 Sindirim sistemi · K2 Dolaşım sistemi ve kan bağışı · K3 Solunum ve boşaltım sistemi
K = {}

# ---------------- K1 Sindirim ----------------
OR = [("Ağız", "Mekanik sindirimin başladığı, tükürükle karbonhidratların kimyasal sindiriminin başladığı yer"), ("Yemek borusu", "Besinleri dalga hareketiyle mideye ileten, sindirimin olmadığı kanal"),
      ("Mide", "Proteinlerin kimyasal sindiriminin başladığı, kaslı ve asidik ortamlı organ"), ("İnce bağırsak", "Sindirimin tamamlandığı ve besinlerin kana emildiği organ"),
      ("Kalın bağırsak", "Su ve minerallerin emildiği, sindirilmeyen artıkların biriktiği organ"), ("Karaciğer", "Safra salgısını üreten yardımcı organ"),
      ("Safra kesesi", "Karaciğerde üretilen safrayı depolayan yapı"), ("Pankreas", "İnce bağırsağa sindirim enzimleri salgılayan yardımcı organ"),
      ("Villus (bağırsak tüyü)", "İnce bağırsakta emilim yüzeyini artıran parmak şeklindeki çıkıntılar"), ("Diş", "Besinleri parçalayıp öğüterek mekanik sindirime katkı sağlayan yapı")]
SB = {"mekanik sindirim": ["Dişlerin besinleri parçalaması", "Midenin kasılarak besinleri karıştırması", "Dilin besinleri tükürükle karıştırması", "Safranın yağları küçük damlacıklara ayırması", "Çiğneme"],
      "kimyasal sindirim": ["Tükürükteki enzimin nişastayı parçalaması", "Mide öz suyunun proteinleri parçalaması", "Pankreas öz suyunun yağları yağ asitlerine ayırması", "Enzimlerin besinleri yapı birimlerine ayırması", "İnce bağırsakta karbonhidratların glikoza ayrılması"]}
SY = {"sindirim kanalı organı": ["Ağız", "Yutak", "Yemek borusu", "Mide", "İnce bağırsak", "Kalın bağırsak"], "sindirime yardımcı organ": ["Karaciğer", "Pankreas", "Safra kesesi", "Tükürük bezleri"]}
BAS = [("karbonhidratların", "ağızda"), ("proteinlerin", "midede"), ("yağların", "ince bağırsakta")]
def bas_s(R):
    b, y = R.choice(_bos(BAS, lambda x: ('bas', x[0]))); KUL.add(('bas', b))
    return q(f"Besinlerden {b} kimyasal sindirimi nerede başlar?", y.capitalize(), sec(R, y.capitalize(), ["Ağızda", "Midede", "İnce bağırsakta", "Kalın bağırsakta", "Yemek borusunda"]), f"Karbonhidratlar ağızda, proteinler midede, yağlar ince bağırsakta sindirilmeye başlar.")
S1 = [("Yemek borusunda kimyasal sindirim olmaz.", True, ""), ("Safra bir enzim değildir; yağları fiziksel olarak parçalar.", True, ""), ("Sindirimin tamamlandığı yer midedir.", False, "ince bağırsaktır"),
      ("Lifli besinler bağırsakların düzenli çalışmasına yardımcı olur.", True, ""), ("Karaciğer sindirim kanalının bir parçasıdır.", False, "yardımcı organdır"), ("Su emiliminin büyük kısmı kalın bağırsakta olur.", True, ""),
      ("Villuslar emilim yüzeyini artırır.", True, ""), ("Proteinlerin sindirimi ağızda başlar.", False, "midede başlar"), ("Besinler kana ince bağırsaktan geçer.", True, ""),
      ("Hızlı yemek yemek sindirimi kolaylaştırır.", False, "iyi çiğnemek sindirimi kolaylaştırır"), ("Pankreas öz suyu ince bağırsağa dökülür.", True, "")]
K1_K = L([("Besinlerin vücudun kullanabileceği küçük yapı birimlerine ayrılmasına ne ad verilir?", "Sindirim", ["Solunum", "Boşaltım", "Dolaşım"], "Sindirimle besinler emilebilecek hâle gelir.")])
K1_Z = L([("Safra kesesi alınan bir kişi hangi besinleri sindirmekte zorlanabilir?", "Yağlı besinleri", ["Şekerli besinleri", "Suyu", "Vitaminleri"], "Safra yağların sindirimine yardım eder.")])
K1_C = L([("İnce bağırsağın iç yüzeyinin kıvrımlı ve villuslarla kaplı olmasının sindirim açısından yararı nedir?", "Emilim yüzeyini artırarak besinlerin kana geçişini hızlandırır.", ["Besinleri mekanik olarak parçalar.", "Safra üretir.", "Su emilimini durdurur."], "Geniş yüzey daha çok emilim demektir."),
          ("Bir öğrenci ekmeği uzun süre çiğneyince tatlı bir tat alıyor. Bunun nedeni nedir?", "Tükürükteki enzimin nişastayı şekere parçalaması", ["Ekmeğin içinde şeker eklenmiş olması", "Midenin asidinin ağza gelmesi", "Dişlerin şeker üretmesi"], "Karbonhidratların kimyasal sindirimi ağızda başlar.")])
K[1] = {
 'kolay': uret(K1_K + [tn(OR, "“{t}” hangi yapıdır?", 'or', bol=(0, 6)), gs(SY, "{x} hangi gruptadır?", ekstra=["boşaltım organı", "dolaşım organı"]), bas_s, dogru_s(S1, DS("Sindirim sistemi"))], 15, tavan=4),
 'zor': uret(K1_Z + [kv(OR, "{k} için doğru açıklama hangisidir?", 'ork'), gs(SB, "“{x}” hangi sindirim türüne örnektir?", 'sb', ekstra=["emilim", "boşaltım"]), gh(SY, "Aşağıdakilerden hangisi “{g}” olarak sınıflandırılır?"), dogru_s(S1, YS("Sindirim sistemi"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), gh(SB, "Aşağıdakilerden hangisi {g} örneği değildir?", degil=True, ad='sbd'), tn(OR, "“{t}” Bu açıklama hangi yapıya aittir?", 'orc', bol=(6, None)), bas_s], 15, tavan=4),
}

# ---------------- K2 Dolaşım ----------------
DY = [("Kırmızı kan hücresi (alyuvar)", "Oksijen ve karbondioksit taşıyan, hemoglobin içeren kan hücresi"), ("Beyaz kan hücresi (akyuvar)", "Mikroplarla savaşarak vücudu koruyan kan hücresi"),
      ("Kan pulcuğu (trombosit)", "Kanın pıhtılaşmasını sağlayan hücre parçası"), ("Kan plazması", "Kanın sıvı kısmı; besin, hormon ve atıkları taşır"),
      ("Atardamar", "Kanı kalpten vücuda götüren, esnek ve kalın çeperli damar"), ("Toplardamar", "Kanı vücuttan kalbe getiren, kapakçıklı damar"),
      ("Kılcal damar", "Madde alışverişinin gerçekleştiği, tek hücre kalınlığında çok ince damar"), ("Kulakçık", "Kalbin kanı toplayan üst odacıkları"), ("Karıncık", "Kalbin kanı pompalayan alt odacıkları")]
DL = {"küçük kan dolaşımı (akciğer dolaşımı)": ["Sağ karıncıktan akciğerlere kirli kan gönderilir.", "Akciğerlerde kan oksijence zenginleşir.", "Temiz kan akciğerlerden sol kulakçığa döner.", "Amacı kanı temizlemektir (gaz alışverişi)."],
      "büyük kan dolaşımı (vücut dolaşımı)": ["Sol karıncıktan aort ile vücuda temiz kan gönderilir.", "Dokulara oksijen ve besin bırakılır.", "Kirli kan toplardamarlarla sağ kulakçığa döner.", "Amacı hücrelere oksijen ve besin ulaştırmaktır."]}
KG = [("0 Rh−", "her gruba verebilir", "evrensel verici"), ("AB Rh+", "her gruptan alabilir", "evrensel alıcı")]
KAN = {"A": (["A", "AB"], ["A", "0"]), "B": (["B", "AB"], ["B", "0"]), "AB": (["AB"], ["A", "B", "AB", "0"]), "0": (["A", "B", "AB", "0"], ["0"])}
def kan_s(R):
    g = R.choice(list(KAN)); tip = R.choice(['ver', 'al'])
    if ('kan', g, tip) in KUL: raise Atla
    KUL.add(('kan', g, tip)); L_ = KAN[g][0 if tip == 'ver' else 1]
    hepsi = ["A", "B", "AB", "0"]
    if tip == 'ver':
        d = R.choice(L_); yan = [h for h in hepsi if h not in L_]
        if len(yan) < 1: raise Atla
        s = f"{g} kan gruplu bir kişi (Rh faktörü uygun olmak üzere) aşağıdaki kan gruplarından hangisine kan verebilir?"
    else:
        d = R.choice(L_); yan = [h for h in hepsi if h not in L_]
        if len(yan) < 1: raise Atla
        s = f"{g} kan gruplu bir kişi (Rh faktörü uygun olmak üzere) aşağıdaki kan gruplarından hangisinden kan alabilir?"
    yan = yan + [f"Hiçbirinden" if tip == 'al' else "Hiçbirine", "Yalnızca Rh− olanlara" if tip == 'ver' else "Yalnızca Rh+ olanlardan"]
    return q(s, d, yan[:3] if len(yan) >= 3 else yan + ["Hepsine" if tip == 'ver' else "Hepsinden"], f"{g} grubu {', '.join(KAN[g][0])} gruplarına verebilir; {', '.join(KAN[g][1])} gruplarından alabilir.")
S2 = [("Kalbin sağ tarafında kirli (karbondioksitçe zengin) kan bulunur.", True, ""), ("Toplardamarlar kanı kalbe getirir.", True, ""), ("Atardamarlarda her zaman temiz kan bulunur.", False, "akciğer atardamarında kirli kan bulunur"),
      ("Kan pulcukları mikroplarla savaşır.", False, "pıhtılaşmayı sağlar; mikroplarla akyuvarlar savaşır"), ("İnsan kalbi dört odacıklıdır.", True, ""), ("Kan bağışı düzenli yapıldığında sağlıklı bireylere zarar vermez.", True, ""),
      ("0 Rh− kan grubuna sahip kişiler genel verici olarak bilinir.", True, ""), ("Kalpte temiz ve kirli kan karışır.", False, "insan kalbinde karışmaz"), ("Düzenli egzersiz kalp ve damar sağlığını korur.", True, ""),
      ("Kılcal damarlarda madde alışverişi gerçekleşir.", True, ""), ("Küçük kan dolaşımı sol karıncıkta başlar.", False, "sağ karıncıkta başlar")]
K2_K = L([("İnsan kalbi kaç odacıklıdır?", "4", ["2", "3", "6"], "İki kulakçık ve iki karıncık vardır.")])
K2_Z = L([("Kan bağışı yapmak isteyen bir kişide aranan koşullardan biri hangisidir?", "18 yaşını doldurmuş ve sağlıklı olmak", ["Aç karnına olmak", "Hasta olmak", "En az 10 yaşında olmak"], "Bağışçının yaş, kilo ve sağlık koşullarını karşılaması gerekir.")])
K2_C = L([("Sol karıncığın kas duvarı sağ karıncıktan daha kalındır. Bunun nedeni nedir?", "Sol karıncık kanı tüm vücuda pompalar, bu yüzden daha güçlü kasılmalıdır.", ["Sol karıncıkta daha çok kan bulunur.", "Sağ karıncık hiç çalışmaz.", "Sol karıncık kirli kan taşır."], "Büyük dolaşım daha uzun yola kan göndermeyi gerektirir."),
          ("Toplardamarlardaki kapakçıkların görevi nedir?", "Kanın geri akmasını önlemek", ["Kanı temizlemek", "Oksijen üretmek", "Kanı pıhtılaştırmak"], "Kapakçıklar kanın tek yönde, kalbe doğru akmasını sağlar.")])
K[2] = {
 'kolay': uret(K2_K + [tn(DY, "“{t}” hangi yapıdır?", 'dy', bol=(0, 5)), gs(DL, "“{x}” hangi dolaşıma aittir?", ekstra=["sindirim", "boşaltım"]), dogru_s(S2, DS("Dolaşım sistemi"))], 15, tavan=5),
 'zor': uret(K2_Z + [kv(DY, "{k} için doğru açıklama hangisidir?", 'dyk'), gh(DL, "Aşağıdakilerden hangisi {g} için doğrudur?"), kan_s, dogru_s(S2, YS("Dolaşım sistemi"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), kan_s, gh(DL, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True, ad='dld'), tn(DY, "“{t}” Bu açıklama hangi yapıya aittir?", 'dyc', bol=(5, None))], 15, tavan=4),
}

# ---------------- K3 Solunum ve boşaltım ----------------
SO = [("Burun", "Havanın ısıtıldığı, nemlendirildiği ve kıllarla mukus sayesinde temizlendiği yapı"), ("Soluk borusu", "Kıkırdak halkalarla desteklenen, havayı bronşlara ileten boru"),
      ("Bronş", "Soluk borusunun akciğerlere giren iki koluna verilen ad"), ("Alveol (hava kesesi)", "Akciğerlerde gaz alışverişinin gerçekleştiği küçük keseler"),
      ("Diyafram", "Göğüs boşluğunu karın boşluğundan ayıran, solunuma yardım eden kas"), ("Böbrek", "Kanı süzerek idrar oluşturan boşaltım organı"),
      ("Üreter (idrar borusu)", "İdrarı böbrekten idrar kesesine taşıyan kanal"), ("İdrar kesesi", "İdrarın geçici olarak biriktirildiği organ"), ("Nefron", "Böbrekte kanı süzen en küçük birim")]
SV = {"soluk alma (inspirasyon)": ["Diyafram kasılır ve düzleşir.", "Kaburgalar yukarı ve dışa doğru hareket eder.", "Göğüs boşluğunun hacmi artar.", "Hava akciğerlere dolar."],
      "soluk verme (ekspirasyon)": ["Diyafram gevşer ve kubbeleşir.", "Kaburgalar aşağı ve içe doğru hareket eder.", "Göğüs boşluğunun hacmi azalır.", "Hava akciğerlerden dışarı çıkar."]}
BO = {"boşaltıma yardımcı organ": ["Akciğerler (karbondioksit ve su buharı atar)", "Deri (ter ile su ve tuz atar)", "Karaciğer (zararlı maddeleri etkisizleştirir)"], "boşaltım sisteminin asıl yapısı": ["Böbrekler", "Üreterler", "İdrar kesesi", "Üretra"]}
S3 = [("Gaz alışverişi alveollerde gerçekleşir.", True, ""), ("Soluk alırken diyafram kasılır.", True, ""), ("İdrar idrar kesesinde oluşur.", False, "böbreklerde oluşur"),
      ("Deri ter yoluyla boşaltıma yardımcı olur.", True, ""), ("Aşırı tuz tüketimi böbreklere yük bindirir.", True, ""), ("Sigara alveollere zarar verir.", True, ""),
      ("Soluk verirken göğüs boşluğunun hacmi artar.", False, "azalır"), ("Böbrek yetmezliğinde kan diyaliz makinesiyle temizlenebilir.", True, ""),
      ("Burundaki kıllar havayı temizlemeye yardım eder.", True, ""), ("Bol su içmek böbrek taşı oluşumunu artırır.", False, "azaltır")]
K3_K = L([("Kanı süzerek idrar oluşturan organ hangisidir?", "Böbrek", ["Mide", "Kalp", "Akciğer"], "Böbrekler kanı süzer.")])
K3_Z = L([("Ağızdan değil burundan nefes almanın yararı nedir?", "Hava ısıtılır, nemlendirilir ve temizlenir.", ["Daha çok karbondioksit alınır.", "Akciğerler küçülür.", "Hava soğutulur."], "Burun havayı akciğerlere hazırlar.")])
K3_C = L([("Akciğerlerde milyonlarca alveol bulunmasının yararı nedir?", "Gaz alışverişi yüzeyini büyük ölçüde artırır.", ["Akciğerleri ağırlaştırır.", "Kanı süzer.", "Besinleri sindirir."], "Geniş yüzey daha hızlı gaz alışverişi sağlar."),
          ("Böbreklerin çalışmaması durumunda kanda hangisi birikerek sağlığı tehdit eder?", "Üre gibi atık maddeler", ["Oksijen", "Glikoz yalnızca", "Kırmızı kan hücreleri"], "Böbrekler atıkları süzemezse vücutta birikir.")])
K[3] = {
 'kolay': uret(K3_K + [tn(SO, "“{t}” hangi yapıdır?", 'so', bol=(0, 5)), gs(SV, "“{x}” hangi olay sırasında gerçekleşir?", ekstra=["sindirim", "dolaşım"]), dogru_s(S3, DS("Solunum ve boşaltım"))], 15, tavan=5),
 'zor': uret(K3_Z + [kv(SO, "{k} için doğru açıklama hangisidir?", 'sok'), gh(SV, "Aşağıdakilerden hangisi {g} sırasında olur?"), gs(BO, "“{x}” hangisine örnektir?", 'bo', ekstra=["sindirim organı", "dolaşım organı"]), dogru_s(S3, YS("Solunum ve boşaltım"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K3_C + [oncul_s(S3), oncul_s(S3, 4), gh(SV, "Aşağıdakilerden hangisi {g} sırasında olmaz?", degil=True, ad='svd'), tn(SO, "“{t}” Bu açıklama hangi yapıya aittir?", 'soc', bol=(5, None)), gh(BO, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='bod')], 15, tavan=4),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([tn(OR, "“{t}” hangi yapıdır?", 'orU'), tn(DY, "“{t}” hangi yapıdır?", 'dyU'), tn(SO, "“{t}” hangi yapıdır?", 'soU'), gs(SY, "{x} hangi gruptadır?", 'syU', ekstra=["boşaltım organı", "dolaşım organı"]), gs(DL, "“{x}” hangi dolaşıma aittir?", 'dlU', ekstra=["sindirim", "boşaltım"]), dogru_s(SU, DS("Vücudumuzdaki sistemler"))], 20, tavan=4),
 'zor': uret([kv(OR, "{k} için doğru açıklama hangisidir?", 'orkU'), kv(DY, "{k} için doğru açıklama hangisidir?", 'dykU'), gs(SB, "“{x}” hangi sindirim türüdür?", 'sbU', ekstra=["emilim", "boşaltım"]), gh(SV, "Hangisi {g} sırasında olur?", ad='svU'), kan_s, bas_s, oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "Vücudumuzdaki sistemlerle ilgili verilenlerden hangileri doğrudur?"), oncul_s(SU, 3, "Verilen bilgilerden hangileri doğrudur?"), dogru_s(SU, YS("Vücudumuzdaki sistemler"), yanlis=True), kan_s, gh(DL, "Hangisi {g} için söylenemez?", degil=True, ad='dlUd'), gh(SB, "Hangisi {g} sayılmaz?", degil=True, ad='sbUd'), gh(BO, "Hangisi {g} değildir?", degil=True, ad='boUd')], 20, tavan=4),
}
