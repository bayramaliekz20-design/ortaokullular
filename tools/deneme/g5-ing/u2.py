# 5. sınıf İngilizce · Unit 2: Classroom Life
K = {}

# ---------------- K1 Classroom objects, rules and subjects ----------------
V1 = [("dictionary", "sözlük"), ("rubber", "silgi"), ("ruler", "cetvel"), ("smartboard", "akıllı tahta"), ("pencil case", "kalem kutusu"), ("rubbish bin", "çöp kutusu"),
      ("bookshelf", "kitaplık"), ("calculator", "hesap makinesi"), ("map", "harita"), ("scissors", "makas"), ("glue", "yapıştırıcı"), ("desk", "sıra")]
ESYA = [("We find the meaning of words in a", "dictionary"), ("We draw straight lines with a", "ruler"), ("We put rubbish in the", "rubbish bin"), ("We cut paper with", "scissors"),
        ("We keep our pencils in a", "pencil case"), ("We correct mistakes with a", "rubber"), ("We put books on the", "bookshelf")]
def esya_s(R):
    c, y = R.choice(ESYA)
    return q(f"{c} ___.", y, sec(R, y, [x for _, x in ESYA if x != y]), f"{y} = {dict(V1)[y]}.")
DERS = [("Maths", "We solve problems and count numbers."), ("Science", "We do experiments."), ("P.E.", "We play basketball and run."), ("Music", "We sing songs and play instruments."),
        ("Art", "We draw and paint pictures."), ("Social Studies", "We learn about history and maps."), ("IT", "We use computers and code."), ("English", "We learn new English words.")]
def ders_s(R):
    d, e = R.choice(DERS)
    if R.random() < 0.5:
        return q(f"“{e}” Which lesson is it?", d, sec(R, d, [x for x, _ in DERS if x != d]), f"{e} → {d}.")
    return q(f"What do you do in {d} lessons?", e, sec(R, e, [y for _, y in DERS if y != e]), f"{d} → {e}")
TIS = [("There ___ a smartboard on the wall.", "is"), ("There ___ twenty desks in the classroom.", "are"), ("There ___ a dictionary on the bookshelf.", "is"),
       ("There ___ two rubbish bins in the corridor.", "are"), ("There ___ many books in the library.", "are"), ("There ___ a new student in our class.", "is"),
       ("There ___ three windows in our classroom.", "are"), ("There ___ a pencil case on my desk.", "is"), ("There ___ some scissors in the box.", "are"), ("There ___ a map on the wall.", "is")]
def tis_s(R):
    c, d = R.choice(TIS)
    return q(c, d, ["are" if d == "is" else "is", "am", "be"], f"{'Tekil' if d == 'is' else 'Çoğul'} isim → There {d}.")
NZ = [("I", "me"), ("you", "you"), ("he", "him"), ("she", "her"), ("it", "it"), ("we", "us"), ("they", "them")]
NZC = ["Can you help ___?", "Please give the ruler to ___.", "The teacher is looking at ___.", "Can I sit next to ___?", "Listen to ___, please.", "Our friends like ___."]
def nz_s(R):
    o, n = R.choice(NZ); c = R.choice(NZC)
    return q(f"{c} ({o})", n, sec(R, n, [x for _, x in NZ if x != n] + [o] if o != n else [x for _, x in NZ if x != n]), f"{o} öznesinin nesne hâli: {n}.")
DIL = [("Raise your hand.", "Parmak kaldır."), ("Open your books.", "Kitaplarınızı açın."), ("Tidy up your desk.", "Sıranı topla."), ("Can I borrow your rubber?", "Silgini ödünç alabilir miyim?"),
       ("Work in pairs.", "İkili çalışın."), ("Listen carefully.", "Dikkatlice dinle."), ("Can you repeat, please?", "Tekrar eder misiniz, lütfen?"), ("Close the door, please.", "Kapıyı kapatır mısın, lütfen?")]
