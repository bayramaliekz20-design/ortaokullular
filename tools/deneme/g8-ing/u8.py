# 8. sınıf İngilizce · Unit 8: Chores
K = {}
V1 = [("do the laundry", "çamaşır yıkamak"), ("do the dishes", "bulaşık yıkamak"), ("make the bed", "yatağı toplamak"), ("vacuum the carpet", "halıyı süpürmek"), ("dust the furniture", "mobilyaların tozunu almak"), ("take out the rubbish", "çöpü çıkarmak"),
      ("iron the clothes", "kıyafetleri ütülemek"), ("water the plants", "çiçekleri sulamak"), ("feed the pet", "evcil hayvanı beslemek"), ("tidy the room", "odayı toplamak"), ("set the table", "sofrayı kurmak"), ("mop the floor", "yeri paspaslamak"), ("chore", "ev işi"), ("hang out the washing", "çamaşırları asmak")]
G1 = {"kitchen chore (mutfak işi)": ["do the dishes", "set the table", "clear the table", "load the dishwasher", "cook dinner"], "bedroom chore (yatak odası işi)": ["make the bed", "tidy the room", "change the sheets", "fold the clothes"],
      "outdoor or pet chore (dış mekân/evcil hayvan işi)": ["water the plants", "feed the pet", "walk the dog", "take out the rubbish", "mow the lawn"]}
S1 = [("“do the dishes” bulaşık yıkamak demektir.", True, ""), ("“make the bed” yatak satın almak demektir.", False, "yatağı toplamak demektir"), ("“vacuum the carpet” halıyı süpürgeyle süpürmek demektir.", True, ""),
      ("“do the laundry” ütü yapmak demektir.", False, "çamaşır yıkamak demektir"), ("“take out the rubbish” çöpü çıkarmak demektir.", True, ""), ("“chore” ev işi demektir.", True, ""),
      ("“set the table” sofrayı toplamak demektir.", False, "sofrayı kurmak demektir"), ("Ev işlerini aile bireyleri paylaşabilir.", True, ""), ("“water the plants” çiçekleri sulamak demektir.", True, "")]
B1 = [("Can you ___ the table? Dinner is ready.", "set"), ("I always ___ my bed after I get up.", "make"), ("My brother ___ the dog every evening.", "walks"), ("Please take ___ the rubbish. It smells bad.", "out"),
      ("Mum is ___ the clothes. She uses a hot iron.", "ironing"), ("Who is going to ___ the dishes tonight?", "do"), ("Don't forget to ___ the plants. They look dry.", "water"), ("I ___ the furniture with a soft cloth.", "dust"),
      ("Please ___ the cat. It's hungry.", "feed"), ("I ___ the carpet with the vacuum cleaner.", "cleaned")]
H1 = ["set", "make", "walks", "out", "ironing", "do", "water", "dust", "feed", "cleaned", "in", "drink", "play"]
K[1] = ik(V1, G1, S1, B1, H1, 'ch', "Ev işleri", ekstra=["a hobby"],
  KC=[("Read: “I hate doing the dishes and ironing, but I don't mind feeding our cat and watering the plants.”<br>Which chore does the speaker NOT mind?", "feeding the cat", ["doing the dishes", "ironing", "doing the laundry"], "don't mind = sorun etmemek.")])
V2 = [("have to", "zorunda olmak (dış zorunluluk)"), ("has to", "zorunda olmak (he/she/it)"), ("don't have to", "zorunda olmamak"), ("must", "-meli (kural/kesin zorunluluk)"), ("mustn't", "-memeli (yasak)"),
      ("responsibility", "sorumluluk"), ("rule", "kural"), ("obligation", "zorunluluk"), ("allowed", "izinli"), ("forbidden", "yasak"), ("necessary", "gerekli"), ("optional", "isteğe bağlı")]
