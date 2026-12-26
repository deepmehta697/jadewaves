(() => {
  "use strict";

  const header = document.querySelector("[data-header]");
  const menuToggle = document.querySelector("[data-menu-toggle]");
  const mobileMenu = document.querySelector("[data-mobile-menu]");
  const formTargets = [...document.querySelectorAll("[data-inquiry-form]")];
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const requestTypes = new Set(["Quote", "Sample", "TDS", "General Inquiry"]);
  // Only catalogue labels can reach analytics; never send arbitrary form text.
  const analyticsProducts = new Set([
    "Silica Sand", "Silica Flour", "Quartz Sand", "Bentonite", "Kaolin (China Clay)",
    "Talc", "Feldspar", "Salt", "Fly Ash", "Copper Slag", "Rubber Granules",
    "Pebbles", "Colour-Coated Silica Sand", "Glass Chips", "Grout Sand",
    "Marble Chips",
    "HDPE Pipes & Fittings", "HDPE Pipes", "HDPE Butt-Fusion Fittings",
    "HDPE Electrofusion Fittings", "Steel products",
  ]);
  const pendingRequestKey = "jade-waves-inquiry-request";
  let backgroundState = [];

  // Contact intent is separate from the server-confirmed generate_lead event.
  // Delegate so catalogue/carousel email links use their current destination.
  document.addEventListener?.("click", (event) => {
    try {
      if (event.defaultPrevented || (event.button != null && event.button !== 0)) return;
      const link = event.target?.closest?.("a[href]");
      if (!link || typeof window.gtag !== "function") return;
      const target = new URL(link.getAttribute("href"), document.baseURI);
      const phone = "919998835503";
      let method;
      if (target.protocol === "mailto:" && target.pathname.toLowerCase() === "deep@jadewavesenterprise.com") method = "email";
      else if (target.protocol === "tel:" && target.pathname.replace(/\D/g, "") === phone) method = "phone";
      else if (target.protocol === "https:" && target.hostname === "wa.me" && target.pathname.replace(/^\/|\/$/g, "") === phone) method = "whatsapp";
      if (!method) return;
      const canonical = new URL(document.querySelector('link[rel="canonical"]')?.getAttribute("href") || window.location.pathname, window.location.origin);
      if (canonical.origin !== window.location.origin) return;
      window.gtag("event", `contact_${method}_click`, {
        contact_method: method,
        // No destination, draft message, link text, query or fragment is sent.
        page_location: `${canonical.origin}${canonical.pathname}`,
        page_referrer: "", page_title: "Jade Waves contact", transport_type: "beacon",
      });
    } catch (_) { /* Contact links must work when analytics is unavailable. */ }
  });

  // Keep the page accessible when scripting or IntersectionObserver is unavailable.
  const reveals = [...document.querySelectorAll("[data-reveal]")];
  let revealObserver;
  const showAll = () => {
    reveals.forEach((node) => node.classList.add("is-visible"));
    revealObserver?.disconnect();
    document.documentElement.classList.remove("js-reveal-ready");
  };
  if (!reducedMotion.matches && "IntersectionObserver" in window) {
    try {
      revealObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        });
      }, { threshold: 0.08 });
      reveals.forEach((node) => {
        if (node.getBoundingClientRect().top < window.innerHeight) node.classList.add("is-visible");
        else revealObserver.observe(node);
      });
      document.documentElement.classList.add("js-reveal-ready");
    } catch (_) { showAll(); }
  } else { showAll(); }
  reducedMotion.addEventListener?.("change", (event) => { if (event.matches) showAll(); });

  // Give the shared skip link a target on both new and retained page shells.
  const main = document.querySelector("main");
  if (main && !document.getElementById("main-content")) main.id = "main-content";
  if (main && !main.hasAttribute("tabindex")) main.setAttribute("tabindex", "-1");
  document.querySelector(".skip-link")?.addEventListener("click", (event) => {
    if (!main) return;
    event.preventDefault();
    main.focus({ preventScroll: true });
    main.scrollIntoView({ behavior: reducedMotion.matches ? "instant" : "smooth" });
  });

  const menuFocusables = () => [...mobileMenu.querySelectorAll('a[href], button:not([disabled]), summary, [tabindex="0"]')]
    .filter((node) => !node.hidden && node.getClientRects().length);
  const setBackgroundInert = () => {
    let branch = mobileMenu;
    while (branch && branch !== document.body) {
      [...branch.parentElement.children].forEach((node) => {
        if (node === branch || ["SCRIPT", "STYLE", "LINK"].includes(node.tagName)) return;
        backgroundState.push([node, node.inert]);
        node.inert = true;
      });
      branch = branch.parentElement;
    }
  };
  const closeMenu = (restoreFocus = true) => {
    if (!mobileMenu || mobileMenu.hidden) return;
    mobileMenu.hidden = true;
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.setAttribute("aria-label", menuToggle.getAttribute("data-menu-open-label") || "Open navigation");
    document.body.classList.remove("menu-open");
    header?.classList.remove("is-menu-open");
    backgroundState.forEach(([node, wasInert]) => { node.inert = wasInert; });
    backgroundState = [];
    if (restoreFocus) {
      const focusTarget = menuToggle.getClientRects().length ? menuToggle : header?.querySelector(".brand-mark");
      focusTarget?.focus();
    }
  };
  const openMenu = () => {
    mobileMenu.hidden = false;
    menuToggle.setAttribute("aria-expanded", "true");
    menuToggle.setAttribute("aria-label", menuToggle.getAttribute("data-menu-close-label") || "Close navigation");
    document.body.classList.add("menu-open");
    header?.classList.add("is-menu-open");
    setBackgroundInert();
    (menuFocusables()[0] || mobileMenu).focus();
  };
  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener("click", () => { mobileMenu.hidden ? openMenu() : closeMenu(); });
    mobileMenu.querySelector("[data-menu-close]")?.addEventListener("click", () => closeMenu());
    document.addEventListener("keydown", (event) => {
      if (mobileMenu.hidden) return;
      if (event.key === "Escape") { event.preventDefault(); closeMenu(); return; }
      if (event.key !== "Tab") return;
      const targets = menuFocusables();
      const first = targets[0];
      const last = targets.at(-1);
      if (!first) { event.preventDefault(); mobileMenu.focus(); return; }
      if (event.shiftKey && (document.activeElement === first || document.activeElement === mobileMenu)) {
        event.preventDefault(); last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault(); first.focus();
      }
    });
    document.addEventListener("focusin", (event) => {
      if (!mobileMenu.hidden && !mobileMenu.contains(event.target)) (menuFocusables()[0] || mobileMenu).focus();
    });
    document.addEventListener("click", (event) => {
      if (!mobileMenu.hidden && !mobileMenu.contains(event.target) && !menuToggle.contains(event.target)) closeMenu();
    });
    mobileMenu.querySelectorAll("a[href]").forEach((link) => link.addEventListener("click", () => closeMenu()));
    window.matchMedia("(min-width: 961px)").addEventListener?.("change", (event) => { if (event.matches) closeMenu(); });
    menuToggle.hidden = false;
  }

  const setRequestType = (value) => {
    if (!requestTypes.has(value)) return;
    formTargets.forEach((form) => {
      const field = form.elements.namedItem("request_type");
      if (field && (field.tagName !== "SELECT" || [...field.options].some((option) => option.value === value))) field.value = value;
    });
  };
  const setProduct = (value) => {
    formTargets.forEach((form) => {
      const field = form.elements.namedItem("product");
      if (!field || field.readOnly) return;
      if (field.tagName !== "SELECT" || [...field.options].some((option) => option.value === value)) field.value = value;
    });
  };
  try {
    const pending = sessionStorage.getItem(pendingRequestKey);
    if (pending) { setRequestType(pending); sessionStorage.removeItem(pendingRequestKey); }
  } catch (_) { /* Forms work without storage. */ }
  document.querySelectorAll("[data-set-request], [data-set-product], [data-prefill-product]").forEach((link) => {
    link.addEventListener("click", () => {
      const request = link.dataset.setRequest;
      if (request) setRequestType(request);
      const product = link.dataset.setProduct || link.dataset.prefillProduct;
      if (product) setProduct(product);
      if (requestTypes.has(request) && link.href) {
        const target = new URL(link.href, document.baseURI);
        if (target.origin === location.origin && target.pathname !== location.pathname) {
          try { sessionStorage.setItem(pendingRequestKey, request); } catch (_) { /* Optional cross-page prefill. */ }
        }
      }
    });
  });

  const stripHtml = (value) => {
    const template = document.createElement("template");
    template.innerHTML = String(value ?? "");
    return (template.content.textContent || "").replace(/[\u0000-\u001F\u007F]+/g, " ").replace(/\s+/g, " ").trim();
  };
  const sanitizePayload = (data) => {
    const payload = {};
    data.forEach((value, key) => { payload[key] = key === "g-recaptcha-response" ? String(value || "").trim() : stripHtml(value); });
    payload.source_page = window.location.href;
    payload.page_title = document.title;
    return payload;
  };
  const trackSuccessfulInquiry = (data, form) => {
    try {
      // The endpoint also acknowledges honeypot spam with success:true.
      if (String(data.get("company_website") || "").trim() || typeof window.gtag !== "function") return;
      const request = String(data.get("request_type") || "");
      const product = String(data.get("product") || "");
      const applicationKey = form?.dataset?.applicationInquiry;
      const application = applicationKey === "power" ? "boiler_bed" : applicationKey === "quartz" ? "ceramics_tiles" : "";
      window.gtag("event", "generate_lead", {
        request_type: requestTypes.has(request) ? request : "General Inquiry",
        product: analyticsProducts.has(product) ? product : "Unspecified",
        ...(application ? {application, inquiry_intent: request === "Sample" ? "sample_evaluation" : request === "TDS" ? "technical_requirements" : request === "Quote" ? "quote" : "general_inquiry",
          content_language: form?.dataset?.inquiryLanguage === "vi" ? "vi" : "en"} : {}),
        // Override GA's URL defaults so query strings and fragments cannot leak.
        page_location: `${window.location.origin}${window.location.pathname}`,
        page_referrer: "",
        page_title: "Jade Waves inquiry",
      });
    } catch (_) { /* Optional analytics must never change submission behavior. */ }
  };
  formTargets.forEach((form) => {
    const vi = form.dataset?.inquiryLanguage === "vi";
    const translated = (en, local) => vi ? local : en;
    const note = form.querySelector("[data-form-note]");
    const submitButton = form.querySelector('button[type="submit"]');
    const defaultLabel = submitButton?.textContent.trim() || "Send requirement ↗";
    const email = document.querySelector('.contact-details a[href^="mailto:"]')?.getAttribute("href").slice(7).split("?")[0];
    const phone = document.querySelector('.contact-details a[href^="tel:"]')?.textContent.trim();
    const fallback = email ? translated(`Please email ${email}${phone ? ` or call ${phone}` : ""}.`, `Vui lòng gửi email đến ${email}${phone ? ` hoặc gọi ${phone}` : ""}.`) : translated("Please contact the export desk directly.", "Vui lòng liên hệ trực tiếp với Jade Waves.");
    const setNote = (message, state) => {
      if (!note) return;
      note.textContent = message;
      note.dataset.state = state;
    };
    note?.setAttribute("aria-live", "polite");
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (!submitButton || submitButton.disabled || !form.reportValidity()) return;
      const data = new FormData(form);
      if (form.dataset.recaptchaConfigured !== "true") {
        setNote(`${translated("Online inquiry is currently unavailable.", "Biểu mẫu hiện chưa khả dụng.")} ${fallback}`, "error"); return;
      }
      if (!String(data.get("g-recaptcha-response") || "").trim()) {
        setNote(translated("Please complete the Google reCAPTCHA check before submitting.", "Vui lòng hoàn thành xác minh Google reCAPTCHA trước khi gửi."), "error"); return;
      }
      submitButton.disabled = true;
      submitButton.textContent = translated("Sending…", "Đang gửi…");
      form.setAttribute("aria-busy", "true");
      setNote(translated("Sending your requirement. Please wait a moment.", "Đang gửi yêu cầu. Vui lòng chờ trong giây lát."), "sending");
      try {
        const response = await fetch(form.dataset.inquiryEndpoint || "/api/inquiry", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(sanitizePayload(data)),
        });
        const result = await response.json().catch(() => null);
        if (!response.ok || result?.success !== true) throw new Error(result?.message || "Submission could not be confirmed. Please try again.");
        trackSuccessfulInquiry(data, form);
        form.reset();
        if (window.grecaptcha) window.grecaptcha.reset();
        setNote(vi ? "Đã gửi yêu cầu. Chúng tôi sẽ xem xét và phản hồi qua email." : result?.message || "Inquiry sent. We will review your requirement and respond by email.", "success");
      } catch (error) {
        setNote(`${vi ? "Chưa gửi được yêu cầu. Vui lòng thử lại." : error?.message || "Submission did not go through."} ${fallback}`, "error");
      } finally {
        submitButton.disabled = false;
        submitButton.textContent = defaultLabel;
        form.removeAttribute("aria-busy");
      }
    });
    // Enable native controls only after the JSON submission handler is attached.
    if (submitButton) submitButton.disabled = false;
  });
  document.querySelectorAll("[data-current-year]").forEach((node) => { node.textContent = String(new Date().getFullYear()); });
  document.body.classList.add("is-ready");
})();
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

