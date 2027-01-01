(function(){
var en=(document.documentElement.lang||'').indexOf('en')===0;
var META={'tajweed':['چھ اسباق','6 lessons','#0f766e','#14b8a6'],'youtube-shorts-30-days':['30 دن','30 days','#6d28d9','#a855f7'],'ai-tools':['چھ اسباق','6 lessons','#075985','#22d3ee'],'affiliate-marketing':['','','#075985','#22d3ee'],'ecommerce':['','','#0e7490','#22d3ee'],'freelancing':['','','#1e3a8a','#38bdf8']};
var hub=document.querySelector('.cats');
var links=Array.prototype.slice.call(document.querySelectorAll('h2 > a'));
if(!hub&&!links.length)return;
function pathOf(u){return new URL(u,location.origin).pathname;}
function pick(o){return o?(typeof o==='string'?o:(o[en?'en':'ur']||'')):'';}
function el(tag,cls,text){var e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e;}
function saved(){try{return JSON.parse(localStorage.getItem('mkaFavs'))||[];}catch(e){return [];}}
function card(c,cat){
  var path=pathOf(pick(c.url)),slug=path.split('/').filter(Boolean).pop(),m=META[slug]||['','','#0e7490','#22d3ee'];
  var a=el('article','mc');a.style.setProperty('--a',m[2]);a.style.setProperty('--b',m[3]);
  var top=el('a','mc-img');top.href=path;
  if(META[slug]){var i=el('img');i.src='/courses/img/'+slug+(META[slug]&&['ai-tools','affiliate-marketing','ecommerce','freelancing'].indexOf(slug)>-1?'.svg':'.jpg');i.alt=pick(c.title);i.loading='lazy';top.appendChild(i);}
  else top.textContent=cat.icon||'📘';
  var heart=el('button','mc-fav');heart.type='button';heart.setAttribute('aria-label',en?'Favourite':'پسندیدہ');
  function paint(){var on=saved().indexOf(slug)>-1;heart.textContent=on?'♥':'♡';heart.setAttribute('aria-pressed',on);}
  heart.onclick=function(){var l=saved(),x=l.indexOf(slug);if(x>-1)l.splice(x,1);else l.push(slug);try{localStorage.setItem('mkaFavs',JSON.stringify(l));}catch(e){}paint();};
  paint();
  var body=el('div','mc-body'),foot=el('div','mc-foot'),go=el('a','mc-go',en?'Start free →':'مفت شروع کریں ←');go.href=path;
  var time=m[en?1:0];foot.appendChild(el('small','',(time?'⏱ '+time+' • ':'')+(en?'Free':'مفت')));foot.appendChild(go);
  body.appendChild(el('h2','',pick(c.title)));body.appendChild(el('p','',pick(c.desc)));body.appendChild(foot);
  a.appendChild(top);a.appendChild(el('span','mc-tag',((cat.icon||'')+' '+pick(cat.title)).trim()));a.appendChild(heart);a.appendChild(body);
  return a;
}
var css='.mc-list{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));margin:16px 0}'+
'.mc{position:relative;background:#fff;color:#0f172a;border-radius:22px;overflow:hidden;box-shadow:0 10px 30px rgba(15,23,42,.12)}'+
'.mc-img{display:flex;align-items:center;justify-content:center;aspect-ratio:16/9;font-size:56px;background:linear-gradient(135deg,var(--a),var(--b))}'+
'.mc-img img{width:100%;height:100%;object-fit:cover}'+
'.mc-tag,.mc-fav{position:absolute;top:12px;color:#fff;border:0;border-radius:99px}'+
'.mc-tag{inset-inline-start:12px;background:var(--a);padding:2px 14px;font-size:13px;line-height:2.3}'+
'.mc-fav{inset-inline-end:12px;width:42px;height:42px;background:rgba(0,0,0,.55);font-size:22px;cursor:pointer}'+
'.mc-body{padding:14px 18px 18px}.mc-body h2{margin:0;font-size:21px}.mc-body p{color:#475569;font-size:15px}'+
'.mc-foot{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}'+
'.mc-go{background:linear-gradient(90deg,var(--a),var(--b));color:#fff!important;text-decoration:none;border-radius:99px;padding:4px 20px;line-height:2.3}';
fetch('/app-catalog.json',{cache:'no-cache'}).then(function(r){return r.json();}).then(function(d){
  var all=[];(d.sections||[]).forEach(function(s){(s.categories||[]).forEach(function(cat){(cat.courses||[]).forEach(function(c){all.push([c,cat]);});});});
  var want=links.map(function(l){return pathOf(l.getAttribute('href'));});
  var show=hub?all:all.filter(function(p){return want.indexOf(pathOf(pick(p[0].url)))>-1;});
  if(!show.length||(!hub&&show.length!==want.length))return;
  var style=el('style','',css);document.head.appendChild(style);
  var list=el('div','mc-list');show.forEach(function(p){list.appendChild(card(p[0],p[1]));});
  var at=hub||links[0].parentNode;at.parentNode.insertBefore(list,at);
  if(!hub)links.forEach(function(l){var h=l.parentNode,n=h.nextElementSibling,b=n&&n.nextElementSibling;[h,n,b].forEach(function(x){if(x)x.style.display='none';});});
}).catch(function(){});
})();

/* category images */
(function(){
Array.prototype.forEach.call(document.querySelectorAll('a.cat'),function(a){
  var k=a.getAttribute('href').split('/').filter(Boolean).pop();
  var i=new Image();
  i.alt='';
  i.style.cssText='display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px;margin-bottom:8px';
  i.onload=function(){var e=a.querySelector('.em');if(e)e.style.display='none';a.insertBefore(i,a.firstChild);};
  var svg=k==='business'||k==='ai-tech';
  i.src='/courses/img/cat-'+k+(svg?'.svg?v=20270101':'.jpg');
});
})();