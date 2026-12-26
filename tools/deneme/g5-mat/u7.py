# 5. sınıf Matematik · 7. ünite: Veriden Olasılığa · K1 Olasılık spektrumu
K = {}
SPEK = ["İmkânsız", "Az olası", "Eşit şanslı", "Çok olası", "Kesin"]
RENK = ["kırmızı", "mavi", "sarı", "yeşil", "beyaz", "siyah"]

def torba(R, n=None):
    n = n or R.randint(2, 4)
    renk = R.sample(RENK, n)
    while True:
        say = [R.randint(1, 12) for _ in renk]
        if len(set(say)) == n: return renk, say

def yazim(renk, say):
    return ', '.join(f"{s} {r}" for r, s in zip(renk, say))

def k1_olay(R):
    o = R.choice([("Yarın güneşin doğudan doğması", "Kesin"), ("Bir zar atıldığında 7 gelmesi", "İmkânsız"), ("Madenî para atıldığında yazı gelmesi", "Eşit şanslı"), ("Ağustos ayında Antalya'da kar yağması", "Az olası"), ("Kış mevsiminde Erzurum'da kar yağması", "Çok olası"), ("Bir haftanın 8 gün olması", "İmkânsız"), ("Bir zar atıldığında 6'dan küçük ya da 6'ya eşit bir sayı gelmesi", "Kesin"), ("Bir zar atıldığında çift sayı gelmesi", "Eşit şanslı"), ("Rastgele seçilen bir günün pazar olması", "Az olası"), ("Rastgele seçilen bir ayın 31 gün çekmemesi", "Az olası")])
    return q(f"“{o[0]}” olayı olasılık spektrumunda nerede yer alır?", o[1], sec(R, o[1], SPEK),
             "Spektrum: imkânsız – az olası – eşit şanslı – çok olası – kesin. Olayın gerçekleşme şansı değerlendirilir.")
def k1_torba_cok(R):
    renk, say = torba(R); i = say.index(max(say))
    return q(f"Bir torbada {yazim(renk, say)} top vardır. Torbadan bakmadan bir top çekilirse hangi renk topun gelme olasılığı en yüksektir?", renk[i].capitalize(), sec(R, renk[i].capitalize(), [r.capitalize() for r in renk if r != renk[i]] + ["Hepsi eşit"]),
             f"En çok top {renk[i]} renktedir ({say[i]} tane); çekilme olasılığı en yüksek olan odur.")
def k1_torba_az(R):
    renk, say = torba(R, R.randint(3, 4)); i = say.index(min(say))
    return q(f"Bir torbada {yazim(renk, say)} top vardır. Bakmadan çekilen topun hangi renk olma olasılığı en düşüktür?", renk[i].capitalize(), sec(R, renk[i].capitalize(), [r.capitalize() for r in renk if r != renk[i]] + ["Hepsi eşit"]),
             f"En az top {renk[i]} renktedir ({say[i]} tane).")
def k1_torba_imkansiz(R):
    renk, say = torba(R); yok = R.choice([r for r in RENK if r not in renk])
    return q(f"Bir torbada {yazim(renk, say)} top vardır. Torbadan {yok} top çekilmesi olayı için hangisi doğrudur?", "İmkânsızdır.", sec(R, "İmkânsızdır.", ["Kesindir.", "Eşit şanslıdır.", "Çok olasıdır."]),
             f"Torbada {yok} top yoktur; bu yüzden çekilmesi imkânsızdır.")
def k1_torba_kesin(R):
    r = R.choice(RENK); n = R.randint(3, 12)
    return q(f"Bir torbada yalnızca {n} {r} top vardır. Torbadan çekilen topun {r} olması olayı için hangisi doğrudur?", "Kesindir.", sec(R, "Kesindir.", ["İmkânsızdır.", "Eşit şanslıdır.", "Az olasıdır."]),
             f"Torbadaki bütün toplar {r}; çekilen top kesinlikle {r} olur.")
def k1_esit(R):
    r1, r2 = R.sample(RENK, 2); n = R.randint(2, 12)
    return q(f"Bir torbada {n} {r1} ve {n} {r2} top vardır. Çekilen topun {r1} olması olayı için hangisi doğrudur?", "Eşit şanslıdır.", sec(R, "Eşit şanslıdır.", ["Kesindir.", "İmkânsızdır.", "Az olasıdır."]),
             f"İki renkten de {n} tane var; {r1} ve {r2} gelme şansı eşittir.")
