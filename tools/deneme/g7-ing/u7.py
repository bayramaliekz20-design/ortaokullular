# 7. sınıf İngilizce · Unit 7: Dreams
# K1 Making predictions with will · K2 Dreams for the future
K = {}

# ---------------- K1 ----------------
WL = [("Scientists are building houses on Mars now. In the future, people ___ live there.", "will"), ("I think robots ___ do our homework. Teachers won't allow it!", "won't"), ("___ cars fly in 2050? — I hope so.", "Will"),
      ("Will we use paper money in the future? — No, we ___.", "won't"), ("She will ___ a famous doctor one day.", "become"), ("The world will ___ a more peaceful place.", "be"),
      ("Will they be the champion? — Yes, they ___.", "will"), ("I want to learn French. Maybe I ___ study in Paris one day.", "will"), ("People ___ probably live longer in the future.", "will"), ("Don't worry. You ___ pass the exam. You studied hard.", "will")]
KS = [("will definitely", 100), ("will probably", 80), ("may / might", 50), ("probably won't", 20), ("definitely won't", 0)]
def ks_s(R):
    a, y = R.choice(_bos(KS, lambda x: ('ks', x[0]))); KUL.add(('ks', a))
    return q(f"Which expression shows about %{y} certainty?", a, R.sample([x for x, _ in KS if x != a], 3), "will definitely %100 > will probably %80 > may/might %50 > probably won't %20 > definitely won't %0.")
def ks2_s(R):
    xs = R.sample(KS, 3); tip = R.choice(['en', 'az']); key = ('ks2', tuple(sorted(x for x, _ in xs)), tip)
    if key in KUL: raise Atla
    KUL.add(key); d = max(xs, key=lambda x: x[1])[0] if tip == 'en' else min(xs, key=lambda x: x[1])[0]
    return q(f"Which one shows the {'strongest' if tip == 'en' else 'weakest'} possibility: {', '.join(x for x, _ in xs)}?", d, [x for x, _ in xs if x != d] + ["They are all the same."], "will definitely > will probably > may/might > probably won't > definitely won't.")
def form_s(R):
    o = R.choice(["I", "She", "They", "My brother", "We", "Scientists"]); v, x = R.choice([("travel", "to the Moon"), ("live", "under the sea"), ("become", "a pilot"), ("discover", "new planets"), ("build", "smart cities"), ("speak", "three languages")])
    if ('fm', o, v) in KUL: raise Atla
    KUL.add(('fm', o, v))
    return q("Which sentence is grammatically correct?", f"{o} will {v} {x}.", [f"{o} will {s3(v)} {x}.", f"{o} will to {v} {x}.", f"{o} wills {v} {x}."], "will + yalın fiil; will her özneyle aynı kalır.")
S1 = [("“will” gelecekle ilgili tahmin bildirir.", True, ""), ("“will” den sonra fiil -s alır: “She will goes.”", False, "will + yalın fiil"), ("“won't” = will not.", True, ""),
      ("“I hope so.” umarım öyle olur demektir.", True, ""), ("“may / might” kesinlik bildirir.", False, "olasılık (%50) bildirir"), ("“will definitely” en güçlü tahmindir.", True, ""),
      ("“Will they win? — Yes, they will.” doğrudur.", True, ""), ("“I hope not.” umarım öyle olmaz demektir.", True, ""), ("“They will to visit us.” doğrudur.", False, "will visit"), ("“probably won't” %80 olasılık bildirir.", False, "%20 civarıdır")]
K1_K = L([("Which sentence is a prediction?", "People will live on Mars in 2100.", ["People live on Earth.", "People lived in caves.", "People are living in cities."], "will + fiil = tahmin.")])
K1_C = L([("Read: “In 2050, cars will definitely be electric. People will probably work from home. We may live in smart houses, but we definitely won't stop reading books.” Which prediction is the LEAST certain?", "We may live in smart houses.", ["Cars will be electric.", "People will probably work from home.", "We won't stop reading books."], "may = %50, en zayıf kesinlik."),
          ("Find the mistake: “I think my sister will becomes a famous singer, and she wills travel the world.”", "will becomes → will become, wills → will olmalı", ["think → thinks olmalı", "famous → fame olmalı", "travel → travels olmalı"], "will + yalın fiil.")])