document.querySelectorAll('[data-division-filter]').forEach(category=>{const industry=document.querySelector('[data-division-industry]'),items=[...document.querySelectorAll('[data-division-product]')],status=document.querySelector('[data-division-status]'),empty=document.querySelector('[data-division-empty]');function apply(){let n=0;items.forEach(x=>{x.hidden=!!((category.value&&!x.dataset.categories.split('|').includes(category.value))||(industry.value&&!x.dataset.industries.split('|').includes(industry.value)));if(!x.hidden)n++});status.textContent=n+' products';empty.hidden=n>0}category.addEventListener('change',apply);industry.addEventListener('change',apply);const q=new URLSearchParams(location.search);if([...category.options].some(o=>o.value===q.get('category')))category.value=q.get('category');if([...industry.options].some(o=>o.value===q.get('application')))industry.value=q.get('application');apply()});
function revealCatalogueContact(){const target=document.getElementById('contact');if(target){let ancestor=target.parentElement;while(ancestor){if(ancestor.tagName==='DETAILS')ancestor.open=true;ancestor=ancestor.parentElement;}}}
document.addEventListener('click',event=>{if(event.target.closest('a[href="#contact"]'))revealCatalogueContact()});
window.addEventListener('hashchange',()=>{if(location.hash==='#contact')revealCatalogueContact()});if(location.hash==='#contact')revealCatalogueContact();

