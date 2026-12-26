# 6. sınıf Fen Bilimleri · 6. ünite: Elektriğin İletimi ve Direnç
K = {}

# ---------------- K1 İletken ve yalıtkan ----------------
IY = {"iletken": ["bakır tel", "alüminyum folyo", "demir çivi", "gümüş kaşık", "grafit (kurşun kalem ucu)", "musluk suyu", "tuzlu su", "altın yüzük"],
      "yalıtkan": ["plastik cetvel", "tahta kaşık", "cam bardak", "lastik silgi", "kâğıt", "porselen tabak", "kuru kumaş", "saf su"]}
KUL_ = {"iletken madde kullanılan yer": ["Elektrik kablolarının iç kısmı", "Prizlerin içindeki metal parçalar", "Paratonerlerin metal çubuğu", "Pil kutuplarının metal uçları"],
        "yalıtkan madde kullanılan yer": ["Elektrik kablolarının dış kılıfı", "Pense ve tornavida sapları", "Prizlerin dış kapağı", "Elektrik direklerindeki porselen tutucular"]}
F1 = [("İletken", "Elektrik akımını iyi ileten madde"), ("Yalıtkan", "Elektrik akımını iletmeyen ya da çok az ileten madde"), ("Elektrik devresi", "Elektrik akımının dolaştığı kapalı yol"),
      ("Anahtar", "Devreyi açıp kapamaya yarayan devre elemanı"), ("Pil", "Devreye elektrik enerjisi sağlayan devre elemanı"), ("Paratoner", "Yıldırımın zarar vermeden toprağa iletilmesini sağlayan düzenek"),
      ("Topraklama", "Elektrikli araçlarda kaçak akımın toprağa iletilmesi")]
def k1_devre(R):
    m = R.choice([x for g in IY for x in IY[g]]); g = [h for h in IY if m in IY[h]][0]
    if ('dv', m) in KUL: raise Atla
    KUL.add(('dv', m)); d = "Ampul yanar." if g == "iletken" else "Ampul yanmaz."
    return q(f"Basit bir elektrik devresinde iki kablonun uçları arasına {m} yerleştiriliyor. Ne gözlenir?", d, ["Ampul yanmaz." if d == "Ampul yanar." else "Ampul yanar.", "Pil hemen patlar.", "Ampul önce yanar sonra kırılır."], f"{m.capitalize()} bir {g}dir; {'akımı iletir' if g == 'iletken' else 'akımı iletmez'}.".replace("iletkendir", "iletkendir").replace("yalıtkandir", "yalıtkandır"))
S1 = [("Metaller genellikle iyi iletkendir.", True, ""), ("Plastikler elektriği iyi iletir.", False, "yalıtkandır"), ("Musluk suyu elektriği iletir.", True, ""),
      ("Saf su elektriği çok az iletir.", True, ""), ("Elektrik kablolarının dış kılıfı iletken maddeden yapılır.", False, "yalıtkandır"), ("İnsan vücudu elektriği iletir.", True, ""),
      ("Islak elle prize dokunmak tehlikelidir.", True, ""), ("Tahta iyi bir iletkendir.", False, "yalıtkandır"), ("Grafit metal olmadığı hâlde elektriği iletir.", True, ""),
      ("Elektrik çarpmasına uğrayan birine çıplak elle dokunulmalıdır.", False, "önce elektrik kesilmeli ya da yalıtkan bir cisimle uzaklaştırılmalıdır"), ("Paratonerler yıldırımı toprağa iletir.", True, "")]
K1_K = L([("Elektrik akımını iyi ileten maddelere ne ad verilir?", "İletken", ["Yalıtkan", "Mıknatıs", "Yarı saydam"], "Metaller iyi iletkendir."),
          ("Elektrik kablolarının dış kısmı neden plastikle kaplanır?", "Plastik yalıtkan olduğu için elektrik çarpmasını önler.", ["Plastik iletken olduğu için", "Kablo daha hızlı ısınsın diye", "Elektrik daha hızlı aksın diye"], "Yalıtkan kılıf güvenlik sağlar.")])
