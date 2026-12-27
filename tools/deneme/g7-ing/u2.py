# 7. sınıf İngilizce · Unit 2: Sports
# K1 Frequency adverbs and routines · K2 Talking about sports with reasons
K = {}

# ---------------- K1 ----------------
FA = ["always", "usually", "often", "sometimes", "rarely", "never"]
YZ = {"always": "%100", "usually": "%90", "often": "%70", "sometimes": "%50", "rarely": "%10", "never": "%0"}
def yuzde_s(R):
    a = R.choice(FA)
    if ('yz', a) in KUL: raise Atla
    KUL.add(('yz', a))
    return q(f"Which frequency adverb means about {YZ[a]}?", a, [x for x in R.sample(FA, 6) if x != a][:3], "always (%100) > usually > often > sometimes > rarely > never (%0).")
def sira_s(R):
    xs = R.sample(FA, 3); tip = R.choice(['most', 'least'])
    if ('sr', tuple(sorted(xs)), tip) in KUL: raise Atla
    KUL.add(('sr', tuple(sorted(xs)), tip)); o = sorted(xs, key=FA.index); d = o[0] if tip == 'most' else o[-1]
    return q(f"Which adverb shows the {'highest' if tip == 'most' else 'lowest'} frequency: {', '.join(xs)}?", d, [x for x in xs if x != d] + ["They all show the same frequency."], "always > usually > often > sometimes > rarely > never.")
HO = [("How often do you go swimming? — ___ a week.", "Twice"), ("How ___ does she play tennis? — Every Saturday.", "often"), ("How often ___ he go jogging? — Three times a week.", "does"),
      ("How often ___ they train? — Every day.", "do"), ("I go to the gym ___ a month. Only one time.", "once"), ("He ___ goes skiing because he hates cold weather.", "never"),
      ("She ___ goes cycling at weekends. She loves it and never misses it.", "always"), ("We play football ___ Sundays.", "on"), ("My father goes fishing ___ the summer.", "in"), ("Mert ___ plays chess after school.", "usually")]
PDG = {"play": ["football", "basketball", "tennis", "chess", "volleyball", "table tennis"], "go": ["swimming", "skiing", "cycling", "jogging", "hiking", "fishing"], "do": ["karate", "judo", "yoga", "gymnastics", "taekwondo", "athletics"]}
def pdg_s(R):
    v = R.choice(list(PDG)); x = R.choice(_bos(PDG[v], lambda x: ('pdg', x))); KUL.add(('pdg', x))
    return q(f"Which verb goes with “{x}”?", v, sec(R, v, ["play", "go", "do", "make"]), "Top ve takım oyunları: play; -ing biten etkinlikler: go; dövüş sporları ve bireysel etkinlikler: do.")
def kisi_s(R):
    o, f = R.choice([("He", "s"), ("She", "s"), ("My brother", "s"), ("Ayşe", "s"), ("They", ""), ("We", ""), ("I", ""), ("My friends", "")])
    v, x = R.choice([("play", "basketball"), ("go", "swimming"), ("do", "karate"), ("watch", "matches"), ("train", "hard")])
    a = R.choice(FA[:5])
    if ('ks', o, v, a) in KUL: raise Atla
    KUL.add(('ks', o, v, a)); vv = s3(v) if f else v
    d = f"{o} {a} {vv} {x}."
    yan = [f"{o} {vv} {a} {x}.", f"{o} {a} {s3(v) if not f else v} {x}.", f"{o} {a} {ing(v)} {x}."]
    return q("Which sentence is grammatically correct?", d, yan, "Sıklık zarfı ana fiilden önce gelir; he/she/it ile fiil -s takısı alır.")
S1 = [("Sıklık zarfları genellikle ana fiilden önce gelir.", True, ""), ("“never” %100 sıklık bildirir.", False, "%0 bildirir"), ("“How often” sıklık sorar.", True, ""),
      ("“go swimming” doğru bir kullanımdır.", True, ""), ("“play karate” doğru bir kullanımdır.", False, "do karate"), ("“twice a week” haftada iki kez demektir.", True, ""),
      ("Sıklık zarfı “be” fiilinden sonra gelir: “He is always late.”", True, ""), ("“She go jogging every day.” doğrudur.", False, "she → goes"), ("“once a month” ayda bir kez demektir.", True, ""), ("“rarely” “often”dan daha sık anlamına gelir.", False, "daha seyrektir")]
K1_K = L([("Which one asks about frequency?", "How often do you play tennis?", ["Where do you play tennis?", "What is tennis?", "Who plays tennis?"], "How often = ne sıklıkla.")])
K1_C = L([("Read: “Can trains on Mondays, Wednesdays and Fridays. He goes swimming every Sunday. He never plays chess.” Which is true?", "Can trains three times a week.", ["Can goes swimming twice a week.", "Can often plays chess.", "Can trains every day."], "Pazartesi, çarşamba, cuma = üç kez."),
          ("Find the mistake: “My sister goes always cycling at weekends.”", "goes always → always goes olmalı", ["goes → go olmalı", "at → in olmalı", "cycling → cycle olmalı"], "Sıklık zarfı ana fiilden önce gelir.")])
