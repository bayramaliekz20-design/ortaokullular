# 8. sınıf Fen Bilimleri · 6. ünite: Enerji Dönüşümleri ve Çevre Bilimi
K = {}
F1 = [("Besin zinciri", "Canlılar arasındaki beslenme ilişkisinin doğrusal olarak gösterimi"), ("Besin ağı", "Bir ekosistemdeki birbirine bağlı besin zincirlerinin oluşturduğu yapı"), ("Üretici", "Kendi besinini fotosentezle üreten canlı"),
      ("Tüketici", "Besinini dışarıdan hazır alan canlı"), ("Ayrıştırıcı", "Ölü canlıları ve atıkları parçalayarak maddeleri toprağa geri kazandıran canlı"), ("Enerji piramidi", "Besin zincirinde basamaklar arası enerji aktarımını gösteren piramit"),
      ("Biyolojik birikim", "Zararlı maddelerin besin zincirinde üst basamaklara doğru artarak birikmesi"), ("Otçul", "Yalnızca bitkilerle beslenen tüketici"), ("Etçil", "Diğer hayvanlarla beslenen tüketici"), ("Hepçil", "Hem bitki hem hayvanla beslenen tüketici")]
G1 = {"üretici": ["Buğday", "Yosun", "Ağaç", "Mısır", "Fitoplankton"], "tüketici": ["Tavşan", "Kurt", "Kartal", "Çekirge", "Ayı"], "ayrıştırıcı": ["Mantar", "Bazı bakteriler", "Küf"]}
def zincir(R):
    Z = R.choice([["Ot", "Çekirge", "Kurbağa", "Yılan", "Kartal"], ["Fitoplankton", "Zooplankton", "Küçük balık", "Büyük balık", "Fok"], ["Buğday", "Fare", "Yılan", "Şahin"], ["Ot", "Tavşan", "Tilki", "Kurt"]])
    tip = R.choice(['enerji', 'zehir', 'sayı'])
    if ('zn', Z[0], tip) in KUL: raise Atla
    KUL.add(('zn', Z[0], tip)); zs = " → ".join(Z)
    if tip == 'enerji': return q(f"{zs} besin zincirinde en fazla enerjiye sahip basamak hangisidir?", Z[0], R.sample(Z[1:], 3), "Enerji üreticiden üst basamaklara doğru azalır.")
    if tip == 'zehir': return q(f"{zs} besin zincirinde tarım ilacı biyolojik birikimle en çok hangi canlıda birikir?", Z[-1], R.sample(Z[:-1], 3), "Zararlı maddeler üst basamaklara doğru artarak birikir.")
    return q(f"{zs} besin zincirinde birey sayısı genellikle en az olan canlı hangisidir?", Z[-1], R.sample(Z[:-1], 3), "Üst basamaklara doğru birey sayısı genellikle azalır.")
def onda(R):
    E = R.choice([10000, 20000, 50000, 100000]); n = R.randint(2, 3); v = E // 10 ** n
    return q(f"Bir besin zincirinde üreticilerin enerjisi {sayi(E)} kJ'dir. Her basamağa yaklaşık %10'unun aktarıldığı kabul edilirse {n + 1}. basamaktaki canlıların enerjisi kaç kJ olur?", f"{sayi(v)} kJ", sec(R, f"{sayi(v)} kJ", [f"{sayi(v * 10)} kJ", f"{sayi(v // 10) if v >= 10 else 1} kJ", f"{sayi(E // 2)} kJ", f"{sayi(E - v)} kJ"]), f"Her basamakta enerji onda birine iner: {sayi(E)} → … → {sayi(v)} kJ.")
S1 = [("Besin zincirleri üreticiyle başlar.", True, ""), ("Enerji besin zincirinde üst basamaklara doğru artar.", False, "azalır"), ("Ayrıştırıcılar madde döngüsünde önemli rol oynar.", True, ""),
      ("Mantarlar üretici canlılardır.", False, "ayrıştırıcıdır"), ("Besin ağı birden çok besin zincirinden oluşur.", True, ""), ("Biyolojik birikim en çok üst basamaktaki canlılarda görülür.", True, ""),
      ("Enerjinin bir kısmı her basamakta ısı olarak ortama verilir.", True, ""), ("Bir besin zincirinden bir canlının yok olması diğer canlıları etkilemez.", False, "zincirdeki diğer canlıları etkiler"), ("Ekosistemlerin enerji kaynağı Güneş'tir.", True, "")]
