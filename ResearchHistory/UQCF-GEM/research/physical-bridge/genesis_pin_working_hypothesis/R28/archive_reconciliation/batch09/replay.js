const assert = require('node:assert/strict');
// Exact integer checks of selected archived controls; not an archival campaign rerun.
const ns=[1n,2n,3n,10n,100n];
const orbit=ns.map(n=>{const d=1n+n*n,x=1n-n*n,y=2n*n;assert.equal(x*x+y*y,d*d);assert.equal((d+x)*(d+x)+y*y,4n*d);return {t:String(n),squaredProperR:'1/'+String(25n*d)};});
const channel=[];
const output=[0,1,1,3],marker=[0,0,1,0];
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 const expected=i===2||j===2 ? i===2&&j===2?'1,1':'0' : i+','+j;
 const actual=marker[i]===marker[j]?output[i]+','+output[j]:'0';assert.equal(actual,expected);channel.push(actual);
}
const delta=[0,0,1,-1],push=x=>[x[0],x[1]+x[2],x[3]];
const total=x=>[x.reduce((a,b)=>a+b,0),...x.slice(1).map(()=>0)];
const diff=x=>x.map((v,i)=>v-total(x)[i]);assert.deepEqual(push(delta),[0,1,-1]);assert.deepEqual(total(delta),[0,0,0,0]);assert.deepEqual(diff(delta),delta);
const dims=[3,4,5,6,7].map(n=>{const sigma=i=>i===n-2?n-1:i===n-1?n-2:i;const orbits=new Set();for(let i=0;i<n;i++)for(let j=0;j<n;j++){let k=i*n+j,l=sigma(i)*n+sigma(j);orbits.add(Math.min(k,l));}assert.equal(orbits.size,n*n-2*n+2);return {n,commutant:orbits.size,conditionalDimension:orbits.size-(n-1)};});
const result={scope:'selected exact integer controls; original campaigns not rerun',orbit,blindLimitSquaredProperR:'0',matrixUnits:channel,sourceContrasts:{retainedP:'1/5',removedFlag:'1/5',ownerCalibration:'z_p+z_u versus z_u',blindR:'0',fullComplement:'1/5'},pair:{deltaNumerator:delta,retainedNumerator:push(delta),totalRead:total(delta),differenceRead:diff(delta),dimensions:dims,dimensionNote:'uses analytical independence of n-1 constraints; not a fresh rank enumeration'}};
process.stdout.write(JSON.stringify(result,null,2)+'\n');
