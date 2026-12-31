(()=>{'use strict';
const path=location.pathname.replace(/\\/+$/,'')||'/';
const key='mka-course-progress-v1:'+path;
let state={done:[],last:0};
try{const p=JSON.parse(localStorage.getItem(key)||'null');if(p&&Array.isArray(p.done))state=p}catch(e){}
const headings=[...document.querySelectorAll('h2,h3')].filter(h=>/^(?:day|lesson|week|دن|سبق|ہفتہ)\\s*[0-9۰-۹١-٩]+/i.test(h.textContent.trim()));
if(!headings.length)return;
const panel=document.createElement('section');panel.className='mka-progress-panel';panel.setAttribute('aria-live','polite');
panel.style.cssText='margin:1rem 0;padding:1rem;border:1px solid #9ca3af;border-radius:14px;background:var(--card,#f8fafc);color:inherit';
panel.innerHTML='<strong>Course progress</strong><div class="mka-progress-track" style="height:8px;background:#d1d5db;border-radius:8px;margin:.65rem 0;overflow:hidden"><div style="height:100%;width:0;background:#16a34a"></div></div><p style="margin:.25rem 0;font-size:.92em"></p><button type="button" style="font:inherit;padding:.45rem .8rem;border:1px solid currentColor;border-radius:8px;background:transparent;color:inherit">Continue learning</button>';
const first=headings[0];const h1=document.querySelector('h1');if(h1)h1.insertAdjacentElement('afterend',panel);else first.insertAdjacentElement('beforebegin',panel);
const bar=panel.querySelector('.mka-progress-track div'),summary=panel.querySelector('p'),resume=panel.querySelector('button');
function save(){try{localStorage.setItem(key,JSON.stringify(state))}catch(e){}}
function paint(){const n=state.done.length;bar.style.width=(n/headings.length*100)+'%';summary.textContent=n+' / '+headings.length+' lessons completed';headings.forEach((h,i)=>{const host=h.closest('details')||h;let b=host.parentElement.querySelector(':scope > .mka-done[data-for=\"'+i+'\"]');if(!b){b=document.createElement('button');b.type='button';b.className='mka-done';b.style.cssText='display:inline-block;margin:.35rem .4rem;padding:.25rem .65rem;border:1px solid currentColor;border-radius:8px;background:transparent;color:inherit;font:inherit;font-size:.85em';host.insertAdjacentElement('afterend',b);b.dataset.for=i;b.addEventListener('click',()=>{state.done=state.done.includes(i)?state.done.filter(x=>x!==i):[...state.done,i];state.last=i;save();paint()})}b.textContent=state.done.includes(i)?'✓ Completed · Undo':'Mark lesson complete';b.setAttribute('aria-pressed',String(state.done.includes(i)))})}
resume.addEventListener('click',()=>{headings[Math.min(state.last,headings.length-1)].scrollIntoView({behavior:'smooth',block:'start'})});
headings.forEach((h,i)=>{h.addEventListener('click',()=>{state.last=i;save()});});
let ticking=false;window.addEventListener('scroll',()=>{if(ticking)return;ticking=true;requestAnimationFrame(()=>{let best=0;headings.forEach((h,i)=>{if(h.getBoundingClientRect().top<window.innerHeight*.45)best=i});if(best!==state.last){state.last=best;save()}ticking=false})},{passive:true});
paint();if(state.last>0&&state.done.length){} 
})();