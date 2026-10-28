# Binary power theorem and the actual doubled alphabet

Date: 2026-10-28. Status: the two applicability obstructions and the exact minimal-equation reformulation below are proved, using the stated external maximal-rank theorem. Full rectangle injectivity is unresolved. The unit entry was read in full; no finite parameter enumeration or numerical rank calculation was made.

The source is the complete rectangle

$$
V_n=\mathbb C[X_1,\ldots,X_{n+1}]^{S_{n+1}}_{\deg_{X_i}\le n},\qquad n\ge2,
$$

and the fixed operator is

$$
\Psi P(Y)=\sum_{r=0}^{n}\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}}[x^r]P(Y,x).
\tag{1}
$$

Its full covariant extension, actual tensor realization, and coefficient descent are retained from [the tensor note](cartan-tensor.md) and [the descent note](rectangle-descent.md). The older ordinary-multiplication obstruction in the pinned cache already cites the binary-power paper below. The publication itself is therefore not a new discovery of this continuation.

## Exact external map

[Raicu–Sam–Weyman–Yang, Theorem 1.4, version 2](https://arxiv.org/html/2602.15175v2#S1.Thmtheorem1.4) concerns restriction along the power map $F\mapsto F^a$: its degree-$k$ map is injective for $k\le b$ and surjective for $k\ge b$, where $\deg F=b$. Their Theorem 1.1 describes the first equations, in degree $b+1$, by maximal minors. We use the corrected version dated 2 September 2026.

[Gangl–Gutiérrez–Szwej, Theorem 1.2 and Corollary 1.3, version 3](https://arxiv.org/pdf/2507.06220v3) identify the dual map with repeated-alphabet substitution. In particular,

$$
\kappa_2:\mathbb C[Z_1,\ldots,Z_{2n}]^{S_{2n}}_{\deg_{Z_i}\le n}
\xrightarrow{\sim}
\mathbb C[Y_1,\ldots,Y_n]^{S_n}_{\deg_{Y_i}\le2n},
\quad f\longmapsto f(Y_1,Y_1,\ldots,Y_n,Y_n).
\tag{2}
$$

These are specified maps, rather than abstract Hermite reciprocity isomorphisms. Equation (2) does not directly equal (1): the latter retains the original $n$-variable coefficient of $P(Y,x)$ and contracts its distinguished-variable coefficient against one doubled elementary function.

## Canonical lift and its width obstruction

There is an exact stable symmetric-function lift of (1). This makes the discrepancy with (2) explicit.

Write

$$
P(Y,x)=\sum_{r=0}^{n}f_r(Y)x^r.
$$

Choose the standard lift of each $f_r$ to the ring of symmetric functions by its monomial-symmetric expansion with partition length at most $n$. For any such symmetric function $f$, define the half-alphabet operation by

$$
f[Z/2]=f\bigl(p_1(Z)/2,p_2(Z)/2,\ldots\bigr).
$$

Set

$$
\boxed{
\mathcal J_nP(Z)=\sum_{r=0}^{n}\frac{e_r(Z)}{\binom{2n}{r}}f_r[Z/2].}
\tag{3}
$$

This is a symmetric polynomial on $2n$ variables, without an asserted separate-degree bound. Since $p_j(Y\sqcup Y)=2p_j(Y)$, direct substitution gives

$$
\boxed{\mathcal J_nP(Y\sqcup Y)=\Psi P(Y).}
\tag{4}
$$

Thus a proof that the lift (3) lies in the width-$n$ box and is injective would allow the theorem (2) to be applied. The required width statement is false uniformly.

**Proposition.** For every $n\ge2$, the source $P=e_{n+1}(X)$ belongs to $V_n$, but $\mathcal J_nP$ has a nonzero term $Z_1^{n+1}$. In particular (3) does not map the actual source into the injective box in (2).

**Proof.** Here $P(Y,x)=x e_n(Y)$, so

$$
\mathcal J_nP(Z)=\frac{e_1(Z)}{2n}e_n[Z/2].
$$

Specializing all variables except $Z_1=z$ to zero, the elementary generating series is

$$
\sum_{j\ge0}e_j[z/2]t^j
=\exp\left(\frac12\sum_{k\ge1}\frac{(-1)^{k-1}(zt)^k}{k}\right)
=(1+zt)^{1/2}.
$$

Consequently

$$
\boxed{[Z_1^{n+1}]\mathcal J_n e_{n+1}
=\frac1{2n}\binom{1/2}{n}\ne0.}
\tag{5}
$$

The source has width one, whereas this lift exceeds width $n$. This is a symbolic family, not an isolated instance. $\square$

The actual image (1) has width at most $n+2\le2n$. Hence (2) guarantees a unique different lift of $\Psi P$ inside its width-$n$ source. Defining that lift by $\kappa_2^{-1}\Psi$ does not prove its injectivity: it restates the original question. Equation (5) identifies the additional reduction that would have to be controlled if one starts from the explicit lift (3).

## Square-coordinate normalization

The power-map theorem also gives an exact reformulation of every actual row relation at the first degree where equations of the square locus appear.

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
A(z)=\sum_{i=0}^{n}a_i z^i,\qquad
A(z)^2=\sum_{r=0}^{2n}b_r(a)z^r,
$$

and let $S=\mathbb C[B_0,\ldots,B_{2n}]$. Define

$$
\alpha:S\longrightarrow R,\qquad B_r\longmapsto b_r(a).
$$

The grading on $S$ is ordinary coefficient degree, so $\alpha(S_k)\subset R_{2k}$. The $a=2$, $b=n$ case of the external theorem gives an actual isomorphism

$$
\boxed{\alpha_n:S_n\xrightarrow{\sim}R_{2n}.}
\tag{6}
$$

Now let $Q(g_0,\ldots,g_{n+1})$ be an arbitrary homogeneous coefficient polynomial of degree $n$. Its root-incidence pullback is

$$
P(F,x)=Q\bigl((t-x)F(t)\bigr)=\sum_{r=0}^{n}f_r(a)x^r,
\qquad \deg_a f_r=n.
$$

Put

$$
c_r(a)=\frac{(-1)^r}{\binom{2n}{r}}f_r(a),\qquad 0\le r\le n.
$$

The actual coefficient operator from the descent note is exactly

$$
\mathcal B_nQ=\sum_{r=0}^{n}b_r(a)c_r(a).
\tag{7}
$$

For any fixed nonzero $h\in R_n$, equation (6) defines unique polynomials

$$
H_{h,r}=\alpha_n^{-1}(h c_r)\in S_n,
\qquad
\Theta_h(Q)=\sum_{r=0}^{n}B_rH_{h,r}\in S_{n+1}.
\tag{8}
$$

**Theorem.** If $I=\ker\alpha$ is the ideal of the binary-square locus, then

$$
\boxed{\mathcal B_nQ=0\quad\Longleftrightarrow\quad\Theta_h(Q)\in I_{n+1}.}
\tag{9}
$$

This holds for every fixed nonzero $h\in R_n$, and all coefficients of the source $Q$ are retained.

**Proof.** By the defining inverse in (8),

$$
\alpha_{n+1}(\Theta_h(Q))
=\sum_{r=0}^{n}b_r\alpha_n(H_{h,r})
=h\sum_{r=0}^{n}b_rc_r
=h\mathcal B_nQ.
$$

The ring $R$ is a domain and $h\ne0$. Thus this last expression vanishes precisely when $\mathcal B_nQ=0$. $\square$

The space on the right of (9) has an explicit determinantal description. Write a generic binary form of degree $2n$ as

$$
G(u,v)=\sum_{i=0}^{2n}B_i u^{2n-i}v^i.
$$

For $H_j(u,v)=u^{n-j}v^j$, the coefficient of $u^{3n-k-2}v^k$ in the first transvectant $G_u(H_j)_v-G_v(H_j)_u$, divided by the nonzero scalar $n$, is

$$
M_{k,j}(B)=(3j-k-1)B_{k-j+1},
\quad0\le k\le3n-2,\quad0\le j\le n,
\tag{10}
$$

with out-of-range $B_i$ zero. The first-equation statement of the cited power-map theorem says that the $(n+1)$-minors of this $(3n-1)$-by-$(n+1)$ matrix span $I_{n+1}$. Formula (10) follows directly by differentiating the two monomials: their coefficient is $(2n-i)j-i(n-j)=n(2j-i)$ and $k=i+j-1$.

Thus (9) is a precise minimal-equation formulation of the complete descended row problem, rather than an assertion that the row coefficients themselves are polynomials in the square coefficients. The multiplying factor $h$ and the inverse in (6) are essential for that passage.

## Why maximal rank stops at this step

The relation lift necessarily reaches degree $n+1$ in $S$, exactly where the square locus has equations. Its dimension is

$$
\boxed{\dim I_{n+1}
=\binom{3n+1}{n+1}-\binom{3n+2}{n}>0.}
\tag{11}
$$

Indeed, $\alpha_{n+1}$ is surjective, and the ratio of the two displayed binomial coefficients is $(4n+2)/(3n+2)>1$. Applying the injectivity half of the theorem at this degree would therefore be incorrect.

No injectivity of $\Theta_h$ is asserted either. Even an identically zero polynomial $\Theta_h(Q)$ belongs to the right side of (9), so presenting a candidate as a combination of the minors does not by itself prove that its original coefficient source is zero.

The useful unresolved statement is the exact transversality

$$
\Theta_h\bigl(\operatorname{Sym}^{n}(\operatorname{Sym}^{n+1}\mathbb C^2)\bigr)
\cap I_{n+1}=\{0\},
$$

together with injectivity of $\Theta_h$ on that source, or equivalently zero kernel of its composition with $S_{n+1}\to S_{n+1}/I_{n+1}$. The latter is exactly (9), so it is an explicit new interface for a determinantal argument, not a completed rank proof.

The external theorems therefore identify the correct doubled-alphabet map, give an exact normalization inverse, and put the remaining relation into a known minimal-equation space. They do not currently prove the fixed rectangle map, the projected-power determinant, or RC.
