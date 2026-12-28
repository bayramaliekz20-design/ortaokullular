# 8. sınıf Türkçe · 3. ünite: Erdemler
# K1 Deyimler, atasözleri ve özdeyişler · K2 Cümlede anlam
K = {}

# ---------------- K1 ----------------
DA = [("Etekleri zil çalmak", "Deyim"), ("Göz kulak olmak", "Deyim"), ("Kulak asmamak", "Deyim"), ("Dili tutulmak", "Deyim"), ("Ağzı kulaklarına varmak", "Deyim"),
      ("Burnu havada olmak", "Deyim"), ("Pireyi deve yapmak", "Deyim"), ("Eli açık olmak", "Deyim"), ("Gözden düşmek", "Deyim"),
      ("Damlaya damlaya göl olur.", "Atasözü"), ("İyilik eden iyilik bulur.", "Atasözü"), ("Doğru söyleyeni dokuz köyden kovarlar.", "Atasözü"), ("Komşu komşunun külüne muhtaçtır.", "Atasözü"),
      ("Tatlı dil yılanı deliğinden çıkarır.", "Atasözü"), ("Sakla samanı, gelir zamanı.", "Atasözü"), ("Bir elin nesi var, iki elin sesi var.", "Atasözü"), ("Ağaç yaşken eğilir.", "Atasözü"),
      ("“Hayatta en hakiki mürşit ilimdir.” (Atatürk)", "Özdeyiş"), ("“Ya olduğun gibi görün ya göründüğün gibi ol.” (Mevlana)", "Özdeyiş"), ("“Yaratılanı severiz Yaratan'dan ötürü.” (Yunus Emre)", "Özdeyiş"),
      ("“Bilgi güçtür.” (Francis Bacon)", "Özdeyiş"), ("“Ne mutlu Türk'üm diyene!” (Atatürk)", "Özdeyiş"), ("“İnsanı yaşat ki devlet yaşasın.” (Şeyh Edebali)", "Özdeyiş")]
DA_K = ["Deyim", "Atasözü", "Özdeyiş", "Tekerleme"]
DY = [("Etekleri zil çalmak", "Çok sevinmek"), ("Göz kulak olmak", "Korumak, gözetmek"), ("Kulak asmamak", "Önemsememek, dinlememek"), ("Dili tutulmak", "Heyecan ya da korkudan konuşamamak"),
      ("Burnu havada olmak", "Kibirli olmak"), ("Pireyi deve yapmak", "Küçük bir şeyi çok büyütmek"), ("Eli açık olmak", "Cömert olmak"), ("Gözden düşmek", "Sevgi ve saygıyı yitirmek"),
      ("Ağzı kulaklarına varmak", "Çok sevinmek, gülümsemek"), ("Kılı kırk yarmak", "Çok titiz davranmak"), ("Ateş pahası", "Çok pahalı"), ("Dört gözle beklemek", "Büyük bir özlemle beklemek")]
AS = [("Damlaya damlaya göl olur.", "Küçük birikimler zamanla büyük bir sonuç doğurur."), ("Bir elin nesi var, iki elin sesi var.", "Dayanışmayla iş kolaylaşır."),
      ("Ağaç yaşken eğilir.", "Eğitim küçük yaşta verilmelidir."), ("Sakla samanı, gelir zamanı.", "Gereksiz görülen şey bir gün işe yarar."), ("Tatlı dil yılanı deliğinden çıkarır.", "Güzel sözle her iş halledilir."),
      ("Doğru söyleyeni dokuz köyden kovarlar.", "Gerçekleri söyleyen kişi sevilmez."), ("Komşu komşunun külüne muhtaçtır.", "İnsanlar birbirine her zaman ihtiyaç duyar."), ("İşleyen demir ışıldar.", "Çalışan insan gelişir ve başarılı olur.")]
S1 = [("Atasözünde tam bir yargı vardır.", True, ""), ("Deyimler çoğunlukla mastarla biter.", True, ""), ("Özdeyişin söyleyeni belli değildir.", False, "belli bir kişidir"),
      ("Atasözlerinin söyleyeni belli değildir.", True, ""), ("Deyimlerin amacı öğüt vermektir.", False, "amacı anlatımı güçlendirmektir; öğüt atasözüne özgüdür"), ("Deyimler genellikle mecazlıdır.", True, ""),
      ("“Damlaya damlaya göl olur.” bir deyimdir.", False, "atasözüdür"), ("Atasözleri ve deyimler anlatımı güçlendirir.", True, ""), ("Özdeyişe vecize de denir.", True, ""),
      ("Atasözü ile özdeyişi ayırmanın yolu söyleyenin belli olup olmadığıdır.", True, ""), ("“Göz kulak olmak” bir atasözüdür.", False, "deyimdir"), ("Deyimlerde kelimelerin yeri değiştirilebilir.", False, "deyimler kalıplaşmıştır")]
