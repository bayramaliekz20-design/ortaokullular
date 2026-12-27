# 7. sınıf İngilizce · Unit 9: Environment
# K1 Environmental problems and obligations · K2 Describing processes and giving reasons
K = {}

# ---------------- K1 ----------------
V1 = [("air pollution", "hava kirliliği"), ("water pollution", "su kirliliği"), ("soil pollution", "toprak kirliliği"), ("global warming", "küresel ısınma"), ("deforestation", "ormansızlaşma"),
      ("waste", "atık"), ("recycle", "geri dönüştürmek"), ("reduce", "azaltmak"), ("reuse", "yeniden kullanmak"), ("protect", "korumak"), ("public transportation", "toplu taşıma"),
      ("renewable energy", "yenilenebilir enerji"), ("factory", "fabrika"), ("exhaust fumes", "egzoz dumanı"), ("drought", "kuraklık"), ("flood", "sel")]
PS = [("Factories release smoke into the air.", "air pollution"), ("People throw plastic bottles into the sea.", "water pollution"), ("Farmers use too many chemicals on their fields.", "soil pollution"),
      ("The Earth is getting hotter every year.", "global warming"), ("People cut down too many trees.", "deforestation"), ("Cars produce a lot of exhaust fumes.", "air pollution"),
      ("Factories pour dirty water into rivers.", "water pollution"), ("It doesn't rain for months and rivers dry up.", "drought")]
def ps_s(R):
    c, d = R.choice(_bos(PS, lambda x: ('ps', x[0]))); KUL.add(('ps', c))
    return q(f"“{c}” Which environmental problem is this?", d, sec(R, d, ["air pollution", "water pollution", "soil pollution", "global warming", "deforestation", "drought"]), f"{c} → {d}.")
HM = [("We ___ to start using public transportation.", "have"), ("My brother ___ to separate the rubbish for recycling.", "has"), ("There is a new law. Everyone ___ stop cutting trees in the national park.", "must"), ("We ___ save water. It's a good idea.", "should"),
      ("You ___ throw rubbish on the ground. It is forbidden.", "mustn't"), ("You don't ___ to buy new bags. You can reuse old ones.", "have"), ("By law, factories ___ clean their dirty water before they pour it into rivers.", "must"),
      ("It's a good habit. We ___ turn off the lights when we leave the room.", "should"), ("___ we have to recycle glass? — Yes, we do.", "Do"), ("She ___ to walk to school because there is no bus.", "has")]
ZR = {"obligation (zorunluluk)": ["We must protect the forests.", "We have to recycle paper.", "Factories must use filters.", "She has to save energy.", "People must not hunt endangered animals."],
      "advice (tavsiye)": ["We should use cloth bags.", "You should take shorter showers.", "We should plant more trees.", "You shouldn't waste food.", "We should ride bikes more often."]}
S1 = [("“must” zorunluluk bildirir.", True, ""), ("“should” tavsiye bildirir.", True, ""), ("“He have to recycle.” doğrudur.", False, "he has to"), ("“mustn't” yasak bildirir.", True, ""),
      ("“don't have to” yasak bildirir.", False, "gerekli olmadığını bildirir"), ("“deforestation” ormansızlaşma demektir.", True, ""), ("“global warming” küresel ısınma demektir.", True, ""),
      ("Toplu taşıma kullanmak hava kirliliğini artırır.", False, "azaltır"), ("“drought” kuraklık demektir.", True, ""), ("“We must to save water.” doğrudur.", False, "must + yalın fiil")]
