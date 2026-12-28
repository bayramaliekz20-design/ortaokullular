# 8. sınıf Fen Bilimleri · 3. ünite: Basınç
K = {}
F1 = [("Basınç", "Birim yüzeye dik olarak etki eden kuvvet"), ("Pascal (Pa)", "Basıncın birimi; 1 N/m²"), ("Newton (N)", "Kuvvetin birimi"), ("Yüzey alanı", "Katı basıncında kuvvetin etki ettiği alan; arttıkça basınç azalır"),
      ("Ağırlık", "Katının zemine uyguladığı dik kuvvet"), ("Kar ayakkabısı", "Yüzey alanını artırarak karda batmayı önleyen araç"), ("Bıçağın keskin yüzü", "Yüzey alanını azaltarak basıncı artıran yapı"),
      ("Çivinin sivri ucu", "Küçük yüzey alanıyla büyük basınç oluşturarak tahtaya girmeyi kolaylaştıran yapı")]
G1 = {"basıncı artırma örneği": ["Bıçağın bilenmesi", "Çivinin ucunun sivri yapılması", "İğnenin ucunun ince olması", "Kramponların altındaki çiviler"],
      "basıncı azaltma örneği": ["Kar ayakkabısı kullanılması", "Tankların paletli olması", "Kamyonlarda çok sayıda tekerlek bulunması", "Devenin geniş ayak tabanı"]}
