# Uniform seed projector review

Date: 2026-10-06. Reviewer: Lacia. This note checks the mathematical implication underlying the proposed invariant seed at $(N,p,q)=(21,6,9)$. It does not independently certify a numerical rank until the corresponding frozen implementation and certificate have been replayed.

## Projector

Let $e,f,h$ act on a finite-dimensional rational $\mathfrak{sl}_2$-module, with $[e,f]=h$, $[h,e]=2e$, and $[h,f]=-2f$. On the zero-weight subspace, the finite operator

$$
\Pi_0=\sum_{j\ge0}\frac{(-1)^j}{j!(j+1)!}f^je^j
$$

is the projection onto the invariant subspace. The sum terminates because $e$ is nilpotent.

To verify this directly, decompose in characteristic zero into irreducible modules. Only irreducibles of even highest weight $2r$ have a weight-zero subspace. If $v$ is a highest-weight vector, that subspace is spanned by $f^rv$, and the standard commutator relation gives

$$
f^je^j(f^rv)=\frac{(r+j)!}{(r-j)!}f^rv
\qquad (0\le j\le r).
$$

Thus the projector scalar is

$$
s_r=\sum_{j=0}^{r}\frac{(-1)^j(r+j)!}{(r-j)!j!(j+1)!}.
$$

For $r=0$, this is one. For $r\ge1$, rewrite it as

$$
s_r=\frac1r\sum_{j=0}^r(-1)^j\binom rj\binom{r+j}{r-1}=0.
$$

The last sum is the $r$th finite difference, up to sign, of a polynomial in $j$ of degree $r-1$. Therefore $\Pi_0$ is one on every trivial summand and zero on the zero-weight line of every nontrivial summand. In particular, $e\Pi_0=f\Pi_0=0$ on the weight-zero subspace.

For $V=\operatorname{Sym}^{20}\mathbb Q^2$, the highest weight in $\Lambda^4V^*$ is

$$
20+18+16+14=68.
$$

Hence $r\le34$, and terms $j>34$ vanish. The denominator $j!(j+1)!$ has no prime factor greater than 35. All projector coefficients therefore reduce modulo 65,521 without ambiguity.

The contragredient actions on $V^*$ must be used consistently: if $e,f,h$ are represented on $V$ by matrices, their dual actions are the negative transposes. The same projector formula applies because these dual operators satisfy the same commutator relations. It is not necessary to identify the dual action with the primal action in a particular basis.

## Invariant middle pairing

Let $V=\operatorname{Sym}^{20}\mathbb Q^2$ and let $F\in\Lambda^{12}V^*$ be an exact invariant form. Its middle pairing is

$$
B_F(x,y)=F(x\wedge y),
\qquad x,y\in E=\Lambda^6V.
$$

The associated map $L_F:E\to E^*$ is $\mathfrak{sl}_2$-equivariant. Its kernel is consequently a submodule.

All weights of $V$, and hence of $E$, are even. Every irreducible constituent of $E$ therefore has even highest weight and contains a nonzero weight-zero vector. It follows that every nonzero submodule of $E$ meets its weight-zero subspace $E_0$ nontrivially.

Invariance also implies that $B_F$ pairs a vector of weight $a$ only with vectors of weight $-a$. Therefore a weight-zero vector lies in the full kernel precisely when it lies in the kernel of the square restricted pairing $B_F|_{E_0\times E_0}$. Consequently,

$$
\boxed{L_F\text{ is invertible over }\mathbb Q
\quad\Longleftrightarrow\quad
B_F|_{E_0\times E_0}\text{ is invertible over }\mathbb Q.}
$$

This implication does not require multiplicity-freeness. It also does not use semisimplicity in positive characteristic; the representation-theoretic step takes place entirely over $\mathbb Q$.

## Rational lift

Suppose an exact rational invariant form $F$ is specified by formulas whose denominators are units modulo a prime $\ell$. If the matrix of its weight-zero pairing reduces to a nonsingular matrix modulo $\ell$, its rational determinant is nonzero. The preceding characteristic-zero argument then gives invertibility of the entire middle pairing over $\mathbb Q$, hence over $\mathbb C$.

For the proposed construction, the Casimir four-form uses the invariant pairing coefficients $(-1)^i/\binom{20}{i}$ and an invariant $\mathfrak{sl}_2$ pairing with denominators dividing two. All prime factors of those binomial coefficients are at most 20. The projector denominators have prime factors at most 35. These rational definitions reduce safely modulo $\ell=65,521$.

If $\Phi$ is the exact Casimir four-form and

$$
\Theta=\Pi_0(e_0^*\wedge e_1^*\wedge e_{19}^*\wedge e_{20}^*),
\qquad F=(\Phi+\Theta)^3,
$$

then $F$ is invariant over $\mathbb Q$ by construction. A correctly reconstructed nonsingular modular weight-zero pairing for this exact form therefore suffices to prove the desired seed. Merely checking invariance of an unrelated modular form would not by itself prove invariance of a chosen rational lift; the explicit rational construction supplies that missing premise here.

## Scope

The projector, the characteristic-zero reduction to weight zero, and the denominator argument are accepted. The reported 1,636-dimensional modular rank is not independently established by this note. Its acceptance requires the separate frozen computation review. No earlier artifact or input was modified.
