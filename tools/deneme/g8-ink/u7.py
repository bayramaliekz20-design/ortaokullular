# 8. sınıf İnkılap Tarihi · 7. ünite: Atatürk'ün Ölümü ve Sonrası
K = {}
F1 = [("10 Kasım 1938", "Atatürk'ün İstanbul'da Dolmabahçe Sarayı'nda hayatını kaybettiği tarih"), ("Dolmabahçe Sarayı", "Atatürk'ün son günlerini geçirdiği ve vefat ettiği yer"),
      ("Anıtkabir", "Atatürk'ün naaşının 1953'te nakledildiği, Ankara'daki anıt mezar"), ("Etnografya Müzesi", "Atatürk'ün naaşının Anıtkabir'e nakledilene kadar geçici olarak bekletildiği yer"),
      ("İsmet İnönü", "Atatürk'ün ölümünden sonra cumhurbaşkanı seçilen, “Millî Şef” olarak anılan devlet adamı"), ("Atatürk'ün vasiyeti", "Mal varlığını Türk Tarih ve Türk Dil kurumlarına ve CHP'ye bıraktığı belge"),
      ("Gençliğe Hitabe", "Atatürk'ün Türk gençliğine Cumhuriyet'i koruma görevini verdiği metin"), ("Atatürk'ün eserleri", "Nutuk, Geometri kitabı, Medeni Bilgiler gibi yazılı miraslar")]
G1 = {"Atatürk'ün eseri": ["Nutuk", "Geometri kitabı", "Medeni Bilgiler", "Gençliğe Hitabe", "Zabit ve Kumandan ile Hasbıhal"],
      "Atatürk'ün kurulmasına öncülük ettiği kurum": ["Türk Tarih Kurumu", "Türk Dil Kurumu", "Cumhuriyet Halk Partisi", "Türkiye İş Bankası"]}
S1 = [("Atatürk 10 Kasım 1938'de vefat etmiştir.", True, ""), ("Atatürk Ankara'da vefat etmiştir.", False, "İstanbul'da Dolmabahçe Sarayı'nda vefat etmiştir"), ("Atatürk'ün naaşı 1953'te Anıtkabir'e nakledilmiştir.", True, ""),
      ("Atatürk'ten sonra İsmet İnönü cumhurbaşkanı seçilmiştir.", True, ""), ("Geometri kitabı Atatürk'ün eserlerinden değildir.", False, "Atatürk geometri terimlerini Türkçeleştirerek bu kitabı yazmıştır"), ("Atatürk vasiyetinde Türk Tarih ve Türk Dil kurumlarını unutmamıştır.", True, ""),
      ("Gençliğe Hitabe Cumhuriyet'i korumayı gençliğe emanet eder.", True, ""), ("Atatürk'ün naaşı doğrudan Anıtkabir'e götürülmüştür.", False, "önce Etnografya Müzesi'nde geçici olarak bekletilmiştir"), ("Nutuk Millî Mücadele'yi anlatır.", True, "")]
K[1] = konu(F1, G1, S1, 'ao', "Atatürk'ün ölümü ve bıraktığı eserler", ekstra=["Osmanlı padişahının eseri", "Tanzimat dönemi kurumu"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?"))
F2 = [("II. Dünya Savaşı", "1939–1945 yılları arasında Mihver ve Müttefik devletler arasında yapılan savaş"), ("Mihver devletleri", "Almanya, İtalya ve Japonya'nın oluşturduğu blok"),
      ("Müttefik devletler", "İngiltere, Fransa, ABD ve SSCB'nin yer aldığı blok"), ("Türkiye'nin savaştaki tutumu", "Savaşa fiilen girmeden tarafsızlığını korumaya çalışması"),
      ("Millî Korunma Kanunu", "Savaş yıllarında ekonomik zorluklara karşı çıkarılan kanun"), ("Varlık Vergisi", "Savaş yıllarında olağanüstü gelir sağlamak için bir kez alınan vergi"),
      ("Ekmek karnesi", "II. Dünya Savaşı yıllarında temel gıdanın paylaştırılması için kullanılan belge"), ("Birleşmiş Milletler", "1945'te kurulan, Türkiye'nin kurucu üyeleri arasında yer aldığı örgüt"),
      ("Demokrat Parti", "1946'da kurulan ve 1950 seçimlerini kazanan parti"), ("1950 seçimleri", "Demokrat Parti'nin iktidara geldiği, iktidarın seçimle el değiştirdiği seçim")]
G2 = {"II. Dünya Savaşı'nın Türkiye'ye etkisi": ["Ekmeğin karneyle dağıtılması", "Millî Korunma Kanunu'nun çıkarılması", "Varlık Vergisi'nin alınması", "Askerî harcamaların artması"],
      "çok partili hayata geçiş süreci": ["Millî Kalkınma Partisi'nin kurulması (1945)", "Demokrat Parti'nin kurulması (1946)", "1946 seçimleri", "1950 seçimleri"]}
OL2 = [(1938, "Atatürk'ün vefatı"), (1939, "II. Dünya Savaşı'nın başlaması"), (1945, "Birleşmiş Milletler'in kurulması"), (1946, "Demokrat Parti'nin kurulması"), (1950, "Demokrat Parti'nin iktidara gelmesi"), (1953, "Atatürk'ün naaşının Anıtkabir'e nakli")]
S2 = [("Türkiye II. Dünya Savaşı'nda tarafsızlığını korumaya çalışmıştır.", True, ""), ("II. Dünya Savaşı Türkiye ekonomisini olumlu etkilemiştir.", False, "ekonomik sıkıntılara yol açmıştır"), ("Türkiye Birleşmiş Milletler'in kurucu üyelerindendir.", True, ""),
      ("Demokrat Parti 1950 seçimlerini kazanmıştır.", True, ""), ("Mihver devletleri arasında İngiltere yer alır.", False, "İngiltere Müttefik devletlerdendir"), ("Savaş yıllarında ekmek karneyle dağıtılmıştır.", True, ""),
      ("1950 seçimlerinde iktidar seçimle el değiştirmiştir.", True, ""), ("Türkiye'de kalıcı çok partili hayata 1930'da geçilmiştir.", False, "1946'da geçilmiştir"), ("Millî Korunma Kanunu savaşın ekonomik etkilerine karşı çıkarılmıştır.", True, "")]
K[2] = konu(F2, G2, S2, 'iw', "İkinci Dünya Savaşı ve çok partili hayata geçiş", OL=OL2, ekstra=["Millî Mücadele dönemi", "Lale Devri"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” ile ilgilidir?", "Aşağıdakilerden hangisi “{g}” ile ilgili değildir?"))
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Atatürk'ün ölümü ve sonrası", OL=OL2, ekstra=["dış politika ilkesi"])
