# 8. sınıf Türkçe · 6. ünite: Duygular
# K1 Başlık bulma ve ana duygu · K2 Yazım kuralları
K = {}

# ---------------- K1 ----------------
AD = [("Uzaklarda kaldı köyüm, kaldı annemin sesi / Her gece rüyamda yine o kapının önündeyim.", "Özlem"), ("Kalabalıklar içinde tek başıma yürürüm / Kimse sormaz hâlimi, kimse bilmez derdimi.", "Yalnızlık"),
      ("Karanlık ne kadar uzun sürse de sabah mutlaka gelir / Yeniden açacak çiçekler, yeniden gülecek yüzler.", "Umut"), ("Seni görünce güneş doğar içime / Sözlerin bahar gibi ısıtır yüreğimi.", "Sevgi"),
      ("Sararmış yapraklar düşer birer birer / Gidenler dönmez, kalanlar hep bekler.", "Hüzün"), ("Bayrağım dalgalandıkça göklerde / Göğsüm kabarır, başım dik durur her yerde.", "Gurur"),
      ("Gurbette bir ömür geçti, yollarım hep sılaya döner / Annemin ekmeğinin kokusu hâlâ burnumda tüter.", "Özlem"), ("Ne bir dost var yanımda ne bir ses / Dört duvar arasında bekliyorum bir nefes.", "Yalnızlık"),
      ("Kış ne kadar sert olsa da toprak bilir baharı / Tohum sabırla bekler, filizlenecek yarını.", "Umut"), ("Ezan sesleri yükselirken minarelerden / Yurdumun her taşına bağlıyım derinden.", "Vatan sevgisi")]
AD_K = ["Özlem", "Yalnızlık", "Umut", "Sevgi", "Hüzün", "Gurur", "Vatan sevgisi"]
BS = [("Yaşlı ağaç yüz yıldır köy meydanında duruyordu. Gölgesinde çocuklar oynamış, gençler sözleşmiş, yaşlılar dinlenmişti. Köyün bütün hatıraları onun dallarına sinmişti.", "Köyün Hafızası: Yaşlı Ağaç"),
      ("Arıların çiçekten çiçeğe uçarak polen taşıması, bitkilerin çoğalmasını sağlar. Arılar olmasaydı pek çok meyve ve sebze yetişmezdi. Bu yüzden arıları korumak, besin kaynaklarımızı korumaktır.", "Arılar ve Besin Güvenliği"),
      ("Dedem her akşam radyonun başına geçer, eski türküleri dinlerdi. Türküler çalarken gözleri dalar, gençliğine giderdi. O anlarda evde kimse konuşmaz, herkes dedemle birlikte geçmişe yolculuk ederdi.", "Dedemin Türküleri"),
      ("Spor yapan insanlar daha mutlu ve enerjik olur. Düzenli egzersiz, stresi azaltır, uykuyu düzenler. Üstelik spor, insanlara takım ruhunu ve dayanışmayı da öğretir.", "Sporun Faydaları"),
      ("İlk kez denizi gördüğümde nefesim kesildi. Uçsuz bucaksız mavilik, köpüren dalgalar ve tuzlu rüzgâr… O gün anladım ki doğa, insanın en büyük öğretmeniydi.", "Denizle İlk Karşılaşma"),
      ("Kardeşim bisiklete binmeyi öğrenmek için günlerce uğraştı. Defalarca düştü, dizlerini yaraladı ama vazgeçmedi. Sonunda bir sabah, pedalları çevirip sokağın sonuna kadar gitti.", "Vazgeçmeyen Kardeşim"),
      ("Göç eden kuşlar her sonbahar binlerce kilometre yol kat eder. Yönlerini Güneş'e, yıldızlara ve Dünya'nın manyetik alanına bakarak bulurlar. Bu yolculuk, doğanın en büyük mucizelerinden biridir.", "Kuşların Büyük Yolculuğu"),
      ("Okulumuzun kütüphanesi küçük ama çok değerlidir. Rafların arasında dolaşırken farklı dünyalara kapı açılır. Teneffüslerde orada bir kitap sayfası çevirmek, en sevdiğim etkinliktir.", "Küçük Kütüphanenin Büyük Dünyası"),
      ("Mahallemizin bakkalı Hasan Amca, kırk yıldır aynı dükkânda çalışıyor. Herkesi adıyla tanır, parası olmayana veresiye verir. Onun dükkânı, mahallenin buluşma noktasıdır.", "Mahallenin Bakkalı")]
BSK = {"bs1": "Bu metne en uygun başlık hangisidir?", "bs2": "Bu metnin başlığı aşağıdakilerden hangisi olabilir?", "bs3": "Metnin bütününü en iyi karşılayan başlık hangisidir?",
       "bs4": "Bu metne başlık olarak hangisi seçilmelidir?", "bs5": "Metnin konusunu kısa ve dikkat çekici biçimde yansıtan başlık hangisidir?", "bs6": "Aşağıdakilerden hangisi bu metnin başlığı olmaya en uygundur?"}
