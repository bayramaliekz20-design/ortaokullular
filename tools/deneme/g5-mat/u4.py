# 5. sınıf Matematik · 4. ünite: Sayılar ve Nicelikler (2)
# K1 Kesirler ve gösterimleri · K2 Ondalık gösterim ve yüzde · K3 Kesirleri karşılaştırma ve sıralama
from fractions import Fraction as F
K = {}

def kes(a, b): return f"{{{{{a}/{b}}}}}"
def kesF(x): return kes(x.numerator, x.denominator)
def tam(a, b):
    t, k = divmod(a, b)
    return f"{t} {kes(k, b)}" if k else str(t)

def secF(R, dogru, adaylar):
    """Değerce doğru cevaba eşit olan kesirleri yanlış şıklardan çıkarır."""
    out = []
    for p, r in adaylar:
        if r > 0 and p > 0 and F(p, r) != dogru and kes(p, r) not in out: out.append(kes(p, r))
    return sec(R, kesF(dogru) if False else None, out) if False else out

def kq(R, s, dogru_str, dogru_val, aday_pairs, c):
    yan = [kes(p, r) for p, r in aday_pairs if p > 0 and r > 0 and F(p, r) != dogru_val]
    return q(s, dogru_str, sec(R, dogru_str, yan), c)

# ---------------- K1 Kesirler ----------------
def k1_model(R):
    b = R.randint(3, 12); a = R.randint(1, b - 1)
    return kq(R, f"Bir bütün {b} eş parçaya bölünmüş ve bunların {a} tanesi boyanmıştır. Boyalı kısmı gösteren kesir hangisidir?", kes(a, b), F(a, b), [(b, a), (b - a, b), (a, b + 1), (a + 1, b), (a, a + b)],
              f"Payda bütünün kaç eş parçaya bölündüğünü ({b}), pay alınan parça sayısını ({a}) gösterir: {kes(a, b)}.")
def k1_bos(R):
    b = R.randint(4, 12); a = R.randint(1, b - 1)
    return kq(R, f"{b} eş parçaya bölünmüş bir pizzanın {a} dilimi yendi. Pizzanın kaçta kaçı kaldı?", kes(b - a, b), F(b - a, b), [(a, b), (b - a, a) if a else (1, b), (b, b - a), (b - a + 1, b)],
              f"Kalan dilim sayısı {b} − {a} = {b - a}. Kalan kısım {kes(b - a, b)}.")
def k1_tur(R):
    t = R.choice(['basit', 'bileşik', 'tam sayılı'])
    b = R.randint(3, 9)
    if t == 'basit': g = kes(R.randint(1, b - 1), b)
    elif t == 'bileşik': g = kes(R.randint(b, 2 * b + 3), b)
    else: g = f"{R.randint(1, 5)} {kes(R.randint(1, b - 1), b)}"
    return q(f"{g} hangi tür kesirdir?", t.capitalize() + " kesir", sec(R, t.capitalize() + " kesir", ["Basit kesir", "Bileşik kesir", "Tam sayılı kesir", "Birim kesir"] if not (t == 'basit' and g.startswith('{{1/')) else ["Bileşik kesir", "Tam sayılı kesir", "Ondalık kesir"]),
             "Payı paydasından küçükse basit, payı paydasına eşit ya da büyükse bileşik; bir tam sayı ile bir basit kesirden oluşuyorsa tam sayılı kesirdir.")
def k1_tamdan(R):
    b = R.randint(2, 9); t = R.randint(1, 6); k = R.randint(1, b - 1); p = t * b + k
    return kq(R, f"{t} {kes(k, b)} tam sayılı kesrinin bileşik kesir olarak yazılışı hangisidir?", kes(p, b), F(p, b), [(t + k, b), (t * k + b, b), (p, t), (t * b, b), (p + 1, b)],
              f"Tam sayı ile payda çarpılır, paya eklenir: {t} × {b} + {k} = {p}. Payda aynı kalır: {kes(p, b)}.")
def k1_bilesikten(R):
    b = R.randint(2, 9); t = R.randint(1, 6); k = R.randint(1, b - 1); p = t * b + k
    dogru = f"{t} {kes(k, b)}"
    return q(f"{kes(p, b)} bileşik kesrinin tam sayılı kesir olarak yazılışı hangisidir?", dogru, sec(R, dogru, [f"{t + 1} {kes(k, b)}", f"{t} {kes(b - k, b)}" if b - k != k else f"{t} {kes(k, b + 1)}", f"{k} {kes(t, b)}" if k != t else f"{t - 1 or 2} {kes(k, b)}", f"{t} {kes(k, p)}"]),
             f"{p} ÷ {b} = {t}, kalan {k}. Bölüm tam kısmı, kalan payı verir: {dogru}.")
