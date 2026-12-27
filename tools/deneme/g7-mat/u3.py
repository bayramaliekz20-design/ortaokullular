# 7. sınıf Matematik · 3. ünite: İstatistiksel Araştırma Süreci
# K1 Sürekli veri, gösterimler ve merkezî eğilim · K2 İstatistiksel sonuçları tartışma
K = {}

def _veri(R, n=None, lo=2, hi=20):
    n = n or R.choice([5, 6, 7, 8])
    while True:
        v = [R.randint(lo, hi) for _ in range(n)]
        if Fr(sum(v), n).denominator in (1, 2, 4, 5): return v
def _ort(v): return Fr(sum(v), len(v))
def _med(v):
    s = sorted(v); n = len(s)
    return Fr(s[n // 2]) if n % 2 else Fr(s[n // 2 - 1] + s[n // 2], 2)
def _mod(v):
    from collections import Counter
    c = Counter(v).most_common();
    if len(c) > 1 and c[0][1] == c[1][1]: return None
    return c[0][0]
def _vs(v): return ", ".join(map(str, v))

# ---------------- K1 ----------------
def k1_ort(R):
    v = _veri(R); o = _ort(v)
    return q(f"{_vs(v)} verilerinin aritmetik ortalaması kaçtır?", od(o, 2), sec(R, od(o, 2), [od(_med(v), 2), od(o + 1, 2), od(o - 1, 2), od(Fr(sum(v), len(v) - 1), 2)]), f"Toplam {sum(v)}, veri sayısı {len(v)}: {sum(v)} ÷ {len(v)} = {od(o, 2)}.")
def k1_med(R):
    v = _veri(R); m = _med(v)
    return q(f"{_vs(v)} verilerinin ortancası (medyanı) kaçtır?", od(m, 2), sec(R, od(m, 2), [od(_ort(v), 2), str(v[len(v) // 2]), od(m + 1, 2), od(m - 1, 2)]), f"Sıralanınca: {_vs(sorted(v))} → ortanca {od(m, 2)}.")
def k1_mod(R):
    while True:
        v = _veri(R, R.choice([7, 8, 9]), 1, 12); m = _mod(v)
        if m is not None and v.count(m) >= 2: break
    return q(f"{_vs(v)} verilerinin tepe değeri (modu) kaçtır?", str(m), sec(R, str(m), [str(x) for x in set(v) if x != m] + [od(_ort(v), 2)]), f"En çok tekrar eden değer {m} ({v.count(m)} kez).")
def k1_aciklik(R):
    v = _veri(R, R.choice([6, 7, 8]), 3, 40); a = max(v) - min(v)
    return q(f"{_vs(v)} veri grubunun açıklığı kaçtır?", str(a), sec(R, str(a), [str(max(v)), str(max(v) + min(v)), str(a + 1), str(a - 1)]), f"En büyük − en küçük = {max(v)} − {min(v)} = {a}.")
def k1_eksik(R):
    n = R.choice([4, 5, 6]); o = R.randint(8, 20); v = [R.randint(o - 6, o + 6) for _ in range(n - 1)]; x = o * n - sum(v)
    if x <= 0: raise Atla
    return q(f"{n} sayının aritmetik ortalaması {o}'dır. Bu sayılardan {n - 1} tanesi {_vs(v)} ise diğer sayı kaçtır?".replace(f"{o}'dır", ek(o, 'dir')), str(x), sec(R, str(x), [str(o), str(x + 1), str(x - 1), str(x + n)]), f"Toplam {o} × {n} = {o * n}; {o * n} − {sum(v)} = {x}.")
SK = {"sürekli veri": ["Öğrencilerin boy uzunlukları", "Günlük hava sıcaklıkları", "Bebeklerin doğum kütleleri", "Koşu yarışındaki bitirme süreleri", "Bir bitkinin haftalık uzama miktarı", "Yağış miktarı (mm)"],
      "kesikli veri": ["Ailelerdeki çocuk sayısı", "Sınıftaki öğrenci sayısı", "Bir kitaptaki sayfa sayısı", "Maçta atılan gol sayısı", "Bir günde satılan ekmek sayısı", "Evdeki televizyon sayısı"]}
def k1_hist(R):
    gr = R.choice([(140, 10), (150, 5), (30, 10), (40, 5)]); bas, gen = gr
    v = sorted(R.randint(bas, bas + 4 * gen - 1) for _ in range(R.randint(10, 15)))
    i = R.randint(0, 3); lo, hi = bas + i * gen, bas + (i + 1) * gen - 1; c = sum(lo <= x <= hi for x in v)
    return q(f"Bir sınıftaki öğrencilerin ölçümleri şöyledir: {_vs(v)}. Veriler {gen} genişliğindeki gruplara ayrılarak histogram çizilecektir. {lo}–{hi} grubunun sütun yüksekliği kaç olur?", str(c), sec(R, str(c), [str(c + 1), str(c - 1) if c > 0 else str(c + 3), str(c + 2), str(len(v) - c)]), f"{lo} ile {hi} arasındaki (dahil) veriler sayılınca {c} bulunur.")
def k1_yeni_ort(R):
    n = R.choice([4, 5, 6, 8]); o = R.randint(10, 20); x = R.randint(o + 5, o + 25)
    yo = Fr(o * n + x, n + 1)
    if yo.denominator not in (1, 2, 4, 5): raise Atla
    return q(f"{n} öğrencinin aldığı notların ortalaması {o}'dir. Bu gruba notu {x} olan bir öğrenci katılırsa yeni ortalama kaç olur?".replace(f"{o}'dir", ek(o, 'dir')), od(yo, 2), sec(R, od(yo, 2), [od(Fr(o + x, 2), 2), od(yo + 1, 2), str(o), od(Fr(o * n + x, n), 2)]), f"Eski toplam {o * n}; yeni toplam {o * n + x}; {o * n + x} ÷ {n + 1} = {od(yo, 2)}.")
K1_K = L([("En çok tekrar eden veriye ne ad verilir?", "Tepe değer (mod)", ["Ortanca", "Aritmetik ortalama", "Açıklık"], "Mod en sık görülen değerdir."),
          ("Sürekli veriler genellikle hangi grafikle gösterilir?", "Histogram", ["Sıklık tablosu olmadan resim grafiği", "Pasta grafiği yalnızca", "Şekil grafiği"], "Gruplanmış sürekli veriler histogramla gösterilir.")])
K1_C = L([("Çift sayıda veri olan bir grupta ortanca nasıl bulunur?", "Sıralanmış verilerin ortadaki iki değerinin ortalaması alınır.", ["En büyük ile en küçük toplanır.", "En çok tekrar eden değer seçilir.", "Tüm veriler toplanıp ikiye bölünür."], "Ortadaki iki değerin ortalaması ortancadır.")])
K[1] = {
 'kolay': uret(K1_K + [k1_ort, k1_mod, k1_aciklik, gs(SK, "“{x}” hangi tür veridir?", ekstra=["nitel (sözel) veri", "olasılık değeri"])], 15, tavan=4),
 'zor': uret([k1_ort, k1_med, k1_mod, k1_eksik, k1_hist, gh(SK, "Aşağıdakilerden hangisi “{g}” örneğidir?")], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_yeni_ort, k1_eksik, k1_hist, k1_med, gh(SK, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True)], 15, tavan=3),
}

# ---------------- K2 Sonuçları tartışma ----------------
def k2_uc(R):
    n = R.choice([5, 6, 7]); v = [R.randint(20, 30) for _ in range(n - 1)]; u = R.randint(80, 150); w = v + [u]
    o1, o2 = _ort(v), _ort(w)
    if o1.denominator not in (1, 2, 4, 5) or o2.denominator not in (1, 2, 4, 5): raise Atla
    return q(f"{_vs(v)} verilerine {u} değeri eklenirse aritmetik ortalama kaç artar?", od(o2 - o1, 2), sec(R, od(o2 - o1, 2), [str(u), od(o2, 2), od(Fr(u, len(w)), 2), od(o2 - o1 + 1, 2)]), f"Eski ortalama {od(o1, 2)}, yeni ortalama {od(o2, 2)}; artış {od(o2 - o1, 2)}. Uç değer ortalamayı çok etkiler.")
def k2_olcu(R):
    v = sorted([R.randint(20, 30) for _ in range(5)] + [R.randint(150, 300)])
    return q(f"Bir mahalledeki altı ailenin aylık su tüketimleri (m³) {_vs(v)} şeklindedir. Bu ailelerin tipik tüketimini en iyi temsil eden merkezî eğilim ölçüsü hangisidir?", "Ortanca", ["Aritmetik ortalama", "Açıklık", "En büyük değer"], f"{v[-1]} uç değeri ortalamayı yükseltir; ortanca uç değerden az etkilenir.")
TS = [("Uç değerler aritmetik ortalamayı çok etkiler.", True, ""), ("Ortanca uç değerlerden az etkilenir.", True, ""), ("Küçük bir örneklemden çıkan sonuç her zaman tüm topluma genellenebilir.", False, "örneklem küçükse genellenemez"),
      ("Grafiğin dikey ekseninin sıfırdan başlamaması farkları olduğundan büyük gösterebilir.", True, ""), ("Bir veri grubunda tepe değer her zaman tektir.", False, "birden fazla olabilir ya da hiç olmayabilir"),
      ("Örneklem araştırılan topluluğu temsil etmelidir.", True, ""), ("Açıklık, verilerin ne kadar yayıldığı hakkında bilgi verir.", True, ""), ("Ortalama her zaman verilerden biridir.", False, "verilerden biri olmayabilir"),
      ("Aynı veri grubunun ortalaması ile ortancası farklı olabilir.", True, ""), ("Sürekli veriler sayma yoluyla elde edilir.", False, "ölçme yoluyla elde edilir")]
EG = {"yanıltıcı istatistik sunumu": ["Dikey ekseni 90'dan başlayan sütun grafiği", "Yalnızca 5 kişiye sorulup “Herkes bu ürünü seviyor” denmesi", "Uç değer varken yalnızca ortalamanın verilmesi", "Sadece aynı okulun öğrencilerine sorulup ülke geneline genelleme yapılması"],
      "güvenilir istatistik sunumu": ["Eksenleri sıfırdan başlayan ve ölçeği belirtilmiş grafik", "Yeterli büyüklükte ve temsil edici örneklem", "Ortalama ile birlikte ortancanın da verilmesi", "Verilerin kaynağının açıkça belirtilmesi"]}
K2_K = L([("Bir araştırmada bilgi toplanan küçük gruba ne ad verilir?", "Örneklem", ["Evren", "Açıklık", "Tepe değer"], "Örneklem evrenden seçilen gruptur.")])
K2_Z = L([("Bir şirket “çalışanlarımızın ortalama maaşı çok yüksek” diyor; ancak bir yöneticinin maaşı diğerlerinin on katıdır. Bu durumda hangisi söylenebilir?", "Ortalama, çalışanların çoğunun maaşını iyi temsil etmeyebilir.", ["Tüm çalışanlar yüksek maaş alır.", "Ortanca kesinlikle ortalamadan büyüktür.", "Uç değer ortalamayı etkilemez."], "Uç değer ortalamayı yukarı çeker.")])
K2_C = L([("Bir haberde “Ürünü kullananların %90'ı memnun!” deniyor; dipnotta ankete 10 kişinin katıldığı yazıyor. Bu sonuç için en doğru değerlendirme hangisidir?", "Örneklem çok küçük olduğu için sonuç genellenemez.", ["Sonuç kesinlikle doğrudur.", "Ürünü herkes kullanmalıdır.", "%90 her zaman güvenilir bir orandır."], "Küçük örneklem sonucu genellemeye yetmez.")])
K[2] = {
 'kolay': uret(K2_K + [k2_olcu, dogru_s(TS, DS("İstatistiksel sonuçlar")), k1_aciklik, gs(EG, "“{x}” nasıl bir sunumdur?", ekstra=["olasılık deneyi", "geometrik inşa"])], 15, tavan=4),
 'zor': uret(K2_Z + [k2_uc, k2_olcu, dogru_s(TS, YS("İstatistiksel sonuçlar"), yanlis=True), gh(EG, "Aşağıdakilerden hangisi “{g}” örneğidir?"), k1_med], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_uc, oncul_s(TS), oncul_s(TS, 4), gh(EG, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True), k1_yeni_ort], 15, tavan=3),
}

U = {
 'kolay': uret([k1_ort, k1_mod, k1_aciklik, k1_med, k2_olcu, gs(SK, "“{x}” hangi veri türüne örnektir?", 'skU', ekstra=["nitel (sözel) veri", "olasılık değeri"])], 20, tavan=4),
 'zor': uret([k1_med, k1_eksik, k1_hist, k2_uc, k1_yeni_ort, gh(EG, "Hangisi “{g}” örneğidir?", ad='egU'), dogru_s(TS, YS("İstatistik"), yanlis=True), k1_ort, k2_olcu], 20, tavan=3),
 'cokzor': uret([k2_uc, k1_yeni_ort, k1_eksik, k1_hist, oncul_s(TS), oncul_s(TS, 4), gh(SK, "Hangisi “{g}” sayılmaz?", degil=True, ad='skUd')], 20, tavan=4),
}
