# 6. sınıf Din Kültürü · 1. ünite: Peygamber ve İlahi Kitap İnancı
K = {}

# ---------------- K1 Peygamberlere iman ----------------
OZ = [("Sıdk", "Doğru sözlü olmak"), ("Emanet", "Güvenilir olmak"), ("İsmet", "Günah işlemekten korunmuş olmak"), ("Fetanet", "Akıllı ve zeki olmak"), ("Tebliğ", "Allah'ın emirlerini eksiksiz iletmek")]
OZD = [("Hz. Muhammed'in, kendisini sevmeyenlerin bile eşyalarını ona emanet etmesi", "Emanet"), ("Peygamberlerin hiçbir zaman yalan söylememesi", "Sıdk"),
       ("Peygamberlerin karşılaştıkları sorunlara akıllıca çözümler bulması", "Fetanet"), ("Peygamberlerin Allah'tan aldıkları mesajı hiç değiştirmeden insanlara bildirmesi", "Tebliğ"),
       ("Peygamberlerin günah işlemekten korunmuş olması", "İsmet"), ("Hz. Muhammed'in Hacerü'l-Esved anlaşmazlığını herkesi memnun edecek şekilde çözmesi", "Fetanet"),
       ("Hz. Muhammed'in gençliğinde “el-Emîn” diye anılması", "Emanet"), ("Hz. Yusuf'un zindanda bile doğruluktan ayrılmaması", "Sıdk"),
       ("Hz. İbrahim'in putları kırıp baltayı büyük putun boynuna asarak halkı düşünmeye yöneltmesi", "Fetanet"), ("Peygamberlerin vahyi kendi isteklerine göre değiştirmemesi", "Tebliğ"),
       ("Müşriklerin bile Hz. Muhammed'e “Sen yalan söylemezsin.” demesi", "Sıdk"), ("Peygamberlerin kötü davranışlardan uzak durarak insanlara örnek olması", "İsmet"),
       ("Hz. Musa'nın kendisine verilen görevi Firavun'a çekinmeden bildirmesi", "Tebliğ"), ("Mekkelilerin değerli eşyalarını Hz. Muhammed'e bırakması", "Emanet")]
def ozd_s(R):
    i = R.randrange(len(OZD))
    if ('ozd', i) in KUL: raise Atla
    KUL.add(('ozd', i)); t, d = OZD[i]
    return q(f"“{t}” peygamberlerin hangi özelliğine örnektir?", d, sec(R, d, [a for a, _ in OZ if a != d]), f"{d}: {dict(OZ)[d].lower()}.")
PY = [("Hz. Âdem", "İlk insan ve ilk peygamber"), ("Hz. Nuh", "Tufan sırasında inananları gemiyle kurtaran peygamber"), ("Hz. İbrahim", "Oğlu Hz. İsmail ile Kâbe'yi inşa eden peygamber"),
      ("Hz. Musa", "Firavun'a karşı mücadele eden ve Tevrat verilen peygamber"), ("Hz. Yusuf", "Kardeşleri tarafından kuyuya atılan, sonra Mısır'da yönetici olan peygamber"),
      ("Hz. Muhammed", "Son peygamber; Kur'an-ı Kerim'in indirildiği peygamber"), ("Hz. Davud", "Kendisine Zebur verilen peygamber"), ("Hz. İsa", "Kendisine İncil verilen peygamber")]
F1 = [("Peygamber", "Allah'ın mesajlarını insanlara ileten seçkin kişi"), ("Vahiy", "Allah'ın peygamberlerine bildirdiği mesaj"), ("Cebrail", "Vahyi peygamberlere getiren melek"),
      ("Nebi", "Kendisine yeni kitap verilmeyen, önceki kitabı tebliğ eden peygamber"), ("Resul", "Kendisine kitap ya da yeni bir şeriat verilen peygamber"), ("Mucize", "Peygamberlerin, peygamberliklerini ispat için Allah'ın izniyle gösterdikleri olağanüstü olay")]
