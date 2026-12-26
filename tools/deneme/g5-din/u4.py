# 5. sınıf Din Kültürü · 4. ünite: Peygamber Kıssaları
K = {}

# ---------------- K1 Peygamberler ----------------
OZ = [("Sıdk", "Doğru sözlü olmak"), ("Emanet", "Güvenilir olmak"), ("Fetanet", "Akıllı ve zeki olmak"), ("İsmet", "Günahtan korunmuş olmak"), ("Tebliğ", "Allah'ın mesajını eksiksiz iletmek")]
DAV = [("Peygamberimizin hiç yalan söylememesi", "Sıdk"), ("Mekkelilerin değerli eşyalarını Peygamberimize emanet etmesi", "Emanet"), ("Peygamberlerin karşılaştıkları sorunlara akıllıca çözümler bulması", "Fetanet"),
       ("Peygamberlerin büyük günahlardan uzak tutulması", "İsmet"), ("Peygamberlerin vahyi hiçbir şey eklemeden ve eksiltmeden insanlara bildirmesi", "Tebliğ"), ("Peygamberimizin gençliğinde “Muhammedü'l-Emin” diye anılması", "Emanet"),
       ("Peygamberimizin Kâbe hakemliğinde Hacerü'l-Esved'i bir örtü üzerinde herkese taşıtması", "Fetanet")]
def dav_s(R):
    t, d = R.choice(DAV)
    return q(f"“{t}” peygamberlerin hangi özelliğiyle ilgilidir?", d, sec(R, d, [x for x, _ in OZ if x != d]), f"{d}: {dict(OZ)[d].lower()}.")
ULUL = {"Ülülazm peygamberlerden biri": ["Hz. Nuh", "Hz. İbrahim", "Hz. Musa", "Hz. İsa", "Hz. Muhammed"], "Ülülazm peygamberlerden olmayan bir peygamber": ["Hz. Yunus", "Hz. Âdem", "Hz. Yusuf", "Hz. Süleyman", "Hz. Davud", "Hz. Eyyub"]}
F1 = [("Peygamber", "Allah'ın mesajını insanlara ileten seçilmiş kişi"), ("Tebliğ", "Allah'ın mesajını insanlara iletmek"), ("Ülülazm", "Zorluklar karşısında büyük sabır gösteren beş peygamber"),
      ("Davet", "İnsanları Allah'a kulluğa ve güzel ahlaka çağırmak"), ("Vahiy", "Allah'ın peygamberine mesajını bildirmesi"), ("Mucize", "Peygamberlerin elinde Allah'ın izniyle gerçekleşen olağanüstü olay")]
S1 = [("Kur'an'da adı geçen peygamber sayısı 25'tir.", True, ""), ("Kur'an'da adı geçen ilk peygamber Hz. Nuh'tur.", False, "ilk peygamber Hz. Âdem'dir"), ("Son peygamber Hz. Muhammed'dir.", True, ""),
      ("Hz. Yunus ülülazm peygamberlerdendir.", False, "Hz. Yunus ülülazm peygamberlerden değildir"), ("Hz. Musa ülülazm peygamberlerdendir.", True, ""), ("Fetanet peygamberlerin güvenilir olmasıdır.", False, "fetanet akıllılıktır; güvenilirlik emanettir"),
      ("Peygamberler yaşayışlarıyla insanlara örnek olmuştur.", True, ""), ("İsmet peygamberlerin günahtan korunmuş olmasıdır.", True, ""), ("Peygamberler insanları güzel ahlaka çağırmıştır.", True, ""),
      ("Ülülazm peygamberlerin sayısı yedidir.", False, "beştir")]