K1_Z = L([("“Will you be at home tomorrow?” Choose the correct negative short answer.", "No, I won't.", ["No, I don't.", "No, I willn't.", "No, I am not will."], "Kısa cevap: No, I won't."),
          ("Which sentence shows a 50% possibility?", "We might go to the cinema tonight.", ["We will definitely go to the cinema.", "We went to the cinema.", "We definitely won't go to the cinema."], "might = belki (%50).")])
K[1] = {
 'kolay': uret(K1_K + [form_s, ks_s, bs(WL, ["will", "won't", "Will", "become", "be", "becomes", "is", "Do"], 'wl', "Gelecek tahmini: will / won't + yalın fiil."), dogru_s(S1, DS("will"))], 15, tavan=4),
 'zor': uret(K1_Z + [form_s, ks2_s, bs(WL, ["will", "won't", "Will", "become", "be", "becomes", "is", "Do"], 'wl'), dogru_s(S1, YS("will"), yanlis=True), ks_s], 15, tavan=3),
 'cokzor': uret(K1_C + [ks2_s, oncul_s(S1), oncul_s(S1, 4), form_s], 15, tavan=5),
}

# ---------------- K2 ----------------
V2 = [("dream", "hayal"), ("career", "kariyer"), ("predict", "tahmin etmek"), ("prediction", "tahmin"), ("imagine", "hayal etmek"), ("peaceful", "barışçıl, huzurlu"), ("invention", "icat"),
      ("technology", "teknoloji"), ("future", "gelecek"), ("successful", "başarılı"), ("believe", "inanmak"), ("goal", "hedef"), ("achieve", "başarmak"), ("hope", "ummak")]
JB = [("I want to help sick people. I will be a ___.", "doctor"), ("I love designing buildings. I will be an ___.", "architect"), ("I want to explore space. I will be an ___.", "astronaut"),
      ("I love animals and want to help them. I will be a ___.", "vet"), ("I want to fly planes. I will be a ___.", "pilot"), ("I like writing stories. I will be a ___.", "writer"),
      ("I want to teach children. I will be a ___.", "teacher"), ("I want to make new inventions. I will be a ___.", "scientist")]
def jb_s(R):
    c, d = R.choice(_bos(JB, lambda x: ('jb', x[0]))); KUL.add(('jb', c))
    return q(c, d, sec(R, d, [y for _, y in JB if y != d]), f"Mesleğe uygun cümle: {d}.")
PH = [("I ___ that people will live in peace.", "believe"), ("In my ___, robots will do the housework.", "opinion"), ("I think the Internet will become more ___ .", "popular"),
      ("Maybe people ___ travel to other planets on holiday.", "will"), ("I hope ___. I want to see that day!", "so"), ("I hope ___. That would be terrible.", "not"),
      ("My ___ is to become an engineer.", "dream"), ("If I work hard, I will ___ my goals.", "achieve")]
S2 = [("“dream” hayal demektir.", True, ""), ("“I believe …” inandığımı bildirir.", True, ""), ("“career” kariyer demektir.", True, ""), ("“peaceful” savaşçı demektir.", False, "barışçıl demektir"),
      ("Geleceğe dair metinlerde “will, may, probably” sık geçer.", True, ""), ("“invention” icat demektir.", True, ""), ("“achieve” başarısız olmak demektir.", False, "başarmak demektir"),
      ("“My dream is to be a vet.” doğru bir cümledir.", True, ""), ("“imagine” hayal etmek demektir.", True, ""), ("“I will to be a doctor.” doğrudur.", False, "I will be a doctor")]
