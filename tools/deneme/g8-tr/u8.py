# 8. sınıf Türkçe · 8. ünite: Sağlık ve Spor
# K1 Noktalama işaretleri · K2 Sözel mantık ve akıl yürütme
K = {}

# ---------------- K1 Noktalama ----------------
NK = {"Nokta (.)": ["Tamamlanmış cümlenin sonuna konur.", "Kısaltmaların sonuna konur (Dr., Prof.).", "Sıra bildiren sayılardan sonra konur (8. sınıf).", "Saat ve dakikayı ayırmak için kullanılır (15.30)."],
      "Virgül (,)": ["Eş görevli kelimeleri ayırır.", "Sıralı cümleleri ayırır.", "Hitap sözlerinden sonra konur.", "Ara sözleri ayırmak için kullanılır."],
      "Noktalı virgül (;)": ["Ögeleri virgülle ayrılmış sıralı cümleleri ayırır.", "Virgülle ayrılmış tür ya da takımları birbirinden ayırır."],
      "İki nokta (:)": ["Açıklama ve örnek verilecek cümleden sonra konur.", "Konuşma ya da alıntıdan önce konur."],
      "Üç nokta (…)": ["Tamamlanmamış cümlelerin sonuna konur.", "Sayılmaya devam edilebilecek örneklerden sonra konur.", "Söylenmek istenmeyen sözlerin yerine konur."],
      "Soru işareti (?)": ["Soru bildiren cümlenin sonuna konur.", "Bilinmeyen ya da kesin olmayan bilgiyi göstermek için ayraç içinde kullanılır."],
      "Ünlem işareti (!)": ["Sevinç, korku, şaşkınlık gibi duyguları anlatan cümlelerin sonuna konur.", "Seslenme ve uyarı sözlerinden sonra konur."]}
NB = [("Koşu, yüzme ve voleybol en sevdiğim sporlardır___", ".", ["?", ";", ":"], "Tamamlanmış cümlenin sonuna nokta konur."),
      ("Üç spor dalını çok seviyorum___ yüzme, koşu, voleybol.", ":", [";", ",", "?"], "Açıklama öncesi iki nokta konur."),
      ("Kızlar, koşuda___ erkekler, yüzmede yarıştı.", ";", [":", ".", "!"], "Ögeleri virgülle ayrılmış sıralı cümleler noktalı virgülle ayrılır."),
      ("Maç kaçta başlayacak___", "?", [".", "!", ";"], "Soru cümlesinin sonuna soru işareti konur."),
      ("Eyvah, top camı kırdı___", "!", ["?", ";", ":"], "Duygu bildiren cümle ünlemle biter."),
      ("Sevgili arkadaşlar___ yarın turnuvaya katılacağız.", ",", [";", ":", "."], "Hitaptan sonra virgül konur."),
      ("Ayakkabılarımı, formamı, suluğumu___ hepsini çantaya koydum.", ",", [";", "?", "!"], "Eş görevli sözcükler virgülle ayrılır."),
      ("Antrenman saat 17___30'da başlayacak.", ".", [":", ";", ","], "Saat ile dakika arasına nokta konur."),
      ("Sağlıklı yaşamak için sebze, meyve, tahıl___ tüketmeliyiz.", "…", ["?", ";", "!"], "Devam ettirilebilecek örneklerden sonra üç nokta konur."),
      ("Hakem son düdüğü çaldı___ oyuncular sevinçle sahaya koştu.", ",", [":", "?", "!"], "Sıralı cümleler virgülle ayrılır."),
      ("Antrenörümüz şöyle dedi___ “Pes etmek yok!”", ":", [";", "?", "…"], "Alıntıdan önce iki nokta konur."),
      ("Atatürk 1881 (___) yılında doğmuştur deniyor; gün kesin bilinmiyor.", "?", ["!", ";", ":"], "Kesin olmayan bilgi ayraç içinde soru işaretiyle gösterilir.")]
def nbf(i):
  st = ["Boş bırakılan yere hangi noktalama işareti gelmelidir?", "Boşluğa getirilmesi gereken işaret hangisidir?", "Cümlede boş bırakılan yere aşağıdaki işaretlerden hangisi konmalıdır?", "Boşluğu doğru biçimde tamamlayan noktalama işareti hangisidir?"][i]
  def nb_s(R):
    c = R.choice(_bos(NB, lambda x: ('nb', i, x[0]))); KUL.add(('nb', i, c[0]))
    return q(f"“{c[0]}”<br>{st}", c[1], c[2], c[3])
  return nb_s
