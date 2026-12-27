# 7. sınıf İngilizce · Unit 3: Biographies
# K1 Past events: was/were and regular verbs · K2 Irregular verbs and life stories
K = {}

# ---------------- K1 ----------------
REG = ['move', 'die', 'graduate', 'marry', 'study', 'start', 'work', 'live', 'travel', 'play', 'stop', 'want', 'try', 'decide', 'invent', 'discover', 'visit', 'design', 'plan', 'retire']
def reg_s(R):
    v = R.choice(REG)
    if ('rg', v) in KUL: raise Atla
    KUL.add(('rg', v)); p = past(v)
    return q(f"What is the past form of “{v}”?", p, sec(R, p, past_yanlis(v)), f"{v} → {p}.")
WW = [("I", "was"), ("You", "were"), ("He", "was"), ("She", "was"), ("We", "were"), ("They", "were"), ("My grandfather", "was"), ("The scientists", "were"), ("Atatürk", "was"), ("My parents", "were")]
TM = ["at home yesterday", "a famous writer", "very hardworking", "in Ankara in 1990", "happy at the ceremony", "born in Thessaloniki", "students at that school", "tired after the trip"]
def ww_s(R):
    o, d = R.choice(WW); t = R.choice(TM)
    if ('ww', o, t) in KUL or (t == "a famous writer" and d == "were") or (t == "students at that school" and d == "was"): raise Atla
    KUL.add(('ww', o, t))
    return q(f"{o} ___ {t}.", d, sec(R, d, ["was", "were", "is", "are", "be"]), "I/he/she/it → was; you/we/they → were.")
NEG = [("She ___ born in İzmir. She was born in Bursa.", "wasn't"), ("They ___ at the concert last night. They were at home.", "weren't"), ("He ___ to London in 2010. He moved there in 2015.", "didn't move"),
       ("___ she graduate from university? — Yes, she did.", "Did"), ("Where ___ he born? — In Samsun.", "was"), ("___ they famous? — Yes, they were.", "Were"), ("When ___ she get married? — In 1998.", "did"),
       ("Marie Curie ___ two Nobel Prizes.", "won"), ("We ___ interested in history when we were children.", "were"), ("He didn't ___ in Paris. He lived in Rome.", "live")]
YL = [("Mustafa Kemal Atatürk", "was born in Thessaloniki in 1881"), ("Marie Curie", "discovered radium and polonium"), ("Aziz Sancar", "won the Nobel Prize in Chemistry in 2015"),
      ("Neil Armstrong", "walked on the Moon in 1969"), ("Thomas Edison", "invented the light bulb"), ("Alexander Graham Bell", "invented the telephone"), ("Cahit Arf", "was a famous Turkish mathematician"),
      ("Mimar Sinan", "designed the Selimiye Mosque")]
def yl_s(R):
    k, t = R.choice(_bos(YL, lambda x: ('yl', x[0]))); KUL.add(('yl', k))
    return q(f"Who {t}?", k, sec(R, k, [x for x, _ in YL if x != k]), f"{k} {t}.")
S1 = [("I/he/she/it ile “was” kullanılır.", True, ""), ("“They was happy.” doğru bir cümledir.", False, "they → were"), ("Düzenli fiiller geçmiş zamanda -ed alır.", True, ""),
      ("“study” fiilinin geçmiş hâli “studyed”dir.", False, "studied"), ("“stop” fiilinin geçmiş hâli “stopped”dır.", True, ""), ("Olumsuz cümlede “didn't + fiilin yalın hâli” kullanılır.", True, ""),
      ("“He didn't moved.” doğrudur.", False, "didn't move"), ("“graduate” mezun olmak demektir.", True, ""), ("“be born” doğmak demektir.", True, ""), ("“Did she born in 1990?” doğrudur.", False, "Was she born…?")]
