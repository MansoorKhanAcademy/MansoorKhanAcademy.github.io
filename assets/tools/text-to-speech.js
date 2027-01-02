import { Client } from "https://esm.sh/@gradio/client@1.15.0";

const $ = (id) => document.getElementById(id);
const urdu = document.documentElement.lang === "ur";
const msg = urdu ? {
 empty:"پہلے متن درج کریں۔", connecting:"وائس انجن سے رابطہ ہو رہا ہے…",
 queued:"سرور کی قطار میں درخواست بھیج دی گئی ہے…", generating:"آواز تیار ہو رہی ہے…",
 ready:"آڈیو تیار ہے۔", failed:"آواز تیار نہیں ہو سکی۔",
 details:"خرابی کی تفصیل: ", clear:"متن صاف کریں"
} : {
 empty:"Please enter some text first.", connecting:"Connecting to the voice engine…",
 queued:"Your request has entered the server queue…", generating:"Generating speech…",
 ready:"Your audio is ready.", failed:"Speech could not be generated.",
 details:"Error details: ", clear:"Clear text"
};
const textBox=$("ttsText"), button=$("ttsGenerate"), status=$("ttsStatus"), meter=$("ttsMeter");
let clientPromise;
textBox.addEventListener("input",()=>{$("charCount").textContent=textBox.value.length;});
$("ttsClear").addEventListener("click",()=>{
 textBox.value="";$("charCount").textContent="0";$("ttsResult").classList.remove("show");
 status.textContent="";textBox.focus();
});
function getClient(){
 if(!clientPromise) clientPromise=Client.connect("Ekam/Libra-TTS");
 return clientPromise;
}
function descriptor(p){
 return [p?.label,p?.parameter_name,p?.name,p?.component,p?.type].filter(Boolean).join(" ").toLowerCase();
}
function endpointList(api){
 return Object.entries(api?.named_endpoints||{}).map(([name,meta])=>({name,meta,params:meta?.parameters||[],returns:meta?.returns||[]}));
}
function selectEndpoint(api){
 const candidates=endpointList(api).map(e=>{
  const labels=e.params.map(descriptor).join(" ");
  const outputs=e.returns.map(descriptor).join(" ");
  let score=0;
  if(/text|textbox|sentence|script|input/.test(labels)) score+=8;
  if(/audio/.test(outputs)) score+=10;
  if(/speak/.test(e.name)) score+=3;
  if(e.name==="/lambda") score-=5;
  return {...e,score};
 }).filter(e=>e.params.length>0).sort((a,b)=>b.score-a.score);
 return candidates[0]||null;
}
function parameterValue(p){
 const d=descriptor(p);
 if(/text|sentence|script|input/.test(d) && !/style|description/.test(d)) return textBox.value.trim();
 if(/voice|speaker/.test(d)) return $("ttsVoice").value;
 if(/language|lang/.test(d)) return $("ttsLang").value;
 if(/style|emotion|tone/.test(d)) return $("ttsStyle").value;
 if(/pace|speed/.test(d)) return $("ttsPace").value;
 if(p && Object.prototype.hasOwnProperty.call(p,"parameter_default")) return p.parameter_default;
 if(p && Object.prototype.hasOwnProperty.call(p,"default")) return p.default;
 if(p?.type==="boolean") return false;
 if(p?.type==="number" || p?.type==="integer") return 0;
 if(p?.component==="Textbox") return textBox.value.trim();
 return null;
}
function findAudio(value,depth=0){
 if(value==null||depth>6) return null;
 if(typeof value==="string"){
  if(/^(https?:|blob:|data:)/i.test(value)) return value;
  if(value.startsWith("/file=")) return "https://ekam-libra-tts.hf.space"+value;
  return null;
 }
 if(Array.isArray(value)){
  for(const item of value){const found=findAudio(item,depth+1);if(found)return found;}
  return null;
 }
 if(typeof value==="object"){
  for(const key of ["url","src","audio","value","data"]){
   if(value[key]){const found=findAudio(value[key],depth+1);if(found)return found;}
  }
 }
 return null;
}
function readableError(error){
 const raw=String(error?.message||error||"").replace(/\s+/g," ").trim();
 if(/queue|busy|rate.?limit|gpu|zero.?gpu|overloaded|503|429/i.test(raw))
  return urdu?"مفت وائس سرور اس وقت مصروف ہے یا قطار میں ہے۔ کچھ دیر بعد دوبارہ کوشش کریں۔":"The free voice server is busy or queued. Please try again shortly.";
 if(/failed to fetch|networkerror|load failed|websocket|connect/i.test(raw))
  return urdu?"وائس سرور سے رابطہ منقطع ہو گیا۔ انٹرنیٹ چیک کرکے دوبارہ کوشش کریں۔":"Could not reach the voice server. Check your connection and try again.";
 return msg.details+raw.slice(0,220);
}
button.addEventListener("click",async()=>{
 const input=textBox.value.trim();
 if(!input){status.textContent=msg.empty;return;}
 if(input.length>5000)return;
 button.disabled=true;meter.classList.add("show");$("ttsResult").classList.remove("show");
 status.className="status";status.textContent=msg.connecting;
 try{
  const app=await getClient();
  const api=await app.view_api();
  const endpoint=selectEndpoint(api);
  if(!endpoint) throw new Error("No callable speech endpoint was found in the model API.");
  const payload=endpoint.params.map(parameterValue);
  if(!payload.some((v,i)=>/text|sentence|script|input/.test(descriptor(endpoint.params[i])) && typeof v==="string" && v.trim()))
   throw new Error("The selected API endpoint has no recognizable text input: "+endpoint.name);
  status.textContent=msg.queued;
  const result=await app.predict(endpoint.name,payload);
  const audioUrl=findAudio(result?.data);
  if(!audioUrl) throw new Error("The speech endpoint returned no playable audio. Endpoint: "+endpoint.name);
  const audio=$("ttsAudio");audio.src=audioUrl;audio.load();
  $("ttsDownload").href=audioUrl;
  $("ttsDownload").download="mansoor-khan-academy-speech.wav";
  $("ttsResult").classList.add("show");status.textContent=msg.ready;
 }catch(error){
  console.error("MKA TTS request failed:",error);
  status.className="status error";status.textContent=msg.failed+" "+readableError(error);
 }finally{
  button.disabled=false;meter.classList.remove("show");
 }
});
