'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const {init}=require('../../templates/buyer-analytics.js');
function harness(path='/products/bentonite/',analytics=true){
 const events=[],handlers={},formHandlers={};
 const win={location:{origin:'https://jadewavesenterprise.com',pathname:path}};
 if(analytics)win.gtag=(...args)=>events.push(args);
 const doc={documentElement:{lang:'en'},baseURI:win.location.origin+'/',
  addEventListener:(name,fn)=>handlers[name]=fn,
  querySelectorAll:()=>[{addEventListener:(name,fn)=>formHandlers[name]=fn}]};
 init(doc,win);
 function click(href,request,extra={}){handlers.click({target:{closest:()=>({getAttribute:key=>key==='href'?href:key==='data-set-request'?request:null})},...extra});}
 return {events,click,input:e=>formHandlers.input(e)};
}
test('procurement clicks use fixed public labels without enquiry text, queries or fragments',()=>{
 const h=harness();h.click('/products/bentonite/#contact','Sample');h.click('#contact','TDS');
 assert.deepEqual(h.events.map(e=>e[1]),['sample_evaluation_click','specification_request_click']);
 assert.equal(h.events[0][2].product,'bentonite');
 assert.equal(h.events[0][2].page_location,'https://jadewavesenterprise.com/products/bentonite/');
 assert.equal(h.events.filter(e=>e[1]==='generate_lead').length,0);
});
test('document tracking accepts public technical PDFs only and excludes query strings',()=>{
 const h=harness();h.click('/assets/tds/bentonite-technical-data-sheet.pdf?private=secret#page=2');
 h.click('https://example.test/private.pdf');h.click('/private/client-specification.pdf');
 assert.equal(h.events.length,1);assert.equal(h.events[0][2].document_id,'bentonite-technical-data-sheet');
 assert.ok(!JSON.stringify(h.events).includes('secret'));
});
test('form start emits once for real input; programmatic prefills do not count',()=>{
 const h=harness('/vi/ung-dung/cat-thach-anh-cho-gom-su-va-gach-men/');
 h.input({isTrusted:false});assert.equal(h.events.length,0);
 h.input({isTrusted:true,target:{value:'PRIVATE'}});h.input({isTrusted:true});
 assert.equal(h.events.length,1);assert.equal(h.events[0][2].application,'ceramics_tiles');
 assert.ok(!JSON.stringify(h.events).includes('PRIVATE'));
});
test('unknown route input, cancelled clicks and absent analytics cannot leak or break actions',()=>{
 const h=harness('/products/private@email.test/');h.click('#contact','Sample');
 assert.equal(h.events[0][2].product,'unspecified');
 const n=harness('/products/salt/',false);assert.doesNotThrow(()=>n.click('#contact','TDS'));
 const c=harness();c.click('#contact','Sample',{defaultPrevented:true});assert.equal(c.events.length,0);
});
