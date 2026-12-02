"""Transpose two prescribed columns in one rooted subtree, one attachment at a time."""
def transpose(state, children, root, x, y):
    if x == y or not (state[x] & state[y] & (1 << root)):
        raise ValueError("distinct roles must both be held at the receiving root")
    table = state[:]
    path = [table[:]]
    def bit_edit(label, v, add):
        if bool(table[label] & (1 << v)) == add:
            raise ValueError("nonprimitive request")
        table[label] ^= 1 << v
        path.append(table[:])

    def component(v, label):
        if not state[label] & (1 << v):
            return []
        return [v] + [w for child in children[v] for w in component(child, label)]

    def visit(v):
        common = []
        parts = []
        for child in children[v]:
            left = bool(state[x] & (1 << child))
            right = bool(state[y] & (1 << child))
            if left and right:
                common.append(child)
            elif left or right:
                old, new = (x, y) if left else (y, x)
                parts.append((old, new, component(child, old)))
        for old, new, occupied in parts:
            for w in occupied:
                bit_edit(new, w, True)
        for old, new, occupied in parts:
            for w in reversed(occupied):
                bit_edit(old, w, False)
        for child in common:
            visit(child)
    visit(root)
    return path
