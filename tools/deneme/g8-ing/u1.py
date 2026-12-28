# 8. sınıf İngilizce · Unit 1: Friendship
K = {}
V1 = [("invite", "davet etmek"), ("accept", "kabul etmek"), ("refuse", "reddetmek"), ("invitation", "davet"), ("join", "katılmak"), ("celebrate", "kutlamak"),
      ("guest", "misafir"), ("unfortunately", "maalesef"), ("excuse", "mazeret"), ("arrange", "ayarlamak, düzenlemek"), ("attend", "katılmak (bir etkinliğe)"), ("apologize", "özür dilemek")]
G1 = {"inviting (davet)": ["Would you like to come to my party?", "Do you want to join us?", "How about coming to the cinema?", "Let's go to the concert together."],
      "accepting (kabul)": ["Sure, I'd love to.", "That sounds great!", "Of course, why not?", "Yes, I'll be there."],
      "refusing (ret)": ["Sorry, I can't. I have to study.", "I'd love to, but I'm busy.", "Unfortunately, I have other plans.", "I'm afraid I can't come."]}
S1 = [("“Would you like to …?” davet için kullanılır.", True, ""), ("“I'd love to, but …” kibar bir ret bildirir.", True, ""), ("“That sounds great!” ret bildirir.", False, "kabul bildirir"),
      ("“Would you like to come?” yapısında “to”dan sonra fiilin yalın hâli gelir.", True, ""), ("“Do you want join us?” doğru bir cümledir.", False, "Do you want to join us? olmalı"), ("“unfortunately” maalesef demektir.", True, ""),
      ("Reddederken bir mazeret (excuse) söylemek kibar bir davranıştır.", True, ""), ("“accept” reddetmek demektir.", False, "kabul etmek demektir"), ("“How about + V-ing?” öneri ve davet bildirir.", True, ""),
      ("“I'm afraid I can't.” kabul bildirir.", False, "kibar bir rettir")]
B1 = [("Would you like ___ to my birthday party on Saturday?", "to come"), ("I'd love to, ___ I have to visit my grandparents.", "but"), ("How about ___ to the park this afternoon?", "going"),
      ("Thanks for the ___. I'll be there at six.", "invitation"), ("I'm ___ I can't come. I have a dentist appointment.", "afraid"), ("Do you want to ___ us for dinner tonight?", "join"),
      ("I'm sorry, I can't ___ your invitation. I'm going to Izmir.", "accept"), ("___, I can't come. I have a terrible headache.", "Unfortunately"), ("We need to ___ a meeting time with the other students.", "arrange"),
      ("Happy New Year! Let's ___ it with fireworks!", "celebrate")]
H1 = ["to come", "but", "going", "invitation", "afraid", "join", "accept", "Unfortunately", "arrange", "celebrate", "come", "go", "because"]
D1 = [("A: Would you like to come to the cinema tonight?<br>B: ___", "Sorry, I can't. I have to finish my project."), ("A: Do you want to join our football team?<br>B: ___", "Sure! I'd love to."),
      ("A: How about having a pyjama party at my house?<br>B: ___", "That sounds fantastic!"), ("A: Let's go shopping on Saturday.<br>B: ___", "I'd love to, but I'm visiting my aunt."),
      ("A: Can you come to my house for lunch?<br>B: ___", "Of course. What time?"), ("A: Would you like to go skating with us?<br>B: ___", "Unfortunately, I can't skate.")]
K[1] = ik(V1, G1, S1, B1, H1, 'iv', "Davet etme, kabul ve reddetme", D=D1, ekstra=["giving directions"],
  KC=[("Read the message: “Hi Ayşe! I'm having a party on Friday at 7 p.m. Can you come? — Elif”<br>Which reply refuses the invitation?", "Thanks, Elif, but I'm going to my cousin's wedding that night.", ["Sure, I'll bring some cake!", "I'd love to. See you on Friday!", "Great! What should I wear?"], "Mazeret göstererek reddetmek: Thanks, but …")])