K1_K = L([
 ("Kur'an'da adı geçen peygamber sayısı kaçtır?", "25", ["5", "40", "114"], "Kur'an'da 25 peygamberin adı geçer."),
 ("Peygamberler insanlara neyi iletir?", "Allah'ın mesajını", ["Kendi düşüncelerini", "Kralların emirlerini", "Masalları"], "Peygamber Allah'ın elçisidir."),
 ("Peygamberlerin sonuncusu olan Hz. Muhammed'e (sav) indirilen kitap hangisidir?", "Kur'an-ı Kerim", ["Tevrat", "Zebur", "İncil"], "Kur'an son peygambere indirilmiştir."),
 ("Peygamberlerin elinde Allah'ın izniyle gerçekleşen olağanüstü olaylara ne denir?", "Mucize", ["Kıssa", "Tebliğ", "Davet"], "Mucize."),
 ("Peygamberimizin gençliğinde aldığı “el-Emin” lakabı ne anlama gelir?", "Güvenilir kişi", ["Cesur kişi", "Zengin kişi", "Güçlü kişi"], "Emin: güvenilir."),
])
K1_Z = L([
 ("Ülülazm peygamberlerin ortak özelliği nedir?", "Zorluklar karşısında büyük sabır ve kararlılık göstermeleri", ["Hepsinin aynı dönemde yaşaması", "Hiç zorlukla karşılaşmamaları", "Hepsinin kral olması"], "Ülülazm: azim ve sabır sahibi."),
 ("Peygamberlerin insanlar arasından seçilmesinin önemli bir nedeni ne olabilir?", "İnsanlara yaşayışlarıyla örnek olabilmeleri", ["İnsanlardan uzak durmaları", "Melek gibi yaşamaları", "Hiç konuşmamaları"], "Peygamberler insanların içinden örnek önderlerdir."),
 ("Peygamberler arasında ilk ve son sırasıyla hangi seçenekte doğru verilmiştir?", "Hz. Âdem – Hz. Muhammed", ["Hz. Nuh – Hz. İsa", "Hz. İbrahim – Hz. Musa", "Hz. Âdem – Hz. İsa"], "İlk Hz. Âdem, son Hz. Muhammed."),
])
K1_C = L([
 ("Bir peygamberin insanlara Allah'ın mesajını eksik iletmesi düşünülemez. Bu durum hangi iki özellikle açıklanır?", "Tebliğ ve ismet", ["Fetanet ve sıdk", "Emanet ve fetanet", "Sıdk ve emanet"], "Eksiksiz iletmek tebliğ, hatadan korunmak ismettir."),
 ("Mekkeliler Peygamberimize düşman olmalarına rağmen değerli eşyalarını ona emanet etmeye devam etmişlerdir. Bu durum neyi gösterir?", "Peygamberimizin herkesçe bilinen güvenilirliğini", ["Mekkelilerin onu sevdiğini", "Mekke'de banka olmadığını", "Eşyaların değersiz olduğunu"], "Emanet sıfatı düşmanlarınca bile kabul edilmiştir."),
 ("Bir öğrenci “Peygamberler de bizim gibi yemek yer, çarşıya çıkar.” diyor. Bu bilgi neyi vurgular?", "Peygamberlerin insan olduğunu ve bu yüzden örnek alınabileceklerini", ["Peygamberlerin melek olduğunu", "Peygamberlerin örnek alınamayacağını", "Peygamberlerin ölümsüz olduğunu"], "Peygamberler insandır."),
])
K[1] = {
 'kolay': uret(K1_K + [tanim_s(OZ, ["Peygamberlerin “{t}” özelliğine ne denir?"]), grup_hangi_s(ULUL, ["Aşağıdakilerden hangisi {g} olarak bilinir?"]), tanim_s(F1, bol=(0, 3)), dogru_s(S1, DS("Peygamberler"))], 15, tavan=3),
 'zor': uret(K1_Z + [dav_s, kavram_s(OZ, ["Peygamberlerin “{k}” özelliği ne demektir?"]), kavram_s(F1, bol=(3, None)), dogru_s(S1, YS("Peygamberler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [dav_s, grup_hangi_s(ULUL, ["Aşağıdakilerden hangisi {g} olarak bilinmez?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Peygamber kıssaları ve Kureyş suresi ----------------
KIS = [("Hz. Nuh", "Tufandan önce gemi yapması", "Sabır ve kararlılık"), ("Hz. İbrahim", "Putlara tapılmasına karşı çıkması", "Tek Allah'a inanmak ve cesaret"),
       ("Hz. Yunus", "Balığın karnında Allah'a dua etmesi", "Hatayı kabul edip tövbe etmek ve ümit"), ("Hz. Musa", "Firavunun zulmüne karşı durması", "Haksızlığa karşı cesaret"),
       ("Hz. Yusuf", "Kardeşlerini affetmesi", "Affedicilik")]
def olay_s(R):
    p, o, d = R.choice(KIS)
    return q(f"“{o}” hangi peygamberin kıssasında anlatılır?", p, sec(R, p, [x for x, _, _ in KIS if x != p] + ["Hz. Âdem"]), f"{o} → {p}.")
def ogut_s(R):
    p, o, d = R.choice(KIS)
    return q(f"{p} kıssasındaki “{o.lower()}” olayı bize en çok hangi değeri öğretir?", d, sec(R, d, [z for _, _, z in KIS if z != d]), f"{p}: {o} → {d}.")
def deger_s(R):
    p, o, d = R.choice(KIS)
    return q(f"“{d}” değerini en iyi öğreten kıssa hangi peygambere aittir?", p, sec(R, p, [x for x, _, _ in KIS if x != p]), f"{p}: {o.lower()} → {d.lower()}.")
KUR = [("Kureyş suresinin Kur'an'daki sırası", "106"), ("Kureyş suresinin ayet sayısı", "4"), ("Kureyş suresinin indiği şehir", "Mekke"), ("Kureyş suresinde sözü edilen “ev”", "Kâbe"),
       ("Kureyş suresinde sözü edilen yolculuklar", "Kış ve yaz yolculukları")]
S2 = [("Kıssalar ibret ve öğüt vermek için anlatılır.", True, ""), ("Balığın karnında dua eden peygamber Hz. Nuh'tur.", False, "Hz. Yunus'tur"), ("Kureyş suresi 4 ayettir.", True, ""),
      ("Kureyş suresinde sözü edilen ev Kâbe'dir.", True, ""), ("Hz. Yusuf kardeşlerini affetmiştir.", True, ""), ("Hz. Musa Firavunun zulmüne boyun eğmiştir.", False, "zulme karşı durmuştur"),
      ("Kureyş suresi Medine'de inmiştir.", False, "Mekke'de inmiştir"), ("Hz. İbrahim putlara tapılmasına karşı çıkmıştır.", True, ""), ("Kureyş suresi Kureyşlilere verilen nimetleri hatırlatır.", True, ""),
      ("Hz. Nuh tufandan önce gemi yapmıştır.", True, "")]
K2_K = L([
 ("Kur'an'da anlatılan peygamber hikâyelerine ne ad verilir?", "Kıssa", ["Ayet", "Hadis", "Cüz"], "Peygamber hikâyelerine kıssa denir."),
 ("Kureyş suresinde hangi kabileden söz edilir?", "Kureyş", ["Evs", "Hazrec", "Benî Kurayza"], "Sure adını Kureyş kabilesinden alır."),
 ("Kâbe'den “bu ev” diye söz eden sure hangisidir?", "Kureyş", ["Kevser", "İhlas", "Fâtiha"], "Kureyş suresi: “Bu evin Rabbine kulluk etsinler.”"),
 ("Haksızlığa karşı cesaret değerini öğreten kıssa hangi peygambere aittir?", "Hz. Musa", ["Hz. Yusuf", "Hz. Yunus", "Hz. Nuh"], "Hz. Musa Firavunun zulmüne karşı durdu."),
 ("Hz. Yusuf'un kardeşlerine davranışı hangi değere örnektir?", "Affedicilik", ["Kıskançlık", "Öfke", "İntikam"], "Hz. Yusuf kardeşlerini affetmiştir."),
])
K2_Z = L([
 ("Kureyş suresinde Kureyşlilerden nimetlere karşılık olarak ne istenir?", "Kâbe'nin Rabbine kulluk etmeleri", ["Ticareti bırakmaları", "Mekke'den göç etmeleri", "Yolculuk yapmamaları"], "“Bu evin Rabbine kulluk etsinler.”"),
 ("Kureyş suresinde Kureyşlilere verilen nimetler hangi seçenekte doğru verilmiştir?", "Açlıktan doyurulma ve korkudan emin kılınma", ["Zenginlik ve krallık", "Savaş zaferleri", "Uzun ömür ve sağlık"], "Sure açlık ve korkudan kurtuluşu hatırlatır."),
 ("Kureyş suresinde nimetlerin hatırlatılmasının asıl amacı nedir?", "Nimet verenin Allah olduğunu bilip O'na kulluk etmek", ["Ticareti artırmak", "Yolculukları yasaklamak", "Kabileleri yarıştırmak"], "Nimet şükür ve kulluk ister."),
 ("Hz. Yunus kıssası hata yapan bir insana ne öğütler?", "Hatasını kabul edip tövbe etmesini ve ümidini kaybetmemesini", ["Hatasını gizlemesini", "Umutsuzluğa düşmesini", "Başkalarını suçlamasını"], "Hz. Yunus dua ederek tövbe etmiştir."),
])
K2_C = L([
 ("Bir öğrenci arkadaşlarının alay etmesine rağmen doğru bildiği bir işi sabırla sürdürüyor. Bu öğrencinin davranışı hangi peygamberin kıssasıyla benzerlik gösterir?", "Hz. Nuh", ["Hz. Yusuf", "Hz. Yunus", "Hz. Süleyman"], "Hz. Nuh alaylara rağmen gemiyi yapmayı sürdürdü."),
 ("Kardeşi tarafından haksızlığa uğrayan bir öğrenci, kardeşi özür dileyince onu affediyor. Bu davranış hangi peygamberin kıssasındaki öğütle örtüşür?", "Hz. Yusuf", ["Hz. Musa", "Hz. Nuh", "Hz. İbrahim"], "Hz. Yusuf kardeşlerini affetmiştir."),
 ("Kureyş suresi ile Kevser suresinin ortak mesajı hangisidir?", "Verilen nimetlere ibadetle karşılık vermek", ["Ticareti yasaklamak", "Yolculuğu yasaklamak", "Kurban kesmeyi yasaklamak"], "İki sure de nimete karşı kulluğu öğütler."),
])
K[2] = {
 'kolay': uret(K2_K + [olay_s, kavram_s(KUR, ["{k} hangisidir?"], bol=(0, 3)), dogru_s(S2, DS("Peygamber kıssaları"))], 15, tavan=3),
 'zor': uret(K2_Z + [olay_s, ogut_s, deger_s, kavram_s(KUR, ["{k} nedir?"], bol=(3, None)), dogru_s(S2, YS("Kıssalar ve Kureyş suresi"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + L([
   ("Bir öğrenci herkes yanlış bir şeyi doğru sanırken tek başına doğruyu savunuyor. Bu tutum hangi peygamberin kıssasıyla örtüşür?", "Hz. İbrahim", ["Hz. Yusuf", "Hz. Yunus", "Hz. Âdem"], "Hz. İbrahim kavmine karşı tek başına tevhidi savundu."),
   ("Hz. Nuh ve Hz. Musa kıssalarının ortak mesajı hangisidir?", "Zorluklar karşısında sabır ve kararlılıkla doğruyu savunmak", ["Güçlüye boyun eğmek", "Affetmeyi öğrenmek", "Ticarette dürüstlük"], "İkisi de ülülazmdır; sabır ve kararlılık öne çıkar."),
   ("Kureyş suresi ile ilgili hangisi söylenemez?", "Kureyşlilerin ticaret yapmasını yasaklar.", ["Kâbe'nin Rabbine kulluğu emreder.", "Kış ve yaz yolculuklarını hatırlatır.", "Açlık ve korkudan kurtuluşu anar."], "Sure ticareti yasaklamaz; nimet olarak anar."),
   ("Peygamber kıssalarında olayların ayrıntılı tarihleri yerine öğütlerin öne çıkması neyi gösterir?", "Kıssaların asıl amacının ibret vermek olduğunu", ["Tarihlerin unutulduğunu", "Kıssaların masal olduğunu", "Olayların önemsiz olduğunu"], "Kıssalar tarih değil, ibret içindir."),
 ]) + [ogut_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2 + [("Hz. Âdem ilk insan ve ilk peygamberdir.", True, ""), ("Sıdk peygamberlerin doğru sözlü olmasıdır.", True, ""), ("Kureyş suresi 106. suredir.", True, ""),
                ("Hz. Yusuf ülülazm peygamberlerdendir.", False, "Hz. Yusuf ülülazm peygamberlerden değildir"), ("Peygamberler kendi düşüncelerini vahiy diye bildirmiştir.", False, "Allah'ın mesajını eksiksiz bildirmiştir")]
U = {
 'kolay': uret(L([
   ("İlk insan ve ilk peygamber kimdir?", "Hz. Âdem", ["Hz. Nuh", "Hz. İbrahim", "Hz. Musa"], "Hz. Âdem ilk insan ve ilk peygamberdir."),
   ("Peygamberlerin doğru sözlü olması hangi özelliktir?", "Sıdk", ["Emanet", "Fetanet", "İsmet"], "Sıdk: doğruluk."),
   ("Firavunun zulmüne karşı duran peygamber kimdir?", "Hz. Musa", ["Hz. Yunus", "Hz. Yusuf", "Hz. Nuh"], "Hz. Musa Firavuna karşı çıkmıştır."),
   ("Kureyş suresi kaçıncı suredir?", "106", ["108", "112", "114"], "Kureyş 106. suredir."),
   ("Peygamber kıssaları en çok ne amaçla anlatılır?", "İbret ve öğüt vermek", ["Eğlendirmek", "Tarih ezberletmek", "Korkutmak"], "Kıssalar ibret içindir."),
   ("Ülülazm peygamberlerin sayısı kaçtır?", "5", ["3", "7", "25"], "Beş ülülazm peygamber vardır."),
   ("Hangisi ülülazm peygamberlerdendir?", "Hz. İbrahim", ["Hz. Yunus", "Hz. Yusuf", "Hz. Âdem"], "Nuh, İbrahim, Musa, İsa, Muhammed."),
   ("Kureyş suresi hangi şehirde inmiştir?", "Mekke", ["Medine", "Kudüs", "Taif"], "Kureyş Mekki bir suredir."),
   ("Hz. Nuh'un gemiyi yapmasının nedeni neydi?", "Gelecek tufandan inananları kurtarmak", ["Ticaret yapmak", "Balık tutmak", "Yolculuğa çıkmak"], "Tufan öncesi gemi yapıldı."),
   ("“Fetanet” sıfatı peygamberlerin hangi özelliğini anlatır?", "Akıllı ve zeki olmalarını", ["Güvenilir olmalarını", "Doğru sözlü olmalarını", "Günahtan korunmalarını"], "Fetanet: akıllılık."),
   ("Kavmini putlara tapmaktan vazgeçirmeye çalışan peygamber kimdir?", "Hz. İbrahim", ["Hz. Yunus", "Hz. Yusuf", "Hz. Nuh"], "Hz. İbrahim putlara karşı çıktı."),
   ("Peygamberimizin “Muhammedü'l-Emin” diye anılması hangi özelliğiyle ilgilidir?", "Emanet", ["Fetanet", "İsmet", "Tebliğ"], "Emin: güvenilir."),
   ("Hz. Yunus nerede Allah'a dua etmiştir?", "Balığın karnında", ["Mağarada", "Gemide", "Sarayda"], "Hz. Yunus balığın karnında dua etti."),
 ]) + [olay_s, dav_s, dogru_s(SU, DS("Peygamberler ve kıssalar"))], 20, tavan=3),
 'zor': uret(L([
   ("Hz. Nuh, Hz. İbrahim, Hz. Musa, Hz. İsa ve Hz. Muhammed'e ortak olarak ne ad verilir?", "Ülülazm peygamberler", ["Vahiy kâtipleri", "Sahabiler", "Hafızlar"], "Bu beş peygamber ülülazmdır."),
   ("Kureyş suresinde “kış ve yaz yolculukları” ifadesiyle neye işaret edilir?", "Kureyşlilerin ticaret kervanlarına", ["Hac yolculuğuna", "Savaşlara", "Göçe"], "Kureyş kışın Yemen'e, yazın Şam'a ticaret kervanı gönderirdi."),
   ("Peygamberlerin tebliğ görevi neyi gerektirir?", "Allah'tan gelen mesajı hiçbir şey eklemeden ve eksiltmeden iletmeyi", ["Mesajı değiştirerek iletmeyi", "Mesajı gizlemeyi", "Yalnızca bazı insanlara iletmeyi"], "Tebliğ eksiksiz iletmektir."),
   ("Hz. Musa kıssasından günümüz için çıkarılabilecek ders hangisidir?", "Haksızlık karşısında susmamak", ["Güçlüye boyun eğmek", "Zulme ortak olmak", "Sessiz kalmak"], "Hz. Musa zulme karşı durdu."),
   ("Hz. İbrahim kıssasında öne çıkan iki değer hangisidir?", "Tevhit inancı ve cesaret", ["Ticaret ve zenginlik", "Affedicilik ve iffet", "Tövbe ve ümit"], "Putlara karşı tek Allah inancı."),
   ("Kureyş suresi Kureyşlilere hangi nimetlerin Allah'tan geldiğini hatırlatır?", "Güven ve bolluk içinde yaşamalarının", ["Krallıklarının", "Savaş zaferlerinin", "Uzun ömürlerinin"], "Açlıktan doyurulma, korkudan emin kılınma."),
   ("Peygamberlerin ismet sıfatına sahip olması neden önemlidir?", "İnsanlara her davranışlarıyla güvenle örnek olabilmeleri için", ["Daha zengin olmaları için", "Hiç çalışmamaları için", "İnsanlardan uzak durmaları için"], "Günahtan korunmuşluk örnekliği sağlar."),
   ("Hz. Yusuf'un kuyuya atılmasına rağmen kardeşlerini affetmesi bize ne öğretir?", "Kin tutmamayı ve affedici olmayı", ["İntikam almayı", "Küs kalmayı", "Kardeşlerden uzaklaşmayı"], "Affetmek büyüklüktür."),
   ("“Davet” kavramı peygamberlerin hangi görevini anlatır?", "İnsanları Allah'a kulluğa ve güzel ahlaka çağırmayı", ["Savaş ilan etmeyi", "Ticaret yapmayı", "Kitap satmayı"], "Davet: çağrı."),
   ("Hz. Yunus kıssası ile Hz. Nuh kıssası sırasıyla hangi değerleri öne çıkarır?", "Tövbe ve ümit – sabır ve kararlılık", ["Cesaret – affedicilik", "Affedicilik – tövbe", "Sabır – cesaret"], "Yunus tövbe, Nuh sabır."),
 ("Peygamberlerin mucize göstermesinin amacı ne olabilir?", "İnsanların onların Allah'ın elçisi olduğuna inanmasına yardımcı olmak", ["İnsanları eğlendirmek", "Zengin olmak", "Kral olmak"], "Mucize peygamberliğin delilidir."),
   ("Kur'an'da adı geçen 25 peygamberin dışında da peygamberler gönderilmiş midir?", "Evet; Kur'an her topluma bir uyarıcı gönderildiğini bildirir.", ["Hayır, yalnızca 25 peygamber vardır.", "Hayır, yalnızca 5 peygamber vardır.", "Peygamber gönderilmemiştir."], "Adı geçmeyen peygamberler de vardır."),
   ("Peygamberimizin vahiy gelmeden önce de yalan söylememesi hangi sıfatın en güzel örneğidir?", "Sıdk", ["Fetanet", "Tebliğ", "Mucize"], "Sıdk: doğruluk."),
   ("Hz. Nuh'un uzun yıllar kavmini sabırla hak dine çağırması peygamberlerin hangi görevini gösterir?", "Davet ve tebliğ", ["Ticaret", "Savaş", "Krallık"], "Hz. Nuh uzun süre davet etmiştir."),
   ("Hz. Yusuf kıssasında kardeşlerinin kıskançlığı sonucu yaşananlar insana neyi öğretir?", "Kıskançlığın kötü sonuçlar doğurduğunu", ["Kıskançlığın faydalı olduğunu", "Kardeşlerin önemsiz olduğunu", "İntikamın gerekli olduğunu"], "Kıskançlık zarar verir."),
   ("Peygamberler insanları neye çağırmıştır?", "Allah'a kulluğa ve güzel ahlaka", ["Zenginliğe", "Savaşa", "Putlara"], "Davet: kulluk ve ahlak."),
 ]) + [ogut_s, dav_s, deger_s, kavram_s(F1, ["Peygamberlerle ilgili “{k}” kavramı ne anlama gelir?"]), dogru_s(SU, YS("Peygamberler ve kıssalar"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Bir öğrenci sınavda kopya çekme fırsatı olduğu hâlde çekmiyor, öğretmenine de olanları dürüstçe anlatıyor. Bu öğrenci peygamberlerin hangi iki özelliğini örnek almıştır?", "Sıdk ve emanet", ["Fetanet ve tebliğ", "İsmet ve fetanet", "Tebliğ ve sıdk"], "Doğru söylemek sıdk, güvenilirlik emanet."),
   ("Aşağıdaki eşleştirmelerden hangisi yanlıştır?", "Hz. Yunus – putları kırmak", ["Hz. Nuh – gemi yapmak", "Hz. Yusuf – kardeşlerini affetmek", "Hz. Musa – Firavuna karşı durmak"], "Putlara karşı çıkan Hz. İbrahim'dir."),
   ("Kureyş suresindeki “Onları açlıktan doyuran ve korkudan emin kılan” ifadesi günümüzde insana hangi sorumluluğu hatırlatır?", "Sahip olunan güven ve bolluğa şükretmeyi", ["Nimetleri israf etmeyi", "Başkalarını korkutmayı", "Yolculuk yapmamayı"], "Nimet şükür ister."),
   ("Bir sınıfta öğrenciler zor bir projeyi bırakmak isterken bir öğrenci “Pes etmeyelim, sabırla devam edelim.” diyor. Bu öğrenci hangi peygamberlerin ortak özelliğini örnek almaktadır?", "Ülülazm peygamberlerin", ["Vahiy kâtiplerinin", "Firavunun", "Kureyşlilerin"], "Ülülazm: azim ve sabır."),
   ("Hz. Yunus'un balığın karnında “Senden başka ilah yoktur, Seni tenzih ederim, ben zalimlerden oldum.” diye dua etmesi hangi tutumu gösterir?", "Hatasını kabul edip Allah'a sığınmayı", ["Hatasını başkasına yüklemeyi", "Umutsuzluğa düşmeyi", "Dua etmeyi bırakmayı"], "Tövbe ve ümit."),
   ("Peygamberlerin vahiy dışında kendi isteklerine göre din adına hüküm koymamaları hangi özellikle ilgilidir?", "Tebliğ ve emanet", ["Fetanet ve sıdk", "İsmet ve davet", "Mucize ve fetanet"], "Mesajı olduğu gibi iletmek."),
   ("Kureyş suresi ile ilgili hangisi yanlıştır?", "Medine'de inmiştir.", ["4 ayettir.", "Kâbe'den söz eder.", "Kış ve yaz yolculuklarını anar."], "Kureyş Mekke'de inmiştir."),
   ("Bir arkadaşına haksızlık yapan bir öğrenci hatasını anlayıp özür diliyor ve bir daha yapmamaya karar veriyor. Bu durum hangi kıssanın öğüdüyle örtüşür?", "Hz. Yunus", ["Hz. Musa", "Hz. İbrahim", "Hz. Nuh"], "Hatayı kabul edip tövbe etmek Hz. Yunus kıssasındadır."),
   ("Kur'an'da peygamber kıssalarının çoğunun benzer bir yapıda (davet – inkâr – sabır – sonuç) anlatılmasının amacı ne olabilir?", "İnsanlara her dönemde geçerli dersler çıkarmayı kolaylaştırmak", ["Hikâyeleri sıkıcı yapmak", "Tarih bilgisi vermek", "Peygamberleri yarıştırmak"], "Benzer yapı evrensel dersleri öne çıkarır."),
   ("Hz. Âdem ile Hz. Muhammed (sav) arasındaki ortak özellik hangisidir?", "İkisi de Allah'ın mesajını insanlara ileten peygamberlerdir.", ["İkisi de ülülazm peygamberdir.", "İkisi de aynı dönemde yaşamıştır.", "İkisine de kitap olarak Kur'an indirilmiştir."], "Hz. Âdem ülülazm değildir."),
 ("Aşağıdaki özelliklerden hangisi bütün peygamberlerde ortak değildir?", "Ülülazm peygamberlerden olmak", ["Doğru sözlü olmak", "Güvenilir olmak", "Allah'ın mesajını iletmek"], "Yalnızca beş peygamber ülülazmdır."),
   ("Bir öğrenci grup ödevinde kendisine verilen görevi eksiksiz ve zamanında yerine getiriyor, grup arkadaşlarına bilgileri değiştirmeden aktarıyor. Bu davranış peygamberlerin hangi özelliğine benzer?", "Tebliğ ve emanet", ["İsmet ve mucize", "Fetanet ve davet", "Sıdk ve mucize"], "Görevi eksiksiz iletmek tebliğ, güvenilirlik emanettir."),
   ("Hz. İbrahim'in putları kırıp baltayı en büyük putun boynuna asması ve kavmine “Ona sorun!” demesi hangi özelliğini gösterir?", "Fetanet (akıllı ve zeki olma)", ["Sıdk", "İsmet", "Emanet"], "Kavmini düşünmeye sevk eden zekice bir yöntem."),
 ]) + [ogut_s, deger_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
