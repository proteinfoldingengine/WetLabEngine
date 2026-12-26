# Replaying the retrospective checks

Run inside this folder with Python 3.12 and a C++17 compiler (g++). No network or historical programs are required.

~~~sh
python verify40.py
python verify40.py --rerun
~~~

The [comparison](verify40.py) checks the tables before repeating each program and comparing its output byte for byte. Eight negative tests alter coverage, type, identity, ordering or counts. An early comparison used 10 for the small component-pair count. Direct enumeration gives 18 and that fixture was corrected. The initial coefficient comparison counted every vertex. The archived 226,488 corresponds to parents with a removal, while all vertices give 328,311 in the same domain. All three conventions are tabulated.

| Question | Direct method | Cross-check |
| --- | --- | --- |
| Which event receives an increase? | [Legal histories](count40.py) and [counts](count40.json) | [Reachability and dynamic path counts](intervals.cpp) |
| Which parent interactions survive? | [Endpoint census](profileaudit40.py) and [table](profileaudit40.json) | [All legal submasks, mixed differences, Möbius supports and additive reconstruction](intervals.cpp) |
| What does the component signature distinguish? | [Fixed interval reconstruction](split40.py) and [split records](split40.json) | [Independent projection and component counts](intervals.cpp) |
| Which equal-profile states connect? | [Indexed views and union-find](fiber40.py) and [counts](fiber40.json) | [Vertex supports and graph search](checkfiber40.py) and [signature and symmetry counts](checkfiber40.json) |

In [intervals.txt](intervals.txt) the first 17 fields match the columns of profileaudit40.json. The next two count endpoints with event-dependent attribution and multiple paths. The last four give the two collision excesses, intervals with a split and intervals retaining collisions, evaluated only for the original v16.32 domain. For this purpose the C++ program reads the local count via the affected children's masks, whose legal lifts were checked separately. Six-removal rows are additional four-vertex path controls. The coefficient census comparison is limited to zero through five removals.

The table comparisons cover all displayed numerical bins and selected witnesses. They do not claim identical enumerated record sets solely from agreeing counts. No new numbered scientific stage, original artifact revalidation or rerun of the entire inherited stack is claimed.
