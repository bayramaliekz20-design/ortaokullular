"""5. sınıf İngilizce (TYMM, 2026-2027) ünite kaynaklarını üretir: icerik/g5-ing/uN.json
Tema, alt tema, hedef kelime ve dil yapıları MEB 2026-2027 taslak yıllık çerçeve planından alınmıştır (ENG.5.x.y)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, kn, ex, konu, unite
D = 'g5-ing'
def C(u, *k): return [f'ENG.5.{u}.{x}' for x in k]

# ---------- Tema 1: School Life ----------
unite(D, 1, 'School Life', 12, C(1, 'L1', 'R3', 'V1', 'G1', 'S1', 'W1'), [
 konu(1, 'People, places and rules at school', ['ENG.5.1.V1 Okuldaki kişi, yer ve kurallarla ilgili kelimeleri kullanır', 'ENG.5.1.G1 To be, mustn\'t/can\'t ve emir cümlelerini kullanır'], [
  ('Okuldaki kişiler ve yerler', tablo(['İngilizce', 'Türkçe'], ['headmaster / headmistress', 'okul müdürü (erkek / kadın)'], ['secretary', 'sekreter'], ['coach', 'antrenör'], ['library', 'kütüphane'], ['canteen', 'kantin'], ['lab (laboratory)', 'laboratuvar'], ['sports field', 'spor sahası'], ['conference hall', 'konferans salonu'], ['notice board', 'duyuru panosu'], ['gate', 'okul kapısı']) +
   "<p><b>To be (am/is/are):</b> I <b>am</b> a student. She <b>is</b> our coach. They <b>are</b> in the library.</p>"),
  ('Okul kuralları', "<p>Yasakları <b>mustn't</b> veya <b>can't</b> ile; talimatları <b>emir cümlesi (imperative)</b> ile söyleriz.</p>" + tablo(['Yapı', 'Örnek', 'Anlamı'], ["mustn't + fiil", "You mustn't run in the corridor.", 'Koridorda koşmamalısın.'], ["can't + fiil", "You can't eat in the library.", 'Kütüphanede yemek yiyemezsin.'], ['Emir (olumlu)', 'Wear your uniform.', 'Üniformanı giy.'], ['Emir (olumsuz)', "Don't shout!", 'Bağırma!']) +
   "<p class='not'>İpucu: Emir cümlesi özne almaz ve fiilin yalın hâliyle başlar: <i>Be on time. Line up!</i></p>")],
  [ex('"You ___ shout in the library." cümlesindeki boşluğa hangisi gelir? (must / mustn\'t)', ['Kütüphanede bağırmak bir yasaktır', 'Yasak mustn\'t ile anlatılır'], "mustn't"),
   ex('"Where can you eat a sandwich at school?" sorusunu cevaplayınız.', ['Okulda yemek yenen yer: canteen', 'Cevap cümlesi: You can eat it in the canteen.'], 'In the canteen.')],
  [mc('Students play football on the ___.', ['library', 'sports field', 'notice board', 'lab'], 1, 'Futbol spor sahasında oynanır.'),
   mc('"Don\'t run!" hangi tür cümledir?', ['Soru', 'Olumsuz emir', 'Olumlu emir', 'Ünlem değil, soru'], 1, "Don't + fiil = olumsuz emir."),
   mc('We do experiments in the ___.', ['canteen', 'gate', 'lab', 'corridor'], 2, 'Deney laboratuvarda yapılır.'),
   dy('"You mustn\'t be late." cümlesi bir yasağı anlatır.', True, "mustn't = yasak."),
   dy('"She are our teacher." cümlesi doğrudur.', False, 'She is our teacher.'),
   ka('Okul duyurularının asıldığı pano İngilizcede nedir? (iki kelime)', ['notice board', 'noticeboard'], 'Notice board.')]),
 konu(2, 'Clubs, countries and celebrations', ['ENG.5.1.S1 Okul kulüpleri ve sevdiği etkinlikler hakkında konuşur', 'ENG.5.1.R3 Ülkeler ve milli günlerle ilgili kısa metinleri anlar'], [
  ('Kulüpler ve "Do you like …ing?"', tablo(['Kulüp', 'Etkinlik'], ['chess club', 'playing chess'], ['drama club', 'acting'], ['science club', 'doing experiments'], ['music club', 'playing the guitar'], ['folk dance club', 'dancing'], ['environment club', 'planting trees']) +
   "<p><b>Do you like + fiil-ing?</b> → <i>Do you like playing chess?</i> — <i>Yes, I do. / No, I don't.</i></p><p>Kişi zamirleri: <b>I, you, he, she, it, we, they</b>. <i>He loves acting. They like dancing.</i></p>"),
  ('Ülkeler, a/an/the ve milli günler', tablo(['Ülke', 'Örnek cümle'], ['Türkiye', 'Ankara is the capital of Türkiye.'], ['France', 'The Eiffel Tower is in France.'], ['Japan', 'Tokyo is in Japan.'], ['the UK', 'London is in the UK.'], ['Azerbaijan', 'Baku is in Azerbaijan.']) +
   "<p><b>a</b>: ünsüzle başlayan sözcük (a club), <b>an</b>: ünlü sesle başlayan sözcük (an art club), <b>the</b>: bilinen, tek olan şey (the Eiffel Tower).</p><p><b>Wh- soruları:</b> <i>Who</i> (kim) – <i>Who is your teacher?</i>; <i>What</i> (ne) – <i>What is your favourite club?</i></p><p>Milli günler: 29 October Republic Day, 23 April National Sovereignty and Children's Day, 19 May Commemoration of Atatürk, Youth and Sports Day.</p>")],
  [ex('"___ art club" boşluğuna a mı an mi gelir?', ['art sözcüğü ünlü ses (a) ile başlıyor', 'Ünlü sesten önce an kullanılır'], 'an art club'),
   ex('Ece: "Do you like playing chess?" Can: "No, I don\'t. I like acting." Can hangi kulübe katılmalıdır?', ['Can satranç oynamayı sevmiyor', 'Oyunculuğu (acting) seviyor', 'Oyunculuk drama kulübünde yapılır'], 'Drama club')],
  [mc('Which club is good for a student who likes doing experiments?', ['music club', 'science club', 'chess club', 'ballet club'], 1, 'Deney → science club.'),
   mc('___ is your English teacher? — Mrs. Kaya.', ['What', 'Who', 'Where', 'When'], 1, 'Kişi sorulur → Who.'),
   mc('Which is correct?', ['a orange', 'an club', 'an umbrella', 'a apple'], 2, 'umbrella ünlüyle başlar → an.'),
   dy('23 April is National Sovereignty and Children\'s Day.', True, '23 Nisan Ulusal Egemenlik ve Çocuk Bayramı.'),
   dy('"Do you like play football?" doğru bir sorudur.', False, 'Do you like playing football?'),
   ka('"She" yerine erkek biri için hangi zamir kullanılır?', ['he'], 'He.')])],
 [ex('Okul tanıtım metni: "Hello! I am Elif. This is my school. There is a big library and a sports field. Our coach is Mr. Demir. You mustn\'t run in the corridors. I am in the drama club because I love acting." Elif hangi kulüptedir ve okulda hangi kural vardır?', ['"I am in the drama club" cümlesi kulübü verir', '"You mustn\'t run in the corridors" kuralı verir'], 'Drama kulübü; koridorlarda koşmak yasak.'),
  ex('Cümleleri tamamlayınız: "Tokyo is in ___. ___ (o – erkek) likes playing chess."', ['Tokyo Japonya\'nın başkentidir', 'Erkek için he kullanılır'], 'Japan / He')],
 [mc('Our ___ trains the school football team.', ['secretary', 'coach', 'headmaster', 'librarian'], 1, 'Takımı antrenör çalıştırır.'),
  mc('You ___ use your phone in the exam.', ["mustn't", 'must', 'can', 'are'], 0, 'Sınavda telefon yasak.'),
  mc('"Line up, nice and straight!" ne demektir?', ['Sıraya düzgünce girin!', 'Sessiz olun!', 'Oturun!', 'Kitaplarınızı açın!'], 0, 'Line up = sıraya girmek.'),
  mc('The Eiffel Tower is in ___.', ['Italy', 'Spain', 'France', 'Japan'], 2, 'Paris, Fransa.'),
  mc('I ___ a student at Atatürk Middle School.', ['is', 'are', 'am', 'be'], 2, 'I am.'),
  mc('Which one is a rule?', ['I like chess.', "Don't fight!", 'Tokyo is in Japan.', 'He is a coach.'], 1, 'Olumsuz emir kuraldır.'),
  dy('"They" çoğul kişiler için kullanılır.', True, 'Onlar.'),
  dy('"an" sözcüğü ünsüz harfle başlayan kelimeden önce gelir.', False, 'Ünlü sesten önce gelir.'),
  ka('"Okul sekreteri" İngilizcede nasıl söylenir? (school ___)', ['secretary', 'school secretary'], 'School secretary.'),
  ka('Boşluğu doldurunuz: "Do you like ___ (dance)?"', ['dancing'], 'like + -ing → dancing.')])

# ---------- Tema 2: Classroom Life ----------
unite(D, 2, 'Classroom Life', 12, C(2, 'L3', 'R3', 'V1', 'G1', 'S2', 'W2'), [
 konu(1, 'Classroom objects, rules and subjects', ['ENG.5.2.V1 Sınıf eşyaları ve dersleri adlandırır', 'ENG.5.2.G1 There is/are ve nesne zamirlerini kullanır'], [
  ('Sınıf eşyaları ve dersler', tablo(['Sınıf eşyası', 'Türkçe', 'Ders', 'Türkçe'], ['rubber (eraser)', 'silgi', 'Maths', 'Matematik'], ['pencil case', 'kalem kutusu', 'Science', 'Fen Bilimleri'], ['rubbish bin', 'çöp kutusu', 'Social Studies', 'Sosyal Bilgiler'], ['smartboard', 'akıllı tahta', 'P.E.', 'Beden Eğitimi'], ['dictionary', 'sözlük', 'IT', 'Bilişim Teknolojileri'], ['bookshelf', 'kitaplık', 'Religion and Morals', 'Din Kültürü']) +
   "<p>Sınıf dili: <i>Raise your hand.</i> (Parmak kaldır.) <i>Can I borrow your rubber?</i> (Silgini ödünç alabilir miyim?) <i>Tidy up your desk.</i> (Sırânı topla.)</p>"),
  ('There is / There are ve nesne zamirleri', tablo(['Yapı', 'Kullanım', 'Örnek'], ['There is', 'Tekil', 'There is a new student in the class.'], ['There are', 'Çoğul', 'There are fifty students in my class.'], ['Is there …?', 'Soru', 'Is there a dictionary on the desk?']) +
   tablo(['Özne zamiri', 'Nesne zamiri'], ['I', 'me'], ['you', 'you'], ['he', 'him'], ['she', 'her'], ['we', 'us'], ['they', 'them']) + "<p><i>Can you give <b>me</b> your eraser? I like <b>her</b>.</i></p>")],
  [ex('"There ___ three posters on the wall." boşluğa ne gelir?', ['three posters çoğuldur', 'Çoğul için there are'], 'are'),
   ex('"Can you help ___? (biz)" boşluğunu doldurunuz.', ['we özne zamiridir', 'Fiilden sonra nesne zamiri gelir: us'], 'us')],
  [mc('We use a ___ to find the meaning of a word.', ['rubbish bin', 'dictionary', 'poster', 'seat'], 1, 'Sözlük.'),
   mc('There ___ a smartboard in our classroom.', ['are', 'is', 'am', 'be'], 1, 'Tekil → is.'),
   mc('Please give the book to ___. (he)', ['he', 'his', 'him', 'she'], 2, 'Nesne zamiri him.'),
   mc('In ___ class, we play basketball.', ['Maths', 'P.E.', 'Turkish', 'IT'], 1, 'Beden eğitimi.'),
   dy('"Raise your hand" parmak kaldır demektir.', True, 'Sınıf dili.'),
   ka('"Silgi" kelimesinin İngiliz İngilizcesindeki karşılığı nedir?', ['rubber', 'a rubber'], 'Rubber (AmE: eraser).')]),
 konu(2, 'Timetables, days and time', ['ENG.5.2.S2 Ders programı ve saat hakkında soru sorup cevaplar', 'ENG.5.2.L3 Saat ve günle ilgili kısa konuşmaları anlar'], [
  ('Günler ve ders programı', "<p>Günler: <b>Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday</b>. Hafta içi <i>weekday</i>, hafta sonu <i>weekend</i>.</p>" + tablo(['Soru', 'Cevap'], ['When do you have Science?', 'We have Science on Monday.'], ['What time does the English class start?', 'It starts at nine o\'clock.'], ['What time does school finish?', 'It finishes at quarter past three.']) +
   "<p>Günlerden önce <b>on</b>, saatlerden önce <b>at</b> kullanılır: <i>on Monday, at 9 o'clock</i>.</p>"),
  ('What time is it?', tablo(['Saat', 'İngilizce'], ['08.00', "It's eight o'clock."], ['08.15', "It's quarter past eight."], ['08.30', "It's half past eight."], ['08.45', "It's quarter to nine."], ['08.10', "It's ten past eight."], ['08.50', "It's ten to nine."]) +
   "<p class='not'>past = geçiyor (yarıma kadar), to = var (yarımdan sonra bir sonraki saate).</p><p>Sayılar 50-100: fifty, sixty, seventy, eighty, ninety, one hundred.</p>")],
  [ex('Saat 10.30\'u İngilizce yazınız.', ['30 dakika = half', 'Yarım geçe: half past'], "It's half past ten."),
   ex('Saat 3.45\'i İngilizce yazınız.', ['45 dakika = 15 dakika kala', 'Bir sonraki saat 4', 'quarter to four'], "It's quarter to four.")],
  [mc('"It\'s quarter past seven." Saat kaçtır?', ['7.15', '7.45', '6.45', '7.30'], 0, 'quarter past = çeyrek geçe.'),
   mc('Which day comes after Wednesday?', ['Tuesday', 'Thursday', 'Friday', 'Monday'], 1, 'Çarşamba → Perşembe.'),
   mc('We have Music ___ Friday.', ['in', 'at', 'on', 'to'], 2, 'Günlerden önce on.'),
   dy('Saturday and Sunday are weekdays.', False, 'Hafta sonudur.'),
   dy('"Ninety" 90 demektir.', True, '90.'),
   kn('"Seventy-five" kaç eder? (rakamla)', ['75'], '75.')])],
 [ex('Ders programı: "Monday: Maths 9.00, English 10.00 / Tuesday: Science 9.00, P.E. 11.00". "When do we have P.E.?" sorusunu cevaplayınız.', ['P.E. salı günü programda', 'Saat 11.00 = eleven o\'clock'], "On Tuesday at eleven o'clock."),
  ex('"There are 60 students in the hall." cümlesindeki sayıyı İngilizce yazınız.', ['6 = six', '60 = sixty'], 'sixty')],
 [mc('"It\'s ten to twelve." Saat kaçtır?', ['12.10', '11.50', '10.12', '11.10'], 1, '12\'ye 10 var.'),
  mc('Put your rubbish in the ___.', ['bookshelf', 'rubbish bin', 'pencil case', 'desk'], 1, 'Çöp kutusu.'),
  mc('Look at ___! (they)', ['they', 'their', 'them', 'theirs'], 2, 'Nesne zamiri them.'),
  mc('___ there a dictionary on the desk?', ['Are', 'Is', 'Do', 'Does'], 1, 'Tekil soru → Is there.'),
  mc('Which one is NOT a school subject?', ['Maths', 'Science', 'Canteen', 'Art'], 2, 'Kantin bir yer.'),
  mc('The English class starts ___ 9 o\'clock.', ['on', 'in', 'at', 'to'], 2, 'Saatten önce at.'),
  dy('"Quarter" 15 dakika anlamında kullanılır.', True, 'Çeyrek.'),
  dy('"Can I borrow your pencil?" izin isteme cümlesidir.', True, 'Ödünç alma isteği.'),
  ka('Haftanın ilk iş günü (Pazartesi) İngilizcede nedir?', ['monday'], 'Monday.'),
  ka('Saat 6.30: "It\'s half past ___."', ['six'], 'six.')])

# ---------- Tema 3: Personal Life ----------
unite(D, 3, 'Personal Life', 12, C(3, 'L3', 'R3', 'V1', 'G1', 'S3', 'W3'), [
 konu(1, 'Body parts, appearance and clothes', ['ENG.5.3.V1 Vücut bölümleri, dış görünüş ve kıyafetleri tanımlar', 'ENG.5.3.G1 İyelik sıfatlarını kullanır'], [
  ('Vücut ve dış görünüş', tablo(['Vücut', 'Türkçe', 'Görünüş', 'Türkçe'], ['head', 'baş', 'tall / short', 'uzun / kısa boylu'], ['neck', 'boyun', 'thin', 'zayıf'], ['finger', 'parmak', 'curly hair', 'kıvırcık saç'], ['foot / feet', 'ayak / ayaklar', 'straight hair', 'düz saç'], ['tooth / teeth', 'diş / dişler', 'wavy hair', 'dalgalı saç'], ['face', 'yüz', 'round / oval face', 'yuvarlak / oval yüz']) +
   "<p><i>She is tall and thin. She has got long, curly hair and a round face.</i></p>"),
  ('Kıyafetler ve iyelik sıfatları', "<p>Kıyafetler: <b>coat, jacket, scarf, gloves, boots, jumper, skirt, trousers, cap, sunglasses, raincoat, umbrella</b>. Fiiller: <i>wear</i> (giymek), <i>try on</i> (denemek).</p>" + tablo(['Zamir', 'İyelik sıfatı', 'Örnek'], ['I', 'my', 'I love my bag.'], ['you', 'your', 'Is this your scarf?'], ['he', 'his', 'His jacket is blue.'], ['she', 'her', 'Her boots are new.'], ['we', 'our', 'Our uniforms are grey.'], ['they', 'their', 'Their caps are red.']))],
  [ex('"Ali has got short, straight hair. ___ eyes are brown." boşluğa ne gelir?', ['Ali erkektir → he', 'he\'nin iyelik sıfatı his'], 'His'),
   ex('Yağmurlu bir günde ne giyersiniz? İki kıyafet yazınız.', ['Yağmurdan korunmak gerekir', 'raincoat (yağmurluk), boots (bot); umbrella da taşınır'], 'a raincoat and boots')],
  [mc('We wear ___ on our hands in winter.', ['gloves', 'boots', 'a cap', 'a belt'], 0, 'Eldiven.'),
   mc('"Teeth" kelimesinin tekili nedir?', ['teeths', 'tooth', 'tooths', 'teath'], 1, 'tooth – teeth.'),
   mc('She loves ___ new dress.', ['his', 'her', 'their', 'my'], 1, 'She → her.'),
   dy('"Curly hair" kıvırcık saç demektir.', True, 'Curly.'),
   dy('Sunglasses are for rainy days.', False, 'Güneşli günler için.'),
   ka('"Uzun boylu" İngilizcede hangi sıfattır?', ['tall'], 'Tall.')]),
 konu(2, 'Daily routines and frequency', ['ENG.5.3.S3 Günlük rutinlerini sıklık zarflarıyla anlatır', 'ENG.5.3.G1 Geniş zaman ve soru eklerini (question tags) kullanır'], [
  ('Geniş zaman (Simple Present)', "<p>Alışkanlıkları ve rutinleri <b>Simple Present</b> ile anlatırız. He/she/it ile fiile <b>-s</b> eklenir.</p>" + tablo(['Olumlu', 'Olumsuz', 'Soru'], ['I read a book every day.', "I don't read …", 'Do you read …?'], ['She wears a coat.', "She doesn't wear …", 'Does she wear …?']) +
   "<p><b>Question tags:</b> <i>She reads a book every evening, <b>doesn't she</b>?</i> <i>You don't watch TV, <b>do you</b>?</i> Olumlu cümleye olumsuz, olumsuz cümleye olumlu soru eki gelir.</p>"),
  ('Sıklık zarfları (How often?)', tablo(['Zarf', 'Sıklık'], ['always', '%100 – her zaman'], ['usually', '%80 – genellikle'], ['often', '%60 – sık sık'], ['sometimes', '%40 – bazen'], ['rarely', '%10 – nadiren'], ['never', '%0 – asla']) +
   "<p>Sıklık zarfı fiilden önce, <i>to be</i>'den sonra gelir: <i>He <b>usually</b> wears sunglasses. She is <b>always</b> happy.</i></p><p><i>How often do you go shopping? — I sometimes go shopping.</i></p>")],
  [ex('"My father ___ (read) a newspaper every morning." boşluğunu doldurunuz.', ['Özne my father → he', 'Simple Present\'ta he ile fiile -s eklenir'], 'reads'),
   ex('"Zeynep plays video games, ___?" soru ekini yazınız.', ['Cümle olumlu ve Simple Present', 'Zeynep → she, yardımcı fiil does', 'Olumsuz soru eki: doesn\'t she'], "doesn't she")],
  [mc('"I ___ eat fast food. It is unhealthy." (asla)', ['always', 'never', 'usually', 'often'], 1, 'Never = asla.'),
   mc('She ___ to school by bus.', ['go', 'goes', 'going', 'is go'], 1, 'She + goes.'),
   mc('They watch TV in the evening, ___?', ["don't they", "doesn't they", 'do they', "aren't they"], 0, 'Olumlu → olumsuz tag.'),
   dy('"Rarely" sıklığı "always"tan fazladır.', False, 'Rarely = nadiren.'),
   dy('"He doesn\'t draw pictures." cümlesi olumsuzdur.', True, "doesn't."),
   ka('"How often" sorusuna "Her zaman" anlamında cevap veren zarf hangisidir?', ['always'], 'Always.')])],
 [ex('Metin: "This is my cousin, Kerem. He is tall and he has got wavy hair. He usually wears jeans and a cap. He always draws pictures after school, but he never goes shopping." Kerem okuldan sonra ne yapar?', ['"He always draws pictures after school" cümlesi', 'always = her zaman'], 'He always draws pictures.'),
  ex('"She is always late, ___?" soru ekini yazınız.', ['Fiil to be (is), olumlu', 'Olumsuz soru eki: isn\'t she'], "isn't she")],
 [mc('Which word is a body part?', ['scarf', 'neck', 'belt', 'ring'], 1, 'Boyun.'),
  mc('He ___ his blue jacket in autumn.', ['wear', 'wears', 'wearing', 'are wearing'], 1, 'He + wears.'),
  mc('We love ___ school.', ['our', 'us', 'we', 'their'], 0, 'We → our.'),
  mc('"I go to the cinema twice a year." Hangi zarf uygundur?', ['always', 'rarely', 'usually', 'often'], 1, 'Yılda iki kez → nadiren.'),
  mc('Where do you wear a necklace?', ['on your feet', 'around your neck', 'on your fingers', 'on your head'], 1, 'Kolye boyna takılır.'),
  mc('Kerem doesn\'t like football, ___?', ['does he', "doesn't he", 'is he', 'do he'], 0, 'Olumsuz → olumlu tag.'),
  dy('"Their" iyelik sıfatı "they" zamirine aittir.', True, 'they → their.'),
  dy('"She never smile." cümlesi doğrudur.', False, 'She never smiles.'),
  ka('"Atkı" İngilizcede nedir?', ['scarf', 'a scarf'], 'Scarf.'),
  ka('Boşluğu doldurunuz: "My sister ___ (watch) cartoons every Sunday."', ['watches'], 'watch → watches.')])

# ---------- Tema 4: Family Life ----------
unite(D, 4, 'Family Life', 12, C(4, 'L3', 'R3', 'V1', 'G1', 'S4', 'W4'), [
 konu(1, 'Family routines and Present Progressive', ['ENG.5.4.V1 Aile üyelerinin rutin ve görevleriyle ilgili kelimeleri kullanır', 'ENG.5.4.G1 Şimdiki zamanı (Present Progressive) kullanır'], [
  ('Şimdiki zaman', "<p>Şu anda yapılan eylemleri <b>am/is/are + fiil-ing</b> ile anlatırız.</p>" + tablo(['Özne', 'Olumlu', 'Olumsuz', 'Soru'], ['I', 'I am cooking.', "I'm not cooking.", 'Am I cooking?'], ['He/She/It', 'She is brushing her teeth.', "She isn't brushing …", 'Is she brushing …?'], ['We/You/They', 'They are tidying the room.', "They aren't tidying …", 'Are they tidying …?']) +
   "<p>Yazım: <i>make → making, swim → swimming, play → playing</i>.</p>"),
  ('Evdeki görevler ve iyelik zamirleri', tablo(['Görev', 'Türkçe'], ['tidy the room', 'odayı toplamak'], ['take care of the pet', 'evcil hayvana bakmak'], ['do the shopping', 'alışveriş yapmak'], ['water the plants', 'çiçekleri sulamak'], ['brush teeth', 'dişleri fırçalamak']) +
   "<p>İyelik zamirleri: <b>mine, yours, his, hers</b>. <i>This bike is <b>mine</b>. That task is <b>hers</b>.</i> (İsimden sonra değil, ismin yerine kullanılır.)</p>")],
  [ex('Resimde annesi yemek pişiren Selin\'i anlatınız: "Look! Selin\'s mother ___ (cook) dinner."', ['"Look!" şu an olduğunu gösterir', 'Özne tekil (she) → is', 'cook + ing'], 'is cooking'),
   ex('"This is my pen." cümlesini iyelik zamiriyle yeniden yazınız.', ['my pen = mine', 'This pen is mine.'], 'This pen is mine.')],
  [mc('My brother ___ his homework now.', ['do', 'does', 'is doing', 'are doing'], 2, 'now → şimdiki zaman.'),
   mc('They ___ the plants at the moment.', ['are watering', 'is watering', 'waters', 'water'], 0, 'They are + -ing.'),
   mc('"swim" fiilinin -ing hali nedir?', ['swiming', 'swimming', 'swimeing', 'swimmming'], 1, 'Çift m.'),
   dy('"That bag is hers." cümlesinde "hers" iyelik zamiridir.', True, 'Onunki.'),
   dy('"She are brushing her teeth." doğrudur.', False, 'She is brushing.'),
   ka('"Evcil hayvana bakmak": take ___ of the pet', ['care'], 'take care of.')]),
 konu(2, 'Hobbies and Present Simple vs Progressive', ['ENG.5.4.S4 Aile üyelerinin hobi ve etkinliklerini anlatır', 'ENG.5.4.G1 Geniş zaman ile şimdiki zamanı ayırt eder'], [
  ('Hobiler ve aile etkinlikleri', tablo(['Hobi / etkinlik', 'Türkçe'], ['camping', 'kamp yapmak'], ['cycling', 'bisiklet sürmek'], ['fishing', 'balık tutmak'], ['playing board games', 'masa oyunu oynamak'], ['having a picnic', 'piknik yapmak'], ['playing the guitar / piano', 'gitar / piyano çalmak']) +
   "<p><i>My grandfather likes fishing. We usually have a picnic on Sundays.</i></p>"),
  ('Simple Present mi, Present Progressive mi?', tablo(['Simple Present', 'Present Progressive'], ['Alışkanlık, rutin', 'Şu an / bu aralar'], ['every day, usually, normally, on Sundays', 'now, at the moment, today, this weekend, Look!'], ['We normally stay at home.', 'We are camping in the forest this weekend.']) +
   "<p><b>Question tags:</b> <i>She is brushing her teeth, <b>isn't she</b>? They aren't sleeping, <b>are they</b>?</i></p>")],
  [ex('"Dad usually ___ (play) the guitar, but now he ___ (play) the piano." boşlukları doldurunuz.', ['usually → Simple Present: plays', 'now → Present Progressive: is playing'], 'plays / is playing'),
   ex('"You are reading a book, ___?" soru ekini yazınız.', ['Cümle olumlu, yardımcı fiil are', 'Olumsuz tag: aren\'t you'], "aren't you")],
  [mc('My mother ___ a cake at the moment.', ['makes', 'is making', 'make', 'making'], 1, 'At the moment → şimdiki zaman.'),
   mc('We ___ chess every Saturday.', ['play', 'are playing', 'plays', 'is playing'], 0, 'Her cumartesi → geniş zaman.'),
   mc('He is fishing, ___?', ["isn't he", "doesn't he", 'is he', "aren't he"], 0, 'Olumlu → isn\'t he.'),
   dy('"camping" kamp yapmak demektir.', True, 'Camping.'),
   dy('"now" kelimesi geniş zamanın işaretidir.', False, 'Şimdiki zaman.'),
   ka('"Piknik yapmak": have a ___', ['picnic'], 'Picnic.')])],
 [ex('Metin: "It is Sunday. My family is at the beach. My dad is fishing and my mum is reading a magazine. We normally stay at home on Sundays, but today is special." Aile pazar günleri normalde ne yapar?', ['"We normally stay at home on Sundays"', 'normally → geniş zaman, alışkanlık'], 'They normally stay at home.'),
  ex('"Grandma isn\'t cooking, ___?" soru ekini yazınız.', ['Cümle olumsuz (isn\'t)', 'Olumlu tag: is she'], 'is she')],
 [mc('Look! The children ___ in the garden.', ['play', 'plays', 'are playing', 'is playing'], 2, 'Look! → şimdi.'),
  mc('My sister ___ her room every day.', ['tidies', 'is tidying', 'tidy', 'are tidying'], 0, 'Her gün.'),
  mc('"This guitar is ___. (benim)"', ['my', 'mine', 'me', 'I'], 1, 'Benimki.'),
  mc('Which one is a hobby?', ['a fridge', 'cycling', 'a couple', 'a task'], 1, 'Bisiklet sürmek.'),
  mc('Are they having a barbecue now? — Yes, they ___.', ['do', 'are', 'is', 'have'], 1, 'Yes, they are.'),
  mc('"Where is Dad?" — "He ___ the car in the garage."', ['is washing', 'washes', 'wash', 'washing'], 0, 'Şu an.'),
  dy('"She doesn\'t usually cook." cümlesi geniş zamandadır.', True, 'usually.'),
  dy('"make" fiilinin -ing hali "makeing"dir.', False, 'making.'),
  ka('"Masa oyunu" İngilizcede: ___ game', ['board', 'board game'], 'Board game.'),
  ka('"I am reading, ___ I?" (Olumlu cümlede "I am" için kullanılan özel tag)', ["aren't", "aren't i"], "aren't I.")])

# ---------- Tema 5: Life in the Neighbourhood and City ----------
unite(D, 5, 'Life in the Neighbourhood and City', 12, C(5, 'L3', 'R3', 'V1', 'G1', 'S5', 'W5'), [
 konu(1, 'Places in the city and comparatives', ['ENG.5.5.V1 Şehir ve mahalledeki eğlence ve gezi yerlerini adlandırır', 'ENG.5.5.G1 Sıfatların karşılaştırma derecesini kullanır'], [
  ('Şehirdeki yerler', tablo(['Yer', 'Türkçe', 'Ne yapılır?'], ['art gallery', 'sanat galerisi', 'look at paintings'], ['sports centre', 'spor merkezi', 'do sports'], ['castle', 'kale', 'take a tour'], ['museum', 'müze', 'see ancient objects'], ['square', 'meydan', 'meet friends'], ['street fair', 'sokak festivali/panayırı', 'attend an event'], ['mosque', 'cami', 'visit historic places']) +
   "<p>Sıfatlar: <i>ancient (antik), crowded (kalabalık), quiet (sessiz), modern, traditional, peaceful (huzurlu), famous (ünlü)</i>.</p>"),
  ('Karşılaştırma (Comparatives)', tablo(['Sıfat türü', 'Kural', 'Örnek'], ['Kısa sıfat', '+ -er than', 'The tower is taller than the castle.'], ['-y ile biten', 'y → -ier', 'busy → busier'], ['Uzun sıfat', 'more … than', 'The sofa is more comfortable than the armchair.'], ['Düzensiz', 'good → better, bad → worse', 'This café is better than that one.']) +
   "<p class='not'>Kısa sıfatta ünlü-ünsüz ile bitenlerde son harf çiftlenir: big → bigger, hot → hotter.</p>")],
  [ex('"The city centre is ___ (crowded) than our village." boşluğunu doldurunuz.', ['crowded üç heceli uzun sıfat', 'more … than kullanılır'], 'more crowded'),
   ex('"The museum is old. The castle is very old." Bu iki yeri karşılaştırınız.', ['old kısa sıfat → older', 'Kale daha eski'], 'The castle is older than the museum.')],
  [mc('You can look at paintings in an ___.', ['art gallery', 'sports centre', 'gym', 'square'], 0, 'Sanat galerisi.'),
   mc('Ankara is ___ than my town.', ['big', 'bigger', 'more big', 'biggest'], 1, 'big → bigger.'),
   mc('This park is ___ than the square.', ['quieter', 'more quiet than', 'quietest', 'quiet'], 0, 'quiet → quieter.'),
   dy('"good" sıfatının karşılaştırma hali "gooder"dır.', False, 'better.'),
   dy('"Ancient" antik, çok eski demektir.', True, 'Ancient.'),
   ka('"Kale" İngilizcede nedir?', ['castle', 'a castle'], 'Castle.')]),
 konu(2, 'Houses, rooms and furniture', ['ENG.5.5.S5 Evini, odalarını ve eşyalarını tanıtır', 'ENG.5.5.G1 There is/are ve \'s iyelik yapısını kullanır'], [
  ('Odalar ve eşyalar', tablo(['Oda', 'Eşya'], ['kitchen (mutfak)', 'fridge, oven, dishwasher, cupboard'], ['bedroom (yatak odası)', 'bed, wardrobe, lamp'], ['sitting/living room (oturma odası)', 'sofa, armchair, bookcase'], ['bathroom (banyo)', 'mirror, towel'], ['dining room (yemek odası)', 'table, chairs, plates']) +
   "<p>Ev türleri: <i>flat/apartment (apartman dairesi), detached house (müstakil ev)</i>. <i>balcony, garden, garage, lift (asansör), roof (çatı)</i>.</p>"),
  ('There is/are ve \'s (iyelik)', "<p><i>There <b>is</b> a wide sofa in the living room. There <b>are</b> two bedrooms in our flat.</i></p><p>Bir şeyin kime ait olduğunu <b>'s</b> ile gösteririz: <i>This is <b>Anna's</b> bicycle. My <b>brother's</b> room is upstairs.</i></p><p>Malzeme sıfatları: <i>wooden (ahşap), metal, plastic, glass (cam), handmade (el yapımı)</i>.</p>")],
  [ex('"Bu Ali\'nin odası." cümlesini İngilizce yazınız.', ['Ali\'nin → Ali\'s', 'oda → room'], "This is Ali's room."),
   ex('Mutfakta yiyecekleri soğuk tutan eşya nedir?', ['Soğuk tutan beyaz eşya buzdolabıdır'], 'fridge (refrigerator)')],
  [mc('We sleep in the ___.', ['kitchen', 'bedroom', 'garage', 'balcony'], 1, 'Yatak odası.'),
   mc('We keep our clothes in a ___.', ['wardrobe', 'fridge', 'oven', 'sofa'], 0, 'Gardırop.'),
   mc('There ___ four chairs in the dining room.', ['is', 'are', 'am', 'be'], 1, 'Çoğul.'),
   dy('"My mother\'s car" annemin arabası demektir.', True, "'s iyelik."),
   dy('An oven is in the bathroom.', False, 'Fırın mutfaktadır.'),
   ka('"Asansör" İngiliz İngilizcesinde nedir?', ['lift', 'a lift'], 'Lift (AmE: elevator).')])],
 [ex('Metin: "I live in a flat in İzmir. There are three bedrooms. My sister\'s room is bigger than mine. Near our flat, there is an old castle and a modern sports centre. The castle is quieter than the sports centre." Hangi oda daha büyüktür?', ["My sister's room is bigger than mine", 'mine = benim odam'], 'Kız kardeşinin odası.'),
  ex('"The armchair is comfortable. The sofa is very comfortable." karşılaştırınız.', ['comfortable uzun sıfat', 'more comfortable than'], 'The sofa is more comfortable than the armchair.')],
 [mc('A ___ is a big open place in the city centre.', ['square', 'wardrobe', 'lift', 'lamp'], 0, 'Meydan.'),
  mc('This street is ___ than that street.', ['busier', 'busyer', 'more busy', 'busiest'], 0, 'busy → busier.'),
  mc('Which one is made of wood?', ['a glass table', 'a wooden chair', 'a metal door', 'a plastic box'], 1, 'Wooden = ahşap.'),
  mc('"___ bike is red." (Tom\'un)', ["Tom's", 'Toms', "Tom'", 'Tom is'], 0, "Tom's."),
  mc('We can do sports in a ___.', ['library', 'sports centre', 'mosque', 'castle'], 1, 'Spor merkezi.'),
  mc('Istanbul is ___ than Bolu.', ['crowded', 'more crowded', 'crowdeder', 'most crowded'], 1, 'more crowded.'),
  dy('"There is two beds in my room." doğrudur.', False, 'There are two beds.'),
  dy('"peaceful" huzurlu demektir.', True, 'Peaceful.'),
  ka('Boşluğu doldurunuz: "My room is ___ (small) than yours."', ['smaller'], 'small → smaller.'),
  ka('"Buzdolabı" İngilizcede (kısa hâli)?', ['fridge', 'a fridge', 'refrigerator'], 'Fridge.')])

# ---------- Tema 6: Life in the World ----------
unite(D, 6, 'Life in the World', 9, C(6, 'L3', 'R3', 'V1', 'G1', 'S6', 'W6'), [
 konu(1, 'Food types and countable/uncountable nouns', ['ENG.5.6.V1 Temel yiyecek türlerini ve tarif fiillerini kullanır', 'ENG.5.6.G1 Sayılabilen/sayılamayan isimleri ve have got yapısını kullanır'], [
  ('Yiyecekler ve tarif fiilleri', tablo(['Yiyecek', 'Türkçe', 'Fiil', 'Türkçe'], ['flour', 'un', 'boil', 'kaynatmak'], ['butter', 'tereyağı', 'cut / slice', 'kesmek / dilimlemek'], ['beans', 'fasulye', 'wash', 'yıkamak'], ['garlic', 'sarımsak', 'heat', 'ısıtmak'], ['dairy', 'süt ürünleri', 'mash', 'ezmek'], ['nuts', 'kuruyemiş', 'taste', 'tadına bakmak']) +
   "<p>Sıfatlar: <i>fresh (taze), home-made (ev yapımı), healthy (sağlıklı), fatty (yağlı), delicious/tasty (lezzetli)</i>.</p>"),
  ('Countable / Uncountable ve have got', tablo(['Sayılabilen', 'Sayılamayan'], ['a lemon, two lemons', 'sugar, salt, flour, butter, oil'], ['How many lemons?', 'How much sugar?'], ['many, a few', 'much, a little']) +
   "<p><b>Have got / Has got</b> (sahiplik): <i>I have got some eggs. She <b>has got</b> a new recipe. Have you got any salt?</i></p>")],
  [ex('"How ___ milk do we need?" much mi many mi?', ['milk sayılamaz bir isimdir', 'Sayılamayanlar için How much'], 'much'),
   ex('"My mum ___ a lot of recipes." (have got)', ['Özne my mum → she', 'she ile has got'], 'has got')],
  [mc('How ___ eggs do you need for the cake?', ['much', 'many', 'any', 'a little'], 1, 'Egg sayılabilir.'),
   mc('Which one is uncountable?', ['apple', 'lemon', 'sugar', 'biscuit'], 2, 'Şeker sayılamaz.'),
   mc('He ___ got a big bowl.', ['have', 'has', 'is', 'are'], 1, 'He has got.'),
   dy('"Boil the water" suyu kaynat demektir.', True, 'Boil.'),
   dy('"flour" sayılabilen bir isimdir.', False, 'Un sayılamaz.'),
   ka('"Taze" anlamına gelen İngilizce sıfat hangisidir?', ['fresh'], 'Fresh.')]),
 konu(2, 'Ordering in a restaurant', ['ENG.5.6.S6 Restoranda sipariş verir, izin ister', 'ENG.5.6.L3 Restoran konuşmalarını anlar'], [
  ('Restoran kelimeleri', tablo(['Kelime', 'Türkçe'], ['starter (appetizer)', 'başlangıç'], ['main dish', 'ana yemek'], ['dessert', 'tatlı'], ['drink', 'içecek'], ['chef', 'aşçıbaşı'], ['order', 'sipariş / sipariş vermek'], ['book a table', 'masa ayırtmak'], ['pay in cash', 'nakit ödemek']) ),
  ('Can ile izin ve sipariş', tablo(['Garson', 'Müşteri'], ['Are you ready to order?', 'Yes. Can I have the soup, please?'], ['What would you like for the main dish?', "I'd like grilled fish, please."], ['Anything to drink?', 'A glass of ayran, please.'], ['', 'Can I pay in cash? / Can I have the bill, please?']) +
   "<p><b>Can I …?</b> kibarca izin istemek için kullanılır. Cevap: <i>Yes, of course. / Sorry, you can't.</i></p>")],
  [ex('Restoranda hesabı nasıl istersiniz?', ['İzin/istek: Can I have …?', 'Hesap: the bill'], 'Can I have the bill, please?'),
   ex('Menü: "Starters: lentil soup / Main dishes: köfte, fish / Desserts: baklava". Ali ana yemek olarak ne seçebilir?', ['Main dishes bölümüne bakılır', 'köfte veya fish'], 'Köfte or fish.')],
  [mc('Baklava is a ___.', ['starter', 'drink', 'dessert', 'main dish'], 2, 'Tatlı.'),
   mc('"___ I pay by card?" — "Yes, of course."', ['Can', 'Do', 'Am', 'Have'], 0, 'İzin → Can.'),
   mc('Garson ne sorar?', ['Are you ready to order?', 'How old are you?', 'Where do you live?', 'What time is it?'], 0, 'Sipariş.'),
   dy('"Book a table" masa ayırtmak demektir.', True, 'Rezervasyon.'),
   dy('A chef pays the bill.', False, 'Aşçı yemek yapar.'),
   ka('"Tatlı" (yemek sonu) İngilizcede nedir?', ['dessert', 'a dessert'], 'Dessert.')])],
 [ex('Tarif: "Wash two tomatoes. Slice them. Heat a little oil. Add the tomatoes and some salt." Hangi malzemeler sayılabilir?', ['tomatoes → two tomatoes, sayılabilir', 'oil ve salt sayılamaz'], 'Tomatoes.'),
  ex('Garson: "What would you like?" Siz: mercimek çorbası isteyin.', ["Kibar istek: Can I have …? / I'd like …", 'mercimek çorbası = lentil soup'], 'Can I have the lentil soup, please?')],
 [mc('How ___ salt do you need?', ['many', 'much', 'a few', 'any'], 1, 'Sayılamaz.'),
  mc('We ___ got some bread and cheese.', ['has', 'have', 'are', 'is'], 1, 'We have got.'),
  mc('Which one is a drink?', ['soup', 'juice', 'bread', 'jam'], 1, 'Meyve suyu.'),
  mc('"Slice the bread" ne demektir?', ['Ekmeği dilimle', 'Ekmeği yıka', 'Ekmeği kaynat', 'Ekmeği ısıt'], 0, 'Slice.'),
  mc('Waiter: "Here is your soup." You: "___"', ['Thank you.', 'Goodbye.', 'Good night.', 'Sorry.'], 0, 'Teşekkür.'),
  mc('Which is healthy?', ['fresh salad', 'fatty chips', 'too much sugar', 'lots of sweets'], 0, 'Taze salata.'),
  dy('"Delicious" lezzetli demektir.', True, 'Delicious.'),
  dy('"How many sugar?" doğru bir sorudur.', False, 'How much sugar?'),
  ka('"Nakit ödemek": pay in ___', ['cash'], 'Cash.'),
  ka('"She ___ got a new recipe." boşluğa ne gelir?', ['has'], 'Has.')])

# ---------- Tema 7: Life in Nature ----------
unite(D, 7, 'Life in Nature', 12, C(7, 'L3', 'R3', 'V1', 'G1', 'S2', 'W2'), [
 konu(1, 'Wild animals and abilities', ['ENG.5.7.V1 Vahşi hayvanları, vücut bölümlerini ve yaşam alanlarını adlandırır', 'ENG.5.7.G1 Can ile yetenek, must ile zorunluluk bildirir'], [
  ('Hayvanlar ve yaşam alanları', tablo(['Hayvan', 'Yaşam alanı (habitat)'], ['lion, zebra, giraffe', 'savanna'], ['monkey, gorilla, snake', 'jungle'], ['bear, wolf', 'forest'], ['whale, shark, seal', 'ocean'], ['penguin', 'coast / ice'], ['eagle, parrot', 'sky, trees']) +
   "<p>Hayvan grupları: <i>mammal (memeli), bird (kuş), reptile (sürüngen), insect (böcek)</i>. Vücut: <i>tail (kuyruk), wing (kanat), paw (pati), tusk (fildişi/azı dişi)</i>.</p>"),
  ('Can / Can\'t ve Must', "<p><b>Can</b> yetenek bildirir: <i>Eagles <b>can</b> fly. Penguins <b>can't</b> fly but they <b>can</b> swim.</i> <b>Can</b> + yalın fiil; özneye göre değişmez.</p><p><b>Must</b> dış zorunluluk bildirir: <i>Birds <b>must</b> travel long distances to find warmer places.</i></p><p><b>Where</b> ile yer sorulur: <i>Where can you find lions? — In the savanna.</i></p>")],
  [ex('"Can a snake climb trees?" sorusuna cevap veriniz.', ['Yılanlar ağaca tırmanabilir', 'Kısa cevap: Yes, it can.'], 'Yes, it can.'),
   ex('"Penguin" hangi hayvan grubundadır?', ['Penguenin tüyleri ve kanatları var, yumurtlar', 'Uçamasa da kuştur'], 'bird')],
  [mc('Where do whales live?', ['in the jungle', 'in the ocean', 'in the desert', 'on a farm'], 1, 'Okyanus.'),
   mc('Monkeys ___ climb trees.', ['can', "can't", 'must not', 'are'], 0, 'Maymunlar tırmanır.'),
   mc('Which animal has got wings?', ['zebra', 'eagle', 'bear', 'shark'], 1, 'Kartal.'),
   dy('A crocodile is a reptile.', True, 'Timsah sürüngendir.'),
   dy('"Giraffes can fly." doğru bir cümledir.', False, 'Zürafa uçamaz.'),
   ka('"Kuyruk" İngilizcede nedir?', ['tail', 'a tail'], 'Tail.')]),
 konu(2, 'Comparing animals', ['ENG.5.7.S2 Hayvanları karşılaştırır', 'ENG.5.7.G1 Sıfatların üstünlük derecesini kullanır'], [
  ('Comparative ve superlative', tablo(['Sıfat', 'Comparative', 'Superlative'], ['fast', 'faster than', 'the fastest'], ['big', 'bigger than', 'the biggest'], ['heavy', 'heavier than', 'the heaviest'], ['dangerous', 'more dangerous than', 'the most dangerous'], ['good', 'better than', 'the best']) +
   "<p><i>A tiger is <b>bigger than</b> a monkey. The blue whale is <b>the biggest</b> animal in the world.</i></p>"),
  ('Hayvanları anlatmak', "<p>Sıfatlar: <i>huge/enormous (devasa), furry (tüylü), scary (korkutucu), strong (güçlü), quick/fast (hızlı), slow (yavaş)</i>.</p><p>Fiiller: <i>hunt (avlanmak), attack (saldırmak), survive (hayatta kalmak), swing (sallanmak)</i>.</p><p><i>Cheetahs are <b>the fastest</b> land animals. They hunt in the savanna.</i></p>")],
  [ex('"An elephant is ___ (heavy) than a lion." boşluğunu doldurunuz.', ['heavy -y ile biter', 'y → i + er: heavier'], 'heavier'),
   ex('Kaplumbağa, tavşan ve çita için en hızlıyı yazınız.', ['Çita karada en hızlı hayvandır', 'fast → the fastest'], 'The cheetah is the fastest.')],
  [mc('The blue whale is ___ animal in the world.', ['bigger', 'the biggest', 'big', 'more big'], 1, 'Superlative.'),
   mc('A snail is ___ than a rabbit.', ['slower', 'slowest', 'more slow', 'the slowest'], 0, 'slow → slower.'),
   mc('Sharks are ___ than seals.', ['dangerouser', 'more dangerous', 'most dangerous', 'the dangerous'], 1, 'Uzun sıfat.'),
   dy('"good" kelimesinin superlative hali "the best"tir.', True, 'good – better – the best.'),
   dy('"furry" tüylü demektir.', True, 'Furry.'),
   ka('Boşluğu doldurunuz: "The lion is the ___ (strong) animal in the forest."', ['strongest'], 'Strongest.')])],
 [ex('Metin: "Gorillas live in the jungle. They are very strong. They can\'t swim but they can climb. Gorillas are bigger than monkeys." Goriller ne yapamaz?', ["They can't swim"], 'They can\'t swim.'),
  ex('"Birds ___ travel to warm places in winter." (zorunluluk)', ['Dış zorunluluk → must'], 'must')],
 [mc('Where can you find lions?', ['in the ocean', 'in the savanna', 'in the sky', 'in the river'], 1, 'Savan.'),
  mc('Penguins can\'t ___.', ['swim', 'fly', 'walk', 'eat fish'], 1, 'Uçamaz.'),
  mc('Which is the biggest?', ['a mouse', 'a cat', 'an elephant', 'a dog'], 2, 'Fil.'),
  mc('A parrot is a ___.', ['mammal', 'reptile', 'bird', 'insect'], 2, 'Papağan kuş.'),
  mc('Eagles ___ see very well.', ['can', "can't", 'are', 'do'], 0, 'Keskin göz.'),
  mc('The cheetah is ___ than the zebra.', ['fast', 'faster', 'fastest', 'more fast'], 1, 'faster.'),
  dy('"Hunt" avlanmak demektir.', True, 'Hunt.'),
  dy('Bears live in the ocean.', False, 'Ormanda yaşar.'),
  ka('"Orman" İngilizcede nedir?', ['forest', 'a forest'], 'Forest.'),
  ka('"dangerous" sıfatının superlative hali: the most ___', ['dangerous'], 'the most dangerous.')])

# ---------- Tema 8: Life in the Universe and Future ----------
unite(D, 8, 'Life in the Universe and Future', 12, C(8, 'L3', 'R3', 'V1', 'G1', 'S3', 'W3'), [
 konu(1, 'Planet Earth', ['ENG.5.8.V1 Dünya\'nın coğrafi şekillerini ve mevsimleri adlandırır', 'ENG.5.8.R3 Dünya ile ilgili kısa metinleri anlar'], [
  ('Yeryüzü şekilleri', tablo(['Kelime', 'Türkçe'], ['continent', 'kıta'], ['ocean', 'okyanus'], ['desert', 'çöl'], ['valley', 'vadi'], ['lake', 'göl'], ['island', 'ada'], ['canyon', 'kanyon'], ['coral reef', 'mercan resifi'], ['sand dune', 'kum tepesi']) +
   "<p>İklim ve mevsim: <i>climate (iklim), season (mevsim): spring, summer, autumn, winter; temperature (sıcaklık)</i>.</p>"),
  ('Dünya hakkında cümleler', "<p><i>There are seven continents on Earth. The Pacific is the biggest ocean. The Sahara is a hot desert. Türkiye has got four seasons.</i></p><p>Bilgi verirken <b>Simple Present</b> kullanırız: <i>The sun <b>rises</b> in the east.</i></p>")],
  [ex('"How many continents are there on Earth?" sorusunu cevaplayınız.', ['Asya, Afrika, Avrupa, Kuzey ve Güney Amerika, Antarktika, Avustralya (Okyanusya)', 'Toplam yedi'], 'There are seven continents.'),
   ex('Etrafı suyla çevrili kara parçasına ne denir?', ['Her yanı su: ada'], 'island')],
  [mc('The Sahara is a ___.', ['lake', 'desert', 'valley', 'island'], 1, 'Çöl.'),
   mc('Which one is a season?', ['ocean', 'autumn', 'canyon', 'rock'], 1, 'Sonbahar.'),
   mc('The sun ___ in the east.', ['rise', 'rises', 'rising', 'is rise'], 1, 'Genel gerçek.'),
   dy('A lake is bigger than an ocean.', False, 'Okyanus daha büyük.'),
   dy('"Climate" iklim demektir.', True, 'Climate.'),
   ka('"Ada" İngilizcede nedir?', ['island', 'an island'], 'Island.')]),
 konu(2, 'Holiday plans with be going to', ['ENG.5.8.S3 Tatil planlarını anlatır', 'ENG.5.8.G1 Be going to ile gelecek planlarını ifade eder'], [
  ('Be going to', "<p>Önceden yapılmış planları <b>am/is/are + going to + fiil</b> ile anlatırız.</p>" + tablo(['Olumlu', 'Olumsuz', 'Soru'], ["I'm going to visit my grandma.", "I'm not going to stay at home.", 'Are you going to travel?'], ['She is going to swim in the sea.', "She isn't going to …", 'Is she going to …?'], ['They are going to explore the island.', "They aren't going to …", 'Are they going to …?']) +
   "<p>Zaman ifadeleri: <i>tomorrow, next week, next summer, this weekend, in the summer holiday</i>.</p>"),
  ('Tatil kelimeleri', tablo(['Kelime', 'Türkçe'], ['pack (a suitcase)', 'bavul hazırlamak'], ['go sightseeing', 'gezip görmek'], ['seaside / beach', 'deniz kenarı / plaj'], ['amusement park', 'lunapark'], ['build a sandcastle', 'kumdan kale yapmak'], ['collect seashells', 'deniz kabuğu toplamak'], ['book a hotel', 'otel ayırtmak'])) ],
  [ex('"We ___ (visit) Kapadokya next summer." boşluğunu be going to ile doldurunuz.', ['Özne we → are', 'are going to + visit'], 'are going to visit'),
   ex('"Is Deniz going to stay at home?" — Hayır, plaja gidecek. Cevabı yazınız.', ["Kısa olumsuz cevap: No, he isn't (veya she isn't)", 'Plan: going to go to the beach'], "No, he isn't. He is going to go to the beach.")],
  [mc('I ___ going to pack my suitcase tonight.', ['is', 'am', 'are', 'be'], 1, 'I am.'),
   mc('They are going ___ an amusement park.', ['visit', 'to visit', 'visiting', 'visits'], 1, 'going to + fiil.'),
   mc('Which is a future plan?', ['I visited Rize.', 'I am going to visit Rize next week.', 'I visit Rize every year.', 'I am visiting Rize now.'], 1, 'next week + going to.'),
   dy('"next summer" gelecek zamanı gösterir.', True, 'Gelecek yaz.'),
   dy('"She are going to swim." doğrudur.', False, 'She is going to swim.'),
   ka('"Kumdan kale yapmak": build a ___', ['sandcastle'], 'Sandcastle.')])],
 [ex('Metin: "Next summer, my family is going to visit Antalya. We are going to stay at a hotel near the beach. I am going to build sandcastles and my brother is going to go sightseeing." Kardeş ne yapacak?', ['"my brother is going to go sightseeing"'], 'He is going to go sightseeing.'),
  ex('"Ben bu hafta sonu bir müzeyi ziyaret edeceğim." İngilizce yazınız.', ["I'm going to + visit", 'this weekend'], "I'm going to visit a museum this weekend.")],
 [mc('We ___ going to explore the canyon.', ['am', 'is', 'are', 'be'], 2, 'We are.'),
  mc('Antarctica is a very cold ___.', ['continent', 'lake', 'reef', 'valley'], 0, 'Kıta.'),
  mc('"Are you going to travel by plane?" — "Yes, ___."', ['I am', 'I do', 'I going', 'I will'], 0, 'Yes, I am.'),
  mc('You can see colourful fish at a ___.', ['desert', 'coral reef', 'sand dune', 'canyon'], 1, 'Mercan resifi.'),
  mc('Which word is NOT about holidays?', ['sightseeing', 'seaside', 'homework', 'amusement park'], 2, 'Ödev.'),
  mc('He isn\'t going ___ at home.', ['stay', 'to stay', 'staying', 'stays'], 1, 'going to stay.'),
  dy('"Season" mevsim demektir.', True, 'Season.'),
  dy('"Be going to" geçmişteki olayları anlatır.', False, 'Gelecek planları.'),
  ka('"Çöl" İngilizcede nedir?', ['desert', 'a desert'], 'Desert.'),
  ka('Boşluğu doldurunuz: "She is going ___ swim in the sea."', ['to'], 'to.')])
