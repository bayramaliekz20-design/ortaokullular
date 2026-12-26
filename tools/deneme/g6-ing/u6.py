# 6. sınıf İngilizce · Unit 6: Life in the World and Culture
K = {}

# ---------------- K1 Countries, nationalities and languages ----------------
UL = [("Türkiye", "Turkish", "Turkish", "Ankara"), ("Germany", "German", "German", "Berlin"), ("Austria", "Austrian", "German", "Vienna"), ("Greece", "Greek", "Greek", "Athens"),
      ("the Netherlands", "Dutch", "Dutch", "Amsterdam"), ("Sweden", "Swedish", "Swedish", "Stockholm"), ("Denmark", "Danish", "Danish", "Copenhagen"), ("France", "French", "French", "Paris"),
      ("Spain", "Spanish", "Spanish", "Madrid"), ("Italy", "Italian", "Italian", "Rome"), ("Japan", "Japanese", "Japanese", "Tokyo"), ("China", "Chinese", "Chinese", "Beijing"),
      ("Brazil", "Brazilian", "Portuguese", "Brasília"), ("Egypt", "Egyptian", "Arabic", "Cairo"), ("Russia", "Russian", "Russian", "Moscow"), ("Azerbaijan", "Azerbaijani", "Azerbaijani", "Baku")]
def mil_s(R):
    u, m, d, b = R.choice(UL)
    if ('ml', u) in KUL: raise Atla
    KUL.add(('ml', u))
    return q(f"People from {u} are ___.", m, sec(R, m, [x[1] for x in UL if x[1] != m] + [u.replace("the ", "")]), f"{u} → {m}.")
def dil_s(R):
    u, m, d, b = R.choice([x for x in UL if x[0] in ("Austria", "Brazil", "Egypt", "the Netherlands", "Sweden", "Denmark", "Japan", "Greece", "Spain", "Russia", "China", "France")])
    if ('dl', u) in KUL: raise Atla
    KUL.add(('dl', u))
    return q(f"What language do people speak in {u}?", d, sec(R, d, list({x[2] for x in UL} - {d}) + ([m] if m != d else [])), f"{u}: dil {d}" + (f" (milliyet {m})." if m != d else "."))
def bas_s(R):
    u, m, d, b = R.choice(UL)
    if ('bs', u) in KUL: raise Atla
    KUL.add(('bs', u))
    return q(f"What is the capital city of {u}?", b, sec(R, b, [x[3] for x in UL if x[3] != b]), f"{u} → {b}.")
V1 = [("capital", "başkent"), ("tradition", "gelenek"), ("heritage", "miras"), ("official language", "resmî dil"), ("foreign", "yabancı"), ("culture", "kültür"),
      ("population", "nüfus"), ("flag", "bayrak"), ("currency", "para birimi"), ("famous", "ünlü"), ("landmark", "simge yapı"), ("abroad", "yurt dışı"), ("tourist", "turist"), ("custom", "âdet, gelenek")]
S1 = [("Hollanda'nın dili Dutch'tır.", True, ""), ("Avusturya'da Almanca konuşulur.", True, ""), ("“Swedish” Danca demektir.", False, "İsveççe demektir; Danca Danish'tir"),
      ("Ülke ve dil adları büyük harfle başlar.", True, ""), ("Brezilya'da Portekizce konuşulur.", True, ""), ("People from Greece are Greekish.", False, "doğrusu Greek"),
      ("“heritage” miras demektir.", True, ""), ("Japonya'nın başkenti Tokyo'dur.", True, ""), ("“foreign” yerli demektir.", False, "yabancı demektir"), ("“I speak turkish.” yazımı doğrudur.", False, "Turkish büyük harfle yazılır"),
      ("“capital” başkent demektir.", True, "")]
K1_K = L([("Which word means “gelenek”?", "tradition", ["heritage", "capital", "flag"], "tradition = gelenek."),
          ("People from Japan are ___.", "Japanese", ["Japanish", "Japan", "Japanian"], "Japan → Japanese.")])
K1_Z = L([("Hans lives in Vienna. He is Austrian. Which language does he speak?", "German", ["Austrian", "Dutch", "Swedish"], "Avusturya'da Almanca konuşulur."),
          ("Which sentence is written correctly?", "My friend from Italy speaks Italian.", ["My friend from italy speaks italian.", "My friend from Italy speaks italian.", "my friend from italy speaks Italian."], "Ülke ve dil adları büyük harfle yazılır.")])
K1_C = L([("Read: “Sofia is from Brazil. Her father is Spanish and her mother is Brazilian. At home they speak two languages.” Which languages do they probably speak at home?", "Spanish and Portuguese", ["Spanish and Brazilian", "German and Dutch", "Italian and French"], "Brezilya'nın dili Portekizcedir; “Brazilian” bir dil değildir."),
          ("Find the mistake: “Anna is from the Netherlands. She is Dutch and she speaks Netherlandish.”", "Netherlandish → Dutch olmalı", ["Dutch → Netherlands olmalı", "is → are olmalı", "the → a olmalı"], "Hollanda'nın dili Dutch'tır.")])
