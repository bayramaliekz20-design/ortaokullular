# 8. sınıf İnkılap Tarihi · 6. ünite: Atatürk Dönemi Türk Dış Politikası
K = {}
F1 = [("“Yurtta sulh, cihanda sulh”", "Atatürk dönemi dış politikasının temel ilkesini özetleyen söz"), ("Tam bağımsızlık", "Dış politikada hiçbir devletin müdahalesini kabul etmemeyi esas alan ilke"),
      ("Yabancı Okullar Sorunu", "Lozan'dan sonra yabancı okulların Türk yasalarına bağlanmasıyla çözülen sorun"), ("Nüfus Mübadelesi Sorunu", "Yunanistan ile yaşanan, “yerleşik” kavramının tartışıldığı sorun"),
      ("Musul Sorunu", "Milletler Cemiyeti kararı ve 1926 Ankara Antlaşması ile Musul'un Irak'a bırakıldığı sorun"), ("Montrö Boğazlar Sözleşmesi", "1936'da Boğazların tam egemenliğinin Türkiye'ye geçtiği sözleşme"),
      ("Milletler Cemiyeti", "Türkiye'nin 1932'de davet edilerek üye olduğu uluslararası kuruluş"), ("Balkan Antantı", "1934'te Türkiye, Yunanistan, Romanya ve Yugoslavya arasında kurulan ittifak"),
      ("Sadabat Paktı", "1937'de Türkiye, İran, Irak ve Afganistan arasında imzalanan pakt"), ("Dış Borçlar Sorunu", "Osmanlı'dan kalan borçların taksitlerle ödenmesi sorunu")]
G1 = {"Lozan'dan sonra çözülen sorun": ["Musul Sorunu", "Nüfus Mübadelesi Sorunu", "Yabancı Okullar Sorunu", "Dış Borçlar Sorunu", "Boğazlar Sorunu"],
      "bölgesel barışı korumaya yönelik girişim": ["Balkan Antantı", "Sadabat Paktı", "Milletler Cemiyeti'ne üyelik"]}
OL1 = [(1923, "Lozan Barış Antlaşması"), (1926, "Musul'un Irak'a bırakılması (Ankara Antlaşması)"), (1932, "Milletler Cemiyeti'ne üyelik"), (1934, "Balkan Antantı"), (1936, "Montrö Boğazlar Sözleşmesi"), (1937, "Sadabat Paktı")]
S1 = [("Atatürk dönemi dış politikası barışçıdır.", True, ""), ("Montrö ile Boğazlar uluslararası komisyona bırakılmıştır.", False, "Boğazların tam egemenliği Türkiye'ye geçmiştir"), ("Türkiye 1932'de Milletler Cemiyeti'ne üye olmuştur.", True, ""),
      ("Musul Sorunu Türkiye lehine sonuçlanmıştır.", False, "Musul Irak'a bırakılmıştır"), ("Balkan Antantı'nın amacı bölgede barışı korumaktır.", True, ""), ("Sadabat Paktı doğu sınırlarının güvenliğini sağlamıştır.", True, ""),
      ("Dış Borçlar Sorunu borçların taksitlerle ödenmesiyle çözülmüştür.", True, ""), ("Atatürk dönemi dış politikasında yayılmacılık esastır.", False, "barış ve bağımsızlık esastır"), ("Yabancı okullar Türk yasalarına bağlanmıştır.", True, "")]
K[1] = konu(F1, G1, S1, 'dp', "Dış politikanın ilkeleri ve sorunlar", OL=OL1, ekstra=["Sevr Antlaşması'nın maddesi", "iç politikadaki gelişme"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilebilir?", "Aşağıdakilerden hangisi “{g}” olarak gösterilemez?"))
F2 = [("Hatay Sorunu", "Lozan'da çözülemeyen, Fransa ile yaşanan anlaşmazlık"), ("Hatay Devleti", "1938'de kurulan, Tayfur Sökmen'in cumhurbaşkanı olduğu bağımsız devlet"),
      ("Tayfur Sökmen", "Hatay Devleti'nin cumhurbaşkanı"), ("Hatay'ın anavatana katılması", "29 Haziran 1939'da Hatay Meclisi'nin kararıyla gerçekleşen olay"),
      ("Milletler Cemiyeti kararı", "Hatay'a iç işlerinde bağımsız, dış işlerinde Suriye'ye bağlı bir statü öngören karar"), ("Atatürk'ün Hatay için sözü", "“Kırk asırlık Türk yurdu düşman elinde esir kalamaz.” sözü"),
      ("Fransa'nın Suriye'den çekilme kararı", "1936'da Hatay sorununu yeniden gündeme getiren gelişme"), ("Ankara Antlaşması (1921) ile Hatay", "Hatay'da Türkler için özel bir yönetim kurulmasını öngören madde")]
G2 = {"Hatay sorununun çözüm süreci": ["Fransa'nın Suriye'den çekileceğini açıklaması", "Sorunun Milletler Cemiyeti'ne götürülmesi", "Hatay Devleti'nin kurulması", "Hatay Meclisi'nin anavatana katılma kararı"],
      "Atatürk'ün Hatay sorunundaki tutumu": ["Hatay'ı “kırk asırlık Türk yurdu” olarak görmesi", "Sorunun barışçı yollarla çözülmesini istemesi", "Hatay meselesini “şahsi meselem” olarak nitelemesi"]}
OL2 = [(1921, "Ankara Antlaşması ile Hatay'a özel yönetim öngörülmesi"), (1936, "Fransa'nın Suriye'den çekilme kararı"), (1937, "Milletler Cemiyeti'nin Hatay kararı"), (1938, "Hatay Devleti'nin kurulması"), (1939, "Hatay'ın anavatana katılması")]
S2 = [("Hatay 1939'da anavatana katılmıştır.", True, ""), ("Hatay Sorunu Lozan'da çözülmüştür.", False, "Lozan'da çözülemeyen sorunlardandır"), ("Hatay Devleti'nin cumhurbaşkanı Tayfur Sökmen'dir.", True, ""),
      ("Hatay sorunu savaş yoluyla çözülmüştür.", False, "barışçı yollarla çözülmüştür"), ("Atatürk Hatay'ın anavatana katıldığını görmüştür.", False, "Hatay, Atatürk'ün ölümünden sonra 1939'da katılmıştır"), ("Hatay sorunu Fransa ile yaşanmıştır.", True, ""),
      ("Hatay'ın katılımı Atatürk'ün barışçı dış politikasının başarısıdır.", True, ""), ("Milletler Cemiyeti Hatay'ın Türkiye'ye hemen katılmasına karar vermiştir.", False, "iç işlerinde bağımsız bir statü öngörmüştür"), ("Hatay Meclisi anavatana katılma kararı almıştır.", True, "")]
K[2] = konu(F2, G2, S2, 'ht', "Hatay'ın anavatana katılması", OL=OL2, ekstra=["Musul sorununun çözüm süreci", "Boğazlar sorununun çözüm süreci"],
  gq=("“{x}” hangi başlıkla ilgilidir?", "Aşağıdakilerden hangisi “{g}” ile ilgilidir?", "Aşağıdakilerden hangisi “{g}” ile ilgili değildir?"))
SU = S1 + S2
U = unite([(F1, G1), (F2, G2)], SU, "Atatürk dönemi Türk dış politikası", OL=sorted(OL1 + OL2[1:]), ekstra=["eğitim inkılabı"])
