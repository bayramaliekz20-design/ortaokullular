# 6. sınıf İngilizce · Unit 5: Life in the Neighbourhood and City
K = {}

# ---------------- K1 Festivals and events: was / were ----------------
V1 = [("festival", "festival, şenlik"), ("audience", "seyirci"), ("musician", "müzisyen"), ("perform", "sahne almak"), ("raise money", "para toplamak"), ("stage", "sahne"),
      ("ticket", "bilet"), ("crowded", "kalabalık"), ("fireworks", "havai fişek"), ("charity", "hayır kurumu"), ("exhibition", "sergi"), ("concert", "konser"),
      ("decorate", "süslemek"), ("event", "etkinlik"), ("costume", "kostüm"), ("guest", "misafir")]
WO = [("I", "was"), ("He", "was"), ("She", "was"), ("It", "was"), ("We", "were"), ("They", "were"), ("You", "were"), ("The audience", "was"), ("The musicians", "were"), ("My parents", "were"),
      ("The concert", "was"), ("The tickets", "were"), ("Our teacher", "was"), ("The streets", "were")]
YER = ["at the festival yesterday", "on the stage last night", "very excited last weekend", "at the concert on Friday", "in the park two days ago", "very crowded last year", "at the exhibition last Sunday"]
def ww_s(R):
    o, d = R.choice(WO); y = R.choice(YER)
    if ('wo', o, y) in KUL: raise Atla
    KUL.add(('wo', o, y))
    return q(f"{o} ___ {y}.", d, sec(R, d, ["were" if d == "was" else "was", "is", "are", "be", "am"]), "I/he/she/it (tekil) → was; you/we/they (çoğul) → were.")
WN = [("The festival ___ boring. It was fantastic! (not)", "wasn't"), ("We ___ at home last night. We were at the concert. (not)", "weren't"), ("___ your parents at the show? — Yes, they were.", "Were"),
      ("___ the tickets expensive? — No, they weren't.", "Were"), ("___ Ali on the stage? — Yes, he was.", "Was"), ("Was the audience happy? — Yes, it ___.", "was"),
      ("Were you tired after the event? — No, I ___.", "wasn't"), ("The streets ___ empty. They were full of people. (not)", "weren't"), ("___ it cold at the festival? — No, it wasn't.", "Was"),
      ("I ___ at school yesterday because I was ill. (not)", "wasn't")]
TAG = [("The festival was amazing, ___?", "wasn't it"), ("The musicians were great, ___?", "weren't they"), ("You weren't at the concert, ___?", "were you"), ("Ali was on the stage, ___?", "wasn't he"),
       ("The tickets weren't cheap, ___?", "were they"), ("Selin wasn't tired, ___?", "was she"), ("We were lucky, ___?", "weren't we"), ("It wasn't crowded, ___?", "was it"), ("The guests were happy, ___?", "weren't they"), ("You were at the stage, ___?", "weren't you"), ("Elif was the singer, ___?", "wasn't she")]
GI = [("We decided ___ money for the animal shelter. (raise)", "to raise", "decide + to + fiil"), ("They enjoyed ___ to the band. (listen)", "listening", "enjoy + fiil-ing"),
      ("I want ___ in the school concert. (perform)", "to perform", "want + to + fiil"), ("She loves ___ the stage. (decorate)", "decorating", "love + fiil-ing"),
      ("We hope ___ the festival again next year. (visit)", "to visit", "hope + to + fiil"), ("My brother hates ___ in long queues. (wait)", "waiting", "hate + fiil-ing"),
      ("The musicians plan ___ a new song. (play)", "to play", "plan + to + fiil"), ("Do you like ___ fireworks? (watch)", "watching", "like + fiil-ing"),
      ("We need ___ tickets before Friday. (buy)", "to buy", "need + to + fiil"), ("My sister finished ___ the stage at 6. (decorate)", "decorating", "finish + fiil-ing"),
      ("They agreed ___ for the charity. (sing)", "to sing", "agree + to + fiil"), ("Ali can't stand ___ loud music. (hear)", "hearing", "can't stand + fiil-ing"),
      ("I would like ___ the exhibition. (see)", "to see", "would like + to + fiil"), ("The children kept ___ during the parade. (dance)", "dancing", "keep + fiil-ing")]
def gi_s(R):
    i = R.randrange(len(GI))
    if ('gi', i) in KUL: raise Atla
    KUL.add(('gi', i)); c, d, a = GI[i]; v = c[c.rindex("(") + 1:-1]
    alt = [x for x in ["to " + v, ing(v), v, "to " + ing(v), s3(v)] if x != d]
    return q(c, d, R.sample(alt, 3), a + ".")
