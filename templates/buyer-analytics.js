/* Additional procurement intent events. generate_lead remains the sole
   server-confirmed lead event; GA's file_download/form_start remain separate
   enhanced-measurement diagnostics and must never be added to lead totals. */
(() => {
  "use strict";
  function init(doc, win) {
    const page = win.location.pathname;
    const product = page.startsWith('/products/') ? page.split('/')[2] : '';
    const language = doc.documentElement.lang === 'vi' ? 'vi' : 'en';
    const application = page.includes('power-plants') ? 'boiler_bed' :
      page.includes('ceramics-and-tiles') || page.startsWith('/vi/ung-dung/') ? 'ceramics_tiles' : '';
    const pageType = application ? 'application' : product ? 'product' : page.startsWith('/blog/') ? 'article' : 'supporting';
    const publicProducts = new Set(['silica-sand','silica-flour','quartz-sand-for-ceramics','bentonite','kaolin--china-clay','feldspar','talc','salt','fly-ash','copper-slag','rubber-granules','pebbles','colour-coated-silica-sand','glass-chips','grout-sand','marble-chips','hdpe-pipes-fittings','hdpe-pipes','hdpe-butt-fusion-fittings','hdpe-electrofusion-fittings']);
    const emit = (name, extra={}) => {
      try {
        if(typeof win.gtag !== 'function')return;
        win.gtag('event', name, {product:publicProducts.has(product)?product:'unspecified',
          application:application || 'unspecified', page_type:pageType, content_language:language,
          page_location:win.location.origin+page, page_referrer:'', page_title:'Jade Waves procurement', ...extra});
      } catch (_) { /* Optional measurement never changes buyer actions. */ }
    };
    doc.addEventListener?.('click', event => {
      if(event.defaultPrevented || (event.button != null && event.button!==0))return;
      const link=event.target?.closest?.('a[href]');
      if(!link)return;
      const request=link.getAttribute('data-set-request');
      if(request==='Sample')emit('sample_evaluation_click');
      else if(request==='TDS')emit('specification_request_click');
      try {
        const url=new URL(link.getAttribute('href'),doc.baseURI);
        if(url.origin===win.location.origin && /^\/assets\/(grade-sheets|tds|coas|catalogues)\/[a-z0-9-]+\.pdf$/i.test(url.pathname))
          emit('technical_document_download',{document_id:url.pathname.split('/').pop().replace(/\.pdf$/i,'')});
      } catch (_) { /* Other link protocols keep their existing behavior. */ }
    });
    doc.querySelectorAll('[data-inquiry-form]').forEach(form=>{
      let started=false;
      form.addEventListener('input',event=>{
        if(started || !event.isTrusted)return;
        started=true;emit('inquiry_form_start');
      });
    });
  }
  if(typeof module!=='undefined'&&module.exports)module.exports={init};
  else init(document,window);
})();
