# A lower-component candidate in the three-quasihole family

Date: 2026-10-08. Author: /root/generic_rc_independent_reset. Contributor: /root/generic_rc_independent_reset/three_hole_geometry. Status: proved candidate characterization; middle exactness remains open.

Let \(q\ge3\) be odd, \(V=\operatorname{Sym}^{3q}\mathbb C^2\), and \(N=3q+1\). This note gives a uniform four-dimensional component of the family
\[
\mathcal F_q=\{\Delta_q(z)^3P(z):P\text{ symmetric},\ \deg_{z_i}P\le3\}\subset\Lambda^qV
\tag{1}
\]
whose nonzero forms all have full carrier. It specifies one coefficient choice representing the smooth binary-cubic orbit in that component. Every nonzero form in the full family (1) has injective degree-one multiplication. The candidate's finite symmetry imposes no extra kernel after accounting for both actual neighboring maps. A single exact coefficient also excludes symplectic divisibility of this component at \(q=5\).

None of these statements proves
\[
\ker(C\wedge-:\Lambda^qV\longrightarrow\Lambda^{2q}V)=\mathbb C C.
\tag{2}
\]
In particular, the note neither repairs the first boundary nor excludes the full family. It supplies a concrete candidate that survives the tested obstructions to the previously excluded [highest component and two-term pencil](three-quasihole-contraction-obstruction.md).

## Covariant

Write \(v_j=X^{3q-j}Y^j\) and \(u_j=X^{3-j}Y^j\). For a symmetric product in \(U=\operatorname{Sym}^3\mathbb C^2\), fix the polarization convention
\[
\Phi_q(u_{j_1}\cdots u_{j_q})
=\frac1{q!}\sum_{\sigma\in S_q}\prod_{i=1}^qz_i^{j_{\sigma(i)}}.
\tag{3}
\]
Thus each monomial maps to the average of its distinct exponent permutations. Multiplication by the ascending Vandermonde cube identifies \(\operatorname{Sym}^qU\) with (1) as an \(SL_2\) representation. Indeed, the raising and lowering operators on \(P\) are
\[
E=\sum_i\partial_{z_i},\qquad
F=\sum_i(3z_i-z_i^2\partial_{z_i});
\]
these follow from the ambient operators after extracting \(\Delta_q^3\).

In the symmetric algebra on \(u_0,u_1,u_2,u_3\), put
\[
\begin{aligned}
T&=u_0^2u_3-3u_0u_1u_2+2u_1^3,\\
D&=u_0^2u_3^2-6u_0u_1u_2u_3+4u_0u_2^3
  +4u_1^3u_3-3u_1^2u_2^2.
\end{aligned}
\tag{4}
\]
Here \(Eu_j=ju_{j-1}\). Direct differentiation gives \(ET=ED=0\), and their weights are 3 and 0. The polynomial \(D\) is invariant: reversal interchanges \(E,F\) and fixes \(D\). Therefore
\[
h_q=
\begin{cases}
u_0D^k,&q=4k+1,\\
TD^k,&q=4k+3
\end{cases}
\tag{5}
\]
is a nonzero highest vector of weight three. Its generated submodule \(L_q\subset\operatorname{Sym}^qU\) is a copy of \(\operatorname{Sym}^3\mathbb C^2\). Set \(C_+=\Delta_q^3\Phi_q(h_q)\).

## Carrier

The carrier of a nonzero exterior form is its smallest supporting linear subspace of \(V\). For a highest form \(C=\Delta_q^3P\), its carrier is stable under \(E\), which has one Jordan block on \(V\). It is consequently an initial segment of the monomial basis. If the separate degree of \(P\) is \(s\), the largest occurring orbital is \(v_{3(q-1)+s}\), so its carrier is exactly
\[
\langle v_0,\ldots,v_{3(q-1)+s}\rangle.
\tag{6}
\]
The leading coefficients in one polynomial variable show that this last orbital occurs.

Both polynomials in (5) have separate degree three after polarization. Their nonzero monomials \(u_0^{2k+1}u_3^{2k}\), respectively \(u_0^{2k+2}u_3^{2k+1}\), exhibit this directly. Thus \(C_+\) has full carrier. Carrier deficiency is a closed \(SL_2\)-invariant condition, defined by failure of injectivity of \(V^*\to\Lambda^{q-1}V\), \(\ell\mapsto\iota_\ell C\). Every nonempty closed invariant subset in the projectivization of an irreducible \(SL_2\) module contains its highest line: move a nonzero vector to have a nonzero highest coordinate and take a torus limit. It follows that
\[
\text{every nonzero form in }\Delta_q^3\Phi_q(L_q)
\text{ has full carrier.}
\tag{7}
\]

