#!/usr/bin/env node
// Every Hydrocarbons TeX expression must parse in the locally bundled KaTeX.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const context = vm.createContext({window:{}});
vm.runInContext(fs.readFileSync('assets/vendor/katex/katex.min.js','utf8'),context);
const katex=context.katex || context.window.katex;
assert.equal(typeof katex?.renderToString,'function');
let count=0;
for (const ex of [1,2,3]) {
  const {questions}=JSON.parse(fs.readFileSync(`data/chemistry-hydrocarbons-allen-pdf-hydrocarbons-ex${ex}.json`));
  for (const q of questions) for (const text of [q.q,...q.o]) {
    for (const match of text.matchAll(/\$([^$]+)\$/g)) {
      assert.doesNotThrow(()=>katex.renderToString(match[1],{throwOnError:true}),`${q.id}: ${match[1]}`);
      count++;
    }
  }
}
assert.equal(count,149);
console.log(`PASS Hydrocarbons: ${count} math expressions rendered by bundled KaTeX`);
