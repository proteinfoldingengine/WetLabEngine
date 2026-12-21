// Pass an array of {job,log} records. Return UTC observations, never raw logs.
// This pure function needs no access to GitHub, the filesystem or the network.
function wetlabActions(records) {
  const events = [], gaps = [];
  for (const {job,log} of records) {
    if (!Number.isSafeInteger(job) || !log) { gaps.push('missing job log'); continue; }
    let sync = null, ordinal = 0;
    function finish() {
      if (!sync) return;
      events.push({job,ordinal,utc:sync.utc,kind:sync.init && sync.fetch && sync.checkout ?
        'fresh' : (sync.fetch && sync.checkout ? 'reuse' : 'partial'),
        init:sync.init,fetch:sync.fetch,checkout:sync.checkout});
      sync = null;
    }
    for (const line of log.split(/\r?\n/)) {
      const target=line.match(/^([\dT:.-]+Z) Syncing repository: (\S+)/);
      if (target) {
        finish();
        if (target[2].toLowerCase()==='proteinfoldingengine/wetlabengine') {
          ordinal++;
          sync={utc:target[1],init:0,fetch:0,checkout:0};
        }
        continue;
      }
      if (/\bCloning into /.test(line)) gaps.push('inspect extra clone in job '+job);
      if (!sync) continue;
      if (/##\[endgroup\]/.test(line)) continue;
      const cmd=line.match(/\[command\](?:\S*[/\\])?git(?:\.exe)? (?:-c \S+ )*(init|fetch|checkout|switch)\b/i);
      if (cmd) {
        const verb=cmd[1].toLowerCase();
        sync[verb==='switch'?'checkout':verb]++;
      }
      if (/##\[group\]Run |Post job cleanup/.test(line)) finish();
    }
    finish();
  }
  return {events,gaps:[...new Set(gaps)]};
}
