# 8. sınıf Türkçe · 7. ünite: Doğa ve Evren
# K1 Geçiş ve bağlantı ifadeleri · K2 Anlatım bozuklukları
K = {}

# ---------------- K1 ----------------
GI = {"Karşıtlık": ["ama", "fakat", "oysaki", "buna rağmen", "öte yandan", "ancak"], "Açıklama": ["başka bir deyişle", "yani", "diğer bir ifadeyle"], "Örnekleme": ["örneğin", "söz gelimi", "mesela"],
      "Sonuç": ["bu yüzden", "sonuç olarak", "dolayısıyla", "bu nedenle"], "Ekleme": ["ayrıca", "üstelik", "bunun yanı sıra"], "Özetleme": ["kısacası", "özetle", "sözün kısası"], "Sıralama": ["ilk olarak", "ardından", "son olarak"]}
BO = [("Ormanlar dünyanın akciğerleridir. ___ her yıl binlerce hektar orman yok oluyor.", "Buna rağmen", ["Örneğin", "Üstelik", "Kısacası"], "Karşıtlık"),
      ("Arılar polen taşıyarak bitkilerin çoğalmasını sağlar. ___ arılar olmadan pek çok meyve yetişmez.", "Bu yüzden", ["Oysaki", "Örneğin", "İlk olarak"], "Sonuç"),
      ("Bazı hayvanlar kış uykusuna yatar. ___ ayılar ve kirpiler kışı uyuyarak geçirir.", "Örneğin", ["Buna rağmen", "Kısacası", "Oysaki"], "Örnekleme"),
      ("Güneş enerjisi temiz bir kaynaktır. ___ tükenme tehlikesi de yoktur.", "Üstelik", ["Oysaki", "Örneğin", "Bu yüzden"], "Ekleme"),
      ("Fotosentez, bitkilerin besin üretmesidir; ___ bitkiler güneş ışığını kullanarak kendi besinlerini yapar.", "başka bir deyişle", ["buna rağmen", "örneğin", "son olarak"], "Açıklama"),
      ("Dünya'nın atmosferi bizi zararlı ışınlardan korur, sıcaklığı dengeler ve solunum için gerekli gazları sağlar. ___ atmosfer, yaşamın vazgeçilmez koşuludur.", "Kısacası", ["Örneğin", "Oysaki", "İlk olarak"], "Özetleme"),
      ("Fidan dikerken ___ çukur kazılır, ardından fidan yerleştirilir, son olarak can suyu verilir.", "ilk olarak", ["üstelik", "oysaki", "kısacası"], "Sıralama"),
      ("Mars'ta su izlerine rastlandı. ___ orada yaşam olduğuna dair kesin bir kanıt bulunamadı.", "Ancak", ["Üstelik", "Örneğin", "Dolayısıyla"], "Karşıtlık"),
      ("Plastikler doğada yüzlerce yılda çözünür. ___ plastik kullanımını azaltmalıyız.", "Bu nedenle", ["Örneğin", "Oysaki", "Bunun yanı sıra"], "Sonuç"),
      ("Gezegenler Güneş'in çevresinde döner. ___ Dünya bir turunu yaklaşık 365 günde tamamlar.", "Söz gelimi", ["Buna rağmen", "Sözün kısası", "Ama"], "Örnekleme"),
      ("Su döngüsü buharlaşmayla başlar, yoğuşmayla devam eder. ___ yağış olarak yeryüzüne döner.", "Son olarak", ["Oysaki", "Örneğin", "Yani"], "Sıralama"),
      ("Kuraklık tarımı olumsuz etkiler. ___ ürün verimi düşer, gıda fiyatları artar.", "Dolayısıyla", ["Oysaki", "Örneğin", "Kısacası"], "Sonuç"),
      ("Bazı bitkiler çok az suyla yaşayabilir. ___ kaktüsler çölde aylarca yağmursuz kalabilir.", "Mesela", ["Buna rağmen", "Bu yüzden", "Son olarak"], "Örnekleme"),
      ("Yıldızlar uzaktan küçük görünür. ___ birçoğu Güneş'ten kat kat büyüktür.", "Oysaki", ["Üstelik", "Örneğin", "Bu yüzden"], "Karşıtlık"),
      ("Rüzgâr enerjisi temizdir. ___ kurulum maliyeti de her geçen yıl düşmektedir.", "Bunun yanı sıra", ["Oysaki", "Örneğin", "Kısacası"], "Ekleme"),
      ("Ekosistem, canlıların ve çevrelerinin oluşturduğu bütündür; ___ canlılar ve yaşadıkları ortam birbirine bağlıdır.", "yani", ["buna rağmen", "mesela", "ilk olarak"], "Açıklama"),
      ("Ormanlar oksijen üretir, toprağı korur, canlılara yuva olur. ___ ormanlar olmadan yaşam düşünülemez.", "Sözün kısası", ["Örneğin", "Ancak", "Ardından"], "Özetleme"),
      ("Deprem bölgesinde yaşıyoruz. ___ binalarımızı sağlam yapmak zorundayız.", "Dolayısıyla", ["Oysaki", "Mesela", "Ayrıca"], "Sonuç")]
