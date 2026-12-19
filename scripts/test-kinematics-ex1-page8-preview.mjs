#!/usr/bin/env node
// UI gate for split-chapter Kinematics I p.8, unpublished overlay or built site.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const published=process.env.KINEMATICS_EX1_PAGE8_PUBLISHED==='1';
const preview=path.join(root,'.cache/new-physics-review',published?'kinematics-ex1-page8-published':'kinematics-ex1-page8-preview');
fs.mkdirSync(preview,{recursive:true});
const data=published?path.join(root,'data'):path.join(preview,'data');
const files={
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z03.json',
 'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z06.json'};
const banks=Object.fromEntries(Object.entries(files).map(([ch,file])=>[ch,JSON.parse(fs.readFileSync(path.join(data,file)))]));
const expected={
 'Motion in a Plane':{numbers:[71,76],count:100,prior:98},
 'Motion in a Straight Line':{numbers:[72,73,74,75,77,78,79,80,81],count:66,prior:57}};
assert.deepEqual(Object.entries(banks).flatMap(([ch,b])=>b.questions.map(q=>[ch,q.no])).map(x=>x[1]).sort((a,b)=>a-b),[71,72,73,74,75,76,77,78,79,80,81]);
const refs=[...new Set(Object.values(banks).flatMap(b=>b.questions.flatMap(q=>[...q.img,...q.optionImages.flat()])))];assert.equal(refs.length,0);
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||(published?'http://127.0.0.1:8873':'http://127.0.0.1:8872');
const report={origin,status:published?'Published local origin, production not verified':'UNPUBLISHED overlay; production not verified',viewports:[],errors:[]};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const pageErrors=[];page.on('pageerror',e=>pageErrors.push(e.message));
  const response=await page.goto(`${origin}/index.html?kinematics-p8=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function'&&typeof renderPracticeQuiz==='function');
  const bad=await page.evaluate(async refs=>{
   const invalid=[];for(const ref of refs){const img=new Image();img.src='/images/'+ref;
    try{await img.decode();if(img.naturalWidth<40||img.naturalHeight<40)invalid.push(ref)}catch{invalid.push(ref)}}return invalid;
  },refs);assert.deepEqual(bad,[]);
  let rendered=0;
  for(const [chapter,bank] of Object.entries(banks)){
   const want=expected[chapter];assert.deepEqual(bank.questions.map(q=>q.no),want.numbers);
   const loaded=await page.evaluate(async chapter=>{
    const raw=await loadChapterRaw('Physics',chapter);const qs=normalizeQuestions(raw,'Physics',chapter);
    const idx=await(await fetch('/data/practice-bank-index.json')).json();
    return {raw:raw.length,normalized:qs.length,ids:qs.map(q=>q.id),count:idx.chapterCounts['Physics|'+chapter],
      issues:EP_BANK_ISSUES.filter(x=>x.includes(chapter))};
   },chapter);
   assert.deepEqual([loaded.raw,loaded.normalized,loaded.count],[want.count,want.count,want.count]);
   assert.deepEqual(loaded.issues,[]);
   assert.equal(new Set(loaded.ids).size,want.count);
   assert(bank.questions.every(q=>loaded.ids.includes(q.id)));
   await page.evaluate(async chapter=>{openPracticeSetup('Physics',chapter,{length:'all',source:'All'},true);
    const button=document.querySelector('#modalContentSlot [data-value="all"]');
    if(!button)throw Error('Missing All-length setup');button.click();await startConfiguredPractice('Physics',chapter);},chapter);
   const session=await page.evaluate(()=>quizState.questions.map(q=>q.id));assert.equal(session.length,want.count);
   for(const item of bank.questions){
    const issue=await page.evaluate(item=>{
     const problems=[];const n=quizState.questions.findIndex(q=>q.id===item.id);if(n<0)return ['missing id'];
     quizState.currentIndex=n;renderPracticeQuiz();const q=quizState.questions[n];
     const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
     const stem=modal?.querySelector('#epq-body .q');const choices=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
     if(!stem||choices.length!==4)return ['stem or choices missing'];
     if(q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1||q.no!==item.no)problems.push('text/key/number mismatch');
     if(!q.note.includes(`Q${item.no} · PDF p.8`))problems.push('source number/page note missing');
     if(item.no!==n+1&&![...modal.querySelectorAll('.chips .cp')].some(el=>el.textContent===`PDF Q${item.no}`))problems.push('printed number badge missing');
     const stemRefs=[...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el=>el.dataset.ref);
     const optRefs=choices.map(el=>[...el.querySelectorAll('.ep-opt-img[data-want]')].map(img=>img.dataset.want));
     if(JSON.stringify(stemRefs)!==JSON.stringify(item.img))problems.push('stem figure mismatch');
     if(JSON.stringify(optRefs)!==JSON.stringify(item.optionImages))problems.push('ordered choice figure mismatch');
     if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))problems.push('math/image error');
     for(const el of [stem,...choices])if(el.scrollWidth>el.clientWidth+12)problems.push('horizontal overflow');
     return problems;
    },item);
    report.errors.push(...issue.map(x=>`${viewport.width}px ${chapter} Q${item.no}: ${x}`));rendered++;
    if(item.img.length)await page.waitForFunction(()=>[...document.querySelectorAll('.ep-figs img')].every(img=>img.complete&&img.naturalWidth>25),undefined,{timeout:15000});
    await page.evaluate(()=>{document.getElementById('epq-body').scrollTop=0});await page.waitForTimeout(180);
    await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}.png`),fullPage:true});
    await page.evaluate(()=>{const body=document.getElementById('epq-body');body.scrollTop=body.scrollHeight});await page.waitForTimeout(70);
    await page.screenshot({path:path.join(preview,`${item.id}-${viewport.width}-bottom.png`),fullPage:true});
   }
   const correct=bank.questions.find(q=>q.no===(chapter==='Motion in a Plane'?71:72));
   const feedback=await page.evaluate(({id,key})=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.id===id);quizState.userAnswers={};renderPracticeQuiz();
    const op=document.querySelector(`#epq-ops .op[data-o="${key-1}"]`);op.click();return {selected:op.getAttribute('aria-checked'),ok:op.classList.contains('ok'),feedback:document.getElementById('epq-live')?.textContent}},{id:correct.id,key:correct.a});
   assert(feedback.selected==='true'&&feedback.ok&&/Answer [A-D]/.test(feedback.feedback),JSON.stringify(feedback));
  }
  report.errors.push(...pageErrors.filter(x=>x!=='tailwind is not defined').map(x=>`${viewport.width}px ${x}`));
  report.viewports.push({...viewport,rendered,chapters:{'Motion in a Plane':100,'Motion in a Straight Line':66},decodedFigures:refs.length});
  console.log(`${viewport.width}px: ${rendered} staged Kinematics cards across two chapters, ${refs.length} figures; ${report.errors.length} errors`);
  await context.close();
 }
}finally{await browser.close()}
fs.writeFileSync(path.join(preview,'browser-audit.json'),JSON.stringify(report,null,2)+'\n');console.log('BROWSER ERRORS',JSON.stringify(report.errors));assert.deepEqual(report.errors,[]);
console.log(`PASS ${published?'local-published':'unpublished'} Kinematics I Q71–81 at both viewports`);
