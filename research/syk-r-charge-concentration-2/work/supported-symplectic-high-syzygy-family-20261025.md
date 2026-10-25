# A supported symplectic family with a high linear syzygy

Date: 2026-10-25. Author: Lacia research team. Status: symbolic family and limitation of the unrestricted module approach, awaiting independent review. The unit entry was reread in full. No finite physical instance, enumeration, or numerical rank calculation is used.

A saturated kernel of a linear matrix, with no constant or linear polynomial section, can have a nonzero high linear Koszul class whose quadratic coefficient space has quadratic dimension. Thus a cubic coefficient bound does not follow from those module hypotheses alone. The first family is supported on too few covectors for the actual multiplier image. An intermediate-strand version at the end also satisfies the full compression exclusion, while retaining a coefficient space of quadratic dimension. It still does not supply an actual balanced exterior coefficient.

## Polynomial kernel

Let $m\ge4$ be even, let $V$ be $m$-dimensional, and fix a nondegenerate alternating form $\omega\in\Lambda^2V^*$. Let $S=\operatorname{Sym}(V^*)$, let $x$ be the universal vector, and put

\[
\alpha=\iota_x\omega\in S_1\otimes V^*.
\]

Let $\Lambda_\omega:\Lambda^2V^*\to\mathbb C$ be symplectic contraction, normalized so that

\[
\Lambda_\omega(\alpha\wedge\lambda)=\lambda(x)
\]

up to one fixed harmless nonzero scalar. Write $P^2=\ker\Lambda_\omega$. Consider the actual linear polynomial matrix

\[
\alpha\wedge-:S\otimes P^2\longrightarrow S(1)\otimes\Lambda^3V^*,
\qquad
F=\ker(\alpha\wedge-).
\tag{1}
\]

The quotient by $F$ embeds in a free module, so $F$ is saturated. At every nonzero $x$, its fiber is

\[
F_x=\{\alpha\wedge\lambda:\lambda(x)=0\},
\qquad\dim F_x=m-2.
\tag{2}
\]

Thus the kernel has constant projective rank $m-2$.

It has no constant sections. It also has no linear sections: a linear family $z(\alpha)$ divisible by every corresponding $\alpha$ has the form $z(\alpha)=\alpha\wedge u$ for one fixed $u\in V^*$, by polarization or the full-domain vector-division argument. Primitivity then requires $u(x)=0$ for every $x$, so $u=0$. Hence

\[
\boxed{\qquad F_0=F_1=0.\qquad}
\tag{3}
\]

## Complete quadratic space

Define

\[
\kappa_x(\eta)=\alpha\wedge\iota_x\eta,
\qquad \eta\in\Lambda^2V^*.
\tag{4}
\]

Its values belong to $P^2$ because $(\iota_x\eta)(x)=0$, and they lie in (1). The parameter $\eta=\omega$ maps to zero. Conversely, if (4) vanishes identically, the linear maps $x\mapsto\iota_x\eta$ and $x\mapsto\iota_x\omega$ are pointwise proportional. The second is invertible, so polarization makes them constant scalar multiples. Thus $\eta\in\mathbb C\omega$.

These are all the quadratic sections. More generally, polynomial Koszul exactness for $\alpha\wedge-$ writes every $z\in F_d$ as $z=\alpha\wedge\lambda$ with $\lambda\in S_{d-1}\otimes V^*$. Primitivity says $\lambda(x)=0$. The ambiguity in $\lambda$ is $S_{d-2}\alpha$. Consequently, if

\[
M=\ker\left[S(-1)\otimes V^*\xrightarrow{\iota_x}S\right],
\]

then there is an exact graded sequence

\[
0\longrightarrow S(-2)
\xrightarrow{1\mapsto\alpha}M
\longrightarrow F\longrightarrow0.
\tag{5}
\]

The degree-two Koszul generators of $M$ are indexed by $\Lambda^2V^*$, and the indicated free submodule is the generator corresponding to $\omega$. Therefore

\[
\boxed{\qquad
F_2\cong\Lambda^2V^*/\mathbb C\omega,
\qquad \dim F_2=\binom m2-1.
\qquad}
\tag{6}
\]

