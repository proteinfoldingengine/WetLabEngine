"""Reproduce targeted remediation from the pinned public baseline only.
No historical working-note bytes or private identifiers are inputs to this recipe.
This is a candidate reconstruction, not publication clearance.
"""
import json, re, subprocess, sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
def git(*args): return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
assert git('rev-parse','HEAD')=='f6d59db10d53788e02893fc91c57e3c6baa5ca1c'
assert git('write-tree')=='6ba036fbf861abaca0b62db0182450c4615cc54d'
assert not git('status','--porcelain')
def edit_lines(name, changes):
    p=root/name; lines=p.read_text().splitlines(keepends=True)
    for n,(prefix, replacement) in changes.items():
        assert lines[n-1].startswith(prefix),(name,n)
        lines[n-1]=replacement(lines[n-1]) if callable(replacement) else replacement+'\n'
    p.write_text(''.join(lines))
def neutral(s):
    return s.replace('The Q189 note is still a local unpublished working note, not a WetLabEngine file.',
      'No public repository evidence is established for the historical premise-map entry; supporting details remain withheld.').replace(
      'The local Q189 premise map is an unpublished working note and is not a file on that tip.',
      'No public repository evidence is established for the historical premise-map entry; supporting details remain withheld.').replace(
      'The local Q189 note is unpublished and is not a WetLabEngine file.',
      'No public repository evidence is established for the historical premise-map entry; supporting details remain withheld.').replace(
      'The local Q189 note is still an unpublished working note, not a WetLabEngine file.',
      'No public repository evidence is established for the historical premise-map entry; supporting details remain withheld.')
for name in ['docs/llms-small.txt','docs/llms/c07-research.txt','docs/llms/c09-retrieve.txt','docs/index.md','docs/tools.json','docs/wiki/live-gates.md','docs/wiki/october-november-2026-ladder.md','docs/wiki/start-here.md']:
    p=root/name; s=p.read_text(); t=neutral(s); assert s!=t,name; p.write_text(t)
def rewrite_902(s):
    parts=s.rstrip('\n').split('. ')
    assert len(parts)==57 and parts[37].startswith('Comment 6889069245')
    # Withhold the historical note and related unverified source account, not the
    # separate work-allocation boundary from the existing public log.
    return ('- **Plain summary:** Historical priority-correction entry. Supporting details of non-repository materials are withheld. No new theorem or physical result is established. '
      'The recorded work-allocation boundary is not proof of universal impossibility. '
      + '. '.join(parts[37:])+'\n')
def rewrite_903(s):
    assert 'scientific_breakthrough stays false' in s
    return '- **Does NOT show:** verified original-byte provenance for the historical note, a new theorem, an admitted native event-to-owner producer, or a universal impossibility result. scientific_breakthrough stays false. Native delivery remains NOT_DERIVED. Not claimed.\n'
def rewrite_904(s):
    return '- **Sources:** historical entry; supporting links requiring independent provenance verification are withheld. These comments are not thread entries and are not on WetLabEngine main.\n'
def research_pr(n):
    return f'https://github.com/proteinfoldingengine/WetLabEngine/pull/{n}'
def wiki_pr(n):
    return f'https://github.com/proteinfolding-grokbot/retained-atlas/pull/{n}'
