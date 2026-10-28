# The next contraction shadow and its actual boundary exclusion

Date: 2026-10-28. Status: the pointwise shadow classification and the boundary exclusion below are proved, using the separately saved mixed-cycle and Pfaffian-cycle exclusions. They treat the branch $h=p+2$, $R=p+1$ with $p=2s\ge4$. They do not exclude every possible first rank at $h=p+2$, or prove universal RC. The new arguments have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The actual shared base, all four coefficient slots, the affine first constant, the injective joint-column map, and the common global source are retained. No finite parameter instance or numerical exterior rank certificate is used. Earlier notes remain unchanged.

## Actual boundary and its two possible images

Work over the field of the fixed generic actual base and first layers, on the common open supporting the cited results. Let $K\subseteq K_1$ be any fixed coefficient-field subspace of the actual line-kernel space, and put

$$
p=2s\ge4,\qquad h=\dim K=p+2,
\qquad \Phi_\tau=c+E_\tau,
\qquad \operatorname{rank}_{\mathrm{gen}}\Phi_\tau=p+1.
\tag{1}
$$

Here $\Phi$ is restricted to $K$. Assume for contradiction that its generic one-dimensional kernel consists of restrictions of actual global sections. Let $Y\subseteq\mathbb P(K)$ be the closure of this restricted first-kernel map.

The source $K$ is fixed with respect to the omitted variables, but need not be preserved by raw first-layer coefficient derivatives or be covariant under binary-pencil basis changes. The proof below uses actual $J$, $\Gamma$, the inherited full $K_0=0$, and the common source and Cartan equations. It does not use any minimal-generator action on $K$, closure of $K$ under that action, or the ancillary statements about $D_\theta q$.

The first free response of a fixed source is

$$
E_k(\tau)(v)=\Gamma_k(v\tau),
\qquad
\Gamma_k(\theta)=[(F_\theta u_0(k),F_\theta u_1(k))]
\in\mathcal R=\bar T^2/JP.
\tag{2}
$$

A generically zero free response on the moving line would make the complete first kernel a fixed invisible line, already excluded by the fixed Cartan theorem. Otherwise the constant-rank tangent identity and the positive response floor give

$$
\operatorname{rank}E_k\in\{p,p+1\}
\quad\text{at a generic point of }Y.
$$

The compatible omitted fiber at such a source is affine of codimension $\operatorname{rank}E_k$. Its generic intersection with the maximal-rank omitted open is exactly a fiber of the kernel map. Consequently

$$
\dim Y=\operatorname{rank}E_k.
\tag{3}
$$

There are two cases:

* The dense case: $Y=\mathbb P(K)$ and the generic shadow rank is $p+1$.
* The hypersurface case: $Y$ is an irreducible hypersurface of dimension $p$, and the generic shadow rank is $p$.

The hypersurface cannot be linear. More generally, the moving global line cannot lie in a fixed source subspace of dimension at most $p+1$. In dimension at most $p$, the restricted first rank is below $p$, so the constant-first-kernel lemma makes that line fixed and the fixed Cartan theorem excludes it. In dimension $p+1$, the [fixed-subspace boundary exclusion](global-section-next-threshold.md) applies. Thus the hypersurface case has nonlinear $Y$, which spans $K$.

## Pointwise classification of a shadow of size at most $p+1$

**Lemma.** Suppose $0\ne\Gamma:P_{\mathrm{coeff}}\to\mathcal R$ has the actual coefficient degrees $(p,p+1,p+1,p+2)$ and its contraction shadow has dimension at most $p+1$. Then $\Gamma$ has rank one. Its coefficient-dual factor has one of the following forms:

$$
\lambda=(\alpha,0,0,0),
\quad 0\ne\alpha\in\Lambda^pW^*\text{ decomposable},
\tag{4}
$$

or

$$
\boxed{
\lambda=(\alpha,c_b\omega_U,c_c\omega_U,0),
\quad \dim U=p+1,\quad
\alpha\in\Lambda^pU,\quad
0\ne\omega_U\in\Lambda^{p+1}U,
\quad(c_b,c_c)\ne(0,0).
}
\tag{5}
$$

