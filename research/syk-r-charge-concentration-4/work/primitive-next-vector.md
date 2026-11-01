# The actual odd-spin ratio in the primitive next kernel

Date: 2026-11-01. Status: the harmonic projection formula, nonzero detector, and complete polynomial repair below have uniform derivations; independent review is pending. They determine the actual matched next-kernel embedding, rather than only its character. They do not evaluate the full second-compound antisymmetry intersection or establish RC.

The [entry](../ENTRY.md) was read in full. The [finite primitive graph](compound-resolution.md) is an accepted input. All calculations keep $h$ and the spin label symbolic; no finite physical instance or numerical rank calculation is used.

## Normalization and the two harmonic components

Work in orthogonal body coordinates $x=(x_1,x_2,x_3)$, with

$$
Q=x_1^2+x_2^2+x_3^2,
\qquad L_i=(x\times\nabla)_i,
\qquad [L_i,L_j]=-\epsilon_{ijk}L_k.
$$

Let $U$ be spin $h$, $h\ge2$, with invariant symmetric bilinear form, and choose skew matrices $T_i$ normalized by

$$
[T_i,T_j]=-\epsilon_{ijk}T_k,
\qquad \sum_iT_i^2=-h(h+1)I.
$$

Use the matched net and its Pfaffian harmonic vector

$$
\Omega(x)=\sum_i x_iT_i,
\qquad P(x)\in U\otimes\mathcal H_h,
\qquad T_iP=-L_iP,
\qquad \Omega P=0.
\tag{1}
$$

A common nonzero normalization of $P$ is immaterial. Define $D=\sum_iT_i\partial_i$.

The harmonic part of the primitive middle body module is

$$
I_B=(\mathcal H_h\otimes\mathbb C^3)/\nabla\mathcal H_{h+1}
\cong R_h\oplus R_{h-1},
$$

where $R_j$ denotes spin $j$. Fix its standard harmonic vector-field representatives

$$
\mathsf T(c)=x\times\nabla c,
\qquad
\mathsf P(d)=x d-\frac{Q}{2h-1}\nabla d,
\tag{2}
$$

for $c\in U\otimes\mathcal H_h$ and $d\in U\otimes\mathcal H_{h-1}$. Their body components belong respectively to spins $h$ and $h-1$. Both have harmonic scalar coefficients of degree $h$.

For an odd spin $J\in\{1,3,\ldots,2h-1\}$, choose $A$ in the spin-$J$ summand of $\Lambda^2U$, regarded as a skew endomorphism of $U$. Put

$$
c_A=A P,
\qquad d_A=Dc_A,
\qquad W_A=P^{\mathsf T}\nabla c_A,
\qquad \ell=J(J+1).
\tag{3}
$$

These constructions are equivariant for the same diagonal rotation action. In particular $d_A$ is harmonic of degree $h-1$.

## An explicit inverse of the critical body quadratic

The graph map in [compound-resolution.md](compound-resolution.md) uses the actual inverse of

$$
Q:M_{h-1}=S_{h-1}\otimes\mathbb C^3\xrightarrow{\sim}M_{h+1}.
$$

For any harmonic-coefficient vector field $Y$ of degree $h$, let

$$
p=\Omega Y=H+QG,
\qquad
G=\frac{DY}{2h+1},
\qquad H\in U\otimes\mathcal H_{h+1}\otimes\mathbb C^3.
$$

Then the actual quotient inverse is

$$
\boxed{Q^{-1}[p]=G-\nabla\operatorname{div}H.}
\tag{4}
$$

To verify (4), write a linear multiple of the first Cartan relation as

$$
(\mathscr C F)_i=\sum_jx_j\partial_iF_j,
\qquad F\in\mathcal H_{h+1}\otimes\mathbb C^3.
$$

Its harmonic projection is

$$
(\mathscr C^{\rm harm}F)_i
=\sum_jx_j\partial_iF_j-\frac{Q}{2h+1}\partial_i\operatorname{div}F.
$$

On the three irreducible summands of spins $h+2,h+1,h$, its eigenvalues are respectively

$$
h+1,\qquad -1,\qquad \frac1{2h+1}.
\tag{5}
$$

The first value follows by taking $F=\nabla H_{h+2}$; the second by taking $F=x\times\nabla H_{h+1}$. For the last use $F=xH_h-Q\nabla H_h/(2h+1)$ and Euler's identity. Divergence vanishes on the first two summands. Thus, if $F=(\mathscr C^{\rm harm})^{-1}H$, the nonharmonic component of the relation $\mathscr C F$ is exactly $Q\nabla\operatorname{div}H$. Subtracting it from $p$ proves (4), with the complete Cartan relation retained.

