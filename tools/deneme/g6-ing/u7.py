# 6. sınıf İngilizce · Unit 7: Life in Nature
K = {}

# ---------------- K1 Activities in nature and irregular past ----------------
V1 = [("hiking", "doğa yürüyüşü"), ("rafting", "rafting"), ("sailing", "yelken"), ("climbing", "tırmanış"), ("camping", "kamp yapma"), ("skiing", "kayak"), ("picking fruit", "meyve toplama"),
      ("fishing", "balık tutma"), ("canoeing", "kano"), ("tent", "çadır"), ("waterfall", "şelale"), ("valley", "vadi"), ("cave", "mağara"), ("hill", "tepe"), ("campfire", "kamp ateşi"), ("sleeping bag", "uyku tulumu")]
ETK = [("We put up our ___ near the lake and slept in it.", "tent"), ("In winter we go ___ on Uludağ.", "skiing"), ("We walked for six hours in the mountains. ___ is my favourite activity.", "Hiking"),
       ("The boat moved with the wind. We went ___ on the sea.", "sailing"), ("We went ___ in the river with a rubber boat.", "rafting"), ("We sat around the ___ and sang songs at night.", "campfire"),
       ("My grandpa caught three fish. He loves ___.", "fishing"), ("We went inside a dark ___ with our torches.", "cave"), ("The water was falling from the rocks. The ___ was amazing.", "waterfall")]
DUZ = ["go", "see", "make", "take", "swim", "ride", "eat", "have", "buy", "drink", "come", "catch", "sleep", "run", "write", "find", "fly", "get", "build", "sing", "give"]
def irr_s(R):
    v = R.choice(DUZ)
    if ('ir', v) in KUL: raise Atla
    KUL.add(('ir', v)); d = past(v)
    yan = sorted({v + "ed", v + "d" if not v.endswith("e") else v + "ed", d + "ed", v, v + "s"} - {d})
    return q(f"What is the past form of “{v}”?", d, R.sample(yan, 3), f"Düzensiz fiil: {v} → {d} (-ed almaz).")
def irr2_s(R):
    v = R.choice(DUZ)
    if ('ir2', v) in KUL: raise Atla
    KUL.add(('ir2', v)); d = past(v)
    return q(f"“{d}” is the past form of which verb?", v, sec(R, v, [x for x in DUZ if x != v]), f"{v} → {d}.")
IPC = [("Last summer we ___ to the mountains. (go)", "went"), ("We ___ a beautiful waterfall in the valley. (see)", "saw"), ("My dad ___ a campfire at night. (make)", "made"),
       ("I ___ a lot of photos of the lake. (take)", "took"), ("The children ___ in the river. (swim)", "swam"), ("We ___ our bikes along the river. (ride)", "rode"),
       ("We ___ sandwiches under a big tree. (eat)", "ate"), ("My brother ___ two big fish. (catch)", "caught"), ("We ___ in a tent for three nights. (sleep)", "slept"),
       ("We ___ some apples from a farm. (buy)", "bought"), ("Ali ___ fast to the top of the hill. (run)", "ran"), ("I ___ a postcard to my grandma. (write)", "wrote"),
       ("We ___ a small cave in the forest. (find)", "found"), ("The birds ___ over the lake. (fly)", "flew")]
def ipc_s(R):
    i = R.randrange(len(IPC))
    if ('ipc', i) in KUL: raise Atla
    KUL.add(('ipc', i)); c, d = IPC[i]; v = c[c.rindex("(") + 1:-1]
    yan = sorted({v + "ed", v, d + "ed", s3(v), "did " + v} - {d})
    return q(c, d, R.sample(yan, 3), f"Geçmiş zaman, düzensiz fiil: {v} → {d}.")
S1 = [("“go” fiilinin geçmiş hâli “went”tir.", True, ""), ("Düzensiz fiiller geçmişte -ed alır.", False, "-ed almaz: go → went"), ("“hiking” doğa yürüyüşü demektir.", True, ""),
      ("“sailing” yelken demektir.", True, ""), ("“catch” fiilinin geçmiş hâli “catched”tir.", False, "doğrusu caught"), ("“see” fiilinin geçmiş hâli “saw”dur.", True, ""),
      ("“tent” çadır demektir.", True, ""), ("“swim” fiilinin geçmiş hâli “swimmed”dir.", False, "doğrusu swam"), ("“cave” mağara demektir.", True, ""), ("“eat” fiilinin geçmiş hâli “ate”tir.", True, ""),
      ("“skiing” kızak demektir.", False, "kayak demektir")]