The shadow ranks are respectively $p$ and $p+1$.

**Proof.** Let $\mathcal L=\operatorname{im}\Gamma^*$ and let $\mathcal S$ be its contraction shadow. A nonzero exterior form of degree $j$ has contraction rank at least $j$, so the degree-$(p+2)$ slot is zero.

If every degree-$(p+1)$ component is zero, every nonzero critical $p$-form has essential support of dimension at most $p+1$, and is therefore decomposable. Two nonproportional such forms have contraction shadows of dimension $p$ whose intersection has dimension at most one: their supports are distinct $p$-planes, and the intersection of the shadows is the exterior power of the support intersection. Their combined shadow has dimension at least $2p-1>p+1$. Hence $\mathcal L$ is a line and (4) holds.

Otherwise choose a nonzero degree-$(p+1)$ component. Its support is a $(p+1)$-plane $U$, and it is a volume form on $U$. Its contraction shadow already has dimension $p+1$, so projection of $\mathcal S$ onto that component is an isomorphism. Every other element of $\mathcal L$ has that component proportional to the same volume: its contraction shadow is contained in $\Lambda^pU$. An element with zero component would have every contraction zero, by the projection isomorphism, and hence would itself be zero. Thus $\mathcal L$ is again a line.

Finally, contraction by every vector annihilating $U$ vanishes on the whole tuple. Its critical component therefore belongs to $\Lambda^pU$, and its other degree-$(p+1)$ component is a scalar multiple of $\omega_U$. This gives (5). $\square$

In particular, in the dense case every $\Gamma_k$ has rank at most one, by closedness of the shadow-rank condition and the lemma. In the hypersurface case, every generic response on $Y$ has the pure critical type (4).

## A linear-matrix lemma for a nonlinear hypersurface

**Lemma.** Let $M:K\to\operatorname{Hom}(A,B)$ be linear, and suppose $M(k)$ has rank at most one on a nonlinear irreducible hypersurface $Y\subset\mathbb P(K)$. If the whole matrix space does not have rank at most one, then $Y$ is a quadric and

$$
\boxed{M(K)\subseteq B_2\otimes A_2^*}
\tag{6}
$$

for fixed two-dimensional spaces $B_2,A_2^*$. In particular $\dim M(K)\le4$.

**Proof.** Some $2\times2$ minor is nonzero. Every such minor vanishes on $Y$, so its irreducible defining polynomial has degree two and every minor is a scalar multiple of it. Thus $\Lambda^2M(k)=f(k)T$ for one fixed nonzero tensor $T$.

On $f\ne0$, the image and row space of $M(k)$ are recovered from their exterior squares and hence are fixed. If its generic rank were at least three, the induced invertible maps on these fixed spaces would have proportional second exterior powers and therefore be scalar multiples of one another. One elementary verification is to apply the exterior-square identity to every two-plane: every two-plane is preserved, hence every line is preserved and the map is scalar. The linear matrix space would then have dimension one, making every nonzero minor a square of a linear form, contrary to irreducibility of $f$.

The generic rank is therefore two, and the fixed image and row spaces have dimension two. Closedness extends (6) to all $k$. $\square$

## The common response output is forced

In the hypersurface case, all noncritical coefficient-dual components vanish on $Y$, hence vanish on all of $K$ by linearity and nonlinearity of $Y$. Apply the matrix lemma to $\Gamma$ if its whole image is not rank one. It gives

$$
\dim\ker\Gamma\ge(p+2)-4=p-2\ge2.
$$

For $z\in\ker\Gamma$, translation $k\mapsto k+tz$ preserves $Y$ and the nonzero rank-one response there. Compatibility then puts $c(z)$ in $\operatorname{im}E_k$ for every generic $k\in Y$. The output lines of these responses cannot all agree, since otherwise linearity on the spanning hypersurface would make every $\Gamma_k$ rank one. Two distinct output lines have zero intersection after tensoring with their vector supports. Therefore $c(z)=0$ for every $z\in\ker\Gamma$. This gives a fixed first kernel of dimension at least two, contradicting (1).

