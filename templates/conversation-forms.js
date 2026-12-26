/* Enrich the existing backend payload without altering the visitor's message. */
(() => {
 'use strict';
 function init(document){
  document.querySelectorAll('[data-conversation-context]').forEach(form=>{
   form.addEventListener('formdata',event=>{
    const original=String(event.formData.get('notes')||'');
    const spec=form.querySelector('[data-quotation-specification]')?.value.trim();
    let context={};try{context=JSON.parse(form.dataset.conversationContext||'{}');}catch(_){}
    const lines=Object.entries(context).map(([key,value])=>`${key==='target_market'?'Target market on page (not confirmed destination)':key}: ${value}`);
    event.formData.set('notes',[original,spec?'Quotation specifications: '+spec:'',lines.length?'Page context (buyer message takes precedence):\n'+lines.join('\n'):''].filter(Boolean).join('\n\n').slice(0,4000));
   });
  });
  document.querySelectorAll('form[data-conversation-context] [name="request_type"]').forEach(field=>field.addEventListener('change',()=>{const details=field.closest('form').querySelector('[data-quotation-details]');if(details&&field.value==='Quote')details.open=true;}));
  document.querySelectorAll('[data-quotation-details]').forEach(details=>details.addEventListener('toggle',()=>{
   const field=details.closest('form')?.elements.namedItem('request_type');
   if(field && details.open && field.value==='General Inquiry')field.value='Quote';
  }));
  document.querySelectorAll('[data-set-request="Quote"]').forEach(link=>link.addEventListener('click',()=>{
   document.querySelectorAll('[data-quotation-details]').forEach(details=>{details.open=true;});
  }));
 }
 if(typeof module!=='undefined'&&module.exports)module.exports={init};else init(document);
})();
