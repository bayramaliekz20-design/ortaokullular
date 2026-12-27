# 7. sınıf Türkçe · 2. ünite: Bir Hilal Uğruna
# K1 Dilek (tasarlama) kipleri · K2 İkna edici metin ve medya içerikleri
K = {}

# ---------------- K1 Dilek kipleri ----------------
DK = [("Hafta sonu hep birlikte pikniğe <b>gidelim</b>.", "İstek kipi"), ("Bu akşam biraz kitap <b>okuyayım</b>.", "İstek kipi"), ("Vatanımız için çok <b>çalışalım</b>.", "İstek kipi"),
      ("Gel, birlikte ödev <b>yapalım</b>.", "İstek kipi"), ("Bugün erken <b>yatayım</b>, yarın sınav var.", "İstek kipi"),
      ("Keşke dedem de bizimle <b>gelse</b>.", "Şart kipi"), ("Erken <b>kalksan</b> otobüsü kaçırmazsın.", "Şart kipi"), ("Biraz daha <b>çalışsak</b> başaracağız.", "Şart kipi"),
      ("Hava güzel <b>olsa</b> denize gideriz.", "Şart kipi"), ("Keşke bu yaz köye <b>gitsek</b>.", "Şart kipi"),
      ("Her gün düzenli kitap <b>okumalıyız</b>.", "Gereklilik kipi"), ("Sağlığımız için spor <b>yapmalıyız</b>.", "Gereklilik kipi"), ("Büyüklerimize saygı <b>göstermeliyiz</b>.", "Gereklilik kipi"),
      ("Trafik kurallarına <b>uymalısın</b>.", "Gereklilik kipi"), ("Suyu israf <b>etmemeliyiz</b>.", "Gereklilik kipi"),
      ("Kapıyı yavaşça <b>kapat</b>!", "Emir kipi"), ("Odanı hemen <b>topla</b>!", "Emir kipi"), ("Çocuklar sessizce <b>otursun</b>.", "Emir kipi"),
      ("Lütfen ödevlerinizi yarın <b>getirin</b>.", "Emir kipi"), ("Herkes sırasına <b>geçsin</b>.", "Emir kipi")]
DK_K = ["İstek kipi", "Şart kipi", "Gereklilik kipi", "Emir kipi"]
DKE = {"İstek kipi eki": ["-a (yaza)", "-e (gele)", "-ayım (bakayım)", "-elim (gidelim)"], "Şart kipi eki": ["-sa (yazsa)", "-se (gelse)", "-san (baksan)", "-sek (gitsek)"],
       "Gereklilik kipi eki": ["-malı (yazmalı)", "-meli (gelmeli)", "-malısın (bakmalısın)", "-meliyiz (gitmeliyiz)"], "Emir kipi eki": ["-sın (yazsın)", "-sin (gelsin)", "-ın (bakın)", "-sınlar (yazsınlar)"]}
HD = {"Haber kipi": ["geldi", "gelmiş", "geliyor", "gelecek", "gelir", "okudu", "okuyor", "yazacak"], "Dilek kipi": ["gele", "gelse", "gelmeli", "gelsin", "okusa", "okumalı", "yazalım", "yazsınlar"]}
EM = [("yaz", "2. tekil kişi (sen)"), ("yazsın", "3. tekil kişi (o)"), ("yazın", "2. çoğul kişi (siz)"), ("yazsınlar", "3. çoğul kişi (onlar)"),
      ("gel", "2. tekil kişi (sen)"), ("gelsin", "3. tekil kişi (o)"), ("geliniz", "2. çoğul kişi (siz)"), ("gelsinler", "3. çoğul kişi (onlar)"), ("oku", "2. tekil kişi (sen)"), ("okusunlar", "3. çoğul kişi (onlar)")]
EM_K = ["2. tekil kişi (sen)", "3. tekil kişi (o)", "2. çoğul kişi (siz)", "3. çoğul kişi (onlar)", "1. tekil kişi (ben)"]
F1 = [("Dilek kipi", "Zaman bildirmeyen; istek, şart, gereklilik ve emir anlamı katan kip"), ("İstek kipi", "Bir işin yapılmasının istendiğini bildiren kip (-a/-e)"),
      ("Şart kipi", "Bir işin gerçekleşmesini bir koşula bağlayan ya da dilek bildiren kip (-sa/-se)"), ("Gereklilik kipi", "Bir işin yapılmasının gerekli olduğunu bildiren kip (-malı/-meli)"),
      ("Emir kipi", "Bir işin yapılmasını buyuran kip"), ("Olumsuzluk eki", "Fiile olumsuz anlam katan -ma/-me eki")]
