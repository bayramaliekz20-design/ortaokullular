# 7. sınıf Fen Bilimleri · 5. ünite: Maddenin Doğasına Yolculuk
# K1 Atom ve atom modelleri · K2 Element, bileşik, molekül, periyodik tablo · K3 Karışımlar, çözünme, ayırma
K = {}

# ---------------- K1 Atom ----------------
PT = [("proton", "pozitif (+)", "çekirdekte"), ("nötron", "yüksüz", "çekirdekte"), ("elektron", "negatif (−)", "katmanlarda (çekirdeğin çevresinde)")]
def tanecik_s(R):
    ad, yuk, yer = R.choice(PT); tip = R.choice(['yük', 'yer'])
    if ('tc', ad, tip) in KUL: raise Atla
    KUL.add(('tc', ad, tip))
    if tip == 'yük':
        return q(f"Atomdaki {ad} taneciğinin yükü nedir?", yuk.capitalize(), sec(R, yuk.capitalize(), ["Pozitif (+)", "Yüksüz", "Negatif (−)", "Hem pozitif hem negatif"]), f"Proton +, nötron yüksüz, elektron − yüklüdür.")
    return q(f"Atomdaki {ad} taneciği nerede bulunur?", yer.capitalize(), sec(R, yer.capitalize(), ["Çekirdekte", "Katmanlarda (çekirdeğin çevresinde)", "Atomun dışında", "Yalnızca çekirdeğin yüzeyinde"]), "Proton ve nötron çekirdekte, elektronlar katmanlardadır.")
EL = [("H", 1, 0), ("He", 2, 2), ("Li", 3, 4), ("C", 6, 6), ("N", 7, 7), ("O", 8, 8), ("F", 9, 10), ("Ne", 10, 10), ("Na", 11, 12), ("Mg", 12, 12), ("Al", 13, 14), ("Si", 14, 14), ("P", 15, 16), ("S", 16, 16), ("Cl", 17, 18), ("Ar", 18, 22), ("K", 19, 20), ("Ca", 20, 20)]
def sayi_s(R):
    sm, p, n = R.choice(EL); tip = R.choice(['e', 'kütle', 'n'])
    if ('ss', sm, tip) in KUL: raise Atla
    KUL.add(('ss', sm, tip))
    if tip == 'e': return q(f"Proton sayısı {p} olan nötr bir atomun elektron sayısı kaçtır?", str(p), sec(R, str(p), [str(p + n), str(n) if n != p else str(p + 1), str(p - 1), str(2 * p)]), "Nötr atomda elektron sayısı proton sayısına eşittir.")
    if tip == 'kütle': return q(f"Proton sayısı {p}, nötron sayısı {n} olan bir atomun kütle numarası kaçtır?", str(p + n), sec(R, str(p + n), [str(p), str(n) if n != p else str(p + 1), str(abs(p - n)) if p != n else str(2 * p + 1), str(p + n + 1)]), "Kütle numarası = proton sayısı + nötron sayısı.")
    return q(f"Kütle numarası {p + n}, proton sayısı {p} olan bir atomun nötron sayısı kaçtır?", str(n), sec(R, str(n), [str(p + n), str(p) if p != n else str(n + 1), str(n + 1), str(2 * n + 2)]), f"Nötron = kütle numarası − proton = {p + n} − {p} = {n}.")
MO = [("Democritus", "Maddenin bölünemeyen küçük taneciklerden (atomos) oluştuğunu ilk ileri süren düşünür"), ("Dalton", "Atomu içi dolu, bölünemeyen bir küre olarak tanımlayan bilim insanı"),
      ("Thomson", "Elektronu keşfeden ve “üzümlü kek” modelini öneren bilim insanı"), ("Rutherford", "Altın levha deneyiyle atom çekirdeğini keşfeden bilim insanı"),
      ("Bohr", "Elektronların çekirdek çevresinde belirli enerji düzeylerinde (katmanlarda) bulunduğunu öne süren bilim insanı"), ("Modern atom modeli", "Elektronların bulunma olasılığının yüksek olduğu bölgeleri elektron bulutu olarak açıklayan model")]
