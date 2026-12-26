# 6. sınıf Türkçe · 1. ünite: Dilimizin Zenginliği
# K1 Çok anlamlılık, ikilemeler, yansımalar · K2 İsimler
K = {}

# ---------------- K1 ----------------
ANL = [("Rüzgâr <b>gözüme</b> toz kaçırdı.", "Gerçek anlam"), ("Sobanın üstündeki çay çok <b>sıcak</b>.", "Gerçek anlam"), ("Bu ipin ucu çok <b>ince</b>.", "Gerçek anlam"),
       ("Rüzgârda vazo yere düşüp <b>kırıldı</b>.", "Gerçek anlam"), ("Bal çok <b>tatlı</b> bir yiyecektir.", "Gerçek anlam"), ("Deprem bütün binaları <b>sarstı</b>.", "Gerçek anlam"),
       ("Kardeşimin <b>elini</b> sıkıca tuttum.", "Gerçek anlam"), ("Kışın göl suyu buz gibi <b>soğuk</b> olur.", "Gerçek anlam"),
       ("Masanın <b>gözünden</b> makası çıkardım.", "Yan anlam"), ("Şişenin <b>ağzını</b> sıkıca kapat.", "Yan anlam"), ("Dağın <b>eteğinde</b> küçük bir köy var.", "Yan anlam"),
       ("Kapının <b>kolu</b> yerinden çıktı.", "Yan anlam"), ("Sandalyenin bir <b>ayağı</b> sallanıyor.", "Yan anlam"), ("Sokağın <b>ağzında</b> yeni bir fırın açıldı.", "Yan anlam"),
       ("İğnenin <b>gözüne</b> ipliği zor geçirdim.", "Yan anlam"), ("Bıçağın <b>sırtı</b> kesmez.", "Yan anlam"),
       ("Bu konuyu çok <b>ince</b> düşünmüşsün.", "Mecaz anlam"), ("Arkadaşının sözleri onun kalbini <b>kırdı</b>.", "Mecaz anlam"), ("Dedem bize masalı <b>tatlı</b> bir dille anlattı.", "Mecaz anlam"),
       ("Bu acı haber hepimizi derinden <b>sarstı</b>.", "Mecaz anlam"), ("Yaptığı şaka çok <b>soğuk</b> kaçtı.", "Mecaz anlam"), ("Kardeşim verdiği sözü <b>tuttu</b>.", "Mecaz anlam"),
       ("Bize karşı çok <b>sıcak</b> davrandılar.", "Mecaz anlam"), ("Onun <b>taş</b> kalpli biri olduğunu sanmıyorum.", "Mecaz anlam"),
       ("Matematik dersinde dik <b>açıyı</b> öğrendik.", "Terim anlam"), ("Fen dersinde cisimlerin <b>kütlesini</b> ölçtük.", "Terim anlam"), ("Futbolda hakem <b>ofsayt</b> kararı verdi.", "Terim anlam")]
ANL_K = ["Gerçek anlam", "Yan anlam", "Mecaz anlam", "Terim anlam"]
IKI = {"Aynı sözcüğün tekrarıyla": ["yavaş yavaş", "güle güle", "koşa koşa", "sıra sıra", "ağır ağır", "derin derin"],
       "Eş ya da yakın anlamlı sözcüklerle": ["yorgun argın", "doğru dürüst", "eş dost", "konu komşu", "ses seda", "toz toprak", "akıllı uslu"],
       "Zıt anlamlı sözcüklerle": ["az çok", "aşağı yukarı", "er geç", "iyi kötü", "alt üst", "gece gündüz", "ileri geri", "irili ufaklı"],
       "Biri anlamsız sözcükle": ["kitap mitap", "çoluk çocuk", "eski püskü", "ufak tefek", "yırtık pırtık", "çay may"],
       "Yansıma sözcüklerle": ["şırıl şırıl", "hışır hışır", "takır takır", "çatır çatır", "mırıl mırıl", "cıvıl cıvıl", "gürül gürül"]}
YANS = {"Yansıma sözcük": ["miyav", "çıtırtı", "şırıltı", "vızıltı", "horultu", "gümbürtü", "tıkırtı", "hışırtı", "cızırtı", "gıcırtı", "fokurdamak", "çağıltı"],
        "Yansıma olmayan sözcük": ["rüzgâr", "yağmur", "kuş", "müzik", "şarkı", "konuşma", "ses", "deniz", "gök", "bahçe"]}
