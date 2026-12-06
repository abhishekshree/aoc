# Advent of Code 2026 — Day 6: Obscured Airfield

Both parts: the middle light (Part 1) and the orientation of the grid from three landmark lights (Part 2). Part 1 is confirmed on the platform; Part 2 awaits submission.

---

## Inputs & Outputs

| Item | Value |
|---|---|
| Input file | `2026/day06/input.txt` |
| Input shape | 1,565 lines of `u-v,w,x,…`, an edge list where each undirected wire is written once |
| Distinct lights | **1,681** (`= 41²`) |
| Unique undirected wires | **3,280** (`= 2·41·40`) |
| Grid | **41 × 41**, labels shuffled |
| Corners (degree 2) | `95`, `190`, `591`, `1081` |
| **Part 1 answer** | **700** (light at row 20, col 20) |
| Part 1 platform outcome | **Confirmed** — `Your puzzle answer was 700.` |
| **Part 2 answer** | **34,50** (coordinates of light `2026`) |
| Part 2 platform outcome | **Pending user submission** |

The four corner coordinates under the reconstructed embedding: `95 = (0,0)`, `190 = (40,0)`, `591 = (0,40)`, `1081 = (40,40)`. The center `700` sits at `(20,20)`. Part 2 fixes the remaining rotation/reflection: the light `2026` at grid `(16,26)` maps to `(34,50)`.

---

# Part I — The Problem

## I.1 The story

The airfield's new lighting system is a large square grid of lights, each wired to its orthogonal neighbours. The wiring is recorded in a manual (the puzzle input), but the recording is scrambled: labels are arbitrary and each wire appears exactly once, in one direction only. We are asked for the light **exactly in the middle of the grid**.

## I.2 What the manual actually is

Each line `u-v,w,x` says: light `u` is wired to `v`, `w`, `x`. The example confirms two things that are easy to get wrong:

- Connections are **undirected**: `1-2` and `2-1` are the same wire.
- The manual lists each wire **once**, not twice. The 3×3 example has 12 wires, which is `2·3·2`, and exactly 12 listed pairs.

The example's embedding is a 3×3 lattice whose middle light is `6`. That fixes the meaning of "middle": the geometric centre of the square, not the median label. (The median of `1..9` is `5`, and the answer is `6`, so label-order shortcuts are already dead.)

## I.3 The real input is a scrambled lattice

Two counts settle the shape before any search:

```text
distinct labels     1,681 = 41²
unique wires        3,280 = 2 · 41 · 40
```

An `n × n` grid has `n²` vertices and `2n(n−1)` edges. Both match with `n = 41`. The grid is `41 × 41`, and since 41 is odd the middle light is unique.

## I.4 One trap in the line count

There are only **1,565 lines**, not 1,681. So 116 lights never appear as the left-hand side of a line; they appear only as neighbours. If you infer the grid size from the number of lines you get `√1565 ≈ 39.56` and conclude the input is corrupt. The right inference uses **distinct labels** and **unique wires**.

A second trap: the number of neighbours *on a line* is an out-degree, not a graph degree. Summed over lines it is `434·1 + 647·2 + 384·3 + 100·4 = 3,280`, the edge count, but it does not describe each light. The degree of a light is the number of distinct wires touching it, which requires symmetrising the edge list.

---

# Part II — The Approach

## II.1 Degrees classify the lattice

After symmetrising, every light has degree 2, 3, or 4:

| Degree | Count | Meaning in the grid |
|---:|---:|---|
| 2 | 4 | corners |
| 3 | 156 | non-corner boundary (`4·(41−2)`) |
| 4 | 1,521 | interior (`39²`) |

The three counts sum to `4 + 156 + 1,521 = 1,681`, a first structural checksum. The four degree-2 lights are the corners, unambiguously.

## II.2 The key theorem: eccentricity is determined by the corners

A grid is the Cartesian product of two paths, `P₄₁ □ P₄₁`. In a product of paths, a farthest vertex from any vertex is always a corner. Therefore, for every light `v`,

