# 8. sınıf Türkçe · 5. ünite: Bilim ve Teknoloji
# K1 Grafik, tablo ve görsel okuma · K2 Cümle türleri
K = {}

# ---------------- K1 Grafik ve tablo ----------------
KON = [("Kütüphane ziyaretçi sayısı", ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], "kişi"), ("Bir okulun aylara göre okunan kitap sayısı", ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs"], "kitap"),
       ("Bir sitenin günlük ziyaretçi sayısı (bin)", ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], "bin kişi"), ("Bir fidanlıkta yıllara göre dikilen fidan sayısı", ["2020", "2021", "2022", "2023", "2024"], "fidan"),
       ("Sınıfların geri dönüşüme gönderdiği kâğıt miktarı (kg)", ["5-A", "5-B", "6-A", "6-B", "7-A"], "kg"), ("Bilim fuarını ziyaret eden öğrenci sayısı", ["1. gün", "2. gün", "3. gün", "4. gün", "5. gün"], "öğrenci")]
def _tab(R, n=4):
    b, et, bir = R.choice(KON); i0 = R.randrange(0, 5 - n + 1); et = et[i0:i0 + n]
    v = R.sample(range(10, 95, 5), n)
    t = "<table class='t'><tr><th>" + "</th><th>".join(et) + "</th></tr><tr><td>" + "</td><td>".join(str(x) for x in v) + "</td></tr></table>"
    return b, et, v, bir, f"<b>{b}</b>{t}"
def gr_max(R):
    b, et, v, bir, t = _tab(R); tip = R.choice(['en çok', 'en az']); key = ('gm', b, tuple(v), tip)
    if key in KUL: raise Atla
    KUL.add(key); i = v.index(max(v) if tip == 'en çok' else min(v))
    return q(f"{t}Tabloya göre {tip} değer hangisine aittir?", et[i], [e for e in et if e != et[i]][:3], f"{et[i]}: {v[i]} {bir}.")
def gr_fark(R):
    b, et, v, bir, t = _tab(R); i, j = sorted(R.sample(range(len(v)), 2)); key = ('gf', b, tuple(v), i, j)
    if key in KUL: raise Atla
    KUL.add(key); d = abs(v[i] - v[j])
    return q(f"{t}Tabloya göre {et[i]} ile {et[j]} arasındaki fark kaçtır?", f"{d} {bir}", [f"{x} {bir}" for x in sec(R, d, [d + 5, d - 5 if d > 5 else d + 15, d + 10, v[i] + v[j]])], f"{max(v[i], v[j])} − {min(v[i], v[j])} = {d}.")
def gr_yorum(R):
    b, et, v, bir, t = _tab(R); key = ('gy', b, tuple(v))
    if key in KUL: raise Atla
    KUL.add(key); i = v.index(max(v)); j = v.index(min(v))
    d = f"En yüksek değer {et[i]}, en düşük değer {et[j]} için görülmüştür."
    yan = [f"En yüksek değer {et[j]} için görülmüştür.", f"Değerler “{et[0]}” sütunundan itibaren sürekli artmıştır." if not all(v[k] < v[k + 1] for k in range(len(v) - 1)) else f"Değerler sürekli azalmıştır.",
           f"Değerler, hava koşulları nedeniyle {et[j]} için düşmüştür."]
    return q(f"{t}Bu tabloya göre aşağıdakilerden hangisi kesin olarak söylenebilir?", d, yan, "Tabloda yazmayan sebepler çıkarılamaz; değerler tek tek karşılaştırılır.")
def gr_top(R):
    b, et, v, bir, t = _tab(R, 3); key = ('gt', b, tuple(v))
    if key in KUL: raise Atla
    KUL.add(key); d = sum(v)
    return q(f"{t}Tablodaki değerlerin toplamı kaçtır?", f"{d} {bir}", [f"{x} {bir}" for x in sec(R, d, [d + 10, d - 10, d + 5, d - 5])], " + ".join(map(str, v)) + f" = {d}.")