K1_K = L([("Which word means “çadır”?", "tent", ["cave", "hill", "valley"], "tent = çadır."),
          ("Yesterday we ___ to the lake. (go)", "went", ["goed", "go", "gone"], "go → went.")])
K1_Z = L([("You need snow and a mountain for this activity. What is it?", "skiing", ["sailing", "rafting", "fishing"], "Kayak için kar ve dağ gerekir."),
          ("Choose the correct sentence.", "We saw a big bear in the forest.", ["We seed a big bear in the forest.", "We see a big bear yesterday.", "We sawed a big bear in the forest."], "see → saw.")])
K1_C = L([("Read: “Last weekend Deniz and her family went camping near a lake. On Saturday they swam and went fishing. On Sunday they climbed a hill and saw a waterfall.” What did they do on Sunday?", "They climbed a hill and saw a waterfall.", ["They swam in the lake.", "They went fishing.", "They went skiing."], "On Sunday they climbed a hill and saw a waterfall."),
          ("Find the mistake: “Last summer we goed rafting and we ate fish by the river.”", "goed → went olmalı", ["ate → eated olmalı", "by → in olmalı", "Last → Next olmalı"], "go düzensizdir: went.")])
K[1] = {
 'kolay': uret(K1_K + [irr_s, kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), bs(ETK, [w for w, _ in V1] + ["Hiking"], 'etk'), dogru_s(S1, DS("Nature and irregular past"))], 15, tavan=3),
 'zor': uret(K1_Z + [irr_s, irr2_s, ipc_s, bs(ETK, [w for w, _ in V1] + ["Hiking"], 'etk'), kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Nature and irregular past"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [ipc_s, irr2_s, oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None))], 15, tavan=4),
}

# ---------------- K2 Environmental problems and solutions ----------------
V2 = [("pollution", "kirlilik"), ("rubbish", "çöp"), ("smoke", "duman"), ("destroy", "yok etmek"), ("protect", "korumak"), ("recycle", "geri dönüştürmek"), ("reduce", "azaltmak"),
      ("reuse", "yeniden kullanmak"), ("prevent", "önlemek"), ("waste", "israf etmek, atık"), ("endangered", "nesli tehlikede"), ("plastic", "plastik"), ("wildlife", "yaban hayatı"), ("climate", "iklim")]
CZ = {"helps the environment": ["recycling paper and glass", "turning off the lights", "planting trees", "using public transport", "taking short showers", "using cloth bags"],
      "harms the environment": ["throwing rubbish on the ground", "wasting water", "cutting down forests", "using too many plastic bags", "leaving the lights on", "burning rubbish"]}
MM = [("You ___ throw rubbish into the sea. It's forbidden.", "mustn't", "mustn't = yasak"), ("We ___ protect endangered animals.", "must", "must = zorunluluk / güçlü öneri"),
      ("Factories ___ stop polluting rivers. It's the law.", "have to", "have to = kural, dış zorunluluk"), ("You ___ bring your own bag, but it is a good idea.", "don't have to", "don't have to = gerek yok"),
      ("Visitors ___ feed the animals in the national park. It's against the rules.", "mustn't", "mustn't = yasak"), ("My sister ___ recycle the bottles at her school. It's a school rule.", "has to", "he/she → has to"),
      ("It's sunny today. We ___ use the lights in the classroom.", "don't have to", "Gerek yok → don't have to"), ("We ___ save water. There isn't much rain this year.", "must", "must = güçlü zorunluluk"),
      ("You ___ make a fire in the forest. It's very dangerous.", "mustn't", "mustn't = yasak"), ("Ali ___ take the rubbish out every evening. His mum says so.", "has to", "he → has to")]
MALT = {"must": ["mustn't", "don't have to", "has to"], "have to": ["mustn't", "has to", "don't have to"], "has to": ["have to", "mustn't", "doesn't have to"],
        "mustn't": ["must", "don't have to", "has to"], "don't have to": ["mustn't", "must", "has to"]}
def mm_s(R):
    i = R.randrange(len(MM))
    if ('mm', i) in KUL: raise Atla
    KUL.add(('mm', i)); c, d, a = MM[i]
    return q(c, d, MALT[d], a + ". must / have to → zorunluluk; mustn't → yasak; don't have to → gerek yok.")
S2 = [("“mustn't” yasak bildirir.", True, ""), ("“don't have to” yasak demektir.", False, "gerek yok demektir"), ("He/she/it ile “has to” kullanılır.", True, ""),
      ("“recycle” geri dönüştürmek demektir.", True, ""), ("“pollution” kirlilik demektir.", True, ""), ("“She have to recycle.” doğrudur.", False, "doğrusu has to"),
      ("Ağaç dikmek çevreye yardımcı olur.", True, ""), ("“reduce” artırmak demektir.", False, "azaltmak demektir"), ("“endangered” nesli tehlikede demektir.", True, ""),
      ("“must” zorunluluk ya da güçlü öneri bildirir.", True, ""), ("“rubbish” çöp demektir.", True, "")]
K2_K = L([("Which word means “korumak”?", "protect", ["destroy", "waste", "pollute"], "protect = korumak."),
          ("Which one helps the environment?", "planting trees", ["burning rubbish", "wasting water", "cutting down trees"], "Ağaç dikmek çevreye yardımcı olur.")])
K2_Z = L([("What does this sign mean? “NO FISHING”", "You mustn't fish here.", ["You must fish here.", "You don't have to fish here.", "You have to fish here."], "Yasak → mustn't."),
          ("“Reduce, reuse, recycle.” What does “reuse” mean?", "Bir şeyi tekrar kullanmak", ["Bir şeyi atmak", "Bir şeyi yakmak", "Bir şeyi satın almak"], "reuse = yeniden kullanmak.")])
K2_C = L([("Read: “In our town there is a lot of air pollution. The cars and factories produce smoke. People have to use public transport on Wednesdays. Factories must use filters.” Which is true?", "Factories must use filters.", ["People mustn't use public transport.", "There isn't any air pollution.", "Cars don't produce smoke."], "Factories must use filters."),
          ("Find the mistake: “We mustn't to waste water, and my brother have to turn off the tap.”", "mustn't to waste → mustn't waste ve have to → has to olmalı", ["waste → wasting olmalı", "turn off → turns off olmalı", "water → waters olmalı"], "must'tan sonra to gelmez; he → has to.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 7)), kelime_en(V2, bol=(0, 7)), gs(CZ, "“{x}” — this action ___ .", ekstra=["is a type of weather", "is a planet"]), mm_s, dogru_s(S2, DS("Environment and must"))], 15, tavan=3),
 'zor': uret(K2_Z + [mm_s, gh(CZ, "Which action {g}?"), kelime_tr(V2, bol=(7, None)), dogru_s(S2, YS("Environment and must"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [mm_s, gh(CZ, "Which action does NOT belong to the group “{g}”?", degil=True), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(7, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Which word means “şelale”?", "waterfall", ["valley", "cave", "hill"], "waterfall = şelale."),
                  ("We ___ a lot of fish yesterday. (catch)", "caught", ["catched", "catch", "catches"], "catch → caught.")]) +
               [irr_s, irr2_s, kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?"), gs(CZ, "“{x}” — what can we say about this action?", 'czU', ekstra=["is a type of weather", "is a planet"])], 20, tavan=4),
 'zor': uret(L([("Which sentence shows a rule?", "Students have to wear a helmet when they go rafting.", ["Students went rafting last week.", "Students are rafting now.", "Students love rafting."], "have to → kural.")]) +
             [ipc_s, mm_s, bs(ETK, [w for w, _ in V1] + ["Hiking"], 'etk'), gh(CZ, "Which one {g}?", ad='czU2'), irr_s, oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Last summer we went camping. We didn't leave any rubbish behind. We took our plastic bottles home and recycled them. Our teacher said: ‘You mustn't make a fire near the trees.’” What did they do with the plastic bottles?", "They took them home and recycled them.", ["They left them in the forest.", "They burned them.", "They threw them into the lake."], "We took our plastic bottles home and recycled them."),
                  ("Choose the correct sentence.", "We went hiking yesterday and we didn't leave any rubbish, because we must protect nature.", ["We goed hiking yesterday and we didn't left any rubbish.", "We went hiking yesterday and we must to protect nature.", "We go hiking yesterday and we don't leave any rubbish."], "went; didn't leave; must + yalın fiil."),
                  ("A sign at the lake says: “Swimming is free. Life jackets are not necessary for adults. Children must wear life jackets.” Which is true for an adult?", "Adults don't have to wear life jackets.", ["Adults mustn't swim.", "Adults have to wear life jackets.", "Adults mustn't wear life jackets."], "not necessary → don't have to (gerek yok).")]) +
                [ipc_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("Life in Nature"), yanlis=True), gh(CZ, "Which one is NOT in the group “{g}”?", degil=True, ad='czUd'), irr2_s], 20, tavan=4),
}
