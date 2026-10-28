# Exact critical shared response classification

Date: 2026-10-28. Status: the entire critical endomorphism space satisfying the accepted decomposable-diagonal constraints is classified, with its exact dimension and its $D$-descent condition. The remaining single odd-principal-image equation is not solved.

The [mixed-response reduction](mixed-response-reduction.md) has already removed every noncritical input and output block on one actual base open. Thus every remaining universal map is an arbitrary endomorphism of $E_p/\mathbb CD$, with $p=2s\ge4$ and $\dim W=3p+2$. The result below describes the full remaining shared-response space. Its operator order grows with $p$; no fixed-order family or equivariance assumption is imposed.

## Statement

Put

$$
E=\Lambda W,\qquad N=3p+2,\qquad D=\omega^{p/2},
\qquad V=E_p/\mathbb CD.
$$

Let $\mathscr S_D\subseteq\operatorname{End}(V)$ consist of the maps $L$ such that

$$
\boxed{[\rho L(\rho)]=0\in E_{2p}/DE_p
\quad\text{for every decomposable }\rho\in E_p.}
\tag{1}
$$

Polarization includes the accepted same-slot Grassmannian-line constraints. After the mixed-response reduction, the shared-carrier spaces impose exactly (1), since the other coefficient rows and columns are zero.

For $\eta\in\Lambda^tW^*$, let $\iota_\eta$ be exterior contraction. Define the normal-order extension

$$
\mathfrak N_t:\operatorname{End}(\Lambda^tW)
\longrightarrow\operatorname{End}(E_p),
\qquad
\mathfrak N_t(\gamma\otimes\eta)(\alpha)
=(\iota_\eta\alpha)\wedge\gamma.
\tag{2}
$$

For $t\le p$, its image is the space of operators of contraction order at most $t$ on $E_p$. The right multiplication convention in (2) fixes the sign.

**Theorem.** Every $L\in\mathscr S_D$ has a unique representative

$$
\boxed{
O=\mathfrak N_{p-1}(A),\qquad
A\in\operatorname{End}(\Lambda^{p-1}W),\qquad
O(D)\in\mathbb CD,}
\tag{3}
$$

where “representative” means that $O$ descends to $L$ on $E_p/\mathbb CD$. Conversely every operator in (3) gives an element of $\mathscr S_D$.

The parameter $A$ is unique, and

$$
\boxed{
\dim\mathscr S_D=
\binom N{p-1}^{\!2}-\binom Np+1.}
\tag{4}
$$

Thus the complete shared-response condition removes the top normal-order component and imposes one explicit evaluation constraint on the remaining components. It does not reduce the operator to a derivation or a bounded contraction class.

## A colon identity retaining the Lefschetz quotient

Let $\rho=y_1\cdots y_p$ be nonzero decomposable, and let $Y=\operatorname{span}(y_1,\ldots,y_p)$. The central Lefschetz map

$$
D:E_{p+1}\longrightarrow E_{2p+1}
\tag{5}
$$

is an isomorphism: the symplectic rank is $3p/2+1$, exactly the sum of $p+1$ and the exponent $p/2$. Also $D:E_p\to E_{2p}$ is injective.

For $z\in E_p$,

$$
\boxed{
\rho z\in DE_p
\quad\Longleftrightarrow\quad
z\in YE_{p-1}+\mathbb CD.}
\tag{6}
$$

Indeed write $\rho z=D\alpha$. Wedging by any $y_i$ gives $D(y_i\alpha)=0$, and (5) gives $y_i\alpha=0$. Hence $\alpha$ is divisible by all $p$ independent factors and equals $c\rho$. Then $\rho(z-cD)=0$, which is equivalent to $z-cD\in YE_{p-1}$. The converse is immediate.

In particular $\rho D\ne0$ for every nonzero decomposable $\rho$. The scalar $c$ in (6) is therefore unique.

## Removing the scalar $D$ response globally

Choose any raw lift $\widetilde L:E_p\to E_p$ of a map satisfying (1). Such a lift has $\widetilde L(D)\in\mathbb CD$. By (6), for every decomposable $\rho$ there is a unique scalar $c(\rho)$ with

$$
\rho\,\widetilde L(\rho)=c(\rho)\rho D.
\tag{7}
$$