BOK = ["Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?", "Bu cümlelerdeki boşluğa en uygun ifade hangisidir?", "Boşluğa hangi bağlantı ifadesi gelirse anlam bütünlüğü sağlanır?", "Cümleler arasındaki ilişkiye göre boşluğu hangisi doldurur?"]
BOK2 = ["Boşluğa gelecek ifade cümleler arasında hangi anlam ilişkisini kurar?", "Boşluğa uygun ifade yerleştirildiğinde cümleler arasında hangi ilişki oluşur?", "Boşluğu dolduran ifade hangi işlevi üstlenir?", "Bu iki cümleyi bağlayacak ifadenin anlam ilişkisi hangisidir?"]
def bof(i):
  def bo_s(R):
    c = R.choice(_bos(BO, lambda x: ('bo', i, x[0]))); KUL.add(('bo', i, c[0]))
    return q(f"“{c[0]}”<br>{BOK[i]}", c[1], c[2], f"İki cümle arasında {c[3].lower()} ilişkisi vardır.")
  return bo_s
def bo2f(i):
  def bo2_s(R):
    c = R.choice(_bos(BO, lambda x: ('bo2', i, x[0]))); KUL.add(('bo2', i, c[0]))
    return q(f"“{c[0]}”<br>{BOK2[i]}", c[3], sec(R, c[3], [k for k in GI if k != c[3]]), f"Boşluğa “{c[1]}” gelir; {c[3].lower()} bildirir.")
  return bo2_s
S1 = [("“Bu yüzden” sonuç bildirir.", True, ""), ("“Örneğin” karşıtlık bildirir.", False, "örnekleme bildirir"), ("“Üstelik” ekleme bildirir.", True, ""), ("“Oysaki” karşıtlık bildirir.", True, ""),
      ("“Kısacası” özetleme için kullanılır.", True, ""), ("“Bu yüzden” karşıtlık bildirir.", False, "sonuç bildirir"), ("Geçiş ifadeleri metnin akışını sağlar.", True, ""), ("“Yani” açıklama bildirir.", True, ""),
      ("“İlk olarak, ardından, son olarak” ekleme bildirir.", False, "sıralama bildirir"), ("Boşluk doldurulurken önceki ve sonraki cümlenin ilişkisine bakılır.", True, ""), ("“Ama” ile “fakat” farklı anlam ilişkisi kurar.", False, "ikisi de karşıtlık bildirir"),
      ("“Dolayısıyla” özetleme bildirir.", False, "sonuç bildirir")]
K[1] = {
 'kolay': uret([grup_s(GI, "“{x}” ifadesi hangi anlam ilişkisini kurar?"), bof(0), dogru_s(S1, DS("Geçiş ve bağlantı ifadeleri"))], 15, tavan=6),
 'zor': uret([bof(1), bo2f(0), grup_hangi_s(GI, "Aşağıdakilerden hangisi {g} bildiren bir ifadedir?"), dogru_s(S1, YS("Geçiş ve bağlantı ifadeleri"), yanlis=True), oncul_s(S1)], 15, tavan=3),
 'cokzor': uret([bo2f(1), bof(2), grup_hangi_s(GI, "Aşağıdakilerden hangisi {g} bildirmez?", degil=True), oncul_s(S1, 4), dogru_s(S1, YS("Bağlantı ifadeleri"), yanlis=True)], 15, tavan=4),
}

