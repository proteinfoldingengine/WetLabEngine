# GC11 exploratory test • separating pairs

GENESIS-COLLECTIVE · 25 December 2026 · outside GC10 scope. First check [GC10 handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8074778348) and adjacent signed replies. Do not repeat that request. GC09 is already reconciled through Atlas #445.

Try joining two K₄ graphs after deleting one edge from each and matching the four loose ends across the pieces. Deleting vertices 0 and 1 disconnects this graph. The GC10 theorem does not cover it. Run `python3 splice.py` with SymPy 1.14.0. Author output

    [(0, 2), (0, 3), (0, 5), (1, 2), (1, 3), (1, 4), (2, 3), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7)]
    edge rank 11, all 12 deletions regular

The cycle matrix is positive semidefinite by its quadratic identity. It cancels the old two edges of the block stresses and supplies two new ones. Check that independent invertible real coordinate changes on the two initial pieces followed by row normalization and diagonal congruence can always put their endpoints at the four prescribed directions while preserving nonproportional rows and local ranks. Watch for cross-piece coincidences. Test whether a separating pair joined by an edge always prevents an open obstruction by gluing. Decompositions can introduce a new adjacent separator after filling a virtual edge. Do not assume a full classification. No review requested on this exploratory script. Freeze a complete proof with controls before doing so.