#!/usr/bin/env node
// Gate-header solver for pw.eduvibe.cc.cd ("Infinite Practice" API).
//
// The site signs API requests with three headers — x-request-signature,
// x-request-timestamp and x-puzzle-nonce — produced by webpack module 3557 of
// its own bundle (remoteEntry.js). Reverse-engineered summary (fully decoded
// from that module, see EDUVIBE-INFINITE-PRACTICE-INTAKE.md):
//
//   key    = deriveKey(slot)  — slot "video" selects one obfuscated byte-array
//                               key seed, every other slot a second one; the
//                               key material is unpacked and byte-rotated from
//                               a fixed 4-word IV; HMAC-SHA256, 64 bytes.
//   ts     = monotonic Date.now() (string)
//   message= `${METHOD.toUpperCase()}:${url.pathname}:${ts}`   (pathname only, no query)
//   sig    = lowercase hex(HMAC-SHA256(key, message))
//   nonce  = smallest k >= 0 with sha256(message + String(k))[0] < 16
//
// Rather than reimplement that byte arithmetic by hand, we execute the site's
// own module verbatim in an isolated vm context (same pattern as
// scripts/generate-practice-bank-index.mjs running app code in a vm), so the
// generated headers stay byte-identical to the browser's.

import vm from 'node:vm';
import { webcrypto } from 'node:crypto';

