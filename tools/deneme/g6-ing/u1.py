# 6. sınıf İngilizce · Unit 1: School Life
K = {}

# ---------------- K1 Roles and responsibilities at school ----------------
V1 = [("leader", "lider"), ("volunteer", "gönüllü olmak"), ("support", "desteklemek"), ("helpful", "yardımsever"), ("responsible", "sorumlu"), ("duty", "görev"),
      ("rule", "kural"), ("respect", "saygı göstermek"), ("care for", "ilgilenmek, önemsemek"), ("monitor", "sınıf başkanı / gözetmen"), ("club", "kulüp"), ("team", "takım"),
      ("organize", "düzenlemek"), ("clean up", "temizlemek, toplamak"), ("share", "paylaşmak"), ("council", "meclis, kurul")]
SIK = ["always", "usually", "often", "sometimes", "seldom", "never"]
SIKT = [("always", "her zaman (%100)"), ("usually", "genellikle (%80)"), ("often", "sık sık (%60)"), ("sometimes", "bazen (%40)"), ("seldom", "nadiren (%10)"), ("never", "asla (%0)")]
def sik_s(R):
    i, j = R.sample(range(6), 2); a, b = SIK[i], SIK[j]; d = a if i < j else b
    if ('sk', tuple(sorted((i, j)))) in KUL: raise Atla
    KUL.add(('sk', tuple(sorted((i, j)))))
    return q(f"Which adverb shows <b>more</b> frequency: “{a}” or “{b}”?", d, sec(R, d, [x for x in SIK if x not in (a, b)] + [b if d == a else a]), "Sıklık sırası: always > usually > often > sometimes > seldom > never.")
YUZ = [(100, "always"), (80, "usually"), (60, "often"), (40, "sometimes"), (10, "seldom"), (0, "never")]
TBL = [("Ayşe", "help her friends"), ("Can", "water the plants"), ("Elif", "clean the board"), ("Mert", "collect the homework"), ("Deniz", "tidy the classroom"), ("Kerem", "open the windows"), ("Zeynep", "feed the fish")]
def tablo_s(R):
    ad, ey = R.choice(TBL); y, z = R.choice(YUZ)
    if ('tb', ad, z) in KUL: raise Atla
    KUL.add(('tb', ad, z))
    v, r = ey.split(" ", 1); c = f"{ad} {z} {s3(v)} {r}."
    yan = [f"{ad} {x} {s3(v)} {r}." for _, x in YUZ if x != z]
    return q(f"Survey: {ad} does this duty in <b>{y}%</b> of school days → “{ey}”.<br>Which sentence is correct?", c, sec(R, c, yan), f"%{y} = {z}. He/she ile fiil -s alır: {s3(v)}.")
POS = [("I ___ help my friends. (always)", "always help", ["help always", "always helps", "helps always"]), ("She ___ late for school. (never / be)", "is never", ["never is", "never be", "is nevers"]),
       ("They ___ the school garden. (often / clean)", "often clean", ["clean often", "often cleans", "cleans often"]), ("He ___ kind to everyone. (always / be)", "is always", ["always is", "always be", "be always"]),
       ("We ___ for the clean-up day. (sometimes / volunteer)", "sometimes volunteer", ["volunteer sometimes", "sometimes volunteers", "volunteers sometimes"]),
       ("My teacher ___ angry. (seldom / be)", "is seldom", ["seldom is", "seldom be", "seldoms is"]), ("Our leader ___ for the team. (usually / care)", "usually cares", ["cares usually", "usually care", "usually caring"]),
       ("You ___ tired on Mondays. (often / be)", "are often", ["often are", "often be", "are oftens"]),
       ("My brother ___ his room. (seldom / tidy)", "seldom tidies", ["tidies seldom", "seldom tidy", "seldom tidying"]), ("I ___ busy at the weekend. (usually / be)", "am usually", ["usually am", "usually be", "am usuallys"]),
       ("The children ___ at the parade. (always / sing)", "always sing", ["sing always", "always sings", "always singing"]), ("Ece ___ rude to her friends. (never / be)", "is never", ["never is", "never be", "never are"]),
       ("We ___ our lunch with new students. (often / share)", "often share", ["share often", "often shares", "often sharing"]), ("The bell ___ at 8.30. (always / ring)", "always rings", ["rings always", "always ring", "always ringing"]),
       ("Our classroom ___ clean. (usually / be)", "is usually", ["usually is", "usually be", "are usually"]), ("Can ___ his homework. (never / forget)", "never forgets", ["forgets never", "never forget", "never forgetting"])]
