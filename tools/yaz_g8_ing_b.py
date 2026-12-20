"""8. sınıf İngilizce ünite 6-10 kaynak dosyalarını üretir."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yaz_g8_ing_ortak import tablo, mc, dy, ka, ex, kaydet

# ---------------- Ünite 6: Adventures ----------------
kaydet({'no': 6, 'ad': 'Adventures', 'saat': 12,
 'ciktilar': ['E8.6.L1', 'E8.6.L2', 'E8.6.SI1', 'E8.6.SI2', 'E8.6.SP1', 'E8.6.R1', 'E8.6.W1'],
 'konular': [
  {'no': 1, 'ad': 'Macera sporları ve sıfatlar', 'ciktilar': ['E8.6.SI2 Macera etkinlikleri hakkında konuşur'],
   'anlatim': [
    {'b': 'Macera etkinlikleri', 'h': tablo(['Etkinlik', 'Anlamı'], ['rafting', 'akarsuda botla iniş'], ['paragliding', 'yamaç paraşütü'], ['bungee jumping', 'bungee jumping (ipe bağlı atlama)'], ['scuba diving', 'tüplü dalış'], ['rock climbing', 'kaya tırmanışı'], ['skydiving', 'serbest paraşüt'], ['canoeing', 'kano'], ['hiking / trekking', 'doğa yürüyüşü'])},
    {'b': 'Duygu ve nitelik sıfatları', 'h': tablo(['Sıfat', 'Anlamı'], ['exciting / thrilling', 'heyecan verici'], ['dangerous / risky', 'tehlikeli / riskli'], ['safe', 'güvenli'], ['scary / frightening', 'korkutucu'], ['boring', 'sıkıcı'], ['challenging', 'zorlayıcı'], ['adventurous', 'maceracı (kişi)'], ['brave', 'cesur'])}],
   'ornekler': [
    ex('"Kaan loves trying new and dangerous activities." Kaan nasıl bir insandır?', ['Yeni ve tehlikeli şeyleri seviyor', 'Böyle kişilere maceracı denir'], 'adventurous'),
    ex('"Denizin altında oksijen tüpüyle dalmak" İngilizcede nedir?', ['scuba = tüplü dalış ekipmanı', 'diving = dalış'], 'scuba diving')],
   'test': [
    mc('Which activity takes place <b>in the air</b>?', ['rafting', 'paragliding', 'scuba diving', 'canoeing'], 1, 'Yamaç paraşütü havada yapılır.'),
    mc('"Rock climbing is very ____. You can fall."', ['safe', 'boring', 'dangerous', 'easy'], 2, 'Düşme riski → dangerous.'),
    mc('Which one is done <b>on a river</b>?', ['rafting', 'skydiving', 'bungee jumping', 'rock climbing'], 0, 'Rafting akarsuda yapılır.'),
    dy('"scary" kelimesi "korkutucu" anlamına gelir.', True, 'scary = korkutucu.'),
    mc('"I don\'t want to try skydiving. I\'m not ____ enough."', ['brave', 'boring', 'safe', 'risky'], 0, 'Yeterince cesur değilim: brave.'),
    ka('"tehlikeli" anlamına gelen İngilizce sıfatı yazınız.', ['dangerous', 'risky'], 'dangerous / risky.')]},
  {'no': 2, 'ad': 'Karşılaştırma: comparative ve superlative', 'ciktilar': ['E8.6.SP1 Tercihler arasında karşılaştırma yapar', 'E8.6.W1 Macera deneyimiyle ilgili kısa bir yazı yazar'],
   'anlatim': [
    {'b': 'Kurallar', 'h': tablo(['Sıfat türü', 'Comparative (daha)', 'Superlative (en)'], ['Kısa: safe', 'safer than', 'the safest'], ['Kısa: big', 'bigger than', 'the biggest'], ['-y ile biten: risky', 'riskier than', 'the riskiest'], ['Uzun: dangerous', 'more dangerous than', 'the most dangerous'], ['Düzensiz: good', 'better than', 'the best'], ['Düzensiz: bad', 'worse than', 'the worst'])},
    {'b': 'Kullanım', 'h': '<ul><li>Paragliding is <b>more exciting than</b> hiking.</li><li>Bungee jumping is <b>the scariest</b> activity for me.</li><li>Hiking is <b>not as</b> dangerous <b>as</b> skydiving. (… kadar … değil)</li></ul>'}],
   'ornekler': [
    ex('"Skydiving / dangerous / canoeing" sözcükleriyle karşılaştırma cümlesi kurunuz.', ['dangerous uzun sıfattır → more … than', 'Skydiving is more dangerous than canoeing.'], 'Skydiving is more dangerous than canoeing.'),
    ex('"risky" sıfatının superlative halini yazınız.', ['-y ile biten sıfatta y → i', '-est eklenir, önüne "the" gelir'], 'the riskiest')],
   'test': [
    mc('"Rafting is ____ than hiking."', ['excitinger', 'more exciting', 'most exciting', 'the more exciting'], 1, 'Uzun sıfat: more exciting than.'),
    mc('"This is ____ adventure of my life."', ['the best', 'better', 'good', 'the better'], 0, 'good → the best.'),
    mc('"Canoeing is ____ than bungee jumping."', ['safe', 'safer', 'safest', 'the safest'], 1, 'Kısa sıfat: safer than.'),
    dy('"bad" sıfatının comparative hali "badder" dır.', False, 'Düzensiz: bad → worse → the worst.'),
    mc('"Hiking is not as ____ as skydiving."', ['dangerous', 'more dangerous', 'most dangerous', 'dangerouser'], 0, '"as … as" arasında sıfatın yalın hali gelir.'),
    ka('"big" sıfatının comparative halini yazınız.', ['bigger'], 'Tek heceli, ünsüz-ünlü-ünsüz → son harf ikilenir: bigger.')]}],
 'ornekler': [
  ex('Tablo: Rafting (risk: orta), Skydiving (risk: yüksek), Hiking (risk: düşük). Hangisi "the safest"?', ['safest = en güvenli = en düşük risk', 'Düşük risk: hiking'], 'Hiking is the safest.'),
  ex('"Last summer I tried paragliding. It was ____ (exciting) activity I have ever done."', ['Superlative + ever ile en … deneyim', 'uzun sıfat → the most exciting'], 'the most exciting')],
 'test': [
  mc('"I prefer hiking to rock climbing because it is ____."', ['more dangerous', 'safer', 'the riskiest', 'scarier'], 1, 'Tercih sebebi: daha güvenli.'),
  mc('Which one is <b>wrong</b>?', ['bigger', 'more safe', 'riskier', 'the best'], 1, 'safe kısa sıfattır: safer olmalı.'),
  mc('"Mount Everest is ____ mountain in the world."', ['higher', 'the highest', 'the most high', 'high'], 1, 'high → the highest.'),
  mc('"I was ____ when I did bungee jumping." (korkmuş)', ['frightened', 'boring', 'safe', 'adventurous'], 0, 'İnsan duygusunda -ed sıfatı: frightened.'),
  dy('"challenging" zorlayıcı anlamına gelir.', True, 'challenge = meydan okuma; challenging = zorlayıcı.'),
  mc('"Skydiving is ____ activity on the list."', ['the most dangerous', 'more dangerous', 'dangerous than', 'most dangerous than'], 0, 'Superlative: the most dangerous.'),
  mc('Which one is done <b>under water</b>?', ['scuba diving', 'paragliding', 'hiking', 'rock climbing'], 0, 'Tüplü dalış su altında yapılır.'),
  ka('"good" sıfatının superlative halini yazınız (the ile).', ['the best'], 'good → better → the best.')]})

# ---------------- Ünite 7: Tourism ----------------
kaydet({'no': 7, 'ad': 'Tourism', 'saat': 12,
 'ciktilar': ['E8.7.L1', 'E8.7.SI1', 'E8.7.SI2', 'E8.7.SP1', 'E8.7.SP2', 'E8.7.SP3', 'E8.7.R1', 'E8.7.W1'],
 'konular': [
  {'no': 1, 'ad': 'Turistik yerler ve tatil kelimeleri', 'ciktilar': ['E8.7.SI2 Sevdiği turistik yerleri ayrıntı vererek anlatır', 'E8.7.SP1 Tercihlerini sebepleriyle ifade eder'],
   'anlatim': [
    {'b': 'Kelimeler', 'h': tablo(['Kelime', 'Anlamı'], ['sightseeing', 'gezip görme'], ['historical site / ancient city', 'tarihî yer / antik kent'], ['landmark', 'simge yapı'], ['accommodation', 'konaklama'], ['souvenir', 'hediyelik eşya'], ['guided tour', 'rehberli tur'], ['local food / cuisine', 'yöresel yemek / mutfak'], ['crowded', 'kalabalık'], ['breathtaking', 'nefes kesici'], ['unforgettable', 'unutulmaz'])},
    {'b': 'Türkiye\'den örnekler', 'h': '<ul><li><b>Cappadocia</b> is famous for its fairy chimneys and hot-air balloons.</li><li><b>Ephesus</b> is an ancient city near İzmir.</li><li><b>Pamukkale</b> has white travertines.</li><li><b>Mount Nemrut</b> has huge stone heads.</li><li><b>Hagia Sophia</b> is a famous landmark in İstanbul.</li></ul>'}],
   'ornekler': [
    ex('"Tatilde aldığımız küçük hatıra eşyası" İngilizce nedir?', ['Hatıra eşyası = souvenir'], 'souvenir'),
    ex('"I prefer the seaside to the mountains ____ I love swimming." Boşluğa ne gelir?', ['İkinci kısım tercihin sebebi', 'Sebep bağlacı'], 'because')],
   'test': [
    mc('"Cappadocia is famous for its ____."', ['fairy chimneys', 'white travertines', 'stone heads', 'skyscrapers'], 0, 'Kapadokya peri bacalarıyla ünlüdür.'),
    mc('"I bought a ____ for my mother from Ephesus."', ['souvenir', 'landmark', 'accommodation', 'guide'], 0, 'Hediyelik eşya: souvenir.'),
    mc('"The streets were very ____. There were lots of tourists."', ['crowded', 'empty', 'quiet', 'boring'], 0, 'Çok turist → kalabalık.'),
    dy('"accommodation" konaklama demektir.', True, 'Otel, pansiyon gibi kalınacak yer.'),
    mc('Where can you see <b>white travertines</b> in Türkiye?', ['Pamukkale', 'Mount Nemrut', 'Cappadocia', 'Ankara'], 0, 'Beyaz travertenler Pamukkale\'dedir.'),
    ka('"The view was ____." (nefes kesici) Boşluğa tek kelime yazınız.', ['breathtaking'], 'breathtaking = nefes kesici.')]},
  {'no': 2, 'ad': 'Deneyimler: Present Perfect (have/has + V3)', 'ciktilar': ['E8.7.SP3 Yerlerle ilgili deneyimlerini ifade eder', 'E8.7.SP2 Turistik yerleri basitçe karşılaştırır'],
   'anlatim': [
    {'b': 'Yapı', 'h': '<p>Hayatımızdaki <b>deneyimleri</b> (zamanı belirtmeden) anlatırken: <b>have/has + V3</b></p>' + tablo(['Olumlu', 'Olumsuz', 'Soru'], ['I have visited Rome.', "I haven't visited Rome.", 'Have you ever visited Rome?'], ['She has been to Paris.', "She hasn't been to Paris.", 'Has she ever been to Paris?']) + "<p><b>ever</b> (hiç) soruda, <b>never</b> (hiç … -medi) olumlu cümlede kullanılır: <i>I have <b>never</b> seen the sea.</i></p>"},
    {'b': 'Zaman belirtilirse: Past Simple', 'h': "<ul><li>Have you ever been to Antalya? — Yes, I have. I went there <b>last summer</b>.</li><li>Belli zaman (<i>last year, in 2023, two days ago</i>) varsa geçmiş zaman (V2) kullanılır.</li></ul><p>Sık V3'ler: be → <b>been</b>, see → <b>seen</b>, go → <b>gone/been</b>, eat → <b>eaten</b>, visit → <b>visited</b>, try → <b>tried</b>, take → <b>taken</b>.</p>"}],
   'ornekler': [
    ex('"Have you ever eaten baklava?" — Olumlu kısa cevap veriniz.', ['Have ile sorulan soruya kısa cevap have ile', 'Yes, I have.'], 'Yes, I have.'),
    ex('"She ____ (never / see) the Hagia Sophia." boşluğunu doldurunuz.', ['She → has', 'never → has\'tan sonra', 'see → seen (V3)'], 'has never seen')],
   'test': [
    mc('"Have you ever ____ to Mardin?"', ['be', 'was', 'been', 'being'], 2, 'be → been (V3).'),
    mc('"My sister ____ Cappadocia twice."', ['have visited', 'has visited', 'visit', 'visiting'], 1, 'She → has + V3.'),
    mc('"I went to Bodrum ____."', ['ever', 'never', 'last summer', 'yet'], 2, 'went (V2) belli zamanla kullanılır: last summer.'),
    dy('"I have never seen the sea." cümlesi kişinin denizi hiç görmediğini söyler.', True, 'never = hiç (olumsuz anlam).'),
    mc('"Has he ever tried scuba diving?" — "No, he ____."', ['hasn\'t', 'haven\'t', 'didn\'t', 'doesn\'t'], 0, 'Has ile sorulan soruya: No, he hasn\'t.'),
    ka('"take" fiilinin V3 halini yazınız.', ['taken'], 'take → took → taken.')]}],
 'ornekler': [
  ex('Read: "I have been to İstanbul and Antalya. İstanbul is more crowded than Antalya, but it has more historical sites." İstanbul\'u Antalya\'dan ayıran iki özellik nedir?', ['more crowded → daha kalabalık', 'more historical sites → daha çok tarihî yer'], 'Daha kalabalık ve daha çok tarihî yeri var.'),
  ex('Bir turistik yer için kısa tanıtım yazınız (Pamukkale).', ['Yeri söyle: Pamukkale is in Denizli.', 'Ünlü olduğu özellik: famous for its white travertines', 'Yapılabilecek bir şey: You can swim in the ancient pool.'], 'Pamukkale is in Denizli. It is famous for its white travertines. You can swim in the ancient pool.')],
 'test': [
  mc('"Have you ever been to Mount Nemrut?" — "Yes, I ____. I went there in 2024."', ['have', 'has', 'did', 'was'], 0, 'Have you…? → Yes, I have.'),
  mc('"We ____ a guided tour in Ephesus last year."', ['have taken', 'took', 'take', 'has taken'], 1, '"last year" belli zaman → V2: took.'),
  mc('"Antalya is ____ than Ankara in summer."', ['hot', 'hotter', 'hottest', 'more hot'], 1, 'hot → hotter (son harf ikilenir).'),
  mc('Which is a <b>landmark</b> in İstanbul?', ['Hagia Sophia', 'Pamukkale', 'Mount Nemrut', 'fairy chimneys'], 0, 'Ayasofya İstanbul\'dadır.'),
  dy('"I have visited London last year." cümlesi doğrudur.', False, '"last year" ile geçmiş zaman kullanılır: I visited London last year.'),
  mc('"I prefer staying in a hotel ____ it is more comfortable."', ['because', 'but', 'so', 'or'], 0, 'Sebep: because.'),
  mc('"The trip was ____. I will never forget it."', ['unforgettable', 'boring', 'crowded', 'terrible'], 0, 'Asla unutmayacağım → unutulmaz.'),
  ka('"see" fiilinin V3 halini yazınız.', ['seen'], 'see → saw → seen.')]})

# ---------------- Ünite 8: Chores ----------------
kaydet({'no': 8, 'ad': 'Chores', 'saat': 12,
 'ciktilar': ['E8.8.L1', 'E8.8.SI1', 'E8.8.SP1', 'E8.8.R1', 'E8.8.W1'],
 'konular': [
  {'no': 1, 'ad': 'Ev işleri', 'ciktilar': ['E8.8.SI1 Ev işleri hakkında konuşur'],
   'anlatim': [
    {'b': 'Ev işleri kelimeleri', 'h': tablo(['İfade', 'Anlamı'], ['do the dishes / wash the dishes', 'bulaşık yıkamak'], ['do the laundry', 'çamaşır yıkamak'], ['do the ironing', 'ütü yapmak'], ['make the bed', 'yatağı toplamak'], ['take out the rubbish', 'çöpü çıkarmak'], ['tidy (up) the room', 'odayı toplamak'], ['vacuum the carpet', 'halıyı süpürmek'], ['dust the furniture', 'mobilyaların tozunu almak'], ['set / lay the table', 'sofrayı kurmak'], ['clear the table', 'sofrayı kaldırmak'], ['water the plants', 'çiçekleri sulamak'], ['feed the pet', 'evcil hayvanı beslemek'])},
    {'b': 'do mı make mi?', 'h': "<ul><li><b>do</b>: the dishes, the laundry, the ironing, the shopping, homework</li><li><b>make</b>: the bed, breakfast, a cake, a mess (dağınıklık)</li></ul>"}],
   'ornekler': [
    ex('"Kirli tabakları yıkamak" İngilizcede nasıl söylenir?', ['dishes = tabaklar/bulaşık', 'Bu iş "do" ile kullanılır'], 'do the dishes (wash the dishes)'),
    ex('"I ____ my bed every morning." do mı make mi?', ['bed ile "make" kullanılır'], 'make')],
   'test': [
    mc('"I ____ the laundry on Saturdays."', ['make', 'do', 'set', 'take'], 1, 'do the laundry.'),
    mc('"Can you ____ the table? Dinner is ready."', ['set', 'do', 'feed', 'water'], 0, 'set the table = sofrayı kurmak.'),
    mc('"Please ____ the rubbish. It smells bad."', ['take out', 'make', 'dust', 'iron'], 0, 'take out the rubbish = çöpü çıkarmak.'),
    dy('"water the plants" bitkileri sulamak demektir.', True, 'water (fiil) = sulamak.'),
    mc('Which chore is done with a <b>vacuum cleaner</b>?', ['vacuuming the carpet', 'doing the ironing', 'feeding the cat', 'making the bed'], 0, 'Elektrik süpürgesiyle halı süpürülür.'),
    ka('"You ____ a mess in the kitchen!" (dağınıklık yapmak) Boşluğa tek kelime yazınız.', ['made', 'make'], '"make a mess" kalıbı (made: geçmiş hali).')]},
  {'no': 2, 'ad': 'Zorunluluk ve sorumluluk: have to / must / don\'t have to', 'ciktilar': ['E8.8.SP1 Sorumluluklarını ve zorunluluklarını ifade eder', 'E8.8.W1 Ev işleriyle ilgili kısa bir yazı yazar'],
   'anlatim': [
    {'b': 'Anlamlar', 'h': tablo(['Yapı', 'Anlamı', 'Örnek'], ['have to / has to', 'zorunda olmak (dışarıdan zorunluluk)', 'I have to tidy my room. Mum says so.'], ['must', 'zorunda olmak (kural, kişisel karar)', 'You must wear a seat belt.'], ["don't have to / doesn't have to", 'zorunda değil (gerek yok)', "I don't have to cook. My dad cooks."], ["mustn't", 'yasak', "You mustn't play with fire."])},
    {'b': 'Görev dağılımı ve sıklık', 'h': "<ul><li>Who <b>is responsible for</b> feeding the cat? — My brother is.</li><li>I <b>help</b> my mother <b>with</b> the dishes.</li><li>I <b>never</b> do the ironing, but I <b>always</b> make my bed.</li></ul><p class='not'>Dikkat: <b>don't have to</b> ile <b>mustn't</b> çok farklıdır: biri \"gerek yok\", öteki \"yasak\" demektir.</p>"}],
   'ornekler': [
    ex('"Tomorrow is Sunday, so I ____ get up early." (gerek yok)', ['Pazar günü erken kalkmak zorunlu değil', 'Gerek yok → don\'t have to'], "don't have to"),
    ex('"My sister ____ (have to) walk the dog every evening." boşluğunu doldurunuz.', ['My sister → she → has to'], 'has to')],
   'test': [
    mc('"She ____ feed the cat every morning."', ['have to', 'has to', 'having to', 'must to'], 1, 'She → has to.'),
    mc('"You ____ touch the iron. It is hot!"', ["mustn't", "don't have to", 'have to', 'must'], 0, 'Yasak/tehlike: mustn\'t.'),
    mc('"We have a dishwasher, so I ____ wash the dishes by hand."', ["don't have to", "mustn't", 'must', 'has to'], 0, 'Bulaşık makinesi var → gerek yok.'),
    dy('"I don\'t have to" ve "I mustn\'t" aynı anlama gelir.', False, 'don\'t have to = gerek yok; mustn\'t = yasak.'),
    mc('"Who is ____ for taking out the rubbish?"', ['responsible', 'response', 'responsibly', 'responsibility'], 0, '"be responsible for" kalıbı.'),
    ka('"I help my dad ____ the shopping." Boşluğa edat yazınız.', ['with'], '"help someone with something".')]}],
 'ornekler': [
  ex('Tablo: Ali — make the bed (every day), do the dishes (never). Ali hakkında iki cümle yazınız.', ['every day → always', 'never → never', 'He ile fiile -s/-es gelir'], 'Ali always makes his bed. He never does the dishes.'),
  ex('"Mum is sick. I ____ cook dinner tonight." have to mu don\'t have to mu?', ['Annesi hasta → yemeği o yapmak zorunda', 'have to'], 'have to')],
 'test': [
  mc('"I ____ my room every weekend."', ['tidy', 'tidies', 'tidying', 'am tidy'], 0, 'I ile yalın fiil.'),
  mc('"Can you ____ the plants while I\'m away?"', ['water', 'make', 'do', 'clear'], 0, 'water the plants.'),
  mc('Which one is <b>wrong</b>?', ['do the dishes', 'make the bed', 'do the laundry', 'make the ironing'], 3, 'Doğrusu: do the ironing.'),
  mc('"After dinner, my brother ____ the table."', ['clears', 'feeds', 'dusts', 'waters'], 0, 'Yemekten sonra sofra kaldırılır: clears.'),
  dy('"dust the furniture" mobilyaların tozunu almak demektir.', True, 'dust (fiil) = tozunu almak.'),
  mc('"It\'s Saturday. You ____ go to school."', ["don't have to", "mustn't", 'have to', 'must'], 0, 'Cumartesi okula gitmeye gerek yok.'),
  mc('"My dad ____ the shopping on Fridays."', ['does', 'makes', 'do', 'make'], 0, 'do the shopping; He → does.'),
  ka('"çöpü çıkarmak": "take ____ the rubbish". Boşluğa tek kelime yazınız.', ['out'], 'take out the rubbish.')]})

# ---------------- Ünite 9: Science ----------------
kaydet({'no': 9, 'ad': 'Science', 'saat': 12,
 'ciktilar': ['E8.9.L1', 'E8.9.SI1', 'E8.9.SI2', 'E8.9.SP1', 'E8.9.SP2', 'E8.9.R1', 'E8.9.R2', 'E8.9.W1'],
 'konular': [
  {'no': 1, 'ad': 'Bilim, buluşlar ve bilim insanları', 'ciktilar': ['E8.9.SP2 Bilimsel başarılar hakkında basitçe bilgi verir', 'E8.9.R2 Bilimle ilgili metinlerde ana fikir ve ayrıntıları belirler'],
   'anlatim': [
    {'b': 'Bilim kelimeleri', 'h': tablo(['Kelime', 'Anlamı'], ['invent / invention / inventor', 'icat etmek / icat / mucit'], ['discover / discovery', 'keşfetmek / keşif'], ['experiment', 'deney'], ['laboratory', 'laboratuvar'], ['scientist', 'bilim insanı'], ['research', 'araştırma'], ['observe', 'gözlemlemek'], ['achievement', 'başarı'])},
    {'b': 'Ünlü bilim insanları ve buluşlar', 'h': tablo(['Kişi', 'Buluş / katkı'], ['Alexander Graham Bell', 'invented the telephone'], ['Thomas Edison', 'developed the light bulb'], ['Marie Curie', 'discovered radium and polonium'], ['Aziz Sancar', 'won the Nobel Prize for DNA repair research (2015)'], ['Cahit Arf', 'Turkish mathematician, "Arf invariant"'], ['Al-Jazari (El-Cezeri)', 'designed robots and automatic machines in the 12th century']) +
     "<p>Geçmişteki buluşlar <b>past simple</b> ile anlatılır; edilgen yapıda <b>was/were + V3</b>: <i>The telephone <b>was invented</b> by Bell.</i></p>"}],
   'ornekler': [
    ex('"Bell invented the telephone." cümlesini edilgen yapıya çeviriniz.', ['Nesne başa gelir: The telephone', 'Geçmiş + tekil → was', 'invent → invented, yapan "by" ile'], 'The telephone was invented by Bell.'),
    ex('"icat" (invention) ile "keşif" (discovery) arasındaki fark nedir?', ['İcat: önceden var olmayan bir şeyi yapmak (telefon)', 'Keşif: var olan ama bilinmeyen bir şeyi bulmak (radyum)'], 'İcat yeni bir şey yapmaktır; keşif var olanı bulmaktır.')],
   'test': [
    mc('"Marie Curie ____ radium."', ['invented', 'discovered', 'built', 'designed'], 1, 'Radyum doğada vardır → keşfedilmiştir.'),
    mc('"Scientists do ____ in laboratories."', ['experiments', 'inventors', 'discoveries', 'scientists'], 0, 'Laboratuvarda deney yapılır.'),
    mc('"The light bulb ____ by Edison\'s team."', ['was developed', 'were developed', 'develops', 'is develop'], 0, 'Tekil, geçmiş edilgen: was developed.'),
    dy('Aziz Sancar Nobel Kimya Ödülü almış Türk bilim insanıdır.', True, '2015 Nobel Kimya Ödülü, DNA onarımı çalışmaları.'),
    mc('"A person who invents things is an ____."', ['inventor', 'invention', 'invent', 'inventing'], 0, 'Mucit: inventor.'),
    ka('"discover" fiilinin isim halini yazınız.', ['discovery'], 'discover → discovery.')]},
  {'no': 2, 'ad': 'Şimdiki zaman ve geçmiş zaman karşılaştırması', 'ciktilar': ['E8.9.SP1 Şu anda gerçekleşen eylemleri anlatır', 'E8.9.SI1 Şimdi ve geçmişte olan eylemler hakkında konuşur'],
   'anlatim': [
    {'b': 'Present Continuous (am/is/are + V-ing)', 'h': "<p>Şu anda olan eylemler: <i>The scientists <b>are doing</b> an experiment now. She <b>is observing</b> the cells.</i></p><p>İşaret kelimeleri: <b>now, at the moment, right now, Look!, Listen!</b></p>"},
    {'b': 'Past Simple (V2 / was-were)', 'h': "<p>Geçmişte bitmiş eylemler: <i>He <b>did</b> an experiment yesterday. They <b>discovered</b> a new planet in 2020.</i></p><p>İşaret kelimeleri: <b>yesterday, last week, in 1876, ago</b></p>" + tablo(['Şimdi', 'Geçmiş'], ['She is working in the lab now.', 'She worked in the lab yesterday.'], ['They are testing a robot.', 'They tested a robot last month.'])}],
   'ornekler': [
    ex('"Look! The chemist ____ (mix) two liquids." boşluğunu doldurunuz.', ['"Look!" şu anı gösterir', 'is + V-ing'], 'is mixing'),
    ex('"Neil Armstrong ____ (walk) on the Moon in 1969."', ['"in 1969" geçmiş', 'walk → walked'], 'walked')],
   'test': [
    mc('"Be quiet! The students ____ an experiment."', ['do', 'are doing', 'did', 'does'], 1, '"Be quiet!" şu an → are doing.'),
    mc('"Bell ____ the first phone call in 1876."', ['makes', 'is making', 'made', 'make'], 2, '"in 1876" geçmiş → made.'),
    mc('"What ____ you doing now?" — "I\'m reading about space."', ['are', 'is', 'did', 'do'], 0, 'you → are + V-ing.'),
    dy('"yesterday" şimdiki zamanın işaret kelimesidir.', False, 'yesterday geçmiş zaman işaretidir.'),
    mc('"Scientists ____ a new medicine last year."', ['develop', 'developed', 'are developing', 'develops'], 1, '"last year" → V2.'),
    ka('"Listen! The teacher ____ explaining the experiment." Boşluğa tek kelime yazınız.', ['is'], 'The teacher → is + V-ing.')]}],
 'ornekler': [
  ex('Read: "Al-Jazari was a scientist from Cizre. In 1206 he wrote a book about machines. Today engineers are still studying his designs." Metinde geçmiş ve şimdiki zaman örneklerini bulunuz.', ['Geçmiş: was, wrote (1206)', 'Şimdiki: are studying (today, still)'], 'Geçmiş: was, wrote / Şimdiki: are studying'),
  ex('"Penicillin / discover / Alexander Fleming / 1928" ile edilgen cümle kurunuz.', ['Özne: Penicillin (tekil)', 'Geçmiş edilgen: was discovered', 'by Alexander Fleming in 1928'], 'Penicillin was discovered by Alexander Fleming in 1928.')],
 'test': [
  mc('"The telephone ____ by Bell."', ['invented', 'was invented', 'is inventing', 'were invented'], 1, 'Geçmiş edilgen, tekil: was invented.'),
  mc('"At the moment, the robot ____ the floor."', ['cleans', 'cleaned', 'is cleaning', 'clean'], 2, '"At the moment" → is cleaning.'),
  mc('Which one is a <b>discovery</b>, not an invention?', ['the telephone', 'the light bulb', 'gravity', 'the computer'], 2, 'Yerçekimi zaten vardı, keşfedildi.'),
  mc('"We ____ a volcano model in the science lab last week."', ['made', 'are making', 'make', 'makes'], 0, '"last week" → made.'),
  dy('"The scientists are observing the stars now." şimdiki zamanda bir cümledir.', True, 'are + V-ing + now.'),
  mc('"Who ____ the light bulb?"', ['invented', 'invents', 'inventing', 'was invent'], 0, 'Geçmiş: invented.'),
  mc('"A ____ is a place where scientists work."', ['laboratory', 'library', 'kitchen', 'stadium'], 0, 'Laboratuvar.'),
  ka('"Cahit Arf ____ a famous Turkish mathematician." (geçmiş, be) Boşluğa tek kelime yazınız.', ['was'], 'Tekil özne + geçmiş: was.')]})

# ---------------- Ünite 10: Natural Forces ----------------
kaydet({'no': 10, 'ad': 'Natural Forces', 'saat': 12,
 'ciktilar': ['E8.10.L1', 'E8.10.SI1', 'E8.10.SI2', 'E8.10.SP1', 'E8.10.SP2', 'E8.10.R1', 'E8.10.W1'],
 'konular': [
  {'no': 1, 'ad': 'Doğal afetler', 'ciktilar': ['E8.10.R1 Doğal afetlerle ilgili metinlerde belirli bilgileri bulur'],
   'anlatim': [
    {'b': 'Afet kelimeleri', 'h': tablo(['Kelime', 'Anlamı'], ['earthquake', 'deprem'], ['flood', 'sel'], ['landslide', 'heyelan'], ['avalanche', 'çığ'], ['tsunami', 'tsunami (dev dalga)'], ['volcanic eruption', 'yanardağ patlaması'], ['drought', 'kuraklık'], ['forest fire / wildfire', 'orman yangını'], ['hurricane / storm', 'kasırga / fırtına'], ['global warming / climate change', 'küresel ısınma / iklim değişikliği'])},
    {'b': 'Afetlerde ne yapmalı?', 'h': "<ul><li>During an earthquake: <b>Drop, cover and hold on.</b> (Çök, kapan, tutun.)</li><li>You <b>should</b> prepare an emergency kit.</li><li>You <b>shouldn't</b> use the elevator during an earthquake.</li><li>In a flood, you <b>should</b> go to a high place.</li><li>Emergency number in Türkiye: <b>112</b>.</li></ul>"}],
   'ornekler': [
    ex('"Dağdan büyük miktarda karın aşağı kayması" hangi afettir?', ['Kar + dağdan kayma', 'avalanche'], 'avalanche (çığ)'),
    ex('Deprem sırasında asansör kullanmalı mıyız? should/shouldn\'t ile cevaplayınız.', ['Elektrik kesilebilir, asansörde mahsur kalınabilir', 'Olumsuz tavsiye'], "No, you shouldn't use the elevator.")],
   'test': [
    mc('"A long period without rain" is a ____.', ['flood', 'drought', 'tsunami', 'storm'], 1, 'Uzun süre yağmur yağmaması: drought (kuraklık).'),
    mc('Which one happens when a volcano becomes active?', ['eruption', 'avalanche', 'drought', 'landslide'], 0, 'Yanardağ patlaması: eruption.'),
    mc('"During an earthquake, you should ____."', ['use the elevator', 'drop, cover and hold on', 'run on the stairs', 'stand near the windows'], 1, 'Doğru davranış: çök, kapan, tutun.'),
    dy('"tsunami" genellikle denizin altındaki depremlerden sonra oluşan dev dalgadır.', True, 'Deniz tabanı depremleri tsunamiye yol açabilir.'),
    mc('"Heavy rain caused a ____ in the city. The streets were under water."', ['flood', 'drought', 'fire', 'avalanche'], 0, 'Sokaklar su altında → sel: flood.'),
    ka('Türkiye\'de acil durum numarası kaçtır? (rakamla yazınız)', ['112'], 'Acil çağrı merkezi: 112.')]},
  {'no': 2, 'ad': 'Tahmin ve sebep-sonuç: will, so, because, if', 'ciktilar': ['E8.10.SP1 Doğal afetlerle ilgili tahminlerde bulunur', 'E8.10.SP2 Tahminlerini destekleyen sebep ve sonuçları ifade eder', 'E8.10.W1 Doğal afetlerin sebep ve sonuçları hakkında paragraf yazar'],
   'anlatim': [
    {'b': 'Gelecekle ilgili tahmin', 'h': "<p><b>will / won't</b> + V1, inanç ve tahmin ifadeleri ile:</p><ul><li>I <b>think</b> there <b>will</b> be more droughts in the future.</li><li><b>Probably</b>, sea levels <b>will</b> rise.</li><li>I <b>don't think</b> people <b>will</b> stop using cars.</li></ul>"},
    {'b': 'Sebep ve sonuç', 'h': tablo(['Bağlaç', 'Anlamı', 'Örnek'], ['because', 'çünkü (sebep)', 'Floods happen because it rains heavily.'], ['so', 'bu yüzden (sonuç)', 'It rained heavily, so there was a flood.'], ['If …, … will …', 'eğer … ise … olacak', 'If we cut down trees, there will be more floods.'], ['cause / result in', 'neden olmak / sonuçlanmak', 'Global warming causes droughts.']) +
     "<p class='not'>Birinci tür koşul cümlesinde <b>if</b> tarafında geniş zaman, ana cümlede <b>will</b> kullanılır: <i>If the ice melts, sea levels <b>will</b> rise.</i></p>"}],
   'ornekler': [
    ex('"It didn\'t rain for months. There was a drought." cümlelerini "so" ile birleştiriniz.', ['İlk cümle sebep, ikincisi sonuç', 'Sonuçtan önce "so"'], "It didn't rain for months, so there was a drought."),
    ex('"If people ____ (plant) more trees, there ____ (be) fewer landslides." boşluklarını doldurunuz.', ['If tarafı geniş zaman: plant', 'Ana cümle will + V1: will be'], 'plant / will be')],
   'test': [
    mc('"If temperatures keep rising, the glaciers ____."', ['melt', 'will melt', 'melted', 'melting'], 1, 'Birinci tür koşul: will + V1.'),
    mc('"There was a strong earthquake, ____ many buildings collapsed."', ['because', 'so', 'if', 'but'], 1, 'Sonuç bildirir: so.'),
    mc('"Forest fires happen ____ people leave fires in the forest."', ['so', 'because', 'if', 'and'], 1, 'Sebep bildirir: because.'),
    dy('"If it rains a lot, there will be floods." cümlesinde "if" tarafında will kullanılmıştır.', False, 'If tarafında geniş zaman (rains) vardır; will ana cümlededir.'),
    mc('"I think there ____ more hurricanes in the future."', ['will be', 'is', 'were', 'are being'], 0, 'Tahmin: will be.'),
    ka('"Global warming ____ droughts." (neden olmak, geniş zaman) Boşluğa tek kelime yazınız.', ['causes'], 'Tekil özne: causes.')]}],
 'ornekler': [
  ex('Read: "Every year forests become smaller. Without trees, the soil cannot hold water, so floods and landslides happen." Sel ve heyelanın sebebi nedir?', ['"so" sonuçtan öncedir: floods and landslides', 'Sebep: ağaçların olmaması, toprağın suyu tutamaması'], 'Ağaçlar azaldığı için toprak suyu tutamaz.'),
  ex('Write one prediction about climate change using "I think … will …".', ['I think ile başla', 'Gelecek: will + V1', 'Konu: deniz seviyesi, kuraklık vb.'], 'I think sea levels will rise in the future.')],
 'test': [
  mc('"A ____ is a strong wind with heavy rain."', ['hurricane', 'drought', 'landslide', 'earthquake'], 0, 'Kasırga: hurricane.'),
  mc('"If we don\'t save water, we ____ face droughts."', ['will', 'are', 'did', 'do'], 0, 'If …, … will …'),
  mc('"The snow slid down the mountain. It was an ____."', ['avalanche', 'eruption', 'flood', 'earthquake'], 0, 'Kar kayması: avalanche.'),
  mc('"It rained for three days, ____ the river overflowed."', ['so', 'because', 'if', 'although'], 0, 'Sonuç: so.'),
  dy('"drought" ile "flood" zıt anlamlı durumlardır (su azlığı / su fazlalığı).', True, 'Kuraklık suyun azlığı, sel fazlalığıdır.'),
  mc('Which one is a safety tip for floods?', ['Go to a high place.', 'Swim in the flood water.', 'Stay in the basement.', 'Drive through deep water.'], 0, 'Sel sırasında yüksek bir yere çıkılır.'),
  mc('"I don\'t think people ____ stop using fossil fuels soon."', ['will', 'are', 'did', 'were'], 0, 'Tahmin: will + V1.'),
  ka('"deprem" anlamına gelen İngilizce kelimeyi yazınız.', ['earthquake'], 'earthquake = deprem.')]})
print('g8-ing u6-u10 yazıldı')
