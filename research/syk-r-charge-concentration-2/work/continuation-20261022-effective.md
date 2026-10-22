# Effective component continuation

Date: 2026-10-22. This is the fourth general-theory batch on this date, following [the coefficient-saturation record](continuation-20261022-saturation.md) and commit b1d736b. The [entry](../ENTRY.md) was reread in full. The complete RC proposition remains neither proved nor refuted. The research objective stays active, with no change to the established parameter coverage. No finite-parameter enumeration or numerical rank computation was performed.

## Main advance

The preceding square-zero argument proved that the linear-factor locus is the unique largest component in sufficiently large ambient dimension at fixed exterior degree, but supplied no effective threshold. This batch treats the leading input types directly at the needed dimension $n=3p$.

Let $p\ge6$ be even, and write

$$
L_p=\{\alpha\in\Lambda^p\mathbb C^{3p}:\alpha\text{ has a linear factor}\},
\qquad
\ell_p=\dim L_p=\binom{3p-1}{p-1}+3p-1.
$$

The [top-input theorem](square-zero-top-input.md) analyzes a weight-$p$ square-zero covariant in the finite cover from [the preceding structural theorem](square-zero-odd-strength.md). Once degree-$(p-1)$ inputs have been removed from factorless outputs, the coefficients of the even degree-$(p-2)$ inputs are bivectors with pairwise zero products. Their span is a triangle or a star.

The full triangle carrier has dimension at most

$$
3(3p-3)+3\binom{3p-3}{p-2}+\binom{3p-3}{p-3}<\ell_p.
$$

For a star with $r$ independent spokes, a normal form over a flag is

$$
\alpha=xA_Y+xh+Pd,
\qquad P=y_1\cdots y_r,
\qquad h\in\Lambda^{p-1}T,quad d\in\Lambda^{p-r}T,
\qquad hd=0,
$$

where $\dim T=m=3p-r-1$ and $A_Y$ has at least one factor from $Y=\langle y_1,\ldots,y_r\rangle$. A factorless output requires $d\ne0$ and an independent evaluated flag.

The decisive estimate is on the entire zero-product incidence, including every rank stratum. Put

$$
A=\binom m{p-1},\qquad B=\binom m{p-r},\qquad C=\binom m p,
\qquad R_p=\binom{2p-1}{p-1},\qquad
\lambda_r=1-\frac BA-\frac BC.
$$

The three-slot exterior tensor has scalar Gram operators. A tangent space to a constant wedge-rank stratum, its right kernel, and its left kernel annihilate that tensor; the corresponding projection inequality bounds their normalized dimensions by two. Therefore

$$
\dim\{(h,d):d\ne0, hd=0\}\le A-\lambda_rR_p
\quad\text{when }\lambda_r>0.
$$

For every $2\le r\le p$, one has $\lambda_r\ge p/(4p-2)$. After adding the free $A_Y$ and flag dimensions, this gives

$$
\boxed{\dim\mathcal S_r\le\ell_p-\frac{p(p+2)}2.}
$$

Thus all higher-rank stars have dimension too small to dominate the component containing $L_p$. The bound is independent of the number of inputs or ordinary parameters in the structural cover.

The surviving rank-one normal form is

$$
\alpha=xyE+xh+yd,
\qquad h,d\in\Lambda^{p-1}T,quad\dim T=3p-2,quad hd=0.
$$

Further dimension arguments remove proportional pairs, every positive-degree common wedge factor, every pencil with a member having a linear factor, and every pencil with a nonzero member supported on at most $2p-2$ variables. The remaining incidence $J_p$ consists of independent coprime pairs whose entire nonzero pencil is line-factor-free and has support at least $2p-1$. A sufficient bound is

$$
\dim J_p\le\binom{3p-2}{p-1}-(3p-2).
$$

It remains unproved. This residual equation cannot be discarded as an artifact of the upper bound: actual universal star covariants realize every such finite exterior pair.

## Moving quotient

The [moving-quotient theorem](moving-quotient-star-exclusion.md) addresses actual generic cycles rather than dimensions of the whole square-zero locus. Set $p=q+1$ and $N=3q+3$. Accepted lower-gap seeds, conormal-shadow codimension growth, and the dimension of a Grassmannian yield one coefficient open controlling every relevant quotient simultaneously.

For odd $q\ge15$, no nonzero degree-$p$ cycle lies in $(U)^2$ for any three-plane $U$. For odd $q\ge21$, every cycle in a higher-rank star has a linear factor. Sharper branchwise thresholds are recorded in the theorem. These conclusions are uniform over carriers chosen after the physical coefficient, rather than only over one fixed carrier.

For every odd $q\ge5$, all two-plane quotients are simultaneously injective through degree $q-1$. Write $U=\langle x,y\rangle$, $T=V/U$, and

$$
C=C_0+xA+yB+xyD,
\qquad \alpha=xyE+xh+yd.
$$

The cycle equations are exactly

$$
C_0h=C_0d=0,
\qquad C_0E=Bh-Ad.
$$

The last equation determines $E$ uniquely. Consequently the highest-degree free input in the formal star contributes no additional fiber dimension once $C,U,h,d$ are fixed. More intrinsically,

$$
H_C^{q+1}[(U)]\cong\ker\left[
(H_{C_0}^q)^2\xrightarrow{\ \kappa\ }H_{C_0}^{2q-1}\right],
\qquad
\kappa([h],[d])=[Ad-Bh].
$$