CUM = [("Çocuklar bahçede koşa koşa oynadı.", "ikileme"), ("Yorgun argın eve döndük.", "ikileme"), ("Er geç bu sorunu çözeceğiz.", "ikileme"), ("Misafirler birer birer geldi.", "ikileme"),
       ("Dedem eski püskü ceketini giydi.", "ikileme"), ("Sınıfta az çok herkes konuyu anladı.", "ikileme"), ("Kuşlar ağaçlarda öterken yaprakları hafifçe salladı.", "yok"),
       ("Kapı rüzgârda gıcırdadı.", "yansıma"), ("Uzaktan bir köpeğin havlaması duyuldu.", "yansıma"), ("Mutfaktan tencerenin fokurtusu geliyordu.", "yansıma"), ("Gece boyunca saatin tıkırtısını dinledim.", "yansıma"),
       ("Arı çiçeğin üstünde vızıldıyordu.", "yansıma"), ("Annem pazardan taze sebze aldı.", "yok"), ("Kitabımı masanın üstüne bıraktım.", "yok"), ("Yarın sabah erkenden yola çıkacağız.", "yok"),
       ("Öğretmenimiz bize güzel bir hikâye anlattı.", "yok")]
F1 = [("Çok anlamlılık", "Bir sözcüğün gerçek anlamının yanında yan ve mecaz anlamlar kazanması"), ("Gerçek anlam", "Bir sözcüğün akla gelen ilk ve temel anlamı"),
      ("Yan anlam", "Gerçek anlamla ilgisi koparılmadan, benzerlik yoluyla kazanılan yeni anlam"), ("Mecaz anlam", "Gerçek anlamından tamamen uzaklaşarak kazanılan anlam"),
      ("İkileme", "Anlamı güçlendirmek için sözcüklerin yan yana tekrar edilmesi"), ("Yansıma", "Doğadaki seslerin taklidiyle oluşan sözcük"), ("Terim anlam", "Bir bilim, sanat ya da meslek dalına özgü anlam")]
S1 = [("İkilemelerin arasına virgül konmaz.", True, ""), ("“Er geç” zıt anlamlı sözcüklerle kurulmuş bir ikilemedir.", True, ""), ("“Ses” bir yansıma sözcüktür.", False, "ses bir sesin taklidi değildir"),
      ("“Masanın gözü” ifadesinde “göz” gerçek anlamdadır.", False, "yan anlamdadır"), ("“Şırıl şırıl” yansıma sözcüklerle kurulmuş bir ikilemedir.", True, ""),
      ("Bir sözcük birden fazla anlam kazanabilir.", True, ""), ("“Kitap mitap” ikilemesinde sözcüklerden biri anlamsızdır.", True, ""), ("İkilemeler bitişik yazılır.", False, "ayrı yazılır"),
      ("“Soğuk şaka” ifadesinde “soğuk” mecaz anlamdadır.", True, ""), ("Yansıma sözcükler doğadaki seslerin taklidiyle oluşur.", True, ""),
      ("“Yorgun argın” zıt anlamlı sözcüklerle kurulmuştur.", False, "eş ya da yakın anlamlı sözcüklerle kurulmuştur"), ("Mecaz anlam gerçek anlamla aynıdır.", False, "gerçek anlamdan uzaklaşmıştır")]
