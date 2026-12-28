# 8. sınıf İnkılap Tarihi · 5. ünite: Demokratikleşme Çabaları
K = {}
F1 = [("Terakkiperver Cumhuriyet Fırkası", "1924'te Kâzım Karabekir ve arkadaşlarının kurduğu ilk muhalefet partisi"), ("Şeyh Sait İsyanı", "1925'te çıkan, Terakkiperver Cumhuriyet Fırkası'nın kapatılmasına yol açan isyan"),
      ("Takrir-i Sükûn Kanunu", "Şeyh Sait İsyanı üzerine hükûmete olağanüstü yetkiler veren kanun"), ("Serbest Cumhuriyet Fırkası", "1930'da Atatürk'ün isteğiyle Fethi Okyar tarafından kurulan parti"),
      ("Menemen Olayı", "1930'da Kubilay'ın şehit edildiği, inkılaplara karşı gerçekleşen gerici ayaklanma"), ("Kubilay", "Menemen Olayı'nda şehit edilen yedek subay öğretmen"),
      ("İzmir Suikast Girişimi", "1926'da Atatürk'e yönelik düzenlenen, son anda ortaya çıkarılan suikast planı"), ("Cumhuriyet Halk Fırkası", "Atatürk'ün kurduğu ve uzun süre tek parti olarak iktidarda kalan parti"),
      ("Çok partili hayat", "Farklı görüşlerin siyasi partilerle temsil edildiği, demokrasinin gereği olan sistem")]
G1 = {"çok partili hayata geçiş denemesi": ["Terakkiperver Cumhuriyet Fırkası'nın kurulması", "Serbest Cumhuriyet Fırkası'nın kurulması"],
      "Cumhuriyet'e ve inkılaplara yönelik tehdit": ["Şeyh Sait İsyanı", "Menemen Olayı", "İzmir Suikast Girişimi"],
      "tehditlere karşı alınan önlem": ["Takrir-i Sükûn Kanunu'nun çıkarılması", "İstiklal Mahkemelerinin kurulması", "Suçluların yargılanması"]}
OL1 = [(1923, "Cumhuriyet Halk Fırkası'nın kurulması"), (1924, "Terakkiperver Cumhuriyet Fırkası'nın kurulması"), (1925, "Şeyh Sait İsyanı"), (1926, "İzmir Suikast Girişimi"), (1930, "Serbest Cumhuriyet Fırkası'nın kurulması")]
S1 = [("Terakkiperver Cumhuriyet Fırkası Şeyh Sait İsyanı'ndan sonra kapatılmıştır.", True, ""), ("Serbest Cumhuriyet Fırkası Atatürk'ün isteğiyle kurulmuştur.", True, ""),
      ("Menemen Olayı inkılaplara destek amacıyla yapılmıştır.", False, "inkılaplara karşı gerçekleşen gerici bir ayaklanmadır"), ("Kubilay Menemen Olayı'nda şehit edilmiştir.", True, ""), ("İzmir Suikast Girişimi Atatürk'e yönelik düzenlenmiştir.", True, ""),
      ("Çok partili hayata geçiş denemeleri ilk denemede kalıcı olmuştur.", False, "denemeler başarısız olmuş, kalıcı geçiş 1946'da gerçekleşmiştir"), ("Serbest Cumhuriyet Fırkası kısa bir süre sonra kendini feshetmiştir.", True, ""),
      ("Şeyh Sait İsyanı Cumhuriyet'in laik yapısına yönelik bir tehdittir.", True, ""), ("Takrir-i Sükûn Kanunu demokrasiyi genişletmek için çıkarılmıştır.", False, "isyanı bastırmak için olağanüstü yetkiler vermiştir"), ("Çok partili hayat demokrasinin gereğidir.", True, "")]
K[1] = konu(F1, G1, S1, 'dk', "Çok partili hayata geçiş denemeleri ve tehditler", OL=OL1, ekstra=["ekonomik kalkınma adımı"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"),
  KZ=[("Atatürk'ün Serbest Cumhuriyet Fırkası'nın kurulmasını istemesi onun hangi özelliğini gösterir?", "Demokrasiye ve farklı görüşlerin temsiline önem vermesini", ["Tek parti yönetimini kalıcı kılmak istemesini", "Ekonomiye önem vermemesini", "Dış politikada yalnızlığı tercih etmesini"], "Muhalefet partisi demokrasinin gereğidir.")],
  KC=[("I. Şeyh Sait İsyanı<br>II. Menemen Olayı<br>III. Serbest Cumhuriyet Fırkası'nın kurulması<br>Bunlardan hangileri Cumhuriyet'e yönelik tehdit niteliğindedir?", "I ve II", ["Yalnız III", "I ve III", "I, II ve III"], "III bir demokratikleşme denemesidir."),
      ("Çok partili hayata geçiş denemelerinin başarısız olmasının nedenlerinden biri aşağıdakilerden hangisidir?", "Muhalefet partilerinin inkılap karşıtlarının toplanma yeri hâline gelmesi", ["Halkın seçimlere katılmak istememesi", "Dış devletlerin Türkiye'yi işgal etmesi", "Anayasanın parti kurmayı yasaklaması"], "Bu partiler etrafında inkılap karşıtları toplanmıştır.")])
SU = S1 + [("Türkiye'de kalıcı çok partili hayata 1946'da geçilmiştir.", True, ""), ("Atatürk demokrasiye karşı bir lider olarak bilinir.", False, "demokrasiyi kurmaya ve geliştirmeye çalışmıştır")]
U = unite([(F1, G1)], SU, "Demokratikleşme çabaları", OL=OL1, ekstra=["dış politika ilkesi", "eğitim inkılabı"],
  UK=[("Kubilay hangi olayda şehit edilmiştir?", "Menemen Olayı", ["Şeyh Sait İsyanı", "İzmir Suikast Girişimi", "Sakarya Meydan Muharebesi"], "Kubilay 1930'da Menemen'de şehit edilmiştir."),
      ("1930'da Atatürk'ün isteğiyle kurulan Serbest Cumhuriyet Fırkası'nın kurucusu kimdir?", "Fethi Okyar", ["Kâzım Karabekir", "İsmet İnönü", "Rauf Orbay"], "Fethi Okyar 1930'da kurmuştur.")],
  UZ=[("Terakkiperver Cumhuriyet Fırkası'nın kurucuları arasında aşağıdakilerden hangisi yer alır?", "Kâzım Karabekir", ["Fethi Okyar", "Mehmet Âkif Ersoy", "Halide Edib Adıvar"], "Kâzım Karabekir ve arkadaşları kurmuştur."),
      ("Hükûmete olağanüstü yetkiler veren Takrir-i Sükûn Kanunu hangi olay üzerine çıkarılmıştır?", "Şeyh Sait İsyanı", ["Menemen Olayı", "Cumhuriyet'in ilanı", "Lozan Antlaşması"], "Kanun 1925'te isyan üzerine çıkarılmıştır.")],
  UC=[("Türkiye'de çok partili hayata geçiş denemelerinden sonra kalıcı geçişin 1946'da gerçekleşmesi neyi gösterir?", "Demokrasinin zaman içinde aşamalı olarak yerleştiğini", ["Demokrasinin hiç benimsenmediğini", "Partilerin halk tarafından istenmediğini", "Atatürk döneminde hiç parti kurulmadığını"], "Denemeler kalıcı geçişe zemin hazırlamıştır.")])
