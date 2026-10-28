# Uniform propagation constraints

Date: 2026-10-28. Status: complete general derivations below, awaiting independent review. The universal RC proposition remains unresolved. This note rules out a broad class of proposed uniform witnesses and gives a sharp necessary state count for positive stationary transfers. Neither result replaces an actual shared-coefficient rank theorem.

The unit [entry](../ENTRY.md) and [exact proposition](../input/39-syk-r-charge-concentration.md) were read in full. The inherited [two-variable transfer](../../syk-r-charge-concentration-2/work/uniform-wall-bootstrap.md) retains its secondary correction, while the [six-variable recurrence](../../syk-r-charge-concentration-2/work/six-dimensional-wall-recurrence.md) retains both its endpoint and connecting maps. The earlier disjoint-seed and positive scalar recurrence obstructions are not re-proved here.

## A single bidegree cannot support unbounded propagation

Let $q=r+d$ be odd, with $1\le r<d$, and split $V=U\oplus W$, where $\dim U=a\ge r$ and $\dim W=b\ge d$. Consider any actual coefficient

$$
C\in\Lambda^rU\otimes\Lambda^dW\subset\Lambda^qV.
\tag{1}
$$

Swapping the two blocks puts every nontrivial pure bidegree of an odd form in this notation. Define

$$
T_r=\frac{(r+1)(r+2)(r+3)}2.
$$

**Theorem.** If (1) satisfies the displayed RC profile, then

$$
\boxed{a\le T_r-1,\qquad
N=a+b\le q+(r+1)(r+2)(r+3)-2r.}
\tag{2}
$$

The same bounds hold under the stronger closed-window condition. In particular, for each fixed odd $q$, no family confined to one nontrivial bidegree can supply RC witnesses in unbounded dimension. The assertion is about the structured family (1), and is not a counterexample to generic RC in the full coefficient space.

### Endpoint constraint

For every $0\le j<d$, the subspace

$$
\Lambda^aU\otimes\Lambda^jW
$$

consists of cycles, because wedging with $C$ exceeds the U degree. It has no incoming boundary, because the required W degree would be $j-d<0$. Similarly,

$$
\Lambda^iU\otimes\Lambda^bW\qquad(0\le i<r)
$$

survives in cohomology. Thus the consecutive degree intervals

$$
[a,a+d-1],\qquad [b,b+r-1]
\tag{3}
$$

occur in the actual cohomology, for every coefficient (1).

