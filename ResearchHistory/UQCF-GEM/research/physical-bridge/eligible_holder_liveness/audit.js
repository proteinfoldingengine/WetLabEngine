#!/usr/bin/env node
'use strict';
// Executed independent audit of v16.26 source formulas, not original Python execution.
function audit(){
 const trees=[[-1,0,0],[-1,0,0,0],[-1,0,0,0,0],[-1,0,0,0,1,1]];
 const pop=m=>{let n=0;while(m){m&=m-1;n++}return n}, union=z=>z.reduce((a,b)=>a|b,0);
 const counts={},byTree=[],witnesses={};const inc=(c,k,n=1)=>c[k]=(c[k]||0)+n;
 for(const p of trees){
  const C={},N=p.length,full=(1<<N)-1,legal=[];
  for(let m=1;m<=full;m+=2)if(p.every((v,i)=>i===0||!(m&(1<<i))||(m&(1<<v))))legal.push(m);
  function minCovers(z,K){let t=4,ms=[];for(let m=0;m<8;m++){let q=0;for(let j=0;j<3;j++)if(m&(1<<j))q|=z[j];if((q&K)!==K)continue;let d=pop(m);if(d<t){t=d;ms=[]}if(d===t)ms.push(m)}return {t,ms}}
  for(let a of legal)for(let b of legal)for(let d of legal){
   let z=[a,b,d];if(union(z)!==full)continue;inc(C,"covered_states");
   for(let c=1;c<N;c++){
    let H=0,F=0,K=0;
    for(let i=1;i<N;i++)if(p[i]===p[c]&&i!==c)K|=1<<i;
    for(let j=0;j<3;j++)if(z[j]&(1<<c)){H|=1<<j;if(p.some((x,i)=>x===c&&(z[j]&(1<<i))))F|=1<<j}
    let D=H&~F;if(pop(H)<2||!D)continue;
    inc(C,"initially_enabled_child_families");
    let {t:g,ms}=minCovers(z,K),E=ms.reduce((a,b)=>a|b,0),A=H&E;
    // All maximal legal same-child loss sequences, with no endpoint prescribed.
    let paths=0,triggerPaths=0,terminalCounts={},examplePaths={};
    const pre=minCovers(z,K|(1<<c)).t;
    if(pre!==(A?g:g+1))throw Error("eligibility");
    function rec(w,h,seq,trigs){
     let steps=[];
     if(pop(h)>1)for(let j=0;j<3;j++)if((h&D)&(1<<j))steps.push(j);
     if(!steps.length){paths++;if(trigs.length)triggerPaths++;let k=h+":"+trigs.length;terminalCounts[k]=(terminalCounts[k]||0)+1;examplePaths[trigs.length?1:0]??={seq,trigs,terminal:w};if(trigs.length>1)throw Error("more than one");if(trigs.length!==+(!!A&&!(h&E)))throw Error("terminal");return}
     for(let j of steps){
      let v=w.slice();v[j]&=~(1<<c);if(union(v)!==full)throw Error("union");
      let old=minCovers(w,K|(1<<c)),nw=minCovers(v,K|(1<<c));
      let direct=old.ms.every(m=>{let q=0;for(let k=0;k<3;k++)if(m&(1<<k))q|=v[k];return(q&(K|(1<<c)))!==(K|(1<<c))});
      if(direct!==(nw.t>old.t)||direct!==((h&E)===(1<<j)))throw Error("trigger");
      inc(C,"step_checks");rec(v,h&~(1<<j),[...seq,j],direct?[...trigs,j]:trigs);
     }
    }
    rec(z,H,[],[]);
    let classification=F?(A&&!(F&E)?"forced":"never"):(A&&(H&~E)?"optional":"never");
    let actual=triggerPaths===0?"never":triggerPaths===paths?"forced":"optional";
    if(classification!==actual)throw Error("class");
    inc(C,classification+"_families");inc(C,"maximal_paths",paths);inc(C,"trigger_paths",triggerPaths);
    if(F)inc(C,"protected_families");
    if(!F)inc(C,"unprotected_families");
    let expected=F?(pop(D)===3?6:pop(D)===2?2:1):(pop(H)===3?6:pop(H)===2?2:1);
    if(paths!==expected)throw Error("paths");
    if(!witnesses[classification])witnesses[classification]={p,z,c,H,F,E,A,paths,triggerPaths,terminalCounts,examplePaths};
   }
  }
  for(const [k,v] of Object.entries(C))inc(counts,k,v);byTree.push({p,...C});
 }
 return {counts,byTree,witnesses,scope:"All covered ordered triples on four specified rooted carriers; each initially enabled child; only repeated losses of that child, all other incidences frozen; exact independent reconstruction of v16.26 admission and minimum-cover trigger; no original Python execution; maximality imposed for analysis, not derived."};
}
console.log(JSON.stringify(audit(),null,2));
