#!/usr/bin/env node
// Verify source PDF Exercise II Q61 is routed to Work, Energy and Power in the served Practice app.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const card=JSON.parse(fs.readFileSync(path.join(root,'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json'))).questions[0];
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||'http://127.0.0.1:8876';
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const response=await page.goto(`${origin}/index.html?thermal-ex2-work=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function');
  const loaded=await page.evaluate(async()=>{
   const raw=await loadChapterRaw('Physics','Work, Energy and Power');const qs=normalizeQuestions(raw,'Physics','Work, Energy and Power');
   const idx=await(await fetch('/data/practice-bank-index.json')).json();return {raw:raw.length,normalized:qs.length,count:idx.chapterCounts['Physics|Work, Energy and Power'],issues:EP_BANK_ISSUES.filter(s=>s.includes('Work, Energy and Power'))};
  });assert.deepEqual(loaded,{raw:105,normalized:105,count:105,issues:[]});
  await page.evaluate(async()=>{openPracticeSetup('Physics','Work, Energy and Power',{length:'all',source:'All'},true);document.querySelector('#modalContentSlot [data-value="all"]').click();await startConfiguredPractice('Physics','Work, Energy and Power')});
  const rendered=await page.evaluate(item=>{
   const n=quizState.questions.findIndex(q=>q.id===item.id);if(n<0)return {missing:true};
   quizState.currentIndex=n;quizState.userAnswers={};renderPracticeQuiz();const q=quizState.questions[n];
   const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
   const opts=[...(modal?.querySelectorAll('#epq-ops .op')||[])];const stem=modal?.querySelector('#epq-body .q');
   const problem=!!modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss');
   const op=modal.querySelector('#epq-ops .op[data-o="3"]');op.click();
   return {missing:false,stem:!!stem,options:opts.length,canonical:q.question===item.q&&JSON.stringify(q.options)===JSON.stringify(item.o)&&q.correct===3,source:q.note.includes('Q61 · PDF p.32'),problem,feedback:op.classList.contains('ok')};
  },card);
  assert.deepEqual(rendered,{missing:false,stem:true,options:4,canonical:true,source:true,problem:false,feedback:true});
  console.log(`PASS ${viewport.width}px: thermal-source Q61 in Work/Energy 105-card chapter`);
  await context.close();
 }
}finally{await browser.close()}
