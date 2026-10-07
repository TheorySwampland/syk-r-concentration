# Repair of the pure two-form stratum

Date: 2026-10-07. Author: Lacia, `/root/generic_obstruction`. Analytic contributor: `/root/generic_obstruction/primary_pair_analytic`, with its contributor `vector_rank_bound`. Status: complete analytic source awaiting a fresh whole-source review. Contributors checked the rank inequalities and actual quotient geometry and are not fresh reviewers. No numerical rank trial, matrix construction, coefficient search, finite parameter enumeration, or certificate replay was performed. The Markdown style skill is applied.

The actual odd coefficient removes the entire residual pure-two-form stratum from the generic mixed bad incidence in every standard weighted block of odd order at least five. For all but the longest weighted length, the conclusion holds over every fixed good old tuple and every fixed primary pair. For the longest length, the proof varies the old tuple and uses the actual cycle equation as a coefficient codimension. This closes a stratum left open in the pause handoff; it does not control all bottom classes or establish unrestricted induction.

## Statement and parameter

Work over $\mathbb C$. Use the standard weighted parameters

$$
q=2h+3\ge5,\qquad 1\le r\le h+1,\qquad s=2K,
\qquad \ell=K-h+r-2,
$$

and let

$$
A=\mathbb C[t]/(t^r)\otimes\Lambda X,
\qquad |t|=2,\qquad \dim X=s.
$$

Assume the good-old open

$$
\Omega=\{D\in A^q:\operatorname{supp}H_D
\subseteq[\ell,\ell+q-1]\}
$$

is nonempty. This is a hypothesis, not a new existence claim for every block. Put $U_D=H_D^\ell$, $P=A^{q-1}$, and $Q=A^{q-2}$. The reviewed extension is $D+xB+yC+xyE$, with $(B,C,E)\in P^2\times Q$.

For $0\ne a\in U_D$, let

$$
L_a=\{v\in X:va=0\text{ in }H_D^{\ell+1}\}.
$$

The stratum considered here has $\dim L_a=\ell-2$. If $\ell<2$, it is empty and all assertions about it are vacuous. Otherwise set

$$
k=\ell-2,\qquad n=s-k,\qquad
\delta=q-2r+2=2(h-r+2)+1\ge3.
$$

The parameter identities give

$$
n=k+\delta+3.
\tag{1}
$$

The accepted multivector restriction theorem identifies

$$
a=\operatorname{vol}(L_a)b,
\qquad b\in H_{D\bmod L_a}^{2},
$$

up to the determinant-line factor. The **pure two-form stratum** $S_D$ consists of those classes for which $b$ is represented by a two-form $0\ne\omega\in\Lambda^2(X/L_a)$, with zero scalar $t$ coefficient. This property is intrinsic in the quotient and independent of lifts.

Let $\mathcal B$ be the set of $(D,B,C,E)$ for which the complete bottom stack has a nonzero kernel class in $S_D$. Then:

* For every permitted $q\ge5$ and $r$, the closure of $\mathcal B$ is a proper subset of $\Omega\times P^2\times Q$. Thus a generic old tuple and generic actual coefficient triple have no bad class in this stratum.
* If $\delta\ge5$, equivalently $r\le h$, fix any $D\in\Omega$ and any actual primary pair $(B,C)$. A nonempty open of $E\in Q$ removes every class of this stratum from the complete bottom kernel, with the fixed actual secondary operation retained.
* When $\delta=3$, equivalently $r=h+1$, the first assertion uses variation of $D$. It does not assert the second conclusion for every special fixed old tuple or fixed primary pair.

These are partial-stratum assertions. The complete bottom stack may still have a kernel represented by a different class stratum.

## Actual quotient and its incoming line

Write $L=L_a$, $Y=X/L$, $F=D\bmod L$, and $A_Y=\mathbb C[t]/(t^r)\otimes\Lambda Y$. The restriction theorem gives $H_F^{<2}=0$. In particular $F\ne0$. There are no incoming boundaries in degrees two or three because $q\ge5$. Thus $b=[\omega]$ has a unique literal degree-two representative with zero $t$ term, and its cycle condition is

$$
F\omega=0.
\tag{2}
$$

The quotient class has zero vector annihilator: any additional annihilator would lift, using the restriction theorem's next-degree injection, to a vector outside $L$ annihilating $a$. Consequently $\omega$ has rank at least four. Indeed, a rank-two two-form is decomposable and is annihilated by its two support vectors, whereas multiplication $Y\to\Lambda^3Y$ by a rank-at-least-four two-form is injective. The latter follows directly on its symplectic support and its complementary exterior factor, or by the rank-four calculation below and degeneration.

For any degree $p$, denote the raw weighted multiplication rank by

$$
R_\omega(p)=\operatorname{rank}
\bigl(\omega:A_Y^p\longrightarrow A_Y^{p+2}\bigr).
$$

