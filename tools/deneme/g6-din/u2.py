# 6. sınıf Din Kültürü · 2. ünite: Ramazan ve Oruç
K = {}

# ---------------- K1 Oruç ibadeti ----------------
F1 = [("Oruç", "İmsaktan iftara kadar yemeden, içmeden ve orucu bozan şeylerden uzak durmak"), ("Sahur", "İmsaktan önce yenen yemek"), ("İmsak", "Orucun başladığı vakit (tan yerinin ağarması)"),
      ("İftar", "Güneş batınca orucun açılması"), ("Fidye", "Oruç tutamayacak durumdaki yaşlı ya da hastanın bir yoksulu doyurması"), ("Kaza", "Tutulamayan orucun daha sonra tutulması"),
      ("Farz", "Allah'ın kesin olarak yapılmasını emrettiği ibadet"), ("Nafile oruç", "Ramazan dışında gönüllü olarak tutulan oruç")]
DR = {"orucu bozmayan durum": ["Unutarak yemek yemek", "Unutarak su içmek", "Diş fırçalarken suyu yutmamak", "Göz damlası kullanmak", "Abdest alırken ağza su alıp yutmamak"],
      "orucu bozan durum": ["Bilerek yemek yemek", "Bilerek su içmek", "İmsaktan sonra sahur yemeye devam etmek", "İftar vaktinden önce bilerek orucu açmak"]}
KM = {"oruç tutmayıp sonra kaza edebilecek kişi": ["Hasta olan kişi", "Yolculukta olan kişi", "Hamile olan kadın", "Emziren anne"],
      "oruç yerine fidye verebilecek kişi": ["İyileşme umudu olmayan hasta", "Oruç tutamayacak kadar yaşlı kişi", "Ömür boyu her gün ilaç kullanması gereken hasta", "Çok yaşlı ve güçsüz olan büyükbaba"]}
HK = ["sabrı ve iradeyi güçlendirmek", "açların hâlini anlamayı sağlamak", "yardımlaşmayı artırmak", "nimetlerin değerini hatırlatmak", "şükür bilincini geliştirmek", "sağlığa katkı sunmak"]
def bh(x): return ('İ' if x[0] == 'i' else x[0].upper()) + x[1:]
def hk_s(R):
    d = R.choice(HK)
    if ('hk', d) in KUL: raise Atla
    KUL.add(('hk', d))
    yan = ["insanları birbirinden uzaklaştırmak", "israfı artırmak", "bencilliği güçlendirmek", "çalışmayı yasaklamak", "yalnızca kilo vermek"]
    return q("Aşağıdakilerden hangisi orucun hikmetlerinden biridir?", bh(d), [bh(y) for y in R.sample(yan, 3)], f"Orucun hikmetleri: {', '.join(HK)}.")
S1 = [("Ramazan orucu farzdır.", True, ""), ("Unutarak yemek yemek orucu bozar.", False, "bozmaz"), ("İmsak orucun başladığı vakittir.", True, ""),
      ("İftar orucun başladığı vakittir.", False, "orucun açıldığı vakittir"), ("Hasta olan kişi tutamadığı orucu sonra kaza eder.", True, ""), ("Oruç sabrı ve iradeyi güçlendirir.", True, ""),
      ("Sahur iftardan sonra yenen yemektir.", False, "imsaktan önce yenen yemektir"), ("Oruç İslam'ın beş şartından biridir.", True, ""), ("Fidye, bir yoksulu doyurmaktır.", True, ""),
      ("Oruç yalnızca yemekten uzak durmaktır; kötü sözlerin önemi yoktur.", False, "oruçlu kişi kötü söz ve davranışlardan da kaçınmalıdır"), ("Yolcular oruç tutmayıp sonra kaza edebilir.", True, "")]
K1_K = L([("Orucun başladığı vakte ne ad verilir?", "İmsak", ["İftar", "Sahur", "Teravih"], "İmsak = orucun başlangıcı."),
          ("Ramazan orucunun dinî hükmü nedir?", "Farz", ["Sünnet", "Mubah", "Vacip"], "Ramazan orucu farzdır.")])
K1_Z = L([("Oruçlu olduğunu unutarak su içen Ali'nin orucu için ne söylenebilir?", "Orucu bozulmaz; hatırlayınca orucuna devam eder.", ["Orucu bozulur ve kefaret gerekir.", "Orucunu hemen açmalıdır.", "Fidye vermelidir."], "Unutarak yiyip içmek orucu bozmaz."),
          ("Oruç tutan bir kişinin açların hâlini daha iyi anlaması hangi değeri geliştirir?", "Merhamet ve yardımlaşma", ["Bencillik", "İsraf", "Kıskançlık"], "Açlığı tatmak paylaşmayı artırır.")])
