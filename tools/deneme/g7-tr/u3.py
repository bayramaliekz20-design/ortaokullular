# 7. sınıf Türkçe · 3. ünite: İletişim ve Sosyal İlişkiler
# K1 Kipte anlam kayması · K2 Ek fiil
K = {}

# ---------------- K1 Kipte anlam kayması ----------------
AK = [("Yarın sinemaya <b>gidiyoruz</b>.", "Şimdiki zaman eki → gelecek zaman anlamı"), ("Önümüzdeki ay tatile <b>çıkıyoruz</b>.", "Şimdiki zaman eki → gelecek zaman anlamı"),
      ("Haftaya teyzemlere <b>gidiyoruz</b>.", "Şimdiki zaman eki → gelecek zaman anlamı"), ("Akşam bize misafir <b>geliyor</b>.", "Şimdiki zaman eki → gelecek zaman anlamı"),
      ("Her sabah yarım saat yürüyüş <b>yapıyorum</b>.", "Şimdiki zaman eki → geniş zaman anlamı"), ("Her yaz köyümüze <b>gidiyoruz</b>.", "Şimdiki zaman eki → geniş zaman anlamı"),
      ("Kardeşim her akşam dişlerini <b>fırçalıyor</b>.", "Şimdiki zaman eki → geniş zaman anlamı"), ("Babam hafta sonları balığa <b>çıkıyor</b>.", "Şimdiki zaman eki → geniş zaman anlamı"),
      ("Dün yolda eski bir arkadaşıma <b>rastlıyorum</b>, çok seviniyorum.", "Şimdiki zaman eki → geçmiş zaman anlamı"), ("1923'te Cumhuriyet <b>ilan ediliyor</b>.", "Şimdiki zaman eki → geçmiş zaman anlamı"),
      ("Sen şimdi hemen odana <b>gidiyorsun</b>!", "Şimdiki zaman eki → emir anlamı"), ("Ödevini bitirmeden dışarı <b>çıkmıyorsun</b>!", "Şimdiki zaman eki → emir anlamı"),
      ("Atatürk 1881'de Selanik'te <b>doğar</b>.", "Geniş zaman eki → geçmiş zaman anlamı"), ("Fatih, 1453'te İstanbul'u <b>fetheder</b>.", "Geniş zaman eki → geçmiş zaman anlamı"),
      ("Yarın sabah erkenden yola <b>çıkarız</b>.", "Geniş zaman eki → gelecek zaman anlamı"), ("Sınavdan sonra sana <b>uğrarım</b>.", "Geniş zaman eki → gelecek zaman anlamı"),
      ("Sınıfta yüksek sesle <b>konuşulmaz</b>.", "Geniş zaman eki → emir anlamı"), ("Büyüklerin sözü <b>kesilmez</b>.", "Geniş zaman eki → emir anlamı"), ("Derse geç <b>kalınmaz</b>.", "Geniş zaman eki → emir anlamı"),
      ("Bu ödevi yarın bana <b>getireceksiniz</b>.", "Gelecek zaman eki → emir anlamı"), ("Bu kitabı mutlaka <b>okuyacaksın</b>.", "Gelecek zaman eki → emir anlamı"), ("Odanı akşama kadar <b>toplayacaksın</b>.", "Gelecek zaman eki → emir anlamı")]
AN = [(x, y.split(" → ")[1][0].upper() + y.split(" → ")[1][1:]) for x, y in AK]
AN_K = ["Gelecek zaman anlamı", "Geniş zaman anlamı", "Geçmiş zaman anlamı", "Emir anlamı"]
AK_K = sorted({y for _, y in AK})
KY = [(x, "var") for x, _ in AK] + [("Şu an ders <b>çalışıyorum</b>.", "yok"), ("Dün sinemaya <b>gittik</b>.", "yok"), ("Yarın sinemaya <b>gideceğiz</b>.", "yok"),
      ("Babam her sabah gazete <b>okur</b>.", "yok"), ("Kuşlar şu anda ağaçta <b>ötüyor</b>.", "yok"), ("Geçen hafta dedemleri <b>ziyaret ettik</b>.", "yok"), ("Su yüz derecede <b>kaynar</b>.", "yok"),
      ("Gelecek yıl ortaokulu <b>bitireceğim</b>.", "yok")]
