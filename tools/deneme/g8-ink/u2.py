# 8. sınıf İnkılap Tarihi · 2. ünite: Millî Uyanış
K = {}
F1 = [("Mondros Ateşkes Antlaşması", "30 Ekim 1918'de imzalanan, Osmanlı Devleti'nin I. Dünya Savaşı'ndan çekildiği ateşkes"), ("Mondros'un 7. maddesi", "İtilaf devletlerine güvenliklerini tehdit eden her yeri işgal etme hakkı veren madde"),
      ("Mondros'un 24. maddesi", "Doğu Anadolu'daki altı ilde karışıklık çıkarsa buraların işgal edilebileceğini öngören madde"), ("Paris Barış Konferansı", "Savaş sonrası yenilen devletlerle yapılacak antlaşmaların hazırlandığı toplantı"),
      ("Manda ve himaye", "Bir devletin başka bir güçlü devletin yönetimine ve korumasına girmesi düşüncesi"), ("Wilson İlkeleri", "ABD Başkanı'nın açıkladığı, yenilen devletlerin Türk bölümlerine egemenlik hakkı tanıyan ilkeler"),
      ("Sütçü İmam", "Kahramanmaraş'ta Fransızlara ilk kurşunu sıktığı kabul edilen yerel kahraman"), ("Hasan Tahsin", "İzmir'in işgalinde Yunanlılara ilk kurşunu sıkan gazeteci")]
G1 = {"Mondros Ateşkes Antlaşması'nın sonucu": ["Osmanlı ordusunun terhis edilmesi", "Anadolu'nun işgallere açık hâle gelmesi", "Boğazların İtilaf devletlerine bırakılması", "Haberleşme ve ulaşım ağlarının denetime alınması"],
      "işgallere karşı halkın tepkisi": ["Kuvâ-yı Millîye birliklerinin kurulması", "Mitinglerin düzenlenmesi", "Millî cemiyetlerin kurulması", "Sultanahmet Mitingi"]}
OL1 = [(1914, "Osmanlı'nın I. Dünya Savaşı'na girmesi"), (1915, "Çanakkale Savaşları"), (1918, "Mondros Ateşkes Antlaşması"), (1919, "İzmir'in işgali"), (1920, "Sevr Antlaşması'nın imzalanması")]
S1 = [("Mondros Ateşkes Antlaşması ile Osmanlı Devleti fiilen sona ermiştir.", True, ""), ("Mondros'un 7. maddesi yalnızca İstanbul'un işgaline izin verir.", False, "her yerin işgaline zemin hazırlar"),
      ("I. Dünya Savaşı sonunda Osmanlı Devleti yenilen tarafta yer almıştır.", True, ""), ("Wilson İlkeleri Osmanlı Devleti'nin parçalanmasını öngörüyordu.", False, "Türklerin çoğunlukta olduğu yerlerde egemenlik tanıyordu"),
      ("İzmir'in işgali millî bilincin uyanmasında etkili olmuştur.", True, ""), ("Hasan Tahsin İzmir'in işgalinde ilk kurşunu atmıştır.", True, ""), ("Mondros ile Osmanlı ordusu güçlendirilmiştir.", False, "ordu terhis edilmiştir"),
      ("Osmanlı Devleti I. Dünya Savaşı'nda Almanya'nın yanında yer almıştır.", True, ""), ("Manda ve himaye fikri Mustafa Kemal tarafından desteklenmiştir.", False, "Mustafa Kemal manda ve himayeyi reddetmiştir")]
