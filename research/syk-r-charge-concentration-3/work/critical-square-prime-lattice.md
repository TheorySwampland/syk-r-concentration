# The critical square map at the prime boundary

Date: 2026-10-28. Status: the lower critical-map arithmetic proof, its stated lattice consequences, and the adjacent upper-map Frobenius obstruction below are complete derivations, awaiting independent review. Work is frozen at the owner's quota stop. The unit entry was reread in full. No finite-prime rank computation or parameter enumeration was used.

Fix $n\ge2$ and suppose $p=2n+1$ is prime. Write $A=\mathbb Z_{(p)}$. The actual coefficient map is

$$
\alpha_n:A[B_0,\ldots,B_{2n}]_n\longrightarrow
A[a_0,\ldots,a_n]_{2n},\qquad
B_r\longmapsto b_r=\sum_{i+j=r}a_i a_j.
\tag{1}
$$

**Theorem.** The map (1) is an isomorphism over $A$. Its reduction modulo p is an isomorphism, and its inverse has p-integral coefficients in the ordinary monomial bases.

The proof below adapts the constant-rank-complex mechanism of [Raicu–Sam–Weyman–Yang, Sections 3.1–3.2 and 4.1, version 2](https://arxiv.org/html/2602.15175v2#S3.SS1). It proves the needed characteristic-p hypotheses directly. It does not reduce their characteristic-zero maximal-rank theorem or identify a high symmetric power with its dual.

## The constant-rank map in characteristic p

Work first over an algebraic closure k of $\mathbb F_p$. Let $V_j=k[X,Y]_j$, and consider $\mathbb P(V_n)$ with its usual coefficient coordinates. For a nonzero $F\in V_n$, form the actual first-transvectant map

$$
\omega_F:V_{2n}\longrightarrow V_{3n-2},\qquad
H\longmapsto F_XH_Y-F_YH_X.
\tag{2}
$$

Its kernel is exactly $kF^2$. Indeed, on an affine chart equation (2) is, up to the nonzero scalar n, the equation

$$
F H'-2F'H=0,
\qquad\text{equivalently }(H/F^2)'=0.
$$

Over k, a rational function with zero derivative belongs to $k(t^p)$. Every order in the divisor of $H/F^2$, including its order at infinity, lies between $-2n$ and $2n$. Since $2n<p$, the only orders in that interval divisible by p are zero. Thus the rational function is constant, proving the claim. The zero H causes no exception.

Consequently the bundle map defined by (2) has constant rank $2n$. Taking its ordinary vector-space dual, with no apolar identification of $V_{3n-2}$, gives the exact sequence

$$
0\longrightarrow\mathcal E\longrightarrow
V_{3n-2}^{*}\otimes\mathcal O(-1)
\xrightarrow{\phi}V_{2n}^{*}\otimes\mathcal O
\xrightarrow{\theta}\mathcal O(2)\longrightarrow0.
\tag{3}
$$

The last map evaluates a linear coefficient function on $F^2$. In the ordinary coefficient basis it is exactly $B_r\mapsto b_r$ from (1). Thus its degree-n symmetric-power map on global sections is the actual $\alpha_n$.

The ranks and determinant in (3) are

$$
\operatorname{rank}\mathcal E=n-1=:r,\qquad
\det\mathcal E=\mathcal O(-3r).
\tag{4}
$$

No characteristic-zero syzygy presentation is used to establish (3).

## The required complex argument over k

Let $\mathcal C=[\mathcal C^{-1}\xrightarrow\phi\mathcal C^0]$ be (3) in degrees $-1,0$. Put

$$
\mathcal S_j=\operatorname{Sym}^j(\mathcal C),\qquad
\mathcal D=\mathcal C^\vee[1](-1),\qquad
\mathcal W_j=\bigwedge^j(\mathcal D).
$$

Only powers $j\le n$ are needed. All factorials through n are units in k, so these are the usual symmetric and exterior complexes, with their Koszul signs. In particular

$$
\mathcal S_j^{-i}
=\bigwedge^i V_{3n-2}^{*}\otimes
\operatorname{Sym}^{j-i}V_{2n}^{*}\otimes\mathcal O(-i),
\qquad0\le i\le j.
\tag{5}
$$

The terms of $\mathcal W_j$ are also constant vector spaces tensored with $\mathcal O(-i)$ in degree $-i$. Their constant vector spaces are the literal duals of those occurring in (3); self-duality of $V_{3n-2}$ is not assumed.

The following three facts suffice.

First, $\mathcal S_r$ and $\mathcal W_r$ are isomorphic as complexes. The derived pairing is constructed from the quotient $\theta:\mathcal C\to\mathcal O(2)$ and

$$
\delta=(1\otimes\theta)-\tau(\theta\otimes1):
\mathcal C\otimes\mathcal C\longrightarrow
\ker(\theta)\otimes\mathcal O(2).
$$

Take its r-th divided power, preceded by the natural polarization map from two r-th powers. Divided and symmetric powers agree here because $r!$ is invertible. Locally, constant rank splits $\mathcal C$ up to a contractible summand as $\mathcal E[1]\oplus\mathcal O(2)$. The pairing between its degree-$i$ and degree-$(r-i)$ pieces is, up to a unit whose factors are at most r, the ordinary exterior pairing

$$
\bigwedge^i\mathcal E\otimes\bigwedge^{r-i}\mathcal E
\longrightarrow\det\mathcal E.
$$

It is perfect. Because the construction uses the globally defined $\delta$, these local perfect pairings give the derived isomorphism

$$
\mathcal S_r\simeq
\mathcal S_r^\vee[r]\otimes\det\mathcal E\otimes\mathcal O(2r)
=\mathcal S_r^\vee[r](-r)=\mathcal W_r.
\tag{6}
$$

This is also a strict isomorphism of the displayed complexes. Every higher Ext between the line bundles $\mathcal O(-i)$, $0\le i\le r=n-1$, is zero on $\mathbb P^n$. Thus the derived isomorphism and its inverse are represented by chain maps. A chain homotopy between their compositions and the identity would have components

$$
\operatorname{Hom}(\mathcal O(-i),\mathcal O(-i-1))=0.
$$

The compositions are therefore the identity as chain maps. This argument is characteristic-free and requires no semisimplicity of an $\operatorname{SL}_2$ representation.

Second, let a hat denote augmentation in degree one by the degree-zero cohomology sheaf. The quotient $\theta$ gives the symmetric derivation

$$
\widehat{\mathcal S}_n\simeq
\widehat{\mathcal S}_{n-1}(2).
\tag{7}
$$

To verify it locally, the cohomology summand $\bigwedge^i\mathcal E\otimes\mathcal O(2(n-i))$ maps by the scalar $n-i$ to the corresponding summand on the right. Since $\operatorname{rank}\mathcal E=n-1$, only $0\le i\le n-1$ occurs, and every such scalar is a unit. Augmentation removes the degree-zero summand on both sides, with its nonzero scalar retained.

Third, $\mathcal D$ has kernel $\mathcal O(-3)$ and cokernel $\mathcal E^\vee(-1)$. Multiplication by its kernel class supplies

$$
\widehat{\mathcal W}_{r}\simeq
\mathcal W_{r-1}(-3)[1].
\tag{8}
$$

Locally this follows by writing $\mathcal D$ as $\mathcal O(-3)[1]\oplus\mathcal E^\vee(-1)$ up to a contractible summand. Multiplication by the odd kernel class identifies exactly the negative-degree exterior-power summands; its possible coefficients lie between 1 and r and are units. The augmentation removes the remaining degree-zero summand. This verifies (8) in the required characteristic without an unproved change of symmetric-power convention.

The isomorphism (6) identifies their degree-zero cohomology line bundles by a nonzero scalar, so it also identifies the augmented complexes. Combining (6)--(8) gives

$$
\boxed{\widehat{\mathcal S}_n
\simeq\mathcal W_{n-2}(-1)[1].}
\tag{9}
$$

Every term on the right is a sum of line bundles among $\mathcal O(-1),\ldots,\mathcal O(-(n-1))$. All their cohomology groups vanish on $\mathbb P^n$ over any field. Hence the hypercohomology of (9) is zero.

On the left, the negative-degree terms of (5) are sums of $\mathcal O(-i)$ for $1\le i\le n$, which are likewise acyclic. The only global-section map left by the hypercohomology spectral sequence is

$$
\operatorname{Sym}^n(V_{2n}^{*})
\xrightarrow{\alpha_n}H^0(\mathbb P^n,\mathcal O(2n)).
$$

Its kernel and cokernel are both zero. This proves the actual critical-map theorem over k, and hence over $\mathbb F_p$ by faithful field extension.

## Denominator and lattice conclusion

The arithmetic checks in the proof are explicit:

* Constant rank uses $2n<p$ and the unit n.
* Symmetric/divided-power comparisons and the local derivative maps use factorials and integers of orders at most n.
* The larger space $V_{3n-2}$ is kept with its raw dual. No factorial $(3n-2)!$ or apolar self-duality in that degree is used.
* The line-bundle cohomology and the chain-map strictification use no characteristic-zero representation theory.

Both free modules in (1) have rank $\binom{3n}{n}$. Their integral matrix is square, and its reduction has nonzero determinant. Its determinant is consequently a unit in $\mathbb Z_{(p)}$. The adjugate formula proves that (1) has its inverse over that ring. This is a saturation statement for the actual coefficient lattices, not only an equality of dimensions in characteristic zero.

For $0\le r\le n$, the moment normalizations are units and satisfy

$$
\binom{2n}{r}=\binom{p-1}{r}\equiv(-1)^r\pmod p,
\qquad
\frac{(-1)^r}{\binom{2n}{r}}\equiv1\pmod p.
\tag{10}
$$

Thus the actual critical inverse in the normalized lower $\Theta$ operator may be reduced modulo p. This conclusion does not permit reduction of an inverse at a different form degree.

## The highest-source lattice that survives

Let $\mathcal L\subset A[g_0,\ldots,g_{n+1}]_n$ be the kernel of the integral translation derivation

$$
L_G=\sum_{j=1}^{n+1}(n-j+2)g_{j-1}\partial_{g_j}.
$$

It is saturated, because it is the kernel of a map between free A-modules. A primitive nonzero element of $\mathcal L$ has nonzero reduction in the full coefficient lattice.

Every such integral highest source has full additive-group invariance

$$
Q(G(t+s))=Q(G(t))
\tag{11}
$$

as an identity over A: it holds over its characteristic-zero fraction field, and both sides have p-integral polynomial coefficients. Its reduction therefore retains every Hasse coefficient of (11), including orders at least p. This is stronger than merely being killed by the reduced derivation $L_G$.

For these actual reductions, incidence has distinguished-root degree at most n, so $r!$ is a unit for every required Taylor coefficient. Consequently

$$
Q((t-x)F)=\sum_{r=0}^{n}\frac{x^rL_F^rf}{r!},
\qquad f=Q|_{g_{n+1}=0},
\qquad L_F^{n+1}f=0,
\qquad a_n\mid M_Ff
\tag{12}
$$

survive with their actual coefficients. Moreover a nonzero such highest source still has $f\ne0$ and $a_n\nmid f$. For the latter statement, divisibility would make its symmetric root polynomial vanish when the distinguished root collides with a retained root. Full invariance (11) and symmetry give every collision. In odd characteristic each collision factor divides twice, so the squared Vandermonde divides the root polynomial. Its separate degree $2n$ exceeds the source width n, forcing zero. This argument is valid over an algebraic closure and hence over the original field.

No equality is asserted between the reduction of $\mathcal L$ and the full kernel of $L_G$ over $\mathbb F_p$. Nor is the characteristic-zero sufficiency theorem from the two displayed conditions in (12), or the opposite-weight decomposition of the whole multiplier space, imported into characteristic p. Total representation weights can exceed p even though the distinguished-root width is smaller than p.

Using (1), the endpoint implication also remains valid on these actual highest reductions:

$$
\alpha_n^{-1}(a_0^{n-1}a_nf)\in B_{2n}k[B]_{n-1}
\quad\Longrightarrow\quad a_n\mid f\quad\Longrightarrow\quad Q=0.
\tag{13}
$$

No semisimple representation decomposition enters (13).

## The adjacent upper inverse fails

Put $N=n+1$ and now square a form $G(z)=\sum_{j=0}^{N}g_jz^j$ of degree N. The adjacent map $\alpha_N^{[N]}$ is not injective modulo p. For every index

$$
n+2\le k\le2n,
$$

consider the degree-N polynomial

$$
\boxed{R_k(C)=[z^k]\left(\sum_{r=0}^{2N}C_rz^r\right)^N.}
\tag{14}
$$

It is nonzero: the coefficient of $C_0^{N-1}C_k$ is $N\not\equiv0\pmod p$. But after the actual square substitution,

$$
\alpha_N^{[N]}R_k=[z^k]G(z)^{2N}
=[z^k]G(z)^{p+1}
=[z^k]G(z)^pG(z)=0.
\tag{15}
$$

Every index in the last product has the form $pi+j$, $0\le j\le N$. The range $N<k<p$ in (14) is absent. It is nonempty for every $n\ge2$ under consideration.

Thus the lower inverse in (1) is p-integral, while the adjacent upper critical inverse used in the characteristic-zero source-defect constructions is not. Those adjacent constructions must not be reduced modulo p by writing the same inverse symbol. Equations (14)--(15) are a uniform Frobenius obstruction, not a finite-prime rank observation.

This arithmetic batch is frozen. It proves the stated lower lattice isomorphism and upper singularity, and records exactly which highest-source identities survive. No further comparison, full RC conclusion, or new research campaign is included.
