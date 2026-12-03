import { randomBytes } from 'node:crypto';
import { NextResponse } from 'next/server';

const COOKIE = '__Host-nv-ga4';
const SESSION_IDLE_SECONDS = 30 * 60;
const ID_LIFETIME_SECONDS = 90 * 24 * 60 * 60;
const ALLOWED_ORIGINS = new Set([
  'https://noavaranpanjereh.com',
  'https://www.noavaranpanjereh.com',
]);
const PUBLIC_PATH = /^\/(?:$|(?:about|articles|contact|logo-motion|materials|projects|services|videos)(?:\/[^/]+)?)$/;

function trackingConfig() {
  const secret = process.env.GA4_MEASUREMENT_PROTOCOL_SECRET;
  const measurementId = process.env.NEXT_PUBLIC_GA_ID;
  if (!secret || !measurementId || !/^G-[A-Z0-9]{6,20}$/.test(measurementId)) return null;
  return { secret, measurementId };
}

export function ga4PageViewRelayEnabled() {
  return trackingConfig() !== null;
}

export async function relayGa4PageView(request: Request, response: NextResponse, path: string) {
  const config = trackingConfig();
  const origin = request.headers.get('origin');
  if (!config || !origin || !ALLOWED_ORIGINS.has(origin) || !PUBLIC_PATH.test(path)) return;
  if (request.headers.get('sec-gpc') === '1' || request.headers.get('dnt') === '1') return;

  const now = Math.floor(Date.now() / 1000);
  const stored = request.headers.get('cookie')?.match(/(?:^|;\s*)__Host-nv-ga4=(\d{1,10}\.\d{10})\.(\d{10})\.(\d{10})(?:;|$)/);
  const clientId = stored?.[1] || `${randomBytes(4).readUInt32BE()}.${now}`;
  const sessionStart = stored && Number(stored[2]) <= now && Number(stored[3]) <= now &&
    Number(stored[3]) >= now - SESSION_IDLE_SECONDS ? Number(stored[2]) : now;
  response.cookies.set(COOKIE, `${clientId}.${sessionStart}.${now}`, {
    httpOnly: true, secure: true, sameSite: 'lax', path: '/', maxAge: ID_LIFETIME_SECONDS,
  });

  const endpoint = new URL('https://www.google-analytics.com/mp/collect');
  endpoint.searchParams.set('measurement_id', config.measurementId);
  endpoint.searchParams.set('api_secret', config.secret);
  try {
    const received = await fetch(endpoint, {
      method: 'POST',
      cache: 'no-store',
      redirect: 'error',
      signal: AbortSignal.timeout(3000),
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        client_id: clientId,
        consent: { ad_user_data: 'DENIED', ad_personalization: 'DENIED' },
        events: [{
          name: 'page_view',
          params: {
            page_location: new URL(path, origin).href,
            session_id: sessionStart,
            engagement_time_msec: 1,
          },
        }],
      }),
    });
    if (!received.ok) console.warn('GA4 page view delivery failed with HTTP', received.status);
  } catch {
    // Preserve first-party reporting and avoid logging the credential-bearing URL.
    console.warn('GA4 page view delivery was unavailable.');
  }
}