Thus in both cases the linear space $\Gamma(K)$ has rank at most one. The elementary rank-one matrix-space classification gives either a common coefficient-dual factor or a common output factor.

The common-dual possibility is excluded as follows. In the dense case, a varying output of dimension at least two makes $c(k)=Q(k)\otimes t_0$ by pointwise compatibility and linearity, so the first kernel is fixed. An output of dimension one has the affine form

$$
\Phi_\tau(k)=q\otimes\bigl(b(k)+\alpha(k)f_\lambda(\tau)\bigr).
$$

If its generic kernel is not already fixed, $(b,\alpha)$ is an isomorphism to $U\oplus\mathbf k$, where $U=\operatorname{im}f_\lambda$ has dimension $p+1$. Its polynomial kernel generator has highest term $-z(f_\lambda(\tau))$ in the fixed invisible subspace. The affine-fiber lemma below excludes this.

For the hypersurface case, the common dual is pure critical with support $U$ of dimension $p$. Compatibility on the spanning $Y$ puts $c(K)$ inside the output space tensored with $U$. Form the augmented linear matrix with columns $Q(k)$ and the $p$ coordinates of $c(k)$. It has rank one on $Y$. If its whole matrix space has rank one, a common row gives a fixed first kernel, while a common output makes the first rank at most $p$, contradicting (1). Otherwise (6) makes its common kernel have dimension at least $p-2\ge2$; that kernel is killed by both $c$ and every free response, again a contradiction.

We have proved the necessary common-output form

$$
\boxed{\Gamma_k=q\otimes\lambda(k),\qquad 0\ne q\in\mathcal R.}
\tag{7}
$$

The same lift of $q$ defines generalized transports $T_k$ for all $k$, by

$$
JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda(k)(\theta)t.
\tag{8}
$$

They are linear in $k$, kill ineffective coefficients, and satisfy $T_k(a)=-u_0(k)$ and $T_k(b)=-u_1(k)$.

## The mixed affine-fiber lemma

For either tuple (4) or (5), put $f_\lambda(\tau)(v)=\lambda(v\tau)$. For a generic vector $v$,

$$
\boxed{
\operatorname{im}f_\lambda^*
\cap\operatorname{ann}(\ker\rho_v)
=\mathbf k\,\iota_v\lambda,
\qquad \rho_v(\tau)=v\tau.
}
\tag{9}
$$

For (4) this is the contraction calculation in [global-section-boundary-response.md](global-section-boundary-response.md). For (5), the nonzero top volume component makes $\iota_v\iota_w\lambda=0$ equivalent, for generic $v$, to proportionality of the restrictions of $v,w$ to $U$. This leaves exactly the line in (9).

It follows that a fixed nonzero first-invisible source $z$ cannot have its quadratic Cartan potential zero on an entire nonzero affine fiber $f_\lambda(\tau)=t$. Indeed, for generic $v$ with $t(v)\ne0$, its image under $\rho_v$ is the affine hyperplane $\lambda(\theta)=t(v)$ in $\operatorname{im}\rho_v$. The cycle polynomial $F_{v\tau}T_z(v\tau)$ factors through $\rho_v$ and is homogeneous quadratic. Vanishing on this nonzero-offset hyperplane makes it identically zero by scaling. Varying $v$ contradicts the uniform fixed-cycle exclusion. This proof applies to the mixed tuple as well as the pure critical one.

## Dense mixed response classification

In the dense case the generic tuple $\lambda(k)$ has type (5). Its projection to the two top slots is a linear space of tensors of rank at most one. Hence either those slots have one fixed ratio, or their volume support is one fixed $(p+1)$-plane $U$ and the ratio varies.

For a fixed top-slot ratio, introduce one auxiliary covector $e$ and encode the tuple as

$$
\widetilde\lambda(k)=\lambda_{\mathrm{odd}}(k)
+e\wedge\lambda_a(k)
\in\Lambda^{p+1}(W^*\oplus\mathbf k e).
$$

