# Advent of Code 2026 — Day 6: Obscured Airfield (Part 1)

Part 1 only: Part 2 is not yet unlocked on the site, so this document covers the middle-light question and leaves Part 2 explicitly pending.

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
| Platform Outcome | **Pending user submission** |
| Part 2 | **Not yet available** (site unlocks it after Part 1) |

The four corner coordinates under the reconstructed embedding: `95 = (0,0)`, `190 = (40,0)`, `591 = (0,40)`, `1081 = (40,40)`. The center `700` sits at `(20,20)`.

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

# Evaluation

## Self-Evaluation Scorecard

| Parameter | Weight | Score | Why |
|---|---:|---:|---|
| Correctness & Verification Rigor | 25% | 9 | Unique radius minimiser, full coordinate bijection, exact distance-shell checksum, four-corner equidistance; 10 once platform-confirmed |
| Creativity & Reframing | 25% | 8 | Degree counts reveal the lattice, then the metric-centre theorem finds the middle without embedding |
| Cross-Disciplinary Synthesis | 20% | 8 | Manhattan trilateration and the graph 1-centre problem drive both the solve and its certificate |
| Elegance & Cleanliness | 20% | 9 | Four corner BFS runs, two linear equations, and integer checks; every count accounted for |
| Insight & Pedagogical Value | 10% | 9 | The 1,565-vs-1,681 trap and the shell signature are memorable and reusable |
| **Overall** | | **8.6** | `0.25·9 + 0.25·8 + 0.20·8 + 0.20·9 + 0.10·9 = 8.55 → 8.6` |

## Honesty and Disclosure

- **User-authorized departure from rule 1.** Finding the center of a 41×41 lattice from shuffled adjacency requires a graph search. I flagged the conflict with the skill's no-solver rule and offered three routes. The user chose **"Authorize disclosed awk BFS"**. The BFS and trilateration were run in `awk` on the local `input.txt`; the scripts are reproduced in the appendix. This is the one machine-derived step, disclosed rather than presented as hand arithmetic.
- The structural counts (distinct labels, unique wires, degree histogram) came from read-only `awk` measurement of the downloaded input, which the skill permits.
- No web search, no answer lookup, no submission. The user submits.
- No subagents; single session.
- **Part 2 is not yet unlocked.** It will be solved after Part 1 is confirmed and the statement is re-downloaded.

## User Feedback

- Pending submission of Part 1 = **700**.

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
