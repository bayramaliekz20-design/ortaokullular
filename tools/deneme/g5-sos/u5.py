# 5. sınıf Sosyal Bilgiler · 5. ünite: Hayatımızdaki Ekonomi
K = {}

# ---------------- K1 Kaynaklar, ihtiyaç-istek, bütçe ----------------
IHT = {"İhtiyaç": ["Beslenme", "Barınma", "Giyinme", "Sağlık", "Eğitim", "Temiz su"], "İstek": ["Yeni bir oyun konsolu", "Marka ayakkabı", "Pahalı bir telefon", "Lunapark bileti", "Yeni bir oyuncak", "Gazlı içecek"]}
KAY = {"Yenilenebilir kaynak": ["Güneş enerjisi", "Rüzgâr", "Su (akarsu)", "Orman", "Jeotermal enerji"], "Yenilenemeyen kaynak": ["Kömür", "Petrol", "Doğal gaz", "Demir madeni", "Bor madeni"]}
def k1_harclik(R):
    h = R.choice([200, 250, 300, 400, 500]); g = R.choice([30, 40, 50, 60, 70]) * R.choice([1, 2])
    kal = h - g * 4
    if kal < 0: raise Atla
    return q(f"Haftalık {h} TL harçlığı olan bir öğrenci her hafta {g} TL tasarruf etmek yerine {g} TL'lik bir şeyi 4 kez alıyor. Harçlığından ne kadar kalır?", f"{kal} TL", sec(R, f"{kal} TL", [f"{kal + g} TL", f"{max(kal - g, 0) + 5} TL", f"{h - g} TL", f"{kal + 2 * g} TL"]), f"{h} − 4 × {g} = {kal} TL.")
def k1_birik(R):
    f = R.choice([600, 750, 900, 1200, 1500]); t = R.choice([50, 75, 100, 150])
    if f % t: raise Atla
    n = f // t
    return q(f"{f} TL'lik bir bisiklet almak isteyen bir öğrenci her hafta {t} TL biriktiriyor. Kaç haftada bisikleti alabilir?", str(n), sec(R, str(n), [str(n + 1), str(n - 1), str(n + 2), str(n * 2)]), f"{f} ÷ {t} = {n} hafta.")
def k1_butce(R):
    gel = R.choice([20000, 25000, 30000, 35000, 40000])
    gid = [R.choice([8000, 9000, 10000, 12000]), R.choice([4000, 5000, 6000]), R.choice([2000, 2500, 3000]), R.choice([1500, 2000, 3000, 4000])]
    tg = sum(gid); fark = gel - tg
    dur = "artı (fazla) verir" if fark > 0 else ("denktir" if fark == 0 else "açık verir")
    d = f"{abs(fark)} TL {dur}" if fark else "denktir"
    yan = [f"{abs(fark)} TL {'açık verir' if fark > 0 else 'artı (fazla) verir'}", f"{abs(fark) + 1000} TL {dur}", f"{tg} TL {dur}", "denktir" if fark else f"1000 TL artı (fazla) verir"]
    return q(f"Aylık geliri {gel} TL olan bir ailenin giderleri: kira {gid[0]} TL, mutfak {gid[1]} TL, faturalar {gid[2]} TL, ulaşım {gid[3]} TL. Bu ailenin bütçesi için hangisi doğrudur?", d, sec(R, d, yan), f"Gider: {gid[0]}+{gid[1]}+{gid[2]}+{gid[3]} = {tg} TL; {gel} − {tg} = {fark} TL → {d}.")
S1 = [("İhtiyaçlar karşılanmadan yaşamımızı sürdüremeyiz.", True, ""), ("İstekler ihtiyaçlardan önce karşılanmalıdır.", False, "önce ihtiyaçlar karşılanmalıdır"),
      ("Kaynaklar sınırlıdır, ihtiyaç ve istekler sınırsızdır.", True, ""), ("Bütçede gelir giderden fazlaysa bütçe açık verir.", False, "artı (fazla) verir"),
      ("Petrol yenilenemeyen bir kaynaktır.", True, ""), ("Tasarruf yalnızca para için yapılır.", False, "su, elektrik, zaman gibi kaynaklarda da yapılır"),
      ("Bütçe hazırlamak harcamaları planlamayı kolaylaştırır.", True, ""), ("Güneş enerjisi yenilenebilir bir kaynaktır.", True, ""), ("Reklamlar bazen istekleri ihtiyaç gibi gösterir.", True, ""),
      ("Gider gelirden fazla olursa borçlanma ihtimali artar.", True, ""), ("Musluğu açık bırakmak tasarruflu bir davranıştır.", False, "su israfıdır")]
