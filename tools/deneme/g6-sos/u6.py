# 6. sınıf Sosyal Bilgiler · 6. ünite: Teknoloji ve Sosyal Bilimler
K = {}

# ---------------- K1 Ulaşım, iletişim ve fikrî haklar ----------------
FH = {"Patent": ["Yeni bir makine", "Yeni bir ilaç", "Yeni bir tarım aleti", "Yeni bir elektronik devre", "Enerji tasarruflu yeni bir motor"],
      "Telif hakkı": ["Bir roman", "Bir şarkı", "Bir film", "Bir bilgisayar programı", "Bir resim", "Bir fotoğraf"],
      "Marka": ["Bir firmanın logosu", "Bir ürünün ticari adı", "Bir şirketin amblemi", "Bir hizmetin tanıtım sloganı"]}
IL = [("Posta güvercini", "Geçmişte mektupları uzak yerlere taşıyan kuş"), ("Telgraf", "Elektrik sinyalleriyle mesaj gönderen, Mors alfabesi kullanan araç"), ("Telefon", "Sesi uzak mesafelere ileten araç"),
      ("İnternet", "Bilgisayarları dünya çapında birbirine bağlayan ağ"), ("Matbaa", "Yazılı eserlerin çok sayıda çoğaltılmasını sağlayan buluş"), ("Buharlı tren", "Sanayi İnkılabı'yla ortaya çıkıp kara ulaşımını hızlandıran araç"),
      ("Ulak (menzilhane)", "Osmanlı'da haberleri at değiştirerek ileten görevli ve konak yeri")]
YO = [("İpek Yolu", "Çin'den başlayıp Avrupa'ya uzanan, ipek ve porselen taşınan ticaret yolu"), ("Baharat Yolu", "Hindistan'dan Avrupa'ya baharat taşınan ticaret yolu"),
      ("Kral Yolu", "Lidyalılar tarafından Sardes ile Mezopotamya arasında yapılan yol"), ("Kürk Yolu", "Sibirya'dan Karadeniz'in kuzeyine kürk taşınan ticaret yolu")]
GE = {"geçmişte kullanılan ulaşım-iletişim aracı": ["Posta güvercini", "Ulak", "At arabası", "Kervan", "Duman işareti", "Telgraf"],
      "günümüzde yaygın ulaşım-iletişim aracı": ["Akıllı telefon", "Hızlı tren", "Uçak", "E-posta", "Görüntülü görüşme", "Sosyal medya"]}
FD = {"fikrî haklara saygılı davranış": ["Kitabın orijinalini satın almak", "Alıntı yaparken kaynak göstermek", "Lisanslı yazılım kullanmak", "İzin alarak fotoğraf paylaşmak", "Müziği yasal platformlardan dinlemek"],
      "fikrî haklara aykırı davranış": ["Korsan kitap satın almak", "Bir ödevi kaynak göstermeden kopyalamak", "Lisanssız yazılım kullanmak", "Filmleri izinsiz siteden indirmek", "Başkasının fotoğrafını izinsiz kullanmak"]}
F1 = [("Kültürel etkileşim", "Toplumların birbirinden dil, yemek, sanat ve bilgi alışverişi yapması"), ("Küresel köy", "İletişim teknolojileriyle dünyanın küçük bir köy gibi birbirine bağlanması"),
      ("Patent", "Bir buluşun (icadın) sahibine tanınan koruma hakkı"), ("Telif hakkı", "Fikir ve sanat eserlerinin sahibine tanınan hak"), ("Marka", "Bir ürün ya da hizmeti diğerlerinden ayıran isim veya logo"),
      ("Korsan ürün", "Hak sahibinin izni olmadan çoğaltılıp satılan ürün"), ("Fikrî mülkiyet", "İnsan zihninin ürettiği eser ve buluşlar üzerindeki haklar"), ("Sanayi İnkılabı", "18. yüzyılda buhar gücüyle üretimde makineleşmenin başlaması")]
