/* EduPulse NCERT Reader v2 — source of the #ep-ncert-js block in index.html
   and the first block of Js/features-2.js. Keeps the public API:
   window.epOpenNcert(bookId?, ncertPage?, sentenceIndex?) / window.epCloseNcert().
   New: per-chapter lazy loading, contents drawer, paged + continuous-scroll
   modes, accurate yellow/green mark highlighting, highlights-only filter,
   sentence-level search results, page jump, bookmarks, exercises panel,
   per-chapter progress (furthest page + finished), reading-time tracking,
   light/sepia/dark themes and font scaling. Progress persists in
   localStorage under edupulse_ncert_reader_v2 (migrates the v1 key). */
(function(){
'use strict';
var STORE='edupulse_ncert_reader_v2', STORE_V1='edupulse_ncert_reader_v1';
var INDEX=null, BOOKS={}, cur={b:null,idx:0,hl:-1,q:'',matchPos:0,mode:'paged',eventsBound:false};
var lastFocus=null, searchTimer=null, readTimer=null, openSince=0, observer=null;
var PRACTICE_MAP={'the-living-world':['Biology','Diversity in the Living World']};
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function $(id){return document.getElementById(id);}
function toast(m){try{if(typeof showToast==='function')showToast(m,'info');}catch(e){}}
function loadStore(){
  var s={lastBook:null,theme:null,font:1,mode:'paged',chapters:{},readSeconds:{}};
  try{var raw=JSON.parse(localStorage.getItem(STORE)||'null');if(raw&&typeof raw==='object')s=Object.assign(s,raw);}catch(e){}
  if(!s.chapters)s.chapters={};
  try{var old=JSON.parse(localStorage.getItem(STORE_V1)||'null');
    if(old&&old.book&&!s.lastBook){s.lastBook=old.book;if(!s.chapters[old.book])s.chapters[old.book]={page:Math.max(0,Number(old.page)||0)};}
  }catch(e){}
  return s;
}
var store=loadStore();
function saveStore(){try{localStorage.setItem(STORE,JSON.stringify(store));}catch(e){}}
function chState(id){if(!store.chapters[id])store.chapters[id]={page:0,max:0,marks:[],done:false};return store.chapters[id];}
function todayKey(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
function flushReadTime(){
  if(!openSince)return;var secs=Math.round((Date.now()-openSince)/1000);if(secs<5)return;
  var k=todayKey();store.readSeconds[k]=(store.readSeconds[k]||0)+secs;openSince=Date.now();saveStore();
}
/* ---------- data loading (per chapter, lazy) ---------- */
function importedBook(id){try{var raw=localStorage.getItem('edupulse_ncert_imported_'+id);return raw?JSON.parse(raw):null;}catch(e){return null;}}
function importedIdsList(){try{return JSON.parse(localStorage.getItem('edupulse_ncert_imported_v1')||'[]')||[];}catch(e){return [];}}
function loadIndex(){
  if(INDEX)return Promise.resolve(INDEX);
  return fetch('/ncert/ncert-index.json',{cache:'force-cache'}).then(function(r){
    if(!r.ok)throw new Error('Chapter list unavailable');return r.json();
  }).then(function(ix){INDEX=ix;
    try{importedIdsList().forEach(function(id){var exists=INDEX.chapters.some(function(c){return c.id===id;});if(!exists){var b=importedBook(id);if(b)INDEX.chapters.push({id:id,chapter:b.chapter,title:b.title,file:''});}});INDEX.chapters.sort(function(a,b){return ((a.chapter||999)-(b.chapter||999))||String(a.title).localeCompare(String(b.title));});}catch(e){}
    return ix;});
}
function loadBook(id){
  if(BOOKS[id])return Promise.resolve(BOOKS[id]);
  var imp=importedBook(id);if(imp){BOOKS[id]=imp;return Promise.resolve(imp);}
  var item=(INDEX.chapters||[]).filter(function(c){return c.id===id;})[0];
  if(!item)return Promise.reject(new Error('Unknown chapter'));
  return fetch('/ncert/'+encodeURIComponent(item.file),{cache:'force-cache'}).then(function(r){
    if(!r.ok)throw new Error('Chapter unavailable');return r.json();
  }).then(function(book){BOOKS[id]=book;return book;});
}
function getBook(){return cur.b?BOOKS[cur.b]:null;}
var OFFICIAL_CODES={'Biology XI':'kebo1','Biology XII':'kebo2','Chemistry XI':'kech1','Chemistry XII':'kech2','Physics XI':'keph1','Physics XII':'keph2'};
function officialUrlFor(book){
  var m=String((book&&book.book)||'').match(/(Biology|Chemistry|Physics).*?\b(XII|XI)\b/);
  if(!m||book.chapter==null)return 'https://ncert.nic.in/textbook.php';
  var code=OFFICIAL_CODES[m[1]+' '+m[2]];
  return code?('https://ncert.nic.in/ncerts/l/'+code+String(book.chapter).padStart(2,'0')+'.pdf'):'https://ncert.nic.in/textbook.php';
}
function pageIdxOfPg(book,pg){return book.pages.findIndex(function(p){return p.pg===Number(pg);});}
function resolveBookId(b){
  var req=b==='PK'?'plant-kingdom':b, ids=(INDEX.chapters||[]).map(function(c){return c.id;});
  if(req&&ids.indexOf(req)>=0)return req;
  if(store.lastBook&&ids.indexOf(store.lastBook)>=0)return store.lastBook;
  return ids[0];
}
/* ---------- text rendering (marks-accurate) ---------- */
function applySearch(escaped){
  var q=cur.q.trim();if(!q)return escaped;
  var eq=esc(q).replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  try{return escaped.replace(new RegExp('('+eq+')','gi'),'<mark class="ep-search">$1</mark>');}catch(e){return escaped;}
}
function sentenceInner(s){
  var text=String(s.text||''), marks=(s.marks||[]).filter(function(m){return m&&m.text;}), html='', pos=0, ok=true;
  if(marks.length){
    var parts=marks.map(function(m){var i=text.indexOf(m.text,pos);if(i<0)ok=false;pos=i<0?pos:i+m.text.length;return i<0?null:{i:i,m:m};}).filter(Boolean);
    if(ok&&parts.length===marks.length){
      var cur2=0;
      parts.forEach(function(p){html+=applySearch(esc(text.slice(cur2,p.i)));html+='<mark class="mk-'+esc(p.m.c||'yellow')+'">'+applySearch(esc(p.m.text))+'</mark>';cur2=p.i+p.m.text.length;});
      html+=applySearch(esc(text.slice(cur2)));
    }else{html=applySearch(esc(text));}
  }else{
    html=applySearch(esc(text));
    if(s.hl)html='<mark class="mk-'+esc(s.hl)+'">'+html+'</mark>';
  }
  return html;
}
function sentenceIsHighlighted(s){return !!(s.hl||(s.marks&&s.marks.length));}
function pageHtml(book,idx){
  var page=book.pages[idx];var ordinal=0;
  var inner=(page.blocks||[]).map(function(block){
    if(block.type==='heading')return '<h3>'+applySearch(esc(block.text||''))+'</h3>';
    if(block.type==='caption'&&block.text)return '<p class="epn-caption">'+applySearch(esc(block.text))+' '+((block.sentences||[]).map(function(s){var o=ordinal++;return '<span class="epn-s'+(sentenceIsHighlighted(s)?'':' epn-dim-s')+((idx===cur.idx&&o===cur.hl)?' epn-target':'')+'" data-sid="'+esc(s.id||'')+'" data-ord="'+o+'">'+sentenceInner(s)+'</span>';}).join(' '))+'</p>';
    var sentences=block.sentences||[];
    if(!sentences.length)return block.text?'<p>'+applySearch(esc(block.text))+'</p>':'';
    return '<p>'+sentences.map(function(s){
      var myOrdinal=ordinal++;var cls='epn-s'+(sentenceIsHighlighted(s)?'':' epn-dim-s')+((idx===cur.idx&&myOrdinal===cur.hl)?' epn-target':'');
      return '<span class="'+cls+'" data-sid="'+esc(s.id||'')+'" data-ord="'+myOrdinal+'">'+sentenceInner(s)+'</span>';
    }).join(' ')+'</p>';
  }).join('');
  return '<section class="epn-page" data-idx="'+idx+'"><div class="epn-pagechip">NCERT p. '+page.pg+'</div>'+(inner||'<p>This page has no readable text in the current extract.</p>')+'</section>';
}
function allSentences(book){
  var out=[];
  (book.pages||[]).forEach(function(page,idx){
    var ord=0;
    (page.blocks||[]).forEach(function(block){(block.sentences||[]).forEach(function(s){out.push({s:s,idx:idx,ord:ord++,pg:page.pg});});});
  });
  return out;
}
function searchMatches(book){
  var q=cur.q.trim().toLowerCase();if(!q||!book)return [];
  return allSentences(book).filter(function(x){return String(x.s.text||'').toLowerCase().indexOf(q)>=0;});
}
function currentSection(book){
  var secs=book.sections||[],best=null;
  secs.forEach(function(sec){var i=pageIdxOfPg(book,sec.page);if(i>=0&&i<=cur.idx)best=sec;});
  return best;
}
/* ---------- render ---------- */
function fillBooks(){
  var sel=$('epn-book');if(!sel||!INDEX)return;
  sel.innerHTML=(INDEX.chapters||[]).map(function(c){
    var n=c.chapter!=null?('Ch. '+c.chapter+' · '):'';
    return '<option value="'+esc(c.id)+'">'+esc(n+c.title)+'</option>';
  }).join('');
  sel.value=cur.b;
}
function renderToc(book){
  var toc=$('epn-toc');if(!toc)return;
  var active=currentSection(book), st=chState(cur.b);
  var secs=(book.sections||[]).map(function(sec){
    var i=pageIdxOfPg(book,sec.page);
    return '<button type="button" class="epn-toc-item'+(sec===active?' on':'')+(sec.level===3?' sub':'')+'" data-toc-idx="'+i+'"><span>'+esc(sec.title)+'</span><small>p. '+esc(sec.page)+'</small></button>';
  }).join('');
  var marks=(st.marks||[]).slice().sort(function(a,b){return a-b;}).map(function(i){
    var p=book.pages[i];return '<button type="button" class="epn-toc-item" data-toc-idx="'+i+'"><span><i class="fa-solid fa-bookmark"></i> Bookmarked page</span><small>p. '+(p?p.pg:'—')+'</small></button>';
  }).join('');
  toc.innerHTML='<div class="epn-toc-h">Contents</div>'+(secs||'<p class="epn-toc-empty">No section list for this chapter.</p>')
    +'<div class="epn-toc-h">Bookmarks</div>'+(marks||'<p class="epn-toc-empty">Tap the bookmark button to save a page here.</p>')
    +'<div class="epn-toc-h">End of chapter</div><button type="button" class="epn-toc-item" data-toc-ex="1"><span><i class="fa-solid fa-list-check"></i> NCERT exercises ('+((book.exercises||[]).length)+')</span><small>' + ((book.exercises||[]).length?'try them':'—') + '</small></button>';
}
function renderResults(book){
  var box=$('epn-results');if(!box)return;
  if(!cur.q.trim()){box.hidden=true;box.innerHTML='';return;}
  var m=searchMatches(book);
  box.hidden=false;
  if(!m.length){box.innerHTML='<div class="epn-res-h">No matches for “'+esc(cur.q.trim())+'”</div>';return;}
  box.innerHTML='<div class="epn-res-h">'+m.length+' match'+(m.length===1?'':'es')+' for “'+esc(cur.q.trim())+'” <small>· tap to jump</small></div>'
    +m.slice(0,60).map(function(x,i){
      var t=String(x.s.text||'');var at=t.toLowerCase().indexOf(cur.q.trim().toLowerCase());
      var snip=(at>70?'…':'')+t.slice(Math.max(0,at-70),at+110)+(at+110<t.length?'…':'');
      return '<button type="button" class="epn-res-item" data-res-i="'+i+'" data-res-idx="'+x.idx+'" data-res-ord="'+x.ord+'"><b>p. '+x.pg+'</b><span>'+esc(snip)+'</span></button>';
    }).join('')+(m.length>60?'<div class="epn-res-h">Showing first 60 — refine your search.</div>':'');
}
function syncChrome(book){
  var page=book.pages[cur.idx], st=chState(cur.b);
  $('epn-title').textContent=(book.book||'NCERT')+' · '+book.title;
  var src=$('epn-source');if(src)src.href=officialUrlFor(book);
  $('epn-pg').textContent='Page '+page.pg+' ('+(cur.idx+1)+'/'+book.pages.length+')';
  var hlCount=(book.counts&&book.counts.highlightedSentences)||0;
  $('epn-status').textContent='Selected extracts · '+book.pages.length+' pages · '+hlCount+' NEET-highlighted lines'+(cur.mode==='scroll'?' · continuous scroll':' · one page at a time');
  var pct=Math.round(((st.max||cur.idx)+1)/book.pages.length*100);
  var bar=$('epn-progress-bar'),prog=$('epn-progress');
  bar.style.width=pct+'%';prog.setAttribute('aria-valuenow',String(pct));
  var matches=searchMatches(book), pagesHit={};
  matches.forEach(function(x){pagesHit[x.idx]=1;});
  var hitPages=Object.keys(pagesHit).map(Number).sort(function(a,b){return a-b;});
  var counter=$('epn-match-count');
  if(cur.q.trim()){var pos=hitPages.indexOf(cur.idx);counter.textContent=matches.length?((pos>=0?(pos+1):'–')+'/'+hitPages.length+' pages · '+matches.length+' hits'):'0 matches';}
  else counter.textContent='';
  $('epn-find-prev').disabled=!hitPages.length;$('epn-find-next').disabled=!hitPages.length;
  var paged=cur.mode==='paged';
  $('epn-prev').disabled=!paged||cur.idx===0;
  $('epn-next').disabled=!paged||cur.idx===book.pages.length-1;
  var jump=$('epn-jump-input');if(jump&&document.activeElement!==jump)jump.value=page.pg;
  var bm=$('epn-bookmark-btn');
  if(bm){var saved=(st.marks||[]).indexOf(cur.idx)>=0;bm.classList.toggle('on',saved);bm.title=saved?'Remove bookmark from this page':'Bookmark this page';}
  var fin=$('epn-finish-btn');if(fin){fin.classList.toggle('on',!!st.done);fin.innerHTML=st.done?'<i class="fa-solid fa-circle-check"></i> Chapter finished':'<i class="fa-regular fa-circle-check"></i> Mark finished';}
  var modeBtn=$('epn-mode-btn');if(modeBtn)modeBtn.innerHTML=cur.mode==='scroll'?'<i class="fa-solid fa-book-open"></i> Paged':'<i class="fa-solid fa-scroll"></i> Scroll';
}
function render(){
  var book=getBook();if(!book)return;
  var st=chState(cur.b);
  st.page=cur.idx;st.max=Math.max(st.max||0,cur.idx);if(cur.idx>=book.pages.length-1&&st.max>=book.pages.length-1){/* finishing handled by button */}
  store.lastBook=cur.b;saveStore();
  var body=$('epn-body');
  document.querySelector('#ep-ncert .nb').dataset.theme=cur.theme;
  body.style.setProperty('--epn-fs',String(cur.font));
  body.classList.toggle('hlonly',!!cur.hlOnly);
  if(cur.mode==='scroll'){
    body.innerHTML=book.pages.map(function(_,i){return pageHtml(book,i);}).join('');
    bindScrollObserver(book);
    var target=body.querySelector('.epn-page[data-idx="'+cur.idx+'"]');
    if(target)requestAnimationFrame(function(){target.scrollIntoView({block:'start'});});
  }else{
    body.innerHTML=pageHtml(book,cur.idx);
    body.scrollTop=0;
  }
  syncChrome(book);renderToc(book);renderResults(book);
  if(cur.hl>=0){var t=body.querySelector('.epn-page[data-idx="'+cur.idx+'"] [data-ord="'+cur.hl+'"]')||body.querySelector('.epn-page[data-idx="'+cur.idx+'"] .epn-target');if(t){requestAnimationFrame(function(){t.scrollIntoView({block:'center'});t.classList.add('epn-flash');setTimeout(function(){t.classList.remove('epn-flash');},2600);});}}
}
function bindScrollObserver(book){
  if(observer)observer.disconnect();
  if(typeof IntersectionObserver==='undefined')return;
  var body=$('epn-body');
  observer=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){
        var i=Number(en.target.dataset.idx);
        if(i!==cur.idx){cur.idx=i;var st=chState(cur.b);st.page=i;st.max=Math.max(st.max||0,i);store.lastBook=cur.b;saveStore();syncChrome(book);renderToc(book);}
      }
    });
  },{root:body,threshold:[0.35]});
  body.querySelectorAll('.epn-page').forEach(function(el){observer.observe(el);});
}
function goTo(idx,ord){
  stopNarration();
  var book=getBook();if(!book)return;
  cur.idx=Math.min(Math.max(0,idx),book.pages.length-1);
  cur.hl=(ord==null?-1:ord);
  render();
  if(cur.mode==='scroll'&&ord!=null){
    var body=$('epn-body');var t=body.querySelector('.epn-page[data-idx="'+cur.idx+'"] [data-ord="'+ord+'"]');
    if(t)requestAnimationFrame(function(){t.scrollIntoView({block:'center'});t.classList.add('epn-flash');setTimeout(function(){t.classList.remove('epn-flash');},2600);});
  }
}
function moveMatch(delta){
  var book=getBook();if(!book)return;
  var hits={};searchMatches(book).forEach(function(x){hits[x.idx]=1;});
  var pages=Object.keys(hits).map(Number).sort(function(a,b){return a-b;});
  if(!pages.length)return;
  var curPos=pages.indexOf(cur.idx);
  var nextPos=curPos<0?(delta>0?0:pages.length-1):(curPos+delta+pages.length)%pages.length;
  goTo(pages[nextPos]);
}
function openChapter(id,pg,ord){
  return loadBook(id).then(function(book){
    cur.b=id;fillBooks();
    var st=chState(id);
    cur.mode=st.mode||store.mode||'paged';cur.theme=st.theme||store.theme||(document.documentElement.classList.contains('dark')?'dark':'light');
    cur.font=st.font||store.font||1;cur.hlOnly=!!st.hlOnly;
    var target=pg!=null?pageIdxOfPg(book,pg):-1;
    if(target>=0)cur.idx=target;
    else if(pg!=null)cur.idx=0;
    else cur.idx=Math.min(Number(st.page)||0,book.pages.length-1);
    cur.hl=ord==null?-1:Number(ord);
    document.querySelector('#ep-ncert .nb').dataset.theme=cur.theme;
    render();
  });
}
window.epOpenNcert=function(b,pg,i){
  var box=$('ep-ncert');if(!box)return;
  lastFocus=document.activeElement;box.classList.add('on');
  if(typeof toggleMobileNav==='function'){try{toggleMobileNav(false);}catch(e){}}
  document.body.style.overflow='hidden';
  openSince=Date.now();
  if(readTimer)clearInterval(readTimer);
  readTimer=setInterval(flushReadTime,30000);
  var closeBtn=$('epn-close');if(closeBtn)closeBtn.focus();
  loadIndex().then(function(){
    var id=resolveBookId(b);
    cur.q='';var s=$('epn-search');if(s)s.value='';
    return openChapter(id,pg,i);
  }).catch(function(err){
    if(window.console&&console.error)console.error('NCERT load failed: '+((err&&err.stack)||err));
    $('epn-body').innerHTML='<div class="epn-empty"><p>NCERT chapter extracts could not be loaded.</p><button type="button" class="nbtn" id="epn-retry">Try again</button></div>';
    var r=$('epn-retry');if(r)r.onclick=function(){window.epOpenNcert(b,pg,i);};
  });
};
window.epCloseNcert=function(){
  stopNarration();
  flushReadTime();if(readTimer){clearInterval(readTimer);readTimer=null;}
  if(observer){observer.disconnect();observer=null;}
  var box=$('ep-ncert');if(box)box.classList.remove('on');
  document.body.style.overflow='';
  /* keep the library counters fresh without a reload */
  try{window.dispatchEvent(new CustomEvent('ep-ncert-progress'));}catch(e){}
  if(lastFocus&&lastFocus.isConnected)lastFocus.focus();
};
window.epNcertStore=function(){return store;};
function persistChapterPrefs(){
  var st=chState(cur.b);st.mode=cur.mode;st.theme=cur.theme;st.font=cur.font;st.hlOnly=cur.hlOnly;
  store.mode=cur.mode;store.theme=cur.theme;store.font=cur.font;saveStore();
}

