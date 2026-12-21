# Ortaokullular: araştırma ve yol haritası

5-8. sınıflar için konu anlatımı, çözümlü örnek ve soru bankası uygulaması. Bu belge kaynakları, benzer uygulamalardan çıkarılan dersleri ve onay bekleyen adımları özetler.

## 1. Müfredat: 2026-2027'de hangi program geçerli?

| Sınıf | Program | Not |
|---|---|---|
| 5, 6, 7 | Türkiye Yüzyılı Maarif Modeli (TYMM) | 7. sınıf bu yıl ilk kez TYMM'ye geçti |
| 8 | 2018 öğretim programı | LGS kapsamı; TYMM'ye geçiş takvimi resmî olarak açıklanmadı |

Kullanılan resmî kaynaklar (hepsi indirildi, `arastirma/` klasöründe):

- **MEB TYMM sitesi (tymm.meb.gov.tr)**: her ders ve sınıf için tema adları, ders saatleri, öğrenme çıktıları, süreç bileşenleri, anahtar kavramlar, genellemeler, ölçme önerileri.
- **MEB 2026-2027 taslak çerçeve yıllık planları**: Matematik, Fen Bilimleri, Türkçe, Sosyal Bilgiler, İnkılap Tarihi, İngilizce. Ünitelerin yıl içindeki işleniş sırası ve haftaları buradan alındı.
- **MEB TYMM Ortaokul Matematik Öğretim Programı (2024 PDF)** ve **EBA konu-soru dağılım tabloları**: ortak yazılı sınavlarda hangi öğrenme çıktısından soru geldiği.

Önemli bulgu: 2024 programı PDF'i ile sitedeki güncel program farklı. Örneğin 5. sınıf matematikte 2024 PDF'inde 8 tema ve 27 öğrenme çıktısı varken güncel sitede 7 tema ve 23 öğrenme çıktısı var (çarpanlar, bölünebilme ve asal sayılar 5. sınıftan çıkmış). Uygulama **güncel siteyi** esas alıyor.

Henüz eksik: **Din Kültürü ve Ahlak Bilgisi** yıllık planı MEB'in TYMM plan sayfasında yer almıyor; başka bir resmî kaynaktan alınması gerekiyor. Ayrıca İngilizce 7. sınıf planı eski programın ünite adlarını kullanıyor; MEB'in yayımladığı hâliyle aktarıldı.

## 2. Açık kaynaklar ve telif

- Ders kitapları, yayınevi soru bankaları, Morpa, Derslig, Doping gibi platformların içerikleri **kopyalanmadı**; bunlar telifli.
- MEB/EBA materyalleri (çalışma kâğıtları, kazanım testleri) kamu kaynağı olsa da birebir kopyalamak yerine **soru biçimi ve kapsamı** örnek alındı. Bütün anlatımlar ve sorular uygulama için özgün yazıldı.
- Bu oturumun ağ ayarları yalnızca MEB ve EBA adreslerine izin veriyor. Diğer siteler (özel eğitim siteleri) yalnızca arama özetleri üzerinden tarandı; içeriklerinden alıntı yapılmadı.

## 3. Benzer uygulamalardan çıkarılanlar

| Uygulama | Güçlü yanı | Ortaokullular'a aldığımız |
|---|---|---|
| EBA / MEBİ (MEB) | Resmî müfredat uyumu, ücretsiz | Öğrenme çıktısı kodları her konuda görünür |
| Morpa Kampüs | 1-8 tüm sınıflar, oyunlaştırma | Puan, günlük seri |
| Derslig, Doping Hafıza | Konu anlatımı + test + video çözüm, kişisel plan | Konu → çözümlü örnek → test akışı; ünite sonu değerlendirme |
| Khan Academy | Ustalık sistemi, anında geri bildirim, adım adım çözüm | Her sorudan hemen sonra çözüm; %70 altında konu tamamlanmış sayılmaz |
| Duolingo | Kısa oturum, seri, tekrar | Günlük seri, "Yanlışlarım" tekrar listesi |
| Quizlet / Anki | Aralıklı tekrar | Yanlış sorular doğru çözülene kadar listede kalır |

