// Vercel serverless function: proxies POST to auth.penpencil.cc.cd/bypass
// to bypass Cloudflare IP block on datacenter IPs.
export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, GET, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');
  if (req.method === 'OPTIONS') { return res.status(204).end(); }

  try {
    const resp = await fetch('https://auth.penpencil.cc.cd/bypass', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({}),
    });
    const text = await resp.text();
    res.setHeader('Content-Type', resp.headers.get('content-type') || 'application/json');
    res.status(resp.status).send(text);
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
}