/* Product brochure interactions share the established enquiry backend. */
(() => {
 if(!document.body.classList.contains('product-brochure'))return;
 document.querySelectorAll('form[data-conversation-context]').forEach(form=>{try{const c=JSON.parse(form.dataset.conversationContext||'{}');c.category=document.querySelector('[data-pb-category]')?.dataset.pbCategory||'';form.dataset.conversationContext=JSON.stringify(c)}catch(_){}});
 const gallery=document.querySelector('.pb-gallery'),main=gallery?.querySelector('[data-pb-main]');
 gallery?.querySelectorAll('[data-pb-photo]').forEach(button=>button.addEventListener('click',()=>{main.removeAttribute('srcset');main.removeAttribute('sizes');main.removeAttribute('data-pb-full');main.src=new URL(button.dataset.pbPhoto.replace(/^\//,''),document.baseURI).href;main.alt=button.dataset.pbAlt;gallery.querySelectorAll('[data-pb-photo]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));}));
 gallery?.querySelector('[data-pb-enlarge]')?.addEventListener('click',()=>{const dialog=document.createElement('dialog');dialog.className='pb-image-dialog';dialog.setAttribute('aria-label','Enlarged product photograph');const close=document.createElement('button');close.type='button';close.textContent='Close ×';const photo=main.cloneNode();if(main.dataset.pbFull){photo.src=new URL(main.dataset.pbFull.replace(/^\//,''),document.baseURI).href;photo.removeAttribute('srcset');photo.removeAttribute('sizes');}photo.removeAttribute('data-pb-main');dialog.append(close,photo);document.body.append(dialog);close.addEventListener('click',()=>dialog.close());dialog.addEventListener('close',()=>dialog.remove());dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});dialog.showModal();close.focus();});
 const header=document.querySelector('[data-header]');function offset(){document.body.style.setProperty('--pb-header',(header?.getBoundingClientRect().height||88)+'px')}offset();window.addEventListener('resize',offset);
 const links=[...document.querySelectorAll('.pb-section-nav a')];let scheduled=false;
 function active(){scheduled=false;const top=(header?.getBoundingClientRect().height||88)+(document.querySelector('.pb-section-nav')?.getBoundingClientRect().height||50)+32;const positions=links.map(a=>({a,target:document.getElementById(a.hash.slice(1))})).filter(x=>x.target).map(x=>({...x,top:x.target.getBoundingClientRect().top}));const preceding=positions.filter(x=>x.top<=top).sort((a,b)=>b.top-a.top);const current=preceding[0]?.a||links[0];links.forEach(a=>{if(a===current)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});}
 window.addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(active);}},{passive:true});active();
 document.querySelectorAll('[data-product-request]').forEach(link=>link.addEventListener('click',()=>{const type=link.dataset.productRequest;document.querySelectorAll('form[data-inquiry-form]').forEach(form=>{const field=form.elements.namedItem('request_type');if(field){field.value=type;field.dispatchEvent(new Event('change',{bubbles:true}))}try{const c=JSON.parse(form.dataset.conversationContext||'{}');c.enquiry_type=type;form.dataset.conversationContext=JSON.stringify(c)}catch(_){}const detail=form.querySelector('[data-quotation-details]');if(detail&&type==='Quote')detail.open=true;let ancestor=form.parentElement;while(ancestor){if(ancestor.tagName==='DETAILS')ancestor.open=true;ancestor=ancestor.parentElement}})}));
})();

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
