# 6. sınıf Sosyal Bilgiler · 1. ünite: Birlikte Yaşamak
K = {}

# ---------------- K1 Değişen roller ve kültürel bağlar ----------------
GR = {"Aile": ["anne", "baba", "kardeş", "dede", "torun"], "Okul": ["öğrenci", "sınıf temsilcisi", "okul meclisi başkanı", "öğretmen", "kulüp başkanı"],
      "Spor takımı": ["takım kaptanı", "kaleci", "antrenör", "yedek oyuncu"], "Mahalle / toplum": ["muhtar", "komşu", "gönüllü", "esnaf"]}
KB = {"gelenek ve görenek": ["Düğün ve kına gelenekleri", "Bayramlarda büyükleri ziyaret etmek", "Halk oyunları ve türküler", "Asker uğurlama", "Misafire ikram etmek", "Hıdırellez kutlamaları"],
      "millî sembol": ["Türk bayrağı", "İstiklal Marşı", "Anıtkabir", "Cumhurbaşkanlığı forsu"]}
F1 = [("Rol", "Bir kişinin grupta üstlendiği görev ve davranışlar bütünü"), ("Statü", "Bireyin grup içindeki yeri ve konumu"), ("Hak", "Kişiye yasa ve kurallarla tanınan yetki"),
      ("Sorumluluk", "Kişinin üstlendiği görevleri yerine getirme yükümlülüğü"), ("Kültür", "Bir toplumun maddi ve manevi değerlerinin tümü"), ("Millî değer", "Bir milleti bir arada tutan, ortak kabul gören değer"),
      ("Gelenek", "Kuşaktan kuşağa aktarılan alışkanlık ve uygulamalar"), ("Dayanışma", "Bireylerin zor zamanlarda birbirine destek olması")]
S1 = [("Bir kişinin aynı anda birden fazla rolü olabilir.", True, ""), ("İnsanın rolleri hayatı boyunca hiç değişmez.", False, "zamanla değişir"),
      ("Roller değişince hak ve sorumluluklar da değişebilir.", True, ""), ("İstiklal Marşı'nın şairi Mehmet Âkif Ersoy'dur.", True, ""),
      ("Ortak dil toplumsal birliği güçlendirir.", True, ""), ("Kültürel bağlar yalnızca aynı ailedeki kişileri bir araya getirir.", False, "bütün toplumu birleştirir"),
      ("Bayramlar toplumsal dayanışmayı artırır.", True, ""), ("Bayrak ve İstiklal Marşı millî sembollerimizdendir.", True, ""), ("Gelenekler kuşaktan kuşağa aktarılır.", True, ""),
      ("Toplumdaki her bireyin rolü aynıdır.", False, "her bireyin rolü farklıdır"), ("Yardımlaşma ve misafirperverlik değerlerimizdendir.", True, "")]
K1_K = L([("Bir öğrencinin aynı anda hem kardeş hem de takım kaptanı olması neyi gösterir?", "Bir kişinin birden çok rolü olabileceğini", ["Rollerin hiç değişmediğini", "Kişinin tek bir grupta bulunduğunu", "Rollerin önemsiz olduğunu"], "İnsan farklı gruplarda farklı roller üstlenir."),
          ("Aşağıdakilerden hangisi millî sembollerimizden biridir?", "Türk bayrağı", ["Bir futbol takımının logosu", "Bir şirketin markası", "Bir dizi karakteri"], "Bayrak, İstiklal Marşı ve TBMM millî sembollerimizdendir.")])
K1_Z = L([("Ali ilkokulda öğrenciydi, şimdi ortaokulda sınıf temsilcisi; ileride öğretmen olmak istiyor. Bu durum neyi örneklendirir?", "Rollerin zamanla değişmesini", ["Rollerin kalıtsal olmasını", "Kültürel bağların zayıflamasını", "Hakların kaybolmasını"], "Roller yaşa ve gruba göre değişir."),
          ("Ramazan Bayramı'nda büyüklerin ziyaret edilmesi hangi değerimizi güçlendirir?", "Aile ve toplum bağlarını", ["Rekabeti", "Bireyselliği", "Yalnızlığı"], "Bayram ziyaretleri dayanışmayı artırır.")])