The odd-action target for the quotient class is $H_F^q$. Equation (2) makes every element of $\omega A_Y^{q-2}$ an $F$-cycle. Its actual incoming boundary space is the single nonzero line $F A_Y^0=\mathbb CF$. Therefore

$$
\dim\bigl(A_Y^{q-2}b\bigr)
=R_\omega(q-2)-
\dim\bigl(\omega A_Y^{q-2}\cap\mathbb CF\bigr)
\ge R_\omega(q-2)-1.
\tag{3}
$$

This is exactly the odd evaluation rank $\epsilon_D(a)$ on the original class. To see why no additional old boundary is lost, apply the accepted next-degree restriction injection at $j=\ell+q-3$:

$$
\det L\otimes H_F^q\hookrightarrow H_D^{\ell+q-2}.
\tag{4}
$$

The coefficient restriction $A^{q-2}\to A_Y^{q-2}$ is surjective, and multiplication by a term containing a vector of $L$ vanishes on its volume. Thus (4) identifies the entire quotient coefficient image with the actual old one. Formula (3) does not replace the old incoming quotient by an ambient exterior map.

## Rank-four lower bound

Let $\omega_4$ have rank four. Split $Y=S\oplus Z$ with $\dim S=4$ and $\omega_4=e_1e_2+e_3e_4$. Its multiplication ranks on $\Lambda^aS$, for $a=0,1,2$, are $1,4,1$, and all other ranks are zero. Thus on the ordinary exterior algebra of $Y$,

$$
r_4(p)=\operatorname{rank}(\omega_4:\Lambda^pY\to\Lambda^{p+2}Y)
=\binom{n-4}{p}+4\binom{n-4}{p-1}+\binom{n-4}{p-2}.
\tag{5}
$$

As usual, a binomial coefficient outside its allowed range is zero. Equivalently,

$$
r_4(p)=[z^p](1+z)^{n-4}(1+4z+z^2),
\qquad r_4(1)=n,\qquad
r_4(3)=\binom n3-5n+16.
\tag{6}
$$

Every two-form of rank at least four degenerates to $\omega_4$: in a symplectic normal form retain two pairs and scale the remaining pairs to zero. All nonzero parameters are in the same rank orbit. Rank cannot increase under specialization, giving the simultaneous lower bounds

$$
R_\omega(p)\ge\sum_{j=0}^{r-1}r_4(p-2j).
\tag{7}
$$

No coefficient of $D$ is changed by asserting (7); it is a raw-rank bound used pointwise for each actual two-form in (2).

The sequence $r_4(p)$ is symmetric and unimodal, of total degree $n-2$. Indeed, both $(1+z)^{n-4}$ and $1+4z+z^2$ have nonnegative symmetric unimodal coefficients. Convolution preserves this property: each such sequence is a nonnegative sum of indicator sequences of intervals with the same center, and the convolution of two interval indicators is symmetric and unimodal. Hence

$$
r_4(p)\ge r_4(3)\qquad(3\le p\le n-5).
\tag{8}
$$

This elementary estimate replaces any finite rank or parameter enumeration.

## Every fixed old tuple when the minimal exterior degree is at least five

Assume $\delta\ge5$. By (1), $n\ge8$ and $k\le n-8$. In (7) for $p=q-2$, retain its last summand, whose ordinary exterior degree is $\delta-2$. Equations (1) and (8) show

$$
R_\omega(q-2)\ge r_4(\delta-2)\ge r_4(3),
\qquad 3\le\delta-2=n-k-5\le n-5.
$$

The following strict inequality is uniform:

$$
\begin{aligned}
r_4(3)-\left(kn+\binom n2\right)
&\ge\binom n3-5n+16-
\left(n(n-8)+\binom n2\right)\\
&=\frac{n^3-12n^2+23n+96}{6}\\
&=\frac{(n-8)^3+12(n-8)^2+23(n-8)+24}{6}>0.
\end{aligned}
\tag{9}
$$

For a fixed $D$, the class stratum is parametrized by a $k$-plane $L$ and a projective two-form on its $n$-dimensional quotient. Restricting to the cycle equation and the exact annihilator can only decrease its dimension. Consequently

$$
\dim S_D\le kn+\binom n2-1.
\tag{10}
$$

Equations (3) and (9) imply that the actual odd evaluation rank at every class exceeds this entire dimension bound.

Now fix $(B,C)$ and let $K_{B,C}\subset U_D$ be their common primary kernel. Its actual secondary is a fixed linear map $\kappa:K_{B,C}\to H_D^{\ell+q-2}$. For a projective class in $S_D\cap\mathbb P(K_{B,C})$, the equation

$$
Ea=-\kappa(a)
\tag{11}
$$

