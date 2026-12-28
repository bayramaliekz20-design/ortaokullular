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

**Din Kültürü ve Ahlak Bilgisi** (Aralık 2026): Maarif programı TYMM sitesinde ayrı bir adreste bulundu (tymm.meb.gov.tr/ogretim-programlari/din-kulturu-ve-ahlak-bilgisi-dersi-temel-egitim/6-9). Önceki sürüm 2018 programının ünite yapısını kullanıyordu; 20 ünitenin ancak bir kısmı örtüşüyordu. `tools/yaz_din_maarif.py` ile üniteler resmî ad, ders saati ve öğrenme çıktısı kodlarıyla yeniden kuruldu: örtüşen içerik doğru sınıfa taşındı (ör. Namaz 6→5, Ramazan ve Oruç 5→6, Mekke-Medine dönemi 6→7), eksik üniteler yazıldı (5: Kur'an-ı Kerim, Peygamber Kıssaları, Mimarimizde Dinî Motifler; 6: Peygamberliğinden Önce Hz. Muhammed, Kültürümüzdeki Dinî Motifler, Ahlaki Davranışlar; 7: Yaşayan Dünya Dinleri; 8: Kur'an ve İnsan, Müslümanların Bilim ve Kültüre Katkısı) ve programdaki "Bir sure/dua öğreniyorum" bölümleri eklendi (sure anlamları kendi cümlelerimizle özet). Ayrıca İngilizce 7. sınıf planı eski programın ünite adlarını kullanıyor; MEB'in yayımladığı hâliyle aktarıldı.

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

## 11. Sınavlar modülü (İOKBS, OYSS, LGS, SBS)

### Sınavların gerçek biçimi (MEB duyuruları)

| Sınav | Sınıflar | Biçim | Not |
|---|---|---|---|
| LGS | 8 | Sözel 50 soru / 75 dk (Türkçe 20, İnkılap 10, Din 10, İngilizce 10); Sayısal 40 soru / 80 dk (Matematik 20, Fen 20); 4 seçenek | 3 yanlış 1 doğruyu götürür |
| İOKBS (bursluluk) | 5, 6, 7, 8 | Tek oturum, 80 soru / 100 dk: Türkçe, Matematik, Fen, Sosyal (8. sınıfta İnkılap) 20'şer | Net = D − Y/3 |
| OYSS (Ortak Yazılı Sınav Sistemi) | 5, 6, 7 (8. sınıf yok; 7. sınıf İngilizce hariç) | Okul ortak yazılısı; açık uçlu / kısa cevaplı, 100 puan, karneye işlenir | Merkezî sınav değil, "çıkmış soru" arşivi yok; MEB konu-soru dağılım tabloları var |
| SBS | 6, 7, 8 (2008-2013) | Eski programa göre test | Kaldırıldı; yalnızca arşiv değeri var |

Not: OYSS 8. sınıfı kapsamıyor; 8. sınıf için LGS ve İOKBS denemeleri var.

### Benzer siteler ve uygulamalardan alınanlar

| Kaynak | Öne çıkan özellik | Uygulamada karşılığı |
|---|---|---|
| MEBİ (mebi.eba.gov.tr) | LGS örnek soruları, deneme, konu testleri | Gerçek LGS biçiminde süreli denemeler |
| ODSGM çıkmış sorular sayfası | Yıllara göre kitapçık + cevap anahtarı PDF | "Çıkmış sorular" bölümü (resmî kitapçıklar, kaynak gösterilerek) |
| Tahta, sorubak vb. uygulamalar | Optik form, sayaç, net hesabı, ders bazlı analiz | Optik form, geri sayım, ders ders D/Y/B/net tablosu, en iyi net kaydı |
| Rehberpanda vb. çıkmış soru araçları | Soruyu tek tek çözme, anında cevap | Bitirince çözümler ve yanlışlar "Yanlışlarım"a eklenir |
| Okul yazılı provası siteleri | Dönemlere göre yazılı örnekleri | OYSS 1. dönem 1-2, 2. dönem 1-2 provaları, öz değerlendirme |

### Yapılanlar

- LGS: 6 deneme (her biri Sözel 50 + Sayısal 40 soru), soru bankasından tekrar etmeyecek biçimde.
- İOKBS: 5-7. sınıflar 3'er, 8. sınıf 6 deneme (80 soru, 100 dk).
- OYSS: 5-7. sınıflar, 6 ders × 4 dönem provası (7. sınıf İngilizce hariç); 5 açık uçlu + 5 kısa cevaplı soru.
- SBS: bilgi sayfası (yalnızca arşiv).
- Tüm denemeler tarayıcıda cevap anahtarıyla çözüldü: tam net, hata yok.

