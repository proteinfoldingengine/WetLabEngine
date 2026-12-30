"""Verify the manuscript history following the 183-to-188 comparison.
Use a Git checkout containing the cited revisions. Scope: identity and edits.
"""
from verify import LATER, ORIGINAL, manuscript, register

# Commit, expected manuscript blob, register size, changed rows, added rows.
HISTORY = [
    ('8cf9c5d653a2b08165e5b7d52fd858e6862fcbb6','e433fc987392c8177dc88e034a80bb9e549298f7',188,[69,104,186],[]),
    ('eb47c4200636738c05afd1fbfdfcd235c8f0d154','2793fa8238645f14da14cbbffe3f72d5b0e4be7f',188,[35,36,69,104],[]),
    ('e2fd1faf4656cb3498c77f334ebba721f0f78e44','810fbe952d1c60f171a4eec9fb93adbf2cf03728',189,[],[189]),
    ('b8b8c62dd73f10eb316d313ead5d812fcebf9f24','849dfd18b87fa8785688bf45d38201fc2253d4c5',189,[104,189],[]),
    ('2bba4bf44733f79e7b377134926c77d8f78c7f82','0f218aba0fe6f74cb624592d4f3c35360734ef2a',189,[104],[]),
    ('8558a89f9aa7c70442a755f90b00328873cf6c8f','5a77ddcbf37fbca53d7f9d3c9f7c2ba64fd51503',189,[],[]),
]

def origin(s):
    return s.split('### 1.2 ')[1].split('### 1.3 ')[0]

def compare():
    if not __debug__:
        raise RuntimeError('Assertions required')
    original = manuscript(ORIGINAL, 'c7e115bd0b978624d964ad746e5ee17d42fc3c4e')
    prev = manuscript(LATER, '5418ef556361eb802a9f859d47d627532c4880ee')
    assert origin(original) == origin(prev)
    rows = register(prev,188)
    for commit, blob, n, edited, added in HISTORY:
        s = manuscript(commit,blob)
        nxt = register(s,n)
        assert set(rows) <= set(nxt)
        assert [i for i in rows if nxt[i] != rows[i]] == edited
        assert sorted(set(nxt)-set(rows)) == added
        assert origin(original) == origin(s)
        print(commit[:8], 'entries',n,'edited',edited,'added',added)
        rows = nxt
    print('Section 1.2 identical to original 183-entry version throughout.')
    print('These are comparisons of versions, not new scientific reviews.')

if __name__=='__main__':
    compare()
