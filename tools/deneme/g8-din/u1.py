# 8. sınıf Din Kültürü · 1. ünite: Kader İnancı
K = {}
F1 = [("Kader", "Allah'ın olacak her şeyin zamanını, yerini ve özelliklerini ezelden bilmesi ve belirlemesi"), ("Kaza", "Kaderde belirlenen şeylerin zamanı gelince gerçekleşmesi"),
      ("Sünnetullah", "Allah'ın evrene koyduğu değişmeyen yasalar"), ("Fiziki yasa", "Yer çekimi, suyun belirli sıcaklıkta kaynaması gibi madde ile ilgili düzen"),
      ("Biyolojik yasa", "Canlıların doğması, büyümesi, yaşlanması gibi canlılarla ilgili düzen"), ("Toplumsal yasa", "Adaletin toplumları ayakta tutması gibi toplumlarla ilgili düzen"),
      ("Psikolojik yasa", "İnsanın sevinmesi, üzülmesi, korkması gibi ruh hâliyle ilgili düzen"), ("Ahlaki yasa", "İyiliğin güzel, kötülüğün çirkin görülmesi gibi davranışlarla ilgili düzen"),
      ("Ölçü (takdir)", "Evrendeki her şeyin belli bir miktar ve dengeyle yaratılması")]
G1 = {"fiziki yasa örneği": ["Yer çekimi", "Suyun deniz seviyesinde 100 °C'de kaynaması", "Gece ile gündüzün oluşması", "Metallerin ısınınca genleşmesi"],
      "biyolojik yasa örneği": ["Canlıların doğup büyümesi", "Bitkilerin fotosentez yapması", "İnsanın yaşlanması", "Kalıtsal özelliklerin aktarılması"],
      "toplumsal yasa örneği": ["Adaletin toplumu ayakta tutması", "Haksızlığın toplumları çökertmesi", "Emek verenin kazanması", "Dayanışmanın toplumu güçlendirmesi"],
      "psikolojik yasa örneği": ["Sevilen birine kavuşunca sevinmek", "Tehlike karşısında korkmak", "Haksızlığa uğrayınca öfkelenmek", "Başarıya ulaşınca mutlu olmak"]}
S1 = [("Kader inancı İslam'ın iman esaslarından biridir.", True, ""), ("Kaza, din kültüründe trafik kazası anlamına gelir.", False, "gerçekleşme anlamına gelir"), ("Evrendeki değişmeyen yasalara sünnetullah denir.", True, ""),
      ("Evrendeki yasalar zamanla rastgele değişir.", False, "yasalar değişmez"), ("Bilim insanları evreni yasaların düzenli olması sayesinde inceleyebilir.", True, ""), ("Yer çekimi biyolojik bir yasadır.", False, "fiziki bir yasadır"),
      ("“Emek veren kazanır.” toplumsal bir yasaya örnektir.", True, ""), ("Allah evreni belli bir ölçü ve düzen içinde yaratmıştır.", True, ""), ("Kader, Allah'ın her şeyi ezelden bilmesi ve belirlemesidir.", True, ""),
      ("Bitkilerin fotosentez yapması fiziki bir yasadır.", False, "biyolojik bir yasadır")]
K[1] = konu(F1, G1, S1, 'kd', "Kader, kaza ve evrendeki yasalar", ekstra=["ibadet örneği"],
  gq=("“{x}” hangi yasaya örnektir?", "Aşağıdakilerden hangisi bir {g}dir?", "Aşağıdakilerden hangisi bir {g} değildir?"),
  KC=[("“Ekmeği kim yaparsa yapsın, un, su ve maya doğru ölçüde karıştırılıp pişirilmezse ekmek olmaz.” Bu örnek aşağıdakilerden hangisini en iyi açıklar?", "Evrendeki olayların belli yasalara bağlı olarak gerçekleştiğini", ["İnsanın iradesinin olmadığını", "Her şeyin tesadüfen olduğunu", "Kaderin trafik kazası anlamına geldiğini"], "Belirli sebepler belirli sonuçları doğurur: sünnetullah.")])
