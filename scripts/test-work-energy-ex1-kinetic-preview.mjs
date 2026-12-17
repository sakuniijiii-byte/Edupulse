#!/usr/bin/env node
// Check seven Exercise I cards within the full published Work/Energy chapter.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.WORK_ENERGY_EX1_KINETIC_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'work-energy-ex1-kinetic-published':'work-energy-ex1-kinetic');
fs.mkdirSync(preview,{recursive:true});
const filename='physics-work-energy-and-power-allen-pdf-work-energy-ex1z02.json';
const bank=JSON.parse(fs.readFileSync(path.join(published?path.join(root,'data'):path.join(preview,'data'),filename)));
const items=bank.questions;assert.deepEqual(items.map(q=>q.no),[19,20,21,22,23,24,25]);
const first=JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1.json'))).questions;
const middle=JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z01.json'))).questions;
const old=[2,3].flatMap(ex=>JSON.parse(fs.readFileSync(path.join(root,'data',`physics-work-energy-and-power-allen-pdf-work-energy-ex${ex}.json`))).questions);
const graphs=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z03.json'))).questions:[];
const conservative=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z04.json'))).questions:[];
const power=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z05.json'))).questions:[];
const dashed=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'))).questions:[];
const graphMatch=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'))).questions:[];
const expectedCount=published?104:52;
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'http://127.0.0.1:8815':'http://127.0.0.1:8814');
const report={origin,status:published?'Published local origin; production not verified':'UNPUBLISHED overlay; production not verified',viewports:[],errors:[]};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push(e.message));
  let response=await page.goto(`${origin}/index.html?ex1-first-page=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function'&&typeof renderPracticeQuiz==='function');
  const loaded=await page.evaluate(async()=>{
   const raw=await loadChapterRaw('Physics','Work, Energy and Power');
   const qs=normalizeQuestions(raw,'Physics','Work, Energy and Power');
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,ids:qs.map(q=>q.id),count:idx.chapterCounts['Physics|Work, Energy and Power'],
    issues:EP_BANK_ISSUES.filter(x=>x.includes('Work, Energy and Power'))};
  });
  assert.deepEqual([loaded.raw,loaded.normalized,loaded.count],[expectedCount,expectedCount,expectedCount]);assert.deepEqual(loaded.issues,[]);
  assert(items.every(q=>q.img.length===0&&q.optionImages.every(refs=>refs.length===0)));
  assert.deepEqual(new Set(loaded.ids),new Set([...first,...middle,...items,...graphs,...conservative,...power,...dashed,...graphMatch,...old].map(q=>q.id)));
  await page.evaluate(async()=>{openPracticeSetup('Physics','Work, Energy and Power',{length:'all',source:'All'},true);
   const button=document.querySelector('#modalContentSlot [data-value="all"]');
   if(!button)throw Error('Missing All-length setup');button.click();await startConfiguredPractice('Physics','Work, Energy and Power');});
  const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));assert.equal(session.length,expectedCount);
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
    const refs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
    if(JSON.stringify(refs)!==JSON.stringify(item.img))problems.push('figure slot mismatch');
    if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))problems.push('math/image error');
    for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)problems.push('horizontal overflow');
    return problems;
   },item);
   report.errors.push(...issue.map(x=>`${viewport.width}px ${item.id}: ${x}`));rendered++;
   await page.waitForTimeout(350);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}.png`),fullPage:true});
   await page.evaluate(()=>{const body=document.getElementById('epq-body');body.scrollTop=body.scrollHeight});
   await page.waitForTimeout(80);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}-bottom.png`),fullPage:true});
  }
  const feedback=await page.evaluate(()=>{
   const out=[];for(const [id,selected,correct] of [['physics-work-energy-pdf-ex1-q019',0,1],['physics-work-energy-pdf-ex1-q025',0,0]]){
    quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);quizState.userAnswers={};renderPracticeQuiz();
    document.querySelector(`#epq-ops .op[data-o="${selected}"]`).click();const ops=[...document.querySelectorAll('#epq-ops .op')];
    out.push({checked:ops[selected].getAttribute('aria-checked'),correct:ops[correct].classList.contains('ok'),
     wrong:selected===correct||ops[selected].classList.contains('no'),feedback:document.getElementById('epq-live')?.textContent});
   }return out;
  });
  assert(feedback.every(x=>x.checked==='true'&&x.correct&&x.wrong&&/Answer [AB]/.test(x.feedback)));
  report.errors.push(...pageErrors.filter(x=>x!=='tailwind is not defined').map(x=>`${viewport.width}px ${x}`));
  report.viewports.push({...viewport,loaded:loaded.normalized,rendered,decodedFigures:0});
  console.log(`${viewport.width}px: ${rendered} Exercise I cards in ${loaded.normalized}-card chapter, 0 crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'local-published':'unpublished'} Work/Energy Exercise I Q19–25 at both viewports`);