K[1] = konu(F1, G1, S1, 'md', "Birinci Dünya Savaşı ve Mondros", OL=OL1, ekstra=["Lozan'ın sonucu"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"))
F2 = [("Kuvâ-yı Millîye", "İşgallere karşı halkın kendi imkânlarıyla kurduğu düzensiz silahlı direniş birlikleri"), ("Millî cemiyetler", "Bölgesel kurtuluş için kurulan, halkı bilinçlendiren yararlı dernekler"),
      ("Zararlı cemiyetler", "Azınlıkların ve bazı Türklerin kurduğu, millî mücadeleye karşı olan dernekler"), ("Havza Genelgesi", "Halkın işgalleri mitinglerle protesto etmesini isteyen genelge"),
      ("Amasya Genelgesi", "“Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır.” ifadesinin yer aldığı genelge"), ("Erzurum Kongresi", "Toplanış bakımından bölgesel, alınan kararlar bakımından ulusal olan kongre"),
      ("Sivas Kongresi", "Tüm cemiyetlerin Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti adı altında birleştirildiği kongre"), ("Amasya Görüşmeleri", "Temsil Heyeti'nin İstanbul Hükûmeti tarafından resmen tanındığı görüşmeler"),
      ("Temsil Heyeti", "Erzurum Kongresi'nde oluşturulan, Mustafa Kemal'in başkanı olduğu yürütme kurulu"), ("Samsun'a çıkış", "19 Mayıs 1919'da Millî Mücadele'nin fiilen başladığı olay")]
G2 = {"millî (yararlı) cemiyet": ["Trakya Paşaeli Cemiyeti", "Kilikyalılar Cemiyeti", "Doğu Anadolu Müdafaa-i Hukuk Cemiyeti", "Redd-i İlhak Cemiyeti"],
      "zararlı cemiyet": ["Mavri Mira Cemiyeti", "Pontus Rum Cemiyeti", "Taşnak ve Hınçak Cemiyetleri", "İngiliz Muhipler Cemiyeti"],
      "Erzurum Kongresi'nde alınan karar": ["Manda ve himaye kabul edilemez.", "Millî sınırlar içinde vatan bir bütündür, parçalanamaz.", "Kuvâ-yı Millîye'yi etken, millî iradeyi hâkim kılmak esastır.", "Temsil Heyeti seçilmiştir."]}
OL2 = [(1919, "Mustafa Kemal'in Samsun'a çıkışı (19 Mayıs)"), (1919.06, "Amasya Genelgesi (22 Haziran)"), (1919.07, "Erzurum Kongresi (23 Temmuz)"), (1919.09, "Sivas Kongresi (4 Eylül)"), (1919.10, "Amasya Görüşmeleri (20-22 Ekim)"), (1919.12, "Temsil Heyeti'nin Ankara'ya gelişi (27 Aralık)")]
S2 = [("Amasya Genelgesi'nde millî egemenliğe vurgu yapılmıştır.", True, ""), ("Erzurum Kongresi toplanış bakımından ulusaldır.", False, "toplanış bakımından bölgesel, kararları bakımından ulusaldır"), ("Sivas Kongresi'nde tüm millî cemiyetler birleştirilmiştir.", True, ""),
      ("Kuvâ-yı Millîye düzenli ordu kurulana kadar işgalleri yavaşlatmıştır.", True, ""), ("Mavri Mira Cemiyeti millî bir cemiyettir.", False, "zararlı cemiyettir"), ("Amasya Görüşmeleri'nde Temsil Heyeti İstanbul Hükûmeti tarafından tanınmıştır.", True, ""),
      ("Millî Mücadele 19 Mayıs 1919'da fiilen başlamıştır.", True, ""), ("Havza Genelgesi ile Temsil Heyeti kurulmuştur.", False, "Temsil Heyeti Erzurum Kongresi'nde kurulmuştur"), ("Sivas Kongresi'nde manda ve himaye kesin olarak reddedilmiştir.", True, "")]
K[2] = konu(F2, G2, S2, 'kv', "Kuvâ-yı Millîye ve hazırlık dönemi", ekstra=["TBMM'nin açılış nedeni"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"),
  ekz=[sira_s([o for _, o in OL2], "Gerçekleşme", 'kvs1', 3)], ekc=[sira_s([o for _, o in OL2], "Gerçekleşme", 'kvs2', 4)], ekk=[sira_s([o for _, o in OL2], "Gerçekleşme", 'kvs0', 4)])
F3 = [("Misak-ı Millî", "Son Osmanlı Mebusan Meclisi'nde kabul edilen, millî sınırları belirleyen ant"), ("Son Osmanlı Mebusan Meclisi", "Misak-ı Millî kararlarını alan, İstanbul'da toplanan meclis"),
      ("İstanbul'un resmen işgali", "16 Mart 1920'de Mebusan Meclisi'nin kapatılmasına yol açan olay"), ("TBMM", "23 Nisan 1920'de Ankara'da açılan, millî iradeyi temsil eden meclis"),
      ("Güçler birliği", "Yasama, yürütme ve yargı yetkilerinin TBMM'de toplanması ilkesi"), ("Sevr Antlaşması", "10 Ağustos 1920'de imzalanan, Türk milletinin kabul etmediği ve hukuken geçersiz kalan antlaşma"),
      ("Ayaklanmalar", "TBMM'ye karşı çıkan ve Hıyanet-i Vataniye Kanunu ile bastırılmaya çalışılan isyanlar"), ("Hıyanet-i Vataniye Kanunu", "TBMM'ye karşı çıkanların vatan haini sayılmasını öngören kanun"),
      ("İstiklal Mahkemeleri", "Ayaklanmalara karışanları yargılamak için kurulan mahkemeler")]
G3 = {"Misak-ı Millî kararı": ["Mondros'ta çizilen sınırlar içindeki Türk yurdu bölünmez.", "Kars, Ardahan ve Batum'da gerekirse halk oylaması yapılır.", "Batı Trakya'nın durumu halk oylamasıyla belirlenir.", "Kapitülasyonlar kabul edilemez."],
      "TBMM'nin özelliği": ["Güçler birliği ilkesini benimsemiştir.", "Olağanüstü yetkilere sahip kurucu bir meclistir.", "Millî egemenliğe dayanır.", "Ankara'da açılmıştır."],
      "Sevr Antlaşması'nın özelliği": ["Osmanlı Devleti'ni parçalamayı amaçlamıştır.", "TBMM tarafından tanınmamıştır.", "Hukuken geçersiz bir antlaşmadır.", "Ölü doğmuş bir antlaşma olarak bilinir."]}
OL3 = [(1920.1, "Misak-ı Millî'nin kabulü (28 Ocak)"), (1920.3, "İstanbul'un resmen işgali (16 Mart)"), (1920.4, "TBMM'nin açılması (23 Nisan)"), (1920.8, "Sevr Antlaşması (10 Ağustos)")]
S3 = [("Misak-ı Millî Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir.", True, ""), ("TBMM İstanbul'da açılmıştır.", False, "Ankara'da açılmıştır"), ("Sevr Antlaşması Osmanlı Mebusan Meclisi'nde onaylanmıştır.", False, "meclis kapalı olduğundan onaylanmamıştır"),
      ("TBMM'nin açılması ile millî egemenlik ilkesi uygulamaya konmuştur.", True, ""), ("Misak-ı Millî kararlarında kapitülasyonlar reddedilmiştir.", True, ""), ("TBMM güçler ayrılığı ilkesini benimsemiştir.", False, "güçler birliği ilkesini benimsemiştir"),
      ("Hıyanet-i Vataniye Kanunu ayaklanmalara karşı çıkarılmıştır.", True, ""), ("İstanbul'un resmen işgali TBMM'nin açılmasını hızlandırmıştır.", True, ""), ("Sevr Antlaşması Türk milleti tarafından kabul görmüştür.", False, "kabul edilmemiştir")]
K[3] = konu(F3, G3, S3, 'tb', "Misak-ı Millî, TBMM ve Sevr", ekstra=["Lozan Antlaşması'nın özelliği"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"),
  ekz=[sira_s([o for _, o in OL3], "Gerçekleşme", 'tbs1', 3)], ekc=[sira_s([o for _, o in OL3], "Gerçekleşme", 'tbs2', 4)])
SU = S1 + S2 + S3
U = unite([(F1, G1), (F2, G2), (F3, G3)], SU, "Millî uyanış", ekstra=["inkılap"], ek=[sira_s([o for _, o in sorted(OL2 + OL3)], "Gerçekleşme", 'us', 4), sira_s([o for _, o in sorted(OL1)], "Gerçekleşme", 'us2', 3)])
