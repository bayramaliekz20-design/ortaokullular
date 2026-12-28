# 8. sınıf İngilizce · Unit 9: Science
K = {}
V1 = [("invent", "icat etmek"), ("invention", "icat"), ("inventor", "mucit"), ("discover", "keşfetmek"), ("discovery", "keşif"), ("scientist", "bilim insanı"),
      ("experiment", "deney"), ("laboratory", "laboratuvar"), ("microscope", "mikroskop"), ("research", "araştırma"), ("technology", "teknoloji"), ("theory", "kuram"), ("electricity", "elektrik"), ("vaccine", "aşı")]
SC = [("Alexander Graham Bell", "invented the telephone"), ("Thomas Edison", "invented the light bulb"), ("Marie Curie", "discovered radium and polonium"), ("Isaac Newton", "discovered the law of gravity"),
      ("Aziz Sancar", "won the Nobel Prize for his research on DNA repair"), ("Cahit Arf", "is famous for his work in mathematics"), ("Alexander Fleming", "discovered penicillin"), ("Ali Kuşçu", "worked on astronomy in the 15th century"),
      ("The Wright brothers", "built and flew the first successful aeroplane"), ("Al-Jazari", "designed early robots and water clocks")]
def sc_s(R):
    k, t = R.choice(_bos(SC, lambda x: ('sc', x[0]))); KUL.add(('sc', k))
    return q(f"Who ___ ? (“{t}”)", k, sec(R, k, [x for x, _ in SC if x != k]), f"{k} {t}.")
G1 = {"invention (icat)": ["the telephone", "the light bulb", "the aeroplane", "the computer", "the printing press"], "discovery (keşif)": ["penicillin", "gravity", "radium", "DNA's structure", "electricity's nature"]}
S1 = [("“invent” icat etmek, “discover” keşfetmek demektir.", True, ""), ("Telefonu Thomas Edison icat etmiştir.", False, "Alexander Graham Bell icat etmiştir"), ("Aziz Sancar Nobel Kimya Ödülü almıştır.", True, ""),
      ("Penisilini Alexander Fleming keşfetmiştir.", True, ""), ("“laboratory” deney demektir.", False, "laboratuvar demektir"), ("Marie Curie radyumu keşfetmiştir.", True, ""),
      ("“inventor” mucit demektir.", True, ""), ("Yer çekimini Albert Einstein keşfetmiştir.", False, "Isaac Newton'la ilişkilendirilir"), ("“experiment” deney demektir.", True, "")]
B1 = [("Edison ___ the light bulb in 1879.", "invented"), ("Fleming ___ penicillin by accident in 1928.", "discovered"), ("Scientists do ___ in laboratories.", "experiments"), ("We can see very small things with a ___.", "microscope"),
      ("The telephone is a great ___.", "invention"), ("Aziz Sancar is a famous Turkish ___.", "scientist"), ("She is doing ___ on renewable energy.", "research"), ("Smartphones are a product of modern ___.", "technology"),
      ("The ___ helps protect people against diseases.", "vaccine"), ("An ___ is a person who creates new things.", "inventor")]
H1 = ["invented", "discovered", "experiments", "microscope", "invention", "scientist", "research", "technology", "vaccine", "inventor", "invent", "discovery"]
K[1] = ik(V1, G1, S1, B1, H1, 'sc', "Bilim, buluşlar ve bilim insanları", ekstra=["a sport"], ekk=[sc_s], ekz=[sc_s], ekc=[sc_s],
  gq=("“{x}” is a/an …", "Which one is a/an “{g}”?", "Which one is NOT a/an “{g}”?"))
V2 = [("at the moment", "şu anda"), ("right now", "şu an"), ("now", "şimdi"), ("yesterday", "dün"), ("last week", "geçen hafta"), ("ago", "önce"),
      ("in 1969", "1969'da"), ("currently", "hâlihazırda"), ("Look!", "Bak!"), ("Listen!", "Dinle!"), ("was/were + V-ing", "geçmişte devam eden eylem"), ("am/is/are + V-ing", "şu anda devam eden eylem")]
