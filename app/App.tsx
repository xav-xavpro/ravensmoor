import { useEffect, useRef, type ComponentRef } from 'react';
import { BackHandler, Platform, StyleSheet, View } from 'react-native';
import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider, useSafeAreaInsets } from 'react-native-safe-area-context';
import { WebView } from 'react-native-webview';
import { Paths } from 'expo-file-system';
import Constants from 'expo-constants';
import {
  initConnection,
  fetchProducts,
  getAvailablePurchases,
  requestPurchase,
  finishTransaction,
  restorePurchases,
  purchaseUpdatedListener,
  purchaseErrorListener,
  ErrorCode,
} from 'expo-iap';

const BG = '#120f0a';

/** Achat intégré non consommable « Enquête complète » (à créer dans App Store Connect avec cet identifiant). */
const SKU = 'fr.xavpro.ravensmoor.full';
/** false : 3 lieux gratuits, puis achat intégré. */
const ALL_UNLOCKED = false;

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
  const send = (js: string) => web.current?.injectJavaScript(`try{${js}}catch(e){};true;`);
  const unlockGame = () => send('window.RV_IAP&&RV_IAP.unlocked()');

  // Achat intégré : connexion au store, prix, achats déjà faits, écoute des achats
  useEffect(() => {
    let alive = true;
    const subOk = purchaseUpdatedListener(async (purchase) => {
      if (purchase.productId !== SKU) return;
      try { await finishTransaction({ purchase, isConsumable: false }); } catch {}
      unlockGame();
    });
    const subErr = purchaseErrorListener((err) => {
      if (err.code === ErrorCode.UserCancelled) { send('window.RV_IAP&&RV_IAP.cancelled()'); return; }
      send(`window.RV_IAP&&RV_IAP.error(${JSON.stringify(String(err.message || err.code || ''))})`);
    });
    (async () => {
      try {
        await initConnection();
        const products = await fetchProducts({ skus: [SKU], type: 'in-app' });
        const p = (products as any[] | null)?.find((x) => x.id === SKU || x.productId === SKU);
        if (alive && p?.displayPrice) send(`window.RV_IAP&&RV_IAP.price(${JSON.stringify(p.displayPrice)})`);
        const owned = await getAvailablePurchases();
        if (alive && owned?.some((x) => x.productId === SKU)) unlockGame();
      } catch {}
    })();
    return () => { alive = false; subOk.remove(); subErr.remove(); };
  }, []);

  const onMessage = async (e: { nativeEvent: { data: string } }) => {
    let msg: { type?: string } = {};
    try { msg = JSON.parse(e.nativeEvent.data); } catch { return; }
    if (msg.type === 'buy') {
      try {
        await requestPurchase({ request: { apple: { sku: SKU }, google: { skus: [SKU] } }, type: 'in-app' });
      } catch (err: any) {
        send(`window.RV_IAP&&RV_IAP.error(${JSON.stringify(String(err?.message || ''))})`);
      }
    } else if (msg.type === 'restore') {
      try {
        await restorePurchases();
        const owned = await getAvailablePurchases();
        if (owned?.some((x) => x.productId === SKU)) unlockGame();
        else send('window.RV_IAP&&RV_IAP.notFound()');
      } catch (err: any) {
        send(`window.RV_IAP&&RV_IAP.error(${JSON.stringify(String(err?.message || ''))})`);
      }
    }
  };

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
        onMessage={onMessage}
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
