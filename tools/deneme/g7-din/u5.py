# 7. sınıf Din Kültürü · 5. ünite: Yaşayan Dünya Dinleri
# K1 Yahudilik ve Hristiyanlık · K2 Hinduizm ve Budizm
K = {}

# ---------------- K1 ----------------
YH = {"Yahudilik": ["Sinagog (havra)", "Haham", "Şabat", "Tevrat", "Pesah (Hamursuz)", "Yom Kippur", "On Emir", "Hz. Musa"],
      "Hristiyanlık": ["Kilise", "Papaz, rahip", "Pazar günü", "Kitab-ı Mukaddes (Eski ve Yeni Ahit)", "Noel", "Paskalya", "Teslis", "Katolik, Ortodoks, Protestan mezhepleri"]}
YT = [("Sinagog", "Yahudilerin ibadet yeri"), ("Haham", "Yahudi din adamı"), ("Şabat", "Yahudilikte cuma akşamından cumartesi akşamına kadar süren kutsal gün"), ("Yom Kippur", "Yahudilikte kefaret (tövbe) günü"),
      ("Teslis", "Hristiyanlıkta Baba, Oğul ve Kutsal Ruh'tan oluşan üçlü birlik inancı"), ("Paskalya", "Hristiyanlıkta Hz. İsa'nın dirilişine inanılarak kutlanan bayram"), ("Noel", "Hristiyanlıkta Hz. İsa'nın doğumunun kutlandığı bayram"),
      ("Yeni Ahit", "Kitab-ı Mukaddes'in dört İncil'i de içeren bölümü")]
def kar_s(R):
    tip = R.choice(['yer', 'gun', 'kitap', 'adam', 'pey'])
    T = {'yer': ("ibadet yeri", "Sinagog", "Kilise"), 'gun': ("kutsal gün", "Şabat (cumartesi)", "Pazar"), 'kitap': ("kutsal kitap", "Tevrat", "Kitab-ı Mukaddes"), 'adam': ("din adamı", "Haham", "Papaz"), 'pey': ("peygamber", "Hz. Musa", "Hz. İsa")}[tip]
    hangi = R.choice(['Yahudilik', 'Hristiyanlık']); key = ('kar', tip, hangi)
    if key in KUL: raise Atla
    KUL.add(key); d = f"{hangi}: {T[1] if hangi == 'Yahudilik' else T[2]}"; o = "Hristiyanlık" if hangi == "Yahudilik" else "Yahudilik"
    yan = [f"{hangi}: {T[2] if hangi == 'Yahudilik' else T[1]}", f"{o}: {T[1] if o == 'Hristiyanlık' else T[2]}", f"{hangi}: Cami"]
    return q(f"“{T[0].capitalize()}” bakımından aşağıdaki eşleştirmelerden hangisi doğrudur?", d, yan, f"Yahudilik → {T[1]}; Hristiyanlık → {T[2]}.")
S1 = [("Yahudiliğin peygamberi Hz. Musa'dır.", True, ""), ("Yahudilerin ibadet yerine kilise denir.", False, "sinagog (havra) denir"), ("Hristiyanlıkta kutsal gün pazardır.", True, ""),
      ("Teslis Yahudiliğin temel inancıdır.", False, "Hristiyanlığa aittir"), ("Dört İncil Yeni Ahit'te yer alır.", True, ""), ("Yahudi din adamına haham denir.", True, ""),
      ("İslam, Hz. İsa'yı Allah'ın peygamberi olarak kabul eder.", True, ""), ("Hristiyanlığın başlıca mezhepleri Katolik, Ortodoks ve Protestanlıktır.", True, ""), ("Noel, Yahudilerin kefaret günüdür.", False, "Hz. İsa'nın doğumunun kutlandığı Hristiyan bayramıdır"),
      ("Yahudilik tek Tanrı inancına dayanır.", True, ""), ("Şabat pazar günüdür.", False, "cuma akşamından cumartesi akşamına kadardır")]
K1_K = L([("Yahudilerin ibadet yerine ne ad verilir?", "Sinagog (havra)", ["Kilise", "Pagoda", "Tapınak (mandir)"], "Yahudi ibadet yeri: sinagog.")])
K1_C = L([("Bir din hakkında şu bilgiler veriliyor: “Peygamberi Hz. İsa'dır. Kutsal kitabı Eski Ahit ve Yeni Ahit'ten oluşur. Tanrı'yı üçlü bir birlik olarak düşünür.” Bu bilgiler hangi dine aittir ve üçlü birlik inancının adı nedir?", "Hristiyanlık – Teslis", ["Yahudilik – Teslis", "Hristiyanlık – Şabat", "Yahudilik – Karma"], "Hz. İsa, Kitab-ı Mukaddes ve teslis Hristiyanlığa aittir."),
          ("Yahudilik, Hristiyanlık ve İslam'ın ortak özelliği hangisidir?", "Vahye dayalı ve Hz. İbrahim'e bağlanan dinler olmaları", ["Aynı ibadet yerini kullanmaları", "Kutsal günlerinin aynı olması", "Aynı din adamlarına sahip olmaları"], "Üç din de semavi kabul edilir ve Hz. İbrahim'e bağlanır.")])
