# 7. sınıf Türkçe · 5. ünite: Okuma Kültürü
# K1 Zarflar (belirteçler) · K2 Paragrafta anlam
K = {}

# ---------------- K1 Zarflar ----------------
ZF = [("Kitabı <b>dün</b> bitirdim.", "Zaman zarfı"), ("<b>Akşam</b> hep birlikte kitap okuruz.", "Zaman zarfı"), ("Kütüphaneye <b>sabahleyin</b> gittim.", "Zaman zarfı"),
      ("Bu romanı <b>yeniden</b> okumak istiyorum.", "Zaman zarfı"), ("Öğretmenimiz <b>birazdan</b> gelecek.", "Zaman zarfı"), ("Kardeşim <b>şimdi</b> uyuyor.", "Zaman zarfı"),
      ("Sayfaları <b>yavaş yavaş</b> çevirdi.", "Durum zarfı"), ("Kütüphanede <b>sessizce</b> oturduk.", "Durum zarfı"), ("Şiiri çok <b>güzel</b> okudu.", "Durum zarfı"),
      ("Merdivenleri <b>koşarak</b> çıktı.", "Durum zarfı"), ("Sorulara <b>dikkatlice</b> cevap verdi.", "Durum zarfı"), ("Kapıyı <b>hızla</b> kapattı.", "Durum zarfı"),
      ("Babam <b>çok</b> kitap okur.", "Miktar zarfı"), ("Bu kitap <b>en</b> sevdiğim kitaptır.", "Miktar zarfı"), ("Bugün hava <b>daha</b> soğuk.", "Miktar zarfı"),
      ("Bu yemek <b>biraz</b> tuzlu olmuş.", "Miktar zarfı"), ("Romanı <b>pek</b> beğenmedim.", "Miktar zarfı"), ("Çocuklar <b>az</b> konuşup çok dinledi.", "Miktar zarfı"),
      ("Misafirler <b>içeri</b> girdi.", "Yer-yön zarfı"), ("Kedi <b>yukarı</b> tırmandı.", "Yer-yön zarfı"), ("Biraz <b>geri</b> çekilin.", "Yer-yön zarfı"),
      ("Çocuklar <b>dışarı</b> çıktı.", "Yer-yön zarfı"), ("Topu <b>aşağı</b> attı.", "Yer-yön zarfı"), ("Lütfen <b>ileri</b> yürüyün.", "Yer-yön zarfı"),
      ("<b>Ne zaman</b> kütüphaneye gideceğiz?", "Soru zarfı"), ("Bu kitabı <b>nasıl</b> bu kadar çabuk bitirdin?", "Soru zarfı"), ("Kitabı <b>niçin</b> yarım bıraktın?", "Soru zarfı"),
      ("Bu romanı <b>ne kadar</b> sürede okudun?", "Soru zarfı"), ("<b>Neden</b> bu kadar geç kaldın?", "Soru zarfı")]
ZF_K = ["Zaman zarfı", "Durum zarfı", "Miktar zarfı", "Yer-yön zarfı", "Soru zarfı"]
ZSI = [("<b>Güzel</b> bir kitap okudum.", "Sıfat"), ("Şarkıyı çok <b>güzel</b> söyledi.", "Zarf"), ("<b>Akşam</b> eve döndük.", "Zarf"), ("<b>Akşamı</b> sabırsızlıkla bekledik.", "İsim"),
       ("Çocuklar <b>içeri</b> girdi.", "Zarf"), ("Çocuklar <b>içeriye</b> girdi.", "İsim"), ("<b>Hızlı</b> bir tren geçti.", "Sıfat"), ("Tren <b>hızlı</b> geçti.", "Zarf"),
       ("<b>Yarın</b> pikniğe gideceğiz.", "Zarf"), ("<b>Yarını</b> merakla bekliyoruz.", "İsim"), ("<b>Sessiz</b> sınıfta herkes yazıyordu.", "Sıfat"),
       ("Sınıfa <b>sessizce</b> girdi.", "Zarf"), ("<b>Yukarıdan</b> bir ses geldi.", "İsim"), ("Asansörle <b>yukarı</b> çıktık.", "Zarf")]
