# 8. sınıf İngilizce · Unit 10: Natural Forces
K = {}
V1 = [("earthquake", "deprem"), ("flood", "sel"), ("landslide", "heyelan"), ("avalanche", "çığ"), ("drought", "kuraklık"), ("tsunami", "tsunami (dev dalga)"),
      ("hurricane", "kasırga"), ("wildfire", "orman yangını"), ("volcanic eruption", "volkanik patlama"), ("natural disaster", "doğal afet"), ("emergency kit", "acil durum çantası"), ("survive", "hayatta kalmak"), ("destroy", "yok etmek"), ("rescue", "kurtarmak")]
G1 = {"disaster related to water (su ile ilgili afet)": ["flood", "tsunami", "avalanche", "storm surge"], "disaster related to the ground (yer ile ilgili afet)": ["earthquake", "landslide", "volcanic eruption", "sinkhole"],
      "disaster related to weather or fire (hava/ateş ile ilgili afet)": ["hurricane", "drought", "wildfire", "tornado"]}
S1 = [("“earthquake” deprem demektir.", True, ""), ("“drought” sel demektir.", False, "kuraklık demektir"), ("Bir acil durum çantasında su, el feneri ve ilk yardım malzemesi bulunmalıdır.", True, ""),
      ("Deprem sırasında asansör kullanmak güvenlidir.", False, "asansör kullanılmamalıdır"), ("“avalanche” çığ demektir.", True, ""), ("“Drop, cover and hold on.” deprem sırasında yapılacakları anlatır.", True, ""),
      ("“rescue” kurtarmak demektir.", True, ""), ("“wildfire” sel demektir.", False, "orman yangını demektir"), ("Türkiye bir deprem ülkesidir.", True, ""), ("“survive” hayatta kalmak demektir.", True, "")]
B1 = [("During an ___, drop, cover and hold on.", "earthquake"), ("Heavy rain caused a ___ in the city. The streets were full of water.", "flood"), ("We should prepare an emergency ___ with water and a torch.", "kit"),
      ("There was no rain for months. The ___ damaged the crops.", "drought"), ("The ___ team saved the people under the building.", "rescue"), ("A huge ___ of snow came down the mountain.", "avalanche"),
      ("The ___ burned thousands of trees in the forest.", "wildfire"), ("A strong earthquake under the sea can cause a ___.", "tsunami"), ("People ___ the earthquake thanks to strong buildings.", "survived"), ("The storm ___ many houses near the coast.", "destroyed")]
H1 = ["earthquake", "flood", "kit", "drought", "rescue", "avalanche", "wildfire", "tsunami", "survived", "destroyed", "bag", "rain", "built"]
K[1] = ik(V1, G1, S1, B1, H1, 'nd', "Doğal afetler", ekstra=["a hobby"],
  KC=[("Read: “Stay away from windows. Get under a strong table. Don't use the lift. After the shaking stops, go to an open area.”<br>These tips are for …", "an earthquake", ["a drought", "a heat wave", "a hurricane at sea"], "Masanın altına girmek, asansörü kullanmamak → deprem.")])
V2 = [("will", "-ecek (tahmin)"), ("so", "bu yüzden"), ("because", "çünkü"), ("if", "eğer"), ("cause", "neden olmak"), ("result", "sonuç"),
      ("prediction", "tahmin"), ("probably", "muhtemelen"), ("in the future", "gelecekte"), ("global warming", "küresel ısınma"), ("melt", "erimek"), ("sea level", "deniz seviyesi")]
G2 = {"cause (sebep) — because": ["because it rained heavily", "because the buildings were weak", "because the temperatures are rising", "because people cut down the trees"],
      "result (sonuç) — so": ["so the roads were flooded", "so many houses collapsed", "so the glaciers are melting", "so landslides happened"]}
SO = [("It rained for three days, ___ the river flooded.", "so"), ("The houses collapsed ___ they were not strong.", "because"), ("___ we cut down the forests, there will be more floods.", "If"),
      ("The ice is melting ___ the Earth is getting warmer.", "because"), ("There was no rain, ___ the plants died.", "so"), ("If sea levels rise, many cities ___ be under water.", "will"),
      ("___ you live near a volcano, you should have an emergency plan.", "If"), ("The earthquake was very strong, ___ many buildings were damaged.", "so"), ("People left the town ___ a wildfire was coming.", "because"),
      ("I think there ___ be more droughts in the future.", "will"), ("If we plant more trees, the air ___ be cleaner.", "will"), ("Schools closed ___ the snowstorm was very dangerous.", "because")]
S2 = [("“because” sebep bildirir.", True, ""), ("“so” sebep bildirir.", False, "sonuç bildirir"), ("Gelecek tahminlerinde “will” kullanılabilir.", True, ""),
      ("“If it rains, we will stay at home.” bir koşul cümlesidir.", True, ""), ("“If it will rain, we stay at home.” doğrudur.", False, "If it rains, we will stay olmalı"), ("“probably” muhtemelen demektir.", True, ""),
      ("“global warming” küresel ısınma demektir.", True, ""), ("“I think it wills snow tomorrow.” doğrudur.", False, "it will snow olmalı"), ("“so” iki cümleyi sebep-sonuç ilişkisiyle bağlar.", True, "")]
K[2] = ik(V2, G2, S2, SO, ["so", "because", "If", "will", "but", "won", "Although", "Unless"], 'cs', "Tahmin ve sebep-sonuç: will, so, because, if", ekstra=["a time expression"],
  gq=("“…{x}” is a …", "Which one shows “{g}”?", "Which one does NOT show “{g}”?"),
  KC=[("Combine: “The temperatures are rising. The glaciers are melting.”", "The glaciers are melting because the temperatures are rising.", ["The temperatures are rising because the glaciers are melting.", "The glaciers are melting so the temperatures are rising.", "If the glaciers melt, the temperatures will rise."], "Sebep: sıcaklık artışı; sonuç: buzulların erimesi.")])
SU = S1 + S2
UB = [("During an earthquake, stay away ___ windows.", "from"), ("It didn't rain for a long time, ___ there was a drought.", "so"), ("The bridge fell down ___ the flood was very strong.", "because"), ("___ global warming continues, sea levels will rise.", "If"),
      ("The firefighters ___ the family from the fire.", "rescued"), ("We should keep an emergency ___ at home.", "kit"), ("Scientists say there ___ be more storms in the future.", "will"), ("A ___ is a very big wave after an earthquake under the sea.", "tsunami")]
U = iu([(V1, G1, None), (V2, G2, None)], SU, "Natural forces", UB, ["from", "so", "because", "If", "rescued", "kit", "will", "tsunami", "to", "but", "bag"])
