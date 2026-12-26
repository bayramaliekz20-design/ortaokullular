# 6. sınıf Fen Bilimleri · 3. ünite: Canlılarda Sistemler
# K1 Üreme (eşeyli, eşeysiz; bitki ve hayvanlarda) · K2 İnsanda üreme ve ergenlik · K3 Denetleyici ve düzenleyici sistemler
K = {}

# ---------------- K1 Üreme ----------------
ES = {"Bölünme": ["amip", "bakteri", "terliksi hayvan", "öglena"], "Tomurcuklanma": ["bira mayası", "hidra", "sünger"],
      "Rejenerasyon (yenilenme ile üreme)": ["deniz yıldızı", "planarya"], "Vejetatif üreme": ["çilek (yer üstü gövdesiyle)", "patates (yumrusuyla)", "soğan", "sarımsak", "gül (çelikle)"],
      "Sporla üreme": ["küf mantarı", "eğrelti otu", "şapkalı mantar"]}
EE = {"eşeyli üreme": ["İki ata canlı gerekir.", "Döllenme gerçekleşir.", "Oluşan yavru atalarından farklı özellikler taşıyabilir.", "Üreme hücreleri (yumurta ve sperm) birleşir.", "Kalıtsal çeşitlilik sağlar."],
      "eşeysiz üreme": ["Tek ata canlı yeterlidir.", "Döllenme olmaz.", "Oluşan yavrular atasıyla aynı kalıtsal özelliklere sahiptir.", "Kısa sürede çok sayıda yavru oluşur.", "Üreme hücresi oluşmaz."]}
BG = {"başkalaşım (metamorfoz) geçiren": ["kurbağa", "kelebek", "ipek böceği", "sivrisinek", "arı"], "başkalaşım geçirmeyen": ["kedi", "tavuk", "köpek", "yılan", "inek"]}
CI = [("Taç yaprak", "Renkli ve kokulu yapısıyla böcekleri çeken çiçek kısmı"), ("Çanak yaprak", "Çiçeği tomurcukken dış etkilerden koruyan genellikle yeşil yapraklar"),
      ("Erkek organ", "Polen (çiçek tozu) üreten çiçek kısmı"), ("Dişi organ", "İçinde yumurtalık bulunan, tohum ve meyvenin oluştuğu çiçek kısmı"),
      ("Tozlaşma", "Polenin dişi organın tepeciğine taşınması"), ("Döllenme", "Erkek ve dişi üreme hücrelerinin birleşmesi"),
      ("Tohum", "Döllenme sonrası oluşan, içinde bitki embriyosu bulunan yapı"), ("Meyve", "Döllenme sonrası yumurtalığın gelişmesiyle oluşan, tohumu koruyan yapı")]
S1 = [("Eşeysiz üremede tek ata canlı yeterlidir.", True, ""), ("Eşeyli üreme ile oluşan yavrular atalarının aynısıdır.", False, "farklı özellikler taşıyabilir"),
      ("Bira mayası tomurcuklanma ile ürer.", True, ""), ("Patates yumrusundan yeni bitki oluşması vejetatif üremedir.", True, ""),
      ("Kurbağa gelişimi sırasında başkalaşım geçirir.", True, ""), ("Tozlaşmada rüzgâr ve böcekler etkili olabilir.", True, ""),
      ("Tozlaşma ile döllenme aynı olaydır.", False, "tozlaşma polenin taşınması, döllenme hücrelerin birleşmesidir"), ("Amip bölünerek çoğalır.", True, ""),
      ("Eğrelti otu tohumla ürer.", False, "sporla ürer"), ("Meyve, döllenmeden sonra yumurtalığın gelişmesiyle oluşur.", True, ""),
      ("Eşeysiz üreme kalıtsal çeşitliliği artırır.", False, "eşeyli üreme çeşitlilik sağlar"), ("Kedi başkalaşım geçirerek gelişir.", False, "yavru erişkine benzer doğar")]
