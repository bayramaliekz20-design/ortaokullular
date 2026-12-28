# 8. sınıf İngilizce · Unit 4: On the Phone
K = {}
V1 = [("hang up", "telefonu kapatmak"), ("hold on", "beklemek (hatta kalmak)"), ("call back", "geri aramak"), ("leave a message", "mesaj bırakmak"), ("take a message", "mesaj almak"), ("speak up", "daha yüksek sesle konuşmak"),
      ("dial", "numara çevirmek"), ("engaged (busy)", "meşgul"), ("receiver", "ahize, alıcı"), ("caller", "arayan kişi"), ("put through", "(telefonla) bağlamak"), ("text message", "kısa mesaj")]
G1 = {"caller's expression (arayanın ifadesi)": ["Can I speak to Mr. Demir, please?", "This is Elif speaking.", "Could I leave a message?", "Is Ahmet there, please?"],
      "answerer's expression (cevaplayanın ifadesi)": ["Hold on, please.", "Who's calling, please?", "Sorry, he's not here right now.", "Can I take a message?"]}
S1 = [("“Hold on, please.” lütfen bekleyin demektir.", True, ""), ("Telefonda kendimizi tanıtırken “I am Elif.” yerine genellikle “This is Elif.” deriz.", True, ""), ("“hang up” telefonu açmak demektir.", False, "telefonu kapatmak demektir"),
      ("“Can I take a message?” mesaj bırakmak isteyip istemediğinizi sorar.", True, ""), ("“The line is engaged.” hat boş demektir.", False, "hat meşgul demektir"), ("“Who's calling, please?” arayanın kim olduğunu sorar.", True, ""),
      ("“Could you speak up, please?” daha sessiz konuşmanızı ister.", False, "daha yüksek sesle konuşmanızı ister"), ("“I'll call you back later.” sizi sonra geri ararım demektir.", True, ""), ("“dial” numara çevirmek demektir.", True, "")]
B1 = [("Hello, ___ is Kaan. Can I speak to Ece?", "this"), ("___ on, please. I'll get her.", "Hold"), ("Sorry, she isn't here. Can I take a ___?", "message"), ("I can't hear you. Could you speak ___, please?", "up"),
      ("Don't hang ___! I'm still here.", "up"), ("I'm busy now. I'll call you ___ later.", "back"), ("The line is ___. Let's try again in five minutes.", "engaged"), ("Who's ___, please? — It's Mert.", "calling"),
      ("Could I ___ a message for Ms. Kaya?", "leave"), ("Please ___ the number carefully.", "dial")]
H1 = ["this", "Hold", "message", "up", "back", "engaged", "calling", "leave", "dial", "I", "down", "out", "take"]
D1 = [("A: Hello. Can I speak to Ali, please?<br>B: ___", "Sorry, he's out. Can I take a message?"), ("A: Who's calling, please?<br>B: ___", "This is Selin, his classmate."),
      ("A: Could I leave a message for Mrs. Ak?<br>B: ___", "Sure. Go ahead."), ("A: I'm afraid the line is very bad.<br>B: ___", "Shall I call you back?"), ("A: Is Zeynep there?<br>B: ___", "Yes, hold on a minute, please.")]
K[1] = ik(V1, G1, S1, B1, H1, 'ph', "Telefon konuşması ifadeleri", D=D1, ekstra=["a recipe step"],
  KC=[("Put the phone conversation in order:<br>I. Hold on, please. I'll get him.<br>II. Hello, can I speak to Emre?<br>III. Hello, Emre speaking.<br>IV. Sure, who's calling?<br>V. It's Can.", "II – IV – V – I – III", ["II – I – IV – V – III", "IV – II – V – III – I", "III – II – IV – V – I"], "Arayan ister → kim? → kendini tanıtır → bekletilir → kişi telefona gelir.")])
V2 = [("will", "-ecek (anlık karar/tahmin)"), ("be going to", "-ecek (önceden plan)"), ("plan", "plan"), ("decide", "karar vermek"), ("promise", "söz vermek"), ("offer", "teklif etmek"),
      ("intend", "niyet etmek"), ("arrange", "ayarlamak"), ("tonight", "bu gece"), ("next week", "gelecek hafta"), ("tomorrow", "yarın"), ("instant decision", "anlık karar")]
G2 = {"instant decision with will (anlık karar)": ["The phone is ringing. I'll answer it.", "I'm thirsty. I'll get some water.", "It's cold. I'll close the window.", "You look tired. I'll help you."],
      "plan with be going to (önceden plan)": ["I bought the tickets. We're going to watch the match.", "She is going to visit her aunt next week.", "They're going to move to Ankara in June.", "I'm going to study medicine at university."]}
WG = [("The phone is ringing. I ___ answer it.", "'ll", "Anlık karar: will."), ("We ___ to have a picnic on Sunday. We've already prepared the food.", "are going", "Önceden plan: be going to."),
      ("I forgot my pen. — Don't worry, I ___ lend you mine.", "'ll", "Anlık teklif: will."), ("Look at those dark clouds! It ___ to rain.", "is going", "Kanıta dayalı tahmin: be going to."),
      ("She has bought paint. She ___ to paint her room.", "is going", "Önceden plan."), ("I promise I ___ call you tonight.", "'ll", "Söz: will ('ll)."),
      ("They ___ to travel to London next month. They've booked the flight.", "are going", "Plan: are going to."), ("It's dark here. I ___ turn on the light.", "'ll", "Anlık karar."),
      ("I've lost my key! — Don't worry. I ___ help you find it.", "'ll", "Anlık yardım teklifi: will."), ("My brother ___ to start a new job next week.", "is going", "Plan.")]
S2 = [("Anlık kararlar için “will” kullanılır.", True, ""), ("Önceden yapılmış planlar için “be going to” kullanılır.", True, ""), ("“I'm going to answering the phone.” doğrudur.", False, "going to answer olmalı"),
      ("“will”den sonra fiilin yalın hâli gelir.", True, ""), ("“She wills come tomorrow.” doğrudur.", False, "She will come olmalı"), ("Söz verirken “I'll …” kullanılır.", True, ""),
      ("Gözle görülen bir kanıta dayalı tahminde “be going to” kullanılır.", True, ""), ("“be going to” yapısında “be” fiili özneye göre değişmez.", False, "am/is/are olarak değişir"), ("“I won't tell anyone.” söz bildirir.", True, "")]
K[2] = ik(V2, G2, S2, [(a, b, c) for a, b, c in WG], ["'ll", "are going", "is going", "going", "am going", "going to", "is", "be going"], 'wg', "Will ve be going to", ekstra=["a past habit"],
  KC=[("A: We don't have any bread.<br>B: Oh, I ___ go and buy some.<br>Why is “will” used here?", "Because B makes an instant decision.", ["Because it is an old plan.", "Because it happened in the past.", "Because B is talking about a routine."], "Konuşma anında verilen karar: will.")])
SU = S1 + S2
UB = [("Can I speak to Ayşe? — ___ on, please.", "Hold"), ("I can't hear you. Please speak ___.", "up"), ("She isn't here. Would you like to leave a ___?", "message"), ("It's raining. I ___ take an umbrella.", "'ll"),
      ("We ___ going to visit Cappadocia next summer.", "are"), ("I'm busy now. I'll call you ___.", "back"), ("He ___ going to buy a new phone. He has saved enough money.", "is"), ("___ is Mehmet speaking.", "This")]
U = iu([(V1, G1, D1), (V2, G2, None)], SU, "On the phone", UB, ["Hold", "up", "message", "'ll", "are", "back", "is", "This", "down", "am", "That"])
