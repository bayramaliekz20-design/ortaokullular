# 8. sınıf İngilizce · Unit 6: Adventures
K = {}
V1 = [("rafting", "rafting"), ("paragliding", "yamaç paraşütü"), ("bungee jumping", "bungee jumping"), ("rock climbing", "kaya tırmanışı"), ("scuba diving", "tüplü dalış"), ("skydiving", "serbest paraşüt"),
      ("thrilling", "heyecan verici"), ("dangerous", "tehlikeli"), ("safe", "güvenli"), ("challenging", "zorlu"), ("brave", "cesur"), ("equipment", "ekipman"), ("helmet", "kask"), ("adrenaline", "adrenalin")]
G1 = {"air sport (hava sporu)": ["paragliding", "skydiving", "hang gliding", "bungee jumping"], "water sport (su sporu)": ["rafting", "scuba diving", "canoeing", "surfing"], "land sport (kara sporu)": ["rock climbing", "mountain biking", "trekking", "caving"]}
S1 = [("“paragliding” yamaç paraşütü demektir.", True, ""), ("“scuba diving” bir hava sporudur.", False, "su sporudur"), ("Macera sporlarında güvenlik ekipmanı kullanmak önemlidir.", True, ""),
      ("“thrilling” sıkıcı demektir.", False, "heyecan verici demektir"), ("“rock climbing” kaya tırmanışı demektir.", True, ""), ("“helmet” kask demektir.", True, ""),
      ("“brave” korkak demektir.", False, "cesur demektir"), ("“rafting” bir su sporudur.", True, ""), ("Türkiye'de Ölüdeniz yamaç paraşütü ile ünlüdür.", True, ""), ("“challenging” kolay demektir.", False, "zorlu demektir")]
B1 = [("You should wear a ___ when you go rock climbing.", "helmet"), ("Rafting in the Köprülü Canyon is really ___!", "thrilling"), ("You need special ___ for scuba diving, like a mask and an oxygen tank.", "equipment"),
      ("Bungee jumping is ___. You can get hurt if you are not careful.", "dangerous"), ("You have to be very ___ to jump from a plane.", "brave"), ("In Ölüdeniz, many tourists try ___.", "paragliding"),
      ("Climbing Mount Ağrı is a ___ activity. It takes days.", "challenging"), ("Extreme sports give people a lot of ___.", "adrenaline"), ("Always follow the ___ rules during adventure sports.", "safety"), ("We went ___ in the Mediterranean and saw colourful fish.", "scuba diving")]
H1 = ["helmet", "thrilling", "equipment", "dangerous", "brave", "paragliding", "challenging", "adrenaline", "safety", "scuba diving", "boring", "cowardly", "skiing"]
K[1] = ik(V1, G1, S1, B1, H1, 'av', "Macera sporları ve sıfatlar", ekstra=["a board game"],
  gq=("“{x}” is …", "Which one is a/an “{g}”?", "Which one is NOT a/an “{g}”?"),
  KC=[("Read: “Burak loves water and adrenaline. He can swim very well, but he is afraid of heights.”<br>Which activity is the best for Burak?", "rafting", ["paragliding", "skydiving", "bungee jumping"], "Suyu sever, yükseklikten korkar.")])
AD = ["cheap", "fast", "high", "dangerous", "exciting", "safe", "easy", "difficult", "long", "big", "popular", "good", "bad", "cold", "expensive", "hot", "heavy"]
def comp_s(R):
    a = R.choice(_bos(AD, lambda x: ('cp', x))); KUL.add(('cp', a)); d = comp(a); yan = comp_yanlis(a)
    if len(yan) < 3: raise Atla
    return q(f"Choose the correct comparative form of “{a}”.<br>This one is ___ than that one.", d, R.sample(yan, 3), f"{a} → {d} (comparative).")
