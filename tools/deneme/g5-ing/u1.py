# 5. sınıf İngilizce · Unit 1: School Life
K = {}

# ---------------- K1 People, places and rules at school ----------------
V1 = [("library", "kütüphane"), ("canteen", "kantin"), ("playground", "oyun bahçesi"), ("science lab", "fen laboratuvarı"), ("gym", "spor salonu"), ("headmaster", "okul müdürü"),
      ("secretary", "sekreter"), ("coach", "antrenör"), ("conference hall", "konferans salonu"), ("gate", "okul kapısı"), ("corridor", "koridor"), ("classroom", "sınıf"),
      ("teachers' room", "öğretmenler odası"), ("sports field", "spor sahası")]
YER = [("We borrow and read books in the", "library"), ("We eat sandwiches and drink ayran in the", "canteen"), ("We do experiments in the", "science lab"),
       ("Students play basketball in the", "gym"), ("Teachers have a break in the", "teachers' room"), ("We watch school shows in the", "conference hall"),
       ("We have lessons in the", "classroom"), ("Little children play games in the", "playground")]
def yer_s(R):
    c, y = R.choice(YER)
    return q(f"{c} ___.", y, sec(R, y, [x for _, x in YER if x != y]), f"Doğru cevap: {y}. ({dict(V1).get(y, '')})")
OZNE = [("I", "am"), ("You", "are"), ("He", "is"), ("She", "is"), ("It", "is"), ("We", "are"), ("They", "are"), ("My friends", "are"), ("Our teacher", "is"), ("The students", "are"), ("Ali", "is"), ("Ayşe and I", "are")]
TAMAM = ["in the library", "at school", "happy today", "in the canteen", "late for school", "in Class 5A", "on the playground", "very friendly"]
def tobe_s(R):
    o, b = R.choice(OZNE); t = R.choice(TAMAM)
    return q(f"{o} ___ {t}.", b, sec(R, b, ["am", "is", "are", "be"]), f"“{o}” öznesiyle “{b}” kullanılır: I → am; he/she/it, tekil isim → is; you/we/they, çoğul → are.")
KURAL = [("Koridorda koşmak", "You mustn't run in the corridor."), ("Kütüphanede bağırmak", "Don't shout in the library."), ("Derse geç kalmak", "You mustn't be late for class."),
         ("Sınıfta yemek yemek", "You can't eat in the classroom."), ("Ödevi zamanında yapmak", "Do your homework on time."), ("Üniforma giymek", "Wear your uniform."),
         ("Sırada beklemek", "Wait in the line."), ("Duvarlara yazı yazmak", "Don't write on the walls.")]
def kural_s(R):
    t, e = R.choice(KURAL)
    return q(f"Okul kuralı: “{t}” Hangi cümle bu kurala uygundur?", e, sec(R, e, [y for x, y in KURAL if y != e]), f"“{e}” → {t}.")
IMP = [("___ your hand before you speak.", "Raise", ["Raises", "Raising", "To raising"], "Emir cümlesi fiilin yalın hâliyle başlar: Raise your hand."),
       ("___ run in the corridor!", "Don't", ["Doesn't", "Not", "No"], "Olumsuz emirde fiilden önce Don't gelir."),
       ("Please ___ quiet in the library.", "be", ["is", "are", "am"], "Emir cümlesinde to be fiili “be” olarak kullanılır: Be quiet!"),
       ("You ___ use your phone in the exam. It is a rule.", "mustn't", ["must", "can", "are"], "Yasak bildirmek için mustn't kullanılır."),
       ("___ the door, please. It's cold.", "Close", ["Closes", "Closing", "Closed"], "Emir cümlesi yalın fiille başlar."),
       ("___ on time for school!", "Be", ["Is", "Are", "Being"], "Emir cümlesinde to be → Be: Be on time!"),
       ("Don't ___ in the classroom.", "eat", ["eats", "eating", "to eats"], "Don't'tan sonra fiil yalın gelir.")]
def imp_s(R):
    c, d, y, a = R.choice(IMP)
    return q(c, d, y, a)
