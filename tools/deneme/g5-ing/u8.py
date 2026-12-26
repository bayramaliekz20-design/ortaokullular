# 5. sınıf İngilizce · Unit 8: Life in the Universe and Future
K = {}

# ---------------- K1 Planet Earth ----------------
V1 = [("continent", "kıta"), ("ocean", "okyanus"), ("desert", "çöl"), ("valley", "vadi"), ("lake", "göl"), ("island", "ada"), ("canyon", "kanyon"), ("coral reef", "mercan resifi"),
      ("sand dune", "kum tepesi"), ("climate", "iklim"), ("season", "mevsim"), ("temperature", "sıcaklık"), ("mountain", "dağ"), ("river", "nehir"), ("volcano", "yanardağ")]
YER = [("The Sahara is a hot", "desert"), ("The Pacific is the biggest", "ocean"), ("Asia is the largest", "continent"), ("The Nile is a very long", "river"), ("Everest is the highest", "mountain"),
       ("Van is the biggest ___ in Türkiye.", "lake"), ("Cyprus is an", "island"), ("Ihlara is a beautiful ___ in Cappadocia.", "valley")]
def yer_s(R):
    c, d = R.choice(YER)
    cumle = c if "___" in c else c + " ___."
    return q(cumle, d, sec(R, d, [x for _, x in YER if x != d]), f"{cumle.replace('___', d)}")
MEV = {"spring": "ilkbahar", "summer": "yaz", "autumn": "sonbahar", "winter": "kış"}
AYLAR = [("March", "spring"), ("April", "spring"), ("May", "spring"), ("June", "summer"), ("July", "summer"), ("August", "summer"), ("September", "autumn"), ("October", "autumn"), ("November", "autumn"), ("December", "winter"), ("January", "winter"), ("February", "winter")]
def mev_s(R):
    a, m = R.choice(AYLAR)
    return q(f"In Türkiye, {a} is in ___.", m, [x for x in MEV if x != m], f"{a} → {m} ({MEV[m]}).")
GEN = [("The sun ___ in the east.", "rises", ["rise", "is rising", "rised"], "Genel doğru → geniş zaman: rises."), ("The sun ___ in the west.", "sets", ["set", "is setting", "setting"], "Güneş batıdan batar: sets."),
       ("Water ___ at 100 °C.", "boils", ["boil", "is boil", "boiling"], "Genel doğru: boils."), ("The Earth ___ around the Sun.", "goes", ["go", "going", "is go"], "Dünya Güneş'in etrafında döner."),
       ("It ___ a lot in the Amazon rainforest.", "rains", ["rain", "raining", "is rain"], "it → rains."), ("Penguins ___ in Antarctica.", "live", ["lives", "living", "is live"], "Penguins (çoğul) → live."),
       ("The Moon ___ around the Earth.", "moves", ["move", "moving", "is move"], "The Moon → moves."), ("Rivers ___ into seas or oceans.", "flow", ["flows", "flowing", "is flow"], "Rivers → flow.")]
def gen_s(R):
    c, d, y, a = R.choice(GEN)
    return q(c, d, y, a)
S1 = [("A lake is bigger than an ocean.", False, "okyanus çok daha büyüktür"), ("“climate” iklim demektir.", True, ""), ("The sun sets in the west.", True, ""),
      ("There are seven continents on Earth.", True, ""), ("“island” ada demektir.", True, ""), ("The Sahara is a cold desert.", False, "sıcak bir çöldür"),
      ("“autumn” sonbahar demektir.", True, ""), ("The Pacific is the biggest ocean.", True, ""), ("Genel doğrular şimdiki zamanla anlatılır.", False, "geniş zamanla anlatılır"), ("Türkiye has got four seasons.", True, "")]