Every encoded form is decomposable, so its linear space is an alpha or beta Grassmannian space.

In an alpha space, let $R'$ be its common $p$-dimensional support and write $\widetilde\lambda=\rho'\wedge t(k)$. The mixed condition makes $e\notin R'$. Projected rank zero would make the generic shadow at most $p$, contrary to the dense case. Modulo the projection of $R'$, if the projected $t$ has rank at least two, linear pointwise compatibility gives $c\bmod R'=a\,t$ for a scalar $a$. The free response there is $\ell(\tau)t$. Thus the generic first line lies in $\ker t$, a fixed source of dimension at most $p$, already excluded. If that projected rank is one, every projected support lies in a fixed $(p+1)$-plane, giving the common-support case below.

In a beta space with support $H'$ of dimension $p+2$, if $e\notin H'$ the projection is injective. The affine constant is then alternating in the dual coordinates, by pointwise compatibility. Eliminating its fixed invisible block gives the same skew normal form and highest-term affine-fiber argument as in the proper-block part of [global-section-boundary-response.md](global-section-boundary-response.md), now with an even ambient dimension $p+2$. An even full block is generically invertible; every odd block is proper and is excluded by (9). Thus this case is impossible. If $e\in H'$, the projected supports lie in the fixed space $H'/\mathbf k e$ of dimension $p+1$.

We are therefore reduced to a fixed support $U$, $\dim U=n=p+1$, with

$$
\lambda(k)=(\iota_{x(k)}\omega_U,c_b(k)\omega_U,c_c(k)\omega_U,0).
\tag{10}
$$

Introduce an auxiliary two-plane $A$, set $V_0=U\oplus A$, and use volume duality on $V_0$. The tuple (10) is equivalent to a linear map

$$
x:K\longrightarrow V_0^*,
$$

whose two auxiliary coordinates are the two odd-slot coefficients. The homogeneous first family is

$$
\boxed{E_\tau(k)=q\otimes\pi S_\tau x(k),}
\tag{11}
$$

where $\pi:V_0\to U$ kills $A$ and $S_\tau:V_0^*\to V_0$ ranges over every alternating matrix. All four omitted slots supply the corresponding exterior coordinates: two auxiliary factors for the critical slot, one for each odd slot, and none for the last slot. The last alternating auxiliary block drops out of (11), consistently with $\lambda_d=0$.

## A proper coefficient kernel in the dense case is excluded

Let $L=x(K)$ have dimension $r$, let $Z=\ker x$, and suppose $r<p+2=n+1$. Write $c=q\otimes b$. A nonzero kernel of $b|_Z$ would make the generic first line fixed, so $b|_Z$ is injective. Put $B=b(Z)\subset U$. Then

$$
\dim B=n+1-r,\qquad
M=\operatorname{ann}_U B\subset U^*,\qquad \dim M=r-1.
$$

After eliminating $Z$, the leading first matrix is the alternating pairing between the row space $M$ and the column space $L$. Since the generic tuple is mixed, $L$ is not contained in $U^*$.

The following elementary alternating-matrix facts apply.

* The unrestricted map $\pi S|_L:L\to U$ is generically injective for $r\le n$ when $L\not\subset U^*$.
* The pairing $M\times L$ has generic rank $r-1$.
* There exist $0\ne x_0\in L$ and $0\ne t\in B$ such that on the affine fiber $\pi Sx_0=t$, that pairing generically has kernel exactly $\mathbf k x_0$.

Here is a direct verification of the last two assertions. A generic alternating pairing between two equal-dimensional subspaces is invertible unless they coincide and their common dimension is odd. To see this, match their distinct complements, pair an even-dimensional intersection internally, and, for an odd intersection with distinct subspaces, use one vector from each complement to pair its remaining vector.

