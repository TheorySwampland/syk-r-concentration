# Critical Pfaffian route

Date: 2026-10-06. Lacia read the unit entry, input guide, and fixed conjecture in full. This investigation gives an even-dimensional covariant formulation, an invariant-degree restriction, and exact quintic and septic matching certificates. It does not prove a uniform endpoint bound or complete RC.

## Result

* For odd $M=\binom{3q}{q}$, the known Pfaffian scalar has an explicit differential-form expression and relative character. Invariant theory does not force it to vanish merely because its degree is odd: for every odd $q\geq5$, invariant degrees have gcd $3$.
* For even $M=2m$, the submaximal Pfaffians are encoded by one canonical vector covariant $F$ of degree $m-2$. The condition $F\not\equiv0$ is equivalent to generic endpoint radical dimension $2$. This formulation and its sign were independently checked by the subagent `invariant_test`.
* For $q=5$, a color-exhaustion sequence gives a $3002\times3002$ principal Pfaffian with one monomial coefficient exactly $-1$. Thus it proves generic $h^5=0$ at $N=15$ and nonvanishing of the scalar $\Psi$, without a matrix-rank computation. This is an alternative certificate for an endpoint already controlled by the upstream accepted strong fifteen-dimensional result.
* For $q=7$, a color-exhaustion sequence gives a $116278\times116278$ principal Pfaffian with one monomial coefficient exactly $+1$. Thus it proves generic $h^7=1$ at $N=21$ and nonvanishing of the vector covariant $F$.

The finite nonvanishing results are proved by the retained combinatorial certificates. Neither canonical nonvanishing statement is proved uniformly. The invariant-degree result concerns the available invariant ring, not the particular Pfaffian element of that ring.

## Prior overlap

The following relevant upstream files were read selectively after comparing filenames; their established derivations were not subjected to another full audit.

* [Endpoint Pfaffian rooted-tree reduction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-pfaffian-rooted-tree-reduction.md) already proves the one-root quotient, exact signed hypertree formula, root-ideal restriction, and failure of additive coordinate valuations.
* [Greedy color certificate](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-pfaffian-greedy-color-certificate.md) already proves that exhausting successive colors gives a unique Pfaffian monomial. Its finite example is cubic.
* [Endpoint invariant obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-invariant-representation-obstructions.md) rules out several highly symmetric witness families by their orthogonal isotypic components.
* [Endpoint resonance scope](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-resonance-literature-scope.md) already formulates the canonical alternating tensor as a PD3 resonance problem and excludes applying a theorem for a general trivector to this fixed trivector. Its $\mathfrak{sl}_4$ countermodel also shows that irreducibility and strong contraction-rank lower bounds do not force the desired small radical.

In particular, merely rediscovering the rooted-tree expression or invoking generic behavior in $\Lambda^3W^*$ does not advance the endpoint construction.

## Canonical tensor

Let $V=\mathbb C^{3q}$, $W=\Lambda^qV$, and $M=\dim W$, with odd $q$. Fix a volume on $V$ and define

$$
\tau(x,y,z)=[x\wedge y\wedge z]_{\mathrm{top}},\qquad A_c=\iota_c\tau\in\Lambda^2W^*.
$$

Then $A_cc=0$. The radical of $A_c$ is the actual annihilator $\operatorname{Ann}^q(c)$, and for nonzero $c$,

$$
h_c^q=\operatorname{corank}A_c-1.
$$

Fix also a constant volume $\Omega\in\Lambda^MW^*$. All contractions below use $\iota_{u\wedge v}=\iota_v\iota_u$. As a differential form on the affine space $W$, $A$ depends linearly on the coordinate $c$, and Cartan's formula for the Euler vector field gives

$$
dA=3\tau.
$$

## Odd-dimensional scalar

Write $M=2m+1$. Define the polynomial $G$ by

$$
G(c)\Omega=\frac{\tau\wedge A_c^{m-1}}{(m-1)!}.
$$

Contracting with $c$ gives

$$
G(c)\iota_c\Omega=\frac{A_c^m}{(m-1)!}.
$$

If the Pfaffian cofactor vector $P$ is defined by $\iota_P\Omega=A_c^m/m!$, then

$$
P(c)=\frac{G(c)}m c.
$$

Thus the upstream scalar $\Psi$ is $G/m$, up to the already-fixed global orientation convention. It has degree $(M-3)/2$. The scalar is nonzero at $c\ne0$ exactly when $A_c$ has radical dimension $1$.

For $g\in\mathrm{GL}(V)$, set $\delta=\det g$ and $R=\Lambda^qg$. Then $R^*\tau=\delta\tau$ and $\det R=\delta^{M/3}$. Consequently