K1_K = L([("Tek bir canlının kendi başına yavru oluşturduğu üreme şekline ne denir?", "Eşeysiz üreme", ["Eşeyli üreme", "Döllenme", "Tozlaşma"], "Eşeysiz üremede tek ata yeterlidir."),
          ("Çiçekli bitkilerde üreme organı hangisidir?", "Çiçek", ["Kök", "Gövde", "Yaprak"], "Çiçekte erkek ve dişi organlar bulunur."),
          ("Kurbağanın gelişim evrelerinden biri hangisidir?", "İribaş", ["Tırtıl", "Pupa", "Kurtçuk"], "Yumurta → iribaş → kurbağa.")])
K1_Z = L([("Kelebeğin gelişim evrelerinin doğru sıralaması hangisidir?", "Yumurta → tırtıl → pupa (koza) → kelebek", ["Yumurta → pupa → tırtıl → kelebek", "Tırtıl → yumurta → pupa → kelebek", "Yumurta → kelebek → tırtıl → pupa"], "Tam başkalaşım evreleri."),
          ("Bir çiftçi çok beğendiği bir gülün aynısından yetiştirmek istiyor. Hangi yöntemi kullanmalıdır?", "Çelikle üretme (vejetatif üreme)", ["Tohum ekme", "Tozlaşma yaptırma", "Polen toplama"], "Eşeysiz üreme ile aynı özellikte bitki elde edilir.")])
K1_C = L([("Çevre koşullarının hızla değiştiği bir ortamda hangi üreme şekli canlının neslinin devamı için daha avantajlıdır? Neden?", "Eşeyli üreme; farklı özellikte bireyler oluşur ve bazıları yeni koşullara uyum sağlayabilir.", ["Eşeysiz üreme; yavrular hep aynıdır.", "Eşeysiz üreme; döllenme olmaz.", "İkisi de aynı avantajı sağlar."], "Çeşitlilik değişen ortamda hayatta kalma şansını artırır."),
          ("Bir bitkinin çiçeklerindeki taç yapraklar küçük ve renksiz, polenleri hafif ve çok sayıdadır. Bu bitkide tozlaşma büyük olasılıkla nasıl gerçekleşir?", "Rüzgârla", ["Böceklerle", "Suyla", "Kuşlarla"], "Böcekleri çekmeye gerek olmadığından taç yapraklar gösterişsizdir; hafif polen rüzgârla taşınır.")])
K[1] = {
 'kolay': uret(K1_K + [gs(ES, "Canlılardan “{x}” hangi yolla ürer?"), tanim_s(CI, bol=(0, 4)), gs(EE, "“{x}” hangi üreme şeklinin özelliğidir?", 'gsee', ekstra=["her ikisinin", "hiçbirinin"])], 15, tavan=4),
 'zor': uret(K1_Z + [gh(ES, "Aşağıdaki canlılardan hangisi {g} ile ürer?"), gh(BG, "Aşağıdaki canlılardan hangisi {g} bir canlıdır?", ad='bg'), kavram_s(CI), dogru_s(S1, DS("Üreme"))], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(EE, "Aşağıdakilerden hangisi {g} için söylenemez?", degil=True), oncul_s(S1), dogru_s(S1, YS("Üreme"), yanlis=True), tanim_s(CI, "“{t}” Bu ifade hangi kavrama aittir?", bol=(4, None))], 15, tavan=3),
}

# ---------------- K2 İnsanda üreme ve ergenlik ----------------
UR = [("Yumurtalık", "Dişi üreme hücresi olan yumurtayı ve dişilik hormonlarını üreten organ"), ("Testis", "Erkek üreme hücresi olan spermi ve erkeklik hormonunu üreten organ"),
      ("Döllenme", "Sperm ile yumurtanın birleşmesi"), ("Zigot", "Döllenme sonucu oluşan ilk hücre"), ("Rahim (uterus)", "Bebeğin gelişimini tamamladığı organ"),
      ("Ergenlik", "Çocukluktan yetişkinliğe geçiş dönemi"), ("Yumurta kanalı", "Yumurtanın yumurtalıktan rahme taşındığı, döllenmenin gerçekleştiği kanal"), ("Plasenta", "Anne ile bebek arasında besin ve gaz alışverişini sağlayan yapı")]
