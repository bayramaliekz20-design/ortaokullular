# 6. sınıf Din Kültürü · 5. ünite: Kültürümüzdeki Dinî Motifler
K = {}

# ---------------- K1 Dinin gündelik hayata ve kültüre yansımaları ----------------
SZ = [("Bismillah", "Bir işe başlarken"), ("Elhamdülillah", "Şükrederken"), ("İnşallah", "Gelecekte yapılacak bir iş için"), ("Maşallah", "Beğenilen bir şey karşısında"),
      ("Allah kabul etsin", "İbadet yapan birine"), ("Hayırlı olsun", "Yeni bir işe başlayan ya da yeni bir şey alan birine"), ("Geçmiş olsun", "Hasta ya da sıkıntılı birine"), ("Başınız sağ olsun", "Yakınını kaybeden birine")]
DUR = [("Yeni bir arabası olan komşusuna", "Hayırlı olsun"), ("Namazını yeni bitiren dedesine", "Allah kabul etsin"), ("Derse başlamadan önce", "Bismillah"),
       ("Yemeğini bitirdikten sonra", "Elhamdülillah"), ("“Yarın parka gideceğim.” derken", "İnşallah"), ("Arkadaşının güzel resmini görünce", "Maşallah"), ("Ameliyat olan bir yakınına", "Geçmiş olsun")]
def dur_s(R):
    i = R.randrange(len(DUR))
    if ('du', i) in KUL: raise Atla
    KUL.add(('du', i)); t, d = DUR[i]
    return q(f"{t} hangi söz söylenir?", f"“{d}”", [f"“{a}”" for a in R.sample([a for a, _ in SZ if a != d], 3)], f"{t} “{d}” denir.")
VK = [("İmaret", "Yoksullara ücretsiz yemek verilen aşevi"), ("Darüşşifa", "Hastaların tedavi edildiği hastane"), ("Kervansaray", "Yolcuların ve tüccarların konakladığı yapı"),
      ("Medrese", "Eğitim ve öğretim yapılan okul"), ("Sebil", "Gelip geçenlere ücretsiz su dağıtılan yapı"), ("Çeşme", "Halkın su ihtiyacını karşılayan yapı"), ("Cami", "Müslümanların topluca namaz kıldığı mabet")]
GL = {"dinin geleneklere yansıması": ["Doğan bebeğin kulağına ezan okunması", "Düğünlerde dua edilmesi", "Vefat edenin ardından mevlit okutulması", "Bayramlarda büyüklerin ziyaret edilmesi", "Askere gidenin dualarla uğurlanması"],
      "dinin mimariye yansıması": ["Cami ve minareler", "Medreseler", "Darüşşifalar", "Kervansaraylar", "Sebiller"]}
F1 = [("Vakıf", "Bir malın gelirinin sürekli olarak bir hayır işine ayrılması"), ("Hayır", "İyilik, iyi iş"), ("Kızılay", "Günümüzde afet ve ihtiyaç durumlarında yardım eden kuruluş"),
      ("Türkiye Diyanet Vakfı", "Yardımlaşma kültürünü sürdüren dinî hizmet vakfı"), ("Gelenek", "Kuşaktan kuşağa aktarılan uygulamalar")]
S1 = [("“Maşallah” beğenilen bir şey karşısında söylenir.", True, ""), ("Darüşşifa aşevidir.", False, "hastanedir; aşevi imarettir"), ("Vakıf, bir malın gelirinin hayır işine ayrılmasıdır.", True, ""),
      ("İmaret yoksullara yemek verilen yerdir.", True, ""), ("“Bismillah” bir işi bitirirken söylenir.", False, "bir işe başlarken söylenir"), ("Doğumda kulağa ezan okunması dinin hayata yansımasıdır.", True, ""),
      ("Osmanlı'da medreseler vakıflarla yaşatılmıştır.", True, ""), ("“İnşallah” geçmişte olmuş bir iş için söylenir.", False, "gelecekte yapılacak bir iş için söylenir"), ("Kervansaraylar yolcuların konaklama yeridir.", True, ""),
      ("Kızılay yardımlaşma kültürünü günümüzde sürdürür.", True, ""), ("Sebil, ücretsiz su dağıtılan yapıdır.", True, "")]
