# 6. sınıf İngilizce · Unit 3: Personal Life
K = {}

# ---------------- K1 Appearance, clothes and possessions ----------------
V1 = [("bracelet", "bilezik"), ("necklace", "kolye"), ("wallet", "cüzdan"), ("trainers", "spor ayakkabı"), ("swimsuit", "mayo"), ("earrings", "küpe"), ("ring", "yüzük"),
      ("belt", "kemer"), ("watch", "kol saati"), ("backpack", "sırt çantası"), ("glasses", "gözlük"), ("freckles", "çil"), ("moustache", "bıyık"), ("beard", "sakal"),
      ("slim", "ince, zayıf"), ("plump", "tombul"), ("bald", "kel"), ("dimples", "gamze")]
HG = [("I", "have got"), ("You", "have got"), ("We", "have got"), ("They", "have got"), ("He", "has got"), ("She", "has got"), ("My cousin", "has got"), ("Ali and Elif", "have got"), ("The baby", "has got"), ("My grandparents", "have got")]
NES = ["a new bracelet", "blue eyes", "a leather wallet", "two cats", "curly hair", "a silver necklace", "freckles", "a big backpack", "new trainers", "a moustache"]
def hg_s(R):
    o, d = R.choice(HG); n = R.choice(NES)
    if ('hg', o, n) in KUL: raise Atla
    KUL.add(('hg', o, n)); w = "has got" if d == "have got" else "have got"
    return q(f"{o} ___ {n}.", d, sec(R, d, [w, "is got", "are got", "having got"]), f"I/you/we/they → have got; he/she/it → has got.")
HGS = [("___ your brother got a bike? — Yes, he has.", "Has"), ("___ they got a garden? — No, they haven't.", "Have"), ("___ she got long hair? — Yes, she has.", "Has"),
       ("___ you got a wallet? — Yes, I have.", "Have"), ("Has Murat got a beard? — No, he ___.", "hasn't"), ("Have your parents got a car? — Yes, they ___.", "have"),
       ("Has the cat got green eyes? — Yes, it ___.", "has"), ("Have you got any earrings? — No, I ___.", "haven't"), ("My sister ___ got a watch. She always asks me the time.", "hasn't"),
       ("We ___ got a swimsuit, so we can't swim today.", "haven't")]
WH = [("___ bag is this? — It's Ece's.", "Whose", "Sahiplik Whose ile sorulur."), ("___ is your bracelet? — It's on the table.", "Where", "Yer Where ile sorulur."),
      ("___ glasses are these? — They're my grandpa's.", "Whose", "Sahiplik Whose ile sorulur."), ("___ has got a red watch? — Kemal has.", "Who", "Kişi Who ile sorulur."),
      ("___ colour are her eyes? — They're brown.", "What", "Renk What colour ile sorulur."), ("___ trainers are these? — They're mine.", "Whose", "Sahiplik Whose ile sorulur."),
      ("___ is that girl with freckles? — She's my cousin.", "Who", "Kişi Who ile sorulur.")]
POS_ = [("This is my wallet. It's ___.", "mine"), ("That is your necklace. It's ___.", "yours"), ("These are Ali's trainers. They're ___.", "his"), ("This is Zeynep's ring. It's ___.", "hers"),
        ("That is our car. It's ___.", "ours"), ("Those are their bikes. They're ___.", "theirs"), ("Is this ___ belt, Can? — Yes, it's mine.", "your"), ("These earrings are ___. My mother gave them to me.", "mine")]
S1 = [("He/she/it ile “has got” kullanılır.", True, ""), ("“Whose” sahiplik sorar.", True, ""), ("“She have got a necklace.” doğru bir cümledir.", False, "doğrusu has got"),
      ("“bracelet” bilezik demektir.", True, ""), ("“Has she got a purse? — Yes, she has got.” kısa cevabı doğrudur.", False, "kısa cevap Yes, she has olur"), ("“wallet” cüzdan demektir.", True, ""),
      ("“trainers” antrenör demektir.", False, "spor ayakkabı demektir"), ("“mine” benimki demektir.", True, ""), ("“They hasn't got a car.” doğru bir cümledir.", False, "doğrusu haven't got"),
      ("“freckles” çil demektir.", True, ""), ("“beard” sakal demektir.", True, "")]
K1_K = L([("Which word means “kolye”?", "necklace", ["bracelet", "ring", "belt"], "necklace = kolye."),
          ("She ___ got long, wavy hair.", "has", ["have", "is", "are"], "she → has got.")])
K1_Z = L([("“Whose wallet is this?” What does this question ask?", "Bu cüzdan kimin?", ["Cüzdan nerede?", "Cüzdan ne renk?", "Cüzdan ne kadar?"], "Whose = kimin."),
          ("Choose the correct answer: “Have you got a swimsuit?”", "Yes, I have.", ["Yes, I have got.", "Yes, I has.", "Yes, I got."], "Kısa cevapta got kullanılmaz.")])