K1_K = L([("Which word means “mezun olmak”?", "graduate", ["retire", "marry", "grow up"], "graduate (from) = mezun olmak.")])
K1_C = L([("Read: “Ahmet was born in Rize in 1975. He graduated from medical school in 1999 and moved to İstanbul. He worked as a doctor for 20 years and retired in 2019.” Which is NOT true?", "He moved to Rize after graduation.", ["He was born in 1975.", "He worked as a doctor.", "He retired in 2019."], "Mezuniyetten sonra İstanbul'a taşındı."),
          ("Find the mistake: “She was graduate from university in 2005 and married in 2008.”", "was graduate → graduated olmalı", ["married → marry olmalı", "in → on olmalı", "from → to olmalı"], "Geçmiş zamanda graduate → graduated; was gerekmez.")])
K[1] = {
 'kolay': uret(K1_K + [reg_s, ww_s, yl_s, dogru_s(S1, DS("Simple Past"))], 15, tavan=4),
 'zor': uret([reg_s, ww_s, bs(NEG, ["wasn't", "weren't", "didn't move", "Did", "was", "Were", "did", "won", "were", "live", "lived", "Was"], 'ng', "Geçmiş zamanda olumsuz: wasn't/weren't ya da didn't + yalın fiil; soru: Was/Were …? Did … + yalın fiil?"), yl_s, dogru_s(S1, YS("Simple Past"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(NEG, ["wasn't", "weren't", "didn't move", "Did", "was", "Were", "did", "won", "were", "live", "lived", "Was"], 'ng'), oncul_s(S1), oncul_s(S1, 4), reg_s, ww_s], 15, tavan=3),
}

# ---------------- K2 ----------------
IV = ['go', 'become', 'write', 'begin', 'grow', 'win', 'leave', 'teach', 'meet', 'know', 'think', 'send', 'tell', 'lose', 'speak', 'choose', 'buy', 'make', 'build', 'give', 'find', 'see']
def irr_s(R):
    v = R.choice(IV)
    if ('ir', v) in KUL: raise Atla
    KUL.add(('ir', v)); p = past(v)
    return q(f"What is the past form of “{v}”?", p, sec(R, p, past_yanlis(v)), f"{v} → {p} (düzensiz fiil).")
def irr_ters(R):
    v = R.choice(IV)
    if ('irt', v) in KUL: raise Atla
    KUL.add(('irt', v)); p = past(v)
    return q(f"“{p}” is the past form of which verb?", v, sec(R, v, [x for x in IV if x != v]), f"{v} → {p}.")
BIO = ["Atatürk was born in Thessaloniki in 1881.", "He went to military school.", "He became a successful commander.", "He founded the Republic of Türkiye in 1923.", "He died in 1938."]
BIO2 = ["She was born in Poland in 1867.", "She moved to Paris to study physics.", "She graduated from university.", "She discovered radium.", "She won two Nobel Prizes."]
def bio_s(R):
    B = R.choice([BIO, BIO2]); idx = R.sample(range(5), 4); tip = ('bio', B[0], tuple(idx))
    if tip in KUL: raise Atla
    KUL.add(tip); r = ['a', 'b', 'c', 'd']; et = {i: r[j] for j, i in enumerate(idx)}
    govde = "<br>".join(f"{et[i]}) {B[i]}" for i in idx); d = " – ".join(et[i] for i in sorted(idx))
    from itertools import permutations
    yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
    return q(f"{govde}<br>Put the sentences in the correct chronological order.", d, R.sample(yan, 3), "Biyografide olaylar kronolojik sırayla verilir: doğum → eğitim → kariyer → başarılar → ölüm.")
WY = [("Why did she move to Paris? — She moved to Paris ___ study physics.", "to"), ("___ did he become a pilot? — In 2010.", "When"), ("___ was she born? — In Konya.", "Where"),
      ("___ did they go to London? — To learn English.", "Why"), ("First he finished school, ___ he started university.", "then"), ("___ that, he worked as an engineer for ten years.", "After"),
      ("___, he retired and wrote a book about his life.", "Finally"), ("She ___ a famous writer after her first novel.", "became"), ("He ___ his first book when he was only 18.", "wrote"), ("They ___ in 1995 and got married a year later.", "met")]
S2 = [("“go” fiilinin geçmiş hâli “went”tir.", True, ""), ("“write → writed” doğrudur.", False, "wrote"), ("“become → became” doğrudur.", True, ""), ("Biyografilerde olaylar kronolojik sırayla verilir.", True, ""),
      ("“to + fiil” amaç bildirir.", True, ""), ("“win” fiilinin geçmiş hâli “winned”dır.", False, "won"), ("“first, then, after that, finally” sıralama bildirir.", True, ""),
      ("“grow up” büyümek demektir.", True, ""), ("“teach → teached” doğrudur.", False, "taught"), ("“Why” sebep ya da amaç sorar.", True, "")]
K2_K = L([("What is the past form of “begin”?", "began", ["begun", "beginned", "begined"], "begin → began.")])
K2_C = L([("Read: “Cahit Arf was born in Thessaloniki in 1910. He studied mathematics in Paris and later taught at İstanbul University. His portrait was on the 10 lira banknote.” Why did Cahit Arf go to Paris?", "To study mathematics.", ["To teach at a university.", "To be born there.", "To print banknotes."], "He studied mathematics in Paris."),
          ("Find the mistake: “He leaved school at 15 and become a famous footballer.”", "leaved → left, become → became olmalı", ["at → in olmalı", "a → an olmalı", "school → schools olmalı"], "leave ve become düzensiz fiillerdir.")])
K[2] = {
 'kolay': uret(K2_K + [irr_s, irr_ters, bs(WY, ["to", "When", "Where", "Why", "then", "After", "Finally", "became", "wrote", "met", "for", "Who"], 'wy'), dogru_s(S2, DS("Irregular verbs"))], 15, tavan=4),
 'zor': uret([irr_s, irr_ters, bio_s, bs(WY, ["to", "When", "Where", "Why", "then", "After", "Finally", "became", "wrote", "met", "for", "Who"], 'wy'), dogru_s(S2, YS("Irregular verbs"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bio_s, oncul_s(S2), oncul_s(S2, 4), irr_s, irr_ters], 15, tavan=4),
}

SU = S1 + S2
UB = [("Orhan Pamuk ___ the Nobel Prize in Literature in 2006.", "won"), ("Mozart ___ his first music when he was five.", "wrote"), ("___ was Mimar Sinan born? — In Kayseri.", "Where"),
      ("She studied hard ___ become a doctor.", "to"), ("They ___ at home last weekend. They were at the beach.", "weren't"), ("Atatürk ___ the Republic of Türkiye in 1923.", "founded"),
      ("My grandfather ___ in a small village. Then he moved to the city.", "grew up"), ("Edison didn't ___ the telephone. He invented the light bulb.", "invent")]
U = {
 'kolay': uret([reg_s, irr_s, ww_s, yl_s, dogru_s(SU, DS("Biographies")), bs(UB, ["won", "wrote", "Where", "to", "weren't", "founded", "grew up", "invent", "invented", "When"], 'ub')], 20, tavan=4),
 'zor': uret([irr_ters, bio_s, reg_s, irr_s, bs(UB, ["won", "wrote", "Where", "to", "weren't", "founded", "grew up", "invent", "invented", "When"], 'ub'), oncul_s(SU, 3), ww_s], 20, tavan=4),
 'cokzor': uret([bio_s, oncul_s(SU, 4), dogru_s(SU, YS("Biographies"), yanlis=True), irr_ters, irr_s, reg_s, bs(UB, ["won", "wrote", "Where", "to", "weren't", "founded", "grew up", "invent", "invented", "When"], 'ub')], 20, tavan=4),
}