def bsf(ad):
  def bs_s(R):
    p, b = R.choice(_bos(BS, lambda x: (ad, x[1]))); KUL.add((ad, b))
    return q(f"{p}<br>" + BSK[ad], b, sec(R, b, [y for _, y in BS if y != b]), f"Başlık metnin bütününü karşılamalıdır: {b}.")
  return bs_s
S1 = [("Başlık metnin konusunu ya da ana fikrini yansıtır.", True, ""), ("Metnin yalnızca bir bölümünü karşılayan başlık uygundur.", False, "bütün metni karşılamalıdır"), ("Şiirlerde ana duygu aranır.", True, ""),
      ("Ana duygu, metinde bir kez geçen kelimeyle belirlenir.", False, "tekrar eden duyguya bakılır"), ("Başlık kısa ve dikkat çekici olmalıdır.", True, ""), ("Özlem, yalnızlık, umut birer duygudur.", True, ""),
      ("Başlık seçenekleri bütün metinle karşılaştırılmalıdır.", True, ""), ("Ana duygu ile konu her zaman aynıdır.", False, "konu neyin anlatıldığıdır; ana duygu metnin uyandırdığı duygudur"), ("Anahtar kelimeleri işaretlemek ana duyguyu bulmaya yardımcı olur.", True, ""),
      ("Bir metnin başlığı mutlaka metnin ilk cümlesidir.", False, "metnin bütününü yansıtan kısa bir ifadedir"),
      ("Ana duygu yalnızca şiirlerde bulunur.", False, "duygu yüklü düz yazılarda da aranır"), ("Uzun başlık her zaman daha uygundur.", False, "başlık kısa ve öz olmalıdır"), ("Hüzün ve umut aynı metinde ana duygu olarak birlikte aranır.", False, "metinde baskın olan tek duygu aranır"), ("Başlık okurun ilgisini çekmelidir.", True, "")]
K1_C = L([("“Okul bahçesindeki çınar kesildiğinde hepimiz bir şey kaybettik. Teneffüslerde gölgesinde oturur, dallarına kuşları sayardık. Şimdi orada boş bir alan var ve sanki bahçe sessizleşti.” Bu metinde baskın olan duygu ve en uygun başlık hangisidir?", "Hüzün – Çınarsız Bahçe", ["Umut – Yeni Bahçemiz", "Gurur – Okulumuzun Başarısı", "Sevinç – Teneffüs Zamanı"], "Kayıp ve sessizlik hüzün uyandırır."),
          ("“Annem uzaktaydı ama her mektubu bir bahar gibi gelirdi. Satırlarında sesini duyar, kokusunu hissederdim. Mektupları yastığımın altına koyar, onunla birlikte uyurdum.” Bu metnin ana duygusu hangisidir?", "Özlem", ["Korku", "Öfke", "Kıskançlık"], "Uzaktaki anneye duyulan özlem.")])
K[1] = {
 'kolay': uret([tur_s(AD, ["“{x}”<br>Bu dizelerde hangi duygu baskındır?"], AD_K, ad='ad'), bsf('bs1'), dogru_s(S1, DS("Başlık ve ana duygu"))], 15, tavan=5),
 'zor': uret([tur_s(AD, ["“{x}”<br>Şair bu dizelerde hangi duyguyu öne çıkarmıştır?"], AD_K, ad='ad2'), bsf('bs2'), dogru_s(S1, YS("Başlık ve ana duygu"), yanlis=True), oncul_s(S1), bul_s(AD, ["Aşağıdaki dizelerin hangisinde {k} duygusu baskındır?"], {k: k.lower() for k in AD_K}, ad='adb', cevap=["Özlem", "Yalnızlık", "Umut"])], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1, 4), dogru_s(S1, YS("Ana duygu"), yanlis=True), bul_s(AD, ["Aşağıdaki dizelerin hangisinde {k} duygusu yoktur?"], {k: k.lower() for k in AD_K}, ad='add', cevap=["Özlem", "Yalnızlık", "Umut", "Sevgi", "Hüzün"]), bsf('bs3')], 15, tavan=5),
}