G2 = {"obligation (zorunluluk)": ["You must wear a seat belt.", "I have to do my homework.", "She has to feed the cat every day.", "Students must wear uniforms."],
      "prohibition (yasak)": ["You mustn't use your phone in class.", "You mustn't touch the hot iron.", "Visitors mustn't feed the animals.", "You mustn't run in the corridors."],
      "no obligation (zorunluluk yok)": ["You don't have to cook tonight.", "She doesn't have to wake up early on Sundays.", "We don't have to wear a tie.", "He doesn't have to come if he is busy."]}
S2 = [("“mustn't” yasak bildirir.", True, ""), ("“don't have to” yasak bildirir.", False, "zorunluluk olmadığını bildirir"), ("“He has to tidy his room.” doğrudur.", True, ""),
      ("“She have to do the dishes.” doğrudur.", False, "She has to olmalı"), ("“must”tan sonra fiilin yalın hâli gelir.", True, ""), ("“You must to clean.” doğrudur.", False, "You must clean olmalı"),
      ("“Do I have to …?” bir zorunluluğu sorar.", True, ""), ("“You mustn't feed the animals.” hayvanları beslemek yasaktır demektir.", True, ""), ("“You don't have to wash the car.” arabayı yıkamak zorunda değilsin demektir.", True, "")]
B2 = [("It's a rule. You ___ wear a helmet on a motorbike.", "must"), ("You ___ talk loudly in the library. It's forbidden.", "mustn't"), ("Tomorrow is a holiday. We ___ go to school.", "don't have to"),
      ("My sister ___ to clean her room every Saturday.", "has"), ("___ I have to vacuum the living room? — Yes, you do.", "Do"), ("He doesn't ___ to help. I can do it alone.", "have"),
      ("You ___ swim here. The water is dangerous.", "mustn't"), ("I ___ to take out the rubbish every evening. It's my responsibility.", "have"), ("Does she ___ to iron her clothes?", "have"), ("Children ___ play with matches!", "mustn't")]
H2 = ["must", "mustn't", "don't have to", "has", "Do", "have", "Does", "doesn't have", "had", "must to"]
def md_s(R):
    T = [("There is a “No Swimming” sign here.", "You mustn't swim here."), ("Tomorrow is Sunday. There is no school.", "You don't have to get up early."), ("It's the law to stop at red lights.", "Drivers must stop at red lights."),
         ("The museum is free.", "You don't have to pay."), ("The cat is very hungry.", "You have to feed it."), ("It's an exam. Talking is forbidden.", "You mustn't talk."), ("The dishwasher is broken.", "We have to wash the dishes by hand.")]
    i = R.randrange(len(T))
    if ('md', i) in KUL: raise Atla
    KUL.add(('md', i)); s, d = T[i]
    return q(f"Situation: {s}<br>Which sentence is the most suitable?", d, R.sample([y for x, y in T if y != d], 3), "Durum → uygun zorunluluk/yasak ifadesi.")
K[2] = ik(V2, G2, S2, B2, H2, 'ob', "Zorunluluk: have to / must / don't have to", ekstra=["a suggestion"], ekz=[md_s], ekc=[md_s], ekk=[md_s],
  KC=[("What is the difference between “You mustn't eat it.” and “You don't have to eat it.”?", "The first is a prohibition; the second means it is not necessary.", ["They have the same meaning.", "The first means it is not necessary.", "The second is a prohibition."], "mustn't = yasak; don't have to = gerek yok.")])
SU = S1 + S2
UB = [("Can you ___ the dishes, please?", "do"), ("I ___ to feed the dog every morning.", "have"), ("You ___ touch the oven. It's very hot!", "mustn't"), ("Please ___ your bed before school.", "make"),
      ("We ___ have to cook. Dad is bringing pizza.", "don't"), ("She ___ to water the plants twice a week.", "has"), ("Take ___ the rubbish, please.", "out"), ("Students ___ obey the school rules.", "must")]
U = iu([(V1, G1, None), (V2, G2, None)], SU, "Chores", UB, ["do", "have", "mustn't", "make", "don't", "has", "out", "must", "in", "doesn't", "makes"], ek=[md_s])
