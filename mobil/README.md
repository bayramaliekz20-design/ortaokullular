# Ortaokullular · Android uygulaması (Expo)

Siteyi (https://bayramaliekz20-design.github.io/ortaokullular/) bir WebView içinde açan Expo uygulaması.
Site PWA olduğu için ilk açılıştan sonra internetsiz çalışır; ilerleme telefonda saklanır.
Site güncellendikçe uygulama da kendiliğinden güncel içeriği gösterir (yeni APK gerekmez).

- Derleme: `mobil/` altında bir değişiklik itildiğinde `.github/workflows/mobil.yml` APK üretir
  ve “Ortaokullular Android (deneme)” adlı GitHub sürümüne (`mobil-deneme` etiketi) yükler.
- Elle derleme: Actions → “Android APK” → Run workflow.
- Deneme APK'sı hata ayıklama anahtarıyla imzalıdır. Google Play için kendi imza anahtarı
  (ör. EAS Build ya da kendi keystore) gerekir.
- Sürüm yükseltirken `app.json` içinde `version` ve `android.versionCode` artırılmalıdır.
