# 7. sınıf İngilizce · Unit 10: Planets
# K1 Comparing planets · K2 Space discoveries and past events
K = {}

# ---------------- K1 ----------------
PL = [("Mercury", "the smallest planet and the closest to the Sun"), ("Venus", "the hottest planet"), ("Earth", "the only planet with known life"), ("Mars", "the Red Planet"),
      ("Jupiter", "the largest planet"), ("Saturn", "the planet with beautiful, bright rings"), ("Uranus", "the planet that spins on its side"), ("Neptune", "the farthest planet from the Sun")]
UZUN.update({'colourful', 'famous', 'dangerous'})
SF = ['large', 'small', 'hot', 'cold', 'big', 'far', 'close', 'bright', 'heavy', 'dark', 'cool', 'beautiful', 'dangerous', 'old']
def sup_s(R):
    a = R.choice(SF)
    if ('sp', a) in KUL: raise Atla
    KUL.add(('sp', a)); d = sup(a)
    yan = sorted({'the ' + w if not w.startswith('the') else w for w in comp_yanlis(a)} | {'the most ' + a if not d.startswith('the most') else 'the ' + a + 'est', comp(a)} - {d})
    return q(f"What is the superlative form of “{a}”?", d, sec(R, d, yan), f"{a} → {comp(a)} → {d}.")
def cmp_s(R):
    a = R.choice(SF)
    if ('cp', a) in KUL: raise Atla
    KUL.add(('cp', a)); c = comp(a)
    return q(f"What is the comparative form of “{a}”?", c, sec(R, c, comp_yanlis(a)), f"{a} → {c} than.")
VD = [("Mercury", 58, 167), ("Venus", 108, 464), ("Earth", 150, 15), ("Mars", 228, -65), ("Jupiter", 778, -110), ("Saturn", 1430, -140)]
def tab_s(R):
    xs = R.sample(VD, 3); tip = R.choice(['far', 'hot', 'close', 'cold']); key = ('tb', tuple(sorted(x[0] for x in xs)), tip)
    if key in KUL: raise Atla
    KUL.add(key)
    tab = "<table class='t'><tr><th>Planet</th><th>Distance from the Sun (million km)</th><th>Average temperature (°C)</th></tr>" + "".join(f"<tr><td>{n}</td><td>{d}</td><td>{t}</td></tr>" for n, d, t in xs) + "</table>"
    f = {'far': (lambda x: x[1], max, "the farthest from the Sun"), 'close': (lambda x: x[1], min, "the closest to the Sun"), 'hot': (lambda x: x[2], max, "the hottest"), 'cold': (lambda x: x[2], min, "the coldest")}[tip]
    d = f[1](xs, key=f[0])[0]
    return q(f"{tab}According to the table, which planet is {f[2]}?", d, [x[0] for x in xs if x[0] != d] + [R.choice([x[0] for x in VD if x not in xs])], "Tablodaki değerler karşılaştırılır.")
CS = [("Jupiter is ___ than Saturn.", "larger"), ("Uranus is ___ than Saturn.", "cooler"), ("Venus is ___ hottest planet in our Solar System.", "the"), ("Neptune is ___ from the Sun than Uranus.", "farther"),
      ("Mercury is the ___ planet. It is even smaller than some moons.", "smallest"), ("Mars is smaller ___ Earth.", "than"), ("Saturn's rings are the most ___ in the Solar System.", "beautiful"),
      ("Earth is the ___ planet with liquid water on its surface.", "only")]
S1 = [("Jüpiter en büyük gezegendir.", True, ""), ("Merkür Güneş'e en uzak gezegendir.", False, "en yakın"), ("Venüs en sıcak gezegendir.", True, ""), ("Mars'a Kızıl Gezegen denir.", True, ""),
      ("“big → the biggest” doğrudur.", True, ""), ("“hot → the hotest” doğrudur.", False, "the hottest"), ("Superlative yapılarda “the” kullanılır.", True, ""), ("“far → the farthest” doğrudur.", True, ""),
      ("Neptün Güneş'e en yakın gezegendir.", False, "en uzak"), ("“beautiful → the beautifulest” doğrudur.", False, "the most beautiful")]
