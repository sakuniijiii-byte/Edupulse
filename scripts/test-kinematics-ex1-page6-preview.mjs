#!/usr/bin/env node
// UI gate for Kinematics I p.6, unpublished overlay or built site (not production).
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.KINEMATICS_EX1_PAGE6_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'kinematics-ex1-page6-published':'kinematics-ex1-page6-preview');
fs.mkdirSync(preview,{recursive:true});
const file='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z04.json';
const bank=JSON.parse(fs.readFileSync(path.join(published?path.join(root,'data'):path.join(preview,'data'),file)));
assert.deepEqual(bank.questions.map(q=>q.no),Array.from({length:13},(_,i)=>i+46));
const refs=[...new Set(bank.questions.flatMap(q=>[...q.img,...q.optionImages.flat()]))];assert.equal(refs.length,0);
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'http://127.0.0.1:8869':'http://127.0.0.1:8868');
const report={origin,status:published?'Published local origin, production not verified':'UNPUBLISHED overlay; production not verified',viewports:[],errors:[]};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push(e.message));
  const response=await page.goto(`${origin}/index.html?kinematics-p6=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function'&&typeof renderPracticeQuiz==='function');
  const loaded=await page.evaluate(async()=>{
   const raw=await loadChapterRaw('Physics','Motion in a Straight Line');const qs=normalizeQuestions(raw,'Physics','Motion in a Straight Line');
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,ids:qs.map(q=>q.id),count:idx.chapterCounts['Physics|Motion in a Straight Line'],
     issues:EP_BANK_ISSUES.filter(x=>x.includes('Motion in a Straight Line'))};
  });
  assert.deepEqual([loaded.raw,loaded.normalized,loaded.count],[45,45,45]);assert.deepEqual(loaded.issues,[]);
  assert.equal(new Set(loaded.ids).size,45);assert(bank.questions.every(q=>loaded.ids.includes(q.id)));
  await page.evaluate(async()=>{openPracticeSetup('Physics','Motion in a Straight Line',{length:'all',source:'All'},true);
    const button=document.querySelector('#modalContentSlot [data-value="all"]');
    if(!button)throw Error('Missing All-length setup');button.click();await startConfiguredPractice('Physics','Motion in a Straight Line');});
  const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));assert.equal(session.length,45);
  for(const item of bank.questions){
   const issue=await page.evaluate(item=>{
    const problems=[];const n=quizState.questions.findIndex(q=>q.id===item.id);if(n<0)return ['missing id'];
    quizState.currentIndex=n;renderPracticeQuiz();const q=quizState.questions[n];
    const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
    const stem=modal?.querySelector('#epq-body .q');const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
    if(!stem||choices.length!==4)return ['stem or choices missing'];
    if(q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1||q.no!==item.no)problems.push('text/key/number mismatch');
    if(!q.note.includes(`Q${item.no} · PDF p.6`))problems.push('source number/page note missing');
    if(item.no!==n+1&&![...modal.querySelectorAll('.chips .cp')].some(el=>el.textContent===`PDF Q${item.no}`))problems.push('printed number badge missing');
    const stemRefs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
    const optRefs=choices.map(el=>[...el.querySelectorAll('.ep-opt-img[data-want]')].map(img=>img.dataset.want));
    if(JSON.stringify(stemRefs)!==JSON.stringify(item.img))problems.push('stem figure mismatch');
    if(JSON.stringify(optRefs)!==JSON.stringify(item.optionImages))problems.push('ordered choice figure mismatch');
    if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))problems.push('math/image error');
    for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)problems.push('horizontal overflow');
    return problems;
   },item);
   report.errors.push(...issue.map(x=>`${viewport.width}px Q${item.no}: ${x}`));
   await page.evaluate(()=>{document.getElementById('epq-body').scrollTop=0});await page.waitForTimeout(120);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}.png`),fullPage:true});
   await page.evaluate(()=>{const body=document.getElementById('epq-body');body.scrollTop=body.scrollHeight});await page.waitForTimeout(60);
   await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}-bottom.png`),fullPage:true});
  }
  for(const no of [46,52,57,58]){
   const item=bank.questions.find(q=>q.no===no);
   const feedback=await page.evaluate(({id,key})=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);quizState.userAnswers={};renderPracticeQuiz();
    const op=document.querySelector(`#epq-ops .op[data-o="${key-1}"]`);op.click();
    return {selected:op.getAttribute('aria-checked'),ok:op.classList.contains('ok'),feedback:document.getElementById('epq-live')?.textContent}}, {id:item.id,key:item.a});
   assert(feedback.selected==='true'&&feedback.ok&&/Answer [A-D]/.test(feedback.feedback),JSON.stringify(feedback));
  }
  report.errors.push(...pageErrors.filter(x=>x!=='tailwind is not defined').map(x=>`${viewport.width}px ${x}`));
  report.viewports.push({...viewport,rendered:13,chapters:{'Motion in a Straight Line':45},decodedFigures:refs.length});
  console.log(`${viewport.width}px: 13 Kinematics cards, 0 figures; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');console.log('BROWSER ERRORS',JSON.stringify(report.errors));assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'local-published':'unpublished'} Kinematics I Q46–58 at both viewports`);
