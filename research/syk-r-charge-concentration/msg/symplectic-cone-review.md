# Symplectic cone review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS** for the complete frozen exploratory source and its two supporting proofs. The exact quotient reduction, restricted-family obstructions, two-volume rank formula, and stated generic rank lower bound are valid. They do not establish generic strong success for unrestricted mixed coefficients when $q\ge5$, or any new RC range.

## Source binding

All three new sources below were read completely, including the independent primitive-block proof. Their SHA-256 bindings were checked directly. No source was edited, and the optional cubic modular computation was not rerun.

| Artifact | SHA-256 |
| --- | --- |
| [Complete main source](symplectic-cone-progress.md) | `66e03c10073a1c12482176b2d6d828aea112037b370993baedca57b75c448678` |
| [Independent type derivation](symplectic-type-probe.md) | `3c62bab4f53e88d79314a5aa361b8d9586f9e8bba1a3a7ed63acc49d6dc4841f` |
| [Independent primitive-block proof](../work/symplectic-two-volume-rank.md) | `b0745d98dd58d912a55ba51d4e4fce25419894d6baac8fcabf0cce445ab9a307` |
| [Accepted cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |

The strong-locus statement in the accepted cubic theorem was inspected for the final $q=3$ deduction. Its old finite certificates are accepted dependencies and were not replayed. The fixed baseline definitions of the closed window, zero-index endpoint, and genericity remain the scope standard.

## Exact middle reduction

Write $q=2k+1$, $m=3k+2$, $\dim W=2m=3q+1$, $N=3q+2$, and $C=\eta+z\omega^k$. The source degree is $q+1=m-k$, so linear symplectic Lefschetz gives the actual isomorphism

$$
A=L^k:\Lambda^{q+1}W\longrightarrow\Lambda^{2q}W.
$$

For $u\in\Lambda^{q+1}W$ and $v\in\Lambda^qW$, the literal formula

$$
C(u+zv)=\eta u+z(L^ku-\eta v)
$$

has the correct sign: moving $z$ past the odd form $\eta$ contributes minus. Thus $u=A^{-1}(\eta v)$ in the kernel, and the remaining equation is exactly $R_\eta(v)=0$. This proves the kernel identification and the rank identity independently of the pairing conventions in the displayed Schur block.

The bilinear form $S_\eta(v,w)=\int_W F_\eta(v)L^kF_\eta(w)$ is symmetric because both $F_\eta(v)$ and $F_\eta(w)$ have even degree $q+1$. It represents the residual map under wedge duality, up to a common harmless sign.

The incoming boundary identification is exact. The boundaries $Cw$ correspond to $L^kw$, and $Cz$ corresponds to $-\eta$. Moreover $F_\eta(L^kw)=\eta w$ and $F_\eta(\eta)=0$. Consequently

$$
H_C^{q+1}\simeq\ker R_\eta/(L^kW+\mathbb C\eta).
$$

Injectivity of $L^k$ on $W$ gives boundary dimension $N$ when $\eta\notin L^kW$, and $N-1$ in the exceptional subspace. The main source correctly keeps these cases separate. Thus nondegeneracy of the descended symmetric form is precisely the endpoint-vanishing question; it is not by itself an all-degree or universal concentration assertion.

## Shift and primitive condition

The shift identity is exact. Adding $L^k\ell$ changes $F_\eta(v)$ by $\ell v$; in $R_\eta$ the two cross terms cancel because $\eta\ell=-\ell\eta$, and the remaining quadratic term contains $\ell^2=0$. Both $R_\eta$ and its boundary space are unchanged. Thus the coefficient quotient by $L^kW$ is justified algebraically as well as by the coordinate change involving $z$.

The common-factor obstruction is also correct. If $\eta\in L^a\Lambda^{q-2a}W$, then $C=L^a\kappa$ with nonzero odd $\kappa$ of degree $d=q-2a$. Since $\kappa^2=0$, the image $\kappa\Lambda^{q+1-d}V$ lies in the middle kernel. For any nonzero coefficient $\kappa_I$, the proposed minor is genuinely diagonal: if a column $J'$ disjoint from $I$ lies in a row $I\cup J$, then equal cardinalities force $J'=J$. It therefore gives kernel dimension at least $\binom{N-d}{q+1-d}$.

Subtracting at most $N$ incoming dimensions yields the claimed positive cohomology lower bound. The numerical reduction $r=2a+1$, $n=N-d=4k+4+2a$ satisfies $3\le r\le n/2$, so the displayed comparison with $\binom{4k+6}{3}>N$ is valid. The argument also covers the exceptional incoming-rank case. It rules out forms with no top primitive component, while leaving generic mixed $\eta$ unconstrained by this obstruction.

The inverse formula has the correct coefficient. On $L^{k+j}P^{2k+2-2j}$, applying the lowering operator $k$ times produces

$$
\left(\frac{(k+j)!}{j!}\right)^2L^jP^{2k+2-2j}.
$$

The source eigenvalues of $L\Lambda$ are $j(k+j+1)$ and are distinct. Hence the stated projectors and inverse are valid. Neither this identity nor the Schur form gives a positive definite pairing; the main source correctly makes no positivity inference.

## Type obstruction

For $\eta=\eta_X+\eta_Y$ with both pure components nonzero, the two images of source bidegree $(k,k+1)$ have distinct target bidegrees. Their kernel intersection is precisely the tensor product of the two component kernels. The first component map has rank at most $m$, and the second has rank one by top-wedge duality. The swapped bidegree is disjoint and supplies the second copy.

These kernels survive the boundary quotient. Their bidegrees exclude the $\eta$ line; if $L^kw$ belongs to their sum, then $L^k(\eta w)=0$. Lefschetz forces $\eta w=0$, and the distinct cross bidegrees force $w_X=w_Y=0$. Therefore no incoming class was counted in the lower bound

$$
2\left(\binom{3k+2}{k}-(3k+2)\right)
\left(\binom{3k+2}{k+1}-1\right).
$$

Direct arithmetic agrees with $2200$, $101332$, and $3949974$ for $q=5,7,9$. The bound is positive for $k\ge2$ and zero for $k=1$, exactly as stated. It requires no complex conjugation, and shift invariance extends it after every $L^k\ell$ addition.

With only one pure component, $R_\eta$ sends bidegree $(a,b)$ to $(a+m,b-k)$ and therefore vanishes whenever $a\ge1$. The resulting rank and positive cohomology bounds are valid, including $q=3$. These are obstructions to the restricted type families, not to the whole symplectic slice.

## First-gap dependency

The cone exact sequence has the correct neighboring degrees:

$$
0\to\operatorname{coker}(L^k:H_\eta^1\to H_\eta^q)
\to H_C^{q+1}
\to\ker(L^k:H_\eta^{q+1}\to H_\eta^{2q})\to0.
$$

The injective degree-one witness with two nonzero pure components proves that $H_\eta^1=0$ holds on a nonempty open of the full $\eta$-space. On that open, the first cokernel is $H_\eta^q$. The other two old cohomology degrees are dual because they sum to $3q+1$; the induced $L^k$ pairing is symmetric since its two arguments have degree $q+1$.

Consequently generic endpoint vanishing in this fixed slice requires both the old first-gap exactness and nondegeneracy of the induced cohomology pairing. Ordinary exterior-algebra Lefschetz does not establish this second condition for arbitrary $\eta$. The source states this dependency accurately.

## Two-volume homological proof

For $\eta=A+B$ on two active $q$-spaces and spectator space $T$ of dimension $q+1$, the one-volume complexes pair only degree zero with the volume. Künneth therefore gives the old homology as the interior active bidegrees tensored with $\Lambda T$. Multiplication by the cross symplectic form is ordinary multiplication followed by projection: a term reaching active degree $q$ is an incoming boundary.

The projected Lefschetz argument is valid. A primitive active string starting at $(a,b)$ ends at $(q-b,q-a)$. If $a,b\ge1$, the whole string is retained. If either is zero, precisely the two end entries are removed, or the short string disappears. For $a=b=0$ the same description applies. Every retained string remains centered at total degree $q$, and its raising maps between successive entries are nonzero. Giving each retained string the corresponding finite-dimensional $\mathfrak{sl}_2$ structure and tensoring with the spectator Lefschetz representation makes the total raising map Lefschetz about degree $(3q+1)/2$.

It follows that the actual homology map $L^k:H_\eta^{q+1}\to H_\eta^{2q}$ is an isomorphism at this special coefficient. The cone endpoint dimension is therefore exactly the old first-gap dimension. Expanding its Hilbert polynomial gives

$$
h_\eta^q=\binom{3q+1}{q}-2\binom{2q+1}{q}+q+1,
$$

and subtracting this and the $3q+2$ incoming dimensions from $\binom{3q+1}{q}$ yields residual rank $2\binom{2q+1}{q}-4q-3$.

An independent subaudit by `/root/pfaffian_review/symplectic_homology_audit` passed the complete cone, Künneth, string truncation, tensor-Lefschetz, coefficient, and genericity argument, as well as the cubic normalization below. It made no source changes or computational rerun.

## Independent primitive-block proof

The second derivation agrees with the homological proof. After removing monomials already killed by $\eta$, the full torus separates the images of opposite active pure types into blocks indexed by the same subset $I$. This uses torus invariance of inverse Lefschetz and the pairing on the images, not invariance of $\eta$ itself. The pure spectator summand is radical, and the $\operatorname{span}(A,B)$ block has one relation, $A+B$.

For a primitive spectator component of degree $\ell$, the range $0\le\ell\le\min(q-r,r+1)$ with the stated parity is correct. The variables $h,j,b,a$ turn inverse Lefschetz into the displayed square binomial system. The coefficient comparison is exact: the target monomials are $x^{r-b+v}y^{h-v}$, with the right side at $v=b$.

The Toeplitz determinant formula is valid, including its boundary parameters. Factoring the stated positive row factors leaves evaluation of falling-factorial polynomials; evaluation at $0,\ldots,n-1$ is triangular, and translation to $a,\ldots,a+n-1$ leaves the Vandermonde determinant unchanged. Cramer's rule for the first coefficient removes the last row and first column, giving the sign $(-1)^b$ and numerator $D_b(k,a-1)$ exactly.

For $a\ge1$ the coefficient is nonzero. The sole $a=0$ case with $r\ge1$ is $r=1$, $\ell=0$, and it has $c_0=0$. Nonzero coefficients give nondegenerate pairings on the entire corresponding primitive space by primitive Lefschetz duality. Different primitive degrees are orthogonal because the larger-degree primitive factor is multiplied by a power above its allowed string length. Thus the block rank is exactly $\binom{q+1}{q-r}-\mathbf1_{r=1}$, with the final $r=q$ block of rank one.

The block sum gives the same rank $2\binom{2q+1}{q}-4q-3$. The asserted radical is also exact: $\ker(\eta\wedge)$ and $L^kW$ both lie in it, their intersection is zero by the injective degree-one map and the Lefschetz isomorphism, and their combined dimension matches the computed nullity. Hence no extra pairing kernel survives beyond the old annihilator and the forced copy of $W$ in this specialization.

A separate complete subaudit by `/root/pfaffian_review/invariant_audit` independently passed the torus reduction, primitive range, Toeplitz determinant, Cramer coefficient, exceptional block, rank sum, and direct-sum radical identity. It also checked agreement with the homological proof. It observed that restoring the suppressed $1/r!$ in the primitive equation only rescales the pairing by a nonzero constant. No numerical replay or source edit was performed.

## Generic inference and scope

The residual matrix has polynomial entries quadratic in $\eta$, since $A^{-1}$ is fixed. A nonzero minor at the two-volume coefficient therefore gives a nonempty open with rank at least its special rank. This justifies the displayed generic middle-rank lower bound and residual-corank upper bound in the full affine symplectic slice. Intersecting with $\eta\notin L^kW$ also gives the forced lower corank $N$ there.

Crucially, this minor argument does not transfer the special homological Lefschetz isomorphism to the open where the old homology has minimal dimension. The homology dimensions can change under perturbation, so the special calculation supplies no generic nondegeneracy assertion on that varying homology. The main source correctly limits its conclusion and does not identify the exact special rank with generic rank.

The final cubic observation is valid using the accepted theorem. Its strong open at $N=11$ intersects the nonempty open where the hyperplane coefficient in $\Lambda^2W$ is nondegenerate. A linear change of $W$, fixing $z$, takes that coefficient to the prescribed $\omega$. Thus the fixed cubic symplectic slice contains a strong point, and openness gives generic strong success within it. This argument relies on every nondegenerate two-form being equivalent; it does not extend to arbitrary powers $\omega^k$ when $q\ge5$.

No correction to the frozen sources is required. The accepted new content is an exact endpoint reduction, uniform restricted-family obstructions, and an exact symbolic two-volume rank witness that yields a generic rank lower bound. The unrestricted mixed-coefficient endpoint problem for $q\ge5$, the preceding uniform first-gap problem, and universal RC remain unresolved by this package.
