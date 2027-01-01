/* Course awaz: har details box mein Listen button */
(function(){
var en=(document.documentElement.lang||'').indexOf('en')===0,player=null,active=null;
var play=en?'\ud83d\udd0a Listen':'\ud83d\udd0a \u0633\u0646\u06cc\u06ba';
var stop=en?'\u23f9 Stop':'\u23f9 \u0631\u0648\u06a9\u06cc\u06ba';
var base=location.pathname.replace(/[^\/]*$/,'')+'audio/';
function halt(){if(player)player.pause();if(active)active.textContent=play;player=active=null;}
fetch(base+'map.json',{cache:'no-cache'}).then(function(r){return r.json();}).then(function(map){
 Array.prototype.forEach.call(document.querySelectorAll('details'),function(d,i){
  if(!map[i])return;
  var b=document.createElement('button');b.type='button';b.className='btn';b.textContent=play;
  b.onclick=function(){
   var same=active===b;halt();if(same)return;
   active=b;b.textContent=stop;player=new Audio(base+map[i]);player.onended=halt;player.play().catch(halt);
  };
  d.insertBefore(b,d.querySelector('summary').nextSibling);
 });
}).catch(function(){});
})();