pr_links='; '.join(f'[PR #{n}]({research_pr(n)})' for n in [106,*range(144,153)])
edit_lines('docs/wiki/physical-bridge-run-log.md',{
814:('- **Plain summary:**','- **Plain summary:** Historical premise-map entry retained for continuity. No public repository evidence is established for the supporting note; its contents, source identifiers and unverified links are withheld. No premise status changes. Native bridge NOT_DERIVED. Physical result Not claimed. Not on WetLabEngine main. scientific_breakthrough: false. No ledger claim was added.'),
815:('- **Does NOT show:**','- **Does NOT show:** verified repository provenance, a complete census, any supplied premise becoming derived, an independent review, a physical result, or native delivery.'),
816:('- **Sources:**','- **Sources:** no independently established public repository source for the historical premise-map note; supporting details withheld.'),
902:('- **Plain summary:**',rewrite_902),903:('- **Does NOT show:**',rewrite_903),904:('- **Sources:**',rewrite_904),
1078:('- **Plain summary:**','- **Plain summary:** Historical source-availability correction. Supporting details of non-repository materials and unverified source links are withheld. Public pull-request metadata records ten merges into the research branch, not WetLabEngine main. This does not establish a historical execution, verified original-byte provenance, a recovered generator, an event-to-owner producer, or any premise status change. scientific_breakthrough: false. Native delivery remains NOT_DERIVED.'),
1079:('- **Does NOT show:**','- **Does NOT show:** verified original-byte provenance, a historical execution, recovery of a missing producer, any premise moving from SUPPLIED to DERIVED, or a physical result. scientific_breakthrough stays false. Native delivery remains NOT_DERIVED. Not claimed.'),
1080:('- **Sources:**','- **Sources:** independently checked public pull-request merge metadata only: '+pr_links+'. Pull requests #106 and #144 through #152 are merged into the research branch, not into WetLabEngine main. Other supporting details are withheld.')
})
# Preserve IDs, clocks, roles, location, channel type, and non-evidence classification.
p=root/'comms/bot_comms.jsonl'; lines=p.read_text().splitlines(keepends=True)
rows={
12:('2026-10-24-cycle-daily','Historical coordination entry retained; supporting details withheld.',[]),
20:('2026-10-30-heartbeats','Wiki PR #6 was merged into wiki main; historical coordination details withheld.',[wiki_pr(6)]),
21:('2026-10-30-bot-comms-page','Wiki PR #7 was merged into wiki main; historical coordination details withheld.',[wiki_pr(7)]),
58:('2026-10-30-merges-authorized','Wiki PRs #6 and #7 were merged into wiki main; historical coordination details withheld.',[wiki_pr(7),wiki_pr(6)]),
74:('2026-11-08-orchestration','Historical coordination entry retained; supporting details withheld.',[]),
89:('2026-11-12-runlog-t423','Historical run-log checkpoint retained; supporting details requiring provenance verification withheld.',[]),
95:('2026-11-17-runlog-research-merges-e7e01bab','Public pull-request metadata records ten merges into the research branch, not WetLabEngine main; other supporting details withheld.',[research_pr(n) for n in [106,*range(144,153)]])
}
for n,(id_,summary,refs) in rows.items():
    x=json.loads(lines[n-1]); assert x['id']==id_
    x.update(summary=summary,refs=refs,source='Public GitHub pull-request merge metadata; other supporting details withheld.' if refs else 'Historical record; supporting source details withheld.',does_not_show='Coordination record only. Not a physical result or a claim upgrade. Not evidence of native delivery.')
    lines[n-1]=json.dumps(x,ensure_ascii=False)+'\n'
p.write_text(''.join(lines))
# Remove fields traceable only to the unverified historical note.
p=root/'progress/source_revision.json'; original=p.read_text(); x=json.loads(original)
q=x['q189_local_note']; q['premise_map_sha256']=None; q['note']='Historical premise-map entry only; supporting details withheld pending public repository provenance.'
x['pr_111']['roles']['6941803247']='Historical source-availability correction; non-repository supporting details withheld.'
p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
# The feed schema and no-link presentation must not imply unverified private material
# is eligible to publish just because it has been summarized.
p=root/'scripts/build_bot_comms.py'; s=p.read_text()
assert 'private messages are summarized, never quoted' in s
s=s.replace('plain-language summary; private messages are summarized, never quoted','plain-language summary; supporting details lacking established publication provenance are withheld')
s=s.replace("or 'private, summarized'","or 'supporting details withheld or no public link recorded'")
p.write_text(s)

