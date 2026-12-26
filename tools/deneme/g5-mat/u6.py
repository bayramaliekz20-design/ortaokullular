# 5. sınıf Matematik · 6. ünite: İşlemlerle Cebirsel Düşünme
# K1 Eşitliğin korunumu ve işlem özellikleri · K2 İşlem önceliği · K3 Örüntüler · K4 Algoritmalar
K = {}

# ---------------- K1 Eşitlik ve işlem özellikleri ----------------
def k1_terazi(R):
    a, b, c = R.randint(3, 20), R.randint(3, 20), R.randint(3, 25)
    return q(f"{a} + {b} = □ + {c} eşitliğinde □ yerine hangi sayı gelmelidir?", str(a + b - c), sec(R, a + b - c, [a + b, a + b + c, a + b - c + 1, c]),
             f"Eşitliğin iki tarafı aynı değerde olmalıdır: {a} + {b} = {a + b}. {a + b} − {c} = {a + b - c}.") if a + b > c else None
def k1_esit_degil(R):
    a, b = R.randint(5, 20), R.randint(5, 20)
    return q(f"“{a} + {b} = □” ifadesini gören bir öğrenci “= işareti sonucu gösterir” diyor. Aşağıdakilerden hangisi “=” işaretinin doğru anlamını gösteren bir eşitliktir?", f"{a} + {b} = {b} + {a}", sec(R, f"{a} + {b} = {b} + {a}", [f"{a} + {b} = {a + b} + {a}", f"{a} + {b} = {a} × {b}", f"{a} + {b} = {a + b + 1}"]),
             "“=” işareti iki tarafın aynı değere sahip olduğunu söyler; sağda da bir işlem bulunabilir.")
def k1_degisme(R):
    a, b = R.randint(12, 99), R.randint(12, 99)
    op = R.choice(['+', '×'])
    return q(f"{a} {op} {b} = {b} {op} {a} eşitliğinde hangi işlem özelliği kullanılmıştır?", "Değişme özelliği", sec(R, "Değişme özelliği", ["Birleşme özelliği", "Dağılma özelliği", "Etkisiz eleman"]),
             f"Sayıların yerleri değiştiğinde {'toplam' if op == '+' else 'çarpım'} değişmez: değişme özelliği.")
def k1_birlesme(R):
    a, b, c = R.randint(2, 30), R.randint(2, 30), R.randint(2, 30)
    op = R.choice(['+', '×'])
    return q(f"({a} {op} {b}) {op} {c} = {a} {op} ({b} {op} {c}) eşitliğinde hangi işlem özelliği kullanılmıştır?", "Birleşme özelliği", sec(R, "Birleşme özelliği", ["Değişme özelliği", "Dağılma özelliği", "Yutan eleman"]),
             "Sayıların sırası değişmeden gruplanışı (parantezi) değişmiştir; sonuç aynıdır: birleşme özelliği.")
def k1_dagilma(R):
    a, b, c = R.randint(2, 12), R.randint(5, 40), R.randint(2, 15)
    return q(f"{a} × ({b} + {c}) işlemi aşağıdakilerden hangisine eşittir?", f"{a} × {b} + {a} × {c}", sec(R, f"{a} × {b} + {a} × {c}", [f"{a} × {b} + {c}", f"{a} + {b} × {c}", f"{a} × {b} × {c}", f"({a} + {b}) × {c}"]),
             f"Dağılma özelliği: parantezin içindeki her sayı {a} ile çarpılır. Sonuç {a * (b + c)}.")
def k1_dagilma_hesap(R):
    a, b = R.randint(3, 9), R.choice([98, 99, 101, 102, 199, 201, 49, 51])
    yakin = round(b, -1) if b % 100 not in (98, 99, 1, 2) else round(b, -2)
    fark = b - yakin
    return q(f"{a} × {b} işlemini zihinden yapmak isteyen biri {a} × {yakin} {'+' if fark > 0 else '−'} {a} × {abs(fark)} biçiminde düşünüyor. Sonuç kaçtır?", str(a * b), sec(R, a * b, [a * yakin, a * b + a, a * b - a, a * yakin + abs(fark)]),
             f"{a} × {yakin} = {a * yakin}; {a} × {abs(fark)} = {a * abs(fark)}. {a * yakin} {'+' if fark > 0 else '−'} {a * abs(fark)} = {a * b}.")
