/* Slide courses: recorded MP3 voice; na mile to phone wali awaz */
(function(){
 var map={},player=null;
 fetch('audio/map.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():{};}).then(function(m){map=m;}).catch(function(){});
 var button=document.getElementById('listen'),oldStop=stopVoice,oldListen=button.onclick;
 stopVoice=function(){if(player){player.onerror=null;player.pause();player=null;}oldStop();};
 button.onclick=function(e){
  var f=map[(lang=='en'?'en-':'')+L+'-'+S];
  if(!f)return oldListen(e);
  stopVoice();
  var a=player=new Audio('audio/'+f),done=false;
  var back=function(){if(done||player!==a)return;done=true;player=null;oldListen(e);};
  a.onerror=back;
  a.play().catch(back);
 };
})();
