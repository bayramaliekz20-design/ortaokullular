# 5. sınıf İngilizce · Unit 7: Life in Nature
K = {}

# ---------------- K1 Wild animals and abilities ----------------
HAB = {"savanna": ["lion", "zebra", "giraffe", "cheetah", "elephant"], "jungle": ["monkey", "gorilla", "parrot", "tiger"], "forest": ["bear", "wolf", "deer", "squirrel"],
       "ocean": ["whale", "shark", "seal", "dolphin", "octopus"], "desert": ["camel", "scorpion"], "the North and South Poles (ice)": ["penguin", "polar bear"]}
def hab_s(R):
    h = R.choice(list(HAB)); a = R.choice(HAB[h])
    return q(f"Where do {a}s live?" if not a.endswith(("s", "sh")) else f"Where do {a}es live?", f"in the {h}" if not h.startswith("the") else f"at {h}", sec(R, f"in the {h}" if not h.startswith("the") else f"at {h}", [f"in the {x}" if not x.startswith("the") else f"at {x}" for x in HAB if x != h]), f"{a} → {h}.")
GRUP = {"Mammal (memeli)": ["whale", "monkey", "lion", "dolphin", "bat", "elephant"], "Bird (kuş)": ["eagle", "parrot", "penguin", "owl", "ostrich"],
        "Reptile (sürüngen)": ["crocodile", "snake", "turtle", "lizard"], "Insect (böcek)": ["bee", "butterfly", "ant", "ladybird"]}
YET = [("Eagles", "fly", True), ("Penguins", "fly", False), ("Penguins", "swim", True), ("Fish", "walk", False), ("Monkeys", "climb trees", True), ("Cheetahs", "run fast", True),
       ("Snakes", "walk", False), ("Kangaroos", "jump", True), ("Elephants", "fly", False), ("Dolphins", "swim", True), ("Ostriches", "fly", False), ("Parrots", "talk", True), ("Turtles", "run fast", False), ("Frogs", "jump", True)]
def can_s(R):
    a, v, c = R.choice(YET); d = "can" if c else "can't"
    return q(f"{a} ___ {v}.", d, ["can't" if c else "can", "cans", "are"], f"{a} {d} {v}. Can/can't yetenek bildirir; özneye göre değişmez.")
def can2_s(R):
    a, v, c = R.choice(YET)
    d = f"Yes, they can." if c else "No, they can't."
    return q(f"Can {a.lower()} {v}?", d, ["No, they can't." if c else "Yes, they can.", "Yes, they do.", "No, they aren't."], f"{a} {'can' if c else 'cannot'} {v}.")
V1 = [("whale", "balina"), ("monkey", "maymun"), ("giraffe", "zürafa"), ("crocodile", "timsah"), ("eagle", "kartal"), ("penguin", "penguen"), ("wing", "kanat"), ("tail", "kuyruk"),
      ("fur", "kürk"), ("paw", "pati"), ("tusk", "fildişi"), ("habitat", "yaşam alanı"), ("wild", "vahşi"), ("reptile", "sürüngen")]
S1 = [("Penguenlerin kanatları vardır ama uçamazlar.", True, ""), ("“can”den sonra fiil -s alır: can swims.", False, "can'den sonra fiil yalın gelir"), ("A crocodile is a reptile.", True, ""),
      ("Whales live in the desert.", False, "okyanusta yaşar"), ("“tail” kuyruk demektir.", True, ""), ("Monkeys can climb trees.", True, ""), ("Giraffes can fly.", False, "zürafalar uçamaz"),
      ("A whale is a mammal.", True, ""), ("“wing” kanat demektir.", True, ""), ("A bee is a bird.", False, "arı bir böcektir (insect)")]
