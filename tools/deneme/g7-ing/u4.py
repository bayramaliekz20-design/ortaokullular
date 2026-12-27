# 7. sınıf İngilizce · Unit 4: Wild Animals
# K1 Wild animals and their habitats · K2 Suggestions to protect wildlife
K = {}

# ---------------- K1 ----------------
AN = [("tiger", "Asian forests", "carnivore"), ("panda", "bamboo forests in China", "herbivore"), ("polar bear", "the Arctic", "carnivore"), ("camel", "deserts", "herbivore"), ("kangaroo", "Australia", "herbivore"),
      ("penguin", "Antarctica", "carnivore"), ("elephant", "African savannas and Asian forests", "herbivore"), ("giraffe", "African savannas", "herbivore"), ("lion", "African grasslands", "carnivore"),
      ("koala", "eucalyptus forests in Australia", "herbivore"), ("brown bear", "forests and mountains", "omnivore"), ("monkey", "rainforests", "omnivore")]
def hab_s(R):
    a, h, b = R.choice(_bos(AN, lambda x: ('hab', x[0]))); KUL.add(('hab', a))
    return q(f"Where do {a}s live?", h, sec(R, h, [x[1] for x in AN if x[1] != h]), f"{a.capitalize()}s live in {h}.")
def bes_s(R):
    a, h, b = R.choice(_bos(AN, lambda x: ('bes', x[0]))); KUL.add(('bes', a))
    return q(f"A {a} is a/an ___.", b, sec(R, b, ["carnivore", "herbivore", "omnivore", "insect"]), f"carnivore: etçil, herbivore: otçul, omnivore: hepçil. {a} → {b}.")
V1 = [("extinct", "nesli tükenmiş"), ("endangered", "nesli tehlikede"), ("habitat", "yaşam alanı"), ("wildlife", "yaban hayatı"), ("hunt", "avlamak"), ("poacher", "kaçak avcı"), ("prey", "av"),
      ("predator", "yırtıcı hayvan"), ("herbivore", "otçul"), ("carnivore", "etçil"), ("omnivore", "hepçil"), ("feather", "tüy"), ("fur", "kürk"), ("claw", "pençe"), ("tusk", "fildişi diş"), ("desert", "çöl")]
PS = [("Pandas ___ bamboo. They don't eat meat.", "eat"), ("A polar bear ___ in the Arctic.", "lives"), ("Owls ___ at night and sleep during the day.", "hunt"), ("Does a lion eat plants? — No, it ___.", "doesn't"),
      ("Kangaroos ___ fly, but they can jump very high.", "can't"), ("Dinosaurs are ___. They lived millions of years ago.", "extinct"), ("Pandas are ___. There are only a few of them in the world.", "endangered"),
      ("What ___ elephants eat? — They eat grass and leaves.", "do"), ("A camel can live in the desert ___ it can go without water for days.", "because"), ("Eagles have sharp ___ to catch their prey.", "claws")]
S1 = [("“extinct” nesli tükenmiş demektir.", True, ""), ("Pandalar etçildir.", False, "otçuldur"), ("“habitat” yaşam alanı demektir.", True, ""), ("Hayvanların alışkanlıkları geniş zamanla anlatılır.", True, ""),
      ("Kutup ayıları çölde yaşar.", False, "Kuzey Kutbu'nda yaşar"), ("“herbivore” otçul demektir.", True, ""), ("“endangered” nesli tükenmiş demektir.", False, "nesli tehlikede demektir"),
      ("“A tiger eat meat.” doğrudur.", False, "a tiger eats"), ("Develer çöllerde yaşar.", True, ""), ("“poacher” kaçak avcı demektir.", True, "")]
