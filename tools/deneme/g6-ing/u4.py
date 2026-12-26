# 6. sınıf İngilizce · Unit 4: Family Life
K = {}

# ---------------- K1 Jobs, workplaces and routines ----------------
JOB = [("dentist", "clinic"), ("pilot", "airport"), ("journalist", "newspaper office"), ("lawyer", "court"), ("engineer", "factory"), ("cook", "restaurant"), ("nurse", "hospital"),
       ("vet", "animal clinic"), ("farmer", "farm"), ("teacher", "school"), ("librarian", "library"), ("cashier", "supermarket"), ("firefighter", "fire station"), ("mechanic", "garage")]
def job_s(R):
    j, w = R.choice(JOB)
    if ('jb', j) in KUL: raise Atla
    KUL.add(('jb', j))
    if R.random() < 0.5:
        return q(f"Where does a {j} work?", f"at a {w}" if w[0] not in "aeiou" else f"at an {w}", [f"at a {x}" if x[0] not in "aeiou" else f"at an {x}" for x in R.sample([x for _, x in JOB if x != w], 3)], f"A {j} works at a(n) {w}.")
    return q(f"Who works at a{'n' if w[0] in 'aeiou' else ''} <b>{w}</b>?", f"a{'n' if j[0] in 'aeiou' else ''} {j}", [f"a{'n' if x[0] in 'aeiou' else ''} {x}" for x in R.sample([x for x, _ in JOB if x != j], 3)], f"A {j} works at a(n) {w}.")
V1 = [("dentist", "diş hekimi"), ("journalist", "gazeteci"), ("lawyer", "avukat"), ("engineer", "mühendis"), ("cook", "aşçı"), ("employer", "işveren"), ("employee", "çalışan"),
      ("salary", "maaş"), ("uniform", "üniforma"), ("shift", "vardiya"), ("court", "mahkeme"), ("cousin", "kuzen"), ("nephew", "erkek yeğen"), ("niece", "kız yeğen"),
      ("grandparents", "büyükanne ve büyükbaba"), ("relatives", "akrabalar")]
DON = [("I", "myself"), ("you", "yourself"), ("he", "himself"), ("she", "herself"), ("it", "itself"), ("we", "ourselves"), ("they", "themselves")]
DC = [("My little brother can dress ___ now.", "himself"), ("I made this cake ___.", "myself"), ("The cat is washing ___.", "itself"), ("We painted the room ___.", "ourselves"),
      ("Be careful! You can hurt ___ with that knife.", "yourself"), ("My grandparents built their house ___.", "themselves"), ("Aunt Leyla cut ___ while she was cooking.", "herself"),
      ("The students prepared the presentation ___.", "themselves"), ("Mert taught ___ to play the guitar.", "himself"), ("I enjoy ___ at family dinners.", "myself"),
      ("Did you fix the bike ___ , Ali?", "yourself"), ("We introduced ___ to our new neighbours.", "ourselves"), ("The robot cleans ___ every night.", "itself"), ("Grandma always makes her dresses ___.", "herself")]
WW = [("The cook prepares the food ___ the guests arrive.", "when", "when = -dığında"), ("I wait outside ___ you are in the shop.", "while", "while = -iken (aynı anda süren eylem)"),
      ("My father listens to the radio ___ he is driving.", "while", "while = -iken"), ("___ my mother comes home, we have dinner.", "When", "when = -dığında"),
      ("The nurse checks the patients ___ the doctor is in the meeting.", "while", "while = -iken"), ("My uncle feeds the animals ___ he gets up.", "when", "when = -dığında"),
      ("Please call me ___ you finish your work.", "when", "when = -dığında")]
WHI = [("___ job does your cousin do? — She's a journalist.", "Which"), ("___ room is yours, the big one or the small one?", "Which"), ("___ does your father work? — At a court.", "Where"),
       ("___ is your favourite relative? — My uncle Ali.", "Who"), ("___ does your mother start work? — At 8 o'clock.", "What time"), ("___ bus goes to the hospital, number 5 or number 12?", "Which"),
       ("___ does your aunt do? — She's a lawyer.", "What")]