S1 = [("Grafikte yazmayan sebepler grafikten çıkarılamaz.", True, ""), ("Grafik okurken önce başlık ve eksen adları okunur.", True, ""), ("Grafikteki en yüksek sütun en büyük değeri gösterir.", True, ""),
      ("Tablo okunurken birim önemsizdir.", False, "birim değerin anlamını belirler"), ("Seçenekleri tek tek grafikle karşılaştırmak gerekir.", True, ""), ("Grafikte artışın nedeni her zaman yazılıdır.", False, "çoğu zaman yazmaz; sebep çıkarılamaz"),
      ("İki değerin farkı, büyük değerden küçük değer çıkarılarak bulunur.", True, ""), ("Çizgi grafiği değişimi göstermek için uygundur.", True, ""), ("Grafikte olmayan bir bilgi doğru kabul edilebilir.", False, "grafikte olmayan bilgi doğru sayılmaz"),
      ("Sütun grafiğinde sütunların uzunluğu değerleri gösterir.", True, ""), ("Bir tablodaki en küçük değer, artışın en çok olduğu yeri gösterir.", False, "en küçük değer yalnızca en az olanı gösterir"), ("Görsel okuma metni anlamaya yardımcı olur.", True, "")]
K[1] = {
 'kolay': uret([gr_max, gr_top, dogru_s(S1, DS("Grafik ve tablo okuma"))], 15, tavan=5),
 'zor': uret([gr_fark, gr_max, gr_yorum, dogru_s(S1, YS("Grafik ve tablo okuma"), yanlis=True), oncul_s(S1)], 15, tavan=3),
 'cokzor': uret([gr_yorum, gr_fark, oncul_s(S1, 4), dogru_s(S1, YS("Görsel okuma"), yanlis=True)], 15, tavan=5),
}

# ---------------- K2 Cümle türleri ----------------
YT = [("Robot kolunu kaldırdı.", "Fiil cümlesi"), ("Bilim insanları yeni bir aşı geliştirdi.", "Fiil cümlesi"), ("Teleskopla gökyüzünü izledik.", "Fiil cümlesi"), ("Uzay aracı Mars'a ulaştı.", "Fiil cümlesi"),
      ("Öğrenciler deneyi tamamladı.", "Fiil cümlesi"), ("Mucit yeni bir cihaz tasarladı.", "Fiil cümlesi"),
      ("Bu buluş çok önemliydi.", "İsim cümlesi"), ("Telefonum yepyeni.", "İsim cümlesi"), ("Bilim insanlığın ortak malıdır.", "İsim cümlesi"), ("Laboratuvar çok kalabalıktı.", "İsim cümlesi"),
      ("Bu deney oldukça tehlikeliymiş.", "İsim cümlesi"), ("En sevdiğim ders fen bilimleri.", "İsim cümlesi")]
DV = [("Sonunda beklenen gün geldi.", "Kurallı"), ("Bilim insanları yeni bir gezegen keşfetti.", "Kurallı"), ("Kardeşim robot yapmayı çok seviyor.", "Kurallı"), ("Bu bilgisayar çok hızlı.", "Kurallı"),
      ("Geldi sonunda beklenen gün.", "Devrik"), ("Çok seviyorum bu kitabı.", "Devrik"), ("Bitti nihayet deney.", "Devrik"), ("Ne güzel bir buluştu bu!", "Devrik"), ("Keşfettiler yeni bir gezegen.", "Devrik")]
YP = [("Bilim insanları yeni bir gezegen keşfetti.", "Basit"), ("Annem bize yeni bir tablet aldı.", "Basit"), ("Deney sabah başladı.", "Basit"), ("Bu teknoloji hayatımızı kolaylaştırdı.", "Basit"),
      ("Teleskopla bakan öğrenci heyecanlandı.", "Birleşik"), ("Deney bitince sonuçları yazdık.", "Birleşik"), ("Erken gelirsen deneyi birlikte yaparız.", "Birleşik"), ("Öğretmen “Yarın sınav var.” dedi.", "Birleşik"),
      ("Duydum ki yeni bir robot yapmışsın.", "Birleşik"),
      ("Deney bitti, sonuçlar yazıldı.", "Sıralı"), ("Robot ayağa kalktı, kolunu salladı, konuşmaya başladı.", "Sıralı"), ("Hava karardı; yıldızlar birer birer göründü.", "Sıralı"), ("Bilgisayarı açtım, programı çalıştırdım.", "Sıralı"),
      ("Çok çalıştı ama projeyi bitiremedi.", "Bağlı"), ("Deneyi yaptık ve sonuçları paylaştık.", "Bağlı"), ("Robot çalışmadı çünkü pili bitmişti.", "Bağlı"), ("Erken kalktım fakat otobüsü kaçırdım.", "Bağlı")]