The function $c$ is homogeneous of degree one in $\rho$ and is regular on the nonzero Grassmann cone. To verify the needed global conclusion directly, pull it back to the open space of full-rank $N\times p$ frames. The denominator vector $\rho D$ is never zero there, so the coordinate ratios from (7) make $c$ regular on that frame space.

The omitted rank-deficient locus has codimension $N-p+1>1$. A regular rational function on this open subset extends polynomially to the full matrix space: a nonconstant reduced denominator would have a divisorial zero set and could not be supported in the omitted locus. Under a change of frame $g\in\mathrm{GL}_p$, the function transforms by $\det g$. Diagonal changes of frame make the polynomial linear in each column; permutation changes make it alternating. Therefore there is a unique

$$
\ell\in(\Lambda^pW)^*
\quad\text{such that}\quad c(\rho)=\ell(\rho).
$$

Consequently

$$
O=\widetilde L-D\ell
\tag{8}
$$

satisfies the raw identity

$$
\boxed{\rho O(\rho)=0\in E_{2p}
\quad\text{for every decomposable }\rho.}
\tag{9}
$$

It still preserves the line $\mathbb CD$ and still represents $L$.

This raw representative is unique. If $D\ell'$ also satisfies (9), then $\ell'(\rho)\rho D=0$ for every decomposable $\rho$. Since $\rho D\ne0$ and decomposable forms span $E_p$, one has $\ell'=0$.

This argument is the elementary frame version of the fact that degree-one Plücker sections are linear forms on $\Lambda^pW$; no unproved regularity or arbitrary scalar choice is used in removing $D$.

## Normal-order filtration on the full endomorphism space

