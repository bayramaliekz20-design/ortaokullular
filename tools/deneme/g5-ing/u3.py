# 5. sınıf İngilizce · Unit 3: Personal Life
K = {}

# ---------------- K1 Body parts, appearance and clothes ----------------
V1 = [("head", "baş"), ("neck", "boyun"), ("finger", "parmak"), ("face", "yüz"), ("shoulder", "omuz"), ("knee", "diz"), ("tall", "uzun boylu"), ("thin", "zayıf"),
      ("wavy hair", "dalgalı saç"), ("round face", "yuvarlak yüz"), ("jumper", "kazak"), ("trousers", "pantolon"), ("raincoat", "yağmurluk"), ("skirt", "etek"), ("boots", "çizme"), ("cap", "kep / şapka")]
GIY = [("We wear ___ on our hands in winter.", "gloves"), ("We wear a ___ when it is rainy.", "raincoat"), ("We wear ___ on our eyes when it is sunny.", "sunglasses"),
       ("We wear a ___ around our neck when it is cold.", "scarf"), ("We wear ___ on our feet in snowy weather.", "boots"), ("We wear a ___ on our head to protect it from the sun.", "cap"),
       ("We carry an ___ to stay dry in the rain.", "umbrella"), ("We wear a warm ___ over our clothes in winter.", "coat")]
def giy_s(R):
    c, d = R.choice(GIY)
    return q(c, d, sec(R, d, [x for _, x in GIY if x != d]), f"Doğru cevap: {d}.")
VUC = [("We see with our", "eyes"), ("We hear with our", "ears"), ("We smell with our", "nose"), ("We walk with our", "feet"), ("We hold a pen with our", "fingers"),
       ("We eat and speak with our", "mouth"), ("We chew food with our", "teeth"), ("We think with our", "brain")]
def vuc_s(R):
    c, d = R.choice(VUC)
    return q(f"{c} ___.", d, sec(R, d, [x for _, x in VUC if x != d]), f"{c} {d}.")
COGUL = [("tooth", "teeth"), ("foot", "feet"), ("child", "children"), ("man", "men"), ("woman", "women"), ("mouse", "mice")]
def cogul_s(R):
    t, c = R.choice(COGUL)
    if R.random() < 0.5:
        return q(f"“{t}” kelimesinin çoğulu hangisidir?", c, sec(R, c, [t + "s", t + "es", c + "s"]), f"Düzensiz çoğul: {t} → {c}.")
    return q(f"“{c}” kelimesinin tekili hangisidir?", t, sec(R, t, [c[:-1] if c.endswith('s') else c + "s", c + "s", [x for x, _ in COGUL if x != t][0]]), f"Düzensiz çoğul: {t} → {c}.")
IYE = [("I", "my"), ("you", "your"), ("he", "his"), ("she", "her"), ("we", "our"), ("they", "their"), ("it", "its")]
IYEC = [("Ali loves ___ new jacket.", "his"), ("Zeynep is wearing ___ blue skirt.", "her"), ("We are wearing ___ school uniforms.", "our"), ("The twins have got ___ caps.", "their"),
        ("I can't find ___ gloves.", "my"), ("Is this ___ scarf, Deniz? — Yes, it's mine.", "your"), ("My brother washes ___ face every morning.", "his"), ("My sisters love ___ boots.", "their"),
        ("Grandma is looking for ___ glasses.", "her"), ("The cat is playing with ___ tail.", "its")]
def iye_s(R):
    c, d = R.choice(IYEC)
    return q(c, d, sec(R, d, [y for _, y in IYE if y != d] + ["him", "them"]), f"Sahibine göre iyelik sıfatı: {d}.")
TARIF = [("She is tall and thin. She has got long, curly hair.", "uzun boylu, zayıf, uzun kıvırcık saçlı"), ("He is short. He has got short, straight hair.", "kısa boylu, kısa düz saçlı"),
         ("She has got wavy hair and a round face.", "dalgalı saçlı, yuvarlak yüzlü"), ("He has got blonde hair and blue eyes.", "sarı saçlı, mavi gözlü"),
         ("He is tall and he has got a beard.", "uzun boylu, sakallı"), ("She has got straight black hair and an oval face.", "düz siyah saçlı, oval yüzlü")]