ZSI_K = ["Zarf", "Sıfat", "İsim", "Fiil"]
NIT = [("Kütüphaneye <b>erken</b> geldi.", "Fiili"), ("Bu kitap <b>çok</b> güzel.", "Sıfatı"), ("Hikâyeyi <b>pek</b> güzel anlattı.", "Başka bir zarfı"), ("<b>Daha</b> kalın bir kitap aldım.", "Sıfatı"),
       ("Öğrenciler <b>sessizce</b> okudu.", "Fiili"), ("Arabayı <b>çok</b> hızlı sürüyordu.", "Başka bir zarfı"), ("<b>En</b> yakın arkadaşım geldi.", "Sıfatı"), ("Soruları <b>dikkatle</b> okudu.", "Fiili"),
       ("Bu yolu <b>gayet</b> iyi biliyor.", "Başka bir zarfı")]
NIT_K = ["Fiili", "Sıfatı", "Başka bir zarfı", "İsmi"]
F1 = [("Zarf", "Fiilleri, sıfatları ya da başka zarfları niteleyen sözcük"), ("Zaman zarfı", "Fiile sorulan “Ne zaman?” sorusuna cevap veren zarf"),
      ("Durum zarfı", "Fiile sorulan “Nasıl?” sorusuna cevap veren zarf"), ("Miktar zarfı", "“Ne kadar?” sorusuna cevap veren, azlık-çokluk bildiren zarf"),
      ("Yer-yön zarfı", "Ek almadan fiilin yönünü bildiren zarf"), ("Soru zarfı", "Fiili soru yoluyla niteleyen zarf")]
S1 = [("Zarflar fiilleri niteler.", True, ""), ("Yer-yön zarfları ek alarak kullanılır.", False, "ek almadan kullanılır; ek alırsa isim olur"), ("“Güzel okudu.” cümlesinde “güzel” zarftır.", True, ""),
      ("“Güzel kitap” sözünde “güzel” zarftır.", False, "ismi nitelediği için sıfattır"), ("“Ne zaman geleceksin?” sorusundaki “ne zaman” soru zarfıdır.", True, ""),
      ("Miktar zarfları sıfatları da niteleyebilir.", True, ""), ("“İçeriye girdi.” cümlesinde “içeriye” zarftır.", False, "yönelme eki aldığı için isimdir"),
      ("Durum zarfları “nasıl?” sorusuna cevap verir.", True, ""), ("“Akşamı bekledik.” cümlesinde “akşamı” zaman zarfıdır.", False, "ek aldığı için isimdir"),
      ("Zarflar başka zarfları da niteleyebilir.", True, ""), ("“En” sözcüğü miktar zarfıdır.", True, ""), ("Zarflar yalnızca isimleri niteler.", False, "fiil, sıfat ve zarfları niteler")]
K1_K = L([
 ("Fiile sorulan “Nasıl?” sorusuna cevap veren zarflara ne ad verilir?", "Durum zarfı", ["Zaman zarfı", "Miktar zarfı", "Yer-yön zarfı"], "Nasıl? → durum zarfı."),
 ("Hangi sözcük bir zaman zarfıdır?", "bugün", ["çok", "içeri", "yavaşça"], "Bugün “ne zaman?” sorusunun cevabıdır."),
 ("“Az, çok, daha, en, pek” sözcükleri hangi tür zarflara örnektir?", "Miktar zarfı", ["Zaman zarfı", "Durum zarfı", "Soru zarfı"], "Azlık-çokluk bildirirler."),
])
K1_Z = L([
 ("“Çocuklar dışarı çıktı.” ve “Çocuklar dışarıya çıktı.” cümlelerindeki altı çizili sözcükler için hangisi doğrudur?", "Birincisi yer-yön zarfı, ikincisi isimdir.", ["İkisi de zarftır.", "İkisi de isimdir.", "Birincisi sıfat, ikincisi zarftır."], "Yer-yön zarfları ek almaz; ek alan sözcük isimdir."),
])
K1_Z = K1_Z + L([("Hangi cümlede “çok” sözcüğü bir sıfatı nitelemiştir?", "Çok güzel bir resim yaptı.", ["Çok çalıştı.", "Çok hızlı koştu.", "Çok okudu."], "“Çok” güzel sıfatını nitelemiştir."),
                      ("“Kardeşim dün akşam kitabını hızlıca bitirdi.” cümlesinde hangi zarf türleri vardır?", "Zaman ve durum zarfı", ["Miktar ve yer-yön zarfı", "Soru ve durum zarfı", "Zaman ve miktar zarfı"], "Dün akşam (zaman), hızlıca (durum).")])
