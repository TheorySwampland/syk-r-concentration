# Injection for every binary form in a skew pencil

Date: 2026-10-23. Author: Lacia research team.

Status: the all-binary-form ambient injection theorem and the previously missing derivative lemma are proved below; not independently reviewed. The [principal companion](binary-pencil-principal-injection.md) subsequently proves simultaneous cohomology injection for every binary form in a fixed pencil. The collective row and column conditions in the RC construction remain unresolved.

The unit [entry](../ENTRY.md) was reread in full. The argument uses the actual representation on an odd Kronecker block, a quotient line, and exterior Lefschetz theory. No finite parameter instance, numerical rank computation, or enumeration was used.

## Statement

Let $V$ be a complex vector space of dimension $2n$, with $n\ge2$. Let $P\subset\Lambda^2V$ be a two-dimensional pencil such that every nonzero member has corank at most two.

Choose any basis $(\omega_0,\omega_1)$ of $P$. For every nonzero homogeneous binary form $f(X,Y)$ of degree $s\ge0$,

\[
\boxed{\qquad
f(\omega_0,\omega_1):\Lambda^pV\longrightarrow\Lambda^{p+2s}V
\quad\text{is injective whenever }p+s\le n-1.
\qquad}
\tag{1}
\]

This is a pointwise theorem for the indicated pencil, simultaneously for all $f$. A regular pencil may have repeated Pfaffian roots, and an everywhere-singular pencil is allowed. In particular, the theorem applies to every diagonal pencil with distinct parameters.

Consequently, if

\[
R_\ell=\mathbb C[z_1,\ldots,z_\ell]/(z_1^2,\ldots,z_\ell^2),
\qquad L=\sum_i z_i,
\qquad M=\sum_i\lambda_i z_i,
\]

and the $\lambda_i$ are pairwise distinct, then

\[
\boxed{\qquad
f(L,M):(R_\ell)_j\longrightarrow(R_\ell)_{j+s}
\quad\text{is injective whenever }2j+s\le\ell-1
\qquad}
\tag{2}
\]

for every nonzero binary form $f$ of degree $s$. The roots of $f$ are unrestricted. Thus (2) proves the full assertion that remained open in the [nodal-monomial theorem](binary-pencil-nodal-monomial-injection.md), with every distinct configuration in place of a generic configuration.

## Equivariant odd pencil

Let $U$ be a two-dimensional vector space with basis $x,y$, and put

\[
D=\operatorname{Sym}^{n-2}U,
\qquad E=\operatorname{Sym}^{n-1}U,
\qquad H=E\oplus D^*.
\tag{3}
\]

Thus $\dim H=2n-1$. Multiplication by $u\in U$ is a map

\[
m_u:D\longrightarrow E.
\]

View it as an element of $E\otimes D^*\subset\Lambda^2H$, and call that element $\eta_u$. In monomial bases, this gives

\[
\eta_x=\sum_{i=0}^{n-2}e_i\wedge\varphi_i,
\qquad
\eta_y=\sum_{i=0}^{n-2}e_{i+1}\wedge\varphi_i.
\tag{4}
\]

This is the standard odd Kronecker pencil.

There is an actual action of $\operatorname{GL}(U)$ on $H$:

\[
\rho(g)=\operatorname{Sym}^{n-1}(g)
\oplus\bigl(\operatorname{Sym}^{n-2}(g)\bigr)^{-\mathsf T}.
\tag{5}
\]

Multiplication of binary polynomials is equivariant, so

\[
\rho(g)\eta_u=\eta_{gu}.
\tag{6}
\]

In particular, the parameter action on the pencil is implemented by changes of basis on the same vector space $H$. This equivariance is the additional structure needed for arbitrary binary coefficients.

## Degeneration to a pure power

Fix a nonzero binary form $f$ of degree $s$. A change of basis in $U$ makes its $x^s$ coefficient nonzero; write that coefficient as $c$. By (6), this change preserves every exterior multiplication rank under consideration.

For $t\ne0$, let $g_t(x)=x$ and $g_t(y)=ty$. Then

\[
f(\eta_x,t\eta_y)=\rho(g_t)f(\eta_x,\eta_y),
\]

so multiplication by the left side has the same rank as multiplication by $f(\eta_x,\eta_y)$. Its entries are polynomial in $t$, and

\[
f(\eta_x,t\eta_y)\longrightarrow c\eta_x^s
\qquad(t\to0).
\tag{7}
\]

The map $m_x$ is injective, hence $\eta_x$ has rank $2n-2$ on the $(2n-1)$-dimensional space $H$. Split $H=H_0\oplus\mathbb C e_{n-1}$, where $\eta_x$ is symplectic on $H_0$ of dimension $2n-2$. Exterior Lefschetz theory gives injection of