# ---------------- K2 Yazım kuralları ----------------
YZ = [("Ankara'ya gittik.", "Doğru"), ("Atatürk'ün sözlerini okuduk.", "Doğru"), ("Türk Dil Kurumuna mektup yazdık.", "Doğru"), ("Sen de bizimle gel.", "Doğru"), ("Kitabı evde unuttum.", "Doğru"),
      ("Duydum ki gelmişsin.", "Doğru"), ("Masadaki kitap benim.", "Doğru"), ("Yarın gelecek misin?", "Doğru"), ("Bu konuda sabretmek gerek.", "Doğru"), ("Bize yardım etti.", "Doğru"),
      ("Her pazartesi toplanırız.", "Doğru"), ("29 Ekim 1923 Pazartesi günü Cumhuriyet ilan edildi.", "Doğru"), ("Bahçede iki yüz elli fidan var.", "Doğru"), ("Çalıkuşu'nu okudun mu?", "Doğru"),
      ("Ankaraya gittik.", "Yanlış"), ("Türk Dil Kurumu'na mektup yazdık.", "Yanlış"), ("Sende bizimle gel.", "Yanlış"), ("Kitabı ev de unuttum.", "Yanlış"), ("Duydumki gelmişsin.", "Yanlış"),
      ("Masada ki kitap benim.", "Yanlış"), ("Yarın gelecekmisin?", "Yanlış"), ("Bu konuda sabır etmek gerek.", "Yanlış"), ("Bize yardımetti.", "Yanlış"), ("Her Pazartesi toplanırız.", "Yanlış"),
      ("Bahçede ikiyüzelli fidan var.", "Yanlış"), ("atatürk'ün sözlerini okuduk.", "Yanlış")]
KU = [("Özel isimlere gelen çekim ekleri kesme işaretiyle ayrılır.", "Ankara'ya, Ayşe'nin"), ("Kurum adlarına gelen ekler kesmeyle ayrılmaz.", "Türk Dil Kurumuna"), ("Bağlaç olan “de/da” ayrı yazılır.", "Sen de gel."),
      ("Hâl eki olan “-de/-da” bitişik yazılır.", "Evde kaldım."), ("Bağlaç olan “ki” ayrı yazılır.", "Duydum ki gelmişsin."), ("Sıfat yapan “-ki” bitişik yazılır.", "Evdeki kitap"),
      ("Soru eki “mi” ayrı yazılır.", "Geldin mi?"), ("Sayılar ayrı yazılır.", "iki yüz elli üç"), ("Ses düşmesi olan “etmek, olmak” birleşikleri bitişik yazılır.", "sabretmek, kaybolmak")]
S2 = [("Bağlaç olan “de” cümleden çıkarıldığında anlam bozulmaz.", True, ""), ("Hâl eki olan “-de” ayrı yazılır.", False, "bitişik yazılır"), ("Soru eki “mi” ayrı yazılır.", True, ""),
      ("Kurum adlarına gelen ekler kesmeyle ayrılır.", False, "ayrılmaz: Türk Dil Kurumuna"), ("Belirli bir tarih bildiren ay ve gün adları büyük harfle başlar.", True, ""), ("Sayılar bitişik yazılır.", False, "ayrı yazılır"),
      ("“Evdeki” sözcüğündeki “-ki” bitişik yazılır.", True, ""), ("Özel isimlere gelen çekim ekleri kesmeyle ayrılır.", True, ""), ("“Yardım etmek” bitişik yazılır.", False, "ses düşmesi olmadığı için ayrı yazılır"),
      ("Cümleler büyük harfle başlar.", True, ""), ("Bağlaç olan “ki” bitişik yazılır.", False, "ayrı yazılır"), ("“Sabretmek” bitişik yazılır.", True, "")]
K2_K = L([("Hangi cümlede yazım yanlışı vardır?", "Bende seninle geleceğim.", ["Ben de seninle geleceğim.", "Kitap masada duruyor.", "Okulda yeni bir kulüp kuruldu."], "Bağlaç olan “de” ayrı yazılmalıdır.")])
K2_C = L([("“Annemde bu yıl Ankara'daki Türk Tarih Kurumu'nun düzenlediği toplantıya katılacakmış.” cümlesinde kaç yazım yanlışı vardır?", "2", ["1", "3", "Yok"], "“Annem de” ayrı yazılmalı; “Türk Tarih Kurumunun” kesmesiz yazılmalı."),
          ("Aşağıdakilerin hangisinde “de” hem bağlaç hem hâl eki olarak doğru yazılmıştır?", "Biz de akşam evde olacağız.", ["Bizde akşam ev de olacağız.", "Biz de akşam ev de olacağız.", "Bizde akşam evde olacağız."], "Bağlaç ayrı (biz de), hâl eki bitişik (evde).")])
