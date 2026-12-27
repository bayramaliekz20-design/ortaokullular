# 7. sınıf Türkçe · 6. ünite: Hak ve Sorumluluklar
# K1 Anlatım bozuklukları · K2 Geçiş ve bağlantı ifadeleri; metinleri karşılaştırma
K = {}

# ---------------- K1 Anlatım bozuklukları ----------------
AB = [("Okula yaya olarak yürüyerek gitti.", "Gereksiz sözcük kullanımı"), ("Yaklaşık beş saat kadar bekledik.", "Gereksiz sözcük kullanımı"), ("Bu kitabı tekrar yeniden okudum.", "Gereksiz sözcük kullanımı"),
      ("Kardeşim başından geçen anısını anlattı.", "Gereksiz sözcük kullanımı"), ("Dedem eski antika eşyaları topluyor.", "Gereksiz sözcük kullanımı"),
      ("Bu konuda çok bilgiç bir öğretmendir.", "Sözcüğün yanlış anlamda kullanılması"), ("Bu çantanın fiyatı çok pahalı.", "Sözcüğün yanlış anlamda kullanılması"), ("Bu ürünün fiyatı oldukça ucuz.", "Sözcüğün yanlış anlamda kullanılması"),
      ("Kesinlikle belki yarın gelir.", "Çelişen anlamlı sözcükler"), ("Galiba yarın kesin yağmur yağacak.", "Çelişen anlamlı sözcükler"), ("Sınavı herhalde mutlaka kazanır.", "Çelişen anlamlı sözcükler"),
      ("Bir güzel çocuk bize hikâye anlattı.", "Sözcüklerin yanlış sıralanması"), ("Bir büyük ev satın aldılar.", "Sözcüklerin yanlış sıralanması"), ("Bir sıcak çorba içtik.", "Sözcüklerin yanlış sıralanması"),
      ("Ben ve kardeşim parka gitti.", "Özne-yüklem uyumsuzluğu"), ("Sen ve ben bu işi başaracaksınız.", "Özne-yüklem uyumsuzluğu"), ("Ali ile ben sinemaya gittiler.", "Özne-yüklem uyumsuzluğu"),
      ("Siz ve arkadaşlarınız yarın bize gelecekler.", "Özne-yüklem uyumsuzluğu"),
      ("Çocuklar hakları ve sorumluluklarını bilmeli.", "Ek eksikliği"), ("Okulumuzun bahçe ve sınıflarını temizledik.", "Ek eksikliği"), ("Annesi ve babasına uzun bir mektup yazdı.", "Ek eksikliği"),
      ("Bu kitabı hem beğendim hem de herkese.", "Yüklem eksikliği"), ("Ona hem yardım ettim hem de çok.", "Yüklem eksikliği"), ("Annem bize hem sarıldı hem de bizi.", "Yüklem eksikliği")]
AB_K = ["Gereksiz sözcük kullanımı", "Sözcüğün yanlış anlamda kullanılması", "Çelişen anlamlı sözcükler", "Sözcüklerin yanlış sıralanması", "Özne-yüklem uyumsuzluğu", "Ek eksikliği", "Yüklem eksikliği"]
AV = [(x, "var") for x, _ in AB] + [(x, "yok") for x in ["Ben ve kardeşim parka gittik.", "Okula yürüyerek gitti.", "Güzel bir çocuk bize hikâye anlattı.", "Belki yarın gelir.",
      "Çocuklar haklarını ve sorumluluklarını bilmeli.", "Bu çantanın fiyatı çok yüksek.", "Yaklaşık beş saat bekledik.", "Bu kitabı hem beğendim hem de herkese önerdim.", "Annesine ve babasına uzun bir mektup yazdı.",
      "Sen ve ben bu işi başaracağız.", "Dedem antika eşyaları topluyor.", "Bu ürünün fiyatı oldukça düşük.", "Galiba yarın yağmur yağacak.", "Kardeşim anısını anlattı.", "Büyük bir ev satın aldılar."]]