S1 = [("“They was at the festival.” doğru bir cümledir.", False, "doğrusu They were"), ("I/he/she/it ile “was” kullanılır.", True, ""), ("decide'dan sonra to + yalın fiil gelir.", True, ""),
      ("“audience” seyirci demektir.", True, ""), ("“The festival was great, wasn't it?” soru eki doğrudur.", True, ""), ("“weren't” = were not.", True, ""),
      ("“perform” izlemek demektir.", False, "sahne almak demektir"), ("“We decided going to the concert.” doğrudur.", False, "doğrusu decided to go"), ("“raise money” para toplamak demektir.", True, ""),
      ("“Was they happy?” doğru bir sorudur.", False, "doğrusu Were they happy?"), ("enjoy'dan sonra fiil -ing alır.", True, "")]
K1_K = L([("Which word means “seyirci”?", "audience", ["musician", "stage", "ticket"], "audience = seyirci."),
          ("My friends ___ at the concert yesterday.", "were", ["was", "is", "am"], "my friends (çoğul) → were.")])
K1_Z = L([("“The concert was very crowded.” What does this mean?", "Konser çok kalabalıktı.", ["Konser çok sessizdi.", "Konser iptal edildi.", "Konser çok kısaydı."], "crowded = kalabalık."),
          ("Choose the correct question.", "Were the musicians good?", ["Was the musicians good?", "Did the musicians were good?", "Were the musicians was good?"], "Çoğul özne → Were …?")])
K1_C = L([("Read: “Last Saturday there was a charity festival in our neighbourhood. The musicians were fantastic, but the food wasn't very good. We decided to buy tickets for next year, too.” Which is NOT true?", "The food was delicious.", ["The festival was for charity.", "The musicians were fantastic.", "They decided to buy tickets for next year."], "the food wasn't very good."),
          ("Find the mistake: “The festival were wonderful and the audience enjoyed dancing.”", "were → was olmalı", ["enjoyed → enjoy olmalı", "dancing → to dance olmalı", "audience → audiences olmalı"], "The festival (tekil) → was.")])