K1_Z = L([("Elektrik tamircilerinin kullandığı pense ve tornavidaların sapları neden plastik ya da lastikle kaplanır?", "Yalıtkan olan sap elektrik çarpmasını önler.", ["Daha hafif olsun diye", "Akımı artırmak için", "Paslanmasın diye"], "Yalıtkan sap akımın vücuda geçmesini engeller."),
          ("Yüksek binaların tepesine paratoner takılmasının amacı nedir?", "Yıldırımı zarar vermeden toprağa iletmek", ["Binayı aydınlatmak", "Elektrik üretmek", "Rüzgârı ölçmek"], "Paratoner iletken bir çubuk ve kablo ile toprağa bağlıdır.")])
K1_C = L([("Bir öğrenci basit devrede kablolar arasına sırasıyla tuzlu su, şekerli su ve saf su koyuyor. Hangi durumda ampulün yanması beklenir?", "Yalnızca tuzlu suda", ["Yalnızca saf suda", "Yalnızca şekerli suda", "Üçünde de"], "Tuz suda iyonlara ayrılarak iletkenlik sağlar; şeker ve saf su iletmez."),
          ("Elektrik çarpmasına uğrayan bir kişiyi kurtarmak için ilk yapılması gereken nedir?", "Sigortayı kapatıp elektriği kesmek", ["Kişiyi elinden tutup çekmek", "Üzerine su dökmek", "Metal bir çubukla kişiyi itmek"], "Önce akım kesilmelidir; aksi hâlde kurtaran kişi de çarpılır.")])
K[1] = {
 'kolay': uret(K1_K + [gs(IY, "“{x}” elektrik akımına göre nasıl bir maddedir?", ekstra=["mıknatıs", "ışık kaynağı"]), tanim_s(F1, bol=(0, 5)), k1_devre, dogru_s(S1, DS("İletken ve yalıtkan maddeler"))], 15, tavan=4),
 'zor': uret(K1_Z + [gh(IY, "Aşağıdakilerden hangisi {g} bir maddedir?"), gs(KUL_, "“{x}” için hangisi doğrudur?", 'kul', ekstra=["mıknatıs kullanılan yer", "ışık kaynağı kullanılan yer"]), k1_devre, kavram_s(F1)], 15, tavan=3),
 'cokzor': uret(K1_C + [gh(IY, "Aşağıdakilerden hangisi {g} değildir?", degil=True), oncul_s(S1), dogru_s(S1, YS("Elektriğin iletimi"), yanlis=True), tanim_s(F1, "“{t}” Bu açıklama hangi kavrama aittir?", bol=(5, None))], 15, tavan=4),
}

# ---------------- K2 Ampul parlaklığı ve direnç ----------------
def k2_tel(R):
    a = R.choice([("uzun", "kısa", "uzunluğu"), ("ince", "kalın", "kesit alanı (kalınlığı)")]); u = R.choice(["daha az", "daha çok"])
    x = a[0] if R.random() < 0.5 else a[1]
    if ('tel', x) in KUL: raise Atla
    KUL.add(('tel', x))
    p = "azalır" if x in ("uzun", "ince") else "artar"
    return q(f"Bir devrede kullanılan aynı maddeden yapılmış telin yerine daha {x} bir tel takılırsa ampulün parlaklığı nasıl değişir?", p, ["artar" if p == "azalır" else "azalır", "değişmez", "ampul hiç yanmaz"],
             f"Tel {x}laştıkça direnç {'artar' if p == 'azalır' else 'azalır'}, akım {'azalır' if p == 'azalır' else 'artar'}; parlaklık {p}.".replace("uzunlaştıkça", "uzadıkça").replace("kısalaştıkça", "kısaldıkça").replace("incelaştıkça", "inceldikçe").replace("kalınlaştıkça", "kalınlaştıkça"))