In particular the finite graph map is explicitly

$$
\mathcal A(Y)=P^{\mathsf T}\left[
\frac{DY}{2h+1}
-\nabla\operatorname{div}\left(\Omega Y-\frac{Q}{2h+1}DY\right)
\right].
\tag{6}
$$

Every expression in (4)–(6) is taken before any scalar Pfaffian quotient. There is no localization of the nilpotent body algebra.

## The common odd-spin detector is nonzero

The vector $W_A$ in (3) is tangent and divergence-free:

$$
x\cdot W_A=hP^{\mathsf T}AP=0,
\qquad
\operatorname{div}W_A
=\sum_i(\partial_iP)^{\mathsf T}A\partial_iP+P^{\mathsf T}A\Delta P=0.
$$

It is a homogeneous vector polynomial of degree $2h-1$ and total spin $J$. Since $J$ is odd, the spin-$J$ summand in $S_{2h-1}\otimes\mathbb C^3$ occurs once, as a radial power times a toroidal harmonic. Consequently

$$
W_A=Q^{(2h-1-J)/2}\,x\times\nabla f_A
$$

for a harmonic $f_A$ of degree $J$, with a possible common normalization absorbed into $f_A$.

The equivariant map $A\mapsto W_A$ is nonzero on every odd-spin summand. Here is a uniform check. Put

$$
\varphi_A=P^{\mathsf T}Dc_A
=x\cdot(\nabla P^{\mathsf T}\times\nabla c_A)
=x\cdot\operatorname{curl}W_A.
\tag{7}
$$

At a north-pole coefficient, $P$ is a nonzero multiple of the auxiliary weight-zero vector, and its two tangential derivatives are nonzero multiples of its weight-$1$ and weight-$-1$ neighbors. For the weight-zero element of the spin-$J$ subspace of skew endomorphisms, write its diagonal entries in the weight basis as $a_m$, $-h\le m\le h$. Skewness gives $a_{-m}=-a_m$ and $a_0=0$. Its adjoint-Casimir equation is

$$
\ell a_m=
(h-m)(h+m+1)(a_m-a_{m+1})
+(h+m)(h-m+1)(a_m-a_{m-1}).
\tag{8}
$$

If $a_1=0$, the equation at $m=1$ forces $a_2=0$, and successive equations force all $a_m=0$, since every forward coefficient before the endpoint is nonzero. This contradicts the nonzero weight-zero vector. Thus $a_1\ne0$. The value of (7) at the north pole is a nonzero common scalar times $h(h+1)a_1$, so $\varphi_A$ and $W_A$ are nonzero intertwiners.

For later use, the toroidal identity gives

$$
\boxed{L\varphi_A=-\ell W_A.}
\tag{9}
$$

## Exact projection coefficients

**Theorem.** In the normalization (1)–(3), the finite actual graph map (6) satisfies

$$
\boxed{
\begin{aligned}
\mathcal A(\mathsf T(c_A))&=a_JW_A,
&a_J&=\frac{h+1}{2h+1}\bigl[\ell-h(2h+3)\bigr],\\
\mathcal A(\mathsf P(d_A))&=b_JW_A,
&b_J&=\frac{h+2}{4(2h-1)}\ell\bigl[2h(2h+1)-\ell\bigr].
\end{aligned}}
\tag{10}
$$

In particular $b_J\ne0$ for every stated $h,J$.

For the derivation, the diagonal Casimir gives

$$
T\cdot L\,c_A=\left[h(h+1)-\frac\ell2\right]c_A=:k_Jc_A.
\tag{11}
$$

The following contraction identities follow from skewness of $A$, (1), and Euler's identity:

$$
\begin{aligned}
P^{\mathsf T}D(Lc_A)&=-\frac\ell2W_A,\\
(LP)^{\mathsf T}d_A&=-\left(h+\frac\ell2\right)W_A,\\
Q P^{\mathsf T}\nabla D^2c_A
&=\frac14\bigl[2h(2h-1)-\ell\bigr](\ell-2)W_A.
\end{aligned}
\tag{12}
$$

Some details ensure the signs and the full differential operation are fixed. If

$$
u_i=P^{\mathsf T}D L_ic_A,
\qquad v_i=P^{\mathsf T}D T_ic_A,
$$

then equivariance gives $u+v=L\varphi_A$. Their difference is the scalar Poisson bracket associated with the symmetric matrix $AT_i+T_iA$, which is zero; hence (9) gives the first identity in (12). Further,

$$
P^{\mathsf T}[D,T_i]c_A=h(W_A)_i,
$$

