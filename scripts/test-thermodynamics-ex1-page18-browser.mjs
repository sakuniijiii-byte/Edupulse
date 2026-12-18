#!/usr/bin/env node
// Run against a served built site: SITE_ORIGIN=http://127.0.0.1:8876 node this-file
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const cards=['physics-thermodynamics-allen-pdf-thermal-ex1z01.json','physics-thermodynamics-allen-pdf-thermal-ex1z02.json','physics-thermodynamics-allen-pdf-thermal-ex1z03.json','physics-thermodynamics-allen-pdf-thermal-ex1z04.json','physics-thermodynamics-allen-pdf-thermal-ex1z05.json','physics-thermodynamics-allen-pdf-thermal-ex1z06.json','physics-thermodynamics-allen-pdf-thermal-ex2z01.json','physics-thermodynamics-allen-pdf-thermal-ex2z02.json','physics-thermodynamics-allen-pdf-thermal-ex2z03.json','physics-thermodynamics-allen-pdf-thermal-ex2z04.json','physics-thermodynamics-allen-pdf-thermal-ex2z05.json','physics-thermodynamics-allen-pdf-thermal-ex2z06.json','physics-thermodynamics-allen-pdf-thermal-ex2z07.json','physics-thermodynamics-allen-pdf-thermal-ex2z08.json','physics-thermodynamics-allen-pdf-thermal-ex3z01.json','physics-thermodynamics-allen-pdf-thermal-ex3z02.json','physics-thermodynamics-allen-pdf-thermal-ex3z03.json'].flatMap(file=>JSON.parse(fs.readFileSync(path.join(root,'data',file))).questions);
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||'http://127.0.0.1:8876';
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();const errors=[];
  page.on('pageerror',e=>{if(e.message!=='tailwind is not defined')errors.push(e.message)});
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const response=await page.goto(`${origin}/index.html?thermodynamics-p18-p19=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function');
  const loaded=await page.evaluate(async()=>{
   const raw=await loadChapterRaw('Physics','Thermodynamics');const qs=normalizeQuestions(raw,'Physics','Thermodynamics');
   const idx=await(await fetch('/data/practice-bank-index.json')).json();
   return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Physics|Thermodynamics'],issues:EP_BANK_ISSUES.filter(s=>s.includes('Thermodynamics'))};
  });assert.deepEqual(loaded,{raw:85,normalized:85,count:85,issues:[]});
  await page.evaluate(async()=>{openPracticeSetup('Physics','Thermodynamics',{length:'all',source:'All'},true);document.querySelector('#modalContentSlot [data-value="all"]').click();await startConfiguredPractice('Physics','Thermodynamics')});
  for(const item of cards){
   const issues=await page.evaluate(async item=>{
    const problems=[];const n=quizState.questions.findIndex(q=>q.id===item.id);if(n<0)return ['missing ID'];
    quizState.currentIndex=n;renderPracticeQuiz();const q=quizState.questions[n];
    const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
    const stem=modal?.querySelector('#epq-body .q');const opts=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
    if(!stem||opts.length!==4)return ['missing stem/options'];
    if(q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1||q.no!==item.no)problems.push('canonical question mismatch');
    if(!q.note.includes(`Q${item.no} · PDF p.${item.sourcePage}`))problems.push('source badge missing');
    if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))problems.push('unrendered math/image');
    const figs=[...modal.querySelectorAll('.ep-figs img[data-ref]')];if(JSON.stringify(figs.map(img=>img.dataset.ref))!==JSON.stringify(item.img))problems.push('figure assignment mismatch');
    for(const img of figs){try{await img.decode();if(img.naturalWidth<100)problems.push('figure too small')}catch{problems.push('figure did not decode')}}
    for(let i=0;i<4;i++){
      const expected=item.optionImages[i]||[];const imgs=[...opts[i].querySelectorAll('img.ep-opt-img')];
      if(JSON.stringify(imgs.map(img=>img.dataset.ref))!==JSON.stringify(expected))problems.push(`option ${i+1} figure assignment mismatch`);
      for(const img of imgs){try{await img.decode();if(img.naturalWidth<100)problems.push(`option ${i+1} figure too small`)}catch{problems.push(`option ${i+1} figure did not decode`)}}
    }
    for(const el of [stem,...opts])if(el.scrollWidth>el.clientWidth+12)problems.push('horizontal overflow');
    return problems;
   },item);
   errors.push(...issues.map(x=>`Q${item.no}: ${x}`));
  }
  const feedback=await page.evaluate(()=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.no===190);quizState.userAnswers={};renderPracticeQuiz();const op=document.querySelector('#epq-ops .op[data-o="1"]');op.click();return {ok:op.classList.contains('ok'),text:document.getElementById('epq-live')?.textContent,math:document.querySelectorAll('.katex').length}});
  assert(feedback.ok&&/Answer B/.test(feedback.text)&&feedback.math>0,JSON.stringify(feedback));
  const graphFeedback=await page.evaluate(async()=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.no===203);quizState.userAnswers={};renderPracticeQuiz();const imgs=[...document.querySelectorAll('#epq-ops .op img.ep-opt-img')];await Promise.all(imgs.map(img=>img.decode()));const correct=document.querySelector('#epq-ops .op[data-o="2"]');correct.click();return {refs:imgs.map(x=>x.dataset.ref),decoded:imgs.every(x=>x.complete&&x.naturalWidth>100),ok:correct.classList.contains('ok'),text:document.getElementById('epq-live')?.textContent}});
  assert(graphFeedback.decoded&&graphFeedback.ok&&/Answer C/.test(graphFeedback.text),JSON.stringify(graphFeedback));
  assert.deepEqual(graphFeedback.refs,[1,2,3,4].map(i=>`pdf-figures/physics-thermodynamics-ex1-q203-opt${i}.png`));
  const compressibility=await page.evaluate(async()=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.no===213);quizState.userAnswers={};renderPracticeQuiz();const imgs=[...document.querySelectorAll('#epq-ops .op img.ep-opt-img')];await Promise.all(imgs.map(img=>img.decode()));const correct=document.querySelector('#epq-ops .op[data-o="0"]');correct.click();return {refs:imgs.map(x=>x.dataset.ref),decoded:imgs.every(x=>x.complete&&x.naturalWidth>100),ok:correct.classList.contains('ok'),text:document.getElementById('epq-live')?.textContent}});
  assert(compressibility.decoded&&compressibility.ok&&/Answer A/.test(compressibility.text),JSON.stringify(compressibility));
  assert.deepEqual(compressibility.refs,[1,2,3,4].map(i=>`pdf-figures/physics-thermodynamics-ex1-q213-opt${i}.png`));
  const finalGraph=await page.evaluate(async()=>{quizState.currentIndex=quizState.questions.findIndex(q=>q.no===239);quizState.userAnswers={};renderPracticeQuiz();const imgs=[...document.querySelectorAll('#epq-ops .op img.ep-opt-img')];await Promise.all(imgs.map(img=>img.decode()));const correct=document.querySelector('#epq-ops .op[data-o="1"]');correct.click();return {refs:imgs.map(x=>x.dataset.ref),decoded:imgs.every(x=>x.complete&&x.naturalWidth>100),ok:correct.classList.contains('ok'),text:document.getElementById('epq-live')?.textContent}});
  assert(finalGraph.decoded&&finalGraph.ok&&/Answer B/.test(finalGraph.text),JSON.stringify(finalGraph));
  assert.deepEqual(finalGraph.refs,[1,2,3,4].map(i=>`pdf-figures/physics-thermodynamics-ex1-q239-opt${i}.png`));
  assert.deepEqual(errors,[]);console.log(`PASS ${viewport.width}px: 85 rendered Thermodynamics cards, TeX, ordered p.20/p.21 graphs and answer feedback, 0 errors`);
  await context.close();
 }
}finally{await browser.close()}
