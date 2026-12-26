# 6. sınıf Türkçe · 5. ünite: Bilim ve Teknoloji
# K1 Cümlede anlam (öneri, eleştiri, varsayım, tahmin, koşul) · K2 Edat, bağlaç, ünlem
K = {}

# ---------------- K1 ----------------
CA = [("Gözlerin yorulmasın diye ekranın parlaklığını azaltabilirsin.", "Öneri"), ("Daha iyi öğrenmek için ders sonunda kısa özetler çıkarmalısın.", "Öneri"),
      ("Bu kitabı sen de okumalısın; çok seveceğine eminim.", "Öneri"), ("Fotoğraflarını kaybetmemek için onları düzenli olarak yedekle.", "Öneri"), ("Uyumadan önce telefonunu başka bir odaya bırakmayı dene.", "Öneri"),
      ("Filmin görüntüleri etkileyiciydi ama konusu çok zayıftı.", "Eleştiri"), ("Yazarın dili akıcı, ancak karakterleri yeterince işlenmemiş.", "Eleştiri"),
      ("Bu oyunun grafikleri harika, fakat çok sık reklam çıkıyor.", "Eleştiri"), ("Sergideki eserler özgündü; düzenlemesi de oldukça başarılıydı.", "Eleştiri"), ("Uygulamanın menüleri karışık, aradığımı bulmak çok zor.", "Eleştiri"),
      ("Diyelim ki bir gün bütün elektrikler kesildi.", "Varsayım"), ("Farz edelim ki Ay'da bir okul açıldı.", "Varsayım"), ("Tut ki zamanda yolculuk yapabiliyoruz.", "Varsayım"),
      ("Varsayalım ki bütün robotlar bir gün tatile çıktı.", "Varsayım"), ("Kabul edelim ki dünyada hiç kâğıt kalmadı.", "Varsayım"),
      ("Herhalde yarın kar yağacak.", "Tahmin"), ("Bu takım galiba şampiyon olacak.", "Tahmin"), ("Sanırım toplantı geç bitecek.", "Tahmin"), ("Önümüzdeki yıllarda uçan arabalar yaygınlaşabilir.", "Tahmin"),
      ("Bu gidişle proje zamanında biter gibi görünüyor.", "Tahmin"),
      ("Erken çıkarsak treni yakalarız.", "Koşul"), ("Düzenli çalışırsan başarılı olursun.", "Koşul"), ("Hava güzel olursa pikniğe gideriz.", "Koşul"),
      ("Şifreni kimseyle paylaşmazsan hesabın güvende kalır.", "Koşul"), ("Robotun pili dolarsa yeniden hareket eder.", "Koşul")]
CA_K = ["Öneri", "Eleştiri", "Varsayım", "Tahmin", "Koşul"]
F1 = [("Öneri", "Bir sorunun çözümü için yol gösteren cümle"), ("Eleştiri", "Bir eser ya da durumun olumlu ve olumsuz yönlerini değerlendiren cümle"),
      ("Varsayım", "Bir şeyi gerçekmiş gibi kabul ederek düşünen cümle"), ("Tahmin", "Geleceğe yönelik olasılık bildiren cümle"), ("Koşul", "Bir yargının gerçekleşmesini başka bir şarta bağlayan cümle"),
      ("Nesnel yargı", "Kişiden kişiye değişmeyen, kanıtlanabilen yargı"), ("Öznel yargı", "Kişinin duygu ve görüşlerini yansıtan, kişiden kişiye değişebilen yargı")]
NO = [("Su deniz seviyesinde 100 °C'de kaynar.", "Nesnel yargı"), ("Dünya, Güneş'in çevresinde döner.", "Nesnel yargı"), ("Bu bilgisayarın belleği 16 GB'dır.", "Nesnel yargı"),
      ("Ankara Türkiye'nin başkentidir.", "Nesnel yargı"), ("İnsan vücudunda 206 kemik bulunur.", "Nesnel yargı"),
      ("Bu telefon dünyanın en güzel telefonu.", "Öznel yargı"), ("Bilim kurgu filmleri çok sürükleyicidir.", "Öznel yargı"), ("Yapay zekâ insanları tembelleştiriyor.", "Öznel yargı"),
      ("Matematik en eğlenceli derstir.", "Öznel yargı"), ("Robotların sesi çok sevimsiz.", "Öznel yargı")]