There is a family-specific refinement. A deficient highest carrier forces \(\deg_{z_i}P\le2\). Highest vectors in \(\operatorname{Sym}^q(\operatorname{Sym}^2\mathbb C^2)\) have polynomial degrees \(0,2,\ldots,q-1\) when \(q\) is odd: their successive weight multiplicities are \(\lfloor d/2\rfloor+1\) for \(0\le d\le q\), so their highest multiplicities occur at even \(d\). Hence a deficient highest form in (1) has weight \(r=3q-2d\ge q+2\). Any irreducible component of weight \(r<q+2\) therefore has the property (7). This sharpened bound is asserted for (1), not for arbitrary submodules of \(\Lambda^qV\).

## Single coefficient choice

Let \(Av_j=v_{3q-j}\), and let \(Ru_j=u_{3-j}\). Reversal of the Vandermonde cube gives
\[
A\bigl(\Delta_q^3\Phi_q(h)\bigr)
=(-1)^{(q-1)/2}\Delta_q^3\Phi_q(Rh).
\tag{8}
\]
Choose
\[
C_q=C_++AC_+=\Delta_q^3\Phi_q(p_q),\qquad
p_q=
\begin{cases}
(u_0+u_3)D^k,&q=4k+1,\\
(T-RT)D^k,&q=4k+3.
\end{cases}
\tag{9}
\]
The two summands have weights \(3,-3\). Thus \(C_q\ne0\), \(AC_q=C_q\), and its parameter in \(L_q\cong\operatorname{Sym}^3\mathbb C^2\) is a smooth binary cubic. All smooth binary cubics are projectively \(GL_2\)-equivalent, since an automorphism of \(\mathbb P^1\) can send any three distinct roots to any other three. Consequently (9) represents the entire smooth orbit in this component. The determinant twist in the ambient \(GL_2\) action only changes overall scalars, which do not affect kernels. Formula (9) fixes the same coefficient choice for every map under discussion.

## Actual endpoint map