S1 = [("Kısaltmalardan sonra nokta konur.", True, ""), ("Hitap sözlerinden sonra noktalı virgül konur.", False, "virgül konur"), ("Açıklama öncesinde iki nokta konur.", True, ""),
      ("Soru eki olan cümlenin sonuna soru işareti konur.", True, ""), ("Sıra sayılarından sonra virgül konur.", False, "nokta konur"), ("Tamamlanmamış cümlelerin sonuna üç nokta konur.", True, ""),
      ("Ögeleri virgülle ayrılmış sıralı cümleler noktalı virgülle ayrılır.", True, ""), ("Ünlem işareti yalnızca soru cümlelerinde kullanılır.", False, "duygu ve seslenme bildiren cümlelerde kullanılır"),
      ("Saat ile dakika arasına nokta konabilir.", True, ""), ("İki noktadan sonra yalnızca soru gelir.", False, "açıklama, örnek ya da alıntı gelir"), ("Eş görevli kelimeler virgülle ayrılır.", True, ""),
      ("İçinde “-mı” olmayan soru anlamlı cümleler soru işareti almaz.", False, "soru anlamı taşıyorsa soru işareti alır")]
K1_C = L([("“Spor yapmanın üç önemli faydası vardır___ kalbi güçlendirir___ stresi azaltır___ uykuyu düzenler___” cümlesinde boşluklara sırasıyla hangi işaretler gelmelidir?", "( : ) ( , ) ( , ) ( . )", ["( ; ) ( , ) ( , ) ( . )", "( : ) ( ; ) ( ; ) ( ! )", "( , ) ( , ) ( : ) ( . )"], "Açıklama öncesi iki nokta, sıralı ögeler virgül, sonda nokta."),
          ("Aşağıdaki cümlelerin hangisinde noktalama yanlışı yapılmıştır?", "Takımımız, maçı kazandı; ama kupayı alamadı mı.", ["Dr. Ayşe Hanım bugün okula geldi.", "Hey, topu bana at!", "Yarın maç var mı?"], "Soru eki “mı” varsa sonuna soru işareti konur; “ama”dan önce noktalı virgül de gereksizdir.")])
