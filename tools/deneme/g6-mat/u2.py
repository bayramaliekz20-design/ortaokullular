# 6. sınıf Matematik · 2. ünite: Veriden Olasılığa · K1 Deneysel olasılık
K = {}
RENK = ["kırmızı", "mavi", "yeşil", "sarı", "mor", "turuncu"]

def fk(R, dogru, extra):
    """Kesir şıkları: değerce farklı, sadeleştirilmiş."""
    d = Fr(dogru); yan = []
    for x in extra:
        x = Fr(x)
        if 0 < x <= 1 and x != d and kesF(x) not in yan: yan.append(kesF(x))
    return sec(R, kesF(d), yan)

def o_temel(R):
    n = R.choice([20, 25, 30, 40, 50, 60, 80, 100]); k = R.randint(2, n // 2); ad = R.choice(["zar", "para"])
    ol = R.choice(["6 gelmesi", "3 gelmesi", "çift sayı gelmesi"]) if ad == "zar" else R.choice(["yazı gelmesi", "tura gelmesi"])
    return q(f"Bir {ad} {n} kez atılıyor ve {ol} olayı {k} kez gözleniyor. Bu olayın deneysel olasılığı kaçtır?", kesF(Fr(k, n)), fk(R, Fr(k, n), [Fr(n - k, n), Fr(k, n + k), Fr(1, k), Fr(k + 1, n), Fr(k - 1, n)]),
             f"Deneysel olasılık = gözlenme sayısı ÷ deneme sayısı = {k}/{n} = {kesF(Fr(k, n))}.")
def o_tablo(R):
    cs = R.sample(RENK, 3); v = [R.randint(2, 15) for _ in cs]; n = sum(v); i = R.randrange(3)
    t = "<br>".join(f"{c}: {x} kez" for c, x in zip(cs, v))
    return q(f"Bir torbadan top çekilip rengine bakıldıktan sonra geri atılıyor. Sonuçlar şöyledir:<br>{t}<br>Buna göre {cs[i]} top çekilmesinin deneysel olasılığı kaçtır?", kesF(Fr(v[i], n)),
             fk(R, Fr(v[i], n), [Fr(v[i], n - v[i]) if n - v[i] >= v[i] else Fr(1, 2), Fr(v[(i + 1) % 3], n), Fr(v[(i + 2) % 3], n), Fr(1, 3), Fr(n - v[i], n)]),
             f"Toplam deneme {n}; {cs[i]} {v[i]} kez → {v[i]}/{n} = {kesF(Fr(v[i], n))}.")
def o_degil(R):
    n = R.choice([20, 24, 30, 36, 40, 50]); k = R.randint(3, n - 3)
    return q(f"Bir çark {n} kez çevriliyor ve ok {k} kez mavi bölgede duruyor. Okun mavi bölgede durmamasının deneysel olasılığı kaçtır?", kesF(Fr(n - k, n)), fk(R, Fr(n - k, n), [Fr(k, n), Fr(n - k, n + k), Fr(1, 2), Fr(n - k - 1, n), Fr(n - k + 1, n)]),
             f"Durmadığı deneme sayısı {n} − {k} = {n - k}; olasılık {n - k}/{n} = {kesF(Fr(n - k, n))}.")
def o_tahmin(R):
    p = R.choice([Fr(1, 4), Fr(1, 5), Fr(2, 5), Fr(3, 10), Fr(3, 4), Fr(1, 10), Fr(3, 5), Fr(7, 10)]); n = R.choice([100, 200, 300, 400, 500, 1000]); x = int(p * n)
    return q(f"Bir olayın deneysel olasılığı {kesF(p)} olarak bulunmuştur. Deney {n} kez yapılırsa bu olayın yaklaşık kaç kez gözlenmesi beklenir?", str(x), sec(R, x, [n - x, x + 10, x - 10, x * 2, n // 2]),
             f"{n} × {kesF(p)} = {x}.")
def o_ters(R):
    p = R.choice([Fr(1, 4), Fr(2, 5), Fr(3, 8), Fr(1, 6), Fr(5, 12), Fr(2, 3)]); n = p.denominator * R.randint(3, 10); x = int(p * n)
    return q(f"Bir deneyde bir olayın deneysel olasılığı {kesF(p)} olarak hesaplanmıştır. Deney {n} kez yapıldıysa olay kaç kez gözlenmiştir?", str(x), sec(R, x, [n - x, x + 2, x - 2, x + p.denominator, p.numerator * 10]),
             f"Gözlenme sayısı = {n} × {kesF(p)} = {x}.")
def o_yuzde(R):
    n = R.choice([20, 25, 50, 100, 200]); k = R.randint(1, n - 1); y = Fr(k * 100, n)
    if y.denominator != 1: raise Atla
    y = int(y)
    return q(f"Bir basketbolcu {n} atışın {k} tanesinde sayı yapıyor. Bu basketbolcunun sayı yapmasının deneysel olasılığı yüzde kaçtır?", f"%{y}", sec(R, f"%{y}", [f"%{100 - y}", f"%{k}", f"%{y + 5}", f"%{y - 5}", f"%{y + 10}"]),
             f"{k}/{n} = %{y}.")
def o_karsilastir(R):
    while True:
        a1, n1, a2, n2 = R.randint(3, 15), R.choice([20, 25, 30, 40]), R.randint(3, 15), R.choice([20, 25, 30, 40, 50])
        if Fr(a1, n1) != Fr(a2, n2): break
    ad = R.sample(["Ece", "Can", "Mert", "Zeynep", "Ali", "Elif"], 2)
    b = ad[0] if Fr(a1, n1) > Fr(a2, n2) else ad[1]
    return q(f"{ad[0]} bir zarı {n1} kez atıyor ve {a1} kez 5 geliyor. {ad[1]} aynı zarı {n2} kez atıyor ve {a2} kez 5 geliyor. Hangisinin deneyinde 5 gelmesinin deneysel olasılığı daha büyüktür?", b,
             [ad[0] if b == ad[1] else ad[1], "İkisi eşittir.", "Bu bilgilerle karşılaştırılamaz."], f"{ad[0]}: {a1}/{n1} = {kesF(Fr(a1, n1))}; {ad[1]}: {a2}/{n2} = {kesF(Fr(a2, n2))}. Büyük olan {b}.")
def o_birlesik(R):
    n1, n2 = R.choice([20, 30, 40]), R.choice([20, 30, 50]); a1, a2 = R.randint(4, n1 - 4), R.randint(4, n2 - 4)
    return q(f"Bir para önce {n1} kez atılıyor ve {a1} kez yazı geliyor. Sonra {n2} kez daha atılıyor ve {a2} kez yazı geliyor. Tüm atışlara göre yazı gelmesinin deneysel olasılığı kaçtır?",
             kesF(Fr(a1 + a2, n1 + n2)), fk(R, Fr(a1 + a2, n1 + n2), [Fr(a1, n1) + 0, Fr(a2, n2), Fr(a1 + a2, n1 * 2) if a1 + a2 <= 2 * n1 else Fr(1, 2), Fr(n1 + n2 - a1 - a2, n1 + n2), Fr(a1 + a2 + 1, n1 + n2)]),
             f"Toplam deneme {n1 + n2}, toplam yazı {a1 + a2}: {a1 + a2}/{n1 + n2} = {kesF(Fr(a1 + a2, n1 + n2))}.")
def o_eksik(R):
    cs = R.sample(RENK, 3); n = R.choice([30, 40, 50, 60]); p = Fr(R.randint(1, 4), 10); a = int(p * n)
    if Fr(a, n) != p: raise Atla
    b = R.randint(2, n - a - 2); c = n - a - b
    return q(f"Bir çark {n} kez çevriliyor. Ok {cs[0]} bölgede {b} kez durmuştur; {cs[1]} bölgede durmasının deneysel olasılığı {kesF(p)} olarak bulunmuştur. Okun geri kalan denemelerde {cs[2]} bölgede durduğu biliniyorsa ok {cs[2]} bölgede kaç kez durmuştur?",
             str(c), sec(R, c, [a, b, n - b, n - a, c + 2, c - 2]), f"{cs[1]}: {n} × {kesF(p)} = {a} kez. {cs[2]}: {n} − {b} − {a} = {c}.")
O_K = L([("İmkânsız bir olayın olasılığı kaçtır?", "0", ["1", "{{1/2}}", "−1"], "Hiç gerçekleşmeyecek olayın olasılığı 0'dır."),
         ("Kesin bir olayın olasılığı kaçtır?", "1", ["0", "{{1/2}}", "10"], "Mutlaka gerçekleşecek olayın olasılığı 1'dir."),
         ("Deneysel olasılık nasıl hesaplanır?", "Olayın gözlenme sayısı ÷ toplam deneme sayısı", ["Deneme sayısı ÷ gözlenme sayısı", "Gözlenme sayısı × deneme sayısı", "Gözlenme sayısı − deneme sayısı"], "Oran: gözlenen / toplam deneme.")])
O_Z = L([("Bir olayın olasılığı aşağıdakilerden hangisi olamaz?", "{{5/4}}", ["0", "{{1/3}}", "1"], "Olasılık 0 ile 1 arasında (0 ve 1 dâhil) bir değerdir."),
         ("Normal bir zar atıldığında 7 gelmesi nasıl bir olaydır?", "İmkânsız olay", ["Kesin olay", "Eşit olasılıklı olay", "Olası olay"], "Zarda 7 yoktur.")])
O_C = L([("Bir parayı atan öğrenci 10 atışta 8 yazı elde ediyor. Atış sayısı 1000'e çıkarılırsa yazı gelmesinin deneysel olasılığı için en doğru tahmin hangisidir?", "{{1/2}}'ye yaklaşır.", ["{{8/10}} olarak kalır.", "1'e yaklaşır.", "0'a yaklaşır."], "Deneme sayısı arttıkça deneysel olasılık teorik olasılığa (1/2) yaklaşır."),
         ("Bir deneyde A olayının deneysel olasılığı {{3/8}} ise A olayının gerçekleşmemesinin deneysel olasılığı kaçtır?", "{{5/8}}", ["{{3/8}}", "{{8/3}}", "{{1/8}}"], "1 − 3/8 = 5/8.")])
K[1] = {
 'kolay': uret(O_K + [o_temel, o_tablo, o_degil, o_yuzde], 15, tavan=4),
 'zor': uret(O_Z + [o_tahmin, o_ters, o_tablo, o_degil, o_karsilastir, o_yuzde], 15, tavan=3),
 'cokzor': uret(O_C + [o_birlesik, o_eksik, o_karsilastir, o_ters, o_tahmin], 15, tavan=3),
}
U = {
 'kolay': uret(L([("Olasılık değeri hangi aralıktadır?", "0 ile 1 arasında (ikisi dâhil)", ["1 ile 10 arasında", "−1 ile 1 arasında", "0 ile 100 arasında (kesir olarak)"], "0 ≤ olasılık ≤ 1."),
                  ("“Yarın güneş doğudan doğacak.” olayı nasıl bir olaydır?", "Kesin olay", ["İmkânsız olay", "Az olası olay", "Eşit olasılıklı olay"], "Mutlaka gerçekleşir.")]) + [o_temel, o_tablo, o_degil, o_yuzde, o_tahmin], 20, tavan=4),
 'zor': uret(L([("Bir torbada yalnızca mavi toplar vardır. Torbadan çekilen topun kırmızı olma olasılığı kaçtır?", "0", ["1", "{{1/2}}", "{{1/4}}"], "Kırmızı top yoktur: imkânsız olay."),
                ("Bir deney ne kadar çok tekrarlanırsa deneysel olasılık için hangisi söylenebilir?", "Teorik olasılığa daha çok yaklaşır.", ["Her zaman 1 olur.", "Her zaman 0 olur.", "Değişmez."], "Büyük sayılar yasası.")]) + [o_ters, o_tahmin, o_karsilastir, o_tablo, o_degil, o_yuzde], 20, tavan=4),
 'cokzor': uret(L([("İki öğrenci aynı zarla deney yapıyor: biri 12 atışta 3 kez, diğeri 600 atışta 98 kez 6 elde ediyor. 6 gelmesinin gerçek olasılığına hangisinin sonucu daha yakın olması beklenir?", "600 atış yapanın sonucu", ["12 atış yapanın sonucu", "İkisi aynı yakınlıktadır.", "Hiçbiri yaklaşamaz."], "Deneme sayısı fazla olan deney teorik olasılığa (1/6) daha yakındır.")]) +
             [o_birlesik, o_eksik, o_karsilastir, o_ters, o_tahmin, o_degil], 20, tavan=4),
}
