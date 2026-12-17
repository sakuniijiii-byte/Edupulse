#!/usr/bin/env node
// Desktop/mobile Practice sweep for the UNPUBLISHED partial Work/Energy overlay.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.WORK_ENERGY_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'work-energy-published':'work-energy-partial-preview');
fs.mkdirSync(preview,{recursive:true});
const data=published?path.join(root,'data'):path.join(preview,'data');
const banks=[2,3].map(n=>JSON.parse(fs.readFileSync(path.join(data,`physics-work-energy-and-power-allen-pdf-work-energy-ex${n}.json`))));
const items=banks.flatMap(b=>b.questions);
assert.deepEqual(banks.map(b=>b.questions.length),[16,13]);
const figures=[...new Set(items.flatMap(q=>q.img))];assert.equal(figures.length,5);
const requireBrowser=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'));
const {chromium}=requireBrowser('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'http://127.0.0.1:8798':'http://127.0.0.1:8797');
const report={origin,status:published?'Published files at tested origin; not public verification':'UNPUBLISHED chapter-only overlay, not production verification',
 viewports:[],errors:[],knownWarnings:[]};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),
 args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push('pageerror '+e.message));
  const response=await page.goto(`${origin}/index.html?work-energy-partial-preview=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});
  assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function' && typeof renderPracticeQuiz==='function' && typeof openPracticeSetup==='function',{timeout:30000});
  const bad=await page.evaluate(async refs=>{
   const invalid=[];for(const ref of refs){const img=new Image();img.src='/images/'+ref;
    try{await img.decode();if(img.naturalWidth<20||img.naturalHeight<20)invalid.push(ref)}catch{invalid.push(ref)}}return invalid;
  },figures);assert.deepEqual(bad,[]);
  const chapter='Work, Energy and Power';const loaded=await page.evaluate(async chapter=>{
   const raw=await loadChapterRaw('Physics',chapter);const qs=normalizeQuestions(raw,'Physics',chapter);
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Physics|'+chapter],ids:qs.map(q=>q.id),
           invalid:EP_BANK_ISSUES.filter(x=>x.includes(chapter))};
  },chapter);
  const expectedCount=published?104:29;
  assert.equal(loaded.raw,expectedCount);assert.equal(loaded.normalized,expectedCount);assert.equal(loaded.count,expectedCount);
  const ex1=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1.json'))).questions:[];
  const later=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z01.json'))).questions:[];
  const kinetic=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z02.json'))).questions:[];
  const graphs=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z03.json'))).questions:[];
  const conservative=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z04.json'))).questions:[];
const power=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z05.json'))).questions:[];
const dashed=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'))).questions:[];
const graphMatch=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'))).questions:[];
  assert.deepEqual(loaded.invalid,[]);assert.deepEqual(new Set(loaded.ids),new Set([...ex1,...later,...kinetic,...graphs,...conservative,...power,...dashed,...graphMatch,...items].map(q=>q.id)));
  await page.evaluate(async chapter=>{
   openPracticeSetup('Physics',chapter,{length:'all',source:'All'},true);
   const button=document.querySelector('#modalContentSlot [data-value="all"]');
   if(!button)throw Error('Missing All-length setup');button.click();await startConfiguredPractice('Physics',chapter);
  },chapter);
  const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));assert.equal(session.length,expectedCount);
  let rendered=0;
  for(let start=0;start<29;start+=15){
   const problems=await page.evaluate(expected=>{
    const errors=[];
    for(let i=0;i<expected.length;i++){
     const item=expected[i];try{
      const index=quizState.questions.findIndex(q=>q.id===item.id);
      if(index<0){errors.push(`${item.id}: not in practice session`);continue}
      quizState.currentIndex=index;renderPracticeQuiz();const q=quizState.questions[index];
      const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
      const stem=modal?.querySelector('#epq-body .q');const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
      if(!stem||choices.length!==4){errors.push(`${item.id}: missing stem/options`);continue}
      if(q.id!==item.id||q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1)
       errors.push(`${item.id}: browser text/key mismatch`);
      const refs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
      if(JSON.stringify(refs)!==JSON.stringify(item.img))errors.push(`${item.id}: image mismatch`);
      if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))errors.push(`${item.id}: math/render error`);
      for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)
       errors.push(`${item.id}: overflow ${el.scrollWidth-el.clientWidth}px`);
     }catch(e){errors.push(`${item.id}: ${String(e).slice(0,180)}`)}
    }return errors;
   },items.slice(start,start+15));
   report.errors.push(...problems.map(s=>`${viewport.width}px ${s}`));rendered+=Math.min(15,29-start);
  }
  // Keep a viewport screenshot for every question for source-vs-UI manual review.
  for(const item of items){
   await page.evaluate(id=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);renderPracticeQuiz()},item.id);
   await page.waitForTimeout(350);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}.png`),fullPage:true});
   await page.evaluate(()=>{const body=document.getElementById('epq-body');body.scrollTop=body.scrollHeight});
   await page.waitForTimeout(80);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}-bottom.png`),fullPage:true});
  }
  const interactions=await page.evaluate(()=>{
   const out=[];
   for(const [id,selected,correct] of [["physics-work-energy-pdf-ex2-q001",0,3],["physics-work-energy-pdf-ex3-q013",3,3]]){
    quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);quizState.userAnswers={};renderPracticeQuiz();
    document.querySelector(`#epq-ops .op[data-o="${selected}"]`).click();
    const options=[...document.querySelectorAll('#epq-ops .op')];
    out.push({chosen:options[selected].getAttribute('aria-checked'),
      correct:options[correct].classList.contains('ok'),
      wrong:selected===correct || options[selected].classList.contains('no'),
      feedback:document.getElementById('epq-live')?.textContent});
   }return out;
  });
  assert(interactions.every(x=>x.chosen==='true'&&x.correct&&x.wrong&&/Answer [AD]/.test(x.feedback)));
  for(const error of pageErrors){if(error==='pageerror tailwind is not defined')report.knownWarnings.push(`${viewport.width}px ${error}`);
   else report.errors.push(`${viewport.width}px ${error}`)}
  report.viewports.push({...viewport,loaded:loaded.normalized,rendered,decodedFigures:figures.length});
  console.log(`${viewport.width}px: ${rendered} Work/Energy cards, ${figures.length} crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');
assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'published-origin':'unpublished-preview'} Physics Work/Energy: 29 cards and 5 crops at both viewports`);
