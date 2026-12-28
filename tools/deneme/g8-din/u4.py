# 8. sınıf Din Kültürü · 4. ünite: Kur'an ve İnsan
K = {}
F1 = [("Akıl", "Kur'an'a göre insana verilen, doğruyu yanlıştan ayırma gücü"), ("İrade", "İnsana verilen seçme ve karar verme özgürlüğü"), ("Sorumluluk", "İnsanın yaptıklarının hesabını verecek olması"),
      ("Hidayet", "Kur'an'ın insanı doğru yola iletmesi"), ("Muamelat", "Alışveriş, miras, sözleşme gibi insanlar arası ilişkiler"), ("Ahsen-i takvim", "İnsanın en güzel biçimde yaratılmış olması"),
      ("Zaaf", "Kur'an'ın uyardığı acelecilik, nankörlük, cimrilik gibi eğilimler"), ("Vahiy", "Allah'ın peygamberlerine bildirdiği ilahi mesaj"), ("Rehber", "Kur'an'ın insana yol gösteren bir kitap olması")]
G1 = {"Kur'an'ın insana yön verdiği alan: inanç": ["Allah'ın birliğine iman", "Ahiret inancı", "Peygamberlere iman"], "Kur'an'ın insana yön verdiği alan: ibadet": ["Namaz", "Oruç", "Hac"],
      "Kur'an'ın insana yön verdiği alan: muamelat": ["Alışverişte dürüstlük", "Borcun yazılması", "Komşu hakkı", "Miras paylaşımı"]}
S1 = [("Kur'an'a göre insan en güzel biçimde yaratılmıştır.", True, ""), ("Kur'an'a göre insan yalnızca kötülüğe yatkındır.", False, "iyiliğe de kötülüğe de yönelebilir"), ("Kur'an'ın insanı doğru yola iletmesine hidayet denir.", True, ""),
      ("Alışveriş ve sözleşme konuları muamelattır.", True, ""), ("İnsan yaptıklarından sorumlu değildir.", False, "akıl ve irade sahibi olduğu için sorumludur"), ("Kur'an insanı acelecilik ve nankörlük gibi zaaflara karşı uyarır.", True, ""),
      ("Kur'an yalnızca ibadetlerle ilgili hükümler içerir.", False, "inanç, ibadet, ahlak ve muamelata yön verir"), ("Akıl doğruyu yanlıştan ayırma gücüdür.", True, ""), ("Kur'an borcun yazılmasını tavsiye eder.", True, "")]
K[1] = konu(F1, G1, S1, 'ki', "Kur'an'da insan ve Kur'an'ın rehberliği", ekstra=["sanat dalı"],
  gq=("“{x}” hangisiyle ilgilidir?", "Aşağıdakilerden hangisi “{g}” başlığına girer?", "Aşağıdakilerden hangisi “{g}” başlığına girmez?"))
F2 = [("Muhammedü'l-Emin", "Peygamberimizin peygamberlikten önce de anıldığı “güvenilir Muhammed” lakabı"), ("Hacerü'l-Esved olayı", "Kâbe onarılırken çıkan anlaşmazlığın herkesi memnun edecek şekilde çözülmesi"),
      ("Taif", "Peygamberimizi taşlayan, ancak onun beddua etmeyip hidayet dilediği şehir halkı"), ("Hicret", "Mekke'den Medine'ye göç; bu sırada emanetleri sahiplerine vermesi için Hz. Ali görevlendirildi"),
      ("Ahzâb suresi 21. ayet", "“Allah'ın Resulünde sizin için güzel bir örnek vardır.” ayeti"), ("Kul ve elçi", "Peygamberimizin hem insan olması hem de vahiy alması yönü"),
      ("Merhamet", "“Merhamet etmeyene merhamet olunmaz.” hadisinde vurgulanan değer"), ("Üsve-i hasene", "Peygamberimizin insanlar için en güzel örnek olması")]
G2 = {"güvenilirliğine örnek": ["Muhammedü'l-Emin olarak anılması", "Müşriklerin bile emanetlerini ona bırakması", "Hicrette emanetleri sahiplerine iade ettirmesi", "Hacerü'l-Esved anlaşmazlığında hakem seçilmesi"],
      "merhametine örnek": ["Taif halkına beddua etmemesi", "Çocukları sevip onlara selam vermesi", "Hayvanlara merhametli davranılmasını istemesi", "Düşmanlarını affetmesi"]}