def sira_s(R):
    xs = [("Posta güvercini", 1), ("Matbaa", 2), ("Telgraf", 3), ("Telefon", 4), ("Radyo", 5), ("Televizyon", 6), ("İnternet", 7), ("Akıllı telefon", 8)]
    a = sorted(R.sample(xs, 3), key=lambda x: x[1]); d = " → ".join(x for x, _ in a)
    yan = [" → ".join(x for x, _ in p) for p in [a[::-1], [a[1], a[0], a[2]], [a[0], a[2], a[1]], [a[2], a[0], a[1]]]]
    k = tuple(x for x, _ in a)
    if ('sr', k) in KUL: raise Atla
    KUL.add(('sr', k))
    return q(f"{', '.join(x for x, _ in R.sample(a, 3))} iletişim araçlarının ortaya çıkış sırası (eskiden yeniye) hangisidir?", d, sec(R, d, [y for y in yan if y != d]), f"Sıralama: {d}.")
S1 = [("Bir icadı koruyan hak patenttir.", True, ""), ("Bir şarkıyı koruyan hak patenttir.", False, "telif hakkıdır"), ("Korsan kitap almak yazarın emeğine zarar verir.", True, ""),
      ("İpek Yolu Çin'den Avrupa'ya uzanır.", True, ""), ("İletişim teknolojileri kültürel etkileşimi azaltmıştır.", False, "artırmıştır"),
      ("Matbaa bilginin hızla yayılmasını sağlamıştır.", True, ""), ("Telgraf Mors alfabesi ile çalışır.", True, ""), ("Fikrî haklar yalnızca yetişkinlerin eserlerini korur.", False, "yaşına bakılmaksızın herkesin eserini korur"),
      ("İpek Yolu ile yalnızca mallar değil, bilgi ve kültür de taşınmıştır.", True, ""), ("Bilgisayar programları telif hakkıyla korunur.", True, ""), ("Lisanssız yazılım kullanmak yasaldır.", False, "fikrî haklara aykırıdır")]
K1_K = L([("Bir buluşu (icadı) koruyan hakka ne ad verilir?", "Patent", ["Telif hakkı", "Marka", "Vergi"], "Patent buluşları korur."),
          ("Kervanların ipek ve porselen taşıdığı, Doğu ile Batı'yı bağlayan ticaret yolu hangisidir?", "İpek Yolu", ["Baharat Yolu", "Kral Yolu", "Kürk Yolu"], "İpek Yolu ipek ve porselen ticaretinin yoluydu.")])
K1_Z = L([("İpek Yolu'nun kültürel etkileşime katkısı hangisidir?", "Mallarla birlikte kâğıt, pusula ve fikirlerin de yayılması", ["Yalnızca ipeğin satılması", "Toplumların birbirinden uzaklaşması", "Savaşların artması"], "Ticaret yolları kültür yollarıdır."),
          ("Bir öğrencinin internetten bulduğu bir resmi kaynak göstermeden kendi eseriymiş gibi yarışmaya göndermesi hangi hakkın ihlalidir?", "Telif hakkı", ["Patent", "Seçme hakkı", "Mülkiyet hakkı"], "Resim bir sanat eseridir, telif hakkıyla korunur.")])
K1_C = L([("Bugün bir haberin birkaç saniyede dünyanın her yerine ulaşması, ulaklarla günler süren haberleşmeyle karşılaştırıldığında neyi gösterir?", "İletişim teknolojilerinin dünyayı “küresel köy” hâline getirdiğini", ["İletişimin yavaşladığını", "Kültürel etkileşimin azaldığını", "Teknolojinin iletişimi etkilemediğini"], "Hızlı iletişim dünyayı birbirine yaklaştırır."),
          ("Bir mucidin yeni buluşunu patentle koruma altına almasının topluma yararı nedir?", "Mucitlerin emeği korunduğu için yeni buluş yapmaya teşvik edilmeleri", ["Buluşun hiç kullanılmaması", "Herkesin buluşu izinsiz kopyalaması", "Bilimsel gelişmenin durması"], "Haklar korununca üretim artar.")])