def k1_cok_olasi(R):
    r1, r2 = R.sample(RENK, 2); a = R.randint(10, 20); b = R.randint(1, 3)
    return q(f"Bir torbada {a} {r1} ve {b} {r2} top vardır. Çekilen topun {r1} olması olayı spektrumda nerededir?", "Çok olası", sec(R, "Çok olası", SPEK),
             f"{r1.capitalize()} toplar ({a}) {r2} toplardan ({b}) çok daha fazladır; {r1} gelmesi çok olasıdır ama kesin değildir.")
def k1_ekle(R):
    r1, r2 = R.sample(RENK, 2); a, b = R.randint(3, 10), R.randint(2, 9)
    if a <= b: a, b = b + 2, a
    return q(f"Bir torbada {a} {r1} ve {b} {r2} top vardır. {r1.capitalize()} ve {r2} top çekilme olasılıklarının eşit olması için torbaya en az kaç {r2} top eklenmelidir?", str(a - b), sec(R, a - b, [a, b, a + b, a - b + 1]),
             f"{r2.capitalize()} top sayısı {a} olmalıdır: {a} − {b} = {a - b} top eklenmelidir.")
def k1_carkifelek(R):
    n = R.choice([4, 6, 8, 10, 12]); renk = R.sample(RENK[:4], 2)
    k = R.randint(1, n - 1)
    if 2 * k == n: d = "Eşit şanslı"
    elif 4 * k <= n: d = "Az olası"
    elif 4 * k >= 3 * n: d = "Çok olası"
    else: raise Atla()  # ara durumlar spektrumda tartışmalı; sorulmaz
    return q(f"{n} eş dilime ayrılmış bir çarkın {k} dilimi {renk[0]}, {n - k} dilimi {renk[1]} renktedir. Çark çevrildiğinde okun {renk[0]} dilimde durması olayı spektrumda nerede yer alır?", d, sec(R, d, SPEK),
             f"{renk[0].capitalize()} dilim sayısı {k}, {renk[1]} dilim sayısı {n - k}. " + ("Eşit olduğu için eşit şanslıdır." if d == "Eşit şanslı" else ("Dilimlerin çok azı " + renk[0] + " olduğu için az olasıdır." if d == "Az olası" else "Dilimlerin çoğu " + renk[0] + " olduğu için çok olasıdır.")))

def k1_karsilastir(R):
    r1, r2 = R.sample(RENK, 2)
    a1, b1, a2, b2 = R.randint(1, 6), R.randint(1, 6), R.randint(1, 6), R.randint(1, 6)
    from fractions import Fraction as F
    p1, p2 = F(a1, a1 + b1), F(a2, a2 + b2)
    if p1 == p2: raise Atla()
    d = "A torbası" if p1 > p2 else "B torbası"
    return q(f"A torbasında {a1} {r1} ve {b1} {r2}; B torbasında {a2} {r1} ve {b2} {r2} top vardır. {r1.capitalize()} top çekmek isteyen biri hangi torbayı seçmelidir?", d, sec(R, d, ["B torbası" if d == "A torbası" else "A torbası", "Fark etmez", "Hiçbiri"]),
             f"A'da {r1} topların oranı {a1}/{a1 + b1}, B'de {a2}/{a2 + b2}. Oranı büyük olan torba seçilmelidir: {d}. (Yalnızca {r1} top sayısına değil, toplam top sayısına da bakılır.)")
def k1_zar(R):
    o = R.choice([("3'ten büyük bir sayı gelmesi", "Eşit şanslı", "4, 5, 6 → 3 sonuç; 1, 2, 3 → 3 sonuç."), ("1 gelmesi", "Az olası", "6 sonuçtan yalnızca 1'i."), ("1'den büyük bir sayı gelmesi", "Çok olası", "6 sonuçtan 5'i."), ("0 gelmesi", "İmkânsız", "Zarda 0 yoktur."), ("1 ile 6 arasında (1 ve 6 dahil) bir sayı gelmesi", "Kesin", "Bütün sonuçlar bu aralıktadır."), ("tek sayı gelmesi", "Eşit şanslı", "1, 3, 5 tek; 2, 4, 6 çift.")])
    return q(f"Bir zar atıldığında {o[0]} olayı spektrumda nerede yer alır?", o[1], sec(R, o[1], SPEK), f"Zarın 6 yüzü vardır (1-6). {o[2]}")

