# 8. sınıf İnkılap Tarihi · 4. ünite: Atatürkçülük ve Çağdaşlaşan Türkiye
K = {}
F1 = [("Cumhuriyetçilik", "Yönetimin halk tarafından seçilen temsilcilerle yürütülmesini esas alan ilke"), ("Milliyetçilik", "Türk milletinin bağımsızlığını, birlik ve beraberliğini esas alan ilke"),
      ("Halkçılık", "Toplumda hiçbir kişi, aile ya da sınıfa ayrıcalık tanınmamasını esas alan ilke"), ("Devletçilik", "Özel girişimin yetersiz kaldığı alanlarda devletin ekonomiye yatırım yapmasını öngören ilke"),
      ("Laiklik", "Din ve devlet işlerinin birbirinden ayrılmasını, din ve vicdan özgürlüğünü esas alan ilke"), ("İnkılapçılık", "Yapılan yeniliklerin korunmasını ve çağın gereklerine göre geliştirilmesini öngören ilke"),
      ("Bütünleyici ilkeler", "Temel ilkeleri tamamlayan millî egemenlik, millî bağımsızlık, akılcılık, bilimsellik gibi ilkeler"), ("Akılcılık ve bilimsellik", "Akıl ve bilimi rehber edinmeyi esas alan bütünleyici ilke"),
      ("Atatürkçülük", "Atatürk'ün ortaya koyduğu temel görüş, düşünce ve ilkeler bütünü")]
G1 = {"cumhuriyetçilik ilkesiyle ilgili inkılap": ["Saltanatın kaldırılması", "Cumhuriyet'in ilanı", "Çok partili hayata geçiş denemeleri", "Kadınlara seçme ve seçilme hakkı verilmesi"],
      "laiklik ilkesiyle ilgili inkılap": ["Halifeliğin kaldırılması", "Tevhid-i Tedrisat Kanunu'nun kabulü", "Tekke, zaviye ve türbelerin kapatılması", "Türk Medeni Kanunu'nun kabulü"],
      "milliyetçilik ilkesiyle ilgili inkılap": ["Türk Tarih Kurumu'nun kurulması", "Türk Dil Kurumu'nun kurulması", "Kabotaj Kanunu'nun çıkarılması", "Soyadı Kanunu'nun kabulü"],
      "devletçilik ilkesiyle ilgili gelişme": ["Birinci Beş Yıllık Sanayi Planı'nın uygulanması", "Sümerbank'ın kurulması", "Etibank'ın kurulması", "Demir yollarının devletleştirilmesi"]}
S1 = [("Laiklik ilkesi din ve vicdan özgürlüğünü güvence altına alır.", True, ""), ("Halkçılık ilkesi bazı sınıflara ayrıcalık tanır.", False, "hiçbir kişi ya da sınıfa ayrıcalık tanımaz"), ("İnkılapçılık ilkesi Atatürk ilkelerinin korunmasını sağlar.", True, ""),
      ("Devletçilik ilkesine göre özel girişim tamamen yasaklanmıştır.", False, "özel girişimin yetersiz kaldığı alanlarda devlet yatırım yapar"), ("Cumhuriyetçilik ilkesi millî egemenliğe dayanır.", True, ""), ("Atatürk ilkeleri birbirini tamamlar.", True, ""),
      ("Milliyetçilik ilkesi birleştirici ve bütünleştiricidir.", True, ""), ("Akılcılık ve bilimsellik temel ilkelerden biridir.", False, "bütünleyici ilkelerdendir"), ("Atatürk ilkeleri altı temel ilkeden oluşur.", True, "")]
K[1] = konu(F1, G1, S1, 'ai', "Atatürk ilkeleri", ekstra=["Tanzimat dönemi yeniliği"],
  gq=("“{x}” hangi ilkeyle doğrudan ilgilidir?", "Aşağıdakilerden hangisi “{g}” başlığına örnektir?", "Aşağıdakilerden hangisi “{g}” başlığına örnek değildir?"))
F2 = [("Saltanatın kaldırılması", "1 Kasım 1922'de TBMM'nin aldığı, millî egemenliğe engel olan yönetim biçimini sona erdiren karar"), ("Ankara'nın başkent olması", "13 Ekim 1923'te güvenli ve ulaşılabilir bir merkez seçilmesi"),
      ("Cumhuriyet'in ilanı", "29 Ekim 1923'te devletin yönetim biçiminin belirlenmesi"), ("Halifeliğin kaldırılması", "3 Mart 1924'te laik devlet yapısına geçişte atılan adım"),
      ("1924 Anayasası", "Cumhuriyet döneminin ilk anayasası (Teşkilat-ı Esasiye Kanunu)"), ("Türk Medeni Kanunu", "1926'da kabul edilen, kadın-erkek eşitliğini hukukta sağlayan kanun"),
      ("Kadınlara seçme ve seçilme hakkı", "1930'da belediye, 1934'te milletvekili seçimleri için tanınan hak"), ("Terakkiperver Cumhuriyet Fırkası", "1924'te kurulan, çok partili hayata ilk geçiş denemesi olan parti"),
      ("Serbest Cumhuriyet Fırkası", "1930'da Fethi Okyar tarafından kurulan, ikinci çok partili hayat denemesi")]
