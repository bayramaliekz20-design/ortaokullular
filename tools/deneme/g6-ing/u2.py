# 6. sınıf İngilizce · Unit 2: Classroom Life
K = {}

# ---------------- K1 Study routines and Present Progressive ----------------
V1 = [("review", "gözden geçirmek"), ("revise", "tekrar etmek"), ("practise", "alıştırma yapmak"), ("focus", "odaklanmak"), ("search", "araştırmak"), ("take notes", "not almak"),
      ("memorize", "ezberlemek"), ("underline", "altını çizmek"), ("concentrate", "konsantre olmak"), ("summarize", "özetlemek"), ("highlight", "vurgulamak, işaretlemek"),
      ("look up", "(sözlükte) bakmak"), ("prepare", "hazırlamak"), ("solve", "çözmek"), ("check", "kontrol etmek"), ("rest", "dinlenmek")]
OZ = [("I", "am"), ("He", "is"), ("She", "is"), ("We", "are"), ("They", "are"), ("You", "are"), ("My sister", "is"), ("The students", "are"), ("Ali and Can", "are"), ("Our teacher", "is")]
EY = [("read", "a book"), ("write", "an essay"), ("study", "Maths"), ("revise", "for the exam"), ("take", "notes"), ("solve", "a problem"), ("practise", "English"), ("search", "the internet"),
      ("make", "a poster"), ("listen", "to music"), ("swim", "in the pool"), ("run", "in the garden"), ("prepare", "a project"), ("sit", "at the desk"), ("review", "the notes")]
def pp_s(R):
    o, b = R.choice(OZ); v, r = R.choice(EY)
    if ('pp', o, v) in KUL: raise Atla
    KUL.add(('pp', o, v)); d = f"{b} {ing(v)}"
    yan = [f"{b} {v}", f"{'is' if b != 'is' else 'are'} {ing(v)}", f"{b} {v}ing" if ing(v) != v + "ing" else f"{b} {s3(v)}", f"{'am' if b != 'am' else 'is'} {ing(v)}", s3(v)]
    return q(f"Look! {o} ___ {r} now. ({v})", d, sec(R, d, [y for y in yan if y != d]), f"Present Progressive: {o} + {b} + {ing(v)}.")
def ing_s(R):
    v = R.choice(["swim", "run", "sit", "write", "make", "study", "dance", "cut", "come", "shop", "get", "lie", "tie", "plan", "take", "ride"])
    if ('ig', v) in KUL: raise Atla
    KUL.add(('ig', v)); d = ing(v)
    yan = sorted({v + "ing", v + v[-1] + "ing", v[:-1] + "ing" if v.endswith("e") else v + "eing", v + "s"} - {d})
    return q(f"What is the -ing form of “{v}”?", d, R.sample(yan, 3), f"{v} → {d}.")
ZMN = [("now", "pp"), ("right now", "pp"), ("at the moment", "pp"), ("Look!", "pp"), ("Listen!", "pp"), ("today", "pp"), ("every day", "sp"), ("usually", "sp"), ("on Fridays", "sp"), ("always", "sp"), ("every morning", "sp"), ("twice a week", "sp")]
def zmn_s(R):
    z, t = R.choice(ZMN)
    if ('zm', z) in KUL: raise Atla
    KUL.add(('zm', z))
    d = "Present Progressive (şimdiki zaman)" if t == "pp" else "Simple Present (geniş zaman)"
    return q(f"“{z}” zaman ifadesi en çok hangi zamanla kullanılır?", d, ["Simple Present (geniş zaman)" if t == "pp" else "Present Progressive (şimdiki zaman)", "Simple Past (geçmiş zaman)", "Future (gelecek zaman)"],
             "now, right now, at the moment, Look!, Listen! → şimdiki zaman; every day, usually, on Fridays → geniş zaman.")
KAR = [("I usually ___ my notes in the evening, but today I ___ a film. (review / watch)", "review – am watching"), ("She often ___ English, but right now she ___ Maths. (practise / study)", "practises – is studying"),
       ("We normally ___ to school, but today we ___ the bus. (walk / take)", "walk – are taking"), ("He ___ his homework every day. At the moment he ___ a break. (do / have)", "does – is having"),
       ("They ___ football on Fridays. Look! They ___ basketball now. (play / play)", "play – are playing"), ("My mum ___ at 7 every morning, but today she ___ late. (get up / sleep)", "gets up – is sleeping"),
       ("Kerem always ___ in the library. Now he ___ in the garden. (study / read)", "studies – is reading")]
def kar_s(R):
    i = R.randrange(len(KAR))
    if ('kr', i) in KUL: raise Atla
    KUL.add(('kr', i)); c, d = KAR[i]; a, b = d.split(" – "); be = b.split(" ")[0]
    v1, v2 = [x.strip() for x in c[c.rindex("(") + 1:-1].split("/")]
    ing1 = " ".join([ing(v1.split(" ")[0])] + v1.split(" ")[1:])
    v2s = s3(v2) if be == "is" else v2
    yan = [f"{b} – {a}", f"{a} – {be} {v2}", f"{be} {ing1} – {v2s}", f"{a} – {v2s}"]
    return q(c, d, sec(R, d, yan), "Rutin → geniş zaman (Simple Present); şu an olan → şimdiki zaman (Present Progressive).")
