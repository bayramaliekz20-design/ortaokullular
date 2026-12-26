# 5. sınıf İngilizce · Unit 4: Family Life
K = {}

# ---------------- K1 Family routines and Present Progressive ----------------
OZ = [("I", "am"), ("You", "are"), ("He", "is"), ("She", "is"), ("We", "are"), ("They", "are"), ("My father", "is"), ("My grandparents", "are"), ("My aunt", "is"), ("Ali and Elif", "are")]
EYL = [("cook", "dinner"), ("tidy", "the room"), ("water", "the plants"), ("read", "a story"), ("make", "a cake"), ("swim", "in the pool"), ("play", "with the cat"), ("wash", "the car"),
       ("do", "the shopping"), ("write", "an e-mail"), ("run", "in the garden"), ("watch", "a film"), ("sit", "on the sofa"), ("ride", "a bike")]
def pp_s(R):
    o, b = R.choice(OZ); v, r = R.choice(EYL); d = f"{b} {ing(v)}"
    yan = {f"{b} {v}", f"{'is' if b != 'is' else 'are'} {ing(v)}", f"{s3(v)}", f"{b} {v}s" if not v.endswith(('s', 'sh', 'ch')) else f"{b} {v}es", f"{'am' if b != 'am' else 'is'} {ing(v)}"}
    yan.discard(d)
    return q(f"Look! {o} ___ {r} now. ({v})", d, R.sample(sorted(yan), 3), f"Şimdiki zaman: {o} + {b} + {ing(v)}.")
INGF = ["swim", "run", "make", "write", "sit", "ride", "dance", "get", "cut", "shop", "drive", "come", "play", "study", "jog", "take"]
def ing_s(R):
    v = R.choice(INGF); d = ing(v)
    e = v.endswith('e'); kok = v[:-1] if e else v
    yan = {v + "ing", kok + kok[-1] + "ing", v + "s", v + ("d" if e else "ed"), kok + "ing"}
    yan.discard(d)
    return q(f"“{v}” fiilinin -ing hâli hangisidir?", d, R.sample(sorted(yan), 3), f"{v} → {d}." + (" Tek heceli, ünlü+ünsüzle biten fiilde son harf ikilenir." if d.endswith(v[-1] * 2 + "ing") else " Sessiz e düşer." if v.endswith('e') else ""))
IZ = [("This bike belongs to me. It's ___.", "mine"), ("That task is for my sister. It's ___.", "hers"), ("These books belong to us. They're ___.", "ours"), ("Is this pencil ___, Can?", "yours"),
      ("The red car is my father's. It's ___.", "his"), ("This garden belongs to our neighbours. It's ___.", "theirs"), ("The blue towel is my mother's. It's ___.", "hers"), ("That ball isn't yours. It's ___. (me)", "mine")]
def iz_s(R):
    c, d = R.choice(IZ)
    return q(c, d, sec(R, d, ["mine", "yours", "his", "hers", "ours", "theirs", "my", "her", "their"]), f"İyelik zamiri ismin yerine geçer: {d}.")
GOREV = [("tidy the room", "odayı toplamak"), ("take care of the pet", "evcil hayvana bakmak"), ("do the shopping", "alışveriş yapmak"), ("water the plants", "çiçekleri sulamak"),
         ("set the table", "sofrayı kurmak"), ("do the washing-up", "bulaşık yıkamak"), ("take out the rubbish", "çöpü çıkarmak"), ("make the bed", "yatağı toplamak"), ("feed the cat", "kediyi beslemek"), ("hang out the washing", "çamaşırları asmak")]
