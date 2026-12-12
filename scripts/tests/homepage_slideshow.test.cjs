"use strict";
const {test} = require("node:test");
const assert = require("node:assert/strict");
const {initHero} = require("../../assets/homepage-slideshow.js");

function element(extra = {}) {
  return Object.assign({attrs:{},events:{},dataset:{},textContent:"",hidden:false,
    setAttribute(k,v){this.attrs[k]=v;},
    addEventListener(k,v){(this.events[k] ||= []).push(v);},
    emit(k,event={}){return Promise.all((this.events[k] || []).map(fn=>fn(event)));},
    querySelector(s){return this.children?.[s] || null;},
  },extra);
}
function harness({reduced=false, fail=0} = {}) {
  const tasks = new Map(); let id=0, intersection;
  const motion=element({matches:reduced});
  const doc=element({hidden:false});
  const icon=element(), play=element({children:{"[data-hero-play-icon]":icon}});
  const prev=element(), next=element(), count=element(), caption=element(), status=element();
  const controls=element({hidden:true,children:{"[data-hero-play]":play,"[data-hero-prev]":prev,"[data-hero-next]":next}});
  const section=element({children:{"[data-hero-controls]":controls,"[data-hero-count]":count,"[data-hero-caption]":caption,"[data-hero-status]":status}});
  const images=[], sources=[];
  const slides=["Quarry landscape","Material preparation yard","Bulk-bag packing"].map((name,i)=>{
    const image=element({dataset:i?{src:`image${i}.webp`}:{},naturalWidth:1920,
      decode:async()=>{if(fail===i)throw Error("failed");}});
    const source=element({dataset:i?{srcset:`image${i}-mobile.webp 840w`}:{}});
    const slide=element({dataset:{caption:name},active:i===0,
      querySelectorAll(){return i?[source]:[];},children:{img:image}});
    slide.classList={toggle(_,on){slide.active=on;}};
    images.push(image);sources.push(source);return slide;
  });
  const hero=element({ownerDocument:doc,querySelectorAll(){return slides;},closest(){return section;}});
  const env={matchMedia(){return motion;},setTimeout(fn){tasks.set(++id,fn);return id;},clearTimeout(id_){tasks.delete(id_);},
    IntersectionObserver:class {constructor(fn){intersection=fn;}observe(){}},};
  const api=initHero(hero,env);
  return {api,slides,images,sources,play,prev,next,controls,count,caption,status,section,doc,motion,tasks,
    async tick(){const callbacks=[...tasks.values()];tasks.clear();for(const fn of callbacks)await fn();},
    intersect(value){intersection([{isIntersecting:value}]);}};
}
test("only the selected photograph loads; manual navigation pauses and wraps",async()=>{
  const h=harness();assert.equal(h.controls.hidden,false);assert.equal(h.tasks.size,1);
  assert.equal(h.images[1].src,undefined);assert.equal(h.images[2].src,undefined);
  await h.next.emit("click");assert.equal(h.slides[1].active,true);assert.equal(h.slides[0].attrs['aria-hidden'],'true');
  assert.equal(h.images[1].src,'image1.webp');assert.equal(h.sources[1].attrs.srcset,'image1-mobile.webp 840w');
  assert.equal(h.count.textContent,'02 / 03');assert.equal(h.tasks.size,0);assert.match(h.status.textContent,/Material preparation/);
  await h.prev.emit("click");await h.prev.emit("click");assert.equal(h.slides[2].active,true);
});
test("automatic rotation is quiet and stops while hovered, hidden or offscreen",async()=>{
  const h=harness();await h.tick();assert.equal(h.slides[1].active,true);assert.equal(h.status.textContent,'');
  await h.section.emit('pointerenter');assert.equal(h.tasks.size,0);
  await h.section.emit('pointerleave');assert.equal(h.tasks.size,1);
  h.doc.hidden=true;await h.doc.emit('visibilitychange');assert.equal(h.tasks.size,0);
  h.doc.hidden=false;await h.doc.emit('visibilitychange');h.intersect(false);assert.equal(h.tasks.size,0);
  h.intersect(true);assert.equal(h.tasks.size,1);
});
test("reduced motion starts static and focus stops until explicit Play",async()=>{
  const h=harness({reduced:true});assert.equal(h.tasks.size,0);assert.equal(h.play.attrs['aria-label'],'Play slideshow');
  await h.next.emit('click');assert.equal(h.slides[1].active,true);
  await h.play.emit('click');assert.equal(h.tasks.size,1);
  await h.section.emit('focusin');assert.equal(h.tasks.size,0);
  await h.play.emit('click');h.motion.matches=true;await h.motion.emit('change');assert.equal(h.tasks.size,0);
});
test("clicking visible Pause works even when pointer focus stops rotation first",async()=>{
  const h=harness();await h.play.emit('pointerdown');await h.section.emit('focusin');await h.play.emit('click',{detail:1});
  assert.equal(h.tasks.size,0);assert.equal(h.play.attrs['aria-label'],'Play slideshow');
});
test("failed photo retains the last good frame and stops retries",async()=>{
  const h=harness({fail:1});await h.next.emit('click');assert.equal(h.slides[0].active,true);
  assert.equal(h.tasks.size,0);assert.match(h.status.textContent,/unavailable/);
  await h.next.emit('click');assert.equal(h.slides[2].active,true);
});
test("an older decode completion cannot override the latest navigation",async()=>{
  const h=harness();let finish;
  h.images[1].decode=()=>new Promise(resolve=>{finish=resolve;});
  const old=h.api.advance(1);await h.api.advance(-1);finish();await old;
  assert.equal(h.slides[2].active,true);
});
test("pausing during an automatic image load prevents a late rotation",async()=>{
  const h=harness();let finish;
  h.images[1].decode=()=>new Promise(resolve=>{finish=resolve;});
  const loading=h.tick();await h.section.emit('focusin');finish();await loading;
  assert.equal(h.slides[0].active,true);assert.equal(h.tasks.size,0);
});
