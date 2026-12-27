# 7. sınıf İngilizce · Unit 5: Television
# K1 TV programs and preferences · K2 Routines and past experiences about TV
K = {}

# ---------------- K1 ----------------
TV = [("news", "haberler"), ("documentary", "belgesel"), ("talk show", "sohbet programı"), ("reality show", "gerçeklik şovu"), ("soap opera", "pembe dizi"), ("quiz show", "yarışma programı"),
      ("cartoon", "çizgi film"), ("sitcom", "durum komedisi"), ("weather forecast", "hava durumu"), ("sports program", "spor programı"), ("cooking show", "yemek programı"), ("talent show", "yetenek yarışması")]
TT = [("A program that gives information about nature, animals or history", "documentary"), ("A funny series about the same characters in daily situations", "sitcom"),
      ("A program in which people answer questions to win prizes", "quiz show"), ("A program that tells us about today's important events", "news"), ("A long-running drama series about people's lives and problems", "soap opera"),
      ("An animated program usually for children", "cartoon"), ("A program in which a presenter talks to famous guests", "talk show"), ("A program that tells us if it will rain or be sunny tomorrow", "weather forecast"),
      ("A program in which people show their singing or dancing skills", "talent show"), ("A program that shows how to prepare meals", "cooking show")]
def tt_s(R):
    t, d = R.choice(_bos(TT, lambda x: ('tt', x[0]))); KUL.add(('tt', t))
    return q(f"“{t}.” What type of TV program is this?", d, sec(R, d, [y for _, y in TT if y != d]), f"{t} → {d}.")
SIF = {"positive opinion (olumlu fikir)": ["exciting", "interesting", "educational", "entertaining", "informative", "amazing", "fantastic"],
       "negative opinion (olumsuz fikir)": ["boring", "awful", "silly", "terrible", "violent", "annoying", "dull"]}
PR = [("I prefer documentaries ___ soap operas.", "to"), ("My favourite TV program ___ a quiz show.", "is"), ("I ___ reality shows are pretty boring.", "think"), ("I can't ___ watching the news. I find it depressing.", "stand"),
      ("I really ___ cartoons. They are funny.", "like"), ("She is ___ about talk shows. She watches them every day.", "crazy"), ("I don't ___ about sports programs. They are OK.", "mind"),
      ("In my ___, documentaries are more educational than sitcoms.", "opinion"), ("He ___ watching quiz shows to watching cartoons.", "prefers"), ("What ___ you think about soap operas? — I think they are silly.", "do")]
S1 = [("“documentary” belgesel demektir.", True, ""), ("“I prefer A to B.” A'yı B'ye tercih ederim demektir.", True, ""), ("“boring” olumlu bir fikir bildirir.", False, "olumsuzdur"),
      ("“quiz show” yarışma programıdır.", True, ""), ("“soap opera” sabun reklamıdır.", False, "pembe dizidir"), ("“I can't stand …” hiç dayanamam demektir.", True, ""), ("“educational” eğitici demektir.", True, ""),
      ("“I prefer cartoons than news.” doğrudur.", False, "prefer A to B"), ("“In my opinion” bana göre demektir.", True, ""), ("“weather forecast” hava durumu demektir.", True, "")]
K1_K = L([("Which word means “çizgi film”?", "cartoon", ["sitcom", "news", "talk show"], "cartoon = çizgi film.")])
K1_C = L([("Read: “Kaan watches documentaries every evening because he finds them informative. He can't stand reality shows, but he doesn't mind sitcoms.” Which is true?", "Kaan hates reality shows.", ["Kaan loves reality shows.", "Kaan hates sitcoms.", "Kaan never watches documentaries."], "can't stand = hiç sevmemek, dayanamamak."),
          ("Find the mistake: “I prefer watching cartoons than watching the news because they are entertaining.”", "than → to olmalı", ["because → but olmalı", "watching → watch olmalı", "they → it olmalı"], "prefer A to B.")])