K1_C = L([("Doktoru, ağır şeker hastası olan ve iyileşme umudu bulunmayan Hasan Amca'ya oruç tutmamasını söylemiştir. Hasan Amca ne yapmalıdır?", "Her gün için bir yoksulu doyuracak kadar fidye vermelidir.", ["Sonradan kaza etmelidir.", "Yine de oruç tutmalıdır.", "Hiçbir şey yapmasına gerek yoktur."], "İyileşme umudu olmayan hasta fidye verir."),
          ("“Kim yalan söylemeyi ve yalanla iş görmeyi bırakmazsa, Allah'ın onun yemesini içmesini bırakmasına ihtiyacı yoktur.” hadisi orucun hangi yönünü vurgular?", "Orucun ahlaki davranışlarla birlikte anlam kazandığını", ["Orucun yalnızca açlık olduğunu", "Orucun sağlığa zararlı olduğunu", "Orucun yalnızca Ramazan'da tutulduğunu"], "Oruç kötü söz ve davranışlardan da uzak durmayı gerektirir.")])
K[1] = {
 'kolay': uret(K1_K + [tanim_s(F1, bol=(0, 5)), gs(DR, "“{x}” için hangisi söylenebilir?", ekstra=["orucu farz kılan durum", "bayram namazını gerektiren durum"]), hk_s, dogru_s(S1, DS("Oruç ibadeti"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(DR, "Aşağıdakilerden hangisi {g}dur?".replace("{g}dur", "“{g}” örneğidir")), gh(KM, "Aşağıdakilerden hangisi “{g}” örneğidir?"), hk_s, kavram_s(F1), dogru_s(S1, YS("Oruç ibadeti"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(DR, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(5, None)), kv(F1, "{k} ne demektir?", 'f1k')], 15, tavan=3),
}

# ---------------- K2 Ramazan ayı ve bayram ----------------
F2 = [("Teravih namazı", "Ramazan'da yatsı namazından sonra kılınan namaz"), ("Mukabele", "Ramazan'da Kur'an'ın baştan sona okunup dinleyenlerce takip edilmesi"),
      ("Kadir Gecesi", "Kur'an'ın indirilmeye başlandığı, bin aydan hayırlı gece"), ("Fıtır sadakası (fitre)", "Ramazan Bayramı namazından önce ihtiyaç sahiplerine verilen sadaka"),
      ("Ramazan Bayramı", "Oruç ibadetinin tamamlanmasının sevinciyle kutlanan üç günlük bayram"), ("Bayramlaşma", "Büyükleri ziyaret etme, küslerin barışması, çocukların sevindirilmesi"),
      ("İftar duası", "Orucun Allah rızası için tutulduğunu ve rızkın O'ndan geldiğini dile getiren dua"), ("Mahya", "Ramazan'da iki minare arasına gerilen ışıklı yazı")]
RD = {"Ramazan ayına özgü uygulama": ["Teravih namazı kılmak", "Mukabele okumak", "Sahura kalkmak", "Fitre vermek", "Kadir Gecesi'ni ihya etmek"],
      "bayrama özgü uygulama": ["Bayram namazı kılmak", "Büyükleri ziyaret edip ellerini öpmek", "Küslerin barışması", "Çocuklara harçlık ve şeker vermek", "Mezarlıkları ziyaret etmek"]}
S2 = [("Kur'an Ramazan ayında indirilmeye başlamıştır.", True, ""), ("Fitre bayram namazından sonra verilmelidir.", False, "bayram namazından önce verilmelidir"),
      ("Teravih yatsı namazından sonra kılınır.", True, ""), ("Kadir Gecesi bin aydan hayırlıdır.", True, ""), ("Ramazan Bayramı bir gün sürer.", False, "üç gün sürer"),
      ("Bayramlarda küsler barışır.", True, ""), ("Mukabele Kur'an'ın baştan sona okunup takip edilmesidir.", True, ""), ("Teravih namazı sabah namazından önce kılınır.", False, "yatsıdan sonra kılınır"),
      ("İftar duası rızkın Allah'tan geldiğini hatırlatır.", True, ""), ("Fitre ihtiyaç sahiplerinin de bayrama sevinçle girmesini sağlar.", True, "")]
K2_K = L([("Kur'an'ın indirilmeye başlandığı geceye ne ad verilir?", "Kadir Gecesi", ["Miraç Kandili", "Berat Kandili", "Mevlit Kandili"], "Kadir Gecesi bin aydan hayırlıdır."),
          ("Ramazan'da yatsı namazından sonra kılınan namaz hangisidir?", "Teravih", ["Kuşluk", "Teheccüt", "Bayram namazı"], "Teravih Ramazan'a özgüdür.")])
K2_Z = L([("Fitrenin bayram namazından önce verilmesinin temel amacı nedir?", "İhtiyaç sahiplerinin de bayrama sevinçle girebilmesi", ["Bayram namazının uzaması", "Fitrenin unutulması", "Zenginlerin övünmesi"], "Fitre bayram sevincini paylaştırır."),
          ("Ramazan Bayramı'nda küslerin barışması hangi değeri güçlendirir?", "Kardeşlik ve barış", ["Kıskançlık", "Rekabet", "Yalnızlık"], "Bayram gönülleri birleştirir.")])
K2_C = L([("Ramazan'da camilerde mukabele okunması ve evlerde iftar sofralarının paylaşılması birlikte düşünüldüğünde Ramazan'ın hangi yönü öne çıkar?", "Hem bireysel ibadet hem de toplumsal paylaşım ayı olması", ["Yalnızca bireysel bir ay olması", "Yalnızca ticaret ayı olması", "İnsanları birbirinden uzaklaştırması"], "Ramazan ibadet ve paylaşmayı birleştirir."),
          ("İftar duasındaki “senin verdiğin rızıkla orucumu açtım” ifadesi bize hangi tutumu öğretir?", "Nimetlerin Allah'tan geldiğini bilip şükretmeyi", ["Yemeği israf etmeyi", "Rızkın yalnızca insanın emeğinden geldiğini düşünmeyi", "Paylaşmaktan kaçınmayı"], "İftar duası şükür bilincidir.")])
K[2] = {
 'kolay': uret(K2_K + [tanim_s(F2, bol=(0, 4)), gs(RD, "“{x}” için hangisi doğrudur?", ekstra=["hacca özgü uygulama", "Kurban Bayramı'na özgü uygulama"]), dogru_s(S2, DS("Ramazan ve bayram"))], 15, tavan=5),
 'zor': uret(K2_Z + [gh(RD, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kavram_s(F2), dogru_s(S2, YS("Ramazan ve bayram"), yanlis=True), tanim_s(F2, "“{t}” hangisidir?", bol=(4, None))], 15, tavan=4),
 'cokzor': uret(K2_C + [gh(RD, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), kv(F2, "{k} için doğru açıklama hangisidir?", 'f2k')], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("İmsaktan önce yenen yemeğe ne ad verilir?", "Sahur", ["İftar", "Fidye", "Fitre"], "Sahur imsaktan önce yenir."),
                  ("Ramazan Bayramı kaç gün sürer?", "3", ["1", "2", "4"], "Ramazan Bayramı üç gündür."),
                  ("Oruçlu kişinin güneş batınca orucunu açmasına ne ad verilir?", "İftar", ["Sahur", "İmsak", "Kaza"], "İftar = orucun açılması."),
                  ("Ramazan orucu İslam'ın kaç şartından biridir?", "Beş", ["Üç", "Altı", "Yedi"], "İslam'ın şartları beştir: kelime-i şehadet, namaz, oruç, zekât, hac.")]) +
               [hk_s, tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(DR, "“{x}” hangi gruptadır?", 'drU', ekstra=["orucu farz kılan durum", "bayram namazını gerektiren durum"]), gs(RD, "“{x}” hangi gruptadır?", 'rdU', ekstra=["hacca özgü uygulama", "Kurban Bayramı'na özgü uygulama"]), gs(KM, "“{x}” için hangisi söylenebilir?", 'kmUk', ekstra=["orucu kesinlikle tutması gereken kişi", "zekât vermesi gereken kişi"])], 20, tavan=4),
 'zor': uret(L([("Tutulamayan Ramazan orucunun Ramazan'dan sonra tutulmasına ne denir?", "Kaza", ["Fidye", "Fitre", "Kefaret"], "Kaza = sonradan tutmak.")]) +
             [hk_s, gh(DR, "Hangisi “{g}” olarak gösterilebilir?", ad='drU2'), gh(KM, "Hangisi “{g}” olarak gösterilebilir?", ad='kmU'), gh(RD, "Hangisi “{g}” olarak gösterilebilir?", ad='rdU2'), kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Oruç ve Ramazan ile ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bir öğrenci, oruçlu olduğu hâlde arkadaşıyla kavga edip kötü sözler söylüyor. Bu davranış için en doğru değerlendirme hangisidir?", "Oruç kötü söz ve davranışlardan da uzak durmayı gerektirdiği için orucun amacına uygun değildir.", ["Oruç yalnızca yemekten uzak durmak olduğu için sorun yoktur.", "Bu davranış orucu daha değerli yapar.", "Oruçlu kişi istediği gibi davranabilir."], "Oruç ahlakı da kapsar."),
                  ("Kadir suresinde Kadir Gecesi'nin “bin aydan daha hayırlı” olduğunun bildirilmesi Müslümanları neye teşvik eder?", "Bu geceyi ibadet, dua ve Kur'an okuyarak değerlendirmeye", ["Bu gecede uyumaya", "Bu gecede alışveriş yapmaya", "Bu geceyi önemsememeye"], "Kadir Gecesi ibadetle ihya edilir."),
                  ("Yolculuk yüzünden Ramazan'da 3 gün oruç tutamayan Elif ne yapmalıdır?", "Ramazan'dan sonra 3 gün kaza orucu tutmalıdır.", ["3 gün için fidye vermelidir.", "Hiçbir şey yapmasına gerek yoktur.", "Kurban kesmelidir."], "Yolcu sonradan kaza eder.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(DR, "Hangisi “{g}” sayılmaz?", degil=True, ad='drUd'), gh(RD, "Hangisi “{g}” sayılmaz?", degil=True, ad='rdUd'), dogru_s(SU, YS("Ramazan ve oruç"), yanlis=True)], 20, tavan=4),
}
