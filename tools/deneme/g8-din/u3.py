# 8. sınıf Din Kültürü · 3. ünite: Din ve Sosyal Hayat
K = {}
F1 = [("Din", "İnsanın hayatına anlam veren, inanç, ibadet ve ahlak esaslarından oluşan sistem"), ("Beş temel değer", "İslam'ın korunmasını istediği can, akıl, nesil, mal ve din"),
      ("Canın korunması", "Sağlığa dikkat etmek, trafik kurallarına uymak gibi davranışlarla sağlanan değer"), ("Aklın korunması", "Okumak, öğrenmek; alkol ve uyuşturucudan uzak durmakla sağlanan değer"),
      ("Neslin korunması", "Aileyi korumak ve evliliğe önem vermekle sağlanan değer"), ("Malın korunması", "Helal kazanç, israf etmemek; hırsızlıktan uzak durmakla sağlanan değer"),
      ("Dinin korunması", "İnanç ve ibadet özgürlüğüne saygıyla sağlanan değer"), ("Toplumsal dayanışma", "Dinin bayram, düğün, cenaze gibi ortak değerlerle güçlendirdiği birliktelik")]
G1 = {"canın korunmasıyla ilgili": ["Trafik kurallarına uymak", "Sağlıklı beslenmek", "Şiddetten uzak durmak", "Emniyet kemeri takmak"], "aklın korunmasıyla ilgili": ["Kitap okumak", "Alkolün yasaklanması", "Uyuşturucudan uzak durmak", "Kumarın yasaklanması"],
      "malın korunmasıyla ilgili": ["Hırsızlığın yasaklanması", "İsraf etmemek", "Rüşvetin yasaklanması", "Helal kazanç"], "neslin (ailenin) korunmasıyla ilgili": ["Evliliğe önem vermek", "Aile bağlarını güçlendirmek", "Anne babaya saygı", "Akraba ziyareti"]}
S1 = [("Din bireye anlam, huzur ve umut verir.", True, ""), ("İslam'ın korunmasını istediği beş değerden biri şöhrettir.", False, "can, akıl, nesil, mal ve dindir"), ("Alkolün yasaklanması aklı korur.", True, ""),
      ("Hırsızlığın yasaklanması canı korur.", False, "malı korur"), ("Trafik kurallarına uymak canın korunmasıyla ilgilidir.", True, ""), ("Din toplumda yardımlaşma ve dayanışmayı artırır.", True, ""),
      ("İnancından dolayı birini dışlamak dinin korunmasına uygundur.", False, "inanç özgürlüğüne aykırıdır"), ("Bayramlar toplumsal birlikteliği güçlendirir.", True, ""), ("İsraf etmemek malın korunmasıyla ilgilidir.", True, "")]
K[1] = konu(F1, G1, S1, 'ds', "Din, birey ve toplum; temel değerler", ekstra=["zamanın korunmasıyla ilgili"],
  gq=("“{x}” hangi değerin korunmasıyla ilgilidir?", "Aşağıdakilerden hangisi {g} bir davranıştır?", "Aşağıdakilerden hangisi {g} bir davranış değildir?"),
  KC=[("“Kişi, yaptığı işi en güzel şekilde yapmalıdır.” anlayışıyla çalışan bir öğrenci ve “Komşusu açken tok yatan bizden değildir.” hadisini rehber edinen bir aile, dinin hangi işlevlerini yansıtır?", "Bireyi ahlaka yönlendirme ve toplumda dayanışmayı artırma", ["Yalnızca ibadetleri düzenleme", "Toplumu bölme", "Bireyi sorumluluktan kurtarma"], "Din bireye ve topluma yön verir.")])
F2 = [("Hz. Yakup", "Hz. Yusuf'un babası olan peygamber"), ("Hz. Yusuf", "Kardeşlerince kuyuya atılan, Mısır'da yönetici olan peygamber"), ("Kuyu", "Kıskanç kardeşlerin Hz. Yusuf'u attığı yer"),
      ("Zindan", "Hz. Yusuf'un haksız yere suçlanarak atıldığı yer"), ("Rüya yorumu", "Hz. Yusuf'un hükümdarın rüyasını 7 bolluk ve 7 kıtlık yılı olarak açıklaması"), ("Ahsenü'l-kasas", "Kur'an'ın Hz. Yusuf kıssası için kullandığı “kıssaların en güzeli” ifadesi"),
      ("Asr suresi", "Zamana yemin ederek insanın ziyanda olduğunu bildiren 103. sure"), ("Salih amel", "İyi ve yararlı iş"), ("Hakkı tavsiye etmek", "Asr suresine göre ziyandan kurtulmanın yollarından biri")]
G2 = {"Hz. Yusuf kıssasının dersi": ["Sabır", "İffet", "Dürüstlük", "Affedicilik", "Kıskançlığın zararı"], "Asr suresine göre ziyandan kurtulmanın yolu": ["İman etmek", "Salih amel işlemek", "Hakkı tavsiye etmek", "Sabrı tavsiye etmek"]}
S2 = [("Hz. Yusuf'un babası Hz. Yakup'tur.", True, ""), ("Hz. Yusuf'u kuyuya komşuları atmıştır.", False, "kıskanç kardeşleri atmıştır"), ("Hz. Yusuf kıtlık yıllarında halkı açlıktan kurtarmıştır.", True, ""),
      ("Hz. Yusuf kardeşlerini affetmemiştir.", False, "affetmiştir"), ("Asr suresi zamanın değerine dikkat çeker.", True, ""), ("Asr suresi 3 ayettir.", True, ""),
      ("Hz. Yusuf hükümdarın rüyasını 7 bolluk ve 7 kıtlık yılı olarak yorumlamıştır.", True, ""), ("Asr suresine göre bütün insanlar istisnasız ziyandadır.", False, "iman edip iyi iş yapanlar ve hakkı, sabrı tavsiye edenler hariç"), ("Kur'an Hz. Yusuf kıssasını kıssaların en güzeli olarak anar.", True, "")]
SQ = ["Kardeşlerinin Hz. Yusuf'u kuyuya atması", "Bir kervanın onu bulup Mısır'a götürmesi", "Haksız yere zindana atılması", "Hükümdarın rüyasını yorumlaması", "Mısır'ın hazinesinden sorumlu olması", "Kardeşlerini affedip ailesine kavuşması"]
K[2] = konu(F2, G2, S2, 'yu', "Hz. Yusuf ve Asr suresi", ekstra=["Mâûn suresinin mesajı", "Hz. Şuayb kıssasının dersi"], ekz=[sira_s(SQ, "Hz. Yusuf'un hayatındaki olayların", 'yus1', 3)], ekc=[sira_s(SQ, "Hz. Yusuf'un hayatındaki olayların", 'yus2', 4)])
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Din ve sosyal hayat", ekstra=["zekâtın şartı"], ek=[sira_s(SQ, "Hz. Yusuf'un hayatındaki olayların", 'yuU', 4)])
