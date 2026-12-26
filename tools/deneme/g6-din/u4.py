# 6. sınıf Din Kültürü · 4. ünite: Peygamberliğinden Önce Hz. Muhammed
K = {}

# ---------------- K1 Doğduğu çevre ve Fil suresi ----------------
CA = [("İnanç", "Kâbe'nin çevresine putlar konmuştu; çoğu kişi putlara tapıyordu."), ("Toplum", "Kabileler arasında kan davaları ve savaşlar vardı."),
      ("Kadın ve çocuk", "Kız çocuklarına ve kadınlara değer verilmiyordu."), ("Ekonomi", "Ticaret önemliydi; panayırlarda alışveriş ve şiir yarışmaları yapılırdı.")]
F1 = [("Cahiliye Dönemi", "Peygamberimizin doğduğu dönemde Arap Yarımadası'ndaki inanç ve ahlak bozulması"), ("Kâbe", "Hz. İbrahim ve Hz. İsmail'in tek Allah'a ibadet için inşa ettiği yapı"),
      ("Fil Yılı", "Ebrehe'nin fillerle Kâbe'yi yıkmaya geldiği ve Peygamberimizin doğduğu yıl (571)"), ("Ebrehe", "Kâbe'yi yıkmak için fillerle Mekke'ye gelen komutan"),
      ("Ebabil kuşları", "Allah'ın Ebrehe'nin ordusunu durdurmak için gönderdiği kuşlar"), ("Panayır", "Mekke çevresinde kurulan, alışveriş ve şiir yarışmalarının yapıldığı pazar"),
      ("Put", "Taştan ya da ağaçtan yapılıp tapınılan heykel")]
FS = [("Fil suresinin Kur'an'daki sırası", "105"), ("Fil suresinin ayet sayısı", "5"), ("Fil suresinin indiği yer", "Mekke"), ("Fil olayının yaşandığı yıl", "571")]
S1 = [("Kâbe'yi Hz. İbrahim ve Hz. İsmail inşa etmiştir.", True, ""), ("Kâbe'yi yıkmak isteyen komutan Ebrehe'dir.", True, ""), ("Fil suresi Medine'de inmiştir.", False, "Mekke'de inmiştir"),
      ("Cahiliye Döneminde kız çocuklarına değer verilmiyordu.", True, ""), ("Peygamberimiz Fil Yılı'nda doğmuştur.", True, ""), ("Fil suresi 7 ayettir.", False, "5 ayettir"),
      ("Cahiliye Döneminde kabileler arasında kan davaları vardı.", True, ""), ("Ebrehe Kâbe'yi yıkmayı başarmıştır.", False, "Allah onu ebabil kuşlarıyla durdurmuştur"),
      ("Mekke'de ticaret önemli bir geçim kaynağıydı.", True, ""), ("Fil suresi Kur'an'ın 105. suresidir.", True, ""), ("Cahiliye Döneminde herkes tek Allah'a inanıyordu.", False, "çoğu kişi putlara tapıyordu")]
K1_K = L([("Peygamberimizin doğduğu dönemdeki inanç ve ahlak bozulmasına ne ad verilir?", "Cahiliye Dönemi", ["Asr-ı Saadet", "Hicret Dönemi", "Fetret Dönemi"], "Cahiliye = bilgisizlik, ahlaki bozulma."),
          ("Kâbe'yi yıkmak için fillerle Mekke'ye gelen komutan kimdir?", "Ebrehe", ["Ebû Cehil", "Ebû Tâlib", "Abdülmuttalip"], "Ebrehe Yemen valisiydi.")])
K1_Z = L([("Fil suresinde anlatılan olayın temel mesajı nedir?", "Allah'ın Kâbe'yi koruduğu ve zalimlerin güçlerine güvenmemesi gerektiği", ["Fillerin güçlü hayvanlar olduğu", "Ticaretin önemli olduğu", "Savaşların kaçınılmaz olduğu"], "Allah, güçlü orduyu küçük kuşlarla durdurdu."),
          ("Cahiliye Döneminde panayırlarda şiir yarışmalarının yapılması o toplumla ilgili neyi gösterir?", "Edebiyata ve dile önem verdiklerini", ["Hiç yazı bilmediklerini", "Ticaret yapmadıklarını", "Tek Allah'a inandıklarını"], "Panayırlar kültürel hayatın merkeziydi.")])
