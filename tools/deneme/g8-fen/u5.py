# 8. sınıf Fen Bilimleri · 5. ünite: Basit Makineler
K = {}
F1 = [("Basit makine", "Kuvvetin yönünü, büyüklüğünü ya da uygulama noktasını değiştirerek iş kolaylığı sağlayan araç"), ("Kaldıraç", "Bir destek noktası etrafında dönebilen çubuk"),
      ("Destek noktası", "Kaldıracın etrafında döndüğü nokta"), ("Kuvvet kolu", "Uygulanan kuvvetin destek noktasına uzaklığı"), ("Yük kolu", "Yükün destek noktasına uzaklığı"),
      ("Sabit makara", "Yalnızca kuvvetin yönünü değiştiren, kuvvetten kazanç sağlamayan makara"), ("Hareketli makara", "Yükle birlikte hareket eden, kuvvetten iki kat kazanç sağlayan makara"),
      ("Palanga", "Sabit ve hareketli makaraların birlikte kullanıldığı düzenek"), ("Mekanik avantaj", "Yükün uygulanan kuvvete oranı")]
G1 = {"destek ortada olan kaldıraç": ["Makas", "Tahterevalli", "Pense", "Eşit kollu terazi"], "yük ortada olan kaldıraç": ["El arabası", "Fındık kıracağı", "Gazoz açacağı", "Kayık küreği (suya göre)"],
      "kuvvet ortada olan kaldıraç": ["Cımbız", "Maşa", "Olta kamışı", "İnsan kolunun dirsekten bükülmesi"]}
def kal(R):
    yk, kk = R.randint(1, 6), R.randint(2, 8); Y = R.randint(2, 20) * 10; tip = R.choice(['F', 'Y'])
    Fk = Fr(Y * yk, kk)
    if Fk.denominator != 1 or yk == kk: raise Atla
    Fk = int(Fk)
    if tip == 'F':
        return q(f"Bir kaldıraçta yük kolu {yk} m, kuvvet kolu {kk} m'dir. {Y} N'luk yükü dengelemek için kaç N kuvvet uygulanmalıdır?", f"{Fk} N", sec(R, f"{Fk} N", [f"{Y * kk // yk if Y * kk % yk == 0 else Y + 10} N", f"{Y} N", f"{Fk * 2} N", f"{Fk + 10} N"]), f"F · {kk} = {Y} · {yk} → F = {Fk} N.")
    return q(f"Kuvvet kolu {kk} m, yük kolu {yk} m olan bir kaldıraçta {Fk} N kuvvetle en fazla kaç N'luk yük dengelenebilir?", f"{Y} N", sec(R, f"{Y} N", [f"{Fk} N", f"{Fk * kk} N", f"{Y + 20} N", f"{Y // 2} N"]), f"{Fk} · {kk} = Y · {yk} → Y = {Y} N.")