## High linear strand

Cancel the generator $\omega$ in the ordinary Koszul resolution of $M$. The result is the minimal free resolution

\[
0\longrightarrow S(-m)\otimes\Lambda^mV^*
\longrightarrow\cdots\longrightarrow
S(-3)\otimes\Lambda^3V^*
\longrightarrow
S(-2)\otimes(\Lambda^2V^*/\mathbb C\omega)
\longrightarrow F\longrightarrow0.
\tag{7}
\]

For completeness, projection modulo $\omega$ introduces no new kernel in the degree-three Koszul map. If $\iota_x\theta=f\omega$, applying $\iota_x$ gives $0=f\alpha$, hence $f=0$. Exactness of the remaining tail is ordinary Koszul exactness. The bottom cokernel is exactly (5), proving (7). Every displayed differential is linear, so the resolution is minimal.

Set $\ell=m-2$. Its final term gives

\[
\boxed{\qquad
\operatorname{Tor}^S_\ell(F,\mathbb C)_{\ell+2}\cong\mathbb C,
\qquad
\operatorname{rank}F=\ell,
\qquad
\dim F_2=\binom{\ell+2}{2}-1.
\qquad}
\tag{8}
\]

Any representative of this nonzero Koszul class has coefficient span contained in $F_2$. Thus that span has dimension at most the quadratic quantity in (8), strictly less than $\binom{\ell+3}{3}$ throughout the even interval $\ell\ge2$.

This is a family for every even $\ell$, not a numerical rank certificate for a physical exterior instance. It preserves saturation, a linear kernel presentation, the vanishing (3), and a nonzero class in exactly the degree of the [actual factor Koszul cycle](factor-koszul-cycle-and-shifted-pencil-20261025.md).

## Actual support distinction

The entire construction uses only $m=\ell+2$ variables. Adjoining further independent variables preserves (3), (7), and (8), while a representative of the top Koszul class still uses exterior coefficients supported on the original $\ell+2$ coordinate covectors.