K[1] = {
 'kolay': uret([grup_s(NK, "“{x}” Bu açıklama hangi noktalama işaretine aittir?"), nbf(0), dogru_s(S1, DS("Noktalama işaretleri"))], 15, tavan=6),
 'zor': uret([nbf(1), grup_hangi_s(NK, "Aşağıdakilerden hangisi {g} işaretinin kullanım alanlarından biridir?"), dogru_s(S1, YS("Noktalama işaretleri"), yanlis=True), oncul_s(S1)], 15, tavan=4),
 'cokzor': uret(K1_C + [nbf(2), grup_hangi_s(NK, "Aşağıdakilerden hangisi {g} işaretinin kullanım alanlarından biri değildir?", degil=True), oncul_s(S1, 4), dogru_s(S1, YS("Noktalama"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 Sözel mantık ----------------
ADL = ["Ali", "Berk", "Cem", "Deniz", "Ece", "Fatma", "Gül", "Hakan", "İrem", "Kaan"]
SPR = ["futbol", "yüzme", "basketbol", "voleybol", "tenis", "satranç", "atletizm", "güreş"]
def abl(a):
    v = [c for c in a.lower() if c in "aeıioöuü"][-1]; e = "den" if v in "eiöü" else "dan"
    if a[-1].lower() in "fstkçşhp": e = "t" + e[1:]
    return f"{a}'{e}"
def _perm_ok(p, kos):
    return all(f(p) for f in kos)
from itertools import permutations
def sira_m(R):
    for _ in range(60):
        n = R.choice([4, 5]); k = R.sample(ADL, n); p = list(k); R.shuffle(p)  # gerçek sıralama
        pos = {x: i for i, x in enumerate(p)}
        aday = []
        for x in p:
            aday.append((f"{x} {pos[x] + 1}. sırada yarışı bitirmiştir.", lambda q_, x=x, i=pos[x]: q_.index(x) == i))
        for x in p:
            for y in p:
                if x != y and pos[x] + 1 == pos[y]: aday.append((f"{y}, {abl(x)} hemen sonra gelmiştir.", lambda q_, x=x, y=y: q_.index(x) + 1 == q_.index(y)))
                if x != y and pos[x] < pos[y] and pos[x] + 1 != pos[y]: aday.append((f"{x}, {abl(y)} önce gelmiştir.", lambda q_, x=x, y=y: q_.index(x) < q_.index(y)))
        for x in p:
            if pos[x] not in (0, n - 1): aday.append((f"{x} ne birinci ne de sonuncudur.", lambda q_, x=x: q_.index(x) not in (0, n - 1)))
        R.shuffle(aday); sec_k = []
        for t, f in aday:
            sec_k.append((t, f)); sols = [q_ for q_ in permutations(k) if _perm_ok(q_, [g for _, g in sec_k])]
            if len(sols) == 1: break
        if len(sols) != 1 or len(sec_k) > 5 or len(sec_k) < 2: continue
        acik = {pos[x] for x in p if any(t.startswith(f"{x} {pos[x] + 1}. sırada") for t, _ in sec_k)}
        kalan = [i for i in range(n) if i not in acik]
        if not kalan: continue
        hedef = R.choice(kalan); ans = p[hedef]; key = ('sm', tuple(p), hedef)
        if key in KUL: continue
        KUL.add(key)
        bil = "<br>".join("• " + t for t, _ in sec_k)
        return q(f"{', '.join(sorted(k))} adlı {n} öğrenci bir koşu yarışına katılmıştır. Yarışla ilgili bilinenler şunlardır:<br>{bil}<br>Buna göre {hedef + 1}. sırada kim gelmiştir?", ans, [x for x in p if x != ans][:3],
                 "Kesin bilgiler yerleştirilip koşullar denenince tek sıralama kalır: " + " – ".join(p) + ".")
    raise Atla
def esle_m(R):
    for _ in range(60):
        k = R.sample(ADL, 3); sp = R.sample(SPR, 3); es = dict(zip(k, sp))
        ip = []
        cand = []
        for x in k:
            for s_ in sp:
                if es[x] == s_: cand.append((f"{x} {s_} ile ilgilenir.", lambda m, x=x, s_=s_: m[x] == s_))
                else: cand.append((f"{x} {s_} ile ilgilenmez.", lambda m, x=x, s_=s_: m[x] != s_))
        R.shuffle(cand); sec_k = []
        for t, f in cand:
            if t.endswith("ilgilenir.") and len(sec_k) == 0 and R.random() < .7: continue
            sec_k.append((t, f)); sols = [dict(zip(k, pp)) for pp in permutations(sp) if all(g(dict(zip(k, pp))) for _, g in sec_k)]
            if len(sols) == 1: break
        if len(sols) != 1 or len(sec_k) > 4 or len(sec_k) < 2: continue
        kalan = [x for x in k if not any(t == f"{x} {es[x]} ile ilgilenir." for t, _ in sec_k)]
        if not kalan: continue
        hedef = R.choice(kalan); ans = es[hedef]; key = ('es', tuple(sorted(es.items())), hedef)
        if key in KUL: continue
        KUL.add(key)
        bil = "<br>".join("• " + t for t, _ in sec_k)
        diger = [s_ for s_ in SPR if s_ not in sp]
        return q(f"{', '.join(k)} her biri farklı bir spor dalıyla ({', '.join(sp)}) ilgilenmektedir.<br>{bil}<br>Buna göre {hedef} hangi sporla ilgilenmektedir?", ans, [s_ for s_ in sp if s_ != ans] + [R.choice(diger)],
                 "Eşleşmeler: " + ", ".join(f"{a} – {b}" for a, b in es.items()) + ".")
    raise Atla
S2 = [("Sözel mantık sorularında önce kesin bilgiler yerleştirilir.", True, ""), ("“Hemen sağında” ile “sağında bir yerde” aynı anlama gelir.", False, "hemen sağında bitişik demektir"), ("Çelişki çıkan olasılık elenir.", True, ""),
      ("“Kesinlikle” sorusu ile “olabilir” sorusu aynı şekilde çözülür.", False, "kesin sorularda tek olasılık, olabilir sorularında en az bir olasılık aranır"), ("Bilgiler tabloya aktarılarak düzenlenebilir.", True, ""), ("Koşullu bilgiler kesin bilgilerden önce yerleştirilir.", False, "önce kesin bilgiler yerleştirilir"),
      ("Kalan tek durum sorunun cevabıdır.", True, ""), ("Kısaltma kullanmak çözümü kolaylaştırır.", True, ""), ("Bir bilgi verilmediyse o durum kesinlikle doğrudur.", False, "verilmeyen bilgi kesin kabul edilemez"),
      ("Sözel mantık soruları akıl yürütme becerisini geliştirir.", True, ""), ("Eşleştirme sorularında “… değildir” bilgisi işe yaramaz.", False, "olasılıkları eler, çok işe yarar"), ("Sıralama sorularında “ondan önce” bilgisi bitişikliği gösterir.", False, "yalnızca önce olduğunu gösterir, bitişik olmayabilir")]
K2_K = L([("A, B, C üç arkadaş sırada beklemektedir. A en öndedir, C en sondadır. Buna göre ortada kim vardır?", "B", ["A", "C", "Belirlenemez"], "A ve C yerleşince B ortada kalır.")])
K2_C = L([("Beş öğrenci (K, L, M, N, P) bir sıra hâlinde dizilmiştir.<br>• K ile L yan yanadır.<br>• M en baştadır.<br>• P, N'den hemen sonradır.<br>• L de K de sonuncu değildir.<br>Buna göre hangisi kesinlikle doğrudur?", "P sonuncudur.", ["K ikincidir.", "N üçüncüdür.", "L dördüncüdür."], "M birinci; N-P ve K-L ikilileri bitişik. K ile L sonuncu olamayacağı için sona N-P ikilisi gelir: M K L N P ya da M L K N P. İki durumda da P sonuncudur."),
          ("Dört arkadaş (A, B, C, D) her biri farklı bir sporla (futbol, yüzme, tenis, satranç) ilgilenir.<br>• A bir takım sporu yapar.<br>• B'nin sporu suda yapılır.<br>• D masa başında oynanan bir sporla ilgilenir.<br>Buna göre C hangi sporla ilgilenir?", "tenis", ["futbol", "yüzme", "satranç"], "Takım sporu futbol (A), suda yapılan yüzme (B), masa başında satranç (D); C'ye tenis kalır.")])
K[2] = {
 'kolay': uret(K2_K + [esle_m, dogru_s(S2, DS("Sözel mantık"))], 15, tavan=8),
 'zor': uret([sira_m, esle_m, dogru_s(S2, YS("Sözel mantık"), yanlis=True), oncul_s(S2)], 15, tavan=5),
 'cokzor': uret(K2_C + [sira_m, oncul_s(S2, 4), dogru_s(S2, YS("Akıl yürütme"), yanlis=True)], 15, tavan=7),
}

SU = S1 + S2 + [("Seslenme sözlerinden sonra ünlem konabilir.", True, ""), ("Üç nokta, kesin olmayan bilgiyi göstermek için kullanılır.", False, "bunun için ayraç içinde soru işareti kullanılır"), ("Sıralama sorularında her bilgi tek tek denenir.", True, ""),
                ("Noktalı virgül, iki noktanın yerine kullanılabilir.", False, "görevleri farklıdır")]
U = {
 'kolay': uret([grup_s(NK, "Açıklama: “{x}”<br>Bu, hangi işaretin kullanımıdır?"), nbf(3), esle_m, dogru_s(SU, DS("Sağlık ve spor ünitesi"))], 20, tavan=6),
 'zor': uret([sira_m, esle_m, grup_hangi_s(NK, "Hangisi {g} işaretinin bir kullanımıdır?"), oncul_s(SU), dogru_s(SU, YS("Noktalama ve sözel mantık"), yanlis=True)], 20, tavan=5),
 'cokzor': uret(L([("“Doktor şunu önerdi___ her gün yürüyüş yap___ bol su iç___ şekerden uzak dur___” Boşluklara sırasıyla hangileri gelmelidir?", "( : ) ( , ) ( , ) ( . )", ["( ; ) ( , ) ( ; ) ( ! )", "( , ) ( : ) ( , ) ( . )", "( : ) ( ; ) ( ; ) ( ? )"], "Açıklama öncesi iki nokta; sıralı ögeler virgülle; sonda nokta.")])
                + [sira_m, grup_hangi_s(NK, "Hangisi {g} işaretinin kullanım alanlarından biri değildir?", degil=True), oncul_s(SU, 4), dogru_s(SU, YS("Ünite"), yanlis=True)], 20, tavan=7),
}
