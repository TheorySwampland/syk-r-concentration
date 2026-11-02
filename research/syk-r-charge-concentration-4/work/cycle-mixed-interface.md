# The mixed cycle map only sees balanced target strings

Date: 2026-11-01. Status: the mixed-image theorem, explicit quotient criterion, and uniform raw-kernel lower bound below have complete derivations, pending independent review. They disqualify the stated Kronecker-extension family as a full positive-label witness, including in generic secant body position. They do not disprove injection for a generic unrestricted ternary alternating net or prove failure of RC.

The [entry](../ENTRY.md) was reread in full. The [exact cycle pairing reduction](cycle-pairing-reduction.md), [complete CI cross kernel](ci-cross-lattice.md), and [actual body branching](body-cross-kernel.md) are inputs. The third body form is retained as its actual multiplication operator throughout. No physical parameter enumeration, sample rank, or numerical calculation is used.

## The actual family and the mixed quotient

Let $q=2h+1$ and use the auxiliary spaces

$$
X=\operatorname{Sym}^h\mathbb C^2,
\qquad Y=\operatorname{Sym}^{h-1}\mathbb C^2.
$$

Let $x,z$ be the two independent null forms of a secant body two-plane. Binary multiplication gives

$$
L=x a_0+z a_1:Y\longrightarrow X.
$$

Retain an arbitrary alternating map $\Xi:X\to X^*$ and an actual third body form $v$. The family is

$$
\Omega_\epsilon=
\begin{pmatrix}
\epsilon v\Xi&L\\
-L^{\mathsf T}&0
\end{pmatrix}.
\tag{1}
$$

The original cycle has a rank-two endpoint $\Xi$. The theorem below permits every alternating $\Xi$, so it also includes all coherent-pair versions obtained by auxiliary coordinate changes.

For the complete body channel $M=M_{s,2c}$, put $\mathcal B=M_{s+c-1}$ and let $\mathcal B_+$ be its degree-two target. In the complete three-block compound, write $B$ for the cross map and $H$ for the mixed map from $X\otimes Y\otimes\mathcal B$ to $\Lambda^2X^*\otimes\mathcal B_+$. The quotient relevant to the reduced pairing is the literal space

$$
\mathcal Q=
\frac{\Lambda^2X^*\otimes\mathcal B_+}
{\operatorname{im}(\Lambda^2L)}.
$$

Here $\Lambda^2L$ includes the actual degree-two body multiplication. Its injectivity was proved in the cycle reduction by dense evaluation of the body product. Let $H_0$ denote the composition of $H$ with this quotient.

The use of this literal quotient avoids any requirement that a chosen complete-intersection decomposition be orthogonal for the body Frobenius pairing. That pairing identifies $\mathcal Q$ with the dual of $\ker D$, but the image statement below is made before using such an identification.

## The exact polynomial formula for the mixed map

Use the auxiliary Fischer pairing and identify exterior-square vectors with alternating polynomials in two binary variables $a,b$. For a cross source $f(a,b)$ of bidegree $(h,h-1)$, let $\Xi_a$ act on its first auxiliary factor. Up to the fixed common orientation sign, the complete mixed response is

$$
\boxed{
Hf(a,b)=v\left[
\ell(b)(\Xi_a f)(a,b)
-\ell(a)(\Xi_b f)(b,a)\right],
\qquad \ell(a)=x a_0+z a_1.}
\tag{2}
$$

It belongs to $\operatorname{im}\Lambda^2L$ exactly when there is an alternating body-valued polynomial $g(a,b)$ of bidegree $(h-1,h-1)$ such that

$$
\boxed{Hf(a,b)=\ell(a)\ell(b)g(a,b).}
\tag{3}
$$

All products in (2)--(3) are actual body products. In particular the $v$ action is not chosen independently on different CI summands.

## A skew auxiliary operator supplies a polynomial divisibility

For a scalar indeterminate $T$, put

$$
k_T(a)=(a_0-Ta_1)^h,
\qquad \Psi_T(a)=\Xi k_T(a).
$$

Skewness of $\Xi$ for the Fischer pairing gives

$$
0=\langle k_T,\Xi k_T\rangle
=h!\,\Psi_T(1,-T).
$$

Homogeneity in $a$ and polynomial division by the monic linear form in $a_1$ therefore give a polynomial $Q_T(a)$ with

$$
\boxed{\Psi_T(a)=(a_1+Ta_0)Q_T(a),
\qquad \deg_aQ_T=h-1.}
\tag{4}
$$

This is an identity over $\mathbb C[T]$. Consequently it can be evaluated at any nilpotent matrix $N$; all its coefficients are polynomials in that same matrix. No common eigenvector or diagonalization of $N$ is assumed.

## The third form has constrained maps between plateau strings

Consider a complete-intersection source string

$$
R_{A,B}=\mathbb C[x,z]/(x^{A+1},z^{B+1}),
\qquad A<B,
\qquad r=(A+B)/2-1.
$$

