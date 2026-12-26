(function(){
 'use strict';
 const normalize=s=>String(s||'').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/aluminum/g,'aluminium').replace(/colour/g,'color').replace(/[^a-z0-9]+/g,' ').trim();
 function matches(p,q,category,industry){const words=normalize(q).split(' ').filter(Boolean),hay=normalize(p.name+' '+p.keywords+' '+p.detail);return (!category||p.categories.includes(category))&&(!industry||p.industries.includes(industry))&&words.every(w=>hay.split(' ').some(token=>token.startsWith(w)));}
 function relevance(p,q){const name=normalize(p.name),value=normalize(q);return name===value?100:name.startsWith(value)?70:normalize(p.keywords).split(' ').includes(value)?60:name.includes(value)?40:10;}
 if(typeof module!=='undefined'&&module.exports){module.exports={normalize,matches,relevance};return;}
 const form=document.querySelector('[data-unified-search]');
 if(form){
  const data=JSON.parse(document.getElementById('product-search-data').textContent),input=form.querySelector('[data-unified-query]'),category=form.querySelector('[data-unified-category]'),industry=form.querySelector('[data-unified-industry]'),panel=document.querySelector('[data-unified-panel]'),list=document.querySelector('[data-unified-results]'),divisions=document.querySelector('[data-unified-divisions]'),status=document.querySelector('[data-unified-status]'),empty=document.querySelector('[data-unified-empty]');let all=false;
  const params=new URLSearchParams(location.search);input.value=(params.get('q')||'').slice(0,120);if([...category.options].some(o=>o.value===params.get('category')))category.value=params.get('category');if([...industry.options].some(o=>o.value===(params.get('application')||params.get('industry'))))industry.value=params.get('application')||params.get('industry');
  function update(){
   const active=!!(input.value.trim()||category.value||industry.value||all);panel.hidden=!active;divisions.hidden=active;list.replaceChildren();if(!active)return;
   const found=data.filter(p=>(!p.component||input.value.trim())&&matches(p,input.value,category.value,industry.value));
   found.sort((a,b)=>relevance(b,input.value)-relevance(a,input.value));
   status.textContent=found.length+' matching '+(found.length===1?'product':'products');empty.hidden=found.length>0;
   found.forEach(p=>{const a=document.createElement('a');a.className='rw-result';a.href=p.href;const img=document.createElement('img');img.src=p.image;img.alt=p.alt;img.width=600;img.height=400;img.loading='lazy';const h=document.createElement('h3');h.textContent=p.name+' ↗';const detail=document.createElement('p');detail.textContent=p.detail;const copy=document.createElement('small');copy.textContent=p.description;a.append(img,h,detail,copy);list.append(a);});
  }
  form.addEventListener('submit',e=>{e.preventDefault();update();});input.addEventListener('input',update);category.addEventListener('change',update);industry.addEventListener('change',update);
  form.querySelector('[data-unified-reset]').addEventListener('click',()=>{input.value='';category.value='';industry.value='';all=false;update();history.replaceState(null,'',location.pathname);input.focus();});document.querySelectorAll('[data-result-view]').forEach(button=>button.addEventListener('click',()=>{list.classList.toggle('rw-results--list',button.dataset.resultView==='list');document.querySelectorAll('[data-result-view]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));}));document.querySelector('[data-unified-all]').addEventListener('click',()=>{all=true;update();});update();
 }
 const menus=[...document.querySelectorAll('.rw-nav-dropdown')];menus.forEach(m=>m.addEventListener('toggle',()=>{if(m.open)menus.forEach(x=>{if(x!==m)x.open=false;});}));document.addEventListener('keydown',e=>{if(e.key==='Escape')menus.forEach(m=>{if(m.open){m.open=false;m.querySelector('summary').focus();}});});document.addEventListener('click',e=>{menus.forEach(m=>{if(!m.contains(e.target))m.open=false;});});
 // The shared form backend remains authoritative; header actions supply page context.
 document.querySelectorAll('.header-actions [data-set-request]').forEach(a=>{const target=document.querySelector('[data-inquiry-form]');if(target&&location.pathname.startsWith('/products/')){const id=target.id||target.closest('[id]')?.id;if(id)a.href=location.pathname+'#'+id;}});
 const floating=document.querySelector('[data-whatsapp-contact]');if(floating&&'IntersectionObserver'in window){const forms=document.querySelectorAll('[data-inquiry-form]');const visible=new Set();const observer=new IntersectionObserver(entries=>{entries.forEach(e=>e.isIntersecting?visible.add(e.target):visible.delete(e.target));floating.style.visibility=visible.size?'hidden':'visible';},{threshold:0});forms.forEach(f=>observer.observe(f));}
})();
(function(){if(typeof window==='undefined')return;function openAnchor(){const id=decodeURIComponent(location.hash.slice(1));if(!id)return;let el=document.getElementById(id);while(el){if(el.tagName==='DETAILS')el.open=true;el=el.parentElement;}}window.addEventListener('hashchange',openAnchor);document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const hash=new URL(a.href,location.href).hash;if(hash){let el=document.getElementById(hash.slice(1));while(el){if(el.tagName==='DETAILS')el.open=true;el=el.parentElement;}}});openAnchor();})();

(function(){if(typeof window==='undefined')return;
 document.querySelectorAll('[data-prefill-product]').forEach(a=>a.addEventListener('click',()=>{document.querySelectorAll('form[data-inquiry-form]').forEach(f=>{const product=f.elements.namedItem('product');if(product)product.value=a.dataset.prefillProduct;const context=JSON.parse(f.dataset.conversationContext||'{}');context.product=a.dataset.prefillProduct;f.dataset.conversationContext=JSON.stringify(context);const text=f.querySelector('[data-conversation-product]');if(text)text.textContent=a.dataset.prefillProduct;});}));
})();

/* Keep in-page anchors stable while details open and webfonts settle. */
(function(){if(typeof window==='undefined')return;
 function targetFor(hash){try{return document.getElementById(decodeURIComponent(hash.slice(1)));}catch(_){return null;}}
 function reveal(target){let e=target;while(e){if(e.tagName==='DETAILS')e.open=true;e=e.parentElement;}if(target.id==='grade-selection'){const detail=target.querySelector('details');if(detail)detail.open=true;}}
 function settle(hash,smooth){const target=targetFor(hash);if(!target)return;reveal(target);const ready=document.fonts?.ready||Promise.resolve();ready.then(()=>requestAnimationFrame(()=>{const header=document.querySelector('[data-header]')?.getBoundingClientRect().height||0;const sectionNav=document.querySelector('.pb-section-nav')?.getBoundingClientRect().height||0;window.scrollTo({top:Math.max(0,target.getBoundingClientRect().top+scrollY-header-sectionNav-16),behavior:smooth&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&!new URLSearchParams(location.search).has('visual-audit')?'smooth':'instant'});}));}
 document.addEventListener('click',event=>{const a=event.target.closest('a[href]');if(!a||event.defaultPrevented||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey||a.target==='_blank')return;const url=new URL(a.href,location.href);if(url.origin!==location.origin||url.pathname!==location.pathname||!url.hash||!targetFor(url.hash))return;event.preventDefault();history.pushState(null,'',location.pathname+location.search+url.hash);settle(url.hash,true);});
 if(location.hash)window.addEventListener('load',()=>settle(location.hash,false),{once:true});
})();
