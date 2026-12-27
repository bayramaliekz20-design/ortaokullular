# 7. sınıf Sosyal Bilgiler · 1. ünite: Birlikte Yaşamak
# K1 Etkili iletişim ve fırsat eşitliği · K2 Millî meseleler karşısında birlik
K = {}

# ---------------- K1 İletişim ----------------
OG = [("Gönderici (kaynak)", "Mesajı oluşturup ileten kişi"), ("Alıcı", "Mesajı alan ve yorumlayan kişi"), ("Mesaj (ileti)", "Aktarılmak istenen duygu, düşünce ya da bilgi"),
      ("Kanal (araç)", "Mesajın iletildiği yol ya da araç (ses, yazı, telefon gibi)"), ("Geri bildirim", "Alıcının mesaja verdiği tepki ya da cevap")]
IL = {"etkili iletişimi kolaylaştıran davranış": ["Karşısındakini sözünü kesmeden dinlemek", "Empati kurmak", "Ben dili kullanmak", "Göz teması kurmak", "Açık ve anlaşılır konuşmak", "Nazik ve saygılı olmak", "Beden dilini olumlu kullanmak"],
      "etkili iletişimi engelleyen davranış": ["Sözünü kesmek", "Suçlamak ve yargılamak", "Alay etmek", "Emir vermek", "Sen dili kullanmak", "Ön yargılı davranmak", "Konuşurken telefonla ilgilenmek"]}
BD = {"ben dili": ["“Sınıfta gürültü olunca dersi duyamıyorum ve üzülüyorum.”", "“Geç kaldığında endişeleniyorum.”", "“Eşyalarım izinsiz alınınca kendimi rahatsız hissediyorum.”", "“Sözüm kesilince düşüncemi anlatamıyorum.”", "“Bu konuda yardımına ihtiyacım var.”"],
      "sen dili": ["“Sen hep geç kalıyorsun!”", "“Sen çok bencilsin!”", "“Hiç beni dinlemiyorsun!”", "“Yine her şeyi sen bozdun!”", "“Senin yüzünden kaybettik!”"]}
FE = {"erişilebilirlik düzenlemesi": ["Binalara rampa yapılması", "Hissedilebilir (sarı) yürüme yolları", "Sesli trafik ışıkları", "Asansörlerde Braille alfabeli düğmeler", "Toplu taşımada engelli rampası", "Televizyon yayınlarında işaret dili tercümanı", "Engelli otoparkı"],
      "fırsat eşitliğini zedeleyen durum": ["Binada yalnızca merdiven bulunması", "Kaldırımların araçlarla işgal edilmesi", "Engelli park yerine park etmek", "İnternet sitelerinin sesli okuma desteğinin olmaması", "Hissedilebilir yolun üzerine eşya koymak"]}
S1 = [("Geri bildirim, iletişimin vazgeçilmez ögesidir.", True, ""), ("“Sen hep geç kalıyorsun!” cümlesi ben diline örnektir.", False, "sen diline örnektir"), ("Empati, kendini karşındakinin yerine koyabilmektir.", True, ""),
      ("Etkili dinleme, karşıdakinin sözünü kesmeden dinlemektir.", True, ""), ("Fırsat eşitliği yalnızca eğitim alanını kapsar.", False, "eğitim, sağlık, ulaşım, iş gibi tüm alanları kapsar"),
      ("Rampa ve asansörler erişilebilirliği artırır.", True, ""), ("Beden dili iletişimde önemli değildir.", False, "sözsüz iletişimin önemli parçasıdır"), ("Ön yargı iletişimi olumsuz etkiler.", True, ""),
      ("Engelli park yerine park etmek fırsat eşitliğini zedeler.", True, ""), ("Etkili iletişimde yalnızca konuşan kişi önemlidir.", False, "alıcı ve geri bildirim de önemlidir"), ("Özel gereksinimli bireylerin de eğitim hakkı vardır.", True, "")]
K1_K = L([("Duygu, düşünce ve bilgilerin kaynaktan alıcıya aktarılmasına ne ad verilir?", "İletişim", ["Empati", "Dezenformasyon", "Erişilebilirlik"], "İletişimin ögeleri: gönderici, alıcı, mesaj, kanal, geri bildirim.")])
K1_Z = L([("Kendini karşısındakinin yerine koyarak olaylara onun bakış açısıyla bakabilmeye ne ad verilir?", "Empati", ["Sempati", "Ön yargı", "Ben dili"], "Empati, anlayışlı iletişimin temelidir.")])
K1_C = L([("Bir öğrenci arkadaşına “Sen hep eşyalarımı alıyorsun!” demek yerine ben dili kullanmak istiyor. En uygun cümle hangisidir?", "“Eşyalarım haberim olmadan alınınca kendimi rahatsız hissediyorum.”", ["“Bir daha eşyalarımı alırsan görürsün!”", "“Sen zaten hep böylesin.”", "“Senin yüzünden kalemim kayboldu.”"], "Ben dili, suçlamadan kişinin kendi duygusunu anlatmasıdır."),
          ("Görme engelli bir öğrencinin okula bağımsız ulaşabilmesi için hangi düzenleme en doğrudan katkı sağlar?", "Hissedilebilir yürüme yolları ve sesli trafik ışıkları", ["Merdivenlerin genişletilmesi", "Okul bahçesine bank konulması", "Renkli tabelalar asılması"], "Erişilebilirlik bireyin ihtiyacına göre tasarlanmalıdır.")])
