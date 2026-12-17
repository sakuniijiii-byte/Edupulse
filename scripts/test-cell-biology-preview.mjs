#!/usr/bin/env node
// Browser smoke test of the isolated UNPUBLISHED Biology candidate overlay.
// A rendering pass does NOT certify that text-layer rows match printed pages.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.CELL_BIOLOGY_PUBLISHED==='1';
const dir=path.join(root,published?'.cache/cell-biology-published':'.cache/cell-biology-preview');
const data=published?path.join(root,'data'):path.join(dir,'data');
fs.mkdirSync(dir,{recursive:true});
const requireBrowser=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'));
const {chromium}=requireBrowser('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'https://edupulse.cc.cd':'http://127.0.0.1:8780');
const names=['cell-cycle-and-cell-division','cell-the-unit-of-life'];
const chapters=['Cell Cycle and Cell Division','Cell: The Unit of Life'];
const expected=names.map(slug=>[1,2,3].flatMap(ex=>JSON.parse(fs.readFileSync(path.join(data,
 `biology-${slug}-allen-pdf-${slug.startsWith('cell-cycle')?'cd':'cl'}-ex${ex}.json`))).questions));
assert.deepEqual(expected.map(rows=>rows.length),[152,192]);
const refs=[...new Set(expected.flat().flatMap(q=>q.img))];assert.equal(refs.length,13);
const report={origin,source:published?'published files at tested origin':'local unpublished candidate overlay — print grids and glyphs audited separately',viewports:[],errors:[],knownPreviewWarnings:[]};
const browser=await chromium.launch({headless:true,
 ...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),
 args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const errors=[];page.on('pageerror',e=>errors.push('pageerror '+e.message));
  const response=await page.goto(`${origin}/index.html?biology-preview=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});
  assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function' && typeof renderPracticeQuiz==='function' && typeof openPracticeSetup==='function',{timeout:30000});
  const decoded=await page.evaluate(async refs=>{
   const bad=[];for(let i=0;i<refs.length;i+=10){await Promise.all(refs.slice(i,i+10).map(async r=>{
    const img=new Image();img.src='/images/'+r;
    try{await img.decode();if(img.naturalWidth<20||img.naturalHeight<20)bad.push(r)}catch{bad.push(r)}
   }))}return bad;
  },refs);assert.deepEqual(decoded,[]);
  const perChapter=[];
  for(let k=0;k<chapters.length;k++){
   const chapter=chapters[k],items=expected[k],byId=new Map(items.map(q=>[q.id,q]));
   const loaded=await page.evaluate(async chapter=>{
    const raw=await loadChapterRaw('Biology',chapter);
    const qs=normalizeQuestions(raw,'Biology',chapter);
    const idx=await (await fetch('/data/practice-bank-index.json')).json();
    return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Biology|'+chapter],
      ids:qs.map(q=>q.id),invalid:EP_BANK_ISSUES.filter(x=>x.includes(chapter))};
   },chapter);
   assert.equal(loaded.raw,items.length);assert.equal(loaded.normalized,items.length);
   assert.equal(loaded.count,items.length);assert.deepEqual(loaded.invalid,[]);
   assert.deepEqual(new Set(loaded.ids),new Set(items.map(q=>q.id)));
   await page.evaluate(async chapter=>{
    openPracticeSetup('Biology',chapter,{length:'all',source:'All'},true);
    const button=document.querySelector('#modalContentSlot [data-value="all"]');
    if(!button)throw Error('Missing All-length setup control');button.click();
    await startConfiguredPractice('Biology',chapter);
   },chapter);
   const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));
   assert.equal(session.length,items.length);
   const ordered=session.map(id=>{const q=byId.get(id);assert.ok(q,id);return q});
   let inspected=0;
   for(let start=0;start<ordered.length;start+=15){
    const problems=await page.evaluate(({start,chunk})=>{
     const errors=[];
     for(let i=0;i<chunk.length;i++){
      const item=chunk[i];try{
       quizState.currentIndex=start+i;renderPracticeQuiz();
       const q=quizState.questions[start+i];
       const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
       const stem=modal?.querySelector('#epq-body .q');
       const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
       if(!stem||choices.length!==4){errors.push(`${item.id}: missing stem/four choices`);continue}
       if(q.id!==item.id||q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1)
        errors.push(`${item.id}: browser content/key mismatch`);
       const imgRefs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
       if(JSON.stringify(imgRefs)!==JSON.stringify(item.img))errors.push(`${item.id}: wrong diagram assignment`);
       if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))errors.push(`${item.id}: figure or math render error`);
       for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)
        errors.push(`${item.id}: overflow ${el.scrollWidth-el.clientWidth}px`);
      }catch(e){errors.push(`${item.id}: ${String(e).slice(0,180)}`)}
     }return errors;
    },{start,chunk:ordered.slice(start,start+15)});
    report.errors.push(...problems.map(s=>`${viewport.width}px ${s}`));inspected+=Math.min(15,ordered.length-start);
   }
   assert.equal(inspected,items.length);
   const shots=k===0?['cd0191','cd0119','cd0081','cd0161']:['cl0182','cl0184','cl0128','cl0134','cl0236','cl0273','cl0285'];
   for(const code of shots){const item=items.find(q=>q.id.endsWith('-'+code));assert.ok(item,code);
    await page.evaluate(id=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);renderPracticeQuiz()},item.id);
    await page.waitForTimeout(300);
    await page.screenshot({path:path.join(dir,`${code}-${viewport.width}.png`),fullPage:false});
   }
   perChapter.push({chapter,loaded:loaded.normalized,rendered:inspected});
  }
  for(const error of errors){
   if(error==='pageerror tailwind is not defined')report.knownPreviewWarnings.push(`${viewport.width}px ${error}`);
   else report.errors.push(`${viewport.width}px ${error}`);
  }
  report.viewports.push({width:viewport.width,height:viewport.height,chapters:perChapter,decodedFigures:refs.length});
  console.log(`${viewport.width}px: ${perChapter.map(x=>x.rendered).join('+')} candidate cards, ${refs.length} diagrams, ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(dir,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');
assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'published origin':'unpublished preview'} desktop/mobile Biology Practice: 344 cards, 13 figures each viewport`);
