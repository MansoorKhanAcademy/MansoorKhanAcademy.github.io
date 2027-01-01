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