We use the standard exterior Pieri decomposition, as stated for exterior-power tensor products in [Hunziker–Miller–Sepanski, *Explicit Pieri Inclusions*](https://arxiv.org/abs/1911.11045). Its application here is particularly simple:

$$
\operatorname{End}(\Lambda^pW)
\cong
\bigoplus_{t=0}^{p}\mathcal H_t,
\qquad
\operatorname{highest\,weight}(\mathcal H_t)
=(1^t,0^{N-2t},-1^t).
\tag{10}
$$

Each constituent occurs once. This follows by writing the dual exterior power as $\Lambda^{N-p}W\otimes\det(W)^{-1}$ and applying the skew Pieri rule to two columns. The resulting Young diagrams have two-column overlap $t=0,\ldots,p$; subtracting the determinant weight gives (10).

For completeness, the normal-order maps select precisely the initial summands:

$$
\boxed{
\mathfrak N_t\text{ is injective},\qquad
\operatorname{im}\mathfrak N_t
=\bigoplus_{j=0}^{t}\mathcal H_j
\quad(0\le t\le p).}
\tag{11}
$$

Here is the nonvanishing check needed in using (10). In bidegree $(t,t)$, the trace-free highest tensor is the operator that contracts the last $t$ basis directions and appends the first $t$. On a $p$-form containing those contracted directions and $p-t$ fresh directions, its value is nonzero. Thus the highest constituent $\mathcal H_t$ survives.

The lower constituents are obtained by inserting the invariant identity tensor. Normal ordering that insertion acts, up to its fixed exterior sign, by the nonzero degree factor $p-t+1$ on the preceding order. Equivalently, after $t-1$ contractions the Euler operator acts on degree $p-t+1$. Induction therefore makes the map nonzero on every constituent $0,\ldots,t$. Multiplicity one proves injectivity and (11).

In particular,

$$
\dim\operatorname{im}\mathfrak N_{p-1}
=\binom N{p-1}^{\!2},
$$

and the quotient of $\operatorname{End}(E_p)$ by that image is the single irreducible constituent $\mathcal H_p$.

## Exact raw Grassmannian-diagonal kernel

Every operator in $\operatorname{im}\mathfrak N_{p-1}$ satisfies (9). On a decomposable $\rho$, at most $p-1$ contractions leave at least one of its original factors in the output. Wedging by the full $\rho$ therefore kills the result.

Conversely, the kernel of the raw condition (9) is $\mathrm{GL}(W)$-invariant and contains $\operatorname{im}\mathfrak N_{p-1}$. By (10)--(11), any additional kernel would contain the whole remaining irreducible quotient $\mathcal H_p$. That quotient is detected: take an endomorphism carrying

$$
e_1\cdots e_p
\quad\text{to}\quad
e_{p+1}\cdots e_{2p}.
$$

Its response on the first decomposable vector is nonzero. Hence

$$
\boxed{
\{O\in\operatorname{End}(E_p):\rho O(\rho)=0
\text{ for all decomposable }\rho\}
=\operatorname{im}\mathfrak N_{p-1}.}
\tag{12}
$$

This proves the whole-space assertion, including arbitrary non-equivariant maps. It is not only an inclusion of an explicit differential-operator family.

Combining (8), (11), and (12) proves the normal form and its uniqueness in (3).

## Exact descent constraint and dimension

The remaining condition in (3) is the explicit linear equation

$$
\boxed{
\pi_D\mathfrak N_{p-1}(A)(D)=0,
\qquad \pi_D:E_p\to E_p/\mathbb CD.}
\tag{13}
$$

The evaluation map

$$
\operatorname{im}\mathfrak N_{p-1}\longrightarrow E_p,
\qquad O\longmapsto O(D)
$$

is surjective. Indeed the vectors $\iota_\eta D$, with $\eta\in\Lambda^{p-1}W^*$, span $W$. This can be seen directly by contracting all but one factor of a Darboux monomial in $\omega^{p/2}$; every basis vector occurs. Right multiplication by arbitrary $\gamma\in E_{p-1}$ then spans all of $E_p$.

Thus (13) has rank $\binom Np-1$, proving (4). It also gives the exact symplectic-module sequence

$$
0\longrightarrow\mathscr S_D
\longrightarrow\operatorname{End}(\Lambda^{p-1}W)
\xrightarrow{\ \pi_D\operatorname{ev}_D\mathfrak N_{p-1}\ }
E_p/\mathbb CD\longrightarrow0.
\tag{14}
$$

The sequence splits as a finite-dimensional symplectic representation. Equivalently, the character of the full allowed space is the character of $\operatorname{End}(\Lambda^{p-1}W)$ minus one copy of each nontrivial primitive summand in $E_p/\mathbb CD$. This keeps the $D$ constraint rather than silently treating all order-$p-1$ operators as descending.

For large $p$ in the present relation $N=3p+2$, the leading dimension is approximately one quarter of $\binom Np^2$. The remaining space is therefore still exponentially large. The identity map and symplectic derivations occur in it, but do not exhaust it.

## Remaining actual principal-image equation

The accepted [mixed-response theorem](mixed-response-reduction.md) reduces the actual universal-map problem further to one odd base coefficient $a_0\in E_{p+1}$. In the normal form above, the unresolved condition is exactly

$$
\boxed{
[\theta\,\mathfrak N_{p-1}(A)(\theta)]
\in a_0E_{p-1}\subset E_{2p}/DE_p
\quad\text{for every }\theta\in E_p,}
\tag{15}
$$

together with (13). The other three base coefficients do not enter this remaining response equation. The parameter $A$ in (15) may depend arbitrarily on the actual base.

Classification (3) is necessary and sufficient for the shared-carrier constraints after the accepted pure-critical reduction. It does not prove that (15) has no nonzero solution. In particular, contraction order $p-1$ is not fixed as the interaction order grows, and the invariant, derivation, and constant-contraction exclusions apply only to their previously established subspaces.

A possible complete continuation is to recover the projected decomposable locus from the rank structure of the critical multiplication tensor after division by $a_0E_{p-1}$. A universal $L$ generates a linear flow fixing that quadratic tensor, and hence preserves its rank strata. To infer an exterior linear automorphism from this, one must first prove that the relevant rank locus survives the actual principal quotient and is exactly the required Grassmannian locus. No such reconstruction is assumed here.

The result established in this note is the exact full shared-response normal form, its unique $D$-compatible representative, and the dimension formula (4). The final principal-image equation, levelness, and universal RC remain unresolved. No finite exterior rank calculation or parameter enumeration is used.

## Subsequent result

The remaining pure critical principal-image equation is subsequently eliminated in [principal-order-descent.md](principal-order-descent.md), for every $p=2s\ge4$ on one actual generic base open and with arbitrary base dependence of the operator. Together with the mixed-response reduction, this proves that the full coefficient-linear universal response has zero kernel. [grassmannian-normal-gap.md](grassmannian-normal-gap.md) supplies an alternative proof through the complete projected source-rank gap. Both new derivations await separate independent review. The proofs above are unchanged; passage from a general pencil or global section to such a universal coefficient-linear map, and universal RC, remain open.
