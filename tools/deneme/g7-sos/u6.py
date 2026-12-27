# 7. sınıf Sosyal Bilgiler · 6. ünite: Teknoloji ve Sosyal Bilimler
# K1 Bilim, teknoloji ve gelecek · K2 Sosyal bilimler ve bilimsel sorgulama
K = {}

# ---------------- K1 Teknoloji ve gelecek ----------------
TK = [("Yapay zekâ", "Sağlıkta teşhis ve kişiye özel eğitim sağlayabilen; bazı meslekleri değiştirip etik sorunlar doğurabilen teknoloji"), ("Robotik ve otomasyon", "Fabrikalarda verimi artıran; insan gücüne ihtiyacı azaltan teknoloji"),
      ("Uzay teknolojileri", "Haberleşme, konum belirleme ve yeni gezegenleri keşfetme imkânı sunan teknoloji"), ("Biyoteknoloji", "Hastalıklara yeni tedaviler ve dayanıklı tarım ürünleri geliştirmeye yarayan teknoloji"),
      ("Nesnelerin interneti", "Ev ve şehirlerdeki cihazların internet üzerinden birbirine bağlanması"), ("Yenilenebilir enerji teknolojileri", "Güneş ve rüzgârdan temiz enerji üretilmesini sağlayan teknoloji"),
      ("Üç boyutlu yazıcı", "Dijital tasarımlardan katman katman somut nesneler üreten teknoloji"), ("Sanal gerçeklik", "Kullanıcıyı bilgisayarla oluşturulmuş bir ortamda bulunuyormuş gibi hissettiren teknoloji")]
EO = {"teknolojinin olumlu etkisi": ["Uzaktan eğitim imkânı", "Hastalıkların erken teşhisi", "Bilgiye hızlı erişim", "Afetlerde erken uyarı sistemleri", "Engelli bireylere yardımcı teknolojiler", "Tarımda verimin artması"],
      "teknolojinin olumsuz etkisi ya da riski": ["Kişisel verilerin ve mahremiyetin ihlali", "Ekran bağımlılığı", "Elektronik atıkların artması", "Bazı mesleklerin kaybolması", "Siber zorbalık", "Dezenformasyonun hızla yayılması"]}
OY = {"bilimsel öngörü için doğru yaklaşım": ["Güvenilir verilere dayanmak", "Uzman görüşlerine başvurmak", "Olumlu ve olumsuz senaryoları birlikte düşünmek", "Etik boyutları göz önünde bulundurmak", "Geçmişteki eğilimleri incelemek"],
      "öngörüde yanlış yaklaşım": ["Yalnızca kişisel tahminlere dayanmak", "Sadece olumlu sonuçları düşünmek", "Kaynağı belirsiz sosyal medya paylaşımlarına güvenmek", "Etik sorunları önemsiz saymak", "Tek bir örneğe bakarak genelleme yapmak"]}
S1 = [("Otomasyon bazı meslekleri değiştirir, yeni meslekler de ortaya çıkarır.", True, ""), ("Her teknolojik yenilik yalnızca olumlu sonuç doğurur.", False, "olumsuz yönleri de olabilir"),
      ("Öngörü mevcut verilere dayanarak geleceğe yönelik tahminde bulunmaktır.", True, ""), ("Yapay zekâ etik sorunlara yol açabilir.", True, ""), ("Teknolojiyi bilinçli kullanmak gerekir.", True, ""),
      ("Kişisel verilerin korunması teknolojiyle ilgili bir sorun değildir.", False, "önemli bir sorundur"), ("Elektronik atıklar çevre sorunu oluşturabilir.", True, ""), ("Öngörüde etik boyutlar göz ardı edilmelidir.", False, "dikkate alınmalıdır"),
      ("Uzay teknolojileri haberleşme ve konum belirlemede kullanılır.", True, ""), ("Ekran bağımlılığı sağlık sorunlarına yol açabilir.", True, "")]
K1_K = L([("Mevcut verilere ve eğilimlere dayanarak geleceğe yönelik tahminde bulunmaya ne ad verilir?", "Öngörü", ["Hipotez", "Gözlem", "Dezenformasyon"], "Öngörü güvenilir verilere dayanmalıdır.")])
K1_C = L([("Bir şehirde trafik kazalarını azaltmak için yapay zekâlı kameraların kullanılması önerilmektedir. Bu öneri değerlendirilirken hangisi mutlaka göz önünde bulundurulmalıdır?", "Kazalara etkisi ile birlikte kişisel verilerin ve mahremiyetin korunması", ["Yalnızca kameraların rengi", "Sadece maliyetin düşük olması", "Hiçbir etik sorun olmadığı"], "Teknolojik çözümler fayda ve risk birlikte düşünülerek değerlendirilir."),
          ("Bir fabrikada robotların kullanılmaya başlanmasıyla bazı işçilerin işi değişmiş, robot bakım teknisyeni gibi yeni meslekler ortaya çıkmıştır. Bu durum neyi gösterir?", "Teknolojinin meslekleri dönüştürdüğünü ve yeni beceriler gerektirdiğini", ["Teknolojinin iş imkânını tamamen yok ettiğini", "Robotların bakım gerektirmediğini", "Mesleklerin hiç değişmediğini"], "Değişime uyum için yaşam boyu öğrenme önemlidir.")])
