# 8. sınıf Türkçe · 2. ünite: Millî Mücadele ve Atatürk
# K1 Sözcükte anlam ve söz sanatları · K2 Cümlenin ögeleri
K = {}

# ---------------- K1 ----------------
AN = [("Bu bıçak çok <b>keskin</b>, dikkatli kullan.", "Gerçek anlam"), ("Kışın <b>soğuk</b> rüzgârlar esti.", "Gerçek anlam"), ("Bahçedeki <b>ağaç</b> meyve verdi.", "Gerçek anlam"),
      ("Kardeşim yüzünü <b>sıcak</b> suyla yıkadı.", "Gerçek anlam"), ("Yolun sonunda <b>yüksek</b> bir dağ vardı.", "Gerçek anlam"),
      ("Onun <b>keskin</b> zekâsı herkesi şaşırttı.", "Mecaz anlam"), ("Bize karşı çok <b>soğuk</b> davrandı.", "Mecaz anlam"), ("Bu haberi duyunca <b>yüreği yandı</b>.", "Mecaz anlam"),
      ("Komşumuz bizi <b>sıcak</b> bir gülümsemeyle karşıladı.", "Mecaz anlam"), ("Bu konuda onun sözü <b>ağır</b> basar.", "Mecaz anlam"),
      ("Masanın <b>ayağı</b> kırılmış.", "Yan anlam"), ("Dağın <b>eteğinde</b> küçük bir köy vardı.", "Yan anlam"), ("Şişenin <b>ağzını</b> sıkıca kapattı.", "Yan anlam"),
      ("Kapının <b>kolu</b> elimde kaldı.", "Yan anlam"), ("Gömleğin <b>yakası</b> kirlenmiş.", "Yan anlam"),
      ("Üçgenin iç <b>açıları</b> toplamı 180 derecedir.", "Terim anlam"), ("Oyunun ikinci <b>perdesi</b> çok etkileyiciydi.", "Terim anlam"), ("Bu cümlenin <b>yüklemi</b> sondadır.", "Terim anlam"),
      ("Hücrenin <b>çekirdeği</b> kalıtım bilgisini taşır.", "Terim anlam"), ("Şarkının <b>nakaratı</b> çok akılda kalıcıydı.", "Terim anlam")]
AN_K = ["Gerçek anlam", "Mecaz anlam", "Yan anlam", "Terim anlam"]
SS = [("Askerler <b>aslan gibi</b> savaştı.", "Benzetme"), ("Annemin <b>inci gibi</b> dişleri vardı.", "Benzetme"), ("Gözleri <b>yıldız gibi</b> parlıyordu.", "Benzetme"),
      ("Onun sesi <b>bülbül gibi</b> güzeldir.", "Benzetme"),
      ("Rüzgâr ağaçlarla <b>fısıldaşıyordu</b>.", "Kişileştirme"), ("Güneş bize <b>gülümsüyordu</b>.", "Kişileştirme"), ("Yaşlı çınar yıllardır köyü <b>bekliyordu</b>.", "Kişileştirme"),
      ("Bulutlar <b>ağladı</b>, toprak sevindi.", "Kişileştirme"),
      ("Dağ dedi ki: <b>“Ben burada binlerce yıldır duruyorum.”</b>", "Konuşturma"), ("Kalem bana döndü: <b>“Beni neden hiç kullanmıyorsun?”</b>", "Konuşturma"), ("Deniz seslendi: <b>“Gelin, dalgalarımla oynayın!”</b>", "Konuşturma"),
      ("Çınar ağacı <b>“Gölgemde dinlenin çocuklar.” dedi</b>.", "Konuşturma"),
      ("Bir gülüp bir <b>ağlıyorum</b> bu hayatın içinde.", "Karşıtlık"), ("<b>Zengin de yoksul da</b> aynı sofrada buluştu.", "Karşıtlık"), ("<b>Gece ile gündüz</b> gibiydiler.", "Karşıtlık"),
      ("<b>Ağlarım</b> hatıra geldikçe <b>güldüğüm</b> günler.", "Karşıtlık"),
      ("Öyle çok güldük ki <b>gözlerimizden yaşlar sel oldu</b>.", "Abartma"), ("<b>Bin kere</b> söyledim, yine dinlemedin.", "Abartma"), ("<b>Dünyalar kadar</b> ödevim var.", "Abartma"),
      ("Sesi <b>yedi kat göğe</b> ulaştı.", "Abartma")]
