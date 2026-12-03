"""Trace the first ternary anchor in physical coordinates and replay presentation controls."""
import json
import sys
from collections import Counter
from itertools import combinations

from common import cases, producer, verifier
from slot import chain, physical


class FirstAnchor(BaseException):
    """Stop after the stock selector has chosen the anchor and before its child loop acts."""


def eligible(ch, par, ranks, start):
    frontier = []
    below_middle = set()
    for v, children in ch.items():
        if v in par and par[v] in below_middle:
            below_middle.add(v)
            continue
        if len(children) == 3 and ranks[v] == 2:
            below_middle.add(v)
            triples = [(v, a, b, j) for a, b in combinations(children, 2)
                       for j, mask in enumerate(start) if mask >> a & mask >> b & 1]
            assert triples
            frontier.extend(triples)
    return frontier


def representation(ch, ranks, route=(), priority_pair=()):
    target_first = {parent: child for parent, child in zip(route, route[1:])}
    physical_ids, profile = [], []

    def build(v):
        physical_ids.append(v)
        children = ch[v]
        if not children:
            return ()
        profile.append(ranks[v])
        selected = list(priority_pair) if route and v == route[-1] else []
        if v in target_first:
            selected = [target_first[v]]
        return tuple(build(c) for c in selected + [c for c in children if c not in selected])

    tree = build(0)
    return tree, profile, physical_ids


def first_read(start, rep, palette=None):
    tree, profile, physical_ids = rep
    raw = [sum((mask >> old & 1) << new for new, old in enumerate(physical_ids)) for mask in start]
    physical_table = start[:]
    edits, reads, chosen = [], [], []
    previous = sys.getprofile()

    def observe(frame, event, value):
        if event != 'return' or frame.f_code.co_filename != producer.__file__:
            return
        name = frame.f_code.co_name
        if name not in ('support', 'change', 'replace_role'):
            return
        stack = chain(frame)
        if not stack:
            return
        local = frame.f_locals
        def coords(j, v):
            label, site = physical(stack, j, v)
            return label, physical_ids[site]
        def edit(j, v, add):
            label, site = coords(j, v)
            assert bool(physical_table[label] & (1 << site)) != add
            physical_table[label] ^= 1 << site
            edits.append((label, site, add))

        if name == 'change':
            edit(local['j'], local['c'], local['add'])
        elif name == 'replace_role':
            for v in local['used']:
                edit(local['y'], v, True)
            for v in reversed(local['used']):
                edit(local['x'], v, False)
        else:
            ctx = stack[0].f_locals
            if not ctx['middle']:
                return
            _, child = coords(0, local['c'])
            if ctx['anchor'] is None:
                labels = tuple(coords(i, local['c'])[0] for i in value)
                assert set(labels) == {j for j, mask in enumerate(start) if mask >> child & 1}
                reads.append((child, labels))
                return
            root = coords(0, 0)[1]
            a, b = (coords(0, ctx['children'][k])[1] for k in ctx['chosen'])
            label = coords(ctx['anchor'], 0)[0]
            chosen.extend((root, min(a,b), max(a,b), label))
            raise FirstAnchor()

    try:
        sys.setprofile(observe)
        producer.normalize(raw, tree, len(raw), profile, order=palette)
    except FirstAnchor:
        pass
    finally:
        sys.setprofile(previous)
    assert reads and chosen
    return tuple(chosen), reads, edits


