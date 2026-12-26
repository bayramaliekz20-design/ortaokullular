# 6. sınıf Türkçe · 2. ünite: Bağımsızlık Yolu
# K1 Söz sanatları · K2 Sıfatlar
K = {}

# ---------------- K1 Söz sanatları ----------------
SAN = [("Ninemin saçları pamuk gibi beyazdı.", "Benzetme"), ("Öğretmenimiz bir anne kadar şefkatliydi.", "Benzetme"), ("Göl, sabah güneşinde ayna gibi parlıyordu.", "Benzetme"),
       ("Yaşlı çobanın elleri taş gibi sertti.", "Benzetme"), ("Dedem çınar kadar güçlü ve dimdikti.", "Benzetme"), ("Kardeşimin yanakları elma gibi kıpkırmızı olmuştu.", "Benzetme"),
       ("Kız ceylan gibi sekerek koştu.", "Benzetme"),
       ("Güneş, sabah bize sıcacık gülümsedi.", "Kişileştirme"), ("Rüzgâr pencereyi öfkeyle tıklattı.", "Kişileştirme"), ("Yorgun sokak lambaları sabahı bekliyordu.", "Kişileştirme"),
       ("Bahar, dalları tatlı uykusundan uyandırdı.", "Kişileştirme"), ("Bayrak göklerde gururla dalgalandı.", "Kişileştirme"),
       ("Eski ev, yıllardır sahiplerinin dönmesini özlemle bekliyor.", "Kişileştirme"),
       ("Bu çantaya bütün dünyayı sığdırmışsın.", "Abartma"), ("Seni bin yıldır bu kapıda bekliyorum.", "Abartma"), ("Gözyaşları sel olup sokakları doldurdu.", "Abartma"),
       ("Öyle bağırdı ki sesi yedi kat göğe ulaştı.", "Abartma"), ("Bunu sana bir milyon kez söyledim.", "Abartma"), ("Sınavdan önce öyle çalıştı ki kitapların sayfaları eridi.", "Abartma"),
       ("Hem ağlıyor hem gülüyordu.", "Zıtlık (tezat)"), ("Zengin de yoksul da bu bayramı aynı coşkuyla kutladı.", "Zıtlık (tezat)"), ("Karanlığın ortasında küçük bir aydınlık belirdi.", "Zıtlık (tezat)"),
       ("Az konuşur, çok iş yapardı.", "Zıtlık (tezat)"), ("Gençler de yaşlılar da meydanı doldurdu.", "Zıtlık (tezat)"), ("Acıyı da tatlıyı da birlikte paylaştık.", "Zıtlık (tezat)")]
SAN_K = ["Benzetme", "Kişileştirme", "Abartma", "Zıtlık (tezat)"]
KON = [("Toprak fısıldadı: “Beni koruyun, ben sizin yurdunuzum.”", "Konuşturma"), ("Serçe kanadını çırpıp “Bu dal benim evim!” dedi.", "Konuşturma"),
       ("Yaşlı çınar çocuklara seslendi: “Gölgemde dinlenin.”", "Konuşturma"), ("Kalem defterine “Bugün seni güzel yazılarla dolduracağım.” dedi.", "Konuşturma"),
       ("Bulutlar gökyüzünde pamuk yığınları gibi duruyordu.", "Benzetme"), ("Sokak lambası yorgun yorgun göz kırpıyordu.", "Kişileştirme"), ("Aylardır bir lokma bile yemedim.", "Abartma")]
F1 = [("Benzetme", "Bir varlığı bir yönüyle daha güçlü bir varlığa benzetme"), ("Kişileştirme", "İnsan dışındaki varlıklara insana özgü özellikler verme"),
      ("Konuşturma", "İnsan dışındaki varlıkları konuşturma"), ("Abartma", "Bir şeyi olduğundan çok büyük ya da çok küçük gösterme"), ("Zıtlık (tezat)", "Zıt kavramları bir arada kullanma")]
