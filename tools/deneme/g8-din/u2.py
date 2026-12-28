# 8. sınıf Din Kültürü · 2. ünite: Zekât ve Sadaka
K = {}
F1 = [("Zekât", "Dinen zengin sayılan Müslümanın malının belli bir kısmını Allah rızası için ihtiyaç sahiplerine vermesi"), ("Nisap", "Zekâtın farz olması için gereken en az mal miktarı (80,18 g altın veya değeri)"),
      ("Öşür", "Toprak ürünlerinden verilen zekât"), ("Kırkta bir", "Para, altın ve ticaret mallarında zekât oranı (%2,5)"), ("Mali ibadet", "Mal ile yapılan ibadet; zekât gibi"),
      ("Nema (artıcılık)", "Zekâta tabi malın artma, çoğalma özelliği taşıması"), ("Hicri yıl", "Malın üzerinden geçmesi gereken bir yıllık süre (kameri takvime göre)"), ("Bereket", "Zekât kelimesinin anlamlarından biri; artma ve çoğalma")]
G1 = {"zekâtın farz olma şartı": ["Müslüman olmak", "Akıllı ve ergen olmak", "Nisap miktarı mala sahip olmak", "Malın üzerinden bir yıl geçmesi", "Malın artıcı (nema) özellikte olması"],
      "zekâtın bireye ve topluma yararı": ["Zengin ile yoksul arasında sevgi bağı kurar.", "Malı temizler ve bereketlendirir.", "Cimrilik duygusunu azaltır.", "Toplumsal dayanışmayı güçlendirir."]}
def zk_s(R):
    m = R.choice([40000, 80000, 120000, 200000, 60000, 100000, 160000, 240000])
    if ('zk', m) in KUL: raise Atla
    KUL.add(('zk', m)); z = m // 40
    return q(f"Zekâtla yükümlü bir kişinin üzerinden bir yıl geçmiş {sayi(m)} TL birikimi vardır. Vermesi gereken zekât kaç TL'dir?", f"{sayi(z)} TL", sec(R, f"{sayi(z)} TL", [f"{sayi(m // 10)} TL", f"{sayi(m // 20)} TL", f"{sayi(m // 100)} TL", f"{sayi(m * 4 // 100)} TL"]), f"Kırkta bir (%2,5): {sayi(m)} ÷ 40 = {sayi(z)} TL.")
S1 = [("Zekât İslam'ın beş şartından biridir.", True, ""), ("Para ve ticaret mallarında zekât oranı %4'tür.", False, "kırkta bir yani %2,5'tir"), ("Toprak ürünlerinden verilen zekâta öşür denir.", True, ""),
      ("Zekât bedenle yapılan bir ibadettir.", False, "mali bir ibadettir"), ("Nisap hesabında temel ihtiyaçlar ve borçlar düşülür.", True, ""), ("Zekât kelimesi artma, bereket ve temizlenme anlamlarına gelir.", True, ""),
      ("Çocuklar ve akıl hastaları zekâtla yükümlüdür.", False, "Hanefi görüşüne göre yükümlü değildir"), ("Zekât toplumsal dayanışmayı güçlendirir.", True, ""), ("Zekât için malın üzerinden bir yıl geçmesi gerekir.", True, "")]
