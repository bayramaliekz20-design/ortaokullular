# 5. sınıf Din Kültürü · 3. ünite: Kur'an-ı Kerim
K = {}

# ---------------- K1 İç düzen ve temel özellikler ----------------
F1 = [("Ayet", "Kur'an-ı Kerim'in en küçük bölümü"), ("Sure", "Ayetlerden oluşan bölüm"), ("Cüz", "Yaklaşık 20 sayfadan oluşan, Kur'an'ın 30 eşit parçasından her biri"),
      ("Mushaf", "Kur'an-ı Kerim'in kitap hâline getirilmiş biçimi"), ("Vahiy", "Allah'ın mesajını peygamberine iletmesi"), ("Mekki sure", "Hicretten önce inen sure"),
      ("Medeni sure", "Hicretten sonra inen sure"), ("Hafız", "Kur'an-ı Kerim'in tamamını ezberleyen kişi"), ("Vahiy kâtibi", "İnen ayetleri Peygamberimizin emriyle yazan sahabi"), ("Hatim", "Kur'an-ı Kerim'i baştan sona okumak")]
BILGI = [("Kur'an'daki sure sayısı", "114"), ("Kur'an'daki cüz sayısı", "30"), ("Bir cüzün yaklaşık sayfa sayısı", "20"), ("Kur'an'ın inişinin sürdüğü yaklaşık yıl", "23"),
         ("Bakara suresinin ayet sayısı", "286"), ("Kevser suresinin ayet sayısı", "3")]
def bilgi_s(R):
    t, d = R.choice(BILGI)
    return q(f"{t} kaçtır?", d, sec(R, d, [y for _, y in BILGI if y != d] + ["40", "6"]), f"{t}: {d}.")
SIRA = [("Mushafta ilk sırada yer alan sure", "Fâtiha"), ("Mushafta son sırada yer alan sure", "Nâs"), ("Kur'an'ın en uzun suresi", "Bakara"), ("Kur'an'ın en kısa suresi", "Kevser"), ("İlk inen ayetlerin bulunduğu sure", "Alak")]
def sira_s(R):
    t, d = R.choice(SIRA)
    return q(f"{t} hangisidir?", d, sec(R, d, [y for _, y in SIRA if y != d] + ["İhlas"]), f"{t}: {d} suresi.")
INIS = [("Kur'an'ın inmeye başladığı yıl", "610"), ("Kur'an'ın inmeye başladığı ay", "Ramazan"), ("Kur'an'ın inmeye başladığı gece", "Kadir gecesi"), ("İlk vahyin geldiği yer", "Hira mağarası"),
        ("Vahiy meleği", "Cebrail"), ("Kur'an'ın dili", "Arapça"), ("Kur'an'ın kitap hâlinde toplandığı dönemin halifesi", "Hz. Ebubekir"), ("İlk inen ayetlerin ilk emri", "Oku!")]
S1 = [("Kur'an-ı Kerim 114 sureden oluşur.", True, ""), ("Kur'an-ı Kerim 114 cüzden oluşur.", False, "30 cüzden oluşur"), ("Hicretten sonra inen surelere Medeni sureler denir.", True, ""),
      ("İlk inen ayetler Fâtiha suresindendir.", False, "Alak suresinin ilk ayetleridir"), ("Vahiy meleği Cebrail'dir.", True, ""), ("Kur'an yaklaşık 23 yılda tamamlanmıştır.", True, ""),
      ("Kur'an'ın inişi Ramazan ayında başlamıştır.", True, ""), ("Mushafın son suresi Fâtiha'dır.", False, "son sure Nâs'tır"), ("Kur'an Hz. Ebubekir döneminde kitap hâlinde toplanmıştır.", True, ""),
      ("Kur'an yalnızca Araplara seslenir.", False, "bütün insanlara ve her döneme seslenir")]