def stock_check():
    counts = Counter()
    examples = {}
    gain_sizes = Counter()
    for num, case in enumerate(cases()):
        counts['cases'] += 1
        spec, start = case['spec'], case['start']
        tree = verifier.SHAPES[spec['tree']]
        ch, par, internal = verifier.cached_topology(tree)
        ranks = dict(zip(internal, spec['q']))
        possibilities = eligible(ch, par, ranks, start)
        if not possibilities:
            counts['no_middle_vertex'] += 1
            continue
        counts['has_anchor'] += 1
        counts['presentation_invariant_anchor'] += len(possibilities) == 1
        counts['multiple_accessible_anchor_triples'] += len(possibilities) > 1
        counts['multiple_topmost_vertices'] += len({t[0] for t in possibilities}) > 1
        selected, reads, prefix = first_read(start, representation(ch, ranks))
        assert selected == possibilities[0]
        table = start[:]
        grade = [[mask >> i & 1 for i in ch] for mask in start]
        assert table == case['path'][0]
        sent = []
        for i, (j, v, add) in enumerate(prefix, 1):
            table[j] ^= 1 << v
            assert table == case['path'][i]
            if not add:
                sent.append((j,v,par[v],grade[j][v]))
                grade[j][par[v]] += grade[j][v]
                grade[j][v] = 0
        descendants = {selected[0]}
        for v in ch:
            if par.get(v) in descendants:
                descendants.add(v)
        assert all(site not in descendants - {selected[0]} for _,site,_ in prefix)
        assert all(site not in descendants for _,site,add in prefix if not add)
        counts['cases_with_prior_edits'] += bool(prefix)
        counts['cases_with_prior_losses'] += bool(sent)
        counts['cases_with_prior_positive_transfer'] += any(item[-1] for item in sent)
        counts['prior_primitive_losses'] += len(sent)
        counts['prior_positive_transfers'] += sum(item[-1] > 0 for item in sent)
        def route(root):
            path = [root]
            while path[-1] in par:
                path.append(par[path[-1]])
            return list(reversed(path))
        def forced_gains(root):
            ancestors = route(root)[:-1]
            palette = {j for j, mask in enumerate(start) if mask & 1}
            required = set()
            for v, next_on_route in zip(ancestors, route(root)[1:]):
                if ranks[v] == 1:
                    required.update((j,c,True) for c in ch[v] for j in palette if not start[j] >> c & 1)
                else:
                    palette = {j for j, mask in enumerate(start) if mask >> next_on_route & 1}
            return required

        selected_root = selected[0]
        candidates = {t[0] for t in possibilities}
        always = set.intersection(*(forced_gains(t) for t in candidates))
        gain_sizes[len(always)] += 1
        counts['some_gain_mandatory_before_every_anchor'] += bool(always)
        counts['factual_anchor_has_mandatory_gains'] += bool(forced_gains(selected_root))
        counts['can_reach_an_anchor_without_any_edit'] += any(not forced_gains(t) for t in candidates)
        assert forced_gains(selected_root) <= set(prefix)
        root_gains = {(j,c,True) for j in range(len(start)) for c in ch[0] if not start[j] >> c & 1}
        if ranks[0] == 1 and len(root_gains) == 1:
            assert prefix[0] in root_gains and root_gains <= always
            counts['unique_first_root_gain_with_anchor'] += 1
            if 'unique_first_gain' not in examples:
                examples['unique_first_gain'] = dict(case=num, tree=spec['tree'], ranks=spec['q'],
                    start=start, anchor=selected, gain=prefix[0], other_required=sorted(always-root_gains))
        again, new_reads, new_prefix = first_read(start, representation(ch, ranks, route(selected_root)))
        assert again == selected and new_reads == reads and all(add for _,_,add in new_prefix)
        assert set(new_prefix) == forced_gains(selected_root) and len(new_prefix) == len(set(new_prefix))
        counts['same_anchor_identical_reads_loss_free'] += 1
        if any(item[-1] for item in sent):
            if 'prior_positive_transfer' not in examples:
                examples['prior_positive_transfer'] = dict(case=num, tree=spec['tree'], start=start, ranks=spec['q'],
                    anchor=selected, children_reads_in_order=reads, stock_edits=prefix, prior_transfers=sent,
                    new_edits=new_prefix)
        for root, a, b, label in possibilities:
            order = [label] + [j for j in range(len(start)) if j != label]
            alternative, _, edits = first_read(start, representation(ch, ranks, route(root), (a,b)), order)
            assert alternative == (root,a,b,label) and all(add for _,_,add in edits)
            assert set(edits) == forced_gains(root) and len(edits) == len(set(edits))
            counts['realized_triples_without_prior_loss'] += 1
    counts.setdefault('unique_first_root_gain_with_anchor',0)
    return dict(counts=counts, mandatory_gain_set_sizes=dict(sorted(gain_sizes.items())), examples=examples)


if __name__ == '__main__':
    print(json.dumps(stock_check(), indent=2, sort_keys=True))
