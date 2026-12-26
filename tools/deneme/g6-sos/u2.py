# 6. sınıf Sosyal Bilgiler · 2. ünite: Evimiz Dünya
K = {}

# ---------------- K1 Türkiye, kıtalar ve okyanuslar ----------------
KITA = ["Asya", "Afrika", "Kuzey Amerika", "Güney Amerika", "Antarktika", "Avrupa", "Okyanusya"]
OKY = ["Büyük Okyanus (Pasifik)", "Atlas Okyanusu", "Hint Okyanusu", "Güney Okyanusu", "Kuzey Buz Denizi"]
def kita_s(R):
    t, L_ = R.choice([("kıta", KITA), ("okyanus", OKY)]); i = R.randrange(len(L_))
    if ('kt', t, i) in KUL: raise Atla
    KUL.add(('kt', t, i)); s = ["en büyük", "ikinci büyük", "üçüncü büyük", "dördüncü büyük", "beşinci büyük", "altıncı büyük", "en küçük"][i if i < len(L_) - 1 else 6]
    return q(f"Yüz ölçümü bakımından {s} {t} hangisidir?", L_[i], sec(R, L_[i], [x for x in L_ if x != L_[i]]), f"Büyükten küçüğe: {', '.join(L_)}.")
YER = [("Türkiye", "Kuzey", "Doğu"), ("Brezilya", "Güney", "Batı"), ("Avustralya", "Güney", "Doğu"), ("Kanada", "Kuzey", "Batı"), ("Japonya", "Kuzey", "Doğu"), ("Arjantin", "Güney", "Batı"), ("Güney Afrika", "Güney", "Doğu"), ("Meksika", "Kuzey", "Batı"), ("Hindistan", "Kuzey", "Doğu"), ("Şili", "Güney", "Batı"), ("Endonezya", "Güney", "Doğu"), ("Mısır", "Kuzey", "Doğu"), ("Peru", "Güney", "Batı"), ("ABD", "Kuzey", "Batı")]
def yari_s(R):
    u, k, d = R.choice(YER)
    if ('yk', u) in KUL: raise Atla
    KUL.add(('yk', u)); c = f"{k} ve {d} Yarım Küre"
    al = [f"{a} ve {b} Yarım Küre" for a in ("Kuzey", "Güney") for b in ("Doğu", "Batı")]
    return q(f"{u} hangi yarım kürelerde yer alır?", c, sec(R, c, [x for x in al if x != c]), f"{u}: Ekvator'un {k.lower()}unda, başlangıç meridyeninin {d.lower()}sunda." .replace("kuzeyunda", "kuzeyinde").replace("güneyunda", "güneyinde").replace("doğusunda", "doğusunda").replace("batısunda", "batısında"))
def konum_s(R):
    p = R.randint(10, 70); m = R.randint(10, 150); py, my = R.choice(["kuzey", "güney"]), R.choice(["doğu", "batı"])
    c = f"{p}° {py} paraleli – {m}° {my} meridyeni"
    yan = [f"{m}° {py} paraleli – {p}° {my} meridyeni", f"{p}° {'güney' if py == 'kuzey' else 'kuzey'} paraleli – {m}° {my} meridyeni", f"{p}° {py} paraleli – {m}° {'batı' if my == 'doğu' else 'doğu'} meridyeni", f"{m}° {'güney' if py == 'kuzey' else 'kuzey'} paraleli – {p}° {my} meridyeni"]
    return q(f"Ekvator'un {p}° {py}inde ve başlangıç meridyeninin {m}° {my}sunda bulunan bir yerin mutlak konumu hangisidir?".replace("kuzeyinde", "kuzeyinde").replace("doğusunda", "doğusunda").replace("batısunda", "batısında").replace("güneyinde", "güneyinde"),
             c, sec(R, c, yan), "Mutlak konum önce paralel (Ekvator'a uzaklık), sonra meridyen (Greenwich'e uzaklık) ile belirtilir.")
