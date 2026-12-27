# 7. sınıf Fen Bilimleri · 1. ünite: Uzay Çağı
# K1 Uzay teknolojileri ve uzay kirliliği · K2 Yıldızlar, galaksiler ve evren
K = {}

# ---------------- K1 Uzay teknolojileri ----------------
F1 = [("Yapay uydu", "Dünya çevresinde belirli bir yörüngede dolanmak üzere insanlarca fırlatılan araç"), ("Uzay mekiği", "Astronot ve yük taşıyabilen, tekrar kullanılabilir uzay aracı"),
      ("Uzay istasyonu", "Uzayda uzun süre kalınarak bilimsel araştırma yapılan yapı"), ("Uzay sondası", "Gezegen ve diğer gök cisimlerini incelemek için gönderilen insansız araç"),
      ("Gezgin (rover)", "Bir gezegenin ya da uydunun yüzeyinde hareket ederek inceleme yapan araç"), ("Roket", "Yakıtını yakarak oluşan gazların itmesiyle uzaya çıkabilen araç"),
      ("Teleskop", "Uzaktaki cisimlerden gelen ışığı toplayarak daha net ve büyük görmemizi sağlayan araç"), ("Uzay kirliliği", "Görevini tamamlamış uydu, roket parçası gibi cisimlerin uzayda birikmesi"),
      ("Uzay giysisi", "Astronotları basınç farkı, sıcaklık ve zararlı ışınlardan koruyan özel kıyafet"), ("Gözlemevi", "Gök cisimlerinin büyük teleskoplarla incelendiği bilimsel kuruluş")]
G1 = {"mercekli teleskop": ["Işığı ince kenarlı merceklerle toplar.", "İlk teleskoplardan Galileo'nun kullandığı türdür.", "Işık merceğin içinden geçerek kırılır."],
      "aynalı teleskop": ["Işığı çukur aynayla toplayıp yansıtır.", "Newton'un geliştirdiği türdür.", "Büyük çaplı yapılabildiği için uzak gök cisimlerini görmeye uygundur."],
      "uzay teleskobu": ["Atmosferin bozucu etkisinden kurtulmak için uzaya yerleştirilmiştir.", "Hubble ve James Webb bu türe örnektir.", "Dünya çevresinde ya da uzayda belirli bir noktada konumlanır."]}
UY = {"uzay teknolojilerinin günlük yaşama katkısı": ["GPS ile yön ve konum bulma", "Hava durumu tahmini", "Televizyon yayınlarının iletilmesi", "Hafızalı yatak ve yastık (bellekli köpük)", "Su arıtma sistemleri", "Kablosuz aletler ve dijital fotoğraf algılayıcıları"],
      "uzay kirliliğini azaltma önlemi": ["Görevi biten uyduları atmosfere düşürüp yakmak", "Uyduları 'mezarlık yörüngesine' taşımak", "Uzay çöplerini yakalayan ağ ve robot kollar geliştirmek", "Tekrar kullanılabilir roketler üretmek", "Uzay çöplerini sürekli izleyip kayıt altına almak", "Yeni uydu fırlatırken çöp oluşturmayacak tasarımlar yapmak"]}
S1 = [("Yapay uydular haberleşme, hava durumu ve konum belirleme için kullanılır.", True, ""), ("Uzay çöpleri çalışan uydulara ve istasyonlara çarparak zarar verebilir.", True, ""),
      ("Uzay teleskopları atmosferin bozucu etkisinden etkilenmez.", True, ""), ("Aynalı teleskoplar ışığı mercekle kırarak toplar.", False, "çukur aynayla yansıtarak toplar"),
      ("Uzay sondaları genellikle insanlı araçlardır.", False, "insansızdır"), ("Uzay çöpleri çok yüksek hızla hareket ettiği için küçük parçalar bile tehlikelidir.", True, ""),
      ("Türksat bir iletişim uydusudur.", True, ""), ("Uzay kirliliği yalnızca Dünya'nın yüzeyini etkiler.", False, "uzaydaki araçları ve yörüngeleri etkiler"),
      ("Göktürk uyduları yer gözlem amaçlıdır.", True, ""), ("Uzay istasyonunda astronotlar aylarca kalabilir.", True, ""),
      ("Teleskopların çapı büyüdükçe daha az ışık toplanır.", False, "daha fazla ışık toplanır"), ("Mercekli teleskopları ilk kullananlardan biri Galileo'dur.", True, "")]
