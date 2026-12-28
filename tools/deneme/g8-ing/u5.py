# 8. sınıf İngilizce · Unit 5: The Internet
K = {}
V1 = [("download", "indirmek"), ("upload", "yüklemek"), ("password", "şifre"), ("log in", "oturum açmak"), ("log out", "oturumu kapatmak"), ("search engine", "arama motoru"),
      ("social media", "sosyal medya"), ("cyberbullying", "siber zorbalık"), ("personal information", "kişisel bilgi"), ("virus", "virüs"), ("browser", "tarayıcı"), ("attachment", "e-posta eki"), ("addicted", "bağımlı"), ("stranger", "yabancı kişi")]
G1 = {"safe internet habit (güvenli alışkanlık)": ["Use strong passwords.", "Log out after using a shared computer.", "Don't share your address online.", "Tell an adult about cyberbullying.", "Don't open attachments from strangers."],
      "risky internet habit (riskli alışkanlık)": ["Sharing your password with friends", "Meeting online strangers alone", "Downloading files from unknown websites", "Spending all night online", "Posting your home address"]}
S1 = [("Şifreleri kimseyle paylaşmamak güvenli bir davranıştır.", True, ""), ("Yabancıların gönderdiği ekleri açmak güvenlidir.", False, "virüs içerebilir"), ("“cyberbullying” siber zorbalık demektir.", True, ""),
      ("“log out” oturumu kapatmak demektir.", True, ""), ("Kişisel bilgileri sosyal medyada paylaşmak tavsiye edilir.", False, "paylaşılmamalıdır"), ("“download” indirmek demektir.", True, ""),
      ("İnternette uzun saatler geçirmek bağımlılığa yol açabilir.", True, ""), ("“upload” indirmek demektir.", False, "yüklemek demektir"), ("Siber zorbalığa uğrayınca bir yetişkine haber vermek gerekir.", True, ""),
      ("“search engine” arama motoru demektir.", True, "")]
B1 = [("Never share your ___ with anyone, even your best friend.", "password"), ("Don't forget to log ___ when you use a computer at the library.", "out"), ("I usually ___ music from legal websites.", "download"),
      ("She ___ her holiday photos to social media.", "uploaded"), ("If someone bullies you online, tell your ___ or teacher.", "parents"), ("I use a search ___ to do my homework research.", "engine"),
      ("Don't open the ___. It may contain a virus.", "attachment"), ("Some teenagers are ___ to online games.", "addicted"), ("Never meet a ___ you met online.", "stranger"), ("Install an antivirus program to protect your computer from ___.", "viruses")]
H1 = ["password", "out", "download", "uploaded", "parents", "engine", "attachment", "addicted", "stranger", "viruses", "in", "browser", "share"]
K[1] = ik(V1, G1, S1, B1, H1, 'nt', "İnternet alışkanlıkları ve güvenlik", ekstra=["a kitchen rule"],
  KC=[("Read: “Arda gets messages from someone he doesn't know. The person wants his home address and a photo.”<br>What should Arda do?", "He shouldn't share anything and he should tell his parents.", ["He should send his address quickly.", "He should meet the person alone.", "He should give his password too."], "Yabancılarla kişisel bilgi paylaşılmaz.")])
V2 = [("suggest", "önermek"), ("suggestion", "öneri"), ("excuse", "mazeret"), ("accept", "kabul etmek"), ("refuse", "reddetmek"), ("Why don't we …?", "Neden … yapmıyoruz?"),
      ("Let's …", "Hadi … yapalım"), ("How about …?", "… yapmaya ne dersin?"), ("Sounds good.", "Kulağa iyi geliyor."), ("No way!", "Asla! / Olmaz!"), ("Maybe another time.", "Belki başka zaman."), ("I'm sorry, but …", "Üzgünüm ama …")]
G2 = {"making a suggestion (öneri)": ["Why don't we play an online quiz?", "Let's make a video for our project.", "How about chatting with our pen pals?", "Shall we search for it on the Internet?"],
      "accepting (kabul)": ["Sounds good!", "Good idea!", "Why not?", "Okay, let's do it."],
      "refusing with an excuse (mazeretle ret)": ["Sorry, but my computer is broken.", "I'd love to, but I don't have time.", "I'm afraid I can't. My internet connection is slow.", "Maybe another time. I have to study."]}
S2 = [("“How about + V-ing …?” öneri bildirir.", True, ""), ("“Why don't we …?” bir soru olduğu için öneri bildirmez.", False, "öneri bildirir"), ("“Let's” yapısından sonra fiilin yalın hâli gelir.", True, ""),
      ("“Let's to watch a film.” doğrudur.", False, "Let's watch olmalı"), ("“Sounds good!” bir öneriyi kabul eder.", True, ""), ("Bir öneriyi reddederken mazeret belirtmek kibar bir davranıştır.", True, ""),
      ("“How about play a game?” doğrudur.", False, "How about playing olmalı"), ("“Maybe another time.” kibar bir rettir.", True, ""), ("“Shall we …?” öneri bildirir.", True, "")]
B2 = [("How about ___ an online course together?", "taking"), ("Why ___ we make a blog about our school?", "don't"), ("___ watch a documentary about robots.", "Let's"), ("I'm sorry, ___ I have to finish my homework.", "but"),
      ("___ good! Let's start now.", "Sounds"), ("___ we play an online chess game?", "Shall"), ("That's a great ___! I like it.", "suggestion"), ("I can't join you. My ___ is that my tablet is broken.", "excuse"),
      ("Maybe another ___. I'm busy now.", "time"), ("I ___ that we use the library computers.", "suggest")]
H2 = ["taking", "don't", "Let's", "but", "Sounds", "Shall", "suggestion", "excuse", "time", "suggest", "take", "doesn't", "Let"]
D2 = [("A: Why don't we design a website for our class?<br>B: ___", "Good idea! I can draw the pictures."), ("A: How about playing an online game?<br>B: ___", "Sorry, but I've already played for two hours."),
      ("A: Let's video-chat with Grandma tonight.<br>B: ___", "Sounds great! She'll be happy."), ("A: Shall we send an e-mail to our teacher?<br>B: ___", "Yes, let's ask about the project."), ("A: Why don't we download this new app?<br>B: ___", "No way! It looks unsafe.")]
K[2] = ik(V2, G2, S2, B2, H2, 'sg', "Öneri, mazeret, kabul ve ret", D=D2, ekstra=["giving directions"])
SU = S1 + S2
UB = [("Don't tell anyone your ___.", "password"), ("How about ___ a podcast together?", "making"), ("I'll ___ the photos to our class group.", "upload"), ("Remember to log ___ of your account.", "out"),
      ("Why don't we ___ some information on the Internet?", "search"), ("Sorry, I can't. My ___ is that I have a piano lesson.", "excuse"), ("Some children spend too much time online and become ___.", "addicted"), ("___ ask our teacher for help.", "Let's")]
U = iu([(V1, G1, None), (V2, G2, D2)], SU, "The Internet", UB, ["password", "making", "upload", "out", "search", "excuse", "addicted", "Let's", "make", "in", "Shall"])