TEL = [("A", 10, 1), ("B", 20, 1), ("C", 10, 2), ("D", 20, 2), ("E", 30, 1), ("F", 30, 3), ("G", 5, 1)]
def k2_kiyas(R):
    xs = R.sample(TEL, 3)
    if len({u / k for _, u, k in xs}) < 3: raise Atla
    t = R.choice(["en çok", "en az"]); r = [u / k for _, u, k in xs]; j = r.index(min(r) if t == "en çok" else max(r))
    tab = "<br>".join(f"{a} teli: uzunluk {u} cm, kesit alanı {k} birim" for a, u, k in xs)
    return q(f"Aynı maddeden yapılmış teller:<br>{tab}<br>Bu teller aynı devreye ayrı ayrı bağlandığında ampul hangisiyle {t} parlak yanar?", f"{xs[j][0]} teli", [f"{a} teli" for k, (a, _, _) in enumerate(xs) if k != j] + ["Hepsinde aynı parlaklıkta"],
             f"Direnç uzunlukla artar, kesit alanıyla azalır. Uzunluk/kesit oranı {'en küçük' if t == 'en çok' else 'en büyük'} olan {xs[j][0]} telinde ampul {t} parlaktır.")
def k2_pil(R):
    n1, n2 = R.sample([1, 2, 3, 4], 2); a1, a2 = R.sample([1, 2, 3], 2)
    p1, p2 = n1 / a1, n2 / a2
    if p1 == p2: raise Atla
    d = "I. devredeki ampul" if p1 > p2 else "II. devredeki ampul"
    return q(f"I. devrede {n1} pil ve seri bağlı {a1} ampul, II. devrede {n2} pil ve seri bağlı {a2} ampul vardır (bütün pil ve ampuller özdeştir). Hangi devredeki bir ampul daha parlak yanar?", d,
             ["II. devredeki ampul" if d.startswith("I.") else "I. devredeki ampul", "İkisi aynı parlaklıktadır.", "Hiçbiri yanmaz."], f"Pil sayısı arttıkça parlaklık artar, seri ampul sayısı arttıkça azalır. Pil/ampul oranı: I → {ond(p1, 2)}, II → {ond(p2, 2)}.")
F2 = [("Direnç", "Bir maddenin elektrik akımına karşı gösterdiği zorluk"), ("Reosta (ayarlanabilir direnç)", "Devredeki direnci ve akımı istenildiği gibi değiştirmeye yarayan devre elemanı"),
      ("Ampul", "Elektrik enerjisini ışık enerjisine dönüştüren devre elemanı"), ("Ohm", "Direncin birimi"), ("Akım", "Devrede birim zamanda geçen elektrik yükü miktarı")]
RS = {"Direnç değiştirilerek ayar yapılır": ["Lambanın ışığını kısıp açan düğme", "Radyonun ses düğmesi", "Elektrikli ocağın ısı ayar düğmesi", "Oyuncak arabanın hız ayarı"],
      "Direnç ayarı kullanılmaz": ["Kapı zilinin düğmesi", "Paratoner", "Kablonun plastik kılıfı", "Pil kutusunun kapağı"]}
S2 = [("Telin uzunluğu arttıkça direnci artar.", True, ""), ("Telin kesit alanı arttıkça direnci artar.", False, "azalır"), ("Direnç arttıkça ampulün parlaklığı azalır.", True, ""),
      ("Reosta devredeki direnci değiştirmeye yarar.", True, ""), ("Direnç telin yapıldığı maddeye bağlıdır.", True, ""), ("Devreye seri ampul eklendikçe ampullerin parlaklığı artar.", False, "azalır"),
      ("Pil sayısı artırıldığında ampul daha parlak yanar.", True, ""), ("Bütün maddelerin direnci aynıdır.", False, "maddeye göre değişir"), ("Direncin birimi ohmdur.", True, ""),
      ("Kısa ve kalın telin direnci uzun ve ince telden küçüktür.", True, "")]
K2_K = L([("Bir maddenin elektrik akımına karşı gösterdiği zorluğa ne denir?", "Direnç", ["İletkenlik", "Kuvvet", "Sürat"], "Direnç arttıkça akım azalır."),
          ("Devredeki direnç arttıkça ampulün parlaklığı nasıl değişir?", "Azalır.", ["Artar.", "Değişmez.", "Önce artar sonra azalır."], "Direnç akımı azaltır.")])
K2_Z = L([("Evlerdeki ışık ayar düğmeleri (dimmer) hangi devre elemanının görevini yapar?", "Reosta", ["Pil", "Sigorta", "Anahtar"], "Direnci değiştirerek ışığın şiddetini ayarlar."),
          ("Direnç hangisine bağlı değildir?", "Telin rengine", ["Telin uzunluğuna", "Telin kalınlığına", "Telin yapıldığı maddeye"], "Renk direnci etkilemez.")])
