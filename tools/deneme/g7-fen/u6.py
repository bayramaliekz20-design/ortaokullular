# 7. sınıf Fen Bilimleri · 6. ünite: Elektriklenme
# K1 Elektriklenme ve elektrik yükleri
K = {}
YK = [("pozitif", "pozitif", "birbirini iter"), ("negatif", "negatif", "birbirini iter"), ("pozitif", "negatif", "birbirini çeker"), ("pozitif", "nötr", "birbirini çeker"), ("negatif", "nötr", "birbirini çeker")]
def etk_s(R):
    a, b, d = R.choice(YK)
    if R.random() < .5: a, b = b, a
    if ('etk', a, b) in KUL: raise Atla
    KUL.add(('etk', a, b))
    dd = d.capitalize() + "."
    return q(f"{a.capitalize()} yüklü bir cisim ile {b} {'yüklü ' if b != 'nötr' else ''}bir cisim birbirine yaklaştırılırsa ne olur?", dd, sec(R, dd, ["Birbirini iter.", "Birbirini çeker.", "Hiçbir etki olmaz.", "İkisi de nötr olur."]),
             "Aynı cins yükler iter, zıt cins yükler çeker; yüklü cisim nötr cismi de çeker (nötr cisimdeki yükler kutuplanır).")
SUR = [("cam çubuk", "ipek kumaş", "pozitif", "negatif"), ("ebonit (plastik) çubuk", "yün kumaş", "negatif", "pozitif"), ("balon", "saç", "negatif", "pozitif"), ("plastik tarak", "kuru saç", "negatif", "pozitif")]
def sur_s(R):
    a, b, ya, yb = R.choice(SUR); tip = R.choice([0, 1])
    if ('sur', a, tip) in KUL: raise Atla
    KUL.add(('sur', a, tip)); x, y = (a, ya) if tip == 0 else (b, yb)
    d = f"{y.capitalize()} yükle yüklenir."
    return q(f"{a.capitalize()} {b} ile sürtülüyor. {x.capitalize()} hangi yükle yüklenir? ({a.capitalize()} {'elektron kaybeder' if ya == 'pozitif' else 'elektron kazanır'}.)", d, sec(R, d, ["Pozitif yükle yüklenir.", "Negatif yükle yüklenir.", "Nötr kalır.", "Hem pozitif hem negatif olur."]),
             f"Sürtünmede elektron alışverişi olur; {a} {ya}, {b} {yb} yükle yüklenir. İki cisim zıt yükle yüklenir.")
def say_s(R):
    p = R.randint(5, 30); e = p + R.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    if ('sy', p, e) in KUL: raise Atla
    KUL.add(('sy', p, e)); d = "Pozitif yüklüdür." if p > e else "Negatif yüklüdür."
    return q(f"Bir cisimde {p} birim pozitif (proton) ve {e} birim negatif (elektron) yük bulunuyor. Cisim için hangisi doğrudur?", d, sec(R, d, ["Pozitif yüklüdür.", "Negatif yüklüdür.", "Nötrdür.", "Yüksüz ve iletkendir."]), f"{'Proton fazlası' if p > e else 'Elektron fazlası'} olduğu için {d.lower()}")
YT = {"sürtünme ile elektriklenme": ["Saçı taradıktan sonra tarağın kâğıt parçalarını çekmesi", "Yün kazağı çıkarırken çıtırtı duyulması", "Balonu saça sürtüp duvara yapıştırmak", "Halıda yürüdükten sonra kapı koluna dokununca çarpılmak"],
      "dokunma ile elektriklenme": ["Yüklü bir çubuğun elektroskopun topuzuna değdirilmesi", "Yüklü küreye nötr kürenin değdirilmesi", "Yüklü cismin nötr iletken cisme temas ettirilmesi"],
      "etki ile elektriklenme": ["Yüklü çubuğun elektroskopa dokundurmadan yaklaştırılması", "Yüklü balonun dokunmadan su akışını büküp çekmesi", "Yüklü cismin yaklaştırıldığı nötr iletkende yüklerin kutuplanması"]}
F1 = [("Elektroskop", "Bir cismin yüklü olup olmadığını ve yükünün cinsini anlamaya yarayan araç"), ("Topraklama", "Yüklü bir cismin fazla yükünün toprağa aktarılarak nötr hâle getirilmesi"),
      ("Paratoner (yıldırımsavar)", "Binaları yıldırımın zararından koruyan, yükleri toprağa ileten metal çubuk"), ("Yıldırım", "Bulut ile yer arasında gerçekleşen büyük elektrik boşalması"),
      ("Şimşek", "Bulutlar arasında ya da bulut içinde gerçekleşen elektrik boşalması"), ("Nötr cisim", "Pozitif ve negatif yük sayıları eşit olan cisim"),
      ("Elektriksel boşalma", "Yüklü cisimler arasında yüklerin ani geçişi (kıvılcım)"), ("İletken", "Elektrik yüklerini kolayca ileten madde (metaller gibi)"), ("Yalıtkan", "Elektrik yüklerini iletmeyen madde (plastik, cam gibi)")]