K1_K = [
 q("Yaşamımızı sürdürebilmek için karşılanması zorunlu olan hangisidir?", "Barınma", ["Oyun konsolu", "Lunapark bileti", "Marka çanta"], "Barınma yaşamsal bir ihtiyaçtır."),
 q("Bir ailenin belirli bir dönemdeki gelir ve giderlerini gösteren plana ne ad verilir?", "Bütçe", ["Vergi", "Fatura", "Kredi"], "Bütçe gelir-gider planıdır."),
 q("Aşağıdakilerden hangisi tasarruflu bir davranıştır?", "Odadan çıkarken ışığı kapatmak", ["Musluğu açık bırakmak", "Yemeği israf etmek", "Kâğıdın bir yüzünü kullanıp atmak"], "Enerji tasarrufu bütçeye ve doğaya katkıdır."),
]
K1_K += [
 q("Bir ailenin maaş, kira geliri gibi kazançlarının tamamına ne ad verilir?", "Gelir", ["Gider", "Borç", "Fatura"], "Kazanılan paraların tamamı gelirdir."),
 q("Kira, fatura ve mutfak masrafları bütçenin hangi bölümünde yer alır?", "Gider", ["Gelir", "Birikim", "Kâr"], "Yapılan harcamalar giderdir."),
 q("Doğal kaynaklara örnek hangisidir?", "Toprak ve su", ["Bilgisayar ve telefon", "Araba ve bisiklet", "Kitap ve defter"], "Toprak ve su doğadan elde edilir."),
]
K1_Z = [
 q("Gelir ve giderin eşit olduğu bütçeye ne ad verilir?", "Denk bütçe", ["Açık veren bütçe", "Fazla veren bütçe", "Borçlu bütçe"], "Gelir = gider ise bütçe denktir."),
 q("Bir öğrenci harçlığının hepsini ilk gün oyuncağa harcıyor ve hafta boyunca okulda yiyecek alamıyor. Bu öğrencinin hatası nedir?", "İsteğini ihtiyacından önce karşılaması ve bütçe yapmaması", ["Tasarruf yapması", "İhtiyacını önce karşılaması", "Harçlığını biriktirmesi"], "Önce ihtiyaçlar karşılanmalı, harcamalar planlanmalıdır."),
 q("Kaynakların sınırlı olması insanları neye yöneltir?", "Kaynakları verimli kullanmaya ve seçim yapmaya", ["Daha çok israf etmeye", "Hiç üretim yapmamaya", "Kaynakları yok etmeye"], "Sınırlı kaynaklar dikkatli tercih gerektirir."),
]
K1_Z += [q("Bir öğrencinin haftalık harçlığının bir kısmını kumbaraya atması hangi davranışa örnektir?", "Tasarruf", ["İsraf", "Borçlanma", "Gösteriş"], "Gelecek için para ayırmak tasarruftur.")]
K1_C = [
 q("Bir aile bütçe açığı veriyor. Açığı kapatmak için ilk yapması gereken hangisidir?", "Zorunlu olmayan (istek) harcamalarını azaltmak", ["Kira ödemeyi bırakmak", "Daha çok kredi çekmek", "Gıda harcamalarını tamamen kesmek"], "Önce isteklerden kısılır; ihtiyaçlar korunur."),
 q("Bir ihtiyacın kişiden kişiye değişebildiğini gösteren örnek hangisidir?", "Gözlük, görme sorunu olan biri için ihtiyaç, olmayan biri için gereksizdir.", ["Herkesin suya ihtiyaç duyması", "Herkesin barınması gerekmesi", "Herkesin beslenmesi gerekmesi"], "Bazı ihtiyaçlar kişinin durumuna göre değişir."),
 q("Yenilenemeyen kaynakların tükenme riskine karşı en etkili çözüm hangisidir?", "Yenilenebilir enerji kaynaklarının kullanımını artırmak", ["Petrol tüketimini artırmak", "Daha çok kömür çıkarmak", "Enerji kullanımını hiç önemsememek"], "Güneş ve rüzgâr gibi kaynaklar tükenmez."),
]
K[1] = {
 'kolay': uret(K1_K + [grup_s(IHT, ["“{x}” ihtiyaç mı, istek mi?"], "{x} → {g}.", ekstra=["Gelir", "Gider"]), k1_birik, dogru_s(S1, DS("İhtiyaç, istek ve bütçe"))], 15, tavan=3),
 'zor': uret(K1_Z + [k1_harclik, k1_birik, grup_hangi_s(KAY, ["Aşağıdakilerden hangisi {g}tır?"]), dogru_s(S1, YS("Kaynaklar ve bütçe"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_butce, k1_harclik, grup_hangi_s(KAY, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Ekonomik faaliyetler ve meslekler ----------------
IL = {"Tarım": ["Rize (çay)", "Giresun (fındık)", "Konya (buğday)", "Şanlıurfa (pamuk)", "Malatya (kayısı)"], "Hayvancılık": ["Erzurum", "Kars", "Ardahan"],
      "Sanayi": ["Bursa (otomotiv)", "Kocaeli (sanayi tesisleri)", "Gaziantep (tekstil)"], "Turizm": ["Antalya", "Muğla", "Nevşehir (Kapadokya)"],
      "Madencilik": ["Zonguldak (kömür)", "Balıkesir (bor)", "Eskişehir (bor)"], "Balıkçılık": ["Trabzon", "Sinop", "Samsun"], "Ormancılık": ["Bolu", "Kastamonu", "Bartın"]}
def k2_il(R):
    g = R.choice(list(IL)); x = R.choice(IL[g])
    return q(f"{x} denince öne çıkan ekonomik faaliyet hangisidir?", g, sec(R, g, [h for h in IL if h != g]), f"{x} → {g}.")
MESLEK = [("Çiftçi", "Tarım"), ("Çoban", "Hayvancılık"), ("Balıkçı", "Balıkçılık"), ("Madenci", "Madencilik"), ("Rehber", "Turizm"), ("Fabrika işçisi", "Sanayi"), ("Orman muhafaza memuru", "Ormancılık"), ("Esnaf", "Ticaret")]
def k2_meslek(R):
    m, f = R.choice(MESLEK)
    return q(f"{m} mesleği hangi ekonomik faaliyetle ilgilidir?", f, sec(R, f, [y for _, y in MESLEK if y != f]), f"{m} → {f}.")
ETKEN = {"Doğal etken": ["İklim", "Yer şekilleri", "Toprak verimi", "Akarsular", "Yer altı kaynakları", "Deniz kıyısında olmak"], "Beşerî etken": ["Ulaşım imkânları", "Nüfus", "Sermaye", "Teknoloji", "İş gücü", "Pazar (alıcı) yakınlığı"]}
S2 = [("Rize çay tarımıyla tanınır.", True, ""), ("Erzurum ve Kars'ta hayvancılık yaygındır.", True, ""), ("Zonguldak bor madeniyle tanınır.", False, "kömürüyle tanınır"),
      ("İklim ekonomik faaliyetleri etkileyen doğal bir etkendir.", True, ""), ("Ulaşım imkânları doğal etkendir.", False, "beşerî etkendir"), ("Antalya turizmde öne çıkan bir ildir.", True, ""),
      ("Bursa otomotiv sanayisiyle tanınır.", True, ""), ("Her meslek topluma katkı sağlar.", True, ""), ("Karadeniz kıyılarında balıkçılık yapılmaz.", False, "hamsi avcılığı yaygındır"),
      ("Bolu ve Kastamonu orman ürünleriyle tanınır.", True, ""), ("Giresun pamuk üretimiyle tanınır.", False, "fındık üretimiyle tanınır")]
K2_K = [
 q("Aşağıdakilerden hangisi bir ekonomik faaliyettir?", "Tarım", ["Uyku", "Oyun", "Dinlenme"], "Tarım üretime dayalı bir ekonomik faaliyettir."),
 q("Fındık üretimiyle tanınan ilimiz hangisidir?", "Giresun", ["Konya", "Erzurum", "Antalya"], "Giresun fındığıyla ünlüdür."),
 q("Turistlere yöreyi tanıtan meslek hangisidir?", "Rehberlik", ["Madencilik", "Çobanlık", "Balıkçılık"], "Rehberler turizm sektöründe çalışır."),
]
K2_Z = [
 q("Konya'nın buğday üretiminde öne çıkmasının en önemli nedeni hangisidir?", "Geniş ve düz ovalara sahip olması", ["Çok yağış alması", "Deniz kıyısında olması", "Dağlık olması"], "Düz ve geniş araziler tahıl tarımına uygundur."),
 q("Zonguldak'ta madenciliğin gelişmesini sağlayan etken hangisidir?", "Yer altında kömür yataklarının bulunması", ["İkliminin sıcak olması", "Turist sayısının fazla olması", "Ovalarının geniş olması"], "Madencilik yer altı kaynağına bağlıdır."),
 q("Rize'de çay tarımının yapılmasını sağlayan doğal etken hangisidir?", "Her mevsim bol yağış alan iklimi", ["Kurak iklimi", "Geniş ovaları", "Kar yağışının fazla olması"], "Çay bol yağış ister."),
]
K2_C = [
 q("Bir ilde verimli ovalar varken ulaşım yolları yetersiz olduğu için ürünler büyük şehirlere ulaştırılamıyor. Bu durum ekonomik faaliyetlerle ilgili hangi yargıyı destekler?", "Doğal etkenler kadar beşerî etkenler de ekonomik faaliyetleri etkiler.", ["Yalnızca doğal etkenler önemlidir.", "Ulaşımın ekonomiye etkisi yoktur.", "Verimli ova tarımı engeller."], "Ulaşım beşerî etkendir; ürünlerin pazara ulaşması için gereklidir."),
 q("Nevşehir'in turizmde öne çıkmasında doğal ve beşerî etkenler birlikte rol oynar. Hangi seçenekte ikisi doğru eşleşmiştir?", "Peri bacaları (doğal) – Kayaya oyulmuş kiliseler ve yeraltı şehirleri (beşerî)", ["Deniz (doğal) – Peri bacaları (beşerî)", "Kömür madeni (doğal) – Fabrikalar (beşerî)", "Çay bahçeleri (doğal) – Limanlar (beşerî)"], "Peri bacaları doğanın; kiliseler ve yeraltı şehirleri insanların eseridir."),
 q("Bir köyde gençler iş bulamadığı için büyük şehirlere göç ediyor. Köyde yeni iş alanı açmak için en uygun öneri hangisidir?", "Köyün ürünlerini işleyecek küçük bir tesis veya kooperatif kurmak", ["Tarım alanlarını kullanmamak", "Köydeki okulu kapatmak", "Köy yolunu kapatmak"], "Ürünlerin yerinde işlenmesi istihdam ve gelir sağlar."),
]
K[2] = {
 'kolay': uret(K2_K + [k2_il, k2_meslek, dogru_s(S2, DS("Ekonomik faaliyetler"))], 15, tavan=3),
 'zor': uret(K2_Z + [k2_il, k2_meslek, grup_hangi_s(ETKEN, ["Aşağıdakilerden hangisi ekonomik faaliyetleri etkileyen bir {g}dir?"]), dogru_s(S2, YS("Ekonomik faaliyetler"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_il, grup_hangi_s(ETKEN, ["Aşağıdakilerden hangisi {g} değildir?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2 + [("Tasarruf gelecekteki ihtiyaçlar için güvence sağlar.", True, ""), ("Kooperatifler üreticilerin birlikte çalışmasını sağlar.", True, ""),
                ("Bir ülkenin ekonomisi yalnızca tarıma dayanmalıdır.", False, "farklı faaliyetler birlikte gelişmelidir"), ("Gelir artmadan gider artarsa bütçe zorlanır.", True, ""),
                ("Bor Türkiye'de bol bulunan bir madendir.", True, ""), ("Turizm yalnızca deniz kıyısında yapılabilir.", False, "Kapadokya gibi iç bölgelerde de yapılır")]
U = {
 'kolay': uret([
   q("Aşağıdakilerden hangisi bir istektir?", "Yeni çıkan bir oyun", ["Ekmek", "Su", "Kışlık mont"], "Yaşamak için zorunlu olmayan şeyler istektir."),
   q("Bir ailenin gelirinden ayırdığı paraya ne denir?", "Birikim", ["Borç", "Vergi", "Kira"], "Biriktirilen para birikimdir."),
   q("Çay tarımı hangi bölgemizde yapılır?", "Karadeniz", ["İç Anadolu", "Güneydoğu Anadolu", "Ege"], "Çay Doğu Karadeniz'de yetişir."),
   q("Hangisi yenilenebilir enerji kaynağıdır?", "Rüzgâr", ["Kömür", "Petrol", "Doğal gaz"], "Rüzgâr tükenmez."),
   q("Antalya ekonomisinde öne çıkan faaliyet hangisidir?", "Turizm", ["Madencilik", "Hayvancılık", "Ormancılık"], "Antalya önemli bir turizm merkezidir."),
   q("Bütçede gelir giderden azsa bütçe ne verir?", "Açık", ["Fazla", "Denk", "Artı"], "Gelir < gider → açık."),
   q("Madenci hangi ekonomik faaliyette çalışır?", "Madencilik", ["Tarım", "Turizm", "Balıkçılık"], "Madenci yer altı kaynaklarını çıkarır."),
   q("Hangisi suyu tasarruflu kullanmaya örnektir?", "Diş fırçalarken musluğu kapatmak", ["Bahçeyi gün ortasında sulamak", "Arabayı hortumla yıkamak", "Damlayan musluğu tamir ettirmemek"], "Gereksiz akan su israftır."),
   q("Hamsi avcılığı en çok hangi denizimizde yapılır?", "Karadeniz", ["Ege Denizi", "Akdeniz", "Van Gölü"], "Hamsi Karadeniz'in simgesidir."),
   q("Kaynaklar ile ihtiyaçlar arasındaki ilişki hangisidir?", "Kaynaklar sınırlı, ihtiyaçlar sınırsızdır.", ["Kaynaklar sınırsızdır.", "İhtiyaçlar sınırlıdır.", "İkisi de sınırsızdır."], "Bu yüzden kaynaklar dikkatli kullanılmalıdır."),
   q("Bursa hangi sanayi koluyla tanınır?", "Otomotiv", ["Çay", "Bor", "Fındık"], "Bursa'da otomobil fabrikaları vardır."),
   q("Bir öğrencinin harçlığını planlı harcaması neye örnektir?", "Bütçe yapmaya", ["İsrafa", "Borçlanmaya", "Kayıtsızlığa"], "Planlı harcama bütçe yönetimidir."),
   q("Hangisi hayvancılıktan elde edilen bir üründür?", "Süt", ["Fındık", "Kömür", "Pamuk"], "Süt hayvancılık ürünüdür."),
   q("Kömür hangi tür kaynaktır?", "Yenilenemeyen", ["Yenilenebilir", "Beşerî", "Sınırsız"], "Kömür kullanıldıkça tükenir."),
   q("Konya Ovası'nda en çok hangi ürün yetiştirilir?", "Buğday", ["Çay", "Fındık", "Muz"], "Konya tahıl ambarımızdır."),
   q("Esnaf hangi ekonomik faaliyetle uğraşır?", "Ticaret", ["Madencilik", "Ormancılık", "Hayvancılık"], "Esnaf alım satım yapar."),
   k2_meslek, dogru_s(SU, DS("Hayatımızdaki ekonomi")),
  ], 20, tavan=3),
 'zor': uret([
   q("Bir ürünün fiyatı reklamlarla daha çekici gösteriliyor. Bilinçli bir tüketici ne yapmalıdır?", "İhtiyacı olup olmadığını düşünüp fiyat ve kaliteyi karşılaştırmalıdır.", ["Hemen almalıdır.", "Arkadaşı aldıysa almalıdır.", "Reklamdaki her şeye inanmalıdır."], "Bilinçli tüketici ihtiyacına ve bütçesine göre karar verir."),
   q("Erzurum ve Kars'ta hayvancılığın gelişmesinin en önemli nedeni hangisidir?", "Geniş çayır ve meraların bulunması", ["Deniz kıyısında olmaları", "Çay yetiştirmeye uygun olmaları", "Kömür yataklarının olması"], "Yaz yağışları ile çayırlar hayvancılığa uygundur."),
   q("Bir ülkede yenilenemeyen kaynakların azalması hangi sonuca yol açabilir?", "Enerji maliyetlerinin artması ve dışa bağımlılık", ["Enerjinin bedava olması", "Yeni kömür yataklarının kendiliğinden oluşması", "Hiçbir etki olmaması"], "Azalan kaynaklar pahalılaşır; dışarıdan alım artar."),
   q("Kocaeli'de sanayinin gelişmesinde etkili olan beşerî etken hangisidir?", "Ulaşım imkânlarının ve iş gücünün fazla olması", ["Çok yağış alması", "Dağlık olması", "Geniş ormanlarının olması"], "Liman, kara yolu ve demir yolu sanayiyi çeker."),
   q("Bir öğrencinin “Telefonum çalışıyor ama yeni model çıktı, mutlaka almalıyım.” demesi neyi gösterir?", "İsteği ihtiyaç gibi görmesini", ["İhtiyacını karşılamasını", "Tasarruf yapmasını", "Bütçesini planlamasını"], "Çalışan telefonu yenilemek istektir."),
   q("Tarım, hayvancılık, balıkçılık ve ormancılığın ortak özelliği hangisidir?", "Doğal kaynaklara doğrudan bağlı olmaları", ["Fabrikada yapılmaları", "Yalnızca şehirlerde yapılmaları", "Doğadan bağımsız olmaları"], "Bu faaliyetler doğal koşullara bağlıdır."),
   q("Balıkesir ve Eskişehir'in ortak ekonomik özelliği hangisidir?", "Bor madeni yataklarına sahip olmaları", ["Çay üretmeleri", "Hamsi avlamaları", "Fındık üretmeleri"], "Türkiye bor rezervlerinde dünyada ilk sıradadır."),
   q("Bir ailenin aylık geliri 30 000 TL, gideri 33 000 TL'dir. Bütçenin durumu nedir?", "3 000 TL açık verir.", ["3 000 TL fazla verir.", "Denktir.", "33 000 TL açık verir."], "30 000 − 33 000 = −3 000 TL → açık."),
   q("Gaziantep'te ticaret ve sanayinin gelişmesinde hangi etken önemlidir?", "Tarihî ticaret yolları üzerinde bulunması", ["Kar yağışının çok olması", "Ormanlarının geniş olması", "Hamsi avcılığı"], "Gaziantep tarih boyunca ticaret merkezi olmuştur."),
   q("Bir meslek seçerken öğrencinin dikkat etmesi gereken en önemli şey hangisidir?", "İlgi ve yeteneklerine uygun olması", ["Arkadaşlarının ne seçtiği", "Yalnızca adının hoş olması", "Hiç çalışmadan kazanç sağlaması"], "İlgi ve yetenek meslek başarısını artırır."),
   k1_birik, k2_il, dogru_s(SU, YS("Hayatımızdaki ekonomi"), yanlis=True),
  ], 20, tavan=3),
 'cokzor': uret([
   q("Bir köyde yaşayan çiftçiler ürünlerini tek tek satınca düşük fiyat alıyor; kooperatif kurup birlikte satınca daha çok kazanıyor. Bu durum hangi ekonomik ilkeyi açıklar?", "Birlikte üretim ve satışın pazarlık gücünü artırdığını", ["Bireysel satışın her zaman daha kârlı olduğunu", "Kooperatiflerin zarar ettirdiğini", "Ürün fiyatlarının hiç değişmediğini"], "Kooperatifler dayanışmayla ekonomik güç sağlar."),
   q("Bir ülkenin ekonomisi yalnızca turizme dayanıyor. Salgın hastalık döneminde turist gelmediğinde ne olur?", "Gelirler büyük ölçüde azalır; ekonomik faaliyetlerin çeşitlendirilmesi gerekir.", ["Ekonomi daha da büyür.", "Hiçbir şey değişmez.", "Turizm geliri artar."], "Tek faaliyete bağlı ekonomiler risklere açıktır."),
   q("Bir öğrenci 1 200 TL'lik ayakkabı için haftada 100 TL, ardından harçlığı artınca haftada 150 TL biriktiriyor. İlk 6 hafta 100 TL biriktirirse kalan parayı kaç haftada tamamlar?", "4", ["6", "3", "5"], "6 × 100 = 600; kalan 600 ÷ 150 = 4 hafta."),
   q("Bir şehirde verimli tarım arazilerine fabrika kurulması planlanıyor. Ekonomi ve çevre açısından en dengeli karar hangisidir?", "Fabrikayı verimsiz bir araziye kurup tarım alanını korumak", ["Tüm tarım alanlarını fabrikaya çevirmek", "Fabrika kurmaktan tamamen vazgeçip işsizliği artırmak", "Tarım alanını terk etmek"], "Hem sanayi hem tarım korunmalıdır."),
   q("Güneş enerjisi santrallerinin en çok Güneydoğu Anadolu ve Akdeniz'de kurulmasının nedeni hangisidir?", "Güneşlenme süresinin uzun olması", ["Kar yağışının fazla olması", "Ormanların çok olması", "Nüfusun az olması"], "Güneşli gün sayısı fazla olan yerler güneş enerjisine uygundur."),
   q("Bir aile her ay gelirinin bir kısmını kenara koyuyor. Beklenmedik bir hastalık masrafı çıktığında bu birikimin faydası nedir?", "Borçlanmadan masrafı karşılamayı sağlar.", ["Hiçbir faydası olmaz.", "Bütçe açığını artırır.", "Masrafı ikiye katlar."], "Birikim beklenmedik durumlar için güvencedir."),
   q("Doğal ve beşerî etkenler birlikte düşünüldüğünde, bir ilde turizmin gelişmesi için hangisi gereklidir?", "Doğal ve tarihî güzelliklerin yanında ulaşım, konaklama ve tanıtım imkânları", ["Yalnızca deniz kıyısında olmak", "Yalnızca fabrika kurmak", "Ulaşımı kısıtlamak"], "Doğal çekicilik + beşerî imkânlar turizmi geliştirir."),
   q("Bir öğrenci “Sadece maaşı yüksek meslekler topluma faydalıdır.” diyor. Bu düşünceye en uygun cevap hangisidir?", "Çiftçiden temizlik görevlisine her meslek toplumsal yaşamın sürmesi için gereklidir.", ["Doğrudur; diğer mesleklere gerek yoktur.", "Doğrudur; meslekler yalnızca para içindir.", "Hiçbir meslek gerekli değildir."], "Meslekler birbirini tamamlar; hepsi değerlidir."),
   q("Bir aile elektrik faturasını düşürmek için hangi iki davranışı birlikte uygulamalıdır?", "Tasarruflu ampul kullanmak ve kullanılmayan cihazları prizden çekmek", ["Tüm ışıkları açık bırakmak ve klimayı sürekli çalıştırmak", "Eski cihazları çoğaltmak ve buzdolabı kapağını açık bırakmak", "Güneşli günde perdeleri kapatıp lamba yakmak"], "Küçük önlemler bütçeye ve doğaya katkı sağlar."),
   q("Bir ülkenin aynı anda hem tarım hem sanayi hem de turizmde gelişmesi neden önemlidir?", "Ekonominin tek bir alana bağımlı olmaması ve risklere karşı güçlü olması", ["Kaynakların daha hızlı tükenmesi", "İşsizliğin artması", "Bütçenin açık vermesi"], "Çeşitlilik ekonomiyi güçlendirir."),
   k1_butce, oncul_s(SU), oncul_s(SU, 4),
  ], 20, tavan=3),
}
