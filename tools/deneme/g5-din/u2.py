# 5. sınıf Din Kültürü · 2. ünite: Namaz
K = {}

# ---------------- K1 Namazın önemi ve hazırlık ----------------
REKAT = [("Sabah", 2), ("Öğle", 4), ("İkindi", 4), ("Akşam", 3), ("Yatsı", 4)]
def rekat_s(R):
    a, b = R.sample(REKAT, 2)
    return q(f"{a[0]} ve {b[0].lower()} namazlarının farz rekâtlarının toplamı kaçtır?", str(a[1] + b[1]), sec(R, str(a[1] + b[1]), [str(a[1] + b[1] + x) for x in (-2, -1, 1, 2)]), f"{a[0]} {a[1]} + {b[0].lower()} {b[1]} = {a[1] + b[1]} rekât.")
def rekat2_s(R):
    n = R.choice([2, 3])
    d = {2: "Sabah", 3: "Akşam"}[n]
    return q(f"Farzı {n} rekât olan vakit namazı hangisidir?", d, [x for x, _ in REKAT if x != d][:3] if n == 2 else ["Sabah", "Öğle", "Yatsı"], f"Farz rekâtlar: sabah 2, öğle 4, ikindi 4, akşam 3, yatsı 4.")
SART = {"Namazın dış şartı (hazırlık)": ["Hadesten taharet (abdest)", "Necasetten taharet (temizlik)", "Setr-i avret (örtünme)", "İstikbal-i kıble (kıbleye yönelme)", "Vakit", "Niyet"],
        "Namazın iç şartı (rükün)": ["İftitah tekbiri", "Kıyam (ayakta durmak)", "Kıraat (Kur'an okumak)", "Rükû", "Secde", "Ka'de-i ahîre (son oturuş)"]}
F1 = [("Kıyam", "Namazda ayakta durmak"), ("Kıraat", "Namazda ayakta Kur'an okumak"), ("Rükû", "Namazda elleri dizlere koyarak eğilmek"), ("Secde", "Alnı, burnu, elleri, dizleri ve ayak parmaklarını yere koymak"),
      ("İftitah tekbiri", "Namaza “Allahu ekber” diyerek başlamak"), ("Ka'de-i ahîre", "Namazın sonunda Tahiyyat okuyacak kadar oturmak"), ("İstikbal-i kıble", "Namazda Kâbe yönüne dönmek"),
      ("Setr-i avret", "Vücudun örtülmesi gereken yerlerini örtmek"), ("Hadesten taharet", "Abdest alarak namaza hazırlanmak"), ("Necasetten taharet", "Beden, elbise ve namaz kılınacak yerin temiz olması")]
S1 = [("Namaz günde beş vakit kılınır.", True, ""), ("Sabah namazının farzı 4 rekâttır.", False, "2 rekâttır"), ("Akşam namazının farzı 3 rekâttır.", True, ""),
      ("Abdest namazın iç şartlarındandır.", False, "dış şartlarındandır"), ("Rükû namazın iç şartlarındandır.", True, ""), ("Namaz İslam'ın beş şartından biridir.", True, ""),
      ("Peygamberimiz namazı dinin direği olarak nitelemiştir.", True, ""), ("Namazda kıbleye yönelmek gerekmez.", False, "istikbal-i kıble namazın şartıdır"), ("Yatsı namazının farzı 4 rekâttır.", True, ""),
      ("Namaz vakti girmeden kılınabilir.", False, "vakit namazın dış şartlarındandır")]