SS_K = ["Benzetme", "Kişileştirme", "Konuşturma", "Karşıtlık", "Abartma"]
F1 = [("Gerçek anlam", "Sözcüğün akla gelen ilk anlamı"), ("Mecaz anlam", "Sözcüğün gerçek anlamından tamamen uzaklaşarak kazandığı anlam"),
      ("Yan anlam", "Gerçek anlamla bağı koparılmadan kazanılan anlam"), ("Terim anlam", "Bir bilim, sanat ya da meslek dalına özgü anlam"),
      ("Benzetme (teşbih)", "Bir varlığı bir yönden daha güçlü olan başka bir varlığa benzetme"), ("Kişileştirme (teşhis)", "İnsan dışındaki varlıklara insan özelliği verme"),
      ("Konuşturma (intak)", "İnsan dışındaki varlıkları konuşturma"), ("Karşıtlık (tezat)", "Zıt kavramları bir arada kullanma"), ("Abartma (mübalağa)", "Bir durumu olduğundan çok büyük ya da küçük gösterme")]
S1 = [("Konuşturmanın olduğu yerde kişileştirme de vardır.", True, ""), ("Her kişileştirmede konuşturma da vardır.", False, "kişileştirmede konuşturma olmayabilir"), ("“Masanın ayağı” sözünde yan anlam vardır.", True, ""),
      ("“Keskin zekâ” sözünde “keskin” gerçek anlamdadır.", False, "mecaz anlamdadır"), ("“Açı” sözcüğü matematikte terim anlamlıdır.", True, ""), ("“Aslan gibi asker” sözünde benzetme vardır.", True, ""),
      ("Zıt kavramların bir arada kullanılmasına abartma denir.", False, "karşıtlık (tezat) denir"), ("Bilinmeyen bir sözcüğün anlamı bağlamdan tahmin edilebilir.", True, ""), ("Yan anlamda gerçek anlamla bağ tamamen kopar.", False, "bağ korunur; tamamen koparsa mecaz olur"),
      ("“Bin kere söyledim.” sözünde abartma vardır.", True, ""), ("Terim anlamlı sözcükler yalnızca günlük konuşmada kullanılır.", False, "bir bilim, sanat ya da meslek dalına özgüdür"), ("Benzetmede “gibi” edatı sıkça kullanılır.", True, "")]
K1_K = L([("“Dağın eteği” sözündeki “etek” sözcüğü hangi anlamda kullanılmıştır?", "Yan anlam", ["Gerçek anlam", "Terim anlam", "Mecaz anlam"], "Eteğin aşağıda olma özelliğiyle bağ korunmuştur.")])
K1_Z = L([("Aşağıdaki cümlelerin hangisinde “ağır” sözcüğü mecaz anlamda kullanılmıştır?", "Bu sözler bana çok ağır geldi.", ["Bu çanta çok ağır.", "Ağır yükü taşıyamadı.", "Ağır demir kapıyı itti."], "Ağır gelmek: üzmek, incitmek."),
          ("“Rüzgâr pencereme vurup ‘Uyan artık!’ diye bağırdı.” cümlesinde hangi söz sanatları birlikte kullanılmıştır?", "Kişileştirme ve konuşturma", ["Benzetme ve abartma", "Karşıtlık ve benzetme", "Yalnız benzetme"], "Rüzgâra insan özelliği verilmiş ve konuşturulmuştur.")])
K1_C = L([("I. Şehrin kalbi bu meydanda atar.<br>II. Kalbi çok hızlı atıyordu.<br>III. Kalp, kanı vücuda pompalar.<br>IV. Onun kalbi taş gibidir.<br>Numaralı cümlelerin hangilerinde “kalp” sözcüğü gerçek anlamı dışında kullanılmıştır?", "I ve IV", ["II ve III", "I ve II", "III ve IV"], "Şehrin kalbi (merkez), taş gibi kalp (duygusuz) mecazdır."),
          ("“Sen güldükçe güller açar, ağladıkça bulutlar yağmur döker.” dizesinde hangi söz sanatı yoktur?", "Konuşturma", ["Kişileştirme", "Karşıtlık", "Abartma"], "Kimse konuşturulmamıştır; güldükçe-ağladıkça karşıtlık, güllerin açması abartma, bulutların ağlaması kişileştirmedir.")])