Here the left side is the subspace admitting representatives in the ideal $(U)$. A nonboundary such cycle requires a bad critical quotient $H_{C_0}^q\ne0$. Generic full-coefficient cycle identities additionally impose $hd=0$. No dimension bound for all moving bad quotients and their compatible pencils has yet been obtained. The known quotient injection stops at degree $q-1$ and cannot be promoted to the missing degree $q$ without a new argument.

## Cubic coefficient

The [next-input reduction](square-zero-cubic-coefficient-reduction.md) treats even $p\ge8$ and odd inputs $t_j$ of degree $p-3$:

$$
F=\sum_jt_jG_j+F_0,
\qquad G_iG_j=0,quad G_jF_0=0.
$$

A cubic coefficient can contain an independent degree-three input, a degree-one-times-degree-two term, or only products of degree-one inputs. The first case reduces to one common cubic factor. In the second, the rank-one matrix alternative and an explicit Koszul contraction give

$$
F=GT+\nu Q,
\qquad
G=\sum_{i=1}^r x_i y_i+H,
\qquad HQ=0,quad \nu=x_1\cdots x_r.
$$

For $r\ge2$, actual physical factors and the carrier supply a dimension bound below $\ell_p$. For $r=1$, first gauging $T$ to the quotient by $x$ is essential; the nonzero-cubic wedge-rank lower bound then gives the same strict conclusion. These counts absorb arbitrary input and coefficient multiplicities. They eliminate all but the pure exterior cubic coefficient spaces at this input degree.

The remaining pure cubic spaces satisfy $G_iG_j=0$ and have a common annihilator containing $F_0$. A further sufficient criterion removes dense triangle spaces: if $X=A\oplus B$, $\dim A=3$, $b=\dim B\ge p+1$, and the projection of the coefficient space to $\Lambda^2A\otimes B$ has dimension greater than $2b+p-1$, then its common annihilator in degree $p$ lies in $(\Lambda^2A)$. Every output is therefore in the already excluded triangle carrier. Sparse triangle and nontriangle spaces remain. Their annihilators need not be generated by the cubics, so the Koszul normalization does not extend automatically. Parameterizations using only still lower-degree inputs also remain.

The auxiliary [cubic quotient theorem](factorless-cubic-quotient-rank.md) proves that every cubic without a linear factor retains that property in a six-dimensional quotient; six is optimal. Degeneration to that quotient and top-wedge duality give the sharp simultaneous bound

$$
\operatorname{rank}(H:\Lambda^d\mathbb C^n\to\Lambda^{d+3}\mathbb C^n)
\ge\binom{n-3}{d}+3\binom{n-5}{d-1}.
$$

The note also calculates cohomology multiplication in two explicit six-dimensional models. For the sum of two complementary volumes, square-zero degree-two classes are rank-one matrices and a zero-product linear subspace has dimension at most three. For the specified unstable model, there is a three-dimensional product radical and a symmetric-matrix summand; the sharp linear bound is four. An explicit degeneration connects the two while keeping cohomology dimensions fixed. This is not an exhaustive classification theorem. It prevents transporting the first product bound solely by constancy of those dimensions. Shared odd coefficients must also remain shared: replacing products $t\ell_i$ by independent even inputs would erase their actual relations.

## Principal hook

The appended [hook factorization](upper-torsion-image.md#principal-hook-factorization) sharpens the separate coefficient-torsion route. On the lower-gap open through degree $q-1$, for odd $q\ge5$, define

$$
K_j=\ker(V\otimes\Lambda^jV\to\Lambda^{j+1}V),
\qquad E=H^{2q}(K_\bullet,C\wedge-).
$$

This actual principal module has a two-term free resolution. Its dual exact sequence identifies the simultaneous tuple correction with

$$
\Psi(M)=\Psi(T)
\quad\Longleftrightarrow\quad
\operatorname{im}\bigl(E^*\to H_{\mathrm{lo}}^*\bigr)=L,
\qquad L=M/T.
$$

Here $M$ is local top cohomology and $T$ its coefficient torsion. The restriction map comes from the explicit inclusion

$$
[\eta]\longmapsto
\left[\frac1{q+1}\sum_i e_i\otimes(\iota_iC)\eta\right].
$$

The formula and resolution give a concrete extension problem. They do not yet prove the restriction surjective onto $L$. Contracting already existing simultaneous primitives recovers this formula, so using it to assume those primitives would be circular.

## Remaining question

The first uniform missing group is still $H_C^{q+1}$ at $N=3q+3$; propagation to every later dimension remains necessary as well. The effective component argument has removed specific potential dominant branches, rather than proved the complete component bound.

* The geometric route needs the remaining rank-one pencil incidence and pure cubic or lower-input branches. The explicit threshold $n=3p$ is retained throughout; the earlier eventual theorem is not substituted for it.
* The actual-cycle route needs control of the moving compatibility kernels $\ker\kappa_{C,U}$. The free top input has disappeared, but the bad quotient and its cohomology remain.
* The coefficient route needs restriction surjectivity for the principal hook module or a property forcing the paired BGG module to vanish. The earlier actual saturation obstruction remains valid.

All claims are research deductions awaiting review. The entry prioritizes exploration; no independent review or replay of unchanged certificates was commissioned. The batch records four new mathematical notes and extends the existing upper-torsion note. All delegated work reached a terminal state. Input files, the older research unit, repository instructions, and retained large artifacts were left unchanged.

The subsequent [exceptional-quotient continuation](continuation-20261022-exceptional.md) extends scalar action bounds uniformly to every moving exceptional two-plane quotient, narrows the remaining pencil and cubic carrier cases, and gives an exact supported-coefficient correction criterion. Its high-cohomology and higher-layer obstructions remain unresolved.
