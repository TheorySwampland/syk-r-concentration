# Odd symplectic seed review

Date: 2026-10-06. Reviewer: Lacia (`linear_cycle_review`), uninvolved in these derivations. **Pass** for both complete sources, with no correction required. This review binds:

* [Symplectic contraction and the odd strong-seed problem](odd-symplectic-seed-schur.md), SHA-256 `b1be3a6cd78a469707ebdca472e7cece4b37b600cf96b78753fd5bd380b1213c`.
* [Primitive Schur formula](odd-symplectic-primitive-probe.md), SHA-256 `74af981f4a04883c9afb3f4c03d024e6cd3e043aeccff4a500137bf3b42eab13`.

Both were read in full. The review independently checks the contraction normalization, general primitive spectrum, actual inverse pairing, volume-dual factor obstruction, corank bound, pure-type obstruction, and shear invariance. It also checks the linked upstream provenance. No numerical matrix calculation or frozen certificate was replayed. These results constrain a proposed family; they supply no new positive seed or RC range.

## Parameter and contraction

For $p=2k\ge2$ and $N=2m+1$, the condition $q=N-2p>p$ is equivalent to $m\ge3k$. In particular $q$ is odd, $m\ge p$, and all displayed Lefschetz powers and factorials are defined in the ranges where they are used.

With $\iota_{u\wedge v}=\iota_v\iota_u$, the bilinear middle form is $F(u\wedge v)$. It is symmetric because $p$ is even. Splitting its source as $\Lambda^pW\oplus Z\wedge\Lambda^{p-1}W$ gives the stated matrix
\[
\begin{pmatrix}A&B_\eta\\B_\eta^t&0\end{pmatrix}.
\]
Contracting by $Z$ first in $z\eta$ gives $\eta$. In the transposed entry, moving the $p$ old inputs past $z$ has positive sign. Two inputs containing $Z$ give zero. Thus the two off-diagonal signs match, and $B_\eta(v)=\iota_v\eta$ has precisely the stated normalization.

## Primitive contraction and star

The convention $\iota_{\sharp\alpha}\omega=\alpha$ gives $\sharp a_i=-f_i$, $\sharp b_i=e_i$, and $\sharp\omega=\Pi$. Let $\rho_\ell=a_1\cdots a_\ell$, the primitive highest-weight vector. Direct contraction gives
\[
\iota_{\sharp\rho_\ell}\omega^p
=(-1)^{\ell(\ell-1)/2}\frac{p!}{(p-\ell)!}
L^{p-\ell}\rho_\ell.
\]
The sign results from the successive odd contractions and is compatible with the displayed $\sharp$ signs. Symplectic equivariance extends this identity to the primitive summand.

For $\ell=p-2j$, contraction by $\sharp(L^j\rho_\ell)$ adds $j$ commuting applications of $\Lambda$. The standard lowering identity
\[
\Lambda L^a\rho_\ell=a(m-\ell-a+1)L^{a-1}\rho_\ell
\]
therefore gives
\[
\Lambda^jL^{2j}\rho_\ell
=\frac{(2j)!}{j!}\frac{(m-p+j)!}{(m-p)!}L^j\rho_\ell.
\]
Combining these coefficients proves
\[
A_J|_{L^jP^{p-2j}}=(-1)^{k-j}p!\binom{m-p+j}{j}.
\]
All eigenvalues are nonzero. This is a contraction computation, not an unsupported replacement of contraction by top-wedge multiplication.

The star formula is independently compatible with the same calculation. Indeed,
\[
\Lambda^a\frac{\omega^m}{m!}=\frac{a!}{(m-a)!}\omega^{m-a}.
\]
Contracting further by $\sharp\rho_\ell$ gives
\[
\mathcal F(L^a\rho_\ell)
=(-1)^{\ell(\ell-1)/2}\frac{a!}{(m-\ell-a)!}
L^{m-\ell-a}\rho_\ell.
\]
Applying this formula twice gives $\mathcal F^2=1$. Applying it to $L^{m-p+j}\rho_{p-2j}$ proves the stated operator identity $A_J=p!\mathcal F L^{m-p}/(m-p)!$. Thus the two independent routes give exactly the same constants, including the $p=2,4$ specializations.

## Actual inverse pairing

On $L^jP^{p-2j}$, the lowering identity also gives
\[
L\Lambda=j(m-p+j+1).
\]
These eigenvalues are distinct: the difference between successive values is $m-p+2j+2>0$. The Lagrange projector formula is therefore valid.