MEB'in ölçme yaklaşımı (ortak yazılılar yalnızca açık uçlu ve kısa cevaplı) nedeniyle testlerde çoktan seçmeli (LGS hazırlığı) yanında **kısa cevaplı** ve **doğru/yanlış** soru türleri de var.

## 4. Teknik karar

- **PWA (web + telefona kurulabilir uygulama)**, saf HTML/CSS/JavaScript, derleme adımı yok.
- İçerik ders başına JSON dosyalarında (`icerik/<sınıf-ders>/uN.json`), `tools/derle.py` birleştirip denetliyor (seçenek dışı cevap, eksik çözüm, bozuk şekil gibi hataları yakalıyor).
- Hesap yok; ilerleme cihazda saklanıyor. İnternetsiz çalışma, kendi alan adında yayınlandığında devreye giriyor.
- İleride Play Store / App Store için aynı kod Capacitor ile paketlenebilir.

## 5. Pilot: 5. sınıf Matematik (tamamlandı)

7 ünite · 20 konu · 85 çözümlü örnek · 238 değerlendirme sorusu. Her konuda anlatım, çözümlü örnekler ve 8 soruluk test; her ünite sonunda 3-4 çözümlü soru ve 10-12 soruluk ünite testi.

## 6. 2. parti: 8. sınıf (tamamlandı)

| Ders | Ünite | Konu | Çözümlü örnek | Soru |
|---|---|---|---|---|
| Matematik | 12 | 27 | 103 | 345 |
| Fen Bilimleri | 7 | 22 | 54 | 236 |
| T.C. İnkılap Tarihi ve Atatürkçülük | 7 | 17 | 41 | 193 |
| Türkçe | 8 | 16 | 44 | 192 |
| Yabancı Dil (İngilizce) | 10 | 20 | 60 | 200 |
| Din Kültürü ve Ahlak Bilgisi | 5 | 12 | 34 | 122 |
| **Toplam** | **49** | **114** | **336** | **1288** |

Kazanım kodları MEB 2026-2027 taslak çerçeve yıllık planlarından alındı (M.8, F.8, İTA.8, T.8, E8). Din Kültürü için resmî taslak plan bulunamadığından 2018 öğretim programının ünite yapısı (Kader İnancı; Zekât ve Sadaka; Din ve Hayat; Hz. Muhammed'in Örnekliği; Kur'an-ı Kerim ve Özellikleri) kullanıldı; DKAB.8.x.y kodları uygulamanın kendi sıra numaralarıdır. Türkçe dil bilgisi konuları LGS sırasıyla temalara dağıtıldı. 1288 sorunun tamamı tarayıcıda cevap anahtarıyla tek tek çözülerek denetlendi.

Ders listesi kullanıcının belirlediği yapıya göre: 5-7. sınıf Türkçe, Matematik, Fen Bilimleri, Sosyal Bilgiler, Yabancı Dil (İngilizce), Din Kültürü ve Ahlak Bilgisi; 8. sınıfta Sosyal Bilgiler yerine T.C. İnkılap Tarihi ve Atatürkçülük.

## 7. 3. parti: 5-7. sınıf Matematik ve Fen Bilimleri (tamamlandı)

TYMM programı; kazanım kodları ve ünite saatleri MEB 2026-2027 taslak yıllık planlarından alındı.

| Ders | Ünite | Konu | Çözümlü örnek | Değerlendirme sorusu |
|---|---|---|---|---|
| 5 Fen | 7 | 18 | 50 | 178 |
| 6 Matematik | 7 | 21 | 56 | 196 |
| 6 Fen | 7 | 15 | 44 | 160 |
| 7 Matematik | 9 | 22 | 62 | 222 |
| 7 Fen | 7 | 15 | 44 | 160 |
| **Toplam** | 37 | 91 | 256 | 916 |

- Tarayıcı testi: Tüm sınıfların 2.442 sorusu cevap anahtarıyla çözüldü; hata yok, yanlış değerlendirilen soru yok.
- **Şık karıştırma**: `tools/derle.py` artık seçenekleri soru metnine bağlı sabit bir tohumla karıştırıyor. Doğru cevaplar A-B-C-D'ye yaklaşık eşit dağılıyor. Sayısal sıralı şıklar ve "hepsi/hiçbiri" gibi şıklar yerinde kalıyor.

