# The depth-zero compound is a balanced-bundle problem on a line

Date: 2026-11-15. Status: the pointwise surjection, exact kernel bundle, and splitting/nullity criterion below have complete derivations, pending independent review. They apply to each actual constant-rank net, including the repaired chain. No balanced splitting of that particular family is assumed or proved.

The [entry](../ENTRY.md) was reread in full. The actual [depth-zero body model](depth-zero-body-model.md), [constant-rank chain](diagonal-cross-pfaffian.md), and [complete star reduction](repaired-star-transfer.md) are accepted inputs. The only general bundle input is the splitting theorem for vector bundles on the projective line; an algebraic proof is given in [Schoemann–Wiedmann, *Another proof of Grothendieck's theorem*](https://arxiv.org/abs/1712.03056). No finite physical instance or numerical rank calculation is used.

## The same body operator as a family of binary differential maps

Let $U$ have dimension $q=2h+1$, let $r=\binom q2=hq$, and let $\Omega(x,y,z)$ be one actual alternating net having rank $2h$ at every point of $\mathbb P^2$. Fix $c\ge1$ and assume $h>c$.

In the complete realization of $M_{0,2c}$, take

$$
x=u\partial_f,\qquad
y=\frac{v\partial_f-u\partial_e}{2},\qquad
z=-v\partial_e.
\tag{1}
$$

The full critical source and target are respectively

$$
\Lambda^2U\otimes\operatorname{Sym}^{c+1}\langle e,f\rangle
\otimes\operatorname{Sym}^{c-1}\langle u,v\rangle,
$$

$$
\Lambda^2U^*\otimes\operatorname{Sym}^{c-1}\langle e,f\rangle
\otimes\operatorname{Sym}^{c+1}\langle u,v\rangle.
\tag{2}
$$

For fixed $[u:v]\in\mathbb P^1$, the ordinary compound in (1) is a second-order constant-coefficient differential operator in $e,f$. As $[u:v]$ varies, its coefficients are homogeneous quadratics. It therefore defines an actual bundle map

$$
\mathscr D_{\Omega,c}:
\mathcal O^{r(c+2)}
\longrightarrow\mathcal O(2)^{rc}
\quad\text{on }\mathbb P^1_{[u:v]}.
\tag{3}
$$

The map in (2) is exactly $H^0(\mathscr D_{\Omega,c}(c-1))$. This construction uses the original full differential, before any source elimination.

## Every fiber is surjective

Pair binary polynomials by the usual factorial pairing, so the transpose of differentiation is multiplication by the dual binary variable. Denote the variables dual to $e,f$ by $\epsilon,\phi$. The transpose of a fiber of (3) is multiplication by the ordinary compound of

$$
\Omega\left(u\phi,\frac{v\phi-u\epsilon}{2},-v\epsilon\right).
\tag{4}
$$

For nonzero $(u,v)$, the displayed map from $(\epsilon,\phi)$ to $(x,y,z)$ is injective. If $u\ne0$, $x=0$ gives $\phi=0$, and $y=0$ then gives $\epsilon=0$; the case $u=0$, $v\ne0$ follows from $z,y$. Thus (4) has rank $2h$ at every point of $\mathbb P^1_{[\epsilon:\phi]}$.

Its coefficient line is tangent to the fixed null conic, since

$$
xz-y^2=-\frac14(u\epsilon+v\phi)^2.
\tag{5}
$$

The tangency is descriptive; the rank argument uses the complete constant-rank hypothesis on the original net.

Let $P$ be the signed degree-$h$ Pfaffian vector of the pencil (4). It has no common zero. On this second projective line, define

$$
0\longrightarrow\mathcal O(-h)
\xrightarrow{P}\mathcal O^q
\longrightarrow\mathcal E\longrightarrow0.
\tag{6}
$$

The induced alternating form on $\mathcal E$ is nondegenerate with values in $\mathcal O(1)$, so $\mathcal E\simeq\mathcal E^*(1)$. The bundle $\mathcal E$ is globally generated. In its line-bundle splitting, every degree is therefore nonnegative; self-duality with the indicated twist makes every degree at most one. Its rank is $2h$ and its degree is $h$. Consequently

$$
\boxed{\mathcal E\simeq\mathcal O^h\oplus\mathcal O(1)^h.}
\tag{7}
$$

This proves the needed pencil structure directly, without making a parameter-dependent auxiliary congruence or choosing unrelated pencil entries.

The linear pencil as a map $\mathcal O(-1)^q\to\mathcal O^q$ has kernel $\mathcal O(-h-1)$ and source quotient $\mathcal E(-1)$. The kernel of its second exterior power is therefore

$$
\mathcal O(-h-1)\otimes\mathcal E(-1)
\simeq\mathcal O(-h-2)^h\oplus\mathcal O(-h-1)^h.
\tag{8}
$$

Indeed, the kernel of the exterior square of a constant-rank map with a line kernel is that line tensored with its source quotient, fiberwise and hence as bundles.

After twisting (8) by $c+1$, the polynomial kernel of the transpose fiber map in degree $c-1$ is

$$
H^0\!\left(\mathcal O(c-h-1)^h\oplus\mathcal O(c-h)^h\right)=0
\qquad(h>c).
\tag{9}
$$

Thus every transpose fiber is injective and every fiber of (3) is surjective. This is uniform in $h,c$ and in the actual net. In particular it applies throughout the physical depth-zero range $c\ge2$, $h\ge2c-1$.

## The complete kernel bundle and its exact nullity

Define $\mathcal F_{\Omega,c}=\ker\mathscr D_{\Omega,c}$. The fiber theorem proves the exact sequence of vector bundles

$$
\boxed{0\longrightarrow\mathcal F_{\Omega,c}
\longrightarrow\mathcal O^{r(c+2)}
\xrightarrow{\mathscr D_{\Omega,c}}\mathcal O(2)^{rc}
\longrightarrow0.}
\tag{10}
$$

It follows that

$$
\operatorname{rk}\mathcal F_{\Omega,c}=2r,
\qquad\deg\mathcal F_{\Omega,c}=-2rc.
\tag{11}
$$

Write its unique splitting degrees as

$$
\mathcal F_{\Omega,c}\simeq\bigoplus_{i=1}^{2r}\mathcal O(-d_i),
\qquad d_i\ge0,\qquad\sum_i d_i=2rc.
\tag{12}
$$

Nonnegativity follows because this bundle is a subbundle of a trivial bundle. Twisting (10) by $c-1$ and taking cohomology gives exactly the original finite compound and its complete kernel and cokernel. Since $c\ge1$, both ambient line-bundle sums have zero first cohomology. Hence

$$
\boxed{
\begin{aligned}
\dim\ker(\Lambda^2\Omega|_{M_{0,2c}})
&=h^0(\mathcal F_{\Omega,c}(c-1))
=\sum_i\max(c-d_i,0),\\
\dim\operatorname{coker}(\Lambda^2\Omega|_{M_{0,2c}})
&=h^1(\mathcal F_{\Omega,c}(c-1))
=\sum_i\max(d_i-c,0).
\end{aligned}}
\tag{13}
$$

The two dimensions agree by the sum in (12), as they must for the square map in (2). In particular,

$$
\boxed{
\Lambda^2\Omega|_{M_{0,2c}}\text{ is injective}
\iff\mathcal F_{\Omega,c}\simeq\mathcal O(-c)^{2r}.}
\tag{14}
$$

Equivalently, the normalized degree-zero bundle $\mathcal F_{\Omega,c}(c)$ must be trivial. Semistability on $\mathbb P^1$ is equivalent to this same condition. No appeal to generality in a vector-bundle moduli space is made.

## Consequence for the actual repaired chain

For the chain with distinct nonzero nodes and nonzero star weights, constant rank is already proved. Its entire even auxiliary compound is also invertible. Therefore the three quantities

$$
\dim\ker\mathsf S,
\qquad\dim\ker(\Lambda^2\Omega|_{M_{0,2c}}),
\qquad\sum_i\max(c-d_i,0)
\tag{15}
$$

are exactly equal, where $\mathsf S$ is the full actual star Schur operator. The primitive diagonal factors, literal first-factor sources, and unique mixed exterior-square repair are all included in this equality; none is discarded by taking the bundle in (10).

This differs from sheafifying the polynomial compound cokernel on $\mathbb P^2$, which loses coefficient-origin modules as explained in [the earlier comparison](compound-bundle-interpolation.md). Here the vector bundle is built from the original complete finite body differential, and its cohomology in (13) recovers that differential exactly.

The remaining actual-chain question is its splitting type. Fiberwise surjectivity, the degree calculation, and a balanced generic matrix of the same sizes do not prove (14) for the correlated chain. Likewise a witness elsewhere in the full net space proves a generic full-net statement but does not place this particular chain in that open. A useful continuation would compute the actual splitting or its elementary modifications from the ordered nodes and top-star weights, preserving their correlations.
