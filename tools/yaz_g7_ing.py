"""7. sınıf İngilizce (2026-2027 taslak yıllık plan; 2018 programı, 10 ünite) kaynaklarını üretir: icerik/g7-ing/uN.json
Ünite, işlev, dil yapıları ve kazanım kodları (E7.x.y) MEB 2026-2027 taslak yıllık planından alınmıştır."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uret import tablo, mc, dy, ka, kn, ex, konu, unite
D = 'g7-ing'
def C(u, *k): return [f'E7.{u}.{x}' for x in k]

# ---------- 1: Appearance and Personality ----------
unite(D, 1, 'Appearance and Personality', 12, C(1, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Describing appearance and personality', ['E7.1.SI1 Başkalarının dış görünüşü ve kişiliği hakkında konuşur', 'E7.1.L1 Görünüş ve kişilikle ilgili konuşmaları anlar'], [
  ('Look like / be like', tablo(['Soru', 'Ne sorar?', 'Cevap'], ['What does she look like?', 'Dış görünüş', 'She is tall and slim, with curly hair and green eyes.'], ['What is she like?', 'Kişilik', 'She is friendly and generous.']) +
   "<p>Görünüş: <i>slim, overweight, medium height, curly/straight/wavy hair, bald (kel), beard (sakal), moustache (bıyık), freckles (çil)</i>.</p>"),
  ('Kişilik sıfatları', tablo(['Olumlu', 'Türkçe', 'Olumsuz', 'Türkçe'], ['generous', 'cömert', 'selfish', 'bencil'], ['outgoing', 'dışa dönük', 'shy', 'utangaç'], ['honest', 'dürüst', 'mean', 'cimri/kaba'], ['hard-working', 'çalışkan', 'lazy', 'tembel'], ['easygoing', 'uysal, rahat', 'stubborn', 'inatçı'], ['funny', 'komik', 'arrogant', 'kibirli']))],
  [ex('"What is your brother like?" sorusu neyi sorar?', ['be like → kişilik', 'look like → görünüş'], 'Kişiliğini sorar.'),
   ex('"Ali never shares his things." Ali nasıl biridir?', ['Eşyalarını paylaşmayan kişi', 'selfish (bencil)'], 'selfish')],
  [mc('"What does your mother look like?"', ['She is kind.', 'She has got short brown hair.', 'She is a teacher.', 'She likes tea.'], 1, 'Görünüş.'),
   mc('He doesn\'t talk much to new people. He is ___.', ['outgoing', 'shy', 'generous', 'funny'], 1, 'Utangaç.'),
   mc('My uncle has no hair. He is ___.', ['bald', 'curly', 'slim', 'blond'], 0, 'Kel.'),
   dy('"Generous" cömert demektir.', True, 'Generous.'),
   dy('"What is he like?" sorusu görünüşü sorar.', False, 'Kişiliği sorar.'),
   ka('"Dürüst" İngilizcede hangi sıfattır?', ['honest'], 'Honest.')]),
 konu(2, 'Making comparisons', ['E7.1.SP1 Kişileri karşılaştırarak anlatır', 'E7.1.R1 Kişi tanıtımı yapan basit metinleri anlar'], [
  ('Comparatives', tablo(['Sıfat', 'Comparative'], ['slim', 'slimmer than'], ['friendly', 'friendlier than'], ['outgoing', 'more outgoing than'], ['good / bad', 'better / worse than']) +
   "<p><i>My cousin is <b>more outgoing than</b> me; she has a lot of friends. He is <b>slimmer than</b> his brother.</i></p>"),
  ('Sebep bildirme: because', "<p>Açıklama yaparken <b>because</b> kullanırız: <i>She can play basketball well <b>because</b> she is tall. He has a lot of friends <b>because</b> he is outgoing.</i></p><p>Benzerlik: <i>She looks like her mother.</i> (Annesine benziyor.) Zıtlık: <i>but</i>: <i>He is clever <b>but</b> lazy.</i></p>")],
  [ex('"Ayşe is 1.60 m. Zeynep is 1.70 m." karşılaştırınız.', ['Zeynep daha uzun', 'tall → taller'], 'Zeynep is taller than Ayşe.'),
   ex('"He is popular ___ he is funny." boşluğa ne gelir?', ['Sebep bildiriliyor', 'because'], 'because')],
  [mc('Can is ___ than his sister.', ['more hard-working', 'hard-workinger', 'most hard-working', 'hard-working'], 0, 'Uzun sıfat.'),
   mc('She looks ___ her father.', ['like', 'as', 'for', 'at'], 0, 'look like.'),
   mc('My grandmother is ___ than my grandfather.', ['patienter', 'more patient', 'most patient', 'patient'], 1, 'more patient.'),
   dy('"Because" sebep bildirir.', True, 'Çünkü.'),
   dy('"slim" sıfatının comparative hali "slimer"dir.', False, 'slimmer.'),
   ka('Boşluğu doldurunuz: "My dog is ___ (friendly) than my cat."', ['friendlier'], 'Friendlier.')])],
 [ex('Metin: "My best friend Melis is medium height with long, straight hair. She is very outgoing and generous. She is more hard-working than me, so she gets better marks." Melis neden daha iyi not alır?', ['"She is more hard-working than me, so she gets better marks"'], 'Daha çalışkan olduğu için.'),
  ex('"Berk is shy but he is funny." cümlesinde "but" ne işlev görür?', ['İki zıt özelliği bağlar'], 'Zıtlık bildirir (ama).')],
 [mc('Which describes appearance?', ['stubborn', 'freckles', 'honest', 'selfish'], 1, 'Çil.'),
  mc('He never changes his mind. He is ___.', ['stubborn', 'easygoing', 'shy', 'generous'], 0, 'İnatçı.'),
  mc('"What is your teacher like?" — "___"', ['She is helpful.', 'She has blue eyes.', 'She is 40.', 'She is in the class.'], 0, 'Kişilik.'),
  mc('My brother is ___ than me.', ['funny', 'funnier', 'more funnier', 'funniest'], 1, 'funnier.'),
  mc('A man has hair on his chin. He has a ___.', ['beard', 'moustache', 'fringe', 'freckle'], 0, 'Sakal.'),
  mc('"She is very kind ___ she always helps others."', ['but', 'because', 'or', 'so'], 1, 'Sebep.'),
  dy('"Arrogant" kibirli demektir.', True, 'Arrogant.'),
  dy('"Outgoing" utangaç demektir.', False, 'Dışa dönük.'),
  ka('"Bıyık" İngilizcede nedir?', ['moustache', 'mustache', 'a moustache'], 'Moustache.'),
  ka('"What does he ___ like?" (görünüş sorusu)', ['look'], 'Look.')])

# ---------- 2: Sports ----------
unite(D, 2, 'Sports', 16, C(2, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Frequency adverbs and routines', ['E7.2.L1 Sıklık zarflarını tanır', 'E7.2.SI1 Olayların sıklığıyla ilgili sorular sorar'], [
  ('How often?', tablo(['Soru', 'Cevap'], ['How often do you exercise?', 'Twice a week.'], ['How often does he train?', 'Every day.'], ['How often do they play tennis?', 'Once a month.']) +
   "<p><i>once (bir kez), twice (iki kez), three times (üç kez) + a day/week/month/year</i>.</p>"),
  ('Sıklık zarfları', "<p><b>always > usually > often > sometimes > rarely/seldom > never</b></p><p><i>He <b>usually</b> goes jogging in the park. I <b>never</b> go on a diet.</i></p>" + tablo(['Spor', 'Fiil'], ['football, basketball, tennis, chess', 'play'], ['swimming, jogging, skiing, cycling', 'go'], ['karate, judo, gymnastics, yoga', 'do']))],
  [ex('"I play tennis on Mondays and Thursdays." How often?', ['Haftada iki gün', 'twice a week'], 'Twice a week.'),
   ex('Boşluğa play, go veya do yazınız: "She ___ karate."', ['Dövüş sporları ve bireysel disiplinler do ile'], 'does')],
  [mc('He ___ swimming every summer.', ['plays', 'goes', 'does', 'makes'], 1, 'go swimming.'),
   mc('"How often do you watch matches?" — "___"', ['At 9 p.m.', 'Once a week.', 'In the stadium.', 'With my dad.'], 1, 'Sıklık.'),
   mc('Which adverb means "%0"?', ['always', 'sometimes', 'never', 'often'], 2, 'Never.'),
   dy('"We do yoga." doğru bir kullanımdır.', True, 'do yoga.'),
   dy('"Twice" üç kez demektir.', False, 'İki kez.'),
   ka('"Bir kez" İngilizcede nedir?', ['once'], 'Once.')]),
 konu(2, 'Talking about sports with reasons', ['E7.2.SP1 Rutinlerini sıklık zarflarıyla ve sebepleriyle anlatır', 'E7.2.R1 Spor rutinleriyle ilgili metinleri anlar'], [
  ('Spor kelimeleri', tablo(['Kelime', 'Türkçe'], ['train', 'antrenman yapmak'], ['tournament', 'turnuva'], ['champion', 'şampiyon'], ['score a goal', 'gol atmak'], ['win / lose', 'kazanmak / kaybetmek'], ['healthy diet', 'sağlıklı beslenme'], ['go on a diet', 'diyet yapmak'])),
  ('Sebep ve açıklama', "<p><i>She eats healthy food <b>because</b> she wants to be fit. He trains every day <b>to</b> win the tournament.</i></p><p>Tercih: <i>I <b>prefer</b> swimming <b>to</b> running.</i></p>")],
  [ex('"Why does she train every day?" — Turnuvayı kazanmak istiyor.', ['Sebep: because she wants to …', 'win the tournament'], 'Because she wants to win the tournament.'),
   ex('"Koşmaya yüzmeyi tercih ederim." İngilizce yazınız.', ['prefer A to B', 'swimming to running'], 'I prefer swimming to running.')],
  [mc('A person who wins the final is the ___.', ['champion', 'coach', 'referee', 'player'], 0, 'Şampiyon.'),
   mc('She ___ trains on Sundays. She always rests.', ['never', 'always', 'usually', 'often'], 0, 'Asla.'),
   mc('Our team ___ the match yesterday. We were sad.', ['won', 'lost', 'scored', 'trained'], 1, 'Kaybetti.'),
   dy('"Tournament" turnuva demektir.', True, 'Tournament.'),
   dy('"I prefer football than basketball." doğrudur.', False, 'prefer … to …'),
   ka('"Gol atmak": ___ a goal', ['score'], 'Score.')])],
 [ex('Metin: "Kaan is a basketball player. He trains three times a week. He always eats healthy food because he wants to be strong. He never plays computer games late at night." Kaan haftada kaç kez antrenman yapar?', ['"He trains three times a week"'], 'Haftada üç kez.'),
  ex('"She rarely goes cycling." Rarely ne anlama gelir?', ['Sıklık zarfı', 'Çok az'], 'Nadiren.')],
 [mc('They ___ football after school.', ['play', 'go', 'do', 'make'], 0, 'play football.'),
  mc('I ___ go jogging. Maybe once a year.', ['rarely', 'always', 'usually', 'often'], 0, 'Nadiren.'),
  mc('How often ___ she do gymnastics?', ['do', 'does', 'is', 'are'], 1, 'she → does.'),
  mc('Which one is NOT a sport?', ['judo', 'chess', 'tournament', 'skiing'], 2, 'Turnuva.'),
  mc('He trains hard ___ he wants to be a champion.', ['because', 'but', 'or', 'so'], 0, 'Sebep.'),
  mc('"Three times a day" ne demektir?', ['günde üç kez', 'haftada üç kez', 'yılda üç kez', 'üç günde bir'], 0, 'Günde üç kez.'),
  dy('"go skiing" doğru bir kullanımdır.', True, 'go + -ing.'),
  dy('"Always" ile "never" aynı anlamdadır.', False, 'Zıt.'),
  ka('"İki kez" İngilizcede nedir?', ['twice', 'two times'], 'Twice.'),
  ka('"She ___ (do) karate every Friday."', ['does'], 'Does.')])

# ---------- 3: Biographies ----------
unite(D, 3, 'Biographies', 16, C(3, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Past events: was/were and regular verbs', ['E7.3.L1 Geçmiş olay ve tarihleri içeren konuşmalarda bilgileri tanır', 'E7.3.SI1 Belirli zamanlı geçmiş olaylar hakkında konuşur'], [
  ('Simple Past', "<p><b>was/were:</b> <i>She <b>was</b> a hardworking person.</i> <b>Düzenli fiiller -ed:</b> <i>move → moved, die → died, graduate → graduated, marry → married</i>.</p>" + tablo(['Olumlu', 'Olumsuz', 'Soru'], ['He moved to Manchester.', "He didn't move …", 'Did he move …?'], ['She was born in 1970.', "She wasn't born …", 'Where was she born?'])),
  ('Hayat olayları', tablo(['İfade', 'Türkçe'], ['be born', 'doğmak'], ['grow up', 'büyümek'], ['graduate (from)', 'mezun olmak'], ['get married / engaged', 'evlenmek / nişanlanmak'], ['win an award', 'ödül kazanmak'], ['die', 'ölmek']) + "<p>Tarih: <i><b>in</b> 1970, <b>on</b> 5 May 1970, <b>at</b> the age of 20</i>.</p>")],
  [ex('"Aziz Sancar ___ (born) in Mardin in 1946." boşluğunu doldurunuz.', ['Doğum → be born', 'Geçmiş, tekil: was born'], 'was born'),
   ex('"When did she graduate?" — 1995\'te. Cevabı yazınız.', ['Yıl → in', 'graduated'], 'She graduated in 1995.')],
  [mc('Mozart ___ born in 1756.', ['is', 'was', 'were', 'did'], 1, 'was born.'),
   mc('They ___ married in 2010.', ['get', 'got', 'gets', 'getting'], 1, 'got married.'),
   mc('Where ___ Atatürk born?', ['did', 'was', 'were', 'is'], 1, 'Where was … born?'),
   dy('"Graduate" mezun olmak demektir.', True, 'Graduate.'),
   dy('"on 1990" doğru kullanımdır.', False, 'in 1990.'),
   ka('"die" fiilinin geçmiş hali nedir?', ['died'], 'Died.')]),
 konu(2, 'Irregular verbs and life stories', ['E7.3.SP1 Geçmiş olayları ve deneyimleri anlatır', 'E7.3.R1 Biyografilerde isim ve tarih gibi bilgileri bulur'], [
  ('Düzensiz fiiller', tablo(['Fiil', 'Geçmiş', 'Fiil', 'Geçmiş'], ['go', 'went', 'become', 'became'], ['write', 'wrote', 'begin', 'began'], ['grow up', 'grew up', 'win', 'won'], ['leave', 'left', 'build', 'built'], ['find', 'found', 'teach', 'taught'])),
  ('Biyografi okuma', "<p>Biyografide olaylar <b>kronolojik</b> sırayla verilir: doğum → eğitim → kariyer → başarılar → ölüm.</p><p><i>Why did s/he move to Manchester? — S/he moved to Manchester <b>to study</b> physics.</i> (amaç: to + fiil)</p><p>Sıralama: <i>first, then, after that, finally</i>.</p>")],
  [ex('"She ___ (write) many novels." boşluğunu doldurunuz.', ['write düzensiz', 'wrote'], 'wrote'),
   ex('"Why did he go to Paris?" — Resim okumak için.', ['Amaç: to + fiil', 'to study painting'], 'He went to Paris to study painting.')],
  [mc('Mimar Sinan ___ many mosques.', ['builded', 'built', 'build', 'builds'], 1, 'build → built.'),
   mc('He ___ the Nobel Prize in 2015.', ['win', 'won', 'wins', 'winned'], 1, 'win → won.'),
   mc('"Did she become a doctor?" — "Yes, she ___."', ['did', 'was', 'does', 'became'], 0, 'Yes, she did.'),
   dy('"teach" fiilinin geçmiş hali "taught"tır.', True, 'Taught.'),
   dy('Biyografiler genellikle şimdiki zamanla yazılır.', False, 'Geçmiş zamanla.'),
   ka('"begin" fiilinin geçmiş hali nedir?', ['began'], 'Began.')])],
 [ex('Biyografi: "Aziz Sancar was born in Savur, Mardin in 1946. He graduated from İstanbul University. He went to the USA to study. In 2015, he won the Nobel Prize in Chemistry." Aziz Sancar Nobel Ödülü\'nü ne zaman kazandı?', ['"In 2015, he won the Nobel Prize"'], 'In 2015.'),
  ex('"He left school at the age of 16." cümlesini olumsuz yapınız.', ["didn't + yalın fiil", 'left → leave'], "He didn't leave school at the age of 16.")],
 [mc('She ___ up in a small village.', ['grow', 'grew', 'growed', 'grown'], 1, 'grew up.'),
  mc('When ___ he die?', ['did', 'was', 'does', 'is'], 0, 'When did he die?'),
  mc('Neşet Ertaş ___ a famous folk musician.', ['is', 'was', 'were', 'be'], 1, 'Geçmiş.'),
  mc('They moved to İzmir ___ 1998.', ['on', 'at', 'in', 'by'], 2, 'Yıl → in.'),
  mc('Which word is NOT about life events?', ['born', 'graduate', 'marry', 'jogging'], 3, 'Jogging.'),
  mc('"He went to London to learn English." "to learn" ne bildirir?', ['amaç', 'zaman', 'yer', 'zıtlık'], 0, 'Amaç.'),
  dy('"Award" ödül demektir.', True, 'Award.'),
  dy('"She didn\'t went" doğrudur.', False, "didn't go."),
  ka('"find" fiilinin geçmiş hali nedir?', ['found'], 'Found.'),
  ka('"She ___ born in Ankara." (to be, geçmiş)', ['was'], 'Was.')])

# ---------- 4: Wild Animals ----------
unite(D, 4, 'Wild Animals', 12, C(4, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Wild animals and their habitats', ['E7.4.L2 Basit sözlü metinlerde vahşi hayvan adlarını tanır', 'E7.4.SI1 Vahşi hayvanların özellikleri hakkında sorular sorar'], [
  ('Hayvanlar ve özellikleri', tablo(['Hayvan', 'Yaşam alanı', 'Beslenme'], ['tiger', 'Asian forests', 'meat (carnivore)'], ['panda', 'bamboo forests (China)', 'bamboo (herbivore)'], ['polar bear', 'the Arctic', 'fish, seals'], ['cheetah', 'savanna (Africa)', 'meat'], ['koala', 'Australia', 'eucalyptus leaves'], ['kangaroo', 'Australia', 'grass']) +
   "<p><i>Where do tigers live? — They live in Asia. What do pandas eat? — They eat bamboo.</i></p>"),
  ('Nesli tükenen hayvanlar', "<p><b>extinct</b> (nesli tükenmiş), <b>endangered</b> (nesli tehlikede), <i>hunt (avlamak), habitat (yaşam alanı), wildlife (yaban hayatı), poacher (kaçak avcı)</i>.</p><p><i>Dinosaurs are extinct. Pandas are endangered.</i></p><p>Hayvanların alışkanlıkları geniş zamanla anlatılır: <i>Tigers usually hunt during the day.</i></p>")],
  [ex('"Which animals are extinct?" sorusuna örnek veriniz.', ['Nesli tamamen tükenmiş: dinozor, dodo kuşu'], 'Dinosaurs and dodos are extinct.'),
   ex('"Where do koalas live?" sorusunu cevaplayınız.', ['Koalalar Avustralya\'da yaşar'], 'They live in Australia.')],
  [mc('Polar bears live in ___.', ['the Arctic', 'the desert', 'the jungle', 'the savanna'], 0, 'Kutup.'),
   mc('Pandas eat ___.', ['meat', 'bamboo', 'fish', 'insects'], 1, 'Bambu.'),
   mc('An animal which no longer exists is ___.', ['endangered', 'extinct', 'wild', 'huge'], 1, 'Extinct.'),
   dy('"Endangered" nesli tehlikede demektir.', True, 'Endangered.'),
   dy('Kangaroos live in the Arctic.', False, 'Avustralya.'),
   ka('"Yaşam alanı" İngilizcede nedir?', ['habitat', 'a habitat'], 'Habitat.')]),
 konu(2, 'Suggestions to protect wildlife', ['E7.4.SP1 Basit öneriler yapar', 'E7.4.R1 Hayvanlarla ilgili metinlerde geçmiş ve şimdiki olayları anlar'], [
  ('Should / shouldn\'t', tablo(['Yapı', 'Örnek'], ['should + fiil', 'We should protect wild animals.'], ["shouldn't + fiil", "We shouldn't hunt them."], ['Soru', 'What should we do to protect wildlife?'])),
  ('Geçmişte ne oldu? (sebep)', "<p><i>Some animals <b>became</b> extinct <b>because</b> people <b>hunted</b> them. People <b>destroyed</b> their habitats.</i></p><p>Önlemler: <i>build national parks, stop hunting, plant trees, don't buy animal products like ivory (fildişi)</i>.</p>")],
  [ex('Yaban hayatını korumak için bir öneri yazınız (should).', ['should + yalın fiil', 'örn. protect their habitats'], 'We should protect their habitats.'),
   ex('"Why did the dodo become extinct?" — İnsanlar onları avladı.', ['Sebep: because', 'hunted'], 'Because people hunted them.')],
  [mc('We ___ cut down the forests.', ["shouldn't", 'should', 'must to', 'can'], 0, 'Öneri (olumsuz).'),
   mc('People ___ tigers for their fur in the past.', ['hunt', 'hunted', 'hunts', 'hunting'], 1, 'Geçmiş.'),
   mc('What should we do to save pandas?', ['We should hunt them.', 'We should protect bamboo forests.', 'We should buy their fur.', 'We shouldn\'t care.'], 1, 'Koruma.'),
   dy('"Should" tavsiye/öneri bildirir.', True, 'Should.'),
   dy('"We should to protect animals." doğrudur.', False, 'should + yalın fiil.'),
   ka('"Kaçak avcı" İngilizcede nedir?', ['poacher', 'a poacher'], 'Poacher.')])],
 [ex('Metin: "Cheetahs are the fastest land animals. They live in Africa. They usually hunt in the morning. Their number decreased because people destroyed their habitats. We should build more national parks." Çitaların sayısı neden azaldı?', ['"because people destroyed their habitats"'], 'İnsanlar yaşam alanlarını yok ettiği için.'),
  ex('"Tigers ___ (hunt) at night." boşluğunu doldurunuz.', ['Genel alışkanlık → Simple Present', 'Tigers çoğul → hunt'], 'hunt')],
 [mc('Which animal is carnivore?', ['panda', 'koala', 'tiger', 'kangaroo'], 2, 'Kaplan et yer.'),
  mc('Dinosaurs ___ millions of years ago.', ['live', 'lived', 'lives', 'are living'], 1, 'Geçmiş.'),
  mc('You ___ feed wild animals in the park.', ["shouldn't", 'should', 'can', 'are'], 0, 'Tavsiye: yapmamalısın.'),
  mc('Where do cheetahs live?', ['in Africa', 'in the Arctic', 'in Australia', 'in Antarctica'], 0, 'Afrika.'),
  mc('"Wildlife" ne demektir?', ['yaban hayatı', 'evcil hayvan', 'hayvanat bahçesi', 'çiftlik'], 0, 'Yaban hayatı.'),
  mc('Elephants are endangered ___ people hunt them for ivory.', ['because', 'but', 'so', 'or'], 0, 'Sebep.'),
  dy('Koalas eat eucalyptus leaves.', True, 'Okaliptüs.'),
  dy('"Extinct" bir hayvanın bugün yaşamaya devam ettiğini gösterir.', False, 'Nesli tükenmiş.'),
  ka('"Fildişi" İngilizcede nedir?', ['ivory'], 'Ivory.'),
  ka('"What ___ we do to protect wildlife?" (öneri sorusu)', ['should'], 'Should.')])

# ---------- 5: Television ----------
unite(D, 5, 'Television', 16, C(5, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'TV programs and preferences', ['E7.5.SI1 Başkalarının tercihleri hakkında sorular sorar', 'E7.5.SP1 Tercihlerini ifade eder'], [
  ('TV programları', tablo(['Program', 'Türkçe'], ['news', 'haberler'], ['documentary', 'belgesel'], ['talk show', 'sohbet programı'], ['reality show', 'gerçeklik şovu'], ['soap opera', 'pembe dizi'], ['cartoon', 'çizgi film'], ['quiz show', 'yarışma'], ['sports program', 'spor programı'], ['sitcom', 'durum komedisi'])),
  ('Tercih ve fikir bildirme', tablo(['İşlev', 'Örnek'], ['Tercih', 'I prefer documentaries to soap operas.'], ['Favori', 'My favourite TV program is a quiz show.'], ['Fikir', 'I think reality shows are pretty boring.'], ['Fikir sorma', 'What do you think about cartoons?']) +
   "<p>Sıfatlar: <i>amusing/funny, boring, educational (öğretici), exciting, informative (bilgilendirici), violent (şiddet içeren)</i>.</p>")],
  [ex('"I like documentaries more than cartoons." cümlesini prefer ile yazınız.', ['prefer A to B'], 'I prefer documentaries to cartoons.'),
   ex('Haberleri hangi sıfatla tanımlarsınız? (bilgilendirici)', ['Bilgi veren → informative'], 'informative')],
  [mc('A program about animals and nature is a ___.', ['soap opera', 'documentary', 'sitcom', 'quiz show'], 1, 'Belgesel.'),
   mc('She ___ talk shows to reality shows.', ['prefers', 'likes than', 'prefer', 'is prefer'], 0, 'prefers … to.'),
   mc('"What do you think about soap operas?" — "___"', ['I think they are boring.', 'At 8 p.m.', 'On channel 5.', 'Yes, I do.'], 0, 'Fikir.'),
   dy('"Educational" öğretici demektir.', True, 'Educational.'),
   dy('A cartoon is a program about news.', False, 'Çizgi film.'),
   ka('"Haberler" İngilizcede nedir?', ['news', 'the news'], 'News.')]),
 konu(2, 'Routines and past experiences about TV', ['E7.5.SI2 Geçmiş olaylar ve kişisel deneyimler hakkında konuşur', 'E7.5.L1 Günlük rutin ve tercihlerle ilgili konuşmaları anlar'], [
  ('Rutinler', "<p><i>I never/sometimes/often/usually/always watch football matches at weekends. I can't wait for it!</i></p><p>TV ile ilgili kelimeler: <i>channel (kanal), remote control (kumanda), episode (bölüm), series (dizi), audience (izleyici), broadcast (yayınlamak)</i>.</p>"),
  ('Geçmişte izlediklerimiz', tablo(['Soru', 'Cevap'], ['Did you watch the match last night?', "Yes, I did. It was exciting! / No, I didn't."], ['What did you watch yesterday?', 'I watched a documentary about whales.'], ['Was it interesting?', 'Yes, it was. / No, it wasn\'t.']))],
  [ex('"Did you watch the news yesterday?" — Evet, izledim, bilgilendiriciydi.', ['Kısa cevap: Yes, I did.', 'It was informative.'], 'Yes, I did. It was informative.'),
   ex('"The new series is on channel 4 every Tuesday." Dizi ne zaman yayınlanır?', ['every Tuesday'], 'Her salı.')],
  [mc('I lost the ___. I can\'t change the channel.', ['remote control', 'episode', 'audience', 'series'], 0, 'Kumanda.'),
   mc('What ___ you watch last night?', ['did', 'do', 'were', 'was'], 0, 'Geçmiş soru.'),
   mc('He ___ watches horror films. He hates them.', ['never', 'always', 'usually', 'often'], 0, 'Asla.'),
   dy('"Episode" bölüm demektir.', True, 'Episode.'),
   dy('"Did you watched the film?" doğrudur.', False, 'Did you watch.'),
   ka('"Kanal" İngilizcede nedir?', ['channel', 'a channel'], 'Channel.')])],
 [ex('Diyalog: "A: Did you watch the quiz show last night? B: No, I didn\'t. I prefer documentaries. I watched one about the ocean. It was very educational." B dün akşam ne izledi?', ['"I watched one about the ocean" → belgesel'], 'Okyanus hakkında bir belgesel.'),
  ex('"I think reality shows are ___ (sıkıcı)."', ['boring'], 'boring')],
 [mc('Which is a funny program?', ['news', 'sitcom', 'documentary', 'weather forecast'], 1, 'Komedi.'),
  mc('My favourite TV program ___ a cartoon.', ['is', 'are', 'am', 'be'], 0, 'is.'),
  mc('"Did they like the film?" — "No, they ___."', ["didn't", "don't", "weren't", 'did'], 0, "No, they didn't."),
  mc('People who watch a TV program are the ___.', ['audience', 'channel', 'remote', 'episode'], 0, 'İzleyici.'),
  mc('Violent films are not good for children. "Violent" = ?', ['şiddet içeren', 'eğlenceli', 'öğretici', 'sıkıcı'], 0, 'Şiddet.'),
  mc('I prefer quiz shows ___ talk shows.', ['to', 'than', 'from', 'with'], 0, 'prefer … to.'),
  dy('"Soap opera" pembe dizi demektir.', True, 'Soap opera.'),
  dy('"I can\'t wait for it" ifadesi sabırsızlık/heyecan bildirir.', True, 'Sabırsızlıkla bekliyorum.'),
  ka('"Belgesel" İngilizcede nedir?', ['documentary', 'a documentary'], 'Documentary.'),
  ka('"What ___ you think about the news?" (fikir sorusu)', ['do'], 'Do.')])

# ---------- 6: Celebrations ----------
unite(D, 6, 'Celebrations', 12, C(6, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Offers, accepting and refusing', ['E7.6.SP1 Öneride bulunur, kabul eder ve reddeder', 'E7.6.L1 Öneri, ihtiyaç ve miktarla ilgili sözleri tanır'], [
  ('Would you like …?', tablo(['İkram/teklif', 'Kabul', 'Ret'], ['Would you like some cake?', 'Yes, please. Just a little.', 'No, thanks. I am full.'], ['Would you like a sandwich?', "Yes, I'd love one.", "No, thank you. I'm not hungry."], ["I'll get a juice. Would you like one?", 'Sure, thanks!', "No, I'm fine, thanks."])),
  ('Kutlama kelimeleri', tablo(['Kelime', 'Türkçe'], ['guest / guest list', 'misafir / davetli listesi'], ['decorate', 'süslemek'], ['balloon', 'balon'], ['candle', 'mum'], ['invitation card', 'davetiye'], ['surprise party', 'sürpriz parti'], ['host', 'ev sahibi'])) ],
  [ex('Misafirinize çay ikram ediniz.', ['Kibar ikram: Would you like …?'], 'Would you like some tea?'),
   ex('"Would you like some pizza?" Tok olduğunuz için reddediniz.', ['No, thanks + sebep', "I'm full"], "No, thanks. I'm full.")],
  [mc('"Would you like some lemonade?" — "___"', ['Yes, please.', 'Yes, I would like it is.', 'I am lemonade.', 'No, I am.'], 0, 'Kabul.'),
   mc('We put ___ on the birthday cake.', ['candles', 'guests', 'invitations', 'hosts'], 0, 'Mum.'),
   mc('Which one is a refusal?', ['Yes, please.', "No, thanks. I'm full.", 'Sure!', "I'd love one."], 1, 'Ret.'),
   dy('"Decorate" süslemek demektir.', True, 'Decorate.'),
   dy('"Host" partideki misafir demektir.', False, 'Ev sahibi.'),
   ka('"Davetiye" İngilizcede: invitation ___', ['card', 'invitation card'], 'Card.')]),
 konu(2, 'Arrangements, needs and quantity', ['E7.6.SI1 Hazırlık ve işlem sırası hakkında konuşur', 'E7.6.SP2 İhtiyaç ve miktar bildirir'], [
  ('Sıralama', "<p>Bir partiyi hazırlamayı sıralı anlatırız: <i><b>First</b>, you should prepare a guest list. <b>Then</b>, you should decorate your place. <b>After that</b>, send the invitation cards. <b>Finally</b>, prepare lots of food.</i></p>"),
  ('İhtiyaç ve miktar', tablo(['Sayılabilen', 'Sayılamayan', 'Her ikisi'], ['How many balloons do we need?', 'How much juice do we need?', 'some (olumlu), any (olumsuz/soru)'], ['a few / many', 'a little / much', 'a lot of / lots of']) +
   "<p><i>We need <b>some</b> paper plates. We don't need <b>any</b> candles. How <b>many</b> guests are there? How <b>much</b> cake do you want? — Just a little.</i></p>")],
  [ex('"How ___ sugar do we need?" boşluğa ne gelir?', ['sugar sayılamaz', 'How much'], 'much'),
   ex('Parti hazırlığını sıralayınız: (a) decorate (b) make a guest list (c) prepare food', ['İlk olarak misafir listesi', 'Sonra süsleme', 'En son yemek'], 'b – a – c (First, … Then, … Finally, …)')],
  [mc('We don\'t have ___ balloons.', ['some', 'any', 'much', 'a little'], 1, 'Olumsuz → any.'),
   mc('How ___ guests are coming?', ['much', 'many', 'any', 'little'], 1, 'Sayılabilir.'),
   mc('___, buy a cake. Then, invite your friends.', ['Finally', 'First', 'After', 'Last'], 1, 'İlk adım.'),
   dy('"A little" sayılamayan isimlerle kullanılır.', True, 'a little juice.'),
   dy('"How many milk?" doğrudur.', False, 'How much milk.'),
   ka('Sıralamada son adım için hangi kelime kullanılır? (F ile başlar)', ['finally', 'lastly'], 'Finally.')])],
 [ex('Metin: "To organize a birthday party, first, you should make a guest list. Then, buy some balloons and decorate the room. After that, order a big cake. Finally, don\'t forget the candles!" Odayı süslemeden önce ne yapılmalı?', ['Sıra: guest list → balloons & decorate', 'Süslemeden önce davetli listesi'], 'Davetli listesi hazırlanmalı (ve balon alınmalı).'),
  ex('"Would you like some more rice?" Biraz almak istiyorsunuz; cevap veriniz.', ['Yes, please + just a little'], 'Yes, please. Just a little.')],
 [mc('Would you like ___ coffee?', ['some', 'many', 'a few', 'any'], 0, 'Teklifte some.'),
  mc('We need ___ chairs for the guests.', ['a lot of', 'much', 'a little', 'any'], 0, 'Çok sayıda.'),
  mc('"Is there ___ cake left?" — "No, there isn\'t."', ['any', 'some', 'many', 'a few'], 0, 'Soru → any.'),
  mc('Which is NOT a sequence word?', ['first', 'then', 'finally', 'because'], 3, 'Because sebep.'),
  mc('"I\'m full." ne demektir?', ['Doydum.', 'Acıktım.', 'Yoruldum.', 'Hazırım.'], 0, 'Tokum.'),
  mc('How ___ lemonade do we need? — Two litres.', ['much', 'many', 'few', 'any'], 0, 'Sayılamaz.'),
  dy('"Surprise party" sürpriz parti demektir.', True, 'Surprise party.'),
  dy('"Would you like …?" ifadesi bir şey ikram ederken kullanılır.', True, 'İkram.'),
  ka('"Misafir" İngilizcede nedir?', ['guest', 'a guest'], 'Guest.'),
  ka('"How ___ balloons do we need?"', ['many'], 'Many.')])

# ---------- 7: Dreams ----------
unite(D, 7, 'Dreams', 12, C(7, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Making predictions with will', ['E7.7.SI1 Basit tahminler hakkında konuşur', 'E7.7.L1 Tahmin ve gelecek olaylarla ilgili sözleri anlar'], [
  ('Will / won\'t', tablo(['Olumlu', 'Olumsuz', 'Soru'], ['The world will be a more peaceful place.', "People won't use paper money.", 'Will they be the champion?']) +
   "<p>Cevaplar: <i>I hope so. (Umarım öyle olur.) / I hope not. (Umarım olmaz.) / I think so. / I don't think so.</i></p>"),
  ('Kesinlik dereceleri', tablo(['İfade', 'Kesinlik'], ['will definitely', '%100 – kesinlikle'], ['will probably', '%80 – muhtemelen'], ['may / might', '%50 – belki'], ["probably won't", '%20'], ["definitely won't", '%0']) +
   "<p><i>I will <b>definitely</b> go to university, but I <b>may not</b> live in a big city.</i></p>")],
  [ex('"Will Türkiye win the match?" — Umarım öyle olur.', ['Olumlu umut → I hope so.'], 'I hope so.'),
   ex('"Belki pilot olurum." İngilizce yazınız.', ['Belki → may/might', 'become a pilot'], 'I may become a pilot.')],
  [mc('I think robots ___ do housework in the future.', ['will', 'are', 'did', 'was'], 0, 'Tahmin.'),
   mc('"Will it snow tomorrow?" — "I hope ___. I love snow!"', ['so', 'not', 'yes', 'it'], 0, 'I hope so.'),
   mc('I am not sure. I ___ go to the party.', ['may', 'will definitely', 'did', 'was'], 0, 'Belki.'),
   dy('"won\'t" = "will not".', True, 'Kısaltma.'),
   dy('"I will definitely" ifadesi belirsizlik bildirir.', False, 'Kesinlik bildirir.'),
   ka('"Umarım olmaz." İngilizcede: I hope ___.', ['not'], 'Not.')]),
 konu(2, 'Dreams for the future', ['E7.7.SP1 Tahminlerini aktarır', 'E7.7.R1 Tahminlerle ilgili kısa metinleri anlar'], [
  ('Gelecek hayalleri', tablo(['Kelime', 'Türkçe'], ['dream', 'hayal'], ['career', 'kariyer'], ['predict / prediction', 'tahmin etmek / tahmin'], ['imagine', 'hayal etmek'], ['peaceful', 'barışçıl'], ['receive', 'almak (ödül, mektup)'], ['fortune teller', 'falcı']) +
   "<p><i>What is your dream for the future? — I will be a scientist and I will receive a big award.</i></p>"),
  ('Tahmin metinleri', "<p>Geleceğe dair metinlerde <b>will, may, probably, definitely, I think, I believe</b> kalıpları sık geçer. <i>In 2050, the Internet will become more popular. People will probably live longer.</i></p>")],
  [ex('Kendi geleceğinizle ilgili kesin bir tahmin yazınız.', ['will definitely + yalın fiil'], 'I will definitely learn three languages.'),
   ex('"People may live on the Moon." Bu cümlenin kesinliği nedir?', ['may → %50 olasılık'], 'Belki (olası ama kesin değil).')],
  [mc('What is your ___ for the future? — I want to be a vet.', ['dream', 'award', 'guess', 'career day'], 0, 'Hayal.'),
   mc('"She will probably be famous." Probably ne demektir?', ['muhtemelen', 'kesinlikle', 'asla', 'dün'], 0, 'Muhtemelen.'),
   mc('Scientists ___ find a cure for the disease. (muhtemelen)', ['will probably', 'probably will not never', 'did', 'were'], 0, 'will probably.'),
   dy('"Imagine" hayal etmek demektir.', True, 'Imagine.'),
   dy('"I will can fly." doğru bir cümledir.', False, 'will be able to.'),
   ka('"Tahmin etmek" İngilizcede (P ile başlayan fiil)?', ['predict', 'to predict'], 'Predict.')])],
 [ex('Metin: "I have big dreams. I will definitely study medicine. I may live abroad for some years. I think the world will be more peaceful in the future." Yazar hangi konuda emin değildir?', ['may → belirsizlik', 'Yurt dışında yaşamak'], 'Yurt dışında yaşayıp yaşamayacağından.'),
  ex('"Will people travel to Mars?" Olumsuz umut cevabı veriniz.', ['I hope not.'], 'I hope not.')],
 [mc('In the future, cars ___ fly.', ['will', 'did', 'are', 'were'], 0, 'Tahmin.'),
  mc('"Do you think it will rain?" — "I ___ so."', ['think', 'will', 'am', 'may'], 0, 'I think so.'),
  mc('Which shows the least certainty?', ['will definitely', 'will probably', 'may', 'will'], 2, 'May.'),
  mc('She ___ be a famous singer one day.', ['will', 'wills', 'is will', 'willing'], 0, 'will + yalın.'),
  mc('"Career" ne demektir?', ['kariyer', 'kariyer günü', 'hayal', 'falcı'], 0, 'Kariyer.'),
  mc('People ___ use cash in the future. (olumsuz tahmin)', ["won't", "don't", "didn't", "aren't"], 0, "won't."),
  dy('"I hope so" umarım öyle olur demektir.', True, 'I hope so.'),
  dy('"Peaceful" savaşçı demektir.', False, 'Barışçıl.'),
  ka('"Hayal" İngilizcede nedir?', ['dream', 'a dream'], 'Dream.'),
  ka('"Will they win?" — "Yes, they ___."', ['will'], 'Will.')])

# ---------- 8: Public Buildings ----------
unite(D, 8, 'Public Buildings', 12, C(8, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Public buildings', ['E7.8.L1 Kamu binalarının adlarını tanır', 'E7.8.R1 Kamu binalarıyla ilgili basit metinleri anlar'], [
  ('Kamu binaları', tablo(['Bina', 'Türkçe', 'Ne yapılır?'], ['police station', 'karakol', 'report a crime'], ['hospital', 'hastane', 'see a doctor'], ['post office', 'postane', 'send a letter'], ['bank', 'banka', 'withdraw money'], ['town hall', 'belediye binası', 'pay taxes, ask for services'], ['fire station', 'itfaiye', 'call firefighters'], ['courthouse', 'adliye', 'go to court'], ['art gallery / museum', 'sanat galerisi / müze', 'see works of art'])),
  ('Diğer yerler', tablo(['Yer', 'Türkçe'], ['bakery', 'fırın'], ['chemist / pharmacy', 'eczane'], ['bookshop', 'kitapçı'], ['shopping mall', 'alışveriş merkezi'], ['amusement park', 'lunapark'], ['dentist', 'diş hekimi muayenehanesi'])) ],
  [ex('Mektup göndermek için nereye gidersiniz?', ['Mektup → postane'], 'To the post office.'),
   ex('Yangın olursa hangi kamu kurumunu ararsınız?', ['Yangın → itfaiye'], 'The fire station (firefighters).')],
  [mc('You can buy medicine at the ___.', ['bakery', 'pharmacy', 'bank', 'courthouse'], 1, 'Eczane.'),
   mc('You can buy bread at the ___.', ['bakery', 'bookshop', 'fire station', 'town hall'], 0, 'Fırın.'),
   mc('Where do you report a burglary?', ['at the police station', 'at the bakery', 'at the art gallery', 'at the mall'], 0, 'Karakol.'),
   dy('"Town hall" belediye binası demektir.', True, 'Town hall.'),
   dy('You send letters at the hospital.', False, 'Postane.'),
   ka('"Postane" İngilizcede nedir?', ['post office', 'the post office', 'a post office'], 'Post office.')]),
 konu(2, 'Giving reasons with to + verb', ['E7.8.SI1 Sebep belirterek açıklama yapar', 'E7.8.L2 Sebep içeren açıklamaları anlar'], [
  ('Amaç bildiren to', "<p>Bir yere <b>neden</b> gittiğimizi <b>to + yalın fiil</b> ile anlatırız.</p>" + tablo(['Örnek', 'Anlamı'], ['I usually visit the hospital to see my doctor.', 'Doktorumu görmek için'], ['She went to the cinema to watch a documentary.', 'Belgesel izlemek için'], ['You may go to the police station to report the burglary.', 'Hırsızlığı bildirmek için'], ['They went to the bookshop to buy a magazine.', 'Dergi almak için'])),
  ('Should / can / may ile', "<p><i>You <b>should</b> play in the new park <b>to make</b> friends. You <b>can</b> go to the shopping mall <b>to buy</b> anything.</i></p><p>Soru: <i>Why did you go to the bank? — <b>To</b> withdraw money.</i></p>")],
  [ex('"Why did you go to the bakery?" sorusunu cevaplayınız.', ['Amaç: to + fiil', 'buy bread'], 'To buy bread.'),
   ex('"She went to the post office. She wanted to send a parcel." İki cümleyi to ile birleştiriniz.', ['Amaç cümlesi to + send'], 'She went to the post office to send a parcel.')],
  [mc('I went to the library ___ some books.', ['borrow', 'to borrow', 'borrowing', 'borrowed'], 1, 'to + fiil.'),
   mc('Why do people go to the town hall?', ['To pay taxes.', 'To swim.', 'To buy bread.', 'To see a film.'], 0, 'Vergi.'),
   mc('He went to the dentist ___ his teeth checked.', ['to get', 'for get', 'getting', 'got'], 0, 'to get.'),
   dy('"to see my doctor" ifadesi amaç bildirir.', True, 'Amaç.'),
   dy('"I went there for buy a book." doğrudur.', False, 'to buy.'),
   ka('"Why did you go to the bank?" — "To ___ money." (para çekmek)', ['withdraw', 'get'], 'Withdraw.')])],
 [ex('Metin: "Yesterday was busy. First, I went to the bank to withdraw money. Then, I visited the post office to send a letter to my grandma. Finally, I went to the bookshop to buy a sports magazine." Postaneye neden gitti?', ['"to send a letter to my grandma"'], 'Büyükannesine mektup göndermek için.'),
  ex('Hasta olduğunuzda nereye gitmelisiniz? should ve to kullanınız.', ['should go to the hospital', 'to see a doctor'], 'You should go to the hospital to see a doctor.')],
 [mc('Firefighters work at the ___.', ['fire station', 'courthouse', 'bakery', 'bank'], 0, 'İtfaiye.'),
  mc('We went to the amusement park ___ fun.', ['to have', 'having', 'have', 'for having to'], 0, 'to have fun.'),
  mc('You can see paintings at the ___.', ['art gallery', 'pharmacy', 'post office', 'police station'], 0, 'Galeri.'),
  mc('"Why did she go to the chemist?" — "___"', ['To buy some medicine.', 'Because of the post.', 'At 5 o\'clock.', 'By bus.'], 0, 'Amaç.'),
  mc('Judges work in a ___.', ['courthouse', 'bakery', 'fire station', 'mall'], 0, 'Adliye.'),
  mc('You ___ go to the new park to make friends.', ['should', 'shouldn\'t', 'did', 'are'], 0, 'Öneri.'),
  dy('"Shopping mall" alışveriş merkezi demektir.', True, 'Mall.'),
  dy('"Bakery" eczane demektir.', False, 'Fırın.'),
  ka('"Karakol" İngilizcede: police ___', ['station', 'police station'], 'Station.'),
  ka('"I went to the cinema ___ watch a film."', ['to'], 'To.')])

# ---------- 9: Environment ----------
unite(D, 9, 'Environment', 16, C(9, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Environmental problems and obligations', ['E7.9.L1 Çevreyle ilgili sık kullanılan kelime ve ifadeleri anlar', 'E7.9.SI1 Zorunluluklar hakkında konuşur'], [
  ('Çevre kelimeleri', tablo(['Kelime', 'Türkçe'], ['air / water / soil pollution', 'hava / su / toprak kirliliği'], ['global warming', 'küresel ısınma'], ['deforestation', 'ormansızlaşma'], ['waste', 'atık'], ['natural resources', 'doğal kaynaklar'], ['public transportation', 'toplu taşıma'], ['rain forest', 'yağmur ormanı'], ['renewable energy', 'yenilenebilir enerji'])),
  ('Have to / must / should', tablo(['Yapı', 'Örnek'], ['have to / has to', 'We have to start using public transportation.'], ['must', 'We must stop destroying forests.'], ['should', 'We should save water.'], ['Emir', 'Stop polluting the rivers! Turn off the lights!']) +
   "<p><i>What should we do for our environment?</i> sorusuna bu kalıplarla cevap veririz.</p>")],
  [ex('Su tasarrufu için bir zorunluluk cümlesi yazınız (must).', ['must + yalın fiil', 'save water'], 'We must save water.'),
   ex('"Deforestation" ne demektir ve neden zararlıdır?', ['Ağaçların kesilip ormanların yok olması', 'Oksijen azalır, hayvanlar yaşam alanını kaybeder'], 'Ormansızlaşma; oksijeni azaltır ve yaşam alanlarını yok eder.')],
  [mc('Factory smoke causes ___ pollution.', ['air', 'noise', 'light', 'water only'], 0, 'Hava kirliliği.'),
   mc('We ___ recycle paper and glass.', ['have to', 'has to', 'having to', 'had to be'], 0, 'We have to.'),
   mc('Which is renewable energy?', ['coal', 'solar energy', 'oil', 'gas'], 1, 'Güneş enerjisi.'),
   dy('"Global warming" küresel ısınma demektir.', True, 'Global warming.'),
   dy('"Waste" kaynak demektir.', False, 'Atık.'),
   ka('"Yağmur ormanı" İngilizcede nedir?', ['rain forest', 'rainforest'], 'Rain forest.')]),
 konu(2, 'Describing processes and giving reasons', ['E7.9.L2 Basit bir sürecin anlatımını takip eder', 'E7.9.SI2 Bir süreç için basit talimatlar verir'], [
  ('Süreç anlatma', "<p>Bir işin adımlarını <b>emir cümleleri</b> ve sıralama kelimeleriyle anlatırız:</p><p><i><b>First</b>, get the seeds. <b>Then</b>, plant them. <b>Next</b>, water them. <b>Finally</b>, wait for them to grow.</i></p>" +
   tablo(['Geri dönüşüm adımları'], ['First, collect the waste.'], ['Then, separate glass, paper and plastic.'], ['Next, put them into recycling bins.'], ['Finally, the factory recycles them.'])),
  ('Sebep bildirme', "<p><i>Rain forests are important <b>because</b> they are necessary for oxygen. We should protect wild animals <b>because</b> they are important for the ecosystem.</i></p><p>3R: <b>Reduce</b> (azalt), <b>Reuse</b> (yeniden kullan), <b>Recycle</b> (geri dönüştür).</p>")],
  [ex('Bir fidan dikme sürecini dört adımda yazınız.', ['First: dig a hole', 'Then: put the sapling', 'Next: cover with soil', 'Finally: water it'], 'First, dig a hole. Then, put the sapling in it. Next, cover it with soil. Finally, water it.'),
   ex('"Why should we protect rain forests?"', ['Sebep: because', 'Oksijen için gerekli'], 'Because they are necessary for oxygen.')],
  [mc('___, separate the waste. Then, put it into the bins.', ['First', 'Finally', 'Because', 'But'], 0, 'İlk adım.'),
   mc('Using a shopping bag again and again is ___.', ['reuse', 'pollution', 'waste', 'deforestation'], 0, 'Yeniden kullanmak.'),
   mc('Trees are important ___ they give us oxygen.', ['because', 'but', 'so', 'or'], 0, 'Sebep.'),
   dy('"Reduce" azaltmak demektir.', True, 'Reduce.'),
   dy('Süreç anlatımında genellikle emir cümleleri kullanılır.', True, 'Talimat.'),
   ka('3R\'nin son harfi (geri dönüştür) hangi kelimedir?', ['recycle'], 'Recycle.')])],
 [ex('Metin: "Our world is in danger. People cut down trees and pollute the seas. We have to use public transportation. We must recycle our waste because natural resources are limited." Neden atıkları geri dönüştürmeliyiz?', ['"because natural resources are limited"'], 'Çünkü doğal kaynaklar sınırlı.'),
  ex('"Turn off the tap while brushing your teeth." Bu cümle hangi amaca hizmet eder?', ['Musluğu kapatmak su tasarrufu sağlar'], 'Su tasarrufu.')],
 [mc('Cars and factories cause ___.', ['air pollution', 'renewable energy', 'rain forests', 'recycling'], 0, 'Hava kirliliği.'),
  mc('We ___ throw rubbish into the sea.', ["mustn't", 'must', 'have to', 'should'], 0, 'Yasak.'),
  mc('She ___ to walk to school because there is no bus.', ['has', 'have', 'must', 'should'], 0, 'has to.'),
  mc('Which is a good habit?', ['leaving the lights on', 'using both sides of paper', 'wasting water', 'using plastic bags'], 1, 'Kâğıdın iki yüzü.'),
  mc('___, wait for the plant to grow.', ['Finally', 'First', 'Because', 'But'], 0, 'Son adım.'),
  mc('"Natural resources" ne demektir?', ['doğal kaynaklar', 'doğal afetler', 'yağmur ormanları', 'atıklar'], 0, 'Doğal kaynaklar.'),
  dy('Solar energy is renewable.', True, 'Yenilenebilir.'),
  dy('"Deforestation" ağaçlandırma demektir.', False, 'Ormansızlaşma.'),
  ka('"Toplu taşıma": public ___', ['transportation', 'transport'], 'Transportation.'),
  ka('"Atık" İngilizcede nedir?', ['waste'], 'Waste.')])

# ---------- 10: Planets ----------
unite(D, 10, 'Planets', 20, C(10, 'L1', 'SI1', 'SP1', 'R1', 'W1'), [
 konu(1, 'Comparing planets', ['E7.10.SI1 Basit karşılaştırmalar yapar', 'E7.10.SP1 Genel gerçekleri çeşitli yollarla aktarır'], [
  ('Güneş Sistemi', tablo(['Gezegen', 'Bilgi'], ['Mercury', 'the smallest planet; closest to the Sun'], ['Venus', 'the hottest planet'], ['Earth', 'the only planet with known life'], ['Mars', 'the Red Planet'], ['Jupiter', 'the largest planet'], ['Saturn', 'famous for its rings'], ['Uranus', 'rotates on its side'], ['Neptune', 'the farthest planet from the Sun']) +
   "<p>Genel gerçekler geniş zamanla: <i>The Earth <b>goes</b> around the Sun. The Moon <b>orbits</b> the Earth.</i></p>"),
  ('Karşılaştırma', "<p><i>Jupiter is <b>larger than</b> Saturn. Uranus is <b>cooler than</b> Saturn. Venus is <b>the hottest</b> planet. Neptune is <b>farther</b> from the Sun <b>than</b> Uranus.</i></p>" + tablo(['Sıfat', 'Comparative', 'Superlative'], ['large', 'larger', 'the largest'], ['hot', 'hotter', 'the hottest'], ['far', 'farther', 'the farthest'], ['bright', 'brighter', 'the brightest']))],
  [ex('"Mars is ___ (small) than the Earth." boşluğunu doldurunuz.', ['small → smaller'], 'smaller'),
   ex('Güneş\'e en uzak gezegen hangisidir? İngilizce cümle kurunuz.', ['Neptün en uzak', 'far → the farthest'], 'Neptune is the farthest planet from the Sun.')],
  [mc('___ is the largest planet.', ['Mars', 'Jupiter', 'Venus', 'Mercury'], 1, 'Jüpiter.'),
   mc('Venus is ___ than Mars.', ['hotter', 'hottest', 'more hot', 'the hotter'], 0, 'hotter.'),
   mc('The Moon ___ the Earth.', ['orbits', 'orbit', 'is orbit', 'orbited always'], 0, 'Genel gerçek.'),
   dy('Saturn is famous for its rings.', True, 'Halkalar.'),
   dy('Mercury is the largest planet.', False, 'En küçük.'),
   ka('"Kızıl Gezegen" hangisidir? (İngilizce adı)', ['mars'], 'Mars.')]),
 konu(2, 'Space discoveries and past events', ['E7.10.SI2 Geçmiş olaylar hakkında konuşur', 'E7.10.L1 Popüler bilim konularını tanır'], [
  ('Uzay keşifleri', tablo(['Kelime', 'Türkçe'], ['astronaut', 'astronot'], ['spacecraft / rocket', 'uzay aracı / roket'], ['telescope', 'teleskop'], ['discover', 'keşfetmek'], ['launch', 'fırlatmak'], ['surface', 'yüzey'], ['evidence', 'kanıt'], ['solar system', 'güneş sistemi'])),
  ('Geçmiş olaylar ve sorular', "<p><i>When did scientists discover Pluto? — In 1930. In 2003, the Mars Exploration Mission began. They discovered evidence of water.</i></p><p><i>In 1969, Neil Armstrong <b>walked</b> on the Moon.</i></p><p>Bilgi soruları: <i>Is there any water on the surface of Mars? Is there life on other planets? What do you know about our solar system?</i></p>")],
  [ex('"When did people first walk on the Moon?" sorusunu cevaplayınız.', ['1969, Apollo 11', 'In 1969'], 'In 1969.'),
   ex('"Is there any water on Mars?" sorusuna uygun cevap veriniz.', ['Bilim insanları Mars\'ta su (buz) kanıtı buldu'], 'Yes, scientists found evidence of water (ice) on Mars.')],
  [mc('An ___ travels into space.', ['astronaut', 'engineer', 'astronomer', 'pilot'], 0, 'Astronot.'),
   mc('Scientists ___ a new planet last year.', ['discover', 'discovered', 'discovers', 'are discover'], 1, 'Geçmiş.'),
   mc('We use a ___ to look at stars.', ['telescope', 'microscope', 'rocket', 'surface'], 0, 'Teleskop.'),
   dy('"Launch" fırlatmak demektir.', True, 'Launch.'),
   dy('"Evidence" kanıt değil, hayal demektir.', False, 'Kanıt.'),
   ka('"Güneş sistemi" İngilizcede nedir?', ['solar system', 'the solar system'], 'Solar system.')])],
 [ex('Metin: "Jupiter is the largest planet in our solar system. It is bigger than all the other planets together. In 1610, Galileo discovered four moons of Jupiter with his telescope." Galileo Jüpiter\'in uydularını neyle keşfetti?', ['"with his telescope"'], 'Teleskobuyla.'),
  ex('"Uranus is cold. Neptune is colder." Neptün ve Uranüs\'ü karşılaştırınız.', ['cold → colder'], 'Neptune is colder than Uranus.')],
 [mc('The Earth is ___ than Mars.', ['bigger', 'biggest', 'more big', 'the biggest'], 0, 'Daha büyük.'),
  mc('When ___ the first astronaut go into space?', ['did', 'does', 'was', 'is'], 0, 'Geçmiş soru.'),
  mc('Which planet is closest to the Sun?', ['Mercury', 'Venus', 'Earth', 'Neptune'], 0, 'Merkür.'),
  mc('They ___ a rocket in 2020.', ['launched', 'launch', 'launches', 'launching'], 0, 'Geçmiş.'),
  mc('"Is there life on other planets?" Bu soru hangi konudadır?', ['popüler bilim / uzay', 'spor', 'yemek', 'moda'], 0, 'Uzay.'),
  mc('Venus is ___ planet in the solar system.', ['the hottest', 'hotter', 'hot', 'more hot'], 0, 'Superlative.'),
  dy('The Sun is a star.', True, 'Güneş bir yıldızdır.'),
  dy('"Surface" atmosfer demektir.', False, 'Yüzey.'),
  ka('"Astronot" İngilizcede nedir?', ['astronaut', 'an astronaut'], 'Astronaut.'),
  ka('"discover" fiilinin geçmiş hali nedir?', ['discovered'], 'Discovered.')])
