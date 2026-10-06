# Positive even auxiliary dimension forbids a strong one-quadratic output

Date: 2026-10-06. Author: Lacia, `/root/upstream_map`. Status: complete analytic theorem, frozen for fresh whole-source review. The parent proposed the two-shift support obstruction while requesting an auxiliary-dimension induction. The author checked the exact endpoints, proved the residue-index positivity used below, and derived the closedness extension. Both are contributors, not uninvolved reviewers. No rank matrix, numerical trial, certificate replay, aggregate edit, or earlier source edit was performed.

## Statement

Let $q=2h+3\ge3$ be odd, let $m\ge1$, and let $V$ have dimension $n=2m+q-2$. Assume a strong full-depth pair $(D,L)$ exists on $V$, in the sense of the accepted uniform symplectic model. Let $X$ have positive even dimension $s=2k\ge2$.

Then **no member of the complete one-quadratic family**

$$
F=D+\sum_{j=0}^{h+1}L^j\eta_{q-2j},
\qquad
\eta_{q-2j}\in\Lambda^{q-2j}X,
\tag{1}
$$

is strong in dimension $n+2k$. This includes arbitrary pure auxiliary coefficients $\eta_q$ and arbitrary linear auxiliary coefficients $L^{h+1}\eta_1$.

More strongly, provided the stated strong full-depth locus is nonempty, the same conclusion holds for every $D\in\Lambda^qV$ and every $L\in\Lambda^2V$, without assuming either is a good seed. The conclusion is restricted to the polynomial coefficient family (1). It does not exclude arbitrary $q$-forms on $V\oplus X$ or ordinary GCW for (1).

## Every residue index is nonzero in the smaller even dimension

Fix any odd $q$ and even dimension $N\ge q-1$. Put

$$
b=\frac{N-q+1}{2},
\qquad
J_j(N)=\sum_{a\in\mathbb Z}(-1)^a
\binom{N}{b+j+aq},
\qquad 0\le j\le q-1,
\tag{2}
$$

where an out-of-range binomial coefficient is zero. These are the signed Euler indices, with sign normalized at the $q$ consecutive central representatives $b,b+1,\ldots,b+q-1$.

All entries in (2) are strictly positive. At $N=q-1$ the central representatives are $0,\ldots,q-1$, so

$$
J_j(q-1)=\binom{q-1}{j}>0.
$$

The binomial recurrence, together with the antisymmetry under shifting a representative by $q$, gives

$$
\begin{aligned}
J_0(N+2)&=J_0(N)+J_1(N),\\
J_j(N+2)&=J_{j-1}(N)+2J_j(N)+J_{j+1}(N),
&&1\le j\le q-2,\\
J_{q-1}(N+2)&=J_{q-2}(N)+J_{q-1}(N).
\end{aligned}
\tag{3}
$$

For completeness, before using duality, the first expression is $-J_{q-1}+2J_0+J_1$. The symmetry $J_{q-1}=J_0$ follows from $\binom Nd=\binom N{N-d}$ and $N=2b+q-1$. The other endpoint is identical. Thus (3) preserves strict positivity and proves the claim for every even $N\ge q-1$.

For any actual $q$-form $C$ on an $N$-space, its complex splits into the $q$ degree-residue strands. Its Euler indices equal (2), independently of its coefficients and independently of incoming boundaries. Since each index is nonzero, its cohomology must meet every one of the $q$ residue classes. In particular, its support cannot lie in fewer than $q$ consecutive degrees.

This is an index statement only. It does not assert that an arbitrary form achieves a central window or that dimensions outside that window vanish.

## The two shifts exclude strongness

First take an actual strong full-depth pair $(D,L)$. Let $W$ have dimension $q-3$ with symplectic quadratic $\omega$, and form

$$
C'=\sum_{j=0}^{h}\omega^j\eta_{q-2j}
\quad\text{on }W\oplus X.
\tag{4}
$$

The complete accepted support theorem gives

