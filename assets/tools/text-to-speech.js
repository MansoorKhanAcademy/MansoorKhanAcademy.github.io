import { Client } from "https://esm.sh/@gradio/client@1.15.0";

const $ = (id) => document.getElementById(id);
const urdu = document.documentElement.lang === "ur";
const words = urdu ? {
 empty:"پہلے متن درج کریں۔", connecting:"وائس انجن سے رابطہ ہو رہا ہے…", generating:"آواز تیار ہو رہی ہے۔ براہِ کرم انتظار کریں…",
 ready:"آڈیو تیار ہے۔", fail:"اس وقت آواز نہیں بن سکی۔ دوبارہ کوشش کریں؛ مفت سرور مصروف ہو سکتا ہے۔",
 connectFail:"مفت وائس سرور سے رابطہ نہیں ہو سکا۔ کچھ دیر بعد دوبارہ کوشش کریں۔",
} : {
 empty:"Please enter some text first.", connecting:"Connecting to the voice engine…", generating:"Generating speech. Please wait…",
 ready:"Your audio is ready.", fail:"Speech generation failed. Please try again; the free server may be busy.",
 connectFail:"Could not connect to the free voice server. Please try again shortly.",
};
const text = $("ttsText"), button = $("ttsGenerate"), status = $("ttsStatus"), meter = $("ttsMeter");
let clientPromise;
text.addEventListener("input",()=> $("charCount").textContent=text.value.length);
$("ttsClear").addEventListener("click",()=>{text.value="";$("charCount").textContent="0";$("ttsResult").classList.remove("show");status.textContent="";text.focus();});
function getClient(){ if(!clientPromise) clientPromise=Client.connect("Ekam/Libra-TTS"); return clientPromise; }
function endpointsFrom(api){return api?.named_endpoints || api?.namedEndpoints || {};}
function chooseEndpoint(api){
 const eps=endpointsFrom(api);
 for(const name of ["/speak","/speak_1","/lambda"]) if(eps[name]) return [name,eps[name]];
 const key=Object.keys(eps).find(k=>/speak|tts|predict/i.test(k));
 return key ? [key,eps[key]] : null;
}
function payloadFor(endpoint, textValue){
 const params=endpoint?.parameters || endpoint?.inputs || [];
 const data={};
 for(const p of params){
   const key=p.parameter_name || p.name || p.label;
   if(!key) continue;
   const tag=((p.label||"")+" "+key+" "+(p.type||"")).toLowerCase();
   let value=p.default;
   if(/text|sentence|script|input/.test(tag) && !/style|description/.test(tag)) value=textValue;
   else if(/language|lang/.test(tag)) value=$("ttsLang").value;
   else if(/speaker|voice/.test(tag)) value=$("ttsVoice").value;
   else if(/style|emotion|tone/.test(tag)) value=$("ttsStyle").value;
   else if(/pace|speed/.test(tag)) value=$("ttsPace").value;
   else if(value===undefined || value===null){
     const choices=p.options||p.choices||p.enum;
     if(Array.isArray(choices)&&choices.length) value=choices[0];
     else if(/number|slider|integer|float/.test(tag)) value=0;
     else if(/checkbox|boolean/.test(tag)) value=false;
     else value="";
   }
   data[key]=value;
 }
 return data;
}
function findAudio(value){
 if(!value) return null;
 if(typeof value==="string" && /^(https?:|blob:|data:)/i.test(value)) return value;
 if(Array.isArray(value)){for(const item of value){const found=findAudio(item);if(found)return found;}}
 if(typeof value==="object"){
   for(const key of ["url","path","src","audio","value"]) if(value[key]){const found=findAudio(value[key]);if(found)return found;}
   if(value.data) return findAudio(value.data);
 }
 return null;
}
button.addEventListener("click", async()=>{
 const input=text.value.trim();
 if(!input){status.textContent=words.empty;return;}
 if(input.length>5000)return;
 button.disabled=true;meter.classList.add("show");$("ttsResult").classList.remove("show");status.className="status";status.textContent=words.connecting;
 try{
   const app=await getClient();
   const api=await app.view_api();
   const endpoint=chooseEndpoint(api);
   if(!endpoint) throw new Error("No speech endpoint found");
   status.textContent=words.generating;
   const result=await app.predict(endpoint[0],payloadFor(endpoint[1],input));
   const audioUrl=findAudio(result?.data);
   if(!audioUrl) throw new Error("No audio returned");
   const audio=$("ttsAudio"); audio.src=audioUrl; audio.load();
   $("ttsDownload").href=audioUrl;
   $("ttsDownload").download="mansoor-khan-academy-speech.wav";
   $("ttsResult").classList.add("show");status.textContent=words.ready;
 }catch(error){
   console.error("MKA TTS:",error);
   status.className="status error";
   status.textContent=(error?.message||"").toLowerCase().includes("connect")?words.connectFail:words.fail;
 }finally{button.disabled=false;meter.classList.remove("show");}
});