K1_K = L([("Which animal lives in Antarctica?", "penguin", ["camel", "kangaroo", "giraffe"], "Penguenler Antarktika'da yaşar.")])
K1_C = L([("Read: “Snow leopards live in the mountains of Asia. They have thick fur to keep warm. They hunt goats and sheep. Today they are endangered because people hunt them for their fur.” Why are snow leopards endangered?", "Because people hunt them for their fur.", ["Because they live in mountains.", "Because they have thick fur.", "Because they eat goats."], "Metinde sebep because ile verilmiştir."),
          ("Find the mistake: “Elephants eats grass and they lives in Africa.”", "eats → eat, lives → live olmalı", ["grass → grasses olmalı", "in → on olmalı", "Africa → african olmalı"], "Çoğul özneyle fiil -s almaz.")])
K[1] = {
 'kolay': uret(K1_K + [hab_s, bes_s, kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), dogru_s(S1, DS("Wild animals"))], 15, tavan=3),
 'zor': uret([hab_s, bes_s, bs(PS, ["eat", "lives", "hunt", "doesn't", "can't", "extinct", "endangered", "do", "because", "claws", "live", "does"], 'ps'), kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Wild animals"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(PS, ["eat", "lives", "hunt", "doesn't", "can't", "extinct", "endangered", "do", "because", "claws", "live", "does"], 'ps'), oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None)), bes_s], 15, tavan=3),
}

# ---------------- K2 ----------------
SH = {"should (yapılmalı)": ["protect wild animals", "build national parks", "plant trees", "report poachers to the police", "keep forests clean", "support wildlife organizations"],
      "shouldn't (yapılmamalı)": ["hunt endangered animals", "buy ivory products", "destroy habitats", "cut down forests", "throw rubbish into rivers", "feed wild animals with junk food"]}
def sh_s(R):
    g = R.choice(list(SH)); x = R.choice(_bos(SH[g], lambda x: ('sh', x))); KUL.add(('sh', x)); d = "should" if g.startswith("should ") else "shouldn't"
    return q(f"To protect wildlife, we ___ {x}.", d, sec(R, d, ["should", "shouldn't", "must to", "should to"]), f"Doğayı korumak için: {d} {x}.")
PP = [("Some animals became extinct because people ___ them.", "hunted"), ("People ___ the forests, so many animals lost their homes.", "destroyed"), ("What ___ we do to protect pandas?", "should"),
      ("We should ___ more national parks.", "build"), ("You ___ buy products made of ivory.", "shouldn't"), ("Dodo birds ___ extinct in the 17th century.", "became"), ("Poachers ___ elephants for their tusks in the past.", "killed"),
      ("We should stop ___ to save wild animals.", "hunting"), ("The government ___ a new law to protect sea turtles last year.", "made"), ("We should ___ the forests clean.", "keep")]
S2 = [("“should” tavsiye bildirir.", True, ""), ("“should” den sonra “to” gelir: “should to protect”", False, "should + yalın fiil"), ("“We shouldn't hunt them.” doğrudur.", True, ""),
      ("Geçmişteki olayların sebebi “because” ile anlatılabilir.", True, ""), ("“ivory” fildişi demektir.", True, ""), ("Ulusal parklar yaban hayatını korumaya yardımcı olur.", True, ""),
      ("“He shoulds protect animals.” doğrudur.", False, "should her özneyle aynı kalır"), ("Ormanları kesmek hayvanların yaşam alanını korur.", False, "yok eder"), ("“destroy” yok etmek demektir.", True, ""), ("“What should we do?” tavsiye ister.", True, "")]
K2_K = L([("Which sentence gives advice?", "We should protect wild animals.", ["We protected wild animals.", "We are protecting animals now.", "Wild animals are big."], "should = tavsiye.")])
K2_C = L([("Read: “Sea turtles lay their eggs on beaches. Bright lights and rubbish on beaches are dangerous for baby turtles.” Which suggestion is the best?", "We should keep beaches clean and dark at night.", ["We should build hotels on beaches.", "We should collect turtle eggs.", "We shouldn't care about turtles."], "Metindeki tehlikelere uygun öneri seçilir."),
          ("Find the mistake: “We should to plant more trees because animals needs forests.”", "should to → should, needs → need olmalı", ["plant → planted olmalı", "because → but olmalı", "trees → tree olmalı"], "should + yalın fiil; animals (çoğul) → need.")])
K[2] = {
 'kolay': uret(K2_K + [sh_s, gs(SH, "“{x}” → Which one is correct for protecting wildlife?", ekstra=["must to", "can't to"]), bs(PP, ["hunted", "destroyed", "should", "build", "shouldn't", "became", "killed", "hunting", "made", "keep", "hunt", "builded"], 'pp'), dogru_s(S2, DS("Protecting wildlife"))], 15, tavan=4),
 'zor': uret([sh_s, bs(PP, ["hunted", "destroyed", "should", "build", "shouldn't", "became", "killed", "hunting", "made", "keep", "hunt", "builded"], 'pp'), gh(SH, "Which one is “{g}” for wildlife?"), dogru_s(S2, YS("Protecting wildlife"), yanlis=True), hab_s], 15, tavan=3),
 'cokzor': uret(K2_C + [oncul_s(S2), oncul_s(S2, 4), gh(SH, "Which one is NOT “{g}”?", degil=True, ad='shd'), bs(PP, ["hunted", "destroyed", "should", "build", "shouldn't", "became", "killed", "hunting", "made", "keep", "hunt", "builded"], 'pp'), bes_s], 15, tavan=3),
}

SU = S1 + S2
UB = [("Giraffes ___ leaves from tall trees.", "eat"), ("We ___ throw plastic into the sea. It kills fish.", "shouldn't"), ("Woolly mammoths became ___ thousands of years ago.", "extinct"),
      ("A ___ is an animal that eats only plants.", "herbivore"), ("People ___ tigers for their fur in the past.", "hunted"), ("What should we do ___ protect endangered animals?", "to"),
      ("Koalas live ___ Australia.", "in"), ("We should ___ poachers to the police.", "report")]
UC = [("Cheetahs are the ___ land animals in the world.", "fastest"), ("Bats sleep during the day ___ they hunt at night.", "because"), ("The dodo ___ extinct because sailors hunted it.", "became"),
      ("We must not ___ the rainforests. Many animals live there.", "destroy"), ("A shark is a ___. It hunts other fish.", "predator"), ("Polar bears have thick ___ to stay warm.", "fur"),
      ("If you see a poacher, you should ___ the police.", "call"), ("Owls ___ see very well in the dark.", "can")]
BG = {b: [a for a, _, c in AN if c == b] for b in ("carnivore", "herbivore", "omnivore")}
U = {
 'kolay': uret([hab_s, bes_s, tn(V1, "Which word means “{t}”?", 'v1U'), sh_s, dogru_s(SU, DS("Wild animals")), bs(UB, ["eat", "shouldn't", "extinct", "herbivore", "hunted", "to", "in", "report", "on", "carnivore"], 'ub')], 20, tavan=4),
 'zor': uret([kv(V1, "What does “{k}” mean?", 'v1kU'), sh_s, gh(SH, "Which one is “{g}”?", ad='shUg'), bs(UB, ["eat", "shouldn't", "extinct", "herbivore", "hunted", "to", "in", "report", "on", "carnivore"], 'ub'), oncul_s(SU, 3), tn([(x, y) for x, y, _ in AN], "Which animal lives in {t}?", 'anU')], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4), dogru_s(SU, YS("Wild animals"), yanlis=True), gh(SH, "Which one is NOT “{g}”?", degil=True, ad='shUd'), gh(BG, "Which animal is NOT a/an {g}?", degil=True, ad='bgUd'), bs(UC, ["fastest", "because", "became", "destroy", "predator", "fur", "call", "can", "prey", "faster"], 'uc'), kv(V1, "“{k}” — Türkçesi nedir?", 'v1kU2')], 20, tavan=4),
}
