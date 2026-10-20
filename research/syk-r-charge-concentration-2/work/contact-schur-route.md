# Contact Schur form and primitive layer

Date: 2026-10-20. Status: direct exploratory derivation, not independently reviewed. The unit's `ENTRY.md` was read in full. The calculation gives an explicit inverse, an exact factor obstruction, one analytic rank block, and the correction required in a possible primitive induction. It does not supply the requested small-corank wall coefficient.

The `balanced_nil` exploration branch supplied the factor obstruction, the cubic contraction calculation, and the primitive perturbation calculation. The research lead of this route derived the general inverse and integrated the identities below.

## Setting

Let $k\ge1$, let $q=2k+1$, and let $(U,\omega)$ be symplectic of dimension $6k+4=2n$, where $n=3k+2$. Write $L$ for multiplication by $\omega$ and $\Lambda$ for symplectic contraction, normalized by

$$
\Lambda L^j\alpha=j(n-d-j+1)L^{j-1}\alpha
\quad\text{when }\alpha\in P^d:=\ker(\Lambda:\Lambda^dU\to\Lambda^{d-2}U).
$$

Set $W=U\oplus\mathbb Cz$ and

$$
C=z\omega^k+\phi,\qquad \phi\in\Lambda^{2k+1}U.
$$

At degree $p=q+1=2k+2$, the top pairing of multiplication by $C$ has a nondegenerate pure-$U$ block

$$
Q(a,a')=\operatorname{top}_U(\omega^k aa'),
\qquad a,a'\in\Lambda^{2k+2}U.
$$

Indeed,

$$
L^k:\Lambda^{2k+2}U\longrightarrow\Lambda^{4k+2}U
$$

is the linear symplectic Lefschetz isomorphism. Eliminating this block gives the actual symmetric form on $B=\Lambda^{2k+1}U$

$$
S_\phi(b,c)
=-\operatorname{top}_U\!\left((\phi b)(L^k)^{-1}(\phi c)\right).
\tag{1}
$$

The overall sign depends on the choice of top-volume and the placement of $z$; it does not affect the statements below. The raw degree-$p$ kernel of $C$ has dimension exactly $\operatorname{corank}S_\phi$.

The incoming directions project to

$$
L^kU+\mathbb C\phi\subset\ker S_\phi.
\tag{2}
$$

For $\phi\notin L^kU$, these have dimension $6k+5=3q+2$. All subsequent kernel estimates are raw estimates, with this incoming space still included.

## Explicit inverse

On $\Lambda^{4k+2}U$, the inverse in (1) is the finite contraction operator

$$
\boxed{\;
(L^k)^{-1}
=\sum_{s=0}^{k+1}
\frac{(-1)^s\binom{k+s-1}{s}}{(k+s)!^2}
L^s\Lambda^{k+s}.
\;}
\tag{3}
$$

This is an identity of actual exterior operators, with no independently assigned matrix entries.

To prove it, decompose a source element of $L^k$ as $L^j\alpha$, with $\alpha$ primitive of degree $2k+2-2j$ and $0\le j\le k+1$. Applying the $s$th term of the proposed inverse to $L^{k+j}\alpha$ gives zero for $s>j$ and otherwise gives $L^j\alpha$ times

$$
\frac{(-1)^s\binom{k+s-1}{s}}{(k+s)!^2}
\frac{(k+j)!(k+j+s)!}{(j-s)!\,j!}.
$$

The sum of these scalars is one. An elementary way to verify the sum is to write its varying factor as

$$
\frac{(k+s+1)\cdots(k+s+j)}{k+s}.
$$

As a function of $t=k+s$, this is a polynomial of degree $j-1$ plus $j!/t$. Its $j$th alternating finite difference kills the polynomial. The remaining identity is

$$
\sum_{s=0}^j(-1)^s\binom js\frac1{k+s}
=\int_0^1x^{k-1}(1-x)^j\,dx
=\frac{(k-1)!\,j!}{(k+j)!},
$$

which yields the required coefficient one.

Formula (3) exposes the finite contraction order of the contact return. It does not reduce its generic rank problem to independent contractions: every term contains the same $\phi$ twice.

## Gauge and factor obstruction

Changing the contact coordinate by $z\mapsto z+\ell$ changes $\phi$ by $L^k\ell$. Correspondingly,

$$
S_{\phi+L^k\ell}=S_\phi
\qquad(\ell\in U).
\tag{4}
$$

This also follows directly from (1): the two mixed terms cancel because $\phi,b,c,\ell$ all have odd degree, and the term quadratic in $\ell$ is zero.

