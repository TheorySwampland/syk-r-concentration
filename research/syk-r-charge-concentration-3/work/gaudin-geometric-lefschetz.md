# Geometric Lefschetz model and a common-polarization obstruction

Date: 2026-10-28. Status: the exact tensor-cohomology realization and the obstruction to a single polarization of all coordinate-slice rows below are proved; independent review is pending. No rank conclusion for the actual coinvariant blocks is obtained. A coupled mixed-Hodge or Schur-complement realization remains open.

The unit [entry](../ENTRY.md) was reread in full. This note concerns the literal map in [the covariant-shift note, equation (11)](gaudin-covariant-shift.md#the-actual-constant-block-map). It preserves the coefficient primitive projection, the Hodge star, and the output primitive projection. The fixed-slice spectrum from [the coinvariant-map note](gaudin-coinvariant-map.md#exact-parabolic-spectrum-of-the-boolean-row) is used as an input, without rederiving its coefficient algebra. No finite parameter instance, enumeration, or numerical rank is used.

## Exact tensor-cohomology realization

Fix $p\ge2$ and $N=3p-1$. Write

$$
T_N=\mathbb R[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad
f=\sum_i f_i,\qquad
P_p=\ker(f|(T_N)_p).
\tag{1}
$$

Here $f_i$ deletes $z_i$ when it is present, and gives zero otherwise. Let $X=(\mathbb P^1)^N$, with the product of Fubini–Study metrics normalized so that each factor has area one. Represent $z_i$ by its pulled-back area form. Then

$$
H^{2r}(X;\mathbb R)=(T_N)_r,\qquad
\star_X z_I=z_{I^c},
\tag{2}
$$

and the monomials $z_I$ are an orthonormal harmonic basis. All factor degrees are even, so (2) has no permutation sign. Multiplication by $L$ is the Kähler raising operator; its adjoint is exactly $f$. Thus the Boolean $P_p$ is the ordinary Kähler primitive space in degree $2p$.

The projector used by the actual map is the orthogonal primitive projector. An explicit correspondence formula is

$$
\boxed{
\pi_p
=\sum_{j=0}^p
\frac{(-1)^j}{j!(p+1)_j}L^jf^j,
}
\qquad
(p+1)_j=(p+1)(p+2)\cdots(p+j).
\tag{3}
$$

The denominator at $j=0$ is one. For completeness, the $\mathfrak{sl}_2$ relation on a degree-$p$ input gives

$$
fL^jf^j
=L^jf^{j+1}+j(N-2p+j+1)L^{j-1}f^j.
\tag{4}
$$

The consecutive coefficients in (3) cancel in $f\pi_p$. The operator fixes $\ker f$ and is selfadjoint, since every $L^jf^j$ is selfadjoint. This proves (3) with the exact normalization $N-2p+2=p+1$.

Every operator in (3) is an algebraic correspondence on $X$. If $\operatorname{pr}_{\widehat i}:X\to(\mathbb P^1)^{N-1}$ forgets the $i$th factor, then

$$
f_i=\operatorname{pr}_{\widehat i}^{\,*}
(\operatorname{pr}_{\widehat i})_*,
\qquad
\star_X=\prod_i(z_i\wedge-+f_i).
\tag{5}
$$

On degree $2p-1$, the star correspondence has the effective kernel

$$
\Gamma_\star
=\sum_{|I|=2p-1}
z_{I^c}\boxtimes z_{I^c}
\in H^{4p}(X\times X).
\tag{6}
$$

Indeed pushing $z_J$ against its first factor leaves exactly $z_{J^c}$ on the second factor. Formula (3), in contrast, is an alternating correspondence.

Let $\mathcal F=\operatorname{Fl}(\mathbb C^N)$, and let $a_i$ denote its ordered tautological Chern roots. The graded Weyl-algebra identification is

$$
H^{2\bullet}(\mathcal F;\mathbb C)
=\mathcal C
=\mathbb C[a_1,\ldots,a_N]/(e_1,\ldots,e_N).
\tag{7}
$$

The Weyl action in (7) is the one that permutes the $a_i$; it is not the cohomologically trivial action of permutation matrices by left translation. This convention and the coinvariant presentation are explicitly recorded in [Carrell–Kaveh, Section 1](https://arxiv.org/pdf/1505.06404#page=1).

On $\mathcal F\times X$, set

$$
\Omega=\sum_i a_i z_i,\qquad
\mathfrak h=(1\otimes\pi_p)\Omega^p.
\tag{8}
$$

The class $\Omega$ has bidegree $(1,1)$ in flag and Boolean degrees, hence cohomological degree four. It is not a divisor class on the product. All operations below act only on the $X$ factor unless indicated. The exact coinvariant map is

$$
\boxed{
\overline A_h
=(1\otimes\pi_p\star_X)
\circ M_{\mathfrak h}:
(\mathcal C_t\otimes(T_N)_{p-1})^{S_N}
\longrightarrow
(\mathcal C_{t+p}\otimes P_p)^{S_N}.
}
\tag{9}
$$

Multiplication has intermediate Boolean degree $2p-1$, so (2) then gives degree $p$. The diagonal Weyl action commutes with every operation in (9). Thus this is an identification of the actual operator, not only an identification of its source and target representations.

For $u\in P_p$, the scalar specialization at a real parameter vector $a$ satisfies the useful exact identity

$$
\left\langle u,A_h(a)\beta\right\rangle_X
=\int_X u\,h(a)\,\beta,
\qquad
h(a)=\pi_p\left(\sum_i a_i z_i\right)^p.
\tag{10}
$$

Here the pairing on the left is the Boolean coefficient pairing. Formula (10) retains both projections: the output projection disappears only because it is tested against primitive $u$, whereas the projection defining $h$ remains inside the integral.

The real parameter specialization in (10) is taken in the polynomial family before passing to the coinvariant quotient. In (7)--(9), the $a_i$ are nilpotent cohomology classes; they cannot simultaneously be specialized to distinct nonzero real numbers. The accepted constant-block theorem relates these two settings, but they are not the same specialization.

## What ordinary positivity does and does not give

A real primitive class $v=\sum_{|I|=p}v_Iz_I$ obeys

$$
0=f^pv=p!\sum_Iv_I.
\tag{11}
$$

The pseudo-effective cone of codimension-$p$ classes on $X$ is exactly the nonnegative orthant in this monomial basis. Each coordinate class is effective; conversely its coefficient is an intersection with complementary nef coordinate divisors and is nonnegative for an effective cycle. Closure gives the same conclusion for pseudo-effective classes. Hence

$$
\boxed{P_p\cap\overline{\operatorname{Eff}}^{\,p}(X)=\{0\}.}
\tag{12}
$$

For distinct real $a_i$, the actual $h(a)$ is nonzero. Choose $p$ disjoint pairs of indices and put

$$
b=\prod_{\ell=1}^p(z_{i_\ell}-z_{j_\ell})\in P_p.
$$

Since the factors are disjoint and $f(z_i-z_j)=0$,

$$
\langle h(a),b\rangle
=\left\langle\left(\sum_i a_i z_i\right)^p,b\right\rangle
=p!\prod_{\ell=1}^p(a_{i_\ell}-a_{j_\ell})\ne0.
\tag{13}
$$

Moreover $h(a+t\mathbf1)=h(a)$, because every additional term in the binomial expansion has a factor $L$ and is removed by $\pi_p$. One may therefore translate all weights until $\eta=\sum_i a_i z_i$ is Kähler, while $h(a)$ remains a nonzero primitive class outside the pseudo-effective cone.

The projector itself cannot be represented by an effective algebraic correspondence acting on $(T_N)_p$. Its diagonal coefficient is independent of $I$ by permutation symmetry, and its trace gives

$$
\langle z_I,\pi_p z_I\rangle
=\frac{\dim P_p}{\binom Np}
=\frac12.
\tag{14}
$$

Equation (11) then forces a negative coefficient in $\pi_pz_I$. But an effective correspondence on $X\times X$ has nonnegative matrix coefficients between these effective coordinate bases, again by intersection with nef coordinate classes. Thus it cannot induce $\pi_p$.

These facts rule out treating $h$ as a positive Lefschetz multiplier or $\pi_p$ as a positive diagonal correspondence. They do not rule out a Hodge–Riemann argument involving $h$ as a primitive argument. Ordinary Hodge–Riemann positivity is compatible with the signs in a primitive class. For example the tensor star identity is

$$
\star_Xu=\frac{(-1)^p}{(p-1)!}L^{p-1}u
\qquad(u\in P_p),
\tag{15}
$$

so

$$
\frac{(-1)^p}{(p-1)!}\int_Xu\,\overline u\,L^{p-1}
=\lVert u\rVert_X^2.
\tag{16}
$$

This controls the norm of $h$ and the single row
$A_h(L^{p-1})=(-1)^p(p-1)!h$. It does not identify the full pairing (10) with a definite form.

The precise mixed theorem also requires its hypotheses to be retained. [Dinh–Nguyên, Theorems A and B](https://arxiv.org/pdf/math/0501449#page=3) give definiteness on the mixed primitive space and invertibility of multiplication by a product of Kähler classes. In (9), the fixed-$L$ projection is applied to $\eta^p$ before it is multiplied by the source. Replacing that projected coefficient by $\eta^p$ changes the operator; the inherited [unprojected-power obstruction](gaudin-covariant-shift.md#why-the-degree-coincidence-is-not-an-invertibility-theorem) already proves that this replacement is singular.

## The coordinate-slice pairing has unavoidable mixed signature

Let $B\subset[N]$ have $|B|=p-1$, and put $A=B^c$, so $|A|=2p$. The inclusion $i_B:X_A=(\mathbb P^1)^A\hookrightarrow X$ at fixed points on the remaining coordinates induces the restriction

$$
R_B=i_B^*:P_p(T_N)\longrightarrow(T_A)_p.
\tag{17}
$$

The inherited actual row operator is

$$
C_B=\pi_p\star_X(z_B\,\cdot)
=R_B^*\star_A R_B.
\tag{18}
$$

Consequently its geometric bilinear form is the middle intersection form on the coordinate slice,

$$
\boxed{
\langle u,C_Bv\rangle_X
=\int_{X_A}i_B^*u\,i_B^*v.
}
\tag{19}
$$

This is an actual intersection pairing, including the star in (18). It is not generally positive: restriction of an ambient primitive vector is not necessarily primitive on the slice.

Use the accepted [complete slice spectrum](gaudin-coinvariant-map.md#exact-parabolic-spectrum-of-the-boolean-row). All channels
$L_A^{p-k}P_k(T_A)$ for $1\le k\le p$ occur, and on their primitive lifts the operator has eigenvalue

$$
\gamma_k
=(-1)^k\frac{p!(p-1)!}{(2p-k)!(k-1)!}.
\tag{20}
$$

The operator is zero on nontrivial $S_B$ types. Thus every $C_B$ has both positive and negative eigenvalues, already from $k=1,2$. The sign is exactly the middle Hodge-star sign on $X_A$: on $L_A^{p-k}P_k(T_A)$, $\star_A$ acts by $(-1)^k$.

The same inherited norm factor gives

$$
|C_B|=R_B^*R_B.
\tag{21}
$$

Its form is the positive Hodge norm of $i_B^*u$. Passing from (18) to (21) removes the actual slice signs and changes the row operator.

There is a uniform obstruction to making all the actual rows positive by one common change of polarization.

**Theorem.** Let $J\in\operatorname{End}_{\mathbb R}(P_p)$ be fixed, independent of $B$. If every matrix $C_BJ$ is symmetric positive semidefinite in the Boolean coefficient pairing, then $J=0$. In particular there is no nonzero common right twist, and no common Hodge-star involution, that makes all forms (19) positive semidefinite.

**Proof.** The real $S_N$ representation $P_p$ is the absolutely irreducible two-row Specht module. Permutations act orthogonally, and
$C_{\sigma B}=\rho(\sigma)C_B\rho(\sigma)^{-1}$. For
$J_\sigma=\rho(\sigma)J\rho(\sigma)^{-1}$,

$$
C_BJ_\sigma
=\rho(\sigma)C_{\sigma^{-1}B}J\rho(\sigma)^{-1}
\tag{22}
$$

is positive semidefinite by hypothesis. Averaging gives

$$
C_B\overline J\ \text{positive semidefinite},
\qquad
\overline J=\frac1{N!}\sum_{\sigma\in S_N}J_\sigma=cI.
\tag{23}
$$

The scalar conclusion follows from absolute irreducibility. Since $C_B$ has mixed signature, $cC_B$ is positive semidefinite only when $c=0$. An average of positive semidefinite matrices is zero only if each summand is zero. Thus $C_BJ=0$ for every $B$.

The common kernel $\bigcap_B\ker C_B$ is $S_N$-invariant. It is not all of $P_p$, because (20) gives a nonzero row. Irreducibility therefore makes this common kernel zero. The image of $J$ is contained in that kernel, proving $J=0$. $\square$

This theorem allows $J$ to be initially non-equivariant. Averaging is part of the proof, not an additional hypothesis. It excludes a single one-argument polarization of all coordinate-slice forms. It does not exclude a coupled pairing on a larger space, parameter-dependent changes, or positivity only after assembling the actual coinvariant degree blocks.

## Flag and Springer interpretation

Ordinary top integration on the flag tensor model has a separate sign issue. Put $D=N(N-1)/2$. The top coinvariant class is a nonzero multiple of the Vandermonde $\Delta(a)$, which transforms by sign. The top class of $X$ is invariant. Hence top integration on $\mathcal F\times X$ transforms by sign, and the integral of any product of diagonal Weyl-invariant classes is zero. Also $\mathcal C_1^{S_N}=0$, so an invariant divisor class on the product is a multiple of $L$ from $X$ and cannot be ample on the flag directions.

The [Weyl-bundle note](gaudin-weyl-bundle.md) gives the precise geometric quotient and the resulting orientation-local-system pairing. An anti-invariant dual factor can repair Poincaré duality; it does not turn (19) into a common positive form or prove the coinvariant blocks invertible.

The two-row Springer model retains the same signs in another concrete form. [Russell, Theorem 2.6, Proposition 4.6, and Theorem 5.8](https://arxiv.org/pdf/1007.0611) realize the $(N-p,p)$ Springer fiber topologically in a product of spheres and identify its top homology with the two-row Specht representation. The relevant components use antipodal equations $x_j=-x_i$ on paired coordinates and fixed points on the unpaired coordinates. These statements apply to all two-row shapes, including the present one.

With the product homology basis identified with squarefree subset symbols, an oriented antipodal pair has class $z_i-z_j$. Therefore a component with $p$ pairs has class

$$
b_M=\prod_{(i,j)\in M}(z_i-z_j).
\tag{24}
$$

This sign can also be checked directly: the antipodal map of $S^2$ has degree $-1$. [Russell–Tymoczko, Lemma 3.2](https://arxiv.org/pdf/0811.0650#page=10) records exactly this difference of the two coordinate sphere classes. The primitive period is

$$
\int_{Z_M}\eta^p
=p!\prod_{(i,j)\in M}(a_i-a_j)
=\langle h(a),b_M\rangle.
\tag{25}
$$

The antipodal classes span $P_p$, so these periods identify the actual projected coefficient $h$ uniquely. This is more than a representation-dimension analogy. It does not, however, identify the complete multiplication and projection in (9) with a positive Springer correspondence. A holomorphic diagonal would instead give $z_i+z_j$ in this homology convention and would change (24)--(25).

The ordinary cohomology of this Springer fiber also cannot satisfy hard Lefschetz: the cited degree-wise representation theorem gives $\dim H^0=1$ but $\dim H^{2p}=\dim P_p=\binom N{p-1}>1$. Intersection cohomology has a different Lefschetz package. Replacing ordinary cohomology by it requires a new identification of the actual operator; equality of the top representation does not supply that identification.

## Exact projection Schur complement and remaining possibility

Mixed Hodge–Riemann positivity is not excluded merely by (12). The actual coefficient projection has a natural Schur-complement description, which makes the remaining obligation precise.

Translate distinct real weights so that $\eta=\sum_i a_i z_i$ is Kähler, and write

$$
s=\eta^p,\qquad
G=fL\big|_{(T_N)_{p-1}},\qquad
\gamma=G^{-1}fs.
\tag{26}
$$

The operator $G$ is positive definite: $\langle\beta,G\beta\rangle=\lVert L\beta\rVert^2$, and $L$ is injective in this degree. The orthogonal projection gives

$$
h=s-L\gamma.
\tag{27}
$$

The Gram matrix of $s$ together with the subspace $L(T_N)_{p-1}$ has lower-right block $G$. Its scalar Schur complement is

$$
\lVert s\rVert^2-\langle fs,G^{-1}fs\rangle
=\lVert h\rVert^2>0.
\tag{28}
$$

This proves only nonzero projected coefficient. Define $A_s(\beta)=\pi_p\star_X(s\beta)$. The actual map still has the operator-valued correction

$$
\boxed{
A_h=A_s-\pi_p\star_X M_{L\gamma}.
}
\tag{29}
$$

One can make (29) a literal block Schur complement, but its off-diagonal blocks are not an adjoint pair supplied by Hodge theory. Let $W=(T_N)_{p-1}$, $\mathscr U=W\otimes W$, and define

$$
\begin{aligned}
\mathscr B(u\otimes\beta)&=\pi_p\star_X(Lu\beta),\\
\mathscr C_\eta(\beta)&=fs\otimes\beta.
\end{aligned}
\tag{30}
$$

Then $A_h$ is exactly the Schur complement of $G\otimes I_W$ in

$$
\begin{pmatrix}
A_s&\mathscr B\\
\mathscr C_\eta&G\otimes I_W
\end{pmatrix}
:
W\oplus\mathscr U\longrightarrow P_p\oplus\mathscr U.
\tag{31}
$$

Indeed $\mathscr B(G^{-1}\otimes I)\mathscr C_\eta(\beta)
=\pi_p\star_X(L\gamma\beta)$. Formula (31) is an operator identity, not a positive block matrix: the fixed triple-product map $\mathscr B$ and the parameter-dependent insertion $\mathscr C_\eta$ have not been identified as adjoints under any relevant polarization.

A successful mixed-Hodge argument would need a different or enlarged geometric pairing whose nondegenerate Schur complement is precisely (29), with the two primitive projections and the slice signs (20) intact. The common-polarization theorem rules out the simplest construction that polarizes each coordinate slice by the same operator on $P_p$. It leaves a genuinely coupled, degree-sensitive construction open. No such construction, and no proof or disproof of the constant-block isomorphism, is supplied here.
