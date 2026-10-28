# The rank-p first obstruction with three compatible directions

Date: 2026-10-28. Status: the rank-$p$ first branch on a fixed source of dimension $p+3$ is excluded below. The new ingredients are relative primitivity on an annihilating sharp fiber and cancellation against two fixed invisible columns. The final section records the precise lower-rank branches still left at the first unrestricted size $h=p+3$; it does not assert a new full threshold or universal RC. The new arguments have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The actual base, first layers, affine constant, and full second obstruction are retained. No finite $(q,N)$ enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## Fixed actual source and inputs

Put $p=2s\ge4$, $n=p+1$, and let $K\subseteq K_1$ be any fixed coefficient-field source subspace with

$$
\dim K=p+3=n+2,
\qquad \Phi_\tau=c+E_\tau,
\qquad \operatorname{rank}_{\mathrm{gen}}\Phi_\tau=p.
\tag{1}
$$

Its generic first-compatible kernel has dimension three. The theorem below excludes any generic global intersection with this kernel, without assuming that all three first-compatible vectors are global.

Use the following completed actual inputs on their common coefficient open:

* The positive free-response rank floor is $p$.
* A fixed nonzero invisible source $z$ has quadratic Cartan zero-locus codimension at least $p$; the evaluated quadratic map is generically injective on every fixed invisible space of dimension at most $p+1$.
* Every codimension-$p$ component of such a zero locus is a linear sharp fiber $F_\lambda=\ker f_\lambda$, where $\lambda$ is a decomposable critical $p$-form and $f_\lambda(\tau)(v)=\lambda(v\tau_a)$.
* A fixed nonzero invisible source cannot have its cycle vanish identically on an annihilating sharp fiber, meaning $\lambda(D)=\lambda(\alpha)=\lambda(\beta)=0$.

The last assertion follows from the proof of [cartan-sharp-transport.md](cartan-sharp-transport.md): starting with its cycle equation (6) already gives the derivation-plus-functional form. The annihilations make the derivation conformally symplectic and remove the endpoint functional terms, after which [cartan-rankone-derivation.md](cartan-rankone-derivation.md) makes the source zero. Thus the assertion concerns the cycle itself, not just the stronger Cartan boundary.

## The first-response normal form

The projective incidence of the three-dimensional first kernel has dimension $\dim\mathcal E+2$. If its generic source is invisible, the entire first kernel is a fixed invisible three-space and the fixed Cartan theorem excludes it.

Otherwise the tangent identity makes its generic free rank exactly $p$. The compatible affine fiber has dimension $\dim\mathcal E-p$, so the source image has dimension $p+2=\dim\mathbb P(K)$. Thus it is dense. The minimum-shadow equality and the same linear rank-one-space argument used in [global-section-rank-p-closure.md](global-section-rank-p-closure.md) apply with the new source dimension.

A common dual with varying output, or a genuine alpha family, makes the generic first kernel fixed; it is again an invisible three-space and is excluded. The remaining beta response is

$$
\Gamma_k=q\otimes\lambda(k),
\qquad
\lambda(k)=\iota_{x(k)}\operatorname{vol}_H,
\qquad \dim H=n,
$$

with $x:K\to H^*$ of rank $r\ge1$. Put $L=x(K)$, $Z=\ker x$, and $T_0=\operatorname{Ann}(L)\subset H$. The retained constant is $c=q\otimes b$, with $x(k)b(k)=0$. Its polarization gives $b(Z)\subseteq T_0$.

Now

$$
\dim Z=n+2-r,\qquad \dim T_0=n-r.
$$

If $b|_Z$ is not onto, its kernel has dimension at least three. It either exceeds the first-kernel dimension or equals the entire generic first kernel; the latter is fixed and excluded. Therefore $b|_Z$ is onto and has a fixed two-dimensional kernel $Z_0$.

Choose a section $j:T_0\to Z$ and a complement $e:L\to K$, adjusting the latter to remove its constant $T_0$ component. Translate the actual omitted coefficient to absorb the remaining constant skew block. The exact first equation is

$$
\Phi_\tau(e(x)+j(t)+z)
=q\otimes(S_\tau x,R_\tau x+t),
\qquad z\in Z_0,
\tag{2}
$$

where $S_\tau$ is an unrestricted alternating $r\times r$ matrix and $R_\tau:L\to T_0$ has independent cross entries. The complete second obstruction retains all its constant and linear terms after this translation.

Its generic first-kernel dimension is $2+\operatorname{corank}S_\tau=3$, so $r$ is odd. Write $w_\tau=\operatorname{Pfvec}(S_\tau)$. The first kernel is