In the fixed-column problem $\ell=q-3$, this support has dimension $q-1$. The [actual quotient-support exclusion](20261025-quotient-supported-cycle-exclusion.md#actual-compression-descent) rules out an actual dual multiplier image supported on at most $q+1$ covectors for its generic balanced coefficient open. Consequently this family cannot supply the actual coefficient space $J_b^\perp$ in that setting.

The distinction is useful for further work: the high Koszul class alone does not force cubic coefficient growth, whereas the actual class also carries a substantial support restriction. No classification showing that every small coefficient space has this supported form is proved here. The family does not contradict the new lower bound of order $q^{3/2}$, nor does it give an actual RC counterexample.

## Compression by a covector ideal

The actual compression theorem is stronger than the preceding total-support observation. For any $B\subset\Lambda^\ell H^*$ define

\[
\tau(B)=\min\{\dim L:L\subset H^*,\ B\subset L\wedge\Lambda^{\ell-1}H^*\}.
\tag{9}
\]

Equivalently, $\tau(B)$ is the least codimension of a subspace $T\subset H$ on which every member of $B$ restricts to zero. Indeed, the kernel of $\Lambda^\ell H^*\to\Lambda^\ell T^*$ is precisely the exterior ideal generated by $T^\perp$.

For an actual fixed-column multiplier image, $B=J_b^\perp$, restriction zero is equivalent to $\Lambda^\ell T\subset J_b$. The all-balanced full-compression theorem and its generic support improvement therefore give, respectively,

\[
\boxed{\qquad
\tau(J_b^\perp)\ge q+1\quad\text{for every balanced coefficient},
\qquad
\tau(J_b^\perp)\ge q+2\quad\text{on the stated generic open, }q\ge7.
\qquad}
\tag{10}
\]

Thus it is not enough for a model to have large total covector support; it must also avoid every small covector ideal.

In particular, suppose $B$ is a sum of $d$ coefficient spaces, each supported on an $(\ell+2)$-dimensional covector space $U_i$. Choose a three-dimensional subspace $L_i\subset U_i$. The quotient $U_i/L_i$ has dimension $\ell-1$, so every degree-$\ell$ form on $U_i$ vanishes after quotienting by $L_i$. Consequently

\[
\boxed{\qquad \tau(B)\le3d.\qquad}
\tag{11}
\]

This does not require the supports to be disjoint. At most three disjoint $(\ell+2)$-dimensional blocks fit in the actual ambient dimension $3\ell+7$ for $\ell\ge2$. Their sum has $\tau(B)\le9$, so (10) excludes all such sums on the generic coefficient open for odd $q\ge9$. At $q=7$, this particular three-block estimate is insufficient and no exclusion of that case is claimed from (11).

A possible stronger route is therefore to control the covector-ideal invariant (9) of coefficient spaces of high linear syzygies, rather than only their total support. No such classification is established here.

## Intermediate strand with large compression invariant

The same construction also limits a cubic bound that assumes only the actual numerical compression threshold. Let $\ell\ge4$ be even, take

\[
d=3\ell+6,
\qquad \dim V=d,
\qquad X=V\oplus\mathbb C,
\]

and construct (1) on $V$, then extend the polynomial ring to $\operatorname{Sym}(X^*)$. The module has rank $d-2$ and the resolution (7) now has

\[
\beta_0=\binom d2-1,
\qquad \beta_j=\binom d{j+2}\quad(j\ge1).
\]

In particular, every nonzero $\psi\in\Lambda^{\ell+2}V^*$ determines a nonzero class in $\operatorname{Tor}_\ell(F,\mathbb C)_{\ell+2}$. Since $F_1=0$, it has a unique quadratic Koszul cycle representative. Its coefficient exterior space is, after the symplectic identification, the image

\[
B_\psi=
\operatorname{image}\left[P^2V\longrightarrow\Lambda^\ell V^*,
\quad \xi\longmapsto\iota_\xi\psi\right],
\tag{12}
\]

where $P^2V$ is the codimension-one space of primitive bivectors. Formula (12) follows directly by exterior comultiplication in the Koszul resolution and projection of its quadratic generator factor modulo $\omega$. Thus

\[
\dim B_\psi\le\binom d2-1=O(\ell^2).
\tag{13}
\]

For a general $\psi$, however,

\[
\boxed{\qquad \tau(B_\psi)\ge\ell+5.\qquad}
\tag{14}
\]

Suppose instead that $B_\psi$ restricts to zero on a subspace $T\subset X$ of dimension $2\ell+3$. Then $U=T\cap V$ has dimension at least $2\ell+2$. For every decomposable $u\in\Lambda^\ell U$, condition (12) says that the two-form $\iota_u\psi$ annihilates every primitive bivector. It must therefore be a scalar multiple of $\omega$. But this two-form annihilates each vector occurring in $u$, whereas $\omega$ is nondegenerate. The scalar is zero. In particular, $\psi$ restricts to zero on $U$.

A general $(\ell+2)$-form on $V$ has no isotropic $(2\ell+2)$-plane. For a fixed plane, restriction zero imposes $\binom{2\ell+2}{\ell+2}$ independent linear equations. The parameter space of these planes has dimension $(2\ell+2)(\ell+4)$, and

\[
\binom{2\ell+2}{\ell+2}
\ge\binom{2\ell+2}{4}
>(2\ell+2)(\ell+4)
\qquad(\ell\ge4).
\]

The strict inequality follows by expanding the two polynomials, or by their elementary monotone bounds in this interval. The projective incidence therefore has proper closed image. This proves (14).

Since $\dim X=3\ell+7=3q-2$ when $\ell=q-3$, equation (14) is exactly the generic actual compression threshold in (10). Thus saturated quadratic image, linear kernel presentation, a high linear Koszul class, and that compression threshold together do not force cubic coefficient growth.

This larger model has generic module rank $h=3\ell+4$. It is therefore fully compatible with a possible bound $\tau(B)\le C h$, and does not obstruct using such a theorem to improve the actual rank lower bound. It is also not embedded in the actual balanced quadratic presentation. The exact actualization of cohomological cycles, and any restrictions on such an embedding, remain additional structure.