K1_K = L([
 ("Namaz günde kaç vakit kılınır?", "5", ["3", "4", "7"], "Namaz günde beş vakit kılınır."),
 ("Namaza başlamadan önce yapılan temizlik hangisidir?", "Abdest almak", ["Rükû yapmak", "Secde etmek", "Tahiyyat okumak"], "Abdest namazın dış şartıdır."),
 ("Namazda hangi yöne dönülür?", "Kâbe'ye (kıbleye)", ["Doğuya", "Kuzeye", "Mescid-i Aksa'ya"], "Kıble Kâbe'dir."),
])
K1_Z = L([
 ("Namazın dış şartları ile iç şartları arasındaki fark hangisidir?", "Dış şartlar namazdan önce, iç şartlar namazın içinde yerine getirilir.", ["İkisi de namazdan sonra yapılır.", "Dış şartlar namazın içinde yapılır.", "İç şartlar yalnızca cuma namazında yapılır."], "Dış şartlar hazırlık, iç şartlar namazın kendisidir."),
 ("Bir günde kılınan beş vakit namazın farz rekâtlarının toplamı kaçtır?", "17", ["15", "16", "20"], "2 + 4 + 4 + 3 + 4 = 17."),
 ("Kirli bir elbiseyle namaza durmak namazın hangi şartına aykırıdır?", "Necasetten taharet", ["Kıyam", "Rükû", "Kıraat"], "Beden, elbise ve yer temiz olmalıdır."),
])
K1_C = L([
 ("Bir öğrenci abdest almış, temiz giyinmiş, kıbleye dönmüş ve vakit girmiş. Namaza başlamak için başka hangi dış şartı yerine getirmesi gerekir?", "Niyet etmek", ["Rükû yapmak", "Secde etmek", "Son oturuşu yapmak"], "Dış şartlar: hadesten ve necasetten taharet, setr-i avret, istikbal-i kıble, vakit, niyet."),
 ("Namaz kılan bir kişi sırasıyla “Allahu ekber” der, ayakta Fâtiha okur, eğilir ve yere kapanır. Bu hareketler sırasıyla hangileridir?", "İftitah tekbiri – kıraat – rükû – secde", ["Kıyam – rükû – secde – kıraat", "Niyet – kıble – secde – rükû", "Secde – rükû – kıyam – tekbir"], "İç şartların sırası."),
 ("Peygamberimizin namazı “dinin direği” olarak nitelemesi neyi anlatır?", "Namazın dinde temel ve vazgeçilmez bir ibadet olduğunu", ["Namazın isteğe bağlı olduğunu", "Namazın yalnızca camide kılınabileceğini", "Namazın sadece cuma günü kılındığını"], "Direk binayı ayakta tuttuğu gibi namaz da dini ayakta tutar."),
])
K[1] = {
 'kolay': uret(K1_K + [rekat2_s, grup_hangi_s(SART, ["Aşağıdakilerden hangisi {g} olarak sayılır?"]), tanim_s(F1, bol=(0, 5)), dogru_s(S1, DS("Namaz"))], 15, tavan=3),
 'zor': uret(K1_Z + [rekat_s, grup_s(SART, ["“{x}” namazın hangi şartlarındandır?"], "{x} → {g}.", ekstra=["Namazın sünneti", "Namazı bozan durum"]), kavram_s(F1, bol=(5, None)), dogru_s(S1, YS("Namazın şartları"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [rekat_s, grup_hangi_s(SART, ["Aşağıdakilerden hangisi {g} olarak sayılmaz?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Namaz çeşitleri ve namazın kazandırdıkları ----------------
CESIT = [("Beş vakit namaz", "Farz; günde beş vakit kılınır."), ("Cuma namazı", "Erkeklere farz; cemaatle kılınır, hutbe okunur."), ("Cenaze namazı", "Farz-ı kifâye; rükû ve secdesi yoktur."),
         ("Bayram namazları", "Vacip; Ramazan ve Kurban bayramlarında kılınır."), ("Vitir namazı", "Vacip; yatsıdan sonra 3 rekât kılınır."), ("Teravih namazı", "Sünnet; Ramazan'da yatsıdan sonra kılınır.")]
KAZ = {"Namazın kazandırdığı güzel bir alışkanlık": ["Zamanı iyi kullanma alışkanlığı", "Beden ve ruh temizliği", "Düzenli olma", "Birlik ve kardeşlik duygusu", "Kötülüklerden uzaklaşma", "Allah'a yakınlık"],
       "Namazın kazandırmadığı kötü bir alışkanlık": ["Tembellik", "Düzensizlik", "Bencillik", "Kibir", "İsraf"]}
S2 = [("Cenaze namazında rükû ve secde yoktur.", True, ""), ("Teravih namazı Kurban Bayramı'nda kılınır.", False, "Ramazan ayında kılınır"), ("Cuma namazında hutbe okunur.", True, ""),
      ("Vitir namazı 3 rekâttır.", True, ""), ("Bayram namazlarının hükmü farzdır.", False, "vaciptir"), ("Tahiyyat duası namazda oturuşlarda okunur.", True, ""),
      ("Namaz zamanı iyi kullanma alışkanlığı kazandırır.", True, ""), ("Vitir namazı sabah namazından sonra kılınır.", False, "yatsıdan sonra kılınır"),
      ("Cemaatle kılınan namaz birlik ve kardeşlik duygusunu güçlendirir.", True, ""), ("Cenaze namazı farz-ı kifâyedir.", True, "")]
K2_K = L([
 ("Cuma namazı haftanın hangi günü kılınır?", "Cuma", ["Pazartesi", "Cumartesi", "Pazar"], "Cuma namazı cuma günü öğle vaktinde kılınır."),
 ("Ramazan ayında kılınan namaz hangisidir?", "Teravih", ["Cenaze", "Cuma", "Bayram"], "Teravih Ramazan'a özgüdür."),
 ("Namaz kılan bir kişiye hangi alışkanlığı kazandırır?", "Düzenli olma", ["Tembellik", "Düzensizlik", "İsraf"], "Belirli vakitler düzen kazandırır."),
])
K2_Z = L([
 ("Cenaze namazının diğer namazlardan farkı hangisidir?", "Ayakta kılınması, rükû ve secdesinin olmaması", ["Hutbe okunması", "Ramazan'da kılınması", "Dört rekât olması"], "Cenaze namazı ayakta tekbirlerle kılınır."),
 ("“Farz-ı kifâye” ne demektir?", "Bir grup Müslümanın yapmasıyla diğerlerinin üzerinden sorumluluğun kalktığı farz", ["Herkesin tek tek yapması gereken farz", "Yapılması yasak olan davranış", "İsteğe bağlı ibadet"], "Cenaze namazı farz-ı kifâyedir."),
 ("“Namaz, insanı hayâsızlıktan ve kötülükten alıkoyar.” (Ankebût, 45) ayeti namazın hangi faydasını vurgular?", "Kötü davranışlardan uzaklaştırmasını", ["Bedeni güçlendirmesini", "Zengin etmesini", "Uykuyu düzenlemesini"], "Namaz ahlaki gelişime katkı sağlar."),
])
K2_C = L([
 ("Bir öğrenci: “Namaz kılan biri günde beş kez abdest alır, belli saatlerde işini bırakır ve cemaatle birlikte saf tutar.” diyor. Bu ifadede namazın hangi kazanımlarına değinilmiştir?", "Temizlik, zaman bilinci ve birlik duygusu", ["Zenginlik, şöhret ve güç", "Tembellik ve düzensizlik", "Yalnızlık ve bencillik"], "Abdest temizlik, vakit zaman bilinci, cemaat birlik kazandırır."),
 ("Hükmü vacip olan namazlar hangi seçenekte birlikte verilmiştir?", "Bayram namazları ve vitir namazı", ["Cuma ve cenaze namazı", "Teravih ve sabah namazı", "Beş vakit ve teravih"], "Bayram namazları ve vitir vaciptir."),
 ("Tahiyyat duasında “Allah'tan başka ilah olmadığına ve Muhammed'in O'nun kulu ve elçisi olduğuna şahitlik ederim.” ifadesi yer alır. Bu ifade hangi inancı dile getirir?", "Kelime-i şehadet (tevhit ve peygamberliğe iman)", ["Ahiret gününün tarihi", "Namazın rekât sayısı", "Orucun hükmü"], "Bu cümle şehadet getirmektir."),
])
K2_EK = L([
 ("Cuma namazında imamın cemaate minberden yaptığı konuşmaya ne denir?", "Hutbe", ["Vaaz", "Ezan", "Kamet"], "Cuma namazında hutbe okunur."),
 ("Bayram namazları yılda kaç kez kılınır?", "2", ["1", "3", "5"], "Ramazan ve Kurban bayramlarında birer kez."),
 ("Yatsı namazından sonra kılınan, vacip olan namaz hangisidir?", "Vitir", ["Teravih", "Cuma", "Cenaze"], "Vitir yatsıdan sonra 3 rekât kılınır."),
 ("Namazın her rekâtında okunan sure hangisidir?", "Fâtiha", ["İhlas", "Kevser", "Kureyş"], "Fâtiha her rekâtta okunur."),
 ("Camide namazı kıldıran kişiye ne denir?", "İmam", ["Müezzin", "Hatip", "Cemaat"], "Namazı imam kıldırır."),
 ("Bir öğrenci okuldan önce sabah namazını kılmak için erken kalkıyor. Bu durum ona hangi alışkanlığı kazandırır?", "Zamanı iyi kullanma ve erken kalkma", ["Tembellik", "Geç kalma", "Düzensizlik"], "Namaz vakitleri düzen kazandırır."),
 ("Cemaatle namaz kılarken herkesin yan yana saf tutması hangi değeri yansıtır?", "Eşitlik ve kardeşlik", ["Rekabet", "Ayrımcılık", "Kibir"], "Safta zengin-yoksul yan yanadır."),
 ("Cenaze namazı kime kılınır?", "Vefat eden Müslümana", ["Yeni doğan bebeğe", "Hacca gidene", "Bayramda herkese"], "Cenaze namazı vefat eden için kılınır."),
])
K[2] = {
 'kolay': uret(K2_K + K2_EK[:2] + [tanim_s([(a, b) for a, b in CESIT], ["“{t}” Bu özellik hangi namaza aittir?"], bol=(0, 3)), grup_hangi_s(KAZ, ["Aşağıdakilerden hangisi {g} olarak gösterilebilir?"]), dogru_s(S2, DS("Namaz çeşitleri"))], 15, tavan=3),
 'zor': uret(K2_Z + [tanim_s(CESIT, ["“{t}” Hangi namaz böyle tanımlanır?"], bol=(3, None)), kavram_s(CESIT, ["{k} ile ilgili hangisi doğrudur?"]), grup_hangi_s(KAZ, ["Aşağıdakilerden hangisi {g} olarak gösterilemez?"], degil=True), dogru_s(S2, YS("Namaz çeşitleri"), yanlis=True)], 15, tavan=3),
 'cokzor': None,
}
K[2]['cokzor'] = uret(K2_C + K2_EK[2:6] + [oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4)

SU = S1 + S2 + [("Fâtiha suresi namazın her rekâtında okunur.", True, ""), ("Namazı kıldıran kişiye müezzin denir.", False, "imam denir; müezzin ezan okur"), ("Cuma namazı cemaatle kılınır.", True, ""),
                ("Bir günde 17 rekât farz namaz kılınır.", True, ""), ("Teravih namazı farzdır.", False, "sünnettir"), ("Secde namazın iç şartlarındandır.", True, "")]
U = {
 'kolay': uret(L([
   ("Hangi vakit namazının farzı 4 rekât değildir?", "Sabah", ["Öğle", "İkindi", "Yatsı"], "Sabah 2, akşam 3; diğerleri 4 rekâttır."),
   ("Namazdan önce alınan abdest hangi şartlar grubundadır?", "Dış şartlar", ["İç şartlar", "Namazı bozanlar", "Sünnetler"], "Abdest (hadesten taharet) dış şarttır."),
   ("Kıble neresidir?", "Kâbe", ["Mescid-i Nebevi", "Kudüs", "Hira mağarası"], "Kıble Mekke'deki Kâbe'dir."),
   ("Cenaze namazının hükmü nedir?", "Farz-ı kifâye", ["Sünnet", "Vacip", "Mubah"], "Cenaze namazı farz-ı kifâyedir."),
   ("Namazda ayakta Kur'an okumaya ne denir?", "Kıraat", ["Kıyam", "Rükû", "Secde"], "Kıraat: okumak."),
   ("Namaz kılmak İslam'ın kaç şartından biridir?", "5", ["3", "4", "6"], "İslam'ın beş şartı vardır."),
   ("Erkeklere farz olan ve haftada bir kılınan namaz hangisidir?", "Cuma namazı", ["Teravih", "Vitir", "Cenaze"], "Cuma namazı haftada bir kılınır."),
   ("Namaz kılan kişi hangi duruşta alnını yere koyar?", "Secde", ["Rükû", "Kıyam", "Oturuş"], "Secdede alın yere konur."),
   ("Namaz insana hangi temizliği kazandırır?", "Beden ve ruh temizliği", ["Yalnızca ev temizliği", "Araba temizliği", "Hiçbir temizlik"], "Abdest bedeni, ibadet ruhu temizler."),
   ("Farzı 3 rekât olan tek vakit namazı hangisidir?", "Akşam", ["Sabah", "Öğle", "Yatsı"], "Akşam namazının farzı 3 rekâttır."),
   ("Namaza başlarken söylenen söz hangisidir?", "Allahu ekber", ["Elhamdülillah", "Sübhanallah", "Âmin"], "İftitah tekbiri: Allahu ekber."),
   ("Bayram namazları hangi bayramlarda kılınır?", "Ramazan ve Kurban bayramlarında", ["Yılbaşında", "Cumhuriyet Bayramı'nda", "Doğum günlerinde"], "Dinî bayramlarda kılınır."),
   ("Namazda eğilerek elleri dizlere koymaya ne denir?", "Rükû", ["Secde", "Kıyam", "Kıraat"], "Rükû: eğilmek."),
   ("Namazdaki oturuşlarda okunan dua hangisidir?", "Tahiyyat", ["Kunut", "Sübhaneke", "Fâtiha"], "Tahiyyat her oturuşta okunur."),
 ]) + K2_EK[6:] + [rekat_s, dogru_s(SU, DS("Namaz"))], 20, tavan=3),
 'zor': uret(L([
   ("Bir kişi öğle namazının vakti çıktıktan sonra namazı kılmak istiyor. Hangi şartı kaçırmıştır?", "Vakit", ["Kıyam", "Kıraat", "Secde"], "Namaz vaktinde kılınmalıdır."),
   ("İç şartlardan hangisi namazın sonunda yapılır?", "Ka'de-i ahîre", ["İftitah tekbiri", "Kıyam", "Kıraat"], "Son oturuş namazın sonundadır."),
   ("Bir günde kılınan farz rekâtların toplamı ile vitir namazının rekât sayısı toplanırsa kaç eder?", "20", ["17", "19", "21"], "17 + 3 = 20."),
   ("Cuma namazını öğle namazından ayıran özellik hangisidir?", "Cemaatle kılınması ve hutbe okunması", ["Gece kılınması", "Rükûsuz olması", "Ramazan'da kılınması"], "Cuma namazında hutbe vardır."),
   ("Namazın dış şartlarından “setr-i avret” ne demektir?", "Vücudun örtülmesi gereken yerlerini örtmek", ["Kıbleye dönmek", "Abdest almak", "Niyet etmek"], "Setr-i avret: örtünme."),
   ("Namaz kılan bir kişinin kötü söz söylemekten kaçınması namazın hangi etkisini gösterir?", "Kötülüklerden uzaklaştırma", ["Zaman kaybı", "Yorgunluk", "Tembellik"], "Ankebût 45: namaz kötülükten alıkoyar."),
   ("Vacip ile farz arasındaki fark hangisidir?", "Farz kesin emirdir; vacip farz kadar kesin olmasa da yapılması gereken ibadettir.", ["İkisi aynıdır.", "Vacip yasak demektir.", "Farz isteğe bağlıdır."], "Bayram ve vitir namazı vaciptir."),
   ("Kıble yönünü bulmak için camide hangi bölüme bakılır?", "Mihrap", ["Minare", "Şadırvan", "Kubbe"], "Mihrap kıbleyi gösterir."),
   ("Teravih namazının hükmü nedir?", "Sünnet", ["Farz", "Vacip", "Farz-ı kifâye"], "Teravih sünnettir."),
   ("Namazı cemaatle kılmanın topluma faydası hangisidir?", "İnsanların birbirini tanıması, kaynaşması ve dayanışması", ["İnsanların birbirinden uzaklaşması", "Kibir duygusunun artması", "Rekabetin artması"], "Cemaat sosyal birliği güçlendirir."),
   ("Bir öğrenci namaz kılarken yanlışlıkla Kâbe'ye arkasını dönerse hangi şart yerine gelmemiş olur?", "İstikbal-i kıble", ["Setr-i avret", "Niyet", "Kıraat"], "Kıbleye yönelmek şarttır."),
   ("Sabah ve akşam namazlarının farz rekâtları farkı kaçtır?", "1", ["2", "3", "0"], "3 − 2 = 1."),
   ("“Kıyam” ile “kıraat” arasındaki ilişki hangisidir?", "Kıraat, kıyam (ayakta duruş) sırasında yapılır.", ["Kıraat secdede yapılır.", "Kıyam oturarak yapılır.", "İkisi aynı anlamdadır."], "Ayakta dururken Kur'an okunur."),
 ]) + [rekat_s, kavram_s(F1, ["Namazdaki “{k}” ne anlama gelir?"], bol=(0, 5)), dogru_s(SU, YS("Namaz"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Ali abdest aldı, temiz giyindi, kıbleye döndü ve “Allahu ekber” diyerek namaza başladı. Ancak namaza başlarken hangi namazı kılacağını düşünmedi. Hangi şart eksik kalmıştır?", "Niyet", ["Vakit", "Kıyam", "Secde"], "Niyet dış şarttır; hangi namazın kılınacağı kalben belirlenir."),
   ("Bir arkadaşınız “Cenaze namazında secde var mı?” diye soruyor. En doğru cevap hangisidir?", "Hayır; cenaze namazı ayakta kılınır, rükû ve secdesi yoktur.", ["Evet, iki secdesi vardır.", "Evet, dört secdesi vardır.", "Cenaze namazı oturarak kılınır."], "Cenaze namazı ayakta tekbirlerle kılınır."),
   ("Aşağıdaki namazlar hükümlerine göre eşleştirildiğinde hangisi doğrudur?", "Cuma – farz / Vitir – vacip / Teravih – sünnet", ["Cuma – sünnet / Vitir – farz / Teravih – vacip", "Cuma – vacip / Vitir – sünnet / Teravih – farz", "Cuma – farz / Vitir – sünnet / Teravih – vacip"], "Cuma farz, vitir vacip, teravih sünnet."),
   ("Bir işçi her gün namaz vakitlerine göre işlerini planlıyor. Bu durum namazın hangi kazanımına örnektir?", "Zaman bilinci ve düzen", ["Tembellik", "Düzensizlik", "Bencillik"], "Vakitler günü düzenler."),
   ("“Namaz kılan ama yalan söyleyen biri” için hangisi söylenebilir?", "Namazın kazandırması gereken ahlaki etkiyi hayatına yansıtamamıştır.", ["Namazı tam etkisini göstermiştir.", "Yalan namazla ilgili değildir; sorun yoktur.", "Namazı bırakmalıdır."], "Namaz kötülükten alıkoymalıdır (Ankebût 45)."),
   ("Namazın şartları ile ilgili hangi eşleştirme yanlıştır?", "Rükû – dış şart", ["Abdest – dış şart", "Kıyam – iç şart", "Niyet – dış şart"], "Rükû iç şarttır."),
   ("Bir gün boyunca dört vakit namaz kılmış biri hangi namazı kılmamış olursa toplam 14 rekât farz kılmış olur?", "Akşam", ["Sabah", "Öğle", "Yatsı"], "17 − 3 = 14 → akşam namazı."),
   ("Cemaatle namazda zengin ile yoksulun, yaşlı ile gencin aynı safta durması hangi sonucu doğurur?", "İnsanların Allah katında eşit olduğu bilincini güçlendirir.", ["Zenginlerin öne geçmesini sağlar.", "Toplumu ayrıştırır.", "Yaşlıları dışlar."], "Saf eşitliği simgeler."),
   ("Tahiyyat duasında Peygamberimize selam verilmesi neyi gösterir?", "Peygamberimize duyulan sevgi ve saygıyı", ["Namazın sona erdiğini", "Kıbleye dönüldüğünü", "Abdestin bozulduğunu"], "Ey Peygamber, selam senin üzerine olsun."),
   ("Bir öğrenci “Abdest de namazın içinde yapılır.” diyor. Bu düşüncenin hatası nedir?", "Abdest namazdan önce alınır; namazın dış şartıdır.", ["Abdest namazdan sonra alınır.", "Abdest gerekmez.", "Abdest yalnızca cuma günü alınır."], "Abdest hazırlıktır."),
   ("Ramazan'da yatsı namazından sonra sırasıyla kılınan namazlar hangileridir?", "Teravih ve vitir", ["Cuma ve bayram", "Cenaze ve teravih", "Sabah ve vitir"], "Ramazan'da yatsıdan sonra teravih, ardından vitir kılınır."),
 ("Namazdan önce abdest almanın insana kazandırdığı en önemli alışkanlık hangisidir?", "Temizlik ve düzen", ["Tembellik", "Savurganlık", "Gösteriş"], "Abdest günde birkaç kez temizlenmeyi sağlar."),
   ("Cuma namazında hutbenin okunduğu yer hangisidir?", "Minber", ["Mihrap", "Kürsü", "Şadırvan"], "Hutbe minberde okunur."),
 ]) + [rekat_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
