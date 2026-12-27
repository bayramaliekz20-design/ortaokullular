# 7. sınıf Fen Bilimleri · 4. ünite: Işığın Kırılması ve Mercekler
# K1 Işığın kırılması · K2 Mercekler ve kullanım alanları
K = {}

# ---------------- K1 Kırılma ----------------
ORT = ["hava", "su", "cam", "elmas"]  # az yoğundan çok yoğuna (optik)
AD = {"hava": "havadan", "su": "sudan", "cam": "camdan", "elmas": "elmastan"}
AD2 = {"hava": "havaya", "su": "suya", "cam": "cama", "elmas": "elmasa"}
def gecis_s(R):
    a, b = R.sample(ORT, 2)
    if ('gc', a, b) in KUL: raise Atla
    KUL.add(('gc', a, b))
    if ORT.index(a) < ORT.index(b): d = "Normale yaklaşarak kırılır."; ac = f"{a.capitalize()}, {AD[b]} optikçe daha az yoğundur; az yoğundan çok yoğuna geçen ışık normale yaklaşır."
    else: d = "Normalden uzaklaşarak kırılır."; ac = f"Çok yoğun ortamdan az yoğun ortama geçen ışık normalden uzaklaşır."
    return q(f"Eğik gelen bir ışık ışını {AD[a]} {AD2[b]} geçerken nasıl kırılır? (Optik yoğunluk: hava < su < cam < elmas)", d, ["Normale yaklaşarak kırılır." if d.startswith("Normalden") else "Normalden uzaklaşarak kırılır.", "Hiç kırılmadan geçer.", "Tamamen geri yansır."], ac)
KR = {"kırılma örneği": ["Suya batırılan kalemin kırık görünmesi", "Havuzun olduğundan sığ görünmesi", "Gökkuşağının oluşması", "Yol üzerinde serap görülmesi", "Yıldızların göz kırpar gibi titrek görünmesi",
      "Su dolu bardağın arkasındaki yazının büyük görünmesi", "Akvaryumdaki balığın olduğundan farklı yerde görünmesi", "Prizmadan geçen beyaz ışığın renklere ayrılması"],
      "yansıma örneği": ["Aynada görüntümüzü görmemiz", "Durgun göl yüzeyinde ağaçların görüntüsü", "Dikiz aynasında arkadaki aracı görmek", "Parlak kaşıkta yüzümüzün görünmesi", "Ay'ın Güneş ışığını yansıtarak görünmesi"]}
F1 = [("Kırılma", "Işığın bir ortamdan başka bir ortama geçerken doğrultusunu değiştirmesi"), ("Normal", "Ortamları ayıran yüzeye gelme noktasından çizilen dik doğru"),
      ("Gelme açısı", "Gelen ışın ile normal arasındaki açı"), ("Kırılma açısı", "Kırılan ışın ile normal arasındaki açı"), ("Optik yoğunluk", "Işığın bir ortamda ne kadar yavaş ilerlediğini gösteren özellik"),
      ("Prizma", "Beyaz ışığı renklerine ayırabilen, saydam ve köşeli cisim"), ("Tayf", "Beyaz ışığın ayrıştığı renklerin sıralı dizilimi"), ("Serap", "Sıcak havada yere yakın hava katmanlarında kırılma nedeniyle oluşan yanıltıcı görüntü")]
S1 = [("Işık aynı ortam içinde ilerlerken kırılmaz.", True, ""), ("Normal doğrultusunda gelen ışık kırılmadan geçer.", True, ""), ("Işık havadan suya geçerken normalden uzaklaşır.", False, "normale yaklaşır"),
      ("Işık sudan havaya geçerken normalden uzaklaşır.", True, ""), ("Gökkuşağının oluşumunda kırılma etkilidir.", True, ""), ("Işık az yoğun ortamda daha yavaş ilerler.", False, "daha hızlı ilerler"),
      ("Havuzun olduğundan sığ görünmesi kırılmayla açıklanır.", True, ""), ("Beyaz ışık tek bir renkten oluşur.", False, "birçok renkten oluşur"), ("Kırılmanın nedeni ışığın ortamlarda farklı hızla ilerlemesidir.", True, ""),
      ("Aynada görüntü oluşması bir kırılma olayıdır.", False, "yansıma olayıdır")]
