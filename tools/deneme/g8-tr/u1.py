# 8. sınıf Türkçe · 1. ünite: Okuma Kültürü
# K1 Fiilimsiler · K2 Metin türleri, anlatım biçimleri, düşünceyi geliştirme yolları
K = {}

# ---------------- K1 Fiilimsiler ----------------
FM = [("Her sabah <b>yürümek</b> sağlığımıza iyi gelir.", "İsim-fiil"), ("Annemin <b>gülüşü</b> evi aydınlatır.", "İsim-fiil"), ("Kitap <b>okumayı</b> çok severim.", "İsim-fiil"),
      ("Onun bu <b>bakışından</b> hoşlanmadım.", "İsim-fiil"), ("Erken <b>kalkmak</b> zor geliyor.", "İsim-fiil"), ("Dedemin <b>anlatışı</b> masalı daha güzel yapıyordu.", "İsim-fiil"),
      ("Bu yaz yüzme <b>öğrenmeyi</b> planlıyorum.", "İsim-fiil"), ("Sınava <b>hazırlanmak</b> sabır ister.", "İsim-fiil"), ("Takımın <b>dönüşü</b> coşkuyla karşılandı.", "İsim-fiil"),
      ("<b>Uçan</b> kuşları uzun uzun izledik.", "Sıfat-fiil"), ("<b>Okunacak</b> kitapları rafa dizdim.", "Sıfat-fiil"), ("<b>Tanıdık</b> bir ses beni çağırdı.", "Sıfat-fiil"),
      ("<b>Kırılmış</b> vazoyu çöpe attık.", "Sıfat-fiil"), ("<b>Gelenler</b> salona alındı.", "Sıfat-fiil"), ("<b>Akar</b> su pislik tutmaz.", "Sıfat-fiil"),
      ("<b>Görülmemiş</b> bir kalabalık vardı.", "Sıfat-fiil"), ("<b>Bitmez</b> tükenmez bir enerjisi var.", "Sıfat-fiil"), ("<b>Okuduğum</b> romanı sana da öneririm.", "Sıfat-fiil"),
      ("<b>Yaşanası</b> bir şehir burası.", "Sıfat-fiil"),
      ("Çocuk <b>koşarak</b> yanımıza geldi.", "Zarf-fiil"), ("Eve <b>gelince</b> beni ara.", "Zarf-fiil"), ("Kapıyı <b>açar açmaz</b> içeri daldı.", "Zarf-fiil"),
      ("<b>Okudukça</b> kelime hazinem gelişiyor.", "Zarf-fiil"), ("Ödevini <b>bitirmeden</b> dışarı çıkma.", "Zarf-fiil"), ("Okula <b>giderken</b> eski bir arkadaşımla karşılaştım.", "Zarf-fiil"),
      ("Kitabı <b>alıp</b> odasına çekildi.", "Zarf-fiil"), ("<b>Gülerek</b> konuşmaya başladı.", "Zarf-fiil"), ("Buraya <b>geleli</b> üç yıl oldu.", "Zarf-fiil"),
      ("Bugün okula <b>gelme</b>.", "Fiilimsi değildir"), ("Çocuklar <b>dondurma</b> yedi.", "Fiilimsi değildir"), ("Salonun <b>girişi</b> çok genişti.", "Fiilimsi değildir"),
      ("Babam yeni bir <b>çakmak</b> aldı.", "Fiilimsi değildir")]
FM_K = ["İsim-fiil", "Sıfat-fiil", "Zarf-fiil", "Fiilimsi değildir"]
FE = {"İsim-fiil eki": ["-ma", "-me", "-mak", "-mek", "-ış", "-iş", "-uş", "-üş"], "Sıfat-fiil eki": ["-an", "-en", "-ası", "-maz", "-ar", "-dık", "-acak", "-mış"],
      "Zarf-fiil eki": ["-ıp", "-arak", "-ınca", "-dıkça", "-madan", "-ken", "-alı", "-casına"]}