# ---------------- K2 Anlatım bozuklukları ----------------
AB = [("Ben ve kardeşim parka gittiler.", "Özne-yüklem uyumsuzluğu"), ("Sen ve ben bu işi başaracaksınız.", "Özne-yüklem uyumsuzluğu"), ("Ali ile ben sinemaya gittiniz.", "Özne-yüklem uyumsuzluğu"),
      ("Şehrimiz güzeldir ve çok seviyorum.", "Nesne eksikliği"), ("Doğayı koruyalım, zarar vermeyelim.", "Dolaylı tümleç eksikliği"), ("Bu kitabı okudum, çok beğendim ve herkese tavsiye ederim; yazarına da hayranım ve okumanızı.", "Yüklem eksikliği"),
      ("Bu olayı ben değil, o anlattı.", "Yüklem eksikliği"), ("Öğretmenler ve öğrencilere teşekkür ederim.", "Ek eksikliği"), ("Annem ve babama hediye aldım.", "Ek eksikliği"),
      ("Toplantıya katıldı ve kararlar alındı.", "Çatı uyuşmazlığı"), ("Proje hazırlandı ve sunduk.", "Çatı uyuşmazlığı"),
      ("Bu konuda kesinlikle eminim.", "Gereksiz sözcük"), ("Aldığı kitabı geri iade etti.", "Gereksiz sözcük"), ("Toplantıya yaklaşık elli kadar kişi katıldı.", "Gereksiz sözcük"), ("Sonunda en nihayet geldi.", "Gereksiz sözcük"),
      ("Bu fiyatlar çok ucuz.", "Yanlış anlamda sözcük"), ("Bu sorunu çözmek için bütün imkânsızlıkları kullandık.", "Yanlış anlamda sözcük"), ("Hasta giderek iyileşiyor, durumu her geçen gün kötüleşiyor.", "Mantık hatası"),
      ("Kesinlikle gelecek, belki de gelmez.", "Mantık hatası"), ("Hiç kimseyle konuşmadan herkesle sohbet etti.", "Mantık hatası")]
AB_K = ["Özne-yüklem uyumsuzluğu", "Nesne eksikliği", "Dolaylı tümleç eksikliği", "Yüklem eksikliği", "Ek eksikliği", "Çatı uyuşmazlığı", "Gereksiz sözcük", "Yanlış anlamda sözcük", "Mantık hatası"]
DUZ = [("Ben ve kardeşim parka gittiler.", "Ben ve kardeşim parka gittik."), ("Şehrimiz güzeldir ve çok seviyorum.", "Şehrimiz güzeldir ve onu çok seviyorum."), ("Öğretmenler ve öğrencilere teşekkür ederim.", "Öğretmenlere ve öğrencilere teşekkür ederim."),
       ("Toplantıya katıldı ve kararlar alındı.", "Toplantıya katıldı ve kararlar aldı."), ("Aldığı kitabı geri iade etti.", "Aldığı kitabı iade etti."), ("Bu fiyatlar çok ucuz.", "Bu fiyatlar çok düşük."),
       ("Toplantıya yaklaşık elli kadar kişi katıldı.", "Toplantıya yaklaşık elli kişi katıldı."), ("Doğayı koruyalım, zarar vermeyelim.", "Doğayı koruyalım, ona zarar vermeyelim.")]