K1_K = L([
 ("Kur'an-ı Kerim hangi peygambere indirilmiştir?", "Hz. Muhammed (sav)", ["Hz. Musa", "Hz. İsa", "Hz. İbrahim"], "Kur'an Hz. Muhammed'e indirilen son ilahi kitaptır."),
 ("Kur'an-ı Kerim'in ilk emri hangisidir?", "Oku!", ["Yaz!", "Koş!", "Dinle!"], "İlk inen ayet “Oku!” emriyle başlar."),
 ("İlk vahiy nerede gelmiştir?", "Hira mağarasında", ["Sevr mağarasında", "Kâbe'de", "Medine'de"], "Peygamberimize ilk vahiy Hira mağarasında geldi."),
])
K1_Z = L([
 ("Kur'an-ı Kerim'in son ilahi kitap olması ne anlama gelir?", "Ondan sonra başka bir ilahi kitap gönderilmeyecek olması", ["İlk indirilen kitap olması", "Yalnızca bir döneme hitap etmesi", "En kısa kitap olması"], "Kur'an son ilahi kitaptır."),
 ("Kur'an'ın korunmasında aşağıdakilerden hangisinin payı yoktur?", "Ayetlerin unutulmaya bırakılması", ["Ayetlerin ezberlenmesi", "Vahiy kâtiplerince yazılması", "Kitap hâlinde toplanması"], "Kur'an ezber, yazı ve toplama ile korunmuştur."),
 ("Bir sure Peygamberimiz Medine'ye hicret ettikten sonra indiyse bu sureye ne denir?", "Medeni sure", ["Mekki sure", "Cüz", "Hatim"], "Hicretten sonra inenler Medeni'dir."),
])
K1_C = L([
 ("Bir öğrenci her gün bir cüz okursa Kur'an'ı kaç günde hatmeder?", "30", ["20", "114", "23"], "Kur'an 30 cüzdür."),
 ("Bir öğrenci her gün yarım cüz okursa Kur'an'ı kaç günde bitirir?", "60", ["30", "15", "45"], "30 cüz ÷ 0,5 = 60 gün."),
 ("Bir öğrenci Kur'an'ı sırayla okurken Fâtiha'dan başlayıp hangi sureyle bitirir?", "Nâs", ["Kevser", "Alak", "Bakara"], "Mushaf Fâtiha ile başlar, Nâs ile biter."),
 ("Bir ayet Peygamberimiz Mekke'deyken, hicretten önce indiyse içinde bulunduğu sure büyük olasılıkla hangi gruptadır?", "Mekki", ["Medeni", "Cüz", "Hatim"], "Hicretten önce inenler Mekki'dir."),
 ("Kur'an'ın yaklaşık 23 yılda ve olaylara bağlı olarak parça parça inmesinin faydası ne olabilir?", "İnsanların ayetleri kolayca anlayıp ezberlemesi ve hayatlarına uygulaması", ["Ayetlerin unutulması", "Kur'an'ın daha kısa olması", "Ayetlerin hiç yazılmaması"], "Parça parça iniş öğrenmeyi ve uygulamayı kolaylaştırmıştır."),
])
K[1] = {
 'kolay': uret(K1_K + [bilgi_s, sira_s, tanim_s(F1, bol=(0, 5)), dogru_s(S1, DS("Kur'an'ın iç düzeni"))], 15, tavan=3),
 'zor': uret(K1_Z + [sira_s, kavram_s(F1, bol=(5, None)), kavram_s(INIS, ["{k} hangisidir?"]), dogru_s(S1, YS("Kur'an-ı Kerim"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bilgi_s, oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Ana konular ve Kevser suresi ----------------
KONU = {"İnanç (iman)": ["Allah'ın birliği", "Meleklere iman", "Ahirete iman", "Peygamberlere iman"], "İbadet": ["Namaz", "Oruç", "Zekât", "Hac"],
        "Ahlak": ["Doğruluk", "Merhamet", "Adalet", "Sabır"], "Kıssalar": ["Hz. Nuh'un gemisi", "Hz. Yusuf'un hikâyesi", "Hz. Musa ile Firavun"],
        "İnsan ilişkileri (muamelat)": ["Ticarette dürüstlük", "Komşu hakları", "Aile ilişkileri", "Borcu yazıya geçirmek"]}
KEV = [("Kevser suresinin Kur'an'daki sırası", "108"), ("Kevser suresinin ayet sayısı", "3"), ("Kevser suresinin indiği şehir", "Mekke"), ("Kevser suresinde emredilen ibadetler", "Namaz ve kurban"),
       ("“Kevser” kelimesinin anlamı", "Pek çok iyilik ve nimet")]
S2 = [("Kevser suresi 3 ayettir.", True, ""), ("Kevser suresinde oruç ve zekât emredilir.", False, "namaz ve kurban emredilir"), ("Kıssalar ibret ve öğüt için anlatılır.", True, ""),
      ("Kur'an'da ahlak konuları yer almaz.", False, "doğruluk, merhamet gibi ahlak konuları vardır"), ("Kevser suresi Mekke'de inmiştir.", True, ""), ("Kur'an hayatı bütün yönleriyle ele alır.", True, ""),
      ("Kıssalar yalnızca tarih bilgisi vermek için anlatılır.", False, "ibret ve öğüt için anlatılır"), ("Kevser suresi Kur'an'ın en kısa suresidir.", True, ""),
      ("Kur'an'da insanlar evren ve doğa üzerinde düşünmeye davet edilir.", True, ""), ("Kevser suresi Kur'an'ın 1. suresidir.", False, "108. suresidir")]
K2_K = L([
 ("Kur'an'da peygamberlerin hikâyelerinin anlatılmasının amacı nedir?", "İnsanlara ibret ve öğüt vermek", ["Eğlendirmek", "Tarih ezberletmek", "Masal anlatmak"], "Kıssalar ibret içindir."),
 ("Kevser suresinde Peygamberimize ne emredilir?", "Namaz kılması ve kurban kesmesi", ["Oruç tutması ve hacca gitmesi", "Zekât vermesi", "Savaşması"], "“Rabbin için namaz kıl ve kurban kes.”"),
 ("Kur'an'da Hz. Yusuf'un hikâyesinin anlatılması hangi ana konuya örnektir?", "Kıssalar", ["İbadet", "Muamelat", "Evren"], "Peygamber hikâyeleri kıssadır."),
 ("Kevser suresinde hangi iki ibadetten söz edilir?", "Namaz ve kurban", ["Oruç ve zekât", "Hac ve oruç", "Zekât ve hac"], "Rabbin için namaz kıl ve kurban kes."),
 ("Namaz, oruç, zekât ve hac Kur'an'ın hangi ana konusu içinde yer alır?", "İbadet", ["Kıssalar", "Ahlak", "Evren"], "Bunlar ibadetlerdir."),
])
K2_Z = L([
 ("Kevser suresinin son ayetinde Peygamberimizi kötüleyenler için ne söylenir?", "Asıl soyu kesik olanın onlar olduğu", ["Onların zengin olacağı", "Onların bağışlanacağı", "Onların peygamber olacağı"], "“Asıl soyu kesik olan, seni kötüleyendir.”"),
 ("Kur'an'da ticarette dürüstlük ve komşuluk ilişkileri hangi ana konu içinde yer alır?", "İnsan ilişkileri (muamelat)", ["İbadet", "İnanç", "Kıssalar"], "Muamelat insanlar arası ilişkileri düzenler."),
 ("Kur'an'ın ana konularından “evren ve doğa” ile ilgili ayetlerin amacı nedir?", "İnsanları yaratılışı düşünmeye ve Allah'ı tanımaya davet etmek", ["Doğayı tahrip etmeyi öğretmek", "Yalnızca coğrafya bilgisi vermek", "Bilimi yasaklamak"], "Evrenle ilgili ayetler tefekküre çağırır."),
 ("Kur'an'da meleklere ve ahirete inanmaktan söz eden ayetler hangi ana konuya girer?", "İnanç (iman)", ["İbadet", "Muamelat", "Kıssalar"], "Melek ve ahiret inanç konularıdır."),
 ("Kevser suresi bize hangi değeri öğretir?", "Nimetlere ibadetle şükretmeyi", ["Nimetleri israf etmeyi", "Kötü sözlere karşılık vermeyi", "İbadetten uzak durmayı"], "Şükür namaz ve kurbanla gösterilir."),
])
K2_C = L([
 ("Mekkeli müşrikler Peygamberimizin oğlu vefat edince onu “soyu kesik” diye kötülemişti. Kevser suresinin bu olay üzerine inmesi Peygamberimize ne kazandırmıştır?", "Teselli ve doğru yolda devam etme gücü", ["Üzüntü ve umutsuzluk", "Mekke'den ayrılma kararı", "Müşriklerle anlaşma"], "Sure Peygamberimizi teselli eder."),
 ("Bir öğretmen “Kur'an'da hem namaz hem doğruluk hem de ticaret kuralları var.” diyor. Bu ifade Kur'an'ın hangi özelliğini gösterir?", "Hayatın bütün yönlerine rehberlik ettiğini", ["Yalnızca ibadetten söz ettiğini", "Yalnızca tarih kitabı olduğunu", "Sadece bir döneme hitap ettiğini"], "Kur'an inanç, ibadet, ahlak ve ilişkileri kapsar."),
 ("Hz. Yusuf'un kardeşlerini affetmesi Kur'an'da hangi ana konuya örnektir ve hangi öğüdü verir?", "Kıssa – affedicilik", ["İbadet – oruç", "Muamelat – ticaret", "İnanç – melekler"], "Yusuf kıssası affediciliği öğütler."),
])
K[2] = {
 'kolay': uret(K2_K + [grup_s(KONU, ["“{x}” Kur'an'ın hangi ana konusuyla ilgilidir?"], "{x} → {g}."), kavram_s(KEV, ["{k} hangisidir?"], bol=(0, 3)), dogru_s(S2, DS("Kur'an'ın ana konuları"))], 15, tavan=3),
 'zor': uret(K2_Z + [grup_s(KONU, ["“{x}” hangi ana konu başlığı altında incelenir?"], "{x} → {g}."), kavram_s(KEV, ["{k} nedir?"], bol=(3, None)), grup_hangi_s(KONU, ["Aşağıdakilerden hangisi “{g}” konusuna örnektir?"]), dogru_s(S2, YS("Kevser suresi ve ana konular"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [grup_hangi_s(KONU, ["Aşağıdakilerden hangisi “{g}” konusuna örnek değildir?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2 + [("Bakara suresi 286 ayettir.", True, ""), ("Kur'an'ın dili Farsçadır.", False, "Arapçadır"), ("Hafız Kur'an'ın tamamını ezberleyen kişidir.", True, ""),
                ("Kur'an'ı baştan sona okumaya hatim denir.", True, ""), ("İlk vahiy Sevr mağarasında gelmiştir.", False, "Hira mağarasında gelmiştir")]
U = {
 'kolay': uret(L([
   ("Kur'an-ı Kerim'in dili hangisidir?", "Arapça", ["Türkçe", "Farsça", "İbranice"], "Kur'an Arapça indirilmiştir."),
   ("Kur'an'ın tamamını ezberleyen kişiye ne denir?", "Hafız", ["İmam", "Müezzin", "Hatip"], "Hafız: Kur'an'ı ezberleyen."),
   ("Kur'an'ı baştan sona okumaya ne ad verilir?", "Hatim", ["Mukabele", "Tefsir", "Meal"], "Hatim: Kur'an'ı bitirmek."),
   ("286 ayetten oluşan sure hangisidir?", "Bakara", ["Kevser", "İhlas", "Nâs"], "Bakara 286 ayettir."),
   ("Kevser suresi kaçıncı suredir?", "108", ["1", "114", "2"], "Kevser 108. suredir."),
   ("Kur'an-ı Kerim hangi ayda inmeye başlamıştır?", "Ramazan", ["Muharrem", "Recep", "Şaban"], "Kadir gecesinde, Ramazan'da."),
   ("Peygamberlerin ve geçmiş toplumların hikâyelerine Kur'an'da ne denir?", "Kıssa", ["Ayet", "Cüz", "Hatim"], "Kıssa: ibretli hikâye."),
   ("Doğruluk, merhamet ve adalet Kur'an'ın hangi ana konusuna girer?", "Ahlak", ["İbadet", "Kıssalar", "Evren"], "Bunlar ahlaki değerlerdir."),
   ("İlk vahyin geldiği gece hangisidir?", "Kadir gecesi", ["Mevlit kandili", "Miraç kandili", "Berat kandili"], "Kur'an Kadir gecesinde inmeye başladı."),
   ("Kur'an'ın inmesi yaklaşık kaç yıl sürmüştür?", "23", ["10", "40", "63"], "Yaklaşık 23 yılda tamamlandı."),
   ("Peygamberimize vahyi getiren melek hangisidir?", "Cebrail", ["Mikail", "İsrafil", "Azrail"], "Vahiy meleği Cebrail'dir."),
   ("Kevser suresinde emredilen ibadetlerden biri hangisidir?", "Kurban kesmek", ["Oruç tutmak", "Hacca gitmek", "Zekât vermek"], "Namaz ve kurban emredilir."),
   ("Kur'an'ın kitap hâline getirilmiş biçimine ne denir?", "Mushaf", ["Cüz", "Sure", "Ayet"], "Mushaf: Kur'an'ın kitap hâli."),
   ("İnen ayetleri yazan sahabilere ne denir?", "Vahiy kâtibi", ["Hafız", "İmam", "Müezzin"], "Vahiy kâtipleri ayetleri yazardı."),
 ("Kur'an'da insanlara nasıl davranacağımızı öğreten doğruluk, merhamet gibi değerler hangi konuya girer?", "Ahlak", ["Kıssalar", "Evren", "İbadet"], "Ahlak konusu."),
   ("Hicretten sonra Medine'de inen surelere ne ad verilir?", "Medeni sure", ["Mekki sure", "Cüz", "Hatim"], "Hicret sonrası inenler Medeni'dir."),
 ]) + [bilgi_s, sira_s, dogru_s(SU, DS("Kur'an-ı Kerim"))], 20, tavan=3),
 'zor': uret(L([
   ("Kur'an'ın ilk inen ayetlerinin “Oku!” emriyle başlaması neyi gösterir?", "İslam'ın okumaya ve bilgiye verdiği önemi", ["Okumanın gereksiz olduğunu", "Yalnızca peygamberlerin okuması gerektiğini", "Yazının önemsiz olduğunu"], "İlk emir okumaktır."),
   ("Mekki ve Medeni sure ayrımı neye göre yapılır?", "Surenin hicretten önce mi sonra mı indiğine", ["Surenin uzunluğuna", "Surenin ayet sayısına", "Surenin mushaftaki sırasına"], "Hicret ölçüttür."),
   ("Bir sure 3 ayet, diğeri 286 ayet ise bu sureler hangileridir?", "Kevser ve Bakara", ["İhlas ve Fâtiha", "Nâs ve Alak", "Kureyş ve Kevser"], "Kevser 3, Bakara 286 ayettir."),
   ("Kur'an'ın her döneme ve bütün insanlara seslenmesi hangi özelliğidir?", "Evrensellik", ["Yerellik", "Geçicilik", "Özellik"], "Kur'an evrenseldir."),
   ("Hz. Ebubekir döneminde Kur'an'ın kitap hâlinde toplanmasının en önemli nedeni ne olabilir?", "Ayetlerin kaybolmadan korunmasını sağlamak", ["Kur'an'ı değiştirmek", "Ayetleri azaltmak", "Ezberi yasaklamak"], "Toplama korumaya yöneliktir."),
   ("“Kur'an'da sadece ibadetlerden söz edilir.” diyen birine hangi bilgiyle karşılık verilir?", "Kur'an'da inanç, ahlak, kıssalar ve insan ilişkileri de yer alır.", ["Doğrudur, başka konu yoktur.", "Kur'an'da sadece kıssalar vardır.", "Kur'an'da ibadet yoktur."], "Kur'an hayatın her yönünü kapsar."),
   ("Kevser suresinde Peygamberimize verilen “kevser” neyi ifade eder?", "Pek çok iyilik ve nimeti", ["Bir şehri", "Bir savaşı", "Bir dağı"], "Kevser: bol nimet."),
   ("Kur'an'ın 30 cüze ayrılmasının amacı nedir?", "Okumayı ve takibi kolaylaştırmak", ["Kur'an'ı kısaltmak", "Ayetleri değiştirmek", "Sureleri birleştirmek"], "Cüzler okumayı kolaylaştırır."),
   ("Borcu yazıya geçirmeyi öğütleyen ayet Kur'an'ın hangi ana konusuyla ilgilidir?", "İnsan ilişkileri (muamelat)", ["İbadet", "Kıssa", "İnanç"], "Ticari ilişkiler muamelattır."),
   ("Kur'an'da Hz. Nuh'un gemisinden söz edilmesi hangi ana konuya örnektir?", "Kıssalar", ["İbadet", "Muamelat", "Ahlak"], "Peygamber hikâyesi kıssadır."),
 ("Kur'an'ın Arapça indirilmesi onun evrensel olmasına engel midir?", "Hayır; Kur'an Arapça inmiştir ama mesajı bütün insanlara yöneliktir.", ["Evet, yalnızca Araplar içindir.", "Evet, başka dillere çevrilemez.", "Hayır, çünkü Kur'an Türkçe inmiştir."], "Dili Arapça, mesajı evrenseldir."),
   ("Peygamberimizin döneminde Kur'an'ın tamamını ezberleyen sahabilerin bulunması neyi sağlamıştır?", "Kur'an'ın ezber yoluyla da korunmasını", ["Kur'an'ın yazılmamasını", "Ayetlerin değişmesini", "Surelerin azalmasını"], "Hafızlar Kur'an'ın korunmasına katkı sağladı."),
   ("Kıssaların yalnızca bilgi değil ibret için anlatılması okuyandan ne beklendiğini gösterir?", "Olaylardan ders çıkarıp davranışlarını düzeltmesi", ["Olayları yalnızca ezberlemesi", "Hikâyeleri masal gibi görmesi", "Hiçbir sonuç çıkarmaması"], "Kıssalar hayata yön verir."),
 ]) + [kavram_s(F1, ["“{k}” ne demektir?"], bol=(0, 5)), sira_s, bilgi_s, dogru_s(SU, YS("Kur'an-ı Kerim"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Bir öğrenci Kur'an'ı her gün 4 sayfa okuyor. Bir cüz yaklaşık 20 sayfa olduğuna göre bir cüzü kaç günde bitirir?", "5", ["4", "10", "20"], "20 ÷ 4 = 5 gün."),
   ("Bir sure şu özelliklere sahip: Mekke'de inmiştir, 3 ayettir, namaz ve kurban emreder. Bu sure hangisidir?", "Kevser", ["İhlas", "Kureyş", "Fâtiha"], "Bu özellikler Kevser suresine aittir."),
   ("Peygamberimiz ayetler inince bunları hem ezberletir hem de yazdırırdı. Bu uygulamanın amacı nedir?", "Kur'an'ın hiçbir değişikliğe uğramadan korunması", ["Ayetlerin unutulması", "Sadece bazı ayetlerin korunması", "Kur'an'ın gizlenmesi"], "Ezber ve yazı birlikte korur."),
   ("Kur'an'da peygamber kıssalarının anlatılması ile ahlak konularının işlenmesi arasındaki ilişki hangisidir?", "Kıssalar ahlaki değerleri örneklerle öğretir.", ["İkisi birbiriyle ilgisizdir.", "Kıssalar ahlakı önemsizleştirir.", "Ahlak yalnızca ibadetle öğrenilir."], "Kıssalar ahlakın canlı örnekleridir."),
   ("Bir öğrenci “Kur'an'ın ilk suresi ilk inen suredir.” diyor. Bu düşüncenin hatası nedir?", "Mushafın ilk suresi Fâtiha, ilk inen ayetler ise Alak suresindendir.", ["Doğrudur, ikisi aynıdır.", "İlk inen sure Nâs'tır.", "Mushafın ilk suresi Alak'tır."], "Mushaf sırası iniş sırası değildir."),
   ("Kevser suresindeki “Rabbin için namaz kıl ve kurban kes.” ayeti nimetlere karşı nasıl davranılması gerektiğini öğretir?", "Nimet verene ibadetle şükretmeyi", ["Nimetleri saklamayı", "Nimetleri israf etmeyi", "Nimetleri unutmayı"], "Şükür ibadetle gösterilir."),
   ("“Kur'an'ın inişi 610'da başladı ve yaklaşık 23 yıl sürdü.” bilgisine göre iniş hangi yıl civarında tamamlanmıştır?", "632", ["623", "610", "650"], "610'dan yaklaşık 23 yıl sonra, Peygamberimizin vefat ettiği 632 yılında iniş tamamlanmıştır."),
   ("Kur'an'ın evrensel olması ne anlama gelir?", "Irk, dil ve dönem ayırmadan bütün insanlara seslenmesi", ["Yalnızca Araplara seslenmesi", "Sadece geçmişte geçerli olması", "Yalnızca bir şehirde okunması"], "Evrensellik tüm insanlığı kapsar."),
   ("Aşağıdaki eşleştirmelerden hangisi yanlıştır?", "Cüz – Kur'an'ın en küçük bölümü", ["Ayet – Kur'an'ın en küçük bölümü", "Sure – ayetlerden oluşan bölüm", "Mushaf – Kur'an'ın kitap hâli"], "En küçük bölüm ayettir; cüz yaklaşık 20 sayfadır."),
   ("Bir sure hem Mekki hem de kısa ise hangi sure olabilir?", "Kevser", ["Bakara", "Nisâ", "Âl-i İmrân"], "Kevser Mekki ve en kısa suredir."),
 ("Bir öğrenci Kur'an'ın ana konularını sınıflandırıyor: “Namaz – ?, Doğruluk – ?, Hz. Nuh'un gemisi – ?” Boşluklara sırasıyla ne yazılmalıdır?", "İbadet – Ahlak – Kıssa", ["Ahlak – İbadet – İnanç", "Kıssa – İnanç – İbadet", "İnanç – Kıssa – Ahlak"], "Namaz ibadet, doğruluk ahlak, Nuh'un gemisi kıssadır."),
   ("Kur'an'da hem namaz hem kurban emreden, aynı zamanda Peygamberimizi teselli eden sure hangisidir?", "Kevser", ["İhlas", "Fâtiha", "Nâs"], "Kevser suresi."),
   ("Kur'an'ın 114 suresi 30 cüze bölünmüştür. Buna göre aşağıdakilerden hangisi doğrudur?", "Bir cüz birden fazla sure içerebilir.", ["Her cüz tek bir suredir.", "Her sure bir cüzdür.", "Cüz sayısı sure sayısından fazladır."], "114 sure 30 cüze dağılmıştır."),
 ]) + [bilgi_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