K1_K = L([("Ay'a ilk ayak basan insanları taşıyan uzay programı hangisidir?", "Apollo", ["Hubble", "Türksat", "Göktürk"], "Apollo 11 ile 1969'da Ay'a inildi."),
          ("Dünya çevresinde dolanan, yapay olarak üretilmiş araçlara ne ad verilir?", "Yapay uydu", ["Gezegen", "Kuyruklu yıldız", "Doğal uydu"], "Ay doğal, Türksat ise yapay uydudur.")])
K1_Z = L([("Uzay teleskoplarının yeryüzündeki teleskoplara göre en önemli üstünlüğü nedir?", "Atmosferin bulanıklaştırıcı etkisinden etkilenmemeleri", ["Daha ucuz olmaları", "Kolay tamir edilmeleri", "Yalnızca gece çalışmaları"], "Atmosfer ışığı saçar ve bozar."),
          ("Büyük gözlemevleri neden genellikle yüksek dağların tepesine kurulur?", "Atmosferin ince, havanın açık ve ışık kirliliğinin az olması için", ["Daha soğuk olduğu için teleskop büyür.", "Yıldızlara daha yakın olmak için", "Rüzgârdan korunmak için"], "Yükseklik ve uzaklık gözlemi kolaylaştırır.")])
K1_C = L([("Birkaç milimetrelik bir uzay çöpü bile bir uyduya ciddi zarar verebilir. Bunun temel nedeni nedir?", "Uzay çöplerinin çok büyük hızlarla hareket etmesi", ["Uzay çöplerinin radyoaktif olması", "Uyduların camdan yapılması", "Uzayda yer çekimi olmaması"], "Saniyede kilometrelerce hızla çarpan küçük parça büyük enerji taşır."),
          ("Bir uydunun görev süresi bittiğinde uzay kirliliğine yol açmaması için en uygun yol hangisidir?", "Atmosfere girerek yanacağı bir yörüngeye indirilmesi", ["Olduğu yerde bırakılması", "Daha alçak ve kalabalık yörüngeye alınması", "Parçalara ayrılması"], "Parçalamak çöp sayısını artırır; atmosferde yanma çöpü yok eder.")])
