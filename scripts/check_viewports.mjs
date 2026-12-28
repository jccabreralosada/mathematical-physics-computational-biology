// Real Chromium checks against rendered static site. No npm packages.
// Run after quarto render on a machine with Chrome/Chromium and Node 22+.
import {spawn, spawnSync} from 'node:child_process';
import {mkdtempSync, readFileSync, readdirSync, rmSync, existsSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const chrome=process.env.CHROME_BIN || ['google-chrome','chromium','chromium-browser'].find(x=>spawnSync('which',[x]).status===0);
if(!chrome) throw Error('Chrome/Chromium required');
const profile=mkdtempSync(join(tmpdir(),'study-chrome-'));
const proc=spawn(chrome,['--headless','--no-sandbox','--disable-dev-shm-usage','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:'ignore'});
const port=await new Promise((resolve,reject)=>{let n=0;let id=setInterval(()=>{const p=join(profile,'DevToolsActivePort');if(existsSync(p)){clearInterval(id);resolve(readFileSync(p,'utf8').split('\n')[0]);}else if(++n>300){clearInterval(id);reject(Error('Chrome startup timeout'));}},100);});
const server=spawn('python3',['-m','http.server','8765','--bind','127.0.0.1','--directory','_site'],{stdio:'ignore'});
const delay=ms=>new Promise(r=>setTimeout(r,ms));
await delay(500);
let ws;
try{
 const pages=await (await fetch('http://127.0.0.1:'+port+'/json/list')).json();
 ws=new WebSocket(pages.find(p=>p.type==='page').webSocketDebuggerUrl);
 await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j;});
 let id=0;const pending=new Map();
 ws.onmessage=e=>{const d=JSON.parse(e.data);if(d.id&&pending.has(d.id)){const [r,j]=pending.get(d.id);pending.delete(d.id);d.error?j(Error(JSON.stringify(d.error))):r(d.result)}};
 const cdp=(method,params={})=>new Promise((r,j)=>{const key=++id;pending.set(key,[r,j]);ws.send(JSON.stringify({id:key,method,params}));});
 const ev=async expression=>{const r=await cdp('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;};
 await cdp('Page.enable');
 const developed=JSON.parse(readFileSync('modules/manifest.json','utf8')).modules.filter(m=>m.status!=='planned').map(m=>m.id);
 const modulePaths=developed.flatMap(mid=>readdirSync('modules/'+mid,{recursive:true}).filter(p=>p.endsWith('.qmd')).map(p=>'modules/'+mid+'/'+p.replace(/\.qmd$/,'.html'))).sort();
 const rootPaths=['index','about','curriculum','study-guide','bibliography','glossary','template-preview'].map(p=>p+'.html');
 const paths=[...rootPaths,...modulePaths];
 if(!modulePaths.length||paths.some(p=>!existsSync('_site/'+p)))throw Error('Missing rendered pages');
 console.log('Module pages to validate:',modulePaths.length,'Root pages:',rootPaths.length);
 for(const width of [360,390,768,1280]){
  await cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:width<768});
  for(const path of paths){
   const url='http://127.0.0.1:8765/'+path;
   await cdp('Page.navigate',{url});
   for(let n=0;n<80;n++){await delay(200);if(await ev(`location.href===${JSON.stringify(url)} && document.readyState==='complete'`))break;if(n===79)throw Error('Page load timeout '+path);}
   const modulePage=path.startsWith('modules/');
   const lesson=/\/U\d+\/L\d+\.html$/.test(path);
   const math=await ev("document.querySelectorAll('main .math').length");
   if(lesson&&!math)throw Error('Lesson missing authored mathematics '+path);
   if(path==='template-preview.html'&&math!==4)throw Error('Template preview must render all four authored equations; got '+math);
   // Verify both the default view and the expanded exercise solutions.
   await ev("document.querySelectorAll('main details').forEach(d=>d.open=true)");
   if(math){
    for(let n=0;n<100;n++){
     if(await ev("Array.from(document.querySelectorAll('main .math')).every(e=>e.querySelector('mjx-container, .MathJax, .MathJax_Display'))"))break;
     await delay(200);
     if(n===99)throw Error('Not all authored equations rendered '+path);
    }
    await delay(150);
    const errors=await ev(`(() => {
     const out=[];
     for(const e of document.querySelectorAll('main mjx-merror, main [data-mml-node="merror"], main .MathJax_Error'))out.push(e.textContent);
     for(const e of document.querySelectorAll('main .math.inline')){
      if(!e.getClientRects().length)continue;
      const m=e.querySelector('mjx-container, .MathJax');
      if(!m)continue;
      const p=e.closest('p, li, td, th, figcaption, h1, h2, h3, h4')||document.querySelector('main.content');
      const c=getComputedStyle(p), available=p.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight);
      if(available>0 && Math.max(m.scrollWidth,m.getBoundingClientRect().width,(m.querySelector("mjx-math")||m).scrollWidth,(m.querySelector("mjx-math")||m).getBoundingClientRect().width)<=available+1 && Math.max(m.scrollWidth,m.getBoundingClientRect().width,(m.querySelector("mjx-math")||m).scrollWidth,(m.querySelector("mjx-math")||m).getBoundingClientRect().width)<=e.clientWidth+2 &&
         getComputedStyle(e).overflowX!=='visible')out.push('Unexpected inline scroller: '+e.textContent);
     }
     for(const e of document.querySelectorAll('main .math.inline')){
      if(!e.getClientRects().length)continue;
      const m=e.querySelector('mjx-math');
      if(m && m.getBoundingClientRect().width>e.clientWidth+3 && getComputedStyle(e).overflowX==='visible')out.push('Uncontained inline formula: '+e.textContent);
     }
     return out;
    })()`);
    if(errors.length)throw Error('Math rendering regression '+width+' '+path+' '+JSON.stringify(errors));
   }
   const result=await ev(`(() => {const root=document.documentElement, main=document.querySelector('main'), nav=document.querySelector('.study-navigation'), toolbar=document.querySelector('.quarto-secondary-nav'), menu=toolbar?.querySelector('.quarto-btn-toggle'), search=toolbar?.querySelector('.quarto-search-button, .aa-DetachedSearchButton, #quarto-search-button'), title=toolbar?.querySelector('.quarto-secondary-nav-title'), luminance=c=>{const s=c.match(/[\\d.]+/g).slice(0,3).map(Number).map(x=>x/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*s[0]+.7152*s[1]+.0722*s[2]}, contrast=(a,b)=>{const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)}, shown=e=>!!e && e.getBoundingClientRect().width>0 && e.getBoundingClientRect().height>0 && getComputedStyle(e).visibility!=='hidden'; return {viewport:root.clientWidth,document:root.scrollWidth,main:main?.getBoundingClientRect().width,nav:!!nav,sidebar:!!document.querySelector('#quarto-sidebar'),math:document.querySelectorAll('mjx-container, .MathJax').length,refs:document.querySelectorAll('#refs').length,location:!!document.querySelector('.study-location'),crumbs:[...document.querySelectorAll('.quarto-page-breadcrumbs')].filter(shown).length,menu:shown(menu),search:shown(search),titleContrast:shown(title)?contrast(getComputedStyle(title).color,getComputedStyle(toolbar).backgroundColor):null,font:parseFloat(getComputedStyle(main).fontSize),images:[...main.querySelectorAll('img')].map(i=>i.naturalWidth)};})()`);
   if(result.document>result.viewport+3)console.log('Overflow elements',await ev(`Array.from(document.querySelectorAll('main *')).filter(e=>e.getBoundingClientRect().right>document.documentElement.clientWidth+2 && e.getBoundingClientRect().width>0&&!e.closest('.math.display,.math-inline-wide,.table-responsive,pre')).slice(0,12).map(e=>[e.tagName,e.className?.toString(),e.getBoundingClientRect().right,e.textContent?.slice(0,80)])`));
   console.log(width,path,JSON.stringify(result));
   if(result.viewport>width+2||result.document>result.viewport+3||modulePage&&(!result.nav||!result.location)||!result.sidebar||result.crumbs>0||width<500&&(!result.menu||!result.search||result.font<16||result.main<width-90)||result.titleContrast!==null&&result.titleContrast<4.5||width<500&&result.titleContrast===null||result.images.some(w=>w===0)||math&&!result.math||lesson&&result.refs!==1)throw Error('Viewport/navigation regression '+JSON.stringify(result));
  }
 }
}finally{ws?.close();server.kill();proc.kill();await delay(250);rmSync(profile,{recursive:true,force:true});}

