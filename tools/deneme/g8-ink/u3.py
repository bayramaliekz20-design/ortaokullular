# 8. sınıf İnkılap Tarihi · 3. ünite: Millî Bir Destan: Ya İstiklal Ya Ölüm!
K = {}
F1 = [("Doğu Cephesi", "Ermenilere karşı Kâzım Karabekir komutasında savaşılan cephe"), ("Gümrü Antlaşması", "Ermenistan ile imzalanan, TBMM'nin ilk siyasi ve askerî başarısı olan antlaşma"),
      ("Kâzım Karabekir", "Doğu Cephesi'nde Ermenilere karşı başarı kazanan komutan"), ("Güney Cephesi", "Fransızlara ve Ermenilere karşı düzenli ordu olmadan, Kuvâ-yı Millîye ile savaşılan cephe"),
      ("Antep savunması", "Şahin Bey'in kahramanlık gösterdiği, şehrin “Gazi” unvanı aldığı direniş"), ("Maraş savunması", "Sütçü İmam'ın öncülük ettiği, şehrin “Kahraman” unvanı aldığı direniş"),
      ("Urfa savunması", "Fransızların şehirden çıkarıldığı, şehrin “Şanlı” unvanı aldığı direniş"), ("Ankara Antlaşması (1921)", "Fransa ile imzalanan, Güney Cephesi'ni kapatan antlaşma"),
      ("Kars Antlaşması", "Kafkas cumhuriyetleriyle imzalanan, doğu sınırını büyük ölçüde belirleyen antlaşma"), ("Şahin Bey", "Antep savunmasında şehit düşen Kuvâ-yı Millîye kahramanı")]
G1 = {"Doğu Cephesi ile ilgili": ["Gümrü Antlaşması imzalanmıştır.", "Kâzım Karabekir komuta etmiştir.", "Ermenilere karşı savaşılmıştır.", "TBMM'nin ilk askerî başarısıdır."],
      "Güney Cephesi ile ilgili": ["Fransızlara karşı savaşılmıştır.", "Kuvâ-yı Millîye birlikleri mücadele etmiştir.", "Antep, Maraş ve Urfa'ya unvan verilmiştir.", "Ankara Antlaşması (1921) ile kapanmıştır."]}
S1 = [("Gümrü Antlaşması TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır.", True, ""), ("Güney Cephesi'nde düzenli ordu savaşmıştır.", False, "Kuvâ-yı Millîye savaşmıştır"),
      ("Maraş'a “Kahraman” unvanı verilmiştir.", True, ""), ("Doğu Cephesi'nde Fransızlara karşı savaşılmıştır.", False, "Ermenilere karşı savaşılmıştır"), ("Antep'e “Gazi” unvanı verilmiştir.", True, ""),
      ("Ankara Antlaşması (1921) ile Fransa TBMM'yi tanımıştır.", True, ""), ("Urfa'ya “Şanlı” unvanı verilmiştir.", True, ""), ("Gümrü Antlaşması Yunanistan ile imzalanmıştır.", False, "Ermenistan ile imzalanmıştır"),
      ("Güney Cephesi'ndeki direniş halkın vatan sevgisini gösterir.", True, "")]
K[1] = konu(F1, G1, S1, 'dg', "Doğu ve Güney cepheleri", ekstra=["Batı Cephesi ile ilgili", "Çanakkale Cephesi ile ilgili"],
  gq=("“{x}” bilgisi hangi cepheyle ilgilidir?", "Aşağıdakilerden hangisi “{g}” bir bilgidir?", "Aşağıdakilerden hangisi “{g}” bir bilgi değildir?"),
  KC=[("Antep, Maraş ve Urfa'ya verilen unvanlar aşağıdakilerden hangisinin göstergesidir?", "Halkın işgallere karşı gösterdiği kahramanca direnişin takdir edilmesinin", ["Bu şehirlerin işgal edilmediğinin", "Düzenli ordunun bu şehirlerde kurulduğunun", "Bu şehirlerin başkent yapıldığının"], "Unvanlar direnişin ödülüdür.")])