S1 = [("Çoğul isimlerle “There are” kullanılır.", True, ""), ("“he” zamirinin nesne hâli “her”dir.", False, "him'dir"), ("“rubber” silgi demektir.", True, ""),
      ("“P.E.” beden eğitimi dersidir.", True, ""), ("“There is twenty desks.” doğrudur.", False, "doğrusu There are twenty desks."), ("“ruler” cetvel demektir.", True, ""),
      ("“they” zamirinin nesne hâli “them”dir.", True, ""), ("“smartboard” kitaplık demektir.", False, "akıllı tahta demektir"), ("“Raise your hand” parmak kaldır demektir.", True, ""),
      ("“we” zamirinin nesne hâli “our”dur.", False, "us'tır")]
K1_K = L([
 ("Which one is a classroom object?", "notebook", ["Maths", "Monday", "canteen"], "Notebook (defter) sınıf eşyasıdır."),
 ("Which one is a lesson?", "Science", ["ruler", "desk", "gate"], "Science bir derstir."),
 ("“Defter” İngilizcede nedir?", "notebook", ["ruler", "rubber", "glue"], "notebook = defter."),
 ("Is there a map in your classroom? — Yes, there ___.", "is", ["are", "am", "does"], "Kısa cevap: Yes, there is."),
])
K1_Z = L([
 ("Which sentence is grammatically correct?", "There are two smartboards in the school.", ["There is two smartboards in the school.", "There are a smartboard in the school.", "There am two smartboards."], "Çoğul → There are."),
 ("Ayşe is my friend. I like ___ very much.", "her", ["she", "him", "they"], "she → her (nesne)."),
 ("Ali and Can are in my class. I play football with ___.", "them", ["they", "us", "him"], "they → them."),
 ("In ___ lessons, we use computers.", "IT", ["Music", "Art", "P.E."], "IT = Bilişim Teknolojileri."),
])
K1_C = L([
 ("A student says: “Teacher, can I borrow ___ dictionary? I want to find the meaning of a word.” Teacher: “Of course, here you are. Give it back to ___ after the lesson.” Boşluklara sırasıyla ne gelir?", "your / me", ["you / I", "your / I", "you / my"], "İyelik: your; nesne: me."),
 ("Find the mistake: “There is three windows and a door in my classroom.”", "is → are olmalı", ["three → a olmalı", "door → doors olmalı", "my → me olmalı"], "Çoğul isimle başlayan liste → There are."),
 ("Which classroom rule matches the picture of a student cleaning the desk?", "Tidy up your desk.", ["Raise your hand.", "Work in pairs.", "Open your books."], "Tidy up = toplamak, düzenlemek."),
])
K[1] = {
 'kolay': uret(K1_K + [esya_s, ders_s, kelime_tr(V1, bol=(0, 6)), dogru_s(S1, DS("Classroom life"))], 15, tavan=3),
 'zor': uret(K1_Z + [tis_s, nz_s, kelime_en(V1, bol=(6, None)), kavram_s(DIL, ["“{k}” cümlesinin Türkçe anlamı hangisidir?"]), dogru_s(S1, YS("Classroom life"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [nz_s, tis_s, tanim_s(DIL, ["“{t}” demek için hangi cümle kullanılır?"]), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Timetables, days and time ----------------
GUNLER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
GTR = dict(zip(GUNLER, ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]))
def gun_s(R):
    i = R.randrange(7); y = R.choice(["after", "before"]); j = (i + 1) % 7 if y == "after" else (i - 1) % 7
    return q(f"Which day comes {y} {GUNLER[i]}?", GUNLER[j], sec(R, GUNLER[j], [g for g in GUNLER if g not in (GUNLER[i], GUNLER[j])]), f"{GUNLER[i]} ({GTR[GUNLER[i]]}) → {'sonra' if y == 'after' else 'önce'}: {GUNLER[j]} ({GTR[GUNLER[j]]}).")
def gun2_s(R):
    g = R.choice(GUNLER)
    return q(f"“{GTR[g]}” İngilizcede hangisidir?", g, sec(R, g, [x for x in GUNLER if x != g]), f"{GTR[g]} = {g}.")
SAY = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
ONL = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}
def say_yaz(n):
    if n == 100: return "one hundred"
    if n in ONL: return ONL[n]
    return ONL[n // 10 * 10] + "-" + SAY[n % 10]
def sayi_s(R):
    n = R.choice([x for x in range(21, 100)])
    d = say_yaz(n)
    yan = {say_yaz(n + 10) if n < 90 else say_yaz(n - 10), say_yaz(n // 10 * 10 + (n % 10 + 1) % 10) if n % 10 != 9 else say_yaz(n - 1), say_yaz((n % 10) * 10 + n // 10) if n % 10 >= 2 and n // 10 >= 1 else say_yaz(n - 2)}
    yan.discard(d)
    yan = list(yan)
    while len(yan) < 3: yan.append(say_yaz(R.choice([x for x in range(21, 100) if say_yaz(x) not in yan + [d]])))
    if R.random() < 0.5:
        return q(f"“{n}” sayısının İngilizce yazılışı hangisidir?", d, yan[:3], f"{n} = {d}.")
    return q(f"“{d}” kaç eder?", str(n), sec(R, str(n), [str(n + 10) if n < 90 else str(n - 10), str((n % 10) * 10 + n // 10) if n % 10 else str(n + 1), str(n + 1), str(n - 1)]), f"{d} = {n}.")
def saat_ing(h, m):
    nh = h % 12 + 1
    if m == 0: return f"It's {SAY[h]} o'clock."
    if m == 15: return f"It's quarter past {SAY[h]}."
    if m == 30: return f"It's half past {SAY[h]}."
    if m == 45: return f"It's quarter to {SAY[nh]}."
    if m < 30: return f"It's {SAY[m] if m in SAY else 'twenty' if m == 20 else 'twenty-five'} past {SAY[h]}."
    k = 60 - m
    return f"It's {SAY[k] if k in SAY else 'twenty' if k == 20 else 'twenty-five'} to {SAY[nh]}."
def saat_s(R):
    h = R.randint(1, 12); m = R.choice([0, 5, 10, 15, 20, 30, 40, 45, 50, 55])
    d = saat_ing(h, m)
    yan = {saat_ing(h % 12 + 1, m), saat_ing(h, (m + 30) % 60), saat_ing((h - 2) % 12 + 1, (60 - m) % 60), saat_ing(h, 15 if m != 15 else 45), saat_ing(h, 45 if m != 45 else 15)}
    yan.discard(d)
    return q(f"Saat {h:02d}.{m:02d}. Bunu İngilizce nasıl söyleriz?", d, R.sample(sorted(yan), 3), f"{h:02d}.{m:02d} → {d} (past = geçiyor, to = var).")
def saat2_s(R):
    h = R.randint(1, 12); m = R.choice([15, 30, 45, 10, 50, 20, 40])
    d = f"{h:02d}.{m:02d}"; e = saat_ing(h, m)
    yan = {f"{(h % 12) + 1:02d}.{m:02d}", f"{h:02d}.{(60 - m) % 60:02d}", f"{(h - 2) % 12 + 1:02d}.{m:02d}", f"{h:02d}.{(m + 30) % 60:02d}"}
    yan.discard(d)
    return q(f"“{e[5:]}” Saat kaçtır?", d, R.sample(sorted(yan), 3), f"{e[5:]} → {d}.")
ONAT = [("We have Music ___ Friday.", "on"), ("The lesson starts ___ nine o'clock.", "at"), ("School finishes ___ half past three.", "at"), ("I go swimming ___ Saturday.", "on"),
        ("We have P.E. ___ Tuesday and Thursday.", "on"), ("Lunch break starts ___ twelve o'clock.", "at"), ("My English class is ___ Monday morning.", "on"), ("The bus comes ___ quarter past eight.", "at")]
def onat_s(R):
    c, d = R.choice(ONAT)
    return q(c, d, ["at" if d == "on" else "on", "in", "to"], "Günlerden önce on, saatlerden önce at kullanılır.")
S2 = [("Saturday and Sunday are the weekend.", True, ""), ("“forty” 40 demektir.", True, ""), ("“fourty” doğru bir yazımdır.", False, "doğrusu forty"),
      ("Saatlerden önce “at” kullanılır.", True, ""), ("Günlerden önce “at” kullanılır.", False, "günlerden önce on kullanılır"), ("“half past three” 03.30 demektir.", True, ""),
      ("“quarter to nine” 09.15 demektir.", False, "08.45 demektir"), ("Thursday comes after Wednesday.", True, ""), ("“ninety” 19 demektir.", False, "90 demektir; 19 nineteen'dir"), ("Monday is a weekday.", True, "")]
K2_K = L([
 ("How many days are there in a week?", "seven", ["five", "six", "eight"], "Bir haftada yedi gün vardır."),
 ("Which one is a weekend day?", "Sunday", ["Monday", "Wednesday", "Friday"], "Saturday ve Sunday hafta sonudur."),
 ("“It's eight o'clock.” Saat kaçtır?", "08.00", ["08.30", "08.15", "07.45"], "o'clock = tam."),
])
K2_Z = L([
 ("What time does school start? — It ___ at quarter to nine.", "starts", ["start", "starting", "is start"], "It → starts (geniş zaman, 3. tekil kişi)."),
 ("When do you have Science? — We have Science ___ Wednesday.", "on", ["at", "in", "to"], "Günlerden önce on."),
 ("“Sixty-five” kaç eder?", "65", ["56", "75", "16"], "sixty-five = 65."),
])
K2_C = L([
 ("Bir ders programında: “Monday: Maths 09.00, Music 10.30”. Hangi cümle doğrudur?", "We have Music at half past ten on Monday.", ["We have Music at half past nine on Monday.", "We have Maths at half past ten on Monday.", "We have Music on half past ten at Monday."], "10.30 = half past ten; günden önce on, saatten önce at."),
 ("Kerem's English lesson starts at 13.15 and finishes 40 minutes later. What time does it finish?", "It's five to two.", ["It's quarter to two.", "It's five past two.", "It's half past one."], "13.15 + 40 dk = 13.55 → five to two."),
 ("Today is Friday. The school trip is in two days. Which day is the trip?", "Sunday", ["Saturday", "Monday", "Thursday"], "Friday + 2 gün = Sunday."),
])
K[2] = {
 'kolay': uret(K2_K + [gun_s, gun2_s, saat2_s, dogru_s(S2, DS("Days and time"))], 15, tavan=3),
 'zor': uret(K2_Z + [saat_s, sayi_s, onat_s, gun_s, dogru_s(S2, YS("Days and time"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [saat_s, saat2_s, sayi_s, onat_s, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("We write in a ___.", "notebook", ["ruler", "rubbish bin", "smartboard"], "Deftere yazarız."),
   ("Which day is the first day of the school week?", "Monday", ["Saturday", "Sunday", "Friday"], "Okul haftası Pazartesi başlar."),
   ("“Cetvel” İngilizcede nedir?", "ruler", ["rubber", "glue", "desk"], "ruler = cetvel."),
   ("There ___ a teacher in the classroom.", "is", ["are", "am", "be"], "Tekil → There is."),
   ("In Art lessons, we ___.", "draw pictures", ["solve problems", "do experiments", "play basketball"], "Art = resim."),
   ("“It's half past seven.” Saat kaçtır?", "07.30", ["07.15", "06.30", "07.45"], "half past = buçuk."),
   ("“twenty” kaç eder?", "20", ["12", "2", "200"], "twenty = 20."),
   ("Can you help ___? (I)", "me", ["I", "my", "mine"], "I → me."),
   ("Which of these is a school subject?", "Music", ["Friday", "ruler", "lunch"], "Music bir derstir."),
   ("“Salı” İngilizcede hangisidir?", "Tuesday", ["Thursday", "Wednesday", "Monday"], "Salı = Tuesday."),
   ("We cut paper with ___.", "scissors", ["glue", "a ruler", "a rubber"], "Makasla keseriz."),
   ("School starts ___ 8 o'clock.", "at", ["on", "in", "to"], "Saatten önce at."),
   ("Which is a weekday?", "Wednesday", ["Saturday", "Sunday", "weekend"], "Çarşamba hafta içidir."),
 ]) + [esya_s, gun2_s, dogru_s(SU, DS("Classroom life"))], 20, tavan=3),
 'zor': uret(L([
   ("There ___ fifteen girls and twelve boys in my class.", "are", ["is", "am", "be"], "Çoğul → are."),
   ("Mr. Yılmaz is our Maths teacher. We like ___.", "him", ["he", "his", "her"], "he → him."),
   ("What time is it? (10.45)", "It's quarter to eleven.", ["It's quarter past ten.", "It's quarter to ten.", "It's half past ten."], "10.45 → quarter to eleven."),
   ("We have P.E. ___ Thursday ___ eleven o'clock.", "on / at", ["at / on", "in / at", "on / in"], "Gün → on, saat → at."),
   ("“Eighty-four” kaç eder?", "84", ["48", "94", "14"], "eighty-four = 84."),
   ("Which question is correct?", "Is there a dictionary on the desk?", ["Are there a dictionary on the desk?", "There is a dictionary on the desk?", "Is there dictionaries on the desk?"], "Tekil soru → Is there …?"),
   ("Our teacher says: “___ in pairs.”", "Work", ["Works", "Working", "To working"], "Emir cümlesi yalın fiil."),
   ("Which lesson do we have in the gym?", "P.E.", ["IT", "Maths", "English"], "Spor salonunda beden eğitimi yapılır."),
   ("“Kalemtıraş” İngilizcede nedir?", "pencil sharpener", ["pencil case", "rubber", "ruler"], "pencil sharpener = kalemtıraş."),
   ("Today is Tuesday. Tomorrow is ___.", "Wednesday", ["Monday", "Sunday", "Thursday"], "Salı'dan sonraki gün Çarşamba'dır."),
 ]) + [saat_s, nz_s, ders_s, tis_s, dogru_s(SU, YS("Classroom life"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Timetable: Tuesday – Science 09.15, English 11.30. Which is correct?", "We have English at half past eleven on Tuesday.", ["We have Science at half past eleven on Tuesday.", "We have English at quarter past nine on Tuesday.", "We have English on half past eleven at Tuesday."], "11.30 = half past eleven."),
   ("Elif: “Where is my rubber?” Can: “I've got ___. Here you are.” Elif: “Thank you. Can you give the ruler to Mert? He needs ___.” Boşluklara sırasıyla ne gelir?", "it / it", ["him / her", "them / him", "it / him"], "rubber ve ruler nesnedir → it."),
   ("The film starts at 14.40. It is 14.15 now. How many minutes are there before the film?", "twenty-five", ["fifteen", "thirty-five", "forty"], "14.15'ten 14.40'a 25 dakika vardır."),
   ("Find the mistake: “There are a dictionary and two notebooks on my desk.”", "are → is olmalı", ["a → an olmalı", "notebooks → notebook olmalı", "on → at olmalı"], "Liste tekil bir isimle başlıyorsa There is kullanılır."),
   ("Which classroom language is polite to ask for help?", "Can you help me, please?", ["Help me now!", "You help me.", "Me help!"], "Kibar rica: Can you … please?"),
   ("School finishes at quarter past three. Ali leaves school 30 minutes later. What time does he leave?", "It's quarter to four.", ["It's half past three.", "It's quarter past four.", "It's four o'clock."], "15.15 + 30 dk = 15.45 → quarter to four."),
   ("Which sentence uses the correct pronoun?", "The teacher is talking to us about the project.", ["The teacher is talking to we about the project.", "The teacher is talking to our about the project.", "The teacher is talking to ours about the project."], "we → us (nesne)."),
   ("Which day is two days before Saturday?", "Thursday", ["Friday", "Monday", "Sunday"], "Saturday − 2 gün = Thursday."),
   ("“Seventy-nine” kaç eder?", "79", ["97", "69", "17"], "seventy-nine = 79."),
   ("Teacher: “Is there a rubbish bin in the classroom?” Student: “No, there ___. But there ___ two in the corridor.”", "isn't / are", ["aren't / is", "isn't / is", "is / are"], "Tekil olumsuz → isn't; çoğul → are."),
 ]) + [saat2_s, sayi_s, onat_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