K[1] = konu(F1, G1, S1, 'bz', "Besin zinciri ve enerji akışı", ekstra=["cansız varlık"], ekk=[zincir], ekz=[zincir, onda], ekc=[onda, zincir],
  gq=("“{x}” besin zincirinde hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?"))
F2 = [("Fotosentez", "Üretici canlıların ışık enerjisiyle karbondioksit ve sudan besin ve oksijen üretmesi"), ("Klorofil", "Işığı soğuran yeşil renk maddesi"), ("Kloroplast", "Fotosentezin gerçekleştiği organel"),
      ("Oksijenli solunum", "Besinlerin oksijen kullanılarak parçalanması ve enerji elde edilmesi"), ("Oksijensiz solunum (fermantasyon)", "Oksijen kullanılmadan besinlerden az miktarda enerji elde edilmesi"),
      ("Mitokondri", "Oksijenli solunumun gerçekleştiği organel"), ("ATP", "Hücrede kullanılan enerji molekülü"), ("Glikoz", "Fotosentezle üretilen temel besin")]
G2 = {"fotosentezin ürünü": ["Glikoz (besin)", "Oksijen"], "fotosentezin girdisi": ["Karbondioksit", "Su", "Işık enerjisi"], "oksijensiz solunum (fermantasyon) örneği": ["Yoğurt yapımı", "Hamurun mayalanması", "Turşu yapımı", "Yorgun kaslarda kramp oluşması"]}
S2 = [("Fotosentez yalnızca klorofil içeren canlılarda gerçekleşir.", True, ""), ("Bitkiler yalnızca gece solunum yapar.", False, "gece gündüz solunum yapar"), ("Işık şiddeti belirli bir değere kadar arttıkça fotosentez hızı artar.", True, ""),
      ("Solunumda besinlerdeki enerji açığa çıkar.", True, ""), ("Fotosentezde oksijen tüketilir.", False, "oksijen üretilir"), ("Oksijenli solunumda oksijensiz solunuma göre daha çok enerji elde edilir.", True, ""),
      ("Karbondioksit miktarı belirli bir değere kadar arttıkça fotosentez hızı artar.", True, ""), ("Fotosentez ve solunum birbirinin tersi olaylar gibidir.", True, ""), ("Hayvanlar fotosentez yapar.", False, "hayvanlar fotosentez yapamaz")]