ENJ = [("My cousin enjoys ___ old cars. (repair)", "repairing"), ("My uncle loves ___ in the garden. (work)", "working"), ("Mum doesn't like ___ late. (work)", "working"),
       ("My sister hates ___ the dishes. (wash)", "washing"), ("Grandpa enjoys ___ stories. (tell)", "telling"), ("I enjoy ___ with my grandparents. (chat)", "chatting"), ("Dad likes ___ on Sundays. (cook)", "cooking")]
S1 = [("“employer” işveren, “employee” çalışan demektir.", True, ""), ("enjoy'dan sonra fiil -ing alır.", True, ""), ("A pilot works at a court.", False, "a pilot works at an airport"),
      ("“herself” kadınlar için dönüşlü zamirdir.", True, ""), ("“while” -dığında demektir.", False, "-iken demektir; -dığında when'dir"), ("“Which” seçenekler arasından sorar.", True, ""),
      ("“They” zamirinin dönüşlü hâli “theirselves”tir.", False, "doğrusu themselves"), ("A journalist works for a newspaper or a TV channel.", True, ""), ("“lawyer” avukat demektir.", True, ""),
      ("“I enjoy to read.” doğru bir cümledir.", False, "doğrusu enjoy reading"), ("“niece” kız yeğen demektir.", True, "")]
K1_K = L([("Which word means “avukat”?", "lawyer", ["dentist", "engineer", "journalist"], "lawyer = avukat."),
          ("A ___ looks after our teeth.", "dentist", ["pilot", "cook", "lawyer"], "dentist = diş hekimi.")])
K1_Z = L([("My uncle works at a newspaper. He writes news. He is a ___.", "journalist", ["lawyer", "dentist", "cook"], "journalist = gazeteci."),
          ("Choose the correct sentence.", "My aunt enjoys working with children.", ["My aunt enjoys work with children.", "My aunt enjoy working with children.", "My aunt enjoys to work with children."], "enjoys + -ing.")])
K1_C = L([("Read: “My father is an engineer. He works at a factory. He gets up at 6 a.m. While he is having breakfast, he reads the news. When he arrives at work, he checks the machines.” What does he do while he is having breakfast?", "He reads the news.", ["He checks the machines.", "He gets up.", "He drives to the factory."], "While he is having breakfast, he reads the news."),
          ("Find the mistake: “My sisters prepared the dinner herself while my parents were at work.”", "herself → themselves olmalı", ["while → when olmalı", "were → was olmalı", "prepared → prepare olmalı"], "My sisters (they) → themselves.")])
K[1] = {
 'kolay': uret(K1_K + [job_s, kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), bs(ENJ, ["repairing", "working", "washing", "telling", "chatting", "cooking", "to work", "work", "works"], 'enj', "enjoy / love / like / hate + fiil-ing."), dogru_s(S1, DS("Jobs and routines"))], 15, tavan=3),
 'zor': uret(K1_Z + [job_s, bs(DC, [y for _, y in DON] + ["hisself", "theirselves"], 'dc', lambda d: f"Dönüşlü zamir: {d}."), bs(WW, ["when", "while", "When", "While", "because", "but"], 'ww'), bs(WHI, ["Which", "Where", "Who", "What time", "What", "Whose"], 'whi'), kelime_tr(V1, bol=(8, None)), dogru_s(S1, YS("Jobs and routines"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [bs(DC, [y for _, y in DON] + ["hisself", "theirselves"], 'dc'), bs(WW, ["when", "while", "When", "While", "because", "but"], 'ww'), bs(WHI, ["Which", "Where", "Who", "What time", "What", "Whose"], 'whi'), oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None))], 15, tavan=3),
}

# ---------------- K2 Homes and future arrangements ----------------
V2 = [("upstairs", "üst kat"), ("downstairs", "alt kat"), ("curtain", "perde"), ("carpet", "halı"), ("pillow", "yastık"), ("blanket", "battaniye"), ("drawer", "çekmece"),
      ("sink", "lavabo, evye"), ("cooker", "ocak"), ("wardrobe", "gardırop"), ("shelf", "raf"), ("mirror", "ayna"), ("balcony", "balkon"), ("attic", "çatı katı"), ("cupboard", "dolap"), ("armchair", "koltuk")]