F1 = [("Fiilimsi", "Fiilden türeyip cümlede isim, sıfat ya da zarf görevi yapan sözcük"), ("İsim-fiil", "Fiilden türeyip bir işin, oluşun adı olan fiilimsi"),
      ("Sıfat-fiil", "Fiilden türeyip bir ismi niteleyen fiilimsi"), ("Zarf-fiil", "Fiilden türeyip cümleye zaman, durum gibi anlamlar katan fiilimsi"),
      ("Adlaşmış sıfat-fiil", "Nitelediği isim düşünce isim yerine kullanılan sıfat-fiil"), ("Kalıcı isim", "Fiilimsi ekiyle türeyip bir nesnenin adı olarak kalıplaşan sözcük")]
S1 = [("Fiilimsiler cümlenin yüklemi olmaz.", True, ""), ("Fiilimsiler kip ve kişi eki almaz.", True, ""), ("“Gelme!” cümlesindeki “gelme” isim-fiildir.", False, "-me olumsuzluk ekidir; sözcük yüklemdir"),
      ("“Dondurma” sözcüğü kalıcı isim olduğu için fiilimsi sayılmaz.", True, ""), ("Sıfat-fiil nitelediği ismi düşünce adlaşabilir.", True, ""), ("Zarf-fiiller genellikle fiili niteler.", True, ""),
      ("“-ınca” bir sıfat-fiil ekidir.", False, "zarf-fiil ekidir"), ("“-dık” bir sıfat-fiil ekidir.", True, ""), ("“-ış” bir zarf-fiil ekidir.", False, "isim-fiil ekidir"),
      ("“Koşarak” sözcüğü zarf-fiildir.", True, ""), ("“Uçan kuş” tamlamasında “uçan” sıfat-fiildir.", True, ""), ("Fiilimsiler yalnızca isim görevinde kullanılır.", False, "isim, sıfat ve zarf görevinde kullanılır")]
K1_K = L([("Aşağıdaki sözcüklerden hangisi isim-fiildir?", "okumak", ["okuyan", "okuyunca", "okuyarak"], "-mak isim-fiil ekidir."),
          ("Hangi sözcükte zarf-fiil eki vardır?", "gelince", ["gelen", "geliş", "gelecek"], "-ince zarf-fiil ekidir.")])
K1_Z = L([("“Sabah <b>uyanınca</b> pencereyi açtım, <b>esen</b> rüzgârı hissettim.” cümlesindeki koyu sözcükler sırasıyla hangi fiilimsi türündedir?", "Zarf-fiil – sıfat-fiil", ["Sıfat-fiil – zarf-fiil", "İsim-fiil – sıfat-fiil", "Zarf-fiil – isim-fiil"], "-ınca zarf-fiil; -en sıfat-fiil."),
          ("Hangi cümlede altı çizili sözcük fiilimsi değildir?", "Bu akşam bize <u>gelme</u>, işim var.", ["Sana <u>gelmek</u> istiyorum.", "<u>Gelen</u> misafirler oturdu.", "Okula <u>gelince</u> haber ver."], "“Gelme” olumsuz emir; yüklemdir.")])
K1_C = L([("I. Hızlı <u>koşan</u> atlet birinci oldu.<br>II. <u>Koşmak</u> kalbe iyi gelir.<br>III. Bahçede <u>koşarken</u> düştü.<br>IV. Herkes koşuya <u>katıldı</u>.<br>Altı çizili sözcüklerden hangileri fiilimsidir?", "I, II ve III", ["I ve II", "II ve IV", "I, III ve IV"], "Katıldı çekimli fiil, yüklemdir."),
          ("“Yazdığı mektubu okuyunca gözleri doldu, ağlamamak için kendini zor tuttu.” cümlesinde hangi fiilimsi türü yoktur?", "Hepsi vardır; eksik tür yoktur.", ["İsim-fiil", "Sıfat-fiil", "Zarf-fiil"], "Yazdığı (sıfat-fiil), okuyunca (zarf-fiil), ağlamamak (isim-fiil)."),
          ("“Gülmek” sözcüğünden türeyen aşağıdaki sözcüklerden hangisi cümlede zarf görevinde kullanılır?", "gülerek", ["gülüş", "gülen", "gülmek"], "-erek zarf-fiil ekidir.")])