S1 = [("Atomun kütlesinin neredeyse tamamı çekirdektedir.", True, ""), ("Nötronlar yüksüzdür.", True, ""), ("Atom modelleri hiç değişmemiştir.", False, "yeni bulgularla değişmiştir"),
      ("Elementin kimliğini proton sayısı belirler.", True, ""), ("Elektronlar çekirdekte bulunur.", False, "katmanlarda bulunur"), ("Nötr bir atomda proton ve elektron sayıları eşittir.", True, ""),
      ("Rutherford atomun büyük kısmının boşluk olduğunu ileri sürmüştür.", True, ""), ("Thomson modelinde çekirdek vardır.", False, "Thomson modelinde çekirdek yoktur"),
      ("Atomlar gözle görülemeyecek kadar küçüktür.", True, ""), ("Bilimsel bilgiler yeni kanıtlarla değişebilir.", True, ""),
      ("Dalton atomun içinde elektron bulunduğunu söylemiştir.", False, "Dalton atomu içi dolu bölünmez küre olarak düşünmüştür"), ("Bohr modeline göre elektronlar çekirdekte bulunur.", False, "belirli katmanlarda bulunur"),
      ("Elektronun kütlesi protonun kütlesinden çok büyüktür.", False, "çok küçüktür"), ("Kütle numarası, proton ve nötron sayılarının toplamıdır.", True, ""),
      ("Elektron kazanan atom pozitif yüklü olur.", False, "negatif yüklü olur")]
K1_K = L([("Atomun merkezinde bulunan, proton ve nötronların yer aldığı bölüme ne ad verilir?", "Çekirdek", ["Katman", "Elektron bulutu", "Molekül"], "Proton ve nötron çekirdektedir.")])
K1_C = L([("Rutherford'un altın levha deneyinde alfa taneciklerinin çoğunun levhadan sapmadan geçmesi neyi göstermiştir?", "Atomun büyük bölümünün boşluk olduğunu", ["Atomun içi dolu bir küre olduğunu", "Elektronların çekirdekte olduğunu", "Atomun bölünemez olduğunu"], "Az sayıdaki geri sapma ise küçük ve yoğun bir çekirdeği gösterir."),
          ("Atom modellerinin zaman içinde değişmesi bilimin hangi özelliğini gösterir?", "Bilimsel bilginin yeni kanıtlarla gelişip değişebileceğini", ["Bilimin kesin ve değişmez olduğunu", "Bilim insanlarının yanıldığını, bilimin işe yaramadığını", "Yalnızca deneylerin önemli olduğunu"], "Bilim yeni bulgularla kendini yeniler.")])
K[1] = {
 'kolay': uret(K1_K + [tanecik_s, tn(MO, "“{t}” ifadesi hangisiyle ilgilidir?", 'mo'), sayi_s, dogru_s(S1, DS("Atom"))], 15, tavan=4),
 'zor': uret([sayi_s, kv(MO, "{k} için hangisi doğrudur?", 'mok'), tanecik_s, dogru_s(S1, YS("Atom"), yanlis=True), oncul_s(S1, 3)], 15, tavan=4),
 'cokzor': uret(K1_C + [sayi_s, oncul_s(S1, 4), dogru_s(S1, YS("Atom modelleri"), yanlis=True), tn(MO, "“{t}” Bu açıklama kime ya da hangi modele aittir?", 'moc')], 15, tavan=4),
}

# ---------------- K2 Element, bileşik ----------------
SEM = [("Hidrojen", "H"), ("Helyum", "He"), ("Karbon", "C"), ("Azot", "N"), ("Oksijen", "O"), ("Sodyum", "Na"), ("Magnezyum", "Mg"), ("Alüminyum", "Al"), ("Kükürt", "S"), ("Klor", "Cl"),
       ("Potasyum", "K"), ("Kalsiyum", "Ca"), ("Demir", "Fe"), ("Bakır", "Cu"), ("Çinko", "Zn"), ("Gümüş", "Ag"), ("Altın", "Au"), ("Civa", "Hg"), ("Kurşun", "Pb"), ("Fosfor", "P"), ("Neon", "Ne"), ("Flor", "F")]
def sem_s(R):
    ad, sm = R.choice(_bos(SEM, lambda x: ('sem', x[0]))); KUL.add(('sem', ad))
    if R.random() < .5: return q(f"{ad} elementinin sembolü hangisidir?", sm, sec(R, sm, [s for a, s in SEM if s != sm and (s[0] == sm[0] or R.random() < .3)] or [s for a, s in SEM if s != sm]), f"{ad}: {sm}.")
    return q(f"Sembolü “{sm}” olan element hangisidir?", ad, sec(R, ad, [a for a, s in SEM if a != ad and (s[0] == sm[0] or R.random() < .3)] or [a for a, s in SEM if a != ad]), f"{sm}: {ad}.")