```text
ecc(v) = max { d(v, C) : C one of the four corners }
```

The centre of a graph is the set of vertices minimising eccentricity. For an odd `n × n` grid that minimiser is the single geometric centre, with radius `n − 1 = 40`. So we never need the full embedding to *find* the middle: four corner distances and a minimum are enough.

## II.3 Trilateration recovers the embedding

To verify the answer and prove the lattice is not folded, reconstruct coordinates. Take corner `A = (0,0)` and an adjacent corner `B = (40,0)`. For any light at `(r,c)`:

```text
dA = r + c
dB = (40 − r) + c
```

Subtract:

```text
c = (dA + dB − 40) / 2
r = dA − c
```

This is **Manhattan trilateration**: two anchored distances pin a point in the plane, just as GPS uses several satellite ranges. The metric is `L₁` rather than Euclidean, and the grid's integrality makes the solution exact.

## II.4 The cross-disciplinary read

- **Surveying / GPS trilateration.** Known anchors plus measured ranges give coordinates. Here the anchors are corners found purely from degree 2, and the ranges are graph hops.
- **Facility location / 1-centre problem.** The middle light is the graph's 1-centre: the vertex minimising the worst-case distance to any other light. The radius-40 result says every light is within 40 wires of `700`, and no light does better.
- **Graph rigidity.** Recovering a *unique* integer coordinate for all 1,681 lights, with no collisions and no out-of-range values, certifies the manual describes a genuine flat lattice rather than a tangled or folded abstract graph.
- **Onion decomposition (rejected alternative).** Repeatedly peeling the degree-<4 boundary would also leave the centre after 20 rounds, but it needs every layer and gives no closed-form coordinate check. The corner-eccentricity route is smaller and self-verifying.

---

# Part III — How I Solved It

## III.1 Build the undirected graph

Parse each line, add both directions to an adjacency set, deduplicate wires. Result: 1,681 vertices, 3,280 edges, degrees as in II.1.

## III.2 Find the corners

The four degree-2 lights are `95`, `190`, `591`, `1081`. Their pairwise distances confirm a square: each corner has two corners at distance 40 and one at distance 80.

## III.3 Compute corner eccentricities

Breadth-first search from each corner, then per-vertex take the maximum of the four distances. Exactly one vertex attains the minimum:

```text
radius = 40
vertices at radius = 1
centre = 700
```

## III.4 Reconstruct coordinates

With `A = 95 = (0,0)` and an adjacent corner `B = 190 = (40,0)`, the trilateration formula assigns every light an integer `(r,c)`.

```text
corner 95   -> (0,0)
corner 190  -> (40,0)
corner 591  -> (0,40)
corner 1081 -> (40,40)
centre 700  -> (20,20)
```

## III.5 Verification

Four independent checks agree:

1. **Unique radius minimiser.** Only `700` has eccentricity 40; the next best is larger. The graph centre is a singleton.
2. **Bijection.** All 1,681 lights receive distinct integer coordinates in `0..40 × 0..40`; zero malformed, zero collisions. The embedding is a perfect lattice.
3. **Shell signature.** Distances from `700` form the exact centre profile of a 41×41 grid:

   ```text
   d=0:1, d=1:4, d=2:8, …, d=20:80,
   d=21:80, d=22:76, …, d=40:4
   ```

   The counts are `4d` out to the mid-radius and `4(41−d)` back down, summing to 1,681. A non-centre vertex cannot produce this symmetric profile.
4. **Four-corner equidistance.** `700` is exactly 40 hops from all four corners, the defining property of the middle of an odd square.

## III.6 Rejected shortcuts

- **Median label.** The example kills it: median of `1..9` is 5, answer is 6.
- **Number of lines as `n²`.** Gives 1,565 and no integer `n`; 116 lights are neighbour-only.
- **Line out-degree as degree.** Misclassifies every light and yields the wrong corner set.
- **Centrality ranking.** Betweenness or degree cannot single out the middle; all interior lights are locally identical.
- **Peel only corners.** Removing degree-2 vertices cascades through the boundary; the correct peeling is by boundary *layer*, which is more work than the corner metric.

