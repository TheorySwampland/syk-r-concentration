# A simultaneous normal minor for every carrier pair

Date: 2026-10-27. Author: Lacia research team. Status: a uniform actual first-order rank increase for the second Wick block, awaiting independent review. No small absolute corank is proved.

The [unit entry](../ENTRY.md) was reread in full. This note continues the [full row-pair normal map](20261027-second-wick-row-pair-normal-map.md). All kernel vectors below belong to one actual base coefficient, and all pairings belong to one simultaneous perturbation. No finite instance, enumeration, numerical rank calculation, or addition of ranks from unrelated coefficients is used.

Put
\[
q=2m+1\ge5,\qquad r=m-1,\qquad n=q-2=2r+1.
\]
Use a body decomposition
\[
B=F\oplus U,
\qquad
F=\langle x_1,y_1,x_2,y_2\rangle,
\qquad
U=\langle x_j,y_j:3\le j\le q\rangle.
\]
Thus $\dim U=2n=2q-4$. Write
\[
z_j=x_jy_j,\qquad
f=x_1x_2,\qquad g=y_1y_2,
\qquad
\omega=z_1+z_2+\sum_{j=3}^qz_j,
\qquad
\eta=\sum_{j=3}^q\lambda_jz_j,
\tag{1}
\]
where the $\lambda_j$ are pairwise distinct and nonzero. Choose pairwise distinct parameters $t_1,\ldots,t_m$ and set
\[
\omega_i=\omega+t_i\eta,
\qquad
\ell_{ij}=1+t_i\lambda_j\quad(j\ge3).
\tag{2}
\]
All $\ell_{ij}$ are assumed nonzero.

## One base coefficient and one perturbation

Use carrier basis $a_{i,+},a_{i,-}$ for $1\le i\le m$, together with $a_0=a_q$. The actual split core is
\[
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m).
\]
At the base point, choose the same first free entry in every pair:
\[
v_{i,+}=f,\qquad v_{i,-}=0.
\tag{3}
\]
Let the perturbation activate every second entry simultaneously:
\[
v_{i,+}(\tau)=f,\qquad
v_{i,-}(\tau)=\tau g_i,
\tag{4}
\]
where each actual two-form $g_i$ has a nonzero coefficient $\mu_i$ on $y_1y_2$. Its other coefficients are unrestricted.

For every $\tau\ne0$, the two free entries in each pair are linearly independent modulo $\mathbb C\omega_i$. In a relation among $f,\tau g_i,\omega_i$, the $y_1y_2$ coefficient first kills the $g_i$ coefficient. The remaining two forms $f$ and $\omega_i$ are independent. Thus the perturbation leaves the full modulo-core dependence locus from the preceding obstruction.

**Theorem.** There is a nonempty open of the parameters in (1)--(2), satisfying all the split-core Lefschetz conditions, on which the full first normal form $\mathcal N$ for (4) obeys
\[
\boxed{\qquad
\operatorname{rank}\mathcal N\ge2(q-1)(q-2).
\qquad}
\tag{5}
\]
Consequently, for generic actual $\tau$,
\[
\boxed{\qquad
\operatorname{corank}M_2(\beta_\tau)
\le\operatorname{corank}M_2(\beta_0)-2(q-1)(q-2).
\qquad}
\tag{6}
\]
The base corank on the right is not estimated here. Thus (6) is a genuine rank increase, not a small-corank witness.

## Compatible literal source vectors

For each carrier pair define
\[
h_i=\prod_{k\ne i}\omega_k,
\qquad
h_{ij}=\prod_{k\ne i,j}\omega_k\quad(i\ne j).
\]
The smaller signed maximal-Pfaffian column, extended by zero on the selected pair, is explicitly
\[
p^{(i)}
=h_i a_0-f\sum_{j\ne i}h_{ij}a_{j,-}.
\tag{7}
\]
Its body degree is $q-3$. Direct multiplication at the single base coefficient (3) gives
\[
\beta_0p^{(i)}=fh_i a_{i,+},
\qquad
\beta_0a_{i,-}=\omega_i a_{i,+}.
\]
Therefore all the vectors
\[
k_i(b)=(a_{i,-}\wedge p^{(i)})b,
\qquad b\in U,
\tag{8}
\]
lie in the full $M_2(\beta_0)$ kernel.

