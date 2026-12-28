// Mağaza (Google Play) imzası: ORTA_KEYSTORE ortam değişkeni varsa release derlemesi
// yükleme anahtarıyla imzalanır; yoksa deneme için hata ayıklama anahtarı kullanılır.
const { withAppBuildGradle } = require('expo/config-plugins');

module.exports = function imza(config) {
  return withAppBuildGradle(config, (c) => {
    let g = c.modResults.contents;
    if (!g.includes('ORTA_KEYSTORE')) {
      g = g.replace(/(buildTypes \{[\s\S]*?release \{[\s\S]*?)signingConfig signingConfigs\.debug/,
        "$1signingConfig System.getenv('ORTA_KEYSTORE') ? signingConfigs.release : signingConfigs.debug");
      g = g.replace(/signingConfigs \{\n/, `signingConfigs {
        release {
            if (System.getenv('ORTA_KEYSTORE')) {
                storeFile file(System.getenv('ORTA_KEYSTORE'))
                storePassword System.getenv('ORTA_KEYSTORE_PASSWORD')
                keyAlias 'upload'
                keyPassword System.getenv('ORTA_KEYSTORE_PASSWORD')
            }
        }
`);
    }
    c.modResults.contents = g;
    return c;
  });
};
