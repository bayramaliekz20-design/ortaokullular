# 6. sınıf İngilizce · Unit 8: Life in the Universe and Future
K = {}

# ---------------- K1 Planets and extreme weather ----------------
GEZ = [("Mercury", "the closest planet to the Sun"), ("Venus", "the hottest planet"), ("Earth", "the only planet with life (as far as we know)"), ("Mars", "the Red Planet"),
       ("Jupiter", "the biggest planet"), ("Saturn", "the planet with beautiful rings"), ("Neptune", "the farthest planet from the Sun")]
SIRA = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
def sira_s(R):
    i = R.randrange(8)
    if ('gs', i) in KUL: raise Atla
    KUL.add(('gs', i)); o = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth"][i]
    return q(f"Which is the <b>{o}</b> planet from the Sun?", SIRA[i], sec(R, SIRA[i], [x for x in SIRA if x != SIRA[i]]), "Order: " + ", ".join(SIRA) + ".")
def yakin_s(R):
    i, j = sorted(R.sample(range(8), 2))
    if ('yk', i, j) in KUL: raise Atla
    KUL.add(('yk', i, j)); t = R.choice(["closer to", "farther from"]); d = SIRA[i] if t == "closer to" else SIRA[j]
    o = [SIRA[i], SIRA[j]]; R.shuffle(o)
    return q(f"Which planet is <b>{t}</b> the Sun: {o[0]} or {o[1]}?", d, sec(R, d, [x for x in SIRA if x != d]), "Order from the Sun: " + ", ".join(SIRA) + ".")
V1 = [("orbit", "yörünge"), ("atmosphere", "atmosfer"), ("gravity", "yer çekimi"), ("planet", "gezegen"), ("star", "yıldız"), ("astronaut", "astronot"), ("spaceship", "uzay gemisi"),
      ("telescope", "teleskop"), ("blizzard", "kar fırtınası"), ("flood", "sel"), ("drought", "kuraklık"), ("hurricane", "kasırga"), ("lightning", "şimşek"), ("thunder", "gök gürültüsü"),
      ("heatwave", "sıcak hava dalgası"), ("earthquake", "deprem")]
HV = [("There was no rain for six months. Plants died because of the ___.", "drought"), ("It rained for three days and the river overflowed. There was a ___.", "flood"),
      ("There was heavy snow and strong wind. We stayed at home because of the ___.", "blizzard"), ("Very strong winds destroyed the houses near the sea. It was a ___.", "hurricane"),
      ("First we saw the ___ in the sky, then we heard the thunder.", "lightning"), ("It was 45 °C for a week. People suffered from the ___.", "heatwave"),
      ("The ground shook and some buildings fell down. It was an ___.", "earthquake"),
      ("We heard a loud ___ after the lightning, and the baby woke up.", "thunder"), ("Farmers can't grow vegetables when there is a long ___.", "drought"), ("The streets were under water after the ___.", "flood")]
S1 = [("Jupiter is the biggest planet.", True, ""), ("Venus is the hottest planet.", True, ""), ("Mercury is the farthest planet from the Sun.", False, "it is the closest"),
      ("“flood” sel demektir.", True, ""), ("“drought” sel demektir.", False, "kuraklık demektir"), ("Mars is called the Red Planet.", True, ""), ("Saturn has got beautiful rings.", True, ""),
      ("“gravity” yer çekimi demektir.", True, ""), ("Earth is the fifth planet from the Sun.", False, "it is the third"), ("“blizzard” kar fırtınası demektir.", True, ""), ("“orbit” yörünge demektir.", True, "")]
K1_K = L([("Which planet is the biggest?", "Jupiter", ["Mars", "Venus", "Mercury"], "Jupiter en büyük gezegendir."),
          ("Which word means “yörünge”?", "orbit", ["gravity", "atmosphere", "planet"], "orbit = yörünge.")])
K1_Z = L([("Why is Mars called “the Red Planet”?", "Because its soil looks red.", ["Because it is very hot.", "Because it has got rings.", "Because it is the closest to the Sun."], "Mars'ın toprağı kırmızımsı görünür."),
          ("Which is NOT an extreme weather event?", "a sunny spring day", ["a hurricane", "a blizzard", "a heatwave"], "Güneşli bahar günü aşırı hava olayı değildir.")])
K1_C = L([("Read: “This planet is the closest to the Sun, but it is not the hottest one. The hottest planet is its neighbour, because of its thick atmosphere.” Which planets are they?", "Mercury and Venus", ["Mars and Jupiter", "Earth and Mars", "Saturn and Neptune"], "En yakın Merkür; en sıcak, kalın atmosferli komşusu Venüs."),
          ("Find the mistake: “Saturn is the bigest planet and Mercury is the closest planet to the Sun.”", "Saturn is the bigest → Jupiter is the biggest olmalı", ["closest → closer olmalı", "is → are olmalı", "Mercury → Mars olmalı"], "En büyük gezegen Jupiter'dir; big → the biggest.")])