ODA = {"kitchen": ["cooker", "sink", "fridge", "dishwasher"], "bedroom": ["pillow", "blanket", "wardrobe", "bed"], "bathroom": ["bathtub", "towel", "shower", "toothbrush"], "living room": ["sofa", "armchair", "TV", "carpet"]}
FUT = [("We ___ to a new apartment next week. (move)", "are moving", "pp"), ("The train to Ankara ___ at 9.15 tomorrow. (leave)", "leaves", "sp"), ("My grandparents ___ us on Sunday. (visit)", "are visiting", "pp"),
       ("The film ___ at 8 p.m. tonight. (start)", "starts", "sp"), ("I ___ my cousin's wedding next Saturday. (attend)", "am attending", "pp"), ("The museum ___ at 10 a.m. on Mondays. (open)", "opens", "sp"),
       ("My dad ___ the new curtains tomorrow. (buy)", "is buying", "pp"), ("The plane to London ___ at 6 a.m. (take off)", "takes off", "sp"), ("We ___ dinner at Grandma's tonight. (have)", "are having", "pp"),
       ("The school bus ___ at 7.30 every morning. (come)", "comes", "sp"), ("My aunt ___ a party next Friday. (give)", "is giving", "pp"),
       ("The ferry ___ at 5 p.m. every day. (depart)", "departs", "sp"), ("My cousins ___ to Antalya next summer. (fly)", "are flying", "pp"), ("The library ___ at 6 p.m. on Saturdays. (close)", "closes", "sp"),
       ("I ___ my grandparents this weekend. (help)", "am helping", "pp"), ("The match ___ at 3 o'clock on Sunday. (begin)", "begins", "sp"), ("We ___ a new sofa tomorrow. (get)", "are getting", "pp"),
       ("My brother ___ his new job next Monday. (start)", "is starting", "pp"), ("The last bus ___ at 11 p.m. (leave)", "leaves", "sp"), ("Uncle Murat ___ with us next month. (stay)", "is staying", "pp")]
def fut_s(R):
    i = R.randrange(len(FUT))
    if ('ft', i) in KUL: raise Atla
    KUL.add(('ft', i)); c, d, t = FUT[i]; v = c[c.rindex("(") + 1:-1]; vb = v.split(" ")[0]; rest = " ".join(v.split(" ")[1:])
    r = (" " + rest if rest else "")
    if t == "sp":
        alt = [v, "is " + v, "will " + s3(vb) + r, ing(vb) + r]
    else:
        be = d.split(" ")[0]; tek = be == "is"
        alt = [ing(vb) + r, ("are " if tek else "is ") + ing(vb) + r, (vb if tek else s3(vb)) + r, "will " + s3(vb) + r]
    return q(c, d, sec(R, d, alt), "Kesinleşmiş plan → Present Progressive; tarife ve program → Simple Present." if t == "pp" else "Tarife, program (tren, film, müze saatleri) → Simple Present.")
def oda_s(R):
    o = R.choice(list(ODA)); e = R.choice(ODA[o])
    if ('od', e) in KUL: raise Atla
    KUL.add(('od', e))
    return q(f"In which room can you usually find a <b>{e}</b>?", f"in the {o}", [f"in the {x}" for x in ODA if x != o], f"{e} → {o}.")
S2 = [("“Upstairs” üst kat, “downstairs” alt kattır.", True, ""), ("Tarifelerde he/she/it ile fiil -s alır: The bus leaves at 7.", True, ""),
      ("Kesinleşmiş gelecek planları için Present Progressive kullanılabilir.", True, ""), ("“curtain” halı demektir.", False, "perde demektir; halı carpet'tir"),
      ("“We are visiting Bursa next week.” kesin bir plandır.", True, ""), ("“The train leave at 9.” doğru bir cümledir.", False, "doğrusu leaves"), ("“pillow” yastık demektir.", True, ""),
      ("Buzdolabı genellikle yatak odasında bulunur.", False, "mutfakta bulunur"), ("“drawer” çekmece demektir.", True, ""), ("“cooker” aşçı demektir.", False, "ocak demektir; aşçı cook'tur")]