YP_K = ["Basit", "Birleşik", "Sıralı", "Bağlı"]
AN = [("Bu robot konuşabiliyor mu?", "Soru"), ("Ne harika bir buluş!", "Ünlem"), ("Deneyi dikkatle yapın.", "Emir-istek"), ("Bilgisayarı kapatmadım.", "Olumsuz"), ("Teleskopla Ay'ı inceledik.", "Olumlu"),
      ("Bu deney neden başarısız oldu?", "Soru"), ("Eyvah, cihaz bozuldu!", "Ünlem"), ("Lütfen laboratuvarda koşmayın.", "Emir-istek"), ("Robot bugün çalışmadı.", "Olumsuz"), ("Yeni bir uygulama indirdim.", "Olumlu")]
AN_K = ["Olumlu", "Olumsuz", "Soru", "Ünlem", "Emir-istek"]
S2 = [("Yüklemi çekimli fiil olan cümleye fiil cümlesi denir.", True, ""), ("Yüklemi sonda olmayan cümle devrik cümledir.", True, ""), ("Fiilimsi içeren cümle basit cümledir.", False, "birleşik cümledir"),
      ("“ama, ve, fakat” ile bağlanan cümleler bağlı cümledir.", True, ""), ("Virgülle ayrılmış birden çok yüklemli cümle sıralı cümledir.", True, ""), ("“Gelmez olur mu?” anlamca olumsuzdur.", False, "biçimce olumsuz, anlamca olumludur"),
      ("İsim cümlesinin yüklemi isim soylu bir sözcüktür.", True, ""), ("Şartlı yapı birleşik cümle oluşturur.", True, ""), ("Kurallı cümlede yüklem baştadır.", False, "sondadır"), ("Bağlı cümleler noktalı virgülle bağlanır.", False, "bağlaçla bağlanır"),
      ("“Duydum ki gelmişsin.” cümlesi “ki”li birleşik cümledir.", True, ""), ("Basit cümlede birden fazla yüklem bulunur.", False, "tek yüklem bulunur")]
K2_K = L([("“Telefonum yepyeni.” cümlesi yüklemin türüne göre hangisidir?", "İsim cümlesi", ["Fiil cümlesi", "Devrik cümle", "Bağlı cümle"], "Yüklem isim soyludur.")])
K2_C = L([("I. Deneyi bitiren öğrenciler sınıfa döndü.<br>II. Hava karardı, yıldızlar göründü.<br>III. Çok yoruldu ama vazgeçmedi.<br>IV. Bilim insanları yeni bir gezegen buldu.<br>Bu cümleler yapısına göre sırasıyla hangisidir?", "Birleşik – sıralı – bağlı – basit", ["Basit – sıralı – bağlı – birleşik", "Birleşik – bağlı – sıralı – basit", "Sıralı – birleşik – basit – bağlı"], "Bitiren fiilimsi; virgül; ama; tek yüklem."),
          ("“Bu kadar çalışıp da kazanmamak olur mu hiç?” cümlesi için hangisi söylenebilir?", "Biçimce soru, anlamca kazanılacağına inanç bildiren bir cümledir.", ["Biçimce ve anlamca olumsuz bir cümledir.", "Emir cümlesidir.", "Kurallı ve basit bir cümledir."], "Cevap beklemeyen soru; anlamca olumludur.")])