def p_hesap(R):
    Fk = R.randint(2, 30) * 10; A = R.choice([1, 2, 4, 5, 10]); tip = R.choice(['P', 'F', 'A'])
    P = Fr(Fk, A)
    if P.denominator != 1: raise Atla
    P = int(P)
    if tip == 'P': return q(f"Ağırlığı {Fk} N olan bir cisim zemine {A} m²'lik yüzeyle temas etmektedir. Cismin zemine uyguladığı basınç kaç Pa'dır?", str(P), sec(R, str(P), [str(Fk * A), str(Fk + A), str(P * 2), str(P // 2) if P % 2 == 0 else str(P + 5)]), f"P = F ÷ A = {Fk} ÷ {A} = {P} Pa.")
    if tip == 'F': return q(f"{A} m²'lik yüzeyle zemine {P} Pa basınç uygulayan cismin ağırlığı kaç N'dur?", str(Fk), sec(R, str(Fk), [str(P), str(P + A), str(Fk * 2), str(Fk // 2) if Fk % 2 == 0 else str(Fk + 10)]), f"F = P × A = {P} · {A} = {Fk} N.")
    return q(f"Ağırlığı {Fk} N olan cisim zemine {P} Pa basınç uyguluyorsa temas yüzeyinin alanı kaç m²dir?", str(A), sec(R, str(A), [str(x) for x in [A + 1, A * 2, Fk * P, A + 3] if x != A]), f"A = F ÷ P = {Fk} ÷ {P} = {A} m².")
def p_tugla(R):
    a, b, c = sorted(R.sample([1, 2, 3, 4, 5], 3)); G = R.randint(2, 9) * 60
    yuz = {f"{a}×{b}": a * b, f"{a}×{c}": a * c, f"{b}×{c}": b * c}
    tip = R.choice(['en büyük', 'en küçük']); k = min(yuz, key=yuz.get) if tip == 'en büyük' else max(yuz, key=yuz.get)
    return q(f"Boyutları {a} br, {b} br ve {c} br olan dikdörtgenler prizması biçimindeki bir tuğla farklı yüzleri üzerine konuyor. Tuğlanın zemine uyguladığı basınç hangi yüzü üzerine konduğunda {tip} olur?", f"{k} br²'lik yüzü", [f"{x} br²'lik yüzü" for x in yuz if x != k] + ["Hepsinde eşittir"], "Ağırlık değişmez; yüzey alanı küçüldükçe basınç artar.")
S1 = [("Katı basıncı kuvvet arttıkça artar.", True, ""), ("Katı basıncı yüzey alanı arttıkça artar.", False, "yüzey alanı arttıkça azalır"), ("Basıncın birimi pascaldır.", True, ""),
      ("Aynı tuğla hangi yüzü üzerine konursa konsun zemine aynı basıncı uygular.", False, "yüzey alanına göre basınç değişir"), ("Kar ayakkabısı basıncı azaltmak için kullanılır.", True, ""),
      ("Sivri uçlu çiviler küçük alan sayesinde büyük basınç uygular.", True, ""), ("Katının zemine uyguladığı kuvvet ağırlığıdır.", True, ""), ("Tankların paletli olması basıncı artırmak içindir.", False, "basıncı azaltmak içindir"),
      ("1 Pa = 1 N/m²'dir.", True, "")]
K[1] = konu(F1, G1, S1, 'kb', "Katı basıncı", ekstra=["sıvı basıncı örneği", "gaz basıncı örneği"], ekk=[p_hesap], ekz=[p_hesap, p_tugla], ekc=[p_tugla, p_hesap],
  gq=("“{x}” hangisine örnektir?", "Aşağıdakilerden hangisi bir {g}dir?", "Aşağıdakilerden hangisi bir {g} değildir?"))
F2 = [("Sıvı basıncı", "Sıvının ağırlığı nedeniyle kabın tabanına ve çeperlerine uyguladığı basınç"), ("Açık hava basıncı", "Atmosferdeki havanın ağırlığından kaynaklanan basınç"),
      ("Barometre", "Açık hava basıncını ölçen araç"), ("Torricelli", "Açık hava basıncını cıva deneyiyle ilk ölçen bilim insanı"), ("Pascal prensibi", "Kapalı kaptaki sıvıya uygulanan basıncın her yöne aynen iletilmesi"),
      ("Bileşik kaplar", "Tabanları birbirine bağlı kaplarda sıvının her kolda aynı seviyede durması"), ("Su cenderesi (hidrolik pres)", "Pascal prensibiyle küçük kuvvetle büyük yük kaldıran düzenek"),
      ("Manometre", "Kapalı kaplardaki gaz basıncını ölçen araç"), ("Sıvı yoğunluğu", "Derinlikle birlikte sıvı basıncını belirleyen özellik; arttıkça basınç artar")]
G2 = {"sıvı basıncıyla ilgili": ["Barajların tabana doğru kalınlaştırılması", "Dalgıçların derine indikçe özel giysi giymesi", "Su kulelerinin yüksek yerlere kurulması", "Serum şişesinin hastadan yükseğe asılması"],
      "gaz (açık hava) basıncıyla ilgili": ["Pipetle meyve suyu içilmesi", "Vantuzun cama yapışması", "Yükseğe çıkıldıkça kulakların tıkanması", "Dağda suyun daha düşük sıcaklıkta kaynaması"],
      "Pascal prensibiyle ilgili": ["Araçların hidrolik fren sistemi", "Berber koltuğunun pedalla yükseltilmesi", "Hidrolik kriko ile araba kaldırılması", "İş makinelerinin hidrolik kolları"]}
DER = [("Su dolu bir şişenin yan yüzüne farklı yüksekliklerde delikler açılıyor. Su en uzağa hangi delikten fışkırır?", "En alttaki delikten", ["En üstteki delikten", "Ortadaki delikten", "Hepsinden aynı uzaklığa"], "Derinlik arttıkça sıvı basıncı artar."),
       ("Aynı derinlikte, deniz suyu mu yoksa saf su mu daha büyük basınç uygular?", "Deniz suyu", ["Saf su", "İkisi eşit", "Derinliğe bağlı değildir"], "Deniz suyunun yoğunluğu daha büyüktür."),
       ("Sıvı basıncı aşağıdakilerden hangisine bağlı değildir?", "Kabın şekline", ["Sıvının derinliğine", "Sıvının yoğunluğuna", "Yer çekimine"], "Sıvı basıncı kabın şekline bağlı değildir.")]
S2 = [("Sıvı basıncı derinlik arttıkça artar.", True, ""), ("Sıvı basıncı kabın şekline bağlıdır.", False, "bağlı değildir"), ("Deniz seviyesinden yükseldikçe açık hava basıncı azalır.", True, ""),
      ("Sıvılar basıncı her yöne iletir.", True, ""), ("Gazlar yalnızca bulundukları kabın tabanına basınç uygular.", False, "her yöne basınç uygular"), ("Açık hava basıncını barometre ölçer.", True, ""),
      ("Aynı derinlikte yoğunluğu büyük olan sıvının basıncı daha büyüktür.", True, ""), ("Dağın tepesinde su 100 °C'nin üzerinde kaynar.", False, "basınç azaldığı için daha düşük sıcaklıkta kaynar"),
      ("Barajların tabanı, alttaki sıvı basıncı büyük olduğu için kalın yapılır.", True, ""), ("Bileşik kaplarda sıvı seviyesi kabın şekline göre farklı olur.", False, "her kolda aynı seviyededir")]
K[2] = konu(F2, G2, S2, 'sb', "Sıvı ve gaz basıncı", ekstra=["katı basıncıyla ilgili"], KZ=DER[:1], KC=DER[1:],
  gq=("“{x}” hangisiyle açıklanır?", "Aşağıdakilerden hangisi {g} bir durumdur?", "Aşağıdakilerden hangisi {g} bir durum değildir?"))
SU = S1 + S2 + [("Basınç yalnızca katılar için tanımlanır.", False, "sıvı ve gazlar da basınç uygular"), ("Hidrolik fren sistemi Pascal prensibine göre çalışır.", True, "")]
U = unite([(F1, G1), (F2, G2)], SU, "Basınç", ekstra=["ısı iletimiyle ilgili"], ek=[p_hesap, p_tugla],
  UC=[("Bir kum havuzunda, ağırlıkları eşit iki öğrenciden biri spor ayakkabıyla, diğeri kar ayakkabısıyla duruyor. Hangisi kuma daha az batar ve neden?", "Kar ayakkabılı öğrenci; yüzey alanı büyük olduğu için basınç azdır.", ["Spor ayakkabılı öğrenci; yüzey alanı küçüktür.", "İkisi eşit batar; ağırlıkları eşittir.", "Kar ayakkabılı öğrenci; ağırlığı azalmıştır."], "Ağırlık aynı, yüzey alanı büyükse basınç küçüktür.")])