S1 = [("Şimdiki zaman am/is/are + fiil-ing ile yapılır.", True, ""), ("“swim” fiilinin -ing hâli “swiming”dir.", False, "doğrusu swimming"), ("“now” şimdiki zamanın işaretidir.", True, ""),
      ("“She are cooking.” doğrudur.", False, "doğrusu She is cooking."), ("“mine” bir iyelik zamiridir.", True, ""), ("“make” fiilinin -ing hâli “making”dir.", True, ""),
      ("İyelik zamirinden sonra isim gelir: mine book.", False, "iyelik zamiri ismin yerine geçer: The book is mine."), ("“at the moment” şu anda demektir.", True, ""),
      ("“water the plants” çiçekleri sulamak demektir.", True, ""), ("“They isn't sleeping.” doğrudur.", False, "doğrusu They aren't sleeping.")]
K1_K = L([
 ("What is Mum doing? — She ___ cooking in the kitchen.", "is", ["are", "am", "be"], "She → is + -ing."),
 ("Which one is a house chore?", "tidy the room", ["go to school", "play football", "watch TV"], "Odayı toplamak bir ev işidir."),
 ("“Şu anda” anlamına gelen ifade hangisidir?", "at the moment", ["every day", "on Sundays", "usually"], "at the moment = şu anda."),
 ("Are you sleeping? — No, I ___.", "'m not", ["isn't", "aren't", "don't"], "I → I'm not."),
])
K1_Z = L([
 ("Which sentence is in the Present Progressive?", "My brother is doing his homework.", ["My brother does his homework.", "My brother did his homework.", "My brother do his homework."], "is doing = şimdiki zaman."),
 ("Is your father washing the car? — Yes, he ___.", "is", ["does", "are", "washing"], "Is …? → Yes, he is."),
 ("“That bag is ___.” (Selin'in)", "hers", ["her", "she", "his"], "Selin'in → hers."),
])
K1_C = L([
 ("Mum is on the phone: “Where are the children? What are they doing?” Dad: “Efe ___ the plants and Duru ___ the cat.” Boşluklara sırasıyla ne gelir?", "is watering / is feeding", ["are watering / are feeding", "waters / feeds", "is water / is feed"], "Tekil özne → is + -ing."),
 ("Find the mistake: “Look! The children is running in the garden.”", "is → are olmalı", ["running → runing olmalı", "Look → Looks olmalı", "garden → gardens olmalı"], "The children çoğul → are."),
 ("Which sentence uses a possessive pronoun correctly?", "This room is ours, and that room is theirs.", ["This is ours room, and that is theirs room.", "This room is our, and that room is their.", "This room is us, and that room is them."], "İyelik zamiri ismin yerine geçer."),
])
K[1] = {
 'kolay': uret(K1_K + [pp_s, ing_s, kavram_s(GOREV, ["“{k}” ifadesinin Türkçe anlamı hangisidir?"], bol=(0, 5)), dogru_s(S1, DS("Present Progressive"))], 15, tavan=3),
 'zor': uret(K1_Z + [pp_s, iz_s, tanim_s(GOREV, ["“{t}” İngilizcede nasıl söylenir?"], bol=(5, None)), ing_s, dogru_s(S1, YS("Present Progressive"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [iz_s, pp_s, oncul_s(S1), oncul_s(S1, 4)], 15, tavan=4),
}

# ---------------- K2 Hobbies and Present Simple vs Progressive ----------------
HOBI = [("camping", "kamp yapmak"), ("cycling", "bisiklet sürmek"), ("fishing", "balık tutmak"), ("playing board games", "masa oyunu oynamak"), ("having a picnic", "piknik yapmak"),
        ("painting", "resim yapmak"), ("hiking", "doğa yürüyüşü yapmak"), ("gardening", "bahçe işleri yapmak"), ("knitting", "örgü örmek"), ("collecting stamps", "pul biriktirmek")]
ZI = [("every Saturday", "SP"), ("now", "PP"), ("usually", "SP"), ("at the moment", "PP"), ("on Sundays", "SP"), ("Look!", "PP"), ("every summer", "SP"), ("right now", "PP"), ("always", "SP"), ("Listen!", "PP"), ("this weekend", "PP"), ("never", "SP")]
SPV = [("We", "play", "chess"), ("My grandfather", "go", "fishing"), ("They", "have", "a picnic"), ("My sister", "paint", "pictures"), ("I", "ride", "my bike"), ("Ali", "watch", "cartoons"), ("Mum", "make", "pancakes")]
def zaman_s(R):
    o, v, r = R.choice(SPV); z, t = R.choice(ZI)
    tek = o not in ("We", "They", "I")
    b = "am" if o == "I" else ("is" if tek else "are")
    if t == "SP":
        d = s3(v) if tek else v
        yan = [f"{b} {ing(v)}", v if tek else s3(v), f"{b} {v}"]
    else:
        d = f"{b} {ing(v)}"
        yan = [s3(v) if tek else v, f"{'are' if b != 'are' else 'is'} {ing(v)}", f"{b} {v}"]
    cumle = f"{z} {o.lower() if o in ('We', 'They') else o} ___ {r}." if z in ("Look!", "Listen!") else (f"{o} {z} ___ {r}." if z in ("usually", "always", "never") else f"{o} ___ {r} {z}.")
    if z in ("Look!", "Listen!"): cumle = f"{z} {o} ___ {r}."
    return q(cumle, d, yan, f"“{z}” → {'geniş zaman (Simple Present): alışkanlık' if t == 'SP' else 'şimdiki zaman (Present Progressive): şu an'}. Doğru: {d}.")
def zi_s(R):
    z, t = R.choice(ZI)
    d = "Simple Present (geniş zaman)" if t == "SP" else "Present Progressive (şimdiki zaman)"
    return q(f"“{z}” ifadesi daha çok hangi zamanla kullanılır?", d, ["Present Progressive (şimdiki zaman)" if t == "SP" else "Simple Present (geniş zaman)", "be going to (gelecek plan)", "Past Simple (geçmiş zaman)"], f"{z} → {d}.")
TAG = [("He is fishing, ___?", "isn't he"), ("They aren't sleeping, ___?", "are they"), ("She is brushing her teeth, ___?", "isn't she"), ("You are painting, ___?", "aren't you"),
       ("Your parents are camping, ___?", "aren't they"), ("The baby isn't crying, ___?", "is it"), ("Kerem is cycling, ___?", "isn't he"), ("We aren't late, ___?", "are we")]
def tag_s(R):
    c, d = R.choice(TAG)
    a, b = d.split()
    yan = {a.replace("n't", "") + " " + b if "n't" in a else a + "n't " + b, ("doesn't " if b in ("he", "she", "it") else "don't ") + b, a + " " + ("she" if b == "he" else "he" if b == "she" else "they" if b != "they" else "we")}
    yan.discard(d)
    return q(c, d, sorted(yan)[:3], "Olumlu cümle → olumsuz soru eki, olumsuz cümle → olumlu soru eki; to be ile kurulan cümlede etiket de to be ile yapılır.")
S2 = [("“every Saturday” geniş zamanın zaman ifadesidir.", True, ""), ("“now” geniş zamanın işaretidir.", False, "şimdiki zamanın işaretidir"), ("“camping” kamp yapmak demektir.", True, ""),
      ("Alışkanlıklar şimdiki zamanla anlatılır.", False, "geniş zamanla anlatılır"), ("“have a picnic” piknik yapmak demektir.", True, ""), ("“Look!” şu an olan bir eylemi gösterir.", True, ""),
      ("“He is fishing, is he?” doğrudur.", False, "doğrusu isn't he"), ("“fishing” balık tutmak demektir.", True, ""), ("“this weekend” planlanmış yakın bir etkinlik için şimdiki zamanla kullanılabilir.", True, ""),
      ("“We usually are staying at home.” doğrudur.", False, "doğrusu We usually stay at home.")]
K2_K = L([
 ("My grandfather likes ___. He goes to the lake every Sunday. (balık tutmak)", "fishing", ["camping", "painting", "cycling"], "fishing = balık tutmak."),
 ("Which one is a hobby?", "cycling", ["kitchen", "Monday", "teacher"], "cycling bir hobidir."),
 ("We usually ___ a picnic on Sundays.", "have", ["are having", "has", "having"], "usually → geniş zaman; We → have."),
])
K2_Z = L([
 ("Shh! The baby ___. Don't make noise.", "is sleeping", ["sleeps", "sleep", "are sleeping"], "Shh! → şu an → is sleeping."),
 ("My father ___ every weekend, but today he ___ at home.", "goes cycling / is staying", ["is going cycling / stays", "go cycling / stay", "goes cycling / stays"], "every weekend → geniş; today (şu an) → şimdiki."),
 ("Which sentence is correct?", "They are camping in the forest this weekend.", ["They camp in the forest now.", "They are camp in the forest this weekend.", "They camping in the forest this weekend."], "this weekend (plan) → are camping."),
])
K2_C = L([
 ("Text message: “Hi Mum! I ___ (have) a great time. We ___ (play) board games right now. We usually ___ (play) outside, but it's rainy today.” Boşluklara sırasıyla ne gelir?", "am having / are playing / play", ["have / play / are playing", "am having / play / are playing", "has / are playing / plays"], "Şu an → am having, are playing; usually → play."),
 ("Find the mistake: “My sister is going to the art club every Tuesday.”", "is going → goes olmalı", ["every → this olmalı", "art → arts olmalı", "to → at olmalı"], "every Tuesday alışkanlıktır → geniş zaman."),
 ("Which pair matches the time expressions correctly?", "now → is reading / every evening → reads", ["now → reads / every evening → is reading", "now → read / every evening → reading", "now → reading / every evening → is read"], "now şimdiki, every evening geniş zaman."),
])
K[2] = {
 'kolay': uret(K2_K + [zi_s, kelime_tr(HOBI, bol=(0, 5)), zaman_s, dogru_s(S2, DS("Hobbies and tenses"))], 15, tavan=3),
 'zor': uret(K2_Z + [zaman_s, tag_s, kelime_en(HOBI, bol=(5, None)), zi_s, dogru_s(S2, YS("Simple Present ve Present Progressive"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [zaman_s, tag_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Look! The cat ___ with a ball.", "is playing", ["play", "are playing", "plays"], "Look! → şu an; The cat → is playing."),
   ("“run” fiilinin -ing hâli hangisidir?", "running", ["runing", "runs", "runned"], "run → running."),
   ("“Bulaşık yıkamak” hangisidir?", "do the washing-up", ["do the shopping", "make the bed", "set the table"], "do the washing-up = bulaşık yıkamak."),
   ("This is my pen. It's ___.", "mine", ["my", "me", "I"], "my pen → mine."),
   ("We play chess every Saturday. Bu cümle hangi zamandadır?", "Simple Present (geniş zaman)", ["Present Progressive (şimdiki zaman)", "be going to", "Past Simple"], "every Saturday → geniş zaman."),
   ("“Piknik yapmak”: have a ___", "picnic", ["party", "pizza", "photo"], "have a picnic = piknik yapmak."),
   ("They ___ watching TV now.", "are", ["is", "am", "be"], "They → are."),
   ("Which one is a hobby?", "painting", ["sofa", "Tuesday", "kitchen"], "painting = resim yapmak."),
   ("What are you doing? — I ___ my room.", "am tidying", ["tidy", "tidies", "is tidying"], "I → am + -ing."),
   ("My grandma ___ every day. (knit)", "knits", ["knit", "knitting", "is knit"], "every day → geniş zaman; she → knits."),
   ("“Kediyi beslemek” hangisidir?", "feed the cat", ["make the bed", "walk the cat", "wash the cat"], "feed = beslemek."),
   ("Is she painting? — Yes, she ___.", "is", ["does", "paints", "are"], "Is …? → Yes, she is."),
   ("“right now” ne demektir?", "tam şu anda", ["her gün", "bazen", "geçen hafta"], "right now = tam şu anda."),
 ]) + [pp_s, ing_s, dogru_s(SU, DS("Family life"))], 20, tavan=3),
 'zor': uret(L([
   ("My mother ___ breakfast every morning, but now she ___ coffee.", "makes / is drinking", ["is making / drinks", "make / drink", "makes / drinks"], "every morning → geniş; now → şimdiki."),
   ("Which question is correct?", "Are your parents watching TV?", ["Is your parents watching TV?", "Do your parents watching TV?", "Are your parents watch TV?"], "Çoğul özne → Are … -ing?"),
   ("The children are swimming, ___?", "aren't they", ["are they", "don't they", "isn't it"], "Olumlu → olumsuz etiket."),
   ("These toys belong to my little brothers. They are ___.", "theirs", ["their", "them", "his"], "Birden çok kişi → theirs."),
   ("Which time expression goes with “I am reading a book”?", "at the moment", ["every night", "on Sundays", "usually"], "Şimdiki zaman → at the moment."),
   ("“sit” fiilinin -ing hâli hangisidir?", "sitting", ["siting", "sits", "sitted"], "sit → sitting."),
   ("My uncle loves ___. He has got a tent. (kamp)", "camping", ["fishing", "knitting", "painting"], "Çadır → kamp."),
   ("Dad isn't cooking. He ___ the car.", "is washing", ["washes", "wash", "are washing"], "Şimdiki zaman: is washing."),
   ("Which sentence uses “now” correctly?", "She is sleeping now.", ["She sleeps now every day.", "She sleep now.", "She is sleep now."], "now → is sleeping."),
   ("“Çöpü çıkarmak” hangisidir?", "take out the rubbish", ["take care of the pet", "tidy the room", "do the shopping"], "take out the rubbish = çöpü çıkarmak."),
 ]) + [zaman_s, iz_s, tag_s, dogru_s(SU, YS("Family life"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Read: “It's Sunday. Grandpa is fishing at the lake. Grandma usually knits on Sundays, but today she is making a cake.” Which is true?", "Grandma doesn't usually make cakes on Sundays.", ["Grandpa is knitting now.", "Grandma is knitting today.", "Grandpa usually makes cakes."], "usually knits → genelde örer; bugün kek yapıyor."),
   ("Find the mistake: “My brother is liking football very much.”", "is liking → likes olmalı", ["very much → very olmalı", "football → footballs olmalı", "My → Mine olmalı"], "like (sevmek) duygu fiilidir, genellikle şimdiki zamanla kullanılmaz."),
   ("— Whose bike is this? — It's ___. My dad bought it for me.", "mine", ["my", "me", "your"], "Benim → mine."),
   ("Which dialogue is correct?", "— What are you doing? — I'm watering the flowers.", ["— What do you doing? — I water the flowers.", "— What are you do? — I'm water the flowers.", "— What is you doing? — I watering the flowers."], "What are you doing? → I'm + -ing."),
   ("“They are not playing board games now.” Which sentence has the same meaning?", "They aren't playing board games at the moment.", ["They don't play board games every day.", "They never play board games.", "They are playing board games right now."], "now = at the moment; olumsuz."),
   ("Mother: “Ece, ___ (you / do) your homework?” Ece: “No, I ___ (draw) a picture.” Boşluklara sırasıyla ne gelir?", "are you doing / am drawing", ["do you do / draw", "are you do / drawing", "do you doing / am draw"], "Şimdiki zaman soru ve cevap."),
   ("Which sentence describes a routine, not a present action?", "My parents go hiking every summer.", ["My parents are hiking now.", "Look! My parents are hiking.", "My parents are hiking at the moment."], "every summer → rutin."),
   ("Your sister isn't helping you, ___?", "is she", ["isn't she", "does she", "doesn't she"], "Olumsuz → olumlu etiket."),
   ("Which -ing form is spelled correctly?", "dancing", ["danceing", "dancking", "dancinng"], "dance → dancing (e düşer)."),
   ("Which is the best answer? “What does your father do at the weekend?”", "He usually goes fishing.", ["He is going fishing now.", "He go fishing.", "He fishing."], "Rutin sorusu → geniş zaman."),
 ]) + [zaman_s, ing_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
