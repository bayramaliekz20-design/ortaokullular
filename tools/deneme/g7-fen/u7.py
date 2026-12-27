# 7. sınıf Fen Bilimleri · 7. ünite: Sürdürülebilir Yaşam ve Enerji
# K1 Besin zinciri ve enerji akışı · K2 Kaynakların tasarruflu kullanımı
K = {}

# ---------------- K1 Besin zinciri ----------------
ZN = [["Ot", "Çekirge", "Kurbağa", "Yılan", "Kartal"], ["Yosun", "Küçük balık", "Büyük balık", "Fok"], ["Buğday", "Fare", "Yılan", "Şahin"], ["Ot", "Tavşan", "Tilki"],
      ["Marul", "Salyangoz", "Kirpi", "Tilki"], ["Fitoplankton", "Zooplankton", "Küçük balık", "Penguen"], ["Meşe palamudu", "Sincap", "Baykuş"], ["Çiçek nektarı", "Kelebek", "Serçe", "Atmaca"]]
BS = ["üretici", "birincil tüketici (otçul)", "ikincil tüketici", "üçüncül tüketici", "dördüncül tüketici"]
def zin_s(R):
    z = R.choice(ZN); i = R.randint(0, len(z) - 1)
    if ('zn', z[i], tuple(z)) in KUL: raise Atla
    KUL.add(('zn', z[i], tuple(z))); d = BS[i].capitalize()
    return q(f"“{' → '.join(z)}” besin zincirinde {z[i].lower()} hangi basamakta yer alır?", d, sec(R, d, [b.capitalize() for b in BS[:len(z)] if b != BS[i]] + ["Ayrıştırıcı"]), f"Zincir üreticiyle başlar: {', '.join(f'{x} → {BS[j]}' for j, x in enumerate(z))}.")