K[1] = {
 'kolay': uret(K1_K + [tn(GEZ, "Which planet is {t}?", 'gez'), kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), sira_s, dogru_s(S1, DS("Planets and weather"))], 15, tavan=3),
 'zor': uret(K1_Z + [yakin_s, kv(GEZ, "Which sentence is true about {k}?", 'gez2'), bs(HV, [w for w, _ in V1[8:]], 'hv'), kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Planets and weather"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(HV, [w for w, _ in V1[8:]], 'hv'), sira_s, oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None))], 15, tavan=4),
}

# ---------------- K2 Life on Earth in the future: will / be going to ----------------
V2 = [("technology", "teknoloji"), ("population", "nüfus"), ("invent", "icat etmek"), ("predict", "tahmin etmek"), ("run out", "tükenmek"), ("future", "gelecek"),
      ("robot", "robot"), ("space station", "uzay istasyonu"), ("electric car", "elektrikli araba"), ("renewable energy", "yenilenebilir enerji"), ("probably", "muhtemelen"), ("discover", "keşfetmek")]
GT = [("Look at those dark clouds! It ___ rain.", "is going to", "Gözle görülen kanıt → be going to."), ("I think people ___ live on Mars one day.", "will", "I think → düşünceye dayalı tahmin: will."),
      ("We have bought the tickets. We ___ visit the space museum on Saturday.", "are going to", "Önceden yapılmış plan → be going to."), ("Maybe robots ___ do our homework in the future.", "will", "Maybe → tahmin: will."),
      ("She has got her paints. She ___ paint a picture of the planets.", "is going to", "Plan / niyet → be going to."), ("I hope scientists ___ find water on other planets.", "will", "I hope → will."),
      ("Be careful! You ___ fall off the ladder!", "are going to", "Görülen kanıt → be going to."), ("Probably cars ___ fly in 2100.", "will", "probably → will."),
      ("My brother has saved money. He ___ buy a telescope.", "is going to", "Plan → be going to."), ("I'm sure the population ___ grow in the future.", "will", "I'm sure → will."),
      ("Watch out! That glass ___ fall!", "is going to", "Görülen kanıt → be going to."), ("Perhaps we ___ have holidays in space.", "will", "Perhaps → tahmin: will."),
      ("They have decided. They ___ build a new space station next year.", "are going to", "Karar verilmiş plan → be going to."), ("I believe doctors ___ cure many illnesses in the future.", "will", "I believe → will."),
      ("The sky is clear and the sun is shining. It ___ be a hot day.", "is going to", "Görülen kanıt → be going to."), ("In my opinion, schools ___ use more robots.", "will", "In my opinion → will."),
      ("Mert has bought a ticket. He ___ watch the rocket launch tomorrow.", "is going to", "Plan → be going to."), ("I expect electric cars ___ be cheaper in ten years.", "will", "I expect → will.")]
def gt_s(R):
    i = R.randrange(len(GT))
    if ('gt', i) in KUL: raise Atla
    KUL.add(('gt', i)); c, d, a = GT[i]
    if d == "will": alt = ["is going", "wills", "will to"]
    else:
        be = d.split(" ")[0]; alt = [("are" if be == "is" else "is") + " going to", be + " going", "going to"]
    return q(c, d, alt, a)
FN = [("Robots ___ (not) replace teachers, I think.", "won't"), ("___ people live on the Moon in 2100? — I think so.", "Will"), ("Will cities be bigger? — Yes, they ___.", "will"),
      ("We ___ (not) run out of water if we save it.", "won't"), ("___ you going to watch the rocket launch? — Yes, I am.", "Are"), ("___ she going to become an astronaut? — No, she isn't.", "Is"),
      ("Will cars use petrol in the future? — No, they ___.", "won't"), ("I ___ (not) going to be late tomorrow.", "am not"),
      ("___ the robots clean our houses? — Yes, they will.", "Will"), ("Will we have flying cars? — Maybe, but they ___ be cheap. (not)", "won't"), ("Is it going to snow? — No, it ___.", "isn't"),
      ("___ they going to invent new machines? — Yes, they are.", "Are"), ("Will Ayşe become an astronaut? — Yes, she ___.", "will")]
TAG = [("The Earth will become warmer, ___?", "won't it"), ("They are going to build robots, ___?", "aren't they"), ("You won't forget me, ___?", "will you"), ("She is going to visit the planetarium, ___?", "isn't she"),
       ("People will live longer, ___?", "won't they"), ("We aren't going to be late, ___?", "are we")]
S2 = [("Gözle görülen kanıt varsa be going to kullanılır.", True, ""), ("will'den sonra fiil yalın gelir.", True, ""), ("“She will lives on Mars.” doğrudur.", False, "doğrusu will live"),
      ("won't = will not.", True, ""), ("“I think” ile tahmin yaparken genellikle will kullanılır.", True, ""), ("“predict” tahmin etmek demektir.", True, ""), ("“run out” artmak demektir.", False, "tükenmek demektir"),
      ("“They is going to build a station.” doğrudur.", False, "doğrusu They are going to"), ("“population” nüfus demektir.", True, ""), ("“invent” icat etmek demektir.", True, "")]
K2_K = L([("Which word means “icat etmek”?", "invent", ["predict", "discover", "run out"], "invent = icat etmek."),
          ("I think robots ___ help us at home.", "will", ["are", "did", "was"], "I think → will.")])
K2_Z = L([("“Oil will run out one day.” What does this mean?", "Petrol bir gün tükenecek.", ["Petrol bir gün ucuzlayacak.", "Petrol her yerde bulunacak.", "Petrol dün bitti."], "run out = tükenmek."),
          ("Which sentence shows a plan?", "We are going to visit the science centre next Sunday.", ["I think we will visit a science centre one day.", "Maybe it will be sunny.", "Look! It's going to rain."], "Önceden karar verilmiş plan → be going to.")])
K2_C = L([("Read: “Scientists predict that the world population will be about 10 billion in 2050. People will need more food and water. Many countries are going to use more renewable energy.” Which is a prediction about food?", "People will need more food.", ["Countries are going to stop using energy.", "The population will be smaller.", "People will need less water."], "People will need more food and water."),
          ("Find the mistake: “Look at the sky! I think it will rains soon.”", "will rains → is going to rain olmalı", ["Look → Looks olmalı", "sky → skies olmalı", "soon → yesterday olmalı"], "Görülen kanıt (Look at the sky!) → is going to rain; ayrıca will'den sonra fiil yalın gelir.")])
K[2] = {
 'kolay': uret(K2_K + [gt_s, kelime_tr(V2, bol=(0, 6)), kelime_en(V2, bol=(0, 6)), dogru_s(S2, DS("Will and be going to"))], 15, tavan=4),
 'zor': uret(K2_Z + [gt_s, bs(FN, ["won't", "Will", "will", "Are", "Is", "am not", "isn't", "don't"], 'fn', "Gelecek zaman: will / won't; be going to: am/is/are going to."), kelime_tr(V2, bol=(6, None)), dogru_s(S2, YS("Will and be going to"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [gt_s, bs(TAG, ["won't it", "aren't they", "will you", "isn't she", "won't they", "are we", "doesn't it", "didn't they"], 'tag', "Olumlu cümle → olumsuz etiket; olumsuz cümle → olumlu etiket."), bs(FN, ["won't", "Will", "will", "Are", "Is", "am not", "isn't", "don't"], 'fn'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(6, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Which word means “kuraklık”?", "drought", ["flood", "blizzard", "storm"], "drought = kuraklık."),
                  ("Which planet has got beautiful rings?", "Saturn", ["Mars", "Mercury", "Venus"], "Saturn halkalarıyla ünlüdür.")]) +
               [sira_s, gt_s, kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?"), tn(GEZ, "{t} — which planet is it?", 'gezU')], 20, tavan=4),
 'zor': uret(L([("“Look! The astronaut ___ walk on the Moon.” (We can see him getting out of the spaceship.)", "is going to", ["will", "walks", "walked"], "Görülen kanıt → be going to.")]) +
             [bs(HV, [w for w, _ in V1[8:]], 'hv'), gt_s, bs(FN, ["won't", "Will", "will", "Are", "Is", "am not", "isn't", "don't"], 'fn'), yakin_s, kv(GEZ, "{k} — which description is correct?", 'gezU2'), oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Ayşe wants to be an astronaut. She has already joined a space camp for next summer. She thinks people will travel to Mars in the future.” Which sentence is a plan, not a prediction?", "She is going to join a space camp next summer.", ["People will travel to Mars.", "She will probably be famous.", "Mars will be like Earth."], "Önceden karar verilmiş plan → be going to."),
                  ("Choose the correct sentence.", "I think the population will grow, and we are going to need more renewable energy.", ["I think the population will grows, and we going to need more energy.", "I think the population is grow, and we will to need more energy.", "I think the population will growing, and we are going need energy."], "will + yalın fiil; are going to + yalın fiil.")]) +
                [gt_s, bs(TAG, ["won't it", "aren't they", "will you", "isn't she", "won't they", "are we", "doesn't it", "didn't they"], 'tag'), oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("Universe and Future"), yanlis=True), yakin_s], 20, tavan=4),
}
