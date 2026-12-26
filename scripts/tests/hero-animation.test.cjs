const test=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const path=require('node:path');
const ROOT=path.join(__dirname,'../..');
const config=JSON.parse(fs.readFileSync(path.join(ROOT,'templates/hero-materials.json')));
const source=fs.readFileSync(path.join(ROOT,'assets/home-hero/hero.js'),'utf8');
function harness({reduced=false,mobile=false}={}){
 let now=0,id=0; const tasks=new Map(),events={},media={}; let observer;
 function element(){return {dataset:{},attrs:{},style:{setProperty(){}},handlers:{},textContent:'',hidden:true,setAttribute(n,v){this.attrs[n]=String(v)},removeAttribute(n){delete this.attrs[n]},hasAttribute(n){return n in this.attrs},toggleAttribute(n,v){if(v)this.setAttribute(n,'');else this.removeAttribute(n)},addEventListener(n,fn){this.handlers[n]=fn},getBoundingClientRect(){return {width:100}},click(){this.handlers.click()}};}
 const root=element(),parts={};
 for(const selector of ['.mh-config','.mh-overlay','.mh-annotation','.mh-trace','.mh-label','.mh-controls','.mh-toggle','.mh-next','.mh-counter','.mh-toggle-text'])parts[selector]=element();
 parts['.mh-config'].textContent=JSON.stringify(config);
 root.querySelector=s=>parts[s];root.querySelectorAll=()=>[element(),element()];
 const document={hidden:false,querySelector:()=>root,addEventListener:(n,fn)=>events[n]=fn};
 const context={document,matchMedia(q){return media[q]||(media[q]={matches:q.includes('reduced-motion')?reduced:mobile,addEventListener(n,fn){this.listener=fn}})},IntersectionObserver:class{constructor(cb){observer=cb}observe(){}},performance:{now:()=>now},setTimeout(fn,delay){tasks.set(++id,{at:now+delay,fn});return id},clearTimeout:id=>tasks.delete(id)};
 context.window={IntersectionObserver:context.IntersectionObserver};vm.runInNewContext(source,context);
 const tick=ms=>{let end=now+ms;for(;;){let next=[...tasks].sort((a,b)=>a[1].at-b[1].at)[0];if(!next||next[1].at>end)break;now=next[1].at;tasks.delete(next[0]);next[1].fn()}now=end};
 return {root,parts,document,media,tasks,tick,visible(value){observer([{isIntersecting:value}])},hidden(value){document.hidden=value;events.visibilitychange()}};
}
test('all six materials run in order with a blank pause before replay',()=>{
 const h=harness();h.visible(true);const seen=[h.root.dataset.mhMaterial];for(let i=0;i<5;i++){h.tick(config.durationMs);seen.push(h.root.dataset.mhMaterial)}
 assert.deepEqual(seen,config.materials.map(m=>m.name));h.tick(config.durationMs);assert.equal(h.root.hasAttribute('data-mh-show'),false);h.tick(config.restartPauseMs-1);assert.equal(h.root.dataset.mhMaterial,'Silica Sand');h.tick(1);assert.equal(h.root.dataset.mhMaterial,'Structural Steel');assert.equal(h.tasks.size,1);
});
test('manual pause and resume preserve the remaining material time',()=>{
 const h=harness();h.visible(true);h.tick(1200);h.parts['.mh-toggle'].click();h.tick(10000);assert.equal(h.root.dataset.mhMaterial,'Structural Steel');assert.equal(h.tasks.size,0);h.parts['.mh-toggle'].click();h.tick(config.durationMs-1201);assert.equal(h.root.dataset.mhMaterial,'Structural Steel');h.tick(1);assert.equal(h.root.dataset.mhMaterial,'HDPE Pipes');
});
test('scrolling offscreen pauses timers and returning resumes them',()=>{
 const h=harness();h.visible(true);h.tick(1000);h.visible(false);h.tick(20000);assert.equal(h.tasks.size,0);assert.equal(h.root.dataset.mhMaterial,'Structural Steel');h.visible(true);h.tick(config.durationMs-1000);assert.equal(h.root.dataset.mhMaterial,'HDPE Pipes');
});
test('an inactive browser tab suspends playback without overriding user pause',()=>{
 const h=harness();h.visible(true);h.tick(900);h.hidden(true);h.tick(15000);assert.equal(h.tasks.size,0);h.hidden(false);h.tick(config.durationMs-900);assert.equal(h.root.dataset.mhMaterial,'HDPE Pipes');h.parts['.mh-toggle'].click();h.hidden(true);h.hidden(false);assert.equal(h.tasks.size,0);assert.equal(h.root.dataset.mhState,'paused');
});
test('reduced motion starts static, permits manual next, and does not auto-rotate',()=>{
 const h=harness({reduced:true});h.visible(true);assert.equal(h.root.hasAttribute('data-mh-manual'),true);assert.equal(h.parts['.mh-toggle'].attrs['aria-pressed'],'true');assert.equal(h.tasks.size,0);h.parts['.mh-next'].click();h.tick(30000);assert.equal(h.root.dataset.mhMaterial,'HDPE Pipes');assert.equal(h.tasks.size,0);assert.equal(h.parts['.mh-toggle-text'].textContent,'Play');
});
test('mobile geometry uses the cropped image coordinate system with the same material markers',()=>{
 const h=harness({mobile:true,reduced:true});assert.equal(h.parts['.mh-overlay'].attrs.viewBox,config.mobileViewBox.join(' '));h.parts['.mh-next'].click();assert.equal(h.parts['.mh-label'].attrs.x,String(config.materials[1].mobile.label[0]));assert.equal(h.parts['.mh-trace'].attrs.d.startsWith('M1770 184'),true);
});