K1_C = L([("Yurt dışında yaşayan Türk ailelerin çocuklarına Türkçe öğretmeye ve bayramları kutlamaya önem vermesinin temel amacı nedir?", "Kültürel bağları koruyup gelecek kuşaklara aktarmak", ["Bulundukları ülkenin dilini unutmak", "Yalnızca turist çekmek", "Okul başarısını düşürmek"], "Dil ve gelenekler kültürel kimliğin taşıyıcısıdır."),
          ("Sınıf temsilcisi seçilen bir öğrenci için aşağıdakilerden hangisi yeni bir sorumluluk değildir?", "Kendi ödevlerini yapmak", ["Sınıfın isteklerini okul yönetimine iletmek", "Sınıf toplantılarını düzenlemek", "Arkadaşlarını temsil etmek"], "Ödev yapmak her öğrencinin zaten sorumluluğudur.")])
K[1] = {
 'kolay': uret(K1_K + [gs(GR, "“{x}” rolü hangi gruba aittir?"), tanim_s(F1, bol=(0, 4)), gs(KB, "“{x}” için hangisi söylenebilir?", 'kb', ekstra=["ekonomik faaliyet", "doğal afet"]), dogru_s(S1, DS("Roller ve kültürel bağlar"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(GR, "Aşağıdakilerden hangisi {g} grubundaki bir roldür?"), gh(KB, "Aşağıdakilerden hangisi bir {g} olarak gösterilebilir?", ad='kb2'), kavram_s(F1), dogru_s(S1, YS("Roller ve kültürel bağlar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [oncul_s(S1), oncul_s(S1, 4), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None)), gh(GR, "Aşağıdakilerden hangisi {g} grubundaki bir rol değildir?", degil=True)], 15, tavan=4),
}

# ---------------- K2 Toplumsal sorunlar ve müzakere ----------------
SR = {"toplumsal sorun": ["Çevre kirliliği", "Trafik kazaları", "Gürültü kirliliği", "İsraf", "Akran zorbalığı", "Kamu malına zarar verme", "Kuralların çiğnenmesi"],
      "sorunu çözmeye yönelik davranış": ["Atıkları geri dönüşüme ayırmak", "Trafik kurallarına uymak", "Toplu taşıma kullanmak", "Zorbalığı öğretmene bildirmek", "Okul eşyalarını özenle kullanmak", "Su ve elektriği tasarruflu kullanmak"]}
MZ = {"müzakerede doğru davranış": ["Karşı tarafı sözünü kesmeden dinlemek", "Ben dili kullanmak", "Ortak noktaları aramak", "Saygılı bir dil kullanmak", "Çözüme odaklanmak"],
      "müzakerede yanlış davranış": ["Karşı tarafın sözünü kesmek", "Bağırarak konuşmak", "Suçlayıcı (sen dili) kullanmak", "Yalnızca kendi isteğinde ısrar etmek", "Alay etmek"]}
ADIM = ["Sorunu tanımlamak", "Nedenlerini araştırmak", "Çözüm önerileri üretmek", "Önerileri tartışıp en uygununu seçmek", "Çözümü uygulayıp değerlendirmek"]
def adim_s(R):
    i = R.randrange(5)
    if ('adim', i) in KUL: raise Atla
    KUL.add(('adim', i)); s = ["birinci", "ikinci", "üçüncü", "dördüncü", "beşinci"][i]
    return q(f"Sorun çözme sürecinin {s} adımı hangisidir?", ADIM[i], [a for j, a in enumerate(ADIM) if j != i][:3] if i else ADIM[1:4], f"Adımlar: {' → '.join(ADIM)}.")
F2 = [("Müzakere", "Farklı görüşteki tarafların karşılıklı konuşarak ortak bir çözüme ulaşma süreci"), ("Uzlaşma", "Tarafların ortak bir noktada buluşması"),
      ("Etkin dinleme", "Konuşanı sözünü kesmeden, dikkatle ve anlamaya çalışarak dinleme"), ("Ben dili", "Duyguları karşıdakini suçlamadan, kendi duygusu üzerinden anlatma"),
      ("Akran zorbalığı", "Yaşıtlar arasında tekrarlanan fiziksel, sözel ya da dijital rahatsız etme"), ("Empati", "Kendini karşıdakinin yerine koyarak onu anlamaya çalışma")]
S2 = [("Sorun çözmenin ilk adımı sorunu tanımlamaktır.", True, ""), ("Müzakerede karşı tarafın sözü kesilebilir.", False, "söz kesilmez, dinlenir"),
      ("Ben dili kullanmak iletişimi kolaylaştırır.", True, ""), ("Uzlaşmada taraflardan biri her şeyi kaybeder.", False, "taraflar ortak noktada buluşur"),
      ("Akran zorbalığı güvenilir bir yetişkine bildirilmelidir.", True, ""), ("Toplumsal sorunların çözümünde herkesin sorumluluğu vardır.", True, ""),
      ("Empati, müzakerede karşı tarafı anlamaya yardım eder.", True, ""), ("Sorunlar görmezden gelinirse kendiliğinden çözülür.", False, "çözüm için harekete geçmek gerekir"),
      ("Gürültü kirliliği bir toplumsal sorundur.", True, ""), ("Müzakerede bağırmak tarafları ikna etmenin en iyi yoludur.", False, "saygılı dil kullanılmalıdır")]
K2_K = L([("Tarafların karşılıklı konuşarak ortak çözüme ulaşmasına ne denir?", "Müzakere", ["Kavga", "Rekabet", "Tartışmadan kaçma"], "Müzakere konuşarak çözüm arama sürecidir."),
          ("Hangisi bir toplumsal sorundur?", "Trafik kazaları", ["Kitap okumak", "Spor yapmak", "Ağaç dikmek"], "Toplumun genelini etkileyen sorunlardandır.")])
K2_Z = L([("“Sen hep gürültü yapıyorsun!” cümlesinin ben diliyle söylenişi hangisidir?", "“Ders çalışırken ses olunca dikkatim dağılıyor ve üzülüyorum.”", ["“Sus artık!”", "“Senin yüzünden çalışamıyorum.”", "“Sen hiç anlamıyorsun.”"], "Ben dili kendi duygusunu anlatır, suçlamaz."),
          ("Okul bahçesindeki çöplerle ilgili sorunu çözmek isteyen öğrencilerin önce ne yapması gerekir?", "Sorunun ne olduğunu ve nedenlerini belirlemek", ["Hemen ceza vermek", "Sorunu görmezden gelmek", "Çöpleri başkasına toplatmak"], "Sorun çözme tanımlamayla başlar.")])
K2_C = L([("İki sınıf, okulun tek basketbol sahasını teneffüste kullanmak istiyor. Hangisi uzlaşmaya dayalı bir çözümdür?", "Sahayı günlere göre sırayla kullanmak", ["Erken gelen sınıfın sahayı hep kullanması", "Okul müdürünün sahayı kapatması", "Kalabalık sınıfın diğerini zorla çıkarması"], "Uzlaşmada iki taraf da kazanır."),
          ("Bir öğrenci sosyal medyada arkadaşına kötü yorumlar yazıldığını görüyor. En doğru davranış hangisidir?", "Arkadaşına destek olup durumu bir öğretmene ya da aileye bildirmek", ["Yorumlara katılmak", "Hiçbir şey yapmamak", "Aynı şekilde karşılık vermek"], "Dijital zorbalık da bildirilmelidir.")])
K[2] = {
 'kolay': uret(K2_K + [gs(SR, "“{x}” için hangisi söylenebilir?", ekstra=["doğal afet", "ekonomik faaliyet"]), tanim_s(F2, bol=(0, 4)), adim_s, dogru_s(S2, DS("Toplumsal sorunlar ve müzakere"))], 15, tavan=4),
 'zor': uret(K2_Z + [gh(MZ, "Aşağıdakilerden hangisi {g} örneğidir?"), gh(SR, "Aşağıdakilerden hangisi bir {g} olarak gösterilebilir?", ad='sr'), kavram_s(F2), adim_s, dogru_s(S2, YS("Müzakere ve uzlaşma"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [gh(MZ, "Aşağıdakilerden hangisi {g} değildir?", degil=True), oncul_s(S2), oncul_s(S2, 4), tanim_s(F2, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(4, None))], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Kuşaktan kuşağa aktarılan alışkanlık ve uygulamalara ne denir?", "Gelenek", ["Kanun", "Teknoloji", "Statü"], "Gelenekler kültürün parçasıdır."),
                  ("Müzakerede karşı tarafı dikkatle dinlemeye ne ad verilir?", "Etkin dinleme", ["Sen dili", "Rekabet", "Suçlama"], "Etkin dinleme iletişimin temelidir.")]) +
               [gs(GR, "“{x}” hangi gruptaki bir roldür?", 'grU'), gs(MZ, "“{x}” nasıl bir davranıştır?", 'mzU', ekstra=["ekonomik faaliyet", "kültürel miras"]), tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(KB, "“{x}” nedir?", 'kbU', ekstra=["ekonomik faaliyet", "doğal afet"]), gs(SR, "“{x}” hangi gruba girer?", 'srUk', ekstra=["doğal afet", "ekonomik faaliyet"])], 20, tavan=4),
 'zor': uret([gh(KB, "Hangisi bir {g} olarak gösterilebilir?", ad='kbU2'), gh(SR, "Hangisi {g} olarak gösterilebilir?", ad='srU'), gh(MZ, "Hangisi {g} olarak gösterilebilir?", ad='mzU2'), kv(F1 + F2, "{k} için doğru açıklama hangisidir?", 'kvU'), oncul_s(SU, 3, "Birlikte yaşamakla ilgili verilenlerden hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Bir apartmanda otopark sorunu yaşayan komşuların toplantı yapıp her daireye bir park yeri ayırması hangi kavrama örnektir?", "Uzlaşma", ["Akran zorbalığı", "İsraf", "Rekabet"], "Taraflar ortak çözümde buluşmuştur."),
                  ("Bir kişinin hayatı boyunca rollerinin değişmesine en iyi örnek hangisidir?", "Öğrenciyken öğretmen, sonra dede olmak", ["Her gün okula gitmek", "Aynı takımda oynamak", "Aynı evde yaşamak"], "Roller yaşa ve duruma göre değişir."),
                  ("Farklı şehirlerden gelen öğrencilerin bulunduğu bir sınıfta yöresel yemek günü düzenlenmesi en çok neye katkı sağlar?", "Kültürel zenginliğin tanınmasına ve birlik duygusuna", ["Öğrenciler arasında rekabete", "İsrafın artmasına", "Toplumsal sorunların çoğalmasına"], "Farklılıkları tanımak birlikte yaşamayı güçlendirir."),
                  ("Müzakere sürecinde taraflardan biri “Ben haklıyım, başka bir şey dinlemem.” derse hangi ilke ihlal edilmiş olur?", "Karşı tarafı dinleme ve ortak çözüm arama", ["Saygılı dil kullanma ilkesi korunmuş olur", "Ben dili", "Empati kurulmuş olur"], "Müzakere iki tarafın da dinlenmesini gerektirir.")]) +
                [oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(SR, "Hangisi {g} olarak gösterilemez?", degil=True, ad='srUd'), gh(KB, "Hangisi {g} sayılmaz?", degil=True, ad='kbUd'), dogru_s(SU, YS("Birlikte yaşamak"), yanlis=True)], 20, tavan=4),
}