K2_C = L([("Bir öğrenci aynı maddeden yapılmış, uzunluğu iki katı ve kalınlığı iki katı olan bir tel kullanıyor. İlk tele göre direnç için ne söylenebilir?", "Yaklaşık aynı kalır.", ["İki katına çıkar.", "Yarıya iner.", "Dört katına çıkar."], "Uzunluğun artması direnci artırır, kalınlığın artması azaltır; etkiler birbirini dengeler."),
          ("Bir devreye reosta bağlanmış ve sürgü kaydırılarak devredeki tel boyu uzatılmıştır. Ampulün parlaklığı ve devredeki direnç nasıl değişir?", "Direnç artar, parlaklık azalır.", ["Direnç azalır, parlaklık artar.", "İkisi de artar.", "İkisi de değişmez."], "Akımın geçtiği tel uzadıkça direnç artar.")])
K[2] = {
 'kolay': uret(K2_K + [k2_tel, tanim_s(F2, bol=(0, 3)), dogru_s(S2, DS("Direnç")), gs(RS, "“{x}” için hangisi doğrudur?", ekstra=["Elektrik üretir", "Mıknatıs kullanılır"])], 15, tavan=4),
 'zor': uret(K2_Z + [k2_kiyas, k2_pil, k2_tel, kavram_s(F2), gh(RS, "“{g}” ifadesi aşağıdakilerden hangisi için doğrudur?"), dogru_s(S2, YS("Direnç ve parlaklık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_kiyas, k2_pil, oncul_s(S2), oncul_s(S2, 4)], 15, tavan=4),
}

SU = S1 + S2
U = {
 'kolay': uret(L([("Hangisi iyi bir iletkendir?", "Bakır", ["Cam", "Tahta", "Plastik"], "Metaller iyi iletkendir."),
                  ("Direncin birimi nedir?", "Ohm", ["Newton", "Metre", "Gram"], "Direnç ohm ile ölçülür."),
                  ("Basit bir elektrik devresinde ampulün yanması için devrenin nasıl olması gerekir?", "Kapalı (tamamlanmış) olmalıdır.", ["Açık olmalıdır.", "Pilsiz olmalıdır.", "Kablolar yalıtkan olmalıdır."], "Akım yalnızca kapalı devrede dolaşır.")]) +
               [gs(IY, "“{x}” hangi gruba girer?", 'iyU', ekstra=["mıknatıs", "ışık kaynağı"]), k1_devre, k2_tel, tn(F1 + F2, "“{t}” hangi kavramın açıklamasıdır?", 'tnU'), gs(KUL_, "“{x}” nasıl bir yerdir?", 'kulU', ekstra=["mıknatıs kullanılan yer", "ışık kaynağı kullanılan yer"])], 20, tavan=4),
 'zor': uret([k2_kiyas, k2_pil, gh(IY, "Hangisi {g} bir maddedir?", ad='ghU'), gh(KUL_, "Hangisi {g} örneğidir?", ad='kulU2'), oncul_s(SU, 3, "Elektrikle ilgili verilenlerden hangileri doğrudur?"), gh(RS, "Hangisi için “{g}” denebilir?", ad='rsU')], 20, tavan=4),
 'cokzor': uret(L([("Uzun ve ince bir bakır tel ile kısa ve kalın bir bakır tel aynı devreye ayrı ayrı bağlanıyor. Hangi durumda ampul daha parlak yanar ve neden?", "Kısa ve kalın telde; direnci daha küçüktür.", ["Uzun ve ince telde; direnci daha küçüktür.", "İkisinde de aynı; ikisi de bakırdır.", "Uzun ve ince telde; daha çok elektrik taşır."], "Kısa ve kalın telin direnci küçüktür, akım büyük olur.")]) +
                [k2_kiyas, k2_pil, oncul_s(SU, 4), oncul_s(SU, 3, "Aşağıdaki bilgilerden hangileri doğrudur?"), gh(IY, "Hangisi {g} değildir?", degil=True, ad='iyUd'), dogru_s(SU, YS("Elektrik"), yanlis=True)], 20, tavan=4),
}
