const {test}=require('node:test');const assert=require('node:assert/strict');const {init}=require('../../templates/conversation-forms.js');
test('page context and optional quotation specifications accompany the message without changing fields',()=>{
 let handler;const message='Please discuss a different destination';const form={dataset:{conversationContext:JSON.stringify({product:'Quartz Sand',target_market:'Vietnam'})},querySelector:()=>({value:'Grade limits supplied separately'}),addEventListener:(n,fn)=>{assert.equal(n,'formdata');handler=fn;}};
 init({querySelectorAll:s=>s==='[data-conversation-context]'?[form]:[]});
 const values=new Map([['notes',message]]);handler({formData:values});assert.ok(values.get('notes').startsWith(message));assert.match(values.get('notes'),/not confirmed destination/);assert.match(values.get('notes'),/Grade limits supplied separately/);assert.equal(values.get('destination'),undefined);
});
test('an empty optional message remains valid and produces no invented purchasing requirement',()=>{
 let handler;const form={dataset:{conversationContext:'{}'},querySelector:()=>({value:''}),addEventListener:(n,fn)=>handler=fn};init({querySelectorAll:s=>s==='[data-conversation-context]'?[form]:[]});const data=new Map([['notes','']]);handler({formData:data});assert.equal(data.get('notes'),'');
});
