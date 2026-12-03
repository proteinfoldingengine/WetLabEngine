import numpy as np
from carrier_succession import *

T = 1e-10


def test_d5_leaves_qutrit_then_exhausts():
    h0, h1 = holonomy(5,0), holonomy(5,1)
    assert commutant_dim([h0]) == 11 and profile(5,1) == {"active":3,"scalars":2,"algebra":11,"center":3}
    assert np.linalg.norm(h0@h1-h1@h0) < T
    assert commutant_dim([h0,h1]) == 5 and profile(5,2)["active"] == 1


def test_next_cycle_is_sharp_and_accessible():
    h0 = holonomy(7,0)
    for p in triad(7,1):
        assert np.linalg.norm(p@p-p) < T and abs(np.trace(p).real-6) < T
        assert np.linalg.norm(h0@p-p@h0) < T


def test_d7_exact_profile():
    hs = [holonomy(7,j) for j in range(3)]
    assert [commutant_dim(hs[:j]) for j in (1,2,3)] == [27,13,7]
    assert [profile(7,j)["active"] for j in (1,2,3)] == [5,3,1]
    assert [profile(7,j)["center"] for j in (1,2,3)] == [3,5,7]


def test_residual_joint_one_eigenspace():
    r = residual(7,2)
    for h in [holonomy(7,0),holonomy(7,1)]:
        assert np.linalg.norm(h@r-r) < T and np.linalg.norm(r@h-r) < T
    assert abs(np.trace(r).real-3) < T


def test_exact_continuation_weights():
    q, Q = continuation_weights(7)
    assert np.allclose(q,[2/3,1/2,0],atol=T)
    assert np.allclose(Q,[2/3,1/3,0],atol=T)


def test_pinching_does_not_populate_empty_carrier():
    e = np.eye(5); rho = proj(e[:,1]); r = residual(5,1); h = holonomy(5,0)
    assert abs(np.trace(r@rho)) < T and abs(np.trace(r@pinch(h,rho))) < T


def test_dimension_budget():
    assert [max_closures(d) for d in (3,5,7)] == [1,2,3]
    assert min_dimension(2,True) == 7 and min_dimension(3,False) == 7