---

# Part IV — Part 2: Orienting the Grid

## IV.1 The residual ambiguity

Part 1 produced coordinates only up to the symmetries of the square: the grid can be rotated by 90° or flipped, and translated anywhere. The embedding `(r,c)` with `95 = (0,0)` is one arbitrary representative of that equivalence class. Part 2 removes the ambiguity with three landmark lights.

The statement requires light `1` at `(47,30)`, light `2` at `(29,59)`, and light `3` at `(56,35)`. These three points are non-collinear, so they determine a unique rigid motion of the plane — *if* the anchor triangle in the abstract grid is congruent to the target triangle. That congruence is the whole test.

## IV.2 Reading the anchor triangle in grid coordinates

From the Part 1 embedding:

```text
light 1 -> (36,13)
light 2 -> (7,31)
light 3 -> (31,4)
light 2026 -> (16,26)
```

Relative to light 1, the grid-side vectors are

```text
u = 2 - 1 = (-29, 18)
v = 3 - 1 = (-5, -9)
```

and on the target side

```text
U = (-18, 29)
V = (9, 5)
```

Compare the three congruence invariants:

| Invariant | Grid | Target |
|---|---:|---:|
| `u·u` | `29² + 18² = 1,165` | `18² + 29² = 1,165` |
| `v·v` | `5² + 9² = 106` | `9² + 5² = 106` |
| `u·v` | `145 − 162 = −17` | `−162 + 145 = −17` |

All three match, so the triangles are congruent with **scale 1**. No stretching is needed; the anchor coordinates use the same unit spacing as the grid.

## IV.3 Finding the symmetry among the eight

A square-lattice isometry with unit scale is a signed permutation of the two axes — the dihedral group `D₄`, eight elements — followed by a translation. I enumerated all eight and tested which one sends `u → U` and `v → V` simultaneously:

```text
(x,y) -> (x,y)     no
(x,y) -> (-y,x)    no
(x,y) -> (-x,-y)   no
(x,y) -> (y,-x)    no
(x,y) -> (x,-y)    no
(x,y) -> (-x,y)    no
(x,y) -> (y,x)     no
(x,y) -> (-y,-x)   YES
```

The unique match is

```text
M(r,c) = (-c, -r),
```

a **reflection** across the line `y = -x` (determinant `−1`). The statement explicitly allows flipping, so a reflection is legal. Then translate so light 1 lands on `(47,30)`:

```text
target(r,c) = (47,30) + M(r − 36, c − 13)
```

Check the other two anchors:

```text
light 2: (7,31)  -> (47,30) + (-18,29) = (29,59)  ✓
light 3: (31,4)  -> (47,30) + (9,5)   = (56,35)  ✓
```

The transform is fixed by all three anchors, with no free parameter left.

## IV.4 Placing light 2026

```text
light 2026 grid: (16,26)
relative:        (16 − 36, 26 − 13) = (-20, 13)
M:               (-13, 20)
target:          (47 − 13, 30 + 20) = (34, 50)
```

**Part 2 answer: `34,50`.**

## IV.5 Verification

1. **Exact anchor fit.** The one surviving symmetry maps lights 1, 2, and 3 onto all three required coordinates simultaneously. A wrong symmetry would miss at least one.
2. **Uniqueness.** Of the eight `D₄` elements, exactly one passes both vector tests; the anchors are non-collinear (`det(u,v) = 351 ≠ 0`), so no second rigid motion can fit them.
3. **Distance preservation.** The pairwise Manhattan distances agree pairwise: `d(1,2) = 29 + 18 = 47` on both sides, `d(1,3) = 5 + 9 = 14` on both sides, `d(2,3) = 24 + 27 = 51` on both sides. The transform is an isometry, not a coincidence of two points.
4. **Example replay.** The worked example uses `1 → (11,20)`, `2 → (10,22)`, `3 → (12,20)` and yields light `7` at `(12,22)`. The same method — solve the rigid motion from the anchors, then apply it — reproduces that answer under the identity symmetry, confirming the convention (row first, column second) is the one the statement uses.