### Çıkmış sorular (MEB resmî kitapçıkları)

| Sınav | Yıllar | Kitapçık | Soru |
|---|---|---|---|
| İOKBS 5-8 | 2018, 2019, 2022, 2023, 2024, 2025, 2026 | 28 | 2.480 |
| LGS 8 | 2019-2026 (sözel + sayısal) | 16 | 720 |
| SBS 7-8 | 2011 | 2 | 190 |

- Kitapçıklar ODSGM ve meb.gov.tr duyurularından bulundu; cevap anahtarları kitapçıkların son sayfasından `tools/cikmis_anahtar.py` ile okundu ve kapaktaki soru sayılarıyla karşılaştırılarak doğrulandı (46 kitapçık, 3.470 soru).
- Kitapçıkların arka kapağında "Bu kitapçığın her hakkı saklıdır ... ODSGM'nin yazılı izni olmadan kopya edilmesi, ... bilgisayar ortamına alınması, ... yayımlanması yasaktır" uyarısı var. Bu yüzden soru metinleri ve görselleri uygulamaya **kopyalanmadı**. Uygulama kitapçığı MEB'in kendi adresinden açar; öğrenci uygulamadaki optik forma işaretler, uygulama yalnızca cevap anahtarındaki harflerle neti hesaplar.
- Eksikler: LGS 2018 kitapçıklarının MEB'deki adresi bulunamadı; 2008-2010, 2012-2013 SBS ve 6. sınıf SBS kitapçıkları MEB sitesinde artık erişilebilir değil. LGS 2023 kitapçıkları MEB'in meb.ai kısa bağlantılarının yönlendirdiği cdn.eba.gov.tr adresinden alındı.

### Özgün yeni nesil soru setleri