If $M\not\subset L$, choose a mixed $x_0\in L\setminus M$. Fixing $\pi Sx_0=t$ still permits a lift of $t$ annihilated by $x_0$, and leaves an unrestricted alternating form modulo $x_0$. The two spaces $M$ and $L/\mathbf kx_0$ are distinct, so the preceding matching proves full rank. If $M\subset L$ and $r$ is odd, the same choice gives an even square alternating block and again full rank. If $M\subset L$ and $r$ is even, choose $0\ne x_0\in M$. The auxiliary part of a lift of $t$ can be chosen to pair $x_0$ nontrivially with a mixed vector of $L\setminus M$; the remaining square alternating block has even size $r-2$. It is generically invertible. In this last case $t$ lies in the support of the pure critical tuple associated with $x_0$, because $M$ annihilates $B$. These constructions also prove generic full row rank. The first assertion follows by the same matching argument for spaces of dimensions $n\ge r$, whose only equal-space odd exception would require $L=U^*$.

Take maximal minors of the resulting affine $(r-1)\times r$ first matrix to obtain a polynomial kernel generator. Its quotient component has a nonzero highest homogeneous vector $w(\tau)$ in $L$. Lifting back to $Z$ gives the highest full source term

$$
k_{\mathrm{top}}(\tau)=-(b|_Z)^{-1}\pi S_\tau w(\tau)\in Z.
\tag{12}
$$

It is nonzero and has one higher degree, by the generic injectivity in the first assertion. The affine constant contributes only lower degree. On the affine fiber in the third assertion, $w=f(\tau)x_0$ with $f\ne0$ on a dense open, and (12) is the corresponding nonzero scalar multiple of $(b|_Z)^{-1}t$.

The highest global Cartan identity would therefore make the potential of this fixed nonzero invisible source vanish on the entire fiber $f_{\lambda(x_0)}(\tau)=t$. This contradicts (9). Thus

$$
\boxed{x:K\hookrightarrow V_0^*\text{ is injective}.}
\tag{13}
$$

## The full dense mixed block

The image in (13) is a hyperplane of $V_0^*$, of dimension $n+1=p+2$. If its auxiliary projection has dimension one, it contains $U^*$ and is exactly the full one-auxiliary beta space excluded in [global-section-pfaffian-cycle.md](global-section-pfaffian-cycle.md).

If the auxiliary projection has dimension two, choose a basis preserving the auxiliary kernel of $\pi$ so that the domain hyperplane omits one dual coordinate from $U$. Then (11) has the homogeneous matrix form

$$
\boxed{
\begin{pmatrix}
r^{\mathsf T}&t^{\mathsf T}\\
B&C
\end{pmatrix},
\qquad
B\text{ alternating of size }p,\quad
C\text{ of size }p\times2,
}
\tag{14}
$$

with all displayed entries independently available from the actual omitted tuple. The constant first matrix remains arbitrary; it has not been asserted alternating or removed.

The even block $B$ is generically invertible. The Schur row $t^{\mathsf T}-r^{\mathsf T}B^{-1}C$ is generically nonzero, proving homogeneous rank $p+1$. A kernel vector necessarily has nonzero auxiliary coordinates, so its tuple has shadow rank $p+1$. The incidence calculation (3), now for the homogeneous matrix, proves that its kernel-line map is dominant onto $\mathbb P(K)$.

A polynomial generator of a hypothetical global line has highest homogeneous term in that homogeneous kernel. Its highest Cartan cycle is therefore precisely the cycle excluded by [global-section-mixed-cycle-exclusion.md](global-section-mixed-cycle-exclusion.md). Its hypotheses hold: the critical component is nonzero because an injective $(p+2)$-space cannot fit into the two odd scalar coordinates, the mixed shadow is (5), and both homogeneous rank and dominance were just proved. This excludes the dense case.

## The pure critical hypersurface is a quadric

Return to the hypersurface case. We have (7) with every noncritical component of $\lambda$ zero. Since $Y$ spans $K$, compatibility puts $c=q\otimes b$ for a linear map $b:K\to W^*$. On $Y$, the critical form $\lambda(k)$ is decomposable and

$$
b(k)\wedge\lambda(k)=0.
\tag{15}
$$