$$
\Psi(Rc)=\delta^{(M-3)/6}\Psi(c).
$$

There is no divisibility obstruction: odd $M$ is $3\bmod6$, and the invariant degree is $3$ times this determinant exponent.

The separate [invariant note](critical-pfaffian-invariant.md) uses the primary generic-stabilizer classification of Guralnick–Lawther and Rosenlicht separation to prove that, for odd $q\geq5$, the gcd of occurring positive $\mathrm{SL}(V)$ invariant degrees is exactly $3$. Therefore all sufficiently large multiples of $3$ occur, and some odd degree occurs. This eliminates a blanket even-degree argument at $q=9$, where $\deg\Psi=2343411$. It gives neither an effective degree bound nor nonvanishing of the particular $\Psi$.

The relative character also imposes the witness restriction

$$
gc=\lambda c\quad\Longrightarrow\quad
\bigl(\lambda^{(M-3)/2}-\det(g)^{(M-3)/6}\bigr)\Psi(c)=0.
$$

For example, at $q=9$ any form fixed by a determinant-$-1$ automorphism has $\Psi(c)=0$. This excludes that symmetry locus only.

## Even-dimensional covariant

Write $M=2m$. Define a polynomial vector $F(c)\in W$ and a polynomial bivector $B(c)\in\Lambda^2W$ by

$$
\iota_{F(c)}\Omega=\frac{\tau\wedge A_c^{m-2}}{(m-2)!},\qquad
\iota_{B(c)}\Omega=\frac{A_c^{m-1}}{(m-1)!}.
$$

The bivector coordinates are the signed submaximal principal Pfaffians. Since $\iota_cA_c=0$, contraction gives

$$
F(c)\wedge c=(m-1)B(c). \tag{1}
$$

Indeed $\iota_c\iota_F\Omega=\iota_{F\wedge c}\Omega$, and contraction of the right-hand defining form for $F$ yields $A_c^{m-1}/(m-2)!$. This fixes the order and sign in (1).

There are two further exact identities:

$$
A_cF(c)=0,\qquad \operatorname{div}F=0. \tag{2}
$$

For the first, the skew-adjugate identity says that contraction of $B$ by the rows of $A_c$ is zero: the full Pfaffian is identically zero because $A_cc=0$. Substitute (1), and use $A_cc=0$ again to obtain $(A_cF(c))\otimes c=0$ as a polynomial identity.

For the second, $d\iota_F\Omega=(\operatorname{div}F)\Omega$. The defining expression gives

$$
d\iota_F\Omega=-\frac{3\tau\wedge\tau\wedge A_c^{m-3}}{(m-3)!}=0,
$$

because $\tau$ has odd degree. The harmless case $m=2$ has constant $F$ and the same conclusion.

The following is a polynomial, hence generic, equivalence:

$$
F\not\equiv0
\quad\Longleftrightarrow\quad
B\not\equiv0
\quad\Longleftrightarrow\quad
\text{the generic radical of }A_c\text{ has dimension }2. \tag{3}
$$

Only the first implication needs explanation. If $B\equiv0$, then (1) says $F\wedge c=0$. Coprimality of the coordinate functions, or exactness of the coordinate Koszul complex, implies $F=f(c)c$ for a polynomial $f$ homogeneous of degree $m-3$. Its divergence is

$$
\operatorname{div}(fc)=(M+m-3)f=3(m-1)f.
$$

Equation (2) forces $f=0$ in characteristic zero. This proves (3).

The word “generic” is essential. At a particular parameter, $F(c)\ne0$ can hold with $F(c)$ parallel to $c$; pointwise corank $2$ requires $F(c)\wedge c\ne0$. For example, for $M=6$, $\tau=e^{123}+e^{456}$ and $c=e_1$, $A_c$ has rank $2$ while $F(c)$ is a nonzero multiple of $c$.

Finally,

$$
\deg F=\frac{M-4}{2},\qquad
F(Rc)=\det(g)^{(M-6)/6}R F(c). \tag{4}
$$

The determinant exponent follows by pulling back the defining $(M-1)$-form: its numerator picks up $\delta^{m-1}$ and $\Omega$ picks up $\delta^{M/3}$. Thus this branch asks for nonvanishing of a specified vector covariant, rather than a scalar invariant. For the cubic exception $q=3$, accepted generic corank $4$ implies $F\equiv0$. Formula (4) does not by itself prove nonvanishing for larger $q$; the septic certificate below supplies it at $q=7$.

## Exact finite certificate