K[1] = {
 'kolay': uret(K1_K + [tn(F1, "“{t}” hangi kavramın tanımıdır?", 'f1', bol=(0, 6)), gs(UY, "“{x}” hangisine örnektir?", ekstra=["ışık kirliliği", "yıldız oluşumu"]), dogru_s(S1, DS("Uzay teknolojileri")), gs(G1, "“{x}” hangi teleskop türünün özelliğidir?", 'g1k', ekstra=["dürbün", "mikroskop"])], 15, tavan=4),
 'zor': uret(K1_Z + [kv(F1, "“{k}” için doğru açıklama hangisidir?", 'f1k'), gs(G1, "“{x}” hangi teleskop türünün özelliğidir?", 'g1', ekstra=["dürbün", "mikroskop"]), gh(UY, "Aşağıdakilerden hangisi {g} örneğidir?"), dogru_s(S1, YS("Uzay teknolojileri"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), gh(G1, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True, ad='g1d'), gh(UY, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='uyd'), tn(F1, "“{t}” Bu açıklama hangi kavrama aittir?", 'f1c', bol=(6, None))], 15, tavan=4),
}

# ---------------- K2 Yıldızlar, galaksiler ve evren ----------------
F2 = [("Bulutsu (nebula)", "Yıldızların doğduğu dev gaz ve toz bulutu"), ("Işık yılı", "Işığın bir yılda boşlukta aldığı yol; uzaklık birimidir"), ("Galaksi", "Milyarlarca yıldız, gaz ve tozun kütle çekimiyle bir arada durduğu sistem"),
      ("Takımyıldız", "Gökyüzünde belirli bir şekle benzetilen yıldız grubu"), ("Süpernova", "Çok büyük kütleli bir yıldızın yaşamının sonunda şiddetle patlaması"),
      ("Kara delik", "Çekim etkisi ışığın bile kaçamayacağı kadar güçlü olan gök cismi"), ("Beyaz cüce", "Güneş gibi orta kütleli bir yıldızın yaşamının sonunda kalan küçük, sıcak çekirdek"),
      ("Kırmızı dev", "Yakıtı azalan yıldızın şişerek büyüdüğü evre"), ("Evren", "Var olan tüm madde, enerji, uzay ve zamanın tamamı"), ("Nötron yıldızı", "Süpernova patlamasından sonra kalan çok yoğun ve küçük gök cismi")]
RK = [("mavi", "en sıcak"), ("beyaz", "mavi yıldızlardan daha soğuk, sarılardan daha sıcak"), ("sarı", "orta sıcaklıkta (Güneş gibi)"), ("turuncu", "sarılardan daha soğuk"), ("kırmızı", "en soğuk")]
def renk_s(R):
    i, j = R.sample(range(5), 2)
    if (('rk', min(i, j), max(i, j))) in KUL: raise Atla
    KUL.add(('rk', min(i, j), max(i, j)))
    s, c = (RK[min(i, j)][0], RK[max(i, j)][0])
    d = f"{s.capitalize()} yıldız {c} yıldızdan daha sıcaktır."
    return q(f"{RK[i][0].capitalize()} ve {RK[j][0]} renkli iki yıldız için hangisi doğrudur?", d, [f"{c.capitalize()} yıldız {s} yıldızdan daha sıcaktır.", "İkisinin sıcaklığı eşittir.", "Yıldızın rengi sıcaklığıyla ilgili değildir."], "Sıcaklık sırası (sıcaktan soğuğa): mavi, beyaz, sarı, turuncu, kırmızı.")
def sicak_s(R):
    tip = R.choice(['en sıcak', 'en soğuk']); xs = R.sample(range(5), 4); m = min(xs) if tip == 'en sıcak' else max(xs)
    if ('sk', tip, tuple(sorted(xs))) in KUL: raise Atla
    KUL.add(('sk', tip, tuple(sorted(xs))))
    return q(f"Mavi, beyaz, sarı, turuncu ve kırmızı yıldızlardan seçilen şu dört yıldızdan hangisi {tip}tur?", f"{RK[m][0].capitalize()} yıldız", [f"{RK[x][0].capitalize()} yıldız" for x in xs if x != m], "Sıcaklık sırası: mavi > beyaz > sarı > turuncu > kırmızı.")
YAS = {"Güneş gibi orta kütleli yıldızın yaşam evresi": ["Bulutsu", "Ana kol yıldızı (Güneş gibi)", "Kırmızı dev", "Gezegenimsi bulutsu", "Beyaz cüce"],
       "çok büyük kütleli yıldızın yaşam evresi": ["Süper kırmızı dev", "Süpernova patlaması", "Nötron yıldızı", "Kara delik"]}
GT = {"sarmal galaksi": ["Samanyolu", "Andromeda", "Merkezden kollar uzanan disk biçimli galaksi"], "eliptik galaksi": ["Oval ya da küre biçimli, kolları olmayan galaksi", "Genellikle yaşlı yıldızlardan oluşan galaksi", "M87 galaksisi"],
      "düzensiz galaksi": ["Belirli bir şekli olmayan galaksi", "Büyük Macellan Bulutu", "Küçük Macellan Bulutu"]}
S2 = [("Güneş, Samanyolu galaksisinde bulunan bir yıldızdır.", True, ""), ("Işık yılı bir zaman birimidir.", False, "uzaklık birimidir"), ("Mavi yıldızlar kırmızı yıldızlardan daha sıcaktır.", True, ""),
      ("Takımyıldızı oluşturan yıldızlar birbirine çok yakındır.", False, "aslında birbirlerinden çok uzaktır, yalnızca aynı yönde görünürler"), ("Yıldızlar bulutsulardan doğar.", True, ""),
      ("Güneş yaşamının sonunda kara delik olacaktır.", False, "beyaz cüceye dönüşecektir"), ("Samanyolu sarmal bir galaksidir.", True, ""),
      ("Evrende tek bir galaksi vardır.", False, "milyarlarca galaksi vardır"), ("Gökyüzünde gördüğümüz bir yıldızın ışığı yıllar önce yola çıkmış olabilir.", True, ""),
      ("Yıldızlar sonsuza kadar yaşar.", False, "doğar, yaşar ve yaşamları sona erer"), ("Büyük kütleli yıldızlar daha kısa yaşar.", True, ""), ("Kara delikten ışık bile kaçamaz.", True, "")]
K2_K = L([("Güneş sisteminin bulunduğu galaksinin adı nedir?", "Samanyolu", ["Andromeda", "Macellan Bulutu", "Orion"], "Güneş, Samanyolu'nun bir kolunda yer alır."),
          ("Güneş hangi renk grubundaki yıldızlardandır?", "Sarı", ["Mavi", "Kırmızı", "Beyaz"], "Güneş orta sıcaklıkta sarı bir yıldızdır.")])
K2_Z = L([("Işık yılı hangi büyüklüğü ölçmek için kullanılır?", "Gök cisimleri arasındaki uzaklık", ["Yıldızların yaşı", "Gezegenlerin kütlesi", "Işığın sıcaklığı"], "Işık yılı bir uzaklık birimidir."),
          ("Bir yıldız 10 ışık yılı uzaklıktaysa bugün gördüğümüz ışığı için hangisi doğrudur?", "Yaklaşık 10 yıl önce yıldızdan çıkmıştır.", ["Şu anda yıldızdan çıkmıştır.", "10 gün önce çıkmıştır.", "Gelecekte çıkacaktır."], "Işık bu yolu 10 yılda alır.")])
K2_C = L([("Bir takımyıldızdaki iki yıldız gökyüzünde yan yana görünse de biri 50, öteki 500 ışık yılı uzaktadır. Bu durum neyi gösterir?", "Takımyıldızlar, yıldızların yalnızca Dünya'dan bakıldığında oluşturduğu görünüşlerdir.", ["İki yıldız birbirine çarpmak üzeredir.", "Işık yılı bir zaman birimidir.", "Yakın olan yıldız daha sıcaktır."], "Aynı doğrultuda görünen yıldızlar farklı uzaklıklarda olabilir."),
          ("Çok büyük kütleli bir yıldızın yaşam sırası hangisinde doğru verilmiştir?", "Bulutsu → süper kırmızı dev → süpernova → nötron yıldızı ya da kara delik", ["Bulutsu → beyaz cüce → kırmızı dev → süpernova", "Kara delik → süpernova → bulutsu → yıldız", "Bulutsu → kırmızı dev → beyaz cüce → kara delik"], "Büyük kütleli yıldızlar süpernova ile sonlanır.")])
K[2] = {
 'kolay': uret(K2_K + [tn(F2, "“{t}” hangi kavramın tanımıdır?", 'f2', bol=(0, 5)), renk_s, gs(GT, "“{x}” hangi galaksi türüne örnektir?", 'gt', ekstra=["takımyıldız", "bulutsu"]), gh(GT, "Aşağıdakilerden hangisi bir {g} örneğidir?", ad='gtk')], 15, tavan=4),
 'zor': uret(K2_Z + [kv(F2, "“{k}” için doğru açıklama hangisidir?", 'f2k'), sicak_s, gs(YAS, "“{x}” hangisine aittir?", 'yas', ekstra=["gezegen oluşum evresi", "kuyruklu yıldız evresi"]), dogru_s(S2, DS("Yıldızlar ve galaksiler")), renk_s], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), dogru_s(S2, YS("Yıldızlar ve galaksiler"), yanlis=True), gh(YAS, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='yasd'), tn(F2, "“{t}” Bu açıklama hangi kavrama aittir?", 'f2c', bol=(5, None))], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("İnsansız olarak gezegenlere gönderilen araçlara ne ad verilir?", "Uzay sondası", ["Uzay istasyonu", "Yapay uydu", "Gözlemevi"], "Sondalar gök cisimlerini yakından inceler."),
                  ("En sıcak yıldızlar hangi renktedir?", "Mavi", ["Kırmızı", "Sarı", "Turuncu"], "Mavi yıldızlar en sıcaktır.")]) +
               [tn(F1, "“{t}” neyin tanımıdır?", 'f1U'), tn(F2, "“{t}” neyin tanımıdır?", 'f2U'), renk_s, gs(UY, "“{x}” hangisine örnektir?", 'uyU', ekstra=["ışık kirliliği", "yıldız oluşumu"]), gs(GT, "“{x}” hangi galaksi türündendir?", 'gtU', ekstra=["takımyıldız", "bulutsu"])], 20, tavan=4),
 'zor': uret([kv(F1, "“{k}” nedir?", 'f1kU'), kv(F2, "“{k}” nedir?", 'f2kU'), sicak_s, gs(G1, "“{x}” hangi teleskop türüne aittir?", 'g1U', ekstra=["dürbün", "mikroskop"]), gs(YAS, "“{x}” hangi yıldızın yaşam evresidir?", 'yasU', ekstra=["gezegen oluşum evresi", "kuyruklu yıldız evresi"]), oncul_s(SU, 3, "Uzay ve evrenle ilgili verilenlerden hangileri doğrudur?"), renk_s], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4, "Aşağıdaki ifadelerden hangileri doğrudur?"), oncul_s(SU, 3, "Verilen bilgilerden hangileri doğrudur?"), dogru_s(SU, YS("Uzay ve evren"), yanlis=True), gh(G1, "Hangisi {g} için söylenemez?", degil=True, ad='g1Ud'), gh(YAS, "Hangisi {g} sayılmaz?", degil=True, ad='yasUd'), gh(UY, "Hangisi {g} değildir?", degil=True, ad='uyUd'), sicak_s], 20, tavan=4),
}
