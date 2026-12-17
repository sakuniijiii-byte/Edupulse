#!/usr/bin/env node
// Desktop/mobile Practice sweep for the UNPUBLISHED Exercise I overlay.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.CIRCULAR_EX1_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'circular-ex1-published':'circular-ex1-preview');
fs.mkdirSync(preview,{recursive:true});
const data=published?path.join(root,'data'):path.join(preview,'data');
const banks=[JSON.parse(fs.readFileSync(path.join(data,'physics-motion-in-a-plane-allen-pdf-circular-ex1.json')))];
const items=banks.flatMap(b=>b.questions);
assert.deepEqual(banks.map(b=>b.questions.length),[64]);
const figures=[...new Set(items.flatMap(q=>q.img))];assert.equal(figures.length,5);
const requireBrowser=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'));
const {chromium}=requireBrowser('playwright-core');
const origin=process.env.SITE_ORIGIN||'http://127.0.0.1:8795';
const report={origin,status:published?'Published bank at tested origin; origin alone is not production verification':'UNPUBLISHED Exercise I overlay, not production verification',
 viewports:[],errors:[],knownWarnings:[]};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),
 args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push('pageerror '+e.message));
  const response=await page.goto(`${origin}/index.html?circular-partial-preview=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});
  assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function' && typeof renderPracticeQuiz==='function' && typeof openPracticeSetup==='function',{timeout:30000});
  const bad=await page.evaluate(async refs=>{
   const invalid=[];for(const ref of refs){const img=new Image();img.src='/images/'+ref;
    try{await img.decode();if(img.naturalWidth<20||img.naturalHeight<20)invalid.push(ref)}catch{invalid.push(ref)}}return invalid;
  },figures);assert.deepEqual(bad,[]);
  const chapter='Motion in a Plane';const loaded=await page.evaluate(async chapter=>{
   const raw=await loadChapterRaw('Physics',chapter);const qs=normalizeQuestions(raw,'Physics',chapter);
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Physics|'+chapter],ids:qs.map(q=>q.id),
           invalid:EP_BANK_ISSUES.filter(x=>x.includes(chapter))};
  },chapter);
  assert.equal(loaded.raw,89);assert.equal(loaded.normalized,89);assert.equal(loaded.count,89);
  assert.deepEqual(loaded.invalid,[]);assert.ok(items.every(q=>loaded.ids.includes(q.id)));assert.equal(new Set(loaded.ids).size,89);
  await page.evaluate(async chapter=>{
   openPracticeSetup('Physics',chapter,{length:'all',source:'All'},true);
   const button=document.querySelector('#modalContentSlot [data-value="all"]');
   if(!button)throw Error('Missing All-length setup');button.click();await startConfiguredPractice('Physics',chapter);
  },chapter);
  const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));assert.equal(session.length,89);
  const byId=new Map(items.map(q=>[q.id,q]));let rendered=0;
  for(let start=0;start<89;start+=15){
   const problems=await page.evaluate(({start,expected})=>{
    const errors=[];
    for(let i=0;i<expected.length;i++){
     const item=expected[i];if(!item)continue;try{
      quizState.currentIndex=start+i;renderPracticeQuiz();const q=quizState.questions[start+i];
      const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
      const stem=modal?.querySelector('#epq-body .q');const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
      if(!stem||choices.length!==4){errors.push(`${item.id}: missing stem/options`);continue}
      if(item&&(q.id!==item.id||q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1))
       errors.push(`${item.id}: browser text/key mismatch`);
      const refs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
      if(JSON.stringify(refs)!==JSON.stringify(item.img))errors.push(`${item.id}: image mismatch`);
      if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))errors.push(`${item.id}: math/render error`);
      for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)
       errors.push(`${item.id}: overflow ${el.scrollWidth-el.clientWidth}px`);
     }catch(e){errors.push(`${item.id}: ${String(e).slice(0,180)}`)}
    }return errors;
   },{start,expected:session.slice(start,start+15).map(id=>byId.get(id)||null)});
   report.errors.push(...problems.map(s=>`${viewport.width}px ${s}`));rendered+=session.slice(start,start+15).filter(id=>byId.has(id)).length;
  }
  for(const suffix of ['ex1-q001','ex1-q008','ex1-q011','ex1-q026','ex1-q031','ex1-q045','ex1-q049','ex1-q054','ex1-q058','ex1-q060','ex1-q061','ex1-q064']){
   const item=items.find(q=>q.id.endsWith(suffix));assert.ok(item,suffix);
   await page.evaluate(id=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);renderPracticeQuiz()},item.id);
   await page.waitForTimeout(200);
   await page.screenshot({path:path.join(preview,`${suffix}-${viewport.width}.png`),fullPage:false});
  }
  assert.equal(rendered,64);
  for(const error of pageErrors){if(error==='pageerror tailwind is not defined')report.knownWarnings.push(`${viewport.width}px ${error}`);
   else report.errors.push(`${viewport.width}px ${error}`)}
  report.viewports.push({...viewport,loaded:loaded.normalized,rendered,decodedFigures:figures.length});
  console.log(`${viewport.width}px: ${rendered} staged Exercise I cards in an 89-card chapter, ${figures.length} crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');
assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'published-origin':'UNPUBLISHED'} Physics Circular Motion: 64 Exercise I cards, 25 II/III cards, 5 Exercise I crops at both viewports`);