K1_K = L([("Atatürk, Mevlana gibi belli bir kişiye ait olan ve düşündürücü bir yargı bildiren söz hangi türdendir?", "Özdeyiş", ["Atasözü", "Deyim", "Mâni"], "Özdeyişin söyleyeni bellidir.")])
K1_Z = L([("“Sınavı kazandığını öğrenince ağzı kulaklarına vardı.” cümlesindeki deyim hangi anlamdadır?", "Çok sevinmek", ["Çok şaşırmak", "Çok korkmak", "Çok üzülmek"], "Ağzı kulaklarına varmak: çok sevinmek.")])
K1_C = L([("“Mahalledeki yaşlı Ayşe Teyze'nin evi yandığında bütün komşular seferber oldu. Kimi yatak getirdi, kimi yemek. Bir hafta içinde yeni bir yuva kurulmuştu.” Bu metnin ana düşüncesini en iyi hangi atasözü özetler?", "Bir elin nesi var, iki elin sesi var.", ["Damlaya damlaya göl olur.", "Ağaç yaşken eğilir.", "Sakla samanı, gelir zamanı."], "Dayanışma vurgulanıyor."),
          ("I. Pireyi deve yapmak<br>II. İşleyen demir ışıldar.<br>III. “Bilgi güçtür.”<br>IV. Kılı kırk yarmak<br>Numaralı sözlerden hangileri deyimdir?", "I ve IV", ["II ve III", "I ve II", "III ve IV"], "Mastarla biten kalıp sözler deyimdir.")])
