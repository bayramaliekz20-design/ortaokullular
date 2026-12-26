# 6. sınıf Türkçe · 4. ünite: İletişim ve Sosyal İlişkiler
# K1 Metin türleri · K2 İsim ve sıfat tamlamaları
K = {}

# ---------------- K1 Metin türleri ----------------
MT = [("Evvel zaman içinde, kalbur saman içinde bir padişahın üç oğlu varmış. Küçük oğul, devin elinden sihirli elmayı almak için yola düşmüş…", "Masal"),
      ("Bir varmış bir yokmuş; dağın ardındaki şehirde konuşan bir ayna yaşarmış. Ayna, kendisine bakan herkese kalbindekini söylermiş…", "Masal"),
      ("Tilki, ağaçtaki kargaya “Sesin ne güzel, bir şarkı söyle!” demiş. Karga gagasını açınca peyniri düşmüş. Dalkavuklara inanmamak gerekir.", "Fabl"),
      ("Karınca bütün yaz çalışmış, ağustosböceği ise şarkı söylemiş. Kış gelince aç kalan ağustosböceği, karıncanın kapısını çalmış…", "Fabl"),
      ("Kaplumbağa ile tavşan yarışmış; kendine fazla güvenen tavşan yolda uyuyakalmış ve yarışı sabırlı kaplumbağa kazanmış.", "Fabl"),
      ("Mehmet her sabah otobüsle okula giderdi. O gün otobüs gelmeyince yürümeye karar verdi. Yolda karşılaştığı yaşlı adam ona bir şey söyledi…", "Hikâye"),
      ("Akşam olmuştu. Zeynep, babasının köyden getirdiği eski sandığı açtığında içinde sararmış bir fotoğraf buldu.", "Hikâye"),
      ("Yıllar önce ilkokula başladığım ilk günü hiç unutmam. Annem elimi sıkıca tutmuş, ben ise ağlamamak için dudaklarımı ısırıyordum.", "Anı"),
      ("Çocukluğumun geçtiği o küçük kasabaya otuz yıl sonra döndüğümde, bir zamanlar oynadığımız meydanın çok küçüldüğünü gördüm.", "Anı"),
      ("12 Mart, Perşembe. Bugün okulda bilim fuarı vardı. Projemizi herkes çok beğendi; akşam da ödevlerimi bitirip erken yattım.", "Günlük"),
      ("3 Ekim, Pazartesi. Sabah yağmur yağıyordu. Teneffüste arkadaşlarla kütüphanede satranç oynadık.", "Günlük"),
      ("Sevgili teyzeciğim, nasılsın? Seni çok özledim. Yaz tatilinde size gelmek için gün sayıyorum. Sevgilerle, Elif", "Mektup"),
      ("Değerli öğretmenim, yeni okulumda ilk haftamı tamamladım. Sizin öğütleriniz bana hep yol gösteriyor. Saygılarımla, Kerem", "Mektup"),
      ("Dün saat 14.00'te Kayseri'de bir depoda çıkan yangın, itfaiye ekiplerinin müdahalesiyle bir saatte söndürüldü. Yangında yaralanan olmadı.", "Haber"),
      ("İzmir'de düzenlenen bilim olimpiyatında 6. sınıf öğrencilerinin hazırladığı robot birincilik ödülü aldı. Tören dün okul bahçesinde yapıldı.", "Haber"),
      ("Önce suyu kaynatın. Ardından makarnayı ekleyip 8 dakika pişirin. Son olarak süzgeçten geçirip sosu ekleyin.", "Kılavuz (talimat) metni"),
      ("Uygulamayı açın, “Kayıt ol” düğmesine basın. Adınızı yazdıktan sonra bir şifre belirleyin ve “Onayla” düğmesine dokunun.", "Kılavuz (talimat) metni")]
