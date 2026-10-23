# Rectangular quotient staircase

Date: 2026-10-22. Author: Lacia research team. Status: direct analytic deduction, awaiting review. The unit entry was reread in full. No finite instance, numerical rank calculation, or enumeration was used. This note proves a uniform lower-degree quotient theorem and its actual cycle consequence; the collective degree-$(q-2)$ syzygy bound remains open.

The [four-plane quotient theorem](exterior-rank-stratum-fkn-gap.md#uniform-four-plane-quotient-injection) treats a balanced alternating tensor and requires a stability gap. Lower coefficient degrees instead give an unequal-dimensional tensor with a strict gap already at the elementary projection inequality. One calculation supplies the full staircase below.

Subsequent progress: keeping the exact deficit in this proof gives the [sharper threshold](exact-staircase-threshold.md) $q\ge13$ for the full physical-space staircase, and $q\ge9$ for its counterpart on dimension $3q-2$. The older sufficient estimate is retained below; the stronger threshold does not lower independent hypotheses in other incidence arguments.

## Statement

Let $q\ge51$ be odd and let $V$ have dimension $3q+3$. There is a nonempty Zariski-open subset of $\Lambda^qV$ on which, simultaneously for every integer $2\le r\le q-2$ and every subspace
\[
S\subset V,\qquad \dim S=2(q-r+1),
\]
multiplication by the quotient coefficient is injective:
\[
\boxed{\quad
(C\bmod S)\wedge-:
\Lambda^r(V/S)\longrightarrow\Lambda^{q+r}(V/S).
\quad}
\tag{1}
\]
Here $\dim(V/S)=q+2r+1$. Injection also holds in every smaller coefficient degree.

The particular case $r=q-2$ concerns every six-plane quotient. Its exact sufficient inequality is
\[
\boxed{\quad
\frac{q}{4q-2}\binom{2q-1}{q}+1>6(3q-3).
\quad}
\tag{2}
\]
This inequality holds for every odd $q\ge7$, by the elementary estimate below. Thus the six-plane conclusion itself does not need the uniform staircase threshold $q\ge51$.

## Rectangular rank deficit

Fix integers $2\le r\le q-2$, put $n=q+2r+1$, and work on a Hermitian space $R$ of dimension $n$. Define
\[
A=\Lambda^rR,\qquad B=\Lambda^qR,\qquad D=\Lambda^{r+1}R,
\]
with dimensions $a,b,d$, respectively. Top wedge gives the trilinear tensor
\[
\tau:A\times B\times D\longrightarrow\det R.
\]
For $0\ne\alpha\in A$, let
\[
M_\alpha:B\longrightarrow D^*\otimes\det R
\]
be its slice, of rank $\rho$. Write $K_B=\ker M_\alpha$ and $K_D=\ker M_\alpha^{\mathsf t}$, so their dimensions are $b-\rho$ and $d-\rho$.

Let $Y$ be a smooth nonzero constant-rank stratum in $A$, and let $T=T_\alpha Y$. Differentiation of the constant-rank condition gives
\[
\tau(T,K_B,K_D)=0.
\tag{3}
\]
For example, choose source and target bases putting $M_\alpha$ into an invertible $\rho$-block and a zero complementary block. The derivative of a rank-$\rho$ family has zero block from the source kernel to the target cokernel, which is precisely (3).

Normalize $\tau$ to a tensor $\Psi$ of norm one. Its three reduced operators are $I_A/a$, $I_B/b$, and $I_D/d$: unitary invariance makes each scalar on the irreducible exterior power, and its trace is one.

Take orthogonal projections onto $T,K_B,K_D$ in the three factors. The component in which all three projections are present vanishes by (3). In the corresponding orthogonal decomposition, the number of present projections is therefore at most two. Taking its expectation gives
\[
\frac{\dim T}{a}+\frac{b-\rho}{b}+\frac{d-\rho}{d}\le2.
\]
Consequently,
\[
\boxed{\quad
\dim Y\le\lambda_{q,r}\rho,\qquad
\lambda_{q,r}:=\frac ab+\frac ad
=\frac{\binom{q+2r+1}{r}}{\binom{q+2r+1}{q}}
+\frac{r+1}{q+r+1}.
\quad}
\tag{4}
\]

For fixed $r$, both summands decrease as $q$ increases. For the first one, use
\[
\frac ba
=\frac{r!}{(2r+1)!}\prod_{i=1}^{r+1}(q+i),
\]
which increases with $q$. Evaluating the upper bound at the smallest allowed value $q=r+2$ yields
\[
\lambda_{q,r}
\le\frac{r+2}{2(2r+3)}+\frac{r+1}{2r+3}
=\frac{3r+4}{4r+6}<\frac34.
\tag{5}
\]
Thus
\[
\rho-\dim Y\ge(1-\lambda_{q,r})\rho>\frac{\rho}{4}.
\tag{6}
\]

Every nonzero slice has the elementary rank lower bound
\[
\rho\ge R_{q,r}:=\binom{q+r+1}{q}.
\tag{7}
\]
Indeed, choose a nonzero coordinate coefficient $\alpha_I$, where $|I|=r$. In exterior multiplication by $\alpha$, take the columns indexed by $q$-subsets $J$ of $I^c$ and rows indexed by $I\cup J$. An entry in column $J'$ and row $I\cup J$ can be nonzero only if $J'\subset I\cup J$. Since $J'$ avoids $I$, this forces $J'=J$. The resulting square submatrix is diagonal, with entries $\pm\alpha_I$, and has size $\binom{n-r}{q}=R_{q,r}$.

Combining (4) and (7) proves the exact rank-stratum deficit
\[
\boxed{\quad
\rho-\dim Y\ge(1-\lambda_{q,r})R_{q,r}>\frac14R_{q,r}.
\quad}
\tag{8}
\]

## Coefficient incidence

Let
\[
\mathcal B_{q,r}(R)
=\{c\in\Lambda^qR:\operatorname{Ann}(c)^r\ne0\}.
\]
This is a closed determinantal locus. Stratify nonzero $\alpha\in A$ by its slice rank. Each rank stratum is conic; on its smooth part the preceding tangent argument applies. For a stratum $Y$ of rank $\rho$, the incidence
\[
\{([\alpha],c)\in\mathbb P(Y)\times B:\alpha c=0\}
\]
has dimension
\[
\dim Y-1+b-\rho
\le b-(1-\lambda_{q,r})R_{q,r}-1.
\]
The finite union over ranks and components gives
\[
\boxed{\quad
\operatorname{codim}_B\mathcal B_{q,r}(R)
\ge(1-\lambda_{q,r})R_{q,r}+1
>\frac14R_{q,r}+1.
\quad}
\tag{9}
\]
The $+1$ comes from projectivizing the nonzero annihilator while keeping the coefficient $c$ affine.

Now return to $\dim V=3q+3$, and put $k=2(q-r+1)$. For each $k$-plane $S$, the quotient map
\[
\Lambda^qV\longrightarrow\Lambda^q(V/S)
\]
is surjective. Hence the preimage of the bad locus has the same codimension as in (9). The relative bad incidence over $\operatorname{Gr}(k,V)$ has dimension strictly smaller than $\dim\Lambda^qV$ whenever
\[
\boxed{\quad
(1-\lambda_{q,r})R_{q,r}+1
>k(3q+3-k).
\quad}
\tag{10}
\]
Projection from the Grassmannian is proper, so the complementary coefficient set is then a nonempty Zariski-open subset on which every indicated quotient is injective.

For all $2\le r\le q-2$,
\[
R_{q,r}=\binom{q+r+1}{q}\ge\binom{q+3}{3},
\qquad
k(3q+3-k)\le\frac{9(q+1)^2}{4}.
\]
The single sufficient inequality
\[
\frac14\binom{q+3}{3}+1>\frac{9(q+1)^2}{4}
\tag{11}
\]
holds for every integer $q\ge50$. Indeed,
\[
\binom{q+3}{3}+4-9(q+1)^2
=\frac{(q+1)(q^2-49q-48)}6+4>0,
\]
because $q^2-49q-48\ge2$ when $q\ge50$. For odd $q$, the stated sufficient threshold is therefore $q\ge51$. Intersecting the finitely many nonempty open subsets for $r=2,\ldots,q-2$ proves (1).

If a nonzero smaller-degree form were killed by a quotient coefficient, it would have a nonzero exterior multiple of degree $r$, still killed by that coefficient. This proves the downward injection assertion.

## Six-plane specialization

For $r=q-2$, the exact dimension ratios are
\[
\frac ab=\frac{q}{2(2q-1)},\qquad
\frac ad=\frac{q-1}{2q-1}.
\]
Thus
\[
1-\lambda_{q,q-2}=\frac{q}{4q-2},
\qquad R_{q,q-2}=\binom{2q-1}{q},
\]
and (10) is exactly (2).

Here is a purely symbolic sufficient estimate for $q\ge7$. Unimodality of binomial coefficients gives
\[
\binom{2q-1}{q}\ge\binom{2q-1}{4}.
\]
Moreover,
\[
\frac14\binom{2q-1}{4}
=\frac{(q-1)(q-2)(2q-1)(2q-3)}{24}
>18(q-1),
\]
since $(q-2)(2q-1)(2q-3)\ge5\cdot13\cdot11>432$. Because $q/(4q-2)>1/4$, inequality (2) follows. This is an inequality for the entire range, not a rank calculation at a finite instance.

## Actual cycle consequence

Let $C$ belong to the open set in (1). Choose any four-plane $U\subset V$ and put
\[
Q=V/U,\qquad b=C\bmod U.
\]
For every two-plane $L\subset Q$, its inverse image in $V$ is a six-plane. Therefore $b\bmod L$ is injective through coefficient degree $q-2$. It follows that
\[
\boxed{\quad
\operatorname{Ann}(b)^q\cap(L)^2=0
\qquad\text{for every }L\in\operatorname{Gr}(2,Q).
\quad}
\tag{12}
\]
To see this directly, write $L=\langle x,y\rangle$ and choose a complement. Any $h\in(L)^2\cap\Lambda^qQ$ is uniquely $xyf$ with $f\in\Lambda^{q-2}(Q/L)$. The equation $bh=0$ becomes $(b\bmod L)f=0$, hence $f=h=0$.

More generally, the same leading-degree argument records the staircase in one formula:
\[
\boxed{\quad
\operatorname{Ann}(b)^q\cap(A)^j=0
\quad\text{if }\dim A=2j-2,\quad2\le j\le q-2.
\quad}
\tag{13}
\]
The inverse image of $A$ in $V$ has dimension $2j+2$, so apply (1) with $r=q-j$. A nonzero cycle in $(A)^j$ has a least $A$-degree at least $j$; every coefficient of that leading component has degree at most $q-j$ and is killed by the quotient coefficient, contradicting injection.

Likewise, on a two-plane quotient $T=V/U_2$ with coefficient $\beta$, one obtains
\[
\operatorname{Ann}(\beta)^q\cap(A)^j=0
\quad\text{if }\dim A=2j,\quad2\le j\le q-2.
\tag{14}
\]
The existing four-plane theorem supplies the adjacent case $j=1$ for all sufficiently large odd $q$, on the intersection of the two coefficient opens.

For the full physical coefficient, the identical leading-degree argument gives
\[
\boxed{\quad
\operatorname{Ann}(C)^{q+1}\cap(S)^{j+1}=0
\quad\text{if }\dim S=2j+2,\quad2\le j\le q-2.
\quad}
\tag{14a}
\]
Its leading coefficient degree is at most $(q+1)-(j+1)=q-j$, so (1) applies. The case $j=1$ is the existing four-plane physical exclusion.

In particular, (12) excludes any nonzero cycle of the form $h=xyf$, and therefore excludes a proposed low-syzygy construction with $h=xyf$ and $u=xyg$. It does not exclude a cycle with only one prescribed linear factor, or a product with a higher-rank bivector.

No conclusion that
\[
S_{q-2}(Q,W)
=\ker\bigl(W\otimes\Lambda^{q-2}Q\longrightarrow\Lambda^{2q-2}Q\bigr)
\]
vanishes or is small is proved here, even when $W=\langle b,h,u\rangle$ is pairwise zero-product and lifts from one fixed three-space before quotienting. The [two-plane syzygy filtration](two-plane-syzygy-filtration.md) still requires a quantitative bound on that collective space for at least one quotient. The new input is the simultaneous actual cycle exclusion (12)–(14), rather than such a collective bound.

## Quotient-lift limitation

There is an actual exterior reason that pointwise quotient regularity cannot imply vanishing of all these syzygy spaces. Let $Q$ have dimension $n=3q-1$, with $q\ge5$ odd, and suppose $b$ is injective in degree $q-1$. This includes a four-plane quotient coefficient on the intersection of the new open set with the existing four-plane open set.

Over $\mathbb P(Q)$, let $\mathcal Q$ be the tautological quotient bundle, of rank $3q-2$. Multiplication by $b$ gives the square bundle map
\[
\Lambda^{q-1}\mathcal Q
\longrightarrow
\Lambda^{2q-1}\mathcal Q.
\tag{15}
\]
Its determinant is a section of $\mathcal O(D)$, where
\[
D=\binom{3q-3}{2q-2}-\binom{3q-3}{q-2}
=\binom{3q-3}{q-1}-\binom{3q-3}{q-2}>0.
\tag{16}
\]
Here $\det(\Lambda^k\mathcal Q)=(\det\mathcal Q)^{\binom{3q-3}{k-1}}$ and $\det\mathcal Q=\mathcal O(1)$. A section of this positive-degree line bundle vanishes somewhere, including the possibility of an identically zero section. Therefore there is a line $\mathbb Cv$ and a nonzero
\[
\alpha\in\operatorname{Ann}(b\bmod v)^{q-1}.
\]
Choosing a complement to $v$, set $h=v\alpha$. Then $h\ne0$ and $bh=0$. Also $h\notin\mathbb Cb$, since otherwise $bv=0$, contradicting the degree-one consequence of the assumed injection.

Put
\[
K=\operatorname{Ann}(b)^q,\qquad e_Q=\binom{3q-1}{q-1}.
\]
Duality turns the degree-$(q-1)$ injection into surjectivity of $b:\Lambda^qQ\to\Lambda^{2q}Q$, hence $\dim K=e_Q$. Since
\[
hK\subset v\Lambda^{2q-1}(Q/v),
\]
the common kernel has dimension at least
\[
\dim\ker(h\wedge-:K\to\Lambda^{2q}Q)
\ge e_Q-\binom{3q-2}{q-1}
=\binom{3q-2}{q-2}>2.
\tag{17}
\]
Choose $u$ in this kernel outside $\langle b,h\rangle$. The three-space $W=\langle b,h,u\rangle$ is pairwise zero-product: its distinct products vanish by construction, and its squares vanish because $q$ is odd.

For every $a\in\Lambda^{q-3}(Q/v)$,
\[
(va)h=0.
\]
These are independent coefficient-rank-one syzygies of degree $q-2$. In particular,
\[
\boxed{\quad
\dim S_{q-2}(Q,W)\ge\binom{3q-2}{q-3}.
\quad}
\tag{18}
\]
This construction works for every $b$ satisfying the stated injection. In particular, it remains available when $b$ comes from a full coefficient for which all the new quotient exclusions hold. The one prescribed factor $v$ in $h$ is consistent with (12), which forbids two prescribed factors.

What has not been established is a lift of this selected $W$ to the prescribed fixed three-space on $T$ before taking the additional two-plane quotient. The construction selects $W$ after fixing $Q$ and a degeneracy line. It therefore refutes a pointwise assertion that every square-zero three-space on $Q$ has $S_{q-2}(Q,W)=0$, but it does not refute the needed assertion that each relevant fixed three-space on $T$ has at least one quotient with sufficiently few low-degree syzygies. That moving-quotient compatibility, or a direct quantitative bound adequate for the syzygy filtration, remains the missing input.
