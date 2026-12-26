const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
for(const name of ['pretime_gravity_canary','selector_rank','target_origin','coupling_space']){
 const html=fs.readFileSync(name+'.html','utf8');
 const tags=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)];
 const nodes={}; const noop=()=>{};
 for(const [,id] of html.matchAll(/ id="([^"]+)"/g)){
  nodes[id]={value:'',items:[],appendChild(o){this.items.push(o)},clientWidth:440,clientHeight:320,
   getContext:()=>({stroke:noop,beginPath:noop,moveTo:noop,lineTo:noop,fillRect:noop,fillText:noop,scale:noop})};
 }
 nodes.data.textContent=tags[0][1];
 const buttons=[...html.matchAll(/<button data-([ak])="([^"]+)"/g)].map(([,k,v])=>({dataset:{[k]:v}}));
 const context={addEventListener:noop,devicePixelRatio:1,window:{},document:{createElement:()=>({appendChild:noop}),getElementById:id=>nodes[id],querySelectorAll:()=>buttons}};
 vm.runInNewContext(tags[1][1],context,{timeout:2500});
 const d=context.window.__demo;
 if(name=='pretime_gravity_canary'){
  for(const [button,key] of [['source','coefficient'],['remoteMode','Hodge'],['null','zero'],['freedomMode','cycle']]){
   nodes[button].onclick();assert(nodes.status.textContent.includes(key));
  }
  for(const op of nodes.orientation.items){nodes.orientation.onchange({target:op}); assert.equal(nodes.coverage.textContent,'86.7%');}
 }
 if(name=='selector_rank'){
  assert.equal(buttons.length,3);
  for(const button of buttons){button.onclick();const key=button.dataset.k;assert.equal(d.state.target,key);assert.equal(nodes.hol.textContent,d.data.targets[key].remote_holonomy.toExponential(6));}
 }
 if(name=='target_origin'){
  assert.equal(buttons.length,3);
  for(const button of buttons){button.onclick();assert.equal(+nodes.a.textContent,+button.dataset.a);}
 }
 if(name=='coupling_space'){
  assert.equal(nodes.qdim.textContent,3);assert.equal(nodes.candidate.items.length,6);
  for(const option of nodes.candidate.items){nodes.candidate.value=option.value;nodes.candidate.onchange();if(option.value=='genesis-ledger')assert(nodes.status.textContent.includes('NO_CERTIFIED'));}
 }
 console.log(name,'passed');
}
