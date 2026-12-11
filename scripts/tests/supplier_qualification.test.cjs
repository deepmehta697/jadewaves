"use strict";
// Offline form -> real endpoint implementation -> mocked existing mail relay.
// No live inquiry, CAPTCHA service request, email or analytics event is sent.
const {test} = require("node:test");
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {resolve} = require("node:path");
const vm = require("node:vm");
const qualification = require("../../assets/homepage-qualification.js");
const shared = readFileSync(resolve(__dirname,"../../templates/material-ledger.js"),"utf8");
const root = resolve(__dirname,"../..");

function harness(options = {}) {
  const events = [], calls = [], capture = [], bubble = [];
  const values = new Map(Object.entries({request_type:"General Inquiry",product:"HDPE Pipes",
    name:"Private Test Buyer",email:"buyer@example.test",company:"Private Company",destination:"Kenya",
    application:"Private application",company_website:"",notes:"","g-recaptcha-response":"test-token",...options.values}));
  const technical={value:options.technical ?? "Private technical specification"};
  const timing={value:options.timing ?? "No immediate requirement"};
  const note={textContent:"",dataset:{},setAttribute(){}};
  const button={disabled:true,textContent:"Start the Conversation ↗"};
  let resets=0;
  const form={dataset:{recaptchaConfigured:"true",inquiryEndpoint:"https://jadewaves-crm.pages.dev/api/inquiry"},
    elements:{namedItem(name){return {tagName:"INPUT",get value(){return values.get(name);},set value(value){values.set(name,value);}};}},
    querySelector(selector){
      return {"[data-qualification-technical]":technical,"[data-qualification-timing]":timing,
        "[data-form-note]":note,'button[type="submit"]':button}[selector] || null;
    },
    addEventListener(type,callback,isCapture){if(type==="submit")(isCapture===true?capture:bubble).push(callback);},
    reportValidity(){return options.valid!==false;},setAttribute(){},removeAttribute(){},
    reset(){resets++;values.clear();values.set("request_type","General Inquiry");technical.value="";timing.value="";},
  };
  const document={
    title:"Private title",baseURI:"http://127.0.0.1:4173/",
    querySelector(selector){
      if(selector==='.contact-details a[href^="mailto:"]')return {getAttribute(){return "mailto:deep@jadewavesenterprise.com";}};
      if(selector==='.contact-details a[href^="tel:"]')return {textContent:"+91-999-883-5503"};
      return null;
    },
    querySelectorAll(selector){return ["[data-inquiry-form]","[data-supplier-qualification]"].includes(selector)?[form]:[];},
    addEventListener(){},getElementById(){return null;},documentElement:{classList:{remove(){}}},body:{classList:{add(){}}},
    createElement(){return {content:{textContent:""},set innerHTML(value){this.content.textContent=value.replace(/<[^>]*>/g,"");}};},
  };
  const location={origin:"http://127.0.0.1:4173",pathname:"/",
    href:"http://127.0.0.1:4173/?private=email@example.test#supplier-qualification"};
  const window={location,matchMedia(){return {matches:true,addEventListener(){}};},grecaptcha:{reset(){}},
    gtag(...args){events.push(args);}};
  class FormData {
    constructor(){this.values=new Map(values);}
    get(key){return this.values.get(key) || "";}
    forEach(callback){this.values.forEach(callback);}
  }
  const fetch=async(url,options_)=>{
    calls.push({url,payload:JSON.parse(options_.body)});
    if(options.fetch)return options.fetch(url,options_);
    return {ok:options.success!==false,json:async()=>({success:options.success!==false,message:options.success===false?"Delivery failed":"Inquiry received"})};
  };
  vm.runInNewContext(shared,{document,window,location,URL,FormData,fetch,sessionStorage:{getItem(){return null;}}});
  qualification.init(document);
  return {events,calls,button,note,values,technical,timing,get resets(){return resets;},async submit(){
    const event={preventDefault(){}};capture.forEach(fn=>fn(event));for(const fn of bubble)await fn(event);
  }};
}

