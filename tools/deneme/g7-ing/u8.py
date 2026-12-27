# 7. sınıf İngilizce · Unit 8: Public Buildings
# K1 Public buildings · K2 Giving reasons with to + verb
K = {}

# ---------------- K1 ----------------
PB = [("police station", "karakol"), ("hospital", "hastane"), ("post office", "postane"), ("bank", "banka"), ("library", "kütüphane"), ("museum", "müze"), ("town hall", "belediye binası"),
      ("fire station", "itfaiye"), ("courthouse", "adliye"), ("bakery", "fırın"), ("pharmacy", "eczane"), ("bookshop", "kitapçı"), ("shopping mall", "alışveriş merkezi"), ("amusement park", "lunapark"),
      ("stadium", "stadyum"), ("train station", "tren istasyonu")]
NY = [("report a crime", "police station"), ("see a doctor", "hospital"), ("send a letter", "post office"), ("withdraw money", "bank"), ("borrow books", "library"), ("see old objects and art", "museum"),
      ("buy bread", "bakery"), ("buy medicine", "pharmacy"), ("buy a new novel", "bookshop"), ("ride a roller coaster", "amusement park"), ("watch a football match", "stadium"), ("catch a train", "train station"),
      ("pay the water bill", "town hall"), ("call firefighters in an emergency", "fire station"), ("buy a birthday cake", "bakery"), ("meet the mayor", "town hall"), ("visit a sick friend", "hospital"), ("study quietly for exams", "library"), ("buy stamps", "post office"), ("go on the bumper cars", "amusement park")]
def ny_s(R):
    e, d = R.choice(_bos(NY, lambda x: ('ny', x[0]))); KUL.add(('ny', e))
    return q(f"Where do you go to {e}?", d, sec(R, d, [y for _, y in NY if y != d]), f"We go to the {d} to {e}.")
YN = [("Go straight and turn left. The bank is ___ the library and the bakery.", "between"), ("The post office is ___ the hospital. It's on the other side of the street.", "opposite"),
      ("The museum is ___ to the park. They are side by side.", "next"), ("Turn right ___ the traffic lights.", "at"), ("The bookshop is ___ the corner of Atatürk Street.", "on"),
      ("Excuse me, ___ is the police station? — It's on Green Street.", "where"), ("How can I ___ to the train station? — Take bus number 5.", "get"), ("The pharmacy is ___ front of the hospital.", "in")]
S1 = [("“pharmacy” eczane demektir.", True, ""), ("Hastaneye para çekmek için gideriz.", False, "doktora görünmek için"), ("“post office” postane demektir.", True, ""),
      ("“opposite” karşısında demektir.", True, ""), ("“between” iki şeyin arasında demektir.", True, ""), ("“library” kitap satın aldığımız yerdir.", False, "kitap ödünç aldığımız yerdir"),
      ("“town hall” belediye binasıdır.", True, ""), ("“bakery” eczane demektir.", False, "fırın demektir"), ("“withdraw money” para çekmek demektir.", True, ""), ("“courthouse” adliye binasıdır.", True, "")]