K[1] = {
 'kolay': uret(K1_K + [yuzde_s, pdg_s, bs(HO, ["Twice", "often", "does", "do", "once", "never", "always", "on", "in", "usually"], 'ho', "How often + yardımcı fiil + özne…? Sıklık: always > usually > often > sometimes > rarely > never."), dogru_s(S1, DS("Frequency adverbs"))], 15, tavan=4),
 'zor': uret([sira_s, kisi_s, pdg_s, bs(HO, ["Twice", "often", "does", "do", "once", "never", "always", "on", "in", "usually"], 'ho'), dogru_s(S1, YS("Frequency adverbs"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [kisi_s, sira_s, oncul_s(S1), oncul_s(S1, 4), yuzde_s], 15, tavan=4),
}

# ---------------- K2 ----------------
V2 = [("train", "antrenman yapmak"), ("tournament", "turnuva"), ("champion", "şampiyon"), ("score a goal", "gol atmak"), ("win", "kazanmak"), ("lose", "kaybetmek"), ("coach", "antrenör"),
      ("team", "takım"), ("referee", "hakem"), ("medal", "madalya"), ("stadium", "stadyum"), ("match", "maç"), ("fit", "formda, zinde"), ("equipment", "ekipman, malzeme"), ("compete", "yarışmak"), ("cheer", "tezahürat yapmak")]
RS = [("She eats healthy food ___ she wants to be fit.", "because"), ("He trains every day ___ win the tournament.", "to"), ("I prefer swimming ___ running.", "to"),
      ("They lost the match, ___ they didn't give up.", "but"), ("We go to the stadium ___ watch the matches.", "to"), ("I love volleyball ___ it is a team sport.", "because"),
      ("He ___ basketball to football because he is very tall.", "prefers"), ("Our team won a gold ___ in the tournament.", "medal"), ("The ___ blew the whistle at the end of the match.", "referee"), ("Our ___ always tells us to train hard.", "coach")]
SP = {"team sport": ["football", "basketball", "volleyball", "handball", "water polo"], "individual sport": ["tennis (singles)", "swimming", "archery", "skiing", "gymnastics", "chess"]}
S2 = [("“because” sebep bildirir.", True, ""), ("“to + fiil” amaç bildirir: “He trains to win.”", True, ""), ("“I prefer swimming than running.” doğrudur.", False, "prefer A to B"),
      ("“referee” hakem demektir.", True, ""), ("“lose” kazanmak demektir.", False, "kaybetmek demektir"), ("“champion” şampiyon demektir.", True, ""), ("Voleybol bir takım sporudur.", True, ""),
      ("“coach” otobüs şoförü demektir (spor bağlamında).", False, "antrenör demektir"), ("“fit” formda, zinde demektir.", True, ""), ("Okçuluk (archery) bir takım sporudur.", False, "bireysel spordur")]
K2_K = L([("Which word means “turnuva”?", "tournament", ["medal", "referee", "stadium"], "tournament = turnuva.")])
K2_C = L([("Read: “Zeynep goes swimming three times a week because she wants to join the national team. She prefers swimming to running because she has knee problems.” Why doesn't Zeynep prefer running?", "Because she has knee problems.", ["Because she wants to join the team.", "Because she swims three times a week.", "Because running is a team sport."], "Metinde sebep açıkça verilmiştir."),
          ("Which sentence gives a PURPOSE (amaç)?", "He goes to the gym to get stronger.", ["He goes to the gym because he likes it.", "He goes to the gym, but he is tired.", "He goes to the gym and runs."], "to + fiil amaç bildirir.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 8)), kelime_en(V2, bol=(0, 8)), gs(SP, "“{x}” is a/an …", ekstra=["board game only", "winter holiday"]), dogru_s(S2, DS("Sports"))], 15, tavan=3),
 'zor': uret([bs(RS, ["because", "to", "but", "prefers", "medal", "referee", "coach", "than", "so"], 'rs'), kelime_tr(V2, bol=(8, None)), gh(SP, "Which one is a/an “{g}”?"), dogru_s(S2, YS("Sports"), yanlis=True), pdg_s], 15, tavan=3),
 'cokzor': uret(K2_C + [bs(RS, ["because", "to", "but", "prefers", "medal", "referee", "coach", "than", "so"], 'rs'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(8, None)), kisi_s], 15, tavan=3),
}

SU = S1 + S2
UB = [("Melis goes jogging every morning ___ she wants to be healthy.", "because"), ("How ___ do you play basketball? — Twice a week.", "often"), ("He ___ goes skiing. He doesn't like snow.", "never"),
      ("Our team ___ the match 3-0. We were very happy.", "won"), ("I do yoga ___ relax.", "to"), ("They ___ play volleyball on the beach in summer.", "usually"), ("Which verb goes with “judo”? — ___", "do"), ("She prefers tennis ___ golf.", "to")]
U = {
 'kolay': uret([yuzde_s, pdg_s, tn(V2, "Which word means “{t}”?", 'v2U'), gs(SP, "“{x}” is a/an …", 'spU', ekstra=["board game only", "winter holiday"]), dogru_s(SU, DS("Sports")), bs(UB, ["because", "often", "never", "won", "to", "usually", "do", "than"], 'ub')], 20, tavan=4),
 'zor': uret([sira_s, kisi_s, kv(V2, "What does “{k}” mean?", 'v2kU'), pdg_s, bs(UB, ["because", "often", "never", "won", "to", "usually", "do", "than"], 'ub'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([kisi_s, sira_s, oncul_s(SU, 4), dogru_s(SU, YS("Sports"), yanlis=True), gh(SP, "Which one is NOT a/an “{g}”?", degil=True, ad='spUd'), bs(UB, ["because", "often", "never", "won", "to", "usually", "do", "than"], 'ub'), yuzde_s], 20, tavan=4),
}
