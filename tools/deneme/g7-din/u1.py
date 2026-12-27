# 7. sınıf Din Kültürü · 1. ünite: Melek ve Ahiret İnancı
# K1 Görünen ve görünmeyen varlıklar; melekler · K2 Ahiret inancı
K = {}

# ---------------- K1 ----------------
MG = [("Cebrail", "Peygamberlere vahiy getirmek"), ("Mikail", "Tabiat olaylarını yönetmek"), ("İsrafil", "Sûr'a üflemek (kıyameti başlatmak)"), ("Azrail", "Ölüm zamanı gelenlerin canını almak"),
      ("Kirâmen Kâtibîn", "İnsanların iyi ve kötü amellerini yazmak"), ("Münker ve Nekir", "Kabirde sorgulamak"), ("Hafaza melekleri", "İnsanları korumak")]
VR = {"melek": ["Nurdan yaratılmıştır", "Allah'a asla isyan etmez", "Yemez, içmez, uyumaz", "Erkeklik ve dişilik özelliği yoktur", "Kendilerine verilen görevi eksiksiz yapar"],
      "cin": ["Ateşten yaratılmıştır", "İradesi vardır ve sorumludur", "İçlerinde iman eden de inkâr eden de vardır", "Kur'an'da adına bir sure bulunur"],
      "şeytan": ["İnsanı kötülüğe çağırır", "Allah'ın rahmetinden kovulmuştur", "Vesvese verir", "Hz. Âdem'e secde etmeyi reddetmiştir"]}
GG = {"görünen (duyularla algılanan) varlık": ["İnsan", "Hayvan", "Bitki", "Dağlar", "Yıldızlar"], "görünmeyen (gayb âlemine ait) varlık": ["Melek", "Cin", "Şeytan", "Ruh"]}
S1 = [("Meleklere iman, imanın şartlarındandır.", True, ""), ("Melekler ateşten yaratılmıştır.", False, "nurdan yaratılmıştır"), ("Duyularla algılanamayan âleme gayb denir.", True, ""),
      ("Cinlerin iradesi yoktur.", False, "iradeleri vardır ve sorumludurlar"), ("Cebrail vahiy meleğidir.", True, ""), ("Melekler yemez, içmez, uyumaz.", True, ""), ("Münker ve Nekir kabirde sorgulayan meleklerdir.", True, ""),
      ("Şeytan insanı iyiliğe yönlendirir.", False, "kötülüğe çağırır"), ("Melekler Allah'ın emirlerine isyan edebilir.", False, "asla isyan etmez"), ("Kirâmen Kâtibîn amelleri yazar.", True, "")]
K1_K = L([("Duyularımızla algılayamadığımız varlıkların bulunduğu âleme ne ad verilir?", "Gayb", ["Mizan", "Berzah", "Vahiy"], "Gayb: duyularla algılanamayan âlem.")])
K1_C = L([("“Yaptığım her şeyin kayıt altına alındığını bilmek beni daha dikkatli davranmaya yöneltiyor.” diyen bir öğrenci hangi meleklerin görevini düşünerek bu sonuca varmıştır?", "Kirâmen Kâtibîn", ["Münker ve Nekir", "Mikail", "İsrafil"], "Kirâmen Kâtibîn amelleri yazar; bu bilinç insanı sorumlu davranmaya yöneltir."),
          ("Aşağıdakilerden hangisi melekleri cinlerden ayıran bir özelliktir?", "Allah'a asla isyan etmemeleri", ["Görünmeyen varlıklar olmaları", "Allah tarafından yaratılmış olmaları", "Gayb âlemine ait olmaları"], "Görünmezlik ve yaratılmışlık ortak özelliktir; cinler iradeli olduğu için isyan edebilir.")])