K1_C = L([
 ("I. Biraz ileri yürüdük.<br>II. Kitabı nasıl buldun?<br>III. Akşam erken yattım.<br>IV. Çok güzel bir şiir okudu.<br>Bu cümlelerle ilgili hangisi yanlıştır?", "IV. cümlede “çok” bir fiili nitelemiştir.", ["I. cümlede yer-yön zarfı vardır.", "II. cümlede soru zarfı vardır.", "III. cümlede iki zarf vardır."], "IV'te “çok”, “güzel” sıfatını niteler."),
 ("“Kütüphanede herkes sessiz oturuyordu; sessiz ortam bana çok iyi geldi.” cümlesindeki “sessiz” sözcükleri için hangisi doğrudur?", "Birincisi zarf, ikincisi sıfattır.", ["İkisi de zarftır.", "İkisi de sıfattır.", "Birincisi sıfat, ikincisi zarftır."], "İlki “oturmak” fiilini, ikincisi “ortam” ismini niteler."),
 ("Aşağıdaki cümlelerin hangisinde zarf yoktur?", "Masadaki kitap kardeşimindir.", ["Kitabı hemen okudu.", "Kitabı dikkatle okudu.", "Kitabı az okudu."], "Hemen, dikkatle, az zarftır; ilk cümlede zarf yoktur."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(ZF, ["“{x}” cümlesindeki koyu sözcük hangi tür zarftır?"], ZF_K, ad='zf'), tanim_s(F1, bol=(1, None)), tur_s(ZSI, ["“{x}” cümlesindeki koyu sözcüğün türü hangisidir?"], ZSI_K, ad='zsi'), dogru_s(S1, DS("Zarflar"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(ZF, ["“{x}” cümlesinde koyu yazılan zarf hangi türdendir?"], ZF_K, ad='zf2'), tur_s(NIT, ["“{x}” cümlesindeki koyu zarf neyi nitelemiştir?"], NIT_K, ad='nit'),
                     bul_s(ZF, ["Aşağıdaki cümlelerin hangisinde {k} vardır?"], ad='zfb'), kavram_s(F1), dogru_s(S1, YS("Zarflar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(ZF, ["Aşağıdaki cümlelerin hangisinde koyu sözcük {k} değildir?"], degil=True, ad='zfd'), bul_s(ZSI, ["Hangi cümlede koyu sözcük {k} olarak kullanılmıştır?"], {"Zarf": "zarf", "Sıfat": "sıfat", "İsim": "isim"}, ad='zsib'),
                        oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Paragrafta anlam ----------------
P = [
 dict(c=["Kitaplar insanı farklı dünyalara taşır.", "Bir romanla Orta Asya bozkırlarında at koşturur, bir gezi kitabıyla kutuplarda yürürüz.", "Okudukça hayal gücümüz genişler, kelime dağarcığımız zenginleşir.", "Kütüphanemizin yeni boyası da çok güzel olmuş.", "Bu yüzden okumak, insanın kendine yapabileceği en güzel yatırımdır."],
      b=3, ana="Okumak insanı geliştiren en değerli uğraşlardan biridir.", anay=["Kütüphaneler yeniden boyanmalıdır.", "Gezi kitapları romanlardan daha faydalıdır.", "Hayal gücü yalnızca çocuklukta gelişir."], konu="Okumanın faydaları", konuy=["Kütüphanelerin bakımı", "Orta Asya'nın coğrafyası", "Kutuplarda yaşam"]),
 dict(c=["Düzenli uyku, öğrencilerin başarısını doğrudan etkiler.", "Yeterince uyuyan öğrenci derse daha kolay odaklanır.", "Uyku sırasında beyin, gün içinde öğrenilenleri düzenler.", "Gece geç saatlere kadar ekran başında kalmak ise uykuyu böler.", "Sağlıklı bir zihin için her gece en az sekiz saat uyumak gerekir."],
      b=None, ana="Yeterli ve düzenli uyku, öğrenmeyi ve başarıyı olumlu etkiler.", anay=["Ekranlar beyni geliştirir.", "Öğrenciler gündüz uyumalıdır.", "Başarı yalnızca zekâya bağlıdır."], konu="Uykunun öğrenmeye etkisi", konuy=["Ekran teknolojileri", "Okul başarısında zekânın rolü", "Gece yapılan sporlar"]),
 dict(c=["Ebru, sabır isteyen geleneksel bir sanatımızdır.", "Sanatçı, kitreli suyun üzerine boyaları fırçayla serper.", "Boyalar suyun yüzeyinde yayılarak birbirinden farklı desenler oluşturur.", "Kâğıt dikkatlice suya bırakılır ve desen kâğıda geçer.", "Ebrucular eskiden boyaları doğal maddelerden kendileri hazırlardı."],
      b=None, ana="Ebru, emek ve sabırla yapılan geleneksel bir sanattır.", anay=["Ebru en kolay sanat dalıdır.", "Ebruda yalnızca hazır boyalar kullanılır.", "Ebru kâğıtsız yapılan bir sanattır."], konu="Ebru sanatının yapılışı", konuy=["Kâğıt üretimi", "Boyaların kimyası", "Su kirliliği"]),
 dict(c=["Plastik atıklar doğanın en büyük düşmanlarından biridir.", "Bir plastik şişe doğada yüzlerce yıl yok olmadan kalabilir.", "Denizlere karışan plastikler pek çok canlının ölümüne yol açar.", "Yaz tatilinde deniz kenarında güzel bir kumdan kale yaptık.", "Bu nedenle plastik kullanımını azaltmalı ve atıklarımızı geri dönüştürmeliyiz."],
      b=3, ana="Plastik atıklar doğaya zarar verdiği için kullanımı azaltılmalı ve geri dönüştürülmelidir.", anay=["Deniz kenarında kumdan kale yapmak eğlencelidir.", "Plastik şişeler kısa sürede yok olur.", "Deniz canlıları plastikten etkilenmez."], konu="Plastik atıkların doğaya zararı", konuy=["Yaz tatili etkinlikleri", "Deniz canlılarının beslenmesi", "Şişe üretimi"]),
 dict(c=["Sporun yalnızca bedene değil, ruha da faydası vardır.", "Düzenli spor yapan kişi kendini daha mutlu ve enerjik hisseder.", "Takım sporları paylaşmayı, birlikte hareket etmeyi öğretir.", "Futbol topları genellikle deriden yapılır.", "Kısacası spor, sağlıklı bir beden ve sağlıklı bir zihin için vazgeçilmezdir."],
      b=3, ana="Spor hem bedensel hem ruhsal sağlık için gereklidir.", anay=["Futbol topları deriden yapılmalıdır.", "Yalnızca takım sporları faydalıdır.", "Spor insanı yorar ve mutsuz eder."], konu="Sporun faydaları", konuy=["Top üretimi", "Futbolun tarihi", "Takım seçimi"]),
 dict(c=["Dedem, eski bir saat tamircisiydi.", "Küçük dükkânında, büyüteciyle saatlerin içine eğilir, saatlerce çalışırdı.", "Bozuk bir saati yeniden çalıştırdığında gözleri sevinçle parlardı.", "Bana hep “Sabırla yapılan iş, zamana meydan okur.” derdi.", "Bugün ben de bir işe başladığımda onun bu sözünü hatırlarım."],
      b=None, ana="Sabırla ve özenle yapılan iş kalıcı olur.", anay=["Saat tamirciliği kolay bir meslektir.", "Büyüteçler gözü bozar.", "Eski saatler yenilerinden daha pahalıdır."], konu="Dedenin mesleği ve öğüdü", konuy=["Saat çeşitleri", "Büyüteç kullanımı", "Dükkân kiraları"]),
 dict(c=["Türkçemizde atasözleri, yüzyılların birikimini taşır.", "“Damlaya damlaya göl olur.” sözü küçük birikimlerin değerini anlatır.", "“Sakla samanı, gelir zamanı.” ise tutumlu olmayı öğütler.", "Göllerin çoğu tatlı sudur.", "Atasözleri, kısa sözlerle büyük öğütler veren kültür hazineleridir."],
      b=3, ana="Atasözleri, toplumun deneyimlerini kısa ve öğretici biçimde aktarır.", anay=["Göllerin suyu tatlıdır.", "Atasözleri yalnızca tutumluluğu anlatır.", "Atasözleri günümüzde kullanılmaz."], konu="Atasözlerinin değeri", konuy=["Göllerin oluşumu", "Saman depolama", "Su tasarrufu"]),
 dict(c=["Teknoloji hayatımızı kolaylaştırdı.", "Artık bir tuşla dünyanın öbür ucundaki yakınlarımızla görüşebiliyoruz.", "Ancak ekran başında geçirilen uzun saatler göz ve duruş bozukluklarına yol açıyor.", "Üstelik yüz yüze iletişim giderek azalıyor.", "Teknolojiyi bilinçli ve ölçülü kullanmak, faydalarından yararlanıp zararlarından korunmanın yoludur."],
      b=None, ana="Teknoloji bilinçli ve ölçülü kullanılmalıdır.", anay=["Teknoloji tamamen zararlıdır.", "Yüz yüze iletişim gereksizdir.", "Ekranlar göz sağlığını korur."], konu="Teknolojinin bilinçli kullanımı", konuy=["Telefonların tarihi", "Göz hastalıkları", "Uzak ülkeler"]),
 dict(c=["Arılar, doğanın dengesi için çok önemlidir.", "Çiçekten çiçeğe konarak bitkilerin tozlaşmasını sağlarlar.", "Meyve ve sebzelerin büyük bölümü bu tozlaşma sayesinde oluşur.", "Bal, kahvaltı sofralarının vazgeçilmezidir.", "Arılar yok olursa besin kaynaklarımız da büyük ölçüde azalır."],
      b=3, ana="Arılar, tozlaşma yoluyla doğal dengeyi ve besin kaynaklarını korur.", anay=["Bal her kahvaltıda yenmelidir.", "Arılar yalnızca bal üretir.", "Tozlaşma için arılara gerek yoktur."], konu="Arıların doğadaki önemi", konuy=["Kahvaltı alışkanlıkları", "Bal çeşitleri", "Çiçeklerin renkleri"]),
 dict(c=["Mimar Sinan, Türk mimarisinin en büyük ustalarındandır.", "Yaptığı camiler, köprüler ve hamamlar yüzyıllardır ayakta durmaktadır.", "Selimiye Camii'ni “ustalık eserim” olarak tanımlamıştır.", "Edirne, ciğer tavasıyla da ünlüdür.", "Onun eserleri, sanatın ve bilginin birleşiminden doğan bir mirastır."],
      b=3, ana="Mimar Sinan'ın eserleri, kalıcı bir sanat mirasıdır.", anay=["Edirne'nin yemekleri ünlüdür.", "Mimar Sinan yalnızca hamam yapmıştır.", "Eski yapılar kısa sürede yıkılır."], konu="Mimar Sinan ve eserleri", konuy=["Edirne mutfağı", "Hamam kültürü", "Köprü yapım teknikleri"]),
 dict(c=["Su, tükenmekte olan değerli bir kaynaktır.", "Dünyadaki suyun yalnızca küçük bir bölümü içilebilir durumdadır.", "Dişlerimizi fırçalarken musluğu kapatmak bile büyük tasarruf sağlar.", "Yazın havuza girmek çok keyiflidir.", "Her damlanın değerini bilmek, geleceğimizi korumak demektir."],
      b=3, ana="Su tasarrufu, geleceği korumak için zorunludur.", anay=["Havuza girmek sağlıklıdır.", "Dünyadaki suyun tamamı içilebilir.", "Diş fırçalamak gereksizdir."], konu="Su tasarrufunun önemi", konuy=["Havuz kuralları", "Diş sağlığı", "Yaz tatili"]),
 dict(c=["Gülmek, insan sağlığına iyi gelen doğal bir ilaçtır.", "Güldüğümüzde vücudumuz mutluluk veren maddeler salgılar.", "Stres azalır, bağışıklık sistemi güçlenir.", "Komedi filmleri genellikle doksan dakika sürer.", "Bu nedenle hayatı biraz daha gülerek yaşamak gerekir."],
      b=3, ana="Gülmek bedensel ve ruhsal sağlığa katkı sağlar.", anay=["Komedi filmleri kısa olmalıdır.", "Gülmek bağışıklığı zayıflatır.", "Stres sağlık için gereklidir."], konu="Gülmenin sağlığa etkisi", konuy=["Film süreleri", "Bağışıklık sisteminin yapısı", "Sinema tarihi"]),
 dict(c=["Göçmen kuşlar, binlerce kilometrelik yolculuklar yapar.", "Leylekler her yıl sonbaharda Afrika'ya göç eder, ilkbaharda geri döner.", "Bu kuşlar yönlerini Güneş'e, yıldızlara ve yer şekillerine bakarak bulur.", "Kafeste muhabbet kuşu beslemek çocuklara sorumluluk kazandırır.", "Göç, kuşların hayatta kalmak için geliştirdiği şaşırtıcı bir yoldur."],
      b=3, ana="Göç, kuşların yaşamlarını sürdürmek için yaptığı uzun ve zorlu bir yolculuktur.", anay=["Muhabbet kuşu beslemek kolaydır.", "Leylekler hiç göç etmez.", "Kuşlar yönlerini bulamaz."], konu="Kuşların göçü", konuy=["Evcil kuş bakımı", "Afrika'nın iklimi", "Yıldızların hareketleri"]),
]
ROM = ["I", "II", "III", "IV", "V"]
for _i, _p in enumerate(P):  # akışı bozan cümlenin yeri II, III ya da IV olsun
    if _p['b'] is not None:
        _yer = [1, 2, 3][_i % 3]; _p['c'].insert(_yer, _p['c'].pop(_p['b'])); _p['b'] = _yer
def _par(p): return "<br>".join(f"({ROM[i]}) {c}" for i, c in enumerate(p['c']))
def par_s(tip):
    def f(R):
        i = R.randrange(len(P)); p = P[i]
        if (tip, i) in KUL: raise Atla
        if tip == 'bozan':
            if p['b'] is None: raise Atla
            KUL.add((tip, i)); d = ROM[p['b']]
            return q(_par(p) + "<br>Bu paragrafta numaralanmış cümlelerden hangisi düşüncenin akışını bozmaktadır?", d, [r for r in ROM[1:] if r != d][:3],
                     f"({d}) cümlesi paragrafın konusunun dışına çıkmıştır.")
        if tip == 'ana':
            KUL.add((tip, i)); return q(_par(p) + "<br>Bu paragrafın ana düşüncesi aşağıdakilerden hangisidir?", p['ana'], p['anay'], "Ana düşünce paragrafın bütününü kapsar; çoğunlukla giriş ya da sonuç cümlesindedir.")
        if tip == 'konu':
            KUL.add((tip, i)); return q(_par(p) + "<br>Bu paragrafın konusu aşağıdakilerden hangisidir?", p['konu'], p['konuy'], "Konu, paragrafta üzerinde durulan genel durumdur.")
    f.__name__ = 'par_' + tip; return f
GC = {"paragrafın giriş cümlesi olabilecek cümle": ["Kitaplar insanın en sadık dostudur.", "Su, canlıların yaşaması için en temel ihtiyaçtır.", "Anadolu, pek çok medeniyete ev sahipliği yapmıştır.", "Ağaçlar doğanın akciğerleridir.", "Spor, sağlıklı yaşamın anahtarıdır."],
      "paragrafın giriş cümlesi olamayacak cümle": ["Bu yüzden her gün kitap okumalıyız.", "Çünkü su olmadan hiçbir canlı yaşayamaz.", "Ancak bu güzellikler giderek yok oluyor.", "Bunun sonucunda ormanlar küçüldü.", "Onun bu sözleri hepimizi etkiledi."]}
F2 = [("Paragraf", "Bir düşünceyi anlatan, birbiriyle bağlantılı cümlelerden oluşan yazı birimi"), ("Giriş cümlesi", "Paragrafa başlangıç olan, genel bir yargı içeren cümle"),
      ("Gelişme bölümü", "Düşüncenin açıklandığı ve örneklendirildiği bölüm"), ("Sonuç cümlesi", "Paragrafı bağlayan, genellikle ana düşünceyi içeren cümle"),
      ("Ana düşünce", "Yazarın paragrafta okura vermek istediği temel mesaj"), ("Akışı bozan cümle", "Konunun dışına çıkarak anlam bütünlüğünü bozan cümle"),
      ("Konu", "Paragrafta üzerinde durulan genel durum, olay ya da düşünce")]
S2 = [("Giriş cümlesi “çünkü, bu yüzden, ancak” gibi bağlayıcılarla başlamaz.", True, ""), ("Ana düşünce çoğunlukla giriş ya da sonuç cümlesinde yer alır.", True, ""),
      ("Akışı bozan cümle konu dışına çıkan cümledir.", True, ""), ("Ana düşünce seçeneği paragrafın yalnızca bir cümlesini kapsamalıdır.", False, "paragrafın bütününü kapsamalıdır"),
      ("Gelişme bölümünde düşünce açıklanır ve örneklendirilir.", True, ""), ("“Bu yüzden” ile başlayan bir cümle giriş cümlesi olabilir.", False, "önceki bir cümleye bağlı olduğu için olamaz"),
      ("Sonuç cümlesi paragrafı bağlar.", True, ""), ("Konu ile ana düşünce her zaman aynıdır.", False, "konu üzerinde durulan durum, ana düşünce verilen mesajdır"),
      ("Paragraftaki cümleler birbiriyle anlamca bağlantılı olmalıdır.", True, ""), ("Bir paragrafta birden fazla ana düşünce bulunmalıdır.", False, "bir ana düşünce bulunur")]
K2_K = L([
 ("Yazarın paragrafta okura vermek istediği temel mesaja ne ad verilir?", "Ana düşünce", ["Konu", "Başlık", "Giriş cümlesi"], "Ana düşünce temel mesajdır."),
 ("Hangi bağlayıcıyla başlayan cümle paragrafın giriş cümlesi olamaz?", "Bu nedenle", ["Her insan", "Doğa", "Anadolu"], "“Bu nedenle” önceki bir cümleye bağlıdır."),
])
K2_Z = L([
 ("Bir paragrafın ana düşüncesini bulurken hangi soru sorulur?", "Yazar bu paragrafta bize ne demek istiyor?", ["Paragrafta kaç cümle var?", "Paragrafın ilk sözcüğü ne?", "Paragrafta hangi kişiler var?"], "Ana düşünce yazarın mesajıdır."),
])
K2_C = L([
 ("“(I) Bir milletin geleceği, çocuklarına verdiği eğitimle şekillenir. (II) ……… (III) Bu yüzden eğitime yapılan her yatırım, aslında geleceğe yapılmış bir yatırımdır.” Paragrafta boş bırakılan yere hangisi getirilmelidir?", "İyi yetişmiş nesiller ülkelerini bilimde, sanatta ve ekonomide ileriye taşır.", ["Okul bahçeleri genellikle geniştir.", "Ancak eğitim hiçbir şeyi değiştirmez.", "Kitapların kapakları renkli olmalıdır."], "Boşluk, eğitim-gelecek ilişkisini açıklamalı ve sonuca bağlanmalıdır."),
 ("“Tarih, geçmişi anlatan bir aynadır. Bu aynaya bakan millet hatalarını görür, başarılarından güç alır.” Bu paragrafta “ayna” sözcüğüyle anlatılmak istenen nedir?", "Tarihin geçmişi yansıtarak ders çıkarmayı sağlaması", ["Tarihin gerçek bir ayna olması", "Tarih kitaplarının parlak olması", "Geçmişin tamamen unutulması"], "Ayna mecaz olarak geçmişi yansıtan, öğreten şeydir."),
])
K[2] = {
 'kolay': uret(K2_K + [par_s('konu'), par_s('bozan'), tanim_s(F2, bol=(1, 6)), gs(GC, "“{x}” için hangisi söylenebilir?", ekstra=["şiirin dizesi olabilecek cümle", "atasözü olarak kullanılan cümle"]), dogru_s(S2, DS("Paragraf"))], 15, tavan=4),
 'zor': uret(K2_Z + [par_s('ana'), par_s('bozan'), par_s('konu'), gh(GC, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kavram_s(F2), dogru_s(S2, YS("Paragraf"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [par_s('ana'), par_s('bozan'), gh(GC, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(0, 1))], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Ne zaman, nasıl, niçin, ne kadar” sözcükleri hangi tür zarflardır?", "Soru zarfı", ["Durum zarfı", "Zaman zarfı", "Yer-yön zarfı"], "Fiili soru yoluyla nitelerler."),
   ("Paragrafı bağlayan, genellikle ana düşünceyi içeren cümleye ne denir?", "Sonuç cümlesi", ["Giriş cümlesi", "Gelişme cümlesi", "Akışı bozan cümle"], "Sonuç cümlesi paragrafı toparlar."),
 ]) + [tur_s(ZF, ["“{x}” cümlesindeki koyu zarfın türü nedir?"], ZF_K, ad='zfU'), tur_s(ZSI, ["“{x}” cümlesinde koyu sözcük hangi türdendir?"], ZSI_K, ad='zsiU'),
       tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(GC, "“{x}” hangi gruptadır?", 'gcU', ekstra=["şiirin dizesi olabilecek cümle", "atasözü olarak kullanılan cümle"]), par_s('konu'), par_s('bozan')], 20, tavan=4),
 'zor': uret(L([
   ("“Yaşlı adam yavaşça kalktı, pencereyi biraz araladı ve dışarı baktı.” cümlesindeki zarflar sırasıyla hangi türdendir?", "Durum – miktar – yer-yön", ["Zaman – durum – yer-yön", "Durum – zaman – miktar", "Miktar – durum – yer-yön"], "Yavaşça (nasıl), biraz (ne kadar), dışarı (nereye)."),
 ]) + [tur_s(NIT, ["“{x}” cümlesinde koyu zarf hangi sözcük türünü nitelemiştir?"], NIT_K, ad='nitU'), bul_s(ZF, ["Hangi cümlede {k} kullanılmıştır?"], ad='zfbU'), par_s('ana'), par_s('bozan'),
       kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), dogru_s(SU, YS("Zarflar ve paragraf"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([
   ("“(I) Kitap okuma alışkanlığı küçük yaşta kazanılır. (II) Evinde kitap gören çocuk, kitabı hayatının doğal bir parçası sayar. (III) Anne babasını okurken gören çocuk da onları örnek alır. (IV) ……… ” Paragrafın sonuna getirilebilecek en uygun cümle hangisidir?", "Bu yüzden ailelerin çocuklarına okuma konusunda örnek olması gerekir.", ["Çocuklar en çok oyun oynamayı sever.", "Kitap fiyatları her yıl artmaktadır.", "Ancak okumak hiçbir işe yaramaz."], "Sonuç cümlesi önceki düşünceleri bağlamalıdır."),
   ("“Sabahleyin erkenden kalktım, bahçeye çıktım; çiçekler çok güzel kokuyordu.” cümlesinde hangi zarf türü yoktur?", "Soru zarfı", ["Zaman zarfı", "Miktar zarfı", "Durum zarfı"], "Sabahleyin (zaman), erkenden (zaman/durum), çok (miktar), güzel (durum); soru zarfı yok."),
 ]) + [bul_s(ZF, ["Hangi cümlede koyu sözcük {k} değildir?"], degil=True, ad='zfUd'), par_s('ana'), par_s('bozan'), gh(GC, "Hangisi “{g}” sayılmaz?", degil=True, ad='gcUd'),
       oncul_s(SU), oncul_s(SU, 4), dogru_s(SU, YS("Okuma kültürü ünitesi"), yanlis=True)], 20, tavan=4),
}