K[1] = {
 'kolay': uret(K1_K + [tur_s(AN, ["“{x}” cümlesindeki koyu sözcük hangi anlamda kullanılmıştır?"], AN_K, ad='an'), tur_s(SS, ["“{x}” cümlesinde hangi söz sanatı vardır?"], SS_K, ad='ss'), tanim_s(F1, bol=(0, 5)), dogru_s(S1, DS("Sözcükte anlam ve söz sanatları"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(AN, ["“{x}” cümlesinde koyu sözcüğün anlam özelliği hangisidir?"], AN_K, ad='an2'), bul_s(SS, ["Aşağıdaki cümlelerin hangisinde {k} sanatı vardır?"], {k: k.lower() for k in SS_K}, ad='ssb'), kavram_s(F1), dogru_s(S1, YS("Sözcükte anlam ve söz sanatları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(AN, ["Aşağıdaki cümlelerin hangisinde koyu sözcük {k}da kullanılmamıştır?"], {"Gerçek anlam": "gerçek anlamı", "Mecaz anlam": "mecaz anlamı", "Yan anlam": "yan anlamı", "Terim anlam": "terim anlamı"}, degil=True, ad='and'),
                        bul_s(SS, ["Aşağıdaki cümlelerin hangisinde {k} sanatı yoktur?"], {k: k.lower() for k in SS_K}, degil=True, ad='ssd'), oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(5, None))], 15, tavan=3),
}

# ---------------- K2 Cümlenin ögeleri ----------------
OG = [("<b>Öğrenciler</b> bahçede top oynadı.", "Özne"), ("Dün akşam <b>misafirler</b> geldi.", "Özne"), ("<b>Kuşlar</b> sabahtan beri ötüyor.", "Özne"), ("Bu kitabı <b>ablam</b> yazdı.", "Özne"),
      ("<b>Rüzgâr</b> camları titretti.", "Özne"),
      ("Annem <b>pastayı</b> fırına koydu.", "Belirtili nesne"), ("Kardeşim <b>beni</b> kapıda bekledi.", "Belirtili nesne"), ("Öğretmen <b>soruları</b> tahtaya yazdı.", "Belirtili nesne"),
      ("Dedem <b>gazeteyi</b> dikkatle okudu.", "Belirtili nesne"), ("Komşumuz <b>arabasını</b> yıkadı.", "Belirtili nesne"),
      ("Babam markete gidip <b>ekmek</b> aldı.", "Belirtisiz nesne"), ("Teyzem bize <b>kek</b> getirdi.", "Belirtisiz nesne"), ("Akşam <b>film</b> izledik.", "Belirtisiz nesne"),
      ("Çocuklar bahçeye <b>fidan</b> dikti.", "Belirtisiz nesne"), ("Annem sabah <b>çorba</b> pişirdi.", "Belirtisiz nesne"),
      ("Hafta sonu <b>Ankara'ya</b> gittik.", "Dolaylı tümleç"), ("Kitapları <b>rafta</b> buldum.", "Dolaylı tümleç"), ("Mektubu <b>arkadaşıma</b> gönderdim.", "Dolaylı tümleç"),
      ("Kedi <b>ağaçtan</b> atladı.", "Dolaylı tümleç"), ("Bu hediyeyi <b>annenden</b> aldım.", "Dolaylı tümleç"),
      ("<b>Dün akşam</b> sinemaya gittik.", "Zarf tümleci"), ("Çocuk <b>hızla</b> koştu.", "Zarf tümleci"), ("Bu habere <b>çok</b> üzüldük.", "Zarf tümleci"),
      ("<b>Arkadaşımla</b> parka gittim.", "Zarf tümleci"), ("Sınav için <b>gece gündüz</b> çalıştı.", "Zarf tümleci"),
      ("Kardeşim bütün gün <b>uyudu</b>.", "Yüklem"), ("Bu ev çok <b>eskiymiş</b>.", "Yüklem"), ("Ali bizim sınıfın en çalışkan <b>öğrencisi</b>.", "Yüklem"),
      ("Akşam yemeğinde annem bize börek <b>yaptı</b>.", "Yüklem")]
OG_K = ["Özne", "Belirtili nesne", "Belirtisiz nesne", "Dolaylı tümleç", "Zarf tümleci", "Yüklem"]
OS = {"Özne": ["Kim?", "Ne?"], "Belirtili nesne": ["Neyi?", "Kimi?"], "Belirtisiz nesne": ["Ne? (yüklemi tamamlayan, eksiz)"], "Dolaylı tümleç": ["Nereye?", "Nerede?", "Nereden?", "Kime?", "Kimden?"],
      "Zarf tümleci": ["Ne zaman?", "Nasıl?", "Niçin?", "Ne kadar?", "Kiminle?"]}
DZ = [("Yarın sabah erkenden <u>köye</u> gideceğiz.", "Yarın sabah – zarf tümleci; erkenden – zarf tümleci; köye – dolaylı tümleç; gideceğiz – yüklem"),
      ("Annem pazardan taze sebze aldı.", "Annem – özne; pazardan – dolaylı tümleç; taze sebze – belirtisiz nesne; aldı – yüklem"),
      ("Kardeşim kitabı masaya bıraktı.", "Kardeşim – özne; kitabı – belirtili nesne; masaya – dolaylı tümleç; bıraktı – yüklem"),
      ("Dün akşam babam bize masal anlattı.", "Dün akşam – zarf tümleci; babam – özne; bize – dolaylı tümleç; masal – belirtisiz nesne; anlattı – yüklem")]
S2 = [("Ögeler bulunurken önce yüklem bulunur.", True, ""), ("Gizli özne yüklemin kişi ekinden anlaşılır.", True, ""), ("“Kitap okudum.” cümlesinde “kitap” belirtili nesnedir.", False, "belirtisiz nesnedir"),
      ("“-den” eki alan sözcük genellikle dolaylı tümleçtir.", True, ""), ("Edat tümleci 8. sınıfta zarf tümleci olarak kabul edilir.", True, ""), ("Ara sözler cümlenin ögesi sayılır.", False, "öge sayılmaz"),
      ("“Neyi?” sorusu özneyi buldurur.", False, "belirtili nesneyi buldurur"), ("“Nasıl?” sorusu zarf tümlecini buldurur.", True, ""), ("Her cümlede mutlaka belirtili nesne bulunur.", False, "temel ögeler yüklem ve öznedir"),
      ("“Okula erken geldim.” cümlesinin öznesi gizlidir.", True, ""), ("Dolaylı tümleç “Ne zaman?” sorusuna cevap verir.", False, "yer-yön sorularına cevap verir"), ("Yüklem çoğunlukla cümlenin sonundadır.", True, "")]
K2_K = L([("“Ayşe dün okula gitti.” cümlesinin yüklemi hangisidir?", "gitti", ["Ayşe", "dün", "okula"], "Yargı bildiren öge yüklemdir.")])
K2_C = L([("“Yıllar sonra köyüne dönen yaşlı adam, çocukluğunun geçtiği evi gözyaşları içinde dolaştı.” cümlesinin öznesi hangisidir?", "Yıllar sonra köyüne dönen yaşlı adam", ["yaşlı adam", "çocukluğunun geçtiği evi", "gözyaşları içinde"], "Özne, sıfat-fiil grubuyla birlikte bütün olarak alınır."),
          ("Aşağıdaki cümlelerin hangisinde dolaylı tümleç yoktur?", "Kardeşim dün akşam erkenden uyudu.", ["Kardeşim dün akşam odasında uyudu.", "Kardeşim dün akşam bize geldi.", "Kardeşim dün akşam okuldan döndü."], "Dün akşam ve erkenden zarf tümlecidir; yer-yön bildiren öge yoktur.")])
K[2] = {
 'kolay': uret(K2_K + [tur_s(OG, ["“{x}” cümlesindeki koyu kısım hangi ögedir?"], OG_K, ad='og'), grup_s(OS, "“{x}” sorusu hangi ögeyi buldurur?", ekstra=["Yüklem"]), dogru_s(S2, DS("Cümlenin ögeleri"))], 15, tavan=5),
 'zor': uret([tur_s(OG, ["“{x}” cümlesinde koyu yazılan kısım cümlenin hangi ögesidir?"], OG_K, ad='og2'), bul_s(OG, ["Aşağıdaki cümlelerin hangisinde koyu kısım {k}dir?"], {"Özne": "özne", "Belirtili nesne": "belirtili nesne", "Belirtisiz nesne": "belirtisiz nesne", "Dolaylı tümleç": "dolaylı tümleç", "Zarf tümleci": "zarf tümleci", "Yüklem": "yüklem"}, ad='ogb'),
                     kv(DZ, "“{k}” cümlesinin öge dizilişi hangisidir?", 'dz'), dogru_s(S2, YS("Cümlenin ögeleri"), yanlis=True), oncul_s(S2)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(OG, ["Aşağıdaki cümlelerin hangisinde koyu kısım {k} değildir?"], {"Özne": "özne", "Belirtili nesne": "belirtili nesne", "Belirtisiz nesne": "belirtisiz nesne", "Dolaylı tümleç": "dolaylı tümleç", "Zarf tümleci": "zarf tümleci", "Yüklem": "yüklem"}, degil=True, ad='ogd'),
                        oncul_s(S2, 4), dogru_s(S2, YS("Ögeler"), yanlis=True), grup_hangi_s(OS, "Aşağıdaki sorulardan hangisi {g} buldurmaz?", degil=True)], 15, tavan=4),
}

SU = S1 + S2 + [("“Gece ile gündüz” sözünde karşıtlık vardır.", True, ""), ("“Perde” sözcüğü tiyatroda terim anlamlıdır.", True, ""), ("Belirtisiz nesne “-i” hâl eki alır.", False, "eksizdir"),
                ("Kişileştirmede insan dışındaki varlıklara insan özelliği verilir.", True, ""), ("“Kime?” sorusu zarf tümlecini buldurur.", False, "dolaylı tümleci buldurur")]
U = {
 'kolay': uret(L([("“Güneş gülümsüyordu.” cümlesinde hangi söz sanatı vardır?", "Kişileştirme", ["Benzetme", "Karşıtlık", "Abartma"], "Güneşe insan özelliği verilmiştir.")])
               + [tur_s(AN, ["Cümle: “{x}”<br>Koyu sözcük hangi anlamdadır?"], AN_K, ad='anU'), tur_s(SS, ["Cümle: “{x}”<br>Hangi söz sanatı kullanılmıştır?"], SS_K, ad='ssU'), tur_s(OG, ["Cümle: “{x}”<br>Koyu kısım hangi ögedir?"], OG_K, ad='ogU'), tn(F1, "Tanım: “{t}”<br>Bu tanım hangi kavrama aittir?", 'f1U'), dogru_s(SU, DS("Sözcükte anlam ve ögeler"))], 20, tavan=4),
 'zor': uret(L([("“Kara bulutlar şehrin üstüne çökünce insanlar telaşla evlerine koştu.” cümlesinde aşağıdakilerden hangisi yoktur?", "Belirtili nesne", ["Kişileştirme", "Zarf tümleci", "Dolaylı tümleç"], "Bulutların çökmesi kişileştirme; telaşla zarf tümleci; evlerine dolaylı tümleç.")])
             + [bul_s(AN, ["Hangi cümlede koyu sözcük {k}da kullanılmıştır?"], {"Gerçek anlam": "gerçek anlamı", "Mecaz anlam": "mecaz anlamı", "Yan anlam": "yan anlamı", "Terim anlam": "terim anlamı"}, ad='anbU'),
                bul_s(OG, ["Hangi cümlede koyu kısım {k}dir?"], {"Özne": "özne", "Belirtili nesne": "belirtili nesne", "Belirtisiz nesne": "belirtisiz nesne", "Dolaylı tümleç": "dolaylı tümleç", "Zarf tümleci": "zarf tümleci", "Yüklem": "yüklem"}, ad='ogbU'),
                kv(F1, "“{k}” için doğru açıklama hangisidir?", 'f1kU'), oncul_s(SU), tur_s(SS, ["“{x}” cümlesindeki söz sanatı hangisidir?"], SS_K, ad='ssU2')], 20, tavan=4),
 'cokzor': uret(L([("“Atatürk, ulusumuzun gönlünde sönmeyen bir meşale gibi yaşamaya devam ediyor.” cümlesiyle ilgili hangisi söylenemez?", "Konuşturma sanatı vardır.", ["Benzetme vardır.", "Öznesi “Atatürk”tür.", "“Gönlünde” mecaz anlamlıdır."], "Kimse konuşturulmamıştır."),
                   ("“Ağır yaralı askerler, cepheden gelen haberle bir anda ayağa kalktı.” cümlesindeki ögelerin sıralanışı hangisidir?", "Özne – zarf tümleci – zarf tümleci – yüklem", ["Özne – belirtili nesne – zarf tümleci – yüklem", "Zarf tümleci – özne – dolaylı tümleç – yüklem", "Özne – belirtisiz nesne – dolaylı tümleç – yüklem"], "Ağır yaralı askerler (özne), cepheden gelen haberle (zarf tümleci), bir anda (zarf tümleci), ayağa kalktı (yüklem; ayağa kalkmak deyim).")])
                + [bul_s(SS, ["Hangi cümlede {k} sanatı yoktur?"], {k: k.lower() for k in SS_K}, degil=True, ad='ssUd'), bul_s(OG, ["Hangi cümlede koyu kısım {k} değildir?"], {"Özne": "özne", "Belirtili nesne": "belirtili nesne", "Belirtisiz nesne": "belirtisiz nesne", "Dolaylı tümleç": "dolaylı tümleç", "Zarf tümleci": "zarf tümleci", "Yüklem": "yüklem"}, degil=True, ad='ogUd'),
                   oncul_s(SU, 4), dogru_s(SU, YS("Söz sanatları ve ögeler"), yanlis=True)], 20, tavan=5),
}