K[1] = konu(F1, G1, S1, 'zk', "Zekât ibadeti", ekstra=["orucu bozan durum", "namazın farzı"], ekk=[zk_s], ekz=[zk_s], ekc=[zk_s],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"))
F2 = [("Sadaka", "Allah rızası için gönüllü olarak yapılan her türlü iyilik ve yardım"), ("Sadaka-i cariye", "Sevabı sürekli devam eden sadaka: çeşme, okul, kütüphane yaptırmak"),
      ("Fitre (sadaka-i fıtr)", "Ramazan ayında bayram namazından önce verilmesi gereken sadaka"), ("Fakir", "Zekât verilecek sekiz gruptan, ihtiyacını karşılayamayan kişi"),
      ("Yolda kalmış", "Memleketinde malı olsa da yolculukta parasız kalan kişi"), ("Borçlu", "Borcunu ödeyemeyecek durumda olan, zekât verilebilecek kişi"), ("Tevbe suresi 60. ayet", "Zekât verilecek sekiz grubun sayıldığı ayet"),
      ("Güler yüz", "Hadiste sadaka sayılan, maddi olmayan iyilik")]
G2 = {"zekât verilebilecek kişi": ["Fakirler", "Yoksullar (miskinler)", "Borçlular", "Yolda kalmışlar", "Kardeşler (ihtiyaç sahibiyse)"],
      "zekât verilemeyecek kişi": ["Anne ve baba", "Dede ve nine", "Çocuklar ve torunlar", "Eş"],
      "sadaka-i cariye örneği": ["Okul yaptırmak", "Çeşme yaptırmak", "Kütüphane kurmak", "Faydalı bir kitap yazmak", "Ağaç dikmek"]}
S2 = [("Kişi zekâtını ihtiyaç sahibi kardeşine verebilir.", True, ""), ("Kişi zekâtını anne babasına verebilir.", False, "bakımları zaten onun sorumluluğundadır"), ("Sadaka yalnızca para yardımıdır.", False, "güler yüz bile sadakadır"),
      ("Fitre bayram namazından önce verilmelidir.", True, ""), ("Zekât verilecek gruplar Tevbe suresinde sayılır.", True, ""), ("Yoldaki bir engeli kaldırmak sadakadır.", True, ""),
      ("Sadaka-i cariyenin sevabı kısa sürede biter.", False, "sevabı sürekli devam eder"), ("Kişi zekâtını eşine veremez.", True, ""), ("Fitre, durumu iyi olan Müslümanın kendisi ve bakmakla yükümlü olduğu kişiler için verilir.", True, "")]
K[2] = konu(F2, G2, S2, 'sd', "Zekât verilecek yerler, sadaka ve fitre", ekstra=["kurban kesilecek kişi"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?"),
  KC=[("Zeynep Hanım mahallesine bir çeşme yaptırmış, komşusunun yaşlı annesine her gün güler yüzle selam vermiştir. Bu davranışlar için ne söylenebilir?", "İkisi de sadakadır; çeşme sadaka-i cariye niteliğindedir.", ["Yalnızca çeşme sadakadır.", "İkisi de zekâttır.", "Selam vermek fitre yerine geçer."], "Güler yüz sadaka; çeşme sevabı süren sadaka.")])
F3 = [("Hz. Şuayb", "Medyen halkına gönderilen, onları ölçü ve tartıda dürüstlüğe çağıran peygamber"), ("Medyen halkı", "Ticaretle uğraşan, ölçü ve tartıda hile yapan topluluk"),
      ("Kul hakkı", "Başkasının hakkını yemek; Hz. Şuayb kıssasında vurgulanan konu"), ("Mâûn suresi", "Yetimi itip yoksulu doyurmayanları ve gösteriş için ibadet edenleri eleştiren 107. sure"),
      ("Mâûn", "“En küçük yardım” anlamına gelen kelime"), ("Yetim", "Babası ölmüş çocuk; Mâûn suresinde korunması istenen kişi"), ("Riya", "Gösteriş için ibadet etmek"), ("Helak", "Hz. Şuayb'ı dinlemeyen kavmin yok olması")]
G3 = {"Hz. Şuayb kıssasının mesajı": ["Ticarette dürüst olmak", "Ölçü ve tartıyı tam yapmak", "Kul hakkına saygı göstermek", "Tek Allah'a inanmak"],
      "Mâûn suresinin mesajı": ["Yetimi korumak", "Yoksulu doyurmaya teşvik etmek", "Gösteriş için ibadet etmemek", "Küçük yardımları bile engellememek"]}
S3 = [("Hz. Şuayb Medyen halkına gönderilmiştir.", True, ""), ("Medyen halkı ticarette dürüst davranıyordu.", False, "ölçü ve tartıda hile yapıyordu"), ("Mâûn suresi 107. suredir.", True, ""),
      ("Mâûn suresi yardımlaşmanın önemini vurgular.", True, ""), ("Mâûn suresi gösteriş için ibadet edenleri över.", False, "eleştirir"), ("Hz. Şuayb kıssasının dersi ticarette dürüstlük ve kul hakkıdır.", True, ""),
      ("Mâûn “en küçük yardım” demektir.", True, ""), ("Mâûn suresi 3 ayettir.", False, "7 ayettir"), ("Gerçek inanç ibadetle birlikte ihtiyaç sahiplerini gözetmeyi gerektirir.", True, "")]
K[3] = konu(F3, G3, S3, 'sm', "Hz. Şuayb ve Mâûn suresi", ekstra=["Asr suresinin mesajı", "Hz. Yusuf kıssasının mesajı"])
SU = S1 + S2 + S3
U = unite([(F1, G1), (F2, G2), (F3, G3)], SU, "Zekât ve sadaka", ekstra=["kader"], ek=[zk_s])