F1 = [("Paralel", "Ekvator'a paralel olarak çizildiği varsayılan daireler"), ("Meridyen", "Kutup noktalarını birleştiren yarım çemberler"), ("Ekvator", "Dünya'yı Kuzey ve Güney Yarım Küre olarak ikiye ayıran 0° paraleli"),
      ("Başlangıç meridyeni", "Londra yakınındaki Greenwich'ten geçen 0° meridyeni"), ("Mutlak konum", "Bir yerin paralel ve meridyenlere göre belirtilen kesin yeri"),
      ("Göreceli konum", "Bir yerin çevresindeki yerlere göre belirtilen konumu"), ("İç deniz", "Tamamen bir ülkenin topraklarıyla çevrili deniz"), ("Boğaz", "İki denizi birbirine bağlayan dar su yolu")]
S1 = [("Türkiye 36°–42° kuzey paralelleri arasında yer alır.", True, ""), ("Türkiye Güney Yarım Küre'dedir.", False, "Kuzey Yarım Küre'dedir"),
      ("Marmara Denizi Türkiye'nin iç denizidir.", True, ""), ("Başlangıç meridyeni 90°'dir.", False, "0°'dir"), ("Asya en büyük kıtadır.", True, ""),
      ("En büyük okyanus Atlas Okyanusu'dur.", False, "Büyük Okyanus'tur"), ("Türkiye Asya ve Avrupa kıtalarında toprağı olan bir ülkedir.", True, ""),
      ("Paraleller kutuplarda birleşir.", False, "meridyenler kutuplarda birleşir"), ("Türkiye üç tarafı denizlerle çevrili bir yarımadadır.", True, ""),
      ("İstanbul ve Çanakkale boğazları Türkiye'dedir.", True, ""), ("Ekvator en uzun paraleldir.", True, "")]
K1_K = L([("Dünya'yı Kuzey ve Güney Yarım Küre olarak ikiye ayıran çizgi hangisidir?", "Ekvator", ["Başlangıç meridyeni", "Yengeç Dönencesi", "Kuzey Kutup Dairesi"], "Ekvator 0° paralelidir."),
          ("Türkiye'nin iç denizi hangisidir?", "Marmara Denizi", ["Karadeniz", "Ege Denizi", "Akdeniz"], "Marmara tamamen Türkiye topraklarıyla çevrilidir.")])
K1_Z = L([("“Türkiye; Yunanistan'ın doğusunda, Suriye'nin kuzeyinde yer alır.” ifadesi hangi konum türüne örnektir?", "Göreceli konum", ["Mutlak konum", "Matematik konum", "Saat dilimi"], "Çevredeki yerlere göre anlatım göreceli konumdur."),
          ("Türkiye'nin hem Asya hem Avrupa kıtasında toprağının olması ona hangi üstünlüğü sağlar?", "Kıtalar arasında köprü olma, ticaret ve kültür etkileşimi", ["Her mevsimin aynı geçmesi", "Deprem riskinin olmaması", "Tek bir iklimin görülmesi"], "Türkiye Asya ile Avrupa arasında köprüdür.")])
K1_C = L([("Bir yerin 40° kuzey paraleli ile 30° doğu meridyeninin kesiştiği noktada olduğu biliniyor. Bu yer için hangisi kesinlikle söylenebilir?", "Kuzey ve Doğu Yarım Küre'dedir.", ["Güney Yarım Küre'dedir.", "Ekvator üzerindedir.", "Batı Yarım Küre'dedir."], "Kuzey paraleli → Kuzey Yarım Küre; doğu meridyeni → Doğu Yarım Küre."),
          ("Türkiye'nin 26°–45° doğu meridyenleri arasında yer alması neyi gösterir?", "Doğusu ile batısı arasında zaman farkı olduğunu (yaklaşık 76 dakika)", ["Türkiye'nin Ekvator'a yakın olduğunu", "Türkiye'de kış görülmediğini", "Türkiye'nin Güney Yarım Küre'de olduğunu"], "Her meridyen arası 4 dakikadır: 19 × 4 = 76 dakika.")])