TM = [("Look! The scientist ___ (mix) the liquids now.", "is mixing", "now → Present Continuous"), ("Edison ___ (invent) the light bulb in 1879.", "invented", "in 1879 → Simple Past"),
      ("We ___ (do) an experiment at the moment.", "are doing", "at the moment → Present Continuous"), ("Neil Armstrong ___ (walk) on the Moon in 1969.", "walked", "1969 → Simple Past"),
      ("Listen! The robot ___ (talk) to the students.", "is talking", "Listen! → Present Continuous"), ("Fleming ___ (discover) penicillin in 1928.", "discovered", "1928 → Simple Past"),
      ("My sister ___ (study) for her science exam right now.", "is studying", "right now → Present Continuous"), ("The Wright brothers ___ (fly) the first aeroplane in 1903.", "flew", "1903 → Simple Past"),
      ("I ___ (watch) a documentary about space last night.", "watched", "last night → Simple Past"), ("The students ___ (look) through the microscope now.", "are looking", "now → Present Continuous"),
      ("Marie Curie ___ (win) two Nobel Prizes.", "won", "geçmişte tamamlanmış olay → Simple Past"), ("Ali ___ (build) a model rocket at the moment.", "is building", "at the moment → Present Continuous")]
def tm_s(R):
    i = R.randrange(len(TM))
    if ('tm', i) in KUL: raise Atla
    KUL.add(('tm', i)); s, d, a = TM[i]; v = s.split("(")[1].split(")")[0]
    yan = sorted({f"is {ing(v)}", f"are {ing(v)}", past(v), f"was {ing(v)}", v, s3(v)} - {d})
    return q(s, d, R.sample(yan, 3), f"{a}: {d}.")
G2 = {"Present Continuous time expression": ["now", "at the moment", "right now", "Look!", "Listen!"], "Simple Past time expression": ["yesterday", "last year", "two days ago", "in 1923", "last night"]}
S2 = [("Şu anda devam eden eylemler için Present Continuous kullanılır.", True, ""), ("“yesterday” Present Continuous ile kullanılır.", False, "Simple Past ile kullanılır"), ("“invent” fiilinin geçmiş hâli “invented”dır.", True, ""),
      ("“Look! He is building a robot.” şu anda devam eden bir eylemdir.", True, ""), ("“She is discover a new star.” doğrudur.", False, "is discovering olmalı"), ("“ago” geçmiş zaman ifadesidir.", True, ""),
      ("“fly” fiilinin geçmiş hâli “flew”dur.", True, ""), ("“They are invented the computer in 1940.” doğrudur.", False, "Simple Past: invented"), ("“at the moment” şu anda demektir.", True, "")]
B2 = [("Neil Armstrong walked on the Moon ___ 1969.", "in"), ("Fleming discovered penicillin almost a hundred years ___.", "ago"), ("I ___ watching a science programme at the moment.", "am"),
      ("They ___ testing the new robot right now.", "are"), ("We visited the science museum ___ week.", "last"), ("Look! The volcano model ___ erupting!", "is"),
      ("Edison ___ thousands of experiments before he invented the light bulb.", "did"), ("___ you see the solar eclipse yesterday?", "Did"), ("My father ___ reading an article about Mars now.", "is"), ("She ___ to the planetarium two days ago.", "went")]
K[2] = ik(V2, G2, S2, B2, ["in", "ago", "am", "are", "last", "is", "did", "Did", "went", "goes", "on", "before", "Do"], 'tm', "Present Continuous ve Simple Past", ekstra=["Future time expression"], ekk=[tm_s], ekz=[tm_s], ekc=[tm_s],
  KC=[("Which sentence is CORRECT?", "Look! The scientists are launching a rocket now.", ["Look! The scientists launched a rocket now.", "The scientists are launching a rocket yesterday.", "The scientists launch a rocket two years ago."], "now → Present Continuous."),
      ("Read: “Right now, Elif is working in the lab. Last year, she discovered a new type of bacteria.”<br>Which is TRUE?", "Elif's discovery happened in the past.", ["Elif is discovering bacteria right now.", "Elif worked in the lab only last year.", "Elif is going to discover bacteria."], "Last year → geçmiş; right now → şu an.")])
SU = S1 + S2
UB = [("Bell ___ the telephone in 1876.", "invented"), ("Look! The students ___ an experiment.", "are doing"), ("We use a ___ to see cells.", "microscope"), ("Newton ___ the law of gravity.", "discovered"),
      ("Scientists work in a ___.", "laboratory"), ("The teacher ___ explaining the theory at the moment.", "is"), ("Who was the ___ of the light bulb?", "inventor"), ("Penicillin was a very important ___.", "discovery")]
U = iu([(V1, G1, None), (V2, G2, None)], SU, "Science", UB, ["invented", "are doing", "microscope", "discovered", "laboratory", "is", "inventor", "discovery", "did", "invent", "are"], ek=[tm_s, sc_s])