F1 = [("Kipte anlam kayması", "Bir kip ekinin başka bir kipin anlamında kullanılması"), ("Zaman ifadesi", "Cümledeki “yarın, her gün, dün” gibi zamanı belirten sözler"),
      ("Tarihî şimdiki zaman", "Geçmişteki bir olayın şimdiki zaman ya da geniş zaman ekiyle canlı biçimde anlatılması"), ("Yasak bildiren geniş zaman", "Geniş zamanın olumsuz ve edilgen biçimiyle kural bildirmesi (konuşulmaz, girilmez)")]
S1 = [("Anlam kaymasında ek değişmez, anlam değişir.", True, ""), ("“Şu an ders çalışıyorum.” cümlesinde anlam kayması vardır.", False, "ek de anlam da şimdiki zamandır"),
      ("“Yarın gidiyoruz.” cümlesinde şimdiki zaman eki gelecek anlamında kullanılmıştır.", True, ""), ("“Burada sigara içilmez.” cümlesinde geniş zaman eki emir anlamı taşır.", True, ""),
      ("Anlam kaymasını bulmak için cümledeki zaman ifadelerine bakılır.", True, ""), ("“Her gün koşuyorum.” cümlesinde geniş zaman eki kullanılmıştır.", False, "şimdiki zaman eki geniş zaman anlamında kullanılmıştır"),
      ("“Atatürk 1881'de doğar.” cümlesinde geniş zaman eki geçmiş anlamı taşır.", True, ""), ("Anlam kayması yalnızca şimdiki zaman ekinde görülür.", False, "geniş ve gelecek zaman eklerinde de görülür"),
      ("“Ödevini yarın getireceksin.” cümlesi emir anlamı taşıyabilir.", True, ""), ("Anlam kaymasında kip eki başka bir ekle değiştirilir.", False, "ek aynı kalır, anlamı değişir")]