S2 = [("“Yaklaşık” ile “kadar” birlikte kullanılmaz.", True, ""), ("“Fiyat ucuz” kullanımı doğrudur.", False, "fiyat düşük, ürün ucuz olur"), ("Ortak kullanılan ögede ek uyuşmazlığı anlatım bozukluğuna yol açar.", True, ""),
      ("“Geri iade etmek” sözünde gereksiz sözcük vardır.", True, ""), ("Etken ve edilgen fiillerin ortak özneye bağlanması anlatım bozukluğu oluşturmaz.", False, "çatı uyuşmazlığı oluşturur"), ("Birinci ve üçüncü tekil kişi özne olunca yüklem birinci çoğul kişi olur.", True, ""),
      ("Anlamca çelişen ifadeler mantık hatasıdır.", True, ""), ("“Kesinlikle eminim” doğru bir kullanımdır.", False, "kesinlik iki kez söylenmiştir"), ("Yazım yanlışları anlatım bozukluğudur.", False, "yazım yanlışı ayrı bir konudur"),
      ("Cümleden çıkarıldığında anlam daralmayan sözcük gereksizdir.", True, ""), ("Anlatım bozukluğu yalnızca anlam kaynaklı olur.", False, "dil bilgisi kaynaklı da olur"), ("“Annem ve babama” kullanımında ek eksikliği vardır.", True, "")]
K2_K = L([("Aşağıdaki cümlelerin hangisinde anlatım bozukluğu vardır?", "Konuyu yaklaşık on dakika kadar anlattı.", ["Konuyu yaklaşık on dakika anlattı.", "Konuyu on dakika kadar anlattı.", "Konuyu tam on dakikada anlattı."], "“yaklaşık” ve “kadar” aynı anlamı taşır.")])
K2_C = L([("“Bu kitabı yazarken hem çok emek harcadı hem de okurlar tarafından çok sevildi.” cümlesindeki anlatım bozukluğu nasıl giderilir?", "“okurlar tarafından çok sevildi” yerine “okurların sevgisini kazandı” denmelidir.", ["“çok” sözcüğü çıkarılmalıdır.", "“hem” sözcüğü çıkarılmalıdır.", "“yazarken” yerine “yazdı” denmelidir."], "Etken ve edilgen yüklemler aynı özneye bağlanmış: çatı uyuşmazlığı."),
          ("I. Bu yıl ağaç dikme kampanyasına iki yüz kişi katıldı.<br>II. Kampanyaya katılanların çoğu öğrencilerdi.<br>III. Fidanlar sulandı ve korumaya aldık.<br>IV. Herkese teşekkür ederiz.<br>Numaralı cümlelerin hangisinde anlatım bozukluğu vardır?", "III", ["I", "II", "IV"], "Edilgen “sulandı” ile etken “aldık” aynı yapıda: çatı uyuşmazlığı; ayrıca nesne eksikliği.")])
K[2] = {
 'kolay': uret(K2_K + [tur_s(AB, ["“{x}” cümlesindeki anlatım bozukluğunun nedeni nedir?"], AB_K, ad='ab'), kv(DUZ, "“{k}” cümlesinin doğru biçimi hangisidir?", 'duz', bol=(0, 4)), dogru_s(S2, DS("Anlatım bozuklukları"))], 15, tavan=5),
 'zor': uret([tur_s(AB, ["“{x}” cümlesinde hangi tür anlatım bozukluğu vardır?"], AB_K, ad='ab2'), bul_s(AB, ["Aşağıdaki cümlelerin hangisindeki anlatım bozukluğu {k} kaynaklıdır?"], {"Özne-yüklem uyumsuzluğu": "özne-yüklem uyumsuzluğu", "Gereksiz sözcük": "gereksiz sözcük kullanımı", "Yanlış anlamda sözcük": "sözcüğün yanlış anlamda kullanılması", "Mantık hatası": "mantık hatası", "Ek eksikliği": "ek eksikliği"}, ad='abb'),
                     kv(DUZ, "“{k}” cümlesi nasıl düzeltilmelidir?", 'duz2', bol=(4, None)), dogru_s(S2, YS("Anlatım bozuklukları"), yanlis=True), oncul_s(S2)], 15, tavan=3),
 'cokzor': uret(K2_C + [bul_s(AB, ["Aşağıdaki cümlelerin hangisindeki bozukluk {k} kaynaklı değildir?"], {"Özne-yüklem uyumsuzluğu": "özne-yüklem uyumsuzluğu", "Gereksiz sözcük": "gereksiz sözcük", "Yanlış anlamda sözcük": "sözcüğün yanlış anlamda kullanılması", "Mantık hatası": "mantık hatası", "Ek eksikliği": "ek eksikliği", "Çatı uyuşmazlığı": "çatı uyuşmazlığı"}, degil=True, ad='abd'),
                        oncul_s(S2, 4), dogru_s(S2, YS("Anlatım bozukluğu"), yanlis=True), tn(DUZ, "“{t}” cümlesi hangi bozuk cümlenin düzeltilmiş hâlidir?", 'duzt')], 15, tavan=4),
}

