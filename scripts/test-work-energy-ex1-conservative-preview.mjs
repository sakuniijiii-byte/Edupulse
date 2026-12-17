#!/usr/bin/env node
// Exercise I Q36–49 in the full 76-card overlay or locally published 102-card chapter.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.WORK_ENERGY_EX1_CONSERVATIVE_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'work-energy-ex1-conservative-published':'work-energy-ex1-conservative');
fs.mkdirSync(preview,{recursive:true});
const file='physics-work-energy-and-power-allen-pdf-work-energy-ex1z04.json';
const bank=JSON.parse(fs.readFileSync(path.join(published?path.join(root,'data'):path.join(preview,'data'),file)));
const items=bank.questions;assert.deepEqual(items.map(q=>q.no),[36,37,38,39,40,41,42,43,44,45,46,47,48,49]);
const old=['ex1','ex1z01','ex1z02','ex1z03','ex2','ex3'].flatMap(x=>JSON.parse(fs.readFileSync(path.join(root,'data',`physics-work-energy-and-power-allen-pdf-work-energy-${x}.json`))).questions);
const power=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z05.json'))).questions:[];
const dashed=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'))).questions:[];
const graphMatch=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'))).questions:[];
const refs=[...new Set(items.flatMap(q=>[...q.img,...q.optionImages.flat()]))];assert.equal(refs.length,7);
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'http://127.0.0.1:8819':'http://127.0.0.1:8818');
const report={origin,status:published?'Published origin; production not verified':'UNPUBLISHED overlay; production not verified',viewports:[],errors:[]};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push(e.message));
  const response=await page.goto(`${origin}/index.html?ex1-conservative=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function'&&typeof renderPracticeQuiz==='function');
  const bad=await page.evaluate(async refs=>{
   const invalid=[];for(const ref of refs){const img=new Image();img.src='/images/'+ref;
    try{await img.decode();if(img.naturalWidth<40||img.naturalHeight<40)invalid.push(ref)}catch{invalid.push(ref)}}return invalid;
  },refs);assert.deepEqual(bad,[]);
  const loaded=await page.evaluate(async()=>{
   const raw=await loadChapterRaw('Physics','Work, Energy and Power');
   const qs=normalizeQuestions(raw,'Physics','Work, Energy and Power');
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,ids:qs.map(q=>q.id),count:idx.chapterCounts['Physics|Work, Energy and Power'],
    issues:EP_BANK_ISSUES.filter(x=>x.includes('Work, Energy and Power'))};
  });
  assert.deepEqual([loaded.raw,loaded.normalized,loaded.count],[published?104:76,published?104:76,published?104:76]);assert.deepEqual(loaded.issues,[]);
  assert.deepEqual(new Set(loaded.ids),new Set([...old,...items,...power,...dashed,...graphMatch].map(q=>q.id)));
  await page.evaluate(async()=>{openPracticeSetup('Physics','Work, Energy and Power',{length:'all',source:'All'},true);
   const button=document.querySelector('#modalContentSlot [data-value="all"]');
   if(!button)throw Error('Missing All-length setup');button.click();await startConfiguredPractice('Physics','Work, Energy and Power');});
  const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));assert.equal(session.length,published?104:76);
  let rendered=0;
  for(const item of items){
   const issue=await page.evaluate(item=>{
    const problems=[];const n=quizState.questions.findIndex(q=>q.id===item.id);if(n<0)return ['missing id'];
    quizState.currentIndex=n;renderPracticeQuiz();const q=quizState.questions[n];
    const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
    const stem=modal?.querySelector('#epq-body .q');const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
    if(!stem||choices.length!==4)return ['stem or choices missing'];
    if(q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1||q.no!==item.no)problems.push('text/key/source number mismatch');
    if(![...modal.querySelectorAll('.chips .cp')].some(el=>el.textContent===`PDF Q${item.no}`))problems.push('printed number badge missing');
    const stemRefs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
    const optRefs=choices.map(el=>[...el.querySelectorAll('.ep-opt-img[data-want]')].map(img=>img.dataset.want));
    if(JSON.stringify(stemRefs)!==JSON.stringify(item.img))problems.push('stem plot mismatch');
    if(JSON.stringify(optRefs)!==JSON.stringify(item.optionImages))problems.push('ordered choice plots mismatch');
    if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))problems.push('math/image error');
    for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)problems.push('horizontal overflow');
    return problems;
   },item);
   report.errors.push(...issue.map(x=>`${viewport.width}px ${item.id}: ${x}`));rendered++;
   if(item.img.length||item.optionImages.flat().length)await page.waitForFunction(()=>[...document.querySelectorAll('#epq-ops .ep-opt-img,.ep-figs img')].every(img=>img.complete&&img.naturalWidth>25),undefined,{timeout:15000});
   await page.evaluate(()=>{document.getElementById('epq-body').scrollTop=0});
   await page.waitForTimeout(250);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}.png`),fullPage:true});
   await page.evaluate(()=>{const body=document.getElementById('epq-body');body.scrollTop=body.scrollHeight});
   await page.waitForTimeout(90);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}-bottom.png`),fullPage:true});
  }
  const feedback=await page.evaluate(()=>{
   const out=[];for(const [id,selected,correct] of [['physics-work-energy-pdf-ex1-q036',0,3],['physics-work-energy-pdf-ex1-q041',0,0]]){
    quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);quizState.userAnswers={};renderPracticeQuiz();
    document.querySelector(`#epq-ops .op[data-o="${selected}"]`).click();const ops=[...document.querySelectorAll('#epq-ops .op')];
    out.push({checked:ops[selected].getAttribute('aria-checked'),correct:ops[correct].classList.contains('ok'),
     wrong:selected===correct||ops[selected].classList.contains('no'),feedback:document.getElementById('epq-live')?.textContent});
   }return out;
  });
  assert(feedback.every(x=>x.checked==='true'&&x.correct&&x.wrong&&/Answer [AD]/.test(x.feedback)));
  report.errors.push(...pageErrors.filter(x=>x!=='tailwind is not defined').map(x=>`${viewport.width}px ${x}`));
  report.viewports.push({...viewport,loaded:loaded.normalized,rendered,decodedFigures:refs.length});
  console.log(`${viewport.width}px: ${rendered} Exercise I cards in ${loaded.normalized}-card chapter, ${refs.length} crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'local-published':'unpublished'} Work/Energy Exercise I Q36–49 at both viewports`);
