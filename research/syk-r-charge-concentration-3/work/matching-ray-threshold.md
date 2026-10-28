# A uniform tail bound for matching homology

Date: 2026-10-28. Status: the highest-vector division and all-degree constituent exclusion below have complete algebraic derivations; independent review remains pending. They eliminate whole families across growing coefficient degree, but do not prove the complete RC proposition.

The unit [entry](../ENTRY.md) was reread in full for continuation from `68090d7`. The argument retains the actual universal differential and the full total Schur isotypic component. It does not isolate one coefficient-Cartan channel or import a stability theorem with fixed homological degree. No finite parameter enumeration or numerical rank calculation is used.

## Universal highest vector

Let $V=\mathbb C^N$, let $q$ be odd, and set

$$
A=\Lambda^qV,\qquad S=\operatorname{Sym}(A^*),\qquad
\mathcal C=\sum_{|I|=q}c_Ie_I.
$$

Write $\mathcal H_m^p$ for the cohomology of $\mathcal C\wedge-$ in coefficient degree m and physical degree p. The differential increases both degrees by $(1,q)$.

Choose the decomposition

$$
V=W\oplus U,\qquad \dim U=q,
$$

where W consists of the first $N-q$ basis vectors and U of the last q basis vectors. Let $\omega$ be the ordered volume of U and let

$$
t=c_U
$$

be its coefficient coordinate. For the usual upper-triangular Borel, t is a highest-weight vector of $A^*$, of weight $(0^{N-q},-1^q)$.

A highest vector $\alpha\in S_m\otimes\Lambda^pV$ is fixed by the upper unipotent group. Viewed as a polynomial map $A\to\Lambda^pV$, it therefore obeys

$$
\alpha(gC)=g\alpha(C)
$$

for every upper-unipotent g. Let w be its total weight under the diagonal subgroup scaling W and fixing U. This weight may be negative.

## Exact shear chart

Decompose a coefficient by its W degree:

$$
C=C_0+C_1+\cdots+C_q,
\qquad C_j\in\Lambda^{q-j}U\otimes\Lambda^jW,
\qquad C_0=t\omega.
$$

For $Y\in\operatorname{Hom}(U,W)$, let $g_Y$ fix W and send $u\in U$ to $u+Y(u)$. This is an upper-unipotent transformation. The map

$$
Y\longmapsto (g_Y\omega)_1
$$

is an isomorphism $\operatorname{Hom}(U,W)\to\Lambda^{q-1}U\otimes W$. On the chart $t\ne0$, choose the unique Y satisfying $(g_Y\omega)_1=C_1/t$. Then

$$
g_{-Y}C=t\left(\omega+Z_2+\cdots+Z_q\right),
\qquad Z_j\in\Lambda^{q-j}U\otimes\Lambda^jW.
\tag{1}
$$

Thus the first mixed coefficient is removed exactly, with all higher coefficients retained. The coordinate map $(t,Y,Z_2,\ldots,Z_q)\mapsto C$ is an algebraic isomorphism on this principal open.

Every coordinate of Y has denominator t and a numerator of coefficient degree one. Every coordinate of $Z_j$ has denominator at most $t^j$ and, after putting it over that denominator, a numerator homogeneous of coefficient degree j. Indeed, a contribution from $C_l$ to $(g_{-Y}C)_j/t$ uses $j-l$ factors of Y. For $l\ge1$ its denominator is $t^{j-l+1}$; for $l=0$ the initial factor t cancels the final division, leaving $t^j$. These bounds include the contributions from $C_1$ and from the volume term.

## Highest-vector division theorem

Put

$$
B=p-w.
$$

**Theorem.** A nonzero highest vector $\alpha\in S_m\otimes\Lambda^pV$ has $B\ge0$. If $m\ge B$, then

$$
\boxed{\alpha=t^{m-B}\alpha_0,
\qquad \alpha_0\in S_B\otimes\Lambda^pV.}
\tag{2}
$$

The vector $\alpha_0$ is highest. If $\alpha$ is a universal cycle, so is $\alpha_0$. If $[\alpha]\ne0$, then $[\alpha_0]\ne0$.

**Proof.** Set

$$
\beta(Z)=\alpha(\omega+Z_2+\cdots+Z_q).
$$

Homogeneity and upper-unipotent invariance give the exact rational identity

