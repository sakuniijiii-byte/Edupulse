'use strict';

// Vercel function entry point. The shared handler is also used by server.mjs
// for local previews, so both environments enforce the same endpoint allowlist.
module.exports = require('../lib/neetpulse-proxy.cjs');
