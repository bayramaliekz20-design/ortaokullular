# 7. sınıf Din Kültürü · 3. ünite: İslam Düşüncesinde Yorumlar
# K1 Din anlayışındaki farklılıklar ve sebepleri · K2 İtikadi, fıkhi mezhepler ve tasavvufi yorumlar
K = {}

# ---------------- K1 ----------------
DD = {"din (değişmez ilahi esaslar)": ["Allah'ın birliğine inanmak", "Namazın farz olması", "Orucun farz olması", "Hac ve zekâtın farz olması", "Ahirete iman"],
      "din anlayışı (yoruma açık ayrıntılar)": ["Namazda ellerin nerede bağlanacağı", "Abdesti bozan durumlarla ilgili bazı ayrıntılar", "Bazı ibadetlerin uygulanış biçimindeki küçük farklar", "Bir ayetteki kelimenin farklı anlamlarla yorumlanması"]}
FS = [("Kur'an ayetlerinin farklı anlaşılması", "Bazı kelimelerin birden çok anlama gelmesi"), ("Hadislere ulaşma farklılığı", "Bazı âlimlere ulaşan hadislerin diğerlerine ulaşmaması"),
      ("Bölge ve kültür farkı", "Farklı coğrafya ve geleneklerin yorumu etkilemesi"), ("İnsanın anlama kapasitesi", "Bilgi birikimi, yetenek ve bakış açısındaki farklar")]
def fs_s(R):
    k, t = R.choice(_bos(FS, lambda x: ('fs', x[0]))); KUL.add(('fs', k))
    return q(f"“{t}” din anlayışındaki farklılıkların hangi sebebine örnektir?", k, [x for x, _ in FS if x != k], f"{k}: {t}")
TU = {"yorum farklılıklarına karşı doğru tutum": ["Farklı görüşlere saygı göstermek", "Farklılıkları zenginlik olarak görmek", "Hoşgörü ve kardeşliği korumak", "Temel esaslarda birlik olunduğunu bilmek"],
      "yanlış tutum": ["Kendinden farklı düşüneni dışlamak", "Ayrıntıdaki farkları ayrılık sebebi yapmak", "Yalnız kendi yorumunu doğru kabul edip diğerlerini küçümsemek", "Farklılıkları kavga gerekçesi yapmak"]}
S1 = [("Din değişmez; din anlayışı farklılık gösterebilir.", True, ""), ("Müslümanlar arasında namazın farz olup olmadığı konusunda farklılık vardır.", False, "temel ibadetlerde farklılık yoktur"),
      ("Yorum farklılıkları bir zenginlik olarak görülmüştür.", True, ""), ("Farklılıklar ayrıntılarda ortaya çıkar.", True, ""), ("Bölge ve kültür farkı yorum farklılığının sebeplerindendir.", True, ""),
      ("Yorum farklılıkları ayrılık ve düşmanlık sebebi olmalıdır.", False, "hoşgörü ve kardeşliğe dönüşmelidir"), ("Âl-i İmrân 103. ayet birlik olmayı öğütler.", True, ""), ("Din anlayışı Allah tarafından gönderilen değişmez kurallardır.", False, "bu dinin tanımıdır")]
K1_K = L([("Allah tarafından gönderilen değişmez ilahi esaslara ne ad verilir?", "Din", ["Din anlayışı", "Mezhep", "Tarikat"], "Din değişmez; din anlayışı yorumdur.")])
K1_C = L([("“Hep birlikte Allah'ın ipine sımsıkı sarılın; parçalanıp bölünmeyin.” (Âl-i İmrân, 103) Bu ayet yorum farklılıkları açısından hangi tutumu öğütler?", "Farklılıklara rağmen birlik ve kardeşliği korumayı", ["Tek bir yorum dışındakileri reddetmeyi", "Farklı görüşteki kişilerle ilişkiyi kesmeyi", "Din anlayışında hiçbir fark olmadığını savunmayı"], "Ayet birlik ve bütünlüğü öğütler."),
          ("Farklı bölgelerde yaşayan Müslümanların temel ibadetlerde birleşip bazı ayrıntılarda farklı uygulamalara sahip olması neyi gösterir?", "Dinin özünün aynı kalıp anlayış ve uygulamada çeşitlilik olabileceğini", ["Farklı dinlere mensup olduklarını", "İbadetlerin değiştiğini", "Temel esasların bölgeye göre değiştiğini"], "Temel esaslar ortak; ayrıntılar yoruma açıktır.")])
