# 8. sınıf Din Kültürü · 5. ünite: Müslümanların Bilim ve Kültüre Katkısı
K = {}
F1 = [("“Oku!” emri", "Kur'an'ın ilk inen ayetinin başladığı, bilgiye verilen önemi gösteren emir"), ("Beytü'l-Hikme", "Abbasiler döneminde Bağdat'ta kurulan çeviri, araştırma ve kütüphane merkezi"),
      ("Nizamiye Medreseleri", "Selçuklular döneminde kurulan düzenli eğitim kurumları"), ("Endülüs (Kurtuba)", "Büyük kütüphaneleri ve üniversiteleriyle Avrupa'yı etkileyen merkez"),
      ("Rasathane", "Merağa, Semerkand ve İstanbul'da kurulan gözlemevi"), ("Vakıf", "Medrese, kütüphane, şifahane gibi kurumları ayakta tutan yardım kuruluşu"),
      ("Şifahane", "İslam medeniyetinde hastaların tedavi edildiği hastane"), ("Medrese", "İslam dünyasında eğitim ve öğretimin yapıldığı okul"), ("Külliye", "Cami, medrese, şifahane ve imaretten oluşan yapı topluluğu")]
G1 = {"Abbasiler (Bağdat)": ["Beytü'l-Hikme", "Çeviri faaliyetleri", "Büyük kütüphaneler"], "Selçuklular": ["Nizamiye Medreseleri", "Kervansaraylar", "Darüşşifalar"],
      "rasathane (gözlemevi) kurulan yer": ["Merağa", "Semerkand (Uluğ Bey)", "İstanbul (Takiyüddin)"]}
S1 = [("Kur'an'ın ilk inen ayeti “Oku!” emriyle başlar.", True, ""), ("Beytü'l-Hikme Selçuklular döneminde kurulmuştur.", False, "Abbasiler döneminde Bağdat'ta kurulmuştur"), ("Nizamiye Medreseleri Selçuklulara aittir.", True, ""),
      ("Vakıflar medrese, kütüphane ve hastanelerin yaşamasını sağlamıştır.", True, ""), ("İslam dini bilim öğrenmeyi önemsememiştir.", False, "ilim öğrenmeyi her Müslümana görev saymıştır"), ("Semerkand'daki rasathane Uluğ Bey ile anılır.", True, ""),
      ("Endülüs Avrupa'nın bilimsel gelişimini etkilemiştir.", True, ""), ("Kur'an insanı evreni gözlemlemeye ve düşünmeye çağırır.", True, ""), ("Şifahaneler eğitim kurumlarıdır.", False, "hastanelerdir")]
K[1] = konu(F1, G1, S1, 'ik', "İslam medeniyeti ve bilimin önemi", ekstra=["Osmanlı'nın kuruluş dönemi"],
  gq=("“{x}” hangisiyle ilişkilidir?", "Aşağıdakilerden hangisi “{g}” ile ilişkilidir?", "Aşağıdakilerden hangisi “{g}” ile ilişkili değildir?"))
F2 = [("Harezmî", "Cebirin kurucusu; “algoritma” kelimesi onun adından gelir"), ("İbn Sina", "El-Kanun fi't-Tıb adlı eseri yüzyıllarca okutulan hekim ve filozof"), ("Biruni", "Dünya'nın çevresini hesaplayan astronom ve coğrafyacı"),
      ("Farabi", "“Muallim-i Sani” (İkinci Öğretmen) olarak anılan filozof"), ("İbn Heysem", "Görmenin ışıkla nasıl oluştuğunu açıklayan optik bilgini"), ("Cezerî", "Otomatik çalışan makineler tasarlayan, sibernetiğin öncüsü"),
      ("Piri Reis", "1513 tarihli dünya haritası ve Kitab-ı Bahriye ile tanınan denizci"), ("Akşemseddin", "Hastalıklara gözle görülmeyen canlıların yol açtığını ileri süren bilgin"),
      ("Ali Kuşçu", "İstanbul'da astronomi ve matematik dersleri veren bilgin"), ("İbn Haldun", "Mukaddime adlı eseriyle sosyolojinin öncüsü sayılan tarihçi")]
G2 = {"tıp alanında çalışan": ["İbn Sina", "Akşemseddin", "Ebubekir Razi"], "matematik ve astronomi alanında çalışan": ["Harezmî", "Biruni", "Ali Kuşçu", "Uluğ Bey"],
      "fizik ve mekanik alanında çalışan": ["İbn Heysem", "Cezerî"], "coğrafya, denizcilik ve tarih alanında çalışan": ["Piri Reis", "İbn Haldun", "Kâtip Çelebi"]}
S2 = [("Muallim-i Sani Farabi'dir.", True, ""), ("Kitab-ı Bahriye İbn Sina'nın tıp kitabıdır.", False, "Piri Reis'in denizcilik kitabıdır"), ("Harezmî cebirin kurucusu sayılır.", True, ""),
      ("Cezerî otomatik makineler tasarlamıştır.", True, ""), ("El-Kanun fi't-Tıb Biruni'ye aittir.", False, "İbn Sina'ya aittir"), ("Biruni Dünya'nın çevresini hesaplamıştır.", True, ""),
      ("İbn Haldun Mukaddime adlı eseri yazmıştır.", True, ""), ("Akşemseddin optik alanında çalışmıştır.", False, "tıp alanında çalışmıştır"), ("“Algoritma” kelimesi Harezmî'nin adından gelir.", True, "")]
K[2] = konu(F2, G2, S2, 'bi', "Müslüman bilim insanları", ekstra=["edebiyat alanında çalışan"],
  gq=("{x} hangi grupta yer alır?", "Aşağıdakilerden hangisi {g} bir bilgindir?", "Aşağıdakilerden hangisi {g} bir bilgin değildir?"),
  KC=[("Bir öğrenci “cebirin kurucusu sayılan ve adı bilgisayar biliminde bir kavrama dönüşen bilgin” hakkında araştırma yapıyor. Öğrenci kimi araştırmaktadır?", "Harezmî", ["İbn Sina", "Piri Reis", "Farabi"], "Algoritma kavramı Harezmî'nin adından gelir.")])
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Müslümanların bilim ve kültüre katkısı", ekstra=["ibadet"])
