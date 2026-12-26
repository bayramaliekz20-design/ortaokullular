# 5. sınıf Sosyal Bilgiler · 4. ünite: Yaşayan Demokrasimiz
K = {}

# ---------------- K1 Demokrasi ve etkin vatandaşlık ----------------
F1 = [("Demokrasi", "Halkın kendi yöneticilerini seçimle belirlediği yönetim biçimi"), ("Cumhuriyet", "Egemenliğin kayıtsız şartsız millete ait olduğu devlet biçimi"),
      ("Seçim", "Halkın oy kullanarak temsilcilerini belirlemesi"), ("Etkin vatandaş", "Haklarını bilen, sorumluluklarını yerine getiren ve toplumsal sorunlara katılan kişi"),
      ("Egemenlik", "Bir ülkeyi yönetme gücü ve yetkisi"), ("Anayasa", "Devletin temel kurallarını ve vatandaşların haklarını belirleyen en üst hukuk metni"),
      ("Oy", "Seçimde bir adaya ya da partiye verilen destek")]
ETKIN = {"Etkin vatandaş davranışı": ["Okul meclisi seçiminde oy kullanmak", "Mahalledeki sorunu belediyeye bildirmek", "Vergisini zamanında ödemek", "Kamu malını korumak", "Toplum yararına gönüllü çalışmak"],
         "Etkin vatandaşlığa aykırı davranış": ["Seçimde oy kullanmayı önemsememek", "Parktaki banklara zarar vermek", "Sorunlara karşı ilgisiz kalmak", "Kurallara uymamak", "Başkalarının haklarını çiğnemek"]}
S1 = [("Türkiye'de 18 yaşını dolduran vatandaşlar oy kullanabilir.", True, ""), ("Cumhuriyet 29 Ekim 1923'te ilan edilmiştir.", True, ""),
      ("Demokraside yöneticileri yalnızca bir kişi belirler.", False, "halk seçimle belirler"), ("Seçimlerde oylar gizli kullanılır.", True, ""),
      ("Okul meclisi seçimleri demokrasi kültürünü geliştirir.", True, ""), ("Etkin vatandaş toplumsal sorunlara ilgisiz kalır.", False, "sorunlara çözüm arar ve katılır"),
      ("Demokraside farklı düşüncelere saygı gösterilir.", True, ""), ("Egemenlik kayıtsız şartsız milletindir.", True, ""), ("Çoğunluğun kararı azınlığın haklarını yok sayabilir.", False, "demokraside azınlığın hakları da korunur"),
      ("Cumhuriyetin ilk cumhurbaşkanı Mustafa Kemal Atatürk'tür.", True, ""), ("Seçimlerde herkes başkasının yerine oy kullanabilir.", False, "herkes yalnız kendi oyunu kullanır")]