K[1] = {
 'kolay': uret(K1_K + [tur_s(DA, ["“{x}” sözü hangi türdendir?"], DA_K, ad='da'), kv(DY, "“{k}” deyiminin anlamı hangisidir?", 'dy', bol=(0, 6)), dogru_s(S1, DS("Deyim, atasözü ve özdeyiş"))], 15, tavan=5),
 'zor': uret(K1_Z + [tn(DY, "“{t}” anlamına gelen deyim hangisidir?", 'dyt'), kv(AS, "“{k}” atasözünün anlamı hangisidir?", 'as'), bul_s(DA, ["Aşağıdakilerden hangisi bir {k}dir?"], {"Deyim": "deyim", "Atasözü": "atasözü", "Özdeyiş": "özdeyiş"}, ad='dab'), dogru_s(S1, YS("Deyim, atasözü ve özdeyiş"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tn(AS, "“{t}” düşüncesini hangi atasözü anlatır?", 'ast'), bul_s(DA, ["Aşağıdakilerden hangisi {k} değildir?"], {"Deyim": "bir deyim", "Atasözü": "bir atasözü", "Özdeyiş": "bir özdeyiş"}, degil=True, ad='dad'), oncul_s(S1), oncul_s(S1, 4), kv(DY, "“{k}” sözü hangi anlamı karşılar?", 'dy2', bol=(6, None))], 15, tavan=3),
}

# ---------------- K2 Cümlede anlam ----------------
CA = [("Yağmur yağdığı için maç ertelendi.", "Neden-sonuç"), ("Çok yorulduğundan erkenden uyudu.", "Neden-sonuç"), ("Soğuk havada dışarı çıkınca hastalandı.", "Neden-sonuç"),
      ("Trafik yoğun olduğu için derse geç kaldım.", "Neden-sonuç"), ("Çok güldüğü için karnı ağrıdı.", "Neden-sonuç"),
      ("Sınavı kazanmak için gece gündüz çalışıyor.", "Amaç-sonuç"), ("Kitap almak üzere çarşıya gitti.", "Amaç-sonuç"), ("Hasta arkadaşını ziyaret etmek için hastaneye uğradı.", "Amaç-sonuç"),
      ("Sağlıklı olmak için her gün yürüyor.", "Amaç-sonuç"), ("Treni yakalayalım diye koşar adım yürüdük.", "Amaç-sonuç"),
      ("Erken yatarsan sabah dinç uyanırsın.", "Koşul-sonuç"), ("Düzenli çalışırsan başarılı olursun.", "Koşul-sonuç"), ("Hava güzel olursa pikniğe gideriz.", "Koşul-sonuç"),
      ("Okudukça daha iyi anlıyorsun.", "Koşul-sonuç"), ("Su içmezsen başın ağrır.", "Koşul-sonuç"),
      ("Bu kitap ötekinden daha sürükleyici.", "Karşılaştırma"), ("Ankara İzmir kadar kalabalık değil.", "Karşılaştırma"), ("Kardeşim benden daha uzun boylu.", "Karşılaştırma"),
      ("Bu yıl geçen yıla göre daha çok kar yağdı.", "Karşılaştırma"), ("Ali, sınıfın en hızlı koşucusudur.", "Karşılaştırma")]
CA_K = ["Neden-sonuç", "Amaç-sonuç", "Koşul-sonuç", "Karşılaştırma"]
NO = [("Türkiye'nin başkenti Ankara'dır.", "Nesnel"), ("Su yüz derecede kaynar.", "Nesnel"), ("Bu kitap 250 sayfadır.", "Nesnel"), ("Kurtuluş Savaşı 1922'de zaferle sonuçlandı.", "Nesnel"),
      ("Dünya Güneş'in çevresinde döner.", "Nesnel"), ("Atatürk 1881'de Selanik'te doğdu.", "Nesnel"), ("Bu okulda 600 öğrenci var.", "Nesnel"),
      ("Ankara en güzel şehirdir.", "Öznel"), ("Bu kitap çok sıkıcı.", "Öznel"), ("Bence en iyi mevsim sonbahardır.", "Öznel"), ("Bu film harika bir yapım.", "Öznel"),
      ("Kırmızı en yakışan renktir.", "Öznel"), ("Matematik dünyanın en zevkli dersidir.", "Öznel"), ("Bu şarkı insanın içini ısıtıyor.", "Öznel")]
S2 = [("Neden-sonuçta eylem gerçekleşmiştir.", True, ""), ("Amaç-sonuçta eylem henüz gerçekleşmemiştir, hedeflenir.", True, ""), ("“-sa/-se” eki koşul bildirir.", True, ""),
      ("Nesnel yargı kişiden kişiye değişir.", False, "değişmez; kanıtlanabilir"), ("“Bence” sözü cümleyi öznel yapar.", True, ""), ("“için” her zaman amaç bildirir.", False, "neden de bildirebilir"),
      ("Öznel yargı tartışılabilir.", True, ""), ("Karşılaştırmada “daha, en, kadar” gibi sözcükler kullanılır.", True, ""), ("“Yağmur yağdığı için maç ertelendi.” amaç-sonuç cümlesidir.", False, "neden-sonuç cümlesidir"),
      ("Örtülü anlam söylenmeden anlaşılan anlamdır.", True, ""), ("Nesnel yargılar kanıtlanamaz.", False, "kanıtlanabilir"), ("“Bu yıl da fuara gittik.” cümlesinde daha önce de gidildiği anlamı vardır.", True, "")]
K2_K = L([("Hangi cümlede öznel bir yargı vardır?", "Bu yaz geçirdiğimiz en güzel yazdı.", ["Bu yaz ağustos ayı çok sıcaktı.", "Yaz mevsimi haziranda başlar.", "Bu yaz 30 gün tatil yaptık."], "“En güzel” kişisel değerlendirmedir.")])
K2_C = L([("“Kardeşim de bu yıl liseye başladı.” cümlesinden aşağıdakilerin hangisi çıkarılabilir?", "Daha önce başka birinin de liseye başladığı", ["Kardeşin liseyi bitirdiği", "Kardeşin hiç okula gitmediği", "Liseye yalnız kardeşin başladığı"], "“de” bağlacı örtülü anlam katar."),
          ("I. Ders çalışmak için kütüphaneye gitti.<br>II. Ders çalıştığı için başarılı oldu.<br>III. Ders çalışırsa başarılı olur.<br>Bu cümlelerde sırasıyla hangi anlam ilişkileri vardır?", "Amaç-sonuç – neden-sonuç – koşul-sonuç", ["Neden-sonuç – amaç-sonuç – koşul-sonuç", "Koşul-sonuç – neden-sonuç – amaç-sonuç", "Amaç-sonuç – koşul-sonuç – neden-sonuç"], "Hedef, gerçekleşmiş sebep, şart.")])
K[2] = {
 'kolay': uret(K2_K + [tur_s(CA, ["“{x}” cümlesinde hangi anlam ilişkisi vardır?"], CA_K, ad='ca'), tur_s(NO, ["“{x}” cümlesi nesnel mi öznel mi?"], ["Nesnel", "Öznel", "Hem nesnel hem öznel", "Yargı bildirmez"], ad='no'), dogru_s(S2, DS("Cümlede anlam"))], 15, tavan=5),
 'zor': uret([tur_s(CA, ["“{x}” cümlesindeki anlam ilişkisi hangisidir?"], CA_K, ad='ca2'), bul_s(CA, ["Aşağıdaki cümlelerin hangisinde {k} ilişkisi vardır?"], {k: k.lower() for k in CA_K}, ad='cab'), bul_s(NO, ["Aşağıdaki cümlelerin hangisinde {k} bir yargı vardır?"], {"Nesnel": "nesnel", "Öznel": "öznel"}, ad='nob'), dogru_s(S2, YS("Cümlede anlam"), yanlis=True), oncul_s(S2)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(CA, ["Aşağıdaki cümlelerin hangisinde {k} ilişkisi yoktur?"], {k: k.lower() for k in CA_K}, degil=True, ad='cad'), bul_s(NO, ["Aşağıdaki cümlelerin hangisi {k} değildir?"], {"Nesnel": "nesnel", "Öznel": "öznel"}, degil=True, ad='nod'), oncul_s(S2, 4), dogru_s(S2, YS("Cümlede anlam ilişkileri"), yanlis=True)], 15, tavan=4),
}

SU = S1 + S2 + [("“Kılı kırk yarmak” çok titiz olmak demektir.", True, ""), ("Koşul-sonuç cümlelerinde “için” bağlacı kullanılmaz; yalnızca “-sa” kullanılır.", False, "-dıkça, -madıkça da koşul bildirir"),
                ("“Bir elin nesi var, iki elin sesi var.” dayanışmayı anlatır.", True, ""), ("Özdeyişler anonimdir.", False, "söyleyeni bellidir")]
U = {
 'kolay': uret(L([("“Etekleri zil çalmak” deyimi hangi anlamdadır?", "Çok sevinmek", ["Çok korkmak", "Çok yorulmak", "Çok kızmak"], "Etekleri zil çalmak: çok sevinmek.")])
               + [tur_s(DA, ["Söz: “{x}”<br>Bu söz hangi türdendir?"], DA_K, ad='daU'), tur_s(CA, ["Cümle: “{x}”<br>Anlam ilişkisi hangisidir?"], CA_K, ad='caU'), tur_s(NO, ["Cümle: “{x}”<br>Bu yargı nasıldır?"], ["Nesnel", "Öznel", "Hem nesnel hem öznel", "Yargı bildirmez"], ad='noU'), dogru_s(SU, DS("Deyimler ve cümlede anlam"))], 20, tavan=5),
 'zor': uret([tn(DY, "Anlam: “{t}”<br>Bu anlamı karşılayan deyim hangisidir?", 'dyU'), kv(AS, "“{k}” atasözü ne anlatır?", 'asU'), bul_s(CA, ["Hangi cümlede {k} ilişkisi vardır?"], {k: k.lower() for k in CA_K}, ad='cabU'), bul_s(DA, ["Hangisi bir {k}dir?"], {"Deyim": "deyim", "Atasözü": "atasözü", "Özdeyiş": "özdeyiş"}, ad='dabU'), oncul_s(SU)], 20, tavan=4),
 'cokzor': uret(L([("“Kimse onun uyarılarına kulak asmadı; oysa o, felaketin geleceğini aylar önce söylemişti.” cümlesiyle ilgili hangisi söylenemez?", "Atasözü kullanılmıştır.", ["Deyim kullanılmıştır.", "Örtülü olarak uyarının haklı çıktığı anlatılmıştır.", "Nesnel bir yargı vardır."], "Kulak asmamak deyimdir; atasözü yoktur."),
                   ("Aşağıdaki cümlelerin hangisinde hem deyim hem neden-sonuç ilişkisi vardır?", "Haberi duyunca dili tutuldu.", ["Sınavı kazanmak için çok çalıştı.", "Erken kalkarsan treni yakalarsın.", "Bu kitap ötekinden daha ilginç."], "Dili tutulmak deyim; haberi duyması sebep.")])
                + [bul_s(CA, ["Hangi cümlede {k} ilişkisi yoktur?"], {k: k.lower() for k in CA_K}, degil=True, ad='caUd'), bul_s(DA, ["Hangisi {k} değildir?"], {"Deyim": "bir deyim", "Atasözü": "bir atasözü", "Özdeyiş": "bir özdeyiş"}, degil=True, ad='daUd'),
                   oncul_s(SU, 4), dogru_s(SU, YS("Erdemler ünitesi"), yanlis=True), tn(AS, "“{t}” Bu düşünceyi anlatan atasözü hangisidir?", 'astU')], 20, tavan=4),
}
