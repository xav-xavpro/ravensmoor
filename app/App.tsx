import { useEffect, useRef, type ComponentRef } from 'react';
import { BackHandler, Platform, StyleSheet, View } from 'react-native';
import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider, useSafeAreaInsets } from 'react-native-safe-area-context';
import { WebView } from 'react-native-webview';
import { Paths } from 'expo-file-system';
import Constants from 'expo-constants';

const BG = '#120f0a';

/**
 * Version TestFlight sans achat : tous les lieux sont débloqués.
 * Passera à false quand l'achat intégré (expo-iap) sera branché.
 */
const ALL_UNLOCKED = true;

// Le jeu web est copié dans l'app au moment du build (voir plugins/withWebGame.js)
function gameLocation() {
  if (Platform.OS === 'ios') {
    const bundle = Paths.bundle.uri.replace(/\/?$/, '/');
    const dir = bundle + 'web.bundle/';
    return { uri: dir + 'index.html', readAccess: dir };
  }
  return { uri: 'file:///android_asset/web/index.html', readAccess: undefined };
}

const injected = `window.RV_APP=${JSON.stringify({
  allUnlocked: ALL_UNLOCKED,
  platform: Platform.OS,
  version: Constants.expoConfig?.version ?? '',
})};true;`;

function Game() {
  const web = useRef<ComponentRef<typeof WebView>>(null);
  const insets = useSafeAreaInsets();
  const loc = gameLocation();

  // Android : le bouton retour ne ferme pas l'app en pleine partie
  useEffect(() => {
      if (Platform.OS !== 'android') return;
      const sub = BackHandler.addEventListener('hardwareBackPress', () => {
        web.current?.injectJavaScript(
          `(function(){var o=document.querySelector('.ov.on');if(o){o.classList.remove('on');return}
            if(document.getElementById('game').classList.contains('on')&&window.G){G.backToMap();return}
            if(window.G&&!document.getElementById('title').classList.contains('on')){G.home()}})();true;`
        );
        return true;
      });
      return () => sub.remove();
  }, []);

  return (
    <View
      style={[
        styles.root,
        // iOS : la page gère elle-même les zones sûres (env(safe-area-inset-*))
        Platform.OS === 'android' && { paddingTop: insets.top, paddingBottom: insets.bottom },
      ]}
    >
      <StatusBar style="light" />
      <WebView
        ref={web}
        source={{ uri: loc.uri }}
        allowingReadAccessToURL={loc.readAccess}
        originWhitelist={['*']}
        injectedJavaScriptBeforeContentLoaded={injected}
        allowFileAccess
        allowFileAccessFromFileURLs
        allowUniversalAccessFromFileURLs
        javaScriptEnabled
        domStorageEnabled
        allowsInlineMediaPlayback
        mediaPlaybackRequiresUserAction={false}
        bounces={false}
        overScrollMode="never"
        scrollEnabled={false}
        contentInsetAdjustmentBehavior="never"
        automaticallyAdjustContentInsets={false}
        setSupportMultipleWindows={false}
        allowsBackForwardNavigationGestures={false}
        allowsLinkPreview={false}
        textZoom={100}
        style={styles.web}
        containerStyle={styles.web}
      />
    </View>
  );
}

export default function App() {
  return (
    <SafeAreaProvider>
      <Game />
    </SafeAreaProvider>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: BG },
  web: { flex: 1, backgroundColor: BG },
});