K[1] = {
 'kolay': uret(K1_K + [ww_s, kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), dogru_s(S1, DS("Was and were"))], 15, tavan=4),
 'zor': uret(K1_Z + [ww_s, bs(WN, ["was", "were", "wasn't", "weren't", "Was", "Were", "is", "are"], 'wn', "Geçmişte be: was/were; olumsuz wasn't/weren't."), gi_s, kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Was and were"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(TAG, ["wasn't it", "weren't they", "were you", "wasn't he", "were they", "was she", "weren't we", "was it", "weren't you", "wasn't she", "didn't it", "isn't it"], 'tag', "Olumlu cümleye olumsuz, olumsuz cümleye olumlu soru eki gelir."), bs(WN, ["was", "were", "wasn't", "weren't", "Was", "Were", "is", "are"], 'wn'), gi_s, oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None))], 15, tavan=3),
}

# ---------------- K2 Transportation and prepositions ----------------
V2 = [("underground", "metro"), ("tram", "tramvay"), ("lorry", "kamyon"), ("ferry", "vapur"), ("motorcycle", "motosiklet"), ("van", "minibüs, kamyonet"), ("on foot", "yürüyerek"),
      ("traffic jam", "trafik sıkışıklığı"), ("bus stop", "otobüs durağı"), ("crossroads", "kavşak"), ("pedestrian", "yaya"), ("passenger", "yolcu"), ("bridge", "köprü"), ("station", "istasyon")]
BY = [("Ece goes to school ___ bus.", "by", "Araçla gitmek: by + araç."), ("I usually walk. I go to school ___ foot.", "on", "Yürüyerek: on foot."), ("We crossed the Bosphorus ___ ferry.", "by", "by ferry."),
      ("My uncle travels to work ___ tram.", "by", "by tram."), ("The museum opens ___ 9 a.m.", "at", "Saatlerle at."), ("We have a festival ___ Saturday.", "on", "Günlerle on."),
      ("My birthday is ___ June.", "in", "Aylarla in."), ("The concert started ___ 2023.", "in", "Yıllarla in."), ("We usually go swimming ___ summer.", "in", "Mevsimlerle in."),
      ("Schools open ___ September.", "in", "Aylarla in."), ("The bus leaves ___ half past seven.", "at", "Saatlerle at."), ("We visit our grandparents ___ Sundays.", "on", "Günlerle on.")]
YON = [("The bank is ___ the school and the café.", "between", "between = arasında"), ("The bus stop is ___ the bank. You can see it from the bank's door.", "in front of", "in front of = önünde"),
       ("The car park is ___ the supermarket. You can't see it from the street.", "behind", "behind = arkasında"), ("The pharmacy is ___ the bakery. They are side by side.", "next to", "next to = yanında"),
       ("The cinema is ___ the park. You cross the street to get there.", "opposite", "opposite = karşısında"), ("The bus stop is ___ the post office and the bank. The post office is on its left and the bank is on its right.", "between", "between = arasında"),
       ("Walk ___ the bridge and turn left.", "across", "across = karşıya geçerek"), ("Go straight ___ and the station is on your right.", "ahead", "go straight ahead = dümdüz git")]
QQ = [("___ do you go to school? — By underground.", "How"), ("___ does it take? — About 20 minutes.", "How long"), ("___ is the station from here? — It's 2 kilometres.", "How far"),
      ("___ is the ticket? — It's 15 lira.", "How much"), ("___ does the ferry leave? — At 6.15.", "What time"), ("___ is the nearest bus stop? — It's next to the bank.", "Where"),
      ("___ do you take the tram? — Twice a day.", "How often")]
S2 = [("“by foot” doğrudur.", False, "doğrusu on foot"), ("Günlerle “on”, aylarla “in”, saatlerle “at” kullanılır.", True, ""), ("“ferry” vapur demektir.", True, ""),
      ("“lorry” kamyon demektir.", True, ""), ("“between” iki şeyin arasında demektir.", True, ""), ("“opposite” yanında demektir.", False, "karşısında demektir"),
      ("“How far” mesafe sorar.", True, ""), ("“How long” fiyat sorar.", False, "süre sorar; fiyat How much'tır"), ("“underground” metro demektir.", True, ""), ("“My birthday is on May.” doğrudur.", False, "doğrusu in May"),
      ("“passenger” yolcu demektir.", True, "")]
K2_K = L([("Which word means “tramvay”?", "tram", ["lorry", "ferry", "van"], "tram = tramvay."),
          ("Can goes to school ___ foot.", "on", ["by", "in", "at"], "on foot = yürüyerek.")])
K2_Z = L([("You want to cross the sea from Eminönü to Kadıköy. Which vehicle do you take?", "a ferry", ["a lorry", "a tram", "a motorcycle"], "Denizi geçmek için vapur (ferry)."),
          ("“How long does it take to get to school?” What does this question ask?", "Okula gitmenin ne kadar sürdüğünü", ["Okulun ne kadar uzak olduğunu", "Biletin fiyatını", "Okulun nerede olduğunu"], "How long = ne kadar sürer.")])
K2_C = L([("Read: “The library is opposite the park. The bakery is next to the library, and the bus stop is in front of the bakery.” Where is the bus stop?", "in front of the bakery, near the library", ["behind the park", "between the park and the library", "under the bridge"], "the bus stop is in front of the bakery."),
          ("Find the mistake: “On Monday I go to school by foot at 8 o'clock.”", "by foot → on foot olmalı", ["On → In olmalı", "at → on olmalı", "go → goes olmalı"], "Yürüyerek: on foot.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 7)), kelime_en(V2, bol=(0, 7)), bs(BY, ["by", "on", "in", "at", "with"], 'by'), dogru_s(S2, DS("Transport and prepositions"))], 15, tavan=4),
 'zor': uret(K2_Z + [bs(BY, ["by", "on", "in", "at", "with"], 'by'), bs(YON, ["between", "in front of", "behind", "next to", "opposite", "under", "across", "ahead"], 'yon'), bs(QQ, ["How", "How long", "How far", "How much", "What time", "Where", "How often"], 'qq'), kelime_tr(V2, bol=(7, None)), dogru_s(S2, YS("Transport and prepositions"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bs(YON, ["between", "in front of", "behind", "next to", "opposite", "under", "across", "ahead"], 'yon'), bs(QQ, ["How", "How long", "How far", "How much", "What time", "Where", "How often"], 'qq'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(7, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Which word means “sahne”?", "stage", ["ticket", "guest", "event"], "stage = sahne."),
                  ("Which vehicle carries heavy goods on roads?", "a lorry", ["a ferry", "a tram", "an underground"], "lorry = kamyon.")]) +
               [ww_s, bs(BY, ["by", "on", "in", "at", "with"], 'by'), kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?")], 20, tavan=5),
 'zor': uret(L([("“There were a lot of people at the festival.” Which word means the same as “a lot of people”?", "crowded", ["empty", "quiet", "boring"], "Çok insan → kalabalık.")]) +
             [ww_s, gi_s, bs(WN, ["was", "were", "wasn't", "weren't", "Was", "Were", "is", "are"], 'wn'), bs(YON, ["between", "in front of", "behind", "next to", "opposite", "under", "across", "ahead"], 'yon'), bs(QQ, ["How", "How long", "How far", "How much", "What time", "Where", "How often"], 'qq'), oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Yesterday there was a big traffic jam on the bridge, so we went to the concert by underground. It was faster. The concert was at 8 p.m. and we weren't late.” Why did they take the underground?", "Because there was a traffic jam on the bridge.", ["Because the concert was at 9 p.m.", "Because they were late.", "Because the underground was closed."], "There was a big traffic jam … so we went by underground."),
                  ("Choose the correct sentence.", "We were at the festival on Saturday, and we went there by tram.", ["We was at the festival in Saturday, and we went there by tram.", "We were at the festival on Saturday, and we went there on tram.", "We were at the festival at Saturday, and we went there by foot."], "were; on Saturday; by tram.")]) +
                [bs(TAG, ["wasn't it", "weren't they", "were you", "wasn't he", "were they", "was she", "weren't we", "was it", "weren't you", "wasn't she", "didn't it", "isn't it"], 'tag'), gi_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("City life"), yanlis=True)], 20, tavan=4),
}
