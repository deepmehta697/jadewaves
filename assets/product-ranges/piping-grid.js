(() => {
  const grid = document.querySelector('.pipe-grid');
  const cards = Array.from(grid.children);
  const input = document.getElementById('pipe-find');
  const type = document.getElementById('pipe-type-filter');
  const material = document.getElementById('pipe-material-filter');
  const count = document.getElementById('pipe-result-count');
  const reset = document.getElementById('pipe-reset');
  const params = new URLSearchParams(location.search);
  const detail = document.getElementById('pipe-detail');
  const scope = document.getElementById('catalogue');
  const listing = new URL(location.href);
  for (const key of ['item', 'from', 'offset']) listing.searchParams.delete(key);
  listing.hash = '';
  if (params.has('item') && cards.some(card => new URL(card.href).searchParams.get('item') === params.get('item'))) {
    scope.before(detail);
    scope.removeAttribute('id');
    detail.id = 'catalogue';
    detail.hidden = false;
    if (params.has('from')) {
      const back = detail.querySelector('a');
      const results = new URL(listing);
      results.searchParams.set('from', params.get('from'));
      results.searchParams.set('offset', params.get('offset') || '0');
      back.href = results.href;
      back.textContent = '← Back to my results';
    }
  }
  const categories = document.querySelectorAll('[data-category]');
  const fittingFilter = document.getElementById('pipe-fitting-filter');
  let category = 'All products';
  function family(group) {
    if (group.endsWith('fittings')) return 'Fittings';
    if (group === 'Industrial valves') return 'Valves';
    if (group === 'Joining equipment') return 'Equipment';
    return group;
  }
  function normalize(value) {
    return value.toLowerCase().replace(/[-–]/g, ' ').replace(/\b(pipes|couplers|elbows|valves|tees|reducers|flanges|saddles|caps|fittings)\b/g, word => word.slice(0, -1)).trim();
  }
  const inventory = cards.map(card => ({
    card, family: family(card.dataset.group), text: normalize(card.textContent)
  }));
  function filter() {
    const words = normalize(input.value).split(/\s+/);
    const materials = new Set();
    let matches = 0;
    const eligible = inventory.map(item => {
      const allowed = (category === 'All products' || category === item.family)
        && (!type.value || type.value === item.card.dataset.group);
      if (allowed) materials.add(item.card.dataset.material);
      return allowed;
    });
    if (!materials.has(material.value)) material.value = '';
    for (const option of material.options) option.hidden = option.disabled = Boolean(option.value && !materials.has(option.value));
    inventory.forEach(({card, text}, index) => {
      const match = eligible[index] && (!material.value || material.value === card.dataset.material)
        && words.every(word => text.includes(word));
      card.hidden = !match;
      if (match) matches++;
    });
    for (const [key, value] of Object.entries({category: category === 'All products' ? '' : category, connection: type.value, material: material.value, q: input.value.trim()})) {
      if (value) listing.searchParams.set(key, value);
      else listing.searchParams.delete(key);
    }
    if (detail.hidden) history.replaceState(history.state, '', listing.pathname + listing.search + location.hash);
    for (const {card} of inventory) {
      if (card.hidden) continue;
      const destination = new URL(listing);
      const id = new URL(card.href).searchParams.get('item');
      destination.searchParams.set('item', id);
      destination.searchParams.set('from', id);
      destination.hash = 'catalogue';
      card.href = destination.href;
    }
    count.textContent = matches ? matches + (matches === 1 ? ' product' : ' products') : 'No matches. Try another search or clear the filters.';
    reset.hidden = !(input.value || type.value || material.value || category !== 'All products');
    fittingFilter.hidden = category !== 'Fittings';
    categories.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.category === category)));
  }
  categories.forEach(button => button.addEventListener('click', () => {
    category = button.dataset.category;
    type.value = '';
    if (category === 'All products') input.value = material.value = '';
    filter();
  }));
  input.addEventListener('input', filter);
  type.addEventListener('change', filter);
  material.addEventListener('change', filter);
  reset.addEventListener('click', () => {
    category = 'All products';
    input.value = type.value = material.value = '';
    filter();
    input.focus();
  });
  document.querySelector('.pipe-filters').hidden = false;
  const requestedCategory = params.get('category');
  if ([...categories].some(button => button.dataset.category === requestedCategory)) category = requestedCategory;
  type.value = category === 'Fittings' ? params.get('connection') || '' : '';
  material.value = params.get('material') || '';
  input.value = (params.get('q') || '').slice(0, 120);
  filter();
  grid.addEventListener('click', event => {
    const card = event.target.closest('.pipe-card');
    if (!card) return;
    const target = new URL(card.href);
    target.searchParams.set('offset', String(Math.round(card.getBoundingClientRect().top)));
    card.href = target.href;
  });
  if (detail.hidden && params.has('from')) {
    const origin = cards.find(card => !card.hidden && new URL(card.href).searchParams.get('item') === params.get('from'));
    if (origin) {
      const offset = Number(params.get('offset'));
      origin.focus({preventScroll: true});
      const top = Number.isFinite(offset) && offset > 0 && offset < innerHeight ? offset : innerHeight / 3;
      window.scrollBy({top: origin.getBoundingClientRect().top - top, behavior: 'instant'});
    }
  }
})();