K1_K = L([("Which building do you visit to borrow books?", "library", ["bookshop", "bakery", "bank"], "Kitap ödünç almak: library.")])
K1_C = L([("Read: “The bank is opposite the museum. The library is next to the bank. The bakery is between the library and the post office.” Which building is between the library and the post office?", "the bakery", ["the museum", "the bank", "the hospital"], "Metinde: The bakery is between the library and the post office."),
          ("Find the mistake: “I went to the pharmacy to borrow some books and to the library to buy medicine.”", "Yerler yer değiştirmeli: pharmacy ↔ library", ["went → go olmalı", "to borrow → borrowing olmalı", "some → any olmalı"], "Kitap: library; ilaç: pharmacy.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(PB, bol=(0, 8)), kelime_en(PB, bol=(0, 8)), ny_s, dogru_s(S1, DS("Public buildings"))], 15, tavan=3),
 'zor': uret([ny_s, bs(YN, ["between", "opposite", "next", "at", "on", "where", "get", "in", "under", "go"], 'yn', "Yer bildiren ifadeler: between, opposite, next to, in front of, on the corner."), kelime_tr(PB, bol=(8, None)), dogru_s(S1, YS("Public buildings"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K1_C + [ny_s, bs(YN, ["between", "opposite", "next", "at", "on", "where", "get", "in", "under", "go"], 'yn'), oncul_s(S1), oncul_s(S1, 4), kelime_en(PB, bol=(8, None))], 15, tavan=3),
}

# ---------------- K2 ----------------
TO = [("I usually visit the hospital ___ see my doctor.", "to"), ("She went to the cinema to ___ a new film.", "watch"), ("We go to the stadium ___ watch football matches.", "to"),
      ("Why did you go to the bank? — ___ withdraw money.", "To"), ("He went to the post office to ___ a parcel.", "send"), ("You should play in the new park to ___ friends.", "make"),
      ("You ___ go to the shopping mall to buy anything you want.", "can"), ("Why ___ she go to the library yesterday? — To study for her exam.", "did"), ("They went to the town hall to ___ their bills.", "pay"), ("I went to the bakery to ___ some fresh bread.", "buy")]
def amac_s(R):
    e, d = R.choice(_bos(NY, lambda x: ('am', x[0]))); KUL.add(('am', e))
    o = R.choice(["I went", "She went", "We went", "My father went", "They went"])
    return q(f"Choose the correct sentence.", f"{o} to the {d} to {e}.", [f"{o} to the {d} for {e}.", f"{o} to the {d} to {ing(e.split()[0]) + ' ' + ' '.join(e.split()[1:])}.", f"{o} to the {d} {e}."], "Amaç: to + yalın fiil.")
def neden_s(R):
    e, d = R.choice(_bos(NY, lambda x: ('nd', x[0]))); KUL.add(('nd', e))
    return q(f"A: Why did you go to the {d}?<br>B: ___", f"To {e}.", sec(R, f"To {e}.", [f"To {x}." for x, y in NY if y != d]), f"{d} → to {e}.")
S2 = [("Amaç bildirmek için “to + yalın fiil” kullanılır.", True, ""), ("“I went to the bank for withdraw money.” doğrudur.", False, "to withdraw"), ("“Why” sorusuna “To + fiil” ile kısa cevap verilebilir.", True, ""),
      ("“to” dan sonra fiil -ing alır: “to buying”", False, "to + yalın fiil"), ("“You should …” tavsiye bildirir.", True, ""), ("“You can …” olasılık/imkân bildirir.", True, ""),
      ("Postaneye mektup göndermek için gideriz.", True, ""), ("Lunaparka ilaç almak için gideriz.", False, "eğlenmek için"), ("“Why did she go …?” geçmiş zamanda amaç sorar.", True, ""), ("“may” izin ya da olasılık bildirebilir.", True, "")]
K2_K = L([("Which sentence gives a purpose (amaç)?", "I went to the library to study.", ["I went to the library yesterday.", "The library is big.", "I like the library."], "to study = çalışmak için.")])
K2_C = L([("Read: “Yesterday Mert was very busy. First, he went to the bank to withdraw money. Then, he went to the pharmacy to buy medicine for his grandmother. Finally, he went to the post office.” Why did Mert go to the pharmacy?", "To buy medicine for his grandmother.", ["To withdraw money.", "To send a letter.", "To see a doctor."], "Metinde amaç to + fiil ile verilmiştir."),
          ("Find the mistake: “Why did you went to the hospital? — For see my doctor.”", "went → go; For see → To see olmalı", ["Why → Where olmalı", "hospital → hospitals olmalı", "doctor → doctors olmalı"], "Did + yalın fiil; amaç: to + fiil.")])
K[2] = {
 'kolay': uret(K2_K + [neden_s, bs(TO, ["to", "watch", "To", "send", "make", "can", "did", "pay", "buy", "for", "does"], 'to', "Amaç: to + yalın fiil."), dogru_s(S2, DS("to + verb"))], 15, tavan=5),
 'zor': uret([amac_s, neden_s, bs(TO, ["to", "watch", "To", "send", "make", "can", "did", "pay", "buy", "for", "does"], 'to'), dogru_s(S2, YS("to + verb"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(K2_C + [amac_s, oncul_s(S2), oncul_s(S2, 4), neden_s], 15, tavan=4),
}

SU = S1 + S2 + [("“fire station” itfaiye binasıdır.", True, ""), ("“next to” uzağında demektir.", False, "yanında demektir"), ("Müzeye kitap ödünç almak için gideriz.", False, "eski eser ve sanat görmek için")]
UB = [("We went to the ___ to see dinosaur bones.", "museum"), ("My mother went to the bank ___ open an account.", "to"), ("The bakery is ___ the bank and the pharmacy.", "between"),
      ("I went to the ___ to catch the 9 o'clock train.", "train station"), ("You should go to the ___ to report the lost wallet.", "police station"), ("We went to the shopping mall to ___ new clothes.", "buy"),
      ("The firefighters are at the ___ now.", "fire station"), ("Why did they go to the stadium? — ___ watch the final match.", "To")]
U = {
 'kolay': uret([tn(PB, "Which place means “{t}”?", 'pbU'), ny_s, neden_s, dogru_s(SU, DS("Public buildings")), bs(UB, ["museum", "to", "between", "train station", "police station", "buy", "fire station", "To", "for", "library"], 'ub')], 20, tavan=4),
 'zor': uret([amac_s, kv(PB, "What does “{k}” mean?", 'pbkU'), bs(UB, ["museum", "to", "between", "train station", "police station", "buy", "fire station", "To", "for", "library"], 'ub'), oncul_s(SU, 3), neden_s, ny_s], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4), dogru_s(SU, YS("Public buildings"), yanlis=True), amac_s, kv([(y, x) for x, y in NY], "What can you do at the {k}?", 'nykU'), kv(PB, "“{k}” — Türkçesi nedir?", 'pbkU2')], 20, tavan=5),
}
