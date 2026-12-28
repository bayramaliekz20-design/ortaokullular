import { useCallback, useEffect, useRef, useState } from 'react';
import { ActivityIndicator, BackHandler, Linking, Pressable, StyleSheet, Text, View } from 'react-native';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { StatusBar } from 'expo-status-bar';
import { WebView } from 'react-native-webview';

// Ortaokullular sitesi uygulamanın içinde açılır. Site bir PWA olduğu için
// ilk açılıştan sonra service worker sayesinde internetsiz de çalışır.
const SITE = 'https://bayramaliekz20-design.github.io/ortaokullular/';
const RENK = '#1d3b35';

export default function App() {
  const web = useRef(null);
  const [geriVar, setGeriVar] = useState(false);
  const [hata, setHata] = useState(false);
  const [anahtar, setAnahtar] = useState(0);

  // Android geri tuşu: önce sitede geri git, en başta ise uygulamadan çık.
  useEffect(() => {
    const abone = BackHandler.addEventListener('hardwareBackPress', () => {
      if (geriVar && web.current) { web.current.goBack(); return true; }
      return false;
    });
    return () => abone.remove();
  }, [geriVar]);

  // Site dışındaki bağlantılar (MEB, EBA, YouTube…) telefonun tarayıcısında açılır.
  const istek = useCallback((r) => {
    const url = r.url || '';
    if (url.startsWith(SITE) || url.startsWith('about:') || url.startsWith('blob:') || url.startsWith('data:')) return true;
    if (/^(https?|mailto|tel):/.test(url)) { Linking.openURL(url).catch(() => {}); return false; }
    return true;
  }, []);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={s.kok} edges={['top', 'bottom']}>
        <StatusBar style="light" backgroundColor={RENK} />
        {hata ? (
          <View style={s.orta}>
            <Text style={s.baslik}>Bağlantı kurulamadı</Text>
            <Text style={s.metin}>Uygulamayı ilk kez açarken internet gerekir. Bir kez açıldıktan sonra dersler ve testler internetsiz de çalışır.</Text>
            <Pressable style={s.dugme} onPress={() => { setHata(false); setAnahtar((k) => k + 1); }}>
              <Text style={s.dugmeYazi}>Tekrar dene</Text>
            </Pressable>
          </View>
        ) : (
          <WebView
            key={anahtar}
            ref={web}
            source={{ uri: SITE }}
            style={s.web}
            javaScriptEnabled
            domStorageEnabled
            cacheEnabled
            allowsBackForwardNavigationGestures
            setSupportMultipleWindows={false}
            overScrollMode="never"
            textZoom={100}
            startInLoadingState
            renderLoading={() => (
              <View style={[s.orta, StyleSheet.absoluteFill]}>
                <ActivityIndicator size="large" color="#ffd84a" />
              </View>
            )}
            onNavigationStateChange={(n) => setGeriVar(n.canGoBack)}
            onShouldStartLoadWithRequest={istek}
            onError={() => setHata(true)}
          />
        )}
      </SafeAreaView>
    </SafeAreaProvider>
  );
}

const s = StyleSheet.create({
  kok: { flex: 1, backgroundColor: RENK },
  web: { flex: 1, backgroundColor: RENK },
  orta: { flex: 1, alignItems: 'center', justifyContent: 'center', padding: 28, backgroundColor: RENK },
  baslik: { color: '#ffd84a', fontSize: 22, fontWeight: '700', marginBottom: 12 },
  metin: { color: '#e8efe9', fontSize: 16, textAlign: 'center', lineHeight: 23, marginBottom: 24 },
  dugme: { backgroundColor: '#ffd84a', paddingHorizontal: 26, paddingVertical: 12, borderRadius: 12 },
  dugmeYazi: { color: RENK, fontSize: 16, fontWeight: '700' },
});