F2 = [("Düzenli ordu", "Kuvâ-yı Millîye'nin yetersiz kalması üzerine kurulan, TBMM'ye bağlı ordu"), ("I. İnönü Muharebesi", "Düzenli ordunun Yunanlılara karşı kazandığı ilk zafer"),
      ("Londra Konferansı", "I. İnönü sonrası TBMM'nin uluslararası alanda ilk kez muhatap alındığı konferans"), ("İstiklal Marşı", "I. İnönü sonrası 12 Mart 1921'de kabul edilen, Mehmet Âkif Ersoy'un yazdığı marş"),
      ("II. İnönü Muharebesi", "Mustafa Kemal'in “Siz orada yalnız düşmanı değil, milletin makûs talihini de yendiniz.” dediği zafer"), ("Kütahya-Eskişehir Muharebeleri", "Türk ordusunun yenilip Sakarya'nın doğusuna çekildiği muharebeler"),
      ("Başkomutanlık Kanunu", "Mustafa Kemal'e TBMM'nin yetkilerini üç ay süreyle kullanma yetkisi veren kanun"), ("Tekâlif-i Millîye Emirleri", "Ordunun ihtiyaçlarının halktan karşılanmasını sağlayan emirler"),
      ("Sakarya Meydan Muharebesi", "Mustafa Kemal'e “Gazi” unvanı ve mareşal rütbesi verilen zafer"), ("Büyük Taarruz", "26 Ağustos 1922'de başlayan, Yunan ordusunun Anadolu'dan atıldığı taarruz"),
      ("Mudanya Ateşkes Antlaşması", "Doğu Trakya ve İstanbul'un savaş yapılmadan kurtarıldığı ateşkes")]
G2 = {"Tekâlif-i Millîye Emirleri ile istenen": ["Her ailenin bir kat çamaşır vermesi", "Yiyecek ve giyecek maddelerinin %40'ının orduya verilmesi", "Taşıma araçlarının orduya yardım etmesi", "Silah ve cephanenin teslim edilmesi"],
      "Sakarya Meydan Muharebesi'nin sonucu": ["Mustafa Kemal'e “Gazi” unvanı ve mareşal rütbesi verilmiştir.", "Türk ordusunun savunma dönemi sona ermiştir.", "Kars ve Ankara antlaşmalarına zemin hazırlamıştır.", "Yunanlıların taarruz gücü kırılmıştır."],
      "Büyük Taarruz ve Mudanya ile ilgili": ["Başkomutanlık Meydan Muharebesi yapılmıştır.", "“Ordular! İlk hedefiniz Akdeniz'dir. İleri!” emri verilmiştir.", "İzmir 9 Eylül 1922'de kurtarılmıştır.", "Doğu Trakya savaşmadan kurtarılmıştır."]}
OL2 = [(1921.01, "I. İnönü Muharebesi"), (1921.02, "Londra Konferansı"), (1921.03, "İstiklal Marşı'nın kabulü"), (1921.04, "II. İnönü Muharebesi"), (1921.07, "Kütahya-Eskişehir Muharebeleri"), (1921.08, "Sakarya Meydan Muharebesi"), (1922.08, "Büyük Taarruz"), (1922.10, "Mudanya Ateşkes Antlaşması")]
S2 = [("İstiklal Marşı Mehmet Âkif Ersoy tarafından yazılmıştır.", True, ""), ("Kütahya-Eskişehir Muharebeleri Türk ordusunun zaferiyle sonuçlanmıştır.", False, "Türk ordusu yenilerek Sakarya'nın doğusuna çekilmiştir"),
      ("Sakarya Meydan Muharebesi sonunda Mustafa Kemal'e Gazi unvanı verilmiştir.", True, ""), ("Büyük Taarruz 26 Ağustos 1922'de başlamıştır.", True, ""), ("Mudanya Ateşkes Antlaşması ile İstanbul savaşla kurtarılmıştır.", False, "savaş yapılmadan kurtarılmıştır"),
      ("Tekâlif-i Millîye Emirleri halkın Millî Mücadele'ye topyekûn katılımını gösterir.", True, ""), ("I. İnönü Muharebesi düzenli ordunun ilk zaferidir.", True, ""), ("Başkomutanlık Kanunu Mustafa Kemal'e süresiz yetki vermiştir.", False, "üç ay süreyle yetki vermiş, süre uzatılmıştır"),
      ("Londra Konferansı'nda TBMM ilk kez uluslararası alanda muhatap alınmıştır.", True, "")]