$$
\alpha(C)=t^m g_Y\beta(Z).
\tag{3}
$$

Consider a monomial of $\beta$ whose physical exterior output has W degree b. If that monomial contains $n_j$ coordinates of $Z_j$, write $J=\sum_{j=2}^q jn_j$ for its weighted normal degree. Scaling W shows

$$
J=b-w.
\tag{4}
$$

Indeed, the argument $Z_j$ scales by weight j, while the physical output scales by b and the polynomial-map highest weight is w. Since $J\ge0$ and $b\le p$, a nonzero monomial requires $B=p-w\ge0$.

The coordinates $Z_j$ contribute denominator at most $t^J$ by (1). Undoing the shear on an exterior output of W degree b replaces at most $p-b$ U vectors by Y terms, adding denominator at most $t^{p-b}$. Consequently every term of $g_Y\beta(Z)$ has denominator at most

$$
t^{J+p-b}=t^{p-w}=t^B.
$$

Therefore $\alpha_0=t^Bg_Y\beta(Z)$ is polynomial and homogeneous of coefficient degree B. Equation (3) proves (2) on $t\ne0$, and hence as a polynomial identity everywhere.

Because t is highest, applying an upper root operator to (2) gives $t^{m-B}$ times its action on $\alpha_0$. The polynomial ring is a domain, so $\alpha_0$ is highest. Similarly, $\mathcal C\alpha=0$ implies $\mathcal C\alpha_0=0$. Finally, if $\alpha_0=\mathcal C\gamma$, then $\alpha=\mathcal C(t^{m-B}\gamma)$. Thus a nonzero cohomology class cannot become a boundary under this downward division. No torsion-freeness assumption is needed for that implication. $\square$

If $m<B$, the original vector already has coefficient degree at most B. Thus every nonzero highest cohomology class has a nonzero highest ancestor in coefficient degree at most B. A highest cohomology vector can be represented by a highest polynomial cycle: in characteristic zero, the finite-dimensional cycle and boundary spaces in each coefficient degree are semisimple $\mathrm{GL}(V)$ representations, so the quotient map admits an equivariant linear splitting.

## Tail measure of a matching partition

Put $r=N-p$ and let $\lambda\vdash qm+r$. The inherited [matching identification](../../syk-r-charge-concentration-2/work/universal-cycle-matching-complex.md) reads