K1_K = L([("Which planet is the largest?", "Jupiter", ["Mercury", "Mars", "Earth"], "Jupiter is the largest planet.")])
K1_C = L([("Read: “Planet X is bigger than Planet Y, but it is smaller than Planet Z. Planet Y is the closest to its star.” Which one is correct?", "Planet Z is the biggest of the three.", ["Planet Y is the biggest.", "Planet X is the smallest.", "Planet Z is the closest to its star."], "Z > X > Y."),
          ("Find the mistake: “Jupiter is the most large planet and it is more bigger than Earth.”", "the most large → the largest; more bigger → bigger olmalı", ["Jupiter → Jupiters olmalı", "planet → planets olmalı", "than → then olmalı"], "Kısa sıfatlar -er/-est alır.")])
K[1] = {
 'kolay': uret(K1_K + [tn(PL, "Which planet is “{t}”?", 'pl', bol=(0, 5)), cmp_s, sup_s, dogru_s(S1, DS("Planets"))], 15, tavan=4),
 'zor': uret([tab_s, sup_s, bs(CS, ["larger", "cooler", "the", "farther", "smallest", "than", "beautiful", "only", "a", "then"], 'cs', "Karşılaştırma: -er / more … than; en üstünlük: the -est / the most …"), tn(PL, "Which planet is known as “{t}”?", 'pl2', bol=(5, None)), dogru_s(S1, YS("Planets"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tab_s, oncul_s(S1), oncul_s(S1, 4), bs(CS, ["larger", "cooler", "the", "farther", "smallest", "than", "beautiful", "only", "a", "then"], 'cs'), cmp_s], 15, tavan=3),
}

# ---------------- K2 ----------------
V2 = [("astronaut", "astronot"), ("spacecraft", "uzay aracı"), ("rocket", "roket"), ("telescope", "teleskop"), ("discover", "keşfetmek"), ("explore", "keşfe çıkmak, araştırmak"), ("orbit", "yörünge"),
      ("surface", "yüzey"), ("gravity", "yer çekimi"), ("satellite", "uydu"), ("launch", "fırlatmak"), ("galaxy", "galaksi"), ("evidence", "kanıt"), ("mission", "görev")]
EV = [(1930, "Scientists discovered Pluto."), (1957, "The first satellite, Sputnik 1, went into space."), (1961, "Yuri Gagarin travelled into space."), (1969, "Neil Armstrong walked on the Moon."),
      (1990, "The Hubble Space Telescope began to work."), (2003, "The Mars Exploration Mission began."), (2024, "Türkiye's first astronaut Alper Gezeravcı went to the International Space Station.")]
def ev_s(R):
    y, e = R.choice(_bos(EV, lambda x: ('ev', x[0]))); KUL.add(('ev', y))
    return q(f"When did this happen? “{e}”", f"In {y}.", sec(R, f"In {y}.", [f"In {x}." for x, _ in EV if x != y]), f"{e} ({y})")
def evs_s(R):
    xs = R.sample(EV, 4); key = ('evs', tuple(sorted(x[0] for x in xs)))
    if key in KUL: raise Atla
    KUL.add(key); r = ['a', 'b', 'c', 'd']; et = {x[0]: r[i] for i, x in enumerate(xs)}
    govde = "<br>".join(f"{et[y]}) {e}" for y, e in xs); d = " – ".join(et[y] for y, _ in sorted(xs))
    from itertools import permutations
    yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
    return q(f"{govde}<br>Put these events in chronological order (from the earliest to the latest).", d, R.sample(yan, 3), " → ".join(f"{y}" for y, _ in sorted(xs)) + ".")
PQ = [("When ___ scientists discover Pluto? — In 1930.", "did"), ("In 1969, Neil Armstrong ___ on the Moon.", "walked"), ("They ___ evidence of water on Mars.", "discovered"),
      ("Is there ___ water on the surface of Mars? — Yes, there is some ice.", "any"), ("Astronauts ___ a lot of training before they go into space.", "need"), ("The rocket ___ into space last week.", "went"),
      ("Scientists use a ___ to look at distant stars.", "telescope"), ("There ___ no air on the Moon.", "is"), ("Galileo ___ the moons of Jupiter in 1610.", "saw"), ("___ there any life on Venus? — No, there isn't.", "Is")]
S2 = [("“astronaut” astronot demektir.", True, ""), ("Neil Armstrong 1969'da Ay'da yürüdü.", True, ""), ("“discover” fiilinin geçmiş hâli “discovered”dır.", True, ""),
      ("“go” fiilinin geçmiş hâli “goed”dir.", False, "went"), ("“telescope” mikroskop demektir.", False, "teleskop demektir"), ("“When did …?” geçmişteki zamanı sorar.", True, ""),
      ("“satellite” uydu demektir.", True, ""), ("Ay'da hava (atmosfer) vardır ve nefes alınabilir.", False, "nefes alınacak hava yoktur"), ("“gravity” yer çekimi demektir.", True, ""), ("“Did they discovered water?” doğrudur.", False, "Did they discover…?")]
K2_K = L([("Which word means “uydu”?", "satellite", ["rocket", "galaxy", "orbit"], "satellite = uydu.")])
K2_C = L([("Read: “In 2024, Alper Gezeravcı became the first Turkish astronaut. He travelled to the International Space Station and did 13 experiments there.” Which is NOT true?", "He was the second Turkish astronaut.", ["He went to the International Space Station.", "He did experiments.", "He travelled in 2024."], "He became the first Turkish astronaut."),
          ("Find the mistake: “When did Yuri Gagarin travelled into space? — He travel in 1961.”", "travelled → travel; travel → travelled olmalı", ["When → Where olmalı", "into → onto olmalı", "1961 → 1969 olmalı"], "Did + yalın fiil; olumlu geçmiş: travelled.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 7)), kelime_en(V2, bol=(0, 7)), ev_s, dogru_s(S2, DS("Space"))], 15, tavan=3),
 'zor': uret([evs_s, bs(PQ, ["did", "walked", "discovered", "any", "need", "went", "telescope", "is", "saw", "Is", "some", "was"], 'pq', "Geçmiş: did + yalın fiil; olumlu: -ed / düzensiz; There is/Is there any …?"), kelime_tr(V2, bol=(7, None)), dogru_s(S2, YS("Space"), yanlis=True), ev_s], 15, tavan=3),
 'cokzor': uret(K2_C + [evs_s, bs(PQ, ["did", "walked", "discovered", "any", "need", "went", "telescope", "is", "saw", "Is", "some", "was"], 'pq'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(7, None))], 15, tavan=3),
}

SU = S1 + S2 + [("Satürn halkalarıyla ünlüdür.", True, ""), ("“launch” iniş yapmak demektir.", False, "fırlatmak demektir"), ("Dünya, yaşam olduğu bilinen tek gezegendir.", True, "")]
UB = [("Saturn is ___ than Earth. About nine Earths can fit across it.", "bigger"), ("The first satellite ___ into space in 1957.", "went"), ("Mars is ___ than Earth. The average temperature there is -65 °C.", "colder"),
      ("Astronauts float in the space station because there is very little ___.", "gravity"), ("Mercury is ___ planet to the Sun.", "the closest"), ("Scientists ___ a new rocket next year. They are preparing it now.", "will launch"),
      ("___ did the Hubble Space Telescope start to work? — In 1990.", "When"), ("The Milky Way is our ___.", "galaxy")]
U = {
 'kolay': uret([tn(PL, "Which planet is “{t}”?", 'plU'), tn(V2, "Which word means “{t}”?", 'v2U'), cmp_s, ev_s, dogru_s(SU, DS("Planets")), bs(UB, ["bigger", "went", "colder", "gravity", "the closest", "will launch", "When", "galaxy", "more big", "goed"], 'ub')], 20, tavan=4),
 'zor': uret([tab_s, evs_s, sup_s, kv(V2, "What does “{k}” mean?", 'v2kU'), bs(UB, ["bigger", "went", "colder", "gravity", "the closest", "will launch", "When", "galaxy", "more big", "goed"], 'ub'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([tab_s, evs_s, oncul_s(SU, 4), dogru_s(SU, YS("Planets"), yanlis=True), kv(PL, "Which description fits “{k}”?", 'plkU'), sup_s], 20, tavan=4),
}