MT_K = ["Masal", "Fabl", "Hikâye", "Anı", "Günlük", "Mektup", "Haber", "Kılavuz (talimat) metni"]
OZ = [("Masal", "Olağanüstü olaylar anlatılır; yer ve zaman belirsizdir."), ("Fabl", "Hayvanlar konuşturulur ve sonunda bir ders verilir."), ("Hikâye", "Gerçek ya da gerçeğe uygun olaylar anlatılır."),
      ("Anı", "Yazarın geçmişte kendi yaşadığı olaylar, yıllar sonra anlatılır."), ("Günlük", "Gün gününe, tarih atılarak tutulan kişisel yazıdır."), ("Mektup", "Uzaktaki birine yazılır; hitap, tarih ve imza bölümleri vardır."),
      ("Haber", "Güncel bir olay 5N1K sorularına cevap verilerek nesnel biçimde anlatılır."), ("Kılavuz (talimat) metni", "Bir işin nasıl yapılacağı adım adım anlatılır.")]
S1 = [("Mektupta tarih, hitap ve imza bölümleri bulunur.", True, ""), ("Haber metinleri öznel bir dille yazılır.", False, "nesnel bir dille yazılır"), ("Günlük, tarih atılarak yazılır.", True, ""),
      ("Masallarda olaylar belli bir yer ve zamanda geçer.", False, "yer ve zaman belirsizdir"), ("Fabllarda genellikle hayvanlar konuşturulur.", True, ""), ("Anı, yazarın başkasının hayatını anlattığı türdür.", False, "yazar kendi yaşadıklarını anlatır"),
      ("Yemek tarifi bir talimat metnidir.", True, ""), ("Haber metinleri 5N1K sorularına cevap verir.", True, ""), ("Günlükte olaylar yıllar sonra hatırlanarak yazılır.", False, "bu anıdır; günlük o günün olaylarını anlatır"),
      ("Anı ve günlük birinci kişi ağzından yazılır.", True, ""), ("Hikâyelerde olağanüstü varlıklar mutlaka bulunur.", False, "hikâyede olaylar gerçek ya da gerçeğe uygundur")]
