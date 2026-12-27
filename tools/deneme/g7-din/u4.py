# 7. sınıf Din Kültürü · 4. ünite: Peygamber Olarak Hz. Muhammed
# K1 Peygamberlik ve Mekke dönemi · K2 Medine dönemi
K = {}

# ---------------- K1 ----------------
IM = [("Hz. Hatice", "İlk iman eden kadın"), ("Hz. Ebû Bekir", "İlk iman eden yetişkin erkek"), ("Hz. Ali", "İlk iman eden çocuk"), ("Zeyd bin Hârise", "İlk iman eden azatlı köle")]
MK = ["İlk vahyin gelmesi (610)", "Gizli davet dönemi", "Açık davete geçilmesi", "Habeşistan'a hicret", "Boykot yılları", "Hüzün Yılı", "Taif yolculuğu", "İsra ve Miraç"]
MO = [("Hira mağarası", "Peygamberimizin tefekkür ederken ilk vahyi aldığı yer"), ("Hüzün Yılı", "Hz. Hatice ile Ebû Tâlib'in vefat ettiği yıl"), ("Habeşistan hicreti", "Baskılardan kurtulmak için bazı Müslümanların Habeşistan'a göç etmesi"),
      ("İsra ve Miraç", "Beş vakit namazın farz kılındığı olay"), ("Taif yolculuğu", "Peygamberimizin taşlandığı hâlde beddua etmediği yolculuk"), ("Boykot", "Müşriklerin Müslümanlarla alışverişi ve evlenmeyi yasaklaması")]
DM = {"Mekke dönemi olayı": ["İlk vahyin gelmesi", "Gizli davet", "Habeşistan'a hicret", "Boykot yılları", "Taif yolculuğu", "İsra ve Miraç"],
      "Medine dönemi olayı": ["Mescid-i Nebevi'nin yapılması", "Muhacir-ensar kardeşliği", "Bedir Savaşı", "Hudeybiye Antlaşması", "Suffa'nın kurulması", "Veda Hutbesi"]}
S1 = [("Hz. Muhammed 40 yaşında peygamber oldu.", True, ""), ("İlk vahiy Alak suresinin ilk beş ayetidir.", True, ""), ("İlk vahyin ilk emri “Oku!”dur.", True, ""),
      ("İlk iman eden kadın Hz. Aişe'dir.", False, "Hz. Hatice'dir"), ("İlk üç yıl davet gizli yapıldı.", True, ""), ("Beş vakit namaz Hicret'ten sonra Bedir'de farz kılındı.", False, "Miraç'ta farz kılındı"),
      ("Peygamberimiz Taif'te taşlandığı hâlde beddua etmedi.", True, ""), ("İlk vahiy Sevr mağarasında geldi.", False, "Hira mağarasında geldi"), ("Hüzün Yılı'nda Hz. Hatice ve Ebû Tâlib vefat etti.", True, ""), ("İlk iman eden çocuk Hz. Ali'dir.", True, ""), ("Davet ilk günden itibaren açıkça yapıldı.", False, "ilk üç yıl gizli yapıldı"), ("Habeşistan'a hicret Medine döneminde oldu.", False, "Mekke döneminde oldu"), ("İlk iman eden yetişkin erkek Zeyd bin Hârise'dir.", False, "Hz. Ebû Bekir'dir")]
K1_K = L([("Hz. Muhammed'e ilk vahiy nerede gelmiştir?", "Hira mağarasında", ["Sevr mağarasında", "Kâbe'de", "Medine'de"], "İlk vahiy Hira mağarasında geldi.")])
K1_C = L([("Peygamberimizin Taif'te taşlanmasına rağmen “Allah'ım, kavmime hidayet ver; çünkü onlar bilmiyorlar.” diye dua etmesi O'nun hangi özelliğini en iyi gösterir?", "Merhametli ve affedici olmasını", ["Öfkeli olmasını", "İntikam almayı sevmesini", "Davetten vazgeçmesini"], "Beddua yerine dua etmesi merhametini gösterir."),
          ("İlk vahyin “Oku!” emriyle başlaması İslam'ın hangi konuya verdiği önemi gösterir?", "İlim ve öğrenmeye", ["Ticarete", "Savaşa", "Zenginliğe"], "İlk emir okumadır; İslam ilme önem verir.")])