def k1_korunum(R):
    a, b, k = R.randint(5, 30), R.randint(5, 30), R.randint(2, 9)
    return q(f"{a} + {b} = {a + b} eşitliğinin her iki tarafına {k} eklenirse hangi eşitlik elde edilir?", f"{a} + {b} + {k} = {a + b + k}", sec(R, f"{a} + {b} + {k} = {a + b + k}", [f"{a} + {b} + {k} = {a + b}", f"{a} + {b} = {a + b + k}", f"{a} + {b} + {k} = {a + b + 2 * k}"]),
             "Eşitliğin iki tarafına aynı sayı eklenirse eşitlik korunur.")
def k1_bilinmeyen(R):
    x, a = R.randint(3, 40), R.randint(3, 40)
    return q(f"Dengedeki bir terazinin bir kefesinde {x + a} gram, diğer kefesinde ise {a} gramlık bir ağırlık ile ağırlığı bilinmeyen bir kutu vardır. Kutu kaç gramdır?", str(x), sec(R, x, [x + a, x + 2 * a, a, x + 1]),
             f"Terazi dengede olduğuna göre {a} + kutu = {x + a}. Kutu = {x + a} − {a} = {x} g.")
def k1_carpim_bilinmeyen(R):
    x, k = R.randint(2, 15), R.randint(2, 9)
    return q(f"{k} × □ = {k * x} eşitliğinde □ yerine hangi sayı gelmelidir?", str(x), sec(R, x, [k * x - k, k * x, x + 1, x + k]),
             f"Çarpmanın tersi bölmedir: {k * x} ÷ {k} = {x}.")