K2_K = L([("Which word means “hayal”?", "dream", ["goal", "career", "future"], "dream = hayal.")])
K2_C = L([("Read: “Zehra wants to be an astronaut. She believes people will live on the Moon one day. She studies physics hard because she wants to achieve her dream.” Why does Zehra study physics hard?", "Because she wants to achieve her dream.", ["Because she lives on the Moon.", "Because she is a physics teacher.", "Because she doesn't like space."], "Metinde sebep açıktır."),
          ("Choose the best response: “I think we will find a cure for all diseases in the future.”", "I hope so. That would be great!", ["I hope not. That would be great!", "No, I won't.", "Yes, we did."], "Olumlu bir dileğe I hope so ile cevap verilir.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 7)), kelime_en(V2, bol=(0, 7)), jb_s, dogru_s(S2, DS("Dreams"))], 15, tavan=3),
 'zor': uret([jb_s, bs(PH, ["believe", "opinion", "popular", "will", "so", "not", "dream", "achieve", "think", "goal"], 'ph'), kelime_tr(V2, bol=(7, None)), dogru_s(S2, YS("Dreams"), yanlis=True), form_s], 15, tavan=3),
 'cokzor': uret(K2_C + [bs(PH, ["believe", "opinion", "popular", "will", "so", "not", "dream", "achieve", "think", "goal"], 'ph'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(7, None)), ks2_s], 15, tavan=3),
}

SU = S1 + S2 + [("“I won't forget you.” olumsuz bir gelecek cümlesidir.", True, ""), ("“Will she come? — Yes, she comes.” doğrudur.", False, "Yes, she will"), ("“goal” gol atmak demektir (bu ünitede).", False, "hedef demektir")]
UB = [("In 2080, people ___ use flying cars. I am 100% sure!", "will"), ("Ali wants to be a ___ because he loves helping animals.", "vet"), ("I don't think so. Robots ___ replace teachers.", "won't"),
      ("Scientists ___ discover a new planet next year. It's 50% possible.", "may"), ("My ___ is to travel around the world.", "dream"), ("Will people live longer? — I ___ so.", "hope"),
      ("The future will be more ___ . There will be no wars.", "peaceful"), ("Thomas Edison's most famous ___ is the light bulb.", "invention")]
UC = L([("A: Will it rain tomorrow?<br>B: I'm not sure. It ___ rain.", "might", ["will definitely", "definitely won't", "wills"], "Emin olmadığımızda may/might kullanırız."),
         ("I'm sure our team ___ win. They are the best!", "will definitely", ["might", "probably won't", "will to"], "I'm sure → will definitely."),
         ("My cousin wants to be an ___ because she likes planning buildings.", "architect", ["astronaut", "vet", "pilot"], "Bina tasarlayan kişi: architect."),
         ("I ___ that one day there will be no hunger in the world.", "believe", ["achieve", "imagine to", "predicts"], "I believe that… = …e inanıyorum."),
         ("A: Will you study medicine?<br>B: ___ . My dream is to be a surgeon.", "Definitely", ["I hope not", "Definitely not", "I don't think so"], "Hayali cerrah olmak olduğuna göre kesin olumlu cevap."),
         ("Robots will do many jobs in the future, but they ___ replace good teachers. I am sure about it.", "definitely won't", ["will definitely", "might", "will probably"], "I am sure + olumsuz → definitely won't.")])
U = {
 'kolay': uret([tn(V2, "Which word means “{t}”?", 'v2U'), form_s, ks_s, dogru_s(SU, DS("Dreams")), bs(UB, ["will", "vet", "won't", "may", "dream", "hope", "peaceful", "invention", "wills", "pilot"], 'ub'), jb_s] + UC, 20, tavan=4),
 'zor': uret([ks2_s, form_s, kv(V2, "What does “{k}” mean?", 'v2kU'), bs(UB, ["will", "vet", "won't", "may", "dream", "hope", "peaceful", "invention", "wills", "pilot"], 'ub'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4), dogru_s(SU, YS("Dreams"), yanlis=True), ks2_s, form_s, kv(V2, "“{k}” — Türkçesi nedir?", 'v2kU2')], 20, tavan=5),
}