K[1] = {
 'kolay': uret(K1_K + [gs(DM, "“{x}” hangisidir?", 'dm', ekstra=["Hz. Musa dönemi olayı", "Osmanlı dönemi olayı"]), tn(IM, "“{t}” kimdir?", 'im'), tn(MO, "“{t}” hangi olay ya da kavramla ilgilidir?", 'mo', bol=(0, 3)), dogru_s(S1, DS("Mekke dönemi"))], 15, tavan=5),
 'zor': uret([sira_s(MK, "Mekke dönemi olayları"), kv(IM, "“{k}” hakkında hangisi doğrudur?", 'imk'), kv(MO, "“{k}” ile ilgili doğru açıklama hangisidir?", 'mok'), dogru_s(S1, YS("Mekke dönemi"), yanlis=True), oncul_s(S1, 3)], 15, tavan=3),
 'cokzor': uret(K1_C + [sira_s(MK, "Mekke dönemi olayları"), oncul_s(S1, 4), tn(MO, "“{t}” Bu bilgi hangi olaya aittir?", 'mo2', bol=(3, None)), gh(DM, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='dmd'), dogru_s(S1, YS("Peygamberlik ve Mekke dönemi"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 ----------------
OL = [(622, "Hicret"), (624, "Bedir Savaşı"), (625, "Uhud Savaşı"), (627, "Hendek Savaşı"), (628, "Hudeybiye Antlaşması"), (630, "Mekke'nin fethi"), (632, "Veda Haccı ve Veda Hutbesi")]
MD = [("Hicret", "Müslümanların Mekke'den Medine'ye göç etmesi"), ("Muhacir", "Mekke'den Medine'ye göç eden Müslümanlar"), ("Ensar", "Göç edenlere kucak açan Medineli Müslümanlar"),
      ("Mescid-i Nebevi", "Medine'de yapılan ilk mescit ve toplum merkezi"), ("Suffa", "Mescid-i Nebevi'nin yanında kurulan eğitim yeri"), ("Hudeybiye Antlaşması", "628'de Mekkeli müşriklerle yapılan barış antlaşması"),
      ("Veda Hutbesi", "Can, mal ve namus dokunulmazlığının vurgulandığı son büyük konuşma")]
VH = {"Veda Hutbesi'nde vurgulanan ilke": ["Can, mal ve namus dokunulmazlığı", "Kadın haklarına saygı", "İnsanların eşitliği", "Faizin yasaklanması", "Emanete riayet"],
      "Veda Hutbesi'yle bağdaşmayan düşünce": ["Irkın üstünlük sebebi olması", "Zenginin fakirden üstün olması", "Kadınların haklarının yok sayılması", "Kan davasının sürdürülmesi"]}
NS = [("Nasr suresi Kur'an'ın 110. suresidir.", True, ""), ("Nasr suresi Medine'de inmiştir.", True, ""), ("Nasr suresi başarıda şükretmeyi ve tövbeyi öğütler.", True, ""), ("Nasr suresi 6 ayettir.", False, "3 ayettir")]
S2 = [("Hicret 622 yılında gerçekleşti.", True, ""), ("Hicri takvim Hicret olayıyla başlar.", True, ""), ("Medineli Müslümanlara muhacir denir.", False, "ensar denir"), ("Muhacir ve ensar arasında kardeşlik kuruldu.", True, ""),
      ("Bedir Savaşı Mekke'nin fethinden sonra yapıldı.", False, "624'te, fetihten önce"), ("Suffa bir eğitim kurumuydu.", True, ""), ("Veda Hutbesi'nde insanların eşit olduğu vurgulandı.", True, ""),
      ("Mekke 630'da fethedildi.", True, ""), ("Hudeybiye bir savaşın adıdır.", False, "bir barış antlaşmasıdır")] + NS
K2_K = L([("Mekke'den Medine'ye göç eden Müslümanlara ne ad verilir?", "Muhacir", ["Ensar", "Sahabe", "Tabiin"], "Göç edenler muhacir; kucak açanlar ensardır.")])
K2_C = L([("Medine'ye gelen muhacirlerin evlerini ve mallarını ensarla paylaşması hangi değerin örneğidir?", "Kardeşlik ve yardımlaşma", ["Rekabet", "Bencillik", "Gösteriş"], "Muhacir-ensar kardeşliği yardımlaşmanın örneğidir."),
          ("“Ey insanlar! Rabbiniz birdir, babanız birdir. Arabın Arap olmayana, Arap olmayanın Araba üstünlüğü yoktur; üstünlük ancak takvadadır.” Veda Hutbesi'ndeki bu sözler hangi ilkeyi vurgular?", "İnsanların eşitliği", ["Faizin yasaklanması", "Kadın haklarına saygı", "Emanetlere riayet"], "Irk üstünlük sebebi değildir; insanlar eşittir.")])
K[2] = {
 'kolay': uret(K2_K + [tn(MD, "“{t}” hangi kavramla ifade edilir?", 'md', bol=(0, 4)), gs(VH, "“{x}” hangisine örnektir?", ekstra=["Mekke döneminde inen ilk ayet", "Hac ibadetinin farzı"]), dogru_s(S2, DS("Medine dönemi"))], 15, tavan=5),
 'zor': uret([kron_s(OL), kv(MD, "“{k}” nedir?", 'mdk'), gh(VH, "Aşağıdakilerden hangisi “{g}” örneğidir?"), dogru_s(S2, YS("Medine dönemi"), yanlis=True), oncul_s(S2, 3)], 15, tavan=3),
 'cokzor': uret(K2_C + [kron_s(OL), oncul_s(S2, 4), gh(VH, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True, ad='vhd'), tn(MD, "“{t}” Bu açıklama hangisine aittir?", 'md2', bol=(4, None)), dogru_s(NS, "Nasr suresiyle ilgili hangisi doğrudur?")], 15, tavan=4),
}

SU = S1 + S2 + [("Hendek Savaşı 627'de yapıldı.", True, ""), ("Peygamberimiz 632'de vefat etti.", True, ""), ("Uhud Savaşı Hicret'ten önce yapıldı.", False, "625'te, Hicret'ten sonra")]
U = {
 'kolay': uret([tn(IM, "Açıklama: “{t}”<br>Bu açıklama kime aittir?", 'imU'), tn(MD, "Tanım: “{t}”<br>Bu tanım hangisine aittir?", 'mdU'), tn(MO, "Açıklama: “{t}”<br>Bu açıklama hangisine aittir?", 'moU'), gs(VH, "“{x}” hangisidir?", 'vhU', ekstra=["Mekke döneminde inen ilk ayet", "Hac ibadetinin farzı"]), dogru_s(SU, DS("Hz. Muhammed'in hayatı"))], 20, tavan=4),
 'zor': uret([kron_s(OL, 'krU'), sira_s(MK, "Mekke dönemi olayları", 'sqU'), kv(MD, "“{k}” kavramı neyi ifade eder?", 'mdkU'), kv(MO, "“{k}” hakkında doğru bilgi hangisidir?", 'mokU'), gh(VH, "Hangisi “{g}”?", ad='vhUg'), oncul_s(SU, 3)], 20, tavan=4),
 'cokzor': uret([kron_s(OL, 'krU'), sira_s(MK, "Mekke dönemi olayları", 'sqU'), oncul_s(SU, 4, "Hz. Muhammed'in hayatıyla ilgili verilenlerden hangileri doğrudur?"), dogru_s(SU, YS("Hz. Muhammed'in hayatı"), yanlis=True), gh(VH, "Hangisi “{g}” değildir?", degil=True, ad='vhUd')], 20, tavan=5),
}
