// Firebase web config (public values). No API URL needed: the API is on the same site.
window.RANKIFY_CONFIG = { FIREBASE: {
    apiKey: 'AIzaSyAhxMLzzd4Ezm6sk6Q1eZ49WgFVqmTHrC0',
    authDomain: 'rankify-26.firebaseapp.com',
    projectId: 'rankify-26',
    appId: '1:328215672148:web:2930a417e4c1e983ef44c1',
  } };

// start downloading the catalog while the page is still loading
try { window.__cat = fetch('/api/catalog').then((r) => (r.ok ? r.json() : null)).catch(() => null); } catch (e) {}
