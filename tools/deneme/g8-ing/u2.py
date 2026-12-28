# 8. sınıf İngilizce · Unit 2: Teen Life
K = {}
V1 = [("prefer", "tercih etmek"), ("can't stand", "dayanamamak"), ("be fond of", "-e düşkün olmak"), ("be into", "-e ilgi duymak"), ("hate", "nefret etmek"), ("adore", "bayılmak"),
      ("hang out", "takılmak, vakit geçirmek"), ("boring", "sıkıcı"), ("exciting", "heyecan verici"), ("hobby", "hobi"), ("teenager", "ergen, genç"), ("dislike", "sevmemek")]
G1 = {"liking (sevme)": ["I adore", "I'm fond of", "I'm into", "I really like", "I love", "I enjoy"], "disliking (sevmeme)": ["I can't stand", "I hate", "I dislike", "I don't like", "I'm not into", "I detest"]}
S1 = [("“like, love, hate, enjoy” fiillerinden sonra genellikle V-ing kullanılır.", True, ""), ("“I can't stand” çok sevmek anlamına gelir.", False, "dayanamamak, hiç sevmemek demektir"),
      ("“I'm fond of” sevmek bildirir.", True, ""), ("“I prefer tea to coffee.” çayı kahveye tercih ederim demektir.", True, ""), ("“She enjoys to read comics.” doğrudur.", False, "enjoys reading olmalı"),
      ("“be into” bir şeye ilgi duymak demektir.", True, ""), ("“I adore” hiç sevmemek demektir.", False, "bayılmak demektir"), ("“hang out with friends” arkadaşlarla vakit geçirmek demektir.", True, ""),
      ("“He doesn't like playing chess.” olumsuz bir tercih bildirir.", True, ""), ("“prefer A to B” yapısında B daha çok sevilendir.", False, "A daha çok sevilendir")]
B1 = [("I really enjoy ___ video games with my brother.", "playing"), ("She can't ___ horror films. They scare her.", "stand"), ("I'm fond ___ reading science fiction.", "of"),
      ("I prefer basketball ___ football.", "to"), ("Kerem is ___ photography. He takes photos every day.", "into"), ("My sister ___ doing homework on Sundays. She thinks it's boring.", "hates"),
      ("Teenagers usually like ___ out with their friends.", "hanging"), ("Do you ___ watching documentaries? — Yes, I love them.", "like"), ("I think this game is ___. I want to play it again!", "exciting"),
      ("My hobby is ___ stamps.", "collecting")]
H1 = ["playing", "stand", "of", "to", "into", "hates", "hanging", "like", "exciting", "collecting", "play", "boring", "at"]
D1 = [("A: Do you like playing chess?<br>B: ___", "No, I don't. I think it's boring."), ("A: What do you prefer, books or films?<br>B: ___", "I prefer books to films."),
      ("A: What are you into these days?<br>B: ___", "I'm really into skateboarding."), ("A: Do you enjoy cooking?<br>B: ___", "Yes, I adore making cakes."), ("A: What can't you stand?<br>B: ___", "I can't stand waiting in queues.")]
K[1] = ik(V1, G1, S1, B1, H1, 'lk', "Sevme ve sevmeme ifadeleri", D=D1, ekstra=["asking for help"],
  KC=[("Read: “Deniz adores painting and is fond of music, but she can't stand doing sports.”<br>Which is TRUE about Deniz?", "She doesn't like sports at all.", ["She hates painting.", "She is into football.", "She doesn't like music."], "can't stand = hiç sevmemek.")])
V2 = [("always", "her zaman"), ("usually", "genellikle"), ("often", "sık sık"), ("sometimes", "bazen"), ("rarely", "nadiren"), ("never", "asla"),
      ("once a week", "haftada bir"), ("twice a month", "ayda iki kez"), ("every day", "her gün"), ("routine", "rutin"), ("chat online", "internette sohbet etmek"), ("do the shopping", "alışveriş yapmak")]
FR = [("always", 100), ("usually", 90), ("often", 70), ("sometimes", 50), ("rarely", 10), ("never", 0)]
def fr_s(R):
    i, j = R.sample(range(len(FR)), 2)
    if ('fr', i, j) in KUL: raise Atla
    KUL.add(('fr', i, j)); a, b = FR[i], FR[j]
    d = f"{a[0]}" if a[1] > b[1] else f"{b[0]}"
    return q(f"Which one shows MORE frequency: “{a[0]}” or “{b[0]}”?", d, [x for x in [a[0], b[0], "Both are the same.", "Neither of them."] if x != d], "Sıklık: always > usually > often > sometimes > rarely > never.")
G2 = {"frequency adverb (sıklık zarfı)": ["always", "usually", "often", "sometimes", "rarely", "never"], "frequency expression (sıklık ifadesi)": ["once a week", "twice a month", "every day", "three times a year", "every weekend"]}
S2 = [("Sıklık zarfları genellikle ana fiilden önce gelir.", True, ""), ("“She always is late.” doğrudur.", False, "be fiilinden sonra gelir: She is always late"), ("“rarely” nadiren demektir.", True, ""),
      ("“never” olumlu bir cümlede olumsuz anlam verir.", True, ""), ("“often” asla demektir.", False, "sık sık demektir"), ("“How often do you …?” sıklık sorar.", True, ""),
      ("“once a week” haftada bir demektir.", True, ""), ("“He doesn't never eat fish.” doğrudur.", False, "çift olumsuz yanlıştır: He never eats fish"), ("“usually” genellikle demektir.", True, "")]
B2 = [("___ do you go to the cinema? — Once a month.", "How often"), ("I ___ get up at seven on weekdays. I'm never late.", "always"), ("We have English lessons four ___ a week.", "times"),
      ("He goes swimming ___ a week, on Mondays and Thursdays.", "twice"), ("I ___ eat junk food. Maybe once a year.", "rarely"), ("We ___ go to school on Sundays.", "never"),
      ("My mother does the shopping ___ Saturday.", "every"), ("My father reads the newspaper ___ morning.", "every"), ("I visit my grandparents ___ a month.", "once"), ("She walks to school 90% of the time. She ___ walks to school.", "usually")]
H2 = ["How often", "always", "times", "twice", "rarely", "never", "every", "usually", "once", "How much", "ever", "sometimes"]
K[2] = ik(V2, G2, S2, B2, H2, 'rt', "Günlük rutinler ve sıklık zarfları", ekstra=["a preposition", "a noun"], ekk=[fr_s], ekz=[fr_s], ekc=[fr_s],
  KC=[("Choose the correct sentence.", "My brother is always busy on Saturdays.", ["My brother always is busy on Saturdays.", "My brother busy always is on Saturdays.", "Always my brother busy is on Saturdays."], "Sıklık zarfı be fiilinden sonra gelir.")])
SU = S1 + S2
UB = [("I ___ playing basketball. It's my favourite sport.", "love"), ("She ___ goes to bed late. She always sleeps early.", "never"), ("How ___ do you clean your room?", "often"),
      ("I'm not ___ fashion. I don't follow it.", "into"), ("We play football ___ a week.", "three times"), ("Melis prefers reading ___ watching TV.", "to"), ("He ___ stand loud music.", "can't"), ("I'm fond ___ animals.", "of")]
U = iu([(V1, G1, D1), (V2, G2, None)], SU, "Teen life", UB, ["love", "never", "often", "into", "three times", "to", "can't", "of", "much", "on", "always"], ek=[fr_s])