def pos_s(R):
    i = R.randrange(len(POS))
    if ('ps', i) in KUL: raise Atla
    KUL.add(('ps', i)); c, d, y = POS[i]
    return q(c, d, y, "Sıklık zarfı ana fiilden önce, “be” fiilinden sonra gelir.")
S3C = [("A good leader ___ the team. (support)", "supports"), ("Ali ___ the plants every morning. (water)", "waters"), ("The monitor ___ the class list. (carry)", "carries"),
       ("Our teacher ___ the rules clearly. (teach)", "teaches"), ("My friend ___ his lunch with me. (share)", "shares"), ("She ___ the board after class. (wash)", "washes"),
       ("The club ___ a trip every year. (organize)", "organizes"), ("He ___ his homework on time. (do)", "does"), ("Selin ___ for the school clean-up. (volunteer)", "volunteers"), ("The cleaner ___ the corridor. (tidy)", "tidies")]
def s3c_s(R):
    i = R.randrange(len(S3C))
    if ('s3', i) in KUL: raise Atla
    KUL.add(('s3', i)); c, d = S3C[i]; v = c.split("(")[1][:-1]
    yan = sorted({v, v + "s" if d != v + "s" else v + "es", ing(v), v + "ed" if not v.endswith("e") else v + "d"} - {d})
    return q(c, d, R.sample(yan, 3), f"He/she/it ile geniş zamanda fiil -s/-es/-ies alır: {v} → {d}.")
S1 = [("“seldom” nadiren demektir.", True, ""), ("Sıklık zarfı “be” fiilinden önce gelir.", False, "be fiilinden sonra gelir: He is always kind."),
      ("“always” en yüksek sıklığı gösterir.", True, ""), ("“responsible” sorumlu demektir.", True, ""), ("“She always help her friends.” doğru bir cümledir.", False, "doğrusu helps"),
      ("“volunteer” gönüllü olmak demektir.", True, ""), ("“never” %100 sıklık demektir.", False, "%0, asla demektir"), ("“I often help my teacher.” cümlesinde zarf doğru yerdedir.", True, ""),
      ("“helpful” yardımsever demektir.", True, ""), ("“usually” bazen demektir.", False, "genellikle demektir"), ("He/she ile geniş zamanda fiil -s alır.", True, "")]
K1_K = L([("Which word means “lider”?", "leader", ["teacher", "helper", "duty"], "leader = lider."),
          ("Choose the correct order: always – usually – ___ – sometimes – seldom – never", "often", ["never", "always", "seldom"], "Sıklık sırası: always > usually > often > sometimes > seldom > never.")])
K1_Z = L([("“Elif is always ready to help others.” What kind of person is Elif?", "helpful", ["lazy", "rude", "careless"], "Herkese yardım etmeye hazır biri helpful (yardımsever) olur."),
          ("Which sentence is correct?", "He is never late.", ["He never is late.", "He is late never.", "Never he is late."], "Zarf be fiilinden sonra gelir.")])