Every nonzero form \(C\in\mathcal F_q\), not only (9), satisfies
\[
m_C^1:V\longrightarrow\Lambda^{q+1}V\text{ injective},
\qquad
m_C^{2q}:\Lambda^{2q}V\longrightarrow\Lambda^{3q}V\text{ surjective}.
\tag{10}
\]
For the first assertion, suppose \(v\wedge C=0\) with \(v\ne0\). Then \(C=v\wedge B\ne0\). Let \(a_t=\mathrm{ev}_t\) and \(b_t=\mathrm{ev}'_t\) on polynomial representatives of \(V\). The third-order diagonal vanishing in (1) implies
\[
\iota_{b_t}\iota_{a_t}C=0.
\]
Reducing this identity modulo \(v\) gives
\[
\iota_{\ell_t}\bar B=0,\qquad
\ell_t=b_t(v)a_t-a_t(v)b_t\in(V/\mathbb Cv)^*.
\tag{11}
\]
The functionals \(\ell_t\) span this whole dual space. Indeed, a polynomial \(w\in V\) in their common annihilator satisfies \(v'w-vw'=0\), so the rational function \(w/v\) has zero derivative and \(w\in\mathbb Cv\). Since \(q-1>0\), contraction of \(\bar B\) by every functional being zero forces \(\bar B=0\). This contradicts \(v\wedge B\ne0\). Exterior duality identifies the transpose of the first map with the second, proving (10).

For (2), the relevant exactness question is therefore the actual chain
\[
0\longrightarrow\mathbb C
\xrightarrow{\ C\ }\Lambda^qV
\xrightarrow{m_C^q}\Lambda^{2q}V
\xrightarrow{m_C^{2q}}\Lambda^{3q}V
\longrightarrow0,
\tag{12}
\]
where the first map is injective and the last map is surjective. The middle image lies in the last kernel because \(q\) is odd. No exactness at either middle term is assumed.

## Finite symmetry

Let \(\zeta^3=1\ne\zeta\), and use \(g=\operatorname{diag}(\zeta,\zeta^{-1})\) on \(V\). The weight-\(\pm3\) form (9) is fixed by \(g,A\), and \(AgA=g^{-1}\). They generate an \(S_3\) action fixing \(C_q\), so every map in (12) is equivariant. On \(V\), its trivial, sign, and standard multiplicities are
\[
\left(\frac{q+1}{2},\frac{q+1}{2},q\right).
\]

Put
\[
\begin{gathered}
n=\frac{3q+1}{2},\qquad K=\binom nq,\\
A_0=\binom{3q+1}{q},\quad
B_0=\binom{3q+1}{q+1},\quad
D_0=B_0-A_0=\frac q{q+1}A_0,\\
a=[t^q](1+t)(1+t^3)^q,\qquad
b=[t^{2q}](1+t)(1+t^3)^q.
\end{gathered}
\tag{13}
\]
The transposition traces on \(\Lambda^qV,\Lambda^{2q}V\) are \(0,-K\), from \((1-t^2)^n\). Their three-cycle traces are \(a,b\), from \((1+t)(1+t^3)^q\). The module \(\Lambda^{3q}V\cong V^*\otimes\det V\) has the same \(S_3\) character as \(V\). Subtract it using the proved surjectivity in (10), and subtract the actual incoming trivial line from the source. The multiplicities available in \(\ker m_C^{2q}\), minus those required by \(\Lambda^qV/\mathbb CC\), are respectively
\[
\begin{aligned}
\delta_{\rm triv}
&=\frac{D_0-3K+2(b-a)}6-\frac{q+1}2+1,\\
\delta_{\rm sign}
&=\frac{D_0+3K+2(b-a)}6-\frac{q+1}2,\\
\delta_{\rm std}
&=\frac{D_0-b+a}3-q.
\end{aligned}
\tag{14}
\]
All are strictly positive. At \(q=3\) they are \(9,18,27\). For \(q\ge5\), selecting \(q\) distinct pairs from \(n\) pairs and then one element of each gives \(A_0\ge2^qK\), hence \(D_0\ge6K\). Also \(|b-a|\le K\), since the nonzero coefficients \(a,b\) are binomial coefficients from the \(q\)-th row, bounded by \(K\). Finally
\[
K=\binom n{(q+1)/2}\ge\binom{q+2}{3}\ge3(q+1).
\]
These bounds give \(\delta_{\rm triv}\ge1\), \(\delta_{\rm sign}>0\), and \(\delta_{\rm std}>0\). Thus this finite symmetry forces no additional middle kernel. Positive multiplicity capacity is not a rank assertion.

## Symplectic divisibility check

The invariant symplectic bivector on \(V=\operatorname{Sym}^{3q}\mathbb C^2\) has support
\[
\omega=\sum_j a_jv_j\wedge v_{3q-j}.
\]
Membership in \(\omega\wedge\Lambda^{q-2}V\) would force every Slater monomial to contain a complementary pair of indices summing to \(3q\). At \(q=5\), this proposed explanation for a low-degree odd factor of our component fails.

Here \(C_+=\Delta_5^3\Phi_5(u_0D)\). The coefficient of \(v_0\wedge v_6\wedge v_8\wedge v_{10}\wedge v_{12}\) is
\[
-\frac{56}{5}\ne0.
\tag{15}
\]
For completeness, the exact calculation with convention (3) is as follows. The five terms of \(u_0D\) have exponent multisets \(\lambda\), coefficients \(c\), and orbit sizes \(s\) in the table. Because the first target exponent is zero, only exponent permutations with first coordinate zero contribute. The first-variable coefficient of \(\Delta_5^3\) is \(z_2^3z_3^3z_4^3z_5^3\Delta_4^3\), reducing the remaining target to \(b=(3,5,7,9)\). Define the integer
\[
R_\lambda=
\sum_{\substack{\alpha\in\operatorname{Orb}(\lambda)\\\alpha_1=0}}
[z^{\,b-(\alpha_2,\ldots,\alpha_5)}]\Delta_4^3.
\tag{16}
\]

| \(\lambda\) | \(c\) | \(s\) | \(R_\lambda\) | \(cR_\lambda/s\) |
| --- | ---: | ---: | ---: | ---: |
| \((0,0,0,3,3)\) | \(1\) | \(10\) | \(-78\) | \(-39/5\) |
| \((0,0,1,2,3)\) | \(-6\) | \(60\) | \(88\) | \(-44/5\) |
| \((0,0,2,2,2)\) | \(4\) | \(10\) | \(6\) | \(12/5\) |
| \((0,1,1,1,3)\) | \(4\) | \(20\) | \(6\) | \(6/5\) |
| \((0,1,1,2,2)\) | \(-3\) | \(30\) | \(-18\) | \(9/5\) |

The entries can be computed entirely by determinant convolution: for each exponent vector in (16), sum \(\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)\operatorname{sgn}(\rho)\) over \(\sigma,\tau\in S_4\) on exponents \(0,1,2,3\), where \(\rho=b-\alpha'-\sigma-\tau\) is required to be another permutation of those exponents. This gives the displayed integer values and their sum (15). An independent expansion of the factors \((z_j-z_i)^3\) gives the same five contributions.

No two indices in \((0,6,8,10,12)\) sum to 15. Hence \(C_+\notin\omega\wedge\Lambda^3V\). Since that image is \(SL_2\)-stable and our component is irreducible, its intersection with the entire chosen component is zero. In particular, the smooth form \(C_5\) in (9) is not symplectically divisible. This is a \(q=5\) statement, not a uniform exclusion of other exterior factors.

## Remaining implication

The forms (9) are a uniform, explicit lower-component candidate. Their full carrier, the endpoint maps (10), and the corrected symmetry calculation (14) are proved for every odd \(q\ge3\). Their middle map (2) is unresolved. Injectivity in all degrees \(2\le k<q\) for this particular component is also not proved here; the endpoint result establishes only \(k=0,1\). Thus no new generic RC case follows.

The contributor derived the covariant, carrier criterion, endpoint-map argument, and finite-symmetry calculation; the author checked those proofs. The single coefficient (15) was obtained independently by factor expansion and determinant convolution. No parameter trial, matrix-rank scan, or certificate replay was used.
