# 5. sınıf İngilizce · Unit 5: Life in the Neighbourhood and City
K = {}

# ---------------- K1 Places in the city and comparatives ----------------
V1 = [("castle", "kale"), ("square", "meydan"), ("bridge", "köprü"), ("mosque", "cami"), ("art gallery", "sanat galerisi"), ("sports centre", "spor merkezi"), ("street fair", "sokak festivali"),
      ("ancient", "antik, çok eski"), ("crowded", "kalabalık"), ("quiet", "sessiz"), ("peaceful", "huzurlu"), ("famous", "ünlü"), ("traditional", "geleneksel"), ("tower", "kule")]
YER = [("You can look at paintings in an", "art gallery"), ("You can do sports in a", "sports centre"), ("You can see ancient objects in a", "museum"), ("You can meet your friends in the city", "square"),
       ("You can cross the river over a", "bridge"), ("You can take a tour of the old walls of a", "castle"), ("You can buy medicine at a", "pharmacy"), ("You can borrow books from a", "library"),
       ("You can watch a film at a", "cinema"), ("You can see animals at a", "zoo")]
def yer_s(R):
    c, d = R.choice(YER)
    return q(f"{c} ___.", d, sec(R, d, [x for _, x in YER if x != d]), f"{c} {d}.")
SIF = ["big", "small", "tall", "old", "hot", "busy", "noisy", "quiet", "beautiful", "crowded", "modern", "good", "bad", "famous", "cheap", "expensive", "clean", "long", "large", "peaceful", "happy", "fast"]
CIFT = [("İstanbul", "Bursa", ["big", "crowded", "noisy", "busy", "large", "famous"]), ("My village", "the city", ["quiet", "peaceful", "clean", "small"]),
        ("The tower", "the house", ["tall", "old", "famous"]), ("The castle", "the new hotel", ["old", "famous", "big"]), ("The new shopping centre", "the old market", ["modern", "big", "expensive", "clean"]),
        ("This street", "that street", ["long", "busy", "noisy", "quiet", "clean"]), ("A plane", "a train", ["fast", "expensive", "big"]), ("This café", "that restaurant", ["cheap", "good", "small", "quiet", "bad"]),
        ("Antalya", "Kars", ["hot", "crowded"]), ("The bridge", "the old wall", ["long", "modern", "beautiful"])]
def comp_s(R):
    x, y, ls = R.choice(CIFT); a = R.choice(ls); d = comp(a) + " than"
    yan = [c + " than" for c in comp_yanlis(a)]
    yan = [v for v in yan if v != d]
    if len(yan) < 3: yan += [a + " than", "the " + a]
    return q(f"{x} is ___ {y}. ({a})", d, R.sample(yan, 3), f"{a} → {comp(a)} than." + (" Uzun sıfat → more … than." if a in UZUN else " Düzensiz sıfat." if a in DUZ else " -y → -ier." if a.endswith('y') else " Ünlü+ünsüzle biten tek heceli sıfatta son harf ikilenir." if comp(a).endswith(a[-1] * 2 + 'er') else " Kısa sıfat → -er than."))
def comp2_s(R):
    a = R.choice(SIF); d = comp(a)
    yan = [v for v in comp_yanlis(a) if v != d]
    return q(f"“{a}” sıfatının karşılaştırma (comparative) hâli hangisidir?", d, R.sample(yan, 3), f"{a} → {d}.")
ZIT = [("noisy", "quiet"), ("old", "modern"), ("crowded", "empty"), ("cheap", "expensive"), ("big", "small"), ("dirty", "clean"), ("boring", "exciting")]
def zit_s(R):
    a, b = R.choice(ZIT)
    if R.random() < 0.5: a, b = b, a
    return q(f"What is the opposite of “{a}”?", b, sec(R, b, [y for x, y in ZIT if y not in (a, b)] + [x for x, y in ZIT if x not in (a, b)]), f"{a} ↔ {b}.")
S1 = [("“good” sıfatının karşılaştırması “better”dır.", True, ""), ("“big” sıfatının karşılaştırması “biger”dır.", False, "doğrusu bigger"), ("Uzun sıfatlar “more … than” ile karşılaştırılır.", True, ""),
      ("“castle” kale demektir.", True, ""), ("“crowded” sessiz demektir.", False, "kalabalık demektir"), ("“busy” sıfatının karşılaştırması “busier”dır.", True, ""),
      ("“bad” sıfatının karşılaştırması “badder”dır.", False, "doğrusu worse"), ("“ancient” antik demektir.", True, ""), ("Karşılaştırma cümlesinde “than” kullanılır.", True, ""),
      ("“more beautifuler” doğrudur.", False, "doğrusu more beautiful")]