AG = {"anlamla ilgili anlatım bozukluğu": ["Gereksiz sözcük kullanımı", "Sözcüğün yanlış anlamda kullanılması", "Çelişen anlamlı sözcükler", "Sözcüklerin yanlış sıralanması", "Anlamca uyuşmayan sözcükler"],
      "yapıyla (dil bilgisiyle) ilgili anlatım bozukluğu": ["Özne-yüklem uyumsuzluğu", "Ek eksikliği", "Yüklem eksikliği", "Nesne eksikliği", "Tamlama yanlışlığı"]}
F1 = [("Anlatım bozukluğu", "Cümlenin anlamca ya da dil bilgisi bakımından kusurlu olması"), ("Gereksiz sözcük kullanımı", "Aynı anlamı taşıyan sözcüklerin bir arada kullanılması"),
      ("Çelişen anlamlı sözcükler", "Kesinlik ve olasılık gibi zıt anlamların bir cümlede kullanılması"), ("Özne-yüklem uyumsuzluğu", "Özne ile yüklemin kişi ya da sayı bakımından uyuşmaması"),
      ("Ek eksikliği", "Ortak kullanılan ögenin alması gereken ekin eksik kalması"), ("Yüklem eksikliği", "Cümlede iki ayrı yargı için gereken yüklemlerden birinin eksik olması")]
S1 = [("“Yaklaşık” ve “kadar” birlikte kullanılınca gereksiz sözcük olur.", True, ""), ("“Kesinlikle” ve “belki” bir arada çelişki oluşturur.", True, ""),
      ("“Ben ve kardeşim parka gitti.” cümlesi doğrudur.", False, "yüklem “gittik” olmalıdır"), ("“Fiyatı pahalı” yerine “fiyatı yüksek” denmelidir.", True, ""),
      ("“Bir güzel çocuk” yerine “güzel bir çocuk” denmelidir.", True, ""), ("Gereksiz sözcük kullanımı yapıyla ilgili bir bozukluktur.", False, "anlamla ilgili bir bozukluktur"),
      ("Özne-yüklem uyumsuzluğu yapıyla ilgili bir bozukluktur.", True, ""), ("“Tekrar yeniden” kullanımı doğrudur.", False, "ikisi aynı anlamdadır; biri gereksizdir"),
      ("Ortak kullanılan ögenin ekleri farklı olmalıysa ortak kullanım bozukluk yaratır.", True, ""), ("“Eski antika” söz grubunda gereksiz sözcük vardır.", True, ""),
      ("“Ali ile ben gittik.” cümlesinde özne-yüklem uyumu doğrudur.", True, ""), ("Anlatım bozukluğu yalnızca yazım yanlışlarından oluşur.", False, "anlam ve yapı kusurlarından oluşur")]
