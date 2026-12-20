"""8. sınıf İngilizce ünite 1-5 kaynak dosyalarını üretir (icerik/g8-ing/uN.json)."""
import json, os
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(f'{kok}/icerik/g8-ing', exist_ok=True)

def tablo(bas, *sat):
    h = "<table class='t'><tr>" + ''.join(f'<th>{b}</th>' for b in bas) + '</tr>'
    for s in sat: h += '<tr>' + ''.join(f'<td>{x}</td>' for x in s) + '</tr>'
    return h + '</table>'

def mc(s, o, d, c): return {'s': s, 'o': o, 'd': d, 'c': c}
def dy(s, v, c): return {'s': s, 'dy': v, 'c': c}
def ka(s, d, c): return {'s': s, 'd': d, 'c': c}
def ex(s, adim, cevap, o=None):
    e = {'s': s}
    if o: e['o'] = o
    e['adim'] = adim; e['cevap'] = cevap; return e
def kaydet(u):
    json.dump(u, open(f"{kok}/icerik/g8-ing/u{u['no']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------- Ünite 1: Friendship ----------------
kaydet({'no': 1, 'ad': 'Friendship', 'saat': 12,
 'ciktilar': ['E8.1.L1', 'E8.1.SI1', 'E8.1.SP1', 'E8.1.R1', 'E8.1.W1'],
 'konular': [
  {'no': 1, 'ad': 'Davet etme, kabul ve reddetme', 'ciktilar': ['E8.1.L1 Kısa konuşmalarda davet kabul ve reddetme ifadelerini anlar', 'E8.1.SI1 Davet eder, daveti kabul eder veya reddeder'],
   'anlatim': [
    {'b': 'Davet etme (Inviting)', 'h': '<p>Bir arkadaşımızı bir etkinliğe çağırırken kibar kalıplar kullanırız:</p>' + tablo(['Kalıp', 'Örnek'],
      ['Would you like to …?', 'Would you like to come to my birthday party?'], ['Do you want to …?', 'Do you want to go to the cinema?'],
      ["Let's …", "Let's play football after school."], ['How about / What about + V-ing?', 'How about going to the park?'], ['Are you free on …?', 'Are you free on Saturday?'])},
    {'b': 'Kabul etme (Accepting)', 'h': tablo(['İfade', 'Anlamı'], ['Sure! / Of course!', 'Tabii ki!'], ["That sounds great / fun!", 'Kulağa harika geliyor!'], ["I'd love to.", 'Çok isterim.'], ['Why not?', 'Neden olmasın?'], ["Yes, I'm in!", 'Ben de varım!'])},
    {'b': 'Reddetme ve özür (Refusing)', 'h': '<p>Reddederken genellikle önce özür dileriz, sonra bir <b>sebep (excuse)</b> söyleriz:</p>' + tablo(['İfade', 'Sebep örneği'],
      ["Sorry, I can't. I have to study for my exam.", 'Sınava çalışmam gerekiyor'], ["I'd love to, but I'm busy.", 'Meşgulüm'], ["Unfortunately, I have other plans.", 'Başka planım var'], ["Maybe another time.", 'Belki başka zaman']) +
      "<p class='not'>İpucu: <b>I'd love to, but …</b> yapısında <i>but</i>'tan sonra mutlaka bir bahane gelir; bu cümle reddetmedir.</p>"}],
   'ornekler': [
    ex('Ali: "Would you like to come to my party on Friday?" Ayşe: "I\'d love to, but I have a piano lesson." Ayşe daveti kabul etmiş midir?', ["\"I'd love to\" tek başına kabul anlamı taşır", "Ancak ardından \"but\" ve bir sebep geliyor: piyano dersi", 'Bu yapı kibar bir reddetmedir'], 'Hayır, kibarca reddetmiştir.'),
    ex('Boşluğa uygun ifadeyi yazınız: "____ going to the museum on Sunday?" "That sounds fun!"', ['Boşluktan sonra V-ing (going) var', 'V-ing alan öneri kalıpları: How about / What about', 'Cevap kabul anlamında, yani öneri yapılmış'], 'How about (What about)')],
   'test': [
    mc('Which one is an <b>invitation</b>?', ['I have to do my homework.', 'Would you like to join us for dinner?', 'Sorry, I am busy.', 'That sounds great!'], 1, '"Would you like to …?" davet kalıbıdır.'),
    mc('"Do you want to play basketball tomorrow?" — Which answer <b>accepts</b> the invitation?', ["Sorry, I can't.", "I'd love to, but I'm ill.", 'Sure, why not?', 'Maybe another time.'], 2, '"Sure, why not?" kabul ifadesidir; diğerleri reddetmedir.'),
    mc('"Let\'s go skating this weekend." — "____ I have to visit my grandparents."', ['That sounds fun!', "Sorry, I can't.", 'Of course!', "Yes, I'm in!"], 1, 'Arkasından gelen bahane reddi gösterir: "Sorry, I can\'t."'),
    dy('"I\'d love to, but I have a dentist appointment." cümlesi daveti kabul etmektedir.', False, '"but" sonrası bahane geldiği için reddetmedir.'),
    mc('"____ about watching a film tonight?"', ['How', 'Would', 'Let\'s', 'Do'], 0, '"How about + V-ing" öneri kalıbıdır.'),
    ka('Boşluğu tek kelimeyle tamamlayınız: "Would you like ____ come to my house?"', ['to'], '"Would you like" fiilden önce "to" alır: would like to + V1.')]},
  {'no': 2, 'ad': 'Arkadaşlık: Kişilik ve özellikleri', 'ciktilar': ['E8.1.R1 Arkadaşlıkla ilgili kısa metinleri anlar', 'E8.1.W1 Arkadaşını tanıtan kısa bir metin yazar'],
   'anlatim': [
    {'b': 'İyi bir arkadaşın özellikleri', 'h': tablo(['Sıfat', 'Anlamı', 'Örnek'], ['honest', 'dürüst', 'She never tells lies. She is honest.'], ['reliable / trustworthy', 'güvenilir', 'I can tell him my secrets. He is trustworthy.'], ['supportive', 'destekleyici', 'She always helps me with my problems.'], ['generous', 'cömert', 'He shares everything with his friends.'], ['funny', 'komik', 'He tells jokes all the time.'], ['caring', 'ilgili, şefkatli', 'She always asks how I feel.'], ['selfish', 'bencil (olumsuz)', 'He only thinks about himself.'], ['rude', 'kaba (olumsuz)', 'She never says "please".'])},
    {'b': 'Arkadaşı tanıtma ve sebep bildirme', 'h': "<p>Birini anlatırken <b>because</b> (çünkü) ile sebep veririz:</p><ul><li><b>My best friend is Zeynep.</b> I like her <b>because</b> she is supportive.</li><li>We have a lot in common. We <b>both</b> like reading.</li><li>We have known each other <b>since</b> primary school.</li></ul><p>Faydalı ifadeler: <i>have a lot in common</i> (çok ortak yönü olmak), <i>get on well with</i> (iyi geçinmek), <i>keep a secret</i> (sır tutmak), <i>make friends</i> (arkadaş edinmek).</p>"}],
   'ornekler': [
    ex('"Mert always shares his lunch with his classmates." Mert\'i en iyi anlatan sıfat hangisidir?', ['"shares his lunch" = yiyeceğini paylaşır', 'Paylaşmayı seven kişi cömerttir', 'cömert = generous'], 'generous'),
    ex('"I like Elif ____ she always keeps my secrets." Boşluğa uygun bağlacı yazınız.', ['İkinci kısım ilk kısmın sebebini veriyor', 'Sebep bağlacı: because'], 'because')],
   'test': [
    mc('"She never tells lies." — She is ____.', ['rude', 'honest', 'selfish', 'lazy'], 1, 'Yalan söylemeyen kişi dürüsttür: honest.'),
    mc('Which one is a <b>negative</b> characteristic?', ['caring', 'supportive', 'selfish', 'reliable'], 2, '"selfish" (bencil) olumsuz bir özelliktir.'),
    mc('"We both like football and music. We have a lot in ____."', ['common', 'friend', 'same', 'like'], 0, '"have a lot in common" kalıbı: çok ortak yönümüz var.'),
    dy('"trustworthy" kelimesi "güvenilir" anlamına gelir.', True, 'trust (güven) + worthy (değer) → güvenilir.'),
    mc('"Can always makes me laugh." — Can is ____.', ['funny', 'generous', 'honest', 'rude'], 0, 'Güldüren kişi komiktir: funny.'),
    ka('"I ____ on well with my classmates." (iyi geçinmek) Boşluğa tek kelime yazınız.', ['get'], '"get on well with" = iyi geçinmek.')]}],
 'ornekler': [
  ex('Aşağıdaki diyaloğu sıraya koyunuz: (a) Great! See you at 3. (b) Are you free on Saturday afternoon? (c) Yes, I am. Why? (d) Would you like to go to the cinema with me?', ['Konuşma, karşı tarafın müsait olup olmadığını sorarak başlar: (b)', 'Cevap ve "neden?" sorusu: (c)', 'Davet yapılır: (d)', 'Kabulden sonra buluşma saati verilir: (a)'], 'b - c - d - a'),
  ex('Zeynep wants to refuse her friend\'s invitation politely. Write a suitable answer.', ['Önce teşekkür veya kibar başlangıç: "Thanks for inviting me"', 'Sonra reddetme: "but I can\'t"', 'Bir sebep ekle: "I have to study for my exam."'], "Thanks for inviting me, but I can't. I have to study for my exam.")],
 'test': [
  mc('"Would you like to come to my pyjama party?" — "____ I\'m going to visit my uncle."', ["Sure, I'd love to.", 'Sorry, I can\'t.', 'That sounds great!', 'Why not?'], 1, 'Arkasından gelen sebep reddi gösterir.'),
  mc('Which one is <b>NOT</b> an invitation?', ['Do you want to come over?', 'How about going to the beach?', "I'm sorry, I have other plans.", "Let's have a picnic."], 2, 'Bu cümle reddetme cümlesidir.'),
  mc('"My friend helps me when I have problems." — My friend is ____.', ['supportive', 'selfish', 'rude', 'boring'], 0, 'Sorunlarda yardım eden kişi destekleyicidir: supportive.'),
  mc('Ayşe: "Do you want to study together?" Burak: "____ That\'s a good idea."', ['Why not?', 'Unfortunately, no.', "I can't.", 'Maybe another time.'], 0, '"That\'s a good idea." kabul anlamında; "Why not?" uygundur.'),
  dy('"Maybe another time." ifadesi daveti kabul etmek için kullanılır.', False, 'Kibarca reddetme ifadesidir: belki başka zaman.'),
  mc('"A friend in need is a friend ____." (Dost kara günde belli olur.)', ['indeed', 'forever', 'always', 'together'], 0, 'İngilizce atasözü: "A friend in need is a friend indeed."'),
  mc('Read: "Hi Tom, I\'m having a party on Sunday at 4 p.m. Can you come? — Jack" What is the purpose of the note?', ['to refuse an invitation', 'to make an invitation', 'to apologize', 'to describe a friend'], 1, 'Jack, Tom\'u partiye davet ediyor.'),
  ka('"I\'d love ____, but I\'m busy." Boşluğa tek kelime yazınız.', ['to'], '"I\'d love to" kalıbı.')]})

# ---------------- Ünite 2: Teen Life ----------------
kaydet({'no': 2, 'ad': 'Teen Life', 'saat': 12,
 'ciktilar': ['E8.2.L1', 'E8.2.SI1', 'E8.2.SP1', 'E8.2.SP2', 'E8.2.R1', 'E8.2.W1'],
 'konular': [
  {'no': 1, 'ad': 'Tercihler: sevme, sevmeme', 'ciktilar': ['E8.2.SP1 Tercihlerini, sevdiklerini ve sevmediklerini ifade eder'],
   'anlatim': [
    {'b': 'Sevme derecesi', 'h': tablo(['İfade', 'Anlamı'], ['adore / love', 'bayılmak / çok sevmek'], ['like / enjoy / be fond of / be keen on', 'sevmek, hoşlanmak'], ["don't mind", 'fark etmez, sorun etmem'], ["don't like / dislike", 'sevmemek'], ["hate / can't stand", 'nefret etmek, dayanamamak']) +
      "<p class='not'>Bu fiillerden sonra fiil gelirse genellikle <b>V-ing</b> kullanılır: <i>I enjoy <b>reading</b>. She can't stand <b>waiting</b>. He is fond of <b>drawing</b>.</i></p>"},
    {'b': 'Tercih belirtme', 'h': '<ul><li><b>prefer A to B</b>: I prefer football <b>to</b> basketball.</li><li><b>prefer V-ing to V-ing</b>: I prefer reading <b>to</b> watching TV.</li><li><b>would rather + V1 + than + V1</b>: I would rather stay home <b>than</b> go out.</li></ul><p>Sebep vermek için: <i>because it is relaxing / exciting / boring …</i></p>'}],
   'ornekler': [
    ex('"Ece can\'t stand loud music." Ece yüksek sesli müzik hakkında ne düşünür?', ['"can\'t stand" = dayanamamak, nefret etmek', 'En olumsuz ifadelerden biridir'], 'Yüksek sesli müzikten nefret eder.'),
    ex('"I prefer swimming ____ running." Boşluğa ne gelmelidir?', ['prefer A to B kalıbı', 'Karşılaştırılan ikinci şeyden önce "to" gelir'], 'to')],
   'test': [
    mc('Which one shows the <b>strongest</b> liking?', ['like', "don't mind", 'adore', 'dislike'], 2, '"adore" bayılmak demektir, en güçlü sevme ifadesidir.'),
    mc('"I\'m keen on ____ photos."', ['take', 'taking', 'to take', 'took'], 1, '"be keen on" sonrası V-ing gelir.'),
    mc('"I would rather play chess ____ watch TV."', ['to', 'from', 'than', 'that'], 2, '"would rather … than …" kalıbı.'),
    dy('"I don\'t mind doing the dishes." cümlesi bulaşık yıkamaktan nefret ettiğini gösterir.', False, '"don\'t mind" = sorun etmem, fark etmez; nefret değil.'),
    mc('"Berk hates ____ up early on Sundays."', ['getting', 'gets', 'get up', 'got'], 0, '"hate" sonrası V-ing: getting.'),
    ka('"I prefer pizza ____ hamburgers." Boşluğa tek kelime yazınız.', ['to'], 'prefer A to B.')]},
  {'no': 2, 'ad': 'Günlük rutinler ve sıklık zarfları', 'ciktilar': ['E8.2.SP2 Günlük etkinliklerini basitçe anlatır', 'E8.2.W1 Gençlerin hayatı hakkında kısa bir yazı yazar'],
   'anlatim': [
    {'b': 'Sıklık zarfları (Adverbs of frequency)', 'h': tablo(['Zarf', 'Yaklaşık sıklık'], ['always', '%100'], ['usually', '%80-90'], ['often / frequently', '%60-70'], ['sometimes', '%40-50'], ['rarely / seldom', '%10-20'], ['never', '%0']) +
      "<p>Zarf <b>ana fiilden önce</b>, <b>am/is/are'dan sonra</b> gelir: <i>I <b>usually</b> get up at 7. She is <b>always</b> late.</i></p>"},
    {'b': 'Geniş zaman (Simple Present)', 'h': '<p>Alışkanlıklar ve rutinler için kullanılır. He/She/It ile fiile <b>-s/-es</b> eklenir.</p>' + tablo(['Olumlu', 'Olumsuz', 'Soru'], ['She watches TV.', "She doesn't watch TV.", 'Does she watch TV?'], ['They play games.', "They don't play games.", 'Do they play games?']) + '<p>Sıklık sorusu: <b>How often</b> do you go to the gym? — Twice a week.</p>'}],
   'ornekler': [
    ex('"Selin goes to the library on Monday, Wednesday and Friday." Bunu bir sıklık ifadesiyle yazınız.', ['Haftada 3 gün gidiyor', 'three times a week'], 'Selin goes to the library three times a week.'),
    ex('Kelimeleri sıraya koyunuz: late / is / never / he', ['Özne: he', 'be fiili: is', 'Sıklık zarfı be fiilinden sonra: never', 'late'], 'He is never late.')],
   'test': [
    mc('"I ____ go to school by bus. I take the bus every day."', ['never', 'always', 'rarely', 'seldom'], 1, '"every day" her zaman anlamındadır: always.'),
    mc('Which sentence is <b>correct</b>?', ['She always is happy.', 'She is always happy.', 'Always she is happy.', 'She is happy always is.'], 1, 'Sıklık zarfı "is"den sonra gelir.'),
    mc('"____ do you play computer games?" — "Every evening."', ['How much', 'How often', 'How many', 'How long'], 1, 'Sıklık sorusu "How often" ile sorulur.'),
    mc('"My brother ____ his teeth twice a day."', ['brush', 'brushes', 'brushing', 'is brush'], 1, 'He/She/It ile -es eklenir: brushes.'),
    dy('"rarely" kelimesi "sometimes" kelimesinden daha sık bir durumu anlatır.', False, 'rarely (nadiren) sometimes\'tan daha seyrektir.'),
    ka('"Does Ali hang out with friends?" sorusuna olumsuz kısa cevap veriniz: "No, he ____."', ["doesn't", 'does not'], 'Does ile sorulan soruya kısa cevap: No, he doesn\'t.')]}],
 'ornekler': [
  ex('Read: "Kerem is 14. He adores playing the guitar but he can\'t stand doing homework. He usually hangs out with friends at weekends." Kerem neyi sevmez?', ["\"can't stand\" = dayanamamak", 'ardından "doing homework" gelir'], 'Ödev yapmayı sevmez (nefret eder).'),
  ex('"I like rock music. My sister doesn\'t like it." cümlelerini "but" ile birleştiriniz.', ['İki zıt durum "but" ile bağlanır', 'İkinci cümledeki "it" yerine anlam korunur'], "I like rock music, but my sister doesn't like it.")],
 'test': [
  mc('"Teenagers ____ chatting online with friends."', ['enjoy', 'enjoys', 'enjoying', 'are enjoy'], 0, 'Çoğul özne (teenagers) ile fiil yalın: enjoy.'),
  mc('"I find shopping boring. I ____ it."', ['love', 'adore', 'dislike', 'am fond of'], 2, '"boring" diyen kişi sevmez: dislike.'),
  mc('"How often do you go to the cinema?"', ['At 8 p.m.', 'Once a month.', 'With my friends.', 'By bus.'], 1, 'Sıklık sorusuna sıklık cevabı: once a month.'),
  mc('"She ____ late for school." (hiçbir zaman)', ['is never', 'never is', 'never be', 'is not never'], 0, 'be fiilinden sonra zarf: is never.'),
  dy('"I would rather read a book than watch TV." cümlesine göre kişi kitap okumayı tercih eder.', True, 'would rather A than B → A tercih edilir.'),
  mc('Which one is an activity that teens <b>usually</b> do at weekends?', ['hang out with friends', 'go to work', 'pay bills', 'drive a car'], 0, 'Gençler hafta sonu arkadaşlarıyla takılır.'),
  mc('"Zehra is fond of ____ pictures."', ['draws', 'drawing', 'to drew', 'draw'], 1, '"be fond of" + V-ing.'),
  ka('"I go swimming on Tuesdays and Saturdays." → "I go swimming ____ a week." Boşluğa tek kelime yazınız.', ['twice'], 'Haftada iki kez: twice a week.')]})

# ---------------- Ünite 3: In the Kitchen ----------------
kaydet({'no': 3, 'ad': 'In the Kitchen', 'saat': 12,
 'ciktilar': ['E8.3.L1', 'E8.3.SI1', 'E8.3.SP1', 'E8.3.R1', 'E8.3.R2', 'E8.3.W1'],
 'konular': [
  {'no': 1, 'ad': 'Mutfak fiilleri ve malzemeler', 'ciktilar': ['E8.3.R2 Bilinmeyen kelimelerin anlamını bağlamdan tahmin eder'],
   'anlatim': [
    {'b': 'Mutfak fiilleri', 'h': tablo(['Fiil', 'Anlamı'], ['chop / slice', 'doğramak / dilimlemek'], ['peel', 'kabuğunu soymak'], ['grate', 'rendelemek'], ['mix / stir', 'karıştırmak'], ['boil', 'kaynatmak, haşlamak'], ['fry', 'kızartmak'], ['bake', 'fırında pişirmek'], ['pour', 'dökmek'], ['add', 'eklemek'], ['serve', 'servis etmek'])},
    {'b': 'Ölçü ve malzemeler', 'h': '<p>Sayılamayan malzemeler ölçü kelimeleriyle anlatılır:</p>' + tablo(['Ölçü', 'Örnek'], ['a cup of', 'a cup of flour (bir su bardağı un)'], ['a glass of', 'a glass of milk'], ['a tablespoon of', 'a tablespoon of oil (bir yemek kaşığı yağ)'], ['a teaspoon of', 'a teaspoon of salt (bir çay kaşığı tuz)'], ['a pinch of', 'a pinch of pepper (bir tutam biber)'], ['a slice of', 'a slice of bread'])}],
   'ornekler': [
    ex('"Peel the potatoes and then ____ them into small pieces." Boşluğa uygun fiil hangisidir: pour / chop / boil?', ['"into small pieces" = küçük parçalara', 'Parçalara ayırmak doğramaktır', 'chop'], 'chop'),
    ex('"a ____ of salt" ifadesinde boşluğa çok küçük bir miktar anlamında hangi kelime gelir?', ['Tuz genelde az miktarda konur', '"a pinch of" = bir tutam'], 'pinch')],
   'test': [
    mc('We ____ eggs in hot water.', ['bake', 'boil', 'grate', 'peel'], 1, 'Yumurta suda haşlanır: boil.'),
    mc('We ____ cheese to put it on pizza.', ['grate', 'pour', 'boil', 'stir'], 0, 'Peynir rendelenir: grate.'),
    mc('"a ____ of tea"', ['slice', 'cup', 'pinch', 'loaf'], 1, 'Çay bardak/fincanla içilir: a cup of tea.'),
    dy('"bake" fiili fırında pişirmek anlamına gelir.', True, 'Kek, ekmek fırında pişirilir: bake.'),
    mc('Which one is something we <b>pour</b>?', ['bread', 'milk', 'an apple', 'a carrot'], 1, 'Sıvılar dökülür: milk.'),
    ka('"Kabuğunu soymak" anlamına gelen İngilizce fiili yazınız.', ['peel'], 'peel = kabuğunu soymak.')]},
  {'no': 2, 'ad': 'Süreç anlatma: sıralama ve edilgen yapı', 'ciktilar': ['E8.3.SP1 Bir süreci basitçe anlatır', 'E8.3.W1 Bağlaçlar kullanarak bir süreci yazar'],
   'anlatim': [
    {'b': 'Sıralama ifadeleri (Sequencing)', 'h': tablo(['Sıra', 'İfadeler'], ['Başlangıç', 'First / Firstly / First of all'], ['Devam', 'Second / Then / Next / After that'], ['Bitiş', 'Finally / Lastly / In the end']) +
      "<p>Tarif örneği: <i><b>First</b>, chop the onions. <b>Then</b>, fry them in oil. <b>After that</b>, add the tomatoes. <b>Finally</b>, serve it hot.</i></p>"},
    {'b': 'Edilgen yapı (Passive voice — simple present)', 'h': "<p>Bir işi <b>kimin yaptığı önemli değilse</b> edilgen yapı kullanılır: <b>am/is/are + V3</b>.</p>" + tablo(['Etken', 'Edilgen'], ['We chop the onions.', 'The onions <b>are chopped</b>.'], ['We add the salt.', 'The salt <b>is added</b>.'], ['They bake the cake for 30 minutes.', 'The cake <b>is baked</b> for 30 minutes.']) +
      "<p class='not'>Tekil özne → <b>is</b>, çoğul özne → <b>are</b>. Sık kullanılan V3'ler: chopped, boiled, fried, baked, mixed, poured, added, served, cut, put.</p>"}],
   'ornekler': [
    ex('"We mix the flour and the eggs." cümlesini edilgen yapıya çeviriniz.', ['Nesne özne olur: The flour and the eggs (çoğul)', 'Çoğul → are', 'mix → mixed (V3)'], 'The flour and the eggs are mixed.'),
    ex('Tarif adımlarını sıralayınız: (a) Finally, serve it with lemon. (b) First, wash the fish. (c) Then, fry it in hot oil.', ['First ile başlar: (b)', 'Then ile devam eder: (c)', 'Finally ile biter: (a)'], 'b - c - a')],
   'test': [
    mc('"____, put the cake in the oven. ____, wait for 40 minutes."', ['Finally / First', 'First / Then', 'Then / First', 'Lastly / Next'], 1, 'Sıralama: First … Then …'),
    mc('"The potatoes ____ for 20 minutes."', ['boils', 'is boiled', 'are boiled', 'are boil'], 2, 'Çoğul özne + are + V3: are boiled.'),
    mc('"Sugar ____ to the milk."', ['is added', 'are added', 'adds', 'is add'], 0, 'Tekil özne + is + V3.'),
    dy('"The tomatoes are sliced." cümlesi edilgen (passive) bir cümledir.', True, 'are + V3 (sliced) → edilgen.'),
    mc('Which word is used for the <b>last</b> step?', ['First', 'Next', 'Then', 'Finally'], 3, 'Son adım: Finally.'),
    ka('"fry" fiilinin üçüncü halini (V3) yazınız.', ['fried'], 'fry → fried (y → i + ed).')]}],
 'ornekler': [
  ex('Menemen tarifi: "____ the tomatoes. ____ the peppers in oil. ____ the eggs and stir." Boşluklara sırasıyla First/Then/Next ve uygun fiilleri yerleştiriniz (chop, fry, add).', ['Önce domatesler doğranır: First, chop', 'Sonra biberler yağda kızartılır: Then, fry', 'Daha sonra yumurtalar eklenir: Next, add'], 'First, chop the tomatoes. Then, fry the peppers in oil. Next, add the eggs and stir.'),
  ex('"Ayran is made with yoghurt, water and salt." cümlesinde edilgen yapıyı bulunuz.', ['is + V3 aranır', 'made, make fiilinin V3 halidir'], 'is made')],
 'test': [
  mc('"First, ____ the carrots. Then, grate them."', ['pour', 'peel', 'bake', 'drink'], 1, 'Havuç önce soyulur, sonra rendelenir.'),
  mc('"The pasta ____ in boiling water for ten minutes."', ['cooks', 'is cooked', 'are cooked', 'cooking'], 1, 'Tekil özne + is + V3.'),
  mc('Which one is <b>not</b> a kitchen verb?', ['stir', 'slice', 'grate', 'climb'], 3, '"climb" tırmanmak demektir.'),
  mc('"two ____ of bread"', ['cups', 'slices', 'glasses', 'pinches'], 1, 'Ekmek dilimle ölçülür: slices.'),
  dy('Edilgen yapıda işi yapan kişi önemli değildir.', True, 'Edilgen yapıda vurgu yapılan iştedir.'),
  mc('"After that, the mixture ____ into a pan."', ['is poured', 'are poured', 'pours', 'pouring'], 0, '"the mixture" tekildir: is poured.'),
  mc('"In the end, the dish ____ hot."', ['is served', 'serves', 'are served', 'serve'], 0, 'Tekil özne: is served.'),
  ka('"We bake the bread." → "The bread is ____." Boşluğa tek kelime yazınız.', ['baked'], 'bake → baked (V3).')]})

# ---------------- Ünite 4: On the Phone ----------------
kaydet({'no': 4, 'ad': 'On the Phone', 'saat': 12,
 'ciktilar': ['E8.4.L1', 'E8.4.L2', 'E8.4.SI1', 'E8.4.SP1', 'E8.4.R1', 'E8.4.W1'],
 'konular': [
  {'no': 1, 'ad': 'Telefon konuşması ifadeleri', 'ciktilar': ['E8.4.L2 Bir telefon konuşmasını takip eder', 'E8.4.SI1 Basit bir telefon görüşmesi yapar'],
   'anlatim': [
    {'b': 'Telefonda kullanılan kalıplar', 'h': tablo(['Amaç', 'İfade'], ['Kendini tanıtma', 'Hello, this is Ahmet. / Ahmet speaking.'], ['Birini isteme', 'Can I speak to Elif, please? / Is Elif there?'], ['Bekletme', 'Hold on, please. / Hang on a minute.'], ['Bağlama', "I'll put you through."], ['Kişi yoksa', "I'm afraid she isn't here at the moment. / She is out."], ['Mesaj', 'Can I take a message? / Can I leave a message?'], ['Geri arama', "I'll call back later. / Could you ask her to call me back?"], ['Kapatma', 'Thanks for calling. Bye.'])},
    {'b': 'Telefonla ilgili kelimeler', 'h': tablo(['Kelime', 'Anlamı'], ['dial', 'numarayı çevirmek'], ['hang up', 'telefonu kapatmak'], ['pick up / answer', 'telefonu açmak'], ['call back', 'geri aramak'], ['busy / engaged', 'meşgul'], ['missed call', 'cevapsız arama'], ['text message', 'kısa mesaj'], ['run out of battery', 'şarjı bitmek'])}],
   'ornekler': [
    ex('Telefonda: "Hello, can I speak to Mr. Yılmaz, please?" — "____ He is in a meeting. Can I take a message?" Boşluğa uygun ifade nedir?', ['Ardından Bay Yılmaz\'ın toplantıda olduğu söyleniyor', 'Kibarca "maalesef yok" denmeli'], "I'm afraid he isn't available."),
    ex('"telefonu kapatmak" anlamındaki öbek fiil nedir?', ['up ile kurulur', 'hang up'], 'hang up')],
   'test': [
    mc('"Hello, ____ Deniz. Can I speak to Ece?"', ['I am', 'this is', 'here', 'there is'], 1, 'Telefonda kendini tanıtırken "this is …" kullanılır.'),
    mc('"Hold ____, please. I\'ll get her."', ['in', 'up', 'on', 'off'], 2, '"Hold on" = hatta kalın.'),
    mc('"She isn\'t here. Can I take a ____?"', ['call', 'message', 'phone', 'number'], 1, '"take a message" = not almak.'),
    dy('"The line is engaged." cümlesi hattın meşgul olduğunu bildirir.', True, 'engaged = busy = meşgul.'),
    mc('"I couldn\'t answer because my phone ____ of battery."', ['ran out', 'hung up', 'picked up', 'called back'], 0, '"run out of battery" = şarjı bitmek.'),
    ka('"I\'ll call you ____ later." (geri aramak) Boşluğa tek kelime yazınız.', ['back'], 'call back = geri aramak.')]},
  {'no': 2, 'ad': 'Anlık kararlar ve planlar: will / be going to', 'ciktilar': ['E8.4.SP1 Konuşma anında aldığı kararları ifade eder'],
   'anlatim': [
    {'b': 'will — anlık karar', 'h': "<p>Konuşma <b>anında</b> verilen kararlar, teklifler ve sözler için <b>will + V1</b>:</p><ul><li>The phone is ringing. — I<b>'ll</b> answer it.</li><li>I'm hungry. — I<b>'ll</b> make you a sandwich.</li><li>Olumsuz: <b>won't</b> (will not)</li></ul>"},
    {'b': 'be going to — önceden yapılmış plan', 'h': "<p>Önceden <b>planlanmış</b> işler için <b>am/is/are going to + V1</b>:</p><ul><li>I<b>'m going to</b> visit my aunt this weekend. (Plan önceden yapılmış)</li><li>We <b>are going to</b> have a picnic on Sunday.</li></ul>" + tablo(['Durum', 'Yapı'], ['Anlık karar / teklif', 'will'], ['Önceden plan / niyet', 'be going to'])}],
   'ornekler': [
    ex('"Oh no, I forgot to call Grandma!" — "Don\'t worry, I ____ her now." (call) Boşluğu doldurunuz.', ['Karar konuşma anında veriliyor', 'Anlık karar → will'], "I'll call her now. (I will call)"),
    ex('"We have bought the tickets. We ____ the match on Saturday." (watch)', ['Biletler önceden alınmış → plan', 'Plan → be going to', 'We → are'], 'are going to watch')],
   'test': [
    mc('"Someone is at the door." — "I ____ it."', ['am going to open', "'ll open", 'opens', 'opened'], 1, 'Anlık karar: will.'),
    mc('"I ____ my cousins next week. I booked the bus ticket yesterday."', ['will visit', 'am going to visit', 'visit', 'visited'], 1, 'Önceden bilet alınmış → plan: be going to.'),
    mc('"It\'s cold in here." — "I ____ the window."', ['will close', 'am going to closing', 'closes', 'closed'], 0, 'Anlık teklif/karar: will close.'),
    dy('"won\'t" ifadesi "will not" ifadesinin kısaltılmış halidir.', True, 'will not = won\'t.'),
    mc('"She ____ study medicine. She decided it last year."', ['will', 'is going to', 'are going to', 'goes to'], 1, 'Önceden karar → is going to.'),
    ka('"I\'m thirsty." — "I\'ll ____ you some water." (get) Boşluğa fiili yazınız.', ['get'], 'will + V1: I\'ll get.')]}],
 'ornekler': [
  ex('Diyaloğu tamamlayınız: A: "Hello, can I speak to Kemal?" B: "Sorry, he\'s out." A: "____" (mesaj bırakmak istiyor)', ['Mesaj bırakmak isteyen kişi: "Can I leave a message?"', '"take a message" mesajı alan kişi içindir'], 'Can I leave a message?'),
  ex('"The phone is ringing. I ____ (answer) it." ve "I ____ (meet) Ali at 5. We arranged it yesterday." boşluklarını doldurunuz.', ['İlki konuşma anında karar → will', 'İkincisi önceden ayarlanmış → be going to'], "I'll answer it. / I'm going to meet Ali at 5.")],
 'test': [
  mc('"Could you ask him to ____ me back?"', ['call', 'hang', 'pick', 'hold'], 0, '"call back" = geri aramak.'),
  mc('"Sorry, wrong ____." (yanlış numara)', ['call', 'line', 'number', 'message'], 2, '"wrong number" = yanlış numara.'),
  mc('"I can\'t hear you. The ____ is bad."', ['line', 'battery', 'text', 'number'], 0, '"The line is bad" = hat kötü / ses gelmiyor.'),
  mc('"Look at the dark clouds! It ____ rain."', ['are going to', 'is going to', 'going to', 'goes to'], 1, 'Kanıta dayalı tahmin (bulutlar) → be going to.'),
  dy('"Can I take a message?" sorusunu telefonu açan kişi sorar.', True, 'Arayan kişiye "not alayım mı?" diye sorulur.'),
  mc('"I tried to call you but you didn\'t ____ the phone."', ['answer', 'hang up', 'dial', 'run out'], 0, '"answer the phone" = telefonu açmak.'),
  mc('"This is a ____ call. You didn\'t answer."', ['missed', 'busy', 'engaged', 'long'], 0, '"missed call" = cevapsız arama.'),
  ka('"Please don\'t ____ up. I want to talk." Boşluğa tek kelime yazınız.', ['hang'], '"hang up" = telefonu kapatmak.')]})

# ---------------- Ünite 5: The Internet ----------------
kaydet({'no': 5, 'ad': 'The Internet', 'saat': 12,
 'ciktilar': ['E8.5.L1', 'E8.5.L2', 'E8.5.SI1', 'E8.5.SI2', 'E8.5.SP1', 'E8.5.R1', 'E8.5.R2', 'E8.5.W1'],
 'konular': [
  {'no': 1, 'ad': 'İnternet alışkanlıkları ve güvenlik', 'ciktilar': ['E8.5.SI1 İnternet alışkanlıkları hakkında konuşur', 'E8.5.R1 Metinlerde ana fikri belirler'],
   'anlatim': [
    {'b': 'İnternet kelimeleri', 'h': tablo(['Kelime', 'Anlamı'], ['download / upload', 'indirmek / yüklemek'], ['log in / log out', 'giriş yapmak / çıkış yapmak'], ['sign up / register', 'kaydolmak'], ['password', 'şifre'], ['browse / surf the net', 'internette gezinmek'], ['search engine', 'arama motoru'], ['social media / post / share', 'sosyal medya / gönderi / paylaşmak'], ['attachment', 'e-posta eki'], ['cyberbullying', 'siber zorbalık'], ['online / offline', 'çevrim içi / çevrim dışı'])},
    {'b': 'Güvenli internet kuralları', 'h': "<p>Tavsiye ve kurallar için <b>should / shouldn't</b> ve <b>must / mustn't</b> kullanılır:</p><ul><li>You <b>should</b> use a strong password.</li><li>You <b>shouldn't</b> share your password with anyone.</li><li>You <b>mustn't</b> meet strangers you met online.</li><li>You <b>should</b> log out after using a shared computer.</li><li>You <b>shouldn't</b> open attachments from unknown people.</li></ul>"}],
   'ornekler': [
    ex('"Ali uses \'123456\' as his password." Ali\'ye ne tavsiye edersiniz?', ['Bu şifre kolay tahmin edilir, güvenli değil', 'Tavsiye: should', 'Güçlü şifre: harf, rakam ve sembollerden oluşur'], 'You should use a strong password.'),
    ex('"Bir dosyayı internetten bilgisayara almak" anlamındaki fiil nedir?', ['İnternetten bilgisayara: aşağı → down', 'download'], 'download')],
   'test': [
    mc('"You should ____ after you use a computer at the library."', ['log out', 'log in', 'sign up', 'download'], 0, 'Ortak bilgisayarda işi bitince çıkış yapılır: log out.'),
    mc('Which one is <b>safe</b> online behaviour?', ['sharing your home address', 'using a strong password', 'meeting online strangers', 'opening every attachment'], 1, 'Güçlü şifre kullanmak güvenlidir.'),
    mc('"I use a ____ engine to find information."', ['search', 'social', 'download', 'post'], 0, 'search engine = arama motoru.'),
    dy('"cyberbullying" internet üzerinden yapılan zorbalık demektir.', True, 'cyber (sanal) + bullying (zorbalık).'),
    mc('"You ____ share your password with your friends."', ['should', 'shouldn\'t', 'must', 'have to'], 1, 'Şifre paylaşılmamalı: shouldn\'t.'),
    ka('"I want to ____ up for this website." (kaydolmak) Boşluğa tek kelime yazınız.', ['sign'], 'sign up = kaydolmak.')]},
  {'no': 2, 'ad': 'Teklifler, mazeretler, kabul ve ret', 'ciktilar': ['E8.5.SP1 Mazeret bildirir, teklifleri kabul eder veya reddeder'],
   'anlatim': [
    {'b': 'Teklif etme ve cevap verme', 'h': tablo(['Teklif', 'Kabul', 'Ret + mazeret'], ["Let's video chat tonight.", 'Great idea!', "Sorry, I can't. My internet connection is down."], ['Why don\'t we play an online game?', "OK, let's do it.", "I'd like to, but I have to finish my project."], ['Shall we watch the tutorial together?', 'Sure.', "No, thanks. I'm too tired."])},
    {'b': 'Mazeret kalıpları', 'h': "<ul><li>I <b>have to</b> + V1: I have to clean my room.</li><li>I <b>need to</b> + V1: I need to study.</li><li>My computer <b>is broken</b> / doesn't work.</li><li>I'm not allowed to + V1: I'm not allowed to play games on weekdays.</li></ul>"}],
   'ornekler': [
    ex('"Shall we play an online game?" — "Sorry, ____ (have to / help my mother)."', ['Ret: Sorry', 'Mazeret: have to + V1', 'help my mother'], 'Sorry, I have to help my mother.'),
    ex('"I\'d like to, but my laptop is broken." Bu cevap kabul mü, ret mi?', ['"but" sonrası mazeret', 'Bilgisayarı bozuk → katılamıyor'], 'Ret (mazeret: bilgisayarı bozuk).')],
   'test': [
    mc('"Why don\'t we search for it online?" — "____"', ["Great idea! Let's do it.", 'No, I am.', "Yes, it isn't.", 'Thank you, bye.'], 0, 'Öneriye uygun kabul cevabı.'),
    mc('"Let\'s join the online class." — "Sorry, I can\'t. ____"', ['My connection is too slow.', 'That sounds fun.', 'Sure!', 'Why not?'], 0, 'Ret sonrası mazeret gelir.'),
    mc('"I\'m not ____ to use the computer after 9 p.m."', ['allowed', 'allow', 'allowing', 'allows'], 0, '"be allowed to" = izin verilmek.'),
    dy('"Shall we …?" kalıbı öneri yapmak için kullanılır.', True, 'Shall we watch a film? → öneri.'),
    mc('"I ____ finish my homework first."', ['have to', 'has to', 'having to', 'had to be'], 0, 'I ile "have to" kullanılır.'),
    ka('"I\'d like to, ____ I have to study." Boşluğa bağlaç yazınız.', ['but'], 'Zıtlık/mazeret: but.')]}],
 'ornekler': [
  ex('Read: "Survey: 60% of the students use the Internet to do homework, 25% to play games and 15% to chat." Öğrenciler interneti en çok ne için kullanıyor?', ['Yüzdeler karşılaştırılır: 60 > 25 > 15', 'En yüksek: ödev'], 'To do homework (60%).'),
  ex('Write two online safety rules using "should" and "shouldn\'t".', ['Olumlu tavsiye: should', 'Olumsuz tavsiye: shouldn\'t'], "You should use strong passwords. You shouldn't talk to strangers online.")],
 'test': [
  mc('"I ____ a photo on social media yesterday." (paylaştım)', ['shared', 'downloaded', 'logged out', 'searched'], 0, 'share → shared.'),
  mc('Which one is a <b>password</b> tip?', ['Use your birthday.', 'Use letters, numbers and symbols.', 'Write it on your desk.', 'Tell it to your friends.'], 1, 'Güçlü şifre harf, rakam ve sembol içerir.'),
  mc('"You can ____ the file to the website." (yüklemek)', ['upload', 'download', 'log out', 'hang up'], 0, 'upload = yüklemek.'),
  mc('"Shall we video chat?" — "No, thanks. ____"', ["I'm too busy.", 'Great!', 'Sure, why not?', "I'd love to."], 0, '"No, thanks" sonrası mazeret: I\'m too busy.'),
  dy('"offline" çevrim içi olmak demektir.', False, 'offline = çevrim dışı; online = çevrim içi.'),
  mc('"You ____ give your personal information to strangers online."', ['mustn\'t', 'must', 'should', 'have to'], 0, 'Yasak: mustn\'t.'),
  mc('"I can\'t send the e-mail. The ____ is too big."', ['attachment', 'password', 'search engine', 'user'], 0, 'E-posta eki çok büyük: attachment.'),
  ka('"I spend two hours ____ every day." (çevrim içi) Boşluğa tek kelime yazınız.', ['online'], 'online = çevrim içi.')]})
print('g8-ing u1-u5 yazıldı')