All Pluecker quadrics of $\lambda(k)$ and all components of (15) vanish on $Y$. At least one of these quadratic polynomials is nonzero on $K$. Otherwise every nonzero $\lambda(k)$ would be decomposable and compatible, with an affine omitted fiber of codimension $p$. The incidence over the irreducible open $\mathbb P(K)\setminus\mathbb P(\ker\lambda)$ would then be an irreducible affine-space torsor of dimension $\dim\mathcal E+1$. It meets the maximal-first-rank omitted open, because the actual moving first line there has nonzero response. That intersection is consequently a nonempty open of the same dimension. Its projection to the omitted space has point fibers, since the restricted first kernel in (1) is a line. This is impossible for a source of dimension $\dim\mathcal E+1$ mapping into a space of dimension $\dim\mathcal E$. Thus the incidence cannot be dismissed as lying entirely over a bad-rank locus, and the claimed nonzero quadratic exists.

As $Y$ is nonlinear and irreducible, a nonzero quadratic vanishing on it must define it up to scalar. Therefore

$$
\boxed{Y\text{ is an irreducible quadric hypersurface}.}
\tag{16}
$$

## Small coefficient image is already excluded

Let $r=\dim\lambda(K)$. The case $r=1$ was the excluded common-dual case. If $2\le r\le p$, incidence over $\mathbb P(\lambda(K))$ and the contraction rank floor show that the homogeneous evaluation $E_\tau$ is generically injective on this coefficient image: every fixed nonzero form imposes at least $p$ omitted conditions, while the projective source dimension is at most $p-1$.

Thus $\ker E_\tau=Z=\ker\lambda$ generically, with $\dim Z=p+2-r\le p$. The highest term of a polynomial global line value must lie in $Z$. Its highest Cartan equation is then impossible because the evaluated quadratic Cartan map is generically injective on every fixed invisible space of dimension at most $p$, by [global-section-cartan-codimension.md](global-section-cartan-codimension.md).

It remains to consider $r\ge p+1$.

## The affine fiber supplies the homogeneous cycle

For generic $[k]\in Y$, the full first-compatible fiber is an affine space

$$
F_k=\{\tau:c(k)+E_k(\tau)=0\}
$$

of codimension $p$. It meets the generic global open densely, so its complete second obstruction vanishes identically on that fiber. The first source correction is uniquely affine in $\tau$ there.

Choose $\tau_0\in F_k$ and put $L_k=\ker E_k$. Along $\tau_0+t\sigma$, $\sigma\in L_k$, the degree-one first correction is $-T_k(v\sigma)$, because the defect in (8) vanishes on $v\sigma$. Taking the quadratic coefficient of the complete second equation therefore gives

$$
\boxed{F_{v\sigma}T_k(v\sigma)=0
\quad(\sigma\in L_k,\ v\in W).}
\tag{17}
$$

The affine constant has been retained before this highest-degree extraction. Polynomial continuation on the constant-rank kernel bundle over $Y\setminus\mathbb P(\ker\lambda)$ extends (17) to every source there.

For generic $v$, the contraction-shadow calculation for decomposable $\lambda(k)$ now gives

$$
F_\theta T_k(\theta)=0
\quad\text{when }[k]\in Y,
\ \theta\in\mathcal A_v,
\ \lambda(k)(\theta_a)=0,
\ \iota_v\lambda(k)\ne0.
\tag{18}
$$

## The exceptional source base locus is too small

For a linear space of $p$-forms of dimension $r$, contraction by a generic vector has rank at least $\min\{r,p\}$. Indeed, every fixed nonzero form has vector-annihilator codimension at least $p$; projective incidence gives this rank bound exactly as in the conormal argument.

Here $r\ge p+1$, so the restrictions of $k\mapsto\lambda(k)$ to $\mathcal A_v$ have rank at least $p\ge4$ for generic $v$. Their common kernel $B_v\subset K$ therefore has codimension at least $p$. In particular it cannot contain a component of a hyperplane section of $Y$.

For a fixed generic $\theta\in\mathcal A_v$, let

$$
H_\theta=\{[k]:\lambda(k)(\theta_a)=0\}.
$$

