// Exercise regenerated HTML offline with mock DOM and drawing surfaces.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
function setup(name) {
  const html = fs.readFileSync(path.join(process.argv[2], name), 'utf8');
  const tags = [...html.matchAll(/<script[^>]*>([\s\S]+?)<\/script>/g)];
  assert.equal(tags.length, 2);
  const noop = () => {};
  let count = 0;
  const canvas = {beginPath:noop, moveTo:noop, lineTo:noop, stroke:()=>count++,
    setLineDash:noop, setTransform:noop, fillText:noop, scale:noop, fillRect:()=>count++};
  const elements = {};
  for (const [,id] of html.matchAll(/ id="([^"]+)"/g)) {
    elements[id] = {getContext:()=>canvas, clientWidth:480, clientHeight:360,
      value:0, options:[], appendChild(o){this.options.push(o)}};
  }
  elements.data.textContent = tags[0][1];
  const context = {document:{getElementById:id=>elements[id], createElement:()=>({})},
    devicePixelRatio:1, addEventListener:noop, window:{}};
  vm.runInNewContext(tags[1][1],context,{timeout:2000});
  assert(count>0);
  return elements;
}
const a = setup('render22/event_sufficiency.html');
for(let i=0;i<=40;i++){
  a.mix.oninput({target:{value:String(i)}});
  assert.equal(+a.other.textContent,i/80);
  assert.equal(+a.weight.textContent,i/40);
  assert(Math.max(+a.exact.textContent,+a.prob.textContent)<1e-10);
}
assert.equal(a.context.options.length,29);
for(const opt of a.context.options){
  a.context.value=opt.value;
  a.context.onchange();
  assert(a['context-info'].textContent.startsWith('Current quantum-sector dimension'));
}
for(const [id,i] of [['identity',0],['half',20],['pinch',40]]){
  a[id].onclick();
  assert.equal(+a.mix.value,i);
}
const b = setup('render24/composition_gate.html');
assert.equal(new Set(b.partition.options.map(o=>o.value)).size,15);
let ns=0, prod=0;
for(const opt of b.partition.options){
  b.partition.onchange({target:opt});
  ns+=Number(b.ns.textContent==='YES');
  prod+=Number(b.product.textContent==='YES');
}
assert.deepEqual([ns,prod],[7,4]);
for(const [id,key] of [['identity','0000'],['independent','0123'],['parity','0110'],['signalling','0001']]){
  b[id].onclick();
  assert.equal(b.partition.value,key);
}
console.log('Passed 41 mixture positions, 29 contexts, 15 partitions and seven buttons in a simulated DOM.');