K[1] = {
 'kolay': uret(K1_K + [kelime_tr(TV, bol=(0, 7)), kelime_en(TV, bol=(0, 7)), gs(SIF, "“{x}” shows a …", ekstra=["time expression", "TV channel name"]), dogru_s(S1, DS("TV programs"))], 15, tavan=3),
 'zor': uret([tt_s, bs(PR, ["to", "is", "think", "stand", "like", "crazy", "mind", "opinion", "prefers", "do", "than", "does"], 'pr', "Tercih: prefer A to B; fikir: I think…, In my opinion…; can't stand = dayanamamak."), kelime_tr(TV, bol=(7, None)), gh(SIF, "Which adjective is a “{g}”?"), dogru_s(S1, YS("TV programs"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tt_s, bs(PR, ["to", "is", "think", "stand", "like", "crazy", "mind", "opinion", "prefers", "do", "than", "does"], 'pr'), oncul_s(S1), oncul_s(S1, 4), kelime_en(TV, bol=(7, None)), gh(SIF, "Which adjective is NOT a “{g}”?", degil=True)], 15, tavan=3),
}

# ---------------- K2 ----------------
V2 = [("channel", "kanal"), ("remote control", "kumanda"), ("episode", "bölüm"), ("series", "dizi"), ("audience", "izleyici"), ("broadcast", "yayınlamak"), ("presenter", "sunucu"), ("advertisement", "reklam"),
      ("live", "canlı (yayın)"), ("screen", "ekran"), ("schedule", "yayın akışı"), ("viewer", "seyirci")]
PT = [("Did you watch the match last night? — Yes, I ___. It was exciting!", "did"), ("What ___ you watch yesterday? — I watched a documentary about whales.", "did"), ("I ___ the news yesterday because I was busy.", "didn't watch"),
      ("Last night my sister ___ a cooking show.", "watched"), ("___ the film interesting? — Yes, it was.", "Was"), ("The final episode ___ boring. I didn't like it.", "was"), ("I ___ watch TV on weekdays. I only watch it at weekends.", "never"),
      ("We usually watch quiz shows ___ the evening.", "in"), ("My grandfather watches the news ___ 8 o'clock.", "at"), ("My favourite series ___ on Channel 5 every Friday.", "starts")]
def zaman_s(R):
    z = R.choice([("every evening", "watches", "geniş zaman"), ("last night", "watched", "geçmiş zaman"), ("yesterday", "watched", "geçmiş zaman"), ("on Sundays", "watches", "geniş zaman"),
                  ("two days ago", "watched", "geçmiş zaman"), ("every weekend", "watches", "geniş zaman"), ("last Saturday", "watched", "geçmiş zaman"), ("usually", "watches", "geniş zaman")])
    o = R.choice(["My brother", "Elif", "My mother", "Our teacher"]); p = R.choice(["a documentary", "the news", "a talent show", "cartoons", "a sitcom"])
    if ('zm', z[0], o) in KUL: raise Atla
    KUL.add(('zm', z[0], o))
    c = f"{o} ___ {p} {z[0]}." if z[0] != "usually" else f"{o} usually ___ {p}."
    return q(c, z[1], ["watch", "is watching", "watches" if z[1] == "watched" else "watched"], f"“{z[0]}” → {z[2]}: {z[1]}.")
S2 = [("“Did you watch …?” sorusuna “Yes, I did.” ile cevap verilir.", True, ""), ("“episode” bölüm demektir.", True, ""), ("“I didn't watched it.” doğrudur.", False, "didn't watch"),
      ("“remote control” kumanda demektir.", True, ""), ("“last night” geniş zamanla kullanılır.", False, "geçmiş zamanla kullanılır"), ("“every evening” rutin bildirir.", True, ""),
      ("“presenter” sunucu demektir.", True, ""), ("“audience” reklam demektir.", False, "izleyici demektir"), ("“live broadcast” canlı yayın demektir.", True, ""), ("“She watch TV every day.” doğrudur.", False, "she watches")]
K2_K = L([("Which word means “kumanda”?", "remote control", ["channel", "screen", "episode"], "remote control = kumanda.")])
K2_C = L([("Read: “Last Sunday, Ece watched a talent show. She usually watches cartoons, but that day her brother had the remote control. She didn't like the show.” Why did Ece watch a talent show?", "Because her brother had the remote control.", ["Because she always watches talent shows.", "Because she liked it very much.", "Because there were no cartoons on TV."], "Metinde sebep açıktır."),
          ("Find the mistake: “Did you watched the final episode yesterday? — Yes, I watched.”", "watched → watch; Yes, I did olmalı", ["yesterday → tomorrow olmalı", "episode → episodes olmalı", "Did → Do olmalı"], "Did + yalın fiil; kısa cevap Yes, I did.")])
K[2] = {
 'kolay': uret(K2_K + [kelime_tr(V2, bol=(0, 6)), kelime_en(V2, bol=(0, 6)), zaman_s, dogru_s(S2, DS("TV routines"))], 15, tavan=4),
 'zor': uret([zaman_s, bs(PT, ["did", "didn't watch", "watched", "Was", "was", "never", "in", "at", "starts", "Did", "on", "watch"], 'pt', "Geçmiş: did/didn't + yalın fiil; rutin: geniş zaman."), kelime_tr(V2, bol=(6, None)), dogru_s(S2, YS("TV routines"), yanlis=True), tt_s], 15, tavan=3),
 'cokzor': uret(K2_C + [bs(PT, ["did", "didn't watch", "watched", "Was", "was", "never", "in", "at", "starts", "Did", "on", "watch"], 'pt'), oncul_s(S2), oncul_s(S2, 4), kelime_en(V2, bol=(6, None)), zaman_s], 15, tavan=3),
}

SU = S1 + S2
UB = [("I think documentaries are very ___. I learn a lot from them.", "educational"), ("He can't stand ___. He thinks they are silly.", "soap operas"), ("___ you watch the quiz show last night?", "Did"),
      ("My favourite ___ is “The Kitchen”. The chef cooks delicious meals.", "cooking show"), ("I prefer sitcoms ___ dramas because they are funny.", "to"), ("The ___ of the talk show was very friendly.", "presenter"),
      ("Last week the channel ___ the football match live.", "broadcast"), ("I don't like ___ during films. They are too long.", "advertisements")]
U = {
 'kolay': uret([tn(TV, "Which program means “{t}”?", 'tvU'), tn(V2, "Which word means “{t}”?", 'v2U'), zaman_s, gs(SIF, "“{x}” is a …", 'sfU', ekstra=["time expression", "TV channel name"]), dogru_s(SU, DS("Television")), bs(UB, ["educational", "soap operas", "Did", "cooking show", "to", "presenter", "broadcast", "advertisements", "boring", "Do"], 'ub')], 20, tavan=4),
 'zor': uret([tt_s, zaman_s, kv(TV, "What does “{k}” mean?", 'tvkU'), bs(UB, ["educational", "soap operas", "Did", "cooking show", "to", "presenter", "broadcast", "advertisements", "boring", "Do"], 'ub'), oncul_s(SU, 3), gh(SIF, "Which one is a “{g}”?", ad='sfUg')], 20, tavan=4),
 'cokzor': uret([oncul_s(SU, 4), dogru_s(SU, YS("Television"), yanlis=True), gh(SIF, "Which one is NOT a “{g}”?", degil=True, ad='sfUd'), kv(V2, "“{k}” — Türkçesi nedir?", 'v2kU'), zaman_s, kv([(y, x) for x, y in TT], "Which description best fits a “{k}”?", 'ttkU')], 20, tavan=4),
}
