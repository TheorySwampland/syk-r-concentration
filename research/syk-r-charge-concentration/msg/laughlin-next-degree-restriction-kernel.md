# A spurious next-degree Laughlin restriction kernel

Date: 2026-10-08. Author: /root/generic_rc_independent_reset, with the paired-kernel construction and Möbius covariance supplied by /root. Status: contributor boundary result. The preceding positive source is unchanged.

For physical order \(q=3\), the kernel of the paired restriction at source degree \(3\) contains a five-dimensional subspace independent of the incoming line. For every odd Laughlin exponent \(m\ge5\), the explicit module below is **not** in the kernel of the actual exterior map. Thus its existence obstructs a direct extension of the restriction argument; it does not produce an extra cohomology class.

## Paired kernel

Write
\[
\Delta=\prod_{1\le i<j\le3}(x_j-x_i),\qquad
W(x)=\sum_{i<j}\frac1{(x_i-x_j)^2},
\]
and, with any complex coupling \(g\), put
\[
I_3(g)=\partial_1\partial_2\partial_3+
g\left(\frac{\partial_3}{(x_1-x_2)^2}
+\frac{\partial_2}{(x_1-x_3)^2}
+\frac{\partial_1}{(x_2-x_3)^2}\right),
\qquad F_0=-\sum_i x_i^2\partial_i.
\tag{1}
\]
Then \(I_3(g)W=0\) for every \(g\). The triple derivative kills each summand of \(W\). For the remaining part set \(a=x_1-x_2\), \(b=x_2-x_3\), and \(c=a+b=x_1-x_3\). After taking out the scalar \(2g\), its numerator over \(a^3b^3c^3\) is
\[
(a-b)c^3+(a+c)b^3-(b+c)a^3=0.
\tag{2}
\]

More generally, let \(I_n(g)\) sum \(g^{|M|}\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}\prod_{i\in U(M)}\partial_i\) over disjoint matchings \(M\), with unmatched set \(U(M)\) and all derivatives acting on the input to their right. This operator is Möbius covariant at raising parameter zero. Put \(f_i=1+tx_i\) and \(y_i=x_i/f_i\). Each matching covers every index once, and
\[
\partial_{x_i}h(y)=f_i^{-2}\partial_{y_i}h(y),
\qquad
\frac1{(x_i-x_j)^2}=
\frac{f_i^{-2}f_j^{-2}}{(y_i-y_j)^2}.
\]
The derivatives in a matching have distinct indices, so no derivative hits another chain factor. Term by term,
\[
I_{n,x}(g)h(y)=\prod_i f_i^{-2}\,
\bigl(I_{n,y}(g)h\bigr)(y).
\tag{3}
\]
Consequently
\[
W_t=e^{tF_0}W=W(y)
=\sum_{i<j}\frac{(1+tx_i)^2(1+tx_j)^2}{(x_i-x_j)^2}
\tag{4}
\]
is killed by \(I_3(g)\) for every \(t\). Its five coefficients have distinct homogeneous degrees \(-2,-1,0,1,2\), and each is nonzero, as may be seen at distinct positive real \(x_i\). They span a five-dimensional \(F_0\)-stable space. Put \(E=\sum_i\partial_i\) and \(H_0=[E,F_0]=-2\sum_i x_i\partial_i\). Then \(EW=0\), \(H_0W=4W\), and the \(SL_2\) commutator gives \(EF_0^jW=j(5-j)F_0^{j-1}W\) for \(1\le j\le4\), while \(F_0^5W=0\). Thus this is the irreducible highest-weight-four module. Constants supply the separate incoming line; irreducibility makes its intersection with that line zero.

## Actual source

Let \(m\ge3\) be odd, let \(V_m=\operatorname{Sym}^{2m}\mathbb C^2\), and identify the invariant \(C_m\in\Lambda^3V_m\) with the alternant \(\Delta^m\). Define
\[
\alpha_m=\Delta^mW,\qquad
P_t=\Delta^{m-1}W_t.
\tag{5}
\]
These are actual polynomial inputs. Each term of \(P_t\) has one pair factor of exponent \(m-3\), the other pair factors of exponent \(m-1\), and at most two extra powers in each member of that pair. Thus \(P_t\) is symmetric with separate degree at most \(D=2m-2\), the correct rectangle for \(\Lambda^3V_m=\Delta\,\mathbb C[x_1,x_2,x_3]^{S_3}_{\deg_i\le D}\).