$$
\boxed{Z_0\oplus\mathbf k\bigl(e(w_\tau)-j(R_\tau w_\tau)\bigr).}
\tag{3}
$$

This exhausts the first-response types under (1). It does not assume derivative closure or binary-pencil covariance of $K$.

## Proper odd blocks of size at least three

Suppose $3\le r<n$. The moving generator in (3) has degree $(r+1)/2$ in the omitted coefficients, and its nonzero highest term is $-j(R_\tau w_\tau)$. Its component in $e(L)$ has one smaller degree.

Any rational global combination in (3) can be multiplied by a common scalar denominator so that all its coefficients in this displayed basis are polynomial. If the moving coefficient is zero, the source lies in the fixed invisible space $Z_0$ and is excluded. Otherwise its highest source term belongs to

$$
Z_0\oplus j(T_0)\subseteq Z_{\mathrm{inv}},
\qquad
\dim\bigl(Z_0\oplus j(T_0)\bigr)=2+n-r\le p.
\tag{4}
$$

It is nonzero: a highest component in $j(T_0)$ cannot be canceled by terms in $Z_0$, and if those terms have still higher degree they themselves supply a nonzero highest invisible component. The highest Cartan equation would put this component in the generic kernel of the quadratic Cartan map on the fixed space (4). That map is injective by the completed fixed-subspace theorem. This excludes every proper odd block of size at least three.

## Polynomial cancellation against two invisible columns

The two remaining cases use one common elementary observation. Let $z_1,z_2$ be a basis of $Z_0$, and put

$$
C_Z(\tau)=\bigl(\Theta_\tau(z_1),\Theta_\tau(z_2)\bigr),
\qquad
P_Z(\tau)=\bigl(\mathcal P_{z_1}(\tau),\mathcal P_{z_2}(\tau)\bigr).
$$

The first matrix has degree at most two and the second is its homogeneous quadratic part. Incidence over $\mathbb P(Z_0)$ and the fixed-source codimension bound give

$$
\boxed{\operatorname{codim}\{\operatorname{rank}P_Z<2\}\ge p-1\ge3.}
\tag{5}
$$

Consequently $C_Z$ has rank two in codimension one. Otherwise a divisor would divide every maximal minor of $C_Z$; its positive-degree leading part would divide all the nonzero degree-four leading minors of $P_Z$, contradicting (5).

If a polynomial column $C_w$ belongs to the rational column span of $C_Z$, its unique coefficient vector $f$ is polynomial. Indeed a pole along an irreducible divisor would give a nonzero relation between the two columns modulo that divisor, contradicting their rank there. If $\deg C_w\le d+2$, then

$$
\boxed{\deg f\le d.}
\tag{6}
$$

A higher top degree would give a nonzero vector in the rational kernel of $P_Z$, which is generically injective. These arguments retain the complete lower-degree second terms.

## The full odd block with two fixed directions

Suppose $r=n=p+1$. Then $T_0=0$ and the moving generator is the full Pfaffian vector $k_B=e(\operatorname{Pf}(B))$, of degree $s=p/2$. A generic global combination in (3) cannot lie in $Z_0$, so it implies

$$
\Theta_\tau(k_B)=C_Z(\tau)f(\tau),
\qquad f=(f_1,f_2),
\qquad \deg f_i\le s,
\tag{7}
$$

by (6).

Let $\Sigma$ be the locus where all maximal Pfaffians of the full odd matrix $B$ vanish, with every other omitted coordinate free. It is an irreducible cone of codimension three. We claim that $P_Z$ has rank two at a generic point of $\Sigma$.

For $p\ge6$, this follows immediately from (5), since $p-1>3$. At the uniform endpoint $p=4$, suppose instead that its generic rank on $\Sigma$ is one. Rank zero, or a constant projective kernel there, would make one fixed nonzero potential vanish on a codimension-three variety, contrary to its codimension bound four. The kernel map from $\Sigma$ must therefore dominate $\mathbb P(Z_0)=\mathbb P^1$.

A generic fixed-source fiber of that map has ambient codimension four and lies in the corresponding fixed-source zero locus. An irreducible component of its closure is consequently a sharp component and hence a linear space of codimension four. It would be contained in $\Sigma$.

For $p=4$, the skew part of $\Sigma$ is the cone of decomposable bivectors on a five-dimensional space. Every linear subspace of that cone has dimension at most four: its alpha type has a fixed vector factor and dimension at most four, and its beta type lies in the second exterior power of a three-space and has dimension at most three. A codimension-four linear subspace in $\Sigma$ with the extra omitted coordinates free would project to a linear subspace of dimension at least six in this ten-dimensional skew-coordinate space. This is impossible. Thus $P_Z$ has generic rank two on $\Sigma$ also at $p=4$.