MD = {"element": ["Demir (Fe)", "Oksijen gazı (O₂)", "Altın (Au)", "Azot gazı (N₂)", "Bakır (Cu)", "Hidrojen gazı (H₂)", "Karbon (C)"],
      "bileşik": ["Su (H₂O)", "Karbondioksit (CO₂)", "Sofra tuzu (NaCl)", "Amonyak (NH₃)", "Metan (CH₄)", "Kireç taşı (CaCO₃)", "Glikoz (C₆H₁₂O₆)"]}
FO = [("Su", "H₂O"), ("Karbondioksit", "CO₂"), ("Sofra tuzu", "NaCl"), ("Amonyak", "NH₃"), ("Metan", "CH₄"), ("Karbonmonoksit", "CO"), ("Hidrojen klorür", "HCl"), ("Oksijen gazı", "O₂")]
def form_s(R):
    ad, f = R.choice(_bos(FO, lambda x: ('fo', x[0]))); KUL.add(('fo', ad))
    return q(f"{ad} hangi formülle gösterilir?", f, sec(R, f, [y for x, y in FO if y != f]), f"{ad}: {f}.")
def atom_say(R):
    f, toplam, c = R.choice([("H₂O", 3, "2 H, 1 O"), ("CO₂", 3, "1 C, 2 O"), ("NH₃", 4, "1 N, 3 H"), ("CH₄", 5, "1 C, 4 H"), ("C₆H₁₂O₆", 24, "6 C, 12 H, 6 O"), ("CaCO₃", 5, "1 Ca, 1 C, 3 O"), ("H₂SO₄", 7, "2 H, 1 S, 4 O"), ("O₃", 3, "3 O")])
    if ('as', f) in KUL: raise Atla
    KUL.add(('as', f))
    return q(f"Bir {f} molekülünde toplam kaç atom vardır?", str(toplam), sec(R, str(toplam), [str(toplam + 1), str(toplam - 1), str(toplam + 2), str(len(c.split(',')))]), f"{f}: {c} → toplam {toplam} atom.")
F2 = [("Element", "Aynı cins atomlardan oluşan saf madde"), ("Bileşik", "Farklı cins atomların belirli oranlarda kimyasal olarak birleşmesiyle oluşan saf madde"),
      ("Molekül", "İki ya da daha fazla atomun kimyasal bağla bir araya gelmesiyle oluşan tanecik"), ("Sembol", "Elementleri göstermek için kullanılan bir ya da iki harfli kısaltma"),
      ("Formül", "Bileşik ve molekülleri oluşturan atomların cins ve sayısını gösteren ifade"), ("Grup", "Periyodik tablodaki dikey sütunlar"), ("Periyot", "Periyodik tablodaki yatay satırlar"),
      ("Periyodik tablo", "Elementlerin artan proton sayılarına göre dizildiği çizelge")]
MT = {"metal": ["Demir", "Bakır", "Alüminyum", "Altın", "Magnezyum", "Sodyum"], "ametal": ["Oksijen", "Azot", "Kükürt", "Karbon", "Klor", "Fosfor"], "soy gaz": ["Helyum", "Neon", "Argon"]}
S2 = [("Bileşikler kendisini oluşturan elementlerin özelliklerini taşımaz.", True, ""), ("Oksijen molekülü (O₂) bir bileşiktir.", False, "aynı cins atomlardan oluştuğu için elementtir"),
      ("Su, hidrojen ve oksijen atomlarından oluşan bir bileşiktir.", True, ""), ("Element sembollerinin ilk harfi büyük yazılır.", True, ""), ("Bileşikler fiziksel yollarla bileşenlerine ayrılabilir.", False, "kimyasal yollarla ayrılır"),
      ("Periyodik tabloda dikey sütunlara grup denir.", True, ""), ("Metaller ısı ve elektriği iyi iletir.", True, ""), ("Soy gazlar kolayca tepkimeye girer.", False, "kararlıdır, zor tepkimeye girer"),
      ("Bir elementin tüm atomlarının proton sayısı aynıdır.", True, ""), ("Her molekül bir bileşiktir.", False, "O₂ gibi element molekülleri de vardır")]