K1_C = L([("Read: “Mert is the class leader. He always listens to his classmates and he usually organizes the class meetings. He never shouts at anyone.” Which is NOT true about Mert?", "He sometimes shouts at his classmates.", ["He always listens to his classmates.", "He usually organizes meetings.", "He is the class leader."], "Metinde “He never shouts” deniyor."),
          ("Find the mistake: “My sister always help me with my homework and she is never tired.”", "help → helps olmalı", ["always → alway olmalı", "is → are olmalı", "never → ever olmalı"], "My sister (she) → helps.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(V1, bol=(0, 8)), kelime_en(V1, bol=(0, 8)), kv(SIKT, "What does “{k}” mean?", 'sikt'), s3c_s, dogru_s(S1, DS("School roles"))], 15, tavan=3),
 'zor': uret(K1_Z + [sik_s, pos_s, s3c_s, kelime_tr(V1, bol=(8, None)), tablo_s, dogru_s(S1, YS("School roles"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tablo_s, pos_s, sik_s, oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(8, None))], 15, tavan=3),
}

# ---------------- K2 School routines and ceremonies ----------------
V2 = [("ceremony", "tören"), ("national anthem", "millî marş"), ("flag", "bayrak"), ("parade", "geçit töreni"), ("speech", "konuşma"), ("assembly", "toplantı, tören"),
      ("graduate", "mezun olmak"), ("report card", "karne"), ("pass", "sınıfı geçmek"), ("fail", "sınıfta kalmak"), ("celebrate", "kutlamak"), ("poem", "şiir"),
      ("costume", "kostüm"), ("break", "teneffüs"), ("timetable", "ders programı"), ("term", "dönem")]
OBJ = ["me", "you", "him", "her", "it", "us", "them"]
POSS = ["my", "your", "his", "her", "its", "our", "their"]
OC = [("The teacher helps ___ with my project. (I)", "me"), ("We greet ___ every morning. (the headteacher – a man)", "him"), ("I can see ___ on the stage. (Ayşe)", "her"),
      ("The students love ___ . (their teachers)", "them"), ("Please listen to ___ . We are reading a poem. (we)", "us"), ("This is our flag. We respect ___ .", "it"),
      ("Can you help ___ ? I can't carry these chairs. (I)", "me"), ("Our parents watch ___ at the ceremony. (we)", "us"), ("Where is Murat? I can't find ___ .", "him"), ("Those costumes are great! Who made ___ ?", "them"),
      ("Our teacher is very kind. We like ___ a lot. (our teacher – a woman)", "her"), ("The poem is beautiful. Can you read ___ again?", "it"), ("Your speech was great! Everyone listened to ___ . (you)", "you"),
      ("The new students are shy. Let's talk to ___ .", "them"), ("Mum, can you drive ___ to school? My sister and I are late.", "us"), ("Grandpa is coming. Let's wait for ___ .", "him")]
PC = [("Zeynep is holding ___ report card. (she)", "her"), ("The boys are wearing ___ costumes. (they)", "their"), ("I am reading ___ poem at the ceremony. (I)", "my"),
      ("We sing ___ national anthem every Monday. (we)", "our"), ("Ali is giving ___ speech now. (he)", "his"), ("The school opens ___ doors at 8 a.m. (it)", "its"),
      ("Are these ___ flags, kids? (you)", "your"), ("My parents are proud of ___ son. (they)", "their"), ("Mr. Demir is talking to ___ students. (he)", "his"),
      ("We love ___ school very much. (we)", "our"), ("The dog is playing with ___ ball. (it)", "its"), ("Is this ___ pencil case, Ece? (you)", "your"),
      ("My aunt and uncle are visiting ___ friends. (they)", "their"), ("I can't find ___ timetable. (I)", "my"), ("Elif is cleaning ___ desk. (she)", "her"),
      ("The class is preparing ___ poster for the ceremony. (it)", "its"), ("Mehmet always brings ___ flag to the parade. (he)", "his")]
TOR = [("We sing the ___ at the beginning of every ceremony.", "national anthem"), ("Students walk in a ___ on Republic Day.", "parade"), ("The headteacher gives a ___ to the students.", "speech"),
       ("Students get their ___ at the end of the term.", "report card"), ("If you get good grades, you ___ the class.", "pass"), ("We wave our ___ at the ceremony.", "flag"),
       ("Eighth graders ___ from secondary school in June.", "graduate"), ("We ___ National Sovereignty and Children's Day on 23rd April.", "celebrate")]
S2 = [("“They” kelimesinin nesne hâli “them”dir.", True, ""), ("“They” kelimesinin iyelik sıfatı “their”dir.", True, ""), ("“pass” sınıfta kalmak demektir.", False, "sınıfı geçmek demektir; kalmak fail'dir"),
      ("“him” erkekler için nesne zamiridir.", True, ""), ("“The teacher helps I.” doğru bir cümledir.", False, "doğrusu helps me"), ("“report card” karne demektir.", True, ""),
      ("“national anthem” millî marş demektir.", True, ""), ("“its” cansızlar ve hayvanlar için iyelik sıfatıdır.", True, ""), ("“us” kelimesi “we”nin iyelik sıfatıdır.", False, "nesne zamiridir; iyelik sıfatı our'dur"),
      ("“parade” geçit töreni demektir.", True, "")]
K2_K = L([("Which word means “tören”?", "ceremony", ["anthem", "parade", "poem"], "ceremony = tören."),
          ("“We” zamirinin nesne hâli hangisidir?", "us", ["our", "we", "them"], "we → us (nesne), our (iyelik).")])
K2_Z = L([("“Kerem got low grades in many lessons. Unfortunately he ___ the class.” Choose the best word.", "failed", ["passed", "celebrated", "graduated"], "Düşük notlar → sınıfta kalmak (fail)."),
          ("Choose the correct sentence.", "Our teacher always helps us.", ["Our teacher always helps we.", "Our teacher always help us.", "We teacher always helps us."], "Nesne konumunda us kullanılır.")])
K2_C = L([("Read: “On 29th October, our school has a big ceremony. First, we sing the national anthem. Then, the headteacher gives a speech. After that, students read poems.” What happens <b>second</b>?", "The headteacher gives a speech.", ["Students read poems.", "They sing the national anthem.", "There is a parade."], "First → anthem, then → speech, after that → poems."),
          ("Find the mistake: “Ayşe and Can are wearing they costumes and the teacher is watching them.”", "they → their olmalı", ["are → is olmalı", "them → they olmalı", "watching → watch olmalı"], "Sahiplik bildiren iyelik sıfatı their olmalıdır.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 8)), kelime_en(V2, bol=(0, 8)), bs(OC, OBJ, 'oc', lambda d: f"Fiilden ya da edattan sonra nesne zamiri gelir: {d}."), bs(TOR, [w for w, _ in V2] + ["national anthem"], 'tor'), dogru_s(S2, DS("Ceremonies and pronouns"))], 15, tavan=3),
 'zor': uret(K2_Z + [bs(PC, POSS, 'pc', lambda d: f"İsimden önce iyelik sıfatı gelir: {d}."), bs(OC, OBJ, 'oc'), bs(TOR, [w for w, _ in V2], 'tor'), kelime_tr(V2, bol=(8, None)), dogru_s(S2, YS("Ceremonies and pronouns"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [bs(PC, POSS, 'pc'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(8, None)), bs(OC, OBJ, 'oc')], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Which word means “karne”?", "report card", ["timetable", "poem", "flag"], "report card = karne."),
                  ("Which adverb means “nadiren”?", "seldom", ["often", "always", "usually"], "seldom = nadiren.")]) +
               [kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?"), s3c_s, bs(OC, OBJ, 'oc'), bs(TOR, [w for w, _ in V2], 'tor')], 20, tavan=4),
 'zor': uret(L([("Which question asks about frequency?", "How often do you help your friends?", ["Where do you help your friends?", "Who helps your friends?", "What are your friends?"], "Sıklık “How often” ile sorulur.")]) +
             [pos_s, sik_s, tablo_s, bs(PC, POSS, 'pc'), s3c_s, oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Kaan is responsible. He usually waters the plants and he often helps the cleaner. He seldom forgets his duties.” Which word best describes Kaan?", "responsible and helpful", ["lazy and rude", "careless and noisy", "shy and lazy"], "Görevlerini yapan, yardım eden biri sorumlu ve yardımseverdir."),
                  ("Choose the correct sentence.", "They are proud of their children and they always support them.", ["They are proud of them children and they always support their.", "They is proud of their children and they always supports them.", "Their are proud of they children and always support them."], "their (iyelik) + them (nesne); they are."),
                  ("Read the timetable note: “Students always wear their uniforms on weekdays. They never bring phones to class. They sometimes go on school trips.” Which is true?", "Students don't bring phones to class.", ["Students sometimes wear uniforms.", "Students always go on school trips.", "Students often bring phones to class."], "never bring phones = sınıfa telefon getirmezler.")]) +
                [tablo_s, pos_s, bs(PC, POSS, 'pc'), oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("School Life"), yanlis=True)], 20, tavan=4),
}