K1_K = L([("Mimar Sinan'ın “ustalık eserim” dediği Selimiye Camii hangi şehrimizdedir?", "Edirne", ["İstanbul", "Bursa", "Konya"], "Selimiye Camii Edirne'dedir."),
          ("Osmanlı'da hastaların tedavi edildiği yapılara ne ad verilirdi?", "Darüşşifa", ["İmaret", "Sebil", "Kervansaray"], "Darüşşifa = hastane.")])
K1_Z = L([("Bir malın gelirini sürekli olarak bir hayır işine ayırmaya ne ad verilir?", "Vakıf", ["Fitre", "Zekât", "Fidye"], "Vakıf hizmetleri sürekli kılar."),
          ("Bir kervansarayın ticaret yolları üzerinde vakıf olarak yaşatılmasının topluma faydası nedir?", "Yolcuların güvenle konaklaması ve ticaretin gelişmesi", ["Ticaretin durması", "Yolların kapanması", "Yolcuların zarar görmesi"], "Kervansaraylar ücretsiz konaklama sunardı.")])
K1_C = L([("Osmanlı'da kuşlar için yapılan kuş evleri, sokak hayvanları için bırakılan su kapları ve yoksullar için kurulan imaretler birlikte düşünüldüğünde hangi sonuca varılır?", "Merhamet ve yardımlaşma kültürünün insanlarla birlikte tüm canlıları kapsadığı", ["Osmanlı'da hayvanlara değer verilmediği", "Vakıfların yalnızca zenginlere hizmet ettiği", "Yardımlaşmanın sadece bayramlarda yapıldığı"], "Vakıf kültürü tüm canlıları gözetmiştir."),
          ("Gündelik dilimizde “Bismillah, İnşallah, Maşallah, Elhamdülillah” gibi sözlerin sık kullanılması neyi gösterir?", "Dinin kültürümüze ve dilimize derinden yansıdığını", ["Bu sözlerin yalnızca camide söylendiğini", "Dinin günlük hayatla ilgisi olmadığını", "Bu sözlerin yabancı dilden yeni geçtiğini"], "Din dili ve kültürü şekillendirmiştir.")])