K[1] = {
 'kolay': uret(K1_K + [tn(OG, "“{t}” iletişimin hangi ögesidir?", 'og'), gs(IL, "“{x}” davranışı için hangisi doğrudur?", ekstra=["iletişimle ilgisi yoktur", "yalnızca yazılı iletişimde geçerlidir"]), gs(BD, "{x} cümlesi hangi dil örneğidir?", 'bd', ekstra=["emir dili", "resmî dil"]), dogru_s(S1, DS("İletişim ve fırsat eşitliği"))], 15, tavan=4),
 'zor': uret(K1_Z + [kv(OG, "İletişimde “{k}” ögesi için hangisi doğrudur?", 'ogk'), gh(IL, "Aşağıdakilerden hangisi “{g}” örneğidir?"), gs(FE, "“{x}” hangisine örnektir?", 'fe', ekstra=["küreselleşme", "dezenformasyon"]), gh(BD, "Aşağıdaki cümlelerden hangisi “{g}” örneğidir?", ad='bdg'), dogru_s(S1, YS("İletişim ve fırsat eşitliği"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), gh(FE, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='fed'), gh(IL, "Aşağıdakilerden hangisi “{g}” sayılmaz?", degil=True, ad='ild'), gh(BD, "Aşağıdakilerden hangisi “{g}” örneği değildir?", degil=True, ad='bdd')], 15, tavan=4),
}

# ---------------- K2 Millî birlik ----------------
MO = [("Çanakkale Savaşı", "Her yaştan ve her yöreden gencin cepheye koştuğu, “Çanakkale geçilmez” denilen savaş (1915)"), ("Millî Mücadele", "İşgallere karşı milletin topyekûn direndiği bağımsızlık savaşı (1919–1922)"),
      ("Tekâlif-i Milliye", "Sakarya Savaşı öncesi halkın ordunun ihtiyaçları için elindeki imkânları paylaştığı emirler"), ("15 Temmuz", "Darbe girişiminin halkın birlik içinde direnişiyle engellendiği gün (2016)"),
      ("Kuvâ-yi Milliye", "İşgallere karşı halkın kendiliğinden kurduğu millî direniş birlikleri"), ("Kara Fatma", "Millî Mücadele'de cephede savaşan kadın kahraman"),
      ("Şerife Bacı", "Kağnısıyla cepheye cephane taşırken şehit düşen kadın kahraman"), ("Dezenformasyon", "Kasıtlı olarak yayılan yanlış ya da yanıltıcı bilgi")]
MM = {"millî mesele": ["Terörle mücadele", "Kıbrıs Türklerinin hakları", "Dış Türklerin sorunları", "Toprak bütünlüğünün korunması", "Büyük doğal afetler", "Su ve enerji güvenliği"],
      "bireysel ya da yerel konu": ["Bir öğrencinin ödevini unutması", "Mahalle parkındaki bankın kırılması", "Bir ailenin taşınması", "Sınıf başkanı seçimi", "Okul kantinindeki fiyatlar"]}
DV = {"millî birliği güçlendiren davranış": ["Haberleri güvenilir kaynaklardan doğrulamak", "Afetlerde yardım kampanyalarına katılmak", "Farklılıklara saygı göstermek", "Bayrak ve İstiklal Marşı'na saygı göstermek", "Kan bağışı yapmak", "Ortak değerleri sahiplenmek"],
      "millî birliğe zarar veren davranış": ["Doğrulanmamış haberleri paylaşmak", "Ayrımcılık yapmak", "Nefret söylemi yaymak", "Kışkırtıcı paylaşımlar yapmak", "Ortak değerleri küçümsemek"]}
OL = [(1915, "Çanakkale Savaşı"), (1919, "Mustafa Kemal'in Samsun'a çıkması"), (1920, "TBMM'nin açılması"), (1921, "Sakarya Meydan Muharebesi"), (1922, "Büyük Taarruz"), (1923, "Cumhuriyetin ilanı"), (1974, "Kıbrıs Barış Harekâtı"), (2016, "15 Temmuz darbe girişiminin engellenmesi")]
S2 = [("Doğrulanmamış haberleri paylaşmak millî birliğe zarar verebilir.", True, ""), ("Millî meseleler yalnızca devlet yöneticilerini ilgilendirir.", False, "tüm milleti ilgilendirir"),
      ("Kara Fatma ve Şerife Bacı Millî Mücadele'nin kadın kahramanlarıdır.", True, ""), ("Tekâlif-i Milliye emirleri Sakarya Savaşı öncesinde yayımlanmıştır.", True, ""),
      ("15 Temmuz 2016 darbe girişimi halkın direnişiyle engellenmiştir.", True, ""), ("Afetlerde dayanışma millî birliği zayıflatır.", False, "güçlendirir"), ("Çanakkale Savaşı 1915'te yapılmıştır.", True, ""),
      ("Farklı görüşlere saygı millî birliği zedeler.", False, "birlikte yaşamayı güçlendirir"), ("Dezenformasyon, kasıtlı olarak yayılan yanlış bilgidir.", True, ""), ("Kuvâ-yi Milliye düzenli ordu birlikleridir.", False, "halkın kurduğu düzensiz birliklerdir")]
K2_K = L([("Kasıtlı olarak yayılan yanlış ya da yanıltıcı bilgiye ne ad verilir?", "Dezenformasyon", ["Geri bildirim", "Empati", "Erişilebilirlik"], "Doğrulanmamış haber paylaşılmamalıdır.")])
K2_C = L([("Büyük bir depremden sonra sosyal medyada “Barajlar patladı!” şeklinde doğrulanmamış bir mesaj yayılıyor. Bilinçli bir vatandaşın yapması gereken nedir?", "Resmî kurumların (AFAD, valilik) açıklamalarını kontrol etmek ve mesajı paylaşmamak", ["Mesajı hemen herkese iletmek", "Mesajın altına yorum yazarak yaymak", "Panikle bölgeyi terk etmek"], "Dezenformasyon paniğe yol açar; doğru bilgi resmî kaynaklardan alınır."),
          ("Sakarya Savaşı öncesinde Tekâlif-i Milliye emirleriyle halkın elindeki imkânları orduyla paylaşması neyi gösterir?", "Millî mücadelenin topyekûn bir halk mücadelesi olduğunu", ["Ordunun halka ihtiyacı olmadığını", "Savaşın yalnızca askerlerle kazanıldığını", "Halkın savaşa ilgisiz kaldığını"], "Cephe ve cephe gerisi birlik içinde çalışmıştır.")])
K[2] = {
 'kolay': uret(K2_K + [tn(MO, "“{t}” ifadesi neyi anlatır?", 'mo', bol=(0, 5)), gs(MM, "“{x}” nasıl bir konudur?", ekstra=["ekonomik terim", "coğrafi kavram"]), gs(DV, "“{x}” davranışı için hangisi doğrudur?", 'dv', ekstra=["yalnızca yöneticileri ilgilendirir", "millî birlikle ilgisi yoktur"]), dogru_s(S2, DS("Millî birlik"))], 15, tavan=4),
 'zor': uret([kv(MO, "“{k}” için doğru açıklama hangisidir?", 'mok'), gh(MM, "Aşağıdakilerden hangisi bir “{g}” örneğidir?"), gh(DV, "Aşağıdakilerden hangisi “{g}” örneğidir?", ad='dvg'), kron_s(OL), dogru_s(S2, YS("Millî birlik"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), kron_s(OL, 'kr2'), gh(DV, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='dvd'), tn(MO, "“{t}” Bu açıklama hangisine aittir?", 'moc', bol=(5, None)), gh(MM, "Aşağıdakilerden hangisi “{g}” sayılmaz?", degil=True, ad='mmd')], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([tn(OG, "“{t}” hangi iletişim ögesidir?", 'ogU'), gs(BD, "{x} hangi dil örneğidir?", 'bdU', ekstra=["emir dili", "resmî dil"]), gs(FE, "“{x}” hangisine örnektir?", 'feU', ekstra=["küreselleşme", "dezenformasyon"]), tn(MO, "“{t}” neyi anlatır?", 'moU'), gs(MM, "“{x}” nasıl bir konudur?", 'mmU', ekstra=["ekonomik terim", "coğrafi kavram"]), dogru_s(SU, DS("Birlikte yaşamak"))], 20, tavan=4),
 'zor': uret([kv(OG, "“{k}” nedir?", 'ogkU'), kv(MO, "“{k}” nedir?", 'mokU'), gh(IL, "Hangisi “{g}” örneğidir?", ad='ilU'), gh(DV, "Hangisi “{g}” örneğidir?", ad='dvU'), kron_s(OL, 'krU'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "Birlikte yaşamakla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Birlikte yaşamak"), yanlis=True), kron_s(OL, 'krU2'), gh(FE, "Hangisi “{g}” değildir?", degil=True, ad='feUd'), gh(BD, "Hangisi “{g}” örneği değildir?", degil=True, ad='bdUd'), gh(DV, "Hangisi “{g}” sayılmaz?", degil=True, ad='dvUd'), gh(IL, "Hangisi “{g}” değildir?", degil=True, ad='ilUd')], 20, tavan=4),
}