More generally, suppose

$$
\phi=L^a\psi,\qquad
0\le a\le k,\qquad
\deg\psi=2(k-a)+1.
$$

For $b=L^{k-a}v$, with $v\in\Lambda^{2a+1}U$, one has

$$
(L^k)^{-1}(\phi b)
=(L^k)^{-1}L^k(\psi v)
=\psi v.
$$

The odd form $\psi$ satisfies $\psi^2=0$. Using symmetry of (1) therefore gives

$$
\boxed{\;
L^{k-a}\Lambda^{2a+1}U\subset\ker S_\phi.
\;}
\tag{5}
$$

This multiplication by $L^{k-a}$ is injective: its source degree plus its exponent is $k+a+1\le3k+2=n$. Hence

$$
\operatorname{corank}S_\phi
\ge\binom{6k+4}{2a+1}.
\tag{6}
$$

The case $a=0$ recovers the universal incoming block $L^kU$. Every $a\ge1$ is a much stronger obstruction.

At $q=11$, $k=5$, the source $B$ has dimension $286,097,760$. If $\phi$ is divisible by $\omega$, (6) already gives

$$
\operatorname{corank}S_\phi\ge\binom{34}{3}=5,984>595.
$$

Thus the entire family with a common symplectic factor is excluded from the current wall target. The cubic lift $\phi=\omega^4\psi_3$ has the still larger forced kernel

$$
\omega\Lambda^9U,\qquad
\dim\omega\Lambda^9U=\binom{34}{9}=52,451,256.
$$

This obstruction concerns the tail relative to the same fixed $\omega$ appearing in $z\omega^k$. It does not exclude a sum of tails with different symplectic forms.

## Exact cubic contraction

For the cubic lift, (4) permits replacing $\psi_3$ by its primitive component. Suppose $\psi\in P^3$, $b\in P^{2k+1}$, and put $F=\psi b$. Products of two primitive forms have no more cross-contractions than the degree of the smaller factor, so $\Lambda^4F=0$. Equivalently,

$$
F=\alpha_0+L\alpha_1+L^2\alpha_2+L^3\alpha_3
$$

with primitive $\alpha_j$ of degree $2k+4-2j$, omitting terms whose primitive degree is outside its allowed range.

For $k\ge2$, $L^{k-1}\alpha_0=0$, and

$$
(L^k)^{-1}L^{k-1}F
=\alpha_1+L\alpha_2+L^2\alpha_3.
$$

The same expression remains valid at $k=1$ with the absent degree-six primitive term omitted. Evaluating $\Lambda$ on the four summands gives the explicit formula

$$
\boxed{\;
(L^k)^{-1}L^{k-1}(\psi b)
=\frac1k\Lambda(\psi b)
-\frac{L}{2k(k+1)}\Lambda^2(\psi b)
+\frac{L^2}{6k(k+1)(k+2)}\Lambda^3(\psi b).
\;}
\tag{7}
$$

The permanent kernel (5) implies that the entire cubic-lift form descends from $B$ to its primitive quotient $B/L\Lambda^{2k-1}U$. Formula (7) computes that quotient form using only three contraction orders. It does not make the quotient form nondegenerate.

There is one complete analytic rank calculation. Take an isotropic decomposable cubic

$$
\psi=x_1x_2x_3
$$

in three symplectic pairs $(x_i,y_i)$, and split $U=H\oplus U_0$, where $\dim H=6$ and $\dim U_0=6k-2$. The diagonal torus of these three pairs forces every nonzero matrix entry of $S_{L^{k-1}\psi}$ to have both arguments of the form

$$
b=y_1y_2y_3\,\beta,\qquad
c=y_1y_2y_3\,\gamma,
\qquad
\beta,\gamma\in\Lambda^{2k-2}U_0.
$$

Indeed, $\phi$ has weight $+1$ in each pair, so the two arguments must both have weight $-1$ in each pair. The permanent kernel removes exactly the $L_0$-divisible part needed to pass to $P^{2k-2}U_0$. On primitive $\beta,\gamma$, only the third-contraction term of (7) survives. Up to the orientation sign, it is

$$
\frac1{k(k+1)(k+2)}
\operatorname{top}_{U_0}\!\left(L_0^{k+1}\beta\gamma\right).
$$

This is a nondegenerate primitive Lefschetz pairing. Thus the exact rank is

$$
\operatorname{rank}S_{L^{k-1}x_1x_2x_3}
=\binom{6k-2}{2k-2}-\binom{6k-2}{2k-4},
\tag{8}
$$