IY = {"iletken": ["Bakır", "Demir", "Alüminyum", "Altın", "Grafit", "Tuzlu su", "İnsan vücudu"], "yalıtkan": ["Plastik", "Cam", "Tahta (kuru)", "Lastik", "Porselen", "Kâğıt", "Saf su"]}
S1 = [("Elektriklenmede yer değiştiren tanecik elektrondur.", True, ""), ("Elektron kaybeden cisim pozitif yüklenir.", True, ""), ("Aynı cins yükler birbirini çeker.", False, "birbirini iter"),
      ("Sürtünen iki cisim zıt yüklerle yüklenir.", True, ""), ("Protonlar sürtünme ile bir cisimden diğerine geçer.", False, "protonlar yer değiştirmez, elektronlar geçer"),
      ("Paratoner binaları yıldırımdan korur.", True, ""), ("Yüklü cisim nötr cismi çekebilir.", True, ""), ("Dokunma ile elektriklenmede cisimler zıt yükle yüklenir.", False, "aynı cins yükle yüklenir"),
      ("Yıldırım sırasında açık alanda en yüksek ağacın altına sığınmak güvenlidir.", False, "tehlikelidir"), ("Topraklama, yüklü cismi nötr hâle getirir.", True, ""),
      ("Nötr bir cisimde hiç yük yoktur.", False, "eşit sayıda pozitif ve negatif yük vardır"), ("Elektroskopun yaprakları aynı cins yükle yüklenince açılır.", True, "")]
KK = L([("Bir cismin yüklü olup olmadığını anlamak için hangi araç kullanılır?", "Elektroskop", ["Dinamometre", "Termometre", "Barometre"], "Yüklü cisim yaklaştırılınca yapraklar açılır."),
        ("Elektriklenme sırasında cisimler arasında hangi tanecik yer değiştirir?", "Elektron", ["Proton", "Nötron", "Çekirdek"], "Yalnızca elektronlar hareket eder.")])
KZ = L([("Nötr bir elektroskopa negatif yüklü bir çubuk dokundurulup çekiliyor. Elektroskop için hangisi doğrudur?", "Negatif yükle yüklenir ve yaprakları açık kalır.", ["Pozitif yükle yüklenir.", "Nötr kalır, yapraklar kapanır.", "Yaprakları birbirini çeker."], "Dokunma ile elektriklenmede cisimler aynı cins yükle yüklenir.")])
KC = L([("Yıldırımlı bir havada otomobilin içinde kalmak neden görece güvenlidir?", "Metal gövde yükleri dış yüzeyden toprağa iletir.", ["Lastikler yükü yok eder.", "Camlar yıldırımı çeker.", "Otomobil yıldırımı itecek kadar yüklüdür."], "Yükler iletken gövdenin dış yüzeyinde dağılır."),
        ("Benzin istasyonlarında akaryakıt tankerlerinin topraklama kablosu kullanmasının nedeni nedir?", "Sürtünmeyle biriken yüklerin kıvılcım oluşturup yangın çıkarmasını önlemek", ["Yakıtı soğutmak", "Tankeri hızlandırmak", "Yakıtın miktarını ölçmek"], "Topraklama yükleri güvenle toprağa aktarır."),
        ("Yüklü bir balon duvara yapıştırılabiliyor. Bunun açıklaması hangisidir?", "Balon duvardaki yükleri kutuplayarak nötr duvarı çeker.", ["Duvar negatif yüklüdür.", "Balonda yapışkan vardır.", "Balon duvarı iter."], "Etki ile kutuplanma, yüklü cismin nötr cismi çekmesini sağlar.")])
K[1] = {
 'kolay': uret(KK + [etk_s, tn(F1, "“{t}” hangi kavramın tanımıdır?", 'f1', bol=(0, 5)), gs(IY, "{x} iletken midir, yalıtkan mıdır?", ekstra=["yarı saydam", "mıknatıs"]), dogru_s(S1, DS("Elektriklenme"))], 15, tavan=4),
 'zor': uret(KZ + [sur_s, say_s, etk_s, gs(YT, "“{x}” hangi elektriklenme türüne örnektir?", 'yt', ekstra=["ısı ile elektriklenme"]), kv(F1, "“{k}” için doğru açıklama hangisidir?", 'f1k'), dogru_s(S1, YS("Elektriklenme"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(KC + [oncul_s(S1), oncul_s(S1, 4), say_s, sur_s, gh(YT, "Aşağıdakilerden hangisi {g} örneği değildir?", degil=True, ad='ytd'), tn(F1, "“{t}” Bu açıklama hangi kavrama aittir?", 'f1c', bol=(5, None))], 15, tavan=3),
}
U = {
 'kolay': uret([etk_s, tn(F1, "“{t}” neyin tanımıdır?", 'f1U'), gs(IY, "{x} hangi gruptadır?", 'iyU', ekstra=["yarı saydam", "mıknatıs"]), say_s, dogru_s(S1, DS("Elektrik yükleri")), gh(IY, "Hangisi bir {g} maddedir?", ad='iyUg')], 20, tavan=4),
 'zor': uret([sur_s, say_s, etk_s, gs(YT, "“{x}” hangi elektriklenme türüdür?", 'ytU', ekstra=["ısı ile elektriklenme"]), kv(F1, "“{k}” nedir?", 'f1kU'), oncul_s(S1, 3), gh(YT, "Hangisi {g} örneğidir?", ad='ytUg')], 20, tavan=4),
 'cokzor': uret([oncul_s(S1, 4, "Elektrik yükleriyle ilgili verilenlerden hangileri doğrudur?"), dogru_s(S1, YS("Elektrik yükleri"), yanlis=True), say_s, sur_s, gh(YT, "Hangisi {g} sayılmaz?", degil=True, ad='ytUd'), gh(IY, "Hangisi {g} değildir?", degil=True, ad='iyUd'), etk_s], 20, tavan=4),
}
