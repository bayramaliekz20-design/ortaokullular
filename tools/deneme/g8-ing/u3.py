# 8. sınıf İngilizce · Unit 3: In the Kitchen
K = {}
V1 = [("chop", "doğramak"), ("slice", "dilimlemek"), ("peel", "soymak"), ("boil", "kaynatmak, haşlamak"), ("fry", "kızartmak"), ("bake", "fırında pişirmek"),
      ("stir", "karıştırmak"), ("pour", "dökmek"), ("grate", "rendelemek"), ("mix", "karıştırmak, harmanlamak"), ("add", "eklemek"), ("melt", "eritmek"), ("ingredient", "malzeme"), ("recipe", "tarif")]
G1 = {"kitchen verb (mutfak fiili)": ["chop", "slice", "peel", "boil", "fry", "grate", "stir"], "ingredient (malzeme)": ["flour", "sugar", "butter", "salt", "eggs", "onion", "garlic"],
      "kitchen utensil (mutfak aleti)": ["pan", "pot", "bowl", "oven", "knife", "spoon", "grater"]}
S1 = [("“peel” soymak demektir.", True, ""), ("“bake” kızartmak demektir.", False, "fırında pişirmek demektir"), ("“grate the cheese” peyniri rendelemek demektir.", True, ""),
      ("“ingredient” tarif demektir.", False, "malzeme demektir; tarif recipe"), ("“boil the eggs” yumurtaları haşlamak demektir.", True, ""), ("“stir” karıştırmak demektir.", True, ""),
      ("“pour the milk into the bowl” sütü kâseye dökmek demektir.", True, ""), ("“oven” bir malzemedir.", False, "fırın, bir mutfak aletidir"), ("“chop the onions” soğanları doğramak demektir.", True, "")]
B1 = [("___ the potatoes and cut them into small pieces.", "Peel"), ("___ the water until it starts bubbling.", "Boil"), ("___ the cheese and put it on the pizza.", "Grate"),
      ("___ the cake in the oven for 40 minutes.", "Bake"), ("___ the milk into a large bowl.", "Pour"), ("___ the soup slowly with a wooden spoon.", "Stir"),
      ("___ the butter in a pan.", "Melt"), ("___ some salt and pepper.", "Add"), ("___ the onions into small pieces.", "Chop"), ("___ the bread and make sandwiches.", "Slice")]
H1 = ["Peel", "Boil", "Grate", "Bake", "Pour", "Stir", "Melt", "Add", "Chop", "Slice", "Drink", "Wash"]
K[1] = ik(V1, G1, S1, B1, H1, 'kt', "Mutfak fiilleri ve malzemeler", ekstra=["a feeling"],
  KC=[("Which verb is the most suitable for making French fries?", "fry", ["bake", "boil", "grate"], "Patates kızartması: fry."),
      ("Which one is NOT an ingredient of a cake?", "a frying pan", ["flour", "eggs", "sugar"], "Tava bir mutfak aletidir.")])
V2 = [("first", "ilk önce"), ("then", "sonra"), ("next", "daha sonra"), ("after that", "ondan sonra"), ("finally", "son olarak"), ("process", "süreç"),
      ("is added", "eklenir"), ("is boiled", "kaynatılır, haşlanır"), ("are chopped", "doğranır"), ("is served", "servis edilir"), ("is mixed", "karıştırılır"), ("are fried", "kızartılır")]
G2 = {"sequencing word (sıralama sözcüğü)": ["First", "Then", "Next", "After that", "Finally"], "passive verb (edilgen fiil)": ["is added", "is boiled", "are chopped", "is served", "is baked", "are mixed"]}
PA = [("the eggs", "boil", "are", "boiled"), ("the onions", "chop", "are", "chopped"), ("the cake", "bake", "is", "baked"), ("the milk", "pour", "is", "poured"), ("the potatoes", "peel", "are", "peeled"),
      ("the cheese", "grate", "is", "grated"), ("the soup", "serve", "is", "served"), ("the tomatoes", "slice", "are", "sliced"), ("the butter", "melt", "is", "melted"), ("the sugar", "add", "is", "added")]
def pas_s(R):
    i = R.randrange(len(PA))
    if ('ps', i) in KUL: raise Atla
    KUL.add(('ps', i)); n, v, be, v3 = PA[i]; d = f"{be} {v3}"; o = "is" if be == "are" else "are"
    return q(f"First, {n} ___ . (passive)", d, [f"{o} {v3}", f"{be} {v}", f"{v3}"], f"Edilgen: am/is/are + V3. {n} → {be} {v3}.")
S2 = [("Edilgen yapı “am/is/are + V3” ile kurulur.", True, ""), ("Tarif ve süreç anlatımında edilgen yapı sık kullanılır.", True, ""), ("“The eggs is boiled.” doğrudur.", False, "eggs çoğul: are boiled"),
      ("“Finally” son olarak demektir.", True, ""), ("“First” sürecin sonunu bildirir.", False, "başlangıcını bildirir"), ("“The cake is baked in the oven.” edilgen bir cümledir.", True, ""),
      ("Edilgen cümlede işi yapan kişi önemli değildir.", True, ""), ("“The onions are chop.” doğrudur.", False, "are chopped olmalı"), ("“After that” ondan sonra demektir.", True, "")]
B2 = [("___, the vegetables are washed. Then, they are chopped.", "First"), ("The flour and the eggs ___ mixed in a bowl.", "are"), ("The cake is ___ in the oven for 30 minutes.", "baked"),
      ("Then, the sugar ___ added to the mixture.", "is"), ("___, the pizza is served hot.", "Finally"), ("The tomatoes are ___ into thin slices.", "sliced"),
      ("Tea leaves ___ grown in Rize.", "are"), ("The water is ___ for ten minutes.", "boiled"), ("The milk is ___ into the cups.", "poured"), ("Olives are ___ in many parts of Türkiye.", "grown")]
H2 = ["First", "are", "baked", "is", "Finally", "sliced", "boiled", "poured", "grown", "bake", "boil", "Before", "slice"]
K[2] = ik(V2, G2, S2, B2, H2, 'pv', "Süreç anlatma ve edilgen yapı", ekstra=["an adjective"], ekk=[pas_s], ekz=[pas_s], ekc=[pas_s],
  KC=[("Put the steps in order: I. The pasta is served. II. The water is boiled. III. The pasta is added to the water. IV. The pasta is drained.", "II – III – IV – I", ["I – II – III – IV", "III – II – I – IV", "II – IV – III – I"], "Su kaynatılır → makarna eklenir → süzülür → servis edilir."),
      ("Change into passive: “We chop the onions.”", "The onions are chopped.", ["The onions is chopped.", "The onions are chop.", "We are chopped the onions."], "Nesne başa gelir: are + V3.")])
SU = S1 + S2
UB = [("___ the carrots into small pieces.", "Chop"), ("The cake ___ baked at 180 degrees.", "is"), ("Then, the milk is ___ into the bowl.", "poured"), ("___ the onions in a pan with some oil.", "Fry"),
      ("___, the soup is served with bread.", "Finally"), ("The eggs are ___ for ten minutes.", "boiled"), ("The cheese is ___ and put on the pasta.", "grated"), ("We need some ___ like flour, sugar and eggs.", "ingredients")]
U = iu([(V1, G1, None), (V2, G2, None)], SU, "In the kitchen", UB, ["Chop", "is", "poured", "Fry", "Finally", "boiled", "grated", "ingredients", "are", "boil", "recipes"], ek=[pas_s])
