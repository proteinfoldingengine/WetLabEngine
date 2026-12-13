"""Compare complete source-indexed paths already stored in the star certificate."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

DEFAULT_CERT = (Path(__file__).resolve().parents[3] / 'demos/v16.43-star-fiber-classification'
                / 'evidence/science/scientific/CERTIFICATE.json.gz')


def compare(certificate):
    digest = hashlib.sha256(certificate).hexdigest()
    assert digest == 'f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    data = json.loads(gzip.decompress(certificate))
    counts, mismatches, pairs = [], [], {}
    for entry in data['entries']:
        m, k = entry['m'], entry['k']
        states = entry['graph']['states']
        records = entry['normalizations']
        assert len(records) == len(states) == (2**k-1)**m
        n_active = n_comparisons = 0
        for sid, rec in enumerate(records):
            assert rec['state'] == rec['path'][0] == sid
            path = rec['path']
            columns = states[sid]
            n_trim = sum((mask >> 1).bit_count() for mask in columns) - m
            n_active += int(n_trim > 0)
            for j in range(1, n_trim + 1):
                before, after = states[path[j-1]], states[path[j]]
                assert all(a & b == b for a,b in zip(before,after))
                assert sum((a ^ b).bit_count() for a,b in zip(before,after)) == 1
                other = records[path[j]]
                if other['state'] != path[j] or other['q'] != rec['q'] or other['path'] != path[j:]:
                    mismatches.append(dict(m=m,k=k,sid=sid,frame=j,quiet=path[j]))
                n_comparisons += 1
            if (m,k) == (4,4) and sid in (11165,11869):
                pairs[sid] = dict(active=path, quiet=records[path[1]]['path'])
        choices = 2**k - 1
        assert n_active == choices**m - k**m
        assert n_comparisons == m * (k * 2**(k-1) - choices) * choices**(m-1)
        counts.append(dict(m=m,k=k,inputs=len(states),active=n_active,comparisons=n_comparisons))
    return dict(certificate_sha256=digest, by_domain=counts, pairs=pairs,
                total={key:sum(row[key] for row in counts)
                       for key in ('inputs','active','comparisons')}, mismatches=mismatches)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path, default=DEFAULT_CERT)
    result = compare(parser.parse_args().certificate.read_bytes())
    print(json.dumps(result, sort_keys=True, indent=2))
    if result['mismatches']:
        raise SystemExit(1)