G2 = {"siyasi alandaki gelişme": ["Saltanatın kaldırılması", "Cumhuriyet'in ilanı", "Halifeliğin kaldırılması", "Ankara'nın başkent olması"],
      "hukuk alanındaki gelişme": ["Türk Medeni Kanunu", "Türk Ceza Kanunu", "Türk Ticaret Kanunu", "Şer'iye Mahkemelerinin kaldırılması"],
      "toplumsal yaşamdaki gelişme": ["Şapka Kanunu", "Soyadı Kanunu", "Takvim, saat ve ölçülerde değişiklik", "Lakap ve unvanların kaldırılması"]}
OL2 = [(1922, "Saltanatın kaldırılması"), (1923, "Cumhuriyet'in ilanı"), (1924, "Halifeliğin kaldırılması"), (1926, "Türk Medeni Kanunu'nun kabulü"), (1930, "Kadınlara belediye seçimlerinde seçme ve seçilme hakkı"), (1934, "Kadınlara milletvekili seçme ve seçilme hakkı")]
S2 = [("Saltanatın kaldırılması ile millî egemenliğe engel olan bir yapı ortadan kalkmıştır.", True, ""), ("Cumhuriyet 1920'de ilan edilmiştir.", False, "29 Ekim 1923'te ilan edilmiştir"), ("Türk Medeni Kanunu ile kadınlar birçok alanda erkeklerle eşit haklar elde etmiştir.", True, ""),
      ("Halifelik Cumhuriyet'ten önce kaldırılmıştır.", False, "Cumhuriyet'ten sonra, 1924'te kaldırılmıştır"), ("Türk kadınına milletvekili seçme ve seçilme hakkı 1934'te verilmiştir.", True, ""), ("Türk kadınları seçme hakkını birçok Avrupa ülkesinden önce elde etmiştir.", True, ""),
      ("Halifeliğin kaldırılması laiklik ilkesiyle ilgilidir.", True, ""), ("1924 Anayasası Osmanlı döneminde hazırlanmıştır.", False, "Cumhuriyet döneminin ilk anayasasıdır"), ("Ankara 13 Ekim 1923'te başkent olmuştur.", True, "")]
K[2] = konu(F2, G2, S2, 'sh', "Siyasi ve hukuk alanındaki gelişmeler", OL=OL2, ekstra=["ekonomi alanındaki gelişme"],
  gq=("“{x}” hangi alandaki gelişmelerdendir?", "Aşağıdakilerden hangisi “{g}” başlığına örnektir?", "Aşağıdakilerden hangisi “{g}” başlığına örnek değildir?"))
F3 = [("Tevhid-i Tedrisat Kanunu", "3 Mart 1924'te tüm eğitim kurumlarını Millî Eğitim Bakanlığına bağlayan kanun"), ("Harf İnkılabı", "1928'de Latin harflerine dayalı yeni Türk alfabesinin kabulü"),
      ("Millet Mektepleri", "Yeni harfleri halka öğretmek için açılan okullar; Atatürk'e “Başöğretmen” unvanı verilmesine yol açtı"), ("Türk Tarih Kurumu", "1931'de Türk tarihini bilimsel olarak araştırmak için kurulan kurum"),
      ("Türk Dil Kurumu", "1932'de Türkçeyi geliştirmek ve sadeleştirmek için kurulan kurum"), ("Üniversite Reformu", "1933'te Darülfünun'un kapatılıp İstanbul Üniversitesinin kurulması"),
      ("Şapka Kanunu", "1925'te kılık kıyafette çağdaşlaşmayı sağlayan kanun"), ("Soyadı Kanunu", "1934'te karışıklıkları önlemek için çıkarılan, Mustafa Kemal'e “Atatürk” soyadının verildiği kanun"),
      ("Halkevleri", "1932'de halkı kültürel açıdan geliştirmek için açılan kurumlar")]
G3 = {"eğitim alanındaki inkılap": ["Tevhid-i Tedrisat Kanunu", "Harf İnkılabı", "Millet Mektepleri", "Üniversite Reformu"],
      "kültür alanındaki gelişme": ["Türk Tarih Kurumu", "Türk Dil Kurumu", "Halkevleri", "Güzel sanatlara önem verilmesi"],
      "toplumsal alandaki inkılap": ["Şapka Kanunu", "Soyadı Kanunu", "Tekke ve zaviyelerin kapatılması", "Uluslararası takvim ve saat ölçüsünün kabulü"]}