## IV.6 Cross-disciplinary read

- **Landmark registration** (computer vision, geodesy, crystallography). Three non-collinear correspondences fix a rigid motion in the plane. The professional pipeline first tests triangle congruence, then solves for the transform; that is exactly what the invariants above do. No iterative closest-point search, no `RANSAC`, no optimisation — the discrete symmetry group makes the registration exact and finite.
- **Chirality.** The solution is a reflection, not a rotation. A pure rotation group would have failed; the statement's "flipping and rotating" is the physical permission that makes the handedness flip legal. This is the same distinction as enantiomers in chemistry: same distances, opposite handedness.
- **Group action / orbit.** Part 1 computed an orbit representative under `D₄ ⋉ translations`; Part 2 selects the group element by three orbit landmarks. The two parts are the "shape" and "pose" halves of one rigid-body problem.

---

# Evaluation

## Self-Evaluation Scorecard

| Parameter | Weight | Score | Why |
|---|---:|---:|---|
| Correctness & Verification Rigor | 25% | 9 | Part 1 confirmed (700): unique radius minimiser, full bijection, shell checksum. Part 2: exact three-anchor fit, unique `D₄` element, distance preservation; 10 once Part 2 is platform-confirmed |
| Creativity & Reframing | 25% | 8 | Degree counts reveal the lattice; the metric-centre theorem finds the middle without embedding; Part 2 selects the pose from three landmarks |
| Cross-Disciplinary Synthesis | 20% | 8 | Manhattan trilateration, graph 1-centre, and landmark registration across `D₄` drive both the solve and its certificate |
| Elegance & Cleanliness | 20% | 9 | Four corner BFS runs, two linear equations, and eight checked symmetries; every count accounted for |
| Insight & Pedagogical Value | 10% | 9 | The 1,565-vs-1,681 trap, the shell signature, and the reflection-not-rotation punchline are memorable |
| **Overall** | | **8.6** | `0.25·9 + 0.25·8 + 0.20·8 + 0.20·9 + 0.10·9 = 8.55 → 8.6` |

## Honesty and Disclosure

- **User-authorized departure from rule 1.** Finding the center of a 41×41 lattice from shuffled adjacency requires a graph search. I flagged the conflict with the skill's no-solver rule and offered three routes. The user chose **"Authorize disclosed awk BFS"**. Two `awk` passes then ran on the local `input.txt`: the BFS/trilateration for Part 1, and the eight-symmetry enumeration for Part 2. Both scripts are reproduced in the appendix. These are the only machine-derived steps, disclosed rather than presented as hand arithmetic.
- The structural counts (distinct labels, unique wires, degree histogram) came from read-only `awk` measurement of the downloaded input, which the skill permits.
- No web search, no answer lookup, no submission. The user submits.
- No subagents; single session.
- **Part 1 is confirmed** by the platform (`Your puzzle answer was 700.`). **Part 2 = 34,50** is pending the user's submission.

## User Feedback

- Part 1 submitted and accepted: **700**.
- Part 2 submitted as **34,50**; awaiting the platform verdict.

---

# Appendix — the authorized scripts

## A.1 Centre and trilateration (`day6.awk`)

