# 5. sınıf İngilizce · Unit 6: Life in the World
K = {}

# ---------------- K1 Food types and countable/uncountable nouns ----------------
SAY = {"Countable (sayılabilen)": ["egg", "apple", "tomato", "lemon", "potato", "banana", "carrot", "onion", "orange", "biscuit"],
       "Uncountable (sayılamayan)": ["flour", "milk", "sugar", "water", "salt", "butter", "rice", "oil", "cheese", "honey", "bread"]}
def say_s(R):
    g = R.choice(list(SAY)); x = R.choice(SAY[g])
    d = "How many" if g.startswith("Count") else "How much"
    nesne = (x + "es" if x.endswith("o") else x + "s") if d == "How many" else x
    return q(f"___ {nesne} do we need for the recipe?", d, ["How much" if d == "How many" else "How many", "How long", "How old"], f"{x} → {g}. Sayılabilen → How many; sayılamayan → How much.")
V1 = [("flour", "un"), ("butter", "tereyağı"), ("beans", "fasulye"), ("garlic", "sarımsak"), ("dairy", "süt ürünleri"), ("nuts", "kuruyemiş"), ("fresh", "taze"), ("home-made", "ev yapımı"),
      ("healthy", "sağlıklı"), ("fatty", "yağlı"), ("delicious", "lezzetli"), ("honey", "bal"), ("pepper", "biber"), ("bowl", "kâse")]
FIIL = [("boil", "kaynatmak"), ("mix", "karıştırmak"), ("cut", "kesmek"), ("add", "eklemek"), ("bake", "fırında pişirmek"), ("wash", "yıkamak"), ("heat", "ısıtmak"), ("mash", "ezmek"),
        ("slice", "dilimlemek"), ("taste", "tadına bakmak"), ("pour", "dökmek"), ("peel", "soymak")]
TARIF = [("___ the water until it is very hot and bubbles.", "Boil"), ("___ the eggs, flour and sugar in a bowl.", "Mix"), ("___ the potatoes and remove the skin.", "Peel"),
         ("___ the cake in the oven for 30 minutes.", "Bake"), ("___ the bread into thin pieces.", "Slice"), ("___ a little salt to the soup.", "Add"), ("___ the vegetables with clean water.", "Wash"),
         ("___ the milk into a glass.", "Pour")]
def tarif_s(R):
    c, d = R.choice(TARIF)
    return q(c, d, sec(R, d, [x for _, x in TARIF if x != d]), f"{d} = {dict(FIIL)[d.lower()]}.")
HG = [("I", "have"), ("You", "have"), ("He", "has"), ("She", "has"), ("We", "have"), ("They", "have"), ("My mother", "has"), ("The chef", "has"), ("My friends", "have"), ("Kerem", "has")]
HGN = ["a big bowl", "some eggs", "a new recipe", "fresh bread", "a red apron", "two lemons"]
def hg_s(R):
    o, h = R.choice(HG); n = R.choice(HGN)
    return q(f"{o} ___ got {n}.", h, ["has" if h == "have" else "have", "is", "are"], f"{o} → {h} got. (he/she/it ve tekil isim → has got)")
S1 = [("“flour” sayılamayan bir isimdir.", True, ""), ("“egg” sayılamayan bir isimdir.", False, "sayılabilen bir isimdir: two eggs"), ("Sayılamayan isimlerle “How much” kullanılır.", True, ""),
      ("“milks” doğru bir kullanımdır.", False, "sayılamayan isimler çoğul eki almaz"), ("“boil” kaynatmak demektir.", True, ""), ("“She have got a bowl.” doğrudur.", False, "doğrusu She has got"),
      ("“fresh” taze demektir.", True, ""), ("“How many apples?” doğru bir sorudur.", True, ""), ("“butter” peynir demektir.", False, "tereyağı demektir"), ("“bake” fırında pişirmek demektir.", True, "")]