K1_C = L([("Cahiliye Döneminde Kâbe'nin çevresinin putlarla doldurulmuş olması, Kâbe'nin ilk inşa amacı düşünüldüğünde neyi gösterir?", "Tek Allah'a ibadet için yapılan Kâbe'nin asıl amacından uzaklaşıldığını", ["Kâbe'nin putlar için yapıldığını", "Hz. İbrahim'in putlara taptığını", "Mekkelilerin tevhide bağlı kaldığını"], "Kâbe tevhid için inşa edilmişti."),
          ("Peygamberimizin, kız çocuklarına değer verilmeyen bir toplumda kızlarını çok sevmesi ve “Kızlarını sevip iyi yetiştirene cennet vardır.” buyurması neyi amaçlar?", "Toplumdaki yanlış bir anlayışı değiştirmeyi", ["Erkek çocukları değersiz göstermeyi", "Cahiliye geleneğini sürdürmeyi", "Ailede ayrımcılığı artırmayı"], "İslam kadına ve kız çocuğuna değer verdi."),
          ("Aşağıdakilerden hangisi Cahiliye Dönemi toplumunda görülen bir durum <b>değildir</b>?", "Kadın ve erkeğin eşit haklara sahip olması", ["Kabileler arası kan davaları", "Kâbe çevresinde putlara tapılması", "Panayırlarda şiir yarışmaları yapılması"], "Cahiliye'de kadına değer verilmiyordu."),
          ("Ebrehe'nin güçlü fil ordusunun küçük ebabil kuşlarıyla durdurulması hangi inancı pekiştirir?", "Gerçek gücün Allah'a ait olduğu inancını", ["Fillerin en güçlü hayvan olduğu inancını", "Kuşların kutsal olduğu inancını", "Ordunun sayısının her şeyi belirlediği inancını"], "Fil suresi Allah'ın kudretini anlatır.")])
