#!/usr/bin/env node
// Independently audit the published 192-MCQ files on a local or supplied origin.
// A local pass does not prove production availability or correct deployment.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';

const root=path.resolve(import.meta.dirname,'..');
const requireBrowser=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'));
const {chromium}=requireBrowser('playwright-core');
const origin=process.env.SITE_ORIGIN || 'http://127.0.0.1:8776';
const dir=path.join(root,'.cache/practical-published-preview');
fs.mkdirSync(dir,{recursive:true});
const published=true; // Local published files; this does not assert production availability
const data=published ? path.join(root,'data') : path.join(dir,'data');
const names=['physical','inorganic','organic'].map(name=>
  `chemistry-principles-related-to-practical-chemistry-allen-pdf-practical-${name}-ex1.json`);
const banks=names.map(name=>JSON.parse(fs.readFileSync(path.join(data,name))));
const expected=banks.flatMap(b=>b.questions);
const expectedById=new Map(expected.map(q=>[q.id,q]));
assert.equal(expected.length,192);
assert.deepEqual(banks.map(b=>b.questions.length),[47,90,55]);
assert.equal(expectedById.size,192);
const report={origin,source:published ? 'published files at tested origin' : 'local unpublished overlay',
  viewports:[],errors:[],knownPreviewWarnings:[]};