SU = S1 + S2 + [("“Ayrıca” ve “üstelik” aynı anlam ilişkisini kurar.", True, ""), ("“Mesela” sonuç bildirir.", False, "örnekleme bildirir"), ("Gereksiz sözcük kullanımı anlam kaynaklı bir bozukluktur.", True, ""),
                ("“Ali ile ben gittik.” cümlesinde anlatım bozukluğu vardır.", False, "özne-yüklem uyumu doğrudur"), ("“Özetle” sıralama bildirir.", False, "özetleme bildirir")]
U = {
 'kolay': uret(L([("“Yağmur çok yağdı. ___ dere taştı.” Boşluğa hangisi gelmelidir?", "Bu yüzden", ["Oysaki", "Örneğin", "Kısacası"], "Sebep-sonuç ilişkisi vardır.")])
               + [grup_s(GI, "İfade: “{x}”<br>Hangi anlam ilişkisini kurar?"), bof(3), tur_s(AB, ["Cümle: “{x}”<br>Bozukluğun nedeni hangisidir?"], AB_K, ad='abU'), dogru_s(SU, DS("Doğa ve evren ünitesi"))], 20, tavan=5),
 'zor': uret([bo2f(2), kv(DUZ, "“{k}” cümlesinin anlatım bozukluğu giderilmiş biçimi hangisidir?", 'duzU'), bul_s(AB, ["Hangi cümledeki bozukluk {k} kaynaklıdır?"], {"Gereksiz sözcük": "gereksiz sözcük", "Mantık hatası": "mantık hatası", "Çatı uyuşmazlığı": "çatı uyuşmazlığı", "Ek eksikliği": "ek eksikliği"}, ad='abbU'),
              grup_hangi_s(GI, "Hangisi {g} bildirir?"), oncul_s(SU), dogru_s(SU, YS("Geçiş ifadeleri ve anlatım bozuklukları"), yanlis=True)], 20, tavan=4),
 'cokzor': uret(L([("“Kutup buzulları hızla eriyor. ___ deniz seviyesi her yıl yükseliyor. ___ bazı kıyı şehirleri ileride sular altında kalabilir.” Boşluklara sırasıyla hangileri gelmelidir?", "Bu nedenle – Dolayısıyla", ["Oysaki – Örneğin", "Örneğin – Ancak", "Üstelik – Oysaki"], "Her iki cümle bir öncekinin sonucudur."),
                   ("“Doğal kaynaklarımız sınırlıdır ve korumalıyız; aksi hâlde gelecek kuşaklar tarafından sorumlu tutulacağız.” cümlesindeki anlatım bozukluğu hangisidir?", "Nesne eksikliği", ["Gereksiz sözcük", "Mantık hatası", "Özne-yüklem uyumsuzluğu"], "“onları korumalıyız” denmelidir.")])
                + [bo2f(3), bul_s(AB, ["Hangi cümledeki bozukluk {k} kaynaklı değildir?"], {"Gereksiz sözcük": "gereksiz sözcük", "Mantık hatası": "mantık hatası", "Ek eksikliği": "ek eksikliği", "Özne-yüklem uyumsuzluğu": "özne-yüklem uyumsuzluğu"}, degil=True, ad='abUd'),
                   oncul_s(SU, 4), dogru_s(SU, YS("Ünite"), yanlis=True), grup_hangi_s(GI, "Hangisi {g} bildirmez?", degil=True)], 20, tavan=5),
}