K[1] = {
 'kolay': uret(K1_K + [tn(MG, "“{t}” görevi hangi meleğe aittir?", 'mg', bol=(0, 4)), gs(GG, "“{x}” hangisine örnektir?", ekstra=["sembolik varlık", "hayalî varlık"]), dogru_s(S1, DS("Melekler"))], 15, tavan=5),
 'zor': uret([kv(MG, "“{k}” hangi görevle ilişkilendirilir?", 'mgk'), gs(VR, "“{x}” özelliği hangi varlığa aittir?", 'vr', ekstra=['peygamber']), tn(MG, "Görevi “{t}” olan melek hangisidir?", 'mg2', bol=(4, None)), dogru_s(S1, YS("Melekler"), yanlis=True), oncul_s(S1, 3)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1, 4), gh(VR, "Aşağıdakilerden hangisi “{g}” için söylenemez?", degil=True, ad='vrd'), gh(GG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='ggd'), kv(MG, "“{k}” Bu melek/meleklerin görevi nedir?", 'mgc'), dogru_s(S1, YS("Görünmeyen varlıklar"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 ----------------
AH = ["Ölüm", "Kabir (berzah) hayatı", "Kıyamet", "Ba's (yeniden diriliş)", "Haşir", "Mizan ve hesap", "Cennet ya da cehennem"]
AT = [("Kabir (berzah)", "Ölüm ile yeniden diriliş arasındaki hayat"), ("Kıyamet", "Evrenin düzeninin bozulup dünya hayatının sona ermesi"), ("Ba's", "Bütün insanların yeniden diriltilmesi"),
      ("Haşir", "İnsanların hesap için bir araya toplanması"), ("Mizan", "Amellerin tartılması"), ("Sırat", "Cehennem üzerine kurulu köprü"), ("Hesap", "Dünyada yapılanların sorgulanması"), ("Cennet", "İyiler için ebedî mutluluk yurdu")]
AE = {"ahiret inancının bireye etkisi": ["Sorumluluk bilinci kazandırır", "Haksızlıktan kaçınmayı sağlar", "İyilik yapmaya yöneltir", "Umut aşılar", "Ölüm korkusunu hafifletir"],
      "ahiret inancıyla bağdaşmayan tutum": ["Yaptıklarının hesabını vermeyeceğini düşünmek", "Kul hakkını önemsememek", "Haksızlığı küçük görmek", "Dünyada her şeyin cezasız kalacağına inanmak"]}
NS = [("Nâs suresi Kur'an-ı Kerim'in 114. suresidir.", True, ""), ("Nâs suresi Medine'de inmiştir.", False, "Mekke'de inmiştir"), ("Nâs suresi 6 ayettir.", True, ""),
      ("Nâs suresi kötü düşüncelerden Allah'a sığınmayı öğretir.", True, ""), ("Nâs suresine göre vesveseci yalnızca cinlerden olur.", False, "cinlerden de insanlardan da olabilir")]
S2 = [("Kabir hayatına berzah da denir.", True, ""), ("Mizan, cehennem üzerine kurulu köprüdür.", False, "amellerin tartılmasıdır"), ("Ahiret inancı sorumluluk bilinci kazandırır.", True, ""),
      ("Kıyamet, bütün insanların yeniden diriltilmesidir.", False, "bu ba'stır; kıyamet dünya düzeninin sona ermesidir"), ("Zilzâl suresine göre zerre kadar iyilik de karşılıksız kalmaz.", True, ""),
      ("Haşir, insanların hesap için toplanmasıdır.", True, ""), ("Ahiret inancı umut aşılar.", True, ""), ("Sırat amellerin yazıldığı defterdir.", False, "cehennem üzerindeki köprüdür")] + NS
K2_K = L([("Ölüm ile yeniden diriliş arasındaki hayata ne ad verilir?", "Berzah (kabir hayatı)", ["Haşir", "Mizan", "Sırat"], "Kabir hayatına berzah denir.")])
K2_C = L([("“Kim zerre ağırlığınca bir hayır işlerse onu görür. Kim de zerre ağırlığınca bir kötülük işlerse onu görür.” (Zilzâl, 7-8) Bu ayetten çıkarılabilecek en kapsamlı sonuç hangisidir?", "Hiçbir iyilik ya da kötülük karşılıksız kalmayacaktır.", ["Yalnızca büyük iyilikler ödüllendirilir.", "Küçük kötülükler hesaba katılmaz.", "Ahirette sadece niyetler sorgulanır."], "Zerre kadar amel bile karşılık bulur."),
          ("Dünyada haksızlığa uğrayan ve hakkını alamayan birinin ahiret inancı sayesinde huzur bulması ahiret inancının hangi işlevini gösterir?", "Adaletin mutlaka gerçekleşeceği güvencesini vermesi", ["Dünya hayatını değersizleştirmesi", "İnsanı tembelliğe yöneltmesi", "Sorumluluğu ortadan kaldırması"], "Ahiret inancı cezasız kalan haksızlıkların karşılık bulacağı güvencesini verir.")])
K[2] = {
 'kolay': uret(K2_K + [tn(AT, "“{t}” hangi kavramla ifade edilir?", 'at', bol=(0, 5)), gs(AE, "“{x}” hangisine örnektir?", ekstra=["ibadet çeşidi", "peygamber özelliği"]), dogru_s(S2, DS("Ahiret inancı"))], 15, tavan=5),
 'zor': uret([sira_s(AH, "Ahiret hayatının aşamaları"), kv(AT, "“{k}” kavramının anlamı nedir?", 'atk'), gh(AE, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S2, YS("Ahiret inancı"), yanlis=True), oncul_s(S2, 3)], 15, tavan=3),
 'cokzor': uret(K2_C + [sira_s(AH, "Ahiret hayatının aşamaları"), oncul_s(S2, 4), gh(AE, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='aed'), tn(AT, "“{t}” Bu açıklama hangi kavrama aittir?", 'atc', bol=(5, None))], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret([tn(MG, "Görev: “{t}”<br>Bu görev hangi meleğindir?", 'mgU'), tn(AT, "Tanım: “{t}”<br>Bu tanım hangi kavrama aittir?", 'atU'), gs(GG, "“{x}” hangi gruptadır?", 'ggU', ekstra=["sembolik varlık", "hayalî varlık"]), gs(AE, "“{x}” hangisidir?", 'aeU', ekstra=["ibadet çeşidi", "peygamber özelliği"]), dogru_s(SU, DS("Melek ve ahiret inancı"))], 20, tavan=4),
 'zor': uret([sira_s(AH, "Ahiret hayatının aşamaları", 'sqU'), kv(MG, "“{k}” neyle görevlidir?", 'mgkU'), kv(AT, "“{k}” ne demektir?", 'atkU'), gs(VR, "“{x}” hangi varlığın özelliğidir?", 'vrU', ekstra=['peygamber']), gh(AE, "Hangisi “{g}” örneğidir?", ad='aeUg'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([sira_s(AH, "Ahiret hayatının aşamaları", 'sqU'), oncul_s(SU, 4, "Melek ve ahiret inancıyla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Melek ve ahiret inancı"), yanlis=True), gh(VR, "Hangisi “{g}” için söylenemez?", degil=True, ad='vrUd'), gh(AE, "Hangisi “{g}” değildir?", degil=True, ad='aeUd'), gh(GG, "Hangisi “{g}” değildir?", degil=True, ad='ggUd')], 20, tavan=4),
}
