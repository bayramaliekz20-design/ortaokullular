# 8. sınıf İngilizce · Unit 7: Tourism
K = {}
V1 = [("sightseeing", "gezip görme"), ("landmark", "simge yapı"), ("souvenir", "hediyelik eşya"), ("accommodation", "konaklama"), ("guided tour", "rehberli tur"), ("tourist attraction", "turistik yer"),
      ("historical site", "tarihî alan"), ("passport", "pasaport"), ("luggage", "bagaj"), ("reservation", "rezervasyon"), ("abroad", "yurt dışı"), ("destination", "varış yeri, gidilecek yer"), ("itinerary", "gezi planı"), ("hostel", "pansiyon, hostel")]
G1 = {"type of accommodation (konaklama türü)": ["hotel", "hostel", "campsite", "guesthouse", "apartment"], "holiday activity (tatil etkinliği)": ["sightseeing", "buying souvenirs", "taking photos", "going on a guided tour", "visiting museums"],
      "travel document or item (seyahat belgesi/eşyası)": ["passport", "ticket", "visa", "luggage", "map"]}
S1 = [("“souvenir” hediyelik eşya demektir.", True, ""), ("“accommodation” ulaşım demektir.", False, "konaklama demektir"), ("“abroad” yurt dışı demektir.", True, ""),
      ("Yurt dışına çıkarken pasaport gereklidir.", True, ""), ("“landmark” bir konaklama türüdür.", False, "simge yapı demektir"), ("Kapadokya balon turlarıyla ünlüdür.", True, ""),
      ("“guided tour” rehberli tur demektir.", True, ""), ("“luggage” bilet demektir.", False, "bagaj demektir"), ("“make a reservation” rezervasyon yapmak demektir.", True, ""), ("Efes Antik Kenti bir tarihî alandır.", True, "")]
B1 = [("Don't forget your ___ when you travel abroad.", "passport"), ("We bought some ___ for our friends in the Grand Bazaar.", "souvenirs"), ("The Galata Tower is a famous ___ in Istanbul.", "landmark"),
      ("We made a hotel ___ two months ago.", "reservation"), ("Our ___ was very heavy, so we took a taxi.", "luggage"), ("The guide showed us the old city on a ___ tour.", "guided"),
      ("Ephesus is an important ___ site in Izmir.", "historical"), ("We stayed in a cheap ___ near the beach.", "hostel"), ("Antalya is a popular holiday ___ for tourists.", "destination"), ("We went ___ and visited all the famous museums.", "sightseeing")]
H1 = ["passport", "souvenirs", "landmark", "reservation", "luggage", "guided", "historical", "hostel", "destination", "sightseeing", "ticket", "modern", "shopping"]
K[1] = ik(V1, G1, S1, B1, H1, 'tr', "Turistik yerler ve tatil kelimeleri", ekstra=["a school subject"],
  KC=[("Read: “Lara wants to see old buildings, learn about history and stay in a cheap place.”<br>Which plan is the best for her?", "visiting Ephesus and staying in a hostel", ["going skiing and staying in a luxury hotel", "sunbathing all day on a cruise ship", "shopping in a modern mall and staying in a five-star hotel"], "Tarih + ucuz konaklama.")])
V3 = [("go", "went", "gone"), ("see", "saw", "seen"), ("visit", "visited", "visited"), ("eat", "ate", "eaten"), ("be", "was/were", "been"), ("fly", "flew", "flown"), ("travel", "travelled", "travelled"),
      ("take", "took", "taken"), ("swim", "swam", "swum"), ("buy", "bought", "bought"), ("try", "tried", "tried"), ("ride", "rode", "ridden"), ("write", "wrote", "written"), ("climb", "climbed", "climbed")]
def v3_s(R):
    v, p2, p3 = R.choice(_bos(V3, lambda x: ('v3', x[0]))); KUL.add(('v3', v))
    yan = sorted({v + 'ed', v, v + 'en', p2 if p2 != p3 else v + 'ing', v + 's'} - {p3})
    return q(f"Have you ever ___ ({v})?", p3, R.sample(yan, 3), f"Present Perfect: have/has + V3. {v} → {p3}.")