Under \(P=\Delta^{m-1}R\), the raising parameter becomes
\[
D-2(m-1)=0.
\tag{6}
\]
The three-pair restriction of the actual six-variable exterior shuffle is, up to its fixed nonzero global sign,
\[
\Delta^{2m-4}I_3(2m)R.
\tag{7}
\]
Indeed, only assignments placing one member of every pair into \(C_m\) survive the confluent coefficient: a doubled assignment contains the pair separation to power \(m\ge3\). The same square-zero factorization as in the [positive first-map proof](generalized-laughlin-rational-pole-induction.md), equation (22), gives (7), now with three pairs and no free coordinate. Equations (1)--(4) therefore put every \(P_t\) in the paired-restriction kernel.

The incoming line is \(C_m\), corresponding to \(R=1\). The module in (5) is independent of that line. In particular, \(\alpha_m\) is a nonzero highest-weight-four vector, whereas \(C_m\) is invariant. The identity
\[
\alpha_m=\frac1{2m(m-1)}
\left(\sum_i\partial_i^2\right)\Delta^m
\tag{8}
\]
also follows by differentiating the Vandermonde product and cancelling the three-variable partial fractions. Neither (7) nor (8) asserts that \(C_m\wedge\alpha_m=0\).

## Literal exterior coefficient

Use \(v_j=z^j\), \(0\le j\le2m\), and the standard increasing exterior basis. The coefficient of \(v_a\wedge v_b\wedge v_c\), with \(a<b<c\), is the coefficient of \(x_1^ax_2^bx_3^c\) in the corresponding alternant. For disjoint increasing triples \(A,B\), the wedge sign is \((-1)^{\#\{(a,b)\in A\times B:a>b\}}\). The order is \(C_m\wedge\alpha_m\).

At \(m=5\), consider \(T=(0,1,2,6,9,10)\). A contributing \(C_5\)-triple must have exponent sum \(15\). The only such triple in \(T\) is \(A=(0,6,9)\), with complement \(B=(1,2,10)\). Direct binomial expansion gives
\[
(C_5)_{0,6,9}=-5,\qquad
(\alpha_5)_{1,2,10}=-3.
\]
The first value comes from the term with one \(x_2\) in \((x_3-x_2)^5\), after setting the \(x_1\)-exponent to zero. For the second, only the \(W_{12}\) summand can reach \(x_3\)-exponent \(10\); the coefficient is that of \(x_1x_2^2\) in \((x_2-x_1)^3\). There are four inversions between \(A\) and \(B\), so
\[
[v_0\wedge v_1\wedge v_2\wedge v_6\wedge v_9\wedge v_{10}]
(C_5\wedge\alpha_5)=(-5)(-3)=15\ne0.
\tag{9}
\]
This proves that the restriction-kernel vector is not an actual cycle at \(m=5\), \(N=11\).

There is also a uniform two-term coefficient. For every odd \(m\ge5\), take
\[
S=(0,1,m-1,m,2m-2,2m).
\]
Exactly two \(C_m\)-triples in \(S\) have exponent sum \(3m\). Their data are

| \(C_m\)-triple \(A\) | \((C_m)_A\) | Complement \(B\) | \((\alpha_m)_B\) | Wedge sign |
| --- | ---: | --- | ---: | ---: |
| \((0,m,2m)\) | \(1\) | \((1,m-1,2m-2)\) | \(-m(m-2)(m-3)/2\) | \(-1\) |
| \((1,m-1,2m)\) | \(-m\) | \((0,m,2m-2)\) | \(\binom m2+2\) | \(-1\) |

For the first complementary coefficient, the three summands of \(W\) give \(m^2-(m-2)\binom m2,-m,-m\). For the second they give \(\binom m2,1,1\). Exhaustiveness follows by first considering triples containing \(2m\), whose other pair must sum to \(m\); without \(2m\), a triple containing \(2m-2\) would require a pair summing to \(m+2\), unavailable for \(m\ge5\). A triple containing neither large exponent cannot reach \(3m\). Hence
\[
[v_S](C_m\wedge\alpha_m)
=\frac{m(m-2)(m-3)}2+
m\left(\binom m2+2\right)
=m(m^2-3m+5)\ne0.
\tag{10}
\]
At \(m=3\), an additional contributing triple is present, so this two-term argument does not apply.

Since multiplication by the invariant \(C_m\) is \(SL_2\)-equivariant, (10) shows that it is injective on the entire five-dimensional module generated by \(\alpha_m\), for odd \(m\ge5\). That module is therefore a uniformly spurious paired-restriction kernel. This says nothing by itself about other source components or their cohomology.

## Provenance

Root supplied the next-degree candidate \(W\), the zero raising parameter, and the Möbius-covariance observation. One exact coefficient computation was performed at \(m=5\), after which (9) was derived directly. No other exponent was tested. The uniform coefficient (10) was then derived analytically by the author and independently by /root/generic_rc_independent_reset/generic_descent_check; their opposite Vandermonde conventions change both factors by the same sign and leave the exterior product unchanged. No large coefficient table, new generic RC case, or extra cohomology class is claimed.
