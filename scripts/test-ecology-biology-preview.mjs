#!/usr/bin/env node
// Desktop/mobile sweep of the Ecology split, either unpublished overlay or published origin.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.ECOLOGY_PUBLISHED==='1';
const preview=path.join(root,'.cache/five-biology-review',published?'ecology-published':'ecology-preview');
fs.mkdirSync(preview,{recursive:true});
const data=published?path.join(root,'data'):path.join(preview,'data');
const chapters=['Organisms and Populations','Ecosystem','Biodiversity and Conservation'];
const banks=fs.readdirSync(data).filter(x=>/^biology-(?:organisms-and-populations|ecosystem|biodiversity-and-conservation)-allen-pdf-eco-ex[123]\.json$/.test(x)).map(x=>JSON.parse(fs.readFileSync(path.join(data,x))));
assert.equal(banks.length,9);
const all=banks.flatMap(x=>x.questions);
assert.equal(all.length,293);
const expected=new Map(all.map(q=>[q.id,q]));assert.equal(expected.size,293);
const figures=[...new Set(all.flatMap(q=>q.img))];assert.equal(figures.length,18);
const audit=JSON.parse(fs.readFileSync(published?path.join(data,'pdf-ecology-biology-source-review.json'):path.join(preview,'source-audit.json')));
assert.equal(audit.held.length,25);assert.equal(audit.routing_approved,published);
const requireBrowser=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'));
const {chromium}=requireBrowser('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'https://edupulse.cc.cd':'http://127.0.0.1:8788');
const report={origin,status:published?'Published files at tested origin; no claim beyond that origin':'UNPUBLISHED routing and rendering preview, not production verification',viewports:[],errors:[]};
const browser=await chromium.launch({headless:true,
 ...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),
 args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push('pageerror '+e.message));
  const response=await page.goto(`${origin}/index.html?ecology-preview=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});
  assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function' && typeof renderPracticeQuiz==='function' && typeof openPracticeSetup==='function',{timeout:30000});
  const bad=await page.evaluate(async refs=>{
   const invalid=[];for(const ref of refs){const img=new Image();img.src='/images/'+ref;
    try{await img.decode();if(img.naturalWidth<20||img.naturalHeight<20)invalid.push(ref)}catch{invalid.push(ref)}}return invalid;
  },figures);assert.deepEqual(bad,[]);
  let rendered=0;
  for(const chapter of chapters){
   const items=all.filter(q=>q.c===chapter);
   const loaded=await page.evaluate(async chapter=>{
    const raw=await loadChapterRaw('Biology',chapter);
    const qs=normalizeQuestions(raw,'Biology',chapter);
    const idx=await(await fetch('/data/practice-bank-index.json')).json();
    return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Biology|'+chapter],
     ids:qs.map(q=>q.id),invalid:EP_BANK_ISSUES.filter(x=>x.includes(chapter))};
   },chapter);
   assert.equal(loaded.raw,items.length);assert.equal(loaded.normalized,items.length);
   assert.equal(loaded.count,items.length);assert.deepEqual(loaded.invalid,[]);
   assert.deepEqual(new Set(loaded.ids),new Set(items.map(q=>q.id)));
   await page.evaluate(async chapter=>{
    openPracticeSetup('Biology',chapter,{length:'all',source:'All'},true);
    const button=document.querySelector('#modalContentSlot [data-value="all"]');
    if(!button)throw Error('Missing All-length setup');button.click();
    await startConfiguredPractice('Biology',chapter);
   },chapter);
   const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));
   assert.equal(session.length,items.length);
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
       if(JSON.stringify(refs)!==JSON.stringify(item.img))errors.push(`${item.id}: image mismatch`);
       if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))errors.push(`${item.id}: render error`);
       for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)
        errors.push(`${item.id}: overflow ${el.scrollWidth-el.clientWidth}px`);
      }catch(e){errors.push(`${item.id}: ${String(e).slice(0,180)}`)}
     }return errors;
    },{start,expected:session.slice(start,start+15).map(id=>expected.get(id))});
    report.errors.push(...problems.map(s=>`${viewport.width}px ${s}`));rendered+=Math.min(15,session.length-start);
   }
   const sample=items.find(q=>q.img.length)??items[0];
   await page.evaluate(id=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);renderPracticeQuiz()},sample.id);
   await page.waitForTimeout(250);
   await page.screenshot({path:path.join(preview,`${chapter.toLowerCase().replaceAll(' ','-')}-${viewport.width}.png`),fullPage:false});
  }
  for(const error of pageErrors)if(error!=='pageerror tailwind is not defined')report.errors.push(`${viewport.width}px ${error}`);
  report.viewports.push({...viewport,rendered,decodedFigures:figures.length});
  console.log(`${viewport.width}px: ${rendered} cards and ${figures.length} crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');
assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'published-origin':'unpublished-preview'} Ecology split: 293 cards and 18 crops at both viewports; 25 held`);