OL3 = [(1924, "Tevhid-i Tedrisat Kanunu"), (1925, "Şapka Kanunu"), (1928, "Harf İnkılabı"), (1931, "Türk Tarih Kurumu'nun kurulması"), (1932, "Türk Dil Kurumu'nun kurulması"), (1933, "Üniversite Reformu"), (1934, "Soyadı Kanunu")]
S3 = [("Harf İnkılabı okuma yazma oranının artmasına katkı sağlamıştır.", True, ""), ("Tevhid-i Tedrisat Kanunu eğitimde ikiliğe yol açmıştır.", False, "eğitimdeki ikiliği kaldırmıştır"), ("Atatürk'e Başöğretmen unvanı Millet Mektepleri ile ilgilidir.", True, ""),
      ("Türk Dil Kurumu Türk tarihini araştırmak için kurulmuştur.", False, "Türkçeyi geliştirmek için kurulmuştur"), ("Soyadı Kanunu toplumsal hayatta düzen sağlamıştır.", True, ""), ("Halkevleri halkın kültürel gelişimine katkı sağlamıştır.", True, ""),
      ("Şapka Kanunu eğitim alanında yapılmış bir inkılaptır.", False, "toplumsal alanda yapılmıştır"), ("Üniversite Reformu ile İstanbul Üniversitesi kurulmuştur.", True, ""), ("Türk Tarih Kurumu milliyetçilik ilkesiyle ilgilidir.", True, "")]
K[3] = konu(F3, G3, S3, 'ek', "Eğitim, kültür ve toplumsal alanda inkılaplar", OL=OL3, ekstra=["hukuk alanındaki inkılap"],
  gq=("“{x}” hangi alandaki gelişmelerdendir?", "Aşağıdakilerden hangisi “{g}” başlığına örnektir?", "Aşağıdakilerden hangisi “{g}” başlığına örnek değildir?"))
F4 = [("İzmir İktisat Kongresi", "1923'te Türkiye'nin ekonomi politikasının belirlendiği kongre"), ("Misak-ı İktisadi", "İzmir İktisat Kongresi'nde kabul edilen ekonomik ilkeler"),
      ("Aşar vergisinin kaldırılması", "1925'te köylünün üzerindeki ağır yükü kaldıran düzenleme"), ("Kabotaj Kanunu", "1926'da Türk karasularında taşımacılık hakkını Türk vatandaşlarına veren kanun"),
      ("Türkiye İş Bankası", "1924'te kurulan, Cumhuriyet döneminin ilk millî bankası"), ("Teşvik-i Sanayi Kanunu", "1927'de özel girişimi desteklemek için çıkarılan kanun"),
      ("Birinci Beş Yıllık Sanayi Planı", "1933'te uygulanmaya başlanan, devletçilik ilkesiyle ilgili kalkınma planı"), ("Hıfzıssıhha Enstitüsü", "1928'de aşı ve serum üretmek için kurulan sağlık kurumu"),
      ("Sıtma ile mücadele", "Cumhuriyet'in ilk yıllarında salgın hastalıklarla mücadele kapsamında yürütülen çalışma")]
G4 = {"tarım alanındaki gelişme": ["Aşar vergisinin kaldırılması", "Ziraat Bankası ile kredi verilmesi", "Örnek çiftliklerin kurulması", "Tarım makinelerinin dağıtılması"],
      "sanayi ve ticaret alanındaki gelişme": ["Teşvik-i Sanayi Kanunu", "Birinci Beş Yıllık Sanayi Planı", "Kabotaj Kanunu", "Sümerbank'ın kurulması"],
      "sağlık alanındaki gelişme": ["Hıfzıssıhha Enstitüsü'nün kurulması", "Sıtma ile mücadele", "Sağlık ve Sosyal Yardım Bakanlığının kurulması", "Verem ve trahomla mücadele"]}
S4 = [("İzmir İktisat Kongresi millî ekonominin temelini atmıştır.", True, ""), ("Aşar vergisi Cumhuriyet döneminde artırılmıştır.", False, "1925'te kaldırılmıştır"), ("Kabotaj Kanunu ekonomik bağımsızlık açısından önemlidir.", True, ""),
      ("Hıfzıssıhha Enstitüsü aşı ve serum üretmiştir.", True, ""), ("Türkiye İş Bankası yabancı sermayeyle kurulmuştur.", False, "millî bankadır"), ("Birinci Beş Yıllık Sanayi Planı devletçilik ilkesiyle ilgilidir.", True, ""),
      ("Cumhuriyet'in ilk yıllarında salgın hastalıklarla mücadele edilmiştir.", True, ""), ("Teşvik-i Sanayi Kanunu yabancı şirketleri desteklemek için çıkarılmıştır.", False, "yerli özel girişimi desteklemek için çıkarılmıştır"), ("Ekonomik bağımsızlık siyasi bağımsızlığın güvencesidir.", True, "")]
K[4] = konu(F4, G4, S4, 'es', "Ekonomi, sağlık ve Cumhuriyet'in kazanımları", ekstra=["hukuk alanındaki gelişme"],
  gq=("“{x}” hangi alandaki gelişmelerdendir?", "Aşağıdakilerden hangisi “{g}” başlığına örnektir?", "Aşağıdakilerden hangisi “{g}” başlığına örnek değildir?"))
SU = S1 + S2 + S3 + S4
U = unite([(F1, G1), (F2, G2), (F3, G3), (F4, G4)], SU, "Atatürkçülük ve çağdaşlaşan Türkiye", OL=sorted(set(OL2 + OL3[1:])), ekstra=["Osmanlı dönemi yeniliği"])