BYON = [("Ninemin saçları pamuk gibi beyazdı.", "Beyazlık"), ("Göl ayna gibi parlıyordu.", "Parlaklık"), ("Çobanın elleri taş gibi sertti.", "Sertlik"), ("Atlet ok gibi fırladı.", "Hız"),
        ("Çocuk tilki gibi kurnazdı.", "Kurnazlık"), ("Bu pasta bal gibi tatlı olmuş.", "Tatlılık"), ("Dedem çınar kadar güçlüydü.", "Güç")]
def byon_s(R):
    c, d = R.choice(_bos(BYON, lambda e: ('by', e[0]))); KUL.add(('by', c))
    return q(f"“{c}” cümlesindeki benzetmenin benzetme yönü hangisidir?", d, sec(R, d, [y for _, y in BYON if y != d] + ["Renk", "Büyüklük"]), f"Benzetme yönü, iki varlık arasındaki ortak özelliktir: {d.lower()}.")
S1 = [("Benzetmede “gibi” sözcüğünü kullanmak zorunludur.", False, "“Kız ceylandı.” gibi gibi'siz benzetme de olur"), ("Konuşturmanın olduğu yerde kişileştirme de vardır.", True, ""),
      ("Abartmada bir şey olduğundan çok büyük ya da küçük gösterilir.", True, ""), ("Zıtlık sanatında birbirine zıt kavramlar bir arada kullanılır.", True, ""),
      ("Kişileştirmede bir varlık kendinden daha güçlü bir varlığa benzetilir.", False, "bu benzetmedir"), ("Söz sanatları anlatımı daha etkili kılar.", True, ""),
      ("“Güneş bize gülümsedi.” cümlesinde kişileştirme vardır.", True, ""), ("“Seni bin yıldır bekliyorum.” cümlesinde zıtlık vardır.", False, "abartma vardır"),
      ("Millî Mücadele şiirlerinde sıkça vatan sevgisi ve fedakârlık işlenir.", True, ""), ("Benzetmede benzetilen varlık, benzeyenden daha zayıf olmalıdır.", False, "daha güçlü olmalıdır")]