V2 = [("ever", "hiç (soru)"), ("never", "hiç (olumsuz anlamda)"), ("already", "çoktan, zaten"), ("yet", "henüz (olumsuz/soru)"), ("just", "az önce"), ("experience", "deneyim"),
      ("have been to", "-e gitmiş olmak"), ("Have you ever …?", "Hiç … yaptın mı?"), ("so far", "şimdiye kadar"), ("once", "bir kez"), ("twice", "iki kez"), ("several times", "birkaç kez")]
G2 = {"Present Perfect sentence": ["I have visited Rome twice.", "She has never eaten sushi.", "Have you ever flown in a balloon?", "We have already booked the hotel."],
      "Simple Past sentence": ["I visited Rome last year.", "She ate sushi yesterday.", "Did you fly to London in 2023?", "We booked the hotel two weeks ago."]}
S2 = [("Present Perfect “have/has + V3” ile kurulur.", True, ""), ("“Have you ever been to Mardin?” bir deneyim sorar.", True, ""), ("“She have visited Paris.” doğrudur.", False, "She has visited olmalı"),
      ("“yet” genellikle olumsuz ve soru cümlelerinde kullanılır.", True, ""), ("Belirli bir geçmiş zaman (yesterday, last year) ile Present Perfect kullanılır.", False, "Simple Past kullanılır"), ("“I have never seen snow.” hiç kar görmedim demektir.", True, ""),
      ("“go” fiilinin V3 hâli “gone”dur.", True, ""), ("“I have went to Bodrum.” doğrudur.", False, "have gone/been olmalı"), ("“already” olumlu cümlelerde çoktan anlamı verir.", True, ""), ("“eat” fiilinin V3 hâli “eaten”dir.", True, "")]
B2 = [("Have you ___ been to Cappadocia?", "ever"), ("I have ___ seen the sea. I want to see it one day.", "never"), ("She ___ visited the Topkapı Palace twice.", "has"), ("We have ___ bought the tickets. We can go now.", "already"),
      ("They haven't packed their bags ___.", "yet"), ("She has lived in Ankara ___ 2015.", "since"), ("My parents ___ travelled to many countries.", "have"), ("I have been to Konya ___ times.", "three"),
      ("He has ___ the famous Galata Tower.", "seen"), ("Have you ever ___ Turkish delight?", "tried")]
H2 = ["ever", "never", "has", "already", "yet", "since", "have", "three", "seen", "tried", "saw", "did", "was", "try"]
D2 = [("A: Have you ever been to Pamukkale?<br>B: ___", "Yes, I have. I went there last summer."), ("A: Has Ali visited the museum yet?<br>B: ___", "No, he hasn't. He's going to visit it tomorrow."),
      ("A: Have you ever tried a hot air balloon ride?<br>B: ___", "No, I haven't, but I'd love to."), ("A: How many times have you been abroad?<br>B: ___", "I've been abroad twice."), ("A: Have they booked the hotel?<br>B: ___", "Yes, they've already booked it.")]
K[2] = ik(V2, G2, S2, B2, H2, 'pp', "Present Perfect ile deneyimler", D=D2, ekstra=["Future sentence"], ekk=[v3_s], ekz=[v3_s], ekc=[v3_s],
  KC=[("Which one is CORRECT?", "I have visited Antalya, but I haven't visited Kaş yet.", ["I have visited Antalya last year.", "I visited Antalya yet.", "I has visited Antalya twice."], "Belirli zaman → Simple Past; yet → olumsuz Present Perfect.")])
SU = S1 + S2
UB = [("Don't forget your ___! You can't travel abroad without it.", "passport"), ("Have you ___ eaten baklava?", "ever"), ("We bought some ___ from the market in Safranbolu.", "souvenirs"), ("She has ___ been to Erzurum. She wants to go there one day.", "never"),
      ("I have ___ finished packing. I'm ready!", "already"), ("He ___ visited Göbeklitepe twice.", "has"), ("We stayed in a lovely ___ near the old town.", "hotel"), ("They haven't arrived ___.", "yet")]
U = iu([(V1, G1, None), (V2, G2, D2)], SU, "Tourism", UB, ["passport", "ever", "souvenirs", "never", "already", "has", "hotel", "yet", "have", "ticket", "did"], ek=[v3_s])