ER = {"bedensel değişim": ["Boyun hızla uzaması", "Sesin kalınlaşması ya da incelmesi", "Yüzde sivilce çıkması", "Ter bezlerinin daha çok çalışması", "Kas ve kemik yapısının gelişmesi"],
      "duygusal ve sosyal değişim": ["Duyguların hızlı değişmesi", "Bağımsız olma isteğinin artması", "Arkadaşların görüşlerine daha çok önem verme", "Kendini ve çevresini sorgulama", "Dış görünüşe daha çok önem verme"]}
SG = {"Ergenlikte sağlıklı yaşam için doğru davranış": ["Dengeli ve düzenli beslenmek", "Günde 8-10 saat uyumak", "Düzenli spor yapmak", "Kişisel temizliğe dikkat etmek", "Duygularını güvendiği kişilerle paylaşmak"],
      "Ergenlikte sağlığı olumsuz etkileyen davranış": ["Öğün atlamak", "Gece geç saatlere kadar ekran başında kalmak", "Hareketsiz bir yaşam sürmek", "Sivilceleri sıkmak", "Sorunlarını kimseyle paylaşmamak"]}
S2 = [("Döllenme sonucunda zigot oluşur.", True, ""), ("Sperm yumurtalıkta üretilir.", False, "testiste üretilir"), ("Ergenlik herkeste aynı yaşta başlar.", False, "kişiden kişiye değişir"),
      ("Ergenlikte bedensel değişimlerin yanında duygusal değişimler de görülür.", True, ""), ("Bebek gelişimini rahimde tamamlar.", True, ""),
      ("Ergenlikte değişimler hormonların etkisiyle olur.", True, ""), ("Kızlarda ergenlik genellikle erkeklerden biraz daha erken başlar.", True, ""),
      ("Ergenlikte sivilceleri sıkmak cilt sağlığı için faydalıdır.", False, "iz bırakabilir, enfeksiyona yol açabilir"), ("Plasenta anne ile bebek arasında madde alışverişini sağlar.", True, ""),
      ("Ergenlik döneminde uyku ihtiyacı azalır.", False, "yeterli uyku büyüme için çok önemlidir")]
K2_K = L([("Bedensel ve duygusal değişimlerin hızlandığı, çocukluk ile yetişkinlik arasındaki döneme ne denir?", "Ergenlik", ["Bebeklik", "Yaşlılık", "Döllenme"], "Ergenlikte bedensel ve duygusal değişimler olur."),
          ("Sperm ile yumurtanın birleşmesine ne denir?", "Döllenme", ["Tozlaşma", "Bölünme", "Tomurcuklanma"], "Döllenme sonucu zigot oluşur."),
          ("Ergenlikteki değişimleri başlatan maddeler hangileridir?", "Hormonlar", ["Vitaminler", "Mineraller", "Enzimler"], "Hormonlar iç salgı bezlerinden kana verilir."),
          ("Ergenlik döneminde kişisel temizliğe daha çok dikkat edilmesinin nedeni nedir?", "Ter ve yağ bezlerinin daha çok çalışması", ["Boyun uzaması", "Sesin değişmesi", "Uykunun azalması"], "Artan ter ve yağ salgısı koku ve sivilceye yol açabilir.")])
K2_Z = L([("Ergenlikteki değişimlerin temel nedeni nedir?", "Hormonların etkisi", ["Hava sıcaklığı", "Okul değiştirmek", "Yalnızca beslenme"], "Hormonlar bedensel ve duygusal değişimleri başlatır."),
          ("Ergenlik dönemindeki bir öğrenci arkadaşlarının kendisinden daha uzun olmasından endişe ediyor. Ona verilebilecek en doğru bilgi hangisidir?", "Ergenlik değişimleri kişiden kişiye farklı zamanlarda ve hızlarda olur.", ["Bundan sonra hiç uzamayacaksın.", "Bu bir hastalıktır.", "Boy yalnızca spor yaparak uzar."], "Her bireyin gelişim hızı farklıdır.")])