K[1] = {
 'kolay': uret(K1_K + [gs(DD, "“{x}” hangisine örnektir?", ekstra=["örf ve âdet", "bilimsel teori"]), gs(TU, "“{x}” hangisine örnektir?", 'tu', ekstra=["ibadet türü", "mezhep adı"]), dogru_s(S1, DS("Din ve din anlayışı"))], 15, tavan=5),
 'zor': uret([fs_s, gh(DD, "Aşağıdakilerden hangisi “{g}” kapsamındadır?"), gh(TU, "Aşağıdakilerden hangisi “{g}” örneğidir?", ad='tug'), dogru_s(S1, YS("Din ve din anlayışı"), yanlis=True), oncul_s(S1, 3)], 15, tavan=4),
 'cokzor': uret(K1_C + [oncul_s(S1, 4), gh(DD, "Aşağıdakilerden hangisi “{g}” kapsamında değildir?", degil=True, ad='ddd'), gh(TU, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='tud'), fs_s], 15, tavan=5),
}

# ---------------- K2 ----------------
MZ = [("Maturidilik", "İmam Maturidi"), ("Eş'arilik", "İmam Eş'ari"), ("Hanefilik", "İmam-ı Azam Ebû Hanife"), ("Şafiilik", "İmam Şafii"), ("Malikilik", "İmam Malik"),
      ("Hanbelilik", "Ahmed bin Hanbel"), ("Caferilik", "Cafer es-Sadık")]
MT = {"itikadi (inançla ilgili) mezhep": ["Maturidilik", "Eş'arilik"], "fıkhi (ibadet ve uygulamayla ilgili) mezhep": ["Hanefilik", "Şafiilik", "Malikilik", "Hanbelilik", "Caferilik"]}
TS = [("Ahmed Yesevi", "Yesevilik; Divan-ı Hikmet"), ("Mevlana Celaleddin-i Rumi", "Mevlevilik; Mesnevi"), ("Hacı Bektaş-ı Veli", "Bektaşilik; Makâlât"), ("Yunus Emre", "Sevgi dolu ilahi ve şiirleri"),
      ("Alevilik", "Hz. Ali sevgisi, Ehl-i beyt muhabbeti; cem, semah ve musahiplik")]
S2 = [("Türkiye'de Müslümanların çoğunluğu itikatta Maturidi, fıkıhta Hanefi'dir.", True, ""), ("Hanefilik itikadi bir mezheptir.", False, "fıkhi bir mezheptir"), ("Tasavvuf İslam'ın manevi ve ahlaki boyutunu öne çıkarır.", True, ""),
      ("Mesnevi, Mevlana'nın eseridir.", True, ""), ("Divan-ı Hikmet, Hacı Bektaş-ı Veli'nin eseridir.", False, "Ahmed Yesevi'nin eseridir"), ("Tasavvufi yoldaki gruplara tarikat denir.", True, ""),
      ("Şafii mezhebi Doğu ve Güneydoğu Anadolu'da yaygındır.", True, ""), ("Maturidilik fıkhi bir mezheptir.", False, "itikadi bir mezheptir"), ("Alevilikte cem ve semah önemli yer tutar.", True, ""), ("Hanefi mezhebinin kurucusu İmam Şafii'dir.", False, "İmam-ı Azam Ebû Hanife'dir")]
K2_K = L([("Tasavvufi yoldaki gruplara ne ad verilir?", "Tarikat", ["Mezhep", "Medrese", "Cemaat-i ehl-i kitap"], "Tasavvufi yoldaki gruplar: tarikat.")])
K2_C = L([("Türkiye'deki bir Müslümanın “İnanç konularında İmam Maturidi'nin, ibadet konularında İmam-ı Azam'ın görüşlerini takip ediyorum.” demesi onun hangi mezheplere bağlı olduğunu gösterir?", "İtikatta Maturidi, fıkıhta Hanefi", ["İtikatta Eş'ari, fıkıhta Şafii", "İtikatta Hanefi, fıkıhta Maturidi", "İtikatta Maliki, fıkıhta Hanbeli"], "Maturidi itikadi, Hanefi fıkhi mezheptir."),
          ("“Gelin tanış olalım, işi kolay kılalım; sevelim sevilelim, dünya kimseye kalmaz.” dizelerinde öne çıkan tasavvufi değer hangisidir?", "Sevgi ve kardeşlik", ["Rekabet", "Zenginlik", "Gösteriş"], "Yunus Emre'nin dizeleri sevgi ve kardeşliği öne çıkarır.")])