S1 = [("Dilek kipleri zaman bildirmez.", True, ""), ("Emir kipinin 1. tekil kişisi yoktur.", True, ""), ("Emir kipinin 2. tekil kişisinde ek yoktur.", True, ""),
      ("“Okumalı” sözcüğünde olumsuzluk eki vardır.", False, "-malı gereklilik ekidir"), ("“Gelse” sözcüğü şart kipiyle çekimlenmiştir.", True, ""), ("“Gidelim” sözcüğü emir kipiyle çekimlenmiştir.", False, "istek kipiyle çekimlenmiştir"),
      ("Gereklilik kipinin eki -malı/-meli'dir.", True, ""), ("“Keşke” sözcüğü genellikle şart kipiyle birlikte dilek bildirir.", True, ""), ("Dilek kipleri geçmiş zaman bildirir.", False, "zaman bildirmez"),
      ("“Yazsınlar” 3. çoğul kişiye emirdir.", True, ""), ("İstek kipinin eki -sa/-se'dir.", False, "-a/-e'dir; -sa/-se şart kipinin ekidir"), ("“Okuma” sözcüğünde gereklilik eki vardır.", False, "-ma olumsuzluk ekidir")]
K1_K = L([
 ("Hangi sözcük gereklilik kipiyle çekimlenmiştir?", "çalışmalı", ["çalıştı", "çalışsa", "çalışıyor"], "-malı gereklilik ekidir."),
 ("Emir kipinin hangi kişisi yoktur?", "1. tekil kişi (ben)", ["2. tekil kişi (sen)", "3. tekil kişi (o)", "3. çoğul kişi (onlar)"], "Kişi kendine emir veremez."),
 ("“Keşke tatil uzun olsa.” cümlesinde yüklem hangi kiple çekimlenmiştir?", "Şart kipi", ["İstek kipi", "Gereklilik kipi", "Emir kipi"], "-sa şart kipi; burada dilek anlamındadır."),
])
K1_Z = L([
 ("“Okumalısın” ile “okumasın” sözcükleri arasındaki fark hangisidir?", "Birincisi gereklilik, ikincisi olumsuz emir bildirir.", ["İkisi de gereklilik bildirir.", "İkisi de olumsuzdur.", "Birincisi şart, ikincisi istek bildirir."], "-malı gereklilik; -ma olumsuzluk + -sın emir."),
 ("Hangi cümlede şart kipi bir koşul bildirmektedir?", "Erken çıksan otobüse yetişirsin.", ["Keşke erken çıksam.", "Erken çıkmalıyız.", "Erken çıkalım."], "“Çıksan” koşul bildirir; “keşke” ile dilek bildirir."),
 ("Aşağıdakilerden hangisi istek kipinin 1. çoğul kişisidir?", "okuyalım", ["okusak", "okumalıyız", "okuyunuz"], "-a + -lım: istek kipi 1. çoğul kişi."),
])
K1_C = L([
 ("I. Hadi parka gidelim.<br>II. Keşke kar yağsa.<br>III. Derslerine düzenli çalışmalısın.<br>IV. Kitaplarını çantana koy.<br>Numaralı cümlelerin yüklemleri sırasıyla hangi kiplerle çekimlenmiştir?", "İstek – şart – gereklilik – emir", ["Emir – şart – gereklilik – istek", "İstek – gereklilik – şart – emir", "Şart – istek – emir – gereklilik"], "-e, -sa, -meli, eksiz emir."),
 ("“Sınav yaklaşıyor; artık daha çok ……… .” cümlesinde boş bırakılan yere aşağıdakilerden hangisi getirilirse cümleye “zorunluluk” anlamı katılır?", "çalışmalıyım", ["çalışayım", "çalışsam", "çalıştım"], "Gereklilik kipi zorunluluk bildirir."),
 ("Emir kipinin çekimiyle ilgili aşağıdakilerden hangisi yanlıştır?", "“Gelin” sözcüğü 1. çoğul kişiye emirdir.", ["“Gel” sözcüğünde kişi eki yoktur.", "“Gelsin” 3. tekil kişiye emirdir.", "“Gelsinler” 3. çoğul kişiye emirdir."], "“Gelin” 2. çoğul kişiye emirdir; 1. çoğul kişi istek kipiyle karşılanır (gelelim)."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(DK, ["“{x}” cümlesindeki koyu yüklem hangi kiple çekimlenmiştir?"], DK_K), grup_s(DKE, "“{x}” hangi kipin ekidir?"), tanim_s(F1, bol=(1, 5)), dogru_s(S1, DS("Dilek kipleri"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(DK, ["“{x}” cümlesinde koyu yazılan fiilin kipi hangisidir?"], DK_K, ad='tur2'), bul_s(DK, ["Hangi cümlenin yüklemi {k} ile çekimlenmiştir?"]),
                     grup_hangi_s(HD, "Aşağıdakilerden hangisi {g} ile çekimlenmiştir?"), tur_s(EM, ["Emir kipiyle çekimlenmiş “{x}” fiili hangi kişiye seslenir?"], EM_K, ad='em'), dogru_s(S1, YS("Dilek kipleri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(DK, ["Aşağıdaki cümlelerin hangisinin yüklemi {k} ile çekimlenmemiştir?"], degil=True, ad='buld'), grup_hangi_s(HD, "Aşağıdakilerden hangisi {g} ile çekimlenmemiştir?", degil=True),
                        oncul_s(S1), oncul_s(S1, 4), kavram_s(F1)], 15, tavan=3),
}

# ---------------- K2 İkna edici metin ve medya ----------------
IT = [("“Türkiye İstatistik Kurumu verilerine göre kitap okuma oranı son beş yılda yüzde on arttı.”", "Kanıt sunma"), ("“Araştırmalar, düzenli spor yapanların daha az hastalandığını gösteriyor.”", "Kanıt sunma"),
      ("“Belgelere göre o gün binlerce kadın cepheye mühimmat taşıdı.”", "Kanıt sunma"), ("“Ölçümlere göre şehrimizdeki hava kirliliği kışın iki katına çıkıyor.”", "Kanıt sunma"),
      ("“Atatürk'ün dediği gibi: ‘Hayatta en hakiki mürşit ilimdir.’”", "Tanık gösterme"), ("“Ünlü doktor Prof. Ayşe Kaya da her gün yarım saat yürümeyi öneriyor.”", "Tanık gösterme"),
      ("“Mevlâna'nın ‘Ya olduğun gibi görün ya göründüğün gibi ol.’ sözü bu konuda yol gösterir.”", "Tanık gösterme"), ("“Olimpiyat şampiyonu sporcumuz da başarısını düzenli antrenmana bağlıyor.”", "Tanık gösterme"),
      ("“Bir an kendinizi soğukta aç kalan bir sokak hayvanının yerine koyun.”", "Duygulara seslenme"), ("“Annenizin gözlerindeki gururu düşünün; bu başarı onun da başarısı.”", "Duygulara seslenme"),
      ("“Şehitlerimizin emanet ettiği bu vatanı korumak hepimizin boynunun borcudur.”", "Duygulara seslenme"), ("“Yardımınızı bekleyen o küçük çocuğun umutlu bakışını hayal edin.”", "Duygulara seslenme"),
      ("“Örneğin komşumuz Ahmet Bey, her gün bisikletle işe giderek yılda binlerce lira tasarruf ediyor.”", "Örnekleme"), ("“Mesela okulumuzdaki geri dönüşüm kutuları sayesinde bir yılda iki ton kâğıt toplandı.”", "Örnekleme"),
      ("“Japonya'da öğrenciler okullarını kendileri temizliyor; bu da sorumluluk bilincini artırıyor.”", "Örnekleme"),
      ("“Otomobil yüz kilometrede yedi litre yakıt harcarken bisiklet hiç yakıt harcamaz.”", "Karşılaştırma"), ("“Plastik şişe doğada dört yüz yılda, cam şişe ise geri dönüştürülerek hemen yeniden kullanılır.”", "Karşılaştırma"),
      ("“Ekran başında geçen bir saat gözlerinizi yorarken kitapla geçen bir saat hayal gücünüzü geliştirir.”", "Karşılaştırma")]
IT_K = ["Kanıt sunma", "Tanık gösterme", "Duygulara seslenme", "Örnekleme", "Karşılaştırma"]
MD = {"güvenilir medya içeriğinin özelliği": ["Kaynağını açıkça belirtmesi", "Bilginin başka kaynaklarla doğrulanabilmesi", "Başlığın içerikle uyumlu olması", "Yazarının ve tarihinin belli olması", "Olay ile yorumu birbirinden ayırması"],
      "şüpheyle yaklaşılması gereken içeriğin özelliği": ["Abartılı ve merak uyandıran başlık", "Kaynak göstermemesi", "“Hemen paylaşın!” çağrısı yapması", "Tarihi belli olmayan eski bir görselin kullanılması", "Yalnızca duygulara seslenip kanıt sunmaması"]}
F2 = [("İkna edici metin", "Okuru bir düşünceyi benimsemeye ya da bir davranışı yapmaya yönelten metin"), ("Kanıt sunma", "Belge, sayısal veri ya da araştırma sonucuyla düşünceyi destekleme"),
      ("Tanık gösterme", "Konusunda güvenilir bir kişinin sözünü aktararak düşünceyi destekleme"), ("Duygulara seslenme", "Okurun acıma, gurur, sevgi gibi duygularını harekete geçirme"),
      ("Örnekleme", "Düşünceyi somut bir olay ya da durumla açıklama"), ("Karşılaştırma", "İki varlık ya da durum arasındaki benzerlik ve farkları gösterme"),
      ("Tık tuzağı", "Abartılı başlıkla tıklanmayı amaçlayan içerik"), ("Medya okuryazarlığı", "Medya içeriklerini sorgulayarak okuma, değerlendirme ve doğrulama becerisi"),
      ("Dezenformasyon", "Bilerek yayılan yanlış ya da yanıltıcı bilgi")]
S2 = [("Bir haberin çok paylaşılması onun doğru olduğunu gösterir.", False, "doğruluğu göstermez"), ("Sayısal veri kullanmak kanıt sunmadır.", True, ""),
      ("Ünlü ve konusunda uzman bir kişinin sözünü aktarmak tanık göstermedir.", True, ""), ("Medya içeriğinde önce kaynağa bakılır.", True, ""),
      ("Abartılı başlıkla tıklanmayı amaçlayan içeriğe tık tuzağı denir.", True, ""), ("İkna edici metinler yalnızca bilgi verir, okuru etkilemeyi amaçlamaz.", False, "okuru bir düşünceye ya da davranışa yöneltir"),
      ("Bir görselin değiştirilip değiştirilmediği sorgulanmalıdır.", True, ""), ("Reklam metinleri ikna amaçlıdır.", True, ""), ("Duygulara seslenmek bir ikna tekniğidir.", True, ""),
      ("Kaynağı belirtilmeyen bilgi her zaman güvenilirdir.", False, "doğrulanmadan güvenilmemelidir"), ("Olay ile yorumu ayırmak medya okuryazarlığının parçasıdır.", True, ""),
      ("Karşılaştırma tekniğinde tek bir varlık anlatılır.", False, "iki varlık ya da durum arasındaki benzerlik ve farklar gösterilir")]
K2_K = L([
 ("Okuru bir düşünceyi benimsemeye yönelten metinlere ne ad verilir?", "İkna edici metin", ["Bilgilendirici metin", "Öyküleyici metin", "Şiir"], "İkna edici metin okuru etkilemeyi amaçlar."),
 ("Bir haberi değerlendirirken ilk sorulması gereken soru hangisidir?", "Bu bilginin kaynağı kim?", ["Kaç kişi paylaşmış?", "Başlığı ne kadar ilginç?", "Görseli renkli mi?"], "Önce kaynağa bakılır."),
 ("Abartılı başlıklarla okuru tıklamaya yönelten içeriğe ne denir?", "Tık tuzağı", ["Köşe yazısı", "Röportaj", "Haber bülteni"], "Tık tuzağı merak uyandırmak için abartır."),
])
K2_Z = L([
 ("“Uzmanlar, günde sekiz bardak su içmenin vücut sağlığı için gerekli olduğunu söylüyor; Dünya Sağlık Örgütünün raporu da bunu doğruluyor.” cümlesinde hangi iki ikna tekniği birlikte kullanılmıştır?", "Tanık gösterme ve kanıt sunma", ["Duygulara seslenme ve örnekleme", "Karşılaştırma ve örnekleme", "Duygulara seslenme ve karşılaştırma"], "Uzman sözü tanık; rapor kanıttır."),
 ("“Bu fotoğrafa bakan herkes gözyaşlarını tutamıyor!” başlıklı, kaynağı belirtilmemiş bir paylaşım için en doğru tutum hangisidir?", "Kaynağını ve görselin gerçekliğini araştırmak", ["Hemen paylaşmak", "Yorum yapıp beğenmek", "Doğru olduğunu kabul etmek"], "Duygusal başlıklı ve kaynaksız içerik doğrulanmalıdır."),
 ("Bir reklamda “Ülkenin en sevilen oyuncusu da bu ayakkabıyı giyiyor!” denmesi hangi ikna tekniğine örnektir?", "Tanık gösterme", ["Kanıt sunma", "Karşılaştırma", "Örnekleme"], "Tanınmış birinin kullanımı tanık gösterme yoluyla ikna eder."),
])
K2_C = L([
 ("Bir sağlık kampanyası metninde önce “Her yıl binlerce kişi hareketsizlik yüzünden hastalanıyor.” verisi, ardından bir doktorun önerisi, en sonda da “Çocuklarınızla parkta geçireceğiniz mutlu anları düşünün.” cümlesi yer alıyor. Metinde kullanılan tekniklerin sırası hangisidir?", "Kanıt sunma – tanık gösterme – duygulara seslenme", ["Örnekleme – karşılaştırma – tanık gösterme", "Tanık gösterme – kanıt sunma – örnekleme", "Kanıt sunma – karşılaştırma – duygulara seslenme"], "Veri kanıt, doktor tanık, mutlu anlar duygudur."),
 ("Aynı olayla ilgili iki haber sitesinden biri “Şehirde sel: 3 mahalle sular altında” diğeri “Şehir yok oldu, herkes kaçıyor!” başlığını kullanmıştır. Bu durum için hangisi söylenebilir?", "İkinci başlık abartılıdır; olayın doğrusu güvenilir kaynaklardan karşılaştırılarak öğrenilmelidir.", ["İki başlık da aynı derecede nesneldir.", "İkinci başlık daha doğrudur çünkü daha dikkat çekicidir.", "İlk başlık yanlıştır çünkü daha az heyecan vericidir."], "Abartı tık tuzağının özelliğidir."),
 ("“Sosyal medyada bir yıl önce başka bir ülkede çekilmiş bir sel fotoğrafı, ‘bugün şehrimizde’ notuyla paylaşılmıştır.” Bu paylaşım medya okuryazarlığı açısından nasıl değerlendirilir?", "Görsel bağlamından koparılarak yanıltıcı biçimde kullanılmıştır.", ["Görsel gerçek olduğu için paylaşım doğrudur.", "Paylaşım bilgilendirici bir habere örnektir.", "Bu bir tanık gösterme örneğidir."], "Eski görselin yeni olay gibi sunulması dezenformasyondur."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(IT, ["{x}<br>Bu cümlede hangi ikna tekniği kullanılmıştır?"], IT_K, ad='it'), tanim_s(F2, bol=(1, 7)), gs(MD, "“{x}” için hangisi söylenebilir?", ekstra=["şiirin ahenk unsuru", "öykünün olay örgüsü"]), dogru_s(S2, DS("İkna ve medya okuryazarlığı"))], 15, tavan=4),
 'zor': uret(K2_Z + [tur_s(IT, ["{x}<br>Bu cümlede düşünce hangi yolla desteklenmiştir?"], IT_K, ad='it2'), bul_s(IT, ["Aşağıdakilerin hangisinde {k} tekniği kullanılmıştır?"], ad='itb'),
                     gh(MD, "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?"), kavram_s(F2), dogru_s(S2, YS("İkna ve medya okuryazarlığı"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(IT, ["Aşağıdakilerin hangisinde {k} tekniği kullanılmamıştır?"], degil=True, ad='itd'), gh(MD, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True),
                        oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(7, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Hadi, hep birlikte şarkı söyleyelim.” cümlesinin yüklemi hangi kiple çekimlenmiştir?", "İstek kipi", ["Emir kipi", "Şart kipi", "Gereklilik kipi"], "-e + -lim: istek."),
   ("Dilek kipleri hangi özellikleriyle haber kiplerinden ayrılır?", "Zaman bildirmezler.", ["Kişi eki almazlar.", "Yalnızca geçmişi anlatırlar.", "Olumsuz yapılamazlar."], "Dilek kipleri zaman değil dilek bildirir."),
   ("Sayısal veriyle düşünceyi desteklemek hangi tekniktir?", "Kanıt sunma", ["Örnekleme", "Duygulara seslenme", "Tanık gösterme"], "Veri ve belge kanıttır."),
 ]) + [tur_s(DK, ["“{x}” cümlesinde yüklemin kipi hangisidir?"], DK_K, ad='turU'), tur_s(IT, ["{x}<br>Burada hangi ikna tekniği vardır?"], IT_K, ad='itU'),
       grup_s(DKE, "“{x}” eki hangi kipe aittir?"), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(MD, "“{x}” hangi gruptadır?", 'mdU', ekstra=["şiirin ahenk unsuru", "öykünün olay örgüsü"])], 20, tavan=4),
 'zor': uret(L([
   ("“Keşke herkes sokak hayvanlarına bir kap su bıraksa.” cümlesi için hangisi söylenebilir?", "Şart kipiyle dilek bildirilmiştir.", ["Gereklilik kipiyle zorunluluk bildirilmiştir.", "Emir kipiyle buyruk verilmiştir.", "Geniş zamanla alışkanlık anlatılmıştır."], "Keşke + -sa: dilek."),
 ]) + [bul_s(DK, ["Hangi cümlenin yüklemi {k} ile çekimlenmiştir?"], ad='bulU'), bul_s(IT, ["Aşağıdakilerin hangisinde {k} vardır?"], ad='itbU'), tur_s(EM, ["“{x}” emri hangi kişiye yöneliktir?"], EM_K, ad='emU'),
       gh(MD, "Hangisi “{g}” olarak gösterilebilir?", ad='mdU2'), grup_hangi_s(HD, "Hangisi {g} ile çekimlenmiştir?"), kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), dogru_s(SU, YS("Dilek kipleri ve ikna"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([
   ("“Doğayı korumalıyız. Bilim insanlarına göre her yıl milyonlarca ton plastik denizlere karışıyor. Torunlarımıza mavi bir deniz bırakmak istiyorsak hemen harekete geçelim!” Bu metinle ilgili hangisi söylenemez?", "Yalnızca haber kipleri kullanılmıştır.", ["Gereklilik ve istek kipi kullanılmıştır.", "Kanıt sunma tekniğine başvurulmuştur.", "Duygulara seslenilmiştir."], "“Korumalıyız” gereklilik, “geçelim” istek kipidir."),
   ("Bir okul gazetesinde “Kantinde sağlıklı yiyecek satılmalı” başlıklı yazıda yalnızca “Sağlıksız yiyecekler çok kötü, herkes bunu bilir!” cümlesi kullanılmıştır. Yazının ikna gücü nasıl artırılabilir?", "Araştırma verileri ve uzman görüşü eklenerek", ["Başlık daha abartılı yapılarak", "Cümleler tekrar edilerek", "Kaynak hiç gösterilmeyerek"], "Kanıt ve tanık ikna gücünü artırır."),
   ("“Sen çalış, o dinlensin; biz de ona yardım edelim; keşke herkes böyle düşünse.” cümlesinde hangi kip kullanılmamıştır?", "Gereklilik kipi", ["Emir kipi", "İstek kipi", "Şart kipi"], "Çalış/dinlensin emir, edelim istek, düşünse şart."),
 ]) + [bul_s(DK, ["Hangi cümlenin yüklemi {k} ile çekimlenmemiştir?"], degil=True, ad='bulUd'), bul_s(IT, ["Aşağıdakilerin hangisinde {k} yoktur?"], degil=True, ad='itUd'),
       gh(MD, "Hangisi “{g}” sayılmaz?", degil=True, ad='mdUd'), oncul_s(SU), oncul_s(SU, 4), dogru_s(SU, YS("Kipler ve medya"), yanlis=True)], 20, tavan=4),
}