K[1] = {
 'kolay': uret(K1_K + [tur_s(FM, ["“{x}” cümlesindeki koyu sözcük hangi türdendir?"], FM_K), grup_s(FE, "“{x}” hangi fiilimsinin ekidir?", ekstra=["Kişi eki"]), tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("Fiilimsiler"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(FM, ["“{x}” cümlesinde koyu yazılan sözcük hangi fiilimsi türündedir?"], FM_K, ad='fm2'), bul_s(FM, ["Aşağıdaki cümlelerin hangisinde koyu sözcük {k}dir?"], {"İsim-fiil": "bir isim-fiil", "Sıfat-fiil": "bir sıfat-fiil", "Zarf-fiil": "bir zarf-fiil", "Fiilimsi değildir": "fiilimsi olmayan bir sözcük"}),
                     grup_hangi_s(FE, "Aşağıdakilerden hangisi {g} olarak gösterilebilir?"), kavram_s(F1), dogru_s(S1, YS("Fiilimsiler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(FM, ["Aşağıdaki cümlelerin hangisinde koyu sözcük {k} değildir?"], {"İsim-fiil": "bir isim-fiil", "Sıfat-fiil": "bir sıfat-fiil", "Zarf-fiil": "bir zarf-fiil"}, degil=True, ad='fmd', cevap=["İsim-fiil", "Sıfat-fiil", "Zarf-fiil"]),
                        grup_hangi_s(FE, "Aşağıdakilerden hangisi {g} değildir?", degil=True), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=3),
}

# ---------------- K2 Metin türleri, anlatım biçimleri, düşünceyi geliştirme ----------------
MT = [("Fıkra (köşe yazısı)", "Güncel bir konuda yazarın kişisel görüşünü kısa ve samimi bir dille anlattığı yazı"), ("Makale", "Bir görüşü kanıtlarla, ciddi ve bilimsel bir dille savunan yazı"),
      ("Deneme", "Yazarın kendi kendiyle konuşur gibi, kanıtlama kaygısı olmadan düşüncelerini anlattığı yazı"), ("Roman", "Uzun, çok olaylı ve çok kişili hikâye edici metin"),
      ("Destan", "Bir milletin hayatını derinden etkileyen olayları olağanüstü unsurlarla anlatan metin"), ("Biyografi", "Bir kişinin hayatını başkasının anlattığı yazı"),
      ("Otobiyografi", "Kişinin kendi hayatını anlattığı yazı"), ("Gezi yazısı", "Gezilip görülen yerlerin izlenimlerle anlatıldığı yazı")]
AB = [("Dün akşam eve dönerken yolda eski bir arkadaşıma rastladım. Birlikte çay içip sohbet ettik.", "Öyküleyici"), ("Köyümüz yemyeşil bir vadide, iki dağın arasında saklanmıştı.", "Betimleyici"),
      ("Kutup ayıları yalnızca Kuzey Kutbu'nda yaşar ve kalın bir yağ tabakasıyla soğuktan korunur.", "Açıklayıcı"), ("Bazıları ödevlerin gereksiz olduğunu söylüyor; oysa ödevler öğrenmeyi pekiştirir.", "Tartışmacı"),
      ("Kapıyı açtım, içeri girdim ve masadaki mektubu gördüm.", "Öyküleyici"), ("Gökyüzü kurşuni bulutlarla kaplı, rüzgâr incecik dalları savuruyordu.", "Betimleyici"),
      ("Fotosentez, bitkilerin ışık enerjisiyle besin üretmesidir.", "Açıklayıcı"), ("Kimileri teknolojinin insanları yalnızlaştırdığını düşünür; ama doğru kullanıldığında insanları birbirine yaklaştırır.", "Tartışmacı"),
      ("Sabah erkenden yola çıktık, öğlene doğru köye vardık.", "Öyküleyici"), ("Yaşlı adamın kırış kırış elleri ve çakmak çakmak gözleri vardı.", "Betimleyici"),
      ("Depremler, yer kabuğundaki kırılmalar sonucu oluşur.", "Açıklayıcı"), ("Spor yalnızca vücudu değil, zihni de güçlendirir; bunu yadsıyanlar yanılıyor.", "Tartışmacı")]
AB_K = ["Öyküleyici", "Betimleyici", "Açıklayıcı", "Tartışmacı"]
DG = [("Mutluluk, insanın içinde bulunduğu durumdan hoşnut olmasıdır.", "Tanımlama"), ("Pek çok sanatçı yoksulluk içinde yaşamıştır; örneğin Van Gogh hayatı boyunca yalnızca bir tablo satabilmiştir.", "Örneklendirme"),
      ("Şehir hayatı hızlıdır; köy hayatı ise daha sakin ve yavaştır.", "Karşılaştırma"), ("Atatürk'ün dediği gibi “Hayatta en hakiki mürşit ilimdir.”", "Tanık gösterme"),
      ("Araştırmaya göre öğrencilerin yüzde altmışı günde iki saatten fazla ekran başında kalıyor.", "Sayısal verilerden yararlanma"), ("Kitaplar, insanı başka dünyalara taşıyan birer gemi gibidir.", "Benzetme"),
      ("Dostluk, iyi ve kötü günde birbirine destek olmaktır.", "Tanımlama"), ("Bazı hayvanlar kış uykusuna yatar; örneğin ayılar kışı uyuyarak geçirir.", "Örneklendirme"),
      ("Romanlar uzun ve çok olaylıdır, öyküler ise kısa ve tek olaylıdır.", "Karşılaştırma"), ("Mevlana “Ya olduğun gibi görün ya göründüğün gibi ol.” der.", "Tanık gösterme"),
      ("Türkiye'de her yıl yaklaşık bir milyon ton plastik atık denize karışıyor.", "Sayısal verilerden yararlanma"), ("Çocuk ruhu yumuşak bir balmumu gibidir; ne verirseniz o şekli alır.", "Benzetme"),
      ("Erdem, insanı iyiye ve doğruya yönelten ahlaki olgunluktur.", "Tanımlama"), ("Geri dönüşüm her şeye uygulanabilir; örneğin eski cam şişeler yeniden şişe olur.", "Örneklendirme"),
      ("Kedi bağımsız bir hayvandır, köpek ise sahibine daha bağlıdır.", "Karşılaştırma"), ("Yunus Emre “Gelin tanış olalım” diyerek sevgiye çağırır.", "Tanık gösterme"),
      ("Ülkemizde okuma oranı son beş yılda yüzde on beş arttı.", "Sayısal verilerden yararlanma"), ("Zaman, akıp giden bir nehir gibidir; geri dönmez.", "Benzetme")]
DG_K = ["Tanımlama", "Örneklendirme", "Karşılaştırma", "Tanık gösterme", "Sayısal verilerden yararlanma", "Benzetme"]
S2 = [("Makale bir görüşü kanıtlarla savunur.", True, ""), ("Denemede yazar düşüncelerini kanıtlama kaygısı taşımaz.", True, ""), ("Fıkra güncel bir konuda kısa görüş bildirir.", True, ""),
      ("Betimleyici anlatımda olaylar zaman sırasıyla anlatılır.", False, "bu öyküleyici anlatımdır; betimlemede görüntü resmedilir"), ("Ünlü birinin sözüne başvurmak tanık göstermedir.", True, ""),
      ("Tartışmacı anlatımda karşıt görüş çürütülmeye çalışılır.", True, ""), ("Açıklayıcı anlatımın amacı bilgi vermektir.", True, ""), ("Biyografide kişi kendi hayatını anlatır.", False, "bu otobiyografidir"),
      ("İstatistiklere başvurmak örneklendirmedir.", False, "sayısal verilerden yararlanmadır"), ("Destanlarda olağanüstü unsurlar bulunur.", True, ""), ("Betimlemede sıfatlar yoğun kullanılır.", True, ""), ("Makalenin dili samimi ve sohbet havasındadır.", False, "ciddi ve bilimseldir")]
K2_K = L([("Bir görüşü kanıtlarla, bilimsel bir dille savunan yazı türü hangisidir?", "Makale", ["Deneme", "Fıkra", "Anı"], "Makale kanıta dayalıdır.")])
K2_C = L([("“Bazı insanlar kitap okumanın zaman kaybı olduğunu düşünüyor. Oysa yapılan bir araştırmaya göre düzenli okuyanların kelime dağarcığı yüzde kırk daha geniştir. Üstelik okumak, insanın hayal gücünü de besler.” Bu paragrafta hangi anlatım biçimi ve düşünceyi geliştirme yolu kullanılmıştır?", "Tartışmacı anlatım – sayısal verilerden yararlanma", ["Öyküleyici anlatım – tanık gösterme", "Betimleyici anlatım – benzetme", "Açıklayıcı anlatım – tanımlama"], "Karşıt görüş çürütülüyor ve oran veriliyor."),
          ("Kendi hayatını anlatan bir yazar ile başkasının hayatını anlatan bir yazarın yazdığı metinler sırasıyla hangisidir?", "Otobiyografi – biyografi", ["Biyografi – otobiyografi", "Anı – deneme", "Günlük – makale"], "Kendi hayatı: otobiyografi.")])
K[2] = {
 'kolay': uret(K2_K + [tanim_s(MT, bol=(0, 5)), tur_s(AB, ["“{x}”<br>Bu metinde hangi anlatım biçimi kullanılmıştır?"], AB_K, ad='ab'), tur_s(DG, ["“{x}”<br>Bu cümlede hangi düşünceyi geliştirme yolu kullanılmıştır?"], DG_K, ad='dg'), dogru_s(S2, DS("Metin türleri ve anlatım"))], 15, tavan=4),
 'zor': uret([kavram_s(MT), tur_s(AB, ["“{x}”<br>Bu parçanın anlatım biçimi hangisidir?"], AB_K, ad='ab2'), tur_s(DG, ["“{x}”<br>Yazar bu cümlede düşüncesini hangi yolla geliştirmiştir?"], DG_K, ad='dg2'), bul_s(DG, ["Aşağıdaki cümlelerin hangisinde {k} vardır?"], ad='dgb'), dogru_s(S2, YS("Metin türleri ve anlatım"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(AB, ["Aşağıdaki parçaların hangisinde {k} anlatım kullanılmamıştır?"], {k: k.lower() for k in AB_K}, degil=True, ad='abd'), bul_s(DG, ["Aşağıdaki cümlelerin hangisinde {k} yoktur?"], degil=True, ad='dgd'),
                        oncul_s(S2), oncul_s(S2, 4), tanim_s(MT, "“{t}” Bu açıklama hangi türe aittir?", bol=(5, None))], 15, tavan=3),
}

SU = S1 + S2 + [("“-arak” bir isim-fiil ekidir.", False, "zarf-fiil ekidir"), ("Fıkra uzun ve bilimsel bir yazı türüdür.", False, "kısa ve samimi bir yazı türüdür"),
                ("Karşılaştırmada iki varlığın benzerlik ve farkları gösterilir.", True, ""), ("“Giriş” sözcüğü her cümlede isim-fiildir.", False, "kalıcı isim olarak kullanıldığında fiilimsi değildir"),
                ("Benzetme, bir şeyi başka bir şeye benzeterek anlatmaktır.", True, "")]
U = {
 'kolay': uret(L([("Aşağıdakilerden hangisi sıfat-fiildir?", "kırılan", ["kırmak", "kırınca", "kırış"], "-an sıfat-fiil ekidir."),
                  ("Kişinin kendi hayatını anlattığı yazıya ne denir?", "Otobiyografi", ["Biyografi", "Makale", "Fıkra"], "Kendi hayatı → otobiyografi.")])
               + [tur_s(FM, ["Cümle: “{x}”<br>Koyu sözcüğün türü nedir?"], FM_K, ad='fmU'), tur_s(AB, ["Parça: “{x}”<br>Anlatım biçimi hangisidir?"], AB_K, ad='abU'), tur_s(DG, ["Cümle: “{x}”<br>Hangi düşünceyi geliştirme yolu vardır?"], DG_K, ad='dgU'), grup_s(FE, "“{x}” hangi grubun ekidir?", ekstra=["Kişi eki"]), dogru_s(SU, DS("Fiilimsiler ve metin türleri"))], 20, tavan=4),
 'zor': uret(L([("“Okula <b>giderken</b> <b>yağan</b> karı izledim, <b>yürümenin</b> tadını çıkardım.” cümlesindeki koyu sözcükler sırasıyla hangi türdendir?", "Zarf-fiil – sıfat-fiil – isim-fiil", ["Sıfat-fiil – zarf-fiil – isim-fiil", "Zarf-fiil – isim-fiil – sıfat-fiil", "İsim-fiil – sıfat-fiil – zarf-fiil"], "-ken, -an, -me.")])
             + [bul_s(FM, ["Hangi cümlede koyu sözcük {k}dir?"], {"İsim-fiil": "bir isim-fiil", "Sıfat-fiil": "bir sıfat-fiil", "Zarf-fiil": "bir zarf-fiil", "Fiilimsi değildir": "fiilimsi olmayan bir sözcük"}, ad='fmbU'),
                bul_s(AB, ["Hangi parçada {k} anlatım kullanılmıştır?"], {k: k.lower() for k in AB_K}, ad='abbU'), kv(F1 + MT, "“{k}” için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU), dogru_s(SU, YS("Fiilimsiler ve metin türleri"), yanlis=True), tur_s(DG, ["Yazar “{x}” cümlesinde düşüncesini nasıl geliştirmiştir?"], DG_K, ad='dgU2')], 20, tavan=4),
 'cokzor': uret(L([("“Yıllar önce gittiğim o köyü hâlâ unutamıyorum. Taş evlerin arasından akan dere, sabahları köyü saran sis ve fırından yayılan ekmek kokusu gözümün önünde.” Bu parçada hangi fiilimsi türü ve anlatım biçimi birlikte kullanılmıştır?", "Sıfat-fiil – betimleyici anlatım", ["Zarf-fiil – tartışmacı anlatım", "İsim-fiil – açıklayıcı anlatım", "Sıfat-fiil – tartışmacı anlatım"], "Gittiğim, akan, saran (sıfat-fiil); görüntü resmediliyor."),
                   ("“Gençler kitap okumuyor diyenler yanılıyor. Kütüphanelerde yapılan sayım, gençlerin geçen yıla göre yüzde yirmi daha fazla kitap ödünç aldığını gösteriyor.” Bu parçayla ilgili hangisi söylenemez?", "Benzetmeye başvurulmuştur.", ["Tartışmacı anlatım vardır.", "Sayısal veri kullanılmıştır.", "Sıfat-fiil kullanılmıştır."], "Benzetme yoktur; diyenler, yapılan sıfat-fiildir.")])
                + [bul_s(FM, ["Hangi cümlede koyu sözcük {k} değildir?"], {"İsim-fiil": "bir isim-fiil", "Sıfat-fiil": "bir sıfat-fiil", "Zarf-fiil": "bir zarf-fiil"}, degil=True, ad='fmUd', cevap=["İsim-fiil", "Sıfat-fiil", "Zarf-fiil"]),
                   bul_s(DG, ["Hangi cümlede {k} kullanılmamıştır?"], degil=True, ad='dgUd'), oncul_s(SU, 4), dogru_s(SU, YS("Okuma kültürü"), yanlis=True), tn(F1 + MT, "“{t}” Bu açıklama hangi kavrama aittir?", 'tnU')], 20, tavan=4),
}