S1 = [("Eleştiri yalnızca olumsuz yönleri dile getirir.", False, "olumlu yönler de söylenebilir"), ("“Galiba yarın yağmur yağar.” cümlesi tahmin bildirir.", True, ""),
      ("“Diyelim ki, farz edelim ki” sözleri varsayım bildirir.", True, ""), ("Bilimsel metinlerde genellikle nesnel yargılar kullanılır.", True, ""), ("Koşul cümlelerinde genellikle “-se/-sa” eki bulunur.", True, ""),
      ("Öneri cümleleri bir sorunun çözümü için yol gösterir.", True, ""), ("“Herhalde, sanırım, galiba” sözleri varsayım bildirir.", False, "tahmin bildirir"),
      ("Öznel yargılar kanıtlanabilir.", False, "kişiden kişiye değişir, kanıtlanamaz"), ("“Yapay zekâ artık resim de çizebiliyor.” cümlesinden daha önce çizemediği anlamı çıkar.", True, ""),
      ("Tahmin ile varsayım aynı anlamdadır.", False, "tahmin geleceğe yönelik kestirim, varsayım gerçekmiş gibi kabuldür")]
K1_K = L([
 ("“Diyelim ki” sözüyle başlayan cümleler genellikle hangi anlamı taşır?", "Varsayım", ["Tahmin", "Öneri", "Eleştiri"], "Diyelim ki = gerçekmiş gibi kabul edelim."),
 ("Hangi sözcük tahmin anlamı katar?", "galiba", ["çünkü", "diyelim ki", "ama"], "Galiba olasılık bildirir."),
 ("Koşul cümlelerinde en çok hangi ek kullanılır?", "-se/-sa", ["-ken", "-ince", "-ip"], "Çalışırsan, gelirse…"),
])
K1_Z = L([
 ("“Bu robotun tasarımı çok yaratıcı ama pili çabuk bitiyor.” cümlesinde yapılan eleştiri için hangisi söylenebilir?", "Hem olumlu hem olumsuz yön belirtilmiştir.", ["Yalnızca olumsuz yön belirtilmiştir.", "Yalnızca olumlu yön belirtilmiştir.", "Eleştiri yapılmamıştır."], "Yaratıcı (olumlu), pil (olumsuz)."),
 ("“Yapay zekâ <b>artık</b> şarkı da besteleyebiliyor.” cümlesinden hangi örtük anlam çıkarılabilir?", "Yapay zekâ daha önce şarkı besteleyemiyordu.", ["Yapay zekâ şarkı sevmez.", "Yapay zekâ hiçbir zaman beste yapamaz.", "Şarkıları yalnız insanlar besteler."], "“Artık” önceki durumun değiştiğini gösterir."),
 ("Hangi cümlede hem koşul hem öneri anlamı vardır?", "Gözlerin yanıyorsa bilgisayara biraz ara vermelisin.", ["Gözlerin yanıyor.", "Bilgisayar gözleri yorar.", "Yarın göz doktoruna gideceğim."], "-sa (koşul), -malısın (öneri)."),
])
K1_C = L([
 ("I. Diyelim ki internet bir hafta kesildi.<br>II. Bence teknoloji hayatımızı kolaylaştırıyor.<br>III. Dünya'nın uydusu Ay'dır.<br>IV. Galiba bu yaz çok sıcak geçecek.<br>Numaralı cümleler sırasıyla hangi anlamları taşır?", "Varsayım – öznel yargı – nesnel yargı – tahmin", ["Tahmin – nesnel yargı – öznel yargı – varsayım", "Varsayım – nesnel yargı – öznel yargı – tahmin", "Koşul – öznel yargı – nesnel yargı – öneri"], "Her cümlenin ipucu sözcüğüne bakılır."),
 ("Bir bilim insanı “Bu ilacın etkisi henüz kanıtlanmadı; deneyler sürerse birkaç yıl içinde sonuç alabiliriz.” diyor. Bu cümlelerde hangi anlamlar vardır?", "Nesnel bilgi, koşul ve tahmin", ["Öneri ve eleştiri", "Varsayım ve öneri", "Yalnızca eleştiri"], "Henüz kanıtlanmadı (nesnel), sürerse (koşul), alabiliriz (tahmin)."),
 ("Hangisi eleştiri cümlesi değildir?", "Kitap yarın kütüphaneye gelecek.", ["Kitabın kapağı çok sade ama içeriği zengin.", "Yazar olayları çok uzatmış.", "Romandaki karakterler çok inandırıcı."], "Bu cümle bir değerlendirme içermez; bilgi verir."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(CA, ["“{x}” cümlesi hangi anlamı taşır?"], CA_K), tanim_s(F1, bol=(0, 5)), dogru_s(S1, DS("Cümlede anlam"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(CA, ["“{x}” cümlesinde hangi anlam öne çıkar?"], CA_K, ad='tur2'), tur_s(NO, ["“{x}” cümlesi nasıl bir yargı bildirir?"], ["Nesnel yargı", "Öznel yargı", "Varsayım", "Öneri"]),
                     bul_s(CA, ["Hangi cümle {k} bildirir?"], {k: kucuk1(k) for k in CA_K}), kavram_s(F1, bol=(3, None)), dogru_s(S1, YS("Cümlede anlam"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(CA, ["Hangi cümle {k} bildirmez?"], {k: kucuk1(k) for k in CA_K}, degil=True, ad='buld'), bul_s(NO, ["Hangisi {k} bildiren bir cümledir?"], {"Nesnel yargı": "nesnel bir yargı", "Öznel yargı": "öznel bir yargı"}),
                        oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Edat, bağlaç, ünlem ----------------
ED = [("Robot, insan <b>gibi</b> yürüyebiliyor.", "Edat"), ("Bu çizimi senin <b>için</b> yaptım.", "Edat"), ("Sabahtan <b>beri</b> kod yazıyor.", "Edat"), ("Bana <b>göre</b> bu en güzel tasarım.", "Edat"),
      ("Akşama <b>kadar</b> deney yaptık.", "Edat"), ("Yağmura <b>rağmen</b> maç oynandı.", "Edat"), ("Babam bizi araba <b>ile</b> okula bıraktı.", "Edat"), ("Kuşlar güneye <b>doğru</b> uçuyor.", "Edat"),
      ("Bilgisayar <b>ve</b> tablet masada duruyordu.", "Bağlaç"), ("Çok çalıştı <b>ama</b> projeyi yetiştiremedi.", "Bağlaç"), ("Erken yattım <b>çünkü</b> yarın sınav var.", "Bağlaç"),
      ("Çay <b>ya da</b> süt içebilirsin.", "Bağlaç"), ("Ali <b>ile</b> Ayşe sahneye çıktı.", "Bağlaç"), ("Sen <b>de</b> bizimle gel.", "Bağlaç"), ("Hava soğuktu <b>fakat</b> herkes bahçedeydi.", "Bağlaç"),
      ("<b>Eyvah</b>, dosyayı silmişim!", "Ünlem"), ("<b>Yaşasın</b>, robotumuz çalıştı!", "Ünlem"), ("<b>Of</b>, bu bilgisayar çok yavaş!", "Ünlem"), ("<b>Hey</b>, buraya bak!", "Ünlem"),
      ("<b>Ah</b>, keşke daha erken gelseydin!", "Ünlem"), ("<b>İmdat</b>, biri yardım etsin!", "Ünlem")]
ED_K = ["Edat", "Bağlaç", "Ünlem", "Zamir"]
ILE = [("Kediyle köpek bahçede oynuyor.", "Bağlaç"), ("Ahmet ile Mehmet aynı sınıfta.", "Bağlaç"), ("Elma ile armut aldım.", "Bağlaç"), ("Öğretmenimizle müdürümüz törene katıldı.", "Bağlaç"),
       ("Uçakla İzmir'e gittik.", "Edat"), ("Bu resmi fırçayla çizdim.", "Edat"), ("Kaşıkla çorba içti.", "Edat"), ("Arkadaşımla sinemaya gittim.", "Edat"), ("Kapıyı anahtarla açtı.", "Edat")]
EG = {"Edat": ["gibi", "için", "kadar", "göre", "rağmen", "beri", "dolayı", "karşı"], "Bağlaç": ["ve", "ama", "fakat", "çünkü", "ya da", "veya", "ancak", "hem…hem"], "Ünlem": ["eyvah", "yaşasın", "of", "aferin", "hey", "imdat", "ah"]}
F2 = [("Edat", "Tek başına anlamı olmayan, kendinden önceki sözcükle anlam kazanan sözcük"), ("Bağlaç", "Eş görevli sözcükleri ya da cümleleri birbirine bağlayan sözcük"),
      ("Ünlem", "Sevinç, korku, şaşkınlık gibi duyguları ya da seslenmeyi anlatan sözcük"), ("Zamir", "İsmin yerini tutan sözcük"), ("Sıfat", "İsmin önüne gelip onu niteleyen ya da belirten sözcük")]
S2 = [("Edatlar tek başına anlamı olmayan sözcüklerdir.", True, ""), ("“Çünkü” bir edattır.", False, "bağlaçtır"), ("“Aferin” bir ünlemdir.", True, ""),
      ("“ile” yerine “ve” getirilebiliyorsa bağlaçtır.", True, ""), ("Ünlemlerden sonra genellikle ünlem işareti ya da virgül konur.", True, ""), ("“Gibi” bir bağlaçtır.", False, "edattır"),
      ("Bağlaçlar eş görevli sözcükleri ya da cümleleri bağlar.", True, ""), ("“Kalemle yazdı.” cümlesinde “-le” bağlaçtır.", False, "“ve” getirilemediği için edattır"),
      ("“Hem…hem” bir bağlaçtır.", True, ""), ("Ünlemler yalnızca sevinç bildirir.", False, "korku, şaşkınlık, acı gibi duyguları da bildirir")]
K2_K = L([
 ("Aşağıdakilerden hangisi bir bağlaçtır?", "veya", ["gibi", "için", "eyvah"], "Veya bağlaçtır."),
 ("Aşağıdakilerden hangisi bir edattır?", "kadar", ["ve", "ama", "of"], "Kadar edattır."),
 ("Ünlemlerden sonra hangi noktalama işareti kullanılır?", "Ünlem işareti ya da virgül", ["Noktalı virgül", "İki nokta", "Soru işareti"], "Eyvah! / Eyvah, …"),
])
K2_Z = L([
 ("“Hem ders çalıştı hem de oyun oynadı.” cümlesindeki bağlaç hangisidir?", "hem…hem de", ["ders", "oyun", "çalıştı"], "Hem…hem de iki cümleyi bağlar."),
 ("“Senin kadar hızlı koşamam.” cümlesindeki “kadar” sözcüğünün görevi nedir?", "Edat (karşılaştırma)", ["Bağlaç", "Ünlem", "Sıfat"], "Kadar edatı eşitlik/karşılaştırma bildirir."),
 ("Hangi cümlede “de” bağlaç olarak kullanılmıştır?", "Kardeşim de geziye katıldı.", ["Kitaplar masada duruyor.", "Sınıfta kimse yoktu.", "Evde oturduk."], "Bağlaç olan “de” ayrı yazılır."),
])
K2_C = L([
 ("“Eyvah, telefonumun şarjı bittiği için kapandı ama yedek şarj aletim de yanımda değil!” cümlesinde aşağıdakilerden hangisi yoktur?", "Soru sıfatı", ["Ünlem", "Edat", "Bağlaç"], "Eyvah (ünlem), için (edat), ama/de (bağlaç)."),
 ("I. Annemle babam markete gitti.<br>II. Bu çizimi kalemle yaptım.<br>III. Kardeşimle oynadık.<br>IV. Elma ile portakal aldım.<br>Hangilerinde “ile” bağlaç görevindedir?", "I ve IV", ["II ve III", "I ve II", "III ve IV"], "“Ve” getirilebilenler bağlaçtır: annem ve babam, elma ve portakal."),
 ("“Sabahtan beri çalışıyor ama ödevini bitiremedi; çünkü konu çok zordu.” cümlesindeki edat ve bağlaç sayısı hangisidir?", "1 edat, 2 bağlaç", ["2 edat, 1 bağlaç", "3 bağlaç", "3 edat"], "Beri (edat), ama ve çünkü (bağlaç)."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(ED, ["“{x}” cümlesinde koyu yazılan sözcüğün türü nedir?"], ED_K), grup_s(EG, ["“{x}” hangi sözcük türüne girer?"], ekstra=["Zamir", "Sıfat"]), tanim_s(F2, ["“{t}” Bu tanım hangi sözcük türüne aittir?"], bol=(0, 3)), dogru_s(S2, DS("Edat, bağlaç ve ünlem"))], 15, tavan=3),
 'zor': uret(K2_Z + [tur_s(ED, ["“{x}” cümlesinde koyu yazılan sözcük hangisidir?"], ED_K, ad='tur2'), tur_s(ILE, ["“{x}” cümlesinde “ile” (-le/-la) hangi görevdedir?"], ["Bağlaç", "Edat", "Ünlem", "Zamir"]),
                     bul_s(ED, ["Hangi cümlede koyu yazılan sözcük {k}?"], {"Edat": "edattır", "Bağlaç": "bağlaçtır", "Ünlem": "ünlemdir"}), dogru_s(S2, YS("Edat, bağlaç ve ünlem"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(ILE, ["Hangi cümlede “ile” {k} olarak kullanılmıştır?"], {"Bağlaç": "bağlaç", "Edat": "edat"}, ad='bulile'), bul_s(ED, ["Hangi cümlede koyu yazılan sözcük {k} değildir?"], {"Edat": "edat", "Bağlaç": "bağlaç", "Ünlem": "ünlem"}, degil=True, ad='buld'),
                        oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Sanırım yarın okul tatil olacak.” cümlesi hangi anlamı taşır?", "Tahmin", ["Varsayım", "Öneri", "Eleştiri"], "Sanırım olasılık bildirir."),
   ("Hangisi bir ünlemdir?", "Vay", ["Ve", "Veya", "Gibi"], "Vay şaşkınlık bildiren bir ünlemdir."),
   ("“Kitap okumak istiyorsan önce telefonunu kapat.” cümlesinde hangi anlam vardır?", "Öneri", ["Eleştiri", "Varsayım", "Tahmin"], "Yol gösterilmiştir."),
   ("“Ama, fakat, ancak” sözcükleri hangi türdendir?", "Bağlaç", ["Edat", "Ünlem", "Zamir"], "Karşıtlık bağlaçlarıdır."),
   ("Bir eserin olumlu ve olumsuz yönlerini değerlendiren cümleye ne denir?", "Eleştiri", ["Tahmin", "Varsayım", "Koşul"], "Eleştiri."),
   ("“Dün gece saat 3'e kadar uyumadım.” cümlesinde edat hangisidir?", "kadar", ["dün", "gece", "uyumadım"], "Kadar edattır."),
   ("Kanıtlanabilen, kişiden kişiye değişmeyen yargıya ne denir?", "Nesnel yargı", ["Öznel yargı", "Varsayım", "Tahmin"], "Nesnel yargı."),
   ("Hangi cümlede bağlaç vardır?", "Kalem ve defter aldım.", ["Kalem aldım.", "Defter aldım.", "Kırtasiyeye gittim."], "Ve bağlaçtır."),
   ("“Tut ki uçabiliyorsun.” cümlesi hangi anlamı taşır?", "Varsayım", ["Tahmin", "Koşul", "Öneri"], "Tut ki = farz et ki."),
   ("Hangi cümle öznel bir yargı bildirir?", "Bu bilim kurgu filmi çok sıkıcı.", ["Film iki saat sürüyor.", "Film 2024'te çekildi.", "Filmde üç oyuncu var."], "Sıkıcılık kişiden kişiye değişir."),
 ]) + [tur_s(CA, ["“{x}” cümlesinin anlamı nedir?"], CA_K, ad='turU'), tur_s(ED, ["“{x}” cümlesindeki koyu yazılan sözcük hangi türdendir?"], ED_K, ad='turU'), grup_s(EG, ["“{x}” sözcüğü hangi türdendir?"], ekstra=["Zamir", "Sıfat"]), dogru_s(SU, DS("Cümlede anlam ve sözcük türleri"))], 20, tavan=3),
 'zor': uret(L([
   ("“Bu uygulama çok kullanışlı; yine de gizlilik ayarları daha anlaşılır olmalı.” cümlesinde hangi anlamlar vardır?", "Eleştiri ve öneri", ["Tahmin ve varsayım", "Koşul ve tahmin", "Varsayım ve eleştiri"], "Kullanışlı (olumlu eleştiri), daha anlaşılır olmalı (öneri)."),
   ("Hangi cümlede “için” sözcüğü amaç bildirir?", "Sınavı kazanmak için çok çalıştı.", ["Senin için bir hediye aldım.", "Hastalığı için okula gelemedi.", "Bu iş için iki gün gerekir."], "Kazanmak için: amaç."),
   ("“Galiba robot bozuldu, yoksa çoktan eve dönmüştü.” cümlesinde hangi anlam vardır?", "Tahmin", ["Öneri", "Varsayım", "Eleştiri"], "Galiba olasılık bildirir."),
   ("“Ya sen gel ya ben geleyim.” cümlesindeki bağlaç hangisidir?", "ya…ya", ["sen", "ben", "gel"], "Ya…ya seçme bildiren bağlaçtır."),
   ("Bilimsel bir makalede aşağıdaki cümlelerden hangisinin bulunması en uygun değildir?", "Bence bu buluş dünyanın en harika buluşu.", ["Deney üç kez tekrarlandı.", "Sonuçlar tabloda gösterilmiştir.", "Örneklem 200 öğrenciden oluşmaktadır."], "Bilimsel metinler nesnel olmalıdır."),
   ("“Ah, keşke o gün oraya gitmeseydim!” cümlesindeki ünlem hangi duyguyu yansıtır?", "Pişmanlık", ["Sevinç", "Şaşkınlık", "Korku"], "Keşke … pişmanlık."),
 ]) + [tur_s(NO, ["“{x}” yargısı nasıl bir yargıdır?"], ["Nesnel yargı", "Öznel yargı", "Varsayım", "Öneri"], ad='turU'), tur_s(ILE, ["“{x}” cümlesindeki “ile”nin görevi nedir?"], ["Bağlaç", "Edat", "Ünlem", "Zamir"], ad='turU'),
       bul_s(CA, ["Hangi cümlede {k} anlamı vardır?"], {k: kucuk1(k) for k in CA_K}, ad='bulU'), bul_s(ED, ["Hangi cümlede koyu yazılan sözcük {k}?"], {"Edat": "edattır", "Bağlaç": "bağlaçtır", "Ünlem": "ünlemdir"}, ad='bulU'),
       dogru_s(SU, YS("Cümlede anlam ve sözcük türleri"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("“Farz edelim ki yarın bütün ekranlar karardı. Bence insanlar ilk gün panik yapar ama sonra kitaplara döner; belki de bu iyi olur.” Bu metinde hangisi yoktur?", "Koşul", ["Varsayım", "Öznel yargı", "Tahmin"], "Farz edelim (varsayım), bence (öznel), belki (tahmin)."),
   ("“Yaşasın, uzay gemisi için yaptığımız model hem sağlam hem de hafif oldu!” cümlesinde sırasıyla hangi sözcük türleri bulunur?", "Ünlem – edat – bağlaç", ["Edat – ünlem – bağlaç", "Bağlaç – edat – ünlem", "Ünlem – bağlaç – edat"], "Yaşasın (ünlem), için (edat), hem…hem de (bağlaç)."),
   ("Bir öğrencinin yazdığı “Telefonlar çok gereksiz.” cümlesini nesnel bir yargıya dönüştürmek için hangisi yazılmalıdır?", "Türkiye'de 12-15 yaş arası öğrencilerin çoğu günde iki saatten fazla telefon kullanıyor.", ["Telefonlar bence çok sıkıcı.", "Telefonlar çok güzel.", "Telefon kullanan herkes tembeldir."], "Ölçülebilir, kanıtlanabilir bilgi nesneldir."),
   ("“Sana göre bu proje başarılı mı, yoksa daha çalışmamız mı gerekir?” cümlesinde hangi sözcük türleri vardır?", "Edat ve bağlaç", ["Ünlem ve edat", "Yalnızca ünlem", "Yalnızca edat"], "Göre (edat), yoksa (bağlaç)."),
 ]) + [bul_s(CA, ["Hangi cümlede {k} anlamı bulunmaz?"], {k: kucuk1(k) for k in CA_K}, degil=True, ad='bulUd'), bul_s(ILE, ["Hangi cümlede “ile” {k} görevinde kullanılmıştır?"], {"Bağlaç": "bağlaç", "Edat": "edat"}, ad='bulUile'),
       bul_s(NO, ["Hangisi {k} değildir?"], {"Nesnel yargı": "nesnel bir yargı", "Öznel yargı": "öznel bir yargı"}, degil=True, ad='bulUd'), oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
