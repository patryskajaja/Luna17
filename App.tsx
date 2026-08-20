import { StatusBar } from "expo-status-bar";
import { useEffect, useRef, useState } from "react";
import { ActivityIndicator, BackHandler, Platform, Pressable, StyleSheet, Text, View } from "react-native";
import { WebView, type WebViewNavigation } from "react-native-webview";

const LUNA17_ORIGIN = "https://tarotmarsel-ln89jzzq.manus.space";
const LUNA17_URL = `${LUNA17_ORIGIN}/`;

const isAllowedNavigation = (url: string) =>
  url === LUNA17_ORIGIN || url.startsWith(`${LUNA17_ORIGIN}/`);

export default function App() {
  const webViewRef = useRef<WebView>(null);
  const [loading, setLoading] = useState(true);
  const [hasError, setHasError] = useState(false);
  const [canGoBack, setCanGoBack] = useState(false);

  const handleNavigation = (event: WebViewNavigation) => {
    setCanGoBack(event.canGoBack);
    setHasError(false);
  };

  const shouldAllowRequest = (request: WebViewNavigation) =>
    isAllowedNavigation(request.url);

  const goBack = () => {
    if (canGoBack) webViewRef.current?.goBack();
    else if (Platform.OS === "android") BackHandler.exitApp();
  };

  useEffect(() => {
    if (Platform.OS !== "android") return;
    const subscription = BackHandler.addEventListener("hardwareBackPress", () => {
      if (!canGoBack) return false;
      webViewRef.current?.goBack();
      return true;
    });
    return () => subscription.remove();
  }, [canGoBack]);

  return (
    <View style={styles.container}>
      <StatusBar style="light" />
      <WebView
        ref={webViewRef}
        source={{ uri: LUNA17_URL }}
        style={styles.webView}
        originWhitelist={[LUNA17_ORIGIN]}
        onShouldStartLoadWithRequest={shouldAllowRequest}
        javaScriptEnabled
        javaScriptCanOpenWindowsAutomatically={false}
        domStorageEnabled
        sharedCookiesEnabled={false}
        thirdPartyCookiesEnabled={false}
        mixedContentMode="never"
        allowFileAccess={false}
        allowFileAccessFromFileURLs={false}
        allowUniversalAccessFromFileURLs={false}
        geolocationEnabled={false}
        setSupportMultipleWindows={false}
        webviewDebuggingEnabled={__DEV__}
        allowsBackForwardNavigationGestures
        startInLoadingState
        onNavigationStateChange={handleNavigation}
        onLoadStart={() => { setLoading(true); setHasError(false); }}
        onLoadEnd={() => setLoading(false)}
        onError={() => { setLoading(false); setHasError(true); }}
        renderLoading={() => <LoadingOverlay />}
      />
      {loading && <LoadingOverlay />}
      {hasError && (
        <View style={styles.errorOverlay}>
          <Text style={styles.errorTitle}>Luna17 no está disponible ahora</Text>
          <Text style={styles.errorCopy}>Comprueba tu conexión y vuelve a intentarlo.</Text>
          <Pressable style={({ pressed }) => [styles.retryButton, pressed && styles.pressed]} onPress={() => webViewRef.current?.reload()}>
            <Text style={styles.retryText}>REINTENTAR</Text>
          </Pressable>
        </View>
      )}
      {canGoBack && !loading && !hasError && (
        <Pressable accessibilityRole="button" accessibilityLabel="Volver" style={({ pressed }) => [styles.backButton, pressed && styles.pressed]} onPress={goBack}>
          <Text style={styles.backText}>‹</Text>
        </Pressable>
      )}
    </View>
  );
}

function LoadingOverlay() {
  return (
    <View style={styles.loadingOverlay}>
      <View style={styles.mark}><Text style={styles.markText}>✦</Text></View>
      <Text style={styles.brand}>LUNA17 WEB</Text>
      <ActivityIndicator color="#e7b92e" size="small" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: "#09070f" },
  webView: { flex: 1, backgroundColor: "#09070f" },
  loadingOverlay: { ...StyleSheet.absoluteFill, backgroundColor: "#09070f", alignItems: "center", justifyContent: "center", gap: 16 },
  mark: { width: 64, height: 64, borderRadius: 32, borderWidth: 1, borderColor: "#d4a928", alignItems: "center", justifyContent: "center" },
  markText: { color: "#e7b92e", fontSize: 32 },
  brand: { color: "#f2d477", fontSize: 18, fontWeight: "700", letterSpacing: 5 },
  errorOverlay: { ...StyleSheet.absoluteFill, backgroundColor: "#09070f", alignItems: "center", justifyContent: "center", padding: 28 },
  errorTitle: { color: "#f4ead9", fontSize: 22, textAlign: "center", marginBottom: 10 },
  errorCopy: { color: "#b4a8b8", fontSize: 15, textAlign: "center", marginBottom: 22 },
  retryButton: { backgroundColor: "#dcae2d", paddingVertical: 14, paddingHorizontal: 22 },
  retryText: { color: "#160e19", fontWeight: "800", letterSpacing: 1.2 },
  backButton: { position: "absolute", left: 12, top: 46, width: 42, height: 42, borderRadius: 21, backgroundColor: "#1b1225", borderWidth: 1, borderColor: "#a67b2d", alignItems: "center", justifyContent: "center" },
  backText: { color: "#f0c94d", fontSize: 30, lineHeight: 32 },
  pressed: { opacity: 0.72, transform: [{ scale: 0.97 }] },
});