// Webpack module 3557 captured verbatim from https://pw.eduvibe.cc.cd
// remoteEntry.js (recon artifacts: eduvibe-recon/bundles/c651c80158.js).
const MODULE_3557 = "function(r,n,o){\"use strict\";var i,a=b;function s(r,n){return y(n- -995,r)}for(var l=a();;)try{if(parseInt(s(-606,-611))/1+-parseInt(s(-625,-621))/2+-parseInt(s(-661,-657))/3+parseInt(s(-647,-626))/4*(parseInt(s(-653,-637))/5)+-parseInt(s(-627,-608))/6+parseInt(s(-663,-646))/7+parseInt(s(-591,-607))/8*(parseInt(s(-627,-609))/9)===327900)break;l.push(l.shift())}catch(r){l.push(l.shift())}var u=(i=!0,function(r,n){var o=i?function(){if(n){var o=n[y(356,-389)](r,arguments);return n=null,o}}:function(){};return i=!1,o});function c(r,n,o,i,a,s,l){try{var u=r[s](l),c=u.value}catch(r){o(r);return}u[y(371,550)]?n(c):Promise[y(359,550)](c).then(i,a)}function f(r){return function(){var n=this,o=arguments;return new Promise(function(i,a){var s=r.apply(n,o);function l(r){c(s,i,a,l,u,y(368,746),r)}function u(r){c(s,i,a,l,u,y(389,-289),r)}l(void 0)})}}function d(r,n){var o,i,a,s={label:0,sent:function(){if(1&a[0])throw a[1];return a[1]},trys:[],ops:[]},l=Object[f(-487,-470)]((typeof Iterator===f(-384,-412)?Iterator:Object)[f(-404,-413)]),u=Object[f(-469,-448)];return u(l,f(-459,-437),{value:c(0)}),u(l,f(-389,-416),{value:c(1)}),u(l,f(-420,-428),{value:c(2)}),typeof Symbol===f(-384,-412)&&u(l,Symbol[f(-444,-433)],{value:function(){return this}}),l;function c(u){return function(c){var d=[u,c];if(o)throw TypeError(h(-156,-174));function h(r,n){return f(r,n-281)}for(;l&&(l=0,d[0]&&(s=0)),s;)try{if(o=1,i&&(a=2&d[0]?i.return:d[0]?i[h(-106,-135)]||((a=i[h(-122,-147)])&&a[h(-204,-177)](i),0):i.next)&&!(a=a[h(-163,-177)](i,d[1])).done)return a;switch(i=0,a&&(d=[2&d[0],a.value]),d[0]){case 0:case 1:a=d;break;case 4:return s[h(-115,-133)]++,{value:d[1],done:!1};case 5:s[h(-137,-133)]++,i=d[1],d=[0];continue;case 7:d=s[h(-197,-169)][h(-151,-161)](),s[h(-198,-190)][h(-163,-161)]();continue;default:if(!(a=(a=s[h(-218,-190)]).length>0&&a[a[h(-179,-183)]-1])&&(6===d[0]||2===d[0])){s=0;continue}if(3===d[0]&&(!a||d[1]>a[0]&&d[1]<a[3])){s.label=d[1];break}if(6===d[0]&&s.label<a[1]){s.label=a[1],a=d;break}if(a&&s[h(-149,-133)]<a[2]){s[h(-163,-133)]=a[2],s[h(-186,-169)][h(-133,-154)](d);break}a[2]&&s[h(-177,-169)].pop(),s[h(-175,-190)].pop();continue}d=n.call(r,s)}catch(r){d=[6,r],i=0}finally{o=a=0}if(5&d[0])throw d[1];return{value:d[0]?d[1]:void 0,done:!0}}}function f(r,n){return y(n- -805,r)}}u(void 0,function(){try{var r;r=Function(i(105,120)+i(144,153)+\");\")()}catch(n){r=window}var n=r.console=r[i(132,129)]||{},o=[i(107,111),i(138,136),i(145,128),i(130,139),i(111,92),i(113,86),i(125,148)];function i(r,n){return y(r- -235,n)}for(var a=0;a<o[i(106,132)];a++){var s=u[i(127,124)].prototype.bind(u),l=o[a],c=n[l]||s;s[i(110,133)]=u.bind(u),s[i(140,160)]=c[i(140,117)].bind(c),n[l]=s}})();var h=Array[y(376,223)]({length:256},function(r,n){function o(r,n){return y(r-250- -142,n)}return n[y(375,499)](16)[y(344,433)](2,\"0\")});function p(r){for(var n=new Uint8Array(r),o=\"\",i=0;i<n[y(341,-609)];i++)o+=h[n[i]];return o}var m=new Map,g=0;function y(r,n){r-=334;var o=b(),i=o[r];void 0===y.vNWqRz&&(y.XojuaB=function(r){for(var n,o,i=\"\",a=\"\",s=0,l=0;o=r.charAt(l++);~o&&(n=s%4?64*n+o:o,s++%4)&&(i+=String.fromCharCode(255&n>>(-2*s&6))))o=\"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/=\".indexOf(o);for(var u=0,c=i.length;u<c;u++)a+=\"%\"+(\"00\"+i.charCodeAt(u).toString(16)).slice(-2);return decodeURIComponent(a)},y.YaLzhs={},y.vNWqRz=!0);var a=o[0];y.EBWpRm!==a&&(y.YaLzhs={},y.EBWpRm=a);var s=y.YaLzhs[r];return void 0===s?(i=y.XojuaB(i),y.YaLzhs[r]=i):i=s,i}function v(){return\"u\">typeof window?window.crypto:globalThis[y(378,-402)]}function b(){var r=[\"mtHovvHKAMC\",\"mJCWodqXogzMCu1NDW\",\"mtq2otCYognnDNvmsG\",\"DgHYB3C\",\"AxnbCNjHEq\",\"BgfIzwW\",\"ChjVDg90ExbL\",\"zNvUy3rPB24\",\"Dhj5CW\",\"y3jLyxrL\",\"zMLSBa\",\"BM93\",\"mtuXndCWA3nlq3nN\",\"se1bqW\",\"CMv0DxjUicHMDw5JDgLVBIGPia\",\"BgvUz3rO\",\"Bg9N\",\"y29Uy2f0\",\"CgfKu3rHCNq\",\"x19WCM90B19F\",\"zxHJzxb0Aw9U\",\"y2fSBa\",\"DgfIBgu\",\"nZiYnJGWuurtAuXQ\",\"r2vUzxjHDg9YigLZigfSCMvHzhKGzxHLy3v0Aw5NlG\",\"DMLKzw8\",\"z2v0\",\"C3vIDgXL\",\"zw5JB2rL\",\"B3bZ\",\"yxbWBhK\",\"zgvMAw5LuhjVCgvYDhK\",\"ndy1mJe1rKHTCNL2\",\"CMvZB2X2zq\",\"DhjHy2u\",\"Dg9vChbLCKnHC2u\",\"y29UC3rYDwn0B3i\",\"Cg9W\",\"u0Hblti1nG\",\"zxjYB3i\",\"zgLNzxn0\",\"y29UC29Szq\",\"BMv4Da\",\"oe5hwfvxCW\",\"ChvZAa\",\"zg9Uzq\",\"AxrLCMf0B3i\",\"D2fYBG\",\"otqZmtCWDKrzAMTe\",\"Dg9tDhjPBMC\",\"zNjVBq\",\"CMv0DxjU\",\"y3j5ChrV\",\"E30Uy29UC3rYDwn0B3iOiNjLDhvYBIb0AgLZiIKOicK\",\"Aw5MBW\",\"C2v0\",\"C2vUDa\",\"CMf3\",\"nJq0nJiWwMLQD0nj\",\"C2LNBG\"];return(b=function(){return r})()}o.d(n,{},{R:function(r,n,o){return f(function(){var i,a,s,l,u,c;return d(this,function(h){function b(r,n){return y(n- -672,r)}switch(h.label){case 0:return[4,function(r){var n=m[function(r,n){return y(n- -81- -142,r)}(142,129)](r);if(n)return n;var o=f(function(){var n,o,i,a,s,l,u;return d(this,function(c){function f(r,n){return y(n-70,r)}switch(c[f(473,461)]){case 0:if(n=r===f(423,421)?[42,0x24a8999f,-0x4f3d7602,0x1373240b,-0x22bd431,-0x3fa33085,0xc165502,0x4d8ff805,-0x7637d89f,0x3e18b3e7,0x488001d4,0x1909de51,0xd7cf31f,-0x6dd37ae5,251037e3,-0x12e297a3,-0x14bf82cf]:[108,-0x1915a83f,0x7200cf38,0x51b17ac5,0x3f96ed89,0x21e0145,0x4ed413c4,0xf4dc64b,0x4b8ae127,-0x3a502c7,0xa424712,0x5b4b001f,-0x30c1caa7,-0x2f11341b,0x4c34c30e,0x2f5f9613,0x29023bf7],o=r===f(422,421)?107:45,!Array[f(484,460)](n)||n[f(416,411)]<2)return[2,null];if(i=function(){for(var r=[0x1cca471,0x8114955,-0x1dbc0a47,0x55058b26],n=new Uint8Array(4*r.length),o=0;o<r[y(341,788)];o++){var i=r[o];n[4*o]=i>>>24&255,n[4*o+1]=i>>>16&255,n[4*o+2]=i>>>8&255,n[4*o+3]=255&i}return n}(),(a=n[0]^i[0]^o)<=0||a>(n.length-1)*4)return i[f(381,406)](0),[2,null];s=new Uint8Array(a),c[f(436,461)]=1;case 1:for(c[f(376,404)].push([1,,3,4]),l=0;l<a;l++)u=n[1+(l>>>2)]>>>(3-(3&l))*8&255^(i[l%i.length]^73*l+41+o&255^(l>>>2)*19)&255,s[l]=(u>>>3|u<<5)&255;return[4,v()[f(430,423)].importKey(f(433,453),s,{name:f(437,409),hash:\"SHA-256\"},!1,[f(454,455)])];case 2:return[2,c[f(443,452)]()];case 3:return s.fill(0),i[f(415,406)](0),[7];case 4:return[2]}})})();function i(r,n){return y(n- -81- -142,r)}return m[y(381,139)](r,o),o}(o)];case 1:if(!(i=h[b(-311,-290)]()))return[2,null];return a=function(){var r=Date[function(r,n){return y(n- -338- -142,r)}(-129,-143)]();function n(r,n){return y(n- -338- -142,r)}return r<=g&&(r=g+1),g=r,r[y(375,-99)]()}(),s=r[b(-330,-311)](),l=\"\"[b(-323,-329)](s,\":\")[b(-325,-329)](n,\":\")[b(-326,-329)](a),[4,v().subtle[b(-301,-287)](b(-329,-333),i,new TextEncoder()[b(-297,-318)](l))];case 2:var S;return u=h.sent(),[4,(S=l,f(function(){var r,n,o,i,a,s,l,u;return d(this,function(c){function f(r,n){return y(n- -724,r)}switch(c[f(-331,-333)]){case 0:r=new TextEncoder,n=v()[f(-342,-371)],o=16,i=0,c[f(-307,-333)]=1;case 1:for(s=0,a=[];s<o;s++)a[f(-371,-354)](n[f(-368,-358)](f(-358,-360),r[f(-398,-370)](S+(i+s))));return[4,Promise.all(a)];case 2:for(l=c[f(-326,-342)](),u=0;u<o;u++)if(new Uint8Array(l[u])[0]<16)return[2,i+u];return i+=o,[3,1];case 3:return[2]}})})())];case 3:return c=h.sent(),[2,{\"x-request-signature\":p(u),\"x-request-timestamp\":a,\"x-puzzle-nonce\":c[b(-327,-297)]()}]}})})()},l:p});globalThis.__hook={y:(typeof y===\"function\"?y:null),c:(typeof c===\"function\"?c:null),g:(typeof g===\"function\"?g:null)};}";