There is a second compatible collection. Let
\[
X\in\Lambda^{q-2}U,
\qquad \omega_i|_U\,X=0,
\]
and put
\[
Y_i(X)=(a_{i,+}\wedge a_0)X.
\tag{9}
\]
At the base point,
\[
\beta_0a_{i,+}=-\omega_i a_{i,-}-fa_0,
\qquad
\beta_0a_0=f\sum_j a_{j,+}.
\]
The product $f^2$ vanishes. Also $f\omega_iX=0$: the $F$ part of $\omega_i$ is killed by $f$, while its $U$ part kills $X$. Consequently every vector in (9) lies in the full second-block kernel, including its coupling to all the other nonzero first free entries in (3).

This verifies the simultaneous compatibility of the sources, rather than importing a kernel computed with the other free pairs set to zero.

## Exact diagonalization of the first normal pairing

Let $\delta_j$ denote the variation of the entry $v_{j,-}$ by $g_j$. For $j\ne i$, formula (7) gives
\[
\delta_jp^{(i)}
=g_jh_i a_{j,-}+g_jf h_{ij}a_0,
\qquad \delta_j a_{i,-}=0.
\]
For $j=i$,
\[
\delta_i p^{(i)}=g_ih_i a_{i,-},
\qquad \delta_i a_{i,-}=-g_i a_0.
\]
Differentiate the actual second compound on the source (8). Its carrier terms capable of pairing with (9) have carrier $a_{i,+}\wedge a_0$. The own-pair term has coefficient $fg_ih_i$, and a term from $j\ne i$ has coefficient $\omega_i f g_jh_{ij}$. The latter vanishes against $X$ because $\omega_i fX=0$.

Thus the full simultaneous first normal form satisfies the exact formula
\[
\boxed{\qquad
\mathcal N\bigl(k_i(b),Y_l(X)\bigr)
=\delta_{il}\operatorname{top}_B(fg_ih_i bX).
\qquad}
\tag{10}
\]
A fixed overall Wick-block sign may multiply this formula, without changing its rank.

The sums of the spaces (8) are isotropic for $\mathcal N$. Their sources contain only minus carriers and $a_0$, whereas their first compound variations contain a plus carrier. The sums of the spaces (9) are also isotropic: their first compound variations contain only minus carriers and $a_0$, while their sources contain a plus carrier. These statements hold for the sum of all the perturbations in (4), including every cross term in the first normal form.

## Explicit primitive coefficient

We now prove that every diagonal pairing in (10) has rank $2q-4$, on the same core.

For each $j\in\{3,\ldots,q\}$, choose any perfect matching $\mathcal M_j$ of the other $2r$ body-pair labels. For each matched pair fix an orientation $(a,b)$. Define
\[
Q_{ij}=\prod_{(a,b)\in\mathcal M_j}
(\ell_{ia}z_a-\ell_{ib}z_b),
\qquad
X_{ij}^{x}=x_jQ_{ij},\qquad
X_{ij}^{y}=y_jQ_{ij}.
\tag{11}
\]
Each has degree $1+2r=q-2$. In a matched pair,
\[
(\ell_{ia}z_a+\ell_{ib}z_b)
(\ell_{ia}z_a-\ell_{ib}z_b)=0.
\]
The remaining term $\ell_{ij}z_j$ repeats $x_j$ or $y_j$. Therefore
\[
\omega_i|_U\,X_{ij}^{x}
=\omega_i|_U\,X_{ij}^{y}=0.
\tag{12}
\]

The top coefficient after multiplication by $\eta^r$ is explicit:
\[
\begin{aligned}
\eta^rX_{ij}^{x}
&=c_j\,x_j\prod_{k\ne j,\ k\ge3}z_k,\\
\eta^rX_{ij}^{y}
&=c_j\,y_j\prod_{k\ne j,\ k\ge3}z_k,
\end{aligned}
\tag{13}
\]
where
\[
c_j=r!\prod_{(a,b)\in\mathcal M_j}
(\lambda_b\ell_{ia}-\lambda_a\ell_{ib})
=r!\prod_{(a,b)\in\mathcal M_j}(\lambda_b-\lambda_a)
\ne0.
\tag{14}
\]
Indeed, $\eta^r$ must supply exactly one factor from each matched pair; this accounts for $r!$. The last equality uses $\ell_{ia}=1+t_i\lambda_a$. In particular, these coefficients do not depend on $i$.