S1 = [("Kur'an'da adı geçen peygamber sayısı 25'tir.", True, ""), ("Son peygamber Hz. İsa'dır.", False, "son peygamber Hz. Muhammed'dir"), ("İlk peygamber Hz. Âdem'dir.", True, ""),
      ("Vahyi getiren melek Cebrail'dir.", True, ""), ("Fetanet doğru sözlü olmak demektir.", False, "fetanet akıllılık; doğru sözlülük sıdktır"), ("Peygamberler insanlara örnek olur.", True, ""),
      ("İsmet, günahtan korunmuş olmaktır.", True, ""), ("Peygamberler Allah'ın mesajını değiştirerek iletebilir.", False, "tebliğ eksiksiz iletmektir"), ("Peygamberler de insandır; yer, içer, uyurlar.", True, ""),
      ("Peygamberlere iman, imanın şartlarından biridir.", True, ""), ("Hz. Nuh Kâbe'yi inşa etmiştir.", False, "Kâbe'yi Hz. İbrahim ve Hz. İsmail inşa etmiştir")]
K1_K = L([("Allah'ın peygamberlerine bildirdiği mesaja ne ad verilir?", "Vahiy", ["Mucize", "Sünnet", "Dua"], "Allah'ın mesajı vahiydir."),
          ("Kur'an-ı Kerim'de ismi geçen peygamberlerin toplam sayısı kaçtır?", "25", ["10", "40", "124"], "Kur'an'da 25 peygamberin adı geçer.")])
K1_Z = L([("Peygamberlerin insan olarak gönderilmesinin en önemli nedeni nedir?", "İnsanların onları örnek alabilmesi", ["Mucize gösterememeleri", "Meleklerin yetersiz olması", "Kitapları yazmaları"], "İnsan olan peygamber insanlara rehber ve örnek olabilir."),
          ("Peygamberlerin ilki ve sonuncusu hangisinde doğru verilmiştir?", "Hz. Âdem – Hz. Muhammed", ["Hz. Nuh – Hz. İsa", "Hz. İbrahim – Hz. Musa", "Hz. Âdem – Hz. İsa"], "İlki Hz. Âdem, sonuncusu Hz. Muhammed.")])
K1_C = L([("Bir peygamberin, kendisine gelen vahyin bir kısmını insanların tepkisinden çekinerek gizlemesi mümkün değildir. Bu durum hangi özellikle açıklanır?", "Tebliğ", ["Fetanet", "Sıdk", "İsmet"], "Tebliğ: Allah'ın emirlerini eksiksiz iletmek."),
          ("“Andolsun, Allah'ın Resulünde sizin için güzel bir örnek vardır.” (Ahzab, 21) ayeti peygamberlerin hangi görevini vurgular?", "İnsanlara örnek olmak", ["Mucize göstermek", "Kitap yazmak", "Savaşları yönetmek"], "Peygamberler hayatlarıyla örnektir.")])
