# 8. sınıf İnkılap Tarihi · 1. ünite: Bir Kahraman Doğuyor
K = {}
F1 = [("Fransız İhtilali", "1789'da yaşanan, milliyetçilik, eşitlik ve özgürlük fikirlerini yayan devrim"), ("Sanayi İnkılabı", "Buhar gücüyle makineli üretime geçilmesini sağlayan, ham madde ve pazar arayışını artıran gelişme"),
      ("Milliyetçilik", "Fransız İhtilali ile yayılan, çok uluslu imparatorlukların dağılmasına yol açan akım"), ("Üçlü İttifak", "Almanya, Avusturya-Macaristan ve İtalya'nın oluşturduğu blok"),
      ("Üçlü İtilaf", "İngiltere, Fransa ve Rusya'nın oluşturduğu blok"), ("Osmanlıcılık", "Osmanlı topraklarındaki tüm unsurları bir arada tutmayı amaçlayan fikir akımı"),
      ("İslamcılık", "Müslüman toplulukları halife etrafında birleştirmeyi amaçlayan fikir akımı"), ("Türkçülük", "Türk milletinin birlik ve beraberliğini esas alan fikir akımı"),
      ("Batıcılık", "Devletin kurtuluşunu Batı'nın bilim ve tekniğini almakta gören fikir akımı"), ("Trablusgarp Savaşı", "1911'de İtalya'ya karşı yapılan, Mustafa Kemal'in Tobruk ve Derne'de görev aldığı savaş"),
      ("Balkan Savaşları", "1912–1913'te Balkan devletlerine karşı yapılan, Selanik'in kaybedildiği savaşlar")]
G1 = {"Sanayi İnkılabı'nın sonucu": ["Ham madde ve pazar arayışının artması", "Sömürgeciliğin hızlanması", "İşçi sınıfının ortaya çıkması", "Seri ve ucuz üretime geçilmesi"],
      "Fransız İhtilali'nin sonucu": ["Milliyetçilik akımının yayılması", "Çok uluslu devletlerin dağılma sürecine girmesi", "Eşitlik, özgürlük ve adalet kavramlarının yayılması", "Mutlak krallıklara karşı tepkilerin artması"],
      "Osmanlı Devleti'ni kurtarmak için ortaya çıkan fikir akımı": ["Osmanlıcılık", "İslamcılık", "Türkçülük", "Batıcılık"]}
S1 = [("Fransız İhtilali milliyetçilik akımını yaymıştır.", True, ""), ("Osmanlı Devleti milliyetçilik akımından en az etkilenen devlettir.", False, "çok uluslu yapısı nedeniyle en çok etkilenen devletlerdendir"),
      ("Sanayi İnkılabı sömürgeciliği hızlandırmıştır.", True, ""), ("Üçlü İtilaf bloğunda Almanya yer alır.", False, "Almanya Üçlü İttifak'tadır"), ("Balkan Savaşları sonucunda Selanik kaybedilmiştir.", True, ""),
      ("Trablusgarp Savaşı İtalya'ya karşı yapılmıştır.", True, ""), ("Batıcılık akımını savunanlar Batı'nın bilim ve tekniğinin alınmasını istemiştir.", True, ""), ("Osmanlıcılık fikri Balkan Savaşları ile güç kazanmıştır.", False, "Balkan Savaşları ile etkisini yitirmiştir"),
      ("Türkçülük fikri Cumhuriyet'in kuruluşunda etkili olmuştur.", True, "")]
