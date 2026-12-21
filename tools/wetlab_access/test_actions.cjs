const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const parse=vm.runInNewContext('('+fs.readFileSync(__dirname+'/actions.js','utf8')+')')
const stamp='2026-12-21T00:05:22.121Z '
const sample=target=>['Syncing repository: '+target,'[command]/usr/bin/git init work',
  '[command]/usr/bin/git -c protocol.version=2 fetch --depth=1 origin abc',
  '[command]/usr/bin/git checkout abc'].map(s=>stamp+s).join('\n')+'\n'
const one=sample('proteinfoldingengine/WetLabEngine')
const found=parse([{job:4,log:one+sample('other/repo')+one}])
assert.equal(found.events.length,2)
assert.equal(found.events[1].ordinal,2)
assert.equal(found.events[0].kind,'fresh')
assert.equal(parse([{job:5,log:one.split('checkout')[0]}]).events[0].kind,'partial')
assert.ok(parse([{job:1}]).gaps.length)
console.log("Job attribution checks passed")
