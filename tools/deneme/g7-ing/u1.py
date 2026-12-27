# 7. sınıf İngilizce · Unit 1: Appearance and Personality
# K1 Describing appearance and personality · K2 Making comparisons
K = {}

# ---------------- K1 ----------------
V1 = [("generous", "cömert"), ("selfish", "bencil"), ("outgoing", "dışa dönük"), ("shy", "utangaç"), ("honest", "dürüst"), ("rude", "kaba"), ("polite", "kibar"), ("easygoing", "uysal, rahat"),
      ("stubborn", "inatçı"), ("helpful", "yardımsever"), ("curly", "kıvırcık"), ("straight", "düz (saç)"), ("slim", "ince, zayıf"), ("overweight", "kilolu"), ("medium height", "orta boylu"),
      ("freckles", "çil"), ("wavy", "dalgalı"), ("beard", "sakal"), ("moustache", "bıyık"), ("bald", "kel")]
GP = {"physical appearance (dış görünüş)": ["tall", "slim", "curly hair", "blue eyes", "freckles", "medium height", "wavy hair", "a beard", "overweight", "bald"],
      "personality (kişilik)": ["generous", "outgoing", "honest", "selfish", "stubborn", "polite", "helpful", "easygoing", "rude", "shy"]}
LK = [("What does your sister look like? — She ___ tall and slim.", "is"), ("What ___ your brother like? — He is friendly and helpful.", "is"), ("What ___ your parents look like? — They are tall.", "do"),
      ("What does he ___ like? — He has got short black hair.", "look"), ("What ___ she like? — She is very generous.", "is"), ("My father ___ got a grey moustache.", "has"),
      ("My cousins ___ got curly hair and green eyes.", "have"), ("She ___ blue eyes and long blonde hair.", "has"), ("He is medium height ___ straight brown hair.", "with"), ("Elif looks ___ her mother. They both have green eyes.", "like")]
QA = [("What does she look like?", "She is tall and has long wavy hair."), ("What is she like?", "She is kind and easygoing."), ("What do they look like?", "They are short and have dark hair."),
      ("What are they like?", "They are friendly and hardworking."), ("Who do you look like?", "I look like my father."), ("What does your teacher look like?", "She is slim and wears glasses."),
      ("What is your best friend like?", "He is honest and funny."), ("What colour is her hair?", "It is red and curly.")]
def qa_s(R):
    s, d = R.choice(_bos(QA, lambda x: ('qa', x[0]))); KUL.add(('qa', s))
    return q(f"Choose the best answer: “{s}”", d, sec(R, d, [y for x, y in QA if y != d]), "look like → dış görünüş; be like → kişilik sorar.")
TAN = [("She always shares her things with others.", "generous"), ("He never shares anything. He thinks only about himself.", "selfish"), ("She loves meeting new people and talking to them.", "outgoing"),
       ("He never tells lies.", "honest"), ("She doesn't like talking to strangers and her face goes red.", "shy"), ("He always helps his friends with their homework.", "helpful"),
       ("She never changes her mind, even when she is wrong.", "stubborn"), ("He always says “please” and “thank you”.", "polite"), ("She is relaxed and doesn't get angry easily.", "easygoing"),
       ("He interrupts people and shouts at them.", "rude")]
def tan_s(R):
    s, d = R.choice(_bos(TAN, lambda x: ('tan', x[0]))); KUL.add(('tan', s))
    return q(f"“{s}” Which adjective describes this person?", d, sec(R, d, [y for x, y in TAN if y != d]), f"{s} → {d}.")
S1 = [("“What is he like?” kişiliği sorar.", True, ""), ("“What does he look like?” kişiliği sorar.", False, "dış görünüşü sorar"), ("“generous” cömert demektir.", True, ""),
      ("“shy” dışa dönük demektir.", False, "utangaç demektir"), ("“curly hair” kıvırcık saç demektir.", True, ""), ("“She have got blue eyes.” doğru bir cümledir.", False, "doğrusu has got"),
      ("“stubborn” inatçı demektir.", True, ""), ("“honest” ve “dishonest” zıt anlamlıdır.", True, ""), ("“slim” kilolu demektir.", False, "ince, zayıf demektir"), ("“easygoing” rahat, uysal demektir.", True, "")]
K1_K = L([("“What does Ayşe look like?” Bu soru neyi sorar?", "Dış görünüşünü", ["Kişiliğini", "Yaşını", "Mesleğini"], "look like = dış görünüş."),
          ("Which word describes personality?", "generous", ["tall", "curly", "slim"], "generous (cömert) bir kişilik sıfatıdır.")])