p=root/'scripts/public_provenance_guard.py'; p.parent.mkdir(parents=True,exist_ok=True); p.write_text('"""Mechanical screening only; this cannot certify provenance or authorize publication."""\nimport json, re, subprocess, sys\nfrom pathlib import Path\nPATTERNS={\n \'opaque workspace identifier\':re.compile(rb\'libfile_[A-Za-z0-9_-]{20,}\'),\n \'private workspace link\':re.compile(rb\'https://chatgpt\\.com/(?:library|spaces?|c/)[^\\s"<>]*\'),\n}\nWITHHELD_IDS={\n \'2026-10-24-cycle-daily\',\'2026-10-30-heartbeats\',\'2026-10-30-bot-comms-page\',\n \'2026-10-30-merges-authorized\',\'2026-11-08-orchestration\',\'2026-11-12-runlog-t423\',\n \'2026-11-17-runlog-research-merges-e7e01bab\',\n}\ndef screen_bytes(data):\n    return [label for label,p in PATTERNS.items() if p.search(data)]\ndef check(root):\n    root=Path(root)\n    tracked=subprocess.check_output([\'git\',\'-C\',str(root),\'ls-files\',\'-z\']).decode().strip(\'\\0\').split(\'\\0\')\n    # Include generated site output when available, as well as tracked source.\n    paths=[root/p for p in tracked if (root/p).is_file()]+list((root/\'site\').rglob(\'*\'))\n    issues=[]\n    for p in paths:\n        if p.is_file():\n            for label in screen_bytes(p.read_bytes()):\n                issues.append(f\'{p.relative_to(root)}: {label}\')\n    rows=[json.loads(l) for l in (root/\'comms/bot_comms.jsonl\').read_text().splitlines() if l]\n    found={x[\'id\']:x for x in rows if x[\'id\'] in WITHHELD_IDS}\n    if set(found)!=WITHHELD_IDS: issues.append(\'historical record identity mismatch\')\n    for id_,row in found.items():\n        if \'withheld\' not in row[\'source\'].lower(): issues.append(f\'{id_}: missing withholding boundary\')\n        if any(not re.fullmatch(r\'https://github\\.com/(?:proteinfolding-grokbot/retained-atlas|proteinfoldingengine/WetLabEngine)/pull/\\d+\', u) for u in row[\'refs\']):\n            issues.append(f\'{id_}: non-metadata source link\')\n    q=json.loads((root/\'progress/source_revision.json\').read_text())[\'q189_local_note\']\n    if q.get(\'premise_map_sha256\') is not None: issues.append(\'historical note digest retained\')\n    return issues\nif __name__==\'__main__\':\n    issues=check(Path(\'.\'))\n    if issues:\n        print(\'\\n\'.join(issues)); sys.exit(1)\n    print(\'Provenance screening OK (mechanical checks only; independent clearance not implied)\')\n')

p=root/'tests/test_public_provenance_guard.py'; p.parent.mkdir(parents=True,exist_ok=True); p.write_text("import unittest\nfrom scripts.public_provenance_guard import screen_bytes\nclass GuardTests(unittest.TestCase):\n    def test_public_pr(self):\n        self.assertEqual(screen_bytes(b'https://github.com/example/project/pull/1'), [])\n    def test_identifier(self):\n        self.assertIn('opaque workspace identifier',screen_bytes(b'libfile_'+b'x'*25))\n    def test_workspace_link(self):\n        self.assertIn('private workspace link',screen_bytes(b'https://chatgpt.com/'+b'library?file_id=EXAMPLE'))\n    def test_neutral_boundary(self):\n        self.assertEqual(screen_bytes(b'Supporting details withheld; not a physical result.'),[])\nif __name__=='__main__':\n    unittest.main()\n")

# Validation receipt (local; no candidate corpus disclosed):
# {"aggregate_sha256": "a2df8e84306a041960bdd873ae720d377703d2cb7229ae91266018e9d52b3a80", "baseline_commit": "f6d59db10d53788e02893fc91c57e3c6baa5ca1c", "broken_links": 0, "candidate_tree": "0b1a5bee8edffe9e239dad7be8abde9c1b96e031", "changed_files": 29, "claim_guard": "PASS", "communications_ids": 121, "file_count": 443, "independent_exact_candidate_clearance": "PENDING", "internal_links": 56445, "ledger_claims": 111, "manifest_sha256": "e17d04ffc35d9c0f85c5c3eac0e5cb30d89091c8785696517edcfd4477a7b960", "progress_ids": 301, "protected_lines": 617, "provenance_screening": "PASS", "publication": "NOT_CLEARED", "replay_tree_matches": true, "strict_mkdocs": "PASS", "turning_points": 10}
# Replay dependencies: mkdocs==1.6.1 mkdocs-material==9.8.3 Markdown==3.11.4 beautifulsoup4==4.15.0 lxml==6.2.1
# Run from reconstructed checkout: python scripts/build_machine_files.py; git add -A; git write-tree.