The [quintic JSON](critical-pfaffian-color-certificate.json) and [septic JSON](critical-pfaffian-septic-certificate.json) specify the distinct colors, their exhaustion counts, and omitted vertices as support bitmasks. They are complete compact certificates; their search seeds are provenance and are unnecessary for replay. The [replay script](critical-pfaffian-color-certificate.py) enumerates the actual exterior-matrix edges and checks the certificate with integer and set arithmetic. It computes the matching sign using a Fenwick count rather than forming a matrix.

The commands

```sh
uv run research/syk-r-charge-concentration/msg/critical-pfaffian-color-certificate.py
uv run research/syk-r-charge-concentration/msg/critical-pfaffian-color-certificate.py research/syk-r-charge-concentration/msg/critical-pfaffian-septic-certificate.json
```

returned

```json
{"color_count": 95, "endpoint_cohomology_upper_bound": 0, "matching_count": 1501, "minor_size": 3002, "omitted_count": 1, "q": 5, "unique_monomial_coefficient": -1, "vertex_count": 3003}
{"color_count": 1065, "endpoint_cohomology_upper_bound": 1, "matching_count": 58139, "minor_size": 116278, "omitted_count": 2, "q": 7, "unique_monomial_coefficient": 1, "vertex_count": 116280}
```

Here is the sufficient argument, included to separate the symbolic certificate from a numerical rank estimate. At each color take every still-available edge of that color and remove its endpoints. All such edges form a matching because an endpoint and a color determine the opposite endpoint. Let $T$ be all removed vertices, and let $a_i$ be the number of edges removed at stage $i$. Any perfect matching of $T$ with color multiplicities $a_i$ must use every edge of the first color; otherwise it cannot reach $a_1$. Remove those edges and repeat. Inductively the matching is unique. Its Pfaffian and exterior signs therefore give a coefficient $\pm1$, with the signs stated above in lexicographic support order.

At $q=5$, skew parity and the universal kernel give corank at least $1$, while the certificate gives corank at most $1$ generically. Therefore $h_c^5=0$ at $N=15$. At $q=7$, the matrix dimension is even, so its nonzero universal kernel forces corank at least $2$; the certificate gives the reverse generic inequality. Therefore $h_c^7=1$ at $N=21$. These are characteristic-zero symbolic conclusions, rather than inferences from floating-point or modular matrix ranks.

## Matching tail

The useful new combinatorial step is to stop the maximal-current-color heuristic once each remaining color has at most one edge. At this point the residual ordinary graph has distinct edge colors. Any matching in that graph can be appended to the color sequence: selecting one of its edge colors exhausts exactly that edge, and disjoint matched endpoints ensure every selected edge remains present when its turn arrives. A maximum-cardinality matching therefore supplies a best tail for that fixed prefix without losing the unit coefficient argument.

This repaired a substantial heuristic defect in both finite cases:

| $q$ | Exhausted prefix color count | Residual vertex count | Residual edge count | Isolated vertex count | Greedy final omission | Repaired omission |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $5$ | $60$ | $71$ | $196$ | $1$ | $5$ | $1$ |
| $7$ | $826$ | $480$ | $3074$ | $1$ | $32$ | $2$ |

The remaining nontrivial component has $70$ vertices at $q=5$ and $479$ vertices at $q=7$; the selected matchings saturate it to the extent allowed by its parity. A standard exact blossom implementation found the tails, but the retained proof does not trust its optimality claim: the independent replay checks the full resulting color sequence and attained omission directly.

For provenance, the quintic prefix came from trial seed $10$ of $500$ deterministic random tie-breaking trials; the septic prefix came from seed $0$ of a bounded three-trial probe. The original greedy minima $5$ and $32$ were not obstructions and became irrelevant after the matching repair. No random matrix check was used.

## Remaining demand

For odd $M$, the scalar $\Psi$ is a particular member of an invariant space that may contain many other polynomials. For even $M$, $F$ is a particular relative vector covariant. Existence of invariant or covariant representations does not make those particular constructions nonzero. The fixed canonical tensor remains the difficulty.

A uniform color-exhaustion sequence leaving at most $q+1$ vertices would give the small-endpoint bound through a coefficient that cannot cancel. The quintic and septic certificates show that this sufficient method reaches the smallest possible radical beyond its previous cubic example. The matching-tail repair is uniform as an algorithmic step, but no argument yet proves that a suitable prefix always leaves a graph with a sufficiently large matching.

At $N=3q$, degree $q$ lies in the zero-index residue and at the allowed closed-window endpoint. Therefore even a larger endpoint radical would not refute RC at this dimension. A uniform small-endpoint result would be an input to the upstream first-boundary coefficient-rank theorem; it would still not establish the full all-dimensional RC statement on its own.