K1_K = L([("Işığın farklı ortamlara geçerken doğrultu değiştirmesine ne ad verilir?", "Kırılma", ["Yansıma", "Soğurulma", "Gölge"], "Ortam değiştiren ışık kırılır.")])
K1_Z = L([("Bir balıkçı sudaki balığı mızrakla vurmak için neden balığın göründüğü yerin biraz altına nişan almalıdır?", "Işığın kırılması nedeniyle balık olduğundan daha yukarıda görünür.", ["Balık sürekli aşağı yüzer.", "Su ışığı yansıtır.", "Mızrak suda kırılır."], "Sudan havaya geçen ışık normalden uzaklaşır; cisim daha sığda görünür.")])
K1_C = L([("Işık havadan cama eğik olarak gelince normale yaklaşıyor, camdan havaya çıkınca normalden uzaklaşıyor. Bu durum neyi gösterir?", "Işığın camda havadakinden daha yavaş ilerlediğini", ["Işığın camda hızlandığını", "Camın ışığı yansıttığını", "Işığın camda renk değiştirdiğini"], "Yavaşlayan ışık normale yaklaşır."),
          ("Prizmadan geçen beyaz ışığın renklere ayrılmasının nedeni nedir?", "Her rengin camda farklı miktarda kırılması", ["Prizmanın renkli olması", "Işığın yansıması", "Işığın soğurulması"], "Mor en çok, kırmızı en az kırılır.")])