def sup_s(R):
    a = R.choice(_bos(AD, lambda x: ('sp', x))); KUL.add(('sp', a)); d = sup(a); c = comp(a)
    yan = sorted({f"the {c}", f"most {a}", f"the {a}est" if not d.endswith(a + 'est') else f"the most {a}", c, f"the more {a}"} - {d})
    return q(f"Choose the correct superlative form of “{a}”.<br>It is ___ one of all.", d, R.sample(yan, 3), f"{a} → {d} (superlative).")
V2 = [("comparative", "karşılaştırma sıfatı"), ("superlative", "üstünlük sıfatı"), ("than", "-den daha"), ("the most", "en"), ("as … as", "kadar"), ("better", "daha iyi"),
      ("the best", "en iyi"), ("worse", "daha kötü"), ("the worst", "en kötü"), ("more expensive", "daha pahalı"), ("the cheapest", "en ucuz"), ("not as … as", "… kadar değil")]
G2 = {"comparative form": ["safer", "more dangerous", "better", "more exciting", "higher", "worse"], "superlative form": ["the safest", "the most dangerous", "the best", "the most exciting", "the highest", "the worst"]}
S2 = [("Kısa sıfatlarda karşılaştırma “-er + than” ile yapılır.", True, ""), ("“good” sıfatının karşılaştırma hâli “gooder”dır.", False, "better"), ("Uzun sıfatlarda üstünlük “the most + sıfat” ile yapılır.", True, ""),
      ("“Skydiving is more dangerous than walking.” doğrudur.", True, ""), ("“It is the most cheapest.” doğrudur.", False, "the cheapest olmalı"), ("“as safe as” kadar güvenli demektir.", True, ""),
      ("“bad” sıfatının üstünlük hâli “the worst”tür.", True, ""), ("“Rafting is excitinger than chess.” doğrudur.", False, "more exciting olmalı"), ("Karşılaştırmada “than” kullanılır.", True, "")]
B2 = [("Paragliding is more exciting ___ fishing.", "than"), ("Bungee jumping is the ___ dangerous sport I have ever tried.", "most"), ("Walking is not as fast ___ running.", "as"),
      ("This helmet is ___ than that one. It's only 100 liras.", "cheaper"), ("For me, skiing is ___ than snowboarding. I'm good at it.", "easier"), ("Scuba diving is the ___ activity in our camp. Everybody wants to try it.", "most popular"),
      ("Yesterday was ___ than today. It was 40°C.", "hotter"), ("Mount Ağrı is the ___ mountain in Türkiye.", "highest"), ("This was the ___ holiday ever! It rained every day.", "worst"), ("Your score is ___ than mine. You are a better player.", "higher")]
H2 = ["than", "most", "as", "cheaper", "easier", "most popular", "hotter", "highest", "worst", "higher", "more", "then", "the best", "baddest"]
K[2] = ik(V2, G2, S2, B2, H2, 'cm', "Comparative ve superlative", ekstra=["a verb form"], ekk=[comp_s], ekz=[comp_s, sup_s], ekc=[sup_s],
  KC=[("Read the table: Rafting – 300 TL, Paragliding – 1500 TL, Climbing – 500 TL.<br>Which sentence is TRUE?", "Paragliding is the most expensive activity.", ["Rafting is more expensive than climbing.", "Climbing is the cheapest activity.", "Paragliding is cheaper than rafting."], "1500 TL en pahalı; 300 TL en ucuz.")])
SU = S1 + S2
UB = [("You must wear a ___ for safety.", "helmet"), ("Rafting is ___ than reading a book.", "more exciting"), ("It was the ___ day of my life! I loved it.", "best"), ("Skydiving is very ___. You need to be careful.", "dangerous"),
      ("Trekking is not as dangerous ___ bungee jumping.", "as"), ("My brother is ___ than me. He jumped first.", "braver"), ("We need climbing ___ like ropes and shoes.", "equipment"), ("Ölüdeniz is famous for ___.", "paragliding")]
U = iu([(V1, G1, None), (V2, G2, None)], SU, "Adventures", UB, ["helmet", "more exciting", "best", "dangerous", "as", "braver", "equipment", "paragliding", "than", "excitinger", "good"], ek=[comp_s, sup_s])