K[2] = konu(F2, G2, S2, 'fs', "Fotosentez ve solunum", ekstra=["oksijenli solunumun girdisi değildir"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?"),
  KC=[("Işık şiddeti ve sıcaklığın sabit tutulduğu bir deneyde suya karbondioksit verilen su bitkisinden çıkan gaz kabarcıklarının sayısı artıyor. Bu deney neyi kanıtlar?", "Karbondioksit miktarının fotosentez hızını etkilediğini", ["Işığın fotosentezi engellediğini", "Bitkinin solunum yapmadığını", "Sıcaklığın fotosentezi etkilediğini"], "Değiştirilen tek değişken karbondioksittir.")])
F3 = [("Karbon döngüsü", "Karbonun fotosentez, solunum, ayrışma ve yanma yoluyla canlılarla çevre arasında dolaşması"), ("Azot döngüsü", "Azotun bakteriler aracılığıyla toprağa bağlanıp canlılara geçmesi ve havaya dönmesi"),
      ("Su döngüsü", "Suyun buharlaşma, yoğuşma ve yağışla doğada dolaşması"), ("Oksijen döngüsü", "Oksijenin fotosentezle üretilip solunum ve yanmayla tüketilmesi"), ("Sera etkisi", "Atmosferdeki bazı gazların yeryüzünden yansıyan ısıyı tutması"),
      ("Küresel ısınma", "Sera gazlarının artışıyla yeryüzünün ortalama sıcaklığının yükselmesi"), ("Küresel iklim değişikliği", "Küresel ısınmaya bağlı olarak uzun dönemli iklim koşullarının değişmesi"), ("Fosil yakıt", "Kömür, petrol ve doğal gaz gibi milyonlarca yılda oluşmuş yakıtlar")]
G3 = {"küresel ısınmanın nedeni": ["Fosil yakıtların aşırı kullanılması", "Ormanların yok edilmesi", "Sanayi ve taşıtlardan çıkan sera gazları", "Hayvancılıktan kaynaklanan metan gazı"],
      "küresel ısınmanın sonucu": ["Buzulların erimesi", "Deniz seviyesinin yükselmesi", "Kuraklık ve orman yangınlarının artması", "Bazı canlı türlerinin yok olması"],
      "küresel ısınmaya karşı önlem": ["Yenilenebilir enerji kaynaklarına yönelmek", "Ağaçlandırma yapmak", "Toplu taşıma kullanmak", "Enerjiyi tasarruflu kullanmak"]}
S3 = [("Fotosentez atmosferdeki karbondioksiti azaltır.", True, ""), ("Sera etkisi olmasaydı Dünya çok daha soğuk olurdu.", True, ""), ("Azot döngüsünde bakterilerin rolü yoktur.", False, "bakteriler azotu toprağa bağlar"),
      ("Fosil yakıtların yanması atmosfere karbondioksit verir.", True, ""), ("Küresel ısınma yalnızca kutup bölgelerini etkiler.", False, "tüm dünyayı etkiler"), ("Ormanların azalması karbon döngüsünü olumsuz etkiler.", True, ""),
      ("Paris Anlaşması küresel iklim değişikliğiyle mücadele için imzalanmıştır.", True, ""), ("Karbondioksit bir sera gazı değildir.", False, "önemli bir sera gazıdır"), ("Su döngüsünü Güneş enerjisi sürdürür.", True, "")]
K[3] = konu(F3, G3, S3, 'md', "Madde döngüleri ve küresel iklim değişikliği", ekstra=["deprem nedeni"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi {g} olarak gösterilebilir?", "Aşağıdakilerden hangisi {g} olarak gösterilemez?"))
F4 = [("Sürdürülebilir kalkınma", "Bugünün ihtiyaçlarını gelecek nesillerin ihtiyaçlarını tehlikeye atmadan karşılama"), ("Geri dönüşüm", "Atık malzemelerin işlenerek yeniden ham madde olarak kullanılması"),
      ("Yeniden kullanım", "Bir ürünün atılmadan aynı ya da farklı amaçla tekrar kullanılması"), ("Kompost", "Organik atıkların çürütülerek gübreye dönüştürülmesi"), ("Yenilenebilir enerji", "Güneş, rüzgâr, su gibi tükenmeyen kaynaklardan elde edilen enerji"),
      ("Karbon ayak izi", "Bir kişinin ya da kurumun faaliyetleriyle atmosfere verdiği sera gazı miktarı"), ("Sıfır Atık", "İsrafın önlenmesi ve atıkların kaynağında ayrıştırılmasını amaçlayan yaklaşım"), ("Atık pil", "Ayrı toplanması gereken, toprak ve suyu kirletebilen tehlikeli atık")]
G4 = {"geri dönüştürülebilir atık": ["Cam şişe", "Kâğıt ve karton", "Metal kutu", "Plastik şişe"], "ayrı toplanması gereken tehlikeli atık": ["Atık pil", "Atık ilaç", "Floresan lamba", "Atık motor yağı"],
      "yenilenebilir enerji kaynağı": ["Güneş", "Rüzgâr", "Jeotermal", "Hidroelektrik"]}
S4 = [("Geri dönüşüm doğal kaynakların korunmasına katkı sağlar.", True, ""), ("Kâğıdın geri dönüştürülmesi ağaç kesimini azaltır.", True, ""), ("Atık piller evsel çöple atılabilir.", False, "atık pil kutularına atılmalıdır"),
      ("Sürdürülebilir kalkınma gelecek nesilleri de düşünür.", True, ""), ("Kömür yenilenebilir bir enerji kaynağıdır.", False, "fosil yakıttır, yenilenemez"), ("Cam sonsuz kez geri dönüştürülebilir.", True, ""),
      ("Organik atıklar kompost yapılarak gübreye dönüştürülebilir.", True, ""), ("Geri dönüşüm enerji tasarrufu sağlamaz.", False, "enerji tasarrufu sağlar"), ("Sıfır Atık projesi atıkların kaynağında ayrıştırılmasını hedefler.", True, "")]
K[4] = konu(F4, G4, S4, 'sd', "Sürdürülebilir kalkınma ve geri dönüşüm", ekstra=["fosil yakıt"],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi “{g}” grubundadır?", "Aşağıdakilerden hangisi “{g}” grubunda değildir?"))
SU = S1 + S2 + S3 + S4
U = unite([(F1, G1), (F2, G2), (F3, G3), (F4, G4)], SU, "Enerji dönüşümleri ve çevre bilimi", ekstra=["basit makine"], ek=[zincir, onda])