Equation (18) is known on the complement of $\mathbb P(B_v)$ in $Y\cap H_\theta$, hence on a dense subset of every component, and extends over the whole section.

For generic $\theta$ this quadric section spans $H_\theta$. To verify this directly, an irreducible quadric has rank at least three. Restriction to a hyperplane decreases rank by at most two; if the rank is at least four, the resulting quadric has rank at least two and its support spans that hyperplane. For rank three, the hyperplanes whose restriction has rank one form the dual nonsingular conic in a projective two-plane. The present linear system has dimension at least $p\ge4$ as a vector space and cannot be contained in that conic. Thus a generic member again has a linearly nondegenerate section.

This base-locus check is necessary. A rank-two linear system can lose an entire section component inside its fixed base, so the spanning assertion alone would not justify extending (18).

Since $k\mapsto F_\theta T_k(\theta)$ is linear, it now vanishes on the whole linear hyperplane underlying $H_\theta$. Hence, on each generic vector slice, there is a common coefficient-linear map $\mathcal R_v$ such that

$$
F_\theta T_k(\theta)
=\lambda(k)(\theta_a)\mathcal R_v(\theta)
\quad(k\in K,\ \theta\in\mathcal A_v).
\tag{19}
$$

Polynomial factorization uses two independent restricted linear forms, which are available by the preceding rank bound. Pairwise vector-slice intersections then glue these maps to one full coefficient-linear $\mathcal R$, exactly as in the established common-response proof. A generic pair of vectors has a nonzero double contraction against some nonzero critical form; such pairs may be chosen simultaneously in a basis, and the exterior monomial intersections span each vector slice.

## The actual multiplier and derivation contradiction

The critical part of (19), evaluated at a decomposable coefficient, places $\mathcal R_a$ in the corresponding actual carrier. The simultaneous [carrier multiplier theorem](global-section-carrier-gauge.md) makes it multiplication by a fixed critical source.

Every other coefficient-dual slot of $\lambda$ is zero. For a critical input and one of these inactive slots, polarization of (19) gives a response factoring through exterior multiplication after subtraction of the term $\lambda(k)(\xi)\mathcal R_g(\eta)$. Substituting the ineffective input $D$ kills that product factor, because its input degree is above $2p$. The nested-carrier argument then gives a fixed multiplier in each inactive slot as well. Consequently

$$
\mathcal R(\theta)=F_\theta w
\quad\text{for one actual source }w\in P.
$$

Change the common representative of $q$ and the generalized transports by $t'=t+Jw$ and $T'_k=T_k-\lambda(k)w$. Their common-vector cycle is now zero for every $k$ and every omitted tuple. The full product-factorization and critical-product classification give pure critical conformal symplectic derivations $\delta_k$. The endpoint normalization makes the map $k\mapsto\delta_k$ injective, and its image satisfies

$$
\delta_k(\alpha\theta)=-\lambda(k)(\theta)t'_0,
\qquad
\delta_k(\beta\theta)=-\lambda(k)(\theta)t'_1.
$$

This is a $(p+2)$-dimensional actual linear family forbidden by [global-section-rank-one-derivation.md](global-section-rank-one-derivation.md). That theorem permits arbitrary linear functionals; decomposability away from $Y$ is not needed. The hypersurface case is therefore excluded.

## Exact conclusion

Both alternatives in (3) are impossible under generic global survival. Thus, on the common actual coefficient open,

$$
\boxed{
\dim K=p+2,\quad
\operatorname{rank}_{\mathrm{gen}}(\Phi|_K)=p+1
\quad\Longrightarrow\quad
\text{the generic restricted first-kernel line is not global}.
}
$$

For $K=K_1$, this gives generic global-section vanishing in the branch $\dim K_1=p+2$ and full first rank $p+1$. The fixed-subspace form is also available for a later dimension argument. The proof uses the actual Cartan cycle to remove the classified responses. Neither an abstract bordered alternating matrix nor a quadric kernel-image variety is asserted to be an actual surviving example. Other first-rank branches at this next source size require their own argument.
