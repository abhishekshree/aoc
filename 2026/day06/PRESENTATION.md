---
marp: true
theme: default
paginate: true
backgroundColor: '#0b1120'
color: '#e2e8f0'
style: |
  section {
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    padding: 26px 40px;
    font-size: 22px;
    justify-content: flex-start;
    box-sizing: border-box;
  }
  h1, h2, h3 { color: #f8fafc; margin: 0 0 0.3em 0; line-height: 1.2; }
  h1 { font-size: 1.9em; color: #38bdf8; }
  h2 { font-size: 1.25em; border-bottom: 2px solid #1e293b; padding-bottom: 4px; }
  h3 { font-size: 1em; color: #7dd3fc; }
  p { margin: 0.35em 0; }
  ul, ol { margin: 0.25em 0; padding-left: 1.1em; }
  li { margin: 0.18em 0; }
  code {
    background: #1e293b; color: #7dd3fc;
    padding: 1px 5px; border-radius: 4px; font-size: 0.9em;
  }
  pre {
    background: #0f172a; border: 1px solid #334155;
    border-radius: 9px; font-size: 0.62em; line-height: 1.4;
    padding: 10px 14px; margin: 0.4em 0;
  }
  pre code { background: none; padding: 0; font-size: 1em; }
  table {
    font-size: 0.62em; width: 100%;
    border-collapse: collapse; margin: 0.4em 0;
  }
  th { background: #1e293b; color: #38bdf8; }
  td, th { border: 1px solid #334155; padding: 3px 8px; }
  section table tr { background-color: #0f172a !important; }
  section table th { background-color: #1e293b !important; color: #38bdf8 !important; }
  section table td { background-color: #0f172a !important; color: #e2e8f0 !important; }
  blockquote {
    border-left: 4px solid #fbbf24; background: #1e293b;
    padding: 8px 14px; border-radius: 6px;
    color: #fde68a; font-size: 0.85em; margin: 0.5em 0;
  }
  img { display: block; margin: 0.3em auto 0 auto; }
  strong { color: #f8fafc; }
  em { color: #fbbf24; font-style: normal; }
  section.lead h1 { color: #38bdf8; }
---

<!-- _class: lead -->

# Day 6 — Obscured Airfield

**Find the light exactly in the middle of a scrambled square grid**

```text
Part 1   middle light        700   confirmed
Part 2   light 2026 coords   34,50  pending submission
```

A 41×41 lattice hidden inside 1,565 lines of one-directional wires, then oriented from three landmark lights.

---

## Roadmap

| Part | Question | Tool |
|---|---|---|
| **I. The problem** | What is the manual, and what is "middle"? | — |
| **II. The approach** | How to find a centre without drawing the grid | graph metric, trilateration |
| **III. How I solved it** | Corners, eccentricities, coordinates, checks | — |
| **IV. Part 2** | Orient the grid from three landmark lights | `D₄` registration |

The answer is a single light ID. Getting it is a 1-centre problem.

---

# Part I — The problem

---

## The manual is an edge list

Each line: a light, a dash, and its neighbours.

```text
7-8          light 7 wired to 8
5-7,6,2      light 5 wired to 7, 6, 2
```

Two rules the example pins down:

- **Undirected**: `1-2` is the same wire as `2-1`.
- **Listed once**: each wire appears in one direction only.

The 3×3 example has 12 wires — exactly `2·3·2` — not 24.

---

## Example calibration

```text
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
```

The middle light is **6**.

Note: the median label of `1..9` is `5`. So "middle" is **geometric**, not label order. That one example kills the lazy shortcut.

---

## The real input is a 41×41 lattice

Two counts, before any search:

```text
distinct labels   1,681 = 41²
unique wires      3,280 = 2 · 41 · 40
```

An `n×n` grid has `n²` lights and `2n(n−1)` wires. Both equations match at `n = 41`.

The grid is **41 × 41**; 41 is odd, so the middle light is unique.

---

## Trap 1: only 1,565 lines

There are fewer lines than lights:

```text
lines            1,565
distinct lights  1,681
difference         116  lights appear only as neighbours
```

Inferring `n` from the line count gives `√1565 ≈ 39.56` — nonsense.

Use **distinct labels** and **unique wires**, not line count.

---

## Trap 2: line neighbours are not degrees

A light's degree is its number of distinct wires, so the list must be symmetrised.

```text
neighbours per line:  434·1 + 647·2 + 384·3 + 100·4 = 3,280   (edges, not degrees)
```

After symmetrising:

| Degree | Count | Role |
|---:|---:|---|
| 2 | 4 | corners |
| 3 | 156 | boundary |
| 4 | 1,521 | interior |

`4 + 156 + 1,521 = 1,681` ✓

---

# Part II — The approach

---

## Degrees find the anchors

The four degree-2 lights are the corners:

```text
95   190   591   1081
```

Everything else follows from corner distances. No drawing, no layout solver.

---

## Key theorem: corners determine eccentricity

A grid is `P₄₁ □ P₄₁`. In a product of paths, a farthest vertex from any vertex is always a corner.

For every light `v`:

```text
ecc(v) = max distance from v to the four corners
```

The graph centre minimises eccentricity.

For an odd `41×41` grid the minimiser is the single geometric centre, with radius `41 − 1 = 40`.

---

## Trilateration recovers the whole grid

Take `A = (0,0)` and adjacent corner `B = (40,0)`. For a light at `(r,c)`:

```text
dA = r + c
dB = (40 − r) + c
```

Solve the 2×2 system:

```text
c = (dA + dB − 40) / 2
r = dA − c
```

Two anchored ranges pin every point — GPS in Manhattan metric.

---

## The same picture

![w:860](diagrams/center.svg)

Corners are found from degree 2; ranges are graph hops; the centre falls out as `(20,20)`.

---

## Cross-disciplinary read

- **GPS / surveying trilateration.** Anchors plus ranges give coordinates; here the metric is `L₁` and integrality makes it exact.
- **Facility location, 1-centre.** The middle light minimises worst-case distance: radius 40.
- **Graph rigidity.** A clean bijection over all 1,681 lights certifies the manual is a flat lattice, not a folded graph.
- **Onion peeling** would also work, but needs every layer and gives no coordinate certificate.

---

## Rejected shortcuts

| Shortcut | Why it fails |
|---|---|
| Median label | Example: median 5, answer 6 |
| `n² = lines` | 1,565 is not a square |
| Raw line degree | Misclassifies every light |
| Centrality ranking | All interior lights look locally identical |
| Peel degree-2 only | Cascades through the whole boundary |

---

# Part III — How I solved it

---

## Step 1–2: symmetrise, find corners

```text
1,681 vertices · 3,280 undirected edges
degree histogram: 4 × deg-2, 156 × deg-3, 1,521 × deg-4
corners: 95, 190, 591, 1081
```

Each corner has two corners at distance 40 and one at distance 80 — a square.

---

## Step 3: eccentricities

BFS from each corner; per light take the maximum of the four distances.

```text
radius              40
lights at radius     1
centre             700
```

A unique minimiser. That is the graph's middle.

---

## Step 4: reconstruct coordinates

```text
corner 95   -> (0,0)
corner 190  -> (40,0)
corner 591  -> (0,40)
corner 1081 -> (40,40)
centre 700  -> (20,20)
```

# The middle light is 700

Confirmed on the platform: `Your puzzle answer was 700.`

---

## Verification 1: full bijection

Every light gets a distinct integer cell:

```text
nodes: 1681   bad: 0   dup: 0
row range: 0 40   col range: 0 40
center (20,20): 700
```

No collisions, no out-of-range values — the embedding is a perfect 41×41 lattice.

---

## Verification 2: distance shells

Distances from `700`:

```text
d=0:1  d=1:4  d=2:8  ...  d=20:80
d=21:80  d=22:76  ...  d=40:4
```

Counts are `4d` out and `4(41−d)` back. Sum = **1,681**.

Only the true centre produces this symmetric shell profile.

---

## Verification 3: four-corner equidistance

```text
d(700, 95)   = 40
d(700, 190)  = 40
d(700, 591)  = 40
d(700, 1081) = 40
```

Exactly the defining property of the middle of an odd square.

Three independent certificates: unique radius, bijection, shell sum.

---

# Part IV — Part 2: orientation

---

## Part 2 asks for a pose, not a shape

Part 1 found coordinates only up to rotation, reflection, and translation.

Part 2 pins the pose with three landmarks:

```text
light 1  ->  (47,30)
light 2  ->  (29,59)
light 3  ->  (56,35)
```

Three non-collinear points fix a rigid motion — if the triangles are congruent.

---

## The anchor triangle in grid coordinates

| Light | Grid `(r,c)` | Target `(x,y)` |
|---:|---|---|
| 1 | `(36,13)` | `(47,30)` |
| 2 | `(7,31)` | `(29,59)` |
| 3 | `(31,4)` | `(56,35)` |
| 2026 | `(16,26)` | **?** |

Relative to light 1:

```text
grid   u = (-29, 18)    v = (-5, -9)
target U = (-18, 29)    V = ( 9,  5)
```

---

## Congruence before search

| Invariant | Grid | Target |
|---|---:|---:|
| `u·u` | 1,165 | 1,165 |
| `v·v` | 106 | 106 |
| `u·v` | −17 | −17 |

All three match → congruent, **scale 1**. No stretching.

The anchors are non-collinear: `det(u,v) = 351 ≠ 0`, so at most one rigid motion fits.

---

## Eight symmetries, one survivor

A unit-scale square-lattice isometry is a signed permutation of the axes — the eight elements of `D₄` — plus a translation.

```text
(x,y) -> (x,y)     x
(x,y) -> (-y,x)    x
(x,y) -> (-x,-y)   x
(x,y) -> (y,-x)    x
(x,y) -> (x,-y)    x
(x,y) -> (-x,y)    x
(x,y) -> (y,x)     x
(x,y) -> (-y,-x)   MATCH
```

The winner is a **reflection** across `y = -x` (`det = −1`). Flipping is allowed.

---

## Apply the transform to light 2026

```text
target(r,c) = (47,30) + M(r − 36, c − 13)
M(x,y)      = (-y, -x)
```

```text
2026 at (16,26)
relative      (-20, 13)
M             (-13, 20)
target        (34, 50)
```

# Part 2 answer: 34,50

Pending platform confirmation.

---

## Verification

- **Exact fit:** one symmetry sends 1, 2, 3 onto all three required points.
- **Unique:** exactly one of eight passes; non-collinear anchors forbid a second.
- **Isometry:** pairwise `L₁` distances `47`, `14`, `51` agree on both sides.
- **Example replay:** the same method reproduces the worked example's light `7 → (12,22)`.

Four checks, no free parameters.

---

## Cross-disciplinary: landmark registration

- **Computer vision / geodesy / crystallography.** Three correspondences fix a rigid motion; test congruence first, then solve exactly.
- **Chirality.** The answer is a reflection, not a rotation — same distances, opposite handedness, like enantiomers.
- **Group action.** Part 1 picks an orbit representative under `D₄ ⋉ translations`; Part 2 selects the group element. Shape, then pose.

---

## Honesty and disclosure

- **User-authorized solver.** A graph search is unavoidable here. I flagged the skill's no-solver rule; the user chose **"Authorize disclosed awk BFS"**.
- Two `awk` passes ran on the local `input.txt`: BFS/trilateration for Part 1, eight-symmetry registration for Part 2. Scripts are in `SOLUTION.md`.
- Structural counts came from permitted read-only measurement.
- No web search, no answer lookup, no submission. **You** submit.
- Part 1 confirmed as **700**; Part 2 **34,50** pending.

---

## Self-evaluation

| Parameter | Weight | Score |
|---|---:|---:|
| Correctness & verification | 25% | 9 |
| Creativity & reframing | 25% | 8 |
| Cross-disciplinary synthesis | 20% | 8 |
| Elegance & cleanliness | 20% | 9 |
| Insight & pedagogical value | 10% | 9 |
| **Overall** | | **8.6** |

Correctness is 10 once Part 2 is confirmed; Part 1 already is.

---

## Takeaways

- **Count before you search.** `1681 = 41²` and `3280 = 2·41·40` give the shape for free.
- **Degrees give anchors.** The four corners are the only degree-2 lights.
- **Corners give eccentricity.** No full embedding needed to find a centre.
- **Trilateration gives a certificate.** Every light lands on a unique integer cell.
- **Symmetric shells are a fingerprint.** The distance profile from the centre is unmistakable.
- **Three landmarks fix the pose.** Test congruence, then try the eight symmetries; the reflection is the answer.

**Part 1: 700 (confirmed). Part 2: 34,50 (pending).**