K2_Z = L([("İbadet ve günlük hayatla ilgili dinî hükümleri yorumlayan mezheplere ne ad verilir?", "Fıkhi mezhepler", ["İtikadi mezhepler", "Tarikatlar", "Tefsir ekolleri"], "İbadet ve uygulama → fıkıh."),
          ("Mevlevilik hangi mutasavvıfın görüşleri etrafında şekillenmiştir?", "Mevlana Celaleddin-i Rumi", ["Ahmed Yesevi", "Hacı Bektaş-ı Veli", "Yunus Emre"], "Mevlevilik Mevlana'ya dayanır.")])
K[2] = {
 'kolay': uret(K2_K + [tn(MZ, "Kurucusu/öncüsü “{t}” olan mezhep hangisidir?", 'mz', bol=(0, 4)), gs(MT, "“{x}” hangi tür mezheptir?", ekstra=["tasavvufi yol (tarikat)", "siyasi parti"]), dogru_s(S2, DS("Mezhepler ve tasavvuf"))], 15, tavan=5),
 'zor': uret(K2_Z + [kv(MZ, "“{k}” mezhebi kimin görüşlerine dayanır?", 'mzk'), tn(TS, "“{t}” ifadesi kiminle/neyle ilişkilidir?", 'ts'), gh(MT, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S2, YS("Mezhepler ve tasavvuf"), yanlis=True), oncul_s(S2, 3)], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2, 4), kv(TS, "“{k}” ile ilgili doğru eşleştirme hangisidir?", 'tsk'), gh(MT, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='mtd'), tn(MZ, "“{t}” hangi mezhebin kurucusu/öncüsüdür?", 'mz2', bol=(4, None)), dogru_s(S2, YS("İslam düşüncesinde yorumlar"), yanlis=True)], 15, tavan=4),
}

SU = S1 + S2 + [("Eş'arilik itikadi bir mezheptir.", True, ""), ("Makâlât, Hacı Bektaş-ı Veli'nin eseridir.", True, ""), ("Mezhepler dinin kendisi değil, dini anlama ve yorumlama biçimleridir.", True, ""),
                ("Yunus Emre şiirlerinde sevgi ve hoşgörüyü işlemiştir.", True, ""), ("Malikilik itikadi bir mezheptir.", False, "fıkhi bir mezheptir"), ("Tasavvuf yalnızca ibadetlerin şeklini inceler.", False, "manevi ve ahlaki boyutu öne çıkarır")]
U = {
 'kolay': uret([tn(MZ, "Öncü: “{t}”<br>Bu kişinin adıyla anılan mezhep hangisidir?", 'mzU'), gs(DD, "“{x}” hangisidir?", 'ddU', ekstra=["örf ve âdet", "bilimsel teori"]), gs(MT, "“{x}” hangisidir?", 'mtU', ekstra=["tasavvufi yol (tarikat)", "siyasi parti"]), gs(TU, "“{x}” hangisidir?", 'tuU', ekstra=["ibadet türü", "mezhep adı"]), dogru_s(SU, DS("İslam düşüncesinde yorumlar"))], 20, tavan=4),
 'zor': uret([fs_s, kv(TS, "“{k}” hangisiyle ilişkilidir?", 'tsU'), kv(MZ, "“{k}” mezhebinin öncüsü kimdir?", 'mzkU'), gh(DD, "Hangisi “{g}” kapsamındadır?", ad='ddUg'), gh(TU, "Hangisi “{g}”?", ad='tuUg'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "İslam düşüncesindeki yorumlarla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("İslam düşüncesinde yorumlar"), yanlis=True), gh(DD, "Hangisi “{g}” kapsamında değildir?", degil=True, ad='ddUd'), gh(MT, "Hangisi “{g}” değildir?", degil=True, ad='mtUd'), gh(TU, "Hangisi “{g}” değildir?", degil=True, ad='tuUd'), tn(TS, "“{t}” Bu bilgi kime/neye aittir?", 'tsU2')], 20, tavan=4),
}