K1_K = L([
 ("How many seasons are there in Türkiye?", "four", ["two", "three", "five"], "Dört mevsim vardır."),
 ("Which one is a landform?", "mountain", ["summer", "climate", "temperature"], "mountain bir yer şeklidir."),
 ("“Dağ” İngilizcede nedir?", "mountain", ["valley", "river", "desert"], "mountain = dağ."),
])
K1_Z = L([
 ("Which sentence is a general fact?", "The Earth is round.", ["I am going to visit my aunt.", "She is reading now.", "We played football yesterday."], "Genel doğrular geniş zamanla söylenir."),
 ("It is very cold and it snows in ___.", "winter", ["summer", "spring", "autumn"], "Kışın kar yağar."),
 ("Which one is NOT a continent?", "Pacific", ["Asia", "Europe", "Africa"], "Pacific bir okyanustur."),
])
K1_C = L([
 ("Read: “This place is very hot and dry. There is a lot of sand. Camels live here. It rarely rains.” What is this place?", "a desert", ["an ocean", "a forest", "an island"], "Sıcak, kuru, kumlu, develer → çöl."),
 ("Find the mistake: “The sun rise in the east and set in the west.”", "rise → rises, set → sets olmalı", ["east → west olmalı", "in → on olmalı", "sun → suns olmalı"], "The sun (it) → rises, sets."),
 ("Temperature in Antalya: July 35 °C, January 12 °C. Which sentence is correct?", "Antalya is hotter in summer than in winter.", ["Antalya is colder in summer.", "January is hotter than July in Antalya.", "Antalya is the same in all seasons."], "35 °C > 12 °C."),
])
K[1] = {
 'kolay': uret(K1_K + [yer_s, mev_s, kelime_tr(V1, bol=(0, 8)), dogru_s(S1, DS("Planet Earth"))], 15, tavan=3),
 'zor': uret(K1_Z + [gen_s, mev_s, kelime_en(V1, bol=(8, None)), yer_s, dogru_s(S1, YS("Planet Earth"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [gen_s, oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Holiday plans with be going to ----------------
OZ = [("I", "am"), ("You", "are"), ("He", "is"), ("She", "is"), ("We", "are"), ("They", "are"), ("My parents", "are"), ("My sister", "is"), ("Our class", "is"), ("Deniz and Arda", "are")]
PLAN = [("visit", "my grandma in İzmir"), ("swim", "in the sea"), ("go", "sightseeing in Rome"), ("pack", "a suitcase tonight"), ("build", "a sandcastle"), ("explore", "the island"),
        ("collect", "seashells"), ("stay", "in a hotel"), ("travel", "by train"), ("visit", "Cappadocia")]
ZAMAN = ["next summer", "tomorrow", "next week", "this weekend", "in the summer holiday", "next month"]
def gt_s(R):
    o, b = R.choice(OZ); v, r = R.choice(PLAN); z = R.choice(ZAMAN)
    if "tonight" in r: z = ""
    d = f"{b} going to {v}"
    yan = {f"{b} going to {s3(v)}", f"{'is' if b != 'is' else 'are'} going to {v}", f"{b} going {v}", f"going to {v}", f"{b} go to {v}"}
    yan.discard(d)
    return q(f"{o} ___ {r} {z}.".replace("  ", " ").replace(" .", "."), d, R.sample(sorted(yan), 3), f"be going to: {o} + {b} going to + yalın fiil ({v}).")
def gt2_s(R):
    o, b = R.choice(OZ); v, r = R.choice(PLAN)
    neg = {"am": "'m not", "is": "isn't", "are": "aren't"}[b]
    d = f"{o} {'am not' if b == 'am' else neg} going to {v} {r}."
    if o == "I": d = f"I'm not going to {v} {r}."
    yan = [f"{o} {'don' + chr(39) + 't' if b != 'is' else 'doesn' + chr(39) + 't'} going to {v} {r}.", f"{o} {b} not going {v} {r}.", f"{o} {b} going not to {v} {r}."]
    return q(f"Hangisi “{o} {b} going to {v} {r}.” cümlesinin olumsuzudur?", d, yan, f"Olumsuz: {o} + {b} not ({neg}) + going to + yalın fiil.")
TV = [("next summer", "Gelecek (plan)"), ("tomorrow", "Gelecek (plan)"), ("next week", "Gelecek (plan)"), ("every day", "Geniş zaman (alışkanlık)"), ("usually", "Geniş zaman (alışkanlık)"),
      ("now", "Şimdiki zaman"), ("at the moment", "Şimdiki zaman"), ("on Sundays", "Geniş zaman (alışkanlık)"), ("next year", "Gelecek (plan)"), ("Look!", "Şimdiki zaman")]
def tv_s(R):
    z, t = R.choice(TV)
    return q(f"“{z}” ifadesi hangi zamanı gösterir?", t, [x for x in ["Gelecek (plan)", "Geniş zaman (alışkanlık)", "Şimdiki zaman", "Geçmiş zaman"] if x != t], f"{z} → {t}.")
V2 = [("pack a suitcase", "bavul hazırlamak"), ("go sightseeing", "gezip görmek"), ("seaside", "deniz kenarı"), ("amusement park", "lunapark"), ("build a sandcastle", "kumdan kale yapmak"),
      ("collect seashells", "deniz kabuğu toplamak"), ("book a hotel", "otel ayırtmak"), ("sunbathe", "güneşlenmek"), ("passport", "pasaport"), ("ticket", "bilet"), ("souvenir", "hediyelik eşya"), ("tent", "çadır")]
S2 = [("“be going to” plan ve niyet bildirir.", True, ""), ("“She are going to swim.” doğrudur.", False, "doğrusu She is going to swim."), ("“next summer” gelecek zamanı gösterir.", True, ""),
      ("be going to'dan sonra fiil yalın gelir.", True, ""), ("“They is going to travel.” doğrudur.", False, "doğrusu They are going to travel."), ("“tomorrow” yarın demektir.", True, ""),
      ("“amusement park” lunapark demektir.", True, ""), ("“I going to visit my aunt.” doğrudur.", False, "am eksik: I am going to visit"), ("“pack a suitcase” bavul hazırlamak demektir.", True, ""),
      ("“yesterday” gelecek zamanı gösterir.", False, "geçmişi gösterir")]
K2_K = L([
 ("I'm going to ___ my grandparents next week.", "visit", ["visits", "visiting", "visited"], "going to + yalın fiil."),
 ("Which one is a future time expression?", "next year", ["yesterday", "last week", "every day"], "next year = gelecek yıl."),
 ("“Lunapark” İngilizcede nedir?", "amusement park", ["car park", "national park", "playground"], "amusement park = lunapark."),
])
K2_Z = L([
 ("Which sentence talks about a future plan?", "We are going to camp near the lake next weekend.", ["We camp near the lake every summer.", "We are camping near the lake now.", "We camped near the lake last year."], "going to + gelecek zaman ifadesi."),
 ("Are you going to stay at a hotel? — Yes, I ___.", "am", ["do", "is", "going"], "Are you …? → Yes, I am."),
 ("Kerem is going to travel abroad. He needs a ___.", "passport", ["sandcastle", "seashell", "tent"], "Yurt dışı için pasaport gerekir."),
])
K2_C = L([
 ("Read Zeynep's plan: “Monday – Fly to Antalya. Tuesday – Visit the old town. Wednesday – Swim and sunbathe.” Which sentence is true?", "Zeynep is going to visit the old town on Tuesday.", ["Zeynep is going to swim on Monday.", "Zeynep is going to fly to Antalya on Wednesday.", "Zeynep is going to sunbathe on Tuesday."], "Salı → eski şehir gezisi."),
 ("Find the mistake: “My brother and I is going to build a big sandcastle tomorrow.”", "is → are olmalı", ["build → builds olmalı", "tomorrow → yesterday olmalı", "going → go olmalı"], "My brother and I (biz) → are."),
 ("— What ___ you going to do this summer? — I'm going to ___ English at a summer school.", "are / learn", ["do / learn", "are / learning", "is / learns"], "What are you going to do? → I'm going to + yalın fiil."),
])
K[2] = {
 'kolay': uret(K2_K + [gt_s, tv_s, kelime_tr(V2, bol=(0, 6)), dogru_s(S2, DS("Holiday plans"))], 15, tavan=3),
 'zor': uret(K2_Z + [gt_s, gt2_s, kelime_en(V2, bol=(6, None)), tv_s, dogru_s(S2, YS("be going to"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [gt2_s, gt_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Which one is a season?", "spring", ["Sahara", "ocean", "island"], "spring = ilkbahar."),
   ("“Kıta” İngilizcede nedir?", "continent", ["country", "ocean", "island"], "continent = kıta."),
   ("My parents ___ going to buy a new tent next month.", "are", ["is", "am", "be"], "We → are."),
   ("It is very hot in ___.", "summer", ["winter", "autumn", "spring"], "Yazın çok sıcaktır."),
   ("“tomorrow” ne demektir?", "yarın", ["dün", "bugün", "her gün"], "tomorrow = yarın."),
   ("Which place has got a lot of water?", "ocean", ["desert", "sand dune", "canyon"], "Okyanusta çok su vardır."),
   ("She is going to ___ a sandcastle.", "build", ["builds", "building", "built"], "going to + yalın fiil."),
   ("“Yanardağ” İngilizcede nedir?", "volcano", ["valley", "canyon", "island"], "volcano = yanardağ."),
   ("Leaves fall from the trees in ___.", "autumn", ["summer", "spring", "winter"], "Sonbaharda yapraklar düşer."),
   ("Which one do we need on a camping holiday?", "a tent", ["a passport for school", "a smartboard", "a fridge"], "Kampta çadır gerekir."),
   ("I ___ going to pack my suitcase.", "am", ["is", "are", "be"], "I → am."),
   ("“Ada” İngilizcede nedir?", "island", ["lake", "river", "valley"], "island = ada."),
   ("Which time expression shows the future?", "next week", ["last week", "every week", "yesterday"], "next week = gelecek hafta."),
 ]) + [yer_s, gt_s, dogru_s(SU, DS("Life in the universe"))], 20, tavan=3),
 'zor': uret(L([
   ("Which sentence is NOT correct?", "They is going to explore the island.", ["They are going to explore the island.", "He is going to explore the island.", "I am going to explore the island."], "They → are."),
   ("The Amazon is a big ___ in South America. It is full of trees and animals.", "rainforest", ["desert", "ocean", "island"], "Amazon yağmur ormanıdır."),
   ("Is your family going to travel by plane? — No, they ___. They are going to travel by bus.", "aren't", ["don't", "isn't", "doesn't"], "Are they…? → No, they aren't."),
   ("“Climate” ile “weather” arasındaki fark hangisidir?", "Climate uzun süreli genel hava durumu, weather günlük hava durumudur.", ["İkisi aynı anlamdadır.", "Climate günlük, weather yıllıktır.", "Climate sadece kışı anlatır."], "climate = iklim; weather = hava durumu."),
   ("What are you going to buy at the gift shop? — I'm going to buy some ___.", "souvenirs", ["passports", "tents", "volcanoes"], "Hediyelik eşya → souvenirs."),
   ("Which sentence is a general fact?", "Water freezes at 0 °C.", ["I'm going to swim tomorrow.", "She is swimming now.", "We are going to camp."], "Genel doğru → geniş zaman."),
   ("Which season comes after winter?", "spring", ["summer", "autumn", "winter"], "Kıştan sonra ilkbahar gelir."),
   ("My cousins are going ___ an amusement park this weekend.", "to visit", ["visit", "visiting", "visits"], "going to + yalın fiil: going to visit."),
   ("“Kum tepesi” İngilizcede nedir?", "sand dune", ["sandcastle", "seashell", "coral reef"], "sand dune = kum tepesi."),
   ("The Earth ___ around the Sun once a year.", "goes", ["go", "is going to", "going"], "Genel doğru: goes."),
 ]) + [gt2_s, mev_s, tv_s, gen_s, dogru_s(SU, YS("Life in the universe"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Read: “Next summer, my family and I are going to visit Muğla. We are going to stay in a hotel near the sea. My dad is going to go fishing and my sister is going to collect seashells.” Who is going to collect seashells?", "the sister", ["the dad", "the writer", "the mother"], "my sister is going to collect seashells."),
   ("Find the mistake: “We are going to visiting the museum tomorrow.”", "visiting → visit olmalı", ["are → is olmalı", "tomorrow → yesterday olmalı", "museum → museums olmalı"], "going to + yalın fiil."),
   ("Which sentence uses the right tense for each part?", "The sun rises at 6 a.m., so we are going to wake up early tomorrow.", ["The sun is going to rise at 6 a.m., so we wake up early yesterday.", "The sun rise at 6 a.m., so we are going to woke up early.", "The sun rises at 6 a.m., so we waking up early tomorrow."], "Genel doğru → rises; plan → are going to wake up."),
   ("Ali's plan: “I'm not going to stay at home this summer. I'm going to join a summer camp.” Which is true?", "Ali is going to go to a summer camp.", ["Ali is going to stay at home.", "Ali isn't going to do anything.", "Ali is at a summer camp now."], "join a summer camp = yaz kampına katılmak."),
   ("Which landform is described? “It is a deep valley with steep sides. A river usually flows through it.”", "a canyon", ["an island", "a desert", "a lake"], "Derin, dik yamaçlı vadi → kanyon."),
   ("— ___ is she going to travel? — By train.", "How", ["What", "Who", "When"], "Nasıl (araçla) → How."),
   ("Which question and answer match?", "— When are you going to fly to London? — Next Friday.", ["— When are you going to fly to London? — By plane.", "— Where are you going to fly? — Next Friday.", "— Who are you going to fly with? — To London."], "When → zaman."),
   ("Temperatures: Erzurum –15 °C, İzmir 10 °C, Antalya 14 °C in January. Which is correct?", "Erzurum is the coldest city.", ["Antalya is the coldest city.", "İzmir is warmer than Antalya.", "Erzurum is warmer than İzmir."], "–15 °C en soğuktur."),
   ("Deniz: “I've got my ticket and I've packed my suitcase.” What is Deniz probably going to do?", "He is going to go on a trip.", ["He is going to sleep at home all day.", "He is going to cook dinner.", "He is going to clean the classroom."], "Bilet + bavul → yolculuk."),
   ("Which group has only future time expressions?", "tomorrow, next week, next summer", ["yesterday, today, tomorrow", "every day, next week, now", "last year, next year, now"], "Hepsi gelecek zaman ifadesi."),
 ]) + [gt_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