Multiplication by $z$ is an isomorphism across its critical, middle, and target degrees. Write $N=z^{-1}x$ on the critical source; it is nilpotent. The whole cross kernel on this string is

$$
f(a,b)=k_N(a)c(b),
\qquad c(b)\in R_{A,B,r}\otimes\operatorname{Sym}^{h-1}(b).
\tag{5}
$$

Let $V$ be the actual middle-degree component of multiplication by $v$ from this source to any one target CI string. Since the three body multipliers commute before normalization,

$$
\boxed{zVN=xV.}
\tag{6}
$$

The different source and target CI grading shifts are already included: $V$ raises the global body degree by one, while the two sides of (6) lie in the same global quadratic target degree.

Suppose first that the target is another $z$-invertible plateau string. Write $N'$ for its corresponding normalized nilpotent operator and define $C=z^{-1}V$ using its actual critical-to-middle isomorphism. Applying its middle-to-target isomorphism to (6) gives

$$
\boxed{CN=N'C.}
\tag{7}
$$

Suppose instead that the target is an opposite plateau string, with $x$ invertible. Let $J'=x^{-1}z$ on its middle degree. Equation (6) becomes $V=J'VN$. Iterating and using nilpotence of $N$ gives

$$
\boxed{V=0\quad\text{on every opposite-orientation plateau target}.}
\tag{8}
$$

No hypothesis about a generic matrix of $v$ coefficients is used in either conclusion. These are restrictions on the actual multiplication map.

## Every unequal-source response vanishes in each unequal target quotient

For a target of the same plateau orientation, use (7) in (2). Since $\Xi$ has scalar auxiliary coefficients, $C\Psi_N=\Psi_{N'}C$. With $V=zC$, formula (4) gives

$$
V\Psi_N(a)c(b)
=z\Psi_{N'}(a)Cc(b)
=\ell(a)Q_{N'}(a)Cc(b).
$$

It follows that the projected mixed response is exactly

$$
\boxed{
Hf\big|_{\text{target}}
=\ell(a)\ell(b)
\left[Q_{N'}(a)Cc(b)-Q_{N'}(b)Cc(a)\right].}
\tag{9}
$$

The bracket has bidegree $(h-1,h-1)$ and is alternating. It is an explicit primitive in (3), so that target component of $H_0f$ is zero. Opposite-orientation plateau targets contribute zero already by (8).

Interchanging $x,z$ proves the same result for an $x$-invertible unequal source. By linearity this includes arbitrary mixtures and all multiplicity spaces. We have proved the actual mixed-image theorem:

$$
\boxed{
H_0\left(\text{all unequal-CI cross-kernel sources}\right)
\subseteq\mathcal Q_{\mathrm{balanced}},}
\tag{10}
$$

where the right side is the sum of the literal quotient components belonging to balanced target CI strings. The actual third form may mix CI strings, but that mixing cannot produce an additional unbalanced quotient component.

The result holds for every alternating $\Xi$, not only for the endpoint wedge. It does not require a positivity statement for any body pairing.

## A uniform raw-kernel lower bound for the whole family

The actual branching theorem gives, with every CI summand retained,

$$
M_{s,2c}\big|_{\mathfrak{sl}_2\oplus\mathfrak{sl}_2}
=\bigoplus_{m=c}^{s+c}\ \bigoplus_{j=-c}^{c}R_{m+j,m-j}.
$$

The total critical-body dimensions of the balanced and unequal parts are respectively

$$
\begin{aligned}
d_{\mathrm{bal}}&=\sum_{m=c}^{s+c}m
=\frac{(s+1)(s+2c)}2,\\
d_{\mathrm{uneq}}&=\sum_{m=c}^{s+c}\sum_{\substack{-c\le j\le c\\j\ne0}}
(m-|j|+1)
=c(s+1)(s+c+1).
\end{aligned}
\tag{11}
$$

Let $\mathcal U\subseteq\ker B$ be the direct sum of all unequal-string cross kernels. Their exact classification gives

$$
\dim\mathcal U=h\,d_{\mathrm{uneq}}.
$$

Each balanced CI quotient component has dimension $h$ times its critical body dimension: its source and target body dimensions agree, and $\Lambda^2L$ is injective. Therefore

$$
\dim\mathcal Q_{\mathrm{balanced}}=h\,d_{\mathrm{bal}}.
$$

Using the actual range restriction (10), rather than the larger unrestricted quotient, gives

$$
\boxed{
\begin{aligned}
\dim(\ker B\cap\ker H_0)
&\ge h(d_{\mathrm{uneq}}-d_{\mathrm{bal}})\\
&=h(s+1)\left[\left(c-\frac12\right)s+c^2\right]>0
\qquad(c\ge1).
\end{aligned}}
\tag{12}
$$

These are actual sources in the full compound kernel. If $f\in\mathcal U\cap\ker H_0$, equation (3) gives a unique $g$ because $\Lambda^2L$ is injective. In the full three-block source, the vector

$$
\boxed{(\alpha,f,\gamma)=(0,f,-\epsilon g)}
\tag{13}
$$

is killed by $K_{\Omega_\epsilon}$: its cross row is $Bf=0$, its last row is zero, and its first row is $\epsilon Hf-\epsilon(\Lambda^2L)g=0$. The quadratic $P$ block has zero source in (13), so no choice of $P$ can repair these vectors.

The map $f\mapsto(0,f,-\epsilon g)$ is injective and exact over every coefficient field on the secant family. It also applies to parameter-dependent and ramified sources. Thus the lower bound is not a count of unrepaired leading vectors. We obtain

$$
\boxed{
\dim\ker\Lambda^2\Omega_\epsilon\big|_{M_{s,2c}}
\ge h(s+1)\left[\left(c-\frac12\right)s+c^2\right]
\quad\text{for every actual family member (1).}}
\tag{14}
$$

The physical symplectic multiplicity tensors with every map, so it multiplies this lower bound by its full dimension. In particular, for label two,

$$
\boxed{
\dim\ker\Lambda^2\Omega_\epsilon\big|_{M_{s,2}}
\ge\frac{h(s+1)(s+2)}2.}
\tag{15}
$$

The unequal-CI kernel description used here holds for all positive $h$. The complete cross-kernel formula, including balanced defects, is stated in the stable range $h\ge s+c$. This range contains every physical positive-label channel under the usual parameter relation $h=s+2c+a-1$, $a\ge0$. No balanced defect was needed for the lower bound, so including those defects can only increase the possible obstruction.

This is a family obstruction. The full generic net has additional coefficient blocks outside (1), including third-form entries in the smaller auxiliary part and independent mixed entries. Their normal action is not removed by (14). The already established generic injection theorems for selected body channels are consequently compatible with this failure of the restricted family.

## A finite balanced-target quotient test

The image theorem suffices for (14), but the remaining balanced projection can also be tested without an implicit quotient. On a balanced target $R_{m,m}$, write a quadratic target response as

$$
\beta(a,b)=\sum_{j=1}^m\beta_j(a,b)x^jz^{m+1-j}.
$$

Multiplication by $\ell(a)\ell(b)$ from degree $m-1$ to $m+1$ is the tridiagonal matrix with diagonal $a_0b_1+a_1b_0$, subdiagonal $a_0b_0$, and superdiagonal $a_1b_1$. Its determinant is exactly

$$
\boxed{
\Delta_m(a,b)=\sum_{k=0}^m(a_0b_1)^k(a_1b_0)^{m-k}
=\prod_{\substack{\zeta^{m+1}=1\\\zeta\ne1}}
(a_0b_1-\zeta a_1b_0).}
\tag{16}
$$

The recurrence $D_m=(a_0b_1+a_1b_0)D_{m-1}-a_0a_1b_0b_1D_{m-2}$ proves the formula, including the initial determinant $D_0=1$. All displayed factors are distinct irreducible polynomials.

Along a generic point of $a_0b_1=\zeta a_1b_0$, its left kernel has coordinates proportional to

$$
\left(-\frac{a_1}{a_0}\right)^j(\zeta^j-1),\qquad1\le j\le m.
$$

The two endpoint values at $j=0,m+1$ vanish, and the tridiagonal recurrence verifies every column equation. Clearing denominators gives the exact membership condition

$$
\boxed{
\sum_{j=1}^m(-a_1)^j a_0^{m-j}(\zeta^j-1)\beta_j(a,b)
\equiv0\pmod{a_0b_1-\zeta a_1b_0}
\quad\text{for every }\zeta^{m+1}=1,\ \zeta\ne1.}
\tag{17}
$$

For completeness, sufficiency follows from the adjugate formula. At the generic point of each factor in (16), the matrix has corank one and (17) makes its adjugate times $\beta$ vanish. Each numerator entry is therefore divisible by every distinct factor. Their product divides it in the polynomial ring, so the rational inverse is polynomial everywhere. This also retains the intersections of the divisor components; no extra pointwise rank assumption is needed there. Its bidegree is automatically $(h-1,h-1)$, and alternation of $\beta$ makes the polynomial inverse alternating.

To apply (17), first compute $\beta$ from the actual expression (2) and project to the selected target CI component. Thus the criterion retains the actual $v$ action and its correlations. It does not make the balanced residues independently assignable.

## What this closes

The secant two-form restriction and the exact CI cross-kernel formula alone had left open whether the mixed map could repair its large unequal-string kernel. The range restriction (10) gives a strict dimension obstruction and the explicit actual lift (13), so that repair is impossible throughout family (1), for every positive body label and arbitrary alternating $\Xi$.

Further actual-net constructions must use coefficient directions outside this Kronecker-extension family. The precise unrestricted internal realization, a useful full raw-kernel budget, eta injection, and the all-dimension RC proposition remain unresolved.