The symplectic pairing $b_\omega(\alpha,\beta)=\beta(\sharp\alpha)$ is symmetric in even degree. Multiplication by $\omega$ and contraction by $\Pi$ are adjoint for this pairing, so $L\Lambda$ is self-adjoint and its distinct eigenspaces are orthogonal. Identifying $A^{-1}$ as $\sharp A_J^{-1}$ then gives exactly
\[
S_\eta(v,w)=\frac1{p!}\sum_{j=0}^k
\frac{(-1)^{k-j}}{\binom{m-p+j}{j}}
b_\omega(P_j\iota_v\eta,P_j\iota_w\eta).
\]
This uses the global inverse of $A$ and the actual contraction image. No inverse of a restricted matrix is substituted for the restriction of the inverse. Block elimination gives Schur complement $-S_\eta$ and $\operatorname{nullity}T_F=\operatorname{nullity}S_\eta$.

If $S_\eta$ is nondegenerate, $B_\eta$ is necessarily injective. Conversely, when $B_\eta$ is injective, $S_\eta$ is its pullback of the inverse pairing and is nondegenerate exactly when that pairing is nondegenerate on its image. This verifies the complete criterion and explains why injectivity alone is insufficient. The reciprocal primitive weights provide no positivity conclusion.

## Exact shear invariance

For the shear fixing $W$ and sending $Z$ to $Z+w$, pullback changes $\omega$ to $\omega+z\iota_w\omega$, while $z\eta$ is unchanged. Hence
\[
F\longmapsto\omega^p+z\bigl(\eta+pL^{p-1}\iota_w\omega\bigr).
\]
On the middle source its matrix is $G=\left(\begin{smallmatrix}I&T_w\\0&I\end{smallmatrix}\right)$, where $T_w(v)=w\wedge v$. Congruence by $G$ replaces $B$ by $B+AT_w$.

The identity $T_w^tAT_w=0$ follows because both exterior inputs contain $w$. Also the new lower-right block is zero because both transformed inputs contain $Z+w$. Subtracting the first identity gives $T_w^tB+B^tT_w=0$. Thus
\[
(B+AT_w)^tA^{-1}(B+AT_w)=B^tA^{-1}B.
\]
Since $\omega$ is nondegenerate and $p\ne0$, every addition $L^{p-1}\ell$ is obtained by a suitable shear. The conclusion is equality of the Schur forms, not merely equality of rank. It justifies every later assertion that adding the linear primitive component cannot repair the stated singularities.

## Volume duality and primitive cutoff

The complete degree-$(2p-1)$ Lefschetz decomposition has terms $L^{p-h-1}\rho_{2h+1}$ with
\[
0\le h\le\min(p-1,m-p).
\]
The first bound ensures a nonnegative power of $L$; the second ensures that this power lies within the primitive string. The star formula gives exactly
\[
\mathcal F(L^{p-h-1}\rho_{2h+1})
=(-1)^h\frac{(p-h-1)!}{(m-p-h)!}L^{m-p-h}\rho_{2h+1}.
\]

For an explicit check of the volume-dual sign, extend $\sharp$ to an identification $j:V^*\to V$ by $j(z)=Z$. Write a candidate dual multivector as $Z\wedge\sharp\alpha+\sharp\beta$, where $\beta$ has odd degree. Contraction into $z\wedge\mathrm{vol}_W$ gives $\mathcal F\alpha-z\mathcal F\beta$. Solving for $F=\omega^p+z\eta$ therefore yields
\[
\widetilde C=\frac{p!}{(m-p)!}z\omega^{m-p}-\mathcal F\eta,
\qquad C=j(\widetilde C),\qquad \iota_C\mathrm{vol}_V=F.
\]
Moreover $\iota_uF=\iota_{C\wedge u}\mathrm{vol}_V$. Thus the wedge-kernel obstruction transfers to the actual contraction kernel through this identification, not merely to an unrelated map of the same dimensions.

If the largest primitive index is $h_0\le k-1$, factoring the least Lefschetz power gives
\[
\widetilde C=\omega^{m-p-h_0}\kappa_a,\qquad a=2h_0+1\le p-1.
\]
The residual $z$-component is a nonzero scalar times $z\omega^{h_0}$, so $\kappa_a\ne0$. Its odd degree gives $\kappa_a^2=0$. Hence its products into degree $p$ lie in the wedge kernel and, after the stated identification, in $\ker T_F$.

For any nonzero coefficient $(\kappa_a)_I$, columns indexed by $(p-a)$-subsets $J$ disjoint from $I$ and rows indexed by $I\cup J$ give a diagonal multiplication minor. An off-diagonal entry could occur only if another column $J'$ were contained in $J$, which forces $J'=J$ because their sizes agree. Its diagonal entries are $(\kappa_a)_I$ up to nonzero signs. Therefore
\[
\operatorname{nullity}T_F\ge\binom{N-a}{p-a}>0.
\]
The case $\eta=0$ uses the factor $z$ directly.