S1 = [("“Don't run!” bir olumsuz emir cümlesidir.", True, ""), ("“mustn't” yasak bildirir.", True, ""), ("“She are a student.” doğrudur.", False, "doğrusu She is a student."),
      ("“headmaster” okul müdürü demektir.", True, ""), ("“canteen” kütüphane demektir.", False, "kantin demektir; kütüphane library'dir"), ("Emir cümleleri özne almaz.", True, ""),
      ("“They is in the gym.” doğrudur.", False, "doğrusu They are in the gym."), ("“coach” antrenör demektir.", True, ""), ("“I am” yerine “I'm” kullanılabilir.", True, ""),
      ("“Don't” fiilden sonra gelir.", False, "fiilden önce gelir: Don't shout!")]
K1_K = L([
 ("Where do students play football?", "on the sports field", ["in the library", "in the canteen", "in the secretary's office"], "Futbol spor sahasında oynanır."),
 ("Which one is a person at school?", "headmaster", ["library", "canteen", "corridor"], "Headmaster okul müdürüdür; diğerleri yerdir."),
 ("“Sit down, please.” Bu cümle ne tür bir cümledir?", "Emir (rica) cümlesi", ["Soru cümlesi", "Olumsuz cümle", "Geçmiş zaman cümlesi"], "Fiille başlayan cümleler emir cümlesidir."),
 ("My name ___ Can. I am a student.", "is", ["am", "are", "be"], "My name tekil → is."),
 ("Hangisi bir okul kuralıdır?", "Don't be late!", ["I like apples.", "She is tall.", "It is sunny."], "Kurallar emir ya da mustn't ile söylenir."),
])
K1_Z = L([
 ("Choose the correct sentence.", "We are in the conference hall.", ["We is in the conference hall.", "We am in the conference hall.", "We be in the conference hall."], "We → are."),
 ("Mr. Demir trains the school football team. He is the ___.", "coach", ["secretary", "headmaster", "librarian"], "Takımı çalıştıran kişi coach'tur."),
 ("“You mustn't run in the corridor.” Bu cümle neyi anlatır?", "Koridorda koşmanın yasak olduğunu", ["Koridorda koşmak gerektiğini", "Koridorda koşmanın serbest olduğunu", "Koridorun nerede olduğunu"], "mustn't yasak bildirir."),
 ("Which word is NOT a place at school?", "coach", ["canteen", "gym", "gate"], "Coach bir kişidir."),
])
K1_C = L([
 ("Okul panosunda şu yazıyor: “Library rules: ___ eat or drink. ___ quiet.” Boşluklara sırasıyla ne gelmelidir?", "Don't / Be", ["Not / Is", "Doesn't / Are", "Don't / Being"], "Olumsuz emir Don't + fiil; olumlu emir Be quiet."),
 ("Ali: “Where is the headmaster?” Ayşe: “He ___ in his office. He ___ busy.” Boşluklara sırasıyla ne gelir?", "is / is", ["are / is", "is / are", "am / is"], "He → is."),
 ("Hangisi “Koridorda koşmayın ve sınıfa zamanında gelin.” anlamına gelir?", "Don't run in the corridor and be on time for class.", ["Run in the corridor and don't be on time.", "You must run in the corridor.", "Don't be on time and run in the class."], "Olumsuz emir + olumlu emir birlikte kullanılmıştır."),
])
K[1] = {
 'kolay': uret(K1_K + [yer_s, tobe_s, kelime_tr(V1, bol=(0, 7)), dogru_s(S1, DS("School life"))], 15, tavan=3),
 'zor': uret(K1_Z + [tobe_s, imp_s, kelime_en(V1, bol=(7, None)), yer_s, dogru_s(S1, YS("School life"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [kural_s, imp_s, tobe_s, oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Clubs, countries and celebrations ----------------
KULUP = [("chess club", "playing chess"), ("drama club", "acting"), ("science club", "doing experiments"), ("music club", "playing the guitar"), ("folk dance club", "dancing"),
         ("environment club", "planting trees"), ("art club", "painting"), ("sports club", "playing football"), ("reading club", "reading books")]
def kulup_s(R):
    k, e = R.choice(KULUP)
    return q(f"I like {e}. Which club is good for me?", k, sec(R, k, [x for x, _ in KULUP if x != k]), f"{e} → {k}.")
def kulup2_s(R):
    k, e = R.choice(KULUP)
    return q(f"What do students do in the {k}?", f"They like {e}.", sec(R, f"They like {e}.", [f"They like {y}." for x, y in KULUP if x != k]), f"{k} → {e}.")
FIIL = ["dance", "swim", "paint", "read", "play", "write", "ride", "act", "sing", "draw", "cook", "run"]
def like_s(R):
    f = R.choice(FIIL); d = ing(f)
    yan = list({f, f + 's', 'to ' + f + 's', f + 'ed', f + 'ing' if d != f + 'ing' else f + 'e'} - {d})[:3]
    if len(yan) < 3: raise Atla
    return q(f"Do you like ___ ? ({f})", d, yan, f"like + fiil-ing: {f} → {d}.")
ULKE = [("Türkiye", "Ankara"), ("France", "Paris"), ("Japan", "Tokyo"), ("the UK", "London"), ("Azerbaijan", "Baku"), ("Germany", "Berlin"), ("Italy", "Rome"), ("Spain", "Madrid"), ("Russia", "Moscow"), ("Egypt", "Cairo")]
def ulke_s(R):
    u, b = R.choice(ULKE)
    if R.random() < 0.5:
        return q(f"___ is the capital of {u}.", b, sec(R, b, [y for _, y in ULKE if y != b]), f"{u} → {b}.")
    return q(f"{b} is the capital of ___.", u, sec(R, u, [x for x, _ in ULKE if x != u]), f"{b} → {u}.")
WH = [("___ is your English teacher? — Mr. Aydın.", "Who", "Kişi soruluyor."), ("___ is your favourite club? — The chess club.", "What", "Şey/nesne soruluyor."),
      ("___ is the gym? — It's next to the canteen.", "Where", "Yer soruluyor."), ("___ is Republic Day? — It's on 29 October.", "When", "Zaman soruluyor."),
      ("___ is your best friend? — Zeynep.", "Who", "Kişi soruluyor."), ("___ is the Eiffel Tower? — It's in Paris.", "Where", "Yer soruluyor."),
      ("___ is your name? — My name is Efe.", "What", "İsim (şey) soruluyor."), ("___ is the school trip? — Next Friday.", "When", "Zaman soruluyor."),
      ("___ are you from? — I'm from Türkiye.", "Where", "Yer (memleket) soruluyor.")]
def wh_s(R):
    c, d, a = R.choice(WH)
    return q(c, d, [x for x in ["Who", "What", "Where", "When"] if x != d], a + f" → {d}")
AAN = [("___ apple", "an"), ("___ club", "a"), ("___ English book", "an"), ("___ teacher", "a"), ("___ orange", "an"), ("___ umbrella", "an"), ("___ student", "a"), ("___ elephant", "an"), ("___ book", "a"), ("___ art club", "an"), ("___ ice cream", "an"), ("___ guitar", "a")]
def aan_s(R):
    c, d = R.choice(AAN)
    return q(f"Choose the correct article: {c}", d, ["a" if d == "an" else "an", "the a", "some a"], f"{c.replace('___', d)}: ünlü sesle başlayan sözcükten önce an, ünsüzden önce a gelir.")
GUN = [("29 October", "Republic Day"), ("23 April", "National Sovereignty and Children's Day"), ("19 May", "Commemoration of Atatürk, Youth and Sports Day"), ("30 August", "Victory Day"), ("15 July", "Democracy and National Unity Day")]
def gun_s(R):
    t, g = R.choice(GUN)
    return q(f"What do we celebrate on {t}?", g, sec(R, g, [y for _, y in GUN if y != g]), f"{t} → {g}.")
S2 = [("“an” ünlü sesle başlayan sözcüklerden önce gelir.", True, ""), ("Yer sormak için “Who” kullanılır.", False, "yer için Where kullanılır"),
      ("“Do you like dancing?” doğru bir sorudur.", True, ""), ("“I like play chess.” doğrudur.", False, "doğrusu I like playing chess."), ("Paris is in France.", True, ""),
      ("29 October is Republic Day.", True, ""), ("“He” kadınlar için kullanılır.", False, "kadınlar için she kullanılır"), ("“When” zaman sorar.", True, ""),
      ("“a apple” doğrudur.", False, "doğrusu an apple"), ("Tokyo is in Japan.", True, "")]
K2_K = L([
 ("___ is your name? — My name is Elif.", "What", ["Who", "Where", "When"], "İsim sorarken What kullanılır."),
 ("Which one is a club?", "drama club", ["Republic Day", "Ankara", "headmaster"], "Drama club bir kulüptür."),
 ("“She” hangi kişi için kullanılır?", "Kadın / kız", ["Erkek / oğlan", "Nesne", "Birden çok kişi"], "She dişil tekil zamirdir."),
 ("Do you like acting? — Yes, I ___.", "do", ["am", "like", "does"], "Do you…? sorusuna Yes, I do. ile cevap verilir."),
])
K2_Z = L([
 ("Mert likes painting. ___ is in the art club.", "He", ["She", "It", "They"], "Mert erkek → He."),
 ("Selin and Deniz like dancing. ___ are in the folk dance club.", "They", ["She", "He", "It"], "Birden çok kişi → They."),
 ("Which sentence is correct?", "She likes playing chess.", ["She like playing chess.", "She likes play chess.", "She liking chess."], "she → likes; like + -ing."),
 ("___ Eiffel Tower is in Paris. It is very famous.", "The", ["A", "An", "Two"], "Tek ve bilinen bir şeyden önce the gelir: the Eiffel Tower."),
])
K2_C = L([
 ("Emre: “I like doing experiments and I'm good at Science.” Teacher: “You can join the ___.” Hangi seçenek boşluğa uygundur?", "science club", ["drama club", "chess club", "folk dance club"], "Deney yapmayı seven biri fen kulübüne katılır."),
 ("Hangi soru-cevap eşleşmesi doğrudur?", "Where is London? — It's in the UK.", ["Who is London? — It's in the UK.", "When is London? — The UK.", "What is London? — In the UK."], "Yer sorusu Where ile sorulur."),
 ("Hangi cümlede artikel doğru kullanılmıştır?", "She has got an orange and a banana.", ["She has got a orange and an banana.", "She has got an orange and an banana.", "She has got a orange and a banana."], "orange ünlüyle başlar → an; banana ünsüzle → a."),
])
K[2] = {
 'kolay': uret(K2_K + [kulup_s, ulke_s, aan_s, dogru_s(S2, DS("Clubs and countries"))], 15, tavan=3),
 'zor': uret(K2_Z + [wh_s, like_s, gun_s, kulup2_s, dogru_s(S2, YS("Clubs and countries"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [wh_s, like_s, aan_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Where can you eat a sandwich at school?", "in the canteen", ["in the library", "in the science lab", "in the gym"], "Kantinde yemek yenir."),
   ("I ___ a student.", "am", ["is", "are", "be"], "I → am."),
   ("“Be quiet!” ne demektir?", "Sessiz ol!", ["Hızlı ol!", "Geç kal!", "Ayağa kalk!"], "quiet = sessiz."),
   ("Which one is a country?", "Japan", ["Tokyo", "Paris", "Baku"], "Japan bir ülkedir; diğerleri başkenttir."),
   ("“Kütüphane” İngilizcede nedir?", "library", ["canteen", "corridor", "gate"], "library = kütüphane."),
   ("He ___ my classmate.", "is", ["am", "are", "be"], "He → is."),
   ("“I like singing.” Bu kişi hangi kulübe gitmeli?", "music club", ["chess club", "science club", "art club"], "Şarkı söylemek → müzik kulübü."),
   ("Which one is a rule?", "Don't run!", ["I'm Ali.", "It's Monday.", "She's happy."], "Kurallar emir cümlesiyle söylenir."),
   ("___ is your teacher? — Mrs. Kaya.", "Who", ["Where", "What", "When"], "Kişi → Who."),
   ("“secretary” ne demektir?", "sekreter", ["öğretmen", "müdür", "öğrenci"], "secretary = sekreter."),
   ("They ___ in the playground.", "are", ["is", "am", "be"], "They → are."),
   ("Ankara is the capital of ___.", "Türkiye", ["France", "Japan", "Italy"], "Ankara Türkiye'nin başkentidir."),
   ("Choose the correct one: ___ umbrella", "an", ["a", "some a", "the a"], "umbrella ünlüyle başlar → an."),
 ]) + [tobe_s, yer_s, dogru_s(SU, DS("School life"))], 20, tavan=3),
 'zor': uret(L([
   ("Which sentence is NOT correct?", "My friends is in the gym.", ["My friends are in the gym.", "My friend is in the gym.", "We are in the gym."], "My friends çoğul → are."),
   ("Where is the coach? — He ___ on the sports field.", "is", ["are", "am", "be"], "He → is."),
   ("“Don't ___ on the desks!”", "sit", ["sits", "sitting", "to sit"], "Don't + yalın fiil."),
   ("What does Kerem like? — He likes ___ chess.", "playing", ["play", "plays", "played"], "like + fiil-ing."),
   ("Which question asks about a place?", "Where is the canteen?", ["Who is your friend?", "What is your name?", "When is the party?"], "Yer → Where."),
   ("Which one is a national day in Türkiye?", "23 April", ["1 January", "14 February", "31 October"], "23 Nisan Ulusal Egemenlik ve Çocuk Bayramı'dır."),
   ("You ___ be late for school. It's a rule.", "mustn't", ["must not to", "don't", "aren't"], "Yasak: mustn't + yalın fiil."),
   ("Zeynep is ___ English teacher. She is very kind.", "an", ["a", "the a", "some a"], "English ünlüyle başlar → an."),
   ("Choose the correct pair: Rome – ___", "Italy", ["Spain", "Germany", "France"], "Rome İtalya'nın başkentidir."),
   ("“corridor” ne demektir?", "koridor", ["kantin", "bahçe", "salon"], "corridor = koridor."),
 ]) + [like_s, wh_s, kural_s, kulup_s, dogru_s(SU, YS("School life"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("A new student asks: “___ is the library?” You answer: “It ___ next to the science lab.” Boşluklara sırasıyla ne gelir?", "Where / is", ["Who / is", "Where / are", "What / am"], "Yer sorusu Where; tekil yer → is."),
   ("Find the mistake: “Ali and Mert is in the chess club. They like playing chess.”", "is → are olmalı", ["playing → play olmalı", "They → He olmalı", "like → likes olmalı"], "Ali and Mert çoğul özne → are."),
   ("Hangi cümle “Kantinde bağırmayın ve sıraya girin.” anlamındadır?", "Don't shout in the canteen and line up.", ["Shout in the canteen and don't line up.", "You must shout in the canteen.", "Don't line up in the canteen."], "Olumsuz emir + olumlu emir."),
   ("Merve likes acting and she wants to be on stage. Her brother likes planting trees. Which clubs are good for them?", "Merve: drama club – Her brother: environment club", ["Merve: chess club – Her brother: art club", "Merve: science club – Her brother: music club", "Merve: environment club – Her brother: drama club"], "acting → drama; planting trees → environment."),
   ("Which dialogue is correct?", "— Do you like reading? — Yes, I do.", ["— Do you like read? — Yes, I am.", "— Are you like reading? — Yes, I do.", "— Do you likes reading? — No, I doesn't."], "Do you like + -ing? → Yes, I do. / No, I don't."),
   ("“19 May” hangi bayramdır?", "Commemoration of Atatürk, Youth and Sports Day", ["Republic Day", "Victory Day", "National Sovereignty and Children's Day"], "19 Mayıs Atatürk'ü Anma, Gençlik ve Spor Bayramı'dır."),
   ("Which sentence uses the article correctly?", "There is an art club and a music club at our school.", ["There is a art club and an music club at our school.", "There is an art club and an music club at our school.", "There is a art club and a music club at our school."], "art → an; music → a."),
   ("Okul kurallarından hangisi yanlış yazılmıştır?", "Don't to eat in the library.", ["Don't eat in the library.", "Be on time.", "Raise your hand."], "Don't'tan sonra to gelmez."),
   ("Teacher: “___ your books, please. Today we are reading a story.” Boşluğa hangisi gelir?", "Open", ["Opens", "Opening", "Opened"], "Emir cümlesi yalın fiille başlar."),
   ("— ___ is the school party? — It's on Friday afternoon.", "When", ["Where", "Who", "What"], "Zaman → When."),
 ]) + [aan_s, gun_s, ulke_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