SQ2 = [o for _, o in OL2]
K[2] = konu(F2, G2, S2, 'bc', "Batı Cephesi ve Büyük Zafer", ekstra=["Gümrü Antlaşması ile ilgili"], ekk=[sira_s(SQ2, "Gerçekleşme", 'bcs0', 4)], ekz=[sira_s(SQ2, "Gerçekleşme", 'bcs1', 3)], ekc=[sira_s(SQ2, "Gerçekleşme", 'bcs2', 5)],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"))
F3 = [("Lozan Barış Antlaşması", "24 Temmuz 1923'te imzalanan, yeni Türk devletinin bağımsızlığının tanındığı antlaşma"), ("İsmet Paşa", "Lozan Konferansı'nda Türk heyetine başkanlık eden devlet adamı"),
      ("Kapitülasyonlar", "Lozan'da tamamen kaldırılan, yabancılara tanınan ayrıcalıklar"), ("Boğazlar Komisyonu", "Lozan'da kurulan, başkanı Türk olan uluslararası komisyon"),
      ("Musul meselesi", "Lozan'da çözülemeyip İngiltere ile ikili görüşmelere bırakılan sorun"), ("Nüfus mübadelesi", "Türkiye'deki Rumlar ile Yunanistan'daki Türklerin karşılıklı yer değiştirmesi"),
      ("İstiklal Marşı", "Millî Mücadele ruhunu yansıtan, “Korkma, sönmez bu şafaklarda yüzen al sancak” dizesiyle başlayan eser"), ("Nutuk", "Mustafa Kemal'in 1927'de okuduğu, Millî Mücadele'yi anlattığı eser"),
      ("Halide Edib Adıvar", "“Ateşten Gömlek” romanının yazarı"), ("Nâzım Hikmet", "“Kuvâ-yı Millîye Destanı” adlı eserin şairi")]
G3 = {"Lozan'da çözülen konu": ["Kapitülasyonlar tamamen kaldırılmıştır.", "Batı Trakya'nın Yunanistan'a bırakılması", "Osmanlı borçları devletler arasında paylaştırılmıştır.", "Azınlıklar Türk vatandaşı sayılmıştır."],
      "Lozan'da çözülemeyen konu": ["Musul meselesi", "Boğazların tam egemenliği", "Hatay'ın durumu (sonradan çözüldü)"],
      "Millî Mücadele'yi anlatan eser": ["İstiklal Marşı", "Nutuk", "Ateşten Gömlek", "Kuvâ-yı Millîye Destanı"]}
S3 = [("Lozan'da kapitülasyonlar tamamen kaldırılmıştır.", True, ""), ("Musul meselesi Lozan'da çözülmüştür.", False, "çözülemeyip ikili görüşmelere bırakılmıştır"), ("Lozan Barış Antlaşması 1923'te imzalanmıştır.", True, ""),
      ("Lozan'da Türk heyetine Mustafa Kemal başkanlık etmiştir.", False, "İsmet Paşa başkanlık etmiştir"), ("Lozan ile Türkiye'nin bağımsızlığı uluslararası alanda tanınmıştır.", True, ""), ("Nüfus mübadelesi Yunanistan ile yapılmıştır.", True, ""),
      ("Ateşten Gömlek romanını Halide Edib Adıvar yazmıştır.", True, ""), ("Lozan'da Boğazlar tamamen Türk egemenliğine bırakılmıştır.", False, "uluslararası bir komisyonun denetimine bırakılmıştır"), ("Millî Mücadele edebiyat ve sanat eserlerine konu olmuştur.", True, "")]
K[3] = konu(F3, G3, S3, 'lz', "Lozan ve Millî Mücadele'nin sanata yansıması", ekstra=["Sevr'de çözülen konu"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"))
SU = S1 + S2 + S3
U = unite([(F1, G1), (F2, G2), (F3, G3)], SU, "Millî bir destan", ekstra=["Mondros'un sonucu"], ek=[sira_s([o for _, o in OL2], "Gerçekleşme", 'us3', 4), sira_s([o for _, o in OL2], "Gerçekleşme", 'us4', 3)])