OL1 = [(1789, "Fransız İhtilali"), (1908, "II. Meşrutiyet'in ilanı"), (1911, "Trablusgarp Savaşı'nın başlaması"), (1912, "I. Balkan Savaşı'nın başlaması"), (1913, "II. Balkan Savaşı"), (1914, "I. Dünya Savaşı'nın başlaması")]
K[1] = konu(F1, G1, S1, 'av', "20. yüzyılın başında Avrupa ve Osmanlı Devleti", OL=OL1, ekstra=["Coğrafi Keşiflerin sonucu"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"),
  KC=[("Osmanlı aydınları devleti kurtarmak için farklı fikir akımları ortaya atmıştır. Bu durum Osmanlı Devleti ile ilgili aşağıdakilerden hangisini gösterir?", "Devletin ciddi sorunlarla karşı karşıya olduğunu ve çözüm arandığını", ["Devletin hiçbir sorunu olmadığını", "Aydınların tamamının aynı fikirde olduğunu", "Halkın yönetime katılmadığını"], "Fikir akımları dağılmayı önleme çabasının ürünüdür.")])
F2 = [("Selanik", "Mustafa Kemal'in 1881'de doğduğu, farklı kültürlerin bir arada yaşadığı şehir"), ("Ali Rıza Efendi", "Mustafa Kemal'in, oğlunun modern bir okula gitmesini isteyen babası"),
      ("Zübeyde Hanım", "Mustafa Kemal'in, oğlunun mahalle mektebinde okumasını isteyen annesi"), ("Şemsi Efendi Mektebi", "Mustafa Kemal'in eğitimini sürdürdüğü, modern yöntemlerle eğitim veren okul"),
      ("Selanik Askerî Rüştiyesi", "Mustafa Kemal'e matematik öğretmeninin “Kemal” adını verdiği okul"), ("Manastır Askerî İdadisi", "Mustafa Kemal'in Ömer Naci aracılığıyla edebiyat ve hitabete ilgi duyduğu okul"),
      ("Harbiye (Mekteb-i Harbiye)", "Mustafa Kemal'in İstanbul'da okuduğu, gizli bir gazete çıkardığı askerî okul"), ("Kurmay yüzbaşı", "Mustafa Kemal'in 1905'te Harp Akademisinden mezun olduğu rütbe"),
      ("Çanakkale Cephesi", "Mustafa Kemal'in “Ben size taarruzu emretmiyorum, ölmeyi emrediyorum.” dediği cephe"), ("Kafkas Cephesi", "Mustafa Kemal'in Muş ve Bitlis'i geri aldığı cephe"),
      ("Suriye-Filistin Cephesi", "Mustafa Kemal'in Yıldırım Orduları Grup Komutanlığına atandığı cephe")]
G2 = {"Mustafa Kemal'in kişiliğinin oluşmasında etkili olan unsur": ["Selanik'in çok kültürlü yapısı", "Okuduğu kitaplar ve öğretmenleri", "Ailesinin tutumu", "Askerlik görevlerinde edindiği deneyimler"],
      "Mustafa Kemal'in görev yaptığı cephe": ["Çanakkale Cephesi", "Kafkas Cephesi", "Suriye-Filistin Cephesi", "Trablusgarp (Tobruk ve Derne)"],
      "Mustafa Kemal'in kişilik özelliği": ["İleri görüşlülük", "Liderlik", "Vatanseverlik", "Çok yönlülük"]}
OL2 = [(1881, "Mustafa Kemal'in Selanik'te doğması"), (1896, "Manastır Askerî İdadisine girmesi"), (1902, "Harbiyeden teğmen olarak mezun olması"), (1905, "Harp Akademisinden kurmay yüzbaşı olarak mezun olması"),
       (1911, "Trablusgarp'ta görev alması"), (1915, "Çanakkale Cephesi'nde görev alması"), (1916, "Muş ve Bitlis'i geri alması")]
S2 = [("Mustafa Kemal 1881'de Selanik'te doğmuştur.", True, ""), ("Mustafa Kemal'e “Kemal” adını Manastır'daki tarih öğretmeni vermiştir.", False, "Selanik Askerî Rüştiyesindeki matematik öğretmeni vermiştir"),
      ("Mustafa Kemal Harbiye'de arkadaşlarıyla gizli bir gazete çıkarmıştır.", True, ""), ("Mustafa Kemal Kafkas Cephesi'nde Muş ve Bitlis'i geri almıştır.", True, ""), ("Mustafa Kemal I. Dünya Savaşı'nda yalnızca Çanakkale'de görev yapmıştır.", False, "Kafkas ve Suriye-Filistin cephelerinde de görev yapmıştır"),
      ("Babası Ali Rıza Efendi, Mustafa Kemal'in modern bir okulda okumasını istemiştir.", True, ""), ("Manastır'da Ömer Naci'nin etkisiyle edebiyata ilgi duymuştur.", True, ""), ("Mustafa Kemal Harp Akademisinden piyade teğmen olarak mezun olmuştur.", False, "kurmay yüzbaşı olarak mezun olmuştur"),
      ("Mustafa Kemal'in kişiliğinde Selanik'in çok kültürlü ortamı etkili olmuştur.", True, "")]
K[2] = konu(F2, G2, S2, 'mk', "Mustafa Kemal'in çocukluğu, öğrenimi ve askerlik hayatı", OL=OL2, ekstra=["Osmanlı'nın kuruluş dönemi"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"),
  KC=[("Mustafa Kemal'in annesinin mahalle mektebini, babasının ise modern okulu istemesi sonucunda önce mahalle mektebine, sonra Şemsi Efendi Mektebine gitmesi hangi özelliğinin oluşmasına katkı sağlamış olabilir?", "Farklı görüşleri değerlendirip uzlaşmacı ve yenilikçi bir bakış geliştirmesine", ["Yalnızca dinî eğitimi önemsemesine", "Askerlikten uzaklaşmasına", "Eğitime ilgisini kaybetmesine"], "Aile içindeki dengeli tutum onun yenilikçi kişiliğine katkı sağlamıştır.")])
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Bir kahraman doğuyor", OL=OL1 + OL2[:4] + OL2[5:], ekstra=["Kurtuluş Savaşı'nın sonucu"])