K2_K = L([("Which word means “perde”?", "curtain", ["carpet", "pillow", "drawer"], "curtain = perde."),
          ("My bedroom is on the first floor. I go ___ to sleep.", "upstairs", ["downstairs", "outside", "under"], "Üst kat → upstairs.")])
K2_Z = L([("“Our flight leaves at 6.30 tomorrow.” Why is the Simple Present used here?", "Because it is a timetable.", ["Because it is happening now.", "Because it happened yesterday.", "Because it is a routine of the speaker."], "Uçuş saati bir tarifedir."),
          ("Which sentence talks about a fixed future plan?", "We are painting our living room next weekend.", ["We paint our living room every year.", "We painted our living room last year.", "Look! We are painting the living room."], "next weekend + Present Progressive → plan.")])
K2_C = L([("Read Selin's diary: “Next Saturday is a busy day. In the morning I am visiting my aunt. The bus leaves at 9.00. In the afternoon we are buying a new carpet for the living room.” Which is true?", "Selin is buying a carpet next Saturday afternoon.", ["Selin's bus leaves at 9 p.m.", "Selin visited her aunt last Saturday.", "Selin is buying curtains for her bedroom."], "In the afternoon we are buying a new carpet."),
          ("Find the mistake: “The concert start at 8 p.m. tomorrow, so we are leaving home at 7.”", "start → starts olmalı", ["are leaving → leaves olmalı", "at → on olmalı", "tomorrow → yesterday olmalı"], "Program: The concert starts.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 8)), kelime_en(V2, bol=(0, 8)), oda_s, fut_s, dogru_s(S2, DS("Homes and future plans"))], 15, tavan=3),
 'zor': uret(K2_Z + [fut_s, oda_s, kelime_tr(V2, bol=(8, None)), kelime_en(V2, bol=(8, None)), dogru_s(S2, YS("Homes and future plans"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [fut_s, oncul_s(S2), oncul_s(S2, 4), oda_s], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("A person who designs machines and bridges is an ___.", "engineer", ["lawyer", "cook", "pilot"], "engineer = mühendis."),
                  ("Which word means “çekmece”?", "drawer", ["shelf", "sink", "mirror"], "drawer = çekmece."),
                  ("A person who works for a company is an ___.", "employee", ["employer", "engineer", "uncle"], "employee = çalışan; employer = işveren.")]) +
               [job_s, oda_s, kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?"), fut_s], 20, tavan=4),
 'zor': uret(L([("“My mother's brother's son” is my ___.", "cousin", ["nephew", "uncle", "niece"], "Dayımın oğlu → kuzen.")]) +
             [fut_s, bs(DC, [y for _, y in DON] + ["hisself", "theirselves"], 'dc'), bs(WW, ["when", "while", "When", "While", "because", "but"], 'ww'), bs(WHI, ["Which", "Where", "Who", "What time", "What", "Whose"], 'whi'), job_s, oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “My aunt is a nurse. She works at a hospital. Next week she is working the night shift. While she is at work, my uncle is looking after the children himself.” Who is looking after the children next week?", "her husband (the uncle)", ["the nurse", "the grandparents", "a babysitter"], "my uncle is looking after the children himself."),
                  ("Choose the correct sentence.", "The film starts at 7, and we are meeting our cousins at 6.30.", ["The film is start at 7, and we meet our cousins at 6.30 tomorrow.", "The film start at 7, and we are meet our cousins.", "The film starting at 7, and we meeting our cousins."], "Program → starts; plan → are meeting.")]) +
                [fut_s, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("Family Life"), yanlis=True), bs(DC, [y for _, y in DON] + ["hisself", "theirselves"], 'dc')], 20, tavan=4),
}