K1_K = [
 q("Halkın yöneticilerini seçimle belirlediği yönetim biçimine ne denir?", "Demokrasi", ["Monarşi", "Oligarşi", "Teokrasi"], "Demokraside yönetim halkın elindedir."),
 q("Milletvekili seçiminde oy kullanabilmek için en az kaç yaşını doldurmuş olmak gerekir?", "18", ["12", "15", "21"], "18 yaşını dolduran vatandaşlar oy kullanır."),
 q("Okulda sınıf başkanının seçimle belirlenmesi hangi kavramla ilgilidir?", "Demokrasi", ["Diktatörlük", "Kölelik", "Göçebelik"], "Seçim demokrasinin temelidir."),
 q("Türkiye Cumhuriyeti'nin kurucusu kimdir?", "Mustafa Kemal Atatürk", ["İsmet İnönü", "Fatih Sultan Mehmet", "Kâzım Karabekir"], "Atatürk Cumhuriyeti kurmuş ve ilk cumhurbaşkanı olmuştur."),
]
K1_Z = [
 q("“Egemenlik kayıtsız şartsız milletindir.” sözü neyi ifade eder?", "Ülkeyi yönetme yetkisinin halka ait olduğunu", ["Yalnız bir kişinin yönettiğini", "Yöneticilerin seçilmediğini", "Halkın yönetime katılamayacağını"], "Bu söz millî egemenliği anlatır."),
 q("Seçimlerin gizli oy ve açık sayım ilkesiyle yapılmasının amacı nedir?", "Herkesin özgürce oy kullanması ve sonuçların güvenilir olması", ["Seçimlerin uzun sürmesi", "Oyların bilinmesi", "Seçmenlerin baskı altında kalması"], "Gizli oy baskıyı önler; açık sayım güveni sağlar."),
 q("Okul meclisi başkanlığına aday olan bir öğrencinin yapması gereken hangisidir?", "Projelerini anlatıp arkadaşlarını ikna etmeye çalışmak", ["Rakiplerini kötülemek", "Arkadaşlarını tehdit etmek", "Oy karşılığı hediye vermek"], "Demokratik seçimlerde adaylar fikirleriyle yarışır."),
]
K1_C = [
 q("Bir sınıfta gezi yeri oylamasında öğrencilerin çoğu müzeyi seçiyor, bir kısmı hayvanat bahçesini. Demokratik bir yaklaşım hangisidir?", "Çoğunluğun kararına uyulur, azınlığın isteği de bir sonraki etkinlikte değerlendirilebilir.", ["Azınlıktakiler geziye alınmaz.", "Öğretmen oylamayı yok sayar.", "Yeniden oylama yapılıp herkes zorlanır."], "Demokraside çoğunluk karar verir; azınlığın hakları da korunur."),
 q("Bir mahallede park yapılması için muhtar halkın görüşünü alıyor. Bu durum demokrasinin hangi özelliğini gösterir?", "Halkın yönetime katılması", ["Yönetimin tek kişide toplanması", "Seçimlerin yapılmaması", "Görüşlerin önemsenmemesi"], "Katılım demokrasinin temelidir."),
 q("Bir öğrenci “Ben henüz 18 yaşında değilim, demokrasi beni ilgilendirmez.” diyor. Bu düşünce neden yanlıştır?", "Okul meclisi, sınıf kararları ve görüş bildirme gibi yollarla her yaşta demokrasiye katılabilir.", ["Doğrudur; çocuklar demokrasiye katılamaz.", "Doğrudur; demokrasi yalnız seçimden ibarettir.", "Yanlıştır; çocuklar da milletvekili seçimine katılır."], "Demokrasi bir yaşam biçimidir; her yaşta uygulanabilir."),
]
K1_C += [
 q("Bir sınıfta yalnızca en başarılı öğrencilerin oy kullanabileceği bir seçim yapılıyor. Bu seçim hangi demokratik ilkeye aykırıdır?", "Eşit oy hakkı", ["Gizli oy", "Açık sayım", "Seçimlerin düzenli yapılması"], "Demokraside her seçmenin oyu eşittir; kimse dışlanamaz."),
 q("Bir anayasanın en önemli işlevi hangisidir?", "Devletin işleyişini ve vatandaşların temel haklarını güvence altına almak", ["Okulların ders programını belirlemek", "Hava durumunu tahmin etmek", "Sadece vergileri belirlemek"], "Anayasa en üst hukuk metnidir."),
]
K[1] = {
 'kolay': uret(K1_K + [tanim_s(F1, bol=(0, 4)), grup_hangi_s(ETKIN, ["Aşağıdakilerden hangisi {g} örneğidir?"]), dogru_s(S1, DS("Demokrasi"))], 15, tavan=3),
 'zor': uret(K1_Z + [kavram_s(F1, bol=(2, None)), grup_hangi_s(ETKIN, ["Aşağıdakilerden hangisi {g} örneği değildir?"], degil=True), dogru_s(S1, YS("Demokrasi ve etkin vatandaşlık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tanim_s(F1, "“{t}” Bu tanım hangi kavrama aittir?", bol=(4, None)), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Haklar, sorumluluklar ve kurumlar ----------------
KURUM = [("Muhtarlık", "İkametgâh (yerleşim yeri) belgesi almak"), ("Nüfus müdürlüğü", "Kimlik kartı çıkarmak"), ("Belediye", "Sokak lambasının, çöplerin, parkların sorunlarını çözmek"),
         ("Kamu Denetçiliği Kurumu", "Kamu kurumlarıyla ilgili şikâyette bulunmak"), ("Sağlık ocağı (aile sağlığı merkezi)", "Aşı olmak ve sağlık kontrolü yaptırmak"),
         ("Okul müdürlüğü", "Öğrenci belgesi almak"), ("Emniyet (polis)", "Hırsızlık olayını bildirmek"), ("Tapu müdürlüğü", "Ev ve arsa alım satım işlemlerini yapmak")]
def k2_kurum(R):
    k, g = R.choice(KURUM)
    if R.random() < 0.5:
        return q(f"“{g}” için hangi kuruma başvurulur?", k, sec(R, k, [x for x, _ in KURUM if x != k]), f"{g} → {k}.")
    return q(f"Aşağıdakilerden hangisi “{k}” ile ilgili bir işlemdir?", g, sec(R, g, [y for _, y in KURUM if y != g]), f"{k} → {g}.")
HAK = {"Çocuk hakkı": ["Eğitim almak", "Oyun oynamak", "Sağlıklı beslenmek", "Görüşünü açıklamak", "Korunmak", "Bir isme ve vatandaşlığa sahip olmak"],
       "Çocuğun sorumluluğu": ["Ödevlerini yapmak", "Okul kurallarına uymak", "Başkalarının haklarına saygı göstermek", "Okul eşyalarını korumak", "Derse zamanında gelmek"]}
HS = [("Eğitim hakkı", "Derslere hazırlıklı gelmek"), ("Oyun hakkı", "Oyun alanlarını temiz tutmak"), ("Sağlık hakkı", "Kişisel temizliğe dikkat etmek"),
      ("Düşünce açıklama hakkı", "Başkalarının görüşlerine saygı göstermek"), ("Seçme hakkı", "Oyunu bilinçli kullanmak")]
def k2_hs(R):
    h, s = R.choice(HS)
    return q(f"“{h}” ile birlikte gelen sorumluluk hangisidir?", s, sec(R, s, [y for _, y in HS if y != s]), f"{h} → {s.lower()}.")
S2 = [("Çocuk Hakları Sözleşmesi 1989'da Birleşmiş Milletlerde kabul edilmiştir.", True, ""), ("Her hak beraberinde sorumluluk getirir.", True, ""),
      ("Kimlik kartı muhtarlıktan alınır.", False, "nüfus müdürlüğünden alınır"), ("Çocukların görüşlerini açıklama hakkı vardır.", True, ""),
      ("Hakkımızı kullanırken başkalarının haklarını çiğneyebiliriz.", False, "başkalarının haklarına saygı göstermeliyiz"), ("Sokak lambası arızası belediyeye bildirilir.", True, ""),
      ("Çocukların çalıştırılması çocuk haklarına uygundur.", False, "çocuklar ağır işlerde çalıştırılamaz"), ("Kamu Denetçiliği Kurumu'na şikâyet başvurusu yapılabilir.", True, ""),
      ("İkametgâh belgesi muhtarlıktan alınır.", True, ""), ("Eğitim hakkı yalnızca erkek çocuklara aittir.", False, "kız ve erkek tüm çocukların hakkıdır"), ("Haklarımızı bilmek onları korumamızı kolaylaştırır.", True, "")]
K2_K = [
 q("Aşağıdakilerden hangisi bir çocuk hakkıdır?", "Eğitim almak", ["Ağır işlerde çalışmak", "Okula gitmemek", "Başkasının eşyasını almak"], "Eğitim temel bir çocuk hakkıdır."),
 q("Kimlik kartı hangi kurumdan alınır?", "Nüfus müdürlüğü", ["Belediye", "Muhtarlık", "Okul"], "Kimlik işlemleri nüfus müdürlüğünde yapılır."),
 q("Hakkını kullanan bir öğrencinin aynı zamanda neyi yerine getirmesi gerekir?", "Sorumluluklarını", ["Başkalarının haklarını", "Hiçbir şeyi", "Yalnızca isteklerini"], "Hak ve sorumluluk birlikte düşünülür."),
]
K2_Z = [
 q("Çocuk Hakları Sözleşmesi'ne göre kaç yaşın altındakiler çocuk sayılır?", "18", ["12", "15", "21"], "18 yaşından küçük herkes çocuktur."),
 q("Mahallesindeki parkta salıncaklar kırık olan bir öğrenci sorunu çözmek için hangi kuruma başvurmalıdır?", "Belediye", ["Nüfus müdürlüğü", "Tapu müdürlüğü", "Okul müdürlüğü"], "Parkların bakımı belediyenin görevidir."),
 q("Bir kamu kurumunda haksızlığa uğradığını düşünen vatandaş hangi kuruma şikâyette bulunabilir?", "Kamu Denetçiliği Kurumu (Ombudsman)", ["Muhtarlık", "Nüfus müdürlüğü", "Tapu müdürlüğü"], "Kamu Denetçiliği Kurumu kamu yönetimine yönelik şikâyetleri inceler."),
]
K2_C = [
 q("Bir öğrenci okul kütüphanesinden ödünç aldığı kitabı geç getirdiği için diğer öğrenciler o kitabı okuyamıyor. Bu durum hak ve sorumluluk açısından nasıl açıklanır?", "Öğrenci okuma hakkını kullanırken sorumluluğunu yerine getirmediği için başkalarının hakkını kısıtlamıştır.", ["Öğrencinin hakkı sınırsızdır.", "Kütüphane kitap vermemelidir.", "Diğer öğrencilerin okuma hakkı yoktur."], "Hakkımızı kullanırken başkalarının haklarına saygı göstermeliyiz."),
 q("Bir çocuğun okula gitmek yerine tarlada çalıştırılması hangi hakkının ihlalidir?", "Eğitim ve korunma hakkı", ["Seçme hakkı", "Mülkiyet hakkı", "Seyahat hakkı"], "Çocukların eğitim alma ve sömürüden korunma hakkı vardır."),
 q("Bir aile yeni taşındığı mahallede çocuklarını okula kaydettirmek için ikametgâh belgesine ihtiyaç duyuyor. Sırasıyla hangi işlemi yapmalıdır?", "Muhtarlıktan ikametgâh alıp okula başvurmak", ["Belediyeden kimlik almak", "Tapu müdürlüğüne başvurmak", "Doğrudan polise gitmek"], "İkametgâh muhtarlık/e-Devlet üzerinden alınır, ardından okula başvurulur."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_kurum, grup_hangi_s(HAK, ["Aşağıdakilerden hangisi {g} kapsamındadır?"]), dogru_s(S2, DS("Haklar ve sorumluluklar"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_kurum, k2_hs, grup_s(HAK, ["“{x}” hak mı, sorumluluk mu?"], "{x} → {g}.", ekstra=["Kamu kurumu", "Seçim kuralı"]), dogru_s(S2, YS("Haklar ve kurumlar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_hs, k2_kurum, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2 + [("Muhtarlar seçimle göreve gelir.", True, ""), ("23 Nisan Ulusal Egemenlik ve Çocuk Bayramı'dır.", True, ""), ("Belediye başkanları atanarak göreve gelir.", False, "halkın oyuyla seçilir"),
                 ("Okul eşyaları kamu malıdır.", True, ""), ("Demokraside basın özgür değildir.", False, "basın özgürlüğü demokrasinin şartıdır"), ("Anayasa devletin en üst hukuk metnidir.", True, ""),
                 ("Çocuklar görüşlerini açıklayamaz.", False, "çocukların düşüncelerini açıklama hakkı vardır"), ("Seçimlerde her vatandaşın oyu eşit değerdedir.", True, "")]
U = {
 'kolay': uret([
   q("Cumhuriyet hangi tarihte ilan edilmiştir?", "29 Ekim 1923", ["23 Nisan 1920", "19 Mayıs 1919", "30 Ağustos 1922"], "29 Ekim 1923'te Cumhuriyet ilan edildi."),
   q("Okul meclisi seçimlerinde öğrenciler ne yapar?", "Temsilcilerini oy vererek seçer.", ["Öğretmenleri atar.", "Okulu yönetir.", "Ders programını değiştirir."], "Öğrenciler temsilcilerini seçer."),
   q("Hangisi bir sorumluluktur?", "Okul kurallarına uymak", ["Oyun oynamak", "Eğitim almak", "Sağlıklı beslenmek"], "Kurallara uymak sorumluluktur."),
   q("Seçimlerde oylar nasıl kullanılır?", "Gizli olarak", ["Herkesin önünde açık olarak", "Başkası adına", "Telefonla bağırarak"], "Gizli oy, özgür seçimin şartıdır."),
   q("İkametgâh belgesi nereden alınır?", "Muhtarlık", ["Tapu müdürlüğü", "Hastane", "Okul"], "İkametgâh muhtarlıktan (ya da e-Devletten) alınır."),
   q("Demokrasinin en temel özelliği hangisidir?", "Halkın yöneticilerini seçmesi", ["Yönetimin babadan oğula geçmesi", "Seçimlerin yapılmaması", "Halkın görüşünün alınmaması"], "Demokrasi seçime dayanır."),
   q("Oyun oynamak bir çocuk için nedir?", "Haktır.", ["Suçtur.", "Yasaktır.", "Sorumluluktur."], "Oyun oynamak çocuk haklarındandır."),
   q("Çocuk Hakları Sözleşmesi hangi kuruluşta kabul edilmiştir?", "Birleşmiş Milletler", ["Kızılay", "AFAD", "Belediye"], "1989'da BM'de kabul edildi."),
   q("Türkiye'nin yönetim biçimi hangisidir?", "Cumhuriyet", ["Krallık", "Padişahlık", "İmparatorluk"], "Türkiye bir cumhuriyettir."),
   q("Çöplerin toplanmasından sorumlu kurum hangisidir?", "Belediye", ["Nüfus müdürlüğü", "Tapu müdürlüğü", "Okul"], "Temizlik işleri belediyenindir."),
   q("Haklarımızı kullanırken neye dikkat etmeliyiz?", "Başkalarının haklarına zarar vermemeye", ["Yalnızca kendimizi düşünmeye", "Kuralları çiğnemeye", "Sorumluluklardan kaçmaya"], "Hakların sınırı başkalarının haklarıdır."),
   q("Sınıf kurallarının birlikte belirlenmesi hangi değeri yansıtır?", "Demokrasi", ["Bencillik", "Rekabet", "Kayıtsızlık"], "Ortak karar demokratik tutumdur."),
   q("Kimlik kartında aşağıdakilerden hangisi yazar?", "T.C. kimlik numarası", ["En sevilen renk", "Okul notu", "Arkadaşların adları"], "Kimlik kartında T.C. kimlik numarası bulunur."),
   k2_kurum, dogru_s(SU, DS("Yaşayan demokrasimiz")),
  ], 20, tavan=3),
 'zor': uret([
   q("Cumhuriyetin ilanı ile egemenlik ilişkisi en doğru hangi seçenekte verilmiştir?", "Cumhuriyetle egemenlik millete geçmiştir.", ["Cumhuriyetle egemenlik bir aileye geçmiştir.", "Cumhuriyetle seçimler kaldırılmıştır.", "Cumhuriyetle halk yönetimden uzaklaştırılmıştır."], "Cumhuriyet millî egemenliğe dayanır."),
   q("Bir okul meclisi başkanı seçildikten sonra vaatlerini yerine getirmiyor. Öğrenciler demokratik olarak ne yapabilir?", "Görüşlerini dile getirir, bir sonraki seçimde başka adaya oy verebilir.", ["Başkanı okuldan atar.", "Okul eşyalarına zarar verir.", "Oy kullanmayı bırakır."], "Demokraside hesap sorma seçim ve görüş bildirme yoluyla olur."),
   q("Aşağıdakilerden hangisi etkin vatandaşlığa örnektir?", "Mahalledeki bozuk kaldırımı belediyeye bildirmek", ["Sorunu görüp sessiz kalmak", "Kaldırımı daha çok bozmak", "Başkalarını suçlamak"], "Etkin vatandaş sorunlara çözüm arar."),
   q("Hak ile sorumluluk arasındaki ilişkiyi en iyi hangisi açıklar?", "Hakkını kullanan kişi, o hakkın gerektirdiği sorumluluğu da üstlenir.", ["Haklar ve sorumluluklar ilgisizdir.", "Sorumluluk hakkı ortadan kaldırır.", "Hakkı olan kişinin sorumluluğu olmaz."], "Hak ve sorumluluk bir bütündür."),
   q("Bir vatandaş yeni doğan bebeği için kimlik kartı çıkarmak istiyor. Hangi kuruma başvurmalıdır?", "Nüfus müdürlüğü", ["Muhtarlık", "Belediye", "Sağlık ocağı"], "Doğum kaydı ve kimlik nüfus müdürlüğünde yapılır."),
   q("Demokraside farklı fikirlerin özgürce söylenebilmesi neden önemlidir?", "En doğru kararın tartışılarak bulunmasını sağlar.", ["Kararları zorlaştırdığı için önemsizdir.", "Kavgaya yol açar.", "Yalnızca yöneticiler konuşmalıdır."], "Farklı fikirler daha iyi çözümler doğurur."),
   q("Çocuk Hakları Sözleşmesi'nin temel ilkelerinden biri hangisidir?", "Çocuğun yüksek yararının gözetilmesi", ["Çocukların çalışması", "Çocukların görüşünün alınmaması", "Yalnız zengin çocukların korunması"], "Her kararda çocuğun yararı öncelikli olmalıdır."),
   q("Okulda sınıf temsilcisinin görevi hangisidir?", "Sınıfın görüş ve isteklerini okul meclisine iletmek", ["Öğretmen yerine ders anlatmak", "Not vermek", "Okul kurallarını tek başına değiştirmek"], "Temsilci sınıfı temsil eder."),
   q("Bir öğrenci okul meclisi seçiminde oy kullanmak istemiyor. Bu davranış hangi sonuca yol açabilir?", "Kendi görüşünü yansıtmayan bir temsilcinin seçilmesine", ["Seçimin iptal edilmesine", "Kendisinin başkan olmasına", "Okulun kapanmasına"], "Oy kullanmamak söz hakkını kullanmamaktır."),
   q("Bir vatandaşın sokak lambasının yanmadığını muhtara bildirmesi, muhtarın da konuyu belediyeye iletmesi neyi gösterir?", "Kurumların iş birliği içinde çalıştığını", ["Muhtarın görevsiz olduğunu", "Belediyenin gereksiz olduğunu", "Vatandaşın bir şey yapamayacağını"], "Yerel yönetim birimleri birlikte çalışır."),
   q("Belediye başkanı ve meclis üyeleri nasıl göreve gelir?", "Halkın oylarıyla seçilerek", ["Atanarak", "Babadan oğula geçerek", "Kura çekilerek"], "Yerel yöneticiler yerel seçimlerle belirlenir."),
   q("Muhtar ile belediye başkanının ortak özelliği hangisidir?", "İkisinin de halk tarafından seçilmesi", ["İkisinin de kimlik kartı vermesi", "İkisinin de tapu işlemi yapması", "İkisinin de atanması"], "Muhtar ve belediye başkanı seçimle iş başına gelir."),
   q("Bir öğrencinin okul eşyalarını özenle kullanması hangi kavramla ilgilidir?", "Kamu malını koruma sorumluluğu", ["Seçme hakkı", "Mülkiyet hakkı", "Seyahat özgürlüğü"], "Okul eşyaları kamu malıdır; korunmalıdır."),
   q("Demokratik bir ortamda bir arkadaşınızın sizinle aynı görüşte olmaması durumunda ne yapmalısınız?", "Görüşünü dinleyip saygı göstermeli, kendi görüşümü nazikçe açıklamalıyım.", ["Onunla konuşmayı bırakmalıyım.", "Görüşünü değiştirmesi için baskı yapmalıyım.", "Onu sınıfta yalnız bırakmalıyım."], "Farklı görüşlere saygı demokrasinin gereğidir."),
   q("Türkiye Büyük Millet Meclisi'nin açılış tarihi olan 23 Nisan 1920, çocuklara armağan edilmiştir. Bu bayramın adı nedir?", "Ulusal Egemenlik ve Çocuk Bayramı", ["Cumhuriyet Bayramı", "Zafer Bayramı", "Gençlik ve Spor Bayramı"], "Atatürk 23 Nisan'ı çocuklara armağan etmiştir."),
   q("Bir okulda öğrencilerin dilek ve önerilerini yazabileceği bir kutu konması hangi hakkı destekler?", "Düşünceyi açıklama hakkı", ["Mülkiyet hakkı", "Seyahat hakkı", "Çalışma hakkı"], "Öneri kutusu görüş bildirmeyi kolaylaştırır."),
   q("Çocuk haklarının korunmasında ailenin rolü hangisidir?", "Çocuğun bakımını, eğitimini ve güvenliğini sağlamak", ["Çocuğu çalıştırmak", "Çocuğun görüşünü önemsememek", "Çocuğu okuldan almak"], "Aile, çocuk haklarının ilk koruyucusudur."),
   k2_hs, tanim_s(F1, bol=(4, None)), dogru_s(SU, YS("Yaşayan demokrasimiz"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir sınıfta öğrencilerin yarısı kural koymak, yarısı koymamak istiyor. Demokratik bir çözüm yolu hangisidir?", "Görüşler tartışılır, oylama yapılır ve çıkan karara herkes uyar.", ["Sınıf başkanı tek başına karar verir.", "Kural koymak isteyenler sınıftan çıkarılır.", "Karar hiç verilmez."], "Tartışma, oylama ve karara uyma demokratik süreçtir."),
   q("“Hürriyet hakkını kullanan bir kişi, başkasının hürriyet alanına giremez.” sözü hangi ilkeyi vurgular?", "Hakların sınırının başkalarının hakları olduğu", ["Hakların sınırsız olduğu", "Hürriyetin gereksiz olduğu", "Herkesin istediğini yapabileceği"], "Bir kişinin hakkı, başkasının hakkı başladığı yerde biter."),
   q("Bir köyde çocuklar okula gitmek için her gün uzun yol yürüyor. Etkin vatandaş olan bir köylü bu sorunla ilgili ne yapabilir?", "Sorunu muhtar aracılığıyla ilgili kurumlara iletip taşımalı eğitim talep etmek", ["Çocukların okula gitmesini engellemek", "Hiçbir şey yapmamak", "Okulu kapattırmak"], "Etkin vatandaş sorunları yetkililere iletip çözüm arar."),
   q("Okul meclisi seçimlerinde adayların sınıflara girip projelerini anlatması, öğrencilerin de soru sorması demokrasinin hangi özelliğiyle ilgilidir?", "Seçmenlerin bilinçli oy kullanması için bilgi edinmesi", ["Seçimlerin gizli yapılmaması", "Adayların tek başına karar vermesi", "Oyların satın alınması"], "Bilinçli seçmen adayları tanıyarak oy verir."),
   q("Çocuk Hakları Sözleşmesi'ne göre bir çocuğun görüşünü açıklama hakkı vardır. Bu hak hangi sorumluluğu da beraberinde getirir?", "Görüşünü saygılı bir dille açıklamak ve başkalarını dinlemek", ["Başkalarını susturmak", "Bağırarak konuşmak", "Yalnızca kendi görüşünü doğru kabul etmek"], "Düşünce özgürlüğü saygıyla kullanılır."),
   q("Cumhuriyetin ilanı ile birlikte devlet başkanının seçimle belirlenmeye başlanması, önceki dönemden en önemli farkı nedir?", "Yönetimin babadan oğula geçmemesi ve halkın iradesine dayanması", ["Yönetimin tek bir ailede kalması", "Seçimlerin kaldırılması", "Halkın yönetimden çekilmesi"], "Saltanatta yönetim babadan oğula geçerdi; cumhuriyette seçimle belirlenir."),
   q("Bir vatandaş, şikâyetine kamu kurumundan cevap alamıyor. Haklarını kullanabileceği en uygun yol hangisidir?", "Kamu Denetçiliği Kurumu'na başvurmak", ["Kurumun önünde kavga çıkarmak", "Vergisini ödememek", "Hiçbir şey yapmamak"], "Kamu Denetçiliği Kurumu bu tür şikâyetleri inceler."),
   q("Bir öğrenci “Kurallar özgürlüğü kısıtlar, kuralsız yaşamak daha iyidir.” diyor. Bu düşünceye en uygun cevap hangisidir?", "Kurallar herkesin haklarını korur; kuralsız ortamda güçlü olan diğerlerinin hakkını çiğneyebilir.", ["Doğrudur; kuralların hiçbir faydası yoktur.", "Doğrudur; herkes istediğini yapmalıdır.", "Kurallar yalnızca yetişkinler içindir."], "Kurallar ortak yaşamı ve hakları güvence altına alır."),
   q("Okul meclisi, kantin fiyatları için öğrenci anketi yaparak okul yönetimine öneri sunuyor. Bu süreç demokrasinin hangi iki özelliğini gösterir?", "Katılım ve temsil", ["Baskı ve zorlama", "Kayıtsızlık ve ilgisizlik", "Tek kişilik yönetim"], "Öğrenciler görüş bildirerek katılır, meclis onları temsil eder."),
   q("Bir ülkede seçimlerin düzenli yapılması, basının özgür olması ve herkesin eşit oy hakkına sahip olması neyin göstergesidir?", "Demokrasinin işlediğinin", ["Krallığın güçlendiğinin", "Halkın yönetimden uzaklaştığının", "Hakların kısıtlandığının"], "Bunlar demokratik yönetimin temel şartlarıdır."),
   oncul_s(SU), oncul_s(SU, 4), k2_kurum,
  ], 20, tavan=3),
}