K1_C = L([("Read: “Mert has got short black hair and brown eyes. He hasn't got glasses, but he has got a watch. He always wears trainers.” Which is NOT true about Mert?", "He has got glasses.", ["He has got brown eyes.", "He has got a watch.", "He has got short black hair."], "He hasn't got glasses."),
          ("Find the mistake: “My brothers has got new backpacks and their trainers are white.”", "has → have olmalı", ["their → they olmalı", "are → is olmalı", "got → get olmalı"], "My brothers (çoğul) → have got.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(V1, bol=(0, 9)), kelime_en(V1, bol=(0, 9)), hg_s, bs(WH, ["Whose", "Who", "Where", "What", "When"], 'wh'), dogru_s(S1, DS("Have got and Whose"))], 15, tavan=3),
 'zor': uret(K1_Z + [hg_s, bs(HGS, ["Has", "Have", "has", "have", "hasn't", "haven't", "Is", "Are"], 'hgs', "Soru ve kısa cevaplarda: Have/Has … got? — Yes, … have/has. / No, … haven't/hasn't."), bs(POS_, ["mine", "yours", "his", "hers", "ours", "theirs", "your", "my", "her"], 'pos'), kelime_tr(V1, bol=(9, None)), dogru_s(S1, YS("Have got and Whose"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(HGS, ["Has", "Have", "has", "have", "hasn't", "haven't", "Is", "Are"], 'hgs'), bs(POS_, ["mine", "yours", "his", "hers", "ours", "theirs", "your", "my", "her"], 'pos'), bs(WH, ["Whose", "Who", "Where", "What", "When"], 'wh'), oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(9, None))], 15, tavan=3),
}

# ---------------- K2 Personality and comparisons ----------------
V2 = [("clever", "zeki"), ("polite", "kibar"), ("rude", "kaba"), ("patient", "sabırlı"), ("lazy", "tembel"), ("tidy", "düzenli"), ("messy", "dağınık"), ("caring", "şefkatli"),
      ("generous", "cömert"), ("selfish", "bencil"), ("honest", "dürüst"), ("shy", "utangaç"), ("friendly", "arkadaş canlısı"), ("hard-working", "çalışkan"), ("brave", "cesur"), ("funny", "komik")]
ZIT = [("polite", "rude"), ("lazy", "hard-working"), ("tidy", "messy"), ("generous", "selfish"), ("shy", "outgoing"), ("patient", "impatient"), ("brave", "scared"), ("honest", "dishonest")]
def zit_s(R):
    a, b = R.choice(ZIT)
    if R.random() < 0.5: a, b = b, a
    if ('zt', a) in KUL: raise Atla
    KUL.add(('zt', a))
    return q(f"What is the opposite of “{a}”?", b, sec(R, b, [x for p in ZIT for x in p if x not in (a, b)]), f"{a} ↔ {b}.")
SIF = ["tall", "short", "lazy", "funny", "tidy", "kind", "patient", "generous", "young", "old", "strong", "brave", "polite", "careful", "good", "bad", "big", "happy", "busy", "hard-working"]
UZUN.update({"patient", "generous", "polite", "hard-working", "careful", "honest"})
def comp_s(R):
    a = R.choice(SIF)
    if ('cp', a) in KUL: raise Atla
    KUL.add(('cp', a)); d = comp(a); n1, n2 = R.sample(["Ali", "Ece", "Can", "Zeynep", "My brother", "Selin", "Kerem", "Defne"], 2)
    return q(f"{n1} is ___ than {n2}. ({a})", d, R.sample(comp_yanlis(a), 3), f"Karşılaştırma: {a} → {d} than.")
def sup_s(R):
    a = R.choice(SIF)
    if ('su', a) in KUL: raise Atla
    KUL.add(('su', a)); d = sup(a)
    yan = sorted({"the " + comp(a), "the most " + a if not d.startswith("the most") else "the " + a + "est", "most " + a, "the " + a, d.replace("the ", "")} - {d})
    return q(f"Melis is ___ student in our class. ({a})", d, R.sample(yan, 3), f"Üstünlük: {a} → {d}.")
TAB = [("Ali", 150, 12), ("Ece", 145, 13), ("Can", 158, 11), ("Deniz", 140, 14)]
def tab_s(R):
    t = R.choice(["boy", "yaş"]); x = R.choice(["en", "kıyas"])
    tab = "<br>".join(f"{a}: {b} cm, {c} years old" for a, b, c in TAB)
    if x == "en":
        sf, i = (("the tallest", 1), ("the shortest", 1), ("the oldest", 2), ("the youngest", 2))[R.randrange(4)] if t == "boy" else (("the oldest", 2), ("the youngest", 2))[R.randrange(2)]
        key = max if sf in ("the tallest", "the oldest") else min; d = key(TAB, key=lambda r: r[i])[0]
        if ('tb', sf) in KUL: raise Atla
        KUL.add(('tb', sf))
        return q(f"{tab}<br>Who is {sf}?", d, [a for a, _, _ in TAB if a != d], f"Tabloya göre {sf}: {d}.")
    a, b = R.sample(TAB, 2); i = 1 if t == "boy" else 2; w = ("taller", "shorter") if i == 1 else ("older", "younger")
    if ('tk', a[0], b[0], i) in KUL: raise Atla
    KUL.add(('tk', a[0], b[0], i)); d = f"{a[0]} is {w[0] if a[i] > b[i] else w[1]} than {b[0]}."
    yan = [f"{a[0]} is {w[1] if a[i] > b[i] else w[0]} than {b[0]}.", f"{b[0]} is {w[0] if a[i] > b[i] else w[1]} than {a[0]}.", f"{a[0]} is {('the tallest' if i == 1 else 'the oldest')}."]
    if d == yan[2]: raise Atla
    return q(f"{tab}<br>Which sentence is correct?", d, yan, f"{a[0]}: {a[i]}, {b[0]}: {b[i]}.")
S2 = [("lazy → lazier → the laziest.", True, ""), ("Karşılaştırmada “than” kullanılır.", True, ""), ("good → gooder → the goodest.", False, "good → better → the best"),
      ("Uzun sıfatlarda “more / the most” kullanılır.", True, ""), ("big → biger.", False, "doğrusu bigger"), ("“polite” kaba demektir.", False, "kibar demektir; kaba rude'dur"),
      ("“patient” sabırlı demektir.", True, ""), ("“selfish” bencil demektir.", True, ""), ("bad → worse → the worst.", True, ""), ("“Ali is more tall than Can.” doğrudur.", False, "doğrusu taller than"),
      ("“generous” cömert demektir.", True, "")]
K2_K = L([("Which word means “sabırlı”?", "patient", ["polite", "lazy", "rude"], "patient = sabırlı."),
          ("A person who never works and sleeps all day is ___.", "lazy", ["hard-working", "tidy", "patient"], "lazy = tembel.")])
K2_Z = L([("Elif always says “please” and “thank you”. She is very ___.", "polite", ["rude", "selfish", "messy"], "Kibar kişi polite'tır."),
          ("Choose the correct sentence.", "My room is tidier than my brother's room.", ["My room is more tidy than my brother's room.", "My room is tidyer than my brother's room.", "My room is the tidier than my brother's room."], "tidy → tidier (y → i).")])
K2_C = L([("Read: “Kaan always shares his things with his friends. He also helps old people in the street.” Which words describe Kaan best?", "generous and caring", ["selfish and rude", "lazy and messy", "shy and impatient"], "Paylaşan ve yardım eden → cömert ve şefkatli."),
          ("Find the mistake: “Burak is the most funny boy in the class, but he is lazier than his sister.”", "the most funny → the funniest olmalı", ["lazier → more lazy olmalı", "than → then olmalı", "is → are olmalı"], "funny → the funniest.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 8)), kelime_en(V2, bol=(0, 8)), comp_s, zit_s, dogru_s(S2, DS("Personality and comparisons"))], 15, tavan=3),
 'zor': uret(K2_Z + [comp_s, sup_s, zit_s, tab_s, kelime_tr(V2, bol=(8, None)), dogru_s(S2, YS("Personality and comparisons"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [tab_s, sup_s, comp_s, oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(8, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Which word means “dürüst”?", "honest", ["brave", "funny", "shy"], "honest = dürüst."),
                  ("They ___ got two dogs.", "have", ["has", "is", "are"], "they → have got.")]) +
               [hg_s, comp_s, zit_s, kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?")], 20, tavan=4),
 'zor': uret(L([("“Whose necklace is this? — It's ___.” (Ayşe)", "hers", ["her", "she", "his"], "Ayşe'ninki → hers.")]) +
             [sup_s, tab_s, bs(HGS, ["Has", "Have", "has", "have", "hasn't", "haven't", "Is", "Are"], 'hgs'), bs(POS_, ["mine", "yours", "his", "hers", "ours", "theirs", "your", "my", "her"], 'pos'), comp_s, oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Ece has got long red hair and green eyes. Her sister Ela has got short hair. Ela is older and taller than Ece, but Ece is more patient.” Which is true?", "Ece is younger than Ela.", ["Ela has got long red hair.", "Ece is taller than Ela.", "Ela is more patient than Ece."], "Ela daha büyük → Ece daha küçük (younger)."),
                  ("Choose the correct sentence.", "Whose trainers are these? — They're Mert's. He has got the biggest feet in the class.", ["Who trainers are these? — They're Mert. He have got the bigger feet.", "Whose trainers is this? — It's Mert's. He has got the most big feet.", "Whose trainers are these? — They're Mert. He has the bigest feet."], "Whose + çoğul; has got; big → the biggest.")]) +
                [tab_s, sup_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("Personal Life"), yanlis=True), bs(WH, ["Whose", "Who", "Where", "What", "When"], 'wh')], 20, tavan=4),
}