K1_K = L([
 ("“Okula yaya olarak yürüyerek gitti.” cümlesindeki anlatım bozukluğu nasıl giderilir?", "“yaya olarak” sözü çıkarılır.", ["“okula” sözcüğü çıkarılır.", "“gitti” yerine “gittiler” yazılır.", "Cümle olumsuz yapılır."], "“Yaya olarak” ile “yürüyerek” aynı anlamdadır."),
 ("Hangi cümlede anlatım bozukluğu yoktur?", "Güzel bir kitap okudum.", ["Bir güzel kitap okudum.", "Yaklaşık iki saat kadar okudum.", "Ben ve ablam kitap okudu."], "Sıfatlar doğru sıralanmış, gereksiz sözcük ve uyumsuzluk yoktur."),
])
K1_Z = L([
 ("“Sen ve ben bu işi başaracaksınız.” cümlesindeki bozukluğu gidermek için yüklem nasıl olmalıdır?", "başaracağız", ["başaracaklar", "başaracaksın", "başaracağım"], "Sen + ben = biz; yüklem 1. çoğul kişi olmalıdır."),
 ("“Annesi ve babasına mektup yazdı.” cümlesi nasıl düzeltilir?", "Annesine ve babasına mektup yazdı.", ["Annesi ve babası mektup yazdı.", "Annesi ve babasına mektuplar yazdılar.", "Annesi ile babası mektup yazdı."], "Ortak ek kullanılamaz; “annesine” olmalıdır."),
])
K1_C = L([
 ("I. Toplantıya yaklaşık yüz kadar kişi katıldı.<br>II. Ben ve arkadaşlarım tiyatroya gittik.<br>III. Bu evin kirası çok pahalı.<br>IV. Kardeşimi hem sevdim hem de ona çok.<br>Numaralı cümlelerin hangilerinde anlatım bozukluğu vardır?", "I, III ve IV", ["Yalnız II", "I ve II", "II ve IV"], "I gereksiz sözcük, III yanlış anlam (kira yüksek), IV yüklem eksikliği; II doğrudur."),
 ("Aşağıdaki cümlelerin hangisinde anlatım bozukluğu, ortak kullanılan bir ögenin ekinin eksik kalmasından kaynaklanmaktadır?", "Herkes çevre ve doğaya karşı duyarlı olmalı.", ["Herkes kesinlikle belki gelir.", "Herkes ve ben oraya gitti.", "Herkes yaklaşık bir saat kadar bekledi."], "“çevreye ve doğaya” olmalıdır."),
])
K[1] = {
 'kolay': uret(K1_K + [tur_s(AB, ["“{x}” cümlesindeki anlatım bozukluğunun sebebi hangisidir?"], AB_K, ad='ab'), tanim_s(F1, bol=(1, None)), bul_s(AV, ["Aşağıdaki cümlelerin hangisinde anlatım bozukluğu {k}?"], {"var": "vardır", "yok": "yoktur"}, ad='av'),
                       dogru_s(S1, DS("Anlatım bozuklukları"))], 15, tavan=4),
 'zor': uret(K1_Z + [tur_s(AB, ["“{x}” cümlesi hangi tür anlatım bozukluğuna örnektir?"], AB_K, ad='ab2'), bul_s(AB, ["Hangi cümlede anlatım bozukluğu {k} kaynaklanmaktadır?"], dict(zip(AB_K, ["gereksiz sözcük kullanımından", "sözcüğün yanlış anlamda kullanılmasından", "çelişen anlamlı sözcüklerden", "sözcüklerin yanlış sıralanmasından", "özne-yüklem uyumsuzluğundan", "ek eksikliğinden", "yüklem eksikliğinden"])), ad='abb'),
                     gs(AG, "“{x}” nasıl bir anlatım bozukluğudur?", ekstra=["yazım yanlışı", "noktalama yanlışı"]), kavram_s(F1), dogru_s(S1, YS("Anlatım bozuklukları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bul_s(AV, ["Aşağıdaki cümlelerin hangisinde anlatım bozukluğu {k}?"], {"var": "vardır", "yok": "yoktur"}, ad='av2', cevap=["yok"]), gh(AG, "Aşağıdakilerden hangisi bir “{g}” değildir?", degil=True),
                        oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Geçiş ve bağlantı ifadeleri ----------------
GI = {"Ekleme": ["ayrıca", "üstelik", "bunun yanı sıra", "hem de"], "Karşıtlık": ["ama", "fakat", "oysa", "buna karşın", "öte yandan"], "Neden-sonuç": ["çünkü", "bu yüzden", "bu nedenle", "dolayısıyla"],
      "Örnekleme": ["örneğin", "mesela", "söz gelimi"], "Özetleme": ["kısacası", "özetle", "sonuç olarak"], "Sıralama": ["ilk olarak", "ardından", "son olarak"], "Açıklama": ["yani", "başka bir deyişle"]}
GC = [("Hava çok soğuktu; <b>bu yüzden</b> dışarı çıkmadık.", "Neden-sonuç"), ("Maçı kaybettik <b>çünkü</b> yeterince çalışmamıştık.", "Neden-sonuç"), ("Yağmur yağdı; <b>dolayısıyla</b> piknik ertelendi.", "Neden-sonuç"),
      ("Çok çalıştı <b>ama</b> sınavı kazanamadı.", "Karşıtlık"), ("Herkes geldi; <b>oysa</b> en yakın arkadaşı gelmedi.", "Karşıtlık"), ("Yol uzundu; <b>buna karşın</b> kimse yorulmadı.", "Karşıtlık"),
      ("Bu kitap çok sürükleyici; <b>üstelik</b> resimleri de çok güzel.", "Ekleme"), ("Kardeşim iyi resim yapar; <b>ayrıca</b> keman da çalar.", "Ekleme"),
      ("Bazı hayvanlar kış uykusuna yatar; <b>örneğin</b> ayılar.", "Örnekleme"), ("Meyveler vitamin deposudur; <b>mesela</b> portakal C vitamini bakımından zengindir.", "Örnekleme"),
      ("<b>Kısacası</b> spor, sağlıklı yaşamın anahtarıdır.", "Özetleme"), ("<b>Sonuç olarak</b> her çocuğun eğitim hakkı vardır.", "Özetleme"),
      ("<b>İlk olarak</b> malzemeleri hazırladık, sonra kek yaptık.", "Sıralama"), ("Ödevini bitirdi, <b>ardından</b> parka gitti.", "Sıralama"),
      ("O, tam bir kitap kurdudur; <b>yani</b> çok kitap okur.", "Açıklama"), ("Bu bir ekosistemdir; <b>başka bir deyişle</b> canlılar ve çevreleri bir bütündür.", "Açıklama")]
GC_K = ["Ekleme", "Karşıtlık", "Neden-sonuç", "Örnekleme", "Özetleme", "Sıralama", "Açıklama"]
KK = [("Konu", "Metinde üzerinde durulan genel durum"), ("Ana düşünce", "Metnin okura verdiği temel mesaj"), ("Anlatım biçimi", "Metnin öyküleme, betimleme, açıklama ya da tartışma ile anlatılması"),
      ("Hedef kitle", "Metnin seslendiği okur grubu"), ("Bakış açısı", "Olayların kimin gözünden anlatıldığı"), ("Dil ve üslup", "Metinde kullanılan dilin resmî, samimi, öznel ya da nesnel oluşu")]
F2 = [("Geçiş ifadesi", "Cümleler ve paragraflar arasında anlam ilişkisi kuran söz"), ("Nesnel anlatım", "Kişisel duygu ve yorum katılmadan, kanıtlanabilir bilgilerle yapılan anlatım"),
      ("Öznel anlatım", "Kişisel duygu, düşünce ve yorumların yansıtıldığı anlatım"), ("Metin karşılaştırma", "Aynı konuyu işleyen metinlerin benzerlik ve farklarını inceleme")]
S2 = [("“Kısacası” yeni bilgi değil, özet getirir.", True, ""), ("“Oysa” karşıtlık bildirir.", True, ""), ("“Çünkü” örnekleme bildirir.", False, "neden bildirir"),
      ("Aynı konuyu işleyen metinlerin anlatımı farklı olabilir.", True, ""), ("Resmî belgeler öznel ve duygusal bir dille yazılır.", False, "nesnel ve kurallı bir dille yazılır"),
      ("“Örneğin” ve “mesela” aynı işlevdedir.", True, ""), ("“Üstelik” ekleme bildirir.", True, ""), ("“Bu yüzden” bir sonucu bildirir.", True, ""),
      ("Metinleri karşılaştırırken yalnızca uzunluklarına bakılır.", False, "konu, ana düşünce, tür, anlatım ve hedef kitle incelenir"), ("“Yani” açıklama bildirir.", True, ""),
      ("Bir öykü ile bir sözleşme aynı konuyu işleyebilir.", True, ""), ("“Ardından” karşıtlık bildirir.", False, "sıralama bildirir")]
K2_K = L([
 ("“Hava çok güzeldi ……… pikniğe gittik.” cümlesinde boşluğa hangi ifade getirilmelidir?", "bu yüzden", ["oysa", "örneğin", "kısacası"], "Neden-sonuç ilişkisi vardır."),
 ("Hangi ifade karşıtlık bildirir?", "buna karşın", ["üstelik", "örneğin", "ardından"], "Buna karşın zıt bir durumu bağlar."),
])
K2_Z = L([
 ("“Çocuk Haklarına Dair Sözleşme” ile çocuk haklarını anlatan bir öykü karşılaştırıldığında hangisi söylenebilir?", "Konuları ortak, anlatımları ve amaçları farklıdır.", ["İkisi de aynı dille yazılmıştır.", "Konuları tamamen farklıdır.", "İkisi de öznel bir anlatıma sahiptir."], "Sözleşme nesnel ve maddeli; öykü duygusal ve öznel bir dil kullanır."),
 ("“Kitap okumak hayal gücünü geliştirir; ……… kelime dağarcığını zenginleştirir.” cümlesinde boşluğa hangisi getirilirse ekleme ilişkisi kurulur?", "ayrıca", ["fakat", "çünkü", "örneğin"], "Ayrıca yeni bir bilgi ekler."),
])
K2_C = L([
 ("“(I) Her çocuğun eğitim hakkı vardır. (II) ……… bazı çocuklar ekonomik nedenlerle okula gidemiyor. (III) ……… kırsal bölgelerde okula ulaşım zor olabiliyor. (IV) ……… bu hakkın herkese ulaşması için hepimize görev düşüyor.” Boşluklara sırasıyla hangi ifadeler getirilmelidir?", "Ancak – Ayrıca – Kısacası", ["Çünkü – Örneğin – Ancak", "Kısacası – Ancak – Ayrıca", "Örneğin – Kısacası – Çünkü"], "Karşıtlık, ekleme, özetleme."),
 ("Aynı konuda yazılmış bir haber metni ile bir deneme karşılaştırıldığında hangisi beklenmez?", "İkisinde de olayların kişisel duygularla anlatılması", ["Haberde nesnel, denemede öznel anlatımın ağır basması", "Konularının ortak olabilmesi", "Amaçlarının farklı olabilmesi"], "Haber nesnel olmalıdır."),
])
K[2] = {
 'kolay': uret(K2_K + [grup_s(GI, "“{x}” ifadesi hangi işlevde kullanılır?"), tur_s(GC, ["“{x}” cümlesindeki koyu ifade hangi anlam ilişkisini kurmuştur?"], GC_K, ad='gc'), tanim_s(F2), dogru_s(S2, DS("Geçiş ifadeleri ve metin karşılaştırma"))], 15, tavan=4),
 'zor': uret(K2_Z + [tur_s(GC, ["“{x}” cümlesinde koyu yazılan geçiş ifadesinin işlevi nedir?"], GC_K, ad='gc2'), grup_hangi_s(GI, "Aşağıdaki ifadelerden hangisi {g} bildirir?"), tn(KK, "Metinleri karşılaştırırken “{t}” hangi ölçüttür?", 'kk'),
                     kavram_s(F2), dogru_s(S2, YS("Geçiş ifadeleri ve metin karşılaştırma"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(GC, ["Aşağıdaki cümlelerin hangisinde koyu ifade {k} ilişkisi kurmamıştır?"], degil=True, ad='gcd'), grup_hangi_s(GI, "Aşağıdaki ifadelerden hangisi {g} bildirmez?", degil=True),
                        kv(KK, "Metin karşılaştırmada “{k}” ölçütü neyi inceler?", 'kk2'), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("“Galiba yarın kesin yağmur yağacak.” cümlesindeki bozukluğun sebebi nedir?", "Çelişen anlamlı sözcüklerin bir arada kullanılması", ["Yüklem eksikliği", "Ek eksikliği", "Özne-yüklem uyumsuzluğu"], "Galiba (olasılık) ve kesin (kesinlik) çelişir."),
   ("“Örneğin” ifadesi hangi işlevde kullanılır?", "Örnekleme", ["Karşıtlık", "Özetleme", "Neden-sonuç"], "Düşünceyi örnekle açıklar."),
 ]) + [tur_s(AB, ["“{x}” cümlesindeki bozukluk nedir?"], AB_K, ad='abU'), tur_s(GC, ["“{x}” cümlesindeki koyu ifadenin işlevi nedir?"], GC_K, ad='gcU'),
       grup_s(GI, "“{x}” hangi işlevdedir?"), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), bul_s(AV, ["Hangi cümlede anlatım bozukluğu {k}?"], {"var": "vardır", "yok": "yoktur"}, ad='avU')], 20, tavan=4),
 'zor': uret(L([
   ("“Kardeşim derslerine çok çalışır, ……… sınavlarda hep başarılı olur.” cümlesinde boşluğa hangisi getirilmelidir?", "bu yüzden", ["oysa", "örneğin", "buna karşın"], "Çalışmak başarının nedenidir."),
 ]) + [tur_s(AB, ["“{x}” cümlesi hangi tür bozukluk içerir?"], AB_K, ad='abU2'), gs(AG, "“{x}” hangi gruptadır?", 'agU', ekstra=["yazım yanlışı", "noktalama yanlışı"]), grup_hangi_s(GI, "Hangisi {g} bildirir?"),
       tn(KK, "“{t}” hangi karşılaştırma ölçütüdür?", 'kkU'), kv(F1 + F2, "“{k}” için doğru açıklama hangisidir?", 'kvU'), dogru_s(SU, YS("Anlatım bozuklukları ve geçiş ifadeleri"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([
   ("“Her insanın yaşama, düşünce ve ifade özgürlüğüne hakkı vardır; ……… bu haklar başkalarının haklarını çiğnemeden kullanılmalıdır. Hak ve sorumluluk birbirini tamamlar; ……… hakkını isteyen, sorumluluğunu da yerine getirmelidir.” Boşluklara sırasıyla hangi ifadeler getirilmelidir?", "ancak – yani", ["çünkü – örneğin", "üstelik – oysa", "örneğin – ancak"], "Karşıtlık ve açıklama ilişkisi."),
   ("“Ben ve arkadaşlarım, okulumuzun bahçe ve sınıflarını yaklaşık iki saat kadar temizledi.” cümlesinde aşağıdaki bozukluklardan hangisi yoktur?", "Çelişen anlamlı sözcükler", ["Özne-yüklem uyumsuzluğu", "Ek eksikliği", "Gereksiz sözcük kullanımı"], "Temizledi → temizledik; bahçesini; yaklaşık…kadar; çelişki yok."),
   ("Bir öğrenci “Bu bilgisayarın fiyatı çok pahalı.” cümlesini düzeltmek istiyor. Aşağıdakilerden hangisi doğru bir düzeltmedir?", "Bu bilgisayarın fiyatı çok yüksek.", ["Bu bilgisayarın fiyatı çok ucuz.", "Bu bilgisayarın pahalı fiyatı çok.", "Bu bilgisayar fiyatı pahalıdır kesinlikle belki."], "Fiyat “yüksek” ya da “düşük” olur; eşya pahalı ya da ucuz olur."),
   ("Bir hak savunuculuğu bildirisi ile aynı konudaki bir şiir karşılaştırıldığında aşağıdakilerden hangisi kesinlikle söylenebilir?", "İkisi aynı konuyu farklı dil ve anlatım biçimleriyle işleyebilir.", ["İkisinin dili tamamen aynıdır.", "Şiirde duygu bulunmaz.", "Bildiride hiçbir zaman kanıt kullanılmaz."], "Konu ortak olabilir; tür, dil ve amaç farklıdır."),
 ]) + [bul_s(AV, ["Hangi cümlede anlatım bozukluğu {k}?"], {"var": "vardır", "yok": "yoktur"}, ad='avU2', cevap=["yok"]), bul_s(GC, ["Hangi cümlede koyu ifade {k} ilişkisi kurmamıştır?"], degil=True, ad='gcUd'),
       gh(AG, "Hangisi bir “{g}” sayılmaz?", degil=True, ad='agUd'), oncul_s(SU), oncul_s(SU, 4), dogru_s(SU, YS("Hak ve sorumluluklar ünitesi"), yanlis=True)], 20, tavan=4),
}