const browser=await chromium.launch({headless:true,
  ...(process.env.CHROMIUM_EXECUTABLE ? {executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),
  args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
try{
  for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
    const context=await browser.newContext({viewport,extraHTTPHeaders:{'Cache-Control':'no-cache'}});
    const page=await context.newPage();
    await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
    const errors=[];
    page.on('pageerror',e=>errors.push(`pageerror ${e.message}`));
    const response=await page.goto(`${origin}/index.html?published-preview=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});
    assert.equal(response.status(),200);
    await page.waitForFunction(()=>typeof loadChapterRaw==='function' && typeof renderPracticeQuiz==='function' && typeof openPracticeSetup==='function',{timeout:30000});
    const loaded=await page.evaluate(async()=>{
      const raw=await loadChapterRaw('Chemistry','Principles Related to Practical Chemistry');
      const qs=normalizeQuestions(raw,'Chemistry','Principles Related to Practical Chemistry');
      const index=await (await fetch('/data/practice-bank-index.json')).json();
      return {raw:raw.length,normalized:qs.length,ids:qs.map(q=>q.id),
        count:index.chapterCounts['Chemistry|Principles Related to Practical Chemistry'],
        invalid:EP_BANK_ISSUES.filter(x=>x.includes('practical-chemistry')),
        failed:EP_DIAGNOSTICS.failedQuestionFiles.filter(x=>x.file.includes('practical-chemistry'))};
    });
    assert.equal(loaded.raw,192);
    assert.equal(loaded.normalized,192);
    assert.equal(loaded.count,192);
    assert.deepEqual(new Set(loaded.ids),new Set(expected.map(q=>q.id)));
    assert.equal(new Set(loaded.ids).size,192);
    assert.deepEqual(loaded.invalid,[]);assert.deepEqual(loaded.failed,[]);
    const refs=[...new Set(expected.flatMap(q=>[...q.img,...q.optionImages.flat()]))];
    assert.equal(refs.length,35);
    const bad=await page.evaluate(async refs=>{
      const broken=[];
      for(let i=0;i<refs.length;i+=12) await Promise.all(refs.slice(i,i+12).map(async ref=>{
        const img=new Image();img.src='/images/'+ref;
        try{await img.decode();if(img.naturalWidth<10||img.naturalHeight<10)broken.push(ref)}catch{broken.push(ref)}
      }));return broken;
    },refs);
    assert.deepEqual(bad,[],`undecodable PNG: ${bad.slice(0,5)}`);
    await page.evaluate(async()=>{
      openPracticeSetup('Chemistry','Principles Related to Practical Chemistry',{length:'all',source:'All'},true);
      const button=document.querySelector('#modalContentSlot [data-value="all"]');
      if(!button)throw Error('Missing chapter All-length setup control');
      button.click();
      await startConfiguredPractice('Chemistry','Principles Related to Practical Chemistry');
    });
    const session=await page.evaluate(()=>({count:quizState.questions.length,ids:quizState.questions.map(q=>q.id)}));
    assert.equal(session.count,192);
    assert.deepEqual(new Set(session.ids),new Set(expected.map(q=>q.id)));
    const ordered=session.ids.map(id=>{const q=expectedById.get(id);assert.ok(q,id);return q});
    const shots=new Set(['chemistry-practical-chemistry-crp-q35',
      'chemistry-practical-chemistry-cpi-q29','chemistry-practical-chemistry-cpi-q41',
      'chemistry-practical-chemistry-cro-q29','chemistry-practical-chemistry-cro-q34',
      'chemistry-practical-chemistry-cro-q51']);
    let inspected=0;
    for(let offset=0;offset<192;offset+=15){
      const issues=await page.evaluate(({start,chunk})=>{
        const problems=[];
        for(let i=0;i<chunk.length;i++){
          const item=chunk[i],q=quizState.questions[start+i];
          try{
            quizState.currentIndex=start+i;renderPracticeQuiz();
            const modal=document.querySelector('#epq[data-m="practice"]') || document.getElementById('modalContentSlot');
            const stem=modal?.querySelector('#epq-body .q');
            const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
            if(!stem||choices.length!==4){problems.push(`${item.id}: no stem/four choices`);continue}
            if(q.id!==item.id||q.question!==item.q.trim()||JSON.stringify(q.options)!==JSON.stringify(item.o.map(x=>x.trim()))
              ||q.correct!==item.a-1)problems.push(`${item.id}: browser content/key mismatch`);
            const stemRefs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
            const optionRefs=choices.map(c=>[...c.querySelectorAll('img.ep-opt-img[data-ref]')].map(el=>el.dataset.ref));
            if(JSON.stringify(stemRefs)!==JSON.stringify(item.img)||JSON.stringify(optionRefs)!==JSON.stringify(item.optionImages))
              problems.push(`${item.id}: wrong visible stem/choice figure assignment`);
            if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))
              problems.push(`${item.id}: math or figure render error`);
            for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)
              problems.push(`${item.id}: horizontal content overflow ${el.scrollWidth-el.clientWidth}px`);
          }catch(e){problems.push(`${item.id}: ${String(e).slice(0,160)}`)}
        }return problems;
      },{start:offset,chunk:ordered.slice(offset,offset+15)});
      report.errors.push(...issues.map(s=>`${viewport.width}px ${s}`));
      inspected+=Math.min(15,192-offset);
      // Capture representative actual Practice cards, not a mock or raw PDF.
      for(const item of ordered.slice(offset,offset+15))if(shots.has(item.id)){
        await page.evaluate(id=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);renderPracticeQuiz()},item.id);
        const image=path.join(dir,`${published ? 'published-' : ''}${item.id}-${viewport.width}.png`);
        await page.waitForTimeout(400); // finish the Practice card transition before visual inspection
        await page.screenshot({path:image,fullPage:false});
      }
    }
    report.viewports.push({width:viewport.width,height:viewport.height,loaded,decodedFigures:refs.length,rendered:inspected,
      screenshotIds:[...shots]});
    // The main site expects a Tailwind CDN global. This sandbox cannot fetch
    // that host; its local Practice styles render independently. Record this
    // known unrelated offline warning rather than treating it as a PDF failure.
    for(const error of errors){
      if(error==='pageerror tailwind is not defined')report.knownPreviewWarnings.push(`${viewport.width}px ${error}`);
      else report.errors.push(`${viewport.width}px ${error}`);
    }
    console.log(`Practical published preview ${viewport.width}px: ${inspected} rendered, ${refs.length} decoded, ${report.errors.length} errors`);
    await context.close();
  }
}finally{await browser.close()}
fs.writeFileSync(path.join(dir,published ? 'published-browser-audit.json' : 'browser-audit.json'),JSON.stringify(report,null,2)+'\n');
assert.deepEqual(report.errors,[]);
console.log(`PASS ${published ? 'published' : 'separate preview'} local desktop/mobile Practical published Practice: 192 visible questions, 35 figures each viewport`);