F2 = [("Külli irade", "Allah'ın her şeyi kapsayan sınırsız iradesi"), ("Cüz'i irade", "İnsana verilmiş sınırlı seçme gücü"), ("İhtiyari davranış", "İnsanın kendi isteğiyle yaptığı, sorumlu olduğu davranış"),
      ("Iztırari durum", "İnsanın elinde olmayan, sorumlu tutulmadığı durum"), ("Ecel", "Canlının hayatının sona ermesi, ölüm vakti"), ("Ömür", "Doğumla ölüm arasındaki süre"),
      ("Rızık", "Allah'ın canlılara verdiği yiyecek, bilgi, sağlık gibi her türlü nimet"), ("Tevekkül", "Gereken bütün çabayı gösterdikten sonra sonucu Allah'a bırakmak"),
      ("Hayır ve şer", "İyilik ve kötülük"), ("Afet", "Deprem, sel gibi büyük zararlara yol açan olay")]
G2 = {"ihtiyari davranış": ["Ders çalışmak", "Yalan söylememek", "Arkadaşına yardım etmek", "Sigara içmemek", "Trafik kurallarına uymak"],
      "ıztırari durum": ["Göz rengi", "Boy uzunluğu", "Doğduğu yer", "Kalp atışı", "Anne babasının kim olduğu"]}
S2 = [("İnsan yalnızca ihtiyari davranışlarından sorumludur.", True, ""), ("Göz rengi insanın sorumlu olduğu bir davranıştır.", False, "ıztırari bir durumdur"), ("Tevekkül çalışmadan sonucu beklemektir.", False, "önce çaba, sonra tevekküldür"),
      ("“Deveni bağla, sonra tevekkül et.” hadisi çabanın önemini vurgular.", True, ""), ("Rızık yalnızca yiyecek ve içecekten ibarettir.", False, "bilgi, sağlık gibi her türlü nimettir"), ("Kötü davranışları kadere yüklemek doğru değildir.", True, ""),
      ("Cüz'i irade insanın sınırlı seçme gücüdür.", True, ""), ("Külli irade insana aittir.", False, "Allah'a aittir"), ("Allah insana akıl ve irade vermiştir.", True, ""), ("Depremde güvenli binalar yapmak kader inancıyla çelişmez.", True, "")]
K[2] = konu(F2, G2, S2, 'ir', "İnsan iradesi ve kaderle ilgili kavramlar", ekstra=["ibadet", "toplumsal yasa"],
  gq=("“{x}” hangisine örnektir?", "Aşağıdakilerden hangisi {g} örneğidir?", "Aşağıdakilerden hangisi {g} örneği değildir?"),
  KZ=[("Sınava hiç çalışmayan bir öğrencinin düşük not alınca “Kaderimde varmış.” demesi için ne söylenebilir?", "Sorumluluğunu kadere yüklediği için yanlış bir tutumdur.", ["Doğru bir tevekkül örneğidir.", "Iztırari bir davranıştır.", "Cüz'i iradenin olmadığını gösterir."], "İnsan ihtiyari davranışlarından sorumludur.")],
  KC=[("Bir çiftçi tarlasını sürer, tohumu eker, sular, ilaçlar ve sonra “Gerisi Allah'tan.” der. Bu tutum hangi kavramla açıklanır?", "Tevekkül", ["Ecel", "Iztırari durum", "Külli irade"], "Çaba + sonucu Allah'a bırakmak = tevekkül."),
      ("I. Ders çalışmak<br>II. Göz renginin kahverengi olması<br>III. Yalan söylememek<br>IV. Kalbin atması<br>Hangileri insanın sorumlu tutulduğu davranışlardır?", "I ve III", ["II ve IV", "I, II ve III", "Yalnız IV"], "İhtiyari davranışlar: I ve III.")])
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Kader inancı", ekstra=["zekât"],
  UC=[("“Kim zerre miktarı hayır işlerse onun karşılığını görür; kim de zerre miktarı şer işlerse onun karşılığını görür.” (Zilzâl, 7-8) ayeti aşağıdakilerden hangisini vurgular?", "İnsanın kendi iradesiyle yaptıklarından sorumlu olduğunu", ["İnsanın hiçbir şeyden sorumlu olmadığını", "Evrendeki yasaların değiştiğini", "Rızkın yalnızca yiyecek olduğunu"], "Yapılan her iyilik ve kötülüğün karşılığı vardır.")])
