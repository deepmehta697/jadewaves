(function () {
  'use strict';
  function selection(entries, group, material) {
    return entries.filter(item => item.group === group && (material === 'All materials' || item.material === material));
  }
  function move(index, delta, length) { return length ? (index + delta + length) % length : 0; }
  function industryMatches(tags, industry) { return industry === 'all' || tags.includes(industry); }
  function normalized(text) { return text.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/colour/g,'color').replace(/[^a-z0-9]+/g,' ').trim(); }
  function searchProducts(products, query) {
    const value = normalized(query.slice(0,120));
    if (!value) return [];
    const words = value.split(' ');
    return products.map((product,position) => {
      const name = normalized(product.name), haystack = normalized(product.name+' '+product.detail+' '+product.keywords);
      const score = name === value ? 3 : name.startsWith(value) ? 2 : 1;
      return {product,position,score,matches:words.every(word=>haystack.split(' ').some(token=>token.startsWith(word)))};
    }).filter(result=>result.matches).sort((a,b)=>b.score-a.score || a.position-b.position).map(result=>result.product);
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { selection, move, industryMatches, searchProducts }; return;
  }
  const searchRoot = document.querySelector('[data-search-browser]');
  if (searchRoot) {
    const products = JSON.parse(document.getElementById('product-search-data').textContent);
    const form = searchRoot.querySelector('[data-product-search]');
    const input = searchRoot.querySelector('[data-search-query]');
    const panel = searchRoot.querySelector('[data-search-panel]');
    const list = searchRoot.querySelector('[data-search-results]');
    const status = searchRoot.querySelector('[data-search-status]');
    const more = searchRoot.querySelector('[data-search-more]');
    let matches = [], limit = 12;
    function render() {
      panel.hidden = !input.value.trim();
      list.replaceChildren();
      const shown = matches.slice(0,limit);
      for (const product of shown) {
        const row = document.createElement('li'), link = document.createElement('a');
        link.className = 'product-search-result'; link.href = product.href;
        const name = document.createElement('strong'), detail = document.createElement('small'), arrow = document.createElement('span');
        name.textContent = product.name; detail.textContent = product.detail; arrow.textContent = '↗'; arrow.setAttribute('aria-hidden','true');
        link.appendChild(name); link.appendChild(detail); link.appendChild(arrow); row.appendChild(link); list.appendChild(row);
      }
      status.textContent = matches.length ? 'Showing '+shown.length+' of '+matches.length+' matching products' : 'No products found. Try a product name, material or size.';
      more.hidden = matches.length <= limit;
    }
    function update() { matches = searchProducts(products,input.value); limit = 12; render(); }
    input.addEventListener('input',update);
    form.addEventListener('submit',event=>{ event.preventDefault(); update(); });
    more.addEventListener('click',()=>{ limit += 12; render(); });
    searchRoot.querySelector('[data-search-clear]').addEventListener('click',()=>{ input.value = ''; update(); input.focus(); });
    input.value = (new URLSearchParams(window.location.search).get('q') || '').slice(0,120);
    update();
  }
  const industry = document.querySelector('[data-industry]');
  if (industry) {
    const rows = Array.from(document.querySelectorAll('[data-product-industries]'));
    industry.disabled = false;
    function applyIndustry() {
      let count = 0;
      rows.forEach(row => {
        row.hidden = !industryMatches(row.dataset.productIndustries.split('|'), industry.value);
        if (!row.hidden) count++;
      });
      document.querySelectorAll('[data-directory-group]').forEach(section => {
        section.hidden = !Array.from(section.querySelectorAll('[data-product-industries]')).some(row => !row.hidden);
      });
      document.querySelector('[data-industry-count]').textContent = count + ' matching products';
    }
    industry.addEventListener('change', applyIndustry);
    const requestedIndustry = new URLSearchParams(window.location.search).get('industry');
    if (requestedIndustry && Array.from(industry.options).some(option => option.value === requestedIndustry)) {
      industry.value = requestedIndustry;
      applyIndustry();
    }
  }
  const root = document.querySelector('[data-piping-browser]');
  if (!root) return;
  const entries = JSON.parse(document.getElementById('piping-data').textContent);
  const requestedItem = typeof window !== 'undefined' ? new URLSearchParams(window.location.search).get('item') : null;
  const scope = root.querySelector('[data-pipe-scope]');
  const group = root.querySelector('[data-pipe-group]');
  const material = root.querySelector('[data-pipe-material]');
  const item = root.querySelector('[data-pipe-item]');
  const photo = root.querySelector('[data-pipe-photo]');
  const stage = root.querySelector('[data-pipe-stage]');
  const status = root.querySelector('[data-pipe-status]');
  let scopeValue = 'hdpe', groupValue = entries[0].group, materialValue = 'HDPE', index = 0, filtered = [];
  function scopedEntries() { return entries.filter(entry=>scopeValue === 'hdpe' ? entry.material === 'HDPE' : entry.material !== 'HDPE'); }
  function option(value, text) {
    const node = document.createElement('option'); node.value = value; node.textContent = text; return node;
  }
  function show(announce) {
    const current = filtered[index];
    photo.src = '/' + current.src;
    photo.alt = current.material + ' ' + current.name + ' — catalogue product reference';
    photo.width = current.width; photo.height = current.height;
    root.querySelector('[data-pipe-title]').textContent = current.name;
    root.querySelector('[data-pipe-size]').textContent = current.size;
    root.querySelector('[data-pipe-material-name]').textContent = current.material;
    root.querySelector('[data-pipe-reference]').textContent = 'Catalogue page ' + current.page;
    root.querySelector('[data-pipe-note]').textContent = current.note || '';
    root.querySelector('[data-pipe-counter]').textContent = String(index + 1).padStart(2, '0') + ' / ' + String(filtered.length).padStart(2, '0');
    stage.setAttribute('aria-label', (index + 1) + ' of ' + filtered.length + ': ' + current.name);
    item.value = current.id;
    const message = 'Product: ' + current.name + '\nMaterial: ' + current.material + '\nListed size: ' + current.size + '\nCatalogue reference: page ' + current.page + '\nRequired size / quantity:\nService / destination:\n';
    root.querySelector('[data-pipe-email]').href = 'mailto:deep@jadewavesenterprise.com?subject=' + encodeURIComponent('Piping product enquiry — ' + current.name) + '&body=' + encodeURIComponent(message);
    if (announce) status.textContent = current.material + ': ' + current.name + ', ' + (index + 1) + ' of ' + filtered.length;
  }
  function refresh(resetMaterials) {
    if (resetMaterials) {
      const materials = [...new Set(scopedEntries().filter(e => e.group === groupValue).map(e => e.material))];
      const choices = scopeValue === 'hdpe' ? materials : ['All materials',...materials];
      material.replaceChildren(...choices.map(value=>option(value,value)));
      materialValue = choices[0]; material.value = materialValue;
    }
    filtered = selection(scopedEntries(), groupValue, materialValue); index = 0;
    item.replaceChildren(...filtered.map(e => option(e.id, e.material + ' · ' + e.name)));
    show(false);
  }
  function refreshGroups() {
    const groups = [...new Set(scopedEntries().map(entry=>entry.group))];
    group.replaceChildren(...groups.map(value=>option(value,value)));
    if (!groups.includes(groupValue)) groupValue = groups[0];
    group.value = groupValue; scope.value = scopeValue; refresh(true);
  }
  scope.addEventListener('change',()=>{
    if (!['hdpe','other'].includes(scope.value)) { scope.value = scopeValue; return; }
    scopeValue = scope.value; refreshGroups();
    status.textContent = scopedEntries().length+' catalogue entries in '+(scopeValue === 'hdpe' ? 'HDPE Pipes & Fittings' : 'Other Piping Materials');
  });
  group.addEventListener('change', () => {
    if (!scopedEntries().some(e => e.group === group.value)) { group.value = groupValue; return; }
    groupValue = group.value; refresh(true); status.textContent = filtered.length + ' items in ' + groupValue;
  });
  material.addEventListener('change', () => {
    if (!selection(scopedEntries(), groupValue, material.value).length) { material.value = materialValue; return; }
    materialValue = material.value; refresh(false); status.textContent = filtered.length + ' matching items';
  });
  item.addEventListener('change', () => {
    const next = filtered.findIndex(e => e.id === item.value);
    if (next < 0) { item.value = filtered[index].id; return; }
    index = next; show(true);
  });
  function advance(delta) { index = move(index, delta, filtered.length); show(true); }
  root.querySelector('[data-pipe-prev]').addEventListener('click', () => advance(-1));
  root.querySelector('[data-pipe-next]').addEventListener('click', () => advance(1));
  root.addEventListener('keydown', event => {
    if (event.target.closest('input,select,textarea,button,a')) return;
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') { event.preventDefault(); advance(event.key === 'ArrowLeft' ? -1 : 1); }
    if (event.key === 'Home' || event.key === 'End') { event.preventDefault(); index = event.key === 'Home' ? 0 : filtered.length - 1; show(true); }
  });
  let start;
  stage.style.touchAction = 'pan-y';
  stage.addEventListener('pointerdown', e => { if (e.pointerType === 'touch') start = [e.clientX,e.clientY]; });
  stage.addEventListener('pointerup', e => {
    if (!start || e.pointerType !== 'touch') return;
    const dx = e.clientX-start[0], dy = e.clientY-start[1]; start = null;
    if (Math.abs(dx)>45 && Math.abs(dx)>Math.abs(dy)*1.5) advance(dx<0 ? 1 : -1);
  });
  stage.addEventListener('pointercancel', () => { start = null; });
  photo.addEventListener('error', () => { status.textContent = 'This image could not load. Please choose another product or open the catalogue.'; });
  refreshGroups();
  const linkedItem = entries.find(entry=>entry.id === requestedItem);
  if (linkedItem) {
    scopeValue = linkedItem.material === 'HDPE' ? 'hdpe' : 'other';
    groupValue = linkedItem.group; refreshGroups();
    materialValue = linkedItem.material; material.value = materialValue; refresh(false);
    index = filtered.findIndex(entry=>entry.id === linkedItem.id); show(false);
  }
  [scope,group,material,item].forEach(control => { control.disabled = false; });
  root.querySelector('[data-pipe-controls]').hidden = false;
}());