K1_K = L([
 ("Which one is a dairy product?", "cheese", ["apple", "rice", "carrot"], "Peynir süt ürünüdür."),
 ("We need ___ to make bread. (un)", "flour", ["sugar", "honey", "garlic"], "flour = un."),
 ("Which one is healthy?", "fresh fruit", ["chips", "fizzy drinks", "fatty burgers"], "Taze meyve sağlıklıdır."),
])
K1_Z = L([
 ("Which sentence is grammatically correct?", "How much sugar do you want in your tea?", ["How many sugar do you want in your tea?", "How much sugars do you want in your tea?", "How many sugars do you want in your tea?"], "sugar sayılamaz → How much sugar."),
 ("Have you got any salt? — Yes, I ___.", "have", ["has", "do", "am"], "Have you got…? → Yes, I have."),
 ("Which one is a cooking verb?", "boil", ["fresh", "bowl", "flour"], "boil (kaynatmak) bir fiildir."),
])
K1_C = L([
 ("Recipe – Menemen: “First, ___ the tomatoes and peppers. Then, ___ them in a pan with oil. Finally, ___ the eggs and mix.” Boşluklara sırasıyla ne gelir?", "cut / heat / add", ["add / cut / heat", "heat / add / cut", "boil / bake / slice"], "Önce doğra, sonra tavada ısıt, en son yumurtayı ekle."),
 ("Find the mistake: “We need three eggs, two cups of flours and some milk.”", "flours → flour olmalı", ["eggs → egg olmalı", "milk → milks olmalı", "cups → cup olmalı"], "flour sayılamaz; çoğul eki almaz."),
 ("Mum: “How ___ tomatoes and how ___ cheese do we need?” Boşluklara sırasıyla ne gelir?", "many / much", ["much / many", "many / many", "much / much"], "tomatoes sayılabilen → many; cheese sayılamayan → much."),
])
K[1] = {
 'kolay': uret(K1_K + [say_s, grup_s(SAY, ["“{x}” sayılabilen mi, sayılamayan mı?"], "{x} → {g}.", ekstra=["Fiil (verb)", "Sıfat (adjective)"]), kelime_tr(V1, bol=(0, 7)), dogru_s(S1, DS("Food"))], 15, tavan=3),
 'zor': uret(K1_Z + [say_s, hg_s, tarif_s, kelime_en(V1, bol=(7, None)), kavram_s(FIIL, ["“{k}” fiilinin anlamı hangisidir?"]), dogru_s(S1, YS("Countable and uncountable"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K1_C + [tarif_s, hg_s, grup_hangi_s(SAY, ["Which one is {g}?"]), oncul_s(S1), oncul_s(S1, 4)], 15, tavan=3),
}

# ---------------- K2 Ordering in a restaurant ----------------
MENU = {"Starter (başlangıç)": ["lentil soup", "salad", "tomato soup", "olive plate"], "Main dish (ana yemek)": ["grilled fish", "kebab", "rice with chicken", "pizza", "köfte"],
        "Dessert (tatlı)": ["baklava", "ice cream", "rice pudding", "chocolate cake", "künefe"], "Drink (içecek)": ["ayran", "orange juice", "lemonade", "mineral water"]}
KIM = {"Waiter (garson)": ["What would you like?", "Are you ready to order?", "Anything to drink?", "Here is your bill.", "Would you like a dessert?"],
       "Customer (müşteri)": ["I'd like a kebab, please.", "Can I have the bill, please?", "Can I pay by card?", "A glass of water, please.", "I'd like to book a table for two."]}
V2 = [("menu", "yemek listesi"), ("waiter", "garson"), ("chef", "aşçıbaşı"), ("bill", "hesap"), ("dessert", "tatlı"), ("main dish", "ana yemek"), ("starter", "başlangıç"),
      ("order", "sipariş (vermek)"), ("book a table", "masa ayırtmak"), ("pay in cash", "nakit ödemek"), ("tip", "bahşiş"), ("napkin", "peçete")]
CAN = [("___ I have the menu, please?", "Can"), ("I ___ like a glass of lemonade, please.", "'d"), ("___ I pay by card? — Yes, of course.", "Can"), ("What ___ you like for dessert?", "would"),
       ("___ you ready to order?", "Are"), ("I'd ___ the tomato soup, please.", "like")]
def can_s(R):
    c, d = R.choice(CAN)
    yan = {"Can": ["Do", "Am", "Does"], "'d": ["'m", "'s", "do"], "would": ["do", "are", "can"], "Are": ["Is", "Do", "Can"], "like": ["likes", "liking", "to likes"]}[d]
    return q(c, d, yan, f"Restoran kalıbı: {c.replace('___', d)}")
S2 = [("“Can I …?” kibarca izin istemek için kullanılır.", True, ""), ("Hesabı aşçı (chef) öder.", False, "hesabı müşteri öder"), ("“I'd like” = I would like.", True, ""),
      ("Baklava bir ana yemektir.", False, "tatlıdır (dessert)"), ("“book a table” masa ayırtmak demektir.", True, ""), ("“the bill” hesap demektir.", True, ""),
      ("“What would you like?” sorusunu genellikle müşteri sorar.", False, "garson sorar"), ("Ayran bir içecektir.", True, ""), ("“pay in cash” nakit ödemek demektir.", True, ""),
      ("Soup is usually a dessert.", False, "çorba başlangıçtır")]
K2_K = L([
 ("Which one is a drink?", "ayran", ["kebab", "salad", "baklava"], "Ayran bir içecektir."),
 ("Who cooks the food in a restaurant?", "the chef", ["the waiter", "the customer", "the cashier"], "Aşçıbaşı yemek yapar."),
 ("“Hesap” İngilizcede nedir?", "bill", ["menu", "tip", "order"], "bill = hesap."),
])
K2_Z = L([
 ("Waiter: “Anything to drink?” Customer: “___”", "A glass of orange juice, please.", ["Yes, I'm a waiter.", "The bill is ready.", "I'm cooking now."], "İçecek sorusuna içecek sipariş edilir."),
 ("Which sentence is polite?", "Can I have some water, please?", ["Give me water!", "Water now!", "I want water, quick!"], "Can I …, please? kibar bir ricadır."),
 ("Customer: “Can I pay in cash?” Waiter: “___”", "Yes, of course.", ["Yes, I can cook.", "No, I'm not hungry.", "The menu, please."], "İzin cevabı: Yes, of course. / Sorry, you can't."),
])
K2_C = L([
 ("Put the dialogue in order: (a) “I'd like the grilled fish, please.” (b) “Are you ready to order?” (c) “Can I have the bill, please?” (d) “Here you are. Enjoy your meal!”", "b – a – d – c", ["a – b – c – d", "c – a – b – d", "b – c – a – d"], "Garson sorar → müşteri sipariş verir → yemek gelir → hesap istenir."),
 ("Menu: Lentil soup ₺80, Kebab ₺250, Baklava ₺120, Ayran ₺30. Zeynep orders a soup, a kebab and an ayran. How much is her bill?", "₺360", ["₺330", "₺480", "₺450"], "80 + 250 + 30 = 360 TL."),
 ("Find the mistake: “Waiter: What would you like? Customer: I like a pizza, please.”", "I like → I'd like olmalı", ["would → will olmalı", "pizza → pizzas olmalı", "What → Where olmalı"], "Sipariş verirken I'd like (istiyorum) kullanılır."),
])
K[2] = {
 'kolay': uret(K2_K + [grup_s(MENU, ["“{x}” menünün hangi bölümünde yer alır?"], "{x} → {g}."), kelime_tr(V2, bol=(0, 6)), dogru_s(S2, DS("Restaurant"))], 15, tavan=4),
 'zor': uret(K2_Z + [can_s, grup_s(KIM, ["“{x}” Bu cümleyi kim söyler?"], "{x} → {g}.", ekstra=["Chef (aşçı)", "Doctor (doktor)"]), kelime_en(V2, bol=(6, None)), grup_hangi_s(MENU, ["Which one is a {g}?"]), dogru_s(S2, YS("Ordering in a restaurant"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [can_s, grup_hangi_s(KIM, ["Which sentence does the {g} NOT say?"], degil=True), oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([
   ("Künefe and rice pudding are ___.", "desserts", ["drinks", "starters", "vegetables"], "Künefe ve sütlaç tatlıdır."),
   ("“Taze” İngilizcede nedir?", "fresh", ["fatty", "frozen", "fried"], "fresh = taze."),
   ("How ___ eggs are there in the fridge?", "many", ["much", "long", "old"], "eggs sayılabilir → many."),
   ("Who brings the food to your table?", "the waiter", ["the chef", "the farmer", "the teacher"], "Garson yemeği getirir."),
   ("Which one is uncountable?", "water", ["apple", "egg", "banana"], "water sayılamaz."),
   ("She ___ got a big kitchen.", "has", ["have", "is", "are"], "She → has got."),
   ("“Mix the eggs.” ne demektir?", "Yumurtaları karıştır.", ["Yumurtaları kaynat.", "Yumurtaları kes.", "Yumurtaları pişir."], "mix = karıştırmak."),
   ("Which one is a main dish?", "grilled fish", ["ice cream", "lemonade", "baklava"], "Izgara balık ana yemektir."),
   ("___ I sit here, please? — Yes, of course.", "Can", ["Do", "Am", "Does"], "Can I …? kibar izin isteme."),
   ("“Peçete” İngilizcede nedir?", "napkin", ["bill", "menu", "plate"], "napkin = peçete."),
   ("How ___ honey do you want?", "much", ["many", "old", "far"], "honey sayılamaz → much."),
   ("We ___ got some lemons.", "have", ["has", "is", "are"], "We → have got."),
   ("Which one is a fruit?", "orange", ["garlic", "flour", "butter"], "orange bir meyvedir."),
 ]) + [say_s, tarif_s, dogru_s(SU, DS("Life in the world"))], 20, tavan=3),
 'zor': uret(L([
   ("Which question is NOT correct?", "How many milk do you drink?", ["How much milk do you drink?", "How many apples do you eat?", "How much water do you need?"], "milk sayılamaz → How much milk."),
   ("Waiter: “Would you like a dessert?” Customer: “___”", "Yes, I'd like some rice pudding, please.", ["Yes, I'd like the bill.", "No, I'm the chef.", "Yes, I'm ready to cook."], "Tatlı sorusuna tatlı istenir."),
   ("___ the potatoes into small pieces with a knife.", "Cut", ["Boil", "Pour", "Taste"], "Bıçakla kesilir."),
   ("Has your brother got a recipe book? — No, he ___.", "hasn't", ["haven't", "doesn't", "isn't"], "Has he got…? → No, he hasn't."),
   ("Which word does NOT belong to the group? (soup, salad, kebab, napkin)", "napkin", ["soup", "salad", "kebab"], "napkin bir yiyecek değildir."),
   ("Customer: “Can I have the bill, please?” Bu cümle ne zaman söylenir?", "Yemek bittikten sonra ödeme yapmak için", ["Restorana girer girmez", "Sipariş vermeden önce", "Yemek pişirirken"], "Hesap en sonda istenir."),
   ("Which one is a dairy product?", "yoghurt", ["beans", "garlic", "nuts"], "yoğurt süt ürünüdür."),
   ("“Delicious” anlamına gelen başka bir kelime hangisidir?", "tasty", ["fatty", "fresh", "salty"], "delicious = tasty (lezzetli)."),
   ("I'd like ___ glass of water, please.", "a", ["an", "some a", "many"], "a glass of water."),
   ("Which sentence is correct?", "There is some cheese and there are some eggs.", ["There are some cheese and there is some eggs.", "There is some cheeses and there are some egg.", "There are some cheese and there are some egg."], "cheese → is; eggs → are."),
 ]) + [hg_s, can_s, grup_s(KIM, ["“{x}” Who says this?"], "{x} → {g}.", ekstra=["Chef (aşçı)", "Farmer (çiftçi)"]), dogru_s(SU, YS("Life in the world"), yanlis=True)], 20, tavan=3),
 'cokzor': uret(L([
   ("Recipe – Pancakes: “___ two eggs and a cup of milk. ___ some flour and mix. ___ the pan and cook.” Boşluklara sırasıyla ne gelir?", "Mix / Add / Heat", ["Heat / Mix / Add", "Add / Heat / Mix", "Bake / Slice / Peel"], "Önce yumurta ve süt karıştırılır, un eklenir, tava ısıtılır."),
   ("Menu: Tomato soup ₺70, Pizza ₺220, Ice cream ₺90, Lemonade ₺50. Can orders a pizza, an ice cream and a lemonade. He pays with ₺400. How much change does he get?", "₺40", ["₺60", "₺30", "₺90"], "220 + 90 + 50 = 360; 400 − 360 = 40 TL."),
   ("Find the mistake: “How much tomatoes do we need for the salad?”", "much → many olmalı", ["tomatoes → tomato olmalı", "need → needs olmalı", "for → of olmalı"], "tomatoes sayılabilen → How many."),
   ("Which dialogue is correct?", "— Are you ready to order? — Yes, I'd like the lentil soup, please.", ["— Are you ready to order? — Yes, I like soup every day.", "— Do you ready to order? — Yes, I'd like soup.", "— Are you ready to order? — Yes, the bill is here."], "Sipariş sorusu → I'd like …"),
   ("A customer says: “I'd like to book a table for four people at 8 p.m.” What does the customer want?", "Saat 20.00 için dört kişilik masa ayırtmak", ["Dört tatlı sipariş etmek", "Hesabı dörde bölmek", "Saat 4'te yemek yemek"], "book a table = masa ayırtmak."),
   ("Which group contains only uncountable nouns?", "rice, butter, honey", ["egg, rice, apple", "onion, salt, lemon", "carrot, potato, milk"], "rice, butter, honey sayılamaz."),
   ("Ali has got some bread but he hasn't got any cheese. Which is true?", "Ali needs to buy cheese for his sandwich.", ["Ali needs to buy bread.", "Ali has got a lot of cheese.", "Ali hasn't got any bread."], "Peyniri yok → peynir almalı."),
   ("Which sentence is in the correct order of a recipe?", "Wash the vegetables, cut them, then cook them.", ["Cook the vegetables, then wash them, then cut them.", "Eat the vegetables, then wash them.", "Cut the vegetables, then buy them."], "Önce yıka, sonra doğra, sonra pişir."),
   ("Waiter: “Sorry, we haven't got any fish today.” Customer: “Then ___”", "I'd like the chicken, please.", ["I'd like the fish, please.", "Yes, the fish is delicious.", "Can I have more fish?"], "Balık yoksa başka yemek istenir."),
   ("“A chef cooks; a waiter serves; a customer ___.”", "orders and pays", ["cooks and serves", "washes the dishes", "writes the menu"], "Müşteri sipariş verir ve öder."),
 ]) + [say_s, oncul_s(SU), oncul_s(SU, 4)], 20, tavan=3),
}
