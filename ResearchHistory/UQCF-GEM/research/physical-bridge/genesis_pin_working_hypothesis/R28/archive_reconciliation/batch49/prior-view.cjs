// Run with Node.js from a folder containing the five unmodified HTML exports.
// Tests event handlers and data in a simulated DOM. No layout test.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const names = ['retained_motion','algebra_completion','linear_prediction','physical_predictor','record_readout'];
const results = {};
for (const [i, name] of names.entries()) {
  const html = fs.readFileSync(name+'.html','utf8');
  const scripts = [...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)];
  assert.equal(scripts.length,2);
  const el = {};
  let calls=0;
  const ctx = {};
  for (const f of 'moveTo lineTo fill fillRect beginPath closePath fillText stroke scale setLineDash rect arc setTransform'.split(' ')) {
    ctx[f]=(...args)=>{for(const x of args) if(typeof x==='number') assert(Number.isFinite(x));calls++};
  }
  const make=()=>({options:[],appendChild(o){this.options.push(o);if(this.value===undefined)this.value=o.value},
                   getContext:()=>ctx,clientWidth:640,clientHeight:320});
  for(const [,id] of html.matchAll(/ id="([^"]+)"/g)) el[id]=make();
  el.data.textContent=scripts[0][1];
  const sandbox={document:{getElementById:id=>el[id],createElement:make},window:{},addEventListener:()=>{},devicePixelRatio:1};
  vm.runInNewContext(scripts[1][1],sandbox,{timeout:2000});
  const data=JSON.parse(el.data.textContent);
  const change=(key,value,event='onchange')=>{el[key].value=String(value);el[key][event]({target:el[key]})};
  let cases=0, checkpoints=0, buttons=0;
  if(i===3){
    for(let t=0;t<=20;t++){
      change('t',t,'oninput');
      for(let l=0;l<=20;l++){
        change('lam',l,'oninput');
        assert.equal(el.valid.textContent.startsWith('VALID'),2*l<=20+t);cases++;
      }
    }
  } else {
    const [a,b] = i===4?['input','schedule']:[i===0?'motion':'family','mask'];
    for(const x of el[a].options){
      change(a,x.value);
      for(const y of el[b].options){
        change(b,y.value);cases++;
        if(i===0) {
          const c=data.audit.cases.find(c=>c.motion===x.value && c.mask===y.value);
          assert(el.case.textContent.startsWith(c.status));
        } else if (i===4){
          assert(+el.error.textContent<1e-10);
        } else {
          const c=data.cases.find(c=>c.family===x.value && c.mask===y.value);
          if(i===1) assert.equal(parseInt(el['final-count'].textContent),c.final_dimension);
          if(i===2) for(let k=0;k<=12;k++){
            change('step',k,'oninput');
            assert.equal(parseInt(el.dims.textContent),c.linear_dimension);
            assert(el.operation.textContent.startsWith('Checkpoint '+k+'/12'));checkpoints++;
          }
        }
      }
    }
    if(i===0) for(let n=0;n<=64;n++){
      change('extent',n,'oninput');
      assert.equal(el.unpruned.textContent,data.frames[n].unpruned_retained_distance.toFixed(6));checkpoints++;
    }
  }
  for(const [,id] of html.matchAll(/<button id="([^"]+)"/g)){el[id].onclick();buttons++}
  assert(calls>0);
  assert.deepEqual([cases,checkpoints,buttons],[[96,65,3],[112,0,3],[112,1456,4],[441,0,4],[90,0,3]][i]);
  results[name]={cases,checkpoints,buttons};
}
console.log(JSON.stringify(results,null,2));