K2_C = L([("Ergenlik dönemindeki bir genç sık sık ani öfke ve hüzün yaşadığını fark ediyor. Bu durumla ilgili en uygun davranış hangisidir?", "Duygularını ailesi ya da güvendiği bir yetişkinle paylaşmak", ["Kimseyle konuşmamak", "Duygularını tamamen bastırmak", "Bütün gün odasında ekran başında kalmak"], "Duygusal değişimler doğaldır; paylaşmak baş etmeyi kolaylaştırır."),
          ("Döllenmiş yumurtanın (zigotun) gelişmeye başladığı ve bebeğe dönüştüğü yerlerin doğru sırası hangisidir?", "Yumurta kanalı → rahim", ["Rahim → yumurtalık", "Yumurtalık → testis", "Rahim → yumurta kanalı"], "Döllenme yumurta kanalında olur; zigot rahme yerleşip gelişir.")])
K[2] = {
 'kolay': uret(K2_K + [tanim_s(UR, bol=(0, 5)), gs(ER, "“{x}” ergenlikte görülen hangi tür değişimdir?", ekstra=["Hastalık belirtisi", "Yalnızca yetişkinlerde görülen değişim"]), dogru_s(S2, DS("Ergenlik"))], 15, tavan=4),
 'zor': uret(K2_Z + [kavram_s(UR), gh(ER, "Aşağıdakilerden hangisi ergenlikte görülen bir {g}dir?".replace("{g}dir", "{g} örneğidir")), gs(SG, "“{x}” ergenlik dönemi için nasıl bir davranıştır?", 'sg', ekstra=["Yalnızca yetişkinler için önemlidir", "Sağlıkla ilgisi yoktur"]), oncul_s(S2, 3, "Ergenlik ve üreme ile ilgili verilenlerden hangileri doğrudur?")], 15, tavan=4),
 'cokzor': uret(K2_C + [gh(SG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='sgd'), oncul_s(S2), dogru_s(S2, YS("Üreme ve ergenlik"), yanlis=True), tanim_s(UR, "“{t}” Bu açıklama hangi yapıya ya da kavrama aittir?", bol=(5, None))], 15, tavan=4),
}

# ---------------- K3 Denetleyici ve düzenleyici sistemler ----------------
SN = [("Beyin", "Düşünme, öğrenme, hafıza, konuşma ve istemli hareketleri yöneten merkez"), ("Beyincik", "Vücudun dengesini sağlayan ve hareketlerin uyumlu olmasını sağlayan merkez"),
      ("Omurilik soğanı", "Solunum, kalp atışı, yutkunma, öksürme gibi istemsiz olayları denetleyen merkez"), ("Omurilik", "Beyin ile vücut arasında iletişimi sağlayan ve reflekslerin merkezi olan yapı"),
      ("Çevresel sinir sistemi", "Merkezi sinir sistemini vücudun tüm bölümlerine bağlayan sinirler"), ("Refleks", "Düşünmeden, çok hızlı ve istem dışı verilen tepki"),
      ("Nöron", "Sinir sisteminin temel birimi olan sinir hücresi")]
HB = [("Hipofiz bezi", "Büyüme hormonunu salgılayan ve diğer bezlerin çalışmasını düzenleyen ana bez"), ("Tiroit bezi", "Boyunda bulunan, vücudun metabolizma hızını düzenleyen bez"),
      ("Pankreas", "İnsülin salgılayarak kandaki şeker miktarını düzenleyen bez"), ("Böbrek üstü bezi", "Heyecan ve korku anında adrenalin salgılayan bez"),
      ("Eşeysel bezler", "Ergenlikte üreme hücrelerini ve eşeysel hormonları üreten bezler (yumurtalık, testis)"), ("Hormon", "İç salgı bezlerinin kana verdiği düzenleyici kimyasal madde")]
OL = {"refleks (istemsiz)": ["Sıcak sobaya değen elin hızla geri çekilmesi", "Göze toz kaçınca gözün kırpılması", "Diz kapağına vurulunca bacağın sıçraması", "Ani bir sesle irkilmek"],
      "istemli hareket": ["Kalemle yazı yazmak", "Topa vurmak için koşmak", "Kitabın sayfasını çevirmek", "Bisiklet sürmeyi öğrenmek"]}
