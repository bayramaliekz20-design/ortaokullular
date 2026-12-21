"""6. sınıf İngilizce (TYMM, 2026-2027) ünite kaynaklarını üretir: icerik/g6-ing/uN.json
Tema, alt tema, hedef kelime ve dil yapıları MEB 2026-2027 taslak yıllık çerçeve planından alınmıştır (ENG.6.x.y)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, kn, ex, konu, unite
D = 'g6-ing'
def C(u, *k): return [f'ENG.6.{u}.{x}' for x in k]

# ---------- Tema 1: School Life ----------
unite(D, 1, 'School Life', 12, C(1, 'L3', 'R3', 'V1', 'G1', 'S1', 'W1'), [
 konu(1, 'Roles and responsibilities at school', ['ENG.6.1.V1 Okuldaki görev ve sorumluluklarla ilgili kelimeleri kullanır', 'ENG.6.1.G1 Geniş zaman ve sıklık zarflarını kullanır'], [
  ('Okulda görevler', tablo(['Kelime', 'Türkçe', 'Örnek'], ['leader', 'lider', 'The class leader cares for the team.'], ['volunteer', 'gönüllü olmak', 'I volunteer for the school clean-up.'], ['support', 'desteklemek', 'Teachers support students.'], ['helpful', 'yardımsever', 'Our monitor is very helpful.'], ['responsible', 'sorumlu', 'She is responsible for the plants.'], ['willingly / cheerfully', 'isteyerek / neşeyle', 'He helps willingly.']) ),
  ('Simple Present ve sıklık zarfları', "<p>Görevler ve rutinler geniş zamanla anlatılır. He/she/it ile fiil <b>-s</b> alır: <i>A leader always <b>cares</b> for the team.</i></p>" + tablo(['Zarf', 'Anlam'], ['always', 'her zaman'], ['usually', 'genellikle'], ['often', 'sık sık'], ['sometimes', 'bazen'], ['seldom / rarely', 'nadiren'], ['never', 'asla']) +
   "<p>Zarf fiilden önce gelir: <i>Students <b>often</b> greet their teachers.</i> To be'den sonra gelir: <i>He <b>is always</b> on time.</i></p>")],
  [ex('"Our class leader ___ (help) the teacher every day." boşluğunu doldurunuz.', ['Özne tekil (he/she)', 'Fiile -s eklenir'], 'helps'),
   ex('"She is late." cümlesine "never" ekleyiniz.', ['Fiil to be', 'Sıklık zarfı to be\'den sonra gelir'], 'She is never late.')],
  [mc('A ___ is a person who leads a group.', ['listener', 'leader', 'guide', 'term'], 1, 'Lider.'),
   mc('Ali ___ his friends with their homework.', ['help', 'helps', 'helping', 'are help'], 1, 'Ali → helps.'),
   mc('Which sentence is correct?', ['He always is helpful.', 'He is always helpful.', 'Always he is helpful.', 'He is helpful always is.'], 1, 'to be + zarf.'),
   dy('"Volunteer" gönüllü olmak demektir.', True, 'Volunteer.'),
   dy('"Seldom" her zaman demektir.', False, 'Nadiren.'),
   ka('"Yardımsever" İngilizcede hangi sıfattır?', ['helpful'], 'Helpful.')]),
 konu(2, 'School routines and ceremonies', ['ENG.6.1.S1 Okul rutinlerini ve törenleri anlatır', 'ENG.6.1.G1 Nesne zamirlerini kullanır'], [
  ('Okul rutinleri ve törenler', tablo(['Kelime', 'Türkçe'], ['ceremony', 'tören'], ['national anthem', 'İstiklal Marşı (millî marş)'], ['flag', 'bayrak'], ['parade', 'geçit töreni'], ['assembly', 'toplanma (okul toplantısı)'], ['speech', 'konuşma'], ['term', 'dönem'], ['pass / fail', 'geçmek / kalmak (sınıfta)']) +
   "<p><i>Every Monday, we sing the national anthem in the school yard. On 29 October, there is a parade.</i></p>"),
  ('Nesne zamirleri', tablo(['Özne', 'Nesne', 'Örnek'], ['I', 'me', 'The teacher helps me.'], ['you', 'you', 'I can see you.'], ['he', 'him', 'We greet him.'], ['she', 'her', 'They support her.'], ['it', 'it', 'Hold it carefully.'], ['we', 'us', 'She guides us.'], ['they', 'them', 'The teacher supports them in their work.']) +
   "<p>Nesne zamiri fiilden veya edattan (with, for, to) sonra gelir.</p>")],
  [ex('"The headmaster gives a speech to the students. Students listen to ___." (o – müdür, erkek)', ['Müdür erkek → he', 'Edattan sonra nesne zamiri: him'], 'him'),
   ex('"We always sing the national anthem on Mondays." Bu cümle hangi rutini anlatır?', ['Pazartesi okul töreni', 'İstiklal Marşı okunur'], 'Pazartesi bayrak töreninde İstiklal Marşı\'nı söylemek.')],
  [mc('We have a ___ on 23 April.', ['ceremony', 'term', 'listener', 'fail'], 0, 'Tören.'),
   mc('Can you help ___? We need it.', ['we', 'us', 'our', 'ours'], 1, 'Nesne → us.'),
   mc('Our teacher is kind. We love ___.', ['she', 'her', 'hers', 'he'], 1, 'Nesne → her.'),
   dy('"Fail" sınıfta kalmak / başarısız olmak demektir.', True, 'Fail.'),
   dy('"They" zamirinin nesne hali "their"dir.', False, 'them.'),
   ka('"Bayrak" İngilizcede nedir?', ['flag', 'a flag'], 'Flag.')])],
 [ex('Metin: "I\'m Mert. I am the class leader. I usually open the windows in the morning and I always greet our teachers. On national days, we have ceremonies. Our headmaster gives a speech and we listen to him carefully." Mert sabahları genellikle ne yapar?', ['"I usually open the windows in the morning"'], 'Pencereleri açar.'),
  ex('"Students often visit the library." cümlesini olumsuz yapınız.', ["Geniş zaman olumsuzu: don't + fiil", 'Zarf korunur'], "Students don't often visit the library.")],
 [mc('Every Monday, we sing the ___.', ['national anthem', 'parade', 'term', 'speech'], 0, 'İstiklal Marşı.'),
  mc('Our teacher ___ us in our projects.', ['support', 'supports', 'supporting', 'is support'], 1, 'Tekil özne.'),
  mc('Please give ___ the book. (ben)', ['I', 'me', 'my', 'mine'], 1, 'Nesne → me.'),
  mc('"He is ___ on time. He is never late."', ['never', 'always', 'rarely', 'seldom'], 1, 'Her zaman.'),
  mc('A person who listens is a ___.', ['leader', 'listener', 'guide', 'speaker'], 1, 'Dinleyici.'),
  mc('Which one is about a national day?', ['a parade on 29 October', 'a maths exam', 'a canteen', 'a timetable'], 0, 'Geçit töreni.'),
  dy('"Students greet their teachers" öğrenciler öğretmenlerini selamlar demektir.', True, 'Greet.'),
  dy('Sıklık zarfları "to be" fiilinden önce gelir.', False, 'Sonra gelir.'),
  ka('"Dönem" (okul dönemi) İngilizcede nedir?', ['term', 'a term'], 'Term.'),
  ka('"I can\'t find my keys. Can you see ___?" (onları)', ['them'], 'Them.')])

# ---------- Tema 2: Classroom Life ----------
unite(D, 2, 'Classroom Life', 12, C(2, 'L3', 'R3', 'V1', 'G1', 'S2', 'W2'), [
 konu(1, 'Study routines and Present Progressive', ['ENG.6.2.V1 Günlük ve ders çalışma rutinleriyle ilgili kelimeleri kullanır', 'ENG.6.2.G1 Şimdiki zaman ile geniş zamanı ayırt eder'], [
  ('Çalışma rutinleri', tablo(['Fiil', 'Türkçe'], ['review (notes)', 'gözden geçirmek'], ['revise', 'tekrar etmek (sınava çalışmak)'], ['practise', 'alıştırma yapmak'], ['focus', 'odaklanmak'], ['search', 'araştırmak'], ['work in pairs / groups', 'ikili / grup çalışmak'], ['read aloud / silently', 'sesli / sessiz okumak']) +
   "<p><i>I usually review my notes after school. We work in groups in Science class.</i></p>"),
  ('Present Progressive vs Simple Present', tablo(['Simple Present (rutin)', 'Present Progressive (şu an)'], ['I brush my teeth every morning.', 'Today I am brushing them after breakfast.'], ['every day, usually, normally, on Fridays', 'now, at the moment, today, right now'], ['They study in the library every day.', 'They are studying in the classroom now.']) +
   "<p><b>How often?</b> sıklık sorar: <i>How often do you review your notes? — Twice a week.</i></p><p>Question tags: <i>She is marking the tests now, <b>isn't she</b>? They study every day, <b>don't they</b>?</i></p>")],
  [ex('"Normally I ___ (read) silently, but now I ___ (read) aloud." boşlukları doldurunuz.', ['Normally → rutin: read', 'now → şu an: am reading'], 'read / am reading'),
   ex('"He practises English every day, ___?" soru ekini yazınız.', ['Olumlu geniş zaman, he', 'Yardımcı fiil does → doesn\'t he'], "doesn't he")],
  [mc('Look! The students ___ in pairs.', ['work', 'are working', 'works', 'is working'], 1, 'Look! → şimdi.'),
   mc('How ___ do you revise for exams?', ['much', 'many', 'often', 'old'], 2, 'Sıklık → How often.'),
   mc('She ___ her notes every evening.', ['reviews', 'is reviewing', 'review', 'are reviewing'], 0, 'Every evening → rutin.'),
   dy('"Read silently" sessiz okumak demektir.', True, 'Silently.'),
   dy('"right now" geniş zamanın zaman ifadesidir.', False, 'Şimdiki zaman.'),
   ka('"Odaklanmak" İngilizcede hangi fiildir?', ['focus', 'to focus'], 'Focus.')]),
 konu(2, 'Learning activities and numbers', ['ENG.6.2.S2 Sınıf içi öğrenme etkinliklerini anlatır', 'ENG.6.2.L3 100-500 sayıları ve 1-50 sıra sayılarını anlar'], [
  ('Sayılar', tablo(['Sayı', 'İngilizce'], ['100', 'one hundred'], ['150', 'one hundred and fifty'], ['275', 'two hundred and seventy-five'], ['340', 'three hundred and forty'], ['500', 'five hundred']) +
   tablo(['Sıra sayısı', 'İngilizce'], ['1st', 'first'], ['2nd', 'second'], ['3rd', 'third'], ['5th', 'fifth'], ['12th', 'twelfth'], ['21st', 'twenty-first'], ['50th', 'fiftieth'])),
  ('Öğrenme etkinlikleri ve kelime sırası', "<p>Etkinlikler: <i>task (görev), exercise (alıştırma), diary (günlük), method (yöntem), peer (akran)</i>. Zarflar: <i>in turns (sırayla), one after another (birbiri ardına), together (birlikte)</i>.</p><p><b>İyelik sıfatları:</b> <i>I always keep <b>my</b> diary on the table.</i></p><p><b>Zarf sırası:</b> sıklık zarfı fiilden önce: <i>He <b>normally</b> brushes his teeth after breakfast.</i></p>")],
  [ex('"Our class is on the ___ (3.) floor." boşluğunu doldurunuz.', ['3 → üçüncü', 'Sıra sayısı: third'], 'third'),
   ex('"Two hundred and sixty" sayısını rakamla yazınız.', ['two hundred = 200', 'sixty = 60'], '260')],
  [mc('"Four hundred and twelve" = ?', ['412', '420', '402', '214'], 0, '400+12.'),
   mc('Which one is an ordinal number?', ['twelve', 'twelfth', 'twenty', 'two'], 1, 'Sıra sayısı.'),
   mc('We read the text ___ . First Ali, then Ayşe, then me.', ['in turns', 'silently', 'alone', 'never'], 0, 'Sırayla.'),
   dy('"Fifth" beşinci demektir.', True, '5th.'),
   dy('"Peer" öğretmen demektir.', False, 'Akran.'),
   kn('"Three hundred and five" rakamla kaçtır?', ['305'], '305.')])],
 [ex('Metin: "It\'s 10 o\'clock. We are in the Science lab. Our teacher is explaining the experiment and we are working in groups. I normally sit at the front, but today I am sitting at the back." Konuşan kişi normalde nerede oturur?', ['"I normally sit at the front"'], 'Önde.'),
  ex('"How often does she practise the piano?" — "Haftada üç kez."', ['Sıklık: three times a week'], 'Three times a week.')],
 [mc('Right now, the teacher ___ our exams.', ['marks', 'is marking', 'mark', 'marking'], 1, 'Right now.'),
  mc('"Twentieth" hangi sayıdır?', ['2.', '12.', '20.', '200'], 2, '20th.'),
  mc('They ___ in the library every Friday.', ['study', 'are studying', 'studies', 'is studying'], 0, 'Every Friday.'),
  mc('We are working in pairs, ___?', ["aren't we", "don't we", 'are we', "isn't we"], 0, 'Olumlu → aren\'t we.'),
  mc('Which word means "tekrar etmek / sınava çalışmak"?', ['revise', 'count', 'share', 'mark'], 0, 'Revise.'),
  mc('"500" İngilizce nasıl yazılır?', ['five hundred', 'fifty', 'five thousand', 'fifteen'], 0, 'Five hundred.'),
  dy('"Together" birlikte demektir.', True, 'Together.'),
  dy('"She is reading every day." doğal bir rutin cümlesidir.', False, 'She reads every day.'),
  ka('"Birinci" İngilizcede hangi sıra sayısıdır?', ['first', '1st'], 'First.'),
  ka('Boşluğu doldurunuz: "I ___ (write) in my diary at the moment."', ['am writing', "'m writing", 'im writing'], 'am writing.')])

# ---------- Tema 3: Personal Life ----------
unite(D, 3, 'Personal Life', 12, C(3, 'L3', 'R3', 'V1', 'G1', 'S3', 'W3'), [
 konu(1, 'Appearance, clothes and possessions', ['ENG.6.3.V1 Dış görünüş, kıyafet ve aksesuarları tanımlar', 'ENG.6.3.G1 Have/has got ve whose ile sahiplik bildirir'], [
  ('Görünüş ve aksesuarlar', tablo(['Kelime', 'Türkçe'], ['bracelet', 'bilezik'], ['necklace', 'kolye'], ['wallet / purse', 'cüzdan'], ['trainers', 'spor ayakkabı'], ['swimsuit', 'mayo'], ['pocket', 'cep'], ['ankle / knee', 'ayak bileği / diz'], ['attractive / lovely', 'çekici / sevimli']) +
   "<p><i>He seems tired. She looks lovely in that dress.</i> (seem/look = görünmek)</p>"),
  ('Have got ve Whose', tablo(['Yapı', 'Örnek'], ['I/you/we/they have got', 'I have got a new swimsuit.'], ['he/she/it has got', 'She has got a lovely necklace.'], ['Olumsuz', "He hasn't got a wallet."], ['Soru', 'Have you got trainers? — Yes, I have.']) +
   "<p><b>Whose</b> = kimin: <i>Whose wallet is this? — It's Can's. / It's mine.</i></p>")],
  [ex('"Whose bracelet is this?" — Bu Elif\'in. Cevabı yazınız.', ["Sahiplik: Elif's", "It's Elif's."], "It's Elif's."),
   ex('"My brother ___ got a black wallet." boşluğa ne gelir?', ['Özne tekil (he)', 'has got'], 'has')],
  [mc('___ trainers are these? — They are Murat\'s.', ['Who', 'Whose', 'What', 'Where'], 1, 'Kimin → Whose.'),
   mc('They ___ got colourful swimsuits.', ['has', 'have', 'is', 'are'], 1, 'They have got.'),
   mc('You wear a ___ around your wrist.', ['bracelet', 'necklace', 'swimsuit', 'pocket'], 0, 'Bilezik.'),
   dy('"Has she got a purse?" — "Yes, she has." doğru bir cevaptır.', True, 'Kısa cevap.'),
   dy('"knee" dirsek demektir.', False, 'Diz.'),
   ka('"Spor ayakkabı" İngiliz İngilizcesinde nedir?', ['trainers'], 'Trainers.')]),
 konu(2, 'Personality and comparisons', ['ENG.6.3.S3 Kişilik özelliklerini anlatır ve karşılaştırır', 'ENG.6.3.G1 Karşılaştırma ve üstünlük derecelerini kullanır'], [
  ('Kişilik sıfatları', tablo(['Sıfat', 'Türkçe', 'Sıfat', 'Türkçe'], ['clever', 'zeki', 'lazy', 'tembel'], ['polite', 'kibar', 'rude', 'kaba'], ['patient', 'sabırlı', 'caring', 'şefkatli'], ['tidy', 'düzenli', 'serious', 'ciddi'], ['independent', 'bağımsız', 'organised', 'düzenli/planlı'], ['social', 'sosyal', 'focused', 'odaklı'])),
  ('Comparative ve superlative (düzenli/düzensiz)', tablo(['Sıfat', 'Comparative', 'Superlative'], ['tall', 'taller than', 'the tallest'], ['lazy', 'lazier than', 'the laziest'], ['patient', 'more patient than', 'the most patient'], ['good', 'better than', 'the best'], ['bad', 'worse than', 'the worst'], ['far', 'farther/further', 'the farthest']) +
   "<p><i>She is taller than her sister. She is the tallest person in the room. My grandmother is the most patient person in our family.</i></p>")],
  [ex('"Ece always says please and thank you." Ece nasıl biridir?', ['Lütfen ve teşekkürler diyen biri kibardır'], 'polite'),
   ex('"Bora is ___ (organised) than his brother." boşluğunu doldurunuz.', ['organised uzun sıfat', 'more … than'], 'more organised')],
  [mc('He never helps at home and sleeps all day. He is ___.', ['lazy', 'clever', 'polite', 'tidy'], 0, 'Tembel.'),
   mc('My dad is ___ person in our family.', ['taller', 'the tallest', 'tallest', 'more tall'], 1, 'Superlative.'),
   mc('This is ___ film of the year.', ['the worst', 'the baddest', 'worse', 'the most bad'], 0, 'bad → the worst.'),
   dy('"Rude" kaba demektir.', True, 'Rude.'),
   dy('"lazy" sıfatının comparative hali "more lazy"dir.', False, 'lazier.'),
   ka('"Sabırlı" İngilizcede nedir?', ['patient'], 'Patient.')])],
 [ex('Metin: "This is my cousin Deniz. He has got short, wavy hair. He is the cleverest student in his class, but he is a bit lazy. He has got a new bracelet." Deniz\'in olumsuz özelliği nedir?', ['"but he is a bit lazy"'], 'Biraz tembel.'),
  ex('"Whose glasses are these?" — Onlar benim. Cevabı yazınız.', ['benim (iyelik zamiri) → mine'], "They're mine.")],
 [mc('Which word describes personality?', ['caring', 'tall', 'wavy', 'short'], 0, 'Şefkatli.'),
  mc('Have you got a wallet? — No, I ___.', ["haven't", "hasn't", "don't", "am not"], 0, "No, I haven't."),
  mc('My sister is ___ than me.', ['tidyer', 'tidier', 'more tidy', 'tidiest'], 1, 'tidy → tidier.'),
  mc('___ necklace is it? — It\'s my mum\'s.', ['Who', 'Whose', 'Which', 'What'], 1, 'Whose.'),
  mc('Ayşe is ___ girl in the team.', ['the most independent', 'more independent', 'independenter', 'most independent than'], 0, 'Superlative.'),
  mc('"He seems happy." Seem ne demektir?', ['görünmek', 'giymek', 'sahip olmak', 'koşmak'], 0, 'Görünmek.'),
  dy('"She has got a swimsuit" ifadesinde sahiplik vardır.', True, 'Have got.'),
  dy('"better" sözcüğü "good" sıfatının üstünlük (superlative) halidir.', False, 'Comparative halidir; superlative the best.'),
  ka('"Kibar" İngilizcede hangi sıfattır?', ['polite'], 'Polite.'),
  ka('Boşluğu doldurunuz: "He is the ___ (funny) boy in our class."', ['funniest'], 'Funniest.')])

# ---------- Tema 4: Family Life ----------
unite(D, 4, 'Family Life', 12, C(4, 'L3', 'R3', 'V1', 'G1', 'S4', 'W4'), [
 konu(1, 'Jobs, workplaces and routines', ['ENG.6.4.V1 Meslekleri, iş yerlerini ve iş rutinlerini adlandırır', 'ENG.6.4.G1 Which, when/while ve dönüşlü zamirleri kullanır'], [
  ('Meslekler ve iş yerleri', tablo(['Meslek', 'İş yeri'], ['dentist (diş hekimi)', 'clinic / hospital'], ['pilot', 'plane / airport'], ['journalist / reporter (gazeteci / muhabir)', 'newspaper / TV channel'], ['lawyer (avukat)', 'court / office'], ['engineer (mühendis)', 'factory / construction'], ['cook (aşçı)', 'restaurant'], ['soldier (asker)', 'army']) +
   "<p><i>employer</i> (işveren) – <i>employee</i> (çalışan); <i>earn money</i> (para kazanmak).</p>"),
  ('Which, when/while ve dönüşlü zamirler', "<p><b>Which</b> seçenekler arasında sorar: <i>Which job does your cousin do? Which room is upstairs?</i></p><p><b>when</b> (-dığında), <b>while</b> (-iken): <i>The cook prepares the food <b>when</b> the guests arrive. I wait outside <b>while</b> you are in the meeting.</i></p>" + tablo(['Zamir', 'Dönüşlü zamir'], ['I', 'myself'], ['you', 'yourself'], ['he / she', 'himself / herself'], ['we', 'ourselves'], ['they', 'themselves']) + "<p><i>The reporter is introducing <b>herself</b> to the audience.</i></p>")],
  [ex('"Where does a dentist work?" sorusunu cevaplayınız.', ['Diş hekimi klinikte veya hastanede çalışır'], 'In a clinic (or a hospital).'),
   ex('"He fixed the bike by ___." (kendisi)', ['he → himself'], 'himself')],
  [mc('A ___ flies a plane.', ['pilot', 'lawyer', 'cook', 'designer'], 0, 'Pilot.'),
   mc('___ room is yours? — The blue one.', ['Who', 'Which', 'When', 'Whose'], 1, 'Seçim → Which.'),
   mc('We enjoyed ___ at the party.', ['ourselves', 'themselves', 'myself', 'yourself'], 0, 'we → ourselves.'),
   dy('"Employer" işveren demektir.', True, 'Employer.'),
   dy('A journalist works in a factory.', False, 'Gazete/TV.'),
   ka('"Avukat" İngilizcede nedir?', ['lawyer', 'a lawyer'], 'Lawyer.')]),
 konu(2, 'Homes and future arrangements', ['ENG.6.4.S4 Ev türlerini ve eşyalarını anlatır', 'ENG.6.4.G1 Gelecek için şimdiki zaman ve geniş zamanı kullanır'], [
  ('Ev ve eşyalar', tablo(['Kelime', 'Türkçe'], ['upstairs / downstairs', 'üst kat / alt kat'], ['curtain', 'perde'], ['carpet', 'halı'], ['pillow / blanket', 'yastık / battaniye'], ['drawer', 'çekmece'], ['sink', 'lavabo'], ['cooker', 'ocak'], ['entrance', 'giriş'])),
  ('Gelecek planları ve tarifeler', tablo(['Yapı', 'Kullanım', 'Örnek'], ['Present Progressive', 'Kesinleşmiş planlar', 'We are moving to a new apartment next week.'], ['Simple Present', 'Tarife, program', 'The plane to London takes off at 9:15 tomorrow morning.']) +
   "<p class='not'>İpucu: Otobüs, tren, uçak, ders programı gibi <b>tarifeli</b> olaylar gelecek anlamında da geniş zamanla söylenir.</p>")],
  [ex('"The train ___ (leave) at 6 p.m. tomorrow." boşluğunu doldurunuz.', ['Tren tarifesi → Simple Present', 'The train → leaves'], 'leaves'),
   ex('"My aunt ___ (visit) us this weekend." (kesin plan)', ['Kesin plan → Present Progressive', 'is visiting'], 'is visiting')],
  [mc('We ___ to Bursa next Saturday. We have got the tickets.', ['move', 'are moving', 'moves', 'moved'], 1, 'Kesin plan.'),
   mc('The film ___ at 8 o\'clock tonight.', ['starts', 'is start', 'starting', 'start'], 0, 'Program.'),
   mc('You put your head on a ___ when you sleep.', ['carpet', 'pillow', 'sink', 'drawer'], 1, 'Yastık.'),
   dy('"Downstairs" alt kat demektir.', True, 'Downstairs.'),
   dy('"The bus leave at 7." doğrudur.', False, 'The bus leaves.'),
   ka('"Perde" İngilizcede nedir?', ['curtain', 'a curtain', 'curtains'], 'Curtain.')])],
 [ex('Metin: "My mother is a journalist. She works for a TV channel. She usually reports the news while I am at school. Next month, we are moving to a bigger flat. My room is going to be upstairs." Aile gelecek ay ne yapacak?', ['"Next month, we are moving to a bigger flat"'], 'Daha büyük bir daireye taşınacaklar.'),
  ex('"I cook dinner ___ my dad sets the table." (-iken)', ['Aynı anda iki iş → while'], 'while')],
 [mc('A ___ works in a court.', ['lawyer', 'pilot', 'cook', 'farmer'], 0, 'Avukat.'),
  mc('She looked at ___ in the mirror.', ['her', 'herself', 'himself', 'she'], 1, 'Dönüşlü.'),
  mc('The meeting ___ at 10 a.m. tomorrow.', ['begins', 'is begin', 'begin', 'began'], 0, 'Program.'),
  mc('___ job does your father do? — He is an engineer.', ['Which', 'Who', 'Whose', 'Where'], 0, 'Which job.'),
  mc('We keep socks in a ___.', ['drawer', 'cooker', 'sink', 'roof'], 0, 'Çekmece.'),
  mc('I am visiting my grandparents ___.', ['yesterday', 'next weekend', 'last week', 'every day'], 1, 'Gelecek plan.'),
  dy('"Earn" kazanmak (para) demektir.', True, 'Earn.'),
  dy('"while" sözcüğü "-iken" anlamında kullanılabilir.', True, 'While.'),
  ka('"Mühendis" İngilizcede nedir?', ['engineer', 'an engineer'], 'Engineer.'),
  ka('"They built the treehouse by ___." (kendileri)', ['themselves'], 'Themselves.')])

# ---------- Tema 5: Life in the Neighbourhood and City ----------
unite(D, 5, 'Life in the Neighbourhood and City', 12, C(5, 'L3', 'R3', 'V1', 'G1', 'S5', 'W5'), [
 konu(1, 'Festivals and events: was/were', ['ENG.6.5.V1 Şehirdeki festival ve etkinliklerle ilgili kelimeleri kullanır', 'ENG.6.5.G1 Geçmiş zamanda was/were ve gerund/infinitive yapılarını kullanır'], [
  ('Festivaller ve etkinlikler', tablo(['Kelime', 'Türkçe'], ['festival', 'festival'], ['audience', 'seyirci'], ['musician', 'müzisyen'], ['perform', 'sahne almak'], ['raise money', 'para toplamak (bağış)'], ['wedding', 'düğün'], ['stage / platform', 'sahne'])),
  ('Was / were ve gerund-infinitive', tablo(['Özne', 'Olumlu', 'Olumsuz'], ['I / he / she / it', 'was', "wasn't"], ['you / we / they', 'were', "weren't"]) +
   "<p><i>The festival <b>was</b> amazing, <b>wasn't it</b>? There <b>weren't</b> many people at the wedding, <b>were there</b>?</i></p><p><b>enjoy / like / love + -ing</b>: <i>I enjoy <b>listening</b> to rock music.</i> <b>plan / want / decide + to</b>: <i>We planned <b>to raise</b> money.</i></p>")],
  [ex('"The concert ___ great yesterday." boşluğa was mı were mi?', ['The concert tekil', 'Geçmiş: was'], 'was'),
   ex('"I enjoy ___ (dance) at festivals." boşluğunu doldurunuz.', ['enjoy\'dan sonra -ing gelir'], 'dancing')],
  [mc('The musicians ___ on the stage last night.', ['was', 'were', 'is', 'are'], 1, 'Çoğul geçmiş.'),
   mc('We decided ___ money for the animals.', ['raising', 'to raise', 'raise', 'raised'], 1, 'decide + to.'),
   mc('The festival was fun, ___?', ["wasn't it", "isn't it", "weren't it", 'was it'], 0, 'Olumlu → wasn\'t it.'),
   dy('"Audience" seyirci demektir.', True, 'Audience.'),
   dy('"They was at the wedding." doğrudur.', False, 'They were.'),
   ka('"Müzisyen" İngilizcede nedir?', ['musician', 'a musician'], 'Musician.')]),
 konu(2, 'Transportation and prepositions', ['ENG.6.5.S5 Şehirdeki ulaşımı ve yolları anlatır', 'ENG.6.5.G1 Yer ve zaman edatlarını, why/when sorularını kullanır'], [
  ('Ulaşım araçları', tablo(['Araç', 'Türkçe'], ['underground / tube (subway)', 'metro'], ['tram', 'tramvay'], ['lorry (truck)', 'kamyon'], ['ship / ferry', 'gemi / vapur'], ['motorcycle', 'motosiklet'], ['van', 'minibüs/kamyonet']) +
   "<p><b>by</b> + araç: <i>by bus, by car, by tram</i>; ama <b>on foot</b> (yürüyerek). <i>overpass</i> (üst geçit), <i>underpass</i> (alt geçit), <i>public transport</i> (toplu taşıma).</p>"),
  ('Edatlar ve sorular', tablo(['Edat', 'Anlam', 'Örnek'], ['in front of / behind', 'önünde / arkasında', 'The bus stop is in front of the bank.'], ['between', 'arasında', 'The café is between the bank and the school.'], ['next to / near', 'yanında / yakınında', 'The truck stopped near the railway.'], ['across / through', 'karşıya / içinden', 'She walked across the road.'], ['on / in / at (zaman)', 'gün / ay-yıl / saat', 'on Monday, in May, at 7 p.m.']) +
   "<p><b>Why</b> (neden) ve <b>When</b> (ne zaman): <i>Why was the train late? — Because of the rain. When did the concert start? — At 7 p.m.</i></p>")],
  [ex('"Okula yürüyerek giderim." İngilizce yazınız.', ['Yürüyerek → on foot'], 'I go to school on foot.'),
   ex('"Why were you late?" — "Trafik yüzünden." Cevabı yazınız.', ['Sebep: Because of …', 'traffic'], 'Because of the traffic.')],
  [mc('I go to work ___ tram.', ['on', 'by', 'in', 'at'], 1, 'by tram.'),
   mc('The concert started ___ 8 p.m.', ['on', 'in', 'at', 'by'], 2, 'Saat → at.'),
   mc('___ did you go to the festival? — Last Sunday.', ['Why', 'When', 'Where', 'Who'], 1, 'Zaman → When.'),
   dy('"Underpass" alt geçit demektir.', True, 'Underpass.'),
   dy('"by foot" doğru kullanımdır.', False, 'on foot.'),
   ka('"Kamyon" İngiliz İngilizcesinde nedir?', ['lorry', 'a lorry'], 'Lorry (AmE: truck).')])],
 [ex('Metin: "Last Saturday, there was a music festival in our neighbourhood. I went there by tram with my friends. The musicians were great and the audience was very happy. We planned to raise money for a library." Konuşan kişi festivale nasıl gitti?', ['"I went there by tram"'], 'Tramvayla.'),
  ex('"The bank is between the café and the park." Banka nerededir?', ['between = arasında'], 'Kafe ile parkın arasında.')],
 [mc('There ___ a lot of people at the festival.', ['was', 'were', 'is', 'be'], 1, 'Çoğul geçmiş.'),
  mc('She loves ___ her bike in the park.', ['ride', 'riding', 'to riding', 'rides'], 1, 'love + -ing.'),
  mc('The museum is ___ the school. (arkasında)', ['behind', 'in front of', 'between', 'on'], 0, 'Behind.'),
  mc('We go to Kadıköy ___ ferry.', ['by', 'on', 'with', 'in'], 0, 'by ferry.'),
  mc('Why was the train late?', ['At 9 o\'clock.', 'Because of the snow.', 'By train.', 'In the station.'], 1, 'Sebep.'),
  mc('The wedding wasn\'t crowded, ___?', ['was it', "wasn't it", 'were it', 'is it'], 0, 'Olumsuz → was it.'),
  dy('"Public transport" toplu taşıma demektir.', True, 'Public transport.'),
  dy('"in Monday" doğru kullanımdır.', False, 'on Monday.'),
  ka('"Metro" İngiliz İngilizcesinde (tube dışında) nedir?', ['underground', 'the underground'], 'Underground.'),
  ka('Boşluğu doldurunuz: "I ___ at the concert yesterday." (to be)', ['was'], 'Was.')])

# ---------- Tema 6: Life in the World and Culture ----------
unite(D, 6, 'Life in the World and Culture', 9, C(6, 'L3', 'R3', 'V1', 'G1', 'S6', 'W6'), [
 konu(1, 'Countries, nationalities and languages', ['ENG.6.6.V1 Ülke, milliyet ve dilleri adlandırır', 'ENG.6.6.R3 Farklı kültürlerle ilgili kısa metinleri anlar'], [
  ('Ülke – milliyet – dil', tablo(['Ülke', 'Milliyet', 'Dil'], ['Türkiye', 'Turkish', 'Turkish'], ['Germany', 'German', 'German'], ['Austria', 'Austrian', 'German'], ['Greece', 'Greek', 'Greek'], ['the Netherlands', 'Dutch', 'Dutch'], ['Belgium', 'Belgian', 'Dutch, French, German'], ['Poland', 'Polish', 'Polish'], ['Sweden', 'Swedish', 'Swedish'], ['India', 'Indian', 'Hindi, English']) +
   "<p><i>Where are you from? — I'm from Poland. I'm Polish. I speak Polish.</i></p>"),
  ('Kültür kelimeleri', tablo(['Kelime', 'Türkçe'], ['capital', 'başkent'], ['tradition', 'gelenek'], ['heritage', 'miras'], ['official language', 'resmî dil'], ['foreign', 'yabancı'], ['nation', 'ulus'])) ],
  [ex('"Maria is from Spain. She is ___. She speaks ___." boşlukları doldurunuz.', ['İspanya → Spanish (milliyet)', 'Dil: Spanish'], 'Spanish / Spanish'),
   ex('Avusturya\'da hangi dil konuşulur?', ['Austria → Austrian (milliyet)', 'Resmî dil Almanca'], 'German')],
  [mc('People from the Netherlands are ___.', ['Dutch', 'Danish', 'Swedish', 'Polish'], 0, 'Hollandalı.'),
   mc('The capital of Türkiye is ___.', ['İstanbul', 'Ankara', 'İzmir', 'Bursa'], 1, 'Ankara.'),
   mc('He is from Greece. He is ___.', ['German', 'Greek', 'Greece', 'Grecian'], 1, 'Greek.'),
   dy('"Heritage" miras demektir.', True, 'Heritage.'),
   dy('People in Sweden speak Danish.', False, 'Swedish.'),
   ka('"Almanya" İngilizcede nedir?', ['germany'], 'Germany.')]),
 konu(2, 'World food and the Simple Past', ['ENG.6.6.S6 Farklı ülkelerin yemekleri ve etkinlikleri hakkında konuşur', 'ENG.6.6.G1 Düzenli fiillerle geçmiş zamanı ve soru eklerini kullanır'], [
  ('Dünya mutfakları', tablo(['Kelime', 'Türkçe'], ['cuisine', 'mutfak (yemek kültürü)'], ['ingredient', 'malzeme'], ['dish', 'yemek (tabak)'], ['dumplings', 'mantı/hamur tatlısı türü'], ['street food', 'sokak yemeği'], ['spicy / sour / bitter', 'acı-baharatlı / ekşi / acı (tat)'], ['crunchy / crispy', 'çıtır'])),
  ('Simple Past (düzenli fiiller)', "<p>Düzenli fiillere <b>-ed</b> eklenir: <i>visit → visited, enjoy → enjoyed, taste → tasted, try → tried, stop → stopped</i>.</p>" + tablo(['Olumlu', 'Olumsuz', 'Soru'], ['We enjoyed the cuisine.', "We didn't enjoy …", 'Did you enjoy …?']) +
   "<p>Question tag: <i>They visited the capital of Greece, <b>didn't they</b>? She didn't taste the soup, <b>did she</b>?</i></p>")],
  [ex('"Last summer we ___ (try) Italian pasta." boşluğunu doldurunuz.', ['try ünsüz + y ile bitiyor', 'y → i + ed: tried'], 'tried'),
   ex('"You tasted the dumplings, ___?" soru ekini yazınız.', ['Olumlu geçmiş zaman', "didn't you"], "didn't you")],
  [mc('We ___ the food festival last weekend.', ['visit', 'visited', 'visits', 'are visiting'], 1, 'Last weekend.'),
   mc('Lemons are ___.', ['sour', 'sweet', 'crunchy', 'bitter'], 0, 'Ekşi.'),
   mc('She didn\'t like the dish, ___?', ['did she', "didn't she", 'does she', 'was she'], 0, 'Olumsuz → did she.'),
   dy('"Ingredient" malzeme demektir.', True, 'Ingredient.'),
   dy('"Did you enjoyed the meal?" doğrudur.', False, 'Did you enjoy.'),
   ka('"stop" fiilinin geçmiş hali nedir?', ['stopped'], 'Stopped.')])],
 [ex('Metin: "Last year, I visited Belgium with my family. People there speak Dutch, French and German. We tasted Belgian waffles and we enjoyed the street food." Belçika\'da hangi diller konuşulur?', ['"People there speak Dutch, French and German"'], 'Felemenkçe (Dutch), Fransızca ve Almanca.'),
  ex('"Enjoy your meal!" ifadesinin Türkçe karşılığı nedir?', ['Yemekten önce söylenen dilek'], 'Afiyet olsun!')],
 [mc('People in Poland speak ___.', ['Polish', 'Dutch', 'Greek', 'Danish'], 0, 'Lehçe.'),
  mc('Indian food is often ___.', ['spicy', 'bitter', 'sour', 'tasteless'], 0, 'Baharatlı.'),
  mc('They ___ the museum yesterday.', ["didn't visit", "didn't visited", "don't visit", "not visited"], 0, "didn't + yalın fiil."),
  mc('Which is a nationality?', ['Sweden', 'Swedish', 'Stockholm', 'Swede-land'], 1, 'İsveçli.'),
  mc('We ___ in Athens for three days.', ['stayed', 'stay', 'staied', 'stays'], 0, 'stay → stayed.'),
  mc('"Did you like the dumplings?" — "Yes, I ___."', ['did', 'do', 'was', 'liked'], 0, 'Yes, I did.'),
  dy('"Foreign" yabancı demektir.', True, 'Foreign.'),
  dy('"Austria" ile "Australia" aynı ülkedir.', False, 'Avusturya ve Avustralya farklı.'),
  ka('"Başkent" İngilizcede nedir?', ['capital', 'a capital', 'the capital'], 'Capital.'),
  ka('"They cooked dinner, ___ they?"', ["didn't", 'didnt'], "didn't.")])

# ---------- Tema 7: Life in Nature ----------
unite(D, 7, 'Life in Nature', 12, C(7, 'L3', 'R3', 'V1', 'G1', 'S2', 'W2'), [
 konu(1, 'Activities in nature and irregular past', ['ENG.6.7.V1 Doğadaki etkinlikleri adlandırır', 'ENG.6.7.G1 Düzensiz fiillerle geçmiş zamanı ve soru eklerini kullanır'], [
  ('Doğa etkinlikleri', tablo(['Etkinlik', 'Türkçe'], ['hiking', 'doğa yürüyüşü'], ['rafting', 'rafting'], ['sailing', 'yelken'], ['climbing', 'tırmanış'], ['camping', 'kamp'], ['snowboarding / skiing', 'snowboard / kayak'], ['picking fruit', 'meyve toplamak'])),
  ('Düzensiz fiiller', tablo(['Fiil', 'Geçmiş', 'Fiil', 'Geçmiş'], ['go', 'went', 'see', 'saw'], ['make', 'made', 'take', 'took'], ['ride', 'rode', 'swim', 'swam'], ['become', 'became', 'catch', 'caught'], ['have', 'had', 'eat', 'ate']) +
   "<p><i>We <b>went</b> hiking last weekend. Energy use <b>became</b> less sustainable, <b>didn't it</b>?</i></p>")],
  [ex('"Yesterday we ___ (go) rafting." boşluğunu doldurunuz.', ['go düzensiz bir fiil', 'Geçmiş hali went'], 'went'),
   ex('"They caught a big fish, ___?" soru ekini yazınız.', ['Olumlu geçmiş zaman', "didn't they"], "didn't they")],
  [mc('She ___ a horse in the forest last summer.', ['rided', 'rode', 'ride', 'rides'], 1, 'ride → rode.'),
   mc('Which activity do you do on a mountain?', ['sailing', 'climbing', 'rafting', 'surfing'], 1, 'Tırmanış.'),
   mc('We ___ a lot of birds in the national park.', ['saw', 'seed', 'seen', 'see'], 0, 'see → saw.'),
   dy('"swim" fiilinin geçmiş hali "swam"dır.', True, 'Swam.'),
   dy('"Hiking" yelken sporu demektir.', False, 'Doğa yürüyüşü.'),
   ka('"take" fiilinin geçmiş hali nedir?', ['took'], 'Took.')]),
 konu(2, 'Environmental problems and solutions', ['ENG.6.7.S2 Çevre sorunlarını ve çözümlerini tartışır', 'ENG.6.7.G1 Must ve have to ile zorunluluk bildirir'], [
  ('Çevre sorunları', tablo(['Kelime', 'Türkçe'], ['pollution', 'kirlilik'], ['rubbish', 'çöp'], ['smoke', 'duman'], ['destroy', 'yok etmek'], ['protect / save', 'korumak / kurtarmak'], ['recycle', 'geri dönüştürmek'], ['reduce / reuse', 'azaltmak / yeniden kullanmak'], ['prevent', 'önlemek'])),
  ('Must / have to', tablo(['Yapı', 'Örnek', 'Anlam'], ['must', 'We must reduce plastic waste.', 'Zorunluluk (konuşanın düşüncesi)'], ['have to / has to', 'Factories have to stop polluting rivers.', 'Dış zorunluluk / kural'], ["mustn't", "You mustn't throw rubbish into the sea.", 'Yasak'], ["don't have to", "You don't have to buy new bags.", 'Gerek yok']) +
   "<p class='not'><b>mustn't</b> (yasak) ile <b>don't have to</b> (gerek yok) farklıdır!</p>")],
  [ex('"We ___ protect the forests." (zorunluluk)', ['Zorunluluk → must'], 'must'),
   ex('"She ___ (have to) recycle the bottles." boşluğunu doldurunuz.', ['She tekil', 'has to'], 'has to')],
  [mc('Cars and factories cause air ___.', ['pollution', 'recycling', 'energy', 'heat'], 0, 'Kirlilik.'),
   mc('You ___ cut down trees. It is forbidden.', ["mustn't", "don't have to", 'must', 'have to'], 0, 'Yasak.'),
   mc('He ___ to save energy at home.', ['have', 'has', 'must', 'is'], 1, 'has to.'),
   dy('"Recycle" geri dönüştürmek demektir.', True, 'Recycle.'),
   dy('"You don\'t have to" yasak anlamı taşır.', False, 'Gerek yok anlamı taşır.'),
   ka('"Korumak" İngilizcede hangi fiildir?', ['protect', 'to protect'], 'Protect.')])],
 [ex('Metin: "Last month, our class went to the beach. We saw a lot of plastic bottles on the sand. We collected them and took them to a recycling centre. We must reduce plastic waste." Öğrenciler şişeleri nereye götürdü?', ['"took them to a recycling centre"'], 'Geri dönüşüm merkezine.'),
  ex('"You mustn\'t" ile "You don\'t have to" arasındaki farkı açıklayınız.', ["mustn't = yasaktır", "don't have to = zorunlu değilsin"], "mustn't yasak, don't have to gerek yok demektir.")],
 [mc('We ___ camping by the lake last weekend.', ['go', 'went', 'goed', 'gone'], 1, 'went.'),
  mc('Which one helps the environment?', ['using plastic bags', 'recycling paper', 'wasting water', 'burning rubbish'], 1, 'Geri dönüşüm.'),
  mc('Factories ___ stop polluting the rivers.', ['have to', 'has to', "doesn't have", 'having to'], 0, 'Factories → have to.'),
  mc('They ate sandwiches on the mountain, ___?', ["didn't they", 'did they', "weren't they", "don't they"], 0, 'Olumlu → didn\'t they.'),
  mc('"Reduce" ne demektir?', ['azaltmak', 'artırmak', 'yok etmek', 'yakmak'], 0, 'Azaltmak.'),
  mc('Rafting is an activity on a ___.', ['river', 'desert', 'mountain top', 'farm'], 0, 'Nehir.'),
  dy('"Became" fiili "become" fiilinin geçmiş halidir.', True, 'Become → became.'),
  dy('"Smoke" duman demektir.', True, 'Smoke.'),
  ka('"make" fiilinin geçmiş hali nedir?', ['made'], 'Made.'),
  ka('"You ___ throw rubbish into the sea." (yasak, olumsuz modal)', ["mustn't", 'mustnt', 'must not'], "mustn't.")])

# ---------- Tema 8: Life in the Universe and Future ----------
unite(D, 8, 'Life in the Universe and Future', 12, C(8, 'L3', 'R3', 'V1', 'G1', 'S3', 'W3'), [
 konu(1, 'Planets and extreme weather', ['ENG.6.8.V1 Gezegenleri ve aşırı hava olaylarını adlandırır', 'ENG.6.8.R3 Uzay ve hava olaylarıyla ilgili metinleri anlar'], [
  ('Gezegenler', tablo(['Gezegen', 'Özellik'], ['Mercury', 'Güneş\'e en yakın gezegen'], ['Venus', 'En sıcak gezegen'], ['Earth', 'Üzerinde yaşam olan gezegen'], ['Mars', 'Kızıl gezegen'], ['Jupiter', 'En büyük gezegen'], ['Saturn', 'Halkalarıyla ünlü'], ['Uranus / Neptune', 'Soğuk, uzak gezegenler']) +
   "<p>Kelimeler: <i>orbit (yörünge), atmosphere (atmosfer), the Sun, the Moon, bright (parlak), far (uzak), close (yakın)</i>.</p>"),
  ('Aşırı hava olayları', tablo(['Kelime', 'Türkçe'], ['storm / thunderstorm', 'fırtına / gök gürültülü fırtına'], ['lightning / thunder', 'şimşek / gök gürültüsü'], ['flood', 'sel'], ['drought', 'kuraklık'], ['tornado / hurricane', 'hortum / kasırga'], ['blizzard', 'kar fırtınası'], ['freezing', 'dondurucu']))],
  [ex('"Which planet is the biggest?" sorusunu cevaplayınız.', ['Güneş Sistemi\'nin en büyük gezegeni Jüpiter'], 'Jupiter is the biggest planet.'),
   ex('Uzun süre yağmur yağmaması hangi doğa olayıdır?', ['Yağmursuzluk → kuraklık'], 'drought')],
  [mc('Which planet is famous for its rings?', ['Mars', 'Saturn', 'Mercury', 'Venus'], 1, 'Satürn.'),
   mc('A ___ is a very strong snowstorm.', ['blizzard', 'flood', 'drought', 'tornado'], 0, 'Kar fırtınası.'),
   mc('The Earth moves around the Sun in an ___.', ['orbit', 'atmosphere', 'ocean', 'island'], 0, 'Yörünge.'),
   dy('Mars is called the Red Planet.', True, 'Kızıl gezegen.'),
   dy('"Flood" kuraklık demektir.', False, 'Sel.'),
   ka('"Şimşek" İngilizcede nedir?', ['lightning'], 'Lightning.')]),
 konu(2, 'Life on Earth in the future', ['ENG.6.8.S3 Gelecekle ilgili tahmin ve planlarını anlatır', 'ENG.6.8.G1 Be going to, will ve gelecek zaman soru eklerini kullanır'], [
  ('Will ve be going to', tablo(['Yapı', 'Kullanım', 'Örnek'], ['be going to', 'Plan / niyet', 'Scientists are going to build new space stations.'], ['will', 'Tahmin (I think …)', 'I think new planets will have water.'], ["won't", 'Olumsuz tahmin', "People won't live on Mars soon."]) +
   "<p>Tahmin kelimeleri: <i>I think, I hope, I expect, I suppose, probably, maybe</i>.</p>"),
  ('Gelecek zaman soru ekleri', "<p><i>The Earth will become warmer if we don't act quickly, <b>won't it</b>?</i></p><p><i>They are going to build robots, <b>aren't they</b>?</i></p><p>Kelimeler: <i>technology, population (nüfus), invent (icat etmek), predict (tahmin etmek), run out (tükenmek), source (kaynak)</i>.</p>")],
  [ex('"I think robots ___ (do) our homework in the future." (tahmin)', ['Tahmin → will', 'will + yalın fiil'], 'will do'),
   ex('"People will live on the Moon, ___?" soru ekini yazınız.', ['Olumlu will', "won't they"], "won't they")],
  [mc('Look at the clouds! It ___ rain.', ['is going to', 'will be', 'going', 'is go to'], 0, 'Kanıta dayalı → going to.'),
   mc('I hope we ___ find clean energy sources.', ['will', 'are', 'going', 'did'], 0, 'Tahmin/umut → will.'),
   mc('Oil will run out one day, ___?', ["won't it", "will it", "doesn't it", "isn't it"], 0, 'Olumlu → won\'t it.'),
   dy('"Population" nüfus demektir.', True, 'Population.'),
   dy('"won\'t" sözcüğü "will not"ın kısaltmasıdır.', True, 'won\'t = will not.'),
   ka('"İcat etmek" İngilizcede hangi fiildir?', ['invent', 'to invent'], 'Invent.')])],
 [ex('Metin: "In the future, people will probably travel to Mars. Scientists are going to send a new rocket next year. I think there will be flying cars, but there won\'t be enough water for everyone." Bilim insanları gelecek yıl ne yapacak?', ['"Scientists are going to send a new rocket next year"'], 'Yeni bir roket gönderecekler.'),
  ex('"Venus is ___ (hot) planet in our solar system."', ['Superlative → the hottest'], 'the hottest')],
 [mc('Which planet is the closest to the Sun?', ['Mercury', 'Neptune', 'Mars', 'Earth'], 0, 'Merkür.'),
  mc('There was a ___ and many houses were under water.', ['flood', 'drought', 'blizzard', 'orbit'], 0, 'Sel.'),
  mc('I think cars ___ fly in 2050.', ['will', 'are', 'did', 'going'], 0, 'Tahmin.'),
  mc('We ___ visit the planetarium tomorrow. We have tickets.', ['are going to', 'will be', 'went', 'go to'], 0, 'Plan.'),
  mc('"Predict" ne demektir?', ['tahmin etmek', 'icat etmek', 'yok etmek', 'korumak'], 0, 'Tahmin.'),
  mc('Scientists are going to study Mars, ___?', ["aren't they", "won't they", "don't they", 'are they'], 0, 'going to → aren\'t they.'),
  dy('"Freezing" dondurucu soğuk demektir.', True, 'Freezing.'),
  dy('Jupiter is smaller than the Earth.', False, 'Jüpiter çok daha büyük.'),
  ka('"Atmosfer" İngilizcede nedir?', ['atmosphere', 'the atmosphere'], 'Atmosphere.'),
  ka('"will not" ifadesinin kısaltması nedir?', ["won't", 'wont'], "won't.")])