K[1] = {
 'kolay': uret(K1_K + [kv(SZ, "“{k}” sözü ne zaman söylenir?", 'sz'), tn(VK, "“{t}” Bu yapı hangisidir?", 'vk'), dur_s, dogru_s(S1, DS("Dinin kültüre yansımaları"))], 15, tavan=4),
 'zor': uret(K1_Z + [dur_s, kv(VK, "{k} ne amaçla kullanılırdı?", 'vk2'), gh(GL, "Aşağıdakilerden hangisi “{g}” örneğidir?"), tanim_s(F1, bol=(0, 3)), dogru_s(S1, YS("Dinin kültüre yansımaları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(GL, "Aşağıdakilerden hangisi “{g}” örneği değildir?", degil=True), oncul_s(S1), oncul_s(S1, 4), tn(SZ, "“{t}” hangi söz söylenir?", 'sz2'), kavram_s(F1)], 15, tavan=3),
}

# ---------------- K2 Edebiyatımızda ve musikimizde dinin izleri ----------------
ED = [("İlahi", "Allah sevgisini anlatan, ezgiyle okunan şiir"), ("Mevlit", "Peygamberimizin doğumunu anlatan eser"), ("Naat", "Peygamberimizi övmek için yazılan şiir"),
      ("Münacat", "Allah'a yalvarma ve dua şiiri"), ("Tevhit", "Allah'ın birliğini anlatan şiir"), ("Ezan", "Günde beş kez okunarak namaz vaktini bildiren çağrı"),
      ("Sala", "Cuma günü ve cenazelerden önce minareden okunan çağrı"), ("Salavat", "Peygamberimize dua edip onu saygıyla anma"), ("Mahya", "Ramazan'da iki minare arasına gerilen ışıklı yazı")]
KS = [("Yunus Emre", "İlahileriyle tanınan, Allah sevgisini sade bir Türkçeyle anlatan şair"), ("Süleyman Çelebi", "En ünlü mevlit olan Vesîletü'n-Necât'ın yazarı"),
      ("Mimar Sinan", "Süleymaniye ve Selimiye camilerini yapan mimar"), ("Itrî", "Tekbir ve salat-ı ümmiye bestesiyle bilinen musiki ustası"), ("Hafız Osman", "Hilye-i şerif yazılarıyla ünlü hattat")]
EM = {"edebiyat türü": ["İlahi", "Naat", "Münacat", "Mevlit", "Tevhit"], "şehir hayatına yansıyan dinî gelenek": ["Mahya", "Sala", "Ezan", "Bayram namazı sonrası bayramlaşma"]}
S2 = [("Naat Peygamberimizi övmek için yazılır.", True, ""), ("Münacat Peygamberimizi öven şiirdir.", False, "Allah'a yalvarma şiiridir; Peygamberimizi öven naattır"),
      ("En ünlü mevlit Süleyman Çelebi'nin eseridir.", True, ""), ("Mahya geleneği bizim kültürümüze özgüdür.", True, ""), ("Ezan günde üç kez okunur.", False, "beş kez okunur"),
      ("Tevhit Allah'ın birliğini anlatır.", True, ""), ("Yunus Emre ilahileriyle tanınır.", True, ""), ("Sala, sabah namazından sonra okunan duadır.", False, "Cuma günü ve cenazelerden önce minareden okunan çağrıdır"),
      ("Salavat Peygamberimize dua etmektir.", True, ""), ("Ezan farklı makamlarla okunur.", True, "")]
K2_K = L([("Allah sevgisini anlatan, ezgiyle okunan şiire ne ad verilir?", "İlahi", ["Naat", "Mevlit", "Mahya"], "İlahi = Allah sevgisi."),
          ("Ramazan'da iki minare arasına gerilen ışıklı yazıya ne denir?", "Mahya", ["Sala", "Ezan", "Hilye"], "Mahya kültürümüze özgüdür.")])
K2_Z = L([("Süleyman Çelebi'nin Vesîletü'n-Necât adlı eseri hangi türdedir?", "Mevlit", ["Naat", "Münacat", "Tevhit"], "Vesîletü'n-Necât en ünlü mevlittir."),
          ("Bir şiirde “Ya Rab, beni affeyle, bana doğru yolu göster.” gibi dizeler varsa bu şiir hangi türe yakındır?", "Münacat", ["Naat", "Mevlit", "Tevhit"], "Münacat Allah'a yalvarma şiiridir.")])
K2_C = L([("Yunus Emre'nin “Sevelim sevilelim, dünya kimseye kalmaz” dizesi, ilahilerin hangi özelliğini yansıtır?", "Sevgi, hoşgörü ve dünya hayatının geçiciliği gibi mesajları sade bir dille iletmesini", ["Savaşı övmesini", "Yalnızca Arapça yazılmasını", "Ticaret kurallarını anlatmasını"], "Yunus Emre sade Türkçeyle sevgi mesajı verir."),
          ("Ezan, sala ve mahya geleneklerinin şehir hayatında yer alması neyi gösterir?", "Dinin şehir kültürüne ve ortak yaşama yansıdığını", ["Bu geleneklerin yalnızca evde yaşandığını", "Dinin kültürle bağının olmadığını", "Bu geleneklerin yeni ortaya çıktığını"], "Dinî motifler şehrin sesine ve görüntüsüne yansır.")])
K[2] = {
 'kolay': uret(K2_K + [tn(ED, "“{t}” hangisidir?", 'ed'), tn(KS, "“{t}” Bu kişi kimdir?", 'ks'), dogru_s(S2, DS("Edebiyat ve musikide dinin izleri"))], 15, tavan=5),
 'zor': uret(K2_Z + [kv(ED, "{k} nedir?", 'ed2'), kv(KS, "{k} ile ilgili hangisi doğrudur?", 'ks2'), gh(EM, "Aşağıdakilerden hangisi bir “{g}” olarak gösterilebilir?"), dogru_s(S2, YS("Edebiyat ve musikide dinin izleri"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [gh(EM, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), tn(ED, "“{t}” Bu açıklama hangi kavrama aittir?", 'ed3')], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Peygamberimizi övmek için yazılan şiirlere ne ad verilir?", "Naat", ["Münacat", "Tevhit", "İlahi"], "Naat = Peygamberimizi övme."),
                  ("Osmanlı'da yoksullara ücretsiz yemek verilen yapılara ne ad verilirdi?", "İmaret", ["Darüşşifa", "Medrese", "Sebil"], "İmaret = aşevi.")]) +
               [dur_s, kv(SZ, "“{k}” ne zaman söylenir?", 'szU'), tn(VK, "“{t}” hangi yapıdır?", 'vkU'), tn(ED, "“{t}” hangi kavramdır?", 'edU'), tn(KS, "“{t}” Bu kimdir?", 'ksU')], 20, tavan=4),
 'zor': uret(L([("Vakıf kurumlarının Osmanlı'da eğitim, sağlık ve sosyal yardım hizmetlerini üstlenmesi neyi gösterir?", "Toplumsal dayanışmanın dinî ve kültürel bir değer olduğunu", ["Devletin hiçbir hizmet vermediğini", "Vakıfların yalnızca camilerle ilgilendiğini", "Yardımlaşmanın önemsiz olduğunu"], "Vakıf kültürü dayanışmanın kurumsal hâlidir.")]) +
             [kv(VK, "{k} ne için yapılırdı?", 'vkU2'), kv(ED, "{k} ne anlama gelir?", 'edU2'), gh(GL, "Hangisi “{g}” örneğidir?", ad='glU'), gh(EM, "Hangisi bir “{g}” olarak gösterilebilir?", ad='emU'), kv(KS, "{k} hakkında hangisi doğrudur?", 'ksU2'), oncul_s(SU, 3, "Kültürümüzdeki dinî motiflerle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Yunus Emre'nin ilahilerinin yüzyıllardır okunması ve bestelenmesi, edebiyat ile musiki arasındaki ilişki hakkında neyi gösterir?", "Dinî edebiyat ürünlerinin musikiyle birleşerek kuşaktan kuşağa aktarıldığını", ["Edebiyat ile musikinin hiç ilişkisi olmadığını", "İlahilerin unutulduğunu", "Yunus Emre'nin yalnızca mimarlık yaptığını"], "İlahiler ezgiyle okunur ve yaşatılır."),
                  ("Bir mahallede çeşme yaptıran birinin, çeşmenin bakımı için bir dükkânın gelirini ayırması hangi kavramla açıklanır?", "Vakıf", ["Fitre", "Fidye", "Kurban"], "Gelirin sürekli hayra ayrılması vakıftır."),
                  ("Doğumda ezan okunması, düğünde dua edilmesi ve vefatta mevlit okutulması hangi ortak özelliği taşır?", "İnsan hayatının önemli dönüm noktalarında dinin kültüre yansıması", ["Yalnızca bayramlarda yapılmaları", "Hiçbirinin dinle ilgisi olmaması", "Yalnızca Ramazan'da yapılmaları"], "Doğum, evlilik ve ölüm hayatın dönüm noktalarıdır."),
                  ("Mimar Sinan'ın camilerinin yanında medrese, darüşşifa ve imaret de yapması (külliye) neyi amaçlar?", "İbadet, eğitim, sağlık ve sosyal yardım hizmetlerini bir arada sunmayı", ["Yalnızca ibadet yeri yapmayı", "Şehri boşaltmayı", "Ticareti yasaklamayı"], "Külliye, hizmetlerin bir arada sunulduğu yapı topluluğudur.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(GL, "Hangisi “{g}” sayılmaz?", degil=True, ad='glUd'), gh(EM, "Hangisi “{g}” sayılmaz?", degil=True, ad='emUd'), dogru_s(SU, YS("Kültürümüzdeki dinî motifler"), yanlis=True)], 20, tavan=4),
}
