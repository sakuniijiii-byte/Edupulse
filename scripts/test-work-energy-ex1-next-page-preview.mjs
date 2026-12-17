#!/usr/bin/env node
// Check nine Exercise I cards within the full 45-card Work/Energy chapter.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.WORK_ENERGY_EX1_NEXT_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'work-energy-ex1-next-page-published':'work-energy-ex1-next-page');
fs.mkdirSync(preview,{recursive:true});
const filename='physics-work-energy-and-power-allen-pdf-work-energy-ex1z01.json';
const bank=JSON.parse(fs.readFileSync(path.join(published?path.join(root,'data'):path.join(preview,'data'),filename)));
const items=bank.questions;assert.deepEqual(items.map(q=>q.no),[9,10,11,12,13,14,15,16,17]);
const first=JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1.json'))).questions;
const old=[2,3].flatMap(ex=>JSON.parse(fs.readFileSync(path.join(root,'data',`physics-work-energy-and-power-allen-pdf-work-energy-ex${ex}.json`))).questions);
const kinetic=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z02.json'))).questions:[];
const graphs=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z03.json'))).questions:[];
const conservative=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z04.json'))).questions:[];
const power=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z05.json'))).questions:[];
const dashed=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'))).questions:[];
const graphMatch=published?JSON.parse(fs.readFileSync(path.join(root,'data','physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'))).questions:[];
const expectedCount=published?104:45;
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'http://127.0.0.1:8813':'http://127.0.0.1:8812');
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
   const sizes=[];let decoded=true;for(const n of [14,17]){const img=new Image();img.src='/images/pdf-figures/physics-work-energy-ex1-q'+String(n).padStart(3,'0')+'.png';try{await img.decode()}catch{decoded=false}sizes.push([img.naturalWidth,img.naturalHeight])}
   return {raw:raw.length,normalized:qs.length,ids:qs.map(q=>q.id),count:idx.chapterCounts['Physics|Work, Energy and Power'],
    issues:EP_BANK_ISSUES.filter(x=>x.includes('Work, Energy and Power')),decoded,sizes};
  });
  assert.deepEqual([loaded.raw,loaded.normalized,loaded.count],[expectedCount,expectedCount,expectedCount]);assert.deepEqual(loaded.issues,[]);
  assert.equal(loaded.decoded,true);assert(loaded.sizes.every(size=>size.every(x=>x>25)));
  assert.deepEqual(new Set(loaded.ids),new Set([...first,...items,...kinetic,...graphs,...conservative,...power,...dashed,...graphMatch,...old].map(q=>q.id)));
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
   const out=[];for(const [id,selected,correct] of [['physics-work-energy-pdf-ex1-q009',0,2],['physics-work-energy-pdf-ex1-q017',3,3]]){
    quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);quizState.userAnswers={};renderPracticeQuiz();
    document.querySelector(`#epq-ops .op[data-o="${selected}"]`).click();const ops=[...document.querySelectorAll('#epq-ops .op')];
    out.push({checked:ops[selected].getAttribute('aria-checked'),correct:ops[correct].classList.contains('ok'),
     wrong:selected===correct||ops[selected].classList.contains('no'),feedback:document.getElementById('epq-live')?.textContent});
   }return out;
  });
  assert(feedback.every(x=>x.checked==='true'&&x.correct&&x.wrong&&/Answer [CD]/.test(x.feedback)));
  report.errors.push(...pageErrors.filter(x=>x!=='tailwind is not defined').map(x=>`${viewport.width}px ${x}`));
  report.viewports.push({...viewport,loaded:loaded.normalized,rendered,decodedFigures:2});
  console.log(`${viewport.width}px: ${rendered} Exercise I cards in ${loaded.normalized}-card chapter, 2 crops; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'local-published':'unpublished'} Work/Energy Exercise I Q9–17 at both viewports`);
