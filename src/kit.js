// ახალი აწყობა: კითხვა ზემოთ, ნომრების ზოლი ქვემოდან, ხმის დრო VT-დან. ტექსტი y 300-1630, y 800-დან ქვემოთ x 859-მდე
const N0=location.pathname.split('/').pop().replace('.html',''),K0=VT[N0],D=K0.D,V=K0.V,PH=K0.ph;
const sc=t=>{let k=0;V.forEach((v,i)=>{if(t>=v-.08)k=i});return k},FR=t=>Math.floor(t*30);
const shake=(t,a,s=0)=>(R(FR(t)+s)-.5)*a;
function KIT(o){const s=document.createElement('style');s.textContent=`#q{position:absolute;left:60px;top:304px;font-size:46px;line-height:1;padding:12px 24px 17px;white-space:nowrap;z-index:30;${o.q[1]}}#sh{position:absolute;left:0;top:1318px;width:1080px;height:760px;z-index:25;padding:16px 60px;font-size:124px;line-height:1.04;white-space:nowrap;${o.bar[0]}}#sh div{font:700 34px/1 N;font-stretch:75%;margin-top:12px;display:flex;align-items:center;gap:16px}#sh img{height:44px}`;document.head.appendChild(s);
document.body.insertAdjacentHTML('beforeend',`<div id=q>${o.q[0]}</div><div id=sh>557 21 65 42<br>555 57 00 99<div>${o.nologo?'':'<img src=logo.png>'}<span>${o.bar[1]}</span></div></div>`);
const Q=document.getElementById('q'),SH=document.getElementById('sh');window.BAR=t=>{const e=back(P(t,PH,.45));SH.style.transform=`translateY(${(1-e)*700}px)`;Q.style.transform=`scale(${1+.05*Math.max(0,Math.sin(t*3.2))})`;Q.style.transformOrigin='0 50%'}}
// სათაური: სიტყვები რიგრიგობით ამოხტება
function POP(el,txt,t,t0,step=.07){const w=txt.split(' ');el.innerHTML=w.map((x,i)=>{const p=t0<=.2?1:back(P(t,t0+i*step,.2));return `<span style="display:inline-block;transform:translateY(${(1-p)*40}px) scale(${mix(.6,1,p)});opacity:${p>0?1:0};margin-right:.22em">${x}</span>`}).join('')}
const fx=s=>s.replace(/=([-\d.]+)\/>/g,'="$1"/>');