def enerji_s(R):
    z = R.choice(ZN); E = R.choice([10000, 20000, 50000, 100000]); i = R.randint(1, len(z) - 1)
    if ('en', tuple(z), i, E) in KUL: raise Atla
    KUL.add(('en', tuple(z), i, E)); v = E // (10 ** i)
    return q(f"“{' → '.join(z)}” zincirinde üreticideki enerji {sayi(E)} kJ'dir. Her basamağa bir önceki basamaktaki enerjinin yaklaşık %10'u aktarıldığına göre {z[i].lower()} basamağına ulaşan enerji yaklaşık kaç kJ'dir?",
             f"{sayi(v)} kJ", sec(R, f"{sayi(v)} kJ", [f"{sayi(E // 10 ** (i + 1))} kJ" if E // 10 ** (i + 1) else f"{sayi(v * 10)} kJ", f"{sayi(v * 10)} kJ" if i > 1 else f"{sayi(E)} kJ", f"{sayi(E - v)} kJ", f"{sayi(v * 2)} kJ"]), f"Her basamakta enerji yaklaşık 10'da 1'ine iner: {sayi(E)} → … → {sayi(v)} kJ.")
CG = {"üretici": ["Ot", "Buğday", "Yosun", "Ağaç", "Fitoplankton", "Mısır"], "otçul (birincil tüketici)": ["Tavşan", "Koyun", "İnek", "Çekirge", "Zebra", "Geyik"],
      "etçil": ["Kurt", "Aslan", "Kartal", "Köpek balığı", "Yılan", "Baykuş"], "hepçil": ["İnsan", "Ayı", "Tavuk", "Domuz", "Karga"], "ayrıştırıcı": ["Bakteri", "Küf mantarı", "Şapkalı mantar (çürükçül)", "Bazı solucanlar"]}
F1 = [("Besin zinciri", "Canlılar arasındaki beslenme ilişkisini doğrusal olarak gösteren sıralama"), ("Besin ağı", "Birbirine bağlı birçok besin zincirinin oluşturduğu yapı"),
      ("Üretici", "Fotosentezle kendi besinini üreten canlı"), ("Tüketici", "Besinini başka canlılardan hazır olarak alan canlı"), ("Ayrıştırıcı", "Ölü canlıları parçalayarak maddeleri doğaya geri kazandıran canlı"),
      ("Enerji piramidi", "Besin zincirinde basamaklar arttıkça enerjinin azaldığını gösteren model"), ("Fotosentez", "Bitkilerin ışık enerjisiyle su ve karbondioksitten besin ve oksijen üretmesi")]
S1 = [("Besin zincirleri her zaman üreticiyle başlar.", True, ""), ("Besin zincirindeki enerjinin kaynağı Güneş'tir.", True, ""), ("Üst basamaklara doğru aktarılan enerji artar.", False, "azalır"),
      ("Bakteri ve mantarlar ayrıştırıcıdır.", True, ""), ("Besin zincirleri birleşerek besin ağını oluşturur.", True, ""), ("Ayrıştırıcılar yalnızca canlı bitkilerle beslenir.", False, "ölü canlıları ayrıştırır"),
      ("Bir besin zincirinden bir canlının yok olması diğer canlıları etkileyebilir.", True, ""), ("Etçil canlılar üreticidir.", False, "tüketicidir"), ("Enerjinin bir kısmı her basamakta ısı olarak kaybolur.", True, ""),
      ("Besin zincirinin en üst basamağındaki canlıların sayısı genellikle en fazladır.", False, "genellikle en azdır")]
K1_K = L([("Kendi besinini fotosentezle üreten canlılara ne ad verilir?", "Üretici", ["Tüketici", "Ayrıştırıcı", "Etçil"], "Bitkiler ve algler üreticidir.")])
K1_C = L([("Bir bölgede yılanlar avlanarak yok edilirse “Buğday → Fare → Yılan → Şahin” zincirinde ilk olarak ne beklenir?", "Fare sayısı artar, buğday azalır.", ["Fare sayısı azalır.", "Şahin sayısı artar.", "Buğday sayısı artar."], "Avcısı azalan farenin sayısı artar ve buğdayı daha çok tüketir."),
          ("Besin zincirinin basamak sayısının genellikle 4–5'i geçmemesinin nedeni nedir?", "Her basamakta enerjinin büyük kısmı kaybolduğundan üst basamaklara yeterli enerji kalmaz.", ["Canlıların yeterince büyük olmaması", "Güneş ışığının yetersiz olması", "Ayrıştırıcıların olmaması"], "Yaklaşık %10'luk aktarım üst basamakları sınırlar.")])
K[1] = {
 'kolay': uret(K1_K + [zin_s, gs(CG, "{x} hangi gruptadır?", ekstra=[]), tn(F1, "“{t}” hangi kavramın tanımıdır?", 'f1', bol=(0, 5)), dogru_s(S1, DS("Besin zinciri"))], 15, tavan=4),
 'zor': uret([zin_s, enerji_s, gh(CG, "Aşağıdakilerden hangisi “{g}” grubundadır?"), kv(F1, "“{k}” için doğru açıklama hangisidir?", 'f1k'), dogru_s(S1, YS("Besin zinciri"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [enerji_s, oncul_s(S1), oncul_s(S1, 4), gh(CG, "Aşağıdakilerden hangisi “{g}” grubunda değildir?", degil=True, ad='cgd'), tn(F1, "“{t}” Bu açıklama hangi kavrama aittir?", 'f1c', bol=(5, None)), zin_s], 15, tavan=3),
}

# ---------------- K2 Kaynaklar ----------------
EK = {"yenilenebilir enerji kaynağı": ["Güneş enerjisi", "Rüzgâr enerjisi", "Hidroelektrik (su) enerjisi", "Jeotermal enerji", "Biyokütle enerjisi", "Dalga enerjisi"],
      "yenilenemez enerji kaynağı": ["Kömür", "Petrol", "Doğal gaz", "Nükleer yakıt (uranyum)", "Linyit"]}
TS = {"tasarruf sağlayan davranış": ["Diş fırçalarken musluğu kapatmak", "Boş odada ışığı kapatmak", "LED ampul kullanmak", "Çamaşır makinesini tam doluyken çalıştırmak", "Kısa mesafeye yürüyerek gitmek", "Duş süresini kısaltmak", "Enerji verimliliği A sınıfı cihaz seçmek", "Atıkları geri dönüşüme ayırmak"],
      "israfa yol açan davranış": ["Musluğu açık bırakmak", "Bekleme konumunda cihazları uzun süre açık bırakmak", "Pencere açıkken kaloriferi yüksekte tutmak", "Buzdolabının kapağını uzun süre açık tutmak", "Kısa mesafeye özel araçla gitmek", "Damlatan musluğu tamir ettirmemek"]}
def su_s(R):
    d, l, g = R.randint(2, 10), R.choice([2, 3, 4, 5, 6]), R.choice([7, 30, 365])
    if ('su', d, l, g) in KUL: raise Atla
    KUL.add(('su', d, l, g)); v = d * l * g; gad = {7: "bir haftada", 30: "bir ayda (30 gün)", 365: "bir yılda (365 gün)"}[g]
    return q(f"Diş fırçalarken musluğu her gün {d} dakika boşuna açık bırakan biri, musluk dakikada {l} L su akıttığına göre {gad} kaç litre su israf eder?", f"{sayi(v)} L", sec(R, f"{sayi(v)} L", [f"{sayi(d * l)} L", f"{sayi(v // 2)} L", f"{sayi(v + d * l)} L", f"{sayi(d * g)} L"]), f"Günde {d}·{l} = {d * l} L; {gad} {d * l} × {g} = {sayi(v)} L.")
def amp_s(R):
    w1, w2 = R.choice([(60, 8), (100, 12), (75, 10), (40, 6)]); h = R.choice([4, 5, 6, 8]); g = 30
    if ('amp', w1, h) in KUL: raise Atla
    KUL.add(('amp', w1, h)); v = (w1 - w2) * h * g / 1000
    vs = od(v, 2)
    return q(f"{w1} W'lık akkor ampul yerine aynı ışığı veren {w2} W'lık LED ampul kullanılıyor. Ampul günde {h} saat yandığına göre 30 günde kaç kWh enerji tasarruf edilir?", f"{vs} kWh", sec(R, f"{vs} kWh", [f"{od(w1 * h * g / 1000, 2)} kWh", f"{od(w2 * h * g / 1000, 2)} kWh", f"{od((w1 - w2) * h / 1000, 2)} kWh", f"{od(v * 2, 2)} kWh"]), f"Fark {w1 - w2} W; {w1 - w2} × {h} × 30 = {sayi((w1 - w2) * h * g)} Wh = {vs} kWh.")
F2 = [("Sürdürülebilirlik", "Bugünün ihtiyaçlarını gelecek nesillerin ihtiyaçlarını tehlikeye atmadan karşılama"), ("Karbon ayak izi", "Bir kişinin ya da kurumun etkinlikleriyle atmosfere saldığı sera gazı miktarı"),
      ("Su ayak izi", "Bir ürünün üretiminde ya da bir kişinin yaşamında kullanılan toplam su miktarı"), ("Geri dönüşüm", "Atık malzemelerin işlenerek yeniden hammadde olarak kullanılması"),
      ("Enerji verimliliği", "Aynı işi daha az enerji harcayarak yapabilme"), ("Yenilenebilir kaynak", "Doğada kısa sürede kendini yenileyebilen kaynak"), ("Fosil yakıt", "Milyonlarca yılda canlı kalıntılarından oluşan kömür, petrol ve doğal gaz")]
S2 = [("Fosil yakıtlar kısa sürede yeniden oluşur.", False, "milyonlarca yılda oluşur"), ("Enerji verimliliği yüksek cihazlar daha az elektrik harcar.", True, ""), ("Güneş enerjisi yenilenebilir bir kaynaktır.", True, ""),
      ("Fosil yakıtların yanması hava kirliliğine yol açar.", True, ""), ("Geri dönüşüm doğal kaynakların korunmasına yardımcı olur.", True, ""), ("Bekleme konumundaki cihazlar hiç enerji harcamaz.", False, "az da olsa enerji harcar"),
      ("Toplu taşıma kullanmak karbon ayak izini azaltır.", True, ""), ("Damlatan bir musluk yılda önemli miktarda su israfına yol açabilir.", True, ""), ("Doğal gaz yenilenebilir bir enerji kaynağıdır.", False, "yenilenemez"),
      ("Kâğıdın geri dönüşümü ağaç kesimini azaltır.", True, "")]
K2_K = L([("Kömür, petrol ve doğal gaz hangi enerji kaynakları grubundadır?", "Yenilenemez (fosil) kaynaklar", ["Yenilenebilir kaynaklar", "Ayrıştırıcılar", "Üreticiler"], "Fosil yakıtlar tükenebilir.")])
K2_C = L([("Bir ailenin elektrik faturasını ve karbon ayak izini birlikte azaltmak için en etkili öneri hangisidir?", "Verimli cihazlar kullanmak, gereksiz aydınlatmayı kapatmak ve çatıya güneş paneli kurmak", ["Tüm cihazları bekleme konumunda bırakmak", "Pencereleri açıp kaloriferi yükseltmek", "Akkor ampullere geçmek"], "Hem tüketimi azaltmak hem de yenilenebilir kaynağa yönelmek gerekir."),
          ("Rüzgâr ve Güneş enerjisinin yaygınlaşması neden sürdürülebilir yaşam için önemlidir?", "Tükenmez ve sera gazı salımı çok az olan kaynaklar oldukları için", ["Hiç maliyetleri olmadığı için", "Her yerde ve her an aynı miktarda üretildikleri için", "Fosil yakıtlardan daha ağır oldukları için"], "Yenilenebilir kaynaklar iklim değişikliğiyle mücadeleye katkı sağlar.")])
K[2] = {
 'kolay': uret(K2_K + [gs(EK, "{x} hangi gruptadır?", ekstra=["ayrıştırıcı", "besin kaynağı"]), gs(TS, "“{x}” nasıl bir davranıştır?", 'ts', ekstra=["enerji üretim yöntemi", "geri dönüşüm tesisi"]), tn(F2, "“{t}” hangi kavramın tanımıdır?", 'f2', bol=(0, 4)), dogru_s(S2, DS("Kaynakların kullanımı"))], 15, tavan=4),
 'zor': uret([su_s, gh(EK, "Aşağıdakilerden hangisi bir {g} örneğidir?"), gh(TS, "Aşağıdakilerden hangisi “{g}” örneğidir?", ad='tsg'), kv(F2, "“{k}” için doğru açıklama hangisidir?", 'f2k'), dogru_s(S2, YS("Kaynakların kullanımı"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [amp_s, su_s, oncul_s(S2), oncul_s(S2, 4), gh(TS, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='tsd'), tn(F2, "“{t}” Bu açıklama hangi kavrama aittir?", 'f2c', bol=(4, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([zin_s, gs(CG, "{x} hangi gruptadır?", 'cgU'), gs(EK, "{x} hangi gruptadır?", 'ekU', ekstra=["ayrıştırıcı", "besin kaynağı"]), tn(F1 + F2, "“{t}” neyin tanımıdır?", 'fU'), dogru_s(SU, DS("Sürdürülebilir yaşam")), gs(TS, "“{x}” nasıl bir davranıştır?", 'tsU', ekstra=["enerji üretim yöntemi", "geri dönüşüm tesisi"])], 20, tavan=4),
 'zor': uret([zin_s, enerji_s, su_s, gh(CG, "Hangisi “{g}” grubundadır?", ad='cgUg'), kv(F1 + F2, "“{k}” nedir?", 'fkU'), gh(EK, "Hangisi {g} örneğidir?", ad='ekUg'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([enerji_s, amp_s, su_s, oncul_s(SU, 4, "Sürdürülebilir yaşamla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Sürdürülebilir yaşam"), yanlis=True), gh(CG, "Hangisi “{g}” grubunda yer almaz?", degil=True, ad='cgUd'), gh(TS, "Hangisi “{g}” sayılmaz?", degil=True, ad='tsUd')], 20, tavan=4),
}