\[
\eta_x^s:\Lambda^pH_0\longrightarrow\Lambda^{p+2s}H_0
\]

when $p+s\le n-1$. The summand containing $e_{n-1}$ has source degree $p-1$ on $H_0$, so it is injective in the same range. Therefore the limiting map in (7) has full column rank on $\Lambda^pH$.

A full-column minor nonzero at $t=0$ is nonzero for some $t\ne0$. All the nonzero-$t$ maps have equal rank by (5). Thus

\[
\boxed{\qquad
f(\eta_x,\eta_y):\Lambda^pH\hookrightarrow\Lambda^{p+2s}H
\quad(p+s\le n-1)
\qquad}
\tag{8}
\]

for every nonzero $f$. No assumption about the locations or multiplicities of its roots enters this argument. The action (5) need not have a limit at zero; only the polynomial family of multipliers in (7) is specialized.

## Quotient line for a regular even pencil

We recall the cyclic quotient construction from [regular-pencil exactness](regular-pencil-koszul-exactness.md), including the details that are independent of its degree range.

Suppose first that $P$ is regular and choose a nonsingular generator. The regular Jordan–Kronecker form provides a splitting $V=E_0\oplus F_0$, with both summands of dimension $n$, in which the mixed matrices of the two forms are $I,J$. A Jordan block for an eigenvalue contributes two to the corank at that root. The hypothesis on every pencil member therefore says that $J$ has one Jordan block per eigenvalue, so $J$ is cyclic. This is the regular part of [Kozlov, Theorem 1 and Section 2](https://arxiv.org/pdf/1109.5371).

Choose a cyclic row covector $v^{\mathsf T}$, meaning that $v^{\mathsf T}J^r$, $0\le r<n$, span the full row space. The corresponding line in $F_0$ gives a quotient $\overline V$ of dimension $2n-1$. If the columns of $T$ form a basis of $\ker v^{\mathsf T}$, its mixed pencil is

\[
A(t)=(J-tI)T.
\tag{9}
\]

A polynomial left-kernel vector is

\[
w(t)^{\mathsf T}=v^{\mathsf T}\operatorname{adj}(J-tI).
\tag{10}
\]

Its $n$ entries form a basis of the polynomials of degree at most $n-1$. Indeed, a constant column $a$ with $w(t)^{\mathsf T}a=0$ also satisfies $v^{\mathsf T}(J-tI)^{-1}a=0$ away from the spectrum. Expansion at infinity gives $v^{\mathsf T}J^ra=0$ for every $r$, and cyclicity forces $a=0$.

After a constant row transformation, the left-kernel vector is $(1,t,\ldots,t^{n-1})$. Its linear syzygy space has dimension $n-1$ and basis

\[
t e_i-e_{i+1},\qquad 0\le i<n-1.
\tag{11}
\]

The columns of (9) are independent linear syzygies, since a constant dependence would already give a dependence among the columns of $T$ in the coefficient of $t$. A constant column transformation therefore puts (9) into (11). Both transformations are actual changes of basis on the two summands of $\overline V$. Its two-form pencil is consequently the odd pencil (4), up to a change of its two generators.

For a diagonal distinct-node pencil, this quotient can be seen without canonical form. Take the quotient by the line $\sum_i f_i$. The mixed columns are

\[
(\lambda_i-t)e_i-(\lambda_n-t)e_n,
\qquad 1\le i<n.
\]

The left-kernel entries $\prod_{a\ne i}(\lambda_a-t)$ form a basis by evaluation at the distinct nodes. The same linear-syzygy argument gives (11).

## Lift through the omitted line

Let $\pi:V\to\overline V$ be the quotient just constructed, with kernel $\mathbb C z$. Write $Q=f(\omega_0,\omega_1)$ and $\overline Q=\pi(Q)$. Suppose $Qh=0$ with $h\in\Lambda^pV$ and $p+s\le n-1$.

By (8), multiplication by $\overline Q$ is injective in degree $p$, so $\pi(h)=0$. Hence $h\in z\wedge\Lambda^{p-1}V$. This ideal component is naturally identified with

\[
z\otimes\Lambda^{p-1}\overline V,
\]

and multiplication by $Q$ on it is multiplication by $\overline Q$ on the second factor. Equation (8) is also injective in degree $p-1$. Thus $h=0$, proving (1). For $p=0$, the ideal component is zero, so the first step already finishes the proof.

## Everywhere-singular pencil

If $P$ contains no nonsingular form, the hypothesis makes its corank constantly two. The Jordan–Kronecker classification gives exactly two odd blocks

\[
P\cong\mathcal M_a\oplus\mathcal M_b,
\qquad a,b\ge0,\qquad a+b=n-1.
\]

There can be no regular block: one of its roots would contribute another two dimensions to the kernel. This is the canonical-form reduction already detailed in [Pfaffian line exclusion](pfaffian-line-exclusion.md#constant-corank-pencil).

Each block $\mathcal M_a$ with $a\ge1$ has the representation (3)–(6), with $n=a+1$. The block $\mathcal M_0$ is a single zero direction, on which the group may act trivially. The direct sum therefore carries an actual $\operatorname{GL}(U)$ action implementing the parameter action on $P$.

The pure member $\eta_x$ now has rank $2a+2b=2n-2$ on $V$, with a two-dimensional radical. Its $s$th power is injective in degree $p$ when $p+s\le n-1$: decompose by radical degree and apply symplectic Lefschetz to each remaining summand. The same pure-power degeneration (7) proves (1) for this pencil as well. This completes the theorem without a regularity assumption.

## Boolean consequence and derivative lemma

Embed the Boolean algebra into the paired sector of an exterior algebra on $2\ell$ generators by

\[
z_i\longmapsto e_i\wedge f_i.
\]

The diagonal pencil $\omega_0=\sum_i e_if_i$, $\omega_1=\sum_i\lambda_i e_if_i$ is regular, and distinct nodes give corank two at each singular member. Apply (1) with $n=\ell$ and $p=2j$. It proves (2) on the full exterior degree and therefore on its paired sector. The case $\ell=1$ permitted by (2) has $s=j=0$ and is the identity.

This also resolves the [one-node derivative condition](binary-pencil-nodal-monomial-injection.md#moving-root-condition). At $\ell=2j+s+1$, delete the last Boolean variable and set

\[
F=f(L',M'),\qquad
G=(\partial_Xf+\lambda_\ell\partial_Yf)(L',M').
\]

The exact one-node kernel sequence has, as its last term, the kernel of

\[
\ker\bigl(F:(R')_j\to(R')_{j+s}\bigr)
\xrightarrow{\ G\ }
(R')_{j+s-1}/F(R')_{j-1}.
\tag{12}
\]

The middle term of that sequence is the full ambient kernel, which is zero by (2). Consequently (12) is injective for every nonzero $f$ and every deleted-node parameter distinct from the retained nodes. The bad-node incidence inside the distinct-configuration space times $\mathbb P(\mathbb C[X,Y]_s)$ is empty.

## Pencil inside a fixed four-space

For $n\ge4$, a general four-dimensional space $L\subset\Lambda^2V$ has every nonzero member of corank at most two: the projective locus of corank at least four has codimension six, so a general projective three-space avoids it. Hence (1) holds simultaneously for every pencil $P\subset L$, every nonzero $f\in\operatorname{Sym}^sP$, and every $p+s\le n-1$. No exclusion of everywhere-singular pencils is needed for this consequence.

This conclusion concerns binary forms on each pencil. It does not assert the same result for every polynomial in all four generators.

There is also a direct four-power consequence in the range of the cubic-support construction. Put

\[
q=2s+3,\qquad \dim V=3q-1=2(3s+4),\qquad s\ge3.
\]

Choose a regular pencil as in (1), and four distinct parameters $t_1,\ldots,t_4$ at which $\omega_0+t_i\omega_1$ is nonsingular. The four degree-$s$ binary powers $(X+t_iY)^s$ are linearly independent by the Vandermonde determinant on their first four coefficients. Their evaluated exterior powers therefore span a four-dimensional space $D$, and every nonzero element of $D$ acts injectively

\[
\Lambda^qV\longrightarrow\Lambda^{q+2s}V=\Lambda^{2q-3}V,
\tag{13}
\]

because $q+s=3s+3=n-1$. This supplies an actual four-power space with uniform ambient injection for every odd $q\ge9$.

## Scope

The all-binary-form ambient theorem, including repeated Pfaffian roots and everywhere-singular pencils under the corank hypothesis, is proved. It removes the moving-root gap left by the nodal theorem and supplies the constant-injectivity space in (13).

The ambient argument alone does not establish injection after passage to principal cohomology. The [principal companion](binary-pencil-principal-injection.md) supplies that additional step: for each fixed pencil under the theorem, one nonempty full coefficient open makes every binary multiplier injective from $H_\beta^q$ to $H_\beta^{2q-3}$ in the range $q=2s+3\ge5$. Thus every nonzero combination in the four-power space (13) also acts injectively on this cohomology. General relations with independent source classes, and the collective four-column condition required by RC, remain separate tasks.