K1_C = L([("Read: “My aunt is tall and slim. She has got long wavy hair. She is very outgoing and loves parties, but she can be stubborn sometimes.” Which is NOT true?", "She is shy and hates parties.", ["She has got wavy hair.", "She is tall.", "She can be stubborn."], "Metinde outgoing ve loves parties deniyor."),
          ("Find the mistake: “What does your brother like? — He is tall and has got brown eyes.”", "like → look like olmalı", ["does → do olmalı", "has got → have got olmalı", "tall → taller olmalı"], "Dış görünüş What does he look like? ile sorulur.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(V1, bol=(0, 10)), kelime_en(V1, bol=(0, 10)), gs(GP, "“{x}” describes …", ekstra=["a hobby", "a job"]), dogru_s(S1, DS("Appearance and personality"))], 15, tavan=3),
 'zor': uret([tan_s, qa_s, bs(LK, ["is", "are", "do", "does", "look", "has", "have", "with", "like"], 'lk', "look like → dış görünüş; be like → kişilik."), kelime_tr(V1, bol=(10, None)), dogru_s(S1, YS("Appearance and personality"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tan_s, qa_s, bs(LK, ["is", "are", "do", "does", "look", "has", "have", "with", "like"], 'lk'), oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(10, None)), gh(GP, "Which one is NOT about “{g}”?", degil=True)], 15, tavan=3),
}

# ---------------- K2 Comparisons ----------------
AD = ['tall', 'short', 'slim', 'young', 'old', 'friendly', 'funny', 'kind', 'clever', 'strong', 'heavy', 'good', 'bad', 'beautiful', 'intelligent', 'outgoing', 'generous', 'quiet', 'big', 'thin']
UZUN.update({'outgoing', 'generous', 'hardworking', 'helpful', 'patient'})
KISI = [("Ali", "Can"), ("My sister", "my brother"), ("Elif", "Zeynep"), ("My father", "my uncle"), ("This dog", "that cat"), ("Mert", "his cousin")]
def comp_s(R):
    a = R.choice(AD); x, y = R.choice(KISI)
    if ('cmp', a) in KUL: raise Atla
    KUL.add(('cmp', a)); c = comp(a)
    return q(f"{x} is ___ {y}.", f"{c} than", sec(R, f"{c} than", [f"{w} than" for w in comp_yanlis(a)] + [f"as {a} than"]), f"{a} → {c} than.")
def comp_s2(R):
    a = R.choice(AD)
    if ('cm2', a) in KUL: raise Atla
    KUL.add(('cm2', a)); c = comp(a)
    return q(f"What is the comparative form of “{a}”?", c, sec(R, c, comp_yanlis(a)), f"{a} → {c}.")
BC = [("She can play basketball well ___ she is tall.", "because"), ("He has a lot of friends ___ he is outgoing.", "because"), ("My brother is tall, ___ I am short.", "but"),
      ("I look ___ my mother. We both have brown eyes.", "like"), ("Ayşe is ___ than her sister. She is 1.70 m and her sister is 1.60 m.", "taller"), ("My grandfather is older ___ my grandmother.", "than"),
      ("Burak is clever ___ funny. Everyone likes him.", "and"), ("Selin is more generous ___ her brother.", "than"), ("He is very kind, ___ he can be stubborn sometimes.", "but"), ("Emre doesn't talk much ___ he is shy.", "because")]
def tab_s(R):
    ad = R.sample(["Ali", "Ece", "Mert", "Defne"], 2); h = R.sample(range(140, 181, 5), 2); yas = R.sample(range(10, 16), 2)
    tip = R.choice(['boy', 'yas'])
    tab = f"<table class='t'><tr><th></th><th>Height</th><th>Age</th></tr><tr><td>{ad[0]}</td><td>{h[0]} cm</td><td>{yas[0]}</td></tr><tr><td>{ad[1]}</td><td>{h[1]} cm</td><td>{yas[1]}</td></tr></table>"
    if ('tab', tuple(ad), tuple(h), tuple(yas), tip) in KUL: raise Atla
    KUL.add(('tab', tuple(ad), tuple(h), tuple(yas), tip))
    if tip == 'boy':
        d = f"{ad[0]} is taller than {ad[1]}." if h[0] > h[1] else f"{ad[0]} is shorter than {ad[1]}."
        yan = [f"{ad[0]} is shorter than {ad[1]}." if h[0] > h[1] else f"{ad[0]} is taller than {ad[1]}.", f"{ad[1]} is as tall as {ad[0]}.", f"{ad[0]} is the tallest of all people."]
    else:
        d = f"{ad[0]} is older than {ad[1]}." if yas[0] > yas[1] else f"{ad[0]} is younger than {ad[1]}."
        yan = [f"{ad[0]} is younger than {ad[1]}." if yas[0] > yas[1] else f"{ad[0]} is older than {ad[1]}.", f"{ad[1]} and {ad[0]} are the same age.", f"{ad[1]} is older than everyone."]
    return q(f"{tab}According to the table, which sentence is correct?", d, yan, "Tablodaki değerler karşılaştırılır.")
S2 = [("“good” sıfatının comparative hâli “better”dır.", True, ""), ("“beautiful” sıfatının comparative hâli “beautifuler”dır.", False, "more beautiful"), ("“friendly → friendlier” doğrudur.", True, ""),
      ("Karşılaştırma yaparken “than” kullanılır.", True, ""), ("“big → biger” doğrudur.", False, "bigger"), ("“bad” sıfatının comparative hâli “worse”tür.", True, ""),
      ("“because” sebep bildirir.", True, ""), ("“but” sebep bildirir.", False, "zıtlık bildirir"), ("“She looks like her mother.” annesine benziyor demektir.", True, ""), ("“outgoing → more outgoing” doğrudur.", True, "")]
K2_K = L([("Mert is 1.65 m. Can is 1.50 m. Mert is ___ Can.", "taller than", ["tall than", "more tall than", "tallest than"], "tall → taller than.")])
K2_C = L([("Read: “Deniz is older than Ece, but Ece is taller than Deniz. Ece is more outgoing than Deniz.” Which is correct?", "Deniz is shorter than Ece.", ["Ece is older than Deniz.", "Deniz is more outgoing than Ece.", "Deniz is taller than Ece."], "Ece is taller → Deniz is shorter."),
          ("Find the mistake: “My sister is more taller than me because she plays basketball.”", "more taller → taller olmalı", ["because → but olmalı", "me → I olmalı", "plays → play olmalı"], "Kısa sıfatlarda more kullanılmaz.")])
K[2] = {
 'kolay': uret(K2_K + [comp_s2, comp_s, bs(BC, ["because", "but", "and", "than", "like", "taller", "so"], 'bc'), dogru_s(S2, DS("Comparatives"))], 15, tavan=4),
 'zor': uret([comp_s, comp_s2, tab_s, bs(BC, ["because", "but", "and", "than", "like", "taller", "so"], 'bc'), dogru_s(S2, YS("Comparatives"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [tab_s, comp_s, oncul_s(S2), oncul_s(S2, 4), comp_s2], 15, tavan=4),
}

SU = S1 + S2
UB = [("My uncle is ___ than my father. He is 50 and my father is 45.", "older"), ("Which one describes personality? — ___", "patient"), ("She is very ___. She always helps old people.", "kind"),
      ("He is ___ than his brother because he exercises every day.", "stronger"), ("What ___ Selin look like? — She is slim and has got short hair.", "does"), ("Kerem is shy, ___ his sister is outgoing.", "but"),
      ("I can't lift this box. It is ___ than that one.", "heavier"), ("Our new teacher is very ___. She never shouts at us.", "patient")]
U = {
 'kolay': uret([tn(V1, "Which word means “{t}”?", 'v1U'), comp_s2, qa_s, gs(GP, "“{x}” is about …", 'gpU', ekstra=["a hobby", "a job"]), dogru_s(SU, DS("Appearance and personality")), bs(UB, ["older", "patient", "kind", "stronger", "does", "but", "heavier", "do"], 'ub')], 20, tavan=4),
 'zor': uret([tan_s, comp_s, tab_s, kv(V1, "What does “{k}” mean?", 'v1kU'), bs(UB, ["older", "patient", "kind", "stronger", "does", "but", "heavier", "do"], 'ub'), oncul_s(SU, 3), gh(GP, "Which one is about “{g}”?", ad='gpUg')], 20, tavan=4),
 'cokzor': uret([tab_s, tan_s, comp_s, oncul_s(SU, 4), dogru_s(SU, YS("Appearance and personality"), yanlis=True), gh(GP, "Which one is NOT about “{g}”?", degil=True, ad='gpUd'), bs(UB, ["older", "patient", "kind", "stronger", "does", "but", "heavier", "do"], 'ub')], 20, tavan=4),
}