so $P^{\mathsf T}T_iDc_A=v_i-h(W_A)_i$, proving the second identity. For the third, expanding two rotation operators and using harmonicity yields

$$
P^{\mathsf T}\nabla D^2c_A
=\frac{(h-2)(2h-1)}2\Delta W_A-\frac Q4\Delta^2W_A.
$$

The radial harmonic form of $W_A$ gives

$$
Q\Delta W_A=\bigl[2h(2h-1)-\ell\bigr]W_A,
$$

$$
Q^2\Delta^2W_A
=\bigl[2h(2h-1)-\ell\bigr]
\bigl[(2h-2)(2h-3)-\ell\bigr]W_A,
$$

which proves the last line of (12).

For the toroidal input, $\operatorname{div}\mathsf T(c_A)=x\cdot\mathsf T(c_A)=0$. Equation (4) therefore gives

$$
\mathcal A(\mathsf T(c_A))
=\frac1{2h+1}P^{\mathsf T}
\left[D Lc_A-(2h+3)\nabla(T\cdot Lc_A)\right].
$$

Equations (11)–(12) yield $a_J$.

For the poloidal input, direct substitution in (4) and $P^{\mathsf T}\Omega=0$ give

$$
\mathcal A(\mathsf P(d_A))
=-(h+2)(LP)^{\mathsf T}d_A
+\frac{2h+5}{2h-1}x\,P^{\mathsf T}D d_A
+\frac{h+2}{2h-1}Q P^{\mathsf T}\nabla D d_A.
$$

The middle scalar $P^{\mathsf T}D^2c_A$ vanishes: it is equivariant of odd total spin $J$, but is a scalar polynomial of even degree $2h-2$, whose harmonic constituents all have even spin. The other two terms are given by (12). Their sum factors exactly as $b_J$ in (10).

Finally $\ell>0$ and

$$
\ell\le(2h-1)(2h)<2h(2h+1),
$$

so $b_J$ is nonzero. This proof uses the actual body inverse and same matched net throughout.

## The complete harmonic projection and actual lower repair

Define

$$
\boxed{Y_{0,A}=\mathsf T(c_A)-\frac{a_J}{b_J}\mathsf P(d_A).}
\tag{13}
$$

The two body summands in (2) are independent. The nonzero detector proves that $d_A\ne0$, and (10) makes (13) a nonzero spin-$J$ copy in $\ker\mathcal A$. The matched kernel contains exactly one copy of every odd $J$ and no other constituent by [compound-resolution.md](compound-resolution.md). Thus (13), summed over all odd spins, is the full harmonic projection of $K_+$.

The lower-harmonic part is retained explicitly. Put

$$
R_A=Q^{-1}[\Omega Y_{0,A}]
$$

using (4). Then $P^{\mathsf T}R_A=0$, and the actual polynomial Pfaffian resolution supplies the unique $Z_A\in U\otimes S_{h-2}\otimes\mathbb C^3$ with $\Omega Z_A=-R_A$. The complete next-kernel vector is

$$
\boxed{Y_A=Y_{0,A}+QZ_A.}
\tag{14}
$$

There is also a closed finite expression for this repair. Define

$$
f_h(z,Q)=\prod_{m=1}^{h}(z+m^2Q),
\qquad
g_h(z,Q)=\frac{f_h(z,Q)-(h!)^2Q^h}{z}.
$$

The numerator defining $g_h$ has zero constant term in $z$. On the image of $\Omega$, its matched spectral polynomial gives

$$
\Omega^2g_h(\Omega^2,Q)=-(h!)^2Q^hI.
$$

Consequently

$$
\boxed{Z_A=\frac{\Omega\,g_h(\Omega^2,Q)R_A}{(h!)^2Q^h}.}
\tag{15}
$$

The quotient in (15) is a polynomial of degree $h-2$: existence and uniqueness were already proved in the free polynomial resolution. The formula is first computed away from $Q=0$ and then equals that unique polynomial. It does not invert $Q$ in the finite body algebra.

## Remaining second-compound obligation

Equations (13)–(15) determine the actual matched embedding of every odd-spin constituent of the next first-factor kernel, including all of its lower harmonics. They can therefore be inserted into the crossed Frobenius pairing or the exact first-factor antisymmetry map. Tensoring the complete symplectic multiplicity $V_{\operatorname{Sp}_{2h+2}}(1,1)$ retains the full exterior channel.

No rank for that crossed pairing, no bound on its antisymmetric lift, and no vanishing of the full trace image is proved here. In particular the ratio (10) is not permission to replace the repaired vectors (14) by an arbitrary abstract copy of $\Lambda^2U$. The full raw second compound and generic RC remain unresolved.