V2 = [("reliable", "güvenilir"), ("supportive", "destekleyici"), ("generous", "cömert"), ("honest", "dürüst"), ("selfish", "bencil"), ("easygoing", "uysal, rahat"),
      ("thoughtful", "düşünceli"), ("jealous", "kıskanç"), ("cheerful", "neşeli"), ("rude", "kaba"), ("share", "paylaşmak"), ("trust", "güvenmek")]
G2 = {"positive quality (olumlu özellik)": ["honest", "reliable", "generous", "supportive", "cheerful", "thoughtful"], "negative quality (olumsuz özellik)": ["selfish", "jealous", "rude", "mean", "lazy", "bossy"]}
S2 = [("“A good friend keeps your secrets.” iyi bir arkadaşın özelliğini anlatır.", True, ""), ("“selfish” olumlu bir kişilik özelliğidir.", False, "bencil demektir, olumsuzdur"), ("“reliable” güvenilir demektir.", True, ""),
      ("“He is generous because he never shares anything.” mantıklı bir cümledir.", False, "cömert biri paylaşır"), ("“I can trust him.” ona güvenebilirim demektir.", True, ""), ("“honest” dürüst demektir.", True, ""),
      ("“A true friend is always jealous of you.” iyi arkadaşı tanımlar.", False, "kıskançlık olumsuz bir özelliktir"), ("“supportive” destekleyici demektir.", True, ""), ("“Ali and I have a lot in common.” ortak yönlerimiz çok demektir.", True, "")]
B2 = [("A good friend always tells the truth. She is ___.", "honest"), ("He only thinks about himself. He is very ___.", "selfish"), ("She always shares her things with others. She is ___.", "generous"),
      ("I can always ___ my best friend with my secrets.", "trust"), ("My friend is always smiling and happy. She is ___.", "cheerful"), ("He always keeps his promises. He is ___.", "reliable"),
      ("She remembers my birthday every year. She is very ___.", "thoughtful"), ("Don't be ___! Say “please” and “thank you”.", "rude"), ("We like the same things. We have a lot in ___.", "common"),
      ("He gets angry when I talk to other friends. He is ___.", "jealous")]
H2 = ["honest", "selfish", "generous", "trust", "cheerful", "reliable", "thoughtful", "rude", "common", "jealous", "lazy", "boring"]
K[2] = ik(V2, G2, S2, B2, H2, 'fr', "Arkadaşlık ve kişilik özellikleri", ekstra=["a place", "a time"],
  KZ=[("Which sentence describes a good friend?", "She always supports me when I'm sad.", ["He never listens to me.", "She tells my secrets to everyone.", "He is jealous of my other friends."], "Destekleyici olmak iyi arkadaşlık özelliğidir.")],
  KC=[("Read: “Mert is my best friend. He helps me with my homework, keeps my secrets and never lies to me.”<br>Which adjectives describe Mert best?", "helpful, reliable and honest", ["selfish, rude and lazy", "jealous, mean and bossy", "shy, boring and rude"], "Yardım eder, sır tutar, yalan söylemez."),
      ("Find the mistake: “My friend is very generous. She never shares her snacks with anyone.”", "generous ile “never shares” çelişir; selfish olmalı", ["very → much olmalı", "shares → share olmalı", "anyone → someone olmalı"], "Cömert biri paylaşır.")])
SU = S1 + S2 + [("“I'd love to.” daveti kabul eder.", True, ""), ("“rude” kibar demektir.", False, "kaba demektir")]
UB = [("Would you like ___ to the concert with us?", "to go"), ("Sorry, I can't. I ___ study for the exam.", "have to"), ("My best friend never lies. She is ___.", "honest"),
      ("He always shares his lunch. He is ___.", "generous"), ("Thank you for inviting me, ___ I can't come.", "but"), ("I can ___ him. He is a reliable friend.", "trust"),
      ("Let's ___ a surprise party for Ece.", "arrange"), ("___ having a barbecue on Sunday?", "How about")]
U = iu([(V1, G1, D1), (V2, G2, None)], SU, "Friendship", UB, ["to go", "have to", "honest", "generous", "but", "trust", "arrange", "How about", "going", "selfish", "and"], ekstra=["a sport"])
