const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname,'../../assets/product-ranges/catalogue.js'),'utf8');
const entries = JSON.parse(fs.readFileSync(path.join(__dirname,'../../assets/product-ranges/catalogue.json')));
const {selection,move,industryMatches,searchProducts} = require('../../assets/product-ranges/catalogue.js');
function setup(search='') {
  const nodes=new Map();
  function node() { return {value:'',textContent:'',disabled:true,hidden:true,style:{},attrs:{},listeners:{},children:[],
    addEventListener(n,fn){this.listeners[n]=fn;},setAttribute(n,v){this.attrs[n]=v;},
    replaceChildren(...v){this.children=v;},appendChild(v){this.children.push(v);},querySelector:get}; }
  function get(s) { if(!nodes.has(s))nodes.set(s,node());return nodes.get(s); }
  const document={querySelector(s){return ['[data-industry]','[data-search-browser]'].includes(s) ? null : get(s);},
    getElementById(){return {textContent:JSON.stringify(entries)};},createElement:node};
  vm.runInNewContext(source,{document,window:{location:{search}},URLSearchParams});
  return {get:n=>get('[data-pipe-'+n+']'),fire(n,event,data={}){get('[data-pipe-'+n+']').listeners[event](data);},
    key(key,control=false){get('[data-piping-browser]').listeners.keydown({key,target:{closest:()=>control},preventDefault(){}});}};
}
test('all 220 items can be selected through their exact group/material combination',()=>{
  for(const entry of entries) assert.ok(selection(entries,entry.group,entry.material).some(e=>e.id===entry.id));
  assert.equal(selection(entries,'Unknown','All materials').length,0);
});
test('search finds materials, aliases and piping by multiple terms without treating markup as HTML',()=>{
  const index=JSON.parse(fs.readFileSync(path.join(__dirname,'../../products/index.html'),'utf8').match(/<script type="application\/json" id="product-search-data">(.*?)<\/script>/s)[1]);
  assert.equal(index.length,70);
  assert.ok(searchProducts(index,'MS flat bars').some(p=>p.href==='/products/steel/#ms-flat-bars'));
  assert.equal(searchProducts(index,'silica sand')[0].name,'Silica Sand');
  assert.ok(searchProducts(index,'grouting').some(p=>p.href==='/products/grout-sand/'));
  assert.ok(searchProducts(index,'color coated').some(p=>p.href==='/products/colour-coated-silica-sand/'));
  assert.ok(searchProducts(index,'HDPE pipe').some(p=>p.href.includes('item=p04-00')));
  assert.equal(searchProducts(index,'PP-R pipe').length,0);
  assert.equal(searchProducts(index,'   ').length,0);
  assert.equal(searchProducts(index,'<script>alert(1)</script>').length,0);
  assert.equal(searchProducts(index,'this product does not exist').length,0);
});
test('each piping search destination opens its exact item, photo and catalogue page',()=>{
  for(const entry of entries){
    const h=setup('?item='+entry.id);
    assert.equal(h.get('item').value,entry.id);
    assert.equal(h.get('group').value,entry.group);
    assert.equal(h.get('scope').value,entry.material==='HDPE'?'hdpe':'other');
    assert.equal(h.get('material').value,entry.material);
    assert.equal(h.get('photo').src,'/'+entry.src);
    assert.equal(h.get('reference').textContent,'Catalogue page '+entry.page);
  }
  assert.equal(setup('?item=unknown').get('title').textContent,'HDPE pipe');
});
test('search UI supports query links, more results, no results and a complete reset',()=>{
  const products=JSON.parse(fs.readFileSync(path.join(__dirname,'../../products/index.html'),'utf8').match(/<script type="application\/json" id="product-search-data">(.*?)<\/script>/s)[1]);
  const nodes=new Map();
  function node(){return {value:'',hidden:false,children:[],listeners:{},attrs:{},
    addEventListener(name,fn){this.listeners[name]=fn;},setAttribute(name,value){this.attrs[name]=value;},
    appendChild(child){this.children.push(child);},replaceChildren(...children){this.children=children;},
    querySelector:get,focus(){this.focused=true;}};}
  function get(selector){if(!nodes.has(selector))nodes.set(selector,node());return nodes.get(selector);}
  const document={querySelector:s=>s==='[data-search-browser]'?get(s):null,
    getElementById:()=>({textContent:JSON.stringify(products)}),createElement:node};
  vm.runInNewContext(source,{document,window:{location:{search:'?q=HDPE'}},URLSearchParams});
  assert.equal(get('[data-search-query]').value,'HDPE');
  assert.equal(get('[data-search-panel]').hidden,false);
  assert.equal(get('[data-search-results]').children.length,12);
  assert.equal(get('[data-search-more]').hidden,false);
  get('[data-search-more]').listeners.click();
  assert.equal(get('[data-search-results]').children.length,24);
  for(const row of get('[data-search-results]').children){assert.ok(row.children[0].href.startsWith('/products/'));}
  get('[data-search-query]').value='no such product';get('[data-search-query]').listeners.input();
  assert.equal(get('[data-search-results]').children.length,0);
  assert.ok(get('[data-search-status]').textContent.startsWith('No products found'));
  let prevented=false;get('[data-product-search]').listeners.submit({preventDefault(){prevented=true;}});assert.ok(prevented);
  get('[data-search-clear]').listeners.click();
  assert.equal(get('[data-search-panel]').hidden,true);
  assert.equal(get('[data-search-query]').value,'');assert.ok(get('[data-search-query]').focused);
});
test('industry matching supports overlap without duplicating product identities',()=>{
  assert.ok(industryMatches(['Ceramics','Glass'],'Ceramics'));
  assert.ok(industryMatches(['Ceramics','Glass'],'Glass'));
  assert.ok(industryMatches([],'all'));assert.ok(!industryMatches(['Glass'],'Drilling'));
});
test('homepage industry links filter the directory on arrival and allow switching back',()=>{
  function directory(search) {
    const names=['Ceramics & sanitaryware','Glass manufacturing'];
    const control={value:'all',options:['all',...names].map(value=>({value})),listeners:{},addEventListener(name,fn){this.listeners[name]=fn;}};
    const rows=[
      {dataset:{productIndustries:names.join('|')},hidden:false},
      {dataset:{productIndustries:names[0]},hidden:false},
      {dataset:{productIndustries:'Decorative finishes'},hidden:false}
    ];
    const groups=[[rows[0],rows[1]],[rows[2]]].map(children=>({hidden:false,querySelectorAll:()=>children}));
    const count={textContent:'16 products'};
    const document={querySelector(s){return s==='[data-industry]'?control:s==='[data-industry-count]'?count:null;},
      querySelectorAll(s){return s==='[data-product-industries]'?rows:groups;}};
    vm.runInNewContext(source,{document,window:{location:{search}},URLSearchParams});
    return {control,rows,groups,count};
  }
  const h=directory('?industry='+encodeURIComponent('Ceramics & sanitaryware'));
  assert.equal(h.control.value,'Ceramics & sanitaryware');
  assert.deepEqual(h.rows.map(row=>row.hidden),[false,false,true]);
  assert.deepEqual(h.groups.map(group=>group.hidden),[false,true]);
  assert.equal(h.count.textContent,'2 matching products');
  h.control.value='Glass manufacturing';h.control.listeners.change();
  assert.deepEqual(h.rows.map(row=>row.hidden),[false,true,true]);
  h.control.value='all';h.control.listeners.change();
  assert.ok(h.rows.every(row=>!row.hidden));assert.ok(h.groups.every(group=>!group.hidden));
  const unknown=directory('?industry=Unknown');
  assert.equal(unknown.control.value,'all');assert.ok(unknown.rows.every(row=>!row.hidden));
});
test('carousel starts at HDPE and enables manual controls, without announcement',()=>{
  const h=setup();assert.equal(h.get('title').textContent,'HDPE pipe');
  assert.equal(h.get('counter').textContent,'01 / 01');assert.equal(h.get('controls').hidden,false);
  assert.equal(h.get('scope').value,'hdpe');assert.equal(h.get('material').value,'HDPE');
  assert.equal(h.get('status').textContent,'');assert.equal(h.get('item').disabled,false);
});
test('every product changes photograph, name, size, material and email draft together',()=>{
  const h=setup();
  for(const entry of entries){
    h.get('scope').value=entry.material==='HDPE'?'hdpe':'other';h.fire('scope','change');
    h.get('group').value=entry.group;h.fire('group','change');
    h.get('material').value=entry.material;h.fire('material','change');
    h.get('item').value=entry.id;h.fire('item','change');
    assert.equal(h.get('photo').src,'/'+entry.src);
    assert.equal(h.get('title').textContent,entry.name);assert.equal(h.get('size').textContent,entry.size);
    assert.equal(h.get('material-name').textContent,entry.material);
    assert.ok(decodeURIComponent(h.get('email').href).includes('Product: '+entry.name));
  }
});
test('arrows wrap and native controls retain their keys',()=>{
  const h=setup();h.get('scope').value='other';h.fire('scope','change');
  h.fire('prev','click');assert.equal(h.get('title').textContent,'PP pipe');
  h.fire('next','click');assert.equal(h.get('title').textContent,'MDPE pipe');
  h.key('End');assert.equal(h.get('title').textContent,'PP pipe');h.key('Home');
  h.key('ArrowRight',true);assert.equal(h.get('title').textContent,'MDPE pipe');
  assert.equal(move(0,-1,7),6);
});
test('bad selectors cannot corrupt the current entry',()=>{
  const h=setup();h.get('scope').value='bad';h.fire('scope','change');assert.equal(h.get('scope').value,'hdpe');
  h.get('group').value='bad';h.fire('group','change');assert.equal(h.get('group').value,'Pipes');
  h.get('material').value='bad';h.fire('material','change');assert.equal(h.get('material').value,'HDPE');
  h.get('item').value='bad';h.fire('item','change');assert.equal(h.get('item').value,'p04-00');
});
test('touch swipes navigate but do not hijack vertical scroll or cancelled gestures',()=>{
  const h=setup(),p=(x,y)=>({pointerType:'touch',clientX:x,clientY:y});
  h.get('scope').value='other';h.fire('scope','change');
  h.fire('stage','pointerdown',p(200,100));h.fire('stage','pointerup',p(100,105));assert.equal(h.get('title').textContent,'PP-R pipe');
  h.fire('stage','pointerdown',p(200,100));h.fire('stage','pointerup',p(190,250));assert.equal(h.get('title').textContent,'PP-R pipe');
  h.fire('stage','pointerdown',p(200,100));h.fire('stage','pointercancel');h.fire('stage','pointerup',p(100,105));assert.equal(h.get('title').textContent,'PP-R pipe');
});
test('image failure is announced and there are no requests, analytics or autoplay timers',()=>{
  const h=setup();h.fire('photo','error');assert.ok(h.get('status').textContent.includes('could not load'));
  assert.equal(/fetch\(|XMLHttpRequest|sendBeacon|gtag\(|setInterval|setTimeout/.test(source),false);
});

test('former piping address redirects to the new route while preserving the selected item',()=>{
  const html=fs.readFileSync(path.join(__dirname,'../../products/fusion-piping-systems/index.html'),'utf8');
  const script=html.match(/<script>(const target = new URL[\s\S]*?)<\/script>/)[1];
  let destination;
  vm.runInNewContext(script,{URL,window:{location:{search:'?item=p04-05',hash:'#catalogue',replace(url){destination=url;}}}});
  const target=new URL(destination);
  assert.equal(target.origin,'https://jadewavesenterprise.com');
  assert.equal(target.pathname,'/products/hdpe-pipes-fittings/');
  assert.equal(target.search,'?item=p04-05');assert.equal(target.hash,'#catalogue');
  assert.ok(html.includes('noindex'));
});