K[1] = {
 'kolay': uret(K1_K + [gs(FH, "“{x}” hangi hakla korunur?", ekstra=["Vergi"]), tn(IL, "“{t}”<br>Bu açıklama hangi araca aittir?", 'il'), tanim_s(F1, bol=(0, 4)), gs(GE, "“{x}” için hangisi söylenebilir?", 'ge', ekstra=["yalnızca askerî amaçlı araç", "henüz icat edilmemiş araç"]), dogru_s(S1, DS("Ulaşım, iletişim ve fikrî haklar"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(FH, "Aşağıdakilerden hangisi {g} ile korunur?", ad='fh2'), gh(FD, "Aşağıdakilerden hangisi {g} örneğidir?"), kv(IL, "{k} için hangisi doğrudur?", 'il2'), tn(YO, "“{t}” Bu hangi yoldur?", 'yo'), sira_s, kavram_s(F1)], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(FD, "Aşağıdakilerden hangisi {g} değildir?", degil=True), sira_s, oncul_s(S1), oncul_s(S1, 4), dogru_s(S1, YS("Fikrî haklar ve iletişim"), yanlis=True), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=3),
}

U = {
 'kolay': uret(L([("Bir roman ya da şarkıyı koruyan hak hangisidir?", "Telif hakkı", ["Patent", "Marka", "Dilekçe hakkı"], "Fikir ve sanat eserlerini telif hakkı korur."),
                  ("Sanayi İnkılabı ile ortaya çıkan ulaşım aracı hangisidir?", "Buharlı tren", ["At arabası", "Kervan", "Yelkenli gemi"], "Buhar gücü ulaşımı hızlandırdı.")]) +
               [gs(FH, "“{x}” hangi hak kapsamında korunur?", 'fhU', ekstra=["Vergi"]), tn(IL, "“{t}” Bu hangi araçtır?", 'ilU'), tn(F1, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(FD, "“{x}” nasıl bir davranıştır?", 'fdU', ekstra=["ekonomik faaliyet", "doğal afet"]), kv(YO, "{k} için hangisi doğrudur?", 'yoU')], 20, tavan=4),
 'zor': uret(L([("Telgrafın icadından önce Osmanlı'da haberler hangi yolla iletilirdi?", "Ulaklar ve menzilhaneler aracılığıyla", ["İnternetle", "Telefonla", "Radyoyla"], "Ulaklar at değiştirerek haber taşırdı.")]) +
             [sira_s, gh(FH, "Hangisi {g} kapsamında korunur?", ad='fhU2'), gh(GE, "Hangisi {g} olarak gösterilebilir?", ad='geU'), gh(FD, "Hangisi {g} olarak gösterilebilir?", ad='fdU2'), kv(F1, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(S1, 3, "Teknoloji ve iletişimle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bir yazılım şirketinin uygulamasının korsan kopyalarının yaygınlaşması şirketi ve toplumu nasıl etkiler?", "Şirketin geliri azalır, yeni yazılım geliştirme isteği ve iş imkânları düşer.", ["Şirketin geliri artar.", "Topluma hiçbir etkisi olmaz.", "Yazılımlar daha kaliteli olur."], "Korsan hem üreticiye hem ekonomiye zarar verir."),
                  ("Matbaanın yaygınlaşmasının toplum üzerindeki en önemli etkisi nedir?", "Kitapların çoğalıp ucuzlamasıyla bilginin geniş kitlelere ulaşması", ["Okuma yazmanın azalması", "Kitapların yok olması", "İletişimin yavaşlaması"], "Matbaa bilgiye erişimi kolaylaştırdı.")]) +
                [sira_s, oncul_s(S1, 4), oncul_s(S1, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(FD, "Hangisi {g} sayılmaz?", degil=True, ad='fdUd'), gh(GE, "Hangisi {g} sayılmaz?", degil=True, ad='geUd'), gh(FH, "Hangisi {g} ile korunmaz?", degil=True, ad='fhUd')], 20, tavan=4),
}
