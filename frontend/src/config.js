export const TIMEOUT_MS = 15000;

// Development builds may use a local HTTP server. Release builds need HTTPS.
export function resolveApiUrl(configured, isDev) {
  const url = (configured || '').trim();
  if (isDev) return url || 'http://127.0.0.1:8000/analyse';
  return url.startsWith('https://') ? url : null;
}