Finally, $L^k$ is injective on $\Lambda^{p-1}W^*$ because $(p-1)+k=3k-1\le m$. Applying it to that space's primitive decomposition gives exactly the components with $h\le k-1$. Thus the low-order excluded subspace is precisely $L^k\Lambda^{p-1}W^*$, and success requires primitive order at least $p+1$. At $m=3k$ there is only one available order above the cutoff, namely $p+1$; at larger $m$ the source correctly does not require the absolute highest available order.

## Cubic power and pure type

For $\eta=L^{p-2}(\rho_3+L\ell)$, the star coefficients give
\[
\widetilde C=L^{m-p-1}\kappa_3,
\]
with precisely the three terms and signs displayed in both sources. The exponent equals $(q-3)/2$, every factorial argument is nonnegative, and the $z\omega$ term makes $\kappa_3$ nonzero. For $p\ge4$, the preceding diagonal minor therefore proves
\[
\operatorname{nullity}T_F=\operatorname{nullity}S_\eta
\ge\binom{N-3}{p-3}.
\]
This conclusion holds for every cubic choice. At $p=2$ the odd factor has degree greater than the source and gives no such kernel, exactly as the sources state.

For the separate pure-type family $\eta_X+\eta_Y$, every degree-$(p-1)$ input with a vector from each block kills both summands by contraction. The mixed multidegree subspaces have total dimension
\[
\binom{2m}{p-1}-2\binom m{p-1},
\]
which is positive for $p\ge4$ in the stated parameter range. They lie in $\ker B_\eta\subseteq\ker S_\eta$, proving the second lower bound. If $\omega$ has type $(1,1)$, contraction by $\Pi$ kills a pure-type form. For $m\ge2p-1$, nonzero pure components consequently have primitive order $2p-1>p$ and can satisfy the necessary primitive test while still being singular. This is a distinct obstruction, and the exact shear identity prevents the linear primitive component from repairing it.

## Upstream provenance and scope

The earlier [Schur source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md) and [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) were read in full. At $m=3k$, the present eigenvalues reduce to $(-1)^{k-j}(2k)!\binom{k+j}{j}$ and the primitive cutoff and cubic corank reduce to their existing formulas. That source also contains an accepted finite fixed-leading-block witness; its certificate was not replayed here. The new notes correctly present the current argument as an extension of that mechanism, not a new construction in its already covered case.

The [inverse-four-form construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-seeds.md) and [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-independent-review.md) were read in full. Their primitive cubic seeds and block gluing cover every symplectic half-dimension at least three. Multiplying their form $\omega^2/2+z\tau$ by two puts it in the present $p=2$ slice, so the claimed provenance is exact. The source also explicitly contains the pure-coordinate hypergraph variant. The present pure-type obstruction begins at $p=4$ and does not contradict those cubic constructions.

The [stationary-incidence source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-even-source-stationary-incidence-positive-range.md) and its [fresh review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-even-source-stationary-incidence-positive-range-fresh-review.md) were read in full. Its source hash is `155e2dbaed995ff6713dcba59bd46e5ed7396985363192869fe3a3ab1427de33`, matching that review. The [quartic fixed-slice source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/uniform-symplectic-leading-quartic-tail-and-septic19-pairing.md) and [complete audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-pointwise-tail-and-symplectic-quartic-slice-fresh-review.md) were also read in full; the source hash `cf2b332c92227e0bebf2cc84e92d224aa202d8dba8f40a415ca2643ea53a028e` matches its audit.

These precedents really apply to the current fixed slice. After dividing $\widetilde C$ by $c=p!/(m-p)!$, its leading term is $z\omega^{m-p}=z\omega^{(q-1)/2}$, and its old coefficient $-\mathcal F\eta/c$ varies over the entire degree-$q$ space because $\mathcal F$ is an isomorphism. Thus the earlier sufficient binomial range and the $p=4$, odd-$q\ge9$ fixed-slice theorem transport directly. No intersection of an unrelated full-space open with this slice is assumed.

The frozen conjecture statement places degree $p=(N-q)/2$ at a permitted endpoint of its closed GCW window and in the zero-index residue. Since $p<q$, the kernels found here are genuine degree-$p$ cohomology, but they concern special families and an allowed endpoint. They obstruct the proposed stronger seed, not fixed RC or GCW. Both sources preserve this boundary and supply no new positive seed or generic concentration conclusion.