K1_K = L([
 ("Where can you pray in a city?", "in a mosque", ["in a castle", "in a sports centre", "in a cinema"], "Camide ibadet edilir."),
 ("Which one is a place in the city?", "square", ["quiet", "ancient", "famous"], "square (meydan) bir yerdir; diğerleri sıfattır."),
 ("A village is ___ than a city.", "quieter", ["quiet", "more quiet than", "quietest"], "quiet → quieter than (köy şehirden daha sessizdir)."),
])
K1_Z = L([
 ("Which sentence is grammatically correct?", "The museum is more interesting than the zoo.", ["The museum is interestinger than the zoo.", "The museum is more interestinger than the zoo.", "The museum is interesting than the zoo."], "Uzun sıfat → more … than."),
 ("Galata Tower is very old. It is an ___ building.", "ancient", ["crowded", "modern", "noisy"], "Çok eski → ancient."),
 ("Ankara is big, but İstanbul is ___.", "bigger", ["biger", "more big", "bigest"], "big → bigger."),
])
K1_C = L([
 ("Read: “Bodrum Castle is 600 years old. Ephesus is 3,000 years old.” Which is true?", "Ephesus is older than Bodrum Castle.", ["Bodrum Castle is older than Ephesus.", "Ephesus is newer than Bodrum Castle.", "Bodrum Castle is more ancient than Ephesus."], "3000 yıl > 600 yıl → Ephesus daha eskidir."),
 ("Find the mistake: “The city square is more crowded and noisyer than the park.”", "noisyer → noisier olmalı", ["more crowded → crowdeder olmalı", "than → then olmalı", "square → squares olmalı"], "noisy → noisier."),
 ("Mert: “This café is good, but that one is ___. Their cakes are delicious!”", "better", ["gooder", "more good", "best"], "good → better."),
])
K[1] = {
 'kolay': uret(K1_K + [yer_s, comp2_s, kelime_tr(V1, bol=(0, 7)), dogru_s(S1, DS("City life"))], 15, tavan=3),
 'zor': uret(K1_Z + [comp_s, zit_s, kelime_en(V1, bol=(7, None)), comp2_s, dogru_s(S1, YS("Comparatives"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [comp_s, zit_s, oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Houses, rooms and furniture ----------------
ODA = {"kitchen": ["fridge", "oven", "dishwasher", "cupboard", "cooker"], "bedroom": ["bed", "wardrobe", "pillow", "bedside table"], "living room": ["sofa", "armchair", "bookcase", "TV"],
       "bathroom": ["mirror", "towel", "shower", "bathtub"], "dining room": ["dining table", "chairs", "plates"]}
def oda_s(R):
    o = R.choice(list(ODA)); e = R.choice(ODA[o])
    return q(f"Where do we usually find a {e}?" if not e.endswith('s') else f"Where do we usually find {e}?", f"in the {o}", sec(R, f"in the {o}", [f"in the {x}" for x in ODA if x != o] + ["in the garage"]), f"{e} → {o}.")
ODAI = [("We sleep in the", "bedroom"), ("We cook meals in the", "kitchen"), ("We have a shower in the", "bathroom"), ("We watch TV and sit on the sofa in the", "living room"),
        ("We have dinner with our family in the", "dining room"), ("We park the car in the", "garage"), ("We grow flowers in the", "garden")]
def odai_s(R):
    c, d = R.choice(ODAI)
    return q(f"{c} ___.", d, sec(R, d, [x for _, x in ODAI if x != d]), f"{c} {d}.")
V2 = [("wardrobe", "gardırop"), ("oven", "fırın"), ("fridge", "buzdolabı"), ("lift", "asansör"), ("roof", "çatı"), ("flat", "apartman dairesi"), ("detached house", "müstakil ev"),
      ("cupboard", "dolap"), ("pillow", "yastık"), ("armchair", "koltuk"), ("upstairs", "üst kat"), ("wooden", "ahşap"), ("handmade", "el yapımı"), ("balcony", "balkon")]
SAH = [("Bu Ayşe'nin bisikleti.", "This is Ayşe's bike."), ("Kardeşimin odası üst katta.", "My brother's room is upstairs."), ("Annemin arabası kırmızı.", "My mother's car is red."),
       ("Bu Ali'nin evi.", "This is Ali's house."), ("Babamın sandalyesi ahşap.", "My father's chair is wooden."), ("Öğretmenin masası büyük.", "The teacher's desk is big.")]
def sah_s(R):
    t, e = R.choice(SAH)
    yanlis = [e.replace("'s", "", 1), e.replace("'s", "s'", 1), e.replace("'s", " of", 1)]
    return q(f"“{t}” cümlesinin İngilizcesi hangisidir?", e, yanlis, "Sahiplik 's ile gösterilir: Ayşe's bike = Ayşe'nin bisikleti.")
TIS = [("There ___ a big sofa in the living room.", "is"), ("There ___ three bedrooms in our flat.", "are"), ("There ___ a lift in our building.", "is"), ("There ___ two bathrooms upstairs.", "are"),
       ("There ___ some plates on the table.", "are"), ("There ___ a mirror in the bathroom.", "is"), ("There ___ four chairs around the table.", "are"), ("There ___ a garden behind the house.", "is")]
def tis_s(R):
    c, d = R.choice(TIS)
    return q(c, d, ["are" if d == "is" else "is", "am", "be"], f"{'Tekil' if d == 'is' else 'Çoğul'} → There {d}.")
S2 = [("An oven is in the kitchen.", True, ""), ("We keep our clothes in the fridge.", False, "kıyafetler gardıropta (wardrobe) durur"), ("“lift” asansör demektir.", True, ""),
      ("“My mother's car” annemin arabası demektir.", True, ""), ("We sleep in the kitchen.", False, "yatak odasında uyuruz"), ("“wooden” ahşap demektir.", True, ""),
      ("“There are a sofa in the room.” doğrudur.", False, "doğrusu There is a sofa"), ("“detached house” müstakil ev demektir.", True, ""), ("A mirror is usually in the bathroom.", True, ""),
      ("“roof” bodrum demektir.", False, "çatı demektir")]
K2_K = L([
 ("Which one is a room?", "kitchen", ["sofa", "oven", "mirror"], "kitchen bir odadır; diğerleri eşyadır."),
 ("We keep food cold in the ___.", "fridge", ["oven", "wardrobe", "bathtub"], "Buzdolabı yiyecekleri soğuk tutar."),
 ("“Balkon” İngilizcede nedir?", "balcony", ["garage", "garden", "roof"], "balcony = balkon."),
])
K2_Z = L([
 ("Which sentence uses 's correctly?", "This is my sister's bedroom.", ["This is my sisters bedroom's.", "This is my's sister bedroom.", "This is sister my's bedroom."], "Sahip + 's + isim."),
 ("In a flat, people use the ___ to go up and down.", "lift", ["roof", "oven", "wardrobe"], "lift (asansör)."),
 ("Is there a garden? — No, there ___. We live in a flat.", "isn't", ["aren't", "is", "don't"], "Tekil olumsuz → isn't."),
])
K2_C = L([
 ("Read: “Our house has got two floors. There are three bedrooms upstairs. Downstairs, there is a kitchen, a living room and a bathroom.” How many rooms are there downstairs?", "three", ["two", "four", "five"], "Alt katta kitchen, living room ve bathroom → 3 oda."),
 ("Find the mistake: “There is two wooden chairs in my brothers room.”", "is → are, brothers → brother's olmalı", ["wooden → wood olmalı", "chairs → chair olmalı", "in → on olmalı"], "Çoğul → are; sahiplik → brother's."),
 ("Elif wants a house with a garden. She doesn't want to live in a building with a lift. Which house is good for her?", "a detached house", ["a flat on the tenth floor", "an apartment in a tall building", "a room in a hotel"], "Bahçeli, asansörsüz → müstakil ev."),
])
K[2] = {
 'kolay': uret(K2_K + [odai_s, oda_s, kelime_tr(V2, bol=(0, 7)), dogru_s(S2, DS("Houses and rooms"))], 15, tavan=3),
 'zor': uret(K2_Z + [oda_s, tis_s, sah_s, kelime_en(V2, bol=(7, None)), dogru_s(S2, YS("Houses and rooms"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [sah_s, tis_s, oda_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("We cook in the ___.", "kitchen", ["bedroom", "garage", "bathroom"], "Mutfakta yemek pişiririz."),
   ("“Kale” İngilizcede nedir?", "castle", ["bridge", "square", "tower"], "castle = kale."),
   ("A plane is ___ than a car.", "faster", ["fast", "more fast", "fastest"], "fast → faster."),
   ("Which one is furniture?", "armchair", ["mosque", "bridge", "square"], "armchair (koltuk) mobilyadır."),
   ("“quiet” ne demektir?", "sessiz", ["kalabalık", "ünlü", "eski"], "quiet = sessiz."),
   ("There ___ a wardrobe in my bedroom.", "is", ["are", "am", "be"], "Tekil → is."),
   ("You can see paintings in an ___.", "art gallery", ["oven", "lift", "bridge"], "Sanat galerisinde tablolar vardır."),
   ("“good” sıfatının karşılaştırması hangisidir?", "better", ["gooder", "more good", "best"], "good → better."),
   ("We sit on the ___ and watch TV.", "sofa", ["oven", "fridge", "mirror"], "Kanepede otururuz."),
   ("“Ali's room” ne demektir?", "Ali'nin odası", ["Ali'nin evi", "Ali odada", "Ali'ye oda"], "Ali's = Ali'nin."),
   ("A city is ___ than a village.", "noisier", ["noisy", "noiser", "more noisy than"], "noisy → noisier."),
   ("“Buzdolabı” İngilizcede nedir?", "fridge", ["oven", "cupboard", "wardrobe"], "fridge = buzdolabı."),
   ("Which one is an adjective?", "crowded", ["castle", "bridge", "square"], "crowded (kalabalık) bir sıfattır."),
 ]) + [odai_s, yer_s, dogru_s(SU, DS("Neighbourhood and city"))], 20, tavan=3),
 'zor': uret(L([
   ("Which sentence is NOT correct?", "My house is more big than your house.", ["My house is bigger than your house.", "This street is busier than that street.", "The castle is older than the bridge."], "big → bigger (more big değil)."),
   ("There ___ two armchairs and a sofa in the living room.", "are", ["is", "am", "be"], "Liste çoğul isimle başlıyor → are."),
   ("The new shopping centre is ___ than the old market. (modern)", "more modern", ["moderner", "modernest", "most modern"], "Uzun sıfat → more modern."),
   ("Where can you have a shower?", "in the bathroom", ["in the kitchen", "in the living room", "in the garage"], "Duş banyodadır."),
   ("“This is my grandparents' house.” Ne demektir?", "Bu, büyükannem ve büyükbabamın evi.", ["Bu, büyükbabamın arabası.", "Büyükannem evde.", "Bu ev büyük."], "grandparents' = büyükanne ve büyükbabanın (çoğul sahiplik)."),
   ("Which word describes a place with many people?", "crowded", ["quiet", "peaceful", "empty"], "crowded = kalabalık."),
   ("Our flat is on the fifth floor, so we use the ___.", "lift", ["roof", "balcony", "garden"], "Yukarı çıkmak için asansör."),
   ("Is there a dishwasher in your kitchen? — Yes, there ___.", "is", ["are", "does", "has"], "Yes, there is."),
   ("Bursa is ___ than Kars in winter. (warm)", "warmer", ["more warm", "warmest", "warmmer"], "warm → warmer."),
   ("“Gardırop” İngilizcede nedir?", "wardrobe", ["cupboard", "bookcase", "drawer"], "wardrobe = gardırop."),
 ]) + [comp_s, oda_s, sah_s, zit_s, dogru_s(SU, YS("Neighbourhood and city"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Read: “Town A has got 5,000 people. Town B has got 50,000 people.” Which sentence is correct?", "Town B is more crowded than Town A.", ["Town A is more crowded than Town B.", "Town A is bigger than Town B.", "Town B is quieter than Town A."], "50 000 > 5 000 → Town B daha kalabalık."),
   ("Find the mistake: “The art gallery is more better than the museum.”", "more better → better olmalı", ["art gallery → art galleries olmalı", "than → then olmalı", "museum → museums olmalı"], "better zaten karşılaştırmadır; more eklenmez."),
   ("Mum: “Where are my keys?” Dad: “They are on the table in the ___. Next to the plates.”", "dining room", ["bathroom", "garage", "bedroom"], "Tabakların yanındaki masa → yemek odası."),
   ("Choose the correct sentence about the pictures: A sofa (₺10 000) and an armchair (₺6 000).", "The sofa is more expensive than the armchair.", ["The armchair is more expensive than the sofa.", "The sofa is cheaper than the armchair.", "The sofa is expensiver than the armchair."], "10 000 > 6 000 → sofa daha pahalı."),
   ("Which description is correct for a traditional Safranbolu house?", "It is old, wooden and handmade.", ["It is modern, metal and plastic.", "It is a tall glass skyscraper.", "It is a flat with a lift."], "Safranbolu evleri eski, ahşap ve el yapımıdır."),
   ("— Whose bike is it? — It's ___ bike.", "my cousin's", ["my cousins", "my's cousin", "cousin my"], "Sahiplik: my cousin's bike."),
   ("A village is quiet. A city is noisy. Which is correct?", "A city is noisier than a village.", ["A village is noisier than a city.", "A city is quieter than a village.", "A city is more noisy than a village."], "noisy → noisier."),
   ("Which sentence is correct?", "There aren't any chairs in the kitchen, but there is a table.", ["There isn't any chairs in the kitchen, but there are a table.", "There aren't any chairs in the kitchen, but there are a table.", "There isn't any chairs in the kitchen, but there is a table."], "chairs → aren't; a table → is."),
   ("“The tower is taller than the castle.” Which sentence has the same meaning?", "The castle is shorter than the tower.", ["The castle is taller than the tower.", "The tower is shorter than the castle.", "The castle and the tower are the same."], "tall'un zıttı short: anlam korunur."),
   ("Your house has got a garden, a garage and no lift. What kind of house is it probably?", "a detached house", ["a flat", "an apartment block", "a hotel room"], "Bahçeli, garajlı, asansörsüz → müstakil ev."),
 ]) + [comp_s, tis_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
