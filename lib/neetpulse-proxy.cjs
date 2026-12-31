'use strict';

// A deliberately small, allow-listed proxy for the public NEET Pulse study
// catalogues. It never accepts an arbitrary upstream URL from the browser.
const UPSTREAM_ORIGIN = 'https://www.neetpulse.online';
const MAX_RESPONSE_BYTES = 30 * 1024 * 1024;
const ID_PATTERN = /^[A-Za-z0-9._~-]{1,160}$/;

const routes = {
  '/api/batches': { optional: ['includeTests'] },
  '/api/tests': { required: ['batch'], optional: [] },
  '/api/test': { required: ['batch', 'test'], optional: ['page'] },
  '/api/revision-subjects': { required: [], optional: [] },
  '/api/revision-chapters': { required: ['subject'], optional: [] },
  '/api/revision-chapter': { required: ['chapter'], optional: [] },
  '/api/syllabus': { required: ['batch', 'test'], optional: ['type'] },
  '/api/revision-media': { required: ['file'], optional: [] },
};

function json(res, status, value, headers = {}) {
  const body = Buffer.from(JSON.stringify(value));
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Content-Length': body.length,
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
    ...headers,
  });
  res.end(body);
}

function validId(value) {
  return typeof value === 'string' && ID_PATTERN.test(value);
}

function upstreamUrl(requestUrl) {
  const pathname = requestUrl.searchParams.get('path') || '';
  const rule = routes[pathname];
  if (!rule) return { error: 'This NEET Pulse endpoint is not available.' };

  const allowed = new Set([...(rule.required || []), ...(rule.optional || [])]);
  for (const key of requestUrl.searchParams.keys()) {
    if (key !== 'path' && !allowed.has(key)) return { error: 'Unsupported catalog parameter.' };
  }

  const params = new URLSearchParams();
  for (const key of rule.required || []) {
    const value = requestUrl.searchParams.get(key) || '';
    if (!validId(value)) return { error: `A valid ${key} catalog ID is required.` };
    params.set(key, value);
  }
  for (const key of rule.optional || []) {
    const value = requestUrl.searchParams.get(key);
    if (value === null) continue;
    if (key === 'includeTests' && value !== '1') return { error: 'Unsupported includeTests value.' };
    if (key === 'page' && value !== 'all' && !/^[1-9][0-9]{0,2}$/.test(value)) return { error: 'Unsupported test page.' };
    if (key === 'type' && !/^(syllabus|hindi|english)$/i.test(value)) return { error: 'Unsupported syllabus type.' };
    if (key === 'file' && !/^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$/i.test(value)) return { error: 'Unsupported revision media file.' };
    if (key !== 'file' && !validId(value)) return { error: `Invalid ${key} catalog ID.` };
    params.set(key, value);
  }

  const query = params.toString();
  return { url: `${UPSTREAM_ORIGIN}${pathname}${query ? `?${query}` : ''}` };
}

async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.writeHead(405, { Allow: 'GET, HEAD', 'Content-Type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify({ error: 'Method not allowed' }));
    return;
  }

  let requestUrl;
  try {
    requestUrl = new URL(req.url || '/', 'http://localhost');
  } catch {
    json(res, 400, { error: 'Invalid request URL.' });
    return;
  }

  const target = upstreamUrl(requestUrl);
  if (target.error) {
    json(res, 400, { error: target.error });
    return;
  }

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 25000);
  try {
    const response = await fetch(target.url, {
      method: 'GET',
      redirect: 'error',
      signal: controller.signal,
      headers: { Accept: 'application/json, application/pdf, image/*, */*' },
    });
    const body = Buffer.from(await response.arrayBuffer());
    if (body.length > MAX_RESPONSE_BYTES) {
      json(res, 502, { error: 'The requested catalog response is too large.' });
      return;
    }

    const contentType = response.headers.get('content-type') || 'application/octet-stream';
    if (/^text\/html/i.test(contentType)) {
      json(res, 502, { error: 'The NEET Pulse catalog returned an unreadable response.' });
      return;
    }
    res.writeHead(response.status, {
      'Content-Type': contentType,
      'Content-Length': body.length,
      'Cache-Control': 'public, max-age=0, s-maxage=300, stale-while-revalidate=86400',
      'X-Content-Type-Options': 'nosniff',
      'Referrer-Policy': 'strict-origin-when-cross-origin',
    });
    res.end(req.method === 'HEAD' ? undefined : body);
  } catch (error) {
    const message = error && error.name === 'AbortError'
      ? 'The NEET Pulse catalog took too long to respond.'
      : 'The NEET Pulse catalog is unavailable right now.';
    json(res, 502, { error: message });
  } finally {
    clearTimeout(timeout);
  }
}

module.exports = handler;
module.exports.upstreamUrl = upstreamUrl;
module.exports.routes = routes;