where a binomial coefficient with negative lower index is zero. At $k=5$, this gives a genuine $2,731,365$-dimensional nondegenerate Schur restriction. Its residual kernel is far too large for the wall target; it is a controlled initial block, not a small-corank witness.

## Primitive perturbation and its correction

The factor obstruction suggests adding successive lower powers of $L$. The resulting next layer is explicit, but it has a genuine coupling to previously eliminated directions.

Let

$$
a=k-r\ge1,\qquad r\ge1,\qquad
\phi_0=L^a\psi,\qquad
\phi_1=L^{a-1}\chi,
$$

where $\deg\psi=2r+1$ and $\deg\chi=2r+3$. The known radical block is

$$
K_0=L^r\Lambda^{2a+1}U\subset\ker S_{\phi_0}.
$$

For $v\in\Lambda^{2a+1}U$, decompose the degree-$(2k+4)$ product as

$$
\chi v=LD_v+P_v,\qquad
P_v\in P^{2k+4}U.
\tag{9}
$$

The decomposition is unique, and

$$
D_v=(L^k)^{-1}L^{k-1}(\chi v),
$$

because $L^{k-1}P_v=0$.

Expand the actual form as

$$
S_{\phi_0+\varepsilon\phi_1}
=S_0+\varepsilon B+\varepsilon^2S_1.
$$

For $b=L^rv$, substitution in (1), followed by the cancellation of the $LD_v$ terms using odd-degree signs, gives

$$
\boxed{\;
B(L^rv,c)
=\operatorname{top}_U\!\left(L^{a-1}\psi P_vc\right).
\;}
\tag{10}
$$

In particular $B$ vanishes on $K_0\times K_0$: for $c=L^rw$, the coefficient contains $L^{k-1}P_v=0$. The direct restriction is therefore exactly

$$
S_{\phi_0+\varepsilon\phi_1}|_{K_0}
=\varepsilon^2S_{\phi_1}|_{K_0}.
\tag{11}
$$

By the next factor obstruction, this restriction descends further to

$$
K_0/L^{r+1}\Lambda^{2a-1}U
\cong P^{2a+1}U.
$$

However, (11) is not the effective form after earlier nondegenerate directions are removed. Let $R=\ker S_0$, and choose a complement $H$ on which $S_0$ is nondegenerate. After eliminating $H$, the restriction of the reduced form to $K_0\subset R$ has leading term

$$
\varepsilon^2
\left(
S_1|_{K_0}
-B_{K_0,H}(S_0|_H)^{-1}B_{H,K_0}
\right).
\tag{12}
$$

There can also be relevant couplings to the remaining part of $R$. Thus neither the direct rank of (11) nor the identification of the next primitive quotient permits adding a new rank block without (12).

The coupling (10) is genuinely nonzero. For $k=2$, $r=a=1$, take eight symplectic pairs and choose

$$
\chi=x_1x_2x_3x_4x_5,\quad
v=x_6x_7x_8,\quad
\psi=y_1y_2y_3,\quad
c=y_4y_5y_6y_7y_8.
$$

Then $P_v=x_1\cdots x_8$ is primitive, and

$$
B(Lv,c)=\operatorname{top}_U(\psi P_vc)\ne0.
$$

The missing step in a primitive induction is therefore control of a specific actual Schur correction, not just a dimension comparison between successive primitive spaces.

## Cohomological target

For any $\phi$, the complex for $C=\phi+z\omega^k$ is the mapping cone of $L^k$ on the actual $\phi$-complex. At degree $p=q+1$, its exact sequence gives

$$
0\longrightarrow
\operatorname{coker}\!\left(
L^k:H_\phi^1\to H_\phi^q
\right)
\longrightarrow H_C^{q+1}
\longrightarrow
\ker\!\left(
L^k:H_\phi^{q+1}\to H_\phi^{2q}
\right)
\longrightarrow0.
$$

For generic $\phi$ on $3q+1$ variables, the accepted upstream degree-$q$ vanishing makes the first term zero. Consequently

$$
H_C^{q+1}
\cong
\ker\!\left(
\omega^k:H_\phi^{q+1}\to H_\phi^{2q}
\right).
\tag{13}
$$

Ambient Lefschetz gives the invertible block used in (1); it does not establish the injectivity of (13) on cohomology. Establishing such a property for one actual $\phi$, or controlling the primitive correction (12) with a small total remainder, would turn this route into the required upper-bound construction. Neither has been achieved here.
