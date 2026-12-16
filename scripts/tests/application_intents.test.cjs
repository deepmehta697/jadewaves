const {test}=require('node:test');
const assert=require('node:assert/strict');
const {init}=require('../../assets/applications/applications.js');
test('sample and technical CTA intentions are distinct from confirmed leads and contain no form data',()=>{
 const events=[],callbacks=[];
 const form={dataset:{applicationInquiry:'quartz',inquiryLanguage:'vi'}};
 const links=['Sample','TDS'].map(value=>({dataset:{applicationCta:value},addEventListener(_,fn){callbacks.push(fn);}}));
 const doc={querySelector(){return form;},querySelectorAll(){return links;}};
 const win={gtag(...args){events.push(args);},location:{origin:'https://jadewavesenterprise.com',pathname:'/vi/example/',search:'?private=buyer@example.test',hash:'#private'}};
 init(doc,win);assert.equal(events.length,0);callbacks.forEach(fn=>fn());
 assert.deepEqual(events.map(e=>e[2].inquiry_intent),['sample_evaluation','technical_requirements']);
 for(const event of events){assert.equal(event[1],'application_cta_click');assert.equal(event[2].application,'ceramics_tiles');assert.equal(event[2].content_language,'vi');assert.equal(JSON.stringify(event).includes('private'),false);}
});
test('unknown application and missing analytics cannot block contact actions',()=>{
 let wired=false;
 init({querySelector(){return {dataset:{applicationInquiry:'private'}};},querySelectorAll(){wired=true;return [];}},{});
 assert.equal(wired,false);
 assert.doesNotThrow(()=>init({querySelector(){return null;}},{}));
});
