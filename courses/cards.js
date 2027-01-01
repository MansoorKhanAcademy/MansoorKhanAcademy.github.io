(function(){
'use strict';
var en=(document.documentElement.lang||'').indexOf('en')===0;
var META={
 tajweed:['چھ اسباق','6 lessons','#0f766e','#14b8a6'],
 'tilawat-practice':['','','#065f46','#d6b979'],
 tilawat:['','','#065f46','#d6b979'],
 'youtube-shorts-30-days':['30 دن','30 days','#6d28d9','#a855f7'],
 'ai-tools':['چھ اسباق','6 lessons','#075985','#22d3ee'],
 'affiliate-marketing':['','','#075985','#22d3ee'],
 ecommerce:['','','#0e7490','#22d3ee'],
 freelancing:['','','#1e3a8a','#38bdf8']
};
var hub=document.querySelector('.cats'),grid=document.getElementById('course-grid');
var links=Array.prototype.slice.call(document.querySelectorAll('h2 > a'));
if(!hub&&!links.length)return;
function pathOf(u){try{return new URL(u,location.origin).pathname;}catch(e){return '';}}
function pick(o){return o?(typeof o==='string'?o:(o[en?'en':'ur']||o.ur||o.en||'')):'';}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e;}
function saved(){try{var v=JSON.parse(localStorage.getItem('mkaFavs'));return Array.isArray(v)?v:[];}catch(e){return [];}}
function card(c,cat){
 var url=pick(c.url),path=pathOf(url),slug=path.split('/').filter(Boolean).pop(),m=META[slug]||['','','#0e7490','#22d3ee'],imgSlug=slug==='tilawat'?'tilawat-practice':slug;
 var a=el('article','mc');a.style.setProperty('--a',m[2]);a.style.setProperty('--b',m[3]);
 a.dataset.search=(pick(c.title)+' '+pick(c.desc)+' '+pick(cat.title)).toLocaleLowerCase();
 a.dataset.category=cat.id||'';
 var top=el('a','mc-img');top.href=path;
 if(META[slug]){var im=el('img');im.src='/courses/img/'+imgSlug+(['ai-tools','affiliate-marketing','ecommerce','freelancing','tilawat-practice'].indexOf(imgSlug)>-1?'.svg':'.jpg')+'?v=20270102';im.alt=pick(c.title);im.loading='lazy';top.appendChild(im);}
 else top.textContent=cat.icon||'📘';
 var heart=el('button','mc-fav');heart.type='button';heart.setAttribute('aria-label',en?'Add to favourites':'پسندیدہ فہرست میں شامل کریں');
 function paint(){var on=saved().indexOf(slug)>-1;heart.textContent=on?'♥':'♡';heart.setAttribute('aria-pressed',String(on));}
 heart.addEventListener('click',function(){var l=saved(),x=l.indexOf(slug);if(x>-1)l.splice(x,1);else l.push(slug);try{localStorage.setItem('mkaFavs',JSON.stringify(l));}catch(e){}paint();});paint();
 var body=el('div','mc-body'),foot=el('div','mc-foot'),go=el('a','mc-go',en?'Start course →':'کورس شروع کریں ←');go.href=path;
 foot.appendChild(el('small','',(m[en?1:0]?'⏱ '+m[en?1:0]+' • ':'')+(en?'Free':'مفت')));
 foot.appendChild(go);
 body.appendChild(el('h2','',pick(c.title)));body.appendChild(el('p','',pick(c.desc)));body.appendChild(foot);
 a.appendChild(top);a.appendChild(el('span','mc-tag',((cat.icon||'')+' '+pick(cat.title)).trim()));a.appendChild(heart);a.appendChild(body);
 return a;
}
var css='.mc-list{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin:16px 0}'+
'.mc{position:relative;background:#fff;color:#0f172a;border-radius:22px;overflow:hidden;box-shadow:0 10px 30px rgba(15,23,42,.12)}'+
'.mc-img{display:flex;align-items:center;justify-content:center;aspect-ratio:16/9;font-size:56px;background:linear-gradient(135deg,var(--a),var(--b))}'+
'.mc-img img{width:100%;height:100%;object-fit:cover}'+
'.mc-tag,.mc-fav{position:absolute;top:12px;color:#fff;border:0;border-radius:99px}'+
'.mc-tag{inset-inline-start:12px;background:var(--a);padding:2px 14px;font-size:13px;line-height:2.3}'+
'.mc-fav{inset-inline-end:12px;width:42px;height:42px;background:rgba(0,0,0,.55);font-size:22px;cursor:pointer}'+
'.mc-body{padding:14px 18px 18px}.mc-body h2{margin:0;font-size:21px}.mc-body p{color:#475569;font-size:15px}'+
'.mc-foot{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}'+
'.mc-go{background:linear-gradient(90deg,var(--a),var(--b));color:#fff!important;text-decoration:none;border-radius:99px;padding:4px 20px;line-height:2.3}';
function render(data){
 var all=[];(data.sections||[]).forEach(function(s){(s.categories||[]).forEach(function(cat){(cat.courses||[]).forEach(function(c){all.push([c,cat]);});});});
 var show=hub?all:all.filter(function(p){return links.indexOf(links.find(function(l){return pathOf(l.getAttribute('href'))===pathOf(pick(p[0].url));}))>-1;});
 if(!show.length||(!hub&&show.length!==links.length))return;
 var style=el('style','',css);document.head.appendChild(style);
 var list=grid||el('div','mc-list');if(!grid)list.classList.add('mc-list');
 show.forEach(function(p){list.appendChild(card(p[0],p[1]));});
 if(!grid){var at=links[0].parentNode;at.parentNode.insertBefore(list,at);
  links.forEach(function(l){var h=l.parentNode,n=h.nextElementSibling,b=n&&n.nextElementSibling;[h,n,b].forEach(function(x){if(x)x.style.display='none';});});
 }
 var search=document.getElementById('course-search'),empty=document.getElementById('course-empty');
 if(search&&grid){search.addEventListener('input',function(){var q=search.value.trim().toLocaleLowerCase(),count=0;Array.prototype.forEach.call(list.children,function(c){var ok=!q||c.dataset.search.indexOf(q)>-1;c.hidden=!ok;if(ok)count++;});if(empty)empty.hidden=count!==0;});}
}
fetch('/app-catalog.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw new Error('catalog unavailable');return r.json();}).then(render).catch(function(){if(grid)grid.innerHTML='<p class="course-empty">کورسز کی فہرست ابھی لوڈ نہیں ہو سکی۔ صفحہ دوبارہ کھولیں۔</p>';});
})();
(function(){
 Array.prototype.forEach.call(document.querySelectorAll('a.cat'),function(a){
  var k=(a.getAttribute('href')||'').split('/').filter(Boolean).pop();
  var ext=(k==='business'||k==='ai-tech')?'svg':'jpg';
  var fallback=a.querySelector('.em');
  var img=document.createElement('img');
  img.alt='';
  img.loading='eager';
  img.decoding='async';
  img.width=640;
  img.height=360;
  img.style.cssText='display:block;width:100%;aspect-ratio:16/9;object-fit:contain;background:linear-gradient(135deg,#0f766e,#164e63);border-radius:0;margin:0 0 10px';
  img.onerror=function(){img.remove();if(fallback)fallback.style.display='flex';};
  img.onload=function(){if(fallback)fallback.style.display='none';};
  if(fallback)fallback.style.display='flex';
  a.insertBefore(img,a.firstChild);
  img.src='/courses/img/cat-'+k+'.'+ext+'?v=20270101';
 });
})();