K1_K = L([
 ("Bir kip ekinin başka bir kipin anlamında kullanılmasına ne ad verilir?", "Kipte anlam kayması", ["Ek fiil", "Birleşik zaman", "Olumsuzluk"], "Ek aynı kalır, anlam değişir."),
 ("“Yarın okula <b>gitmiyorum</b>.” cümlesinde koyu fiilin taşıdığı zaman anlamı hangisidir?", "Gelecek zaman", ["Şimdiki zaman", "Geçmiş zaman", "Geniş zaman"], "“Yarın” sözü gelecek anlamı verir."),
])
K1_Z = L([
 ("Hangi cümlede kipte anlam kayması yoktur?", "Annem şu anda telefonla konuşuyor.", ["Annem yarın İzmir'e gidiyor.", "Annem her sabah yürüyor.", "Annem akşam bize uğruyor."], "“Şu anda” ile şimdiki zaman kendi anlamındadır."),
 ("“Müzede eserlere dokunulmaz.” cümlesinde anlam kaymasının sebebi nedir?", "Geniş zaman ekinin yasak (emir) anlamında kullanılması", ["Şimdiki zaman ekinin gelecek anlamında kullanılması", "Gelecek zaman ekinin geçmiş anlamında kullanılması", "Cümlede kip eki bulunmaması"], "Olumsuz-edilgen geniş zaman kural bildirir."),
])
K1_C = L([
 ("I. Gelecek ay Ankara'ya taşınıyoruz.<br>II. Kardeşim şu an uyuyor.<br>III. Yolda yürürken birden önüme bir kedi çıkıyor.<br>IV. Bu ilacı günde üç kez içeceksin.<br>Hangilerinde kipte anlam kayması vardır?", "I, III ve IV", ["Yalnız II", "I ve II", "II ve IV"], "II'de ek ve anlam şimdiki zamandır; diğerlerinde kayma vardır."),
 ("“Dün akşam eve dönerken yağmur bastırıyor, hepimiz sırılsıklam oluyoruz.” cümlesindeki anlatım için hangisi söylenebilir?", "Geçmişteki olay, şimdiki zaman ekiyle canlı biçimde anlatılmıştır.", ["Olay şu anda yaşanmaktadır.", "Olay her gün tekrar etmektedir.", "Cümlede emir anlamı vardır."], "“Dün” geçmişi gösterir; -yor eki anlatımı canlandırır."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(AN, ["“{x}” cümlesinde koyu fiil hangi anlamı taşımaktadır?"], AN_K, ad='an'), bul_s(KY, ["Aşağıdaki cümlelerin hangisinde kipte anlam kayması {k}?"], {"var": "vardır", "yok": "yoktur"}, ad='ky'),
                       tanim_s(F1), dogru_s(S1, DS("Kipte anlam kayması"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(AK, ["“{x}” cümlesindeki anlam kaymasını en iyi açıklayan hangisidir?"], AK_K, ad='ak'), tur_s(AN, ["“{x}” cümlesindeki koyu fiil, kip ekinin anlamından farklı olarak hangi anlamda kullanılmıştır?"], AN_K, ad='an2'),
                     bul_s(AN, ["Hangi cümlede koyu fiil {k} taşımaktadır?"], ad='anb'), kavram_s(F1), dogru_s(S1, YS("Kipte anlam kayması"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tur_s(AK, ["“{x}” cümlesinde hangi kip eki hangi anlamda kullanılmıştır?"], AK_K, ad='ak2'), bul_s(AN, ["Hangi cümlede koyu fiil {k} taşımamaktadır?"], degil=True, ad='and'),
                        oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Ek fiil ----------------
EI = [("Komşumuz çok nazik<b>tir</b>.", "Geniş zaman (-dır)"), ("Türkçe zengin bir dil<b>dir</b>.", "Geniş zaman (-dır)"), ("En sevdiğim ders matematik<b>tir</b>.", "Geniş zaman (-dır)"),
      ("Bu yol köye çıkan tek yol<b>dur</b>.", "Geniş zaman (-dır)"), ("Dün hava çok soğuk<b>tu</b>.", "Görülen geçmiş (-dı)"), ("O gün herkes çok mutlu<b>ydu</b>.", "Görülen geçmiş (-dı)"),
      ("Eskici iyi bir insan<b>dı</b>.", "Görülen geçmiş (-dı)"), ("Sınav sandığımdan kolay<b>dı</b>.", "Görülen geçmiş (-dı)"), ("Eskiden burası bir bahçe<b>ymiş</b>.", "Öğrenilen geçmiş (-mış)"),
      ("Dedem gençken çok güçlü<b>ymüş</b>.", "Öğrenilen geçmiş (-mış)"), ("Yeni komşumuz öğretmen<b>miş</b>.", "Öğrenilen geçmiş (-mış)"), ("Film çok heyecanlı<b>ymış</b>.", "Öğrenilen geçmiş (-mış)"),
      ("Hava güzel<b>se</b> pikniğe gideriz.", "Şart (-sa)"), ("Yorgun<b>san</b> biraz dinlen.", "Şart (-sa)"), ("Sen de öğrenci<b>ysen</b> indirimden yararlanabilirsin.", "Şart (-sa)"),
      ("Evde süt yok<b>sa</b> markete uğrarım.", "Şart (-sa)")]
EI_K = ["Geniş zaman (-dır)", "Görülen geçmiş (-dı)", "Öğrenilen geçmiş (-mış)", "Şart (-sa)"]
BZ = [("Çocukken her yaz köye <b>giderdik</b>.", "Hikâye birleşik zaman"), ("Annem o sırada yemek <b>yapıyordu</b>.", "Hikâye birleşik zaman"), ("Biz oraya daha önce <b>gitmiştik</b>.", "Hikâye birleşik zaman"),
      ("Sana bunu dün <b>söyleyecektim</b>.", "Hikâye birleşik zaman"), ("Keşke bize de <b>gelseydi</b>.", "Hikâye birleşik zaman"),
      ("Kardeşim yarın <b>gelecekmiş</b>.", "Rivayet birleşik zaman"), ("Dedem gençken çok kitap <b>okurmuş</b>.", "Rivayet birleşik zaman"), ("Ali sınava <b>çalışıyormuş</b>.", "Rivayet birleşik zaman"),
      ("Komşumuz her sabah koşuya <b>çıkıyormuş</b>.", "Rivayet birleşik zaman"), ("Erken <b>kalkarsan</b> otobüse yetişirsin.", "Şart birleşik zaman"), ("Bu kitabı <b>okuduysan</b> bana anlat.", "Şart birleşik zaman"),
      ("Ödevini <b>yapacaksan</b> sana yardım ederim.", "Şart birleşik zaman"), ("Yağmur <b>yağıyorsa</b> şemsiyeni al.", "Şart birleşik zaman"),
      ("Dün okula yürüyerek <b>gittim</b>.", "Basit (tek kipli) zaman"), ("Yarın kar <b>yağacak</b>.", "Basit (tek kipli) zaman"), ("Dedem her sabah süt <b>içer</b>.", "Basit (tek kipli) zaman"), ("Kardeşim şimdi <b>uyuyor</b>.", "Basit (tek kipli) zaman")]
BZ_K = ["Hikâye birleşik zaman", "Rivayet birleşik zaman", "Şart birleşik zaman", "Basit (tek kipli) zaman"]
GV = {"Ek fiil isim soylu sözcüğü yüklem yapmıştır": ["öğretmendi", "güzelmiş", "hastaysa", "çalışkandır", "yorgundu", "evdeymiş", "sessizse", "mutluydu"],
      "Ek fiil birleşik zamanlı fiil oluşturmuştur": ["geliyordu", "okurmuş", "gidecekse", "yazmıştı", "bakarsa", "uyuyormuş", "koşacaktı", "gülerdi"]}
F2 = [("Ek fiil", "İsim soylu sözcükleri yüklem yapan ya da çekimli fiile gelerek birleşik zaman oluşturan i- fiili"), ("Birleşik zamanlı fiil", "Kip eki almış bir fiile ek fiilin getirilmesiyle oluşan fiil"),
      ("Hikâye birleşik zaman", "Çekimli fiile -dı ek fiilinin getirilmesiyle oluşan zaman"), ("Rivayet birleşik zaman", "Çekimli fiile -mış ek fiilinin getirilmesiyle oluşan zaman"),
      ("Şart birleşik zaman", "Çekimli fiile -sa ek fiilinin getirilmesiyle oluşan zaman"), ("İsim soylu sözcük", "İsim, sıfat, zamir ve zarf gibi fiil olmayan sözcükler")]
S2 = [("Ek fiil isim soylu sözcükleri yüklem yapar.", True, ""), ("“Öğretmendir” sözcüğündeki -dir yapım ekidir.", False, "ek fiildir"), ("“Yazıyordu” şimdiki zamanın hikâyesidir.", True, ""),
      ("“Gelecekmiş” gelecek zamanın rivayetidir.", True, ""), ("Ek fiil yalnızca fiillere gelir.", False, "isim soylu sözcüklere de gelir"), ("“Okursa” geniş zamanın şartıdır.", True, ""),
      ("“Mutluydu” sözcüğünde ek fiil birleşik zaman oluşturmuştur.", False, "isim soylu sözcüğü yüklem yapmıştır"), ("Hikâye birleşik zamanı -dı ek fiiliyle yapılır.", True, ""),
      ("Rivayet birleşik zamanı -sa ek fiiliyle yapılır.", False, "-mış ek fiiliyle yapılır"), ("“Gitmiştik” öğrenilen geçmiş zamanın hikâyesidir.", True, ""),
      ("Ek fiilin geniş zamanı -dır ekiyle yapılır.", True, ""), ("“Gittim” birleşik zamanlı bir fiildir.", False, "tek kipli (basit) zamanlı fiildir")]
K2_K = L([
 ("Hangi sözcükte ek fiil, isim soylu bir sözcüğü yüklem yapmıştır?", "çalışkandı", ["çalışıyordu", "çalışacaktı", "çalışırdı"], "Çalışkan bir sıfattır; -dı ile yüklem olmuştur."),
 ("“Geliyordu” fiili hangi birleşik zamanla çekimlenmiştir?", "Şimdiki zamanın hikâyesi", ["Şimdiki zamanın rivayeti", "Geniş zamanın şartı", "Gelecek zamanın hikâyesi"], "-yor + -du."),
])
K2_Z = L([
 ("“Dedem gençken çok iyi güreş tutarmış.” cümlesinin yüklemi için hangisi doğrudur?", "Geniş zamanın rivayetidir.", ["Geniş zamanın hikâyesidir.", "Öğrenilen geçmiş zamandır.", "Geniş zamanın şartıdır."], "-ar + -mış."),
 ("Hangi cümlede ek fiil kullanılmamıştır?", "Kardeşim bahçede top oynuyor.", ["Kardeşim çok yorgundu.", "Kardeşim bahçede oynuyordu.", "Kardeşim çok çalışkanmış."], "“Oynuyor” tek kiplidir; ek fiil yoktur."),
])
K2_C = L([
 ("I. O gün hava çok güzeldi.<br>II. Bize gelecektin, neden gelmedin?<br>III. Eskiden burada bir çeşme varmış.<br>IV. Erken yatarsan dinlenirsin.<br>Hangi cümlelerde ek fiil birleşik zaman oluşturmuştur?", "II ve IV", ["I ve III", "I ve II", "III ve IV"], "Güzel ve var isim soyludur; gelecektin ve yatarsan birleşik zamanlıdır."),
 ("“Öğrenciydim, okula her gün yürüyerek giderdim; yolda bir fırın vardı, ekmek kokusu sokağı sarardı.” cümlesinde aşağıdakilerden hangisi yoktur?", "Rivayet birleşik zaman", ["İsim soylu sözcüğe gelen ek fiil", "Geniş zamanın hikâyesi", "Görülen geçmiş zaman ek fiili"], "Öğrenciydim/vardı isim+ek fiil, giderdim/sarardı geniş zamanın hikâyesi; -mış yoktur."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(EI, ["“{x}” cümlesindeki koyu ek fiil hangi kiptedir?"], EI_K, ad='ei'), grup_s(GV, "“{x}” sözcüğündeki ek fiil hangi görevdedir?", ekstra=["Ek fiil sözcüğü çoğul yapmıştır", "Ek fiil yeni bir sözcük türetmiştir"]), tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Ek fiil"))], 15, tavan=4),
 'zor': uret(K2_Z + [tur_s(BZ, ["“{x}” cümlesindeki koyu fiilin zamanı hangisidir?"], BZ_K, ad='bz'), tur_s(EI, ["“{x}” cümlesinde isim soylu sözcüğe hangi ek fiil getirilmiştir?"], EI_K, ad='ei2'),
                     grup_hangi_s(GV, "Aşağıdakilerden hangisinde {g}?"), kavram_s(F2), dogru_s(S2, YS("Ek fiil"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(BZ, ["Hangi cümlenin yüklemi {k} ile çekimlenmemiştir?"], degil=True, ad='bzd'), tur_s(BZ, ["“{x}” cümlesinde yüklemin zaman yapısı hangisidir?"], BZ_K, ad='bz2'),
                        grup_hangi_s(GV, "Aşağıdakilerin hangisinde “{g}” yargısı yanlıştır?", degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Komşumuz doktordur.” cümlesinde “-dur” eki nedir?", "Ek fiil", ["Yapım eki", "Çoğul eki", "Olumsuzluk eki"], "İsmi yüklem yapan ek fiildir."),
   ("Hangi cümlede şimdiki zaman eki gelecek anlamında kullanılmıştır?", "Gelecek hafta sınava giriyoruz.", ["Şu an sınava giriyoruz.", "Her hafta sınava giriyoruz.", "Dün sınava girdik."], "“Gelecek hafta” gelecek anlamı verir."),
   ("“Yazıyordu, okurmuş, gelirse” sözcüklerinin ortak özelliği nedir?", "Birleşik zamanlı fiil olmaları", ["Tek kipli fiil olmaları", "İsim olmaları", "Dilek kipiyle çekimlenmeleri"], "Hepsinde çekimli fiile ek fiil gelmiştir."),
   ("Hangi sözcükte ek fiilin şart kipi vardır?", "hastaysa", ["hastaydı", "hastaymış", "hastadır"], "-sa ek fiilin şart biçimidir."),
   ("“Kütüphanede yüksek sesle konuşulmaz.” cümlesi nasıl bir anlam taşır?", "Yasak (emir)", ["Gelecek zaman", "Geçmiş zaman", "İstek"], "Geniş zaman eki yasak bildirmiştir."),
 ]) + [tur_s(AN, ["“{x}” cümlesinde koyu fiilin anlamı hangisidir?"], AN_K, ad='anU'), tur_s(EI, ["“{x}” cümlesindeki ek fiil hangisidir?"], EI_K, ad='eiU'),
       grup_s(GV, "“{x}” sözcüğünde ek fiil ne görev yapmıştır?", ekstra=["Ek fiil sözcüğü çoğul yapmıştır", "Ek fiil yeni bir sözcük türetmiştir"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), bul_s(KY, ["Hangi cümlede anlam kayması {k}?"], {"var": "vardır", "yok": "yoktur"}, ad='kyU')], 20, tavan=4),
 'zor': uret(L([
   ("“Sen yarın erkenden kalkıyorsun, odanı da topluyorsun!” cümlesinde şimdiki zaman eki hangi anlamda kullanılmıştır?", "Emir", ["Geçmiş zaman", "Geniş zaman", "Şart"], "Cümle buyruk bildirir."),
 ]) + [tur_s(AK, ["“{x}” cümlesinde anlam kayması nasıl gerçekleşmiştir?"], AK_K, ad='akU'), tur_s(BZ, ["“{x}” cümlesindeki fiilin zamanı nedir?"], BZ_K, ad='bzU'),
       bul_s(AN, ["Hangi cümlede koyu fiil {k} taşır?"], ad='anbU'), grup_hangi_s(GV, "Hangisinde {g}?"), kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), dogru_s(SU, YS("Kipte anlam kayması ve ek fiil"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([
   ("“Çocukken her bayram dedemlere giderdik; dedem bize hep aynı masalı anlatırdı. Annem, dedemin o masalı kendi dedesinden dinlediğini söylerdi; demek ki masal çok eskiymiş.” metninde aşağıdakilerden hangisi yoktur?", "Kipte anlam kayması", ["Geniş zamanın hikâyesi", "İsim soylu sözcüğe gelen ek fiil", "Öğrenilen geçmiş zaman eki"], "Giderdik/anlatırdı/söylerdi hikâye; eskiymiş isim+ek fiil; dinlediğini -dık sıfat-fiil; kayma yok."),
   ("“Yarın sabah ilk iş olarak bana uğruyorsun; geç kalırsan beni bulamazsın.” cümlesiyle ilgili hangisi söylenemez?", "Ek fiil, isim soylu bir sözcüğü yüklem yapmıştır.", ["Şimdiki zaman eki gelecek ve emir anlamı taşımaktadır.", "“Kalırsan” geniş zamanın şartıdır.", "“Bulamazsın” geniş zamanın olumsuzudur."], "İsim soylu yüklem yoktur."),
   ("Bir öğrenci “gidiyordu, güzelmiş, okursa, yorgundu” sözcüklerini “ek fiilin görevi”ne göre ayırmıştır. Doğru gruplama hangisidir?", "Birleşik zaman: gidiyordu, okursa – Ek eylemli isim: güzelmiş, yorgundu", ["Birleşik zaman: gidiyordu, güzelmiş – Ek eylemli isim: okursa, yorgundu", "Birleşik zaman: okursa, yorgundu – Ek eylemli isim: gidiyordu, güzelmiş", "Hepsi birleşik zamanlıdır."], "Güzel ve yorgun sıfattır; gidiyor ve okur çekimli fiildir."),
 ]) + [bul_s(AN, ["Hangi cümlede koyu fiil {k} taşımaz?"], degil=True, ad='anUd'), bul_s(BZ, ["Hangi cümlenin yüklemi {k} değildir?"], degil=True, ad='bzUd'),
       grup_hangi_s(GV, "Hangisinde “{g}” yargısı doğru değildir?", degil=True), oncul_s(SU), oncul_s(SU, 4), dogru_s(SU, YS("Kipler ve ek fiil"), yanlis=True)], 20, tavan=4),
}