K[1] = {
 'kolay': uret(K1_K + [gs(YH, "“{x}” hangi dinle ilgilidir?", ekstra=["Hinduizm", "Budizm"]), tn(YT, "“{t}” hangi kavramla ifade edilir?", 'yt', bol=(0, 4)), dogru_s(S1, DS("Yahudilik ve Hristiyanlık"))], 15, tavan=5),
 'zor': uret([kar_s, kv(YT, "“{k}” nedir?", 'ytk'), gh(YH, "Aşağıdakilerden hangisi “{g}” ile ilgilidir?"), dogru_s(S1, YS("Yahudilik ve Hristiyanlık"), yanlis=True), oncul_s(S1, 3)], 15, tavan=3),
 'cokzor': uret(K1_C + [kar_s, oncul_s(S1, 4), gh(YH, "Aşağıdakilerden hangisi “{g}” ile ilgili değildir?", degil=True, ad='yhd'), tn(YT, "“{t}” Bu bilgi hangi kavrama aittir?", 'yt2', bol=(4, None)), dogru_s(S1, YS("Semavi dinler"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 ----------------
HB = {"Hinduizm": ["Vedalar", "Kast sistemi", "Ganj Nehri'nin kutsal sayılması", "Diwali (Işık Bayramı)", "Belirli bir kurucusunun olmaması", "Samsara (reenkarnasyon)"],
      "Budizm": ["Siddhartha Gautama (Buda)", "Dört Yüce Gerçek", "Sekiz Dilimli Yol", "Nirvana", "Tripitaka (Üç Sepet)", "Keşiş"]}
HK = [("Karma", "Kişinin yaptıklarının sonucunu bu ya da sonraki hayatta göreceği inancı"), ("Samsara", "Ruhun ölümden sonra başka bir bedende yeniden doğduğu inancı"), ("Kast sistemi", "Toplumu doğuştan belirlenen sınıflara ayıran düzen"),
      ("Nirvana", "Arzulardan ve acıdan kurtularak ulaşılan huzur hâli"), ("Dört Yüce Gerçek", "Acının varlığı, sebebi, sona erebileceği ve bunun yolu hakkındaki öğreti"), ("Sekiz Dilimli Yol", "Doğru görüş, doğru söz, doğru davranış gibi sekiz ilkeden oluşan yol"),
      ("Buda", "“Aydınlanmış” anlamına gelen ve Siddhartha Gautama'ya verilen unvan"), ("Vedalar", "Hinduizmin kutsal metinleri")]
DY = ["Hayatta acı vardır.", "Acının sebebi arzudur.", "Acı sona erdirilebilir.", "Acıyı sona erdirmenin yolu Sekiz Dilimli Yol'dur."]
S2 = [("Hinduizmin belirli bir kurucusu yoktur.", True, ""), ("Budizmin kurucusu Siddhartha Gautama'dır.", True, ""), ("Nirvana Hinduizmde kast sisteminin adıdır.", False, "Budizmde acıdan kurtuluş hâlidir"),
      ("Hinduizm ve Budizm Hindistan'da ortaya çıkmıştır.", True, ""), ("Ganj Nehri Hinduizmde kutsal sayılır.", True, ""), ("Tripitaka Hinduizmin kutsal metnidir.", False, "Budizmin kutsal metnidir"),
      ("Budizm acıdan kurtulmayı amaçlar.", True, ""), ("Budizme göre acının sebebi arzudur.", True, ""), ("Vedalar Budizmin kutsal metinleridir.", False, "Hinduizmin kutsal metinleridir"), ("Diwali Hinduizmde Işık Bayramı'dır.", True, ""), ("Budizmin ibadet yerine sinagog denir.", False, "tapınak (pagoda) denir"), ("Samsara, Budizmde Sekiz Dilimli Yol'un ilk ilkesidir.", False, "ruhun yeniden doğduğu inancıdır"), ("Kast sistemi Budizmin temel öğretisidir.", False, "Hinduizmle ilgilidir")]
K2_K = L([("Budizmin kurucusu kimdir?", "Siddhartha Gautama (Buda)", ["Konfüçyüs", "Zerdüşt", "Mahavira"], "Budizmi Siddhartha Gautama kurmuştur.")])
K2_C = L([("“Kişi bu hayatta ne yaparsa sonucunu ya bu hayatta ya da sonraki hayatında görür.” Hinduizmdeki bu inanç hangi kavramla ifade edilir ve hangi inançla bağlantılıdır?", "Karma – Samsara", ["Nirvana – Kast", "Teslis – Şabat", "Veda – Diwali"], "Karma, yeniden doğuş (samsara) inancıyla bağlantılıdır."),
          ("Budizmin Dört Yüce Gerçek öğretisine göre acıdan kurtulmanın yolu hangisidir?", "Sekiz Dilimli Yol'u izlemek", ["Kast sistemine uymak", "Ganj Nehri'nde yıkanmak", "Şabat gününe uymak"], "Dördüncü gerçek: Acıyı sona erdirmenin yolu Sekiz Dilimli Yol'dur.")])
K[2] = {
 'kolay': uret(K2_K + [gs(HB, "“{x}” hangi dinle ilgilidir?", ekstra=["Yahudilik", "Hristiyanlık"]), tn(HK, "“{t}” hangi kavramdır?", 'hk', bol=(0, 4)), dogru_s(S2, DS("Hinduizm ve Budizm"))], 15, tavan=5),
 'zor': uret([sira_s(DY, "Budizmdeki Dört Yüce Gerçek"), kv(HK, "“{k}” ne anlama gelir?", 'hkk'), gh(HB, "Aşağıdakilerden hangisi “{g}” ile ilgilidir?"), dogru_s(S2, YS("Hinduizm ve Budizm"), yanlis=True), oncul_s(S2, 3)], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2, 4), gh(HB, "Aşağıdakilerden hangisi “{g}” ile ilgili değildir?", degil=True, ad='hbd'), tn(HK, "“{t}” Bu açıklama hangi kavrama aittir?", 'hk2', bol=(4, None)), dogru_s(S2, YS("Hint kökenli dinler"), yanlis=True)] + L([("Hinduizmdeki kast sistemi ile İslam'ın insanlara bakışı karşılaştırıldığında aradaki temel fark hangisidir?", "İslam'da üstünlüğün doğuştan gelen sınıfa değil takvaya bağlı olması", ["İslam'da da insanların doğuştan sınıflara ayrılması", "Kast sisteminin eşitliği savunması", "İki anlayışın da ırkı üstünlük sebebi sayması"], "İslam insanların eşitliğini savunur; üstünlük takvadadır.")]), 15, tavan=4),
}

SU = S1 + S2 + [("Paskalya Yahudilikte Hamursuz Bayramı'dır.", False, "Hristiyan bayramıdır; Hamursuz Bayramı Pesah'tır"), ("Haham Hristiyan din adamıdır.", False, "Yahudi din adamıdır"),
                ("Keşiş Budizmde din adamıdır.", True, ""), ("Ganj Nehri Budizmin kutsal kitabıdır.", False, "Hinduizmde kutsal sayılan nehirdir"), ("On Emir Hz. Musa'ya verilmiştir.", True, "")]
UC = L([("Bir öğrenci araştırmasında şu notları almıştır: “Kurucusu belli değil – kutsal metinleri Vedalar – Ganj kutsal sayılır – Diwali kutlanır.” Bu notlar hangi dine aittir?", "Hinduizm", ["Budizm", "Yahudilik", "Hristiyanlık"], "Vedalar, Ganj ve Diwali Hinduizme aittir."),
        ("Aşağıdaki eşleştirmelerden hangisi yanlıştır?", "Budizm – Teslis", ["Yahudilik – Sinagog", "Hristiyanlık – Paskalya", "Hinduizm – Karma"], "Teslis Hristiyanlığa aittir."),
        ("Farklı dinlere mensup insanlarla bir arada yaşarken en doğru tutum hangisidir?", "İnançlara saygı göstererek barış içinde yaşamak", ["Farklı inançları küçümsemek", "Farklı inançtakilerle iletişimi kesmek", "Kendi inancını zorla kabul ettirmeye çalışmak"], "Kâfirûn suresinde de vurgulandığı gibi dinde zorlama yoktur; saygı esastır."),
        ("Budizmde ulaşılmak istenen ve arzulardan kurtulmuş huzur hâline ne ad verilir?", "Nirvana", ["Karma", "Samsara", "Kast"], "Nirvana: acı ve arzulardan kurtuluş.")])
DG = {k: v for k, v in list(YH.items()) + list(HB.items())}
U = {
 'kolay': uret([gs(DG, "“{x}” hangi dine aittir?", 'dgU'), tn(YT, "Tanım: “{t}”<br>Bu tanım hangi kavrama aittir?", 'ytU'), tn(HK, "Açıklama: “{t}”<br>Bu açıklama hangi kavrama aittir?", 'hkU'), dogru_s(SU, DS("Yaşayan dünya dinleri")), kar_s], 20, tavan=5),
 'zor': uret([kar_s, kv(YT, "“{k}” kavramı neyi ifade eder?", 'ytkU'), kv(HK, "“{k}” kavramı neyi ifade eder?", 'hkkU'), gh(DG, "Hangisi “{g}” ile ilgilidir?", ad='dgUg'), oncul_s(SU, 3), sira_s(DY, "Budizmdeki Dört Yüce Gerçek", 'sqU')], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "Yaşayan dünya dinleriyle ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Yaşayan dünya dinleri"), yanlis=True), gh(DG, "Hangisi “{g}” ile ilgili değildir?", degil=True, ad='dgUd'), tn(HK + YT, "“{t}” Bu açıklama hangi kavramı tanımlar?", 'hytU')] + UC, 20, tavan=5),
}
