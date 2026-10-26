# Critical parity for an independently paired body

Date: 2026-10-27. Author: Lacia research team.

Status: uniform actual-family obstruction, awaiting independent review. This note concerns the critical map on $3q$ variables, rather than the endpoint map on $3q-4$ variables. It allows arbitrary independent polynomial coefficients in all body pairs. It constructs no critical coefficient of small corank.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, numerical rank certificate, or additional review of a completed result is used. The current sufficient target is critical corank at most $q+\lfloor\sqrt{q-4}\rfloor$, by the [growing seed-rigidity theorem](seed-square-root-contraction-rigidity-20261025.md#common-radical-and-critical-quotient).

## Statement

Let $q\ge3$ be odd, and write

$$
W=U\oplus\bigoplus_{i=1}^rH_i,
\qquad \dim H_i=2,
\qquad d:=\dim U=3q-2r\ge1.
$$

Choose a nonzero volume $z_i\in\Lambda^2H_i$ for every $i$. Allow an arbitrary actual coefficient

$$
\gamma\in\left(\Lambda U\otimes
\mathbb C[z_1,\ldots,z_r]/(z_1^2,\ldots,z_r^2)\right)^q.
\tag{1}
$$

Thus all coefficients of the different products of body pairs are independent forms on $U$. In particular, (1) includes arbitrary polynomials in any number of diagonal symplectic forms, with arbitrary carrier coefficients. It is larger than the family using powers of one body form.

Define

$$
\mathcal S_{q,r}
=\left\{s:0\le s\le\min(r,q),\quad s\text{ even},\quad
\binom{3q-2s}{q-s}\text{ odd}\right\}.
$$

Then the full critical kernel satisfies

$$
\boxed{\qquad
\dim\ker\!\left[\gamma:\Lambda^qW\longrightarrow\Lambda^{2q}W\right]
\ge\sum_{s\in\mathcal S_{q,r}}\binom rs2^s.
\qquad}
\tag{2}
$$

In particular,

$$
\boxed{\qquad
r\ge q-1\quad\Longrightarrow\quad
\operatorname{corank}(\gamma\wedge-)
\ge\binom r{q-1}2^{q-1}.
\qquad}
\tag{3}
$$

This exceeds the enlarged critical target for every odd $q\ge5$.

## Complete symmetry component

Let $G=\prod_{i=1}^r\operatorname{Sp}(H_i)$. The coefficient (1) is $G$-invariant. For a subset $S\subseteq[r]$, put

$$
V_S=\bigotimes_{i\in S}H_i,
\qquad s=|S|.
$$

The complete $V_S$-isotypic component in the source $\Lambda^qW$ is

$$
V_S\otimes M_S,
\qquad
M_S=\bigoplus_{J\subseteq[r]\setminus S}
z_J\Lambda^{q-s-2|J|}U,
\tag{4}
$$

where $z_J=\prod_{j\in J}z_j$, and exterior powers of negative degree are zero. Thus

$$
\dim M_S
=[t^{q-s}](1+t)^d(1+t^2)^{r-s}.
\tag{5}
$$

The modules $V_S$ are irreducible, self-dual, and pairwise nonisomorphic. Their invariant bilinear forms have symmetry $(-1)^s$, since each $H_i$ has an alternating invariant form.

Fix a volume on $W$. The critical form

$$
B_\gamma(a,b)=\operatorname{top}_W(\gamma ab)
$$

is alternating because $q$ is odd. It is $G$-invariant, so distinct components (4) are orthogonal. On (4), it is the tensor product of the nondegenerate invariant form on $V_S$ and a bilinear form on $M_S$. For even $s$, the latter form is alternating. If $\dim M_S$ is odd, its radical has dimension at least one and yields at least $\dim V_S=2^s$ dimensions in the full critical kernel. These are full isotypic components; no off-component coefficient can repair their radical.

Over $\mathbb F_2$,

$$
(1+t)^d(1+t^2)^{r-s}
=(1+t)^{d+2(r-s)}=(1+t)^{3q-2s}.
$$

Consequently

$$
\dim M_S\equiv\binom{3q-2s}{q-s}\pmod2.
\tag{6}
$$

Summing the forced radical over every eligible subset $S$ proves (2). Taking $s=q-1$, for which the coefficient in (6) is $\binom{q+2}{1}=q+2$, proves (3).

## Literal cycle in the top singleton sector

The contribution in (3) also has a direct exterior description. Fix $S$ of size $q-1$. In (4), one has $M_S=U$. Let $\theta_S\in\Lambda^{d-2}U$ be the coefficient of $z_{S^c}$ in $\gamma$, with $\theta_S=0$ when $d=1$.

The alternating form on $U$ is, up to a nonzero scalar,

$$
(u,v)\longmapsto\operatorname{top}_U(\theta_Suv).
$$

Since $d$ is odd, choose $0\ne u_S\in U$ in its radical. Then

$$
\boxed{\qquad
u_S\bigotimes_{i\in S}H_i
\subseteq\operatorname{Ann}(\gamma)^q.
\qquad}
\tag{7}
$$

Indeed, a term in $\gamma$ containing $z_i$ for $i\in S$ kills every displayed vector. For a term $z_J\theta_J$ with $J\subsetneq S^c$, the carrier degree of $u_S\theta_J$ is at least $d+1$, so it also vanishes. The only remaining term is $z_{S^c}\theta_S$, and it vanishes because $\theta_Su_S=0$. The inclusions (7) for different $S$ lie in distinct direct summands, giving (3) without discarding any shared coefficient.

## Binary range

Put $k=q-s$. For even $s$, the integer $k$ is odd, and the parity condition in (6) becomes

$$
\binom{q+2k}{k}\text{ odd}
\quad\Longleftrightarrow\quad
k\mathbin{\&}(q+k)=0,
\tag{8}
$$

where $\&$ denotes bitwise intersection. This is the elementary coefficient rule from $(1+t)^n=\prod_{j:n_j=1}(1+t^{2^j})$ over $\mathbb F_2$.

Suppose that $q+1=2^am$ with $m\ge3$ odd. Choose

$$
k=2^a+1,
\qquad s=q-2^a-1.
$$

Then $q+k=2^a(m+1)$ is divisible by $2^{a+1}$, so (8) holds. Hence

$$
\boxed{\qquad
r\ge q-2^a-1
\quad\Longrightarrow\quad
\operatorname{corank}(\gamma\wedge-)
\ge\binom r{q-2^a-1}2^{q-2^a-1}.
\qquad}
\tag{9}
$$

The exponent obeys $s\ge(2q-4)/3$. Thus even substantially fewer than $q-1$ independent body pairs can force an exponential critical kernel. In the eventual range of the seed-rigidity theorem, (9) is far above its $O(q)$ allowance.

If $q=2^a-1$, then (8) fails for every odd $1<k\le q$: the lower $a$ bits of $q+k$ equal those of $k-1$, and $k\mathbin{\&}(k-1)\ne0$ for every such odd $k$. Therefore, on this sequence, (2) contains only the term $s=q-1$ when that term is available. For $r\le q-2$, this particular parity bound is zero.

## Two-form pencil

There is a uniform consequence without any simultaneous-diagonalization hypothesis on the coefficient being tested. Let $W=A\oplus B$, with $\dim A=q$ and $\dim B=2q$, and choose arbitrary two-forms $\omega_0,\omega_1\in\Lambda^2B$. Every coefficient

$$
\gamma\in\bigl(\Lambda A\otimes\mathbb C[\omega_0,\omega_1]\bigr)^q
$$

satisfies

$$
\boxed{\qquad
\operatorname{corank}(\gamma:\Lambda^qW\to\Lambda^{2q}W)
\ge q\,2^{q-1}.
\qquad}
\tag{10}
$$

To prove this, first take a general pair of two-forms. The first form is nondegenerate. Relative to it, the second defines a symplectic self-adjoint operator. The determinant of its characteristic pencil is the square of a degree-$q$ Pfaffian polynomial, and that polynomial has distinct roots on a nonempty open, as a diagonal pair demonstrates. Distinct generalized eigenspaces are symplectically orthogonal. Each has dimension two, and a symplectic self-adjoint endomorphism of a two-dimensional symplectic space is scalar. Hence the pair admits a common decomposition into $q$ symplectic two-planes. Both forms are linear combinations of their volume forms.

The preceding result applies with $U=A$ and $r=q$, and gives (10). Now parameterize all coefficients explicitly as

$$
\gamma=\sum_{a,b\ge0,\ 2a+2b\le q}
\eta_{ab}\omega_0^a\omega_1^b,
\qquad \eta_{ab}\in\Lambda^{q-2a-2b}A.
$$

This is one irreducible polynomial parameter space. The rank bound holds on its dense open of general two-form pairs, for every choice of the $\eta_{ab}$. Therefore the corresponding large minors vanish identically, and (10) holds for every pair, including singular or nonsemisimple pencils.

In the [Pfaffian replacement family](pfaffian-replacement-wick.md), this applies whenever

$$
\beta_{ij}=h^{(0)}_{ij}\omega_0+h^{(1)}_{ij}\omega_1,
$$

for arbitrary scalar skew matrices $h^{(0)},h^{(1)}$. Thus allowing two different body forms does not provide the desired Wick-block ranks, even if the scalar matrices do not commute. The bound concerns the full critical kernel and is much larger than the canonical Pfaffian-layer kernel. A possible successful slice must leave this two-form span; three body forms are not covered by the argument.

## Scope

The vanishing of the parity bound is not a maximal-rank statement. Every multiplicity form in (4) still uses the actual shared coefficients of $\gamma$. Neither a general alternating-matrix model nor a principal-quotient maximal-rank assumption is substituted for that family. The existing even-power kernel and principal-quotient exceptions remain separate obstructions when parity is silent.

The result excludes many independently varying diagonal-body constructions even under the enlarged critical corank allowance. It leaves coefficients that couple individual body vectors, families with fewer eligible pair factors, and the remaining Mersenne parity sequence unresolved. No new RC case or small-corank critical coefficient is obtained.