/* ---- narration: studio clips where generated, device TTS everywhere else ---- */
var narr={mode:null,audio:null,chunk:0,on:false};
function narrationSetBtn(){var b=$('epn-listen-btn');if(!b)return;b.innerHTML=narr.on?'<i class="fa-solid fa-stop"></i> Stop':'<i class="fa-solid fa-volume-high"></i> Listen';b.classList.toggle('on',narr.on);}
function stopNarration(){narr.on=false;narr.mode=null;if(narr.audio){try{narr.audio.pause();}catch(e){}narr.audio=null;}try{if(window.speechSynthesis)speechSynthesis.cancel();}catch(e){}narrationSetBtn();}
function pagePlainParts(book,idx){var parts=[];(book.pages[idx].blocks||[]).forEach(function(b){if(b.type==='heading'&&b.text)parts.push(b.text);(b.sentences||[]).forEach(function(s){if(s.text)parts.push(s.text);});});return parts;}
function speakWithDevice(parts){
  if(!window.speechSynthesis){toast('Speech playback is not supported in this browser');narr.on=false;narrationSetBtn();return;}
  var voices=[];try{voices=speechSynthesis.getVoices()||[];}catch(e){}
  var v=null,i;
  for(i=0;i<voices.length&&!v;i++)if(/^en[-_]IN/i.test(voices[i].lang))v=voices[i];
  if(!v)for(i=0;i<voices.length&&!v;i++)if(/^en[-_]GB/i.test(voices[i].lang))v=voices[i];
  try{speechSynthesis.cancel();}catch(e){}
  parts.forEach(function(t,k){
    var u=new SpeechSynthesisUtterance(t);if(v)u.voice=v;u.lang=(v&&v.lang)||'en-IN';u.rate=0.98;
    if(k===parts.length-1)u.onend=function(){narr.on=false;narr.mode=null;narrationSetBtn();};
    try{speechSynthesis.speak(u);}catch(e){}
  });
}
function playStudioChain(pg,parts){
  narr.mode='studio';narr.chunk=1;
  function next(){
    if(!narr.on)return;
    var a;
    try{a=new Audio('/audio/ncert/'+cur.b+'-p'+pg+'-'+narr.chunk+'.mp3');}catch(e){narr.mode='device';speakWithDevice(parts);return;}
    narr.audio=a;
    a.onended=function(){narr.chunk++;next();};
    a.onerror=function(){if(narr.chunk===1){narr.mode='device';speakWithDevice(parts);}else{narr.on=false;narr.mode=null;narrationSetBtn();}};
    try{var pr=a.play();if(pr&&pr.catch)pr.catch(function(){});}catch(e){}
  }
  next();
}
function toggleListen(){
  if(narr.on){stopNarration();return;}
  var book=getBook();if(!book)return;
  narr.on=true;narrationSetBtn();
  playStudioChain(book.pages[cur.idx].pg,pagePlainParts(book,cur.idx));
}
function bindReader(){
  if(cur.eventsBound)return;cur.eventsBound=true;
  var box=$('ep-ncert');if(!box)return;
  $('epn-book').addEventListener('change',function(e){
    cur.q='';var s=$('epn-search');if(s)s.value='';
    openChapter(e.target.value).catch(function(){toast('Could not load that chapter');});
  });
  $('epn-search').addEventListener('input',function(e){
    clearTimeout(searchTimer);
    var v=e.target.value;
    searchTimer=setTimeout(function(){
      cur.q=v;cur.hl=-1;render();
      var book=getBook();if(book&&v.trim()){var m=searchMatches(book);if(m.length&&cur.mode==='paged')goTo(m[0].idx,m[0].ord);}
    },180);
  });
  $('epn-find-prev').onclick=function(){moveMatch(-1);};
  $('epn-find-next').onclick=function(){moveMatch(1);};
  $('epn-prev').onclick=function(){if(cur.idx>0)goTo(cur.idx-1);};
  $('epn-next').onclick=function(){var b=getBook();if(b&&cur.idx<b.pages.length-1)goTo(cur.idx+1);};
  $('epn-close').onclick=window.epCloseNcert;
  var listenBtn=$('epn-listen-btn');if(listenBtn)listenBtn.onclick=toggleListen;
  $('epn-practice').onclick=function(){
    var book=getBook();if(!book)return;
    var mapped=PRACTICE_MAP[cur.b];
    var subj='Biology',chap=mapped?mapped[1]:book.title;
    try{
      if(mapped&&typeof data!=='undefined'&&data[subj]&&data[subj].indexOf(chap)<0)mapped=null;
      if(!mapped&&typeof data!=='undefined'&&data.Biology&&data.Biology.indexOf(book.title)>=0)chap=book.title;
      else if(!mapped){toast('This chapter has no EduPulse practice bank yet — its extracts are the study material here.');return;}
    }catch(e){if(!mapped){toast('No practice bank for this chapter yet.');return;}}
    window.epCloseNcert();
    if(typeof openPracticeSetup==='function')openPracticeSetup(subj,chap);
  };
  var tocBtn=$('epn-toc-btn');if(tocBtn)tocBtn.onclick=function(){$('epn-toc-wrap').classList.toggle('open');};
  var fontDec=$('epn-font-dec'),fontInc=$('epn-font-inc');
  if(fontDec)fontDec.onclick=function(){cur.font=Math.max(0.85,Math.round((cur.font-0.12)*100)/100);persistChapterPrefs();render();};
  if(fontInc)fontInc.onclick=function(){cur.font=Math.min(1.6,Math.round((cur.font+0.12)*100)/100);persistChapterPrefs();render();};
  var themeBtn=$('epn-theme-btn');
  if(themeBtn)themeBtn.onclick=function(){
    var order=['light','sepia','dark'];var nx=order[(order.indexOf(cur.theme)+1)%order.length];
    cur.theme=nx;persistChapterPrefs();render();
    toast('Reader theme: '+nx.charAt(0).toUpperCase()+nx.slice(1));
  };
  var modeBtn=$('epn-mode-btn');
  if(modeBtn)modeBtn.onclick=function(){
    cur.mode=cur.mode==='scroll'?'paged':'scroll';persistChapterPrefs();render();
    toast(cur.mode==='scroll'?'Continuous scroll — all pages':'One page at a time');
  };
  var hlBtn=$('epn-hl-btn');
  if(hlBtn)hlBtn.onclick=function(){
    cur.hlOnly=!cur.hlOnly;hlBtn.classList.toggle('on',cur.hlOnly);hlBtn.setAttribute('aria-pressed',String(cur.hlOnly));
    persistChapterPrefs();render();
  };
  var bmBtn=$('epn-bookmark-btn');
  if(bmBtn)bmBtn.onclick=function(){
    var st=chState(cur.b);var i=st.marks.indexOf(cur.idx);
    if(i>=0){st.marks.splice(i,1);toast('Bookmark removed');}else{st.marks.push(cur.idx);toast('Page bookmarked — find it in Contents');}
    saveStore();render();
  };
  var finBtn=$('epn-finish-btn');
  if(finBtn)finBtn.onclick=function(){
    var st=chState(cur.b);st.done=!st.done;
    if(st.done){var b=getBook();st.max=b.pages.length-1;}
    saveStore();render();toast(st.done?'Chapter marked finished. Nice work!':'Chapter reopened');
  };
  var copyBtn=$('epn-copy-btn');
  if(copyBtn)copyBtn.onclick=function(){
    var book=getBook();if(!book)return;var page=book.pages[cur.idx];
    var txt=(book.book||'NCERT Biology')+' — '+book.title+' (Ch. '+book.chapter+'), p. '+page.pg;
    var done=function(){toast('Citation copied: '+txt);};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(done,function(){toast(txt);});
    else{var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done();}catch(e){toast(txt);}ta.remove();}
  };
  var jumpBtn=$('epn-jump-btn'),jumpIn=$('epn-jump-input');
  function doJump(){
    var book=getBook();if(!book||!jumpIn)return;
    var i=pageIdxOfPg(book,jumpIn.value.trim());
    if(i<0){toast('Page '+jumpIn.value+' is not in this chapter extract');return;}
    goTo(i);
  }
  if(jumpBtn)jumpBtn.onclick=doJump;
  if(jumpIn)jumpIn.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();doJump();}});
  var exBtn=$('epn-ex-btn');
  if(exBtn)exBtn.onclick=function(){openExercises();};
  var exClose=$('epn-ex-close');if(exClose)exClose.onclick=function(){$('epn-exercises').hidden=true;};
  /* TOC + results + sentence clicks (delegated) */
  box.addEventListener('click',function(e){
    var tocItem=e.target.closest&&e.target.closest('[data-toc-idx]');
    if(tocItem){var i=Number(tocItem.dataset.tocIdx);if(i>=0){goTo(i);$('epn-toc-wrap').classList.remove('open');}return;}
    if(e.target.closest&&e.target.closest('[data-toc-ex]')){$('epn-toc-wrap').classList.remove('open');openExercises();return;}
    var res=e.target.closest&&e.target.closest('[data-res-idx]');
    if(res){cur.hl=Number(res.dataset.resOrd);goTo(Number(res.dataset.resIdx),cur.hl);return;}
    var sent=e.target.closest&&e.target.closest('.epn-s');
    if(sent){
      box.querySelectorAll('.epn-s.epn-picked').forEach(function(x){x.classList.remove('epn-picked');});
      sent.classList.add('epn-picked');cur.hl=Number(sent.dataset.ord||-1);
    }
  });
  box.addEventListener('click',function(e){if(e.target.id==='ep-ncert')window.epCloseNcert();});
  document.addEventListener('keydown',function(e){
    var open=box.classList.contains('on');if(!open)return;
    var tag=(e.target&&e.target.tagName)||'';
    var typing=/INPUT|TEXTAREA|SELECT/.test(tag);
    if(e.key==='Escape'){
      var ex=$('epn-exercises');if(ex&&!ex.hidden){ex.hidden=true;return;}
      if($('epn-toc-wrap').classList.contains('open')){$('epn-toc-wrap').classList.remove('open');return;}
      e.stopPropagation();window.epCloseNcert();return;
    }
    if(typing)return;
    if(e.key==='ArrowRight'){e.preventDefault();if(cur.mode==='paged')$('epn-next').click();else goTo(cur.idx+1);}
    else if(e.key==='ArrowLeft'){e.preventDefault();if(cur.mode==='paged')$('epn-prev').click();else goTo(cur.idx-1);}
    else if(e.key==='+'||e.key==='='){$('epn-font-inc').click();}
    else if(e.key==='-'){$('epn-font-dec').click();}
    else if(e.key==='/'||((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='f')){e.preventDefault();var s=$('epn-search');if(s)s.focus();}
    else if(e.key==='Tab'){
      var focusable=Array.from(box.querySelectorAll('button:not(:disabled),a[href],input,select')).filter(function(el){return el.offsetParent!==null;});
      if(!focusable.length)return;
      var first=focusable[0],last=focusable[focusable.length-1];
      if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}
      else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}
    }
  },true);
  document.addEventListener('visibilitychange',function(){if(document.hidden)flushReadTime();});
}
function openExercises(){
  var book=getBook();if(!book)return;
  var panel=$('epn-exercises'),list=$('epn-ex-list');if(!panel||!list)return;
  var exs=book.exercises||[];
  list.innerHTML=exs.length?exs.map(function(x){
    return '<div class="epn-ex-item"><b>Q'+esc(x.no)+'.</b><span>'+esc(x.text)+'</span><button type="button" class="nbtn" data-ex-pg="'+esc(x.page)+'">p. '+esc(x.page)+'</button></div>';
  }).join(''):'<p class="epn-toc-empty">This chapter extract does not include the exercise set.</p>';
  panel.hidden=false;
  list.querySelectorAll('[data-ex-pg]').forEach(function(btn){
    btn.onclick=function(){panel.hidden=true;var i=pageIdxOfPg(book,btn.dataset.exPg);if(i>=0)goTo(i);};
  });
}
bindReader();
})();