S3 = [("Beyincik vücudun dengesini sağlar.", True, ""), ("Refleksler beyin tarafından düşünülerek oluşturulur.", False, "omurilik tarafından hızlıca oluşturulur"),
      ("Merkezi sinir sistemi beyin ve omurilikten oluşur.", True, ""), ("Hormonlar kan yoluyla taşınır.", True, ""), ("İnsülin kan şekerini düşürür.", True, ""),
      ("Adrenalin uyku anında salgılanır.", False, "heyecan ve korku anında salgılanır"), ("Hipofiz bezi büyüme hormonunu salgılar.", True, ""),
      ("Sinir sistemi hormonal sisteme göre daha yavaş çalışır.", False, "sinir sistemi daha hızlıdır"), ("Omurilik soğanı kalp atışını ve solunumu denetler.", True, ""),
      ("Tiroit bezi karın bölgesinde bulunur.", False, "boyunda bulunur"), ("Düzenli uyku ve beslenme sinir sisteminin sağlığı için önemlidir.", True, "")]
K3_K = L([("Merkezi sinir sistemi hangi yapılardan oluşur?", "Beyin ve omurilik", ["Kalp ve damarlar", "Mide ve bağırsak", "Akciğer ve soluk borusu"], "Beyin (beyin, beyincik, omurilik soğanı) ve omurilik."),
          ("İç salgı bezlerinin kana verdiği kimyasal maddelere ne ad verilir?", "Hormon", ["Enzim", "Vitamin", "Mineral"], "Hormonlar kanla taşınır."),
          ("Denge ile ilgili yapı hangisidir?", "Beyincik", ["Pankreas", "Tiroit", "Omurilik"], "Beyincik denge ve hareket uyumunu sağlar.")])
K3_Z = L([("Bir öğrenci sınav öncesi heyecanlandığında kalbinin hızla çarptığını fark ediyor. Bu durumda etkili olan hormon ve bez hangisidir?", "Adrenalin – böbrek üstü bezi", ["İnsülin – pankreas", "Büyüme hormonu – hipofiz", "Tiroksin – tiroit"], "Heyecan anında adrenalin salgılanır."),
          ("Sinir sistemi ile hormonal sistemin ortak görevi nedir?", "Vücudun çalışmasını denetlemek ve düzenlemek", ["Besinleri sindirmek", "Kanı temizlemek", "Oksijen almak"], "İkisi birlikte denetleyici ve düzenleyici sistemleri oluşturur.")])
K3_C = L([("Omurilik soğanı zarar gören bir kişide aşağıdakilerden hangisinin etkilenmesi beklenir?", "Solunum ve kalp atışı", ["Yalnızca hafıza", "Yalnızca görme", "Saçların uzaması"], "Omurilik soğanı hayati istemsiz olayları denetler."),
          ("Kan şekeri düzenlenemeyen bir kişide hangi bezin çalışmasında sorun olabilir?", "Pankreas", ["Tiroit", "Hipofiz", "Böbrek üstü"], "Pankreas insülin salgılar."),
          ("Sinir sisteminin hormonal sisteme göre farkı hangisidir?", "Daha hızlı çalışır ve etkisi kısa sürer.", ["Daha yavaş çalışır.", "Etkisi yıllarca sürer.", "Kan yoluyla iletir."], "Sinirsel iletim çok hızlıdır; hormonlar daha yavaş ama uzun süreli etki eder.")])
