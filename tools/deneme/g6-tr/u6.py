# 6. sınıf Türkçe · 6. ünite: Lider Ruhlar
# K1 Biyografi ve otobiyografi · K2 Noktalama ve yazım
K = {}

# ---------------- K1 ----------------
BIO = [("Mimar Sinan, 1490 yılı civarında Kayseri'nin Ağırnas köyünde doğdu. Gençliğinde orduya katıldı; seferlerde köprüler ve yapılar inşa ederek ustalığını gösterdi.", "Biyografi"),
       ("Aziz Sancar, 1946'da Mardin'in Savur ilçesinde doğdu. Tıp eğitiminin ardından DNA onarımı üzerine çalıştı ve 2015'te Nobel Kimya Ödülü'nü aldı.", "Biyografi"),
       ("Cahit Arf, 1910'da Selanik'te doğdu. Matematikteki buluşlarıyla dünyaca tanındı; adı bugün birçok matematik kavramında yaşıyor.", "Biyografi"),
       ("Halide Edib Adıvar, 1884'te İstanbul'da doğdu. Millî Mücadele yıllarında halkı bağımsızlık için yaptığı konuşmalarla etkiledi.", "Biyografi"),
       ("Ben 1975 yılında Rize'nin küçük bir köyünde doğdum. Çocukluğum çay bahçelerinde geçti; ilk kitabımı da dokuz yaşımdayken köy okulunun kütüphanesinde okudum.", "Otobiyografi"),
       ("1962'de Konya'da dünyaya geldim. Babam marangozdu; tahtaya biçim vermeyi ondan öğrendim. Mimar olmaya karar verdiğimde on beş yaşındaydım.", "Otobiyografi"),
       ("Hayatımın hikâyesini yazmaya karar verdiğimde önce doğduğum Trabzon'u, sonra yüzmeye başladığım ilk havuzu düşündüm. Olimpiyatlara giden yolum orada başladı.", "Otobiyografi"),
       ("O yaz dedemle çıktığımız yayla yolculuğunu hiç unutmadım. Atların sırtında geçen o üç gün, bana sabrı öğretmişti.", "Anı"),
       ("Lise yıllarımda katıldığım ilk bilim yarışmasında elektrikler kesilmiş, projemizi el feneriyle anlatmıştık. O günü düşündükçe hâlâ gülerim.", "Anı"),
       ("5 Nisan, Cumartesi. Bugün kütüphanede Aziz Sancar'ın hayatını okudum. Ben de bir gün bilim insanı olmak istiyorum.", "Günlük")]
BIO_K = ["Biyografi", "Otobiyografi", "Anı", "Günlük"]
LID = {"Liderlik özelliği": ["azim", "cesaret", "sorumluluk", "iş birliği", "kararlılık", "adalet", "empati", "ileri görüşlülük", "dürüstlük"],
       "Liderlik özelliği olmayan bir tutum": ["kibir", "bencillik", "tembellik", "kararsızlık", "öfke", "kıskançlık", "umursamazlık"]}
F1 = [("Biyografi", "Bir kişinin hayatını başka birinin, belgelere dayanarak anlattığı metin"), ("Otobiyografi", "Yazarın kendi hayatını birinci kişi ağzından anlattığı metin"),
      ("Anı", "Yazarın yaşadığı belli olayları yıllar sonra hatırlayarak anlattığı metin"), ("Günlük", "Gün gününe, tarih atılarak tutulan kişisel yazı"), ("Kronolojik sıra", "Olayların oluş zamanına göre sıralanması")]
