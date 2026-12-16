/* Only fixed, public application labels reach analytics; never form text. */
(() => {
 "use strict";
 function init(document,win) {
  const form=document.querySelector('[data-application-inquiry]');
  if(!form)return;
  const application=form.dataset.applicationInquiry;
  if(!['power','quartz'].includes(application))return;
  document.querySelectorAll('[data-application-cta]').forEach(link=>{
   link.addEventListener('click',()=>{
    const intent=link.dataset.applicationCta==='Sample'?'sample_evaluation':'technical_requirements';
    try {
     if(typeof win.gtag==='function')win.gtag('event','application_cta_click',{
      application:application==='power'?'boiler_bed':'ceramics_tiles',inquiry_intent:intent,
      content_language:form.dataset.inquiryLanguage==='vi'?'vi':'en',
      page_location:win.location.origin+win.location.pathname,page_referrer:'',page_title:'Jade Waves application',
     });
    }catch(_){/* Optional analytics never interrupts the enquiry. */}
   });
  });
 }
 if(typeof module!=='undefined'&&module.exports)module.exports={init};
 else init(document,window);
})();
