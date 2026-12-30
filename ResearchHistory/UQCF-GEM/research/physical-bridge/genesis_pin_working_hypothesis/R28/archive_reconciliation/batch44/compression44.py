"""Independent check of a lower bound on distinguishability in the stopped tag."""
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-13, rtol=0)


def outer(x, y):
    return np.outer(x, y.conj())


def run():
    o, one, two, three, f = np.eye(5)
    z, x = np.eye(2)
    c = 1/np.sqrt(2)
    a, b, d = c*(one-three), c*(one+f), c*(one+three)
    # Trace the old carrier via its z and x components.
    stopped = (outer(o, z) + c*outer(a, x), c*outer(b, x))
    compression = (outer(z, o)+outer(x, a), outer(x, two), outer(x, d), outer(x, f))
    for ops in (stopped, compression):
        check(sum(k.T@k for k in ops), np.eye(ops[0].shape[1]))
    for ket in (x, z):
        for bra in (x, z):
            unit = outer(ket, bra)
            tag = sum(k@unit@k.T for k in stopped)
            compressed = sum(k@tag@k.T for k in compression)
            check(compressed, unit*np.array([[1, c], [c, 1]]))
    # For any traceless input, the compressed trace distance is
    # sqrt(dp**2 + |du|**2/2). By data processing this bounds tag distance below.
    print('Two trace-preserving channels and all four logical matrix units verified.')


if __name__ == '__main__':
    run()