S1 = [("Biyografi yazarken belgelerden yararlanılır.", True, ""), ("Otobiyografi üçüncü kişi ağzından yazılır.", False, "birinci kişi (ben) ağzından yazılır"),
      ("Biyografide olaylar genellikle kronolojik sırayla anlatılır.", True, ""), ("Biyografide yazar ile anlatılan kişi aynıdır.", False, "otobiyografide aynıdır; biyografide farklıdır"),
      ("Otobiyografide yazar kendi hayatını anlatır.", True, ""), ("Biyografi yazarken kişinin mektuplarından yararlanılabilir.", True, ""), ("Biyografide hayal ürünü olaylar anlatılır.", False, "gerçek ve belgelere dayalı olaylar anlatılır"),
      ("Bir biyografide kişinin liderlik özellikleri örneklerle gösterilebilir.", True, ""), ("Otobiyografiler genellikle “o” zamiriyle yazılır.", False, "“ben” ile yazılır"),
      ("Biyografinin güvenilir kaynaklara dayanması önemlidir.", True, "")]
K1_K = L([
 ("Biyografide olaylar genellikle hangi sırayla anlatılır?", "Kronolojik (zaman) sırayla", ["Rastgele", "Sondan başa", "Önem sırasına göre"], "Doğumdan başlayarak zaman sırasıyla."),
 ("“Doğdum, okudum, çalıştım” gibi birinci kişi anlatımı hangi türün özelliğidir?", "Otobiyografi", ["Biyografi", "Haber", "Fabl"], "Yazar kendi hayatını anlatır."),
 ("Aşağıdakilerden hangisi bir liderin sahip olması gereken bir özelliktir?", "Sorumluluk", ["Bencillik", "Kibir", "Tembellik"], "Lider sorumluluk sahibidir."),
])
K1_Z = L([
 ("Bir öğrenci Atatürk'ün hayatını anlatan bir metin yazacaktır. Hangi kaynak en az güvenilirdir?", "Kimin yazdığı belli olmayan bir sosyal medya paylaşımı", ["Atatürk'ün kendi yazdığı Nutuk", "Tarih kitapları", "Atatürk'ün mektupları"], "Biyografi güvenilir belgelere dayanmalıdır."),
 ("Biyografi ile otobiyografiyi ayıran en önemli özellik hangisidir?", "Hayatı anlatılan kişi ile yazarın aynı kişi olup olmaması", ["Olayların gerçek olması", "Kronolojik sıra", "Belgelerden yararlanılması"], "Otobiyografide yazar kendini anlatır."),
 ("“Sabahları erkenden kalkar, her gün en az iki saat okurdu. Başarısız olduğu deneyleri defalarca tekrarlardı.” cümlelerinde kişinin hangi özelliği öne çıkar?", "Azim ve disiplin", ["Kibir", "Kararsızlık", "Bencillik"], "Defalarca denemek azimdir."),
])
K1_C = L([
 ("Aşağıdakilerden hangisi otobiyografinin özelliği değildir?", "Yazar, hayatını anlattığı kişiyi tanıyan biriyle görüşerek bilgi toplar.", ["Birinci kişi ağzından anlatılır.", "Yazar kendi hayatını anlatır.", "Olaylar genellikle zaman sırasıyla verilir."], "Başkasıyla görüşüp bilgi toplamak biyografi yazarının işidir."),
 ("“Babam, 1938'de Erzurum'da doğdu. Ben onun hayatını anlatırken mektuplarından ve annemin anlattıklarından yararlandım.” Bu metin hangi türe örnektir ve neden?", "Biyografi; yazar başka birinin hayatını belgelere dayanarak anlatıyor.", ["Otobiyografi; çünkü yazar “ben” diyor.", "Anı; çünkü geçmiş anlatılıyor.", "Günlük; çünkü tarih var."], "“Ben” geçse de anlatılan hayat babanındır."),
 ("Bir biyografinin sonunda “Sonuç olarak o, cesareti ve iş birliğine verdiği önemle örnek bir liderdi.” cümlesi yer alıyor. Bu cümlenin işlevi nedir?", "Kişinin liderlik özelliklerini değerlendirerek metni bağlamak", ["Kişinin doğum tarihini vermek", "Kaynakça göstermek", "Okuru güldürmek"], "Değerlendirme cümlesidir."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(BIO, ["“{x}”<br>Bu metin hangi türe aittir?"], BIO_K), grup_hangi_s(LID, ["Aşağıdakilerden hangisi {g} olarak gösterilebilir?"]), tanim_s(F1, bol=(0, 3)), dogru_s(S1, DS("Biyografi ve otobiyografi"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(BIO, ["“{x}”<br>Metnin türü hangisidir?"], BIO_K, ad='tur2'), grup_s(LID, ["“{x}” bir lider için nasıl bir tutumdur?"], ekstra=["Yalnızca bir yetenektir", "Bir meslektir"]), kavram_s(F1, bol=(2, None)), dogru_s(S1, YS("Biyografi ve otobiyografi"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [grup_hangi_s(LID, ["Aşağıdakilerden hangisi {g} olarak gösterilemez?"], degil=True), bul_s(BIO, ["Aşağıdaki metinlerden hangisi {k} türünde değildir?"], {"Biyografi": "biyografi", "Otobiyografi": "otobiyografi"}, degil=True, ad='buld', cevap=["Biyografi", "Otobiyografi"]),
                        oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Noktalama ve yazım ----------------
NOK = [("Sporcularımız: Naim, Halil( ) bilim insanlarımız: Aziz Sancar, Cahit Arf.", "Noktalı virgül (;)"), ("Ankara, İzmir, Bursa büyük şehirlerimizdir( ) Kars, Ardahan ise soğuk illerimizdendir.", "Noktalı virgül (;)"),
       ("Kırmızı, beyaz renkler bayrağımızı( ) mavi, yeşil renkler ise doğayı anlatır.", "Noktalı virgül (;)"),
       ("Çantama kitap, defter, silgi( ) koydum.", "Üç nokta (...)"), ("Tam söyleyecektim ki birden kapı çaldı ve( )", "Üç nokta (...)"), ("Bahçede gül, lale, papatya( ) açmıştı.", "Üç nokta (...)"),
       ("Cahit Arf ( ) 1910-1997 ( ) ünlü bir matematikçimizdir.", "Yay ayraç ( )"), ("Halide Edib Adıvar ( ) 1884-1964 ( ) Millî Mücadele'nin kahramanlarındandır.", "Yay ayraç ( )"),
       ("Ankara( )İstanbul hızlı treni üç saatte gidiyor.", "Kısa çizgi (-)"), ("1914( )1918 yılları arasında Birinci Dünya Savaşı yaşandı.", "Kısa çizgi (-)"), ("Türkiye( )Japonya voleybol maçı yarın oynanacak.", "Kısa çizgi (-)"),
       ("Eyvah( ) treni kaçırdık!", "Virgül (,)"), ("Ayşe( ) bana kalemini verir misin?", "Virgül (,)"), ("Defterini, kalemini( ) silgisini unutma.", "Virgül (,)")]
NOK_K = ["Noktalı virgül (;)", "Üç nokta (...)", "Yay ayraç ( )", "Kısa çizgi (-)", "Virgül (,)"]
KIS = [("TBMM", "Türkiye Büyük Millet Meclisi"), ("TDK", "Türk Dil Kurumu"), ("TSE", "Türk Standartları Enstitüsü"), ("MEB", "Millî Eğitim Bakanlığı"),
       ("AFAD", "Afet ve Acil Durum Yönetimi Başkanlığı"), ("TÜBİTAK", "Türkiye Bilimsel ve Teknolojik Araştırma Kurumu"), ("km", "kilometre"), ("kg", "kilogram"), ("cm", "santimetre"),
       ("Dr.", "doktor"), ("Prof.", "profesör"), ("Av.", "avukat")]
YAZ = [("TBMM'ye", ["TBMM'ne", "TBMM'a", "Tbmm'ye"]), ("TDK'nin", ["TDK'nın", "TDK'nun", "Tdk'nin"]), ("TSE'ye", ["TSE'ya", "TSE'e", "Tse'ye"]), ("MEB'e", ["MEB'ye", "MEB'a", "Meb'e"]),
       ("AFAD'a", ["AFAD'e", "AFAD'ye", "Afad'a"]), ("km'den", ["km.'den", "KM'den", "km'dan"]), ("kg'dan", ["kg.'dan", "KG'dan", "kg'den"]), ("Dr. Elif Kaya", ["Dr Elif Kaya", "dr. Elif Kaya", "DR. Elif Kaya"]),
       ("NATO'ya", ["NATO'ye", "NATO'a", "Nato'ya"]), ("cm'lik", ["cm.'lik", "CM'lik", "cm'luk"]), ("TRT'nin", ["TRT'nın", "TRT'in", "Trt'nin"]),
       ("ODTÜ'de", ["ODTÜ'da", "ODTÜde", "Odtü'de"]), ("Av. Kemal Er", ["Av Kemal Er", "av. Kemal Er", "AV. Kemal Er"]), ("PTT'ye", ["PTT'ya", "PTT'e", "Ptt'ye"]), ("mm'den", ["mm.'den", "MM'den", "mm'dan"])]
def yaz_s(R):
    d, y = R.choice(_bos(YAZ, lambda e: ('yaz', e[0]))); KUL.add(('yaz', d))
    return q("Aşağıdakilerden hangisinin yazımı doğrudur?", d, y, f"Doğrusu: {d}. Kısaltmalara gelen ekler kısaltmanın okunuşuna göre ve kesmeyle getirilir; ölçü kısaltmalarına nokta konmaz, unvan kısaltmalarına konur.")
S2 = [("Ölçü birimlerinin kısaltmalarına nokta konmaz.", True, ""), ("“Ankara-İstanbul” ifadesindeki işaret noktalı virgüldür.", False, "kısa çizgidir"), ("Kısa çizgi “arasında” anlamı vermek için kullanılabilir.", True, ""),
      ("Kurum adlarının kısaltmaları büyük harfle yazılır.", True, ""), ("Doğum ve ölüm tarihleri yay ayraç içinde gösterilir.", True, ""), ("Unvan kısaltmalarına nokta konmaz.", False, "Dr., Prof. gibi unvanlara nokta konur"),
      ("Üç nokta, sayılabilecek örneklerin devamı olduğunu gösterir.", True, ""), ("Kısaltmalara gelen ekler kesme işaretiyle ayrılır.", True, ""), ("Noktalı virgül, ögeleri virgülle ayrılmış cümleleri ayırır.", True, ""),
      ("“TDK'nın” yazımı doğrudur.", False, "TDK “te-de-ke” okunduğu için TDK'nin yazılır"), ("Tamamlanmamış cümlelerin sonuna üç nokta konur.", True, "")]
K2_K = L([
 ("Tamamlanmamış cümlelerin sonuna hangi işaret konur?", "Üç nokta", ["Nokta", "Noktalı virgül", "İki nokta"], "Üç nokta yarım kalan cümleyi gösterir."),
 ("Aşağıdaki ölçü kısaltmalarından hangisi doğru yazılmıştır?", "kg", ["kg.", "Kg.", "KG."], "Ölçü kısaltmalarına nokta konmaz, küçük harfle yazılır."),
 ("“Türk Dil Kurumu” nasıl kısaltılır?", "TDK", ["T.D.K.", "Tdk", "tdk"], "Kurum kısaltmaları büyük harfle ve noktasız yazılır."),
])
K2_Z = L([
 ("Bir kişinin doğum ve ölüm yılları yazılırken iki yıl arasına hangi işaret konur?", "Kısa çizgi", ["Virgül", "Noktalı virgül", "Üç nokta"], "(1910-1997): yıllar arasına kısa çizgi."),
 ("“TÜBİTAK” kısaltmasına “-a” yönelme hâl eki nasıl getirilir?", "TÜBİTAK'a", ["TÜBİTAK'e", "TÜBİTAK'ya", "TÜBİTAKa"], "Kısaltma “tübitak” diye okunur: TÜBİTAK'a."),
 ("Hangi cümlede noktalı virgül doğru kullanılmıştır?", "Elma, armut meyvedir; ıspanak, pırasa sebzedir.", ["Elma; armut meyvedir.", "Ben; eve gidiyorum.", "Bugün hava; çok güzel."], "Ögeleri virgülle ayrılmış cümleler noktalı virgülle ayrılır."),
])
K2_C = L([
 ("“Prof Dr. Ayşe Yılmaz, TBMM'nde yaptığı konuşmada 3 km.'lik yeni yolu anlattı.” cümlesinde kaç yazım yanlışı vardır?", "3", ["1", "2", "4"], "Prof. olmalı; TBMM'de olmalı; km'lik olmalı (nokta konmaz)."),
 ("I. Ankara-Kars treni<br>II. Cahit Arf (1910-1997)<br>III. Kalem, silgi, defter...<br>IV. TDK'ye<br>Bu örneklerin hangilerinde yanlış kullanım vardır?", "Hiçbirinde yanlış yoktur.", ["Yalnız I", "II ve IV", "III ve IV"], "Dördü de kurala uygundur."),
 ("“Çocuklar: Ali, Ece( ) öğretmenler: Selim Bey, Nur Hanım( ) veliler de törene katıldı.” cümlesindeki boşluklara sırasıyla hangi işaretler gelmelidir?", "Noktalı virgül – virgül", ["Virgül – noktalı virgül", "Nokta – virgül", "Üç nokta – nokta"], "Türler noktalı virgülle ayrılır; ardından gelen grubu bağlayan yerde virgül kullanılır."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(NOK, ["“{x}” cümlesinde boşluğa hangi işaret gelmelidir?"], NOK_K), tanim_s(KIS, ["“{t}” ifadesinin kısaltması hangisidir?"], bol=(0, 6)), dogru_s(S2, DS("Noktalama ve yazım"))], 15, tavan=4),
 'zor': uret(K2_Z + [tur_s(NOK, ["“{x}” cümlesinde ( ) ile gösterilen yere hangi noktalama işareti konmalıdır?"], NOK_K, ad='tur2'), yaz_s, kavram_s(KIS, ["“{k}” kısaltması neyin yerine kullanılır?"], bol=(6, None)), dogru_s(S2, YS("Noktalama ve yazım"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [yaz_s, bul_s(NOK, ["Hangi cümlede boşluğa {k} gelmelidir?"], {k: kucuk1(k) for k in NOK_K}), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Bir yazarın Cahit Arf'in hayatını araştırarak yazdığı kitap hangi türdedir?", "Biyografi", ["Otobiyografi", "Günlük", "Masal"], "Başka birinin hayatı: biyografi."),
   ("“Millî Eğitim Bakanlığı” nasıl kısaltılır?", "MEB", ["M.E.B.", "Meb", "MEBA"], "Kurum kısaltması: MEB."),
   ("Otobiyografide anlatıcı kimdir?", "Yazarın kendisi (ben)", ["Başka bir kişi (o)", "Bir hayvan", "Bir masal kahramanı"], "Birinci kişi anlatım."),
   ("“İstanbul( )Ankara uçuşu” ifadesinde boşluğa hangi işaret gelir?", "Kısa çizgi", ["Virgül", "Noktalı virgül", "Üç nokta"], "Arasında anlamı: kısa çizgi."),
   ("Hangisi bir liderlik özelliği değildir?", "Umursamazlık", ["Cesaret", "Adalet", "Kararlılık"], "Lider umursamaz olmaz."),
   ("“santimetre” sözcüğünün kısaltması hangisidir?", "cm", ["cm.", "Cm.", "snt"], "cm (noktasız)."),
   ("Biyografi yazarken hangisinden yararlanılmaz?", "Yazarın hayal gücüyle uydurduğu olaylardan", ["Mektuplardan", "Fotoğraflardan", "Tanıkların anlattıklarından"], "Biyografi belgelere dayanır."),
   ("“Kalem, silgi, cetvel…” örneğinde üç nokta neden kullanılmıştır?", "Sayılabilecek başka örnekler olduğunu göstermek için", ["Cümleyi bitirmek için", "Soru sormak için", "Ünlem bildirmek için"], "Örneklerin devamı vardır."),
   ("“Doktor” unvanının doğru kısaltması hangisidir?", "Dr.", ["Dr", "dr", "DR"], "Unvan kısaltmalarına nokta konur."),
   ("Bir sporcunun kendi hayatını anlattığı kitap hangi türdedir?", "Otobiyografi", ["Biyografi", "Haber", "Fabl"], "Kendi hayatı: otobiyografi."),
 ]) + [tur_s(BIO, ["“{x}”<br>Bu metin hangi türün örneğidir?"], BIO_K, ad='turU'), tur_s(NOK, ["“{x}” cümlesinde boşluğa getirilmesi gereken işaret hangisidir?"], NOK_K, ad='turU'), tanim_s(KIS, ["“{t}” sözünün kısaltılmış biçimi hangisidir?"], bol=(6, None)),
       dogru_s(SU, DS("Biyografi, noktalama ve yazım"))], 20, tavan=3),
 'zor': uret(L([
   ("“Aziz Sancar ( ) 1946 ( ) Nobel ödüllü bilim insanımızdır.” cümlesinde doğum yılı hangi işaretler arasına yazılmalıdır?", "Yay ayraç", ["Tırnak işareti", "Kısa çizgi", "Noktalı virgül"], "Tarih bilgisi açıklama olarak ayraç içinde verilir."),
   ("“Kitabın yazarı, ünlü bilim insanının çocukluğunu anlatırken onun kardeşiyle yaptığı görüşmeden alıntılar yapmıştır.” Bu durum biyografi için ne ifade eder?", "Yazarın tanık anlatımlarından yararlandığını", ["Metnin otobiyografi olduğunu", "Metnin hayal ürünü olduğunu", "Metnin günlük olduğunu"], "Tanıklıklar biyografinin kaynaklarındandır."),
   ("Hangi cümlede yazım yanlışı vardır?", "Bu yol 5 km.'den daha uzun.", ["Paketi TSE'ye gönderdiler.", "Dr. Ahmet Bey geldi.", "Toplantı TBMM'de yapıldı."], "Ölçü kısaltmalarına nokta konmaz: km'den."),
   ("Bir liderin “ekibinin fikirlerini dinleyip birlikte karar vermesi” hangi özelliğini gösterir?", "İş birliği", ["Kibir", "Kararsızlık", "Bencillik"], "Birlikte karar vermek iş birliğidir."),
   ("Biyografisi yazılacak kişi hâlâ yaşıyorsa yazarın başvurabileceği en güvenilir kaynak hangisidir?", "Kişinin kendisiyle yapılan söyleşiler ve belgeleri", ["Kulaktan dolma söylentiler", "Hayal gücü", "Kişiyi tanımayanların yorumları"], "Birinci elden kaynak en güvenilirdir."),
   ("“Yarın 08.30'da Konya( )Antalya otobüsüyle yola çıkacağız.” cümlesinde boşluğa getirilecek işaret hangi anlamı verir?", "“ile … arasında” anlamı", ["Örneklerin devamı anlamı", "Açıklama anlamı", "Seslenme anlamı"], "Kısa çizgi iki yer arasını gösterir."),
   ("Bir otobiyografide aşağıdakilerden hangisi beklenmez?", "Yazarın kendinden “o” diye söz etmesi", ["Çocukluk yıllarının anlatılması", "Yazarın duygularını aktarması", "Hayat olaylarının sırayla verilmesi"], "Otobiyografi birinci kişi ağzından yazılır."),
   ("“Sen gelmeseydin biz…” cümlesinin sonunda üç nokta kullanılmasının nedeni nedir?", "Cümle tamamlanmamış, sözün devamı okura bırakılmıştır.", ["Örneklerin devamı vardır.", "Soru sorulmuştur.", "Kısaltma yapılmıştır."], "Yarım bırakılan cümle."),
 ]) + [tur_s(NOK, ["“{x}” cümlesindeki boşluğu doğru tamamlayan işaret hangisidir?"], NOK_K, ad='turU2'), yaz_s, bul_s(BIO, ["Hangi metin {k} türündedir?"], {k: kucuk1(k) for k in BIO_K}, ad='bulU'),
       grup_s(LID, ["“{x}” bir liderde bulunması gereken bir özellik midir?"], ekstra=["Yalnızca bir yetenektir", "Bir meslektir"]), dogru_s(SU, YS("Biyografi, noktalama ve yazım"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("“Ben, 1950'de İzmir'de doğdum. Bu kitapta ise öğretmenim Nuri Bey'in hayatını, onun bana yazdığı mektuplara dayanarak anlatacağım.” Bu metnin türü hangisidir?", "Biyografi", ["Otobiyografi", "Günlük", "Anı"], "Kitap öğretmenin hayatını belgelere dayanarak anlatır."),
   ("“Doç Dr. Selin Er, AFAD'ye bağlı ekiple 12 kg.'lık yardım paketlerini dağıttı.” cümlesindeki yanlışlar düzeltildiğinde hangisi doğru olur?", "Doç. Dr. Selin Er, AFAD'a bağlı ekiple 12 kg'lık yardım paketlerini dağıttı.", ["Doç Dr. Selin Er, AFAD'a bağlı ekiple 12 kg'lık yardım paketlerini dağıttı.", "Doç. Dr. Selin Er, AFAD'ye bağlı ekiple 12 kg'lık yardım paketlerini dağıttı.", "Doç. Dr. Selin Er, AFAD'a bağlı ekiple 12 kg.'lık yardım paketlerini dağıttı."], "Doç. (nokta), AFAD'a (okunuşa göre), kg'lık (noktasız)."),
   ("Bir öğrenci okuduğu biyografideki kişinin “liderlik özelliklerini” belirleyecektir. Hangi bilgi bu amaca en az hizmet eder?", "Kişinin en sevdiği yemeğin ne olduğu", ["Zor zamanlarda verdiği kararlar", "Ekibiyle birlikte yürüttüğü çalışmalar", "Başarısızlık karşısındaki tutumu"], "Liderlik davranışlarla ortaya çıkar."),
   ("Hangi cümlede noktalama yanlışı vardır?", "Eyvah, telefonumu evde unuttum; şimdi ne yapacağım.", ["Kitap, defter, kalem... hepsi çantadaydı.", "Barış Manço (1943-1999) sevilen bir sanatçıydı.", "Ankara-Sivas treni zamanında kalktı."], "Soru bildiren cümlenin sonuna soru işareti konmalıdır."),
   ("Bir öğrenci “Atatürk'ün çocukluğu” konulu bir yazı hazırlarken Atatürk'ün annesine yazdığı mektuplardan yararlanıyor. Bu yazı ve kaynağı için hangisi doğrudur?", "Biyografik bir metindir; mektuplar birinci elden kaynaktır.", ["Otobiyografidir; mektup yazmak otobiyografidir.", "Günlüktür; tarih atılmıştır.", "Masaldır; geçmiş anlatılmıştır."], "Başka birinin hayatı belgelere dayanarak anlatılır."),
   ("“Ünlü kâşifin hayatı: doğumu ( ) eğitimi ( ) ilk yolculuğu ( ) ” sıralamasında olayların sıralanma biçimi hangisidir?", "Kronolojik sıra", ["Önem sırası", "Ters sıra", "Rastgele sıra"], "Zaman sırasına göre dizilmiştir."),
 ]) + [bul_s(NOK, ["Hangi cümlede boşluğa {k} getirilmez?"], {k: kucuk1(k) for k in NOK_K}, degil=True, ad='bulUd'), yaz_s,
       grup_hangi_s(LID, ["Aşağıdakilerden hangisi “{g}” sayılmaz?"], degil=True), oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