The [index lemma](balanced-koszul.md#index-sign-from-an-absorbing-walk) proves that all even-N residues have nonzero index, while odd N has precisely the tied zero-index residue. It also proves that the first degree immediately outside either closed-window boundary has nonzero index. Consequently a consecutive interval of at least two nonzero cohomology degrees can obey RC only if the entire interval lies in the closed window. An interval entirely outside contains a nonzero-index degree; an interval crossing a boundary contains the first forbidden degree.

The first interval in (3) has length $d\ge2$. If $r\ge2$, apply the same observation to the second interval. If $r=1$, its single degree $b$ is the top-wedge dual of the already constrained degree $a$. Therefore both extreme upper endpoints in (3) lie in the window, and

$$
r-d-2\le a-b\le r-d+2.
$$

Write

$$
\delta=a-b-(r-d)\in\{-2,-1,0,1,2\}.
\tag{4}
$$

If a proposed construction instead has $a<r$ or $b<d$, then $C=0$. For $N>q$ the zero differential violates RC: one of the adjacent degrees zero and one is off-window with nonzero index. Such a degenerate construction therefore cannot escape the stated ambient-dimension ceiling. The separate bound on a in (2) uses the declared hypotheses $a\ge r$, $b\ge d$.

### The nearest forbidden corner

Set

$$
c=1-\left\lceil\frac\delta2\right\rceil,
\qquad p=b-d-c
=\left\lceil\frac{N-q}{2}\right\rceil-1.
\tag{5}
$$

This is the first integer strictly below the closed window. It has nonzero index by the same index lemma. The U-degree-zero outgoing map is

$$
\Lambda^pW\longrightarrow
\Lambda^rU\otimes\Lambda^{b-c}W.
\tag{6}
$$

There is no incoming boundary in U degree zero. Hence

$$
\boxed{
h_C^p\ge\binom b{d+c}-\binom ar\binom bc.}
\tag{7}
$$

Whenever the right side is positive, (7) contradicts RC directly. Its positivity does not depend on a generic-rank assumption for (6).

Assume for contradiction that $a\ge T_r$; then $a\ge r+2$, all degrees in (5)--(7) are valid, and $b=a+d-r-\delta$. Define the ratio

$$
R_{r,d,\delta}(a)
=\frac{\binom b{d+c}}{\binom ar\binom bc}.
$$

Increasing $d$ by one while fixing $a,r,\delta$ multiplies this ratio by

$$
\frac{b-c+1}{d+c+1}
=1+\frac{a-r-\delta-2c}{d+c+1}\ge1.
\tag{8}
$$

Indeed $\delta+2c$ is either one or two, and $a\ge r+2$. Since $d\ge r+1$, the minimum occurs at $d=r+1$. The five possible imbalance values then give the following exact ratios.

| $\delta$ | $c$ | $R_{r,r+1,\delta}(a)$ |
| ---: | ---: | --- |
| $-2$ | $2$ | $\displaystyle\frac{2(a+1)}{(r+1)(r+2)(r+3)}$ |
| $-1$ | $1$ | $\displaystyle\frac{a+1}{(r+1)(r+2)}$ |
| $0$ | $1$ | $\displaystyle\frac{a-r}{(r+1)(r+2)}$ |
| $1$ | $0$ | $\displaystyle\frac{a-r}{r+1}$ |
| $2$ | $0$ | $\displaystyle\frac{(a-r)(a-r-1)}{a(r+1)}$ |

For $a\ge r+2$, each entry is at least the first. The only less immediate comparison, for $\delta=2$, follows on writing $z=a-r-2\ge0$:

$$
\begin{aligned}
&(a-r)(a-r-1)(r+2)(r+3)-2a(a+1)\\
&\qquad=(r+1)(r+4)z^2+(r+1)(3r+8)z\ge0.
\end{aligned}
$$

Thus throughout (4),

$$
R_{r,d,\delta}(a)\ge\frac{a+1}{T_r}>1.
\tag{9}
$$

Equation (7) now contradicts RC, proving $a\le T_r-1$. Finally (4) gives $b\le a+d-r+2$, so

$$
N\le2(T_r-1)+d-r+2=2T_r+q-2r,
$$

which is (2). The five-row table is a symbolic treatment of the possible imbalance values, not a finite $(q,N)$ rank enumeration.

### Consequence for multigraded construction

Suppose a structured coefficient has one fixed multidegree with respect to at least two variable blocks carrying positive interaction degree. Group any nonempty proper collection of such blocks into U and the remainder into W. The coefficient then has the form (1), and (2) applies after swapping the groups if necessary.

Therefore a construction for all dimensions must eventually mix bidegrees across every such growing nontrivial split. A tensor or Koszul construction with a fixed multihomogeneous supercharge cannot avoid the obstruction merely by balancing the block dimensions. The [one-U-degree analysis](balanced-koszul.md) gives substantially sharper bounds when $r=1$.

## A positive stationary transfer needs growing type space

The inherited [positive scalar obstruction](../../syk-r-charge-concentration-2/work/local-band-positive-recurrence-obstruction.md) rules out one fixed positive scalar recurrence. There is also a sharp necessary type count for a positive matrix transfer.

Consider a fixed odd $q=2s+1$ and a proposed two-variable transfer with $R$ active types. Let $P_{m,i}(t)$ be nonzero Laurent polynomials with nonnegative coefficients, representing the graded dimensions of the types at ambient dimension $N_0+2m$. Assume:

* Every type has bounded centered degree support: $[t^p]P_{m,i}\ne0$ implies $|p-m|\le B_i$, uniformly in sufficiently large $m$.
* A stationary recurrence holds, $\mathbf P_{m+1}(t)=A(t)\mathbf P_m(t)$, where the entries of $A(t)$ are Laurent polynomials with nonnegative rational coefficients.
* The directed graph of active entries is strongly connected.
* A fixed Laurent-polynomial linear functional on $\mathbf P_m$ gives the full actual cohomology polynomial $P_{C_{N_0+2m}}(t)$.

The last functional may have arbitrary rational coefficients; positivity is only needed in the transfer and its type polynomials.

**Theorem.** After fixed degree shifts of the types, the transfer matrix is $tA_0$ for a constant nonnegative rational matrix $A_0$. If it represents actual cohomology for every sufficiently large $m$, then

$$
\boxed{R\ge\frac{q-1}{2}.}
\tag{10}
$$

**Proof of the degree statement.** Regard each nonzero monomial $a t^d$ in a matrix entry as an edge, with label $d$, from its source type to its target type. Repeat a directed cycle of length $\ell$ and total label $D$. Positivity propagates a nonzero coefficient at exponent $p$ in type i to exponent $p+kD$ after $k\ell$ steps. The bounded centered support forces $D=\ell$.

Thus the labels $d-1$ sum to zero around every directed cycle. Strong connectivity gives integer potentials $b_i$ with

$$
d-1=b_i-b_j
$$

on every edge from j to i. In particular all monomials in one entry have the same degree. Conjugating by $\operatorname{diag}(t^{b_i})$ gives the asserted matrix $tA_0$.

After centering by $t^m$, the type vector therefore evolves by $A_0$. Its characteristic polynomial $f$ gives a common scalar recurrence for every fixed evaluation of the output.

For every root $\zeta$ of $\zeta^q=-1$, cancellation of exact cohomological pairs gives the identity

$$
P_{C_N}(\zeta)=(1+\zeta)^N.
\tag{11}
$$

For $\zeta\ne-1$, the centered output is the nonzero exponential

$$
\zeta^{-m}P_{C_{N_0+2m}}(\zeta)
=(1+\zeta)^{N_0}\left(2+\zeta+\zeta^{-1}\right)^m.
$$

Consequently $f$ must vanish at each of the $s$ distinct positive numbers

$$
\lambda_j=2+2\cos\left(\frac{(2j-1)\pi}{q}\right),
\qquad1\le j\le s.
\tag{12}
$$

The characteristic polynomial has degree R, proving (10). This uses all Euler characters, so the bound is $s$, including composite q; the degree of a single cyclotomic minimal polynomial would be weaker.

The bound is sharp at the index level: the inherited folded tridiagonal matrix of size s, with off-diagonal entries one, diagonal entries two except final entry three, has precisely the spectrum (12). Its existence supplies no actual cohomology transfer or compatible coefficient family.

The strong-connectivity assumption can be replaced by a separate analysis of each active recurrent component, but no such enlargement is needed for the present conclusion. Signed transfers, nonstationary rules, unbounded type support, and transfers retaining more than a finite graded dimension vector are outside the theorem.

## Remaining propagation requirement

The two constraints point in the same direction. A viable uniform construction must allow genuine mixing of interaction degrees across growing variable splits, and a positive stationary realization needs at least $(q-1)/2$ coupled types. An index transition matrix meets neither the actual coefficient condition nor the compatibility of the transferred differential.

The inherited two-variable and six-variable formulas remain the available exact extension complexes. Their unresolved rank conditions involve the actual cohomology quotient and secondary corrections. This note proves no new complete RC range and gives no universal witness. It narrows the admissible architecture of an all-dimensional construction without replacing the original genericity or quantifier requirements.