def mak(R):
    Y = R.randint(2, 30) * 10; n = R.choice([0, 1, 2]); tip = ["yalnızca bir sabit makara", "bir hareketli makara", "iki hareketli makaralı bir palanga (4 ip)"][n]
    Fk = [Y, Y // 2, Y // 4][n]
    if Y % 4 and n == 2: raise Atla
    return q(f"{Y} N'luk bir yük {tip} kullanılarak dengede tutuluyor. Uygulanması gereken kuvvet kaç N'dur? (Makara ağırlıkları ve sürtünme önemsizdir.)", f"{Fk} N", sec(R, f"{Fk} N", [f"{Y} N", f"{Y // 2} N", f"{Y // 4} N" if Y % 4 == 0 else f"{Y * 2} N", f"{Y * 2} N"]), f"Yükü taşıyan ip sayısı {[1, 2, 4][n]} → F = {Fk} N.")
S1 = [("Basit makineler işten kazanç sağlamaz.", True, ""), ("Sabit makara kuvvetten kazanç sağlar.", False, "yalnızca yönü değiştirir"), ("Kuvvet kolu yük kolundan uzunsa kuvvetten kazanç sağlanır.", True, ""),
      ("Hareketli makarada kuvvetten kazanç sağlanırken yoldan kayıp olur.", True, ""), ("Cımbızda kuvvetten kazanç vardır.", False, "kuvvet ortada olduğu için kuvvetten kazanç yoktur"), ("Tahterevalli destek noktası ortada olan bir kaldıraçtır.", True, ""),
      ("El arabasında yük, destek ile kuvvet arasındadır.", True, ""), ("Basit makineler enerjiyi yoktan var eder.", False, "enerji korunur; yalnızca iş kolaylaşır"), ("Kuvvetten kazanç olan basit makinede yoldan kayıp olur.", True, "")]
K[1] = konu(F1, G1, S1, 'km', "Kaldıraçlar ve makaralar", ekstra=["eğik düzlem"], ekk=[kal, mak], ekz=[kal, mak], ekc=[kal, mak],
  gq=("“{x}” hangi tür kaldıraçtır?", "Aşağıdakilerden hangisi {g} örneğidir?", "Aşağıdakilerden hangisi {g} örneği değildir?"))
F2 = [("Eğik düzlem", "Yükü daha az kuvvetle yükseğe çıkarmayı sağlayan eğimli yüzey"), ("Çıkrık", "Kuyudan su çekmede kullanılan, kol ve silindirden oluşan basit makine"), ("Vida", "Eğik düzlemin bir silindir etrafına sarılmış hâli"),
      ("Dişli çark", "Dönme hareketini başka bir çarka ileten, dişleri olan tekerlek"), ("Kasnak", "Kayış ya da zincirle birbirine bağlanarak dönme hareketini ileten tekerlek"), ("Vida adımı", "Vida bir tam tur döndüğünde ilerlediği uzaklık"),
      ("Kama", "İki eğik düzlemin birleşmesiyle oluşan, cisimleri yarmaya yarayan basit makine"), ("Bileşik makine", "Birden fazla basit makinenin bir arada kullanıldığı düzenek")]
G2 = {"eğik düzlem prensibiyle çalışan": ["Rampa", "Vida", "Dağ yollarının virajlı yapılması", "Balta ve bıçak (kama)"], "çıkrık prensibiyle çalışan": ["Kapı kolu", "Tornavida", "Direksiyon", "Kuyu çıkrığı"],
      "dişli ya da kasnak sistemi kullanan": ["Bisiklet zinciri ve dişlileri", "Mekanik saat", "El mikseri", "Matkap"]}
def egik(R):
    G = R.randint(2, 20) * 50; h, l = R.choice([(1, 2), (1, 4), (2, 5), (3, 6), (1, 5), (2, 8)]); Fk = Fr(G * h, l)
    if Fk.denominator != 1: raise Atla
    Fk = int(Fk)
    return q(f"Ağırlığı {G} N olan bir yük, uzunluğu {l} m ve yüksekliği {h} m olan sürtünmesiz eğik düzlemde sabit hızla çıkarılıyor. Uygulanan kuvvet kaç N'dur?", f"{Fk} N", sec(R, f"{Fk} N", [f"{G} N", f"{G * l // h} N", f"{Fk * 2} N", f"{Fk + 50} N"]), f"F · {l} = {G} · {h} → F = {Fk} N.")
def disli(R):
    a, b = R.sample([10, 12, 15, 20, 24, 30, 40, 60], 2); t = R.randint(2, 12)
    v = Fr(a * t, b)
    if v.denominator != 1: raise Atla
    return q(f"Birbirine bağlı iki dişliden {a} dişli olan {t} tur döndüğünde {b} dişli olan kaç tur döner?", str(int(v)), sec(R, str(int(v)), [str(t), str(b * t // a) if b * t % a == 0 else str(t + 2), str(int(v) + 1), str(a * t)]), f"Dişli sayısı × tur sayısı eşittir: {a}·{t} = {b}·n → n = {int(v)}.")
def yon(R):
    n = R.randint(2, 6); ilk = R.choice(['saat yönünde', 'saatin tersi yönünde'])
    son = ilk if n % 2 else ('saatin tersi yönünde' if ilk == 'saat yönünde' else 'saat yönünde')
    if ('yn', n, ilk) in KUL: raise Atla
    KUL.add(('yn', n, ilk))
    return q(f"Yan yana birbirine geçmiş {n} dişliden ilki {ilk} dönüyor. Sonuncu dişli hangi yönde döner?", son.capitalize(), ["Saat yönünde" if son != 'saat yönünde' else "Saatin tersi yönünde", "Dönmez", "Bir saat yönünde bir ters yönde döner"], "Birbirine değen dişliler zıt yönde döner; tek sıradaki dişliler ilkle aynı yönde döner.")
S2 = [("Eğik düzlemin uzunluğu arttıkça uygulanan kuvvet azalır.", True, ""), ("Vida, eğik düzlem prensibiyle çalışır.", True, ""), ("Birbirine değen iki dişli aynı yönde döner.", False, "zıt yönde döner"),
      ("Kayışla bağlı kasnaklar (çapraz değilse) aynı yönde döner.", True, ""), ("Çıkrıkta kol uzunluğu arttıkça kuvvet artar.", False, "kuvvet azalır"), ("Dağ yolları eğik düzlem mantığıyla virajlı yapılır.", True, ""),
      ("Diş sayısı az olan dişli, diş sayısı çok olandan daha çok tur atar.", True, ""), ("Bisiklet bileşik bir makinedir.", True, ""), ("Vida adımı küçüldükçe vidayı döndürmek zorlaşır.", False, "kolaylaşır")]
K[2] = konu(F2, G2, S2, 'ed', "Eğik düzlem, çıkrık, vida, dişli ve kasnak", ekstra=["sabit makara"], ekk=[egik, yon], ekz=[egik, disli, yon], ekc=[disli, egik],
  gq=("“{x}” hangi gruptadır?", "Aşağıdakilerden hangisi {g} bir araçtır?", "Aşağıdakilerden hangisi {g} bir araç değildir?"))
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Basit makineler", ekstra=["elektrik devresi"], ek=[kal, mak, egik, disli],
  UC=[("Bir öğrenci 600 N'luk bir kasayı 1,5 m yüksekliğe çıkarmak için 3 m'lik sürtünmesiz bir rampa kullanıyor. Rampa kullanmanın öğrenciye etkisi nedir?", "300 N kuvvet uygular; daha uzun yol alır ama yapılan iş değişmez.", ["600 N kuvvet uygular; iş azalır.", "150 N kuvvet uygular; iş yarıya iner.", "300 N kuvvet uygular; iş yarıya iner."], "F · 3 = 600 · 1,5 → F = 300 N; basit makineler işten kazanç sağlamaz.")])
