// pictures for the store sets that every lesson can use: television screens. Run once per machine.
import {createRequire} from 'module'; import fs from 'fs'; const r=createRequire(process.env.NODE_GLOBALS||'/opt/node22/lib/node_modules/'); const pw=r('playwright'); const V=new URL('../../../',import.meta.url).pathname, K=new URL('./',import.meta.url).pathname; fs.mkdirSync(K+'tex',{recursive:true}); const T=K+'tex/', b64=(f)=>fs.readFileSync(f).toString('base64'), font=b64(V+'public/fonts/BricolageGrotesque.ttf'), logo=b64(V+'public/brand/logo.png');
const css=`@font-face{font-family:B;src:url(data:font/ttf;base64,${font});font-weight:200 800}*{box-sizing:border-box;margin:0}body{font-family:B;color:#17191E;letter-spacing:-.03em;background:transparent}`;
const b=await pw.chromium.launch(); const jobs=[]; const shot=(n,h,w,hh)=>jobs.push(async p=>{await p.setViewportSize({width:w,height:hh}); await p.setContent(`<style>${css}</style>${h}`); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:`${T}${n}.png`})});
const G='#2E9B57',R='#D9452F',L='#CDF85A';
const dark='#17191E',gr='#5C6470';
import {existsSync} from 'fs'; const S=V+'shots/draft/'; const pic=n=>existsSync(S+n+'.png')?`data:image/png;base64,${b64(S+n+'.png')}`:''; const paper='#FBFAF5';

const land=(sky,sun,a,b,c)=>`<div style="width:1280px;height:720px"><svg width="1280" height="720" viewBox="0 0 1280 720"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sky[0]}"/><stop offset="1" stop-color="${sky[1]}"/></linearGradient></defs><rect width="1280" height="720" fill="url(#s)"/><circle cx="930" cy="230" r="86" fill="${sun}"/><path d="M0 470L260 250L470 420L700 210L980 450L1280 300V720H0Z" fill="${a}"/><path d="M0 560Q320 430 640 540T1280 500V720H0Z" fill="${b}"/><path d="M0 650Q400 560 800 640T1280 620V720H0Z" fill="${c}"/></svg></div>`;
shot('tvA',land(['#2F6FB3','#BFE0F2'],'#FFF3C4','#6C86A6','#4C8A5E','#2F6B49'),1280,720);
shot('tvB',land(['#4B3A78','#F2A66B'],'#FFE2A0','#7A4A72','#4E3560','#2C2444'),1280,720);
shot('tvC',land(['#1F8FA8','#D9F1EA'],'#FFFFFF','#3E7F95','#2AA0A6','#E3C48C'),1280,720);
shot('frs',`<div style="width:1500px;height:258px;background:#2F5B41;color:#F4EFE4;text-align:center;font-size:150px;font-weight:800;line-height:236px;white-space:nowrap">Fruits &amp; Vegetables</div>`,1500,258);
let q=0; await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage(); while(q<jobs.length) await jobs[q++](p)})); await b.close(); console.log(jobs.length,'pictures');