def k1_denk(R):
    a, b = R.randint(1, 6), R.randint(2, 9)
    if a >= b or F(a, b).denominator != b: raise Atla()
    k = R.randint(2, 6)
    return kq(R, f"Aşağıdakilerden hangisi {kes(a, b)} kesrine denktir?", kes(a * k, b * k), F(a, b), [(a + k, b + k), (a * k, b + k), (a + 1, b * k), (a * k, b * k + 1), (b * k, a * k)],
              f"Pay ve payda aynı sayıyla çarpılırsa denk kesir elde edilir: {kes(a, b)} = {kes(a * k, b * k)} (pay ve payda {k} ile çarpıldı).")
def k1_sadelestir(R):
    a, b = R.randint(1, 8), R.randint(2, 11)
    if a >= b or F(a, b).denominator != b: raise Atla()
    k = R.randint(2, 7)
    return kq(R, f"{kes(a * k, b * k)} kesrinin en sade hâli hangisidir?", kes(a, b), F(a, b), [(a * k // 2 or 1, b * k // 2) if k % 2 == 0 else (a + 1, b), (a, b + 1), (a + 1, b + 1), (a * k - 1, b * k - 1)],
              f"Pay ve payda ortak bölenleri olan {k} ile bölünür: {a * k} ÷ {k} = {a}, {b * k} ÷ {k} = {b}. En sade hâl {kes(a, b)}.")
def k1_miktar(R):
    b = R.choice([2, 3, 4, 5, 6, 8, 10]); a = R.randint(1, b - 1); n = b * R.randint(3, 15)
    return q(f"{n} sayısının {kes(a, b)} kadarı kaçtır?", str(n // b * a), sec(R, n // b * a, [n // b, n * a, n - n // b * a, n // a if n % a == 0 and n // a != n // b * a else n // b * a + a]),
             f"Önce {kes(1, b)} kadarı bulunur: {n} ÷ {b} = {n // b}. Sonra {a} ile çarpılır: {n // b} × {a} = {n // b * a}.")
def k1_tersmiktar(R):
    b = R.choice([2, 3, 4, 5, 6, 8]); a = R.randint(1, b - 1); n = b * R.randint(3, 12)
    return q(f"Bir sayının {kes(a, b)} kadarı {n // b * a} ise sayının tamamı kaçtır?", str(n), sec(R, n, [n // b * a * b // 2 if n // b * a * b // 2 != n else n + b, n // b, n + a, n * a]),
             f"{kes(a, b)} kadarı {n // b * a} ise {kes(1, b)} kadarı {n // b * a} ÷ {a} = {n // b}. Tamamı {n // b} × {b} = {n}.")
def k1_birim(R):
    b = R.randint(2, 12)
    return kq(R, f"Bir bütün {b} eş parçaya bölündüğünde parçalardan biri hangi kesirle gösterilir?", kes(1, b), F(1, b), [(b, 1), (b - 1, b), (1, b + 1), (2, b)],
              f"Bütünün eş parçalarından biri birim kesirdir: {kes(1, b)}.")
def k1_problem(R):
    b = R.choice([3, 4, 5, 6, 8]); a = R.randint(1, b - 1); n = b * R.randint(4, 20)
    return q(f"{n} sayfalık bir kitabın {kes(a, b)} kadarını okuyan Elif'in okuması gereken kaç sayfa kaldı?", str(n - n // b * a), sec(R, n - n // b * a, [n // b * a, n // b, n - n // b, n - a]),
             f"Okunan: {n} ÷ {b} × {a} = {n // b * a} sayfa. Kalan: {n} − {n // b * a} = {n - n // b * a} sayfa.")

K1_SABIT = [
 q("Bir kesirde paydanın gösterdiği nedir?", "Bütünün kaç eş parçaya bölündüğü", ["Alınan parça sayısı", "Kesrin tam kısmı", "Parçaların rengi"], "Payda bütünün kaç eş parçaya bölündüğünü, pay kaç parçanın alındığını gösterir."),
 q("Payı paydasından küçük olan kesirlere ne denir?", "Basit kesir", ["Bileşik kesir", "Tam sayılı kesir", "Ondalık kesir"], "Payı paydasından küçük olan kesirler 1'den küçüktür ve basit kesir adını alır."),
]

K[1] = {
 'kolay': uret(K1_SABIT + [k1_model, k1_birim, k1_tur, k1_bos, k1_denk, k1_miktar], 15),
 'zor': uret([k1_tamdan, k1_bilesikten, k1_denk, k1_sadelestir, k1_miktar, k1_bos, k1_tur], 15),
 'cokzor': uret([k1_tersmiktar, k1_problem, k1_sadelestir, k1_tamdan, k1_bilesikten, k1_miktar, k1_denk], 15),
}

# ---------------- K2 Ondalık ve yüzde ----------------
def k2_onda(R):
    p = R.choice([10, 100]); a = R.randint(1, p - 1)
    if p == 100 and a % 10 == 0: raise Atla()
    d = ond(a / p)
    return q(f"{kes(a, p)} kesrinin ondalık gösterimi hangisidir?", d, sec(R, d, [ond(a / (p * 10), 3), ond(a / (p // 10 if p > 10 else 1)) if p > 10 else ond(a * 1.0 + 0.0) + ',0', ond(a / p + 0.1 if p == 10 else a / p + 0.01), f"{a},{p}"]),
             f"Paydası {p} olan kesirde virgülden sonra {len(str(p)) - 1} basamak olur: {kes(a, p)} = {d}.")
def k2_ondan(R):
    a = R.randint(1, 99); d = ond(a / 100)
    return q(f"{d} ondalık gösterimi hangi kesre eşittir?", kes(a, 100) if a % 10 else kes(a // 10, 10), sec(R, kes(a, 100) if a % 10 else kes(a // 10, 10), [kes(a, 10) if a % 10 else kes(a, 1000), kes(a, 1000), kes(100, a), kes(a + 1, 100)]),
             f"Virgülden sonraki basamak sayısı paydadaki sıfır sayısını verir: {d} = {kes(a, 100) if a % 10 else kes(a // 10, 10)}.")
def k2_genislet(R):
    b = R.choice([2, 4, 5, 20, 25, 50]); a = R.randint(1, b - 1)
    if F(a, b).denominator != b: raise Atla()
    k = 100 // b; d = ond(a * k / 100)
    return q(f"{kes(a, b)} kesrinin ondalık gösterimi hangisidir?", d, sec(R, d, [f"{a},{b}", ond(a / 10) if a < 10 else ond(a / 100 + 0.1), ond(a * k / 1000, 3), ond(F(b - a, b).numerator * k / 100) if b - a != a else ond(a * k / 100 + 0.05)]),
             f"Payda 100 olacak biçimde genişletilir: {kes(a, b)} = {kes(a * k, 100)} = {d}.")
def k2_yuzde(R):
    a = R.randint(1, 99)
    return q(f"%{a} hangi kesre eşittir?", kes(a, 100), sec(R, kes(a, 100), [kes(a, 10), kes(100, a), kes(a, 1000), kes(1, a)]),
             f"Yüzde, paydası 100 olan kesirdir: %{a} = {kes(a, 100)}.")
def k2_yuzde_ond(R):
    a = R.randint(1, 99)
    return q(f"%{a} ifadesinin ondalık gösterimi hangisidir?", ond(a / 100), sec(R, ond(a / 100), [ond(a / 10) if a < 100 else str(a), ond(a / 1000, 3), str(a), ond(a / 100 + 0.1)]),
             f"%{a} = {kes(a, 100)} = {ond(a / 100)}.")
def k2_kesir_yuzde(R):
    b = R.choice([2, 4, 5, 10, 20, 25, 50]); a = R.randint(1, b - 1)
    if F(a, b).denominator != b: raise Atla()
    y = a * 100 // b
    return q(f"{kes(a, b)} kesri yüzde kaça eşittir?", f"%{y}", sec(R, f"%{y}", [f"%{a}", f"%{b}", f"%{100 - y}" if 100 - y != y else f"%{y + 5}", f"%{a * 10}" if a * 10 != y else f"%{y + 10}"]),
             f"Payda 100'e genişletilir: {kes(a, b)} = {kes(y, 100)} = %{y}.")
def k2_yuzde_miktar(R):
    y = R.choice([10, 20, 25, 50, 75, 5, 30, 40, 60]); n = R.choice([20, 40, 60, 80, 100, 120, 200, 300, 400, 500])
    if (n * y) % 100: raise Atla()
    return q(f"{n} sayısının %{y} kadarı kaçtır?", str(n * y // 100), sec(R, n * y // 100, [n - n * y // 100, n // y if n % y == 0 else y, n * y // 10, n * y // 100 + 10]),
             f"%{y} = {kes(y, 100)}. {n} ÷ 100 × {y} = {n * y // 100}.")
def k2_basamak(R):
    a = R.randint(101, 9999); d = ond(a / 100); t = d.split(',')
    if len(t) < 2 or len(t[1]) < 2: raise Atla()
    return q(f"{d} sayısında yüzde birler basamağındaki rakam kaçtır?", t[1][1], sec(R, t[1][1], [t[1][0], t[0][-1], str((int(t[1][1]) + 1) % 10), str((int(t[1][1]) + 5) % 10)]),
             f"Virgülden sonraki ilk basamak onda birler, ikincisi yüzde birlerdir. {d} → onda birler {t[1][0]}, yüzde birler {t[1][1]}.")
def k2_problem(R):
    f, y = R.choice([200, 300, 400, 500, 800, 1000, 1200]), R.choice([10, 20, 25, 30, 40, 50])
    ind = f * y // 100
    return q(f"Fiyatı {f} TL olan bir ayakkabıya %{y} indirim yapılıyor. Ayakkabının indirimli fiyatı kaç TL olur?", str(f - ind), sec(R, f - ind, [ind, f - y, f + ind, f - ind + 10]),
             f"İndirim miktarı {f} × {y} ÷ 100 = {ind} TL. İndirimli fiyat {f} − {ind} = {f - ind} TL.")
def k2_sinif(R):
    n = R.choice([20, 25, 40, 50]); k = R.randint(1, n - 1)
    y = k * 100 // n
    if (k * 100) % n: raise Atla()
    return q(f"{n} kişilik bir sınıfta {k} öğrenci gözlük takıyor. Gözlük takan öğrenciler sınıfın yüzde kaçıdır?", f"%{y}", sec(R, f"%{y}", [f"%{k}", f"%{100 - y}" if 100 - y != y else f"%{y + 4}", f"%{n}", f"%{y + 10}"]),
             f"{kes(k, n)} = {kes(y, 100)} = %{y}.")
def k2_sirala_ond(R):
    a = sorted(R.sample(range(5, 300), 4))
    vals = [ond(x / 100) for x in a]
    if len(set(vals)) < 4: raise Atla()
    karisik = vals[:]; R.shuffle(karisik)
    dogru = ' < '.join(vals)
    yan = [' < '.join(sorted(vals, key=lambda s: s[::-1])), ' < '.join(vals[::-1]), ' < '.join([vals[1], vals[0], vals[2], vals[3]]), ' < '.join([vals[0], vals[2], vals[1], vals[3]])]
    return q(f"{', '.join(karisik)} sayılarının küçükten büyüğe sıralanışı hangisidir?", dogru, sec(R, dogru, yan),
             "Önce tam kısımlar, eşitse onda birler, sonra yüzde birler karşılaştırılır.")

K2_SABIT = [
 q("Ondalık gösterimde virgülden sonraki ilk basamağın adı nedir?", "Onda birler", ["Yüzde birler", "Onlar", "Binde birler"], "Virgülden sonra sırasıyla onda birler, yüzde birler, binde birler basamakları gelir."),
 q("Yüzde sembolü (%) hangi paydayı gösterir?", "100", ["10", "1000", "1"], "Yüzde, paydası 100 olan kesirdir: %25 = 25/100."),
]
K2_SABIT_C = [
 qs("Aşağıdakilerden hangisi diğerlerinden farklı bir değerdir?", ["0,05", "%50", "{{1/2}}", "0,5"], 0, "%50 = 1/2 = 0,5 = 0,50'dir. 0,05 ise 5/100'e, yani %5'e eşittir."),
]

K[2] = {
 'kolay': uret(K2_SABIT + [k2_onda, k2_ondan, k2_yuzde, k2_yuzde_ond, k2_basamak, k2_kesir_yuzde], 15),
 'zor': uret([k2_genislet, k2_kesir_yuzde, k2_yuzde_miktar, k2_sinif, k2_basamak, k2_ondan, k2_yuzde_ond], 15),
 'cokzor': uret(K2_SABIT_C + [k2_problem, k2_sirala_ond, k2_sinif, k2_yuzde_miktar, k2_genislet, k2_kesir_yuzde], 15),
}

# ---------------- K3 Karşılaştırma ----------------
def k3_esit_payda(R):
    b = R.randint(5, 15); a, c = R.sample(range(1, b), 2)
    d = kes(max(a, c), b)
    return q(f"{kes(a, b)} ile {kes(c, b)} kesirlerinden hangisi daha büyüktür?", d, sec(R, d, [kes(min(a, c), b), "İkisi eşittir", kes(max(a, c), b + 1)]),
             f"Paydaları eşit kesirlerde payı büyük olan büyüktür: {max(a, c)} > {min(a, c)}.")
def k3_esit_pay(R):
    a = R.randint(1, 6); b, c = R.sample(range(a + 1, a + 12), 2)
    d = kes(a, min(b, c))
    return q(f"{kes(a, b)} ile {kes(a, c)} kesirlerinden hangisi daha büyüktür?", d, sec(R, d, [kes(a, max(b, c)), "İkisi eşittir", kes(a + 1, max(b, c))]),
             f"Payları eşit kesirlerde paydası küçük olan büyüktür; bütün daha az parçaya bölündüğü için her parça daha büyüktür.")
def k3_farkli(R):
    b1, b2 = R.choice([(2, 4), (3, 6), (4, 8), (2, 6), (5, 10), (3, 9), (4, 12), (2, 8)])
    a1, a2 = R.randint(1, b1 - 1), R.randint(1, b2 - 1)
    x, y = F(a1, b1), F(a2, b2)
    if x == y: raise Atla()
    d = kes(a1, b1) if x > y else kes(a2, b2)
    k = b2 // b1
    return q(f"{kes(a1, b1)} ile {kes(a2, b2)} kesirlerinden hangisi daha büyüktür?", d, sec(R, d, [kes(a2, b2) if x > y else kes(a1, b1), "İkisi eşittir", kes(a1 + a2, b1 + b2)]),
             f"Paydalar eşitlenir: {kes(a1, b1)} = {kes(a1 * k, b2)}. {kes(a1 * k, b2)} ile {kes(a2, b2)} karşılaştırılır.")
def k3_sirala(R):
    b = R.choice([6, 8, 10, 12]); ps = sorted(R.sample(range(1, b), 3))
    ks = [kes(p, b) for p in ps]; kar = ks[:]; R.shuffle(kar)
    return q(f"{', '.join(kar)} kesirlerinin küçükten büyüğe sıralanışı hangisidir?", ' < '.join(ks), sec(R, ' < '.join(ks), [' < '.join(ks[::-1]), ' < '.join([ks[1], ks[0], ks[2]]), ' < '.join([ks[0], ks[2], ks[1]])]),
             "Paydalar eşit olduğu için paylar karşılaştırılır.")
def k3_sirala_pay(R):
    a = R.randint(1, 3); bs = sorted(R.sample(range(a + 1, a + 10), 3))
    ks = [kes(a, b) for b in bs]
    dogru = ' < '.join(ks[::-1])
    return q(f"{', '.join(ks)} kesirlerinin küçükten büyüğe sıralanışı hangisidir?", dogru, sec(R, dogru, [' < '.join(ks), ' < '.join([ks[2], ks[0], ks[1]]), ' < '.join([ks[1], ks[2], ks[0]])]),
             "Payları eşit kesirlerde paydası büyük olan küçüktür.")
def k3_yarim(R):
    b = R.randint(5, 15); a = R.randint(1, b - 1)
    if 2 * a == b: raise Atla()
    d = "Büyüktür" if 2 * a > b else "Küçüktür"
    return q(f"{kes(a, b)} kesri {kes(1, 2)} kesrinden büyük müdür, küçük müdür?", d, sec(R, d, ["Küçüktür" if d == "Büyüktür" else "Büyüktür", "Eşittir", "Karşılaştırılamaz"]),
             f"{kes(1, 2)} = {kes(b, 2 * b)}; {kes(a, b)} = {kes(2 * a, 2 * b)}. {2 * a} ile {b} karşılaştırılır: {'büyüktür' if 2 * a > b else 'küçüktür'}.")
def k3_ondalik_kar(R):
    a, b = R.sample(range(1, 100), 2)
    x, y = ond(a / 10 if a < 10 else a / 100), ond(b / 100)
    if x == y: raise Atla()
    xv, yv = float(x.replace(',', '.')), float(y.replace(',', '.'))
    d = x if xv > yv else y
    return q(f"{x} ile {y} sayılarından hangisi daha büyüktür?", d, sec(R, d, [y if d == x else x, "İkisi eşittir", "Karşılaştırılamaz"]),
             "Ondalık gösterimler basamak basamak karşılaştırılır: önce tam kısım, sonra onda birler, sonra yüzde birler.")
def k3_problem(R):
    b1, b2 = R.choice([(3, 4), (2, 5), (4, 5), (3, 5), (5, 6), (3, 8), (4, 7)])
    a1, a2 = R.randint(1, b1 - 1), R.randint(1, b2 - 1)
    x, y = F(a1, b1), F(a2, b2)
    if x == y: raise Atla()
    d = "Ali" if x > y else "Can"
    return q(f"Ali pastanın {kes(a1, b1)} kadarını, Can aynı büyüklükteki pastanın {kes(a2, b2)} kadarını yedi. Kim daha çok pasta yemiştir?", d, sec(R, d, ["Can" if d == "Ali" else "Ali", "İkisi eşit yemiştir", "Karşılaştırılamaz"]),
             f"Paydalar eşitlenir: {kes(a1, b1)} = {kes(a1 * b2, b1 * b2)}, {kes(a2, b2)} = {kes(a2 * b1, b1 * b2)}. {a1 * b2} ile {a2 * b1} karşılaştırılır.")
def k3_arada(R):
    b = R.choice([5, 6, 7, 8, 9]); a = R.randint(1, b - 2)
    d = kes(2 * a + 1, 2 * b)
    return q(f"Aşağıdaki kesirlerden hangisi {kes(a, b)} ile {kes(a + 1, b)} arasındadır?", d, sec(R, d, [kes(a, 2 * b), kes(2 * a + 3, 2 * b) if 2 * a + 3 < 2 * b else kes(2 * b - 1, 2 * b) if F(2 * b - 1, 2 * b) > F(a + 1, b) else kes(1, 2 * b), kes(a + 2, b + 1) if F(a + 2, b + 1) >= F(a + 1, b) else kes(a, b + 2), kes(a, b + 1)]),
             f"Paydalar {ek(2 * b, 'e')} genişletilir: {kes(a, b)} = {kes(2 * a, 2 * b)}, {kes(a + 1, b)} = {kes(2 * a + 2, 2 * b)}. Aradaki kesir {kes(2 * a + 1, 2 * b)} kesridir.")

K3_SABIT_C = [
 qs("Aşağıdaki ifadelerden hangileri doğrudur?<br>I. {{3/4}} > {{3/5}}<br>II. {{2/3}} = {{8/12}}<br>III. 0,4 > 0,38<br>IV. {{5/6}} < {{4/6}}", ["I, II ve III", "I ve IV", "II ve IV", "Yalnız III"], 0,
    "I: payları eşit, paydası küçük olan büyük ✔. II: 2/3 pay ve payda 4 ile genişletilirse 8/12 ✔. III: 0,40 > 0,38 ✔. IV: 5/6 > 4/6 olduğu için yanlış."),
]

K[3] = {
 'kolay': uret([k3_esit_payda, k3_esit_pay, k3_ondalik_kar, k3_yarim, k3_sirala, k3_farkli], 15, tavan=3),
 'zor': uret([k3_farkli, k3_sirala, k3_sirala_pay, k3_yarim, k3_ondalik_kar, k3_problem, k3_esit_pay], 15),
 'cokzor': uret(K3_SABIT_C + [k3_arada, k3_problem, k3_sirala_pay, k3_farkli, k2_sirala_ond, k3_yarim], 15),
}

U = {
 'kolay': uret([k1_model, k1_birim, k1_tur, k1_denk, k2_onda, k2_ondan, k2_yuzde, k2_basamak, k3_esit_payda, k3_esit_pay, k1_miktar], 20),
 'zor': uret([k1_tamdan, k1_bilesikten, k1_sadelestir, k2_genislet, k2_kesir_yuzde, k2_yuzde_miktar, k2_sinif, k3_farkli, k3_sirala_pay, k3_problem, k1_bos], 20),
 'cokzor': uret([k1_tersmiktar, k1_problem, k2_problem, k2_sirala_ond, k3_arada, k3_problem, k2_sinif, k1_tamdan, k3_farkli, k2_genislet], 20),
}