for(const timing of ["Immediate requirement","Within the next 3 months","Within the next 6 months","Exploring new suppliers","No immediate requirement"]){
  test(`qualification retains sourcing timeframe: ${timing}`,()=>{
    const value=qualification.composeNotes("Required grade",timing);
    assert.match(value,/Inquiry purpose: Evaluate Jade Waves as your supplier/);assert.ok(value.includes(timing));assert.ok(value.includes("Required grade"));
  });
}
test("optional details can be empty; arbitrary timing is excluded and payload remains bounded",()=>{
  assert.match(qualification.composeNotes("","untrusted value"),/Purchasing timeline: Not specified/);
  assert.match(qualification.composeNotes("",""),/Technical requirements: Not provided/);
  assert.ok(qualification.composeNotes("x".repeat(10000),"No immediate requirement").length<4000);
});
test("capture-phase mapping reaches the existing handler with country, purpose and timing",async()=>{
  const h=harness();await h.submit();assert.equal(h.calls.length,1);
  const p=h.calls[0].payload;
  assert.equal(p.destination,"Kenya");assert.equal(p.company,"Private Company");
  assert.equal(p.request_type,"General Inquiry");assert.match(p.notes,/Evaluate Jade Waves as your supplier/);
  assert.match(p.notes,/No immediate requirement/);assert.match(p.notes,/Private technical specification/);
  assert.equal(h.resets,1);assert.equal(h.note.dataset.state,"success");
  assert.equal(h.events[0][1],"generate_lead");assert.equal(h.events[0][2].product,"HDPE Pipes");
  assert.doesNotMatch(JSON.stringify(h.events),/Private|buyer@example|Kenya|No immediate|\?private/);
});
test("no immediate requirement is valid with only name and email",async()=>{
  const h=harness({values:{company:"",destination:"",product:"",application:""},technical:"",timing:"No immediate requirement"});
  await h.submit();assert.equal(h.note.dataset.state,"success");assert.equal(h.calls.length,1);
});
test("failed delivery preserves inputs and records no lead",async()=>{
  const h=harness({success:false});await h.submit();assert.equal(h.resets,0);
  assert.equal(h.note.dataset.state,"error");assert.equal(h.events.length,0);assert.equal(h.button.disabled,false);
  assert.equal(h.technical.value,"Private technical specification");
});
test("missing CAPTCHA and invalid fields do not submit",async()=>{
  for(const options of [{values:{"g-recaptcha-response":""}},{valid:false}]){
    const h=harness(options);await h.submit();assert.equal(h.calls.length,0);assert.equal(h.events.length,0);
  }
});
test("retry replaces qualification context without duplication",async()=>{
  let attempt=0;const h=harness({fetch:async()=>({ok:++attempt>1,json:async()=>({success:attempt>1})})});
  await h.submit();h.timing.value="Within the next 3 months";await h.submit();
  assert.equal((h.calls[1].payload.notes.match(/Inquiry purpose:/g)||[]).length,1);
  assert.match(h.calls[1].payload.notes,/Within the next 3 months/);assert.equal(h.events.length,1);
});

async function endpointModule(){
  const lib=readFileSync(resolve(root,"crm-cloudflare/functions/_lib/inquiry.js"),"utf8");
  const libURL="data:text/javascript;base64,"+Buffer.from(lib).toString("base64");
  const route=readFileSync(resolve(root,"crm-cloudflare/functions/api/inquiry.js"),"utf8").replace('"../_lib/inquiry.js"',JSON.stringify(libURL));
  return import("data:text/javascript;base64,"+Buffer.from(route).toString("base64"));
}
test("actual endpoint forwards qualification details to the configured business inbox, using mocked transports",async()=>{
  const endpoint=await endpointModule(), originalFetch=global.fetch, forwarded=[];
  global.fetch=async(url,options)=>{
    if(url==="https://www.google.com/recaptcha/api/siteverify")return Response.json({success:true});
    if(url==="https://mailer.example.test"){
      forwarded.push(JSON.parse(options.body));return Response.json({success:true});
    }
    throw Error("Unexpected external request in offline test: "+url);
  };
  try{
    const h=harness({fetch:async(url,options)=>{
      const response=await endpoint.onRequestPost({request:new Request(url,{method:"POST",headers:{Origin:"http://127.0.0.1:4173","Content-Type":"application/json"},body:options.body}),
        env:{RECAPTCHA_SECRET_KEY:"offline-test-secret",GOOGLE_APPS_SCRIPT_WEBHOOK_URL:"https://mailer.example.test",INQUIRY_FORWARD_EMAIL:"deep@jadewavesenterprise.com"}});
      return response;
    }});
    await h.submit();assert.equal(h.note.dataset.state,"success");assert.equal(forwarded.length,1);
    const email=forwarded[0];assert.equal(email.destinationEmail,"deep@jadewavesenterprise.com");
    assert.equal(email.destination,"Kenya");assert.match(email.requirement,/Evaluate Jade Waves as your supplier/);
    assert.match(email.requirement,/No immediate requirement/);assert.equal(email.product,"HDPE Pipes");
  }finally{global.fetch=originalFetch;}
});