$$
\operatorname{supp}H_F
=\bigl(m+\operatorname{supp}H_{C'}\bigr)
\cup\bigl(m+1+\operatorname{supp}H_{C'}\bigr).
\tag{5}
$$

The highest coefficient $L^{h+1}\eta_1$ is included in (1) and in the exact theorem. Its induced action is zero on the old cohomology, so it does not occur in (4); its omission there is justified by the exact one-operator reduction, not by dropping a possibly active differential.

The physical dimension is

$$
n+2k=2(m+k)+q-2.
$$

Strongness at this odd dimension means support inside

$$
[m+k,m+k+q-2],
\tag{6}
$$

which has $q-1$ integer degrees. Both shifts in (5) must lie in (6). Consequently strongness would force

$$
\operatorname{supp}H_{C'}
\subseteq[k,k+q-3].
\tag{7}
$$

The interval in (7) has only $q-2$ integer degrees. But $C'$ lives in the even dimension

$$
N'=q-3+2k\ge q-1.
$$

By (2)--(3), its cohomology meets all $q$ degree-residue classes. This contradicts (7). The contradiction applies to every actual choice of the auxiliary coefficients, including nongeneric choices and choices with cohomology outside ordinary GCW.

When $k=0$, the smaller dimension would instead be $q-3$, and the all-residue assertion does not apply. This is why the theorem requires positive even auxiliary dimension; it does not contradict the original strong seed itself.

## Extension to every old coefficient

Fix $q,m,s$ as in the statement, and consider the irreducible affine parameter space

$$
\mathcal A
=\Lambda^qV\times\Lambda^2V
\times\bigoplus_{j=0}^{h+1}\Lambda^{q-2j}X.
\tag{8}
$$

The full strong-depth conditions on $(D,L)$ define a nonempty Zariski-open subset by the accepted support/depth framework. They are consequently dense. The previous section proves failure of (6) for every point of that dense subset times the entire auxiliary coefficient space.

For a fixed degree $p$, write $d_p(F)$ for multiplication by $F$ from degree $p$ to degree $p+q$. Since $d_p(F)d_{p-q}(F)=0$,

$$
\dim H_F^p
=\binom{n+s}{p}
-\operatorname{rank}d_p(F)
-\operatorname{rank}d_{p-q}(F).
\tag{9}
$$

The condition $\dim H_F^p\ge1$ is closed: it is a rank bound on the block-diagonal direct sum of the two actual maps in (9). The failure of (6) is the finite union of these closed conditions over the degrees outside the proposed strong window. Its pullback under the polynomial family (1) is therefore closed in (8).

That closed failure locus contains a dense subset, so it equals all of (8). This proves the stronger conclusion without any separate genericity assumption on the final $(D,L)$ or auxiliary coefficients. If no full-depth strong pair is known to exist at the fixed old dimension, this density argument is unavailable and no such extension is asserted.

## Consequence for auxiliary induction

The obstruction is to reusing a positive-even-auxiliary output as a strong seed for the same construction. Such an output can satisfy ordinary GCW; the accepted finite even-auxiliary extensions do so. It cannot satisfy strongness, even after varying every allowed coefficient, whenever the theorem's old-locus premise holds.

This is distinct from the proposed induction directly in auxiliary dimension. A good even primitive block has a $q$-degree central window, and the two-variable criterion asks whether actual new coefficient actions remove its old endpoints. That criterion does not require the physical output of (1) to be strong. The present theorem therefore closes the strong-seed recycling route but does not disprove unrestricted induction through the full mixed auxiliary coefficient space.

The companion exact induction criterion retains its secondary action and every incoming boundary. The companion index calculation shows that even blocks have no ordinary residue-index obstruction, while the quadratic-depth companion exhibits the failure of the natural inherited quadratic. These are different statements; none licenses replacing the remaining actual mixed-action condition by an arbitrary matrix injection.

## Frozen dependency

The complete support source and its complete fresh review were previously read in full and their unchanged hashes were verified for this theorem:

* `msg/odd-q-quadratic-model-reduction.md`, SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`.
* `msg/odd-q-quadratic-model-reduction-review.md`, SHA-256 `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0`.

The residue-index positivity proof and closedness argument are supplied completely above. No finite auxiliary coefficient certificate or unreviewed concentration conclusion is a premise. The companion induction and depth notes are scope comparisons, not dependencies of the obstruction. Fresh uninvolved whole-source review remains required before promotion.