Since $\Sigma$ is a cone, a nonzero leading minor on it makes the corresponding full minor of $C_Z$ nonzero there. On $\Sigma$, one has $k_B=0$, so (7) and irreducibility give $f_1=f_2=0$ on $\Sigma$.

The elementary low-degree Pfaffian lemma from [global-section-two-dimensional-first.md](global-section-two-dimensional-first.md) now applies separately to the two polynomials of degree at most $s$. Each is a constant linear combination of the maximal Pfaffians. Therefore

$$
k_B-f_1z_1-f_2z_2
$$

lies in one fixed $(p+1)$-dimensional graph complement to $Z_0$, still carrying the full actual beta response. It is a generic global first-compatible line in that fixed subspace, contrary to the completed boundary/Pfaffian-cycle exclusion. The full odd block is excluded.

## Relative primitivity on an annihilating sharp fiber

The compressed size-one case needs a relative form of primitivity. Let $\lambda\in\Lambda^pW^*$ be decomposable, with support $U$, and assume

$$
\lambda(D)=\lambda(\alpha)=\lambda(\beta)=0.
\tag{8}
$$

Put $F=\ker f_\lambda\subset\mathcal E$ and $N=F^\perp=\Lambda^{p-1}U$ in the critical omitted-dual slot. For a fixed invisible source $z$, its potential restricted to $F$ remains valued in the same actual Cartan quotient

$$
\mathcal C=\frac{W^*\otimes(R_0)_{2p-1}}{v(R_0)_{2p-2}}.
$$

The well-defined Cartan differential gives

$$
Q_{z,v}(\tau)=v\mathcal P_z(\tau)
=F_{v\tau}T_z(v\tau),
\qquad \tau\in F.
\tag{9}
$$

By the actual single-functional transport theorem and (8), $Q_{z,v}|_F$ cannot vanish for every $v$ unless $z=0$. Thus for nonzero $z$ it is nonzero for generic $v$.

**Lemma.** For every nonzero fixed invisible $z$, the polynomial vector $\mathcal P_z|_F$ has no nonconstant common scalar factor.

**Proof.** For generic $v$, (9) factors through $\rho_v|_F$, where $\rho_v(\tau)=v\tau$. If a nonconstant scalar polynomial divided every coordinate of $\mathcal P_z|_F$, it would divide a nonzero coordinate of (9). A factor of a polynomial pulled back from a linear quotient is itself pulled back from that quotient: after choosing quotient and fiber coordinates, degree in each fiber coordinate proves this directly. Its differential would therefore lie, at every point, in

$$
A_v=\operatorname{ann}_F(F\cap\ker\rho_v)
=\frac{N+\operatorname{ann}_{\mathcal E}(\ker\rho_v)}{N}.
$$

But

$$
\boxed{\bigcap_{v\text{ generic}}A_v=0.}
\tag{10}
$$

To prove (10), lift a class in the intersection to $\ell\in\mathcal E^*$. Its noncritical components have zero contraction by every generic $v$, hence are zero. The critical component satisfies $\iota_v\ell_a\in\iota_vN\subseteq\Lambda^{p-2}U$ for every generic $v$, and hence for every $v$ in the fixed latter space. All first contractions lying there force $\ell_a\in\Lambda^{p-1}U=N$. Thus the lifted class was zero.

The proposed common factor has zero differential everywhere by (10), so is constant in characteristic zero. The argument may be made over the purely transcendental generic-$v$ field and then read as a polynomial identity. It uses the nonzero cycle (9); collective nonvanishing of the Cartan column alone would not suffice. $\square$

**Corollary.** For two independent fixed invisible sources, their restricted potential columns on $F$ are generically independent.

Indeed, if two nonzero primitive polynomial columns were rationally proportional, the first column removes every denominator and primitivity of the second makes the ratio constant. Their constant source combination would have zero restricted potential, contrary to the same actual annihilating-fiber exclusion.

## The compressed size-one block

Suppose $r=1$. Then (3) is

$$
\ker\Phi_\tau
=Z_0\oplus\mathbf k\bigl(k_*-j(f_\lambda(\tau))\bigr),
\qquad \dim Z_0=2,
\tag{11}
$$

and the actual response annihilates $D$ and both pencil directions, giving exactly (8).

A generic global combination yields cancellation against the two fixed columns. Equation (6), now with moving source degree one, makes its two coefficients polynomials $f_i$ of degree at most one. Let $\ell_i$ be their linear parts. The highest full Cartan equation is