K[1] = {
 'kolay': uret(K1_K + [kita_s, tanim_s(F1, bol=(0, 4)), yari_s, dogru_s(S1, DS("Konum, kıtalar ve okyanuslar"))], 15, tavan=4),
 'zor': uret(K1_Z + [konum_s, kita_s, yari_s, kavram_s(F1), dogru_s(S1, YS("Konum, kıtalar ve okyanuslar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [konum_s, oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=4),
}

# ---------------- K2 Doğa-insan ilişkisi; Türk dünyası ----------------
BL = [("Karadeniz kıyıları", "Çay ve fındık tarımı, ahşap evler ve eğimli çatılar"), ("Akdeniz kıyıları", "Turunçgil tarımı, seracılık ve deniz turizmi"),
      ("İç Anadolu", "Buğday gibi tahıl tarımı ve kerpiç evler"), ("Doğu Anadolu", "Yaz yaylalarında büyükbaş hayvancılık"), ("Çukurova", "Pamuk ve turunçgil tarımı"),
      ("Güneydoğu Anadolu", "GAP ile sulamalı pamuk tarımı ve taş evler"), ("Ege kıyıları", "Zeytin, incir ve üzüm tarımı")]
TD = {"Türk devleti": ["Azerbaycan", "Kazakistan", "Kırgızistan", "Özbekistan", "Türkmenistan", "KKTC"], "Türk devleti olmayan ülke": ["Moğolistan", "İran", "Gürcistan", "Ermenistan", "Rusya"]}
KR = [("Türk Devletleri Teşkilatı", "Türk devletleri arasında siyasi ve ekonomik iş birliği"), ("TÜRKSOY", "Türk kültür ve sanatının ortak tanıtılması"),
      ("TİKA", "Türk ve kardeş ülkelere kalkınma yardımı ve projeler"), ("Yunus Emre Enstitüsü", "Türkçenin ve Türk kültürünün yurt dışında tanıtılması"),
      ("YTB (Yurtdışı Türkler ve Akraba Topluluklar Başkanlığı)", "Yurt dışındaki Türklere ve öğrencilere destek")]
DB = {"doğal unsur": ["dağ", "akarsu", "ova", "iklim", "orman", "göl"], "beşerî unsur": ["köprü", "baraj", "yol", "fabrika", "okul", "liman"]}
S2 = [("Ovalarda nüfus genellikle yoğundur.", True, ""), ("Dağlık yerlerde nüfus her zaman ovalardan fazladır.", False, "genellikle seyrektir"),
      ("Karadeniz'de çatıların eğimli olması bol yağışla ilgilidir.", True, ""), ("Moğolistan bir Türk devletidir.", False, "Türk devleti değildir"),
      ("Barajlar beşerî unsurlardır.", True, ""), ("İklim, evlerde kullanılan yapı malzemesini etkiler.", True, ""), ("TÜRKSOY Türk kültürünün tanıtılması için çalışır.", True, ""),
      ("İnsanlar doğal çevreyi hiçbir şekilde değiştiremez.", False, "baraj, yol gibi yapılarla değiştirir"), ("Akdeniz kıyıları turizm için elverişlidir.", True, ""),
      ("Azerbaycan ile ortak dil, tarih ve kültüre sahibiz.", True, "")]
K2_K = L([("Hangisi bir beşerî (insan yapımı) unsurdur?", "Baraj", ["Dağ", "Akarsu", "Ova"], "Baraj insan eliyle yapılır."),
          ("Hangisi bir Türk devletidir?", "Kazakistan", ["Moğolistan", "İran", "Gürcistan"], "Kazakistan Türk devletlerindendir.")])
K2_Z = L([("Karadeniz Bölgesi'nde yerleşmelerin dağınık olmasının temel nedeni nedir?", "Engebeli arazi ve her yerde bulunan su kaynakları", ["Yağışın az olması", "Ovaların çok geniş olması", "Nüfusun hiç olmaması"], "Dağlık arazi ve bol su dağınık yerleşmeye yol açar."),
          ("İç Anadolu'da kerpiç evlerin yaygın olmasının nedeni nedir?", "Ağaç azlığı ve kurak iklim", ["Bol yağış", "Orman zenginliği", "Deniz kıyısında olması"], "Kerpiç kurak bölgelerde yapılır.")])
K2_C = L([("Bir bölgede baraj yapılmasıyla birlikte sulamalı tarım başlıyor ve pamuk üretimi artıyor. Bu durum için en doğru yorum hangisidir?", "İnsan doğal çevreyi değiştirerek ekonomik faaliyetleri etkilemiştir.", ["Doğal çevre insanı hiç etkilememiştir.", "Baraj doğal bir unsurdur.", "Tarım faaliyetleri azalmıştır."], "GAP bölgesi bunun örneğidir."),
          ("Türkiye'nin Türk devletlerinden öğrencilere burs vermesi hangi amaca hizmet eder?", "Kardeş ülkelerle kültürel ve eğitim bağlarını güçlendirmeye", ["Ticareti engellemeye", "Türkçeyi unutturmaya", "Nüfusu azaltmaya"], "Eğitim iş birliği kardeşlik bağlarını güçlendirir.")])
K[2] = {
 'kolay': uret(K2_K + [gs(DB, "“{x}” nasıl bir unsurdur?", ekstra=["ekonomik unsur", "siyasi unsur"]), tn(BL, "“{t}”<br>Bu özellikler hangi yöreye aittir?", 'bl'), gs(TD, "“{x}” için hangisi doğrudur?", 'td', ekstra=["Avrupa Birliği üyesi", "Güney Amerika ülkesi"]), dogru_s(S2, DS("Doğa ve insan"))], 15, tavan=4),
 'zor': uret(K2_Z + [kv(BL, "{k} için hangisi söylenebilir?", 'bl2'), tn(KR, "“{t}” hangi kuruluşun görevidir?", 'kr'), gh(TD, "Aşağıdakilerden hangisi bir {g}dir?".replace("{g}dir", "{g} olarak gösterilebilir"), ad='td2'), dogru_s(S2, YS("Doğa ve insan, Türk dünyası"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [kv(KR, "{k} hangi alanda çalışır?", 'kr2'), gh(DB, "Aşağıdakilerden hangisi {g} değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), gh(TD, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='tdd')], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Başlangıç meridyeni hangi şehrin yakınından geçer?", "Londra", ["Paris", "İstanbul", "Roma"], "Greenwich, Londra yakınındadır."),
                  ("Hangisi doğal bir unsurdur?", "Akarsu", ["Köprü", "Fabrika", "Liman"], "Akarsu doğaldır.")]) +
               [kita_s, yari_s, tn(F1, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(DB, "“{x}” hangi gruptadır?", 'dbU', ekstra=["ekonomik unsur", "siyasi unsur"]), tn(BL, "“{t}” Bu özellikler hangi yöreye aittir?", 'blU')], 20, tavan=4),
 'zor': uret(L([("Doğu Anadolu'da yaz aylarında yaylalara çıkılmasının temel nedeni nedir?", "Yaylalardaki gür otlaklarda hayvan otlatmak", ["Deniz turizmi yapmak", "Pamuk hasadı yapmak", "Kışın sıcaktan kaçmak"], "Doğu Anadolu'da yaylacılık hayvancılıkla ilgilidir."),
                 ("Türkiye'nin üç tarafının denizlerle çevrili olması hangi ekonomik faaliyeti doğrudan destekler?", "Balıkçılık ve deniz ticareti", ["Madencilik", "Ormancılık", "Hayvancılık"], "Denizler balıkçılık, ulaşım ve turizm imkânı sunar.")]) + [konum_s, kita_s, yari_s, tn(KR, "“{t}” Bu görev hangi kuruluşa aittir?", 'krU'), gh(TD, "Hangisi {g} olarak gösterilebilir?", ad='tdU'), kv(F1, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Evimiz Dünya ünitesiyle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=3),
 'cokzor': uret(L([("Türkiye'nin doğusu ile batısı arasında yaklaşık 76 dakika zaman farkı olmasının nedeni nedir?", "Türkiye'nin 19 meridyen aralığında yer alması", ["Türkiye'nin 6 paralel aralığında yer alması", "Türkiye'nin üç tarafının denizlerle çevrili olması", "Türkiye'nin dağlık olması"], "Her meridyen arası 4 dakikadır.")]) +
                [konum_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(TD, "Hangisi {g} sayılmaz?", degil=True, ad='tdUd'), gh(DB, "Hangisi {g} sayılmaz?", degil=True, ad='dbUd'), dogru_s(SU, YS("Evimiz Dünya"), yanlis=True)], 20, tavan=4),
}
