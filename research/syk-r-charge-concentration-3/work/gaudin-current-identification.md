# The actual current operator and the affine projection boundary

Date: 2026-10-28. Status: the affine-root comparison, complete source-string formulas, and current-highest obstruction below are proved; independent review pending. The cited primary theorems do not yet identify the actual operator with an invertible screening or reduction operator. All-grade nonvanishing remains open.

Use the accepted current model and notation from [gaudin-current-operator.md](gaudin-current-operator.md): $N=3p-1$, $\mathcal H=W_{\mathrm{loc}}(N\omega_1)$, $\Omega=1$, $E_m=f\otimes t^m$, $F_m=e\otimes t^m$, and

$$
h=\mathscr H_p(E)\Omega,
\qquad
\overline A_h
=\frac{(-1)^p}{(p-1)!}\pi_pF_0^{p-1}M_h.
\tag{1}
$$

Here $M_h$ is literal multiplication by the accepted partition polynomial $\mathscr H_p(E)$. It is not replaced by applying a primitive projector to each input.

## A genuine affine-root comparison

The level-one Demazure realization places $\mathcal H$ inside an integrable $\widehat{\mathfrak{sl}}_2$ module. The primary description, including the Frenkel–Kac translation operators and their mode conjugation, is [Raghavan–Ravinder–Viswanath, Section 2.4 and Proposition 12](https://arxiv.org/pdf/1407.0789).

Let $K$ be the affine central element, acting by one. The affine simple-root triple is

$$
e_{\mathrm{aff}}=E_1,\qquad
f_{\mathrm{aff}}=F_{-1},\qquad
h_{\mathrm{aff}}=K-H_0.
$$

On the whole source $\mathcal H_{p-1}$, the finite weight is $p+1$ and the affine simple-coroot weight is $-p$. Thus

$$
E_1^p:\ (h_{\mathrm{aff}}=-p)\longrightarrow(h_{\mathrm{aff}}=p)
$$

is injective. After it acts, the finite weight is $1-p$, and

$$
F_0^{p-1}:\ (H_0=1-p)\longrightarrow(H_0=p-1)
$$

is also injective. These assertions follow on every finite root string in an integrable module: the appropriate raising power between opposite weights has nonzero coefficient. They require no lowest-vector assumption.

Consequently the unprojected raw product

$$
\boxed{F_0^{p-1}E_1^p:\mathcal H_{p-1}\longrightarrow\mathcal H_p}
\tag{2}
$$

is injective and has exactly the required parameter-degree shift $p$. Both factors lie in the current algebra, so its image stays inside the chosen Demazure module.

This does not prove injectivity after $\pi_p$. The target decomposes as

$$
\mathcal H_p=\mathcal P_p\oplus E_0\mathcal H_{p-1},
\qquad \mathcal P_j=\ker(F_0|_{\mathcal H_j}),
$$

and the final projection discards the second summand. The raw coefficient map can therefore lose rank through intersection of the image of (2) with $E_0\mathcal H_{p-1}$. The accepted raw-map obstruction in [gaudin-covariant-shift.md](gaudin-covariant-shift.md) makes this distinction substantive. The actual vacuum corrections in $\mathscr H_p$ must establish a new transversality statement; root-string injectivity alone does not do so.

## Every vacuum correction after the final projection

Let $Q_\ell(E)$ be the positive-current polynomial fixed by

$$
Q_\ell(E)\Omega=F_0^\ell E_1^p\Omega,
\qquad
Q_\ell(E)=(-1)^\ell\mathcal J^\ell E_1^p
$$

in the accepted merge formula. The inner projected coefficient is

$$
\mathscr H_p(E)
=\sum_{\ell=0}^{p-1}
\frac{(-1)^\ell}{\ell!(p+1)_\ell}E_0^\ell Q_\ell(E).
\tag{3}
$$

On the relevant Boolean degree, ordinary Lefschetz strings give

$$
\pi_pF_0^{p-1}E_0^\ell
=\frac{(p-1)!\,\ell!}{(p-1-\ell)!}
\pi_pF_0^{p-1-\ell},
\qquad 0\le\ell\le p-1.
$$

For example, on the surviving string $E_0^{p-1-\ell}v$, $v\in\mathcal P_p$, this is the ratio of the two nonzero raising/lowering coefficients; all other primitive degrees are removed by $\pi_p$. Therefore (1) is exactly

$$
\boxed{
\overline A_h
=(-1)^p\sum_{\ell=0}^{p-1}
\frac{(-1)^\ell}{(p-1-\ell)!(p+1)_\ell}
\pi_pF_0^{p-1-\ell}M_{Q_\ell(E)}.
}
\tag{4}
$$

Equation (4) retains every correction. Only its $\ell=0$ term is the raw affine-root product followed by projection.

## The full family of source-string maps

The source is one finite weight space, not one finite highest-weight space. Its exact Lefschetz decomposition is

$$
\mathcal H_{p-1}
=\bigoplus_{j=0}^{p-1}E_0^{p-1-j}\mathcal P_j.
\tag{5}
$$

The highest weight of $\mathcal P_j$ is $\mu_j=3p-1-2j$. For $v\in\mathcal P_j$, commuting the source power of $E_0$ through the final projected lowering gives

$$
\boxed{
\overline A_h(E_0^{p-1-j}v)
=Z_j(v),\qquad
Z_j(v)=(-1)^p\frac{(p-1-j)!}{j!}
\pi_pF_0^j\bigl(\mathscr H_p(E)v\bigr).
}
\tag{6}
$$

The source-string coefficient is nonzero for every $0\le j\le p-1$. Formula (6) concerns all source components, not a smaller injection range.

One can also display every vacuum correction inside each $Z_j$. On the relevant degrees,

$$
\pi_pF_0^jE_0^\ell
=\frac{j!}{(j-\ell)!}(p-j)_\ell\,
\pi_pF_0^{j-\ell}
\quad(0\le\ell\le j),
$$

while the expression is zero for $\ell>j$. Substituting (3) proves

$$
\boxed{
Z_j(v)
=(-1)^p(p-1-j)!
\sum_{\ell=0}^{j}
\frac{(-1)^\ell(p-j)_\ell}
{\ell!(j-\ell)!(p+1)_\ell}
\pi_pF_0^{j-\ell}\bigl(Q_\ell(E)v\bigr).
}
\tag{7}
$$

Thus a Mickelsson or dynamical-projector identification must recover the entire family (7), at the distinct source highest weights $\mu_j$, and must control the independence of its different images. Injectivity of an isolated component would not suffice.

## The coefficient is not a current-highest generator

The distinction between finite highest weight and current highest weight is exact here. Commuting $F_1$ through any polynomial $P(E)$ gives

$$
F_1P(E)\Omega
=-\sum_{r,s\ge0}E_{r+s+1}
\partial_{E_r}\partial_{E_s}P(E)\Omega.
$$

There is no vacuum Cartan term because every $H_{r+1}\Omega$ is zero. Applying this to the actual positive-coefficient polynomial yields

$$
\boxed{
F_1h
=-\sum_{r,s\ge0}E_{r+s+1}
\partial_{E_r}\partial_{E_s}\mathscr H_p(E)\Omega
\ne0\qquad(p\ge2).
}
\tag{8}
$$

For the nonvanishing assertion, all resulting coefficients have the same nonpositive sign, and the term $E_1^p$ already contributes a nonzero multiple of $E_3E_1^{p-2}$. Every resulting monomial has Boolean degree $p-1$ and parameter degree $p+1$. Its indices are at most $p+1\le2p=N-(p-1)$, so it is already an element of the accepted CPL basis. No finite-current straightening can cancel this nonzero combination.

Hence $F_0h=0$ does not make $h$ a defining highest generator of a local Weyl or Demazure module for the whole current algebra. A theorem about a current-module homomorphism specified by a highest generator therefore cannot be applied with $h$ as that image.

There is another direct operator mismatch. If one applied a finite primitive projection to the whole product $E_1^p\beta$, its Boolean degree would be $2p-1$ and its finite weight would be $1-p<0$. There are no finite highest vectors at this weight, so that projection is zero. It is not multiplication by the nonzero vacuum-projected coefficient $\mathscr H_p(E)\Omega$.

## What the primary theorems provide

[Chari–Venkatesh, Section 2 and Section 4.4, Theorem 3](https://arxiv.org/pdf/1305.2523) provide Garland-type defining relations and injectivity of nonzero current-module homomorphisms between specified Demazure modules. The boundary relation $E_0^p\mathscr H_p=0$ is compatible with those defining relations. It does not permit cancellation of the nilpotent $E_0^p$, and it is not an injectivity assertion for (1). The source and target in (1) are selected finite-weight/multiplicity spaces, and the map changes the finite weight by $-2$; it has not been extended to a homomorphism covered by that theorem.

[Khoroshkin–Ogievetsky, Section 2 and Section 8.1, Corollary 8.3](https://arxiv.org/pdf/math/0606259) supply the extremal projector and localized Zhelobenko operators on reduction-algebra modules. Their cited standard-module specialization assumes nonintegral generic Cartan weights. All the actual source weights $\mu_j$ in (5) are integral. The finite projector used here is well-defined, but a generic localized automorphism theorem cannot be specialized to this finite quotient without proving that the particular normalized operator and its inverse survive. No such identification for the full family (7) has been made.

The level-one affine translation comparison does give the genuine raw injectivity (2). It does not identify the vacuum-corrected multiplication in (3) with a translation or screening followed by a transverse projection. No primary theorem located in this search supplies that missing identification or all-grade rank for the actual operator.

## Remaining exact target

The promising affine question is now precise: identify the sum (4), equivalently the family (7), with a normalized extremal or vertex operator whose image is transverse to $E_0\mathcal H_{p-1}$ in every parameter grade. Any claimed factorization must retain the vacuum corrections, the varying finite source strings, and the final projection.

The current-module, extremal-projector, and Demazure identifications are genuine structural inputs, but none establishes this transversality by itself. Full determinant nonvanishing and universal RC remain open. No finite physical instance, numerical rank, result-record edit, or repository commit was used.