$$
(\mathcal H_m^p)^*\otimes\det V
\cong\bigoplus_{\lambda_1\le N}
\mathbb S_{\lambda'}V^{\oplus h_{m,\lambda}},
\tag{5}
$$

where $h_{m,\lambda}$ is the Specht multiplicity in
$\widetilde H_{m-1}(\mathcal M_q(qm+r);\mathbb C)$.

Define the tail beyond the first q columns of $\lambda$ by

$$
\tau_q(\lambda)=\sum_i(\lambda_i-q)_+
=\sum_{i=q+1}^N\lambda'_i.
\tag{6}
$$

For $\nu=\lambda'$, the highest weight in $\mathcal H_m^p$ is $(1-\nu_N,\ldots,1-\nu_1)$. Its W weight is

$$
w=N-q-\tau_q(\lambda).
$$

Consequently the division threshold in (2) is exactly

$$
\boxed{B=\tau_q(\lambda)+q-r.}
\tag{7}
$$

This quantity is unchanged by insertion of any number of length-q rows. If $m>B$, the ancestor obtained in (2) removes $m-B$ such rows from the matching partition. If there are fewer than $m-B$ rows of length q, the resulting highest weight would not be dominant; in that case the original class cannot exist. This is also immediate from the existence of the nonzero highest polynomial vector $\alpha_0$.

## Transfer of a coefficient cutoff to all degrees

**Corollary.** Suppose $\mathcal H_d^p=0$ for all $0\le d\le L$. Then every nonzero constituent in (5), in any coefficient degree m, satisfies

$$
\boxed{\tau_q(\lambda)\ge L+1+r-q.}
\tag{8}
$$

Otherwise (7) gives $B\le L$. If $m\le B$, the original class lies in the vanishing range. If $m>B$, division (2) gives a nonzero class in degree B, again a contradiction. The argument treats the whole total Schur representation, including all coefficient channels that can contribute to it.

Use now the established strict-lower coefficient theorem from [the matching Laplacian proof](../../syk-r-charge-concentration/msg/matching-laplacian-coefficient-vanishing.md): for odd $q\ge5$, $p\ge q$, and $N\ge2p+q+1$,

$$
\mathcal H_d^p=0\qquad(0\le d\le6p-7).
$$

Equation (8) gives the all-degree restriction

$$
\boxed{
\tau_q(\lambda)\ge6p+r-q-6
\quad\text{for every surviving width-at-most-N constituent.}}
\tag{9}
$$

At the first wall, $p=q+1$, $N=3q+3$, and $r=2q+2$, this becomes

$$
\boxed{\tau_q(\lambda)\ge7q+2.}
\tag{10}
$$

This bound holds in every coefficient degree. It is stronger than a new finite coefficient cutoff and does not follow from the earlier monotonicity alone.

For odd $q\ge9$, every surviving first-wall partition must have at least four rows longer than q. Indeed, the width is at most $N=3q+3$, so three such rows contribute at most $3(N-q)=6q+9$ to the tail, strictly less than $7q+2$. Equivalently, its total Schur label $\nu=\lambda'$ must satisfy $\nu_{q+1}\ge4$. For $q=5,7$, the same argument gives at least three rows longer than q.

## Complete exclusion of the coefficient Cartan total family

The total representations arising from the coefficient Cartan shape $(m^q)$ have labels

$$
\nu_a=((m+1)^a,m^{q-a},1^{r-a}),
\qquad0\le a\le\min(q,r),
$$

or, after transposition,

$$
\lambda_a=(q+r-a,q^{m-1},a),
\tag{11}
$$

with zero parts omitted. Their tail is

$$
\tau_q(\lambda_a)=r-a.
$$

For odd $q\ge5$, $p\ge q$, and $N\ge2p+q+1$, this is strictly less than the lower bound in (9), since $6p-q-6+a>0$. Therefore

$$
\boxed{h_{m,\lambda_a}=0\qquad\text{for every }m\ge1.}
\tag{12}
$$

This eliminates the entire total-isotypic family, not only its coefficient-Cartan subspace. The [earlier note](universal-equivariant-syzygy.md) exhibited other coefficient channels feeding these same total types. They are included in (12), because the proof starts from a highest cohomology class and divides its actual polynomial cycle, without selecting a coefficient channel.

At the first wall the effective ancestor degree is $B=q-a$. Hence this all-m conclusion uses only an ancestor in degree at most q, well inside the inherited vanishing range.

## Exact ray stabilization and remaining gap

Boundary descent gives exact stabilization without a torsion-freeness assumption. Fix a ray of highest weights $\gamma_m$ with $\gamma_{m+1}=\gamma_m+(0^{N-q},-1^q)$, so its W weight w and $B=p-w$ are fixed. Suppose $m\ge B\ge0$ and write a highest cycle as $\alpha_m=t^{m-B}\beta_B$ using (2).

If $\alpha_m$ is a boundary, finite-dimensional reductivity supplies a highest preimage $\zeta\in S_{m-1}\otimes\Lambda^{p-q}V$ of the same full weight as $\alpha_m$. Its W weight is still w, and its division threshold is $B-q$. If $B-q<0$, the highest-vector theorem makes such a nonzero preimage impossible. Otherwise,

$$
\zeta=t^{m-B+q-1}\zeta_0,
\qquad \zeta_0\in S_{B-q}\otimes\Lambda^{p-q}V.
$$

Consequently

$$
\beta_B=\mathcal C\bigl(t^{q-1}\zeta_0\bigr),
$$

with the primitive in coefficient degree $B-1$, exactly as required. Conversely, any boundary in degree B remains a boundary after multiplication by $t^{m-B}$.

Thus multiplication by $t^{m-B}$ induces an isomorphism between the highest multiplicity spaces in degrees B and m, with their weights shifted as above. If the degree-B weight is not dominant, both spaces are zero. The multiplicities therefore stabilize exactly from the explicit threshold B along each defined ray. This is an actual growing-homological-degree statement obtained from the shear chart, and is stronger than the previous first-wall monotonicity, which used torsion-freeness.

The stable value need not be zero for a general tail. The unresolved first-wall constituents must satisfy (10); the construction does not exclude those larger-tail cores. A further proof would need a stronger coefficient vanishing theorem at their effective ancestor degrees or a new constraint on the normalized slice complex. The result does not establish full universal vanishing, generic RC, or a counterexample.