has either no solution in the actual $Q$ or an affine solution space of codimension $\epsilon_D(a)$. After a finite rank stratification, (9)--(10) make the union of these bad fibers have dimension strictly below $\dim Q$. Its coefficient image has a proper closure. The complement is a nonempty open of $E$ avoiding the entire class stratum. The stratum need not be closed or projective; the strict dimension bound, rather than an unsupported properness claim for its projection, supplies this open.

This proves the fixed-old assertion, including arbitrary fixed actual secondary terms. It also proves the generic total-parameter assertion in this range.

## Moving-old cycle codimension for the longest length

Assume $\delta=3$. Then $q=2r+1\ge5$, so $r\ge2$, and (1) gives $n=k+6\ge6$. The two degree lists in (7) give

$$
R_\omega(q-2)\ge r_4(1)+r_4(3),\qquad
R_\omega(q)\ge r_4(3).
$$

Thus

$$
\begin{aligned}
R_\omega(q)+R_\omega(q-2)
-\left(kn+\binom n2\right)
&\ge n+2r_4(3)-\left(n(n-6)+\binom n2\right)\\
&=\frac{2n^3-15n^2-11n+192}{6}\\
&=\frac{2(n-6)^3+21(n-6)^2+25(n-6)+18}{6}>0.
\end{aligned}
\tag{12}
$$

Here both raw ranks are needed. They enter different actual conditions, whose joint dimension count is as follows.

Let $M=\dim A^q$, so the nonempty old-good open has dimension $M$. Fix a two-form rank $2a\ge4$. Over the $k$-plane Grassmannian and this projective rank stratum, the restriction $D\mapsto D\bmod L$ is surjective onto $A_Y^q$. The cycle equation (2) is linear in this quotient and imposes exactly $R_\omega(q)$ independent conditions. Raw ranks depend only on the two-form rank, so they are constant on this parameter stratum. The incidence of old coefficients, $L$, and $[\omega]$ therefore has dimension at most

$$
M+kn+\binom n2-1-R_\omega(q).
\tag{13}
$$

Intersecting with $\Omega$ and imposing the exact-annihilator condition preserves this upper bound. Mapping to the cohomology class cannot increase dimension. Algebraic cohomology charts exist because the good support fixes the old differential ranks; the determinant line of $L$ only rescales the projective class.

Put $p=\dim P$ and $e=\dim Q$. Over any class parameter in (13), imposing the two primary equations leaves a space of primary pairs of dimension at most $2p$. On it, the intrinsic secondary is retained. For each such pair, (11) again has an empty fiber or an affine $E$ fiber of dimension at most $e-(R_\omega(q-2)-1)$. Hence this rank stratum contributes total bad incidence of dimension at most

$$
M+2p+e+kn+\binom n2
-R_\omega(q)-R_\omega(q-2).
\tag{14}
$$

By (12), this is strictly smaller than $M+2p+e$, the dimension of the full actual old-and-new coefficient space. There are finitely many two-form ranks. The finite union of their coefficient images consequently has proper closure. This proves the generic total-parameter assertion.

This calculation neither quotients the secondary by the global primary kernel nor regards it as an independent coefficient. It only uses the actual affine equation (11) after the primary equations, allowing its fiber to be empty. It also does not subtract the cycle codimension from the dimension of the stratum over every special fixed $D$: the subtraction in (13) is in the moving old parameter space. Projection of the resulting nonempty total open gives a nonempty old open with the corresponding generic-fiber conclusion.

## Scope and source binding

The new statement is the uniform removal of the pure two-form residual-degree-two stratum. Its proof uses only accepted restriction and actual-stack premises. It does not assume any unreviewed conclusion from `low-odd-rank-handoff.md` or from the nearby-secondary table. Those frozen files were not edited. A bounded archive search found the preliminary pure-two-form rank estimate in the handoff; the missing uniform comparison and the two different fixed-old/moving-old conclusions are supplied here.

The cubic case is deliberately outside the theorem. When $q=3$, the longest length has $r=1$, so the two terms used in (12) are unavailable. No conclusion about that case is inferred by extrapolation. For $q\ge5$, residual degree at least three and the other remaining class strata are not controlled by this source. Generic avoidance of one class stratum is not a proof that the complete bottom stack is injective.

The complete current restriction source and its complete joint review were read. The full mixed-incidence source, its complete review, and the exact weighted criterion with its whole review were read in the preceding work and their unchanged hashes checked again. The current entry, input guide, canonical result, and pause checkpoint were read for the accepted scope. No old certificate was replayed.

| Source or review, relative to the research unit | SHA-256 |
| --- | --- |
| `msg/multi-vector-restriction-and-cubic-twelve-repair.md` | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` |
| `msg/two-variable-kernel-fiber-and-restriction-review.md` | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

A fresh complete-source audit is required before promotion. No existing frozen source, review, input, aggregate, or certificate was modified, and no commit was made.