K1_K = L([
 ("Tekerlemeyle başlayan, olağanüstü olayların anlatıldığı metin türü hangisidir?", "Masal", ["Haber", "Günlük", "Mektup"], "Masallar tekerlemeyle başlar."),
 ("Haber metinlerinde cevap verilen sorular hangileridir?", "Ne, nerede, ne zaman, nasıl, neden, kim", ["Kaç, hangi, nasıl", "Ne kadar, kaçıncı", "Niçin, kimin, kaçar"], "5N1K: ne, nerede, ne zaman, nasıl, neden (niçin), kim."),
 ("Mektubun sonunda ne bulunur?", "Selam ve imza", ["Başlık", "Tarih ve 5N1K", "Kıssadan hisse"], "Mektup selamlama ve imzayla biter."),
])
K1_Z = L([
 ("Anı ile günlüğün ortak özelliği hangisidir?", "İkisinde de yazar kendi yaşadıklarını anlatır.", ["İkisi de yıllar sonra yazılır.", "İkisinde de hayvanlar konuşur.", "İkisi de nesnel haber dili kullanır."], "Anı da günlük de kişiseldir; anı yıllar sonra, günlük o gün yazılır."),
 ("Bir haber metninde “Yangın çok korkunçtu, hepimiz çok üzüldük.” cümlesinin bulunması hangi özelliğe aykırıdır?", "Nesnellik", ["Kısa olma", "Güncellik", "5N1K"], "Haber nesnel olmalı; kişisel duygu eklenmemelidir."),
 ("Fabl ile masalı ayıran en belirgin özellik hangisidir?", "Fablda ana kahramanlar hayvanlardır ve sonunda açık bir ders verilir.", ["Masallar kısa, fabllar uzundur.", "Fabllar tekerlemeyle başlar.", "Masallarda hiç olağanüstü olay yoktur."], "Fablda hayvanlar konuşur ve öğüt verilir."),
])
K1_C = L([
 ("“15 Haziran 1998. Bugün okulun son günüydü. Karnemi alınca koşarak eve gittim. Annem…” Bu metin 2025'te yazarın eski defterlerinden yayımlanmıştır. Metin hangi türdedir?", "Günlük", ["Anı", "Haber", "Mektup"], "Olaylar yaşandığı gün tarih atılarak yazılmıştır; sonradan yayımlanması türünü değiştirmez."),
 ("Bir öğrenci okul gazetesi için “Okulumuzda Kitap Haftası” başlıklı bir haber yazacaktır. Aşağıdakilerden hangisini haberine koymamalıdır?", "“Bence bu etkinlik hayatımın en güzel günüydü.” cümlesini", ["Etkinliğin tarihini", "Etkinliğin yapıldığı yeri", "Katılan öğrenci sayısını"], "Haberde kişisel görüş yer almaz."),
 ("“Kardeşim için bir doğum günü kartı nasıl yapılır? 1. Kartonu ikiye katlayın. 2. Ön yüzü boyayın. 3. İçine dileğinizi yazın.” Bu metnin türü ve amacı hangisidir?", "Talimat metni – bir işin yapılışını adım adım öğretmek", ["Haber – güncel bir olayı duyurmak", "Anı – geçmişi anlatmak", "Fabl – ders vermek"], "Adım adım yönergeler talimat metnidir."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(MT, ["“{x}”<br>Bu metin hangi türe örnektir?"], MT_K), tanim_s(OZ, ["“{t}” Bu özellik hangi metin türüne aittir?"]), dogru_s(S1, DS("Metin türleri"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(MT, ["“{x}”<br>Bu metnin türü hangisidir?"], MT_K, ad='tur2'), kavram_s(OZ, ["{k} türünün özelliği hangisidir?"]), dogru_s(S1, YS("Metin türleri"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [bul_s(MT, ["Aşağıdakilerden hangisi {k} türüne örnek değildir?"], degil=True, ad='buld'), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Tamlamalar ----------------
TAM = [("evin kapısı", "Belirtili isim tamlaması"), ("kalemin ucu", "Belirtili isim tamlaması"), ("ağacın dalı", "Belirtili isim tamlaması"), ("kitabın kapağı", "Belirtili isim tamlaması"),
       ("denizin rengi", "Belirtili isim tamlaması"), ("köyün yolu", "Belirtili isim tamlaması"), ("Ali'nin bisikleti", "Belirtili isim tamlaması"),
       ("el çantası", "Belirtisiz isim tamlaması"), ("masa örtüsü", "Belirtisiz isim tamlaması"), ("köy yolu", "Belirtisiz isim tamlaması"), ("deniz kıyısı", "Belirtisiz isim tamlaması"),
       ("diş fırçası", "Belirtisiz isim tamlaması"), ("kar tanesi", "Belirtisiz isim tamlaması"), ("Türk bayrağı", "Belirtisiz isim tamlaması"),
       ("gümüş bilezik", "Takısız isim tamlaması"), ("cam şişe", "Takısız isim tamlaması"), ("taş duvar", "Takısız isim tamlaması"), ("yün çorap", "Takısız isim tamlaması"),
       ("ipek eşarp", "Takısız isim tamlaması"), ("kâğıt bardak", "Takısız isim tamlaması"),
       ("eski kaşık", "Sıfat tamlaması"), ("sıcak çay", "Sıfat tamlaması"), ("üç komşu", "Sıfat tamlaması"), ("bu sokak", "Sıfat tamlaması"), ("birkaç kitap", "Sıfat tamlaması"),
       ("yorgun asker", "Sıfat tamlaması"), ("hangi yol", "Sıfat tamlaması")]
TAM_K = ["Belirtili isim tamlaması", "Belirtisiz isim tamlaması", "Takısız isim tamlaması", "Sıfat tamlaması"]
BB = [("evin kapısı", "ev kapısı", "kapı"), ("köyün yolu", "köy yolu", "yol"), ("denizin kıyısı", "deniz kıyısı", "kıyı"), ("masanın örtüsü", "masa örtüsü", "örtü"),
      ("kalemin ucu", "kalem ucu", "uç"), ("ağacın dalı", "ağaç dalı", "dal"), ("kitabın kapağı", "kitap kapağı", "kapak"), ("bahçenin kapısı", "bahçe kapısı", "kapı"),
      ("elmanın kabuğu", "elma kabuğu", "kabuk"), ("okulun müdürü", "okul müdürü", "müdür")]
def bb_s(R):
    a, b, c = R.choice(_bos(BB, lambda e: ('bb', e[0]))); KUL.add(('bb', a))
    t1, t0 = a.split()[0], b.split()[0]
    if R.random() < 0.5:
        return q(f"“{a}” belirtili isim tamlamasının belirtisiz hâli hangisidir?", b, [f"{t1} {c}", f"{t0} {c}", R.choice([y for _, y, _ in BB if y != b])], f"Belirtisiz tamlamada tamlayan ek almaz, tamlanan -ı alır: {b}.")
    return q(f"“{b}” belirtisiz isim tamlamasının belirtili hâli hangisidir?", a, [f"{t1} {c}", f"{t0} {c}", R.choice([y for y, _, _ in BB if y != a])], f"Belirtili tamlamada tamlayan -ın, tamlanan -ı alır: {a}.")
OGE = [("kapı kolu", "kapı", "kolu"), ("evin bahçesi", "evin", "bahçesi"), ("yaz tatili", "yaz", "tatili"), ("Ayşe'nin kedisi", "Ayşe'nin", "kedisi"), ("kış mevsimi", "kış", "mevsimi"),
       ("çiçeğin kokusu", "çiçeğin", "kokusu"), ("cam bardak", "cam", "bardak"), ("kuşun yuvası", "kuşun", "yuvası")]
def oge_s(R):
    t, a, b = R.choice(_bos(OGE, lambda e: ('oge', e[0]))); KUL.add(('oge', t))
    if R.random() < 0.5:
        return q(f"“{t}” tamlamasında tamlayan hangisidir?", a, [b, "tamlamada tamlayan yoktur", t], f"İlk isim tamlayandır: {a}.")
    return q(f"“{t}” tamlamasında tamlanan hangisidir?", b, [a, "tamlamada tamlanan yoktur", t], f"İkinci isim tamlanandır: {b}.")
F2 = [("Tamlayan", "İsim tamlamasında birinci isim"), ("Tamlanan", "İsim tamlamasında ikinci isim"), ("Belirtili isim tamlaması", "Tamlayanın -ın, tamlananın -ı eki aldığı tamlama"),
      ("Belirtisiz isim tamlaması", "Yalnızca tamlananın ek aldığı tamlama"), ("Takısız isim tamlaması", "İki ismin de ek almadığı, ilk ismin ikincinin neyden yapıldığını bildirdiği tamlama"),
      ("Sıfat tamlaması", "Sıfat ile isimden oluşan söz grubu")]
S2 = [("Belirtisiz isim tamlamasında tamlayan ek alır.", False, "yalnızca tamlanan ek alır"), ("Sıfat tamlamasında ilk sözcük bir sıfattır.", True, ""), ("“Demir kapı” takısız isim tamlamasıdır.", True, ""),
      ("İsim tamlamasında ilk isim tamlanandır.", False, "ilk isim tamlayandır"), ("“Okulun bahçesi” belirtili isim tamlamasıdır.", True, ""), ("Takısız tamlamada ilk isim ikincinin neyden yapıldığını bildirir.", True, ""),
      ("“Eski kaşık” takısız isim tamlamasıdır.", False, "eski bir sıfat olduğu için sıfat tamlamasıdır"), ("Belirtili isim tamlamasında iki isim de ek alır.", True, ""),
      ("“Kış güneşi” sıfat tamlamasıdır.", False, "belirtisiz isim tamlamasıdır"), ("Bir tamlama başka bir tamlamanın içinde yer alabilir.", True, "")]
K2_K = L([
 ("Hangisi sıfat tamlamasıdır?", "yeşil yaprak", ["yaprağın rengi", "ağaç yaprağı", "yaprak dökümü"], "Yeşil bir sıfattır: sıfat + isim."),
 ("İsim tamlamasında tamlayan hangi eki alır?", "-ın, -in, -un, -ün", ["-ler, -lar", "-dı, -di", "-ken"], "Tamlayan eki -ın/-in."),
 ("“Taş duvar” tamlamasında “taş” sözcüğü neyi bildirir?", "Duvarın neyden yapıldığını", ["Duvarın rengini", "Duvarın sahibini", "Duvarın yerini"], "Takısız tamlamada ilk isim malzemeyi bildirir."),
])
K2_Z = L([
 ("“tahta kaşık” ile “eski kaşık” arasındaki fark nedir?", "Birincisi takısız isim tamlaması, ikincisi sıfat tamlamasıdır.", ["İkisi de sıfat tamlamasıdır.", "İkisi de takısız isim tamlamasıdır.", "Birincisi belirtili isim tamlamasıdır."], "Tahta isimdir (malzeme), eski sıfattır."),
 ("“Komşumuzun bahçesindeki elma ağacı” sözünde kaç isim tamlaması vardır?", "2", ["1", "3", "0"], "Komşumuzun bahçesi (belirtili), elma ağacı (belirtisiz)."),
 ("Hangi tamlamada tamlayan ile tamlananın yeri değiştirilip cümle kurulabilir? (devrik tamlama)", "Kalbimin içi → İçi kalbimin", ["kar tanesi → tanesi kar", "cam şişe → şişe cam", "sıcak çay → çay sıcak"], "Belirtili tamlamalar şiirde devrik kullanılabilir."),
])
K2_C = L([
 ("“Mahallemizin eski çeşmesinin taş yalağı” sözünde hangi tamlama türü yoktur?", "Belirtisiz isim tamlaması", ["Belirtili isim tamlaması", "Sıfat tamlaması", "Takısız isim tamlaması"], "Mahallemizin çeşmesi (belirtili), eski çeşme (sıfat), taş yalak (takısız)."),
 ("I. demir köprü<br>II. köprünün demiri<br>III. köprü demiri<br>IV. sağlam köprü<br>Bu tamlamalar sırasıyla hangi türdendir?", "Takısız – belirtili – belirtisiz – sıfat", ["Sıfat – belirtisiz – belirtili – takısız", "Takısız – belirtisiz – belirtili – sıfat", "Belirtili – takısız – sıfat – belirtisiz"], "Ek durumlarına göre ayırt edilir."),
 ("“Türk bayrağı” ile “Türk'ün bayrağı” arasındaki fark nedir?", "Birincisi belirtisiz, ikincisi belirtili isim tamlamasıdır.", ["İkisi de belirtili isim tamlamasıdır.", "Birincisi sıfat tamlamasıdır.", "İkisi de takısız isim tamlamasıdır."], "Belirtili tamlamada tamlayan -ın ekini alır."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(TAM, ["“{x}” hangi tamlama türüne örnektir?"], TAM_K), oge_s, tanim_s(F2, bol=(0, 4)), dogru_s(S2, DS("Tamlamalar"))], 15, tavan=3),
 'zor': uret(K2_Z + [tur_s(TAM, ["“{x}” söz grubu hangi tamlamadır?"], TAM_K, ad='tur2'), bb_s, bul_s(TAM, ["Aşağıdakilerden hangisi {k}dır?"], {k: kucuk1(k) for k in TAM_K}), kavram_s(F2, bol=(2, None)), dogru_s(S2, YS("Tamlamalar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(TAM, ["Aşağıdakilerden hangisi {k} değildir?"], {k: kucuk1(k) for k in TAM_K}, degil=True, ad='buld'), bb_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Bir oyuncağın kurulum adımlarını anlatan metin hangi türdendir?", "Kılavuz (talimat) metni", ["Fabl", "Anı", "Masal"], "Adım adım yapılışı anlatır."),
   ("“Bahçenin çiçekleri” hangi tamlamadır?", "Belirtili isim tamlaması", ["Belirtisiz isim tamlaması", "Takısız isim tamlaması", "Sıfat tamlaması"], "Tamlayan -nin, tamlanan -leri almıştır."),
   ("Günlüğün en belirgin özelliği nedir?", "Tarih atılarak o günün olaylarının yazılması", ["Hayvanların konuşturulması", "Olağanüstü olaylar", "5N1K"], "Günlük tarihlidir."),
   ("“Altın saat” hangi tamlamadır?", "Takısız isim tamlaması", ["Sıfat tamlaması", "Belirtili isim tamlaması", "Belirtisiz isim tamlaması"], "Altın, saatin neyden yapıldığını bildirir."),
   ("Hangi metin türünde olaylar yıllar sonra hatırlanarak yazılır?", "Anı", ["Günlük", "Haber", "Talimat"], "Anı geçmişi anlatır."),
   ("“Çalışkan öğrenci” hangi tamlamadır?", "Sıfat tamlaması", ["Belirtili isim tamlaması", "Takısız isim tamlaması", "Belirtisiz isim tamlaması"], "Çalışkan sıfattır."),
   ("Mektupta “Sevgili annem,” bölümüne ne ad verilir?", "Hitap", ["İmza", "Tarih", "Sonuç"], "Seslenme bölümü hitaptır."),
   ("“Okul çantası” tamlamasında tamlanan hangisidir?", "çantası", ["okul", "okul çantası", "tamlanan yoktur"], "İkinci isim tamlanandır."),
   ("Masallarda yer ve zaman nasıldır?", "Belirsizdir.", ["Kesindir.", "Günümüzdür.", "Tarihlidir."], "“Evvel zaman içinde…”"),
   ("Hangisi belirtisiz isim tamlamasıdır?", "kapı zili", ["kapının zili", "demir kapı", "büyük kapı"], "Yalnızca tamlanan ek almıştır."),
 ]) + [tur_s(MT, ["“{x}”<br>Bu metin hangi tür metindir?"], MT_K, ad='turU'), tur_s(TAM, ["“{x}” tamlamasının türü hangisidir?"], TAM_K, ad='turU'), oge_s, dogru_s(SU, DS("Metin türleri ve tamlamalar"))], 20, tavan=3),
 'zor': uret(L([
   ("Bir haber metni ile bir hikâyeyi ayıran temel fark nedir?", "Haber gerçek ve güncel bir olayı nesnel biçimde aktarır; hikâye kurgusal olabilir.", ["Hikâye her zaman gerçek olaydır.", "Haberde hayal gücü kullanılır.", "İkisi de tarihli yazılır."], "Haber nesnel ve günceldir."),
   ("“Eski evimizin mavi kapısı” sözünde kaç sıfat tamlaması vardır?", "2", ["1", "3", "0"], "Eski ev, mavi kapı."),
   ("Bir fablın sonunda verilen öğüde ne ad verilir?", "Kıssadan hisse (ders)", ["Hitap", "5N1K", "Tekerleme"], "Fabllar bir dersle biter."),
   ("“Yaz akşamlarının serin rüzgârı” sözünde hangi tamlama türü yoktur?", "Takısız isim tamlaması", ["Belirtili isim tamlaması", "Belirtisiz isim tamlaması", "Sıfat tamlaması"], "Yaz akşamları (belirtisiz), akşamlarının rüzgârı (belirtili), serin rüzgâr (sıfat)."),
   ("Mektup ile günlüğün ortak özelliği hangisidir?", "İkisinde de tarih bulunur.", ["İkisi de başkasına gönderilir.", "İkisinde de hayvanlar konuşur.", "İkisi de 5N1K'ya cevap verir."], "Her ikisinde de tarih atılır."),
   ("Bir öğrenci dedesinin çocukluğunu anlatan bir metin yazıyor. Bu metin anı sayılır mı?", "Hayır; anıyı yazar kendi yaşadıklarını anlatarak yazar.", ["Evet, geçmişte yaşanmıştır.", "Evet, çünkü aile bireyidir.", "Hayır, çünkü masaldır."], "Anı yazarın kendi yaşantısıdır."),
 ]) + [tur_s(MT, ["“{x}”<br>Metnin türünü belirleyiniz."], MT_K, ad='turU2'), bb_s, bul_s(TAM, ["Aşağıdakilerden hangisi bir {k} örneğidir?"], {k: kucuk1(k) for k in TAM_K}, ad='bulU'), kavram_s(OZ, ["“{k}” türü için hangisi söylenebilir?"]),
       dogru_s(SU, YS("Metin türleri ve tamlamalar"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("“Dün akşam saat 19.00'da İstanbul'da başlayan kar yağışı sabaha kadar sürdü. Kar kalınlığı 20 santimetreye ulaştı.” Bu metinde 5N1K sorularından hangisinin cevabı yoktur?", "Neden?", ["Ne?", "Nerede?", "Ne zaman?"], "Kar yağışının nedeni belirtilmemiştir."),
   ("“Dedemin köydeki ahşap evinin geniş balkonu” sözüyle ilgili hangisi yanlıştır?", "Belirtisiz isim tamlaması vardır.", ["Belirtili isim tamlaması vardır.", "Sıfat tamlaması vardır.", "Takısız isim tamlaması vardır."], "Dedemin evi / evinin balkonu (belirtili), ahşap ev (takısız), geniş balkon (sıfat); belirtisiz yok."),
   ("“Sevgili günlüğüm, bugün çok mutluyum…” diye başlayan bir yazı için hangisi söylenebilir?", "Günlük türündedir; yazar günlüğüne bir dosta yazar gibi hitap etmiştir.", ["Mektuptur, çünkü hitap vardır.", "Haberdir, çünkü günceldir.", "Fabldır, çünkü ders verir."], "Hitap bulunması tek başına mektup olduğunu göstermez."),
   ("I. Bir varmış bir yokmuş.<br>II. 5 Mayıs, Cuma.<br>III. Kıssadan hisse…<br>IV. Saygılarımla,<br>Bu ifadeler sırasıyla hangi türlerin ipuçlarıdır?", "Masal – günlük – fabl – mektup", ["Fabl – mektup – masal – günlük", "Masal – haber – fabl – günlük", "Hikâye – günlük – masal – mektup"], "Tekerleme, tarih, ders, kapanış selamı."),
 ("“Kuşun yuvası” ile “kuş yuvası” arasındaki anlam farkı nedir?", "Birincisi belli bir kuşun yuvasını, ikincisi genel olarak kuşların yaptığı yuva türünü anlatır.", ["Hiçbir fark yoktur.", "Birincisi sıfat tamlamasıdır.", "İkincisi belli bir kuşun yuvasıdır."], "Belirtili tamlama belirli bir varlığa, belirtisiz tamlama türe işaret eder."),
   ("Bir öğrencinin yazdığı metinde şu bölümler var: “Ankara, 4 Kasım” – “Canım arkadaşım Deniz,” – “Görüşmek dileğiyle, Selin”. Bu metin hangi türdedir ve hangi bölümünde ne anlatılır?", "Mektup; giriş ile kapanış arasında yazar, arkadaşına söylemek istediklerini anlatır.", ["Günlük; olaylar o gün yazılır.", "Haber; 5N1K sorularına cevap verilir.", "Anı; yıllar sonra yazılır."], "Yer-tarih, hitap ve imza mektup bölümleridir."),
 ]) + [bul_s(MT, ["Hangisi {k} türünde yazılmış bir metin değildir?"], degil=True, ad='bulUd'), bul_s(TAM, ["Aşağıdakilerden hangisi {k} sayılmaz?"], {k: kucuk1(k) for k in TAM_K}, degil=True, ad='bulUd'),
       bb_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
