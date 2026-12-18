#!/usr/bin/env node
// Built-site desktop/mobile browser guard for source-reviewed Magnetic Effects Exercise I pp.2–13 and Exercise II pp.14–20 full grid and Exercise III pp.21–28 full grid.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const root=path.resolve(import.meta.dirname,'..');
const {chromium}=createRequire(path.join(root,'.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin=process.env.SITE_ORIGIN||'http://127.0.0.1:8876';
const banks={'Moving Charges and Magnetism':['physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z01.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z02.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z03.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z04.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z05.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z06.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z07.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z08.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a01.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a02.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a03.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a04.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a05.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a06.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a07.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a01.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a02.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a03.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a04.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a05.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a06.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a07.json','physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a08.json'],'Magnetism and Matter':['physics-magnetism-and-matter-allen-pdf-magnetism-ex1z01.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex1z02.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex1z03.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex1z04.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex2b01.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex2b02.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex2b03.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex2b04.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex2b05.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex3b01.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex3b02.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex3b03.json','physics-magnetism-and-matter-allen-pdf-magnetism-ex3b04.json']};
const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{}),args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
  const context=await browser.newContext({viewport});const page=await context.newPage();const errors=[];
  page.on('pageerror',e=>{if(e.message!=='tailwind is not defined')errors.push(e.message)});
  await page.addInitScript(()=>{try{localStorage.setItem('ep_login_prompt_until',String(Date.now()+86400000))}catch{}});
  const response=await page.goto(`${origin}/index.html?magnetic-effects-ex1=${Date.now()}`,{waitUntil:'domcontentloaded',timeout:60000});assert.equal(response.status(),200);
  await page.waitForFunction(()=>typeof loadChapterRaw==='function'&&typeof openPracticeSetup==='function');
  for(const [chapter,filenames] of Object.entries(banks)){
   const cards=filenames.flatMap(filename=>JSON.parse(fs.readFileSync(path.join(root,'data',filename))).questions);
   assert.equal(cards.length,chapter==='Magnetism and Matter'?61:147);
   assert.equal(cards.reduce((sum,q)=>sum+q.img.length+q.optionImages.flat().length,0),chapter==='Magnetism and Matter'?10:52);
   const loaded=await page.evaluate(async chapter=>{const raw=await loadChapterRaw('Physics',chapter);const idx=await(await fetch('/data/practice-bank-index.json')).json();return {count:raw.length,expected:idx.chapterCounts[`Physics|${chapter}`],issues:EP_BANK_ISSUES.filter(x=>x.includes(chapter))}},chapter);
   assert.deepEqual(loaded,{count:cards.length,expected:cards.length,issues:[]});
   await page.evaluate(async chapter=>{openPracticeSetup('Physics',chapter,{length:'all',source:'All'},true);document.querySelector('#modalContentSlot [data-value="all"]').click();await startConfiguredPractice('Physics',chapter)},chapter);
   for(const item of cards){
    const issues=await page.evaluate(async item=>{
     const problems=[];const i=quizState.questions.findIndex(q=>q.id===item.id);if(i<0)return ['missing ID'];
     quizState.currentIndex=i;renderPracticeQuiz();const q=quizState.questions[i];const modal=document.querySelector('#epq[data-m="practice"]')||document.getElementById('modalContentSlot');
     const stem=modal?.querySelector('#epq-body .q');const opts=[...(modal?.querySelectorAll('#epq-ops .op')||[])];
     if(!stem||opts.length!==4)return ['missing stem/options'];
     if(q.question!==item.q||JSON.stringify(q.options)!==JSON.stringify(item.o)||q.correct!==item.a-1)problems.push('canonical mismatch');
     const imgs=[...modal.querySelectorAll('.ep-figs img[data-ref]')];if(JSON.stringify(imgs.map(x=>x.dataset.ref))!==JSON.stringify(item.img))problems.push('figure assignment mismatch');
     for(const img of imgs){try{await img.decode();if(img.naturalWidth<100)problems.push('figure too small')}catch{problems.push('image decode failed')}}
     const optImgs=opts.map(op=>[...op.querySelectorAll('.ep-opt-img[data-ref]')]);if(JSON.stringify(optImgs.map(group=>group.map(x=>x.dataset.ref)))!==JSON.stringify(item.optionImages))problems.push('ordered graphic choices mismatch');
     for(const img of optImgs.flat()){try{await img.decode();if(img.naturalWidth<50)problems.push('option figure too small')}catch{problems.push('option figure did not decode')}}
     if(modal.querySelector('.katex-error,.ep-math-raw,.ep-miss,.ep-opt-miss'))problems.push('unrendered math/image');
     for(const el of [stem,...opts])if(el.scrollWidth>el.clientWidth+12)problems.push('horizontal overflow');
     return problems;
    },item);errors.push(...issues.map(x=>`Q${item.no}: ${x}`));
   }
  }
  assert.deepEqual(errors,[]);console.log(`PASS ${viewport.width}px: 208 Magnetic Effects cards and 62 original source figures, 0 errors`);
  await context.close();
 }
}finally{await browser.close()}