def k1_sirala(R):
    renk, say = torba(R, 3)
    srt = [renk[i].capitalize() for i in sorted(range(3), key=lambda i: -say[i])]
    d = ' – '.join(srt)
    return q(f"Bir torbada {yazim(renk, say)} top vardır. Renklerin çekilme olasılıklarının çoktan aza sıralanışı hangisidir?", d, sec(R, d, [' – '.join(srt[::-1]), ' – '.join([srt[1], srt[0], srt[2]]), ' – '.join([srt[0], srt[2], srt[1]])]),
             "Torbada hangi renkten daha çok top varsa onun çekilme olasılığı daha yüksektir.")
def k1_deney(R):
    n = R.choice([20, 30, 40, 50]); r1, r2 = R.sample(RENK, 2); k = R.randint(n * 7 // 10, n - 2)
    return q(f"İçinde yalnızca {r1} ve {r2} toplar bulunan bir torbadan, her seferinde top geri atılarak {n} kez çekiliş yapıldı. {k} kez {r1}, {n - k} kez {r2} top geldi. Torba hakkında en uygun tahmin hangisidir?", f"Torbada {r1} top daha fazladır.", sec(R, f"Torbada {r1} top daha fazladır.", [f"Torbada {r2} top daha fazladır.", "Torbada iki renkten eşit sayıda top vardır.", f"Torbada hiç {r2} top yoktur."]),
             f"{r1.capitalize()} top çok daha sık geldiği için torbada {r1} topların daha fazla olduğu tahmin edilir. {r2.capitalize()} top da geldiğine göre torbada {r2} top da vardır.")
def k1_garanti(R):
    r1, r2 = R.sample(RENK, 2); a, b = R.randint(2, 9), R.randint(2, 9)
    return q(f"Bir torbada {a} {r1} ve {b} {r2} top vardır. Bakmadan en az kaç top çekilirse çekilenlerin arasında kesinlikle bir {r1} top bulunur?", str(b + 1), sec(R, b + 1, [b, a + 1, a, a + b]),
             f"En kötü durumda önce {b} {r2} topun hepsi çekilir. Bir top daha çekilince kesinlikle {r1} gelir: {b} + 1 = {b + 1}.")

K_SABIT = [
 q("Bir olayın gerçekleşme şansına ne denir?", "Olasılık", ["Örüntü", "Sıklık", "Algoritma"], "Bir olayın gerçekleşme şansı olasılık ile ifade edilir."),
 q("Gerçekleşmesi mümkün olmayan olaylar spektrumda nerede yer alır?", "İmkânsız", ["Kesin", "Eşit şanslı", "Çok olası"], "Hiçbir zaman gerçekleşmeyecek olaylar imkânsızdır."),
]
K_SABIT_C = [
 qs("Bir torbada 4 kırmızı, 4 mavi ve 2 sarı top vardır. Aşağıdakilerden hangileri doğrudur?<br>I. Kırmızı ve mavi top çekme olasılıkları eşittir.<br>II. Sarı top çekmek imkânsızdır.<br>III. Kırmızı ya da mavi top çekmek, sarı top çekmekten daha olasıdır.", ["I ve III", "I ve II", "II ve III", "Yalnız II"], 0,
    "I: 4 = 4 ✔. II: 2 sarı top olduğu için imkânsız değildir ✘. III: kırmızı ya da mavi 8 top, sarı 2 top ✔."),
]

K[1] = {
 'kolay': uret(K_SABIT + [k1_olay, k1_torba_cok, k1_torba_kesin, k1_torba_imkansiz, k1_esit, k1_zar], 15, tavan=3),
 'zor': uret([k1_torba_az, k1_cok_olasi, k1_zar, k1_olay, k1_sirala, k1_carkifelek, k1_deney, k1_esit], 15),
 'cokzor': uret(K_SABIT_C + [k1_karsilastir, k1_ekle, k1_garanti, k1_carkifelek, k1_deney, k1_sirala], 15),
}
U = {
 'kolay': uret([k1_olay, k1_torba_cok, k1_torba_kesin, k1_torba_imkansiz, k1_esit, k1_zar, k1_cok_olasi, k1_sirala], 20, tavan=3),
 'zor': uret([k1_torba_az, k1_cok_olasi, k1_sirala, k1_deney, k1_carkifelek, k1_ekle, k1_karsilastir, k1_garanti], 20, tavan=3),
 'cokzor': uret([k1_karsilastir, k1_ekle, k1_garanti, k1_carkifelek, k1_deney, k1_sirala, k1_torba_az], 20, tavan=3),
}
