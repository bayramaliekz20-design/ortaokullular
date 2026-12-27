# 7. sınıf İngilizce · Unit 6: Celebrations
# K1 Offers, accepting and refusing · K2 Arrangements, needs and quantity
K = {}

# ---------------- K1 ----------------
OF = [("Would you like some cake?", "Yes, please. Just a little."), ("Would you like a sandwich?", "Yes, I'd love one."), ("Would you like some more juice?", "No, thanks. I am full."),
      ("Would you like to come to my party?", "I'd love to, but I have to study."), ("Shall I help you with the decorations?", "That's very kind of you."), ("Can I get you something to drink?", "Some lemonade, please."),
      ("Would you like to dance?", "Sure, why not?"), ("How about some ice cream?", "No, thank you. I don't like sweets.")]
def of_s(R):
    s, d = R.choice(_bos(OF, lambda x: ('of', x[0]))); KUL.add(('of', s))
    return q(f"A: {s}<br>B: ___", d, sec(R, d, [y for x, y in OF if y != d] + ["Yes, I do it.", "No, I wouldn't like it never."]), "Would you like…? ile ikram/teklif yapılır; Yes, please / No, thanks ile cevaplanır.")
KR = {"accepting (kabul)": ["Yes, please.", "I'd love to.", "Sure, why not?", "That sounds great!", "Yes, I'd love some.", "Of course, with pleasure."],
      "refusing (ret)": ["No, thanks. I am full.", "Sorry, I can't.", "I'd love to, but I'm busy.", "No, thank you.", "I'm afraid I can't come.", "Maybe another time."]}
V1 = [("guest", "misafir"), ("guest list", "davetli listesi"), ("decorate", "süslemek"), ("balloon", "balon"), ("candle", "mum"), ("invitation card", "davetiye"), ("celebrate", "kutlamak"),
      ("anniversary", "yıl dönümü"), ("host", "ev sahibi"), ("costume", "kostüm"), ("fireworks", "havai fişek"), ("ceremony", "tören"), ("present", "hediye"), ("organize", "düzenlemek")]
WY = [("___ you like some biscuits? — Yes, please.", "Would"), ("Would you like ___ tea? — No, thanks.", "some"), ("Would you like ___ come to the concert with us?", "to"), ("I'd love ___, but I have a headache.", "to"),
      ("Would you like a piece of cake? — Yes, ___.", "please"), ("Would you like some soup? — No, ___. I'm not hungry.", "thanks"), ("___ I bring some drinks for the party?", "Shall"), ("Sorry, I ___ come. I have to visit my grandmother.", "can't")]
S1 = [("“Would you like …?” ikram ya da teklif bildirir.", True, ""), ("“Yes, please.” kabul bildirir.", True, ""), ("“No, thanks.” kabul bildirir.", False, "ret bildirir"),
      ("“Would you like to come …?” yapısında to + yalın fiil kullanılır.", True, ""), ("“Would you like come?” doğrudur.", False, "would you like to come"), ("“candle” mum demektir.", True, ""),
      ("“guest” misafir demektir.", True, ""), ("“invitation card” davetiye demektir.", True, ""), ("“I'd love to, but …” kibar bir ret bildirir.", True, ""), ("“host” konuk demektir.", False, "ev sahibi demektir")]