K1_K = L([
 ("Which animal can fly high in the sky?", "eagle", ["elephant", "crocodile", "camel"], "Kartal yükseklerde uçabilir."),
 ("Which animal has got a long neck?", "giraffe", ["penguin", "snake", "monkey"], "Zürafanın boynu uzundur."),
 ("“Timsah” İngilizcede nedir?", "crocodile", ["camel", "turtle", "lizard"], "crocodile = timsah."),
])
K1_Z = L([
 ("Which sentence is grammatically correct?", "Dolphins can swim very fast.", ["Dolphins can swims very fast.", "Dolphins cans swim very fast.", "Dolphins can to swim very fast."], "can + yalın fiil."),
 ("Birds ___ travel long distances to find warmer places in winter.", "must", ["mustn't", "can't", "don't"], "Must zorunluluk bildirir."),
 ("Which animal is NOT a mammal?", "crocodile", ["whale", "monkey", "bat"], "Timsah sürüngendir."),
])
K1_C = L([
 ("Read: “This animal lives in the ocean. It is very big. It can't walk but it can swim. It is a mammal, not a fish.” What is it?", "a whale", ["a shark", "a penguin", "a crocodile"], "Okyanusta yaşayan dev memeli → balina."),
 ("Find the mistake: “Penguins can flies but they can't swim.”", "flies → fly olmalı ve anlam ters: Penguins can't fly but they can swim.", ["can't → cans't olmalı", "they → it olmalı", "Penguins → Penguin olmalı"], "can + yalın fiil; ayrıca penguenler uçamaz, yüzer."),
 ("Which animal matches the description: “It has got black and white stripes. It lives in the savanna. It eats grass.”", "a zebra", ["a tiger", "a penguin", "a panda"], "Siyah-beyaz çizgili, savanada yaşayan otçul → zebra."),
])
K[1] = {
 'kolay': uret(K1_K + [hab_s, can_s, kelime_tr(V1, bol=(0, 7)), dogru_s(S1, DS("Wild animals"))], 15, tavan=3),
 'zor': uret(K1_Z + [can2_s, grup_s(GRUP, ["“{x}” hangi hayvan grubuna girer?"], "{x} → {g}.", ekstra=["Fish (balık)"]), kelime_en(V1, bol=(7, None)), hab_s, dogru_s(S1, YS("Wild animals"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [can2_s, grup_hangi_s(GRUP, ["Which animal is NOT a {g}?"], degil=True), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Comparing animals ----------------
HSIF = ["fast", "slow", "heavy", "dangerous", "big", "small", "strong", "tall", "intelligent", "furry", "good", "bad", "scary", "long", "quick", "huge"]
HCIFT = [("A cheetah", "a turtle", ["fast", "quick"]), ("A snail", "a rabbit", ["slow"]), ("An elephant", "a horse", ["heavy", "big", "strong"]), ("A shark", "a dolphin", ["dangerous", "scary"]),
         ("A giraffe", "a zebra", ["tall"]), ("A mouse", "a cat", ["small"]), ("A dolphin", "a fish", ["intelligent", "big"]), ("A bear", "a snake", ["furry", "heavy"]), ("A snake", "a worm", ["long", "dangerous"]), ("A whale", "a shark", ["huge", "heavy", "big"])]
def hcomp_s(R):
    x, y, ls = R.choice(HCIFT); a = R.choice(ls); d = comp(a) + " than"
    yan = [c + " than" for c in comp_yanlis(a) if c != comp(a)]
    return q(f"{x} is ___ {y}. ({a})", d, R.sample(yan, 3), f"{a} → {comp(a)} than.")
ENU = [("The blue whale is ___ animal in the world. (big)", "big", "the biggest"), ("The cheetah is ___ land animal. (fast)", "fast", "the fastest"),
       ("The giraffe is ___ animal in the world. (tall)", "tall", "the tallest"), ("The snail is one of ___ animals. (slow)", "slow", "the slowest"),
       ("The box jellyfish is one of ___ sea animals. (dangerous)", "dangerous", "the most dangerous"), ("The elephant is ___ land animal. (heavy)", "heavy", "the heaviest"),
       ("The lion is ___ animal in the savanna. (strong)", "strong", "the strongest"), ("Dolphins are among ___ animals. (intelligent)", "intelligent", "the most intelligent"),
       ("This is ___ zoo in our city. It has got lots of animals. (good)", "good", "the best"), ("The anaconda is one of ___ snakes. (long)", "long", "the longest")]
def sup_s(R):
    c, a, d = R.choice(ENU)
    yan = {"the " + a + "est", "the more " + a, "most " + a, comp(a), "the " + comp(a), "the most " + a, "the " + a + a[-1] + "est"} - {d}
    return q(c, d, R.sample(sorted(yan), 3), f"En üstünlük: {a} → {d}. Sıfattan önce the gelir.")
def sup2_s(R):
    a = R.choice(HSIF); d = sup(a)
    yan = {"the " + comp(a), "most " + a, "the " + a + "est" if a not in UZUN else "the " + a + "est", "the more " + a, comp(a), "the most " + a} - {d}
    return q(f"“{a}” sıfatının en üstünlük (superlative) hâli hangisidir?", d, R.sample(sorted(yan), 3), f"{a} → {comp(a)} → {d}.")
V2 = [("huge", "devasa"), ("furry", "tüylü"), ("scary", "korkutucu"), ("strong", "güçlü"), ("slow", "yavaş"), ("heavy", "ağır"), ("hunt", "avlanmak"), ("attack", "saldırmak"),
      ("survive", "hayatta kalmak"), ("swing", "sallanmak"), ("dangerous", "tehlikeli"), ("intelligent", "zeki")]
S2 = [("“good” kelimesinin superlative hâli “the best”tir.", True, ""), ("“heavy” sıfatının karşılaştırması “heavyer”dır.", False, "doğrusu heavier"), ("En üstünlükte sıfattan önce “the” gelir.", True, ""),
      ("The blue whale is the biggest animal in the world.", True, ""), ("A snail is faster than a rabbit.", False, "salyangoz tavşandan yavaştır"), ("“furry” tüylü demektir.", True, ""),
      ("“dangerous” sıfatının superlative hâli “the most dangerous”tır.", True, ""), ("“the bigest” doğru bir yazımdır.", False, "doğrusu the biggest"), ("Cheetahs are the fastest land animals.", True, ""),
      ("“bad” sıfatının superlative hâli “the baddest”tır.", False, "doğrusu the worst")]
K2_K = L([
 ("A cat is small. A mouse is ___.", "smaller", ["smallest", "more small", "smaler"], "small → smaller."),
 ("Which animal is the biggest?", "whale", ["rabbit", "cat", "monkey"], "Balina en büyük hayvandır."),
 ("“Tehlikeli” İngilizcede nedir?", "dangerous", ["delicious", "different", "difficult"], "dangerous = tehlikeli."),
])
K2_Z = L([
 ("Which sentence is correct about the animals? (Elephant: 6000 kg, Hippo: 1500 kg, Lion: 190 kg)", "The elephant is the heaviest.", ["The lion is the heaviest.", "The hippo is heavier than the elephant.", "The lion is heavier than the hippo."], "6000 kg en ağırdır."),
 ("Sharks are ___ than goldfish. (dangerous)", "more dangerous", ["dangerouser", "most dangerous", "the most dangerous"], "Uzun sıfat → more dangerous."),
 ("Which word is the superlative form?", "the slowest", ["slower", "slow", "more slow"], "the + -est → superlative."),
])
K2_C = L([
 ("Speeds: cheetah 110 km/h, horse 70 km/h, rabbit 55 km/h. Which sentence is NOT true?", "The rabbit is faster than the horse.", ["The cheetah is the fastest.", "The horse is faster than the rabbit.", "The rabbit is the slowest of the three."], "55 < 70 → tavşan attan yavaştır."),
 ("Find the mistake: “The lion is the most strong animal in the savanna.”", "the most strong → the strongest olmalı", ["lion → lions olmalı", "in → on olmalı", "the savanna → a savanna olmalı"], "Kısa sıfat → the strongest."),
 ("Which pair is correct?", "good – better – the best", ["good – gooder – the goodest", "good – better – the most good", "good – more good – the best"], "good düzensizdir."),
])
K[2] = {
 'kolay': uret(K2_K + [hcomp_s, sup2_s, kelime_tr(V2, bol=(0, 6)), dogru_s(S2, DS("Comparing animals"))], 15, tavan=3),
 'zor': uret(K2_Z + [sup_s, hcomp_s, kelime_en(V2, bol=(6, None)), sup2_s, dogru_s(S2, YS("Comparing animals"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [sup_s, hcomp_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Which animal lives in the jungle?", "gorilla", ["camel", "polar bear", "seal"], "Goril ormanda (jungle) yaşar."),
   ("Fish ___ swim.", "can", ["can't", "cans", "are"], "Balıklar yüzebilir."),
   ("“Kanat” İngilizcede nedir?", "wing", ["tail", "paw", "fur"], "wing = kanat."),
   ("A lion is ___ than a cat.", "bigger", ["biger", "more big", "biggest"], "big → bigger."),
   ("Which one is an insect?", "butterfly", ["eagle", "snake", "whale"], "Kelebek bir böcektir."),
   ("Penguins can't fly, but they can ___.", "swim", ["climb trees", "talk", "jump high"], "Penguenler yüzebilir."),
   ("“strong” ne demektir?", "güçlü", ["zayıf", "yavaş", "küçük"], "strong = güçlü."),
   ("Which animal can live for days without water in the desert?", "camel", ["seal", "penguin", "dolphin"], "Develer çölde susuz günlerce yaşayabilir."),
   ("The cheetah is ___ land animal.", "the fastest", ["the faster", "fastest", "the most fast"], "the fastest."),
   ("Which animal has got a trunk?", "elephant", ["giraffe", "zebra", "lion"], "Fil hortumludur."),
   ("“Kuyruk” İngilizcede nedir?", "tail", ["wing", "paw", "neck"], "tail = kuyruk."),
   ("Can snakes walk? — No, they ___.", "can't", ["can", "don't", "aren't"], "Yılanlar yürüyemez."),
   ("Which animal is a bird?", "owl", ["bat", "bee", "frog"], "Baykuş bir kuştur."),
 ]) + [can_s, hab_s, dogru_s(SU, DS("Life in nature"))], 20, tavan=3),
 'zor': uret(L([
   ("Which sentence is NOT correct?", "Kangaroos can jumps very high.", ["Kangaroos can jump very high.", "Monkeys can climb trees.", "Eagles can fly."], "can + yalın fiil."),
   ("A tortoise is ___ than a dog. (slow)", "slower", ["more slow", "slowest", "the slower"], "slow → slower."),
   ("Polar bears live at the North Pole. They have got thick ___ to keep warm.", "fur", ["wings", "tusks", "feathers"], "Kalın kürk sıcak tutar."),
   ("Which animal is a reptile?", "turtle", ["dolphin", "parrot", "ant"], "Kaplumbağa sürüngendir."),
   ("“The most intelligent” hangi sıfatın en üstünlük hâlidir?", "intelligent", ["intelligence", "intelligently", "intelligenter"], "intelligent → the most intelligent."),
   ("Tigers ___ in the jungle. They catch other animals.", "hunt", ["swing", "survive", "fly"], "hunt = avlanmak."),
   ("Which animal can swing from tree to tree?", "monkey", ["camel", "penguin", "turtle"], "Maymunlar ağaçtan ağaca sallanır."),
   ("The Nile crocodile is one of ___ animals in Africa. (dangerous)", "the most dangerous", ["the dangerousest", "more dangerous", "most dangerouser"], "Uzun sıfat → the most dangerous."),
   ("“Hayatta kalmak” İngilizcede nedir?", "survive", ["swing", "hunt", "attack"], "survive = hayatta kalmak."),
   ("Which question is correct?", "Can whales breathe air?", ["Do whales can breathe air?", "Can whales breathes air?", "Are whales can breathe air?"], "Can + özne + yalın fiil?"),
 ]) + [hcomp_s, sup2_s, can2_s, grup_s(GRUP, ["“{x}” is a …"], "{x} → {g}.", ekstra=["Fish (balık)"]), dogru_s(SU, YS("Life in nature"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Read: “I am a bird but I can't fly. I am the biggest bird in the world. I can run very fast.” What am I?", "an ostrich", ["a penguin", "an eagle", "a parrot"], "Uçamayan, en büyük ve hızlı koşan kuş → devekuşu."),
   ("Heights: giraffe 5 m, elephant 3 m, horse 1.6 m. Which sentence is correct?", "The elephant is taller than the horse but shorter than the giraffe.", ["The horse is the tallest.", "The elephant is the tallest.", "The giraffe is shorter than the elephant."], "5 > 3 > 1,6."),
   ("Find the mistake: “Dolphins are more intelligenter than many other animals.”", "more intelligenter → more intelligent olmalı", ["Dolphins → Dolphin olmalı", "than → then olmalı", "many → much olmalı"], "Uzun sıfata hem more hem -er eklenmez."),
   ("Which description matches a bat?", "It is a mammal and it can fly at night.", ["It is a bird and it can't fly.", "It is a reptile and lives in the ocean.", "It is an insect and makes honey."], "Yarasa uçabilen bir memelidir."),
   ("Choose the correct order from the smallest to the biggest.", "ant – rabbit – horse – whale", ["whale – horse – rabbit – ant", "rabbit – ant – whale – horse", "ant – whale – rabbit – horse"], "Karınca < tavşan < at < balina."),
   ("Teacher: “Which animal is the slowest: a snail, a turtle or a cat?” Student: “___”", "The snail is the slowest.", ["The cat is the slowest.", "The turtle is slower than the snail, so it is the slowest.", "The snail is the fastest."], "Salyangoz en yavaşıdır."),
   ("Birds ___ fly south in autumn because it ___ very cold in the north.", "must / gets", ["can't / get", "mustn't / gets", "must / get"], "must + yalın; it → gets."),
   ("Which sentence uses both comparative and superlative correctly?", "A horse is faster than a dog, but the cheetah is the fastest.", ["A horse is the faster than a dog, but the cheetah is fastest.", "A horse is more fast than a dog, but the cheetah is the most fast.", "A horse is fastest than a dog, but the cheetah is faster."], "faster than / the fastest."),
   ("Which animal does NOT live in the ocean?", "camel", ["octopus", "seal", "shark"], "Deve çölde yaşar."),
   ("“Eagles can see better than people.” Bu cümlede hangi bilgi verilmektedir?", "Kartalların insanlardan daha iyi gördüğü", ["Kartalların insanlardan daha kötü gördüğü", "İnsanların en iyi gören canlı olduğu", "Kartalların göremediği"], "better = daha iyi."),
 ]) + [sup_s, can2_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
