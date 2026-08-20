import { readFileSync } from "node:fs";
import { resolve } from "node:path";

const sourcePath = resolve(process.cwd(), "App.tsx");
const source = readFileSync(sourcePath, "utf8");

const requiredControls = [
  ["origen exacto", 'originWhitelist={[LUNA17_ORIGIN]}'],
  ["interceptor de navegación", "onShouldStartLoadWithRequest={shouldAllowRequest}"],
  ["bloqueo de ventanas JavaScript", "javaScriptCanOpenWindowsAutomatically={false}"],
  ["cookies de terceros desactivadas", "thirdPartyCookiesEnabled={false}"],
  ["contenido mixto bloqueado", 'mixedContentMode="never"'],
  ["acceso a ficheros bloqueado", "allowFileAccess={false}"],
  ["acceso desde file:// bloqueado", "allowFileAccessFromFileURLs={false}"],
  ["acceso universal desde file:// bloqueado", "allowUniversalAccessFromFileURLs={false}"],
  ["geolocalización desactivada", "geolocationEnabled={false}"],
  ["ventanas múltiples desactivadas", "setSupportMultipleWindows={false}"],
  ["depuración limitada a desarrollo", "webviewDebuggingEnabled={__DEV__}"],
];

const forbiddenPatterns = [
  ["lista global de orígenes HTTPS", 'originWhitelist={["https://*"]}'],
  ["cookies compartidas activadas", "sharedCookiesEnabled\n"],
  ["cookies de terceros activadas", "thirdPartyCookiesEnabled\n"],
];

const missing = requiredControls
  .filter(([, expected]) => !source.includes(expected))
  .map(([name]) => name);

const foundForbidden = forbiddenPatterns
  .filter(([, pattern]) => source.includes(pattern))
  .map(([name]) => name);

if (missing.length || foundForbidden.length) {
  console.error(JSON.stringify({
    valid: false,
    missing,
    forbidden: foundForbidden,
  }, null, 2));
  process.exit(1);
}

console.log(JSON.stringify({
  valid: true,
  controls: requiredControls.map(([name]) => name),
}, null, 2));
