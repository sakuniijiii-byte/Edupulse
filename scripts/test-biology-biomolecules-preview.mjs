#!/usr/bin/env node
// Per-chapter desktop/mobile Practice sweep of the UNPUBLISHED Biology Biomolecules overlay.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.BIOLOGY_BIOMOLECULES_PUBLISHED==='1';
const preview=path.join(root,'.cache/five-biology-review',published?'biology-biomolecules-published':'biology-biomolecules-preview');
fs.mkdirSync(preview,{recursive:true});
const data=published?path.join(root,'data'):path.join(preview,'data');
const banks=[1,2,3].map(n=>JSON.parse(fs.readFileSync(path.join(data,`biology-biomolecules-allen-pdf-bbm-ex${n}.json`))));
const items=banks.flatMap(b=>b.questions);
assert.deepEqual(banks.map(b=>b.questions.length),[62,50,67]);
const figures=[...new Set(items.flatMap(q=>q.img))];assert.equal(figures.length,20);
const requireBrowser=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'));
const {chromium}=requireBrowser('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'https://edupulse.cc.cd':'http://127.0.0.1:8784');
const report={origin,status:published?'Published files at tested origin; no claim beyond that origin':'UNPUBLISHED chapter-only overlay, not production verification',
 viewports:[],errors:[],knownPreviewWarnings:[]};
const browser=await chromium.launch({headless:true,
 ...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),
 args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push('pageerror '+e.message));
  const response=await page.goto(`${origin}/index.html?biology-biomolecules-preview=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});
  assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function' && typeof renderPracticeQuiz==='function' && typeof openPracticeSetup==='function',{timeout:30000});
  const bad=await page.evaluate(async refs=>{
   const invalid=[];for(const ref of refs){const img=new Image();img.src='/images/'+ref;
    try{await img.decode();if(img.naturalWidth<20||img.naturalHeight<20)invalid.push(ref)}catch{invalid.push(ref)}}return invalid;
  },figures);assert.deepEqual(bad,[]);
  const chapter='Biomolecules';
  const loaded=await page.evaluate(async chapter=>{
   const raw=await loadChapterRaw('Biology',chapter);
   const qs=normalizeQuestions(raw,'Biology',chapter);
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Biology|'+chapter],
    ids:qs.map(q=>q.id),invalid:EP_BANK_ISSUES.filter(x=>x.includes(chapter))};
  },chapter);
  assert.equal(loaded.raw,179);assert.equal(loaded.normalized,179);assert.equal(loaded.count,179);
  assert.deepEqual(loaded.invalid,[]);
  assert.deepEqual(new Set(loaded.ids),new Set(items.map(q=>q.id)));
  await page.evaluate(async chapter=>{
   openPracticeSetup('Biology',chapter,{length:'all',source:'All'},true);
   const button=document.querySelector('#modalContentSlot [data-value="all"]');
   if(!button)throw Error('Missing All-length setup');button.click();
   await startConfiguredPractice('Biology',chapter);
  },chapter);
  const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));
  assert.equal(session.length,179);
  const byId=new Map(items.map(q=>[q.id,q]));let rendered=0;
  for(let start=0;start<session.length;start+=15){
   const problems=await page.evaluate(({start,expected})=>{
    const errors=[];
    for(let i=0;i<expected.length;i++){
     const item=expected[i];try{
      quizState.currentIndex=start+i;renderPracticeQuiz();
      const q=quizState.questions[start+i];
      const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
      const stem=modal?.querySelector('#epq-body .q');const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
      if(!stem||choices.length!==4){errors.push(`${item.id}: missing stem/options`);continue}
      if(q.id!==item.id||q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1)
       errors.push(`${item.id}: browser text/key mismatch`);
      const refs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
      if(JSON.stringify(refs)!==JSON.stringify(item.img))errors.push(`${item.id}: table image mismatch`);
      if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))errors.push(`${item.id}: render error`);
      for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)
       errors.push(`${item.id}: overflow ${el.scrollWidth-el.clientWidth}px`);
     }catch(e){errors.push(`${item.id}: ${String(e).slice(0,180)}`)}
    }return errors;
   },{start,expected:session.slice(start,start+15).map(id=>byId.get(id))});
   report.errors.push(...problems.map(s=>`${viewport.width}px ${s}`));rendered+=Math.min(15,session.length-start);
  }
  assert.equal(rendered,179);
  for(const id of ['ex1-q010','ex2-q005','ex2-q007','ex2-q011','ex3-q020','ex3-q030','ex3-q060','ex3-q065']){
   const item=items.find(q=>q.id.endsWith(id));assert.ok(item,id);
   await page.evaluate(id=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);renderPracticeQuiz()},item.id);
   await page.waitForTimeout(250);
   await page.screenshot({path:path.join(preview,`${id}-${viewport.width}.png`),fullPage:false});
  }
  for(const error of pageErrors){if(error==='pageerror tailwind is not defined')report.knownPreviewWarnings.push(`${viewport.width}px ${error}`);
   else report.errors.push(`${viewport.width}px ${error}`)}
  report.viewports.push({...viewport,loaded:loaded.normalized,rendered,decodedFigures:figures.length});
  console.log(`${viewport.width}px: ${rendered} cards and ${figures.length} table crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');
assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'published-origin':'unpublished-preview'} Biology Biomolecules Practice: 179 cards and 20 crops at both viewports`);