S1 = [("“right now” şimdiki zamanın ifadesidir.", True, ""), ("He/she/it ile Present Progressive'de “are” kullanılır.", False, "is kullanılır"),
      ("“swim” fiilinin -ing hâli “swimming”dir.", True, ""), ("“every day” şimdiki zamanla kullanılır.", False, "geniş zamanla kullanılır"), ("“revise” sınava hazırlanmak, tekrar etmek demektir.", True, ""),
      ("“They are studying now.” doğru bir cümledir.", True, ""), ("“write” fiilinin -ing hâli “writeing”dir.", False, "doğrusu writing"), ("“take notes” not almak demektir.", True, ""),
      ("Şimdiki zamanda yardımcı fiil am/is/are'dır.", True, ""), ("“She is study now.” doğru bir cümledir.", False, "doğrusu is studying"), ("“focus” odaklanmak demektir.", True, "")]
K1_K = L([("Which word means “not almak”?", "take notes", ["look up", "rest", "search"], "take notes = not almak."),
          ("Choose the correct sentence.", "She is reading now.", ["She reading now.", "She are reading now.", "She is read now."], "Present Progressive: is + reading.")])
K1_Z = L([("“Shh! The baby ___.” Choose the best answer.", "is sleeping", ["sleeps", "sleep", "are sleeping"], "“Shh!” şu anda olan bir eylemi gösterir."),
          ("What are you doing now? — ___", "I'm revising for the Science exam.", ["I revise every day.", "I usually revise at night.", "I revised yesterday."], "“now” sorusuna şimdiki zamanla cevap verilir.")])