K[1] = {
 'kolay': uret(K1_K + [gs(KR, "“{x}” hangisine örnektir?", ekstra=["soğurulma örneği", "gölge oluşumu"]), tn(F1, "“{t}” hangi kavramın tanımıdır?", 'f1', bol=(0, 5)), dogru_s(S1, DS("Işığın kırılması")), gecis_s], 15, tavan=4),
 'zor': uret(K1_Z + [gecis_s, gh(KR, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kv(F1, "“{k}” için doğru açıklama hangisidir?", 'f1k'), dogru_s(S1, YS("Işığın kırılması"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), gh(KR, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='krd'), tn(F1, "“{t}” Bu açıklama hangi kavrama aittir?", 'f1c', bol=(5, None)), gecis_s], 15, tavan=4),
}

# ---------------- K2 Mercekler ----------------
MK = {"ince kenarlı (yakınsak) mercek": ["Ortası kalın, kenarları ince olan mercek", "Paralel ışınları bir noktada toplar.", "Büyüteçte kullanılır.", "Hipermetrop gözlüğünde kullanılır.", "Fotoğraf makinesinin objektifinde kullanılır.", "Güneş ışınlarını toplayıp kâğıdı yakabilir."],
      "kalın kenarlı (ıraksak) mercek": ["Ortası ince, kenarları kalın olan mercek", "Paralel ışınları dağıtır.", "Miyop gözlüğünde kullanılır.", "Kapı dürbününde (gözetleme deliğinde) kullanılır.", "Cisimlerin görüntüsünü küçük ve düz gösterir.", "Işınları odaktan geliyormuş gibi dağıtır."]}
GK = {"miyop": ["Uzağı net göremez.", "Görüntü ağ tabakanın önüne düşer.", "Kalın kenarlı mercekle düzeltilir."], "hipermetrop": ["Yakını net göremez.", "Görüntü ağ tabakanın arkasına düşer.", "İnce kenarlı mercekle düzeltilir."]}
F2 = [("Mercek", "Işığı kırarak toplayan ya da dağıtan saydam cisim"), ("Odak noktası", "İnce kenarlı merceğe paralel gelen ışınların toplandığı nokta"), ("Asal eksen", "Merceğin merkezinden geçen ve yüzeylerine dik olan doğru"),
      ("Odak uzaklığı", "Odak noktası ile merceğin merkezi arasındaki uzaklık"), ("Miyop", "Uzağı net göremeyen göz kusuru"), ("Hipermetrop", "Yakını net göremeyen göz kusuru"), ("Göz merceği", "Gözde ışığı kırıp ağ tabakaya düşüren ince kenarlı yapı")]
KUL2 = {"ince kenarlı mercek kullanılan araç": ["Büyüteç", "Mikroskop", "Teleskop (mercekli)", "Fotoğraf makinesi", "Projeksiyon cihazı", "Dürbün"], "kalın kenarlı mercek kullanılan araç": ["Kapı dürbünü", "Miyop gözlüğü", "Bazı el fenerlerinin ışık dağıtan camı"]}
S2 = [("İnce kenarlı mercekler ışığı bir noktada toplar.", True, ""), ("Kalın kenarlı mercekler ışığı dağıtır.", True, ""), ("Miyop gözlüğünde ince kenarlı mercek kullanılır.", False, "kalın kenarlı mercek kullanılır"),
      ("Büyüteç bir ince kenarlı mercektir.", True, ""), ("Kapı dürbününde ince kenarlı mercek kullanılır.", False, "kalın kenarlı mercek kullanılır"), ("Mercekler ışığın kırılması ilkesiyle çalışır.", True, ""),
      ("Hipermetrop göz yakını net göremez.", True, ""), ("Gözümüzdeki mercek kalın kenarlıdır.", False, "ince kenarlıdır"), ("Büyüteçle Güneş ışığı toplanırsa kâğıt tutuşabilir.", True, ""),
      ("Kalın kenarlı mercekler cisimleri daima büyük gösterir.", False, "küçük gösterir")]
K2_K = L([("Büyüteçte hangi tür mercek bulunur?", "İnce kenarlı mercek", ["Kalın kenarlı mercek", "Düz ayna", "Çukur ayna"], "Büyüteç ışığı toplayan ince kenarlı mercektir.")])
K2_Z = L([("Güneş ışığında büyüteçle kâğıt yakmak için kâğıt nereye konulmalıdır?", "Merceğin odak noktasına", ["Merceğin tam üstüne", "Merceğin çok uzağına", "Merceğin kenarına"], "Işınlar odakta toplanır, sıcaklık artar.")])
K2_C = L([("Bir öğrenci tahtadaki yazıları bulanık, kitabındaki yazıları net görüyor. Öğrencinin göz kusuru ve kullanması gereken mercek hangisidir?", "Miyop – kalın kenarlı mercek", ["Hipermetrop – ince kenarlı mercek", "Miyop – ince kenarlı mercek", "Hipermetrop – kalın kenarlı mercek"], "Uzağı göremeyen miyoptur; ışınları dağıtan kalın kenarlı mercek kullanılır."),
          ("Ormanda bırakılan cam şişeler neden yangına yol açabilir?", "Güneş ışınlarını ince kenarlı mercek gibi toplayarak ısı oluşturabilir.", ["Camdan elektrik çıkar.", "Cam kendiliğinden yanar.", "Cam ışığı dağıtır."], "Bombeli cam ışığı bir noktada toplayabilir.")])
K[2] = {
 'kolay': uret(K2_K + [gs(MK, "“{x}” hangi mercek türüne aittir?", ekstra=["düz ayna", "çukur ayna"]), tn(F2, "“{t}” hangi kavramın tanımıdır?", 'f2', bol=(0, 4)), gs(KUL2, "{x} hangisine örnektir?", 'kl', ekstra=["ayna kullanılan araç", "prizma kullanılan araç"]), dogru_s(S2, DS("Mercekler"))], 15, tavan=4),
 'zor': uret(K2_Z + [gh(MK, "Aşağıdakilerden hangisi {g} için söylenebilir?"), gs(GK, "“{x}” hangi göz kusurunun özelliğidir?", 'gk', ekstra=["renk körlüğü", "astigmat"]), kv(F2, "“{k}” için doğru açıklama hangisidir?", 'f2k'), dogru_s(S2, YS("Mercekler"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), gh(MK, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True, ad='mkd'), gh(KUL2, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='kld'), tn(F2, "“{t}” Bu açıklama hangi kavrama aittir?", 'f2c', bol=(4, None))], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret([gs(KR, "“{x}” hangisine örnektir?", 'krU', ekstra=["soğurulma örneği", "gölge oluşumu"]), gs(MK, "“{x}” hangi merceğe aittir?", 'mkU', ekstra=["düz ayna", "çukur ayna"]), tn(F1 + F2, "“{t}” neyin tanımıdır?", 'fU'), gecis_s, dogru_s(SU, DS("Işık ve mercekler"))], 20, tavan=4),
 'zor': uret([gecis_s, gh(MK, "Hangisi {g} için doğrudur?", ad='mkUg'), gs(GK, "“{x}” hangi göz kusuruna aittir?", 'gkU', ekstra=["renk körlüğü", "astigmat"]), kv(F1 + F2, "“{k}” nedir?", 'fkU'), gh(KR, "Hangisi “{g}” olarak gösterilebilir?", ad='krUg'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "Işık ve merceklerle ilgili verilenlerden hangileri doğrudur?"), oncul_s(SU, 3, "Verilen bilgilerden hangileri doğrudur?"), dogru_s(SU, YS("Işık ve mercekler"), yanlis=True), gh(MK, "Hangisi {g} için söylenemez?", degil=True, ad='mkUd'), gh(KR, "Hangisi “{g}” sayılmaz?", degil=True, ad='krUd'), gecis_s, gh(GK, "Hangisi “{g}” için söylenemez?", degil=True, ad='gkUd')], 20, tavan=4),
}