K1_K = L([
 ("Aşağıdakilerden hangisi bir ikilemedir?", "ağır ağır", ["ağır yük", "ağırlık", "ağırlaşmak"], "Aynı sözcüğün anlamı güçlendirmek için tekrarı ikilemedir: ağır ağır."),
 ("“Derenin <b>şırıltısı</b> uzaktan duyuluyordu.” cümlesinde koyu yazılan sözcük hangi özelliktedir?", "Yansıma sözcüktür.", ["İkilemedir.", "Mecaz anlamlıdır.", "Terim anlamlıdır."], "Şırıltı, akan suyun sesinin taklidinden oluşmuştur."),
 ("Hangi ikilemenin yazımı doğrudur?", "yavaş yavaş", ["yavaş, yavaş", "yavaşyavaş", "yavaş-yavaş"], "İkilemeler ayrı yazılır, araya virgül ya da çizgi konmaz."),
])
K1_Z = L([
 ("“Kardeşim verdiği sözü tuttu.” ve “Yağmur bütün gün tuttu.” cümlelerinde “tutmak” sözcüğü için hangisi söylenebilir?", "İki cümlede farklı anlamlarda kullanılmıştır.", ["İki cümlede de gerçek anlamdadır.", "İki cümlede de aynı anlamdadır.", "Yalnızca birinci cümlede kullanılmıştır."], "Bir sözcüğün farklı anlamlar kazanması çok anlamlılıktır: sözünü yerine getirmek / yağmurun durmadan yağması."),
 ("Hangi cümlede ikileme anlamı pekiştirmek yerine “yaklaşık” anlamı katmıştır?", "Okula aşağı yukarı yarım saatte vardık.", ["Yavaş yavaş merdivenleri çıktı.", "Gece gündüz çalıştı.", "Koşa koşa eve geldi."], "“Aşağı yukarı” yaklaşık anlamındadır."),
 ("“Annesinin sözleri onu çok <b>yumuşattı</b>.” cümlesindeki koyu yazılan sözcüğün anlamı hangi cümlede vardır?", "Öğretmenin sakin sesi öfkeli çocuğu yatıştırdı.", ["Tereyağı sıcakta yumuşadı.", "Hamur yoğruldukça yumuşadı.", "Yağmurdan sonra toprak yumuşadı."], "Cümlede “yumuşatmak” mecaz anlamda “sakinleştirmek, yatıştırmak” anlamındadır."),
])
K1_C = L([
 ("I. Gözleri yaşlarla doldu.<br>II. Çantanın gözüne kalemlerimi koydum.<br>III. Bu konuda onun gözü keskindir.<br>Numaralı cümlelerde “göz” sözcüğü sırasıyla hangi anlamlarda kullanılmıştır?", "Gerçek – yan – mecaz", ["Yan – gerçek – mecaz", "Mecaz – yan – gerçek", "Gerçek – mecaz – yan"], "I: görme organı (gerçek), II: bölme (yan), III: anlayış, sezgi (mecaz)."),
 ("“Sabahtan beri <u>tıkır tıkır</u> çalışan saat, birden durdu; odada <u>derin bir</u> sessizlik oldu.” cümlesindeki altı çizili sözlerle ilgili hangisi doğrudur?", "Birincisi yansıma sözcüklerle kurulmuş ikilemedir, ikincisi ikileme değildir.", ["İkisi de ikilemedir.", "İkisi de yansımadır.", "Birincisi zıt anlamlı ikilemedir."], "“Tıkır tıkır” yansıma ikilemedir; “derin bir” sıfat + belgisiz sözcüktür."),
 ("Aşağıdaki ikilemelerin hangisi diğerlerinden farklı bir yolla oluşmuştur?", "irili ufaklı", ["yorgun argın", "eş dost", "doğru dürüst"], "“İrili ufaklı” zıt anlamlı sözcüklerle, diğerleri eş/yakın anlamlı sözcüklerle kurulmuştur."),
 ("“Uygulamanın bu sürümü çok <b>ağır</b> çalışıyor.” cümlesinde “ağır” sözcüğünün kazandığı anlam hangisidir?", "Yavaş", ["Kilosu fazla olan", "Ciddi ve önemli", "Sindirimi zor"], "Burada “ağır” yavaş anlamında, mecaz olarak kullanılmıştır."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(ANL, ["“{x}” cümlesinde koyu yazılan sözcük hangi anlamda kullanılmıştır?"], ANL_K), grup_s(IKI, ["“{x}” ikilemesi hangi yolla oluşmuştur?"]),
                       grup_hangi_s(YANS, ["Aşağıdakilerden hangisi {g} olarak gösterilebilir?"]), tanim_s(F1, bol=(0, 4)), dogru_s(S1, DS("İkileme ve yansıma"))], 15, tavan=3),
 'zor': uret(K1_Z + [tur_s(ANL, ["“{x}” cümlesinde koyu yazılan sözcüğün anlam türü hangisidir?"], ANL_K, ad='tur2'), bul_s(CUM, ["Aşağıdaki cümlelerin hangisinde {k} vardır?"], {"ikileme": "ikileme", "yansıma": "yansıma sözcük", "yok": "ikileme de yansıma da yok"}, cevap=["ikileme", "yansıma"]),
                     grup_s(IKI, ["“{x}” ikilemesinin oluşum biçimi hangisidir?"]), kavram_s(F1, bol=(4, None)), dogru_s(S1, YS("Çok anlamlılık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(CUM, ["Aşağıdaki cümlelerin hangisinde {k} yoktur?"], {"ikileme": "ikileme", "yansıma": "yansıma sözcük", "yok": "ikileme de yansıma da yok"}, degil=True, ad='buld', cevap=["ikileme", "yansıma"]),
                        grup_hangi_s(YANS, ["Aşağıdakilerden hangisi {g} olarak gösterilemez?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 İsimler ----------------
OZC = [("Akşam <b>Pamuk</b> yine kapının önünde uyuyordu. (Pamuk: kedinin adı)", "Özel isim"), ("Yazın <b>Kızılırmak</b> kıyısında piknik yaptık.", "Özel isim"),
       ("<b>Türkçe</b> dünyanın en zengin dillerinden biridir.", "Özel isim"), ("Hafta sonu <b>Erciyes</b>'e kayak yapmaya gittik.", "Özel isim"), ("<b>Yunus Emre</b>'nin şiirlerini çok severim.", "Özel isim"),
       ("Teyzem <b>Trabzon</b>'da yaşıyor.", "Özel isim"), ("Bu yaz <b>Van Gölü</b>'nü gördük.", "Özel isim"),
       ("Bahçedeki <b>kedi</b> güneşte uyuyordu.", "Cins isim"), ("Bu <b>ırmak</b> denize dökülür.", "Cins isim"), ("Okulda yabancı bir <b>dil</b> öğreniyoruz.", "Cins isim"),
       ("Kışın <b>dağa</b> tırmanmak zordur.", "Cins isim"), ("Bu kitabı genç bir <b>şair</b> yazmış.", "Cins isim"), ("Gezimizde birçok <b>şehir</b> gördük.", "Cins isim")]
SOM = [("Odaya güzel bir <b>koku</b> yayıldı.", "Somut isim"), ("Uzaktan gelen <b>ses</b> giderek yaklaştı.", "Somut isim"), ("Bacadan kara bir <b>duman</b> yükseliyordu.", "Somut isim"),
       ("Sabah serin bir <b>rüzgâr</b> esiyordu.", "Somut isim"), ("Pencereden içeri <b>ışık</b> süzülüyordu.", "Somut isim"), ("Bardaktaki <b>su</b> çok soğuktu.", "Somut isim"),
       ("İçimi bir <b>korku</b> sardı.", "Soyut isim"), ("Ailemize olan <b>sevgimiz</b> sonsuzdur.", "Soyut isim"), ("Hiçbir zaman <b>umudunu</b> kaybetme.", "Soyut isim"),
       ("Yangından çocuğu kurtaran itfaiyecinin <b>cesareti</b> takdir edildi.", "Soyut isim"), ("Bu <b>düşünce</b> bana çok mantıklı geldi.", "Soyut isim"), ("Köyüne duyduğu <b>özlem</b> her geçen gün arttı.", "Soyut isim"),
       ("Gözlerinde büyük bir <b>mutluluk</b> vardı.", "Soyut isim")]
SAY = [("<b>Koro</b> konserde harika şarkılar söyledi.", "Topluluk ismi"), ("<b>Ordu</b> sabah erkenden yola çıktı.", "Topluluk ismi"), ("Çoban <b>sürüyü</b> yaylaya götürdü.", "Topluluk ismi"),
       ("<b>Takım</b> maçı büyük bir farkla kazandı.", "Topluluk ismi"), ("<b>Orman</b> yangını hızla büyüdü.", "Topluluk ismi"), ("<b>Meclis</b> yeni bir yasa kabul etti.", "Topluluk ismi"),
       ("<b>Öğrenciler</b> bahçeye çıktı.", "Çoğul isim"), ("Rüzgâr bütün <b>yaprakları</b> savurdu.", "Çoğul isim"), ("<b>Kuşlar</b> güneye göç ediyor.", "Çoğul isim"), ("Yeni <b>kitaplar</b> kütüphaneye geldi.", "Çoğul isim"),
       ("<b>Öğrenci</b> soruyu doğru cevapladı.", "Tekil isim"), ("Bahçedeki <b>ağaç</b> çok yaşlıydı.", "Tekil isim"), ("Masada bir <b>kalem</b> duruyordu.", "Tekil isim")]
SOMG = {"Somut isim": ["su", "rüzgâr", "ses", "koku", "hava", "duman", "ışık", "taş", "bulut", "toprak"], "Soyut isim": ["sevgi", "umut", "cesaret", "düşünce", "mutluluk", "korku", "özlem", "akıl", "hayal", "barış"]}
TOPG = {"Topluluk ismi": ["ordu", "sürü", "orman", "takım", "millet", "halk", "koro", "kurul", "aile", "meclis"], "Topluluk ismi olmayan": ["asker", "koyun", "ağaç", "oyuncu", "insan", "şarkıcı", "öğretmen", "kitap"]}
F2 = [("Özel isim", "Tek olan varlıklara verilen, büyük harfle başlayan ad"), ("Cins isim", "Aynı türden varlıkların ortak adı"), ("Somut isim", "Beş duyudan en az biriyle algılanabilen varlığın adı"),
      ("Soyut isim", "Beş duyuyla algılanamayan, zihinde var olan kavramın adı"), ("Topluluk ismi", "Tekil hâlde birden çok varlığı bildiren ad"), ("Çoğul isim", "Çokluk eki (-ler, -lar) almış ad")]
S2 = [("“Ses” sözcüğü somut bir isimdir.", True, ""), ("Cins isimler büyük harfle başlar.", False, "özel isimler büyük harfle başlar"), ("“Kızılırmak” bir özel isimdir.", True, ""),
      ("Dil, din ve millet adları özel isimdir.", True, ""), ("“Ordu” sözcüğü çoğul eki almadan topluluk bildirir.", True, ""), ("“Sevgi” beş duyuyla algılanabildiği için somuttur.", False, "soyuttur"),
      ("“Koku” burunla algılandığı için somut bir isimdir.", True, ""), ("Topluluk isimleri mutlaka -ler eki alır.", False, "çokluk eki almadan topluluk bildirir"), ("“Umut” soyut bir isimdir.", True, ""),
      ("“Kitaplar” bir topluluk ismidir.", False, "çoğul isimdir"), ("Hayvanlara verilen özel adlar büyük harfle başlar.", True, ""), ("“Rüzgâr” görülemediği için soyut bir isimdir.", False, "tenimizle hissedilir; somuttur")]
K2_K = L([
 ("Aşağıdakilerden hangisi özel isimdir?", "Ankara", ["şehir", "başkent", "yol"], "Ankara tek bir şehrin adıdır; özel isimdir."),
 ("Aşağıdakilerden hangisi soyut bir isimdir?", "hayal", ["bulut", "duman", "taş"], "Hayal duyularla algılanamaz."),
 ("“kitap” sözcüğünün çoğul biçimi hangisidir?", "kitaplar", ["kitapçı", "kitaplık", "kitapsız"], "Çokluk eki -ler/-lar getirilir."),
])
K2_Z = L([
 ("Hangi cümlede cins isim özel isim gibi kullanılarak büyük harfle yazılmıştır?", "Köpeğimizin adı Karabaş'tır.", ["Bahçede kara bir köpek gördüm.", "Köpekler sadık hayvanlardır.", "Komşunun köpeği havladı."], "“Karabaş” bir köpeğin adı olduğu için özel isimdir."),
 ("Aşağıdaki sözcüklerden hangisi hem somut hem topluluk ismidir?", "sürü", ["sevgi", "kitaplar", "umut"], "Sürü gözle görülebilir ve tekil hâlde birden çok hayvanı bildirir."),
 ("“Halk, bayram coşkusuyla meydanı doldurdu.” cümlesindeki “halk” sözcüğü için hangisi doğrudur?", "Topluluk ismidir.", ["Soyut isimdir.", "Özel isimdir.", "Çoğul isimdir."], "Halk tekil hâlde birçok insanı bildirir."),
])
K2_C = L([
 ("“Ormandaki ağaçların arasından gelen kuş sesleri içimize huzur verdi.” cümlesinde aşağıdaki isim türlerinden hangisi yoktur?", "Özel isim", ["Soyut isim", "Topluluk ismi", "Çoğul isim"], "Huzur soyut, orman topluluk, ağaçlar/sesleri çoğuldur; özel isim yoktur."),
 ("“Ali, Ankara'dan aldığı kitapları kardeşine hediye etti.” cümlesindeki isimlerle ilgili hangisi yanlıştır?", "“kitapları” bir topluluk ismidir.", ["“Ali” özel isimdir.", "“Ankara” özel isimdir.", "“kardeşine” tekil bir cins isimdir."], "“Kitaplar” çoğul eki almıştır; topluluk ismi değil çoğul isimdir."),
 ("I. ses<br>II. özlem<br>III. ışık<br>IV. cesaret<br>Bu sözcüklerden hangileri somut isimdir?", "I ve III", ["II ve IV", "I ve II", "III ve IV"], "Ses kulakla, ışık gözle algılanır; özlem ve cesaret soyuttur."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(OZC, ["“{x}” cümlesindeki koyu yazılan isim hangi türdendir?"], ["Özel isim", "Cins isim", "Soyut isim", "Topluluk ismi"]), grup_hangi_s(SOMG, ["Aşağıdakilerden hangisi {g} olarak gösterilebilir?"]),
                       tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("İsimler"))], 15, tavan=3),
 'zor': uret(K2_Z + [tur_s(SOM, ["“{x}” cümlesindeki koyu yazılan isim varlıkların algılanışına göre hangi türdendir?"], ["Somut isim", "Soyut isim", "Özel isim", "Topluluk ismi"]),
                     tur_s(SAY, ["“{x}” cümlesindeki koyu yazılan isim sayı bakımından hangi türdendir?"], ["Tekil isim", "Çoğul isim", "Topluluk ismi", "Soyut isim"]), kavram_s(F2, bol=(2, None)), dogru_s(S2, YS("İsimler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [grup_hangi_s(TOPG, ["Aşağıdakilerden hangisi {g} olarak gösterilemez?"], degil=True), bul_s(SOM, ["Hangi cümlede koyu yazılan sözcük {k}dir?"], {"Somut isim": "somut bir isim", "Soyut isim": "soyut bir isim"}),
                        oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Aşağıdakilerden hangisi yansıma sözcüklerle kurulmuş bir ikilemedir?", "cıvıl cıvıl", ["yavaş yavaş", "az çok", "eski püskü"], "Cıvıl, kuş sesinin taklididir."),
   ("Aşağıdakilerden hangisi topluluk ismidir?", "aile", ["kardeş", "anne", "çocuklar"], "Aile tekil hâlde birden çok kişiyi bildirir."),
   ("Hangisi bir cins isimdir?", "ırmak", ["Kızılırmak", "Fırat", "Dicle"], "Irmak aynı türden varlıkların ortak adıdır."),
   ("“Kapı gıcırdadı.” cümlesinde yansıma sözcük hangisidir?", "gıcırdadı", ["kapı", "kapı gıcır", "hiçbiri"], "Gıcırdamak bir sesin taklididir."),
   ("“Vızıltı, horultu, şırıltı” sözcüklerinin ortak özelliği nedir?", "Yansıma sözcük olmaları", ["İkileme olmaları", "Soyut isim olmaları", "Özel isim olmaları"], "Hepsi bir sesin taklidinden oluşur."),
   ("Hangi sözcük beş duyuyla algılanabilir?", "toprak", ["umut", "barış", "akıl"], "Toprak görülür ve dokunulur; somuttur."),
   ("“Konu komşu” ikilemesindeki sözcükler arasında nasıl bir anlam ilişkisi vardır?", "Yakın anlamlıdırlar.", ["Zıt anlamlıdırlar.", "Biri anlamsızdır.", "Yansımadırlar."], "Konu ve komşu yakın anlamlıdır."),
   ("Özel isimlerin yazımında hangi kurala uyulur?", "Büyük harfle başlanır.", ["Küçük harfle yazılır.", "Tamamı büyük harfle yazılır.", "Kesme işareti hiç kullanılmaz."], "Özel isimler büyük harfle başlar."),
   ("Hangi cümlede ikileme vardır?", "Misafirler teker teker içeri girdi.", ["Misafirler içeri girdi.", "Bir misafir geldi.", "Misafirler çay içti."], "Teker teker bir ikilemedir."),
   ("“Kitap mitap” ikilemesinde hangi sözcük anlamsızdır?", "mitap", ["kitap", "ikisi de", "hiçbiri"], "Mitap tek başına anlamsızdır."),
   ("Hangisi soyut isim değildir?", "bulut", ["sevgi", "özlem", "barış"], "Bulut gözle görülebilir; somuttur."),
   ("Bir sözcüğün akla gelen ilk anlamına ne denir?", "Gerçek anlam", ["Mecaz anlam", "Yan anlam", "Terim anlam"], "Akla gelen ilk anlam gerçek anlamdır."),
 ]) + [tur_s(ANL, ["Koyu yazılan sözcük “{x}” cümlesinde hangi anlamı taşır?"], ANL_K, ad='turU'), grup_s(IKI, ["“{x}” hangi tür ikilemedir?"]), tur_s(OZC, ["“{x}” cümlesinde koyu yazılan sözcük ne tür bir isimdir?"], ["Özel isim", "Cins isim", "Soyut isim", "Topluluk ismi"], ad='turU'), dogru_s(SU, DS("Sözcükler"))], 20, tavan=3),
 'zor': uret(L([
   ("“Bu yaz <u>tatlı tatlı</u> güneşlenen insanlar, sahili <u>cıvıl cıvıl</u> yapmıştı.” cümlesindeki altı çizili ikilemelerle ilgili hangisi doğrudur?", "Birincisi aynı sözcüğün tekrarıyla, ikincisi yansıma sözcüklerle kurulmuştur.", ["İkisi de yansıma ikilemedir.", "İkisi de zıt anlamlıdır.", "Birincisinde bir sözcük anlamsızdır."], "Tatlı tatlı: aynı sözcük; cıvıl cıvıl: yansıma."),
   ("Hangi cümlede “ağız” sözcüğü yan anlamda kullanılmıştır?", "Torbanın ağzını iple bağladı.", ["Bebek ağzını açtı.", "Onun ağzı çok sıkıdır.", "Karadeniz ağzıyla konuşuyordu."], "Torbanın ağzı: açık kısmı; benzerlik yoluyla yan anlam."),
   ("Aşağıdaki sözcüklerden hangisi hem özel isim hem de bir topluluğu bildirir?", "Türk milleti", ["Ankara", "Kızılırmak", "Ali"], "Türk milleti belli bir toplumun adıdır ve topluluk bildirir."),
   ("“Rüzgâr <b>uğulduyor</b>, yağmur <b>pıtır pıtır</b> yağıyordu.” cümlesindeki koyu sözlerle ilgili hangisi doğrudur?", "İkisinde de doğadaki seslerin taklidi vardır.", ["İkisi de ikilemedir.", "İkisi de mecaz anlamlıdır.", "Biri soyut isimdir."], "Uğuldamak ve pıtır pıtır yansımadır; yalnız ikincisi ikilemedir."),
   ("“Sınıftaki herkes sınavın sonucunu <b>merakla</b> bekliyordu.” cümlesindeki koyu yazılan sözcüğün kökü olan “merak” nasıl bir isimdir?", "Soyut", ["Somut", "Özel", "Topluluk"], "Merak duyularla algılanamaz."),
   ("Hangi cümlede “soğuk” sözcüğü gerçek anlamda kullanılmıştır?", "Buzdolabındaki ayran çok soğuktu.", ["Bize soğuk davrandı.", "Soğuk bir şaka yaptı.", "Aralarındaki soğukluk geçmedi."], "Sıcaklığı düşük anlamı gerçek anlamdır."),
   ("“Kurul” sözcüğü ile “kurullar” sözcüğü arasındaki fark nedir?", "Birincisi topluluk ismi, ikincisi topluluk isminin çoğuludur.", ["İkisi de tekil cins isimdir.", "Birincisi soyut, ikincisi somuttur.", "İkisi de özel isimdir."], "Topluluk isimleri de çoğul eki alabilir."),
   ("Hangi sözcük çifti zıt anlamlı bir ikileme oluşturur?", "uzun kısa", ["uzun boylu", "yorgun argın", "eski püskü"], "Uzun ve kısa zıt anlamlıdır."),
 ]) + [tur_s(SOM, ["“{x}” cümlesinde koyu yazılan isim somut mu soyut mu?"], ["Somut isim", "Soyut isim", "Özel isim", "Topluluk ismi"], ad='turU'), tur_s(SAY, ["“{x}” cümlesindeki koyu yazılan ismin sayıca türü nedir?"], ["Tekil isim", "Çoğul isim", "Topluluk ismi", "Soyut isim"], ad='turU'),
       bul_s(CUM, ["Hangi cümlede {k} kullanılmıştır?"], {"ikileme": "ikileme", "yansıma": "yansıma sözcük", "yok": "ikileme de yansıma da yok"}, ad='bulU', cevap=["ikileme", "yansıma"]), grup_s(IKI, ["“{x}” ikilemesi nasıl oluşmuştur?"]), dogru_s(SU, YS("Sözcük türleri ve anlam"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("“Sabahtan beri <u>gürül gürül</u> akan dere, köyün <u>çoluk çocuğunu</u> kıyıya toplamıştı; herkesin yüzünde bir <u>sevinç</u> vardı.” cümlesinde altı çizili sözlerle ilgili hangisi yanlıştır?", "“Sevinç” somut bir isimdir.", ["“Gürül gürül” yansıma ikilemedir.", "“Çoluk çocuk” ikilemesinde bir sözcük anlamsızdır.", "“Çoluk çocuk” bir topluluğu anlatır."], "Sevinç duyularla algılanamaz; soyuttur."),
   ("I. Bu soru çok zor; beynimi yaktı.<br>II. Ocaktaki tava elimi yaktı.<br>III. Çiftçi tarladaki otları yaktı.<br>Hangilerinde “yakmak” sözcüğü gerçek anlamdadır?", "II ve III", ["Yalnız I", "I ve II", "I ve III"], "I'de mecaz (çok yormak), II ve III'te gerçek anlam."),
   ("“Okulun bahçesinde öğrenciler, öğretmenleriyle birlikte <u>ağaç</u> dikti; dikilen fidanlar kısa sürede küçük bir <u>koruya</u> dönüştü.” Altı çizili sözcükler için hangisi doğrudur?", "Birincisi tekil, ikincisi topluluk ismidir.", ["İkisi de topluluk ismidir.", "İkisi de soyut isimdir.", "Birincisi özel, ikincisi cins isimdir."], "Koru ağaçlardan oluşan topluluktur."),
   ("Bir öğrenci ikileme türlerine şu örnekleri yazmıştır: “ileri geri, eğri büğrü, takır takır, sıra sıra”. Bu örneklerde hangi tür ikilemeye yer verilmemiştir?", "Biri anlamsız sözcükle kurulan", ["Zıt anlamlı sözcüklerle kurulan", "Yansıma sözcüklerle kurulan", "Aynı sözcüğün tekrarıyla kurulan"], "İleri geri (zıt), eğri büğrü (eş), takır takır (yansıma), sıra sıra (tekrar); biri anlamsız tür yok."),
   ("“Dilimiz, yüzyıllardır yeni sözcüklerle zenginleşen canlı bir varlıktır.” cümlesinde hangi isim türü kullanılmamıştır?", "Özel isim", ["Çoğul isim", "Somut isim", "Soyut isim"], "Sözcükler (çoğul), varlık (somut), zenginlik/yüzyıl kavramları; özel isim yok."),
   ("“Dedem bana hep <b>ağır</b> konuşmamı, <b>ağır</b> şakalardan kaçınmamı ve <b>ağır</b> yükleri tek başıma kaldırmamamı öğütlerdi.” cümlesinde “ağır” sözcüğü kaç farklı anlamda kullanılmıştır?", "3", ["1", "2", "4"], "Yavaş/ölçülü, incitici, kilosu fazla: üç farklı anlam."),
 ]) + [bul_s(SOM, ["Hangi cümlede koyu yazılan sözcük {k} değildir?"], {"Somut isim": "somut bir isim", "Soyut isim": "soyut bir isim"}, degil=True, ad='bulUd'),
       bul_s(CUM, ["Hangi cümlede {k} bulunmaz?"], {"ikileme": "ikileme", "yansıma": "yansıma sözcük", "yok": "ikileme de yansıma da yok"}, degil=True, ad='bulUd', cevap=["ikileme", "yansıma"]),
       grup_hangi_s(IKI, ["Aşağıdakilerden hangisi “{g}” kurulmuş bir ikileme değildir?"], degil=True), oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