K[2] = {
 'kolay': uret(K2_K + [kv(KU, "“{k}” kuralına uygun örnek hangisidir?", 'ku'), bul_s(YZ, ["Aşağıdaki cümlelerin hangisinde yazım yanlışı vardır?"], ad='yzy', cevap=["Yanlış"]), dogru_s(S2, DS("Yazım kuralları"))], 15, tavan=5),
 'zor': uret([bul_s(YZ, ["Aşağıdaki cümlelerin hangisinde yazım yanlışı yoktur?"], ad='yzd', cevap=["Doğru"]), tn(KU, "“{t}” örneği hangi kurala uygundur?", 'kut'), bul_s(YZ, ["Aşağıdaki cümlelerden hangisi yazım bakımından hatalıdır?"], ad='yzy2', cevap=["Yanlış"]), dogru_s(S2, YS("Yazım kuralları"), yanlis=True), oncul_s(S2)], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2, 4), dogru_s(S2, YS("Yazım"), yanlis=True), bul_s(YZ, ["Aşağıdaki cümlelerin hangisi yazım kurallarına uygun yazılmıştır?"], ad='yzd2', cevap=["Doğru"]), bul_s(YZ, ["Hangi cümlede yazım yanlışı yapılmıştır?"], ad='yzy3', cevap=["Yanlış"])], 15, tavan=4),
}

SU = S1 + S2 + [("“Yalnızlık” bir ana duygu olabilir.", True, ""), ("Yazım kurallarında kesme işareti yalnızca kurum adlarında kullanılır.", False, "özel isimlerde kullanılır; kurum adlarında kullanılmaz"), ("Başlık metnin ana fikrini yansıtabilir.", True, ""), ("“Evdeki” sözcüğü “evde ki” biçiminde yazılmalıdır.", False, "sıfat yapan -ki bitişik yazılır"),
                ("Gün adları her zaman büyük harfle başlar.", False, "yalnızca belirli tarih bildirince büyük yazılır"), ("“Geldin mi?” sorusunda “mi” bitişik yazılmalıdır.", False, "soru eki ayrı yazılır"),
                ("Ana duygu bulunurken yalnızca ilk dizeye bakılır.", False, "metnin bütününe ve tekrar eden duyguya bakılır"), ("“iki yüz elli” sayısı bitişik yazılır.", False, "sayılar ayrı yazılır")]
U = {
 'kolay': uret([tur_s(AD, ["Dizeler: “{x}”<br>Baskın duygu hangisidir?"], AD_K, ad='adU'), bsf('bs4'), bul_s(YZ, ["Aşağıdakilerden hangisinde bir yazım yanlışı yapılmıştır?"], ad="yzU", cevap=["Yanlış"]), kv(KU, "“{k}” kuralına örnek hangisidir?", 'kuU'), dogru_s(SU, DS("Duygular ünitesi"))], 20, tavan=4),
 'zor': uret([bsf('bs5'), bul_s(YZ, ["Hangi cümle yazım kurallarına uygundur?"], ad='yzdU', cevap=["Doğru"]), tn(KU, "“{t}” hangi kuralın örneğidir?", 'kutU'), oncul_s(SU), dogru_s(SU, YS("Duygular ünitesi"), yanlis=True), tur_s(AD, ["“{x}” dizelerinde öne çıkan duygu hangisidir?"], AD_K, ad='adU2')], 20, tavan=4),
 'cokzor': uret(L([("“Sende bilirsin ki bu şehirdeki her sokak bana annemi hatırlatır. Pazar günleri onunla yürüdüğümüz yollar hâlâ gözümün önünde.” Bu metinle ilgili hangisi doğrudur?", "Ana duygu özlemdir; “Sende” sözcüğü yanlış yazılmıştır.", ["Ana duygu öfkedir; yazım yanlışı yoktur.", "Ana duygu özlemdir; “şehirdeki” yanlış yazılmıştır.", "Ana duygu umuttur; “Pazar” küçük yazılmalıdır."], "Metnin ana duygusu özlemdir ve bağlaç olan “de” ayrı yazılmalıdır (Sen de). Son seçenekte “pazar” bilgisi doğru olsa da ana duygu umut değildir."),
                   ("“Saat 15.30'da Atatürk Kültür Merkezi'nde başlayacak konsere sende gelecekmisin?” cümlesinde hangi sözcükler yanlış yazılmıştır?", "Merkezi'nde, sende, gelecekmisin", ["15.30'da, Merkezi'nde", "Atatürk, konsere", "başlayacak, sende"], "Kurum adı ekleri kesmesiz (Merkezinde); bağlaç ayrı (sen de); soru eki ayrı (gelecek misin).")])
                + [bsf('bs6'), oncul_s(SU, 4), dogru_s(SU, YS("Başlık, duygu ve yazım"), yanlis=True), bul_s(YZ, ["Hangi cümlede yazım kurallarına uyulmuştur?"], ad='yzdU2', cevap=["Doğru"]), bul_s(YZ, ["Hangi cümle yazım bakımından hatalıdır?"], ad='yzyU2', cevap=["Yanlış"])], 20, tavan=4),
}