`tools/yaz_yeninesil.py` → `data/yeninesil.json`: 18 set, 98 soru. LGS 8. sınıf (Matematik 12, Fen 10, Türkçe 10, İnkılap 6, Din 6, İngilizce 6) ve İOKBS 5-7. sınıflar (Türkçe, Matematik, Fen, Sosyal; 4'er soru). Sorular tablo, sütun grafiği (SVG), paragraf ve sözel mantık üzerine kuruldu; hepsi bu uygulama için yazıldı, her birinin çözümü var. Tüm setler tarayıcıda cevap anahtarıyla çözüldü: tam net, hata yok.

### Açık lisanslı kaynaklar (Aralık 2026 taraması)

| Kaynak | Lisans | Kullanım |
|---|---|---|
| Matematik.ai Maarif ve LGS soru veri setleri (Hugging Face, `zontroy/matematik-ai-qa-tr-meb-maarif`, `zontroy/matematik-ai-qa-tr-lgs`) | CC BY 4.0 | **Eklendi**: ders sayfalarında "Ek soru havuzu" (6.446 soru) |
| Lemma Akademi, LGS ODSGM raporları dağılımlar (`lemmaakademi/lgs-odsgm-raporlar-dagilimlar`) | CC BY 4.0 | **Eklendi**: çıkmış LGS sonuçlarında Türkiye ortalaması |
| MEBİ LGS örnek soruları, MEB Öğrenme Etkinlikleri Seti, MEB yardımcı kaynaklar | MEB, her hakkı saklı | Yalnızca bağlantı |
| TurkishMMLU | Lise düzeyi, e-postayla erişim | Alınmadı |
| alibayram/turkish_mmlu | CC BY-NC-ND, kapalı erişim | Alınmadı (türev esere izin yok) |
| aysteacher/LGS | Boş depo | Alınmadı |

Matematik.ai süzgeci (`tools/acik_havuz.py`): 24.160 kayıttan 5-8. sınıf çoktan seçmeli 9.828; görsele dayanan, 4 seçenekli olmayan, tek doğru cevabı olmayan, çözümü kısa olan 3.361 ve tekrar eden içerik eleniyor. Çözümde yazan harf cevap anahtarıyla çelişen 14 soru ve LaTeX'i çevrilemeyen 7 soru atıldı. Kalan 6.446 soru 18 sınıf-ders dosyasına (`data/acik/`) bölündü. Rastgele 22 soru elle incelendi, cevap anahtarları doğruydu; bazı konu etiketleri genel ("Karışık"). Veri kartındaki uyarı gereği uygulama her sayfada kaynak, lisans ve "yapay zekâ destekli üretilmiş olabilir" notunu gösterir. Matematik 7-8. sınıfta veri setinde görselsiz soru az (6 ve 17).

LGS ortalamaları (`tools/odsgm_ortalama.py` → `data/ortalama.json`): 2019-2022 için rapordaki doğru cevap ortalaması, 2025-2026 için güçlük × soru sayısı (yaklaşık). 2023 ve 2024 raporlarında test ortalaması yok.

### Özgün soru havuzu: 5-8. sınıf matematik

Açık kaynakta 7-8. sınıf görselsiz matematik sorusu az olduğu için (6 ve 17) `tools/yaz_ozgun_mat.py` yazıldı: her konu için 1-3 soru kalıbı, sayılar her soruda değişir; doğru cevap ve çeldiriciler (tipik öğrenci hataları: işlem önceliği, üs kuralı, işaret, iki kare farkı vb.) programla hesaplanır. 7. sınıf 22 konu 440 soru, 8. sınıf 27 konu 540 soru (`data/ozgun/`). Her kalıptan örnekler tek tek okundu; sayılara gelen ekler (20'ye, 5'in, 9'dan) Türkçe ses uyumuyla üretilir. Uygulamada ders sayfasında "Özgün soru havuzu".

5. ve 6. sınıf kalıpları `tools/ozgun_mat56.py` içindedir (aynı betik yükler): 5. sınıf 20 konu 400 soru, 6. sınıf 21 konu 420 soru. Konu adları Maarif programındaki ünite-konu listesiyle aynıdır. 5-6. sınıfta büyük sayılar MEB yazımıyla binlik boşlukla (4 805 362) gösterilir; π = 3 alınır; olasılık spektrumu etiketleri ders anlatımındakilerle aynıdır (imkânsız, az olasılıklı, eşit olasılıklı, çok olasılıklı, kesin).

### Özgün soru havuzu: bilgi dersleri

Ek havuzu olmayan derslere (8. sınıf İnkılap Tarihi, 6-8. sınıf Din Kültürü, 5-6. sınıf İngilizce) `tools/yaz_ozgun_bilgi.py` ile ünite başına en çok 20 soru üretildi: İnkılap 140, Din 6./7./8. sınıf 94/100/96, İngilizce 5./6. sınıf 154/160 soru. Sorular olgu tablolarından kurulur (olay–tarih, antlaşma–taraf, kavram–tanım, eser–yazar, bilim insanı–çalışma, ilke–tanım); doğru cevap tablonun o satırı, çeldiriciler aynı tablonun öteki satırlarıdır. Tarih sırası soruları yalnızca kesin tarihli olaylardan seçilir. Kaynaklarda farklı aktarılan ya da mezhebe göre değişen bilgiler (ör. suhuf sayfa sayıları, bazı fıkhi hükümler) tablolara alınmadı. İngilizce tablolar uygulamanın kendi ders anlatımlarındaki kelime, fiil, sıfat, zamir ve ülke tablolarından okunur; ayrıca 5. sınıfta saat söyleme, 6. sınıfta üç basamaklı sayı okuma kalıpları vardır. `index.json` bütün özgün havuzlardan yeniden kurulur.

Instagram ve benzeri sosyal medya sayfalarındaki sorular alınmadı: telif sayfa sahibine ya da yayınevine ait ve Instagram otomatik içerik toplamayı yasaklıyor. Sahibi yazılı izin verirse kaynak gösterilerek eklenebilir.

### Telif

MEB çıkmış soru kitapçıklarına yalnızca bağlantı verilir (yukarıya bakın). Yayınevi, dershane ve özel sitelerin soru bankaları kopyalanmaz; onların yerine aynı soru tiplerinde özgün sorular yazılır.

## 12. 10 soruluk konu testleri, Kısaca/Dikkat bölümleri ve haftalık yenilenen sorular

- **Konu testleri:** 24 dersin 380 konusunun her birinde değerlendirme testi tam **10 soru**dur.
  Eksik sorular `tools/ek/<ders>.py` dosyalarından gelir; matematikte ise `yaz_ozgun_mat.py`
  üreticisinden (sabit tohum `konu-testi`) doldurulur.
- **Daha kolay anlatım:** Her konunun anlatımı **"Kısaca"** (3–4 maddelik özet) ile başlar ve
  **"Dikkat: sık yapılan hatalar"** kutusuyla biter. İçerik `tools/ek/*.py` içindedir.
- **Uygulama:** `python3 tools/ek_uygula.py <ders>` → `python3 tools/derle.py <ders>`.
  Araç tekrar çalıştırılabilir: var olan bölümü ikinci kez eklemez, aynı metinli soruyu tekrar koymaz.
- **Haftalık yenilenen sorular:** `.github/workflows/pages.yml` her pazartesi 03:17 UTC'de çalışır.
  `TOHUM=<yıl>-W<hafta>`, `ADET=30` ile özgün matematik ve bilgi havuzlarını yeniden üretip yayına
  alır (depoya işlemez). Uygulama, konu testinin sonunda o konunun yeni sorularına bağlantı verir
  ve havuz sayfasında soruların hangi tarihte üretildiğini gösterir.
- **Kapsam (Aralık 2026):** Haftalık yenilenen havuz artık **24 dersin hepsinde** var. Fen 5–8,
  Türkçe 5–8, Sosyal Bilgiler 5–7, Din Kültürü 5 ve İngilizce 7–8 için olgu tabloları
  `tools/ozgun_bilgi2.py` dosyasındadır; her ünite gerçek ünite adlarına göre eşleştirilmiştir.
  Fen'de sayısal kalıplar (yay, kütle-ağırlık, sürat, bileşke kuvvet, yoğunluk, basınç, iş, kaldıraç),
  Sosyal'de birikim ve kâr hesapları her seferinde yeni sayılarla kurulur. 4'ten az farklı değeri olan
  küçük tablolar "hangisi doğrudur / yanlıştır" sorularına dönüştürülür. Varsayılan tohumla ünite başına
  en az 20 (az kalan ünitelere `EKLE` tablolarıyla ek bilgi kondu), haftalık üretimde (ADET=30) 20–30 soru çıkar.
- **Yeni nesil yorum soruları** (`tools/ozgun_yorum.py`): Her hafta yeni sayılarla tablo, sütun/çizgi grafiği
  ve deney okuma soruları üretilir; cevaplar hesaplanır. Fen: deney değişkenleri (bağımsız/bağımlı/kontrol), yay
  tablosu, ısınma-kaynama grafiği, sürat, yoğunluk (yüzer/batar), iş, çözünürlük grafiği, basınç, pH tablosu,
  fotosentez grafiği. Sosyal: yağış ve ürün grafikleri, nüfus yoğunluğu tablosu, harita ölçeği, yıllara göre
  artış grafiği. Türkçe: grafik ve tablo okuma ("hangisi söylenebilir / söylenemez"). Grafikler matematik
  havuzunun SVG çizicisiyle çizilir.
- **Sınır:** İsteğe göre anında yapay zekâ ile soru üretmek bir sunucu ya da API anahtarı gerektirir;
  uygulama tamamen ücretsiz ve sunucusuz kaldığı için yenilenme haftalık kurallı üretimle yapılır.

## 13. Konu arama ve İngilizce sözlük

- **Konu arama** (`#ara`): Ana sayfadaki kutu ve menüdeki "Ara" sekmesi. 24 dersin konu adı, ünite adı ve anlatım
  metninde arar; Türkçe harfsiz yazım da eşleşir, sınıfa göre süzülebilir. Arama tamamen cihazda yapılır.
- **İngilizce sözlük**: İngilizce ders sayfalarında (ders, konu anlatımı, çözümlü örnekler; testlerde gizli) sağ altta
  "Aa Sözlük" düğmesi. Sayfadan çıkmadan açılan panelde Eng → Tr / Tr → Eng arama, 🔊 ile tarayıcının kendi sesiyle
  okunuş. Metinde seçili kelime panele kendiliğinden yazılır.
- **Sözlük verisi** (`data/sozluk.json`, `python3 tools/yaz_sozluk.py`): 5-8. sınıf İngilizce ders tablolarındaki
  kelimeler (sınıf/ünite bilgisiyle), `ozgun_bilgi2.py` kelime tabloları ve `tools/sozluk_temel.txt` temel listesi.
- **İnternetten çeviri**: Sözlükte olmayan kelimede, yalnızca öğrenci düğmeye basarsa kelime MyMemory çeviri
  hizmetine (api.mymemory.translated.net, ücretsiz, anahtarsız) gönderilir; sonuç "makine çevirisi" notuyla gösterilir.

## 14. Denemeler (kademeli, konu ve ünite sonu)

- Yer: alt ve üst menüde **Denemeler** (`#denemeler`). Sınıf seçilir, ders kartından `#dn-<sınıf>-<ders>` sayfasına geçilir.
- Yapı: her konu için **Kolay / Zor / Çok zor** 15'er soru, her ünite sonu için aynı üç kademe 20'şer soru. Süre kademeye göre soru başına 1,5 / 2 / 2,5 dakika. Yanlış doğruyu götürmez. Bitirince doğru-yanlış tablosu, kademe önerisi ve soru soru açıklamalar gösterilir; yanlışlar Yanlışlarım'a eklenir, en iyi sonuç saklanır.
- Kaynak: `tools/deneme/g<sınıf>-<ders>/u<ünite>.py` (elle yazılmış özgün sorular). `python3 tools/yaz_deneme.py` bunları `data/deneme/g<sınıf>-<ders>.json` ve `data/deneme/index.json` dosyalarına derler.
- Denetim (derleyici başarısız olur): kademe soru sayısı, 4 farklı şık, açıklama, cevap indeksi; aynı soru (kök + doğru cevap) ne başka bir kademede ne de konunun kendi testinde/örneklerinde tekrar edebilir. `q()` şıkları soruya bağlı sabit tohumla karıştırır; `qs()` sıralı şıklar (I ve II gibi) içindir.
- Zorluk ölçütü: Kolay = tanım ve tek adımlı tanıma; Zor = cümle içinde uygulama, ayırt etme; Çok zor = numaralı öncül, metin/tablo yorumu, birden çok kuralı birlikte kullanma, “hangisi yanlış/söylenemez”. 5. sınıf Türkçede ortalama soru kökü uzunluğu kolay 79 → zor 105 → çok zor 154 karakter.
- Şablonlar: elle yazılmış sabit sorulara ek olarak her ünite dosyası bilgi tablolarından soru üreten şablonlar kullanır (`tanim_s`, `kavram_s`, `grup_s`, `grup_hangi_s`, `oncul_s`, `dogru_s`, derse özgü hesap şablonları). `uret(liste, n, tavan)` aynı şablondan en çok `tavan` soru alır; şablonlar yetmezse tavan 4'e çıkar, yine yetmezse derleme durur. `KUL` kümesi ünite boyunca kullanılan bilgi parçalarını tutar, böylece konu ve ünite sonu denemelerinde aynı bilgi aynı yönden iki kez sorulmaz. `ek()` Türkçe ek uyumu içindir. Ders klasöründeki `ortak.py` (varsa) her ünite dosyasından önce yüklenir (ör. İngilizcede fiil çekimi ve karşılaştırma yardımcıları).
- Tekrar denetimi: sabit sorularda anahtar `kök + doğru cevap`tır; 50 karakterden uzun bir kök tek başına da tekrar sayılır. Böylece “Which sentence is correct?” gibi kısa genel kökler farklı cevaplarla kullanılabilir.
- Hazır (5. sınıf, tamamı): Türkçe 900, Matematik 1320, Fen Bilimleri 1230, Sosyal Bilgiler 900, İngilizce 1200, Din Kültürü 750 soru; toplam 6300 soru.
- Hazır (6. sınıf, tamamı): Türkçe 900, Matematik 1365, Fen Bilimleri 1095, Sosyal Bilgiler 900, İngilizce 1200, Din Kültürü 795 soru; toplam 6255 soru.
- Hazır (7. sınıf, tamamı): Türkçe 900, Matematik 1530, Fen Bilimleri 1095, Sosyal Bilgiler 900, İngilizce 1500, Din Kültürü 750 soru; toplam 6675 soru.
- Hazır (8. sınıf, tamamı): Türkçe 1200, Matematik 1935, Fen Bilimleri 1410, T.C. İnkılap Tarihi ve Atatürkçülük 1185, İngilizce 1500, Din Kültürü 840 soru; toplam 8070 soru. Böylece 5–8. sınıfların tüm derslerinde Denemeler tamamlandı (toplam 27 300 soru).
- Kararlılık: `yaz_deneme.py` kendini `PYTHONHASHSEED=0` ile yeniden çalıştırır; böylece küme sırası sabit kalır ve her derleme aynı soruları üretir.