S2 = [("Peygamberimiz peygamberlikten önce de güvenilir olarak tanınırdı.", True, ""), ("Peygamberimiz Taif halkına beddua etmiştir.", False, "beddua etmemiş, hidayet dilemiştir"), ("Peygamberimiz de diğer insanlar gibi yer, içer, uyurdu.", True, ""),
      ("Peygamberimizi diğer insanlardan ayıran özelliği vahiy almasıdır.", True, ""), ("Hicrette emanetleri teslim etmesi için Hz. Ebubekir görevlendirilmiştir.", False, "Hz. Ali görevlendirilmiştir"), ("Hacerü'l-Esved olayı Peygamberimizin adaletini ve güvenilirliğini gösterir.", True, ""),
      ("Peygamberimiz hayvanlara merhametli davranılmasını istemiştir.", True, ""), ("Peygamberimiz insan üstü özelliklere sahip bir varlıktır.", False, "Allah'ın kulu ve elçisidir"), ("Ahzâb suresi 21. ayet Peygamberimizi güzel örnek olarak tanıtır.", True, "")]
K[2] = konu(F2, G2, S2, 'hm', "Hz. Muhammed'in güvenilirliği ve merhameti", ekstra=["cömertliğine örnek", "cesaretine örnek"],
  gq=("“{x}” Peygamberimizin hangi özelliğine örnektir?", "Aşağıdakilerden hangisi Peygamberimizin “{g}” başlığına girer?", "Aşağıdakilerden hangisi Peygamberimizin “{g}” başlığına girmez?"),
  KC=[("Hacerü'l-Esved'i yerine koyma konusunda kabileler anlaşamayınca Peygamberimiz taşı bir örtünün üzerine koydu ve her kabileden birine örtünün bir ucundan tutturdu. Bu olay onun hangi özelliğini gösterir?", "Adaletli ve barışı koruyan bir çözüm üretmesini", ["Kabileleri birbirine düşürmesini", "Tek başına karar vermeyi sevmesini", "Kâbe'nin onarımına karşı olmasını"], "Herkesi memnun eden adil çözüm.")])
F3 = [("Hz. Lokman", "Kur'an'da oğluna verdiği öğütlerle anılan bilge kişi"), ("Lokman suresi 12-19", "Hz. Lokman'ın öğütlerinin yer aldığı ayetler"), ("Ayetelkürsi", "Bakara suresinin 255. ayeti; Allah'ın sıfatlarını anlatır"),
      ("Hay", "Ayetelkürsi'de geçen, Allah'ın diri olduğunu bildiren sıfat"), ("Kayyum", "Ayetelkürsi'de geçen, Allah'ın her şeyi ayakta tutan olduğunu bildiren sıfat"), ("Kürsi", "Ayetelkürsi'de Allah'ın gökleri ve yeri kaplayan hükümranlığı"),
      ("Şirk", "Allah'a ortak koşmak; Hz. Lokman'ın oğlunu sakındırdığı ilk şey"), ("Kibir", "Büyüklenmek; Hz. Lokman'ın yasakladığı davranış")]
G3 = {"Hz. Lokman'ın öğüdü": ["Allah'a ortak koşma.", "Anne babana iyilik et.", "Namazı kıl.", "İyiliği öğütle, kötülükten sakındır.", "Başına gelenlere sabret.", "Kibirlenerek yürüme.", "Sesini alçalt."],
      "Ayetelkürsi'de anlatılan": ["Allah diridir (Hay).", "O'nu uyuklama ve uyku tutmaz.", "Göklerde ve yerde ne varsa O'nundur.", "O'nun kürsüsü gökleri ve yeri kaplar."]}
S3 = [("Ayetelkürsi ayrı bir suredir.", False, "Bakara suresinin 255. ayetidir"), ("Hz. Lokman oğluna Allah'a ortak koşmamasını öğütlemiştir.", True, ""), ("“Sesini alçalt.” öğüdü görgü kurallarıyla ilgilidir.", True, ""),
      ("Ayetelkürsi Allah'ın sıfatlarını anlatır.", True, ""), ("Hz. Lokman kibirlenmeyi övmüştür.", False, "kibirden sakındırmıştır"), ("Ayetelkürsi'ye göre Allah'ı uyku tutmaz.", True, ""),
      ("Hz. Lokman'ın öğütleri Bakara suresinde yer alır.", False, "Lokman suresinde yer alır"), ("Hz. Lokman anne babaya iyilik etmeyi öğütlemiştir.", True, ""), ("Ayetelkürsi Allah'ın bilgi ve gücünün sınırsızlığını vurgular.", True, "")]
K[3] = konu(F3, G3, S3, 'lk', "Hz. Lokman'dan öğütler ve Ayetelkürsi", ekstra=["Asr suresinde anlatılan", "Mâûn suresinde anlatılan"])
SU = S1 + S2 + S3
U = unite([(F1, G1), (F2, G2), (F3, G3)], SU, "Kur'an ve insan", ekstra=["zekâtın şartı"])