## 8. 4. parti: 5-7. sınıf Türkçe ve Sosyal Bilgiler (tamamlandı)

| Ders | Ünite | Konu | Çözümlü örnek | Değerlendirme sorusu |
|---|---|---|---|---|
| 5 Türkçe | 6 | 12 | 36 | 132 |
| 6 Türkçe | 6 | 12 | 36 | 132 |
| 7 Türkçe | 6 | 12 | 36 | 132 |
| 5 Sosyal Bilgiler | 6 | 12 | 36 | 132 |
| 6 Sosyal Bilgiler | 6 | 12 | 36 | 132 |
| 7 Sosyal Bilgiler | 6 | 12 | 36 | 132 |
| **Toplam** | 36 | 72 | 216 | 792 |

- Sosyal Bilgiler: Ünite ve kazanımlar (SB.x.y.z) ile ders saatleri MEB 2026-2027 taslak yıllık planından alınmıştır.
- Türkçe: Ünite (tema) adları ve saatleri MEB planından alınmıştır. Ders kitabındaki okuma metinleri telifli olduğu için kullanılmamıştır. Her ünitede temaya uygun özgün örnek metinler, okuma becerileri ve dil bilgisi konuları vardır. TYMM Türkçe kazanımları dinleme, okuma, konuşma ve yazma becerileri için genel ifadelerdir (T.O.5.5 gibi). Dil bilgisi konularındaki **TR.g.u.k** kodları uygulamaya özel numaralardır.
- Tarayıcı testi: 792 sorunun hepsi cevap anahtarıyla çözüldü; hata ve yanlış değerlendirme yok.
- Yayın: https://bayramaliekz20-design.github.io/ortaokullular/ (GitHub Pages, `main` dalına her gönderimde kendiliğinden güncellenir).

## 9. 5. parti: 5-7. sınıf İngilizce ve Din Kültürü (tamamlandı)

| Ders | Ünite | Konu | Çözümlü örnek | Soru |
|---|---|---|---|---|
| 5. sınıf İngilizce | 8 | 16 | 48 | 176 |
| 6. sınıf İngilizce | 8 | 16 | 48 | 176 |
| 7. sınıf İngilizce | 10 | 20 | 60 | 220 |
| 5. sınıf Din Kültürü | 5 | 10 | 30 | 110 |
| 6. sınıf Din Kültürü | 5 | 10 | 30 | 110 |
| 7. sınıf Din Kültürü | 5 | 10 | 30 | 110 |
| **Toplam** | **41** | **82** | **246** | **902** |

- İngilizce 5-6: Tema, alt tema, hedef kelime ve dil yapıları MEB 2026-2027 TYMM taslak çerçeve planından (ENG.g.u.x kodları). 7. sınıf planı hâlâ 2018 programının 10 ünitesine göre (E7.u.x kodları); ders saatleri plandan.
- Din Kültürü 5-7: TYMM sitesinde ve plan arşivinde bu sınıflar için yeni program/plan bulunamadı; 8. sınıfta olduğu gibi 2018 programının ünite yapısı kullanıldı. DKAB.g.u.k kodları uygulamaya özeldir.
- Kısa cevaplı sorularda cevap denetimi esnetildi: telefon klavyelerindeki ’ işareti ve büyük I / küçük ı farkı artık yanlış sayılmıyor.
- 902 sorunun tamamı tarayıcıda cevap anahtarıyla çözüldü: 0 hata, 0 yanlış.
- Böylece 5-8. sınıfların tüm dersleri tamamlandı: 24 ders (4 sınıf × 6 ders), 4.136 değerlendirme sorusu.

## 10. Açık kalan konular

1. **Yayın yeri**: GitHub Pages (tamamlandı).
2. **Uygulama adı**: "Ortaokullular" (şimdilik). Eski çalışma adı "Ders Atlası" idi.
3. **Din Kültürü kazanım kodları**: MEB yeni planı yayımlayınca resmî kodlarla değiştirilecek.
4. **7. sınıf İngilizce**: MEB 7. sınıfı TYMM programına geçirince üniteler güncellenecek.