K2_K = L([("Aynı cins atomlardan oluşan saf maddeye ne ad verilir?", "Element", ["Bileşik", "Karışım", "Çözelti"], "Element tek cins atom içerir.")])
K2_C = L([("Sodyum (Na) tehlikeli bir metal, klor (Cl) zehirli bir gazdır; ancak sofra tuzu (NaCl) yemeklerde kullanılır. Bu durum neyi gösterir?", "Bileşiklerin, oluştuğu elementlerden farklı özellikler gösterdiğini", ["Elementlerin özelliklerinin değişmediğini", "Tuzun bir karışım olduğunu", "Sodyumun zararsız olduğunu"], "Bileşik yeni özelliklere sahip yeni bir maddedir."),
          ("Periyodik tabloda elementler neye göre sıralanır?", "Artan proton sayısına (atom numarasına) göre", ["Alfabetik sıraya göre", "Keşfedilme tarihine göre", "Renklerine göre"], "Modern periyodik tablo atom numarasına göre düzenlenir.")])
K[2] = {
 'kolay': uret(K2_K + [sem_s, gs(MD, "{x} bir element midir, bileşik midir?", ekstra=["karışım", "çözelti"]), tn(F2, "“{t}” hangi kavramın tanımıdır?", 'f2', bol=(0, 5))], 15, tavan=5),
 'zor': uret([sem_s, form_s, atom_say, gh(MD, "Aşağıdakilerden hangisi bir {g}tir?".replace("{g}tir", "{g} örneğidir")), gs(MT, "{x} hangi element sınıfındadır?", 'mt', ekstra=["bileşik"]), dogru_s(S2, DS("Element ve bileşikler"))], 15, tavan=3),
 'cokzor': uret(K2_C + [atom_say, oncul_s(S2), oncul_s(S2, 4), dogru_s(S2, YS("Element ve bileşikler"), yanlis=True), kv(F2, "“{k}” için doğru açıklama hangisidir?", 'f2k'), gh(MT, "Aşağıdakilerden hangisi bir {g} değildir?", degil=True, ad='mtd')], 15, tavan=3),
}

# ---------------- K3 Karışımlar ----------------
KA = {"homojen karışım (çözelti)": ["Tuzlu su", "Şekerli su", "Hava", "Kolonya", "Alaşımlar (pirinç, tunç)", "Gazoz", "Sirke"],
      "heterojen karışım": ["Zeytinyağı ve su", "Kum ve su", "Ayran", "Çorba (sebzeli)", "Toprak", "Demir tozu ve kükürt", "Talaşlı su"]}
AY = [("Tuzlu sudan tuzu elde etmek", "Buharlaştırma"), ("Kum ile suyu ayırmak", "Süzme"), ("Demir tozu ile kumu ayırmak", "Mıknatısla ayırma"), ("Zeytinyağı ile suyu ayırmak", "Ayırma hunisi (yoğunluk farkı)"),
      ("Su ile alkolü ayırmak", "Damıtma"), ("Un içindeki iri taneleri ayırmak", "Eleme"), ("Buğdayı samandan ayırmak", "Savurma (rüzgârla ayırma)"), ("Tuzlu sudan saf su elde etmek", "Damıtma"),
      ("Çay demindeki çay yapraklarını ayırmak", "Süzme"), ("Ham petrolü bileşenlerine ayırmak", "Damıtma"), ("Toplu iğneleri talaştan ayırmak", "Mıknatısla ayırma"),
      ("Deniz suyundan tuz elde etmek (tuzlalarda)", "Buharlaştırma"), ("Kumu çakıl taşlarından ayırmak", "Eleme"), ("Su ile benzini ayırmak", "Ayırma hunisi (yoğunluk farkı)")]
def ayir_s(R):
    x, d = R.choice(_bos(AY, lambda x: ('ay', x[0]))); KUL.add(('ay', x))
    return q(f"“{x}” için en uygun ayırma yöntemi hangisidir?", d, sec(R, d, sorted({y for _, y in AY if y != d})), f"{x} → {d}.")
CH = {"çözünme hızını artırır": ["Karıştırmak", "Sıcaklığı artırmak (katılar için)", "Katıyı toz hâline getirmek", "Çalkalamak"], "çözünme hızını artırmaz": ["Çözeltiyi soğutmak (katılar için)", "Katıyı iri parçalar hâlinde atmak", "Hiç karıştırmamak"]}
COZ = [("Şekerli su", "su", "şeker"), ("Tuzlu su", "su", "tuz"), ("Kolonya", "alkol", "esans (koku maddesi)"), ("Gazoz", "su", "karbondioksit gazı ve şeker")]
def coz_s(R):
    ad, ci, cu = R.choice(COZ); tip = R.choice(['çözücü', 'çözünen'])
    if ('cz', ad, tip) in KUL: raise Atla
    KUL.add(('cz', ad, tip)); d = ci if tip == 'çözücü' else cu
    return q(f"{ad} karışımında {tip} hangisidir?", d, sec(R, d, [ci, cu, "hava", "toprak", "yağ"]), f"{ad}: çözücü {ci}, çözünen {cu}.")