K1_C = L([("Read: “It's 8 p.m. Selin usually watches TV at this time, but tonight she isn't watching TV. She is reviewing her notes because she has an exam tomorrow.” Which is true?", "Selin is studying tonight.", ["Selin is watching TV tonight.", "Selin never watches TV.", "Selin has an exam today."], "isn't watching TV, is reviewing her notes."),
          ("Find the mistake: “Look! The students is practising English in the garden.”", "is → are olmalı", ["practising → practise olmalı", "Look → Looks olmalı", "in → on olmalı"], "The students (çoğul) → are.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), pp_s, ing_s, dogru_s(S1, DS("Present Progressive"))], 15, tavan=3),
 'zor': uret(K1_Z + [pp_s, zmn_s, ing_s, kar_s, kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Present Progressive"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [kar_s, zmn_s, pp_s, oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None))], 15, tavan=3),
}

# ---------------- K2 Learning activities and numbers ----------------
BIR = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
ON_ = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
def yaz(n):
    if n < 20: return BIR[n]
    if n < 100: return ON_[n // 10] + ("-" + BIR[n % 10] if n % 10 else "")
    y, k = divmod(n, 100)
    return BIR[y] + " hundred" + (" and " + yaz(k) if k else "")
def sayi_s(R):
    n = R.randint(101, 999)
    if n % 10 == 0 and R.random() < 0.5: n += R.randint(1, 9)
    d = yaz(n); y, k = divmod(n, 100)
    yan = [d.replace(" and ", " "), yaz(y * 100 + (k % 10) * 10 + k // 10) if k >= 10 and k % 10 else yaz(n + 10), yaz(n + 100) if n < 900 else yaz(n - 100), yaz(n - 1)]
    return q(f"How do we say <b>{n}</b> in English?", d, sec(R, d, [x for x in yan if x != d]), f"{n} = {d}. İngiliz İngilizcesinde yüzlerden sonra “and” gelir.")
def sayi2_s(R):
    n = R.randint(101, 999); d = str(n)
    return q(f"“{yaz(n)}” hangi sayıdır?", d, sec(R, d, [str(n + 10) if n < 990 else str(n - 10), str(n + 100) if n < 900 else str(n - 100), str(int(str(n)[0] + str(n)[2] + str(n)[1])) if str(n)[1] != str(n)[2] else str(n + 1), str(n - 1)]), f"{yaz(n)} = {n}.")
SIRA = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 8: "eighth", 9: "ninth", 12: "twelfth", 20: "twentieth", 21: "twenty-first", 22: "twenty-second", 23: "twenty-third", 30: "thirtieth", 11: "eleventh", 13: "thirteenth", 15: "fifteenth"}
def sira_s(R):
    n = R.choice(list(SIRA)); d = SIRA[n]
    if ('sr', n) in KUL: raise Atla
    KUL.add(('sr', n))
    hata = {1: "oneth", 2: "twoth", 3: "threeth", 5: "fiveth", 8: "eightth", 9: "nineth", 12: "twelveth", 20: "twentyth", 21: "twenty-oneth", 22: "twenty-twoth", 23: "twenty-threeth", 30: "thirtyth"}.get(n, yaz(n) + "st")
    yan = [hata, yaz(n), SIRA.get(n + 1, yaz(n + 1) + "th"), (yaz(n) + "nd") if n != 2 else "secondth"]
    return q(f"What is the ordinal number of <b>{n}</b>? ({n}.)", d, sec(R, d, [y for y in yan if y != d]), f"{n}. = {d}. first, second, third düzensizdir; diğerleri -th alır (five → fifth, twelve → twelfth).")
V2 = [("task", "görev"), ("exercise", "alıştırma"), ("diary", "günlük"), ("method", "yöntem"), ("peer", "akran"), ("in pairs", "ikili olarak"), ("in groups", "gruplar hâlinde"),
      ("take turns", "sırayla yapmak"), ("together", "birlikte"), ("one after another", "birbiri ardına"), ("presentation", "sunum"), ("discuss", "tartışmak"), ("quiz", "kısa sınav"), ("goal", "hedef")]
ETK = [("Work with one friend. You are working ___.", "in pairs"), ("Five students are working on one project. They are working ___.", "in groups"),
       ("First Ali speaks, then Ece speaks, then Can speaks. They ___.", "take turns"), ("I write about my day in my ___ every night.", "diary"),
       ("My classmate checks my answers. This is ___ feedback.", "peer"), ("Our teacher gives us a short ___ every Friday.", "quiz"), ("We prepare a ___ and show it to the class.", "presentation")]
S2 = [("150 = one hundred and fifty.", True, ""), ("“first, second, third” düzensiz sıra sayılarıdır.", True, ""), ("12. = twelveth.", False, "doğrusu twelfth"),
      ("“in pairs” ikili olarak demektir.", True, ""), ("5. = fiveth.", False, "doğrusu fifth"), ("“peer” akran demektir.", True, ""), ("275 = two hundred and seventy-five.", True, ""),
      ("“take turns” sırayla yapmak demektir.", True, ""), ("21. = twenty-oneth.", False, "doğrusu twenty-first"), ("“diary” sözlük demektir.", False, "günlük demektir")]
K2_K = L([("Which word means “akran”?", "peer", ["task", "diary", "goal"], "peer = akran."),
          ("“Third” hangi sıra sayısıdır?", "3.", ["13.", "30.", "33."], "third = üçüncü.")])
K2_Z = L([("Our class is on the ___ floor. (5.)", "fifth", ["fiveth", "five", "fifteenth"], "five → fifth."),
          ("Which one is correct?", "three hundred and five", ["three hundreds and five", "three hundred five and", "three hundreds five"], "hundred çoğul eki almaz; yüzlerden sonra and gelir.")])
K2_C = L([("Read: “There are 348 students in our school. 175 of them are girls.” How many boys are there?", "one hundred and seventy-three", ["one hundred and seventy-five", "one hundred and eighty-three", "two hundred and seventy-three"], "348 − 175 = 173."),
          ("Ece is 3rd in the race and Mert is just behind her. What is Mert's place?", "fourth", ["third", "second", "fifth"], "3. olanın hemen arkası 4. (fourth).")])
K[2] = {
 'kolay': uret(K2_K + [sayi_s, sayi2_s, sira_s, kelime_tr(V2, bol=(0, 7)), kelime_en(V2, bol=(0, 7)), dogru_s(S2, DS("Numbers"))], 15, tavan=3),
 'zor': uret(K2_Z + [sayi_s, sira_s, bs(ETK, [w for w, _ in V2], 'etk'), kelime_tr(V2, bol=(7, None)), dogru_s(S2, YS("Numbers and activities"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [sayi_s, sayi2_s, sira_s, bs(ETK, [w for w, _ in V2], 'etk'), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("“I ___ English songs to improve my pronunciation.” Which verb fits best?", "practise", ["rest", "forget", "fail"], "practise = alıştırma yapmak."),
                  ("How do we say 200 in English?", "two hundred", ["two hundreds", "twenty", "two thousand"], "200 = two hundred.")]) +
               [pp_s, ing_s, sayi_s, sira_s, kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?")], 20, tavan=4),
 'zor': uret(L([("Which sentence talks about a routine?", "I review my notes every evening.", ["I am reviewing my notes now.", "Look! I am reviewing my notes.", "I am reviewing my notes at the moment."], "every evening → geniş zaman, rutin.")]) +
             [kar_s, zmn_s, pp_s, sayi2_s, bs(ETK, [w for w, _ in V2], 'etk'), oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Today is the 21st of May. Our class is doing a project. Ali and Ece are searching the internet and I am writing the report. We usually work in pairs, but today we are working in a group.” Which is NOT true?", "They are working in pairs today.", ["The date is the twenty-first of May.", "Ali and Ece are searching the internet.", "They usually work in pairs."], "Bugün grup hâlinde çalışıyorlar."),
                  ("Find the mistake: “Every day I am studying for two hours, but now I am resting.”", "am studying → study olmalı", ["resting → rest olmalı", "am resting → rest olmalı", "Every → Each olmalı"], "Every day → geniş zaman: I study.")]) +
                [kar_s, sayi_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("Classroom Life"), yanlis=True), sira_s], 20, tavan=4),
}