def k1_iki_taraf(R):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9)
    d = a * b
    if d % c: raise Atla()
    return q(f"{a} × {b} = {c} × □ eşitliğinde □ yerine hangi sayı gelmelidir?", str(d // c), sec(R, d // c, [d, d - c, d // c + 1, a + b - c if a + b - c > 0 and a + b - c != d // c else d // c + 2]),
             f"Sol taraf {a} × {b} = {d}. {c} × □ = {d} → □ = {d} ÷ {c} = {d // c}.")

K1_SABIT = [
 q("Eşittir (=) işareti neyi gösterir?", "İki tarafın aynı değerde olduğunu", ["Yalnızca işlemin sonucunu", "Sol tarafın büyük olduğunu", "Toplama yapılacağını"], "“=” işareti dengedeki bir terazi gibidir; iki tarafın değerinin eşit olduğunu söyler."),
 q("Bir eşitliğin iki tarafından aynı sayı çıkarılırsa ne olur?", "Eşitlik korunur.", ["Eşitlik bozulur.", "Sol taraf büyür.", "Sağ taraf büyür."], "İki tarafa aynı işlem yapıldığında eşitlik korunur."),
]
K1_SABIT_C = [
 qs("Aşağıdaki eşitliklerden hangileri doğrudur?<br>I. 25 × 4 × 7 = 100 × 7<br>II. 36 − 9 = 9 − 36<br>III. 8 × 12 = 8 × 10 + 8 × 2", ["I ve III", "I ve II", "II ve III", "I, II ve III"], 0,
    "I: birleşme özelliğiyle 25 × 4 = 100 ✔. II: çıkarmada değişme özelliği yoktur (27 ≠ −27) ✘. III: dağılma özelliği ✔."),
]

K[1] = {
 'kolay': uret(K1_SABIT + [k1_terazi, k1_degisme, k1_birlesme, k1_korunum, k1_carpim_bilinmeyen], 15, tavan=3),
 'zor': uret([k1_dagilma, k1_bilinmeyen, k1_terazi, k1_iki_taraf, k1_esit_degil, k1_degisme, k1_korunum], 15),
 'cokzor': uret(K1_SABIT_C + [k1_dagilma_hesap, k1_iki_taraf, k1_bilinmeyen, k1_dagilma, k1_esit_degil, k1_birlesme], 15),
}

# ---------------- K2 İşlem önceliği ----------------
def k2_basit(R):
    a, b, c = R.randint(5, 40), R.randint(2, 9), R.randint(2, 9)
    return q(f"{a} + {b} × {c} işleminin sonucu kaçtır?", str(a + b * c), sec(R, a + b * c, [(a + b) * c, a + b + c, a * b + c, a + b * c + 1]),
             f"Önce çarpma: {b} × {c} = {b * c}. Sonra toplama: {a} + {b * c} = {a + b * c}.")
def k2_parantez(R):
    a, b, c = R.randint(2, 20), R.randint(2, 20), R.randint(2, 9)
    return q(f"({a} + {b}) × {c} işleminin sonucu kaçtır?", str((a + b) * c), sec(R, (a + b) * c, [a + b * c, a * c + b, a + b + c, (a + b) * c + c]),
             f"Önce parantez: {a} + {b} = {a + b}. Sonra çarpma: {a + b} × {c} = {(a + b) * c}.")
def k2_bolme(R):
    b, c, a = R.randint(2, 9), R.randint(2, 12), R.randint(2, 30)
    return q(f"{a} + {b * c} ÷ {b} işleminin sonucu kaçtır?", str(a + c), sec(R, a + c, [(a + b * c) // b if (a + b * c) % b == 0 else a + c + 1, a + b * c, a + c + b, a * c]),
             f"Önce bölme: {b * c} ÷ {b} = {c}. Sonra toplama: {a} + {c} = {a + c}.")
def k2_kare(R):
    a, b = R.randint(2, 12), R.randint(2, 20)
    return q(f"{a}² + {b} işleminin sonucu kaçtır?", str(a * a + b), sec(R, a * a + b, [2 * a + b, (a + b) ** 2 if (a + b) ** 2 < 999 else a * a, a * a + b + 1, a * b]),
             f"Önce üslü ifade: {a}² = {a} × {a} = {a * a}. Sonra {a * a} + {b} = {a * a + b}.")
def k2_kup(R):
    a = R.randint(2, 6); b = R.randint(2, 30)
    return q(f"{a}³ − {b} işleminin sonucu kaçtır?", str(a ** 3 - b), sec(R, a ** 3 - b, [3 * a - b if 3 * a > b else a * a - b if a * a > b else a ** 3 + b, a * a - b if a * a > b else a ** 3 - b + 2, a ** 3, a ** 3 - b + 1]),
             f"Önce üslü ifade: {a}³ = {a} × {a} × {a} = {a ** 3}. Sonra {a ** 3} − {b} = {a ** 3 - b}.") if a ** 3 > b else None
def k2_soldan(R):
    a, b, c = R.randint(20, 60), R.randint(2, 15), R.randint(2, 15)
    return q(f"{a} − {b} + {c} işleminin sonucu kaçtır?", str(a - b + c), sec(R, a - b + c, [a - (b + c), a + b + c, a - b - c, a - b + c + 2]),
             f"Toplama ve çıkarma aynı önceliktedir; soldan sağa yapılır: {a} − {b} = {a - b}, {a - b} + {c} = {a - b + c}.")
def k2_karma(R):
    a, b, c, d, e = R.randint(2, 9), R.randint(2, 9), R.randint(2, 6), R.randint(1, 20), R.randint(2, 5)
    v = a * b + c ** 2 - d
    if v < 0: raise Atla()
    return q(f"{a} × {b} + {c}² − {d} işleminin sonucu kaçtır?", str(v), sec(R, v, [a * (b + c) ** 2 - d if a * (b + c) ** 2 - d < 2000 else v + 4, a * b + 2 * c - d, (a * b + c) ** 2 - d if (a * b + c) ** 2 < 2000 else v + 10, v + 2]),
             f"Önce üs: {c}² = {c * c}. Sonra çarpma: {a} × {b} = {a * b}. En son soldan sağa: {a * b} + {c * c} − {d} = {v}.")
def k2_parantez_icinde(R):
    a, b, c, d = R.randint(2, 9), R.randint(2, 9), R.randint(2, 5), R.randint(2, 6)
    v = (a + b * c) * d
    return q(f"({a} + {b} × {c}) × {d} işleminin sonucu kaçtır?", str(v), sec(R, v, [(a + b) * c * d, a + b * c * d, (a + b * c) + d, v + d]),
             f"Parantezin içinde önce çarpma: {b} × {c} = {b * c}; sonra {a} + {b * c} = {a + b * c}. En son {a + b * c} × {d} = {v}.")
def k2_problem(R):
    f1, n1, f2, n2 = R.randint(5, 25), R.randint(2, 6), R.randint(5, 25), R.randint(2, 6)
    v = f1 * n1 + f2 * n2
    return q(f"Tanesi {f1} TL olan kalemlerden {n1} tane ve tanesi {f2} TL olan defterlerden {n2} tane alan birinin ödediği tutarı veren işlem ve sonuç hangisidir?", f"{f1} × {n1} + {f2} × {n2} = {v}", sec(R, f"{f1} × {n1} + {f2} × {n2} = {v}", [f"({f1} + {n1}) × ({f2} + {n2}) = {(f1 + n1) * (f2 + n2)}", f"{f1} × ({n1} + {f2}) × {n2} = {f1 * (n1 + f2) * n2}", f"{f1} + {n1} + {f2} + {n2} = {f1 + n1 + f2 + n2}"]),
             f"Kalemler {f1} × {n1} = {f1 * n1} TL, defterler {f2} × {n2} = {f2 * n2} TL. Toplam {v} TL.")
def k2_parantez_koy(R):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9)
    hedef = (a + b) * c
    if hedef == a + b * c: raise Atla()
    return q(f"{a} + {b} × {c} işlemine parantez konularak sonucun {hedef} olması isteniyor. Parantez nereye konmalıdır?", f"({a} + {b}) × {c}", sec(R, f"({a} + {b}) × {c}", [f"{a} + ({b} × {c})", f"{a} + {b} × ({c})", "Parantez gerekmez"]),
             f"({a} + {b}) × {c} = {a + b} × {c} = {hedef}. Parantez olmadan sonuç {a + b * c} olurdu.")

K2_SABIT = [
 q("İşlem önceliği sıralaması hangisinde doğru verilmiştir?", "Parantez – üs – çarpma/bölme – toplama/çıkarma", ["Toplama – çarpma – parantez – üs", "Üs – parantez – toplama – çarpma", "Çarpma – parantez – üs – toplama"], "Önce parantez içi, sonra üslü ifadeler, sonra soldan sağa çarpma-bölme, en son soldan sağa toplama-çıkarma yapılır."),
 q("5² ifadesinin anlamı hangisidir?", "5 × 5", ["5 × 2", "5 + 5", "2 × 2 × 2 × 2 × 2"], "Bir sayının karesi kendisiyle çarpımıdır: 5² = 5 × 5 = 25."),
]

K[2] = {
 'kolay': uret(K2_SABIT + [k2_basit, k2_parantez, k2_soldan, k2_kare, k2_bolme], 15, tavan=3),
 'zor': uret([k2_bolme, k2_kare, k2_kup, k2_parantez_icinde, k2_problem, k2_basit, k2_parantez], 15),
 'cokzor': uret([k2_karma, k2_parantez_koy, k2_parantez_icinde, k2_problem, k2_kup, k2_karma], 15, tavan=3),
}

# ---------------- K3 Örüntüler ----------------
def k3_sonraki(R):
    a, d = R.randint(1, 20), R.randint(2, 12)
    t = [a + i * d for i in range(4)]
    return q(f"{', '.join(map(str, t))}, … örüntüsünde bir sonraki terim kaçtır?", str(a + 4 * d), sec(R, a + 4 * d, [a + 5 * d, a + 4 * d + 1, t[-1] + d - 1, t[-1] * 2]),
             f"Terimler {ek(d, 'er')} artıyor: {t[-1]} + {d} = {a + 4 * d}.")
def k3_azalan(R):
    a, d = R.randint(60, 120), R.randint(3, 12)
    t = [a - i * d for i in range(4)]
    return q(f"{', '.join(map(str, t))}, … örüntüsünde bir sonraki terim kaçtır?", str(a - 4 * d), sec(R, a - 4 * d, [a - 5 * d, a - 4 * d + 1, t[-1] + d, a - 3 * d - 1]),
             f"Terimler {ek(d, 'er')} azalıyor: {t[-1]} − {d} = {a - 4 * d}.")
def k3_kural(R):
    d = R.randint(2, 9)
    t = [d * i for i in range(1, 5)]
    return q(f"{', '.join(map(str, t))}, … örüntüsünün kuralı hangisidir?", f"terim = {d} × adım sayısı", sec(R, f"terim = {d} × adım sayısı", [f"terim = adım sayısı + {d}", f"terim = {d + 1} × adım sayısı", f"terim = {d} × adım sayısı + 1"]),
             f"1. terim {d}, 2. terim {2 * d}, … Her terim adım sayısının {d} katıdır.")
def k3_n_terim(R):
    d, c = R.randint(2, 9), R.randint(0, 7); n = R.randint(8, 25)
    t = [d * i + c for i in range(1, 5)]
    return q(f"{', '.join(map(str, t))}, … örüntüsünün {n}. terimi kaçtır?", str(d * n + c), sec(R, d * n + c, [d * n, d * (n - 1) + c, d * n + c + d, n + c]),
             f"Kural: terim = {d} × adım sayısı{' + ' + str(c) if c else ''}. {n}. terim: {d} × {n}{' + ' + str(c) if c else ''} = {d * n + c}.")
def k3_kacinci(R):
    d, c = R.randint(2, 9), R.randint(0, 7); n = R.randint(8, 30)
    t = [d * i + c for i in range(1, 5)]
    return q(f"{', '.join(map(str, t))}, … örüntüsünde {d * n + c} kaçıncı terimdir?", str(n), sec(R, n, [n + 1, n - 1, d * n, (d * n + c) // d + 2 if (d * n + c) // d + 2 != n else n + 3]),
             f"Kural: {d} × adım{' + ' + str(c) if c else ''}. {d} × □{' + ' + str(c) if c else ''} = {d * n + c} → □ = {n}.")
def k3_sekil(R):
    a, d = R.randint(3, 6), R.randint(2, 5); n = R.randint(6, 12)
    return q(f"Kibrit çöpleriyle yapılan bir şekil örüntüsünde 1. adımda {a}, 2. adımda {a + d}, 3. adımda {a + 2 * d} kibrit kullanılıyor. {n}. adımda kaç kibrit kullanılır?", str(a + (n - 1) * d), sec(R, a + (n - 1) * d, [a + n * d, a * n, a + (n - 1) * d + 1, d * n]),
             f"Her adımda {d} kibrit ekleniyor. {n}. adım: {a} + ({n} − 1) × {d} = {a + (n - 1) * d}.")
def k3_tekrar(R):
    sekil = R.choice([['▲', '●', '■'], ['★', '♦', '●', '▲'], ['A', 'B', 'B', 'C'], ['🔴', '🔵', '🔵']])
    n = R.randint(10, 40); L = len(sekil)
    dogru = sekil[(n - 1) % L]
    gos = ' '.join(sekil * 2) + ' …'
    return q(f"{gos} biçiminde tekrar eden örüntünün {n}. elemanı hangisidir?", dogru, sec(R, dogru, list(dict.fromkeys(sekil)) + ['◆', '✚']),
             f"Örüntü {L} elemanda bir tekrar ediyor. {n} ÷ {L} işleminde kalan {n % L}{' (kalan 0 ise son eleman)' if n % L == 0 else ''}; bu yüzden {n}. eleman {dogru}.")
def k3_artan_fark(R):
    a = R.randint(1, 5); d = R.randint(1, 3)
    t = [a]
    for i in range(4): t.append(t[-1] + d + i)
    return q(f"{', '.join(map(str, t))}, … örüntüsünde bir sonraki terim kaçtır?", str(t[-1] + d + 4), sec(R, t[-1] + d + 4, [t[-1] + d + 3, t[-1] + d + 5, t[-1] + (t[-1] - t[-2]), t[-1] * 2]),
             f"Ardışık terimler arasındaki farklar {', '.join(str(d + i) for i in range(4))} biçiminde birer artıyor. Sonraki fark {d + 4}: {t[-1]} + {d + 4} = {t[-1] + d + 4}.")
def k3_iki_kat(R):
    a = R.randint(1, 5); k = R.choice([2, 3])
    t = [a * k ** i for i in range(4)]
    return q(f"{', '.join(map(str, t))}, … örüntüsünde bir sonraki terim kaçtır?", str(t[-1] * k), sec(R, t[-1] * k, [t[-1] + (t[-1] - t[-2]), t[-1] * k + 1, t[-1] + k, t[-1] * (k + 1)]),
             f"Her terim bir öncekinin {k} katıdır: {t[-1]} × {k} = {t[-1] * k}.")

K[3] = {
 'kolay': uret([k3_sonraki, k3_azalan, k3_kural, k3_tekrar, k3_sekil, k3_iki_kat], 15, tavan=3),
 'zor': uret([k3_n_terim, k3_sekil, k3_tekrar, k3_artan_fark, k3_kural, k3_iki_kat, k3_azalan], 15),
 'cokzor': uret([k3_kacinci, k3_n_terim, k3_artan_fark, k3_sekil, k3_tekrar, k3_iki_kat], 15, tavan=3),
}

# ---------------- K4 Algoritmalar ----------------
def k4_makine(R):
    k, e, g = R.randint(2, 9), R.randint(1, 20), R.randint(2, 15)
    return q(f"Bir işlem makinesi girilen sayıyı önce {k} ile çarpıp sonra {e} ekliyor. Makineye {g} girilirse çıktı kaç olur?", str(g * k + e), sec(R, g * k + e, [(g + e) * k, g * k, g + k + e, g * k + e + 1]),
             f"Adımlar sırayla uygulanır: {g} × {k} = {g * k}; {g * k} + {e} = {g * k + e}.")
def k4_ters(R):
    k, e, g = R.randint(2, 9), R.randint(1, 20), R.randint(2, 15)
    c = g * k + e
    return q(f"Bir işlem makinesi girilen sayıyı önce {k} ile çarpıp sonra {e} ekliyor. Makineden {c} çıktıysa girilen sayı kaçtır?", str(g), sec(R, g, [(c + e) // k if (c + e) % k == 0 and (c + e) // k != g else g + 1, c - e, c // k if c // k != g else g + 2, g - 1]),
             f"Tersten gidilir: önce {e} çıkarılır ({c} − {e} = {c - e}), sonra {ek(k, 'e')} bölünür ({c - e} ÷ {k} = {g}).")
def k4_tablo(R):
    k, e = R.randint(2, 6), R.randint(0, 9)
    gs = sorted(R.sample(range(1, 12), 4))
    sat = ''.join(f'<tr><td>{g}</td><td>{g * k + e if i < 3 else "?"}</td></tr>' for i, g in enumerate(gs))
    tb = f'<table class="t"><tr><th>Girdi</th><th>Çıktı</th></tr>{sat}</table>'
    return q(tb + "<br>Tablodaki girdi-çıktı ilişkisine göre “?” yerine hangi sayı gelmelidir?", str(gs[3] * k + e), sec(R, gs[3] * k + e, [gs[3] * k, gs[3] + k + e, gs[3] * (k + 1) + e, gs[3] * k + e + k]),
             f"Kural: çıktı = girdi × {k}{' + ' + str(e) if e else ''}. {gs[3]} × {k}{' + ' + str(e) if e else ''} = {gs[3] * k + e}.")
def k4_kural_bul(R):
    k, e = R.randint(2, 6), R.randint(1, 9)
    gs = sorted(R.sample(range(1, 10), 3))
    sat = ''.join(f'<tr><td>{g}</td><td>{g * k + e}</td></tr>' for g in gs)
    tb = f'<table class="t"><tr><th>Girdi</th><th>Çıktı</th></tr>{sat}</table>'
    d = f"Girdiyi {k} ile çarp, {e} ekle"
    return q(tb + "<br>Bu tablodaki kural hangisidir?", d, sec(R, d, [f"Girdiye {k} ekle, {e} ile çarp", f"Girdiyi {k + 1} ile çarp", f"Girdiye {k * gs[0] + e - gs[0]} ekle"]),
             f"Kontrol: {gs[0]} × {k} + {e} = {gs[0] * k + e}; {gs[1]} × {k} + {e} = {gs[1] * k + e}; {gs[2]} × {k} + {e} = {gs[2] * k + e}. Kural her satırda doğrudur.")
def k4_sira(R):
    return q("“Çay demlemek” için yazılan algoritmada adımların doğru sırası hangisidir?<br>1) Demliğe çay koy. 2) Suyu kaynat. 3) Kaynamış suyu demliğe dök. 4) Çayı bardağa koy.", "2 – 1 – 3 – 4", ["1 – 3 – 2 – 4", "4 – 3 – 2 – 1", "3 – 2 – 1 – 4"],
             "Algoritmada adımların sırası önemlidir: önce su kaynatılır, demliğe çay konur, su dökülür ve en son bardağa koyulur.") if R.random() < 2 else None
def k4_iki_makine(R):
    a, b, g = R.randint(2, 9), R.randint(2, 6), R.randint(2, 12)
    return q(f"A makinesi girilen sayıya {a} ekliyor, B makinesi girilen sayıyı {b} ile çarpıyor. {g} sayısı önce A'ya, çıktısı da B'ye giriliyor. Son çıktı kaçtır?", str((g + a) * b), sec(R, (g + a) * b, [g * b + a, g + a + b, (g + a) * b + a, g * a * b]),
             f"A: {g} + {a} = {g + a}. B: {g + a} × {b} = {(g + a) * b}. (Sıra değişseydi {g} × {b} + {a} = {g * b + a} olurdu.)")
def k4_dongu(R):
    b, k, n = R.randint(1, 10), R.randint(2, 9), R.randint(3, 6)
    return q(f"Bir algoritma şöyledir: “Sayı {ek(b, 'den')} başlasın. Sayıya {k} ekle. Bu adımı toplam {n} kez tekrarla.” Algoritma bitince sayı kaç olur?", str(b + k * n), sec(R, b + k * n, [b + k * (n - 1), b * k * n, b + k + n, b + k * (n + 1)]),
             f"{n} kez {k} eklenir: {b} + {n} × {k} = {b + k * n}.")
def k4_karar(R):
    s = R.randint(10, 99)
    d = "ÇİFT" if s % 2 == 0 else "TEK"
    return q(f"Bir algoritma şöyledir: “Bir sayı al. Sayı 2'ye kalansız bölünüyorsa ÇİFT yaz, bölünmüyorsa TEK yaz.” Bu algoritmaya {s} girilirse ne yazılır?", d, sec(R, d, ["TEK" if d == "ÇİFT" else "ÇİFT", "Hiçbir şey yazılmaz", f"{s // 2}"]),
             f"{s} ÷ 2 işleminde kalan {s % 2}; bu yüzden {d} yazılır.")

K[4] = {
 'kolay': uret([k4_makine, k4_sira, k4_karar, k4_dongu, k4_tablo, k4_iki_makine], 15, tavan=3),
 'zor': uret([k4_tablo, k4_ters, k4_iki_makine, k4_dongu, k4_karar, k4_makine, k4_kural_bul], 15),
 'cokzor': uret([k4_kural_bul, k4_ters, k4_iki_makine, k4_tablo, k4_dongu, k3_kacinci], 15, tavan=3),
}

U = {
 'kolay': uret([k1_terazi, k1_degisme, k2_basit, k2_parantez, k2_soldan, k3_sonraki, k3_tekrar, k4_makine, k4_karar, k1_carpim_bilinmeyen], 20),
 'zor': uret([k1_dagilma, k1_bilinmeyen, k2_kare, k2_parantez_icinde, k2_problem, k3_n_terim, k3_sekil, k4_tablo, k4_iki_makine, k4_dongu, k3_artan_fark], 20),
 'cokzor': uret([k1_dagilma_hesap, k1_iki_taraf, k2_karma, k2_parantez_koy, k3_kacinci, k3_artan_fark, k4_kural_bul, k4_ters, k3_n_terim, k2_kup], 20),
}