K[1] = {
 'kolay': uret(K1_K + [tn(TK, "“{t}” hangi teknolojidir?", 'tk', bol=(0, 5)), gs(EO, "“{x}” hangisine örnektir?", ekstra=["tarihî bir olay", "ekonomik döngü aşaması"]), dogru_s(S1, DS("Teknoloji ve gelecek"))], 15, tavan=5),
 'zor': uret([kv(TK, "“{k}” için doğru açıklama hangisidir?", 'tkk'), gh(EO, "Aşağıdakilerden hangisi “{g}” örneğidir?"), gs(OY, "“{x}” hangisine örnektir?", 'oy', ekstra=["tarihî kaynak türü", "ekonomik kavram"]), dogru_s(S1, YS("Teknoloji ve gelecek"), yanlis=True), oncul_s(S1, 3)], 15, tavan=3),
 'cokzor': uret(K1_C + [oncul_s(S1, 4), gh(EO, "Aşağıdakilerden hangisi “{g}” sayılmaz?", degil=True, ad='eod'), gh(OY, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='oyd'), tn(TK, "“{t}” Bu açıklama hangi teknolojiye aittir?", 'tkc', bol=(5, None)), dogru_s(S1, YS("Bilim ve teknoloji"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 Sosyal bilimler ----------------
SB = [("Tarih", "Geçmişteki olayları yer ve zaman göstererek, belgelere dayanarak inceleyen bilim"), ("Coğrafya", "İnsan ile doğal çevre arasındaki etkileşimi inceleyen bilim"), ("Sosyoloji", "Toplumu, toplumsal ilişkileri ve kurumları inceleyen bilim"),
      ("Psikoloji", "İnsan davranışlarını ve zihinsel süreçleri inceleyen bilim"), ("Ekonomi", "Kaynakların üretimi, dağıtımı ve tüketimini inceleyen bilim"), ("Antropoloji", "İnsanı ve kültürlerini köken ve gelişim yönünden inceleyen bilim"),
      ("Arkeoloji", "Geçmiş toplumları kazılarla ortaya çıkan kalıntılar üzerinden inceleyen bilim"), ("Siyaset bilimi", "Devlet, yönetim ve güç ilişkilerini inceleyen bilim")]
AD = [("Problemi belirleme", 1), ("Konuyla ilgili kaynak taraması", 2), ("Hipotez kurma", 3), ("Veri toplama", 4), ("Verileri analiz etme", 5), ("Sonuca ulaşma ve paylaşma", 6)]
def adim_s(R):
    xs = R.sample(AD, 4); tip = R.choice(['ilk', 'son', 'sira']); anah = ('ad', tip, tuple(x for x, _ in xs))
    if anah in KUL: raise Atla
    KUL.add(anah); s_ = sorted(xs, key=lambda x: x[1]); r = ['I', 'II', 'III', 'IV']; et = {x: r[i] for i, (x, _) in enumerate(xs)}
    govde = "<br>".join(f"{et[x]}. {x}" for x, _ in xs)
    ac = "Sıra: problemi belirleme → kaynak taraması → hipotez kurma → veri toplama → analiz → sonuç ve paylaşım."
    if tip == 'sira':
        d = " – ".join(et[x] for x, _ in s_)
        from itertools import permutations
        yan = [" – ".join(p) for p in permutations(r) if " – ".join(p) != d]
        return q(f"{govde}<br>Bilimsel araştırmanın bu adımları hangi sırayla yapılır?", d, R.sample(yan, 3), ac)
    d = et[s_[0][0]] if tip == 'ilk' else et[s_[-1][0]]
    return q(f"{govde}<br>Bu adımlardan hangisi {'ilk' if tip == 'ilk' else 'en son'} yapılır?", d, [x for x in r if x != d], ac)
VT = {"veri toplama yöntemi": ["Anket", "Görüşme (mülakat)", "Gözlem", "Belge inceleme", "Deney"], "araştırmanın diğer bir aşaması": ["Hipotez kurma", "Problemi belirleme", "Sonuçları raporlama", "Verileri grafikle yorumlama"]}
KY = {"birincil kaynak": ["Bir savaşa katılan askerin günlüğü", "Dönemin resmî belgesi (ferman)", "Olay yerinde çekilmiş fotoğraf", "Arkeolojik kazıda bulunan sikke", "Görgü tanığıyla yapılan röportaj"],
      "ikincil kaynak": ["Bir tarihçinin olayı anlatan kitabı", "Ders kitabındaki bilgi", "Ansiklopedi maddesi", "Olay hakkında sonradan çekilmiş belgesel", "Bir araştırmacının makalesi"]}
S2 = [("Hipotez test edilmek üzere ileri sürülen geçici çözüm önerisidir.", True, ""), ("Sosyoloji doğal olayları inceler.", False, "toplumu inceler"), ("Anket bir veri toplama yöntemidir.", True, ""),
      ("Tarih belgelere dayanarak geçmişi inceler.", True, ""), ("Bilimsel araştırmada önce sonuç yazılır, sonra veri toplanır.", False, "önce veri toplanır ve analiz edilir"), ("Coğrafya insan ile doğal çevre etkileşimini inceler.", True, ""),
      ("Birincil kaynaklar olayın yaşandığı döneme aittir.", True, ""), ("Sosyal bilimler birbirinden tamamen bağımsızdır.", False, "birbirleriyle iş birliği içindedir"), ("Bilimsel sonuçlar paylaşılarak tartışmaya açılır.", True, ""),
      ("Hipotez her zaman doğrulanır.", False, "doğrulanabilir ya da yanlışlanabilir")]
K2_K = L([("Toplumu, toplumsal ilişkileri ve kurumları inceleyen sosyal bilim hangisidir?", "Sosyoloji", ["Coğrafya", "Arkeoloji", "Psikoloji"], "Sosyoloji toplum bilimidir.")])
K2_C = L([("“Okulumuzda öğrenciler neden kitap okumuyor?” sorusunu araştıran bir öğrenci “Ekran süresi arttıkça okuma süresi azalıyor.” diyor. Bu ifade araştırmanın hangi aşamasıdır ve sonraki adım nedir?", "Hipotez kurmadır; sonraki adım veri toplamaktır.", ["Problemdir; sonraki adım sonuç yazmaktır.", "Sonuçtur; araştırma bitmiştir.", "Veri analizidir; sonraki adım hipotez kurmaktır."], "Hipotez anket ya da gözlemle toplanan verilerle test edilir."),
          ("Bir göç olayını inceleyen araştırmada coğrafyacı, sosyolog ve ekonomistin birlikte çalışması neyi gösterir?", "Sosyal bilimlerin bir olayı farklı açılardan birlikte incelediğini", ["Sosyal bilimlerin birbirine rakip olduğunu", "Göçün yalnızca coğrafyayı ilgilendirdiğini", "Ekonominin sosyal bilim olmadığını"], "Disiplinler arası çalışma olayların daha iyi anlaşılmasını sağlar.")])
K[2] = {
 'kolay': uret(K2_K + [tn(SB, "“{t}” hangi sosyal bilimdir?", 'sb', bol=(0, 5)), gs(VT, "“{x}” hangisidir?", ekstra=["ekonomik kavram", "coğrafi bölge"]), dogru_s(S2, DS("Sosyal bilimler"))], 15, tavan=5),
 'zor': uret([kv(SB, "“{k}” bilimi neyi inceler?", 'sbk'), adim_s, gs(KY, "“{x}” hangi tür kaynaktır?", 'ky', ekstra=["kurmaca eser", "üçüncül tahmin"]), dogru_s(S2, YS("Sosyal bilimler"), yanlis=True), oncul_s(S2, 3)], 15, tavan=3),
 'cokzor': uret(K2_C + [adim_s, oncul_s(S2, 4), gh(KY, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='kyd'), tn(SB, "“{t}” Bu tanım hangi bilime aittir?", 'sbc', bol=(5, None)), gh(VT, "Aşağıdakilerden hangisi bir “{g}” değildir?", degil=True, ad='vtd')], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret([tn(TK, "Açıklama: “{t}”<br>Bu hangi teknolojidir?", 'tkU'), tn(SB, "Tanım: “{t}”<br>Bu hangi bilimdir?", 'sbU'), gs(EO, "“{x}” hangisidir?", 'eoU', ekstra=["tarihî bir olay", "ekonomik döngü aşaması"]), gs(VT, "“{x}” hangisidir?", 'vtU', ekstra=["ekonomik kavram", "coğrafi bölge"]), dogru_s(SU, DS("Teknoloji ve sosyal bilimler")), gs(OY, "“{x}” hangisine örnektir?", 'oyU', ekstra=["tarihî kaynak türü", "ekonomik kavram"])], 20, tavan=4),
 'zor': uret([adim_s, kv(TK, "“{k}” nedir?", 'tkkU'), kv(SB, "“{k}” neyi inceler?", 'sbkU'), gs(KY, "“{x}” hangi tür kaynaktır?", 'kyU', ekstra=["kurmaca eser", "üçüncül tahmin"]), gh(EO, "Hangisi “{g}” örneğidir?", ad='eoU2'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([adim_s, oncul_s(SU, 4, "Teknoloji ve sosyal bilimlerle ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Teknoloji ve sosyal bilimler"), yanlis=True), gh(KY, "Hangisi “{g}” değildir?", degil=True, ad='kyUd'), gh(OY, "Hangisi “{g}” değildir?", degil=True, ad='oyUd'), gh(EO, "Hangisi “{g}” sayılmaz?", degil=True, ad='eoUd')], 20, tavan=4),
}