K1_K = L([
 ("“Kağnılar dağ yollarında <b>inledi</b>.” dizesinde kağnılara hangi özellik verilmiştir?", "İnsana özgü inleme", ["Hayvana özgü hız", "Bitkiye özgü büyüme", "Hiçbir özellik verilmemiştir"], "İnlemek insana özgüdür; kişileştirme yapılmıştır."),
 ("Hangi cümlede benzetme yapılmıştır?", "Su buz gibi soğuktu.", ["Su soğuktu.", "Suyu içtim.", "Su bitmişti."], "Suyun soğukluğu buza benzetilmiştir."),
 ("Hangi cümlede konuşturma vardır?", "Kedi “Bana da süt ver!” dedi.", ["Kedi süt içti.", "Kedi miyavladı.", "Kedi uyuyordu."], "Kediye insan gibi konuşma özelliği verilmiştir."),
])
K1_Z = L([
 ("“Kız ceylandı.” cümlesinde “gibi” sözcüğü olmadığı hâlde hangi söz sanatı vardır?", "Benzetme", ["Zıtlık", "Abartma", "Konuşturma"], "Benzetme sözcüğü kullanılmadan da benzetme yapılabilir."),
 ("“Dağlar sırtında taşıdı cephanemizi” dizesinde hangi söz sanatı vardır?", "Kişileştirme", ["Zıtlık", "Konuşturma", "Benzetme"], "Sırtında yük taşımak insana özgüdür."),
 ("Millî Mücadele'yi anlatan bir şiirde en çok hangi duyguların işlenmesi beklenir?", "Vatan sevgisi, fedakârlık, umut", ["Kıskançlık ve öfke", "Bencillik ve tembellik", "Hayal kırıklığı ve umutsuzluk"], "Bu şiirlerde kahramanlık ve fedakârlık öne çıkar."),
])
K1_C = L([
 ("“Toprak fısıldadı kulağıma: / ‘Ey yiğit, unutma beni!’ / Ağlayan analar güldü / Bayram geldi yurdumuza” dizelerinde hangi söz sanatı yoktur?", "Benzetme", ["Konuşturma", "Kişileştirme", "Zıtlık"], "Toprak konuşturulmuş (konuşturma + kişileştirme), ağlayan–güldü zıtlıktır; benzetme yoktur."),
 ("“Kağnılar inledi dağ yolunda / Dağlar taşıdı yükünü omzunda” dizelerinde hangi söz sanatı iki kez kullanılmıştır?", "Kişileştirme", ["Benzetme", "Abartma", "Zıtlık"], "Kağnının inlemesi ve dağların omuzda yük taşıması kişileştirmedir."),
 ("Aşağıdaki cümlelerin hangisinde hem benzetme hem abartma vardır?", "Aslan gibi kükreyince sesi bütün dağları titretti.", ["Aslan gibi güçlüydü.", "Sesi bütün dağları titretti.", "Dağlar ona gülümsedi."], "“Aslan gibi” benzetme, sesin dağları titretmesi abartmadır."),
 ("“Bir gün ışığın karanlığı yeneceğine inanıyorduk.” cümlesinde hangi söz sanatı öne çıkar?", "Zıtlık", ["Konuşturma", "Benzetme", "Abartma"], "Işık ve karanlık zıt kavramlardır."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(SAN, ["“{x}” cümlesinde hangi söz sanatı vardır?"], SAN_K), tanim_s(F1, ["“{t}” Bu tanım hangi söz sanatına aittir?"]), dogru_s(S1, DS("Söz sanatları"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(SAN, ["“{x}” cümlesinde öne çıkan söz sanatı hangisidir?"], SAN_K, ad='tur2'), byon_s, bul_s(SAN, ["Hangi cümlede {k} sanatı vardır?"], {"Benzetme": "benzetme", "Kişileştirme": "kişileştirme", "Abartma": "abartma", "Zıtlık (tezat)": "zıtlık"}),
                     kavram_s(F1, ["“{k}” sanatı için hangisi doğrudur?"]), dogru_s(S1, YS("Söz sanatları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(SAN, ["Hangi cümlede {k} sanatı yoktur?"], {"Benzetme": "benzetme", "Kişileştirme": "kişileştirme", "Abartma": "abartma", "Zıtlık (tezat)": "zıtlık"}, degil=True, ad='buld'),
                        bul_s(KON, ["Hangi cümlede {k} vardır?"], {"Konuşturma": "konuşturma sanatı"}, cevap=["Konuşturma"], ad='bulk'), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Sıfatlar ----------------
SIF = [("<b>Cesur</b> askerler cepheye koştu.", "Niteleme sıfatı"), ("<b>Kırmızı</b> elmayı kardeşime verdim.", "Niteleme sıfatı"), ("<b>Eski</b> bayrağı özenle katladı.", "Niteleme sıfatı"),
       ("<b>Yorgun</b> atlar ağır ağır yürüyordu.", "Niteleme sıfatı"), ("<b>Geniş</b> ovada sürüler otluyordu.", "Niteleme sıfatı"),
       ("<b>Şu</b> tepede bir bayrak dalgalanıyor.", "İşaret sıfatı"), ("<b>Bu</b> topraklar çok bereketli.", "İşaret sıfatı"), ("<b>O</b> kitabı bana verir misin?", "İşaret sıfatı"),
       ("<b>Öteki</b> sıraya otur.", "İşaret sıfatı"), ("<b>Bu</b> mektubu dedem yazmış.", "İşaret sıfatı"),
       ("<b>Üç</b> gün boyunca yağmur yağdı.", "Sayı sıfatı"), ("<b>Birinci</b> sıradaki öğrenci ayağa kalktı.", "Sayı sıfatı"), ("Fırından <b>yarım</b> ekmek aldım.", "Sayı sıfatı"),
       ("Öğrencilere <b>beşer</b> kalem dağıttık.", "Sayı sıfatı"), ("<b>İkinci</b> katta oturuyoruz.", "Sayı sıfatı"),
       ("<b>Bazı</b> insanlar sabah erken kalkar.", "Belgisiz sıfat"), ("Tatilde <b>birkaç</b> kitap okudum.", "Belgisiz sıfat"), ("<b>Her</b> sabah bayrak töreni yapılır.", "Belgisiz sıfat"),
       ("Sınavda <b>hiçbir</b> soru boş kalmadı.", "Belgisiz sıfat"), ("Törene <b>çok</b> insan katıldı.", "Belgisiz sıfat"),
       ("<b>Hangi</b> yoldan gidelim?", "Soru sıfatı"), ("Toplantıya <b>kaç</b> kişi geldi?", "Soru sıfatı"), ("<b>Nasıl</b> bir oyun oynadınız?", "Soru sıfatı"),
       ("<b>Kaçıncı</b> sırada oturuyorsun?", "Soru sıfatı")]
SIF_K = ["Niteleme sıfatı", "İşaret sıfatı", "Sayı sıfatı", "Belgisiz sıfat", "Soru sıfatı"]
SAYT = [("<b>Üç</b> gün", "Asıl sayı sıfatı"), ("<b>yedi</b> renk", "Asıl sayı sıfatı"), ("<b>yüz</b> kişi", "Asıl sayı sıfatı"), ("<b>birinci</b> sıra", "Sıra sayı sıfatı"),
        ("<b>beşinci</b> kat", "Sıra sayı sıfatı"), ("<b>onuncu</b> yıl", "Sıra sayı sıfatı"), ("<b>yarım</b> ekmek", "Kesir sayı sıfatı"), ("<b>üçte bir</b> pasta", "Kesir sayı sıfatı"),
        ("<b>çeyrek</b> saat", "Kesir sayı sıfatı"), ("<b>beşer</b> kalem", "Üleştirme sayı sıfatı"), ("<b>ikişer</b> elma", "Üleştirme sayı sıfatı"), ("<b>onar</b> lira", "Üleştirme sayı sıfatı")]
SZ = [("<b>Bu</b> ev çok güzel.", "Sıfat"), ("<b>Şu</b> kalemi uzatır mısın?", "Sıfat"), ("<b>Bazı</b> öğrenciler geç kaldı.", "Sıfat"), ("<b>Hangi</b> kitabı okudun?", "Sıfat"),
      ("<b>O</b> çocuk çok çalışkan.", "Sıfat"),
      ("<b>Bu</b> çok güzel.", "Sıfat değil (zamir)"), ("<b>Şunu</b> uzatır mısın?", "Sıfat değil (zamir)"), ("<b>Bazıları</b> geç kaldı.", "Sıfat değil (zamir)"),
      ("<b>Hangisini</b> okudun?", "Sıfat değil (zamir)"), ("<b>O</b> çok çalışkan.", "Sıfat değil (zamir)")]
ADL = [("<b>Yaşlılara</b> otobüste yer verin.", "Adlaşmış sıfat"), ("<b>Gençler</b> cepheye koştu.", "Adlaşmış sıfat"), ("<b>Çalışkanlar</b> her zaman kazanır.", "Adlaşmış sıfat"),
       ("<b>Büyükler</b> bize hep öğüt verir.", "Adlaşmış sıfat"), ("<b>Yaşlı</b> adama otobüste yer verdim.", "Sıfat"), ("<b>Genç</b> askerler cepheye koştu.", "Sıfat"),
       ("<b>Çalışkan</b> öğrenciler ödül aldı.", "Sıfat"), ("<b>Büyük</b> ağabeyim bize öğüt verdi.", "Sıfat")]
F2 = [("Sıfat", "İsmin önüne gelerek onu niteleyen ya da belirten sözcük"), ("Niteleme sıfatı", "İsmin nasıl olduğunu bildiren sıfat"), ("İşaret sıfatı", "İsmi işaret yoluyla belirten sıfat"),
      ("Belgisiz sıfat", "İsmi, sayısını kesin olarak belirtmeden gösteren sıfat"), ("Soru sıfatı", "İsmi soru yoluyla belirten sıfat"), ("Adlaşmış sıfat", "Nitelediği isim düşünce ismin görevini üstlenen sıfat"),
      ("Sıfat tamlaması", "Sıfat ile ismin oluşturduğu söz grubu")]
S2 = [("Sıfatlar isimlerden önce gelir.", True, ""), ("“Şu güzel.” cümlesinde “şu” işaret sıfatıdır.", False, "ardından isim gelmediği için zamirdir"), ("“Mavi defter” bir niteleme sıfatı içerir.", True, ""),
      ("“Beşer” bir üleştirme sayı sıfatıdır.", True, ""), ("Belgisiz sıfatlar sayıyı kesin olarak bildirir.", False, "kesin olarak bildirmez"), ("“Kaç” sözcüğü isimden önce gelirse soru sıfatıdır.", True, ""),
      ("Niteleme sıfatları “nasıl?” sorusuna cevap verir.", True, ""), ("Adlaşmış sıfatlar cümlede ismin görevini üstlenir.", True, ""), ("“Birinci” sözcüğü asıl sayı sıfatıdır.", False, "sıra sayı sıfatıdır"),
      ("İşaret sıfatları “hangi?” sorusuna cevap verir.", True, ""), ("“Her” sözcüğü bir niteleme sıfatıdır.", False, "belgisiz sıfattır")]
K2_K = L([
 ("Sıfatlar ismin neresinde bulunur?", "Önünde", ["Sonunda", "Ortasında", "Bulunmaz"], "Sıfat ismin önüne gelir: güzel ev."),
 ("“<b>Yeşil</b> yapraklar rüzgârda sallandı.” cümlesindeki sıfat hangi soruya cevap verir?", "Nasıl?", ["Kaç?", "Hangi?", "Kaçıncı?"], "Yeşil yapraklar: nasıl yapraklar? Niteleme sıfatı."),
 ("Hangisi sıfat tamlamasıdır?", "sıcak çorba", ["çorbanın tadı", "çorba kâsesi", "çorbayı iç"], "Sıfat + isim: sıcak çorba."),
])
K2_Z = L([
 ("“İki kardeş, her gün aynı yoldan okula gidiyordu.” cümlesinde kaç sıfat vardır?", "3", ["1", "2", "4"], "İki (sayı), her (belgisiz), aynı (belgisiz) sıfattır."),
 ("Hangi cümlede adlaşmış sıfat vardır?", "Akıllılar sorunu hemen çözdü.", ["Akıllı çocuk sorunu çözdü.", "Sorun çok akıllıcaydı.", "Akıl her şeyin başıdır."], "Akıllı (insanlar) → akıllılar; isim düşmüş, sıfat isimleşmiştir."),
 ("“Bu yıl okulumuza <b>yüz</b> yeni öğrenci geldi.” cümlesinde koyu yazılan sıfat hangisidir?", "Asıl sayı sıfatı", ["Sıra sayı sıfatı", "Belgisiz sıfat", "Niteleme sıfatı"], "Yüz kesin sayıyı bildiren asıl sayı sıfatıdır."),
])
K2_C = L([
 ("“Bu güzel bahçedeki birkaç yaşlı ağaç, kaç yıldır buradaydı?” cümlesinde hangi sıfat türü yoktur?", "Sayı sıfatı", ["İşaret sıfatı", "Belgisiz sıfat", "Soru sıfatı"], "Bu (işaret), güzel/yaşlı (niteleme), birkaç (belgisiz), kaç (soru); sayı sıfatı yok."),
 ("I. Bu bizim evimiz.<br>II. Bu ev bizim.<br>III. Şunu bana ver.<br>IV. Şu kitabı bana ver.<br>Hangi cümlelerde işaret sözcükleri sıfat görevindedir?", "II ve IV", ["I ve III", "I ve II", "III ve IV"], "Ardından isim gelenler (bu ev, şu kitap) sıfattır."),
 ("“Cesurlar korkmaz, korkaklar ise hiçbir zaman zafer kazanamaz.” cümlesindeki “cesurlar” ve “korkaklar” sözcükleri için hangisi doğrudur?", "İkisi de adlaşmış sıfattır.", ["İkisi de niteleme sıfatıdır.", "İkisi de belgisiz sıfattır.", "Biri özel isim, biri sıfattır."], "Cesur/korkak insanlar → isim düşmüş."),
])
K[2] = {
 'kolay': uret(K2_K + [tur_s(SIF, ["“{x}” cümlesinde koyu yazılan sözcük hangi sıfat türündendir?"], SIF_K), tanim_s(F2, bol=(0, 5)), dogru_s(S2, DS("Sıfatlar"))], 15, tavan=4),
 'zor': uret(K2_Z + [tur_s(SAYT, ["“{x}” örneğindeki koyu yazılan sıfat hangi türdür?"], ["Asıl sayı sıfatı", "Sıra sayı sıfatı", "Kesir sayı sıfatı", "Üleştirme sayı sıfatı"]),
                     bul_s(SIF, ["Hangi cümlede {k} vardır?"], {k: kucuk1(k) for k in SIF_K}), tur_s(ADL, ["“{x}” cümlesinde koyu yazılan sözcük nasıl kullanılmıştır?"], ["Adlaşmış sıfat", "Sıfat", "Zamir", "Özel isim"]),
                     kavram_s(F2, bol=(4, None)), dogru_s(S2, YS("Sıfatlar"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [tur_s(SZ, ["“{x}” cümlesinde koyu yazılan sözcüğün görevi nedir?"], ["Sıfat", "Sıfat değil (zamir)", "Edat", "Bağlaç"]),
                        bul_s(SIF, ["Hangi cümlede {k} yoktur?"], {k: kucuk1(k) for k in SIF_K}, degil=True, ad='buld'), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Ay, gece boyunca bize göz kırptı.” cümlesinde hangi söz sanatı vardır?", "Kişileştirme", ["Benzetme", "Zıtlık", "Abartma"], "Göz kırpmak insana özgüdür."),
   ("“<b>Yüksek</b> dağlar karla kaplıydı.” cümlesindeki sıfat türü hangisidir?", "Niteleme sıfatı", ["Sayı sıfatı", "İşaret sıfatı", "Soru sıfatı"], "Yüksek dağlar: nasıl dağlar?"),
   ("Hangisi bir abartma örneğidir?", "Dünyalar kadar ödevim var.", ["Biraz ödevim var.", "Ödevimi bitirdim.", "Ödevim kolaydı."], "Ödevin çokluğu aşırı büyütülmüştür."),
   ("“<b>Hangi</b> şehirde doğdun?” cümlesindeki sıfat hangisidir?", "Soru sıfatı", ["İşaret sıfatı", "Belgisiz sıfat", "Niteleme sıfatı"], "Hangi şehir: soru yoluyla belirtme."),
   ("Zıt kavramların bir arada kullanılmasına ne denir?", "Zıtlık (tezat)", ["Benzetme", "Abartma", "Kişileştirme"], "Zıtlık sanatı."),
   ("“<b>Birkaç</b> arkadaşımla sinemaya gittim.” cümlesindeki sıfat türü hangisidir?", "Belgisiz sıfat", ["Sayı sıfatı", "Niteleme sıfatı", "Soru sıfatı"], "Birkaç kesin sayı bildirmez."),
   ("Benzetmede en sık kullanılan sözcükler hangileridir?", "gibi, kadar", ["ve, ile", "ama, fakat", "için, diye"], "Benzetme edatları: gibi, kadar, sanki."),
   ("“Şu dağın ardında bir köy var.” cümlesinde işaret sıfatı hangisidir?", "Şu", ["dağın", "ardında", "köy"], "Şu dağ: hangi dağ? İşaret sıfatı."),
   ("Hangi cümlede kişileştirme yoktur?", "Ağaçların yaprakları sarardı.", ["Ağaçlar rüzgârla dans etti.", "Ağaçlar kışın uyudu.", "Ağaçlar bize el salladı."], "Yaprakların sararması doğal bir olaydır."),
   ("“<b>Dördüncü</b> sınıfta okuyorum.” cümlesindeki sıfat türü hangisidir?", "Sıra sayı sıfatı", ["Asıl sayı sıfatı", "Kesir sayı sıfatı", "Üleştirme sayı sıfatı"], "-ıncı ekiyle sıra bildirir."),
   ("“Kızın gözleri yıldızlar gibi ışıldıyordu.” cümlesinde gözler neye benzetilmiştir?", "Yıldızlara", ["Kıza", "Işığa", "Geceye"], "Benzetilen: yıldızlar."),
   ("Hangisi soru sıfatı değildir?", "Bu", ["Hangi", "Kaç", "Nasıl"], "“Bu” işaret sıfatıdır."),
 ]) + [tur_s(SAN, ["“{x}” cümlesindeki söz sanatı hangisidir?"], SAN_K, ad='turU'), tur_s(SIF, ["“{x}” cümlesinde koyu yazılan sıfatın türü nedir?"], SIF_K, ad='turU'), dogru_s(SU, DS("Söz sanatları ve sıfatlar"))], 20, tavan=3),
 'zor': uret(L([
   ("“Her sabah aynı yoldan geçen yaşlı adam, bu sabah üç çocuğa ikişer simit aldı.” cümlesinde hangi sıfat türü yoktur?", "Soru sıfatı", ["Belgisiz sıfat", "İşaret sıfatı", "Sayı sıfatı"], "Her/aynı (belgisiz), yaşlı (niteleme), bu (işaret), üç/ikişer (sayı); soru sıfatı yok."),
   ("“Bayrağım, şehitlerin kanıyla boyanmış bir gül gibi göklerde gururla dalgalandı.” cümlesinde hangi söz sanatları vardır?", "Benzetme ve kişileştirme", ["Abartma ve zıtlık", "Konuşturma ve zıtlık", "Yalnızca abartma"], "Gül gibi (benzetme), gururlanmak insana özgü (kişileştirme)."),
   ("“Yarım kalan ödevlerini tamamla.” cümlesindeki “yarım” sözcüğü hangi sayı sıfatıdır?", "Kesir sayı sıfatı", ["Asıl sayı sıfatı", "Sıra sayı sıfatı", "Üleştirme sayı sıfatı"], "Yarım bir bütünün parçasını bildirir."),
   ("Hangi cümlede “o” sözcüğü sıfat olarak kullanılmıştır?", "O ağacın altında oturduk.", ["O çok güzel şarkı söyler.", "O, yarın gelecek.", "Kitabı o getirdi."], "O ağaç: ardından isim geldiği için sıfattır."),
   ("“Gökyüzü ağlıyor, toprak gülüyordu.” cümlesinde hangi söz sanatları bir aradadır?", "Kişileştirme ve zıtlık", ["Benzetme ve abartma", "Konuşturma ve benzetme", "Yalnızca benzetme"], "Ağlamak/gülmek insana özgü (kişileştirme) ve zıt anlamlı (zıtlık)."),
   ("“Kaç” sözcüğü hangi cümlede sıfat değildir?", "Bu kitabın fiyatı kaç?", ["Kaç yaşındasın?", "Kaç kitap okudun?", "Kaç kişi geliyor?"], "“Fiyatı kaç?” cümlesinde “kaç”tan sonra isim gelmez."),
   ("“Askerler ateş içinde bir yıl değil, bin yıl savaştı sanki.” cümlesinde hangi söz sanatı vardır?", "Abartma", ["Kişileştirme", "Konuşturma", "Zıtlık"], "Bin yıl abartmadır."),
 ]) + [tur_s(SAYT, ["“{x}” örneğinde koyu yazılan sözcük hangi sayı sıfatıdır?"], ["Asıl sayı sıfatı", "Sıra sayı sıfatı", "Kesir sayı sıfatı", "Üleştirme sayı sıfatı"], ad='turU'), byon_s,
       bul_s(SAN, ["Hangi cümlede {k} yapılmıştır?"], {"Benzetme": "benzetme", "Kişileştirme": "kişileştirme", "Abartma": "abartma", "Zıtlık (tezat)": "zıtlık"}, ad='bulU'),
       tur_s(ADL, ["“{x}” cümlesindeki koyu yazılan sözcük için hangisi doğrudur?"], ["Adlaşmış sıfat", "Sıfat", "Zamir", "Özel isim"], ad='turU'), dogru_s(SU, YS("Söz sanatları ve sıfatlar"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("“Yüz yıllık çınar, dallarını uzatıp ‘Gelin çocuklar!’ dedi; gölgesi bir deniz kadar genişti.” cümlesinde hangi söz sanatı yoktur?", "Zıtlık", ["Konuşturma", "Benzetme", "Abartma"], "Çınar konuşur (konuşturma), gölge deniz kadar (benzetme + abartma); zıtlık yok."),
   ("“Bazı insanlar, iki gün çalışıp üç gün dinlenir.” cümlesindeki sıfatlarla ilgili hangisi doğrudur?", "Bir belgisiz, iki asıl sayı sıfatı vardır.", ["İki belgisiz, bir sayı sıfatı vardır.", "Üçü de sayı sıfatıdır.", "Sıfat yoktur."], "Bazı (belgisiz), iki ve üç (asıl sayı)."),
   ("I. Her öğrenci kendi sırasını temizledi.<br>II. Herkes kendi sırasını temizledi.<br>III. Hiçbir soru zor değildi.<br>IV. Hiçbiri zor değildi.<br>Hangi cümlelerde belgisiz sıfat vardır?", "I ve III", ["II ve IV", "I ve II", "III ve IV"], "Her öğrenci, hiçbir soru: ardından isim gelir. Herkes, hiçbiri zamirdir."),
   ("“Sen yüreği yanan bir anasın, bu yurt senin yaralı bağrındır.” cümlesinde hangi söz sanatı vardır?", "Benzetme", ["Konuşturma", "Zıtlık", "Abartma"], "Yurt bir annenin bağrına benzetilmiştir; gibi'siz benzetme."),
   ("Bir öğretmen “Benzetmede dört öge bulunur.” diyerek “Kar gibi beyaz örtü” örneğini veriyor. Bu örnekte hangi öge yoktur?", "Dört ögenin tamamı vardır.", ["Benzetme yönü", "Benzetme edatı", "Benzeyen"], "Benzeyen: örtü, benzetilen: kar, yön: beyazlık, edat: gibi."),
 ]) + [tur_s(SZ, ["“{x}” cümlesinde koyu yazılan sözcük sıfat mıdır?"], ["Sıfat", "Sıfat değil (zamir)", "Edat", "Bağlaç"], ad='turU'),
       bul_s(KON, ["Hangi cümlede {k} kullanılmıştır?"], {"Konuşturma": "konuşturma sanatı"}, cevap=["Konuşturma"], ad='bulUk'),
       bul_s(SIF, ["Hangi cümlede {k} kullanılmamıştır?"], {k: kucuk1(k) for k in SIF_K}, degil=True, ad='bulUd'), oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