K[1] = {
 'kolay': uret(K1_K + [mil_s, bas_s, kelime_tr(V1, bol=(0, 7)), kelime_en(V1, bol=(0, 7)), dogru_s(S1, DS("Countries and languages"))], 15, tavan=3),
 'zor': uret(K1_Z + [dil_s, mil_s, bas_s, kelime_tr(V1, bol=(7, None)), dogru_s(S1, YS("Countries and languages"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [dil_s, mil_s, oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(7, None))], 15, tavan=4),
}

# ---------------- K2 World food and the Simple Past ----------------
V2 = [("cuisine", "mutfak (yemek kültürü)"), ("ingredient", "malzeme"), ("dish", "yemek, tabak"), ("street food", "sokak yemeği"), ("spicy", "acılı, baharatlı"), ("sour", "ekşi"),
      ("bitter", "acı (tat)"), ("crunchy", "çıtır"), ("delicious", "lezzetli"), ("recipe", "tarif"), ("taste", "tatmak"), ("salty", "tuzlu"), ("sweet", "tatlı"), ("dumplings", "hamur köftesi, mantı türü")]
YM = [("sushi", "Japan"), ("pizza", "Italy"), ("paella", "Spain"), ("croissant", "France"), ("baklava", "Türkiye"), ("tacos", "Mexico"), ("dim sum", "China"), ("moussaka", "Greece"), ("schnitzel", "Austria")]
FIL = ["visit", "enjoy", "taste", "try", "stop", "cook", "like", "watch", "plan", "carry", "cry", "dance", "prepare", "study", "travel", "order", "shop", "bake", "invite", "decide"]
def past_s(R):
    v = R.choice(FIL)
    if ('pa', v) in KUL: raise Atla
    KUL.add(('pa', v)); d = past(v)
    return q(f"What is the past form of “{v}”?", d, R.sample(past_yanlis(v), 3), f"{v} → {d}." + (" Sessiz + y → ied." if d.endswith("ied") else " Tek heceli, sessiz-ünlü-sessiz → son harf ikilenir." if d.endswith(v[-1] * 2 + "ed") else ""))
PC = [("Last summer we ___ Italy. (visit)", "visited"), ("I ___ Japanese food for the first time yesterday. (try)", "tried"), ("My mum ___ a delicious paella last night. (cook)", "cooked"),
      ("They ___ the street food in Bangkok. (enjoy)", "enjoyed"), ("The bus ___ in front of the restaurant. (stop)", "stopped"), ("We ___ a cooking show on TV last weekend. (watch)", "watched"),
      ("My grandma ___ baklava for the guests. (bake)", "baked"), ("Ali ___ to Spain two years ago. (travel)", "travelled"), ("We ___ pizza for dinner on Friday. (order)", "ordered"), ("She ___ our friends to the party. (invite)", "invited")]
NEG = [("We ___ the soup. It was too salty. (not / like)", "didn't like"), ("___ you taste the dumplings? — Yes, I did.", "Did"), ("She ___ the recipe. She cooked without it. (not / use)", "didn't use"),
       ("Did they enjoy the food? — No, they ___.", "didn't"), ("___ your dad cook dinner last night? — Yes, he did.", "Did"), ("I ___ any sugar in my tea. (not / add)", "didn't add"),
       ("Did you visit Paris? — Yes, I ___.", "did"), ("He ___ the spicy dish. It was too hot for him. (not / finish)", "didn't finish"),
       ("Did Elif bake the cake herself? — No, she ___. Her mum baked it.", "didn't"), ("___ they order sushi? — No, they didn't.", "Did"), ("My little brother ___ the vegetables. (not / eat)", "didn't eat"),
       ("We ___ to the restaurant. We took a taxi. (not / walk)", "didn't walk"), ("Did Grandpa like the dumplings? — Yes, he ___.", "did")]
def neg_s(R):
    i = R.randrange(len(NEG))
    if ('ng', i) in KUL: raise Atla
    KUL.add(('ng', i)); c, d = NEG[i]
    if " " in d:
        v = d.split(" ")[1]; alt = [f"didn't {past(v)}", f"don't {v}", f"not {past(v)}", f"doesn't {v}"]
    else:
        alt = {"Did": ["Do", "Does", "Was"], "did": ["do", "was", "didn't"], "didn't": ["don't", "weren't", "did"]}[d]
    return q(c, d, R.sample(alt, 3), "Simple Past olumsuz: didn't + yalın fiil; soru: Did + özne + yalın fiil?")
TAGS = [("You tasted the sushi, ___?", "didn't you"), ("They didn't like the soup, ___?", "did they"), ("She cooked dinner, ___?", "didn't she"), ("We enjoyed the trip, ___?", "didn't we"),
        ("Ali didn't try the dish, ___?", "did he"), ("The food was spicy, ___?", "wasn't it"), ("Your parents visited Japan, ___?", "didn't they"), ("You didn't order dessert, ___?", "did you"), ("The tacos weren't spicy, ___?", "were they"), ("Mert cooked the pasta, ___?", "didn't he")]
S2 = [("Düzenli fiiller geçmişte -ed alır.", True, ""), ("“stop” fiilinin geçmiş hâli “stoped”dir.", False, "doğrusu stopped"), ("“Did you enjoyed?” doğru bir sorudur.", False, "doğrusu Did you enjoy?"),
      ("“try” fiilinin geçmiş hâli “tried”dir.", True, ""), ("Olumlu cümlenin soru eki olumsuz olur.", True, ""), ("“sour” ekşi demektir.", True, ""), ("“ingredient” malzeme demektir.", True, ""),
      ("“spicy” tatlı demektir.", False, "acılı, baharatlı demektir"), ("“didn't” = did not.", True, ""), ("Sushi İtalyan mutfağına aittir.", False, "Japon mutfağına aittir"), ("“crunchy” çıtır demektir.", True, "")]
K2_K = L([("Which word means “malzeme”?", "ingredient", ["recipe", "dish", "cuisine"], "ingredient = malzeme."),
          ("Last week we ___ my grandparents. (visit)", "visited", ["visit", "visits", "visiting"], "Last week → geçmiş: visited.")])
K2_Z = L([("Green apples and lemon juice taste ___.", "sour", ["sweet", "crunchy", "salty"], "Limon ve yeşil elma ekşidir."),
          ("Which country is sushi from?", "Japan", ["China", "Italy", "Spain"], "Sushi Japon yemeğidir.")])
K2_C = L([("Read: “Last month Emre travelled to Spain with his family. They tasted paella and they loved it. They didn't try the spicy soup because Emre's sister doesn't like spicy food.” Which is true?", "Emre's family loved paella.", ["They tried the spicy soup.", "Emre's sister loves spicy food.", "They travelled to Italy."], "They tasted paella and they loved it."),
          ("Find the mistake: “We didn't enjoyed the dinner because the fish was too salty.”", "enjoyed → enjoy olmalı", ["didn't → don't olmalı", "was → were olmalı", "salty → salt olmalı"], "didn't + yalın fiil.")])
K[2] = {
 'kolay': uret(K2_K + [past_s, kelime_tr(V2, bol=(0, 7)), kelime_en(V2, bol=(0, 7)), kv(YM, "Which country is <b>{k}</b> from?", 'ym'), dogru_s(S2, DS("Simple Past and food"))], 15, tavan=3),
 'zor': uret(K2_Z + [past_s, bs(PC, [past(v) for v in FIL] + ["visit", "tryed", "stoped"], 'pc', "Geçmiş zaman (Simple Past): düzenli fiil + -ed."), neg_s, kelime_tr(V2, bol=(7, None)), dogru_s(S2, YS("Simple Past and food"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [neg_s, bs(TAGS, ["didn't you", "did they", "didn't she", "didn't we", "did he", "wasn't it", "didn't they", "did you", "were they", "didn't he", "don't you"], 'tags', "Olumlu cümle → olumsuz etiket; olumsuz cümle → olumlu etiket."), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(7, None))], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Which word means “lezzetli”?", "delicious", ["bitter", "sour", "salty"], "delicious = lezzetli."),
                  ("What is the nationality of a person from Spain?", "Spanish", ["Spainish", "Spaniard's", "Spain"], "Spain → Spanish.")]) +
               [mil_s, bas_s, past_s, kelime_tr(V1 + V2, "“{k}” — Türkçesi nedir?"), kelime_en(V1 + V2, "“{t}” İngilizcede hangi kelimedir?"), kv(YM, "<b>{k}</b> comes from which country?", 'ymU')], 20, tavan=4),
 'zor': uret(L([("Which is a famous dish from Türkiye?", "baklava", ["sushi", "tacos", "paella"], "Baklava Türk mutfağına aittir.")]) +
             [dil_s, bs(PC, [past(v) for v in FIL] + ["visit", "tryed", "stoped"], 'pc'), neg_s, past_s, oncul_s(SU, 3, "Which statements are correct? / Hangileri doğrudur?")], 20, tavan=4),
 'cokzor': uret(L([("Read: “Last year Lena visited Türkiye. She is German, but she learned some Turkish words. She tasted baklava and she wanted to learn the recipe.” Which is NOT true?", "Lena is Turkish.", ["Lena visited Türkiye last year.", "Lena learned some Turkish words.", "Lena tasted baklava."], "She is German."),
                  ("Choose the correct sentence.", "Did you try the Greek salad? — Yes, I did. It was delicious.", ["Did you tried the Greek salad? — Yes, I did.", "Do you try the Greek salad yesterday? — Yes, I do.", "Did you try the greek salad? — Yes, I tried."], "Did + yalın fiil; kısa cevap Yes, I did; Greek büyük harfle.")]) +
                [dil_s, neg_s, bs(TAGS, ["didn't you", "did they", "didn't she", "didn't we", "did he", "wasn't it", "didn't they", "did you", "were they", "didn't he", "don't you"], 'tags'), oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdakilerden hangileri doğrudur?"), dogru_s(SU, YS("World and Culture"), yanlis=True)], 20, tavan=4),
}