K[3] = {
 'kolay': uret(K3_K + [tanim_s(SN, bol=(0, 4)), tn(HB, "“{t}”<br>Bu görev hangi bezle ilgilidir?", 'hb', bol=(0, 5)), gs(OL, "“{x}” nasıl bir harekettir?", ekstra=["hormonal tepki", "sindirim olayı"])], 15, tavan=4),
 'zor': uret(K3_Z + [kavram_s(SN), kv(HB, "{k} için hangisi doğrudur?", 'hb2'), gh(OL, "Aşağıdakilerden hangisi bir {g} örneğidir?"), dogru_s(S3, DS("Denetleyici ve düzenleyici sistemler"))], 15, tavan=3),
 'cokzor': uret(K3_C + [oncul_s(S3), oncul_s(S3, 4), dogru_s(S3, YS("Sinir ve hormonal sistem"), yanlis=True), tanim_s(SN, "“{t}” Bu ifade sinir sisteminin hangi bölümünü ya da kavramını anlatır?", bol=(4, None))], 15, tavan=4),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret(L([("Ata canlının üzerinde oluşan bir çıkıntının büyüyüp ayrılmasıyla gerçekleşen eşeysiz üreme hangisidir?", "Tomurcuklanma", ["Bölünme", "Sporla üreme", "Rejenerasyon"], "Ata hücrede oluşan tomurcuk gelişip ayrılır (bira mayası, hidra)."),
                  ("Kandaki şeker miktarını düzenleyen hormon hangisidir?", "İnsülin", ["Adrenalin", "Büyüme hormonu", "Tiroksin"], "İnsülin pankreastan salgılanır.")]) +
               [gs(ES, "“{x}” hangi üreme yoluyla çoğalır?", 'esU'), tn(UR, "“{t}” hangi yapının ya da kavramın açıklamasıdır?", 'urU'), tn(SN + HB, "“{t}” Bu görev hangi yapıya aittir?", 'snU'), gs(BG, "“{x}” gelişimi için hangisi doğrudur?", 'bgU', ekstra=["bölünerek çoğalan", "sporla üreyen"]), gs(OL, "“{x}” hangi tür tepkidir?", 'olUk', ekstra=["hormonal tepki", "sindirim olayı"]), gs(ER, "Ergenlikte “{x}” hangi tür değişime örnektir?", 'erUk', ekstra=["Hastalık belirtisi", "Yalnızca yetişkinlerde görülen değişim"])], 20, tavan=4),
 'zor': uret(L([("Hangisi eşeysiz üremenin bir özelliği değildir?", "Kalıtsal çeşitlilik sağlar.", ["Tek ata yeterlidir.", "Kısa sürede çok yavru oluşur.", "Döllenme olmaz."], "Çeşitlilik eşeyli üremenin özelliğidir."),
                ("Ergenlikte hızlı boy uzamasını sağlayan hormon hangi bezden salgılanır?", "Hipofiz", ["Pankreas", "Tiroit", "Böbrek üstü"], "Büyüme hormonu hipofizden salgılanır.")]) +
             [gh(EE, "Hangisi {g} ile ilgili doğru bir bilgidir?", ad='eeU'), gh(OL, "Hangisi {g} sınıfına girer?", ad='olU'), kv(CI, "{k} için doğru açıklama hangisidir?", 'ciU'), gh(ER, "Ergenlikte görülen bir {g} hangisidir?", ad='erU'), oncul_s(SU, 3, "Canlılarda sistemlerle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=3),
 'cokzor': uret(L([("Planaryanın parçalara ayrıldığında her parçasından yeni bir planarya oluşması hangi üreme türüdür ve bu yolla oluşan bireyler için ne söylenebilir?", "Rejenerasyon; bireyler atayla aynı kalıtsal özelliklere sahiptir.", ["Döllenme; bireyler farklıdır.", "Tomurcuklanma; bireyler farklıdır.", "Sporla üreme; bireyler farklıdır."], "Eşeysiz üremedir, kalıtsal özellikler aynıdır."),
                  ("Bir kişi karanlık bir odada bir şeye çarptığında elini hemen geri çekiyor, sonra ne olduğunu düşünüp ışığı açıyor. Bu iki tepkiyi yöneten merkezler sırasıyla hangileridir?", "Omurilik – beyin", ["Beyin – omurilik", "Beyincik – omurilik soğanı", "Omurilik soğanı – beyincik"], "Ani geri çekme reflekstir; düşünerek ışığı açmak istemli harekettir.")]) +
               [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(SG, "Hangisi “{g}” sayılmaz?", degil=True, ad='sgUd'), gh(ES, "Hangi canlı {g} yoluyla çoğalmaz?", degil=True, ad='esUd'), gh(EE, "Hangisi {g} için yanlış bir bilgidir?", degil=True, ad='eeUd')], 20, tavan=4),
}