let cached = null;
function loadR() {
  if (cached) return cached;
  const logs = [];
  const sandbox = {
    console: { log: (...a) => logs.push(a.join(' ')), warn: () => {}, error: () => {}, info: () => {}, debug: () => {}, trace: () => {}, table: () => {}, dir: () => {} },
    crypto: webcrypto, TextEncoder, TextDecoder, atob, btoa, performance, Promise,
    Uint8Array, Uint32Array, ArrayBuffer, DataView, JSON, Math, Date, Symbol, parseInt, String, Error, TypeError, Array, Object, Function, Map, Set, RegExp,
  };
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  const fn = vm.runInContext('(' + MODULE_3557 + ')', sandbox, { timeout: 5000 });
  const ex = {};
  const req = () => { throw new Error('module 3557 unexpectedly required a dependency'); };
  req.d = (n, ...defs) => {
    for (const def of defs) {
      if (!def || typeof def !== 'object') continue;
      for (const k of Object.keys(def)) {
        const val = def[k];
        if (typeof val === 'function') Object.defineProperty(n, k, { get: () => (val.length ? val : undefined), enumerable: true, configurable: true });
        else Object.defineProperty(n, k, { value: val, enumerable: true, configurable: true, writable: true });
      }
    }
  };
  req.o = (o, p) => Object.prototype.hasOwnProperty.call(o, p);
  req.r = m => { try { Object.defineProperty(m, '__esModule', { value: true }); } catch (e) {} };
  fn({ id: 3557, exports: ex }, ex, req);
  const R = ex.R;
  if (typeof R !== 'function') throw new Error('module 3557 did not export R');
  cached = R;
  return R;
}

export function describe() {
  return 'EduVibe request gate: hex(HMAC-SHA256(key, METHOD:pathname:ts)) + SHA-256 puzzle nonce (site module 3557, run in vm)';
}

// The site's fetch wrapper signs requests whose pathname matches its signed-
// paths regex; "video" paths select a different key slot. The slot value only
// matters through a === "video" check, so any non-video string is equivalent.
function slotFor(pathname) {
  return /video/i.test(pathname) ? 'video' : 'api';
}

export async function gateHeaders({ method, url, body } = {}) {
  const R = loadR();
  const u = new URL(url);
  const m = String(method || 'GET').toUpperCase();
  const slot = slotFor(u.pathname);
  const h = await R(m, u.pathname, slot);
  if (!h || !h['x-request-signature']) throw new Error('gate solver returned no signature');
  return h; // { "x-request-signature", "x-request-timestamp", "x-puzzle-nonce" }
}