S1 = [("“teeth” kelimesinin tekili “tooth”tur.", True, ""), ("“feet” kelimesinin tekili “foot”tur.", True, ""), ("Kadın için “his” kullanılır.", False, "kadın için her kullanılır"),
      ("“curly hair” kıvırcık saç demektir.", True, ""), ("Sunglasses are for rainy days.", False, "güneşli günler içindir"), ("We wear gloves on our hands.", True, ""),
      ("“tall” kısa boylu demektir.", False, "uzun boylu demektir"), ("“their” birden çok kişinin sahipliğini gösterir.", True, ""), ("“foots” doğru bir çoğuldur.", False, "doğrusu feet"),
      ("“scarf” atkı demektir.", True, "")]
K1_K = L([
 ("Which one is a body part?", "neck", ["scarf", "jumper", "cap"], "neck (boyun) vücut parçasıdır."),
 ("Which one is clothing?", "jumper", ["finger", "knee", "shoulder"], "jumper (kazak) bir giysidir."),
 ("“Atkı” İngilizcede nedir?", "scarf", ["gloves", "boots", "coat"], "scarf = atkı."),
 ("He is not short. He is ___.", "tall", ["thin", "curly", "round"], "short'un zıttı tall."),
])
K1_Z = L([
 ("Which sentence describes a girl with long, curly hair?", "She has got long, curly hair.", ["He has got short, straight hair.", "She has got short, straight hair.", "She is bald."], "long = uzun, curly = kıvırcık."),
 ("Mert has got two ___. He brushes them every day. (diş)", "teeth", ["tooths", "tooth", "teeths"], "tooth → teeth."),
 ("Which word is the opposite of “straight” (hair)?", "curly", ["long", "blonde", "thin"], "Düz saçın zıttı kıvırcık saçtır."),
])
K1_C = L([
 ("A police officer is looking for a lost boy. His mother says: “He is short and thin. He has got curly brown hair. He is wearing a red cap and blue trousers.” Which picture matches the description?", "Kısa boylu, zayıf, kıvırcık kahverengi saçlı, kırmızı kepli ve mavi pantolonlu bir çocuk", ["Uzun boylu, sarı düz saçlı, mavi kepli bir çocuk", "Kısa boylu, kilolu, kırmızı pantolonlu bir çocuk", "Zayıf, düz siyah saçlı, şapkasız bir çocuk"], "short = kısa, thin = zayıf, curly brown hair = kıvırcık kahverengi saç, red cap = kırmızı kep, blue trousers = mavi pantolon."),
 ("Find the mistake: “My sister loves his new boots. She wears them every day.”", "his → her olmalı", ["loves → love olmalı", "them → it olmalı", "boots → boot olmalı"], "Kız kardeş (kadın) → her."),
 ("It is snowy and very cold today. What should Elif wear?", "a coat, boots, gloves and a scarf", ["sunglasses, a T-shirt and shorts", "a raincoat and sandals", "a cap and a skirt"], "Karlı ve soğuk havada kalın giyilir."),
])
K[1] = {
 'kolay': uret(K1_K + [vuc_s, giy_s, kelime_tr(V1, bol=(0, 8)), dogru_s(S1, DS("Body and clothes"))], 15, tavan=3),
 'zor': uret(K1_Z + [cogul_s, iye_s, kelime_en(V1, bol=(8, None)), kavram_s(TARIF, ["“{k}” Bu kişi nasıl biridir?"]), dogru_s(S1, YS("Body and clothes"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [iye_s, cogul_s, tanim_s(TARIF, ["Hangi cümle “{t}” birini anlatır?"]), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Daily routines and frequency ----------------
RUT = ["wake up", "get up", "brush my teeth", "have breakfast", "go to school", "do my homework", "watch TV", "go to bed", "have lunch", "take a shower", "read a book", "walk the dog"]
FIL = [("play", "chess"), ("watch", "cartoons"), ("go", "to school by bus"), ("read", "the newspaper"), ("brush", "the cat"), ("study", "English"), ("wash", "the dishes"),
       ("do", "homework"), ("have", "breakfast at seven"), ("fly", "a kite in the park"), ("fix", "old bikes"), ("carry", "a heavy school bag"), ("teach", "Maths"), ("walk", "to the park")]
ISIM = ["She", "He", "My mother", "Ali", "Our neighbour", "Selin", "My uncle"]
def s3_s(R):
    v, r = R.choice(FIL); d = s3(v); o = R.choice(ISIM)
    yan = {v, v + "s" if d != v + "s" else v + "es", v + "ing", {"have": "haves", "go": "gos", "do": "dos", "fly": "flys", "teach": "teachs", "carry": "carrys", "study": "studys", "fix": "fixs", "wash": "washs", "watch": "watchs", "brush": "brushs"}.get(v, v + "es")}
    yan.discard(d)
    return q(f"{o} ___ {r} every day. ({v})", d, R.sample(sorted(yan), 3), f"Geniş zamanda he/she/it ile fiil -s alır: {v} → {d}.")
SIK = [("always", "%100 – her zaman"), ("usually", "%80 – genellikle"), ("often", "%60 – sık sık"), ("sometimes", "%40 – bazen"), ("rarely", "%10 – nadiren"), ("never", "%0 – asla")]
def sik_s(R):
    z, t = R.choice(SIK)
    return q(f"“{z}” sıklık zarfının anlamı hangisidir?", t, sec(R, t, [y for x, y in SIK if x != z]), f"{z} = {t}.")
def sik2_s(R):
    i, j = R.sample(range(6), 2)
    a, b = SIK[i][0], SIK[j][0]
    d = a if i < j else b
    return q(f"Which one shows more frequency: “{a}” or “{b}”?", d, sec(R, d, [x for x, _ in SIK if x != d]), "Sıklık sırası: always > usually > often > sometimes > rarely > never.")
NEG = [("He ___ like milk.", "doesn't"), ("I ___ watch TV in the morning.", "don't"), ("They ___ go to school on Sundays.", "don't"), ("She ___ eat fast food.", "doesn't"),
       ("We ___ play football in the rain.", "don't"), ("My father ___ drink coffee.", "doesn't"), ("You ___ wake up early at the weekend.", "don't"), ("The baby ___ sleep at night.", "doesn't")]
def neg_s(R):
    c, d = R.choice(NEG)
    return q(c, d, ["don't" if d == "doesn't" else "doesn't", "isn't", "aren't"], f"{'he/she/it ve tekil isim' if d == 'doesn' + chr(39) + 't' else 'I/you/we/they ve çoğul'} → {d} + yalın fiil.")
TAG = [("She reads a book every evening, ___?", "doesn't she"), ("You don't watch TV, ___?", "do you"), ("They play chess, ___?", "don't they"), ("He doesn't like fish, ___?", "does he"),
       ("We go to school by bus, ___?", "don't we"), ("Ali wakes up early, ___?", "doesn't he"), ("Your sister doesn't eat meat, ___?", "does she"), ("You live in İzmir, ___?", "don't you")]
def tag_s(R):
    c, d = R.choice(TAG)
    a, b = d.split()
    yan = {("does" if a.startswith("do") and not a.startswith("does") else "do") + ("n't" if "n't" in a else "") + " " + b, a.replace("n't", "") if "n't" in a else a + "n't", a + " " + ("he" if b != "he" else "she")}
    yan = {y if " " in y else y + " " + b for y in yan}; yan.discard(d)
    yan = sorted(yan)
    while len(yan) < 3: yan.append({"doesn't": "isn't", "don't": "aren't", "do": "are", "does": "is"}[a] + " " + b)
    return q(c, d, yan[:3], "Olumlu cümleye olumsuz, olumsuz cümleye olumlu soru eki gelir; he/she/it → does, diğerleri → do.")
S2 = [("“always” en yüksek sıklığı gösterir.", True, ""), ("“rarely” “always”tan daha sık anlamına gelir.", False, "rarely nadiren demektir"), ("He/she/it ile geniş zamanda fiil -s alır.", True, ""),
      ("“doesn't”tan sonra fiil -s alır.", False, "yalın gelir: He doesn't play."), ("“never” asla demektir.", True, ""), ("“She go to school.” doğrudur.", False, "doğrusu She goes to school."),
      ("Sıklık zarfları genellikle fiilden önce gelir.", True, ""), ("“How often” sıklık sorar.", True, ""), ("“sometimes” her zaman demektir.", False, "bazen demektir"), ("“I don't like tea.” olumsuz bir cümledir.", True, "")]
K2_K = L([
 ("What do you do in the morning? — I ___ my teeth.", "brush", ["sleep", "watch", "cook"], "brush my teeth = dişlerimi fırçalarım."),
 ("“Kahvaltı yapmak” İngilizcede hangisidir?", "have breakfast", ["go to bed", "do homework", "wake up"], "have breakfast = kahvaltı yapmak."),
 ("I go to bed ___ ten o'clock.", "at", ["on", "in", "to"], "Saatten önce at."),
 ("How often do you eat fruit? — I eat fruit every day. I ___ eat fruit.", "always", ["never", "rarely", "sometimes"], "Her gün → always."),
])
K2_Z = L([
 ("Which sentence is in the correct word order?", "She usually wakes up at seven.", ["She wakes usually up at seven.", "Usually she up wakes at seven.", "She wakes up at seven usually always."], "Sıklık zarfı fiilden önce gelir."),
 ("Does Murat play basketball? — No, he ___.", "doesn't", ["don't", "isn't", "not"], "Does … ? → No, he doesn't."),
 ("He is ___ late for school. He is a very punctual student. (asla)", "never", ["always", "usually", "often"], "to be'den sonra sıklık zarfı: is never."),
])
K2_C = L([
 ("Daily routine: “Ece gets up at 7. She has breakfast at 7.30. She goes to school at 8.” Which sentence is correct?", "Ece has breakfast before she goes to school.", ["Ece goes to school before she gets up.", "Ece has breakfast at eight o'clock.", "Ece gets up at half past seven."], "7.30'da kahvaltı, 8'de okul."),
 ("Kaan plays football on Monday, Wednesday, Friday and Saturday. He plays chess only once a month. Which sentence is true?", "He often plays football but he rarely plays chess.", ["He never plays football.", "He always plays chess.", "He rarely plays football but he often plays chess."], "Haftada 4 kez → often; ayda bir → rarely."),
 ("Find the mistake: “My brother don't eat breakfast. He usually drinks only milk.”", "don't → doesn't olmalı", ["drinks → drink olmalı", "usually → always olmalı", "eat → eats olmalı"], "My brother (he) → doesn't."),
])
K[2] = {
 'kolay': uret(K2_K + [s3_s, sik_s, neg_s, dogru_s(S2, DS("Daily routines"))], 15, tavan=3),
 'zor': uret(K2_Z + [s3_s, sik2_s, neg_s, tag_s, dogru_s(S2, YS("Daily routines"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [tag_s, sik2_s, s3_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("We put on our gloves in winter. Gloves are for our ___.", "hands", ["eyes", "feet", "ears"], "Eldiven ele giyilir."),
   ("“Pantolon” İngilizcede nedir?", "trousers", ["skirt", "jumper", "boots"], "trousers = pantolon."),
   ("My aunt ___ to work by train.", "goes", ["go", "going", "gos"], "She → goes."),
   ("“never” ne demektir?", "asla", ["her zaman", "bazen", "genellikle"], "never = asla."),
   ("Which one do we wear on our feet?", "shoes", ["gloves", "a cap", "a scarf"], "Ayakkabı ayağa giyilir."),
   ("I ___ breakfast at seven o'clock.", "have", ["has", "having", "haves"], "I → have."),
   ("“omuz” İngilizcede nedir?", "shoulder", ["knee", "neck", "finger"], "shoulder = omuz."),
   ("This is my brother. ___ name is Emir.", "His", ["Her", "Their", "My"], "Erkek → His."),
   ("Which one is a daily routine?", "brush my teeth", ["Republic Day", "a raincoat", "the library"], "Diş fırçalamak günlük rutindir."),
   ("He ___ watch TV in the morning.", "doesn't", ["don't", "isn't", "not"], "He → doesn't."),
   ("“Kıvırcık saç” İngilizcede nedir?", "curly hair", ["straight hair", "wavy hair", "long hair"], "curly = kıvırcık."),
   ("It's cold. Wear your ___.", "coat", ["sunglasses", "shorts", "T-shirt"], "Soğukta mont giyilir."),
   ("My sisters love ___ new dresses.", "their", ["her", "his", "its"], "Birden çok kişi → their."),
 ]) + [vuc_s, sik_s, dogru_s(SU, DS("Personal life"))], 20, tavan=3),
 'zor': uret(L([
   ("Which sentence has a grammar mistake?", "She don't like coffee.", ["She doesn't like coffee.", "They don't like coffee.", "I don't like coffee."], "She → doesn't."),
   ("“How often do you go to the cinema?” — “Once a year.” Which adverb is suitable?", "rarely", ["always", "usually", "often"], "Yılda bir → rarely."),
   ("My father ___ his car every Sunday.", "washes", ["wash", "washs", "washing"], "-sh ile biten fiil + es."),
   ("Which word is singular?", "foot", ["feet", "teeth", "children"], "foot tekil, diğerleri çoğuldur."),
   ("My cousin has got blue eyes and ___ hair. It is yellow.", "blonde", ["curly", "bald", "short"], "Sarı saç → blonde."),
   ("They usually ___ lunch at school.", "have", ["has", "having", "haves"], "They → have."),
   ("Your friend walks to school, ___?", "doesn't he", ["does he", "isn't he", "don't he"], "Olumlu cümle → olumsuz soru eki; he → doesn't he."),
   ("Is this your umbrella? — No, it isn't. It's ___ umbrella. (Ayşe)", "her", ["his", "their", "its"], "Ayşe → her."),
   ("What time do you go to bed? — I ___ go to bed at ten.", "usually", ["usual", "use", "used"], "Sıklık zarfı: usually."),
   ("“Dalgalı saç” İngilizcede nedir?", "wavy hair", ["curly hair", "straight hair", "short hair"], "wavy = dalgalı."),
 ]) + [s3_s, cogul_s, iye_s, neg_s, dogru_s(SU, YS("Personal life"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Read: “Burak is twelve. He is tall and he has got short black hair. He never eats junk food and he always does sports.” Which is true?", "Burak is healthy and active.", ["Burak often eats junk food.", "Burak has got long blonde hair.", "Burak rarely does sports."], "never eats junk food + always does sports → sağlıklı ve aktif."),
   ("Choose the sentence with the correct possessive adjective.", "The children are wearing their raincoats because it is rainy.", ["The children are wearing his raincoats because it is rainy.", "The children are wearing her raincoats because it is rainy.", "The children are wearing its raincoats because it is rainy."], "The children (çoğul) → their."),
   ("Find the mistake: “She usually brush her teeth twice a day.”", "brush → brushes olmalı", ["usually → usual olmalı", "her → his olmalı", "teeth → tooths olmalı"], "She → brushes."),
   ("Selin goes swimming on Mondays and Thursdays, and she reads a book every night. Which is correct?", "She sometimes goes swimming and she always reads a book at night.", ["She never goes swimming.", "She rarely reads a book.", "She always goes swimming and never reads."], "Haftada 2 kez → sometimes; her gece → always."),
   ("You don't wear glasses, ___?", "do you", ["don't you", "are you", "does you"], "Olumsuz cümle → olumlu soru eki."),
   ("Which question asks about frequency?", "How often do you wash your hair?", ["What colour is your hair?", "Where is your scarf?", "Who is your best friend?"], "How often = ne sıklıkla."),
   ("It's sunny and hot. Which group of clothes is the best?", "a T-shirt, shorts, a cap and sunglasses", ["a coat, gloves and boots", "a raincoat and an umbrella", "a jumper and a scarf"], "Sıcak ve güneşli havada ince giyilir."),
   ("Mom: “Children, where are ___ boots?” Kids: “___ boots are under the stairs.” Boşluklara sırasıyla ne gelir?", "your / Our", ["their / My", "our / Your", "his / Her"], "Siz → your; biz → our."),
   ("Which sentence has the frequency adverb in the wrong place?", "I go always to school by bike.", ["I always go to school by bike.", "She is always happy.", "We often play chess."], "Sıklık zarfı ana fiilden önce gelir: I always go."),
   ("“My grandfather doesn't use a computer.” Which sentence has the same meaning?", "My grandfather never uses a computer.", ["My grandfather always uses a computer.", "My grandfather often uses a computer.", "My grandfather usually uses a computer."], "Hiç kullanmaz → never."),
 ]) + [tag_s, sik2_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