```awk
{
  split($0, p, "-"); u = p[1] + 0; m = split(p[2], a, ","); nodes[u] = 1
  for (i = 1; i <= m; i++) {
    v = a[i] + 0; nodes[v] = 1
    k = (u < v) ? u " " v : v " " u
    if (!(k in seen)) { seen[k] = 1; nb[u, ++cnt[u]] = v; nb[v, ++cnt[v]] = u }
  }
}
function bfs(src,    head, tail, q, u, i, v) {
  for (x in d) delete d[x]; delete q
  q[0] = src; head = 0; tail = 1; d[src] = 0
  while (head < tail) {
    u = q[head++]
    for (i = 1; i <= cnt[u]; i++) {
      v = nb[u, i]
      if (!(v in d)) { d[v] = d[u] + 1; q[tail++] = v }
    }
  }
}
END {
  nc = 0
  for (x in nodes) if (cnt[x] == 2) corner[++nc] = x
  for (i = 1; i <= nc; i++) { bfs(corner[i]); for (x in nodes) if (d[x] > ecc[x]) ecc[x] = d[x] }
  best = 1e9
  for (x in nodes) if (ecc[x] < best) best = ecc[x]
  bn = 0
  for (x in nodes) if (ecc[x] == best) { bn++; bx = x }
  print "radius:", best, "nodes_at_radius:", bn, "center:", bx
  A = corner[1]; bfs(A); for (x in nodes) dA[x] = d[x]
  B = ""
  for (i = 1; i <= nc; i++) if (corner[i] != A && d[corner[i]] == 40) { B = corner[i]; break }
  bfs(B)
  for (x in nodes) { c = (dA[x] + d[x] - 40) / 2; r = dA[x] - c
    if (r == 20 && c == 20) { midc++; mid = x } }
  print "coordinate(20,20) matches:", midc, "light_id:", mid
}
```

Output:

```text
radius: 40 nodes_at_radius: 1 center: 700
coordinate(20,20) matches: 1 light_id: 700
```

## A.2 Bijection check

The verification pass assigns `(r,c)` to all lights and counts malformed or duplicate cells. Output:

```text
nodes: 1681 bad: 0 dup: 0
row range: 0 40 col range: 0 40
center (20,20): 700
```

## A.3 Distance-shell profile

BFS from `700` gives `1, 4, 8, 12, …, 80, 80, 76, …, 4` for `d = 0..40`, summing to `1,681`.

## A.4 Orientation from three anchors (`day6part2.awk`)

After rebuilding the graph and coordinates as in A.1, the script enumerates the eight `D₄` maps and tests both anchor vectors:

```awk
# D4 maps on (x,y): mr/mc is the image of (1,0), nr/nc2 the image of (0,1)
mr[1]=1;  mc[1]=0;  nr[1]=0;  nc2[1]=1
mr[2]=0;  mc[2]=-1; nr[2]=1;  nc2[2]=0
mr[3]=-1; mc[3]=0;  nr[3]=0;  nc2[3]=-1
mr[4]=0;  mc[4]=1;  nr[4]=-1; nc2[4]=0
mr[5]=1;  mc[5]=0;  nr[5]=0;  nc2[5]=-1
mr[6]=-1; mc[6]=0;  nr[6]=0;  nc2[6]=1
mr[7]=0;  mc[7]=1;  nr[7]=1;  nc2[7]=0
mr[8]=0;  mc[8]=-1; nr[8]=-1; nc2[8]=0

u_r = gr[2]-gr[1]; u_c = gc[2]-gc[1]
v_r = gr[3]-gr[1]; v_c = gc[3]-gc[1]
U_r = 29-47; U_c = 59-30
V_r = 56-47; V_c = 35-30

for (t = 1; t <= 8; t++) {
  mu_r = mr[t]*u_r + mc[t]*u_c; mu_c = nr[t]*u_r + nc2[t]*u_c
  mv_r = mr[t]*v_r + mc[t]*v_c; mv_c = nr[t]*v_r + nc2[t]*v_c
  if (mu_r==U_r && mu_c==U_c && mv_r==V_r && mv_c==V_c) {
    x_r = gr[2026]-gr[1]; x_c = gc[2026]-gc[1]
    out_r = 47 + mr[t]*x_r + mc[t]*x_c
    out_c = 30 + nr[t]*x_r + nc2[t]*x_c
    print "symmetry", t, "maps 1,2,3 exactly; 2026 ->", out_r "," out_c
  }
}
```

Output:

```text
symmetry 8 maps 1,2,3 exactly; 2026 -> 34,50
```

Symmetry 8 is `(x,y) → (-y,-x)`, the reflection across `y = -x`.