Since $f\omega_iX=0$ for every source in (11),
\[
fh_iX
=\Delta_i f\eta^rX,
\qquad
\Delta_i=\prod_{k\ne i}(t_k-t_i)\ne0.
\tag{15}
\]
This follows by writing each factor $\omega_k=\omega_i+(t_k-t_i)\eta$ and multiplying by $fX$. The equality is asserted with the factor $f$ retained; it does not replace the full $h_iX$ by its $U$ part without justification.

In (10), take $b\in U$ and $X$ from (11). The $U$ degree of $h_i bX$ after (15) is $2q-4$, its full dimension. Thus only the $y_1y_2$ coefficient $\mu_i$ of $g_i$ contributes. Equations (13)--(15) show that the pairing with $b=y_j$ for $X_{ij}^{x}$, and $b=x_j$ for $X_{ij}^{y}$, has nonzero coefficient
\[
\pm\mu_i\Delta_i c_j.
\tag{16}
\]
All the other body-basis pairings are zero. This gives a nondegenerate cross pairing in dimension $2n=2q-4$ for each $i$.

The carrier diagonality in (10) makes these cross pairings simultaneous. It also proves that the selected source vectors are independent: any relation can be paired against the opposite collection, and (16) kills its coefficients one block at a time. Together with the two isotropy statements, the normal restriction on their combined span is nondegenerate in dimension
\[
2m(2q-4)=2(q-1)(q-2),
\]
proving (5).

## Actual rank increase and scope

Every split-core product-Lefschetz determinant is a polynomial in the parameters of (1)--(2). It is nonzero on this parameter family, because setting all $t_i=0$ gives the ordinary symplectic Lefschetz maps. The conditions used in (12)--(16) are also nonempty opens in that same irreducible parameter space. Their finite intersection is therefore nonempty. This supplies one core for all the literal sources, all the nonzero normal coefficients, and all the compound-core inverses.

Choose a nondegenerate complement of the entire base radical of $M_2(\beta_0)$. Its full Schur complement along (4) starts with $\tau\mathcal N+O(\tau^2)$. The nondegenerate minor just exhibited therefore persists with a nonzero leading coefficient in $\tau$, proving the actual rank increase (6). No second-order compression on a smaller subspace is used as a substitute for this normal minor.

The other coefficients of each $g_i$ should remain free. If every $g_i$ were chosen equal to the single decomposable form $y_1y_2$, then $a_0\otimes(fg)$ would be a degree-four column syzygy for the perturbed matrix. For $q\ge7$ this lies in the prohibited range of the column-syzygy obstruction. Allowing unrestricted additional coefficients preserves the explicit normal minor, because only the nonzero $y_1y_2$ coefficient enters (16); it avoids imposing that particular common-annihilator specialization. Absence of all other lower-degree syzygies is not asserted.

The structured pencil (2) has equal coefficients on its first two body pairs, so the earlier distinct-root argument alone would not establish its common-kernel properties. The separate [double-root compatibility theorem](20261027-double-root-core-compatibility.md) handles exactly this repeated coefficient. It proves, for the same explicit core, the product-line first common radical, the zero second common radical, and the required product Lefschetz inverses. Thus the normal minor here is compatible with those previously established common-kernel conclusions as well. Neither conclusion is used to infer an individual rank without the explicit calculation (10)--(16).

The remaining base radical may be much larger than the minor in (5). No absolute small-corank bound, generic maximal rank, or complete critical coefficient follows yet. The result supplies a uniform collection of compatible actual coupling blocks with all overlaps and cross-pair variations accounted for.

The subsequent [body-quotient isotropy theorem](20261027-second-wick-body-quotient-isotropy.md) proves an exponential lower bound on the remaining corank throughout this entire common-first-factor family, including arbitrary activated second entries. It therefore excludes the family from the critical target. The normal minor and rank increase (5)--(6) remain valid, but further variation must break the common body-line quotient isotropy.