K[1] = {
 'kolay': uret(K1_K + [tn(OZ, "“{t}” peygamberlerin hangi özelliğidir?", 'oz'), tanim_s(F1, bol=(0, 3)), tn(PY, "“{t}” Bu peygamber kimdir?", 'py'), dogru_s(S1, DS("Peygamberlere iman"))], 15, tavan=4),
 'zor': uret(K1_Z + [ozd_s, kv(OZ, "{k} özelliği ne demektir?", 'oz2'), kv(PY, "{k} için hangisi doğrudur?", 'py2'), kavram_s(F1), dogru_s(S1, YS("Peygamberlere iman"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [ozd_s, oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(3, None))], 15, tavan=4),
}

# ---------------- K2 İlahi kitaplar ve sahifeler ----------------
KT = [("Tevrat", "Hz. Musa"), ("Zebur", "Hz. Davud"), ("İncil", "Hz. İsa"), ("Kur'an-ı Kerim", "Hz. Muhammed")]
def kt_s(R):
    k, p = R.choice(KT); y = R.random() < 0.5
    if ('kt', k, y) in KUL: raise Atla
    KUL.add(('kt', k, y))
    if y: return q(f"{k} hangi peygambere indirilmiştir?", p, sec(R, p, [b for _, b in KT if b != p] + ["Hz. İbrahim"]), f"{k} → {p}.")
    return q(f"{p}'{'e' if p.endswith(('İsa', 'Musa')) else 'a'} indirilen kitap hangisidir?".replace("Muhammed'a", "Muhammed'e").replace("Davud'a", "Davud'a"), k, sec(R, k, [a for a, _ in KT if a != k] + ["Sahife"]), f"{p} → {k}.")
def esl_s(R):
    xs = R.sample(KT, 4); i, j = R.sample(range(4), 2)
    if ('es', xs[i][0], xs[j][1]) in KUL: raise Atla
    KUL.add(('es', xs[i][0], xs[j][1]))
    d = f"{xs[i][0]} – {xs[j][1]}"
    return q("Kitap–peygamber eşleştirmelerinden hangisi <b>yanlıştır</b>?", d, [f"{a} – {b}" for k, (a, b) in enumerate(xs) if k != i][:3], f"Doğru eşleşme: {xs[i][0]} – {xs[i][1]}.")
KR = [("Kur'an'ın indirilmeye başlandığı yıl", "610"), ("Kur'an'ın indirilmesinin sürdüğü yaklaşık süre", "23 yıl"), ("Kur'an'ın kitap hâline getirildiği dönem", "Hz. Ebû Bekir dönemi"),
      ("Kur'an'ın çoğaltıldığı dönem", "Hz. Osman dönemi"), ("Felak suresinin Kur'an'daki sırası", "113"), ("Felak suresinin ayet sayısı", "5")]
F2 = [("Sahife", "Bazı peygamberlere gönderilen küçük kitapçıklar"), ("Mushaf", "Kur'an ayetlerinin iki kapak arasında toplanmış hâli"), ("Vahiy kâtibi", "Peygamberimizin döneminde ayetleri yazan kişi"),
      ("Sure", "Kur'an'ın bölümlerinden her biri"), ("Ayet", "Kur'an surelerini oluşturan cümlelerden her biri"), ("Hafız", "Kur'an'ı ezbere bilen kişi")]
S2 = [("Tevrat Hz. Musa'ya indirilmiştir.", True, ""), ("Zebur Hz. İsa'ya indirilmiştir.", False, "Hz. Davud'a indirilmiştir"), ("Kur'an 610 yılında inmeye başlamıştır.", True, ""),
      ("Kur'an Hz. Osman döneminde çoğaltılmıştır.", True, ""), ("Kur'an Hz. Ebû Bekir döneminde ilk kez yazılmıştır.", False, "vahiy geldikçe Peygamberimiz döneminde yazılıyordu; Hz. Ebû Bekir döneminde kitap hâline getirildi"),
      ("Bazı peygamberlere sahifeler gönderilmiştir.", True, ""), ("Felak suresi 5 ayettir.", True, ""), ("Felak suresi Medine'de inmiştir.", False, "Mekke'de inmiştir"),
      ("Kur'an yaklaşık 23 yılda tamamlanmıştır.", True, ""), ("Felak suresinde kötülüklerden Allah'a sığınılır.", True, ""), ("Kur'an-ı Kerim'in korunacağı Hicr suresinde bildirilmiştir.", True, "")]
K2_K = L([("İncil hangi peygambere indirilmiştir?", "Hz. İsa", ["Hz. Musa", "Hz. Davud", "Hz. Muhammed"], "İncil → Hz. İsa."),
          ("Bazı peygamberlere gönderilen küçük kitapçıklara ne ad verilir?", "Sahife", ["Mushaf", "Sure", "Cüz"], "Sahife = küçük kitapçık.")])
K2_Z = L([("Kur'an-ı Kerim'in Hz. Ebû Bekir döneminde kitap hâline getirilmesinin temel nedeni nedir?", "Hafızların bir kısmının şehit olmasıyla Kur'an'ı güvence altına almak", ["Kur'an'ı yeniden yazmak", "Yeni ayetler eklemek", "Arapçayı unutturmak"], "Yemame Savaşı'nda pek çok hafız şehit oldu."),
          ("Felak suresi bize en çok hangi değeri öğretir?", "Her türlü kötülükten Allah'a sığınmayı", ["Ticaret yapmayı", "Oruç tutmayı", "Hacca gitmeyi"], "Felak: kötülüklerden sabahın Rabbine sığınırım.")])
K2_C = L([("“Kur'an'ı biz indirdik, onu koruyacak olan da biziz.” (Hicr, 9) ayeti ile Kur'an'ın vahiy kâtiplerince yazılması arasında nasıl bir ilişki vardır?", "Kur'an'ın korunması hem ilahi güvence hem de insanların özeniyle gerçekleşmiştir.", ["Vahiy kâtiplerine gerek yoktu.", "Kur'an hiç yazılmamıştır.", "Kur'an yalnızca ezberlenerek korunmuştur."], "Ayet ilahi güvenceyi, kâtipler insan çabasını gösterir."),
          ("Dört büyük kitabın indirildiği peygamberlerin doğru sıralaması hangisidir? (Tevrat – Zebur – İncil – Kur'an)", "Hz. Musa – Hz. Davud – Hz. İsa – Hz. Muhammed", ["Hz. Davud – Hz. Musa – Hz. İsa – Hz. Muhammed", "Hz. Musa – Hz. İsa – Hz. Davud – Hz. Muhammed", "Hz. İsa – Hz. Davud – Hz. Musa – Hz. Muhammed"], "Tevrat-Musa, Zebur-Davud, İncil-İsa, Kur'an-Muhammed.")])
K[2] = {
 'kolay': uret(K2_K + [kt_s, tanim_s(F2, bol=(0, 3)), tn(KR, "“{t}” hangisidir?", 'kr'), dogru_s(S2, DS("İlahi kitaplar"))], 15, tavan=4),
 'zor': uret(K2_Z + [kt_s, kv(KR, "“{k}” aşağıdakilerden hangisidir?", 'kr2'), kavram_s(F2), dogru_s(S2, YS("İlahi kitaplar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(3, None)), esl_s], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Vahyi peygamberlere getiren melek hangisidir?", "Cebrail", ["Mikail", "İsrafil", "Azrail"], "Vahiy meleği Cebrail'dir."),
                  ("Hz. Muhammed'e ilk vahiy nerede gelmiştir?", "Hira Mağarası'nda", ["Sevr Mağarası'nda", "Kâbe'nin içinde", "Uhud Dağı'nda"], "İlk vahiy 610'da Hira Mağarası'nda geldi.")]) +
               [kt_s, tn(OZ, "“{t}” hangi özelliktir?", 'ozU'), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), tn(PY, "“{t}” Bu kimdir?", 'pyU'), tn(KR, "“{t}” aşağıdakilerden hangisidir?", 'krU'), esl_s], 20, tavan=4),
 'zor': uret(L([("Peygamberlerin mucize göstermesinin amacı nedir?", "Peygamber olduklarını ispatlamak", ["Zengin olmak", "Ünlü olmak", "Savaş kazanmak"], "Mucize peygamberliğin delilidir.")]) +
             [ozd_s, kv(OZ, "{k} ne anlama gelir?", 'ozU2'), kv(PY, "{k} hakkında hangisi doğrudur?", 'pyU2'), kv(F1 + F2, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Peygamber ve kitap inancıyla ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bütün peygamberlerin temel mesajının aynı olması neyi gösterir?", "Hepsinin Allah'ın birliğine (tevhid) ve güzel ahlaka çağırdığını", ["Her peygamberin farklı bir Allah'a inandığını", "Peygamberlerin birbirini tanımadığını", "Kitapların aynı dilde olduğunu"], "Tüm peygamberler tevhide çağırmıştır."),
                  ("Hz. Muhammed'in “el-Emîn” lakabıyla anılması ve emanetleri sahiplerine teslim etmeden Medine'ye hicret etmemesi hangi özellikleri birlikte gösterir?", "Emanet ve sıdk", ["Fetanet ve tebliğ", "İsmet ve tebliğ", "Yalnızca fetanet"], "Güvenilirlik ve doğruluk."),
                  ("Kur'an'ın 23 yıl içinde parça parça indirilmesinin hikmetlerinden biri hangisidir?", "İnsanların ayetleri yaşayarak öğrenmesini ve ezberlemesini kolaylaştırmak", ["Kur'an'ın unutulmasını sağlamak", "Yazıyı yasaklamak", "Ayetlerin değiştirilmesine imkân vermek"], "Olaylarla birlikte inen ayetler daha kolay anlaşıldı."),
                  ("Kur'an'ın ilk inen ayetlerinin “Oku!” emriyle başlaması İslam'ın hangi değere verdiği önemi gösterir?", "İlme ve öğrenmeye", ["Ticarete", "Savaşa", "Zenginliğe"], "İlk emir okumaktır.")]) + [esl_s] +
                [ozd_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), dogru_s(SU, YS("Peygamber ve ilahi kitap inancı"), yanlis=True)], 20, tavan=4),
}