S3 = [("Karışımı oluşturan maddeler kimyasal özelliklerini korur.", True, ""), ("Zeytinyağı ve su homojen bir karışımdır.", False, "heterojen bir karışımdır"), ("Hava homojen bir karışımdır.", True, ""),
      ("Karışımlar fiziksel yollarla ayrılabilir.", True, ""), ("Karışımların belirli bir formülü vardır.", False, "belirli bir formülü yoktur"), ("Şekerli suda çözücü sudur.", True, ""),
      ("Sıcaklığı artırmak katıların çözünme hızını artırır.", True, ""), ("Karışımlar saf maddedir.", False, "saf değildir"), ("Damıtma, kaynama noktası farkına dayanır.", True, ""),
      ("Mıknatısla ayırma, manyetik özellik farkına dayanır.", True, "")]
K3_K = L([("Birden fazla maddenin özelliklerini kaybetmeden bir araya gelmesiyle oluşan maddeye ne ad verilir?", "Karışım", ["Element", "Bileşik", "Atom"], "Karışımda bileşenler özelliklerini korur.")])
K3_C = L([("Tuzlu sudan hem tuzu hem de saf suyu elde etmek isteyen biri hangi yöntemi kullanmalıdır?", "Damıtma", ["Süzme", "Buharlaştırma (yalnızca)", "Mıknatısla ayırma"], "Damıtmada su buharlaşıp yoğunlaştırılarak toplanır, tuz kapta kalır."),
          ("Kum, tuz ve demir tozundan oluşan bir karışımın ayrılmasında doğru sıra hangisidir?", "Mıknatısla demiri ayır → suya at, süzerek kumu ayır → suyu buharlaştırarak tuzu elde et", ["Buharlaştır → süz → mıknatısla ayır", "Süz → mıknatısla ayır → damıt", "Ele → savur → süz"], "Her adım bir özellik farkına dayanır.")])
K[3] = {
 'kolay': uret(K3_K + [gs(KA, "{x} hangi tür karışımdır?", ekstra=["saf madde", "bileşik"]), ayir_s, coz_s, dogru_s(S3, DS("Karışımlar"))], 15, tavan=4),
 'zor': uret([ayir_s, gh(KA, "Aşağıdakilerden hangisi {g} örneğidir?"), gs(CH, "“{x}” için hangisi doğrudur?", 'ch', ekstra=["çözünmeyi tamamen durdurur", "maddeyi bileşiğe dönüştürür"]), coz_s, dogru_s(S3, YS("Karışımlar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K3_C + [oncul_s(S3), oncul_s(S3, 4), ayir_s, gh(KA, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='kad'), gh(CH, "Aşağıdakilerden hangisi “{g}”?", ad='chg')], 15, tavan=4),
}

SU = S1 + S2 + S3
U = {
 'kolay': uret([tanecik_s, sem_s, tn(F2, "“{t}” neyin tanımıdır?", 'f2U'), coz_s, gs(MD, "{x} element mi bileşik mi?", 'mdU', ekstra=["karışım", "çözelti"]), gs(KA, "{x} hangi tür karışımdır?", 'kaU', ekstra=["saf madde", "bileşik"]), ayir_s, dogru_s(SU, DS("Madde"))], 20, tavan=4),
 'zor': uret([sayi_s, form_s, atom_say, kv(MO, "{k} için hangisi doğrudur?", 'moU'), coz_s, gh(MD, "Hangisi bir {g} örneğidir?", ad='mdUg'), oncul_s(SU, 3), sem_s], 20, tavan=4),
 'cokzor': uret([sayi_s, oncul_s(SU, 4, "Maddenin yapısıyla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Maddenin doğası"), yanlis=True), gh(KA, "Hangisi {g} değildir?", degil=True, ad='kaUd'), gh(MT, "Hangisi {g} değildir?", degil=True, ad='mtUd'), atom_say, ayir_s], 20, tavan=4),
}