$$
\mathcal P_{j(f_\lambda(\tau))}(\tau)
+\ell_1(\tau)\mathcal P_{z_1}(\tau)
+\ell_2(\tau)\mathcal P_{z_2}(\tau)=0.
\tag{12}
$$

Restrict to $F=\ker f_\lambda$. The relative independence just proved forces both $\ell_i|_F=0$. Thus each linear part factors through $f_\lambda$. Absorbing the two constant coefficients into $k_*$, the complete polynomial global candidate lies in one fixed graph subspace of dimension $p+1$:

$$
\operatorname{span}\left\{
k_*',\ j(t)+L_1(t)z_1+L_2(t)z_2:t\in\operatorname{supp}\lambda
\right\}.
$$

Its restricted first rank is $p$, and its generic first-kernel line is global. The saved fixed-subspace boundary exclusion rules this out. This removes the last size-one block.

## Rank-p conclusion

Every first-response type under (1) has now been included: fixed first kernels, the common-dual and alpha reductions, deficient beta constant image, every proper odd block, the full odd block, and the compressed size-one block. Therefore

$$
\boxed{
\dim K=p+3,\qquad
\operatorname{rank}_{\mathrm{gen}}(\Phi|_K)=p
\quad\Longrightarrow\quad
G_\tau\cap K=0\text{ generically}.
}
\tag{13}
$$

This fixed-source theorem uses no raw derivative closure or binary-pencil covariance of $K$.

## The other lower first ranks at the full size p+3

For the following ledger only, take $K=K_1$ to be the full line-kernel space with $h=p+3$, and assume a generic global line $g=1$ survives.

The full first rank $R=0$ is excluded by the whole-pencil coefficient-plane theorem. For $1\le R<p$, the first kernel is the fixed invisible space $Z_c$ of dimension $h-R$, and the strengthened Cartan rank bound gives

$$
g\le\max\{0,h-R-(p+1)\}=\max\{0,2-R\}.
$$

Hence every $2\le R\le p-1$ is already excluded. Rank one leaves exactly a fixed invisible first space $Z_c$ of dimension $p+2$, with full second rank $p+1$. Its quadratic leading map also has rank $p+1$, since it has that lower bound and cannot have larger rank than the full second map.

The kernel image of this quadratic map must be dense in $\mathbb P(Z_c)$. Its dimension is at least $p$ by the fixed-source codimension theorem. If it had dimension exactly $p$, restrict the closed sharp-fiber incidence of [cartan-fixed-subspace-incidence.md](cartan-fixed-subspace-incidence.md) to that projective source-image closure. The same finite-fiber argument gives a projective support image of dimension $p$, and intersection with the three annihilating Pluecker hyperplanes gives the same contradiction. This argument does not require that the source-image closure be a linear space. Therefore its image has dimension $p+1$ and is dense. A polynomial full global generator has this quadratic-kernel line as its highest projective value, so the closure of the full global image is dense in the same fixed $\mathbb P(Z_c)$ as well.

Thus rank one remains a genuine fixed-invisible-space problem at dimension $p+2$, with a dense second-kernel image and generic moving second fibers of codimension $p+1$. The saved fixed-subspace theorem at dimension $p+1$ does not close it.

The rank-$p$ branch is excluded by (13). Rank $p+1$ remains separate. Its generic first kernel has dimension two. Any proper linear span of its global image would have dimension at most $p+2$: positive restricted ranks below $p$ are removed by the constant-kernel and fixed Cartan inputs, and restricted ranks $p$ or $p+1$ by the saved slice exclusions. Restricted rank zero would put that span inside the full two-dimensional first kernel and is also removed by fixed Cartan injection. Consequently a rank-$(p+1)$ survivor must have global image spanning the entire $(p+3)$-dimensional $K$.

Its full first incidence has two possibilities. Generic free rank $p+1$ gives a dense first-source image in $\mathbb P(K)$; the global image then has dimension $p+1$ or $p+2$. Generic free rank $p$ gives a nonlinear hypersurface first-source image. The same linear-matrix and affine-constant arguments from [global-section-next-shadow.md](global-section-next-shadow.md), with first corank two retained, make that image an irreducible quadric with a pure critical common response output. The global image then has dimension $p$ or $p+1$ and spans $K$.

When the global-image dimension equals the corresponding free rank, a generic fixed-source global fiber fills its entire affine first-compatible fiber. When it is one larger, the Cartan equation cuts an additional condition inside that first fiber. These alternatives must not be identified. In particular a two-dimensional first kernel is not asserted to be entirely global from the hypothesis $g=1$.

The remaining lower-rank obligations are therefore rank one on the fixed invisible $(p+2)$-space, and the specified rank-$(p+1)$ moving second-kernel branches. No full $h=p+3$ threshold is claimed.