K1_K = L([("Which one is an offer (teklif)?", "Would you like some popcorn?", ["I like popcorn.", "Popcorn is delicious.", "Where is the popcorn?"], "Would you like…? = ister misin?")])
K1_C = L([("A: Would you like to join our New Year's party?<br>B: I'd love to, but my cousins are visiting us that night.<br>What does B do?", "B refuses the invitation politely.", ["B accepts the invitation.", "B invites A to a party.", "B organizes the party."], "I'd love to, but… kibar bir rettir."),
          ("Find the mistake: “Would you like some cake? — Yes, I would like some cakes very.”", "“Yes, please.” ya da “Yes, I'd like some.” olmalı", ["some → any olmalı", "Would → Will olmalı", "cake → cakes olmalı"], "Kabul: Yes, please / Yes, I'd love some.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(V1, bol=(0, 7)), kelime_en(V1, bol=(0, 7)), gs(KR, "“{x}” → This answer is …", ekstra=["a question", "an order"]), dogru_s(S1, DS("Offers"))], 15, tavan=3),
 'zor': uret([of_s, bs(WY, ["Would", "some", "to", "please", "thanks", "Shall", "can't", "any", "Do", "like"], 'wy', "Would you like + isim / to + fiil? — Yes, please. / No, thanks."), gh(KR, "Which one is “{g}”?"), kelime_tr(V1, bol=(7, None)), dogru_s(S1, YS("Offers"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [of_s, bs(WY, ["Would", "some", "to", "please", "thanks", "Shall", "can't", "any", "Do", "like"], 'wy'), oncul_s(S1), oncul_s(S1, 4), kelime_en(V1, bol=(7, None)), gh(KR, "Which one is NOT “{g}”?", degil=True)], 15, tavan=3),
}

# ---------------- K2 ----------------
SY = {"countable (sayılabilen)": ["balloons", "candles", "sandwiches", "invitation cards", "chairs", "cups", "biscuits", "plates", "eggs", "apples"],
      "uncountable (sayılamayan)": ["juice", "sugar", "milk", "water", "lemonade", "bread", "cheese", "flour", "tea", "music"]}
def hm_s(R):
    g = R.choice(list(SY)); x = R.choice(_bos(SY[g], lambda x: ('hm', x))); KUL.add(('hm', x)); d = "How many" if g.startswith("countable") else "How much"
    return q(f"___ {x} do we need for the party?", d, ["How many" if d == "How much" else "How much", "How often", "How long"], f"{x} → {g}: {d}.")
A_ = "Sayılabilen: many / a few; sayılamayan: much / a little; olumlu: some; olumsuz/soru: any."
QN_Z = L([("We have only ___ balloons. Let's buy more.", "a few", ["a little", "much", "any"], "balloons sayılabilir; az miktar → a few."),
          ("Are there ___ candles for the cake? — No, there aren't any.", "any", ["some", "much", "a little"], "Soru cümlesinde any kullanılır."),
          ("We need ___ milk for the pancakes, just one cup.", "a little", ["a few", "many", "any"], "milk sayılamaz; az miktar → a little."),
          ("How ___ cups do we need? — Twenty.", "many", ["much", "little", "few"], "cups sayılabilir → How many."),
          ("How ___ lemonade do we need? — Two litres.", "much", ["many", "few", "a lot"], "lemonade sayılamaz → How much.")])
QN_C = L([("There isn't ___ juice in the fridge. Let's buy some.", "any", ["some", "many", "a few"], "Olumsuz cümlede any; juice sayılamaz."),
          ("We've got ___ sugar, so we can make a cake. We don't need to buy it.", "some", ["any", "many", "a few"], "Olumlu cümlede some; sugar sayılamaz."),
          ("We don't have ___ time. The guests are coming in five minutes!", "much", ["many", "a few", "some"], "time sayılamaz; olumsuzda much."),
          ("There are too ___ people here. The room is crowded.", "many", ["much", "little", "any"], "people sayılabilir; too many."),
          ("Only twelve guests can sit. There aren't ___ chairs for all twenty guests.", "enough", ["some", "a little", "much"], "Yeterli değil → not enough.")])
SR = ["prepare a guest list", "decorate the house", "send the invitation cards", "prepare lots of food"]
SRA = ["First", "Then", "After that", "Finally"]
def sira_s(R):
    i = R.randrange(4); tip = ('sr', i)
    if tip in KUL: raise Atla
    KUL.add(tip)
    metin = " ".join(f"{SRA[j] if j != i else '___'}, you should {SR[j]}." for j in range(4))
    return q(metin, SRA[i], [x for x in SRA if x != SRA[i]], "Sıralama: First → Then → After that → Finally.")
PL = [("Ece's birthday party", "We should buy a cake and candles."), ("a picnic", "We should take sandwiches and a blanket."), ("a surprise party", "We shouldn't tell the birthday girl."), ("a costume party", "Everybody should wear a costume."),
      ("New Year's Eve", "We should watch the fireworks at midnight."), ("a graduation ceremony", "We should wear smart clothes.")]
def pl_s(R):
    k, t = R.choice(_bos(PL, lambda x: ('pl', x[0]))); KUL.add(('pl', k))
    return q(f"Which suggestion is the most suitable for {k}?", t, sec(R, t, [y for x, y in PL if y != t]), f"{k} → {t}")
S2 = [("Sayılabilen isimler “How many” ile sorulur.", True, ""), ("“juice” sayılabilen bir isimdir.", False, "sayılamayan"), ("Olumlu cümlede genellikle “some” kullanılır.", True, ""),
      ("Olumsuz ve soru cümlelerinde genellikle “any” kullanılır.", True, ""), ("“a few” sayılamayan isimlerle kullanılır.", False, "sayılabilenlerle; sayılamayan için a little"), ("“How much sugar …?” doğrudur.", True, ""),
      ("“First, then, after that, finally” sıralama bildirir.", True, ""), ("“How many milk do we need?” doğrudur.", False, "How much milk"), ("“balloons” sayılabilen bir isimdir.", True, ""), ("“a little” sayılamayan isimlerle kullanılır.", True, "")]
K2_K = L([("___ candles do we need? — Twelve.", "How many", ["How much", "How old", "How often"], "candles sayılabilir → How many.")])
K2_C = L([("Read: “We need 20 cups, but we have only 12. We have 3 bottles of lemonade, and we need 3. We have no candles.” What should they buy?", "Some cups and candles", ["Some lemonade and cups", "Only lemonade", "Nothing"], "Lemonade yeterli; cups ve candles eksik."),
          ("Find the mistake: “How much balloons do we need? — We need a little balloons.”", "How much → How many, a little → a few olmalı", ["need → needs olmalı", "balloons → balloon olmalı", "do → does olmalı"], "balloons sayılabilir.")])
K[2] = {
 'kolay': uret(K2_K + [hm_s, gs(SY, "“{x}” is …", ekstra=["a verb", "an adjective"]), sira_s, dogru_s(S2, DS("Quantity"))], 15, tavan=4),
 'zor': uret([hm_s, pl_s, gh(SY, "Which one is “{g}”?"), dogru_s(S2, YS("Quantity"), yanlis=True)] + QN_Z, 15, tavan=3),
 'cokzor': uret(K2_C + QN_C + [oncul_s(S2), oncul_s(S2, 4), pl_s, gh(SY, "Which one is NOT “{g}”?", degil=True, ad='syd')], 15, tavan=3),
}

SU = S1 + S2 + [("“How many water do you drink?” doğrudur.", False, "How much water"), ("“There aren't some eggs.” doğrudur.", False, "olumsuzda any"), ("“Shall I …?” yardım teklif eder.", True, ""),
                ("“Maybe another time.” kabul bildirir.", False, "ret bildirir"), ("“fireworks” havai fişek demektir.", True, ""), ("“decorate” davet etmek demektir.", False, "süslemek demektir")]
UC = [("A: Shall I carry the plates? B: ___", "Yes, please. That's very helpful."), ("A: Would you like some more rice? B: ___", "No, thanks. I've had enough."), ("A: Can you come to my party on Saturday? B: ___", "I'm afraid I can't. I'm going to Bursa."),
      ("A: How about some fruit salad? B: ___", "Sounds delicious! I'd love some."), ("A: Would you like to help us with the decorations? B: ___", "Of course! What can I do?"), ("A: Do you want a cup of hot chocolate? B: ___", "Yes, please. It's so cold today.")]
UB = [("Would you like ___ popcorn? — Yes, please.", "some"), ("How ___ guests are coming to the party?", "many"), ("Let's ___ the classroom with balloons for the teacher's birthday.", "decorate"),
      ("We ___ Republic Day on 29th October.", "celebrate"), ("I'd love to come, ___ I have a piano lesson.", "but"), ("There isn't ___ cheese left. We should buy some.", "any"),
      ("The ___ welcomed all the guests at the door.", "host"), ("___, you should send the invitation cards. Then, decorate the place.", "First")]
U = {
 'kolay': uret([tn(V1, "Which word means “{t}”?", 'v1U'), hm_s, gs(KR, "“{x}” is …", 'krU', ekstra=["a question", "an order"]), gs(SY, "“{x}” → This noun is …", 'syU', ekstra=["a verb", "an adjective"]), dogru_s(SU, DS("Celebrations")), bs(UB, ["some", "many", "decorate", "celebrate", "but", "any", "host", "First", "much", "guest"], 'ub')], 20, tavan=4),
 'zor': uret([of_s, hm_s, kv(V1, "What does “{k}” mean?", 'v1kU'), bs(UB, ["some", "many", "decorate", "celebrate", "but", "any", "host", "First", "much", "guest"], 'ub'), oncul_s(SU, 3), gh(KR, "Which answer is “{g}”?", ad='krUg'), pl_s], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4), dogru_s(SU, YS("Celebrations"), yanlis=True), gh(KR, "Which answer is NOT “{g}”?", degil=True, ad='krUd'), gh(SY, "Which noun is NOT “{g}”?", degil=True, ad='syUd'), kv([(x.replace(" B: ___", "<br>B: ___"), y) for x, y in UC], "{k}", 'uc'), hm_s], 20, tavan=4),
}
