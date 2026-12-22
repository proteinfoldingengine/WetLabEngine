const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('preview39.html','utf8'),js=html.split('<script>')[1].split('</script>')[0];
const el=()=>({setAttribute(k,v){this[k]=v}});
const ids=Object.fromEntries([...html.matchAll(/ id="([^"]+)"/g)].map(m=>[m[1],el()]));
const buttons={};for(const key of ['n','phi']){
 buttons['[data-'+key+']']=[...html.matchAll(new RegExp('data-'+key+'="([0-9]+)"','g'))].map(m=>({...el(),dataset:{[key]:m[1]}}));
 ids[key].value=html.split('<input id="'+key+'"')[1].match(/value="([0-9]+)"/)[1];
}
const context={document:{getElementById:id=>ids[id],querySelectorAll:q=>buttons[q]}};
vm.runInNewContext(js,context);assert.equal(ids.mb.textContent,'0.600 · 0.600');
assert.equal(ids.ma.textContent,'1.000 · 0.360');
const matrix=(X,Y)=>X.map(row=>Y[0].map((_,j)=>row.reduce((v,x,i)=>v+x*Y[i][j],0)));
const eq=(x,y)=>assert.ok(Math.abs(x-y)<3e-12,[x,y]);
for(let deg=0;deg<=180;deg++){
 const t=deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t);
 const U=[[1,0,0],[0,.6,-.8],[0,.8,.6]],Z=[[c,-s,0],[s,c,0],[0,0,0]],L=matrix(U,Z);
 let A=[[1,0,0],[0,1,0],[0,0,1]];
 for(let n=1;n<=12;n++){
  A=matrix(L,A);
  ids.n.value=n;ids.phi.value=deg;ids.phi.oninput();
  const B=matrix([[1,0,0],[0,.6,.8]],A);
  const [a,b,c,d]=ids.b.transform.slice(7,-1).split(' ').map(Number);
  eq(a,B[0][0]);eq(-b,B[1][0]);eq(-c,B[0][1]);eq(d,B[1][1]);
  const sv=context.loop(n,deg),full=n===1?2:(n===2||deg===0||deg===180?1:0);
  const T=B.flat().reduce((x,y)=>x+y*y,0);
  eq(sv.long**2+sv.short**2,T);eq(sv.long*sv.short,.6**(n-1));
  assert.ok(sv.short>0&&sv.long>=sv.short&&sv.long<1.00000000001);
  assert.equal(sv.count,full);assert.equal(Number(ids.lb.textContent[0]),full);
  assert.equal(ids.mb.textContent,sv.long.toFixed(3)+' · '+sv.short.toFixed(3));
  if(deg===90){eq(sv.long,.6**Math.floor((n-1)/2));eq(sv.short,.6**Math.ceil((n-1)/2))}
  if(deg%180===0){eq(sv.long,1);eq(sv.short,.6**(n-1))}
 }
}
for(const [s,bs] of Object.entries(buttons))for(const button of bs){
 button.onclick();assert.equal(button['aria-pressed'],'true');
 assert.equal(bs.filter(b=>b['aria-pressed']==='true').length,1);
}
console.log('2,172 settings match direct 3D powers. Nine preset buttons passed.');
