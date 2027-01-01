/* Course motion graphics: halki animation, koi library nahi */
(function(){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches||window.__mkaMotion)return;
 window.__mkaMotion=1;
 var css=document.createElement('style');
 css.textContent=
 '@keyframes mkaFloat{50%{transform:translateY(-10px) rotate(4deg)}}'+
 '@keyframes mkaBob{50%{transform:scale(1.18)}}'+
 '@keyframes mkaDown{50%{transform:translateY(7px)}}'+
 '@keyframes mkaIn{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}'+
 '@keyframes mkaFall{to{transform:translate(var(--x),105vh) rotate(720deg)}}'+
 '#stage .big{animation:mkaFloat 3s ease-in-out infinite}'+
 '#stage .row .i{display:inline-block;animation:mkaBob 2.4s ease-in-out infinite}'+
 '#stage .arrow path{animation:mkaDown 1.2s ease-in-out infinite}'+
 '.mka-in{animation:mkaIn .6s ease both}'+
 'details[open]>p{animation:mkaIn .45s ease both}'+
 '#mka-read{position:fixed;left:0;bottom:0;height:5px;width:100%;background:linear-gradient(90deg,#0f766e,#f4a818);transform-origin:left;transform:scaleX(0);z-index:2147482000}'+
 '.mka-bit{position:fixed;top:-12px;width:9px;height:14px;z-index:2147482500;pointer-events:none;animation:mkaFall 1.8s ease-in forwards}';
 document.head.appendChild(css);

 function party(){
  var colors=['#0f766e','#f4a818','#e11d48','#2563eb','#7c3aed'];
  for(var i=0;i<45;i++){
   var b=document.createElement('i');b.className='mka-bit';
   b.style.left=Math.random()*100+'vw';b.style.background=colors[i%5];
   b.style.setProperty('--x',(Math.random()*160-80)+'px');b.style.animationDelay=Math.random()*.4+'s';
   document.body.appendChild(b);setTimeout(function(x){x.remove();},2400,b);
  }
 }
 /* quiz ka sahi jawab */
 document.addEventListener('click',function(e){
  var o=e.target.closest&&e.target.closest('.opt');
  if(o)setTimeout(function(){if(o.classList.contains('right'))party();},60);
 });

 /* din wale courses: scroll par cards ubharen aur reading bar */
 if(document.getElementById('stage'))return;
 var items=document.querySelectorAll('details,.box,h2');
 if('IntersectionObserver' in window){
  var seen=new IntersectionObserver(function(list){
   list.forEach(function(x){if(x.isIntersecting){x.target.classList.add('mka-in');seen.unobserve(x.target);}});
  });
  Array.prototype.forEach.call(items,function(x){seen.observe(x);});
 }
 var bar=document.createElement('div');bar.id='mka-read';document.body.appendChild(bar);
 addEventListener('scroll',function(){
  var max=document.documentElement.scrollHeight-innerHeight;
  bar.style.transform='scaleX('+(max>0?Math.min(1,scrollY/max):0)+')';
 },{passive:true});
})();

/* Naqsha animation: /courses/anim/<course>.json se */
(function(){
 if(window.__mkaMap)return;window.__mkaMap=1;
 var slug=location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop();
 fetch('/courses/anim/'+slug+'.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():null;}).then(function(data){
  if(!data)return;
  var css=document.createElement('style');
  css.textContent=
  '.mka-map{max-width:420px;margin:14px auto;padding:12px;border:2px solid #0f766e;border-radius:18px;background:#fff;color:#0f172a;text-align:center}'+
  '.mka-node{border:2px solid #cbd5e1;border-radius:14px;padding:8px;opacity:.5;animation:mkaLit var(--t) infinite;animation-delay:var(--d)}'+
  '.mka-node b{display:block;font-size:30px;line-height:1.4}'+
  '.mka-link{position:relative;height:30px;width:4px;margin:auto;background:#cbd5e1}'+
  '.mka-link i{position:absolute;left:-5px;top:0;width:14px;height:14px;border-radius:50%;background:#f4a818;opacity:0;animation:mkaRun var(--t) linear infinite;animation-delay:var(--d)}'+
  '@keyframes mkaLit{0%,24%{opacity:1;border-color:#f4a818;transform:scale(1.04)}30%,100%{opacity:.5}}'+
  '@keyframes mkaRun{0%{top:0;opacity:1}24%{top:18px;opacity:1}25%,100%{opacity:0}}'+
  '@media (prefers-reduced-motion:reduce){.mka-node{animation:none;opacity:1}.mka-link i{animation:none}}';
  document.head.appendChild(css);
  function make(steps){
   var en=(document.documentElement.lang||'').indexOf('en')===0,box=document.createElement('div');
   box.className='mka-map';box.dir=en?'ltr':'rtl';
   var step=1.6,total=steps.length*step+'s';
   steps.forEach(function(s,i){
    var n=document.createElement('div');n.className='mka-node';
    var icon=document.createElement('b');icon.textContent=s.icon;
    var text=document.createElement('span');text.textContent=en?s.en:s.ur;
    n.appendChild(icon);n.appendChild(text);
    n.style.setProperty('--t',total);n.style.setProperty('--d',i*step+'s');box.appendChild(n);
    if(i<steps.length-1){
     var link=document.createElement('div');link.className='mka-link';
     var dot=document.createElement('i');dot.style.setProperty('--t',total);dot.style.setProperty('--d',(i*step+step*.6)+'s');
     link.appendChild(dot);box.appendChild(link);
    }
   });
   return box;
  }
  var stage=document.getElementById('stage');
  if(stage){
   /* slide course: har sabaq ki pehli slide ke neeche */
   var draw=function(){
    var scene=stage.querySelector('.scene');
    if(scene&&S===0&&data[L+1]&&!scene.querySelector('.mka-map'))scene.appendChild(make(data[L+1]));
   };
   new MutationObserver(draw).observe(stage,{childList:true});draw();
  }else{
   /* din wala course: key = din ka number */
   Array.prototype.forEach.call(document.querySelectorAll('details'),function(d,i){
    if(data[i+1])d.appendChild(make(data[i+1]));
   });
  }
 }).catch(function(){});
})();