K[2] = {
 'kolay': uret(K2_K + [tur_s(YT, ["“{x}” cümlesi yüklemin türüne göre hangisidir?"], ["Fiil cümlesi", "İsim cümlesi", "Devrik cümle", "Sıralı cümle"], ad='yt'), tur_s(DV, ["“{x}” cümlesi yüklemin yerine göre hangisidir?"], ["Kurallı", "Devrik", "Eksiltili", "Bağlı"], ad='dv'), tur_s(AN, ["“{x}” cümlesi anlamına göre hangisidir?"], AN_K, ad='an'), dogru_s(S2, DS("Cümle türleri"))], 15, tavan=4),
 'zor': uret([tur_s(YP, ["“{x}” cümlesi yapısına göre hangisidir?"], YP_K, ad='yp'), bul_s(YP, ["Aşağıdaki cümlelerden hangisi yapısına göre {k} cümledir?"], {k: k.lower() for k in YP_K}, ad='ypb'), bul_s(DV, ["Aşağıdaki cümlelerden hangisi {k} cümledir?"], {"Kurallı": "kurallı", "Devrik": "devrik"}, ad='dvb'), dogru_s(S2, YS("Cümle türleri"), yanlis=True), oncul_s(S2)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(YP, ["Aşağıdaki cümlelerden hangisi yapısına göre {k} cümle değildir?"], {k: k.lower() for k in YP_K}, degil=True, ad='ypd'), bul_s(YT, ["Aşağıdakilerden hangisi {k} değildir?"], {"Fiil cümlesi": "fiil cümlesi", "İsim cümlesi": "isim cümlesi"}, degil=True, ad='ytd'), oncul_s(S2, 4), dogru_s(S2, YS("Cümle çeşitleri"), yanlis=True)], 15, tavan=4),
}

SU = S1 + S2 + [("Devrik cümlede yüklem cümlenin sonunda değildir.", True, ""), ("Grafikte değerler arasındaki farkın sebebi her zaman yorumlanabilir.", False, "sebep yazmıyorsa çıkarılamaz"),
                ("Emir cümleleri hiçbir zaman ünlem işareti almaz.", False, "vurgulu emirler ünlem alabilir"), ("“Deney bitti, sonuçlar yazıldı.” sıralı cümledir.", True, ""), ("Tablolarda bilgiler satır ve sütunlarla düzenlenir.", True, "")]
U = {
 'kolay': uret([gr_max, gr_top, tur_s(YT, ["Cümle: “{x}”<br>Yüklemin türüne göre hangisidir?"], ["Fiil cümlesi", "İsim cümlesi", "Devrik cümle", "Sıralı cümle"], ad='ytU'), tur_s(YP, ["Cümle: “{x}”<br>Yapısına göre hangisidir?"], YP_K, ad='ypU'), tur_s(AN, ["Cümle: “{x}”<br>Anlamına göre hangisidir?"], AN_K, ad='anU'), dogru_s(SU, DS("Grafik okuma ve cümle türleri"))], 20, tavan=4),
 'zor': uret([gr_fark, gr_yorum, bul_s(YP, ["Hangi cümle yapısına göre {k} cümledir?"], {k: k.lower() for k in YP_K}, ad='ypbU'), bul_s(DV, ["Hangi cümle {k} cümledir?"], {"Kurallı": "kurallı", "Devrik": "devrik"}, ad='dvbU'), oncul_s(SU), dogru_s(SU, YS("Bilim ve teknoloji ünitesi"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([("“Bilim insanları yıllarca çalıştı; sonunda deneyi başarıyla tamamlayan ekip ödülü aldı.” cümlesi için hangisi doğrudur?", "Sıralı bir cümledir ve ikinci cümle birleşik yapıdadır.", ["Basit bir cümledir.", "Bağlı bir cümledir.", "Devrik bir cümledir."], "Noktalı virgülle ayrılmış iki yüklem; tamamlayan fiilimsi.")])
                + [gr_yorum, gr_fark, bul_s(YP, ["Hangi cümle yapısına göre {k} cümle değildir?"], {k: k.lower() for k in YP_K}, degil=True, ad='ypUd'), oncul_s(SU, 4), dogru_s(SU, YS("Grafik ve cümle türleri"), yanlis=True)], 20, tavan=6),
}