K1_K = L([("Which word means “küresel ısınma”?", "global warming", ["air pollution", "deforestation", "drought"], "global warming = küresel ısınma.")])
K1_C = L([("Read: “In our town, a factory pours its waste into the river. Fish are dying and people can't swim there anymore.” Which is the best solution?", "The factory must clean its waste before it pours it into the river.", ["People should swim in the river more.", "We should catch all the fish.", "The factory should produce more waste."], "Sorunun kaynağına yönelik zorunluluk seçilir."),
          ("Which sentence means “It is NOT necessary”?", "You don't have to buy a new bottle.", ["You mustn't buy a new bottle.", "You must buy a new bottle.", "You have to buy a new bottle."], "don't have to = gerek yok; mustn't = yasak.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), ps_s, dogru_s(S1, DS("Environment"))], 15, tavan=3),
 'zor': uret([ps_s, bs(HM, ["have", "has", "must", "should", "mustn't", "Do", "Does", "musts", "having"], 'hm', "have to / has to / must: zorunluluk; should: tavsiye; mustn't: yasak; don't have to: gerek yok."), gs(ZR, "“{x}” expresses …", ekstra=["a past event", "a preference"]), kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Environment"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(HM, ["have", "has", "must", "should", "mustn't", "Do", "Does", "musts", "having"], 'hm'), oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None)), gh(ZR, "Which sentence is NOT “{g}”?", degil=True), ps_s], 15, tavan=3),
}

# ---------------- K2 ----------------
GD = [("collect the paper waste", 1), ("take it to the recycling centre", 2), ("the paper is cleaned and mixed with water", 3), ("it is turned into new paper", 4)]
TF = [("get the seeds", 1), ("plant them in the soil", 2), ("water them regularly", 3), ("wait for them to grow", 4)]
SQ = ["First", "Then", "Next", "Finally"]
def surec_s(R):
    P = R.choice([GD, TF]); i = R.randrange(4); key = ('sq', P[0][0], i)
    if key in KUL: raise Atla
    KUL.add(key)
    metin = " ".join(f"{SQ[j] if j != i else '___'}, {P[j][0]}." for j in range(4))
    return q(metin, SQ[i], [x for x in SQ if x != SQ[i]], "Sıralama: First → Then → Next → Finally.")
def surec2_s(R):
    P = R.choice([GD, TF]); idx = R.sample(range(4), 4); key = ('sq2', P[0][0], tuple(idx))
    if key in KUL: raise Atla
    KUL.add(key); r = ['a', 'b', 'c', 'd']; et = {i: r[j] for j, i in enumerate(idx)}
    govde = "<br>".join(f"{et[i]}) {P[i][0].capitalize()}." for i in idx); d = " – ".join(et[i] for i in range(4))
    from itertools import permutations
    yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
    return q(f"{govde}<br>Put the steps in the correct order.", d, R.sample(yan, 3), "Süreç adımları mantıklı sırayla dizilir.")
R3 = {"Reduce (azalt)": ["Use less water.", "Buy fewer plastic products.", "Turn off the tap while brushing your teeth.", "Use less electricity."],
      "Reuse (yeniden kullan)": ["Use old jars as pencil holders.", "Use both sides of the paper.", "Give your old clothes to others.", "Carry a cloth bag again and again."],
      "Recycle (geri dönüştür)": ["Put glass bottles into the recycling bin.", "Send old newspapers to the recycling centre.", "Separate plastic waste.", "Recycle empty cans."]}
BC = [("Rainforests are important ___ they produce oxygen.", "because"), ("We should protect wild animals because they are important for the ___.", "ecosystem"), ("We use public transportation ___ reduce air pollution.", "to"),
      ("Recycling is useful ___ it saves energy and natural resources.", "because"), ("We should plant trees ___ stop deforestation.", "to"), ("Glaciers are melting ___ of global warming.", "because"),
      ("We should use solar ___ because it is clean and renewable.", "energy"), ("Plastic is harmful ___ it takes hundreds of years to disappear.", "because")]
S2 = [("3R: Reduce, Reuse, Recycle.", True, ""), ("“Reuse” geri dönüştürmek demektir.", False, "yeniden kullanmak demektir"), ("Süreç anlatırken emir cümleleri ve sıralama kelimeleri kullanılır.", True, ""),
      ("“Finally” sürecin ilk adımını gösterir.", False, "son adımını gösterir"), ("Yağmur ormanları oksijen için önemlidir.", True, ""), ("“because” sebep bildirir.", True, ""),
      ("Eski kavanozları kalemlik yapmak “reuse” örneğidir.", True, ""), ("Daha az su kullanmak “recycle” örneğidir.", False, "reduce örneğidir"), ("“ecosystem” ekosistem demektir.", True, ""), ("Plastik doğada çok hızlı yok olur.", False, "yüzlerce yıl sürer")]
K2_K = L([("Which word shows the LAST step in a process?", "Finally", ["First", "Then", "Next"], "Finally = son olarak.")])
K2_C = L([("“Ayşe gives her old books to the school library.” Which of the 3R is this?", "Reuse", ["Reduce", "Recycle", "Refuse"], "Eşyayı başkasının kullanması için vermek yeniden kullanımdır."),
          ("Read: “Plastic bags are dangerous for sea animals because turtles think they are jellyfish and eat them.” Why are plastic bags dangerous for turtles?", "Because turtles eat them by mistake.", ["Because turtles make them.", "Because they are jellyfish.", "Because they clean the sea."], "Metinde sebep because ile verilmiştir.")])
K[2] = {
 'kolay': uret(K2_K + [surec_s, gs(R3, "“{x}” is an example of …", ekstra=["Pollution (kirlilik)"]), bs(BC, ["because", "ecosystem", "to", "energy", "but", "so"], 'bc', "because = çünkü (sebep); to + fiil = amaç."), dogru_s(S2, DS("3R and processes"))], 15, tavan=4),
 'zor': uret([surec_s, surec2_s, gh(R3, "Which one is an example of “{g}”?"), bs(BC, ["because", "ecosystem", "to", "energy", "but", "so"], 'bc'), dogru_s(S2, YS("3R and processes"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [surec2_s, oncul_s(S2), oncul_s(S2, 4), gh(R3, "Which one is NOT an example of “{g}”?", degil=True, ad='r3d')], 15, tavan=4),
}

SU = S1 + S2 + [("“renewable energy” yenilenebilir enerji demektir.", True, ""), ("“We mustn't recycle.” geri dönüşümü önerir.", False, "yasaklar"), ("“flood” kuraklık demektir.", False, "sel demektir")]
UB = [("Cars and factories cause ___ pollution.", "air"), ("We ___ to protect the environment for future generations.", "have"), ("You ___ drop litter in the park. It's against the rules.", "mustn't"),
      ("Wind and solar power are ___ energy sources.", "renewable"), ("___, collect the bottles. Then, take them to the recycling bin.", "First"), ("We should turn off the lights ___ save energy.", "to"),
      ("Many animals lose their homes because of ___.", "deforestation"), ("We shouldn't waste water ___ it is very precious.", "because")]
U = {
 'kolay': uret([tn(V1, "Which word means “{t}”?", 'v1U'), ps_s, gs(R3, "“{x}” → Which of the 3R?", 'r3U', ekstra=["Pollution (kirlilik)"]), gs(ZR, "“{x}” → This sentence shows …", 'zrU', ekstra=["a past event", "a preference"]), dogru_s(SU, DS("Environment")), bs(UB, ["air", "have", "mustn't", "renewable", "First", "to", "deforestation", "because", "has", "Finally"], 'ub')], 20, tavan=4),
 'zor': uret([surec2_s, kv(V1, "What does “{k}” mean?", 'v1kU'), bs(UB, ["air", "have", "mustn't", "renewable", "First", "to", "deforestation", "because", "has", "Finally"], 'ub'), oncul_s(SU, 3), gh(ZR, "Which sentence shows “{g}”?", ad='zrUg'), surec_s], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4), dogru_s(SU, YS("Environment"), yanlis=True), surec2_s, gh(R3, "Which one is NOT “{g}”?", degil=True, ad='r3Ud'), gh(ZR, "Which sentence is NOT “{g}”?", degil=True, ad='zrUd'), kv(V1, "“{k}” — Türkçesi nedir?", 'v1kU2')], 20, tavan=4),
}