K[1] = {
 'kolay': uret(K1_K + [tn(CA, "Cahiliye Döneminde “{t}” Bu bilgi hangi alanla ilgilidir?", 'ca'), tanim_s(F1, bol=(0, 4)), tn(FS, "“{t}” aşağıdakilerden hangisidir?", 'fs'), dogru_s(S1, DS("Cahiliye Dönemi ve Fil suresi"))], 15, tavan=4),
 'zor': uret(K1_Z + [kv(CA, "Cahiliye Döneminde “{k}” alanındaki durum hangisidir?", 'ca2'), kavram_s(F1), kv(FS, "“{k}” aşağıdakilerden hangisidir?", 'fs2'), dogru_s(S1, YS("Cahiliye Dönemi ve Fil suresi"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None)), dogru_s(S1, YS("Hz. Muhammed'in doğduğu çevre"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 Çocukluğu ve gençliği ----------------
KS = [("Abdullah", "Peygamberimizin, o doğmadan vefat eden babası"), ("Âmine", "Peygamberimiz 6 yaşındayken vefat eden annesi"), ("Halime", "Peygamberimizi çölde, Benî Sa'd yurdunda büyüten süt annesi"),
      ("Abdülmuttalip", "Peygamberimize 8 yaşına kadar bakan dedesi"), ("Ebû Tâlib", "Dedesinin vefatından sonra Peygamberimizi yanına alan amcası"), ("Hz. Hatice", "Peygamberimizin dürüstlüğünü görüp evlendiği ilk eşi")]
YAS = [("Peygamberimiz annesini kaybettiğinde kaç yaşındaydı?", "6"), ("Peygamberimiz dedesini kaybettiğinde kaç yaşındaydı?", "8"), ("Peygamberimiz hangi yıl doğmuştur?", "571"),
       ("Peygamberimiz Hz. Hatice ile evlendiğinde kaç yaşındaydı?", "25"), ("Peygamberimize ilk vahiy geldiğinde kaç yaşındaydı?", "40"),
       ("Peygamberimiz amcası Ebû Tâlib ile ilk ticaret yolculuğuna (Şam'a) çıktığında kaç yaşındaydı?", "12"), ("Peygamberimiz Hilfu'l-Fudûl'e katıldığında yaklaşık kaç yaşındaydı?", "20"),
       ("Hacerü'l-Esved anlaşmazlığı yaşandığında Peygamberimiz kaç yaşındaydı?", "35")]
def yas_s(R):
    i = R.randrange(len(YAS))
    if ('ys', i) in KUL: raise Atla
    KUL.add(('ys', i)); s, d = YAS[i]
    al = ["571", "610", "622"] if d == "571" else [x for x in ["6", "8", "12", "25", "40", "20", "35", "4"] if x != d]
    return q(s, d, sec(R, d, al), f"Doğru cevap: {d}.")
GO = {"Peygamberimizin gençlik yıllarındaki uğraşı": ["Çobanlık yapmak", "Ticaret yapmak", "Hilfu'l-Fudûl'e katılmak", "Kâbe onarımına katılmak"],
      "Peygamberimizin peygamberlikten sonraki faaliyeti": ["Medine'ye hicret etmek", "Mescid-i Nebevi'yi inşa etmek", "Veda Hutbesi'ni okumak", "Mekke'yi fethetmek"]}
F2 = [("el-Emîn", "Dürüstlüğü sebebiyle Peygamberimize verilen “güvenilir kişi” lakabı"), ("Hilfu'l-Fudûl", "Haksızlığa uğrayanları korumak için kurulan Erdemliler Topluluğu"),
      ("Hacerü'l-Esved", "Kâbe'nin bir köşesindeki kutsal siyah taş"), ("Benî Sa'd", "Peygamberimizin süt annesinin yanında büyüdüğü çöl kabilesi"), ("Süt anne", "Bir çocuğu kendi annesi yerine emziren kadın")]
S2 = [("Peygamberimiz 571'de Mekke'de doğmuştur.", True, ""), ("Peygamberimizin babası, o doğmadan vefat etmiştir.", True, ""), ("Annesi Âmine, Peygamberimiz 12 yaşındayken vefat etmiştir.", False, "6 yaşındayken vefat etmiştir"),
      ("Süt annesi Halime'dir.", True, ""), ("Dedesinin vefatından sonra amcası Ebû Tâlib ona bakmıştır.", True, ""), ("Peygamberimiz gençliğinde tarımla uğraşmıştır.", False, "çobanlık ve ticaret yapmıştır"),
      ("Peygamberimiz Hilfu'l-Fudûl'de yer almıştır.", True, ""), ("Hacerü'l-Esved anlaşmazlığını kura çekerek çözmüştür.", False, "taşı bir örtüye koyup kabile temsilcilerine taşıtarak çözmüştür"),
      ("Peygamberimiz dürüstlüğü sebebiyle el-Emîn diye anılmıştır.", True, ""), ("Hz. Hatice Peygamberimizin ilk eşidir.", True, "")]
K2_K = L([("Peygamberimizi Benî Sa'd yurdunda emziren ve büyüten kadının adı nedir?", "Halime", ["Âmine", "Hatice", "Fatıma"], "Süt annesi Halime'dir."),
          ("Peygamberimiz hangi şehirde doğmuştur?", "Mekke", ["Medine", "Taif", "Kudüs"], "571'de Mekke'de doğdu.")])
K2_Z = L([("Peygamberimizin Hacerü'l-Esved anlaşmazlığını taşı bir örtüye koyup kabile temsilcilerine taşıtarak çözmesi hangi özelliğini gösterir?", "Fetanet (akıllılık) ve barışçılık", ["Öfke", "Korkaklık", "Bencillik"], "Herkesi memnun eden akıllıca bir çözüm."),
          ("Peygamberimizin Hilfu'l-Fudûl'e katılması onun hangi yönünü gösterir?", "Haksızlığa karşı durup mazlumu korumasını", ["Ticarete düşkünlüğünü", "Savaşı sevmesini", "Yalnızlığı tercih etmesini"], "Hilfu'l-Fudûl haksızlığa uğrayanları korurdu.")])
K2_C = L([("Peygamberimizin küçük yaşta anne ve babasını kaybetmesine rağmen dedesi ve amcasının yanında sevgiyle büyümesi bize ne öğretir?", "Yetimlere sahip çıkmanın ve aile dayanışmasının önemini", ["Yetimlerin yalnız bırakılması gerektiğini", "Akrabalık bağlarının önemsiz olduğunu", "Zorlukların insanı her zaman kötü yaptığını"], "Peygamberimiz yetimlere sahip çıkmayı öğütlemiştir."),
          ("Hz. Hatice'nin, ticaret kervanını yöneten Hz. Muhammed'in dürüstlüğünü görüp onunla evlenmek istemesi neyi gösterir?", "Dürüstlüğün insanlar arasında saygı ve güven kazandırdığını", ["Ticaretin önemsiz olduğunu", "Zenginliğin her şeyden önemli olduğunu", "Güvenin gereksiz olduğunu"], "el-Emîn lakabı da bunu gösterir.")])
K[2] = {
 'kolay': uret(K2_K + [tn(KS, "“{t}” Bu kişi kimdir?", 'ks'), yas_s, tanim_s(F2, bol=(0, 3)), dogru_s(S2, DS("Hz. Muhammed'in çocukluğu ve gençliği"))], 15, tavan=4),
 'zor': uret(K2_Z + [kv(KS, "{k} için hangisi doğrudur?", 'ks2'), yas_s, gh(GO, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kavram_s(F2), dogru_s(S2, YS("Hz. Muhammed'in çocukluğu ve gençliği"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [gh(GO, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangisine aittir?", bol=(3, None)), kv(F2, "{k} için doğru açıklama hangisidir?", 'f2k')], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Ebrehe'nin Kâbe'ye saldırdığı 571 yılı tarihte hangi adla anılır?", "Fil Yılı", ["Hüzün Yılı", "Hicret Yılı", "Fetih Yılı"], "571 = Fil Yılı."),
                  ("Peygamberimizin amcası olup ona yıllarca bakan kişi kimdir?", "Ebû Tâlib", ["Ebû Leheb", "Abdullah", "Ebrehe"], "Amcası Ebû Tâlib.")]) +
               [tn(KS, "“{t}” Bu kimdir?", 'ksU'), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), tn(CA, "Cahiliye Döneminde “{t}” Bu hangi alanla ilgilidir?", 'caU'), tn(FS, "“{t}” hangisidir?", 'fsU'), gs(GO, "“{x}” için hangisi söylenebilir?", 'goU', ekstra=["Cahiliye geleneği", "Ebrehe'nin faaliyeti"])], 20, tavan=4),
 'zor': uret(L([("Kâbe'yi tek Allah'a ibadet için inşa eden peygamberler kimlerdir?", "Hz. İbrahim ve Hz. İsmail", ["Hz. Musa ve Hz. Harun", "Hz. Nuh ve Hz. Hud", "Hz. Davud ve Hz. Süleyman"], "Kâbe Hz. İbrahim ve oğlu Hz. İsmail tarafından yapıldı."),
                  ("Peygamberimizin çocukluğunun bir kısmını çölde, süt annesinin yanında geçirmesinin o dönemdeki gerekçelerinden biri hangisidir?", "Çölün temiz havasında sağlıklı büyümek ve düzgün Arapça öğrenmek", ["Ticaret öğrenmek", "Savaş eğitimi almak", "Mekke'den sürgün edilmek"], "Mekkeliler çocuklarını çöl kabilelerine verirdi.")]) +
             [kv(KS, "{k} hakkında hangisi doğrudur?", 'ksU2'), gh(GO, "Hangisi “{g}” olarak gösterilebilir?", ad='goU2'), kv(F1 + F2, "{k} için doğru açıklama hangisidir?", 'kvU'), kv(CA, "Cahiliye toplumunda “{k}” ile ilgili doğru bilgi hangisidir?", 'caU2'), tn(KS, "Peygamberimizin hayatında “{t}” olarak bilinen kişi kimdir?", 'ksU3'), oncul_s(SU, 3, "Peygamberimizin hayatıyla ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Peygamberimizin peygamberlikten önce de dürüstlüğüyle tanınması, peygamberliğini ilan ettiğinde insanlar üzerinde nasıl bir etki bırakmıştır?", "Onu yakından tanıyanların doğru söylediğine güvenmesini kolaylaştırmıştır.", ["Kimse ona inanmamıştır.", "Dürüstlüğünün hiçbir etkisi olmamıştır.", "Herkes ona hemen düşman olmuştur."], "Hz. Hatice, Hz. Ebû Bekir gibi yakınları hemen inandı."),
                  ("Cahiliye Dönemindeki kan davaları ile Peygamberimizin Hacerü'l-Esved olayındaki tutumu karşılaştırıldığında hangi sonuca varılır?", "Peygamberimiz anlaşmazlıkları kavga yerine barışla çözmüştür.", ["Peygamberimiz de kan davalarını desteklemiştir.", "Anlaşmazlıklar her zaman savaşla çözülmüştür.", "Hacerü'l-Esved olayı savaşla sonuçlanmıştır."], "Barışçıl çözüm Cahiliye anlayışına zıttır."),
                  ("Fil olayından kısa süre sonra Peygamberimizin doğması ve Kâbe'nin korunması birlikte düşünüldüğünde hangi yorum yapılabilir?", "Tevhidin merkezi olan Kâbe'nin, son peygamberin gelişinden önce korunduğu", ["Kâbe'nin önemini yitirdiği", "Ebrehe'nin Kâbe'yi yıktığı", "Fil olayının hiç yaşanmadığı"], "Fil olayı İslam'ın doğuşuna hazırlık olarak yorumlanır."),
                  ("Peygamberimizin gençliğinde çobanlık yapmasının, ileride insanlara rehberlik edecek biri için kazandırdığı özellik hangisi olabilir?", "Sabır, sorumluluk ve koruyup gözetme", ["Öfke ve aceleci olma", "Bencillik", "Tembellik"], "Çobanlık sabır ve sorumluluk ister."),
                  ("Peygamberimizin yetim büyümesine rağmen topluma örnek bir genç olması, bugün zor şartlarda yetişen gençlere hangi mesajı verir?", "Zorlukların güzel ahlak ve çabayla aşılabileceği", ["Zor şartlarda başarının imkânsız olduğu", "Ahlakın yalnızca zenginlere özgü olduğu", "Ailesi olmayanın topluma faydalı olamayacağı"], "Peygamberimizin hayatı umut ve örnektir.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(GO, "Hangisi “{g}” sayılmaz?", degil=True, ad='goUd'), dogru_s(SU, YS("Peygamberliğinden önce Hz. Muhammed"), yanlis=True), yas_s], 20, tavan=4),
}
