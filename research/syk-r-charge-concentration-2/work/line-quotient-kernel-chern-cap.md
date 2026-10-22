# A Chern-class cap for a line-quotient kernel

Date: 2026-10-22.

Status: a new uniform deduction under an explicit all-two-plane injection hypothesis. The proof gives a symplectic quotient bundle and proves positivity of all its even Chern classes in the required range for odd \(q\ge27\). It improves the elementary raw-kernel cap by \(3q-1\). This is a linear improvement in \(q\), not a small upper bound for the kernel growth and not a proof of RC. No independent review, finite coefficient instance, numerical rank calculation, or parameter enumeration was performed.

The unit [entry](../ENTRY.md) was reread in full. The coefficient-space motivation and the distinction between raw kernels and cohomology are recorded in the [base-gap note](base-gap-conormal-degree-obstruction.md).

## Result

Let \(q\ge27\) be odd, let \(U\) have dimension \(3q+1\), and suppose that \(\beta\in\Lambda^qU\) satisfies

\[
\beta\bmod S:\Lambda^{q-1}(U/S)
\longrightarrow\Lambda^{2q-1}(U/S)
\quad\text{is injective for every two-plane }S\subset U.
\tag{1}
\]

Put

\[
L=\binom{3q-1}{q-1}
=\binom{3q-1}{q}-\binom{3q-1}{q-1},
\qquad
k=\dim\operatorname{Ann}(\beta)^q.
\tag{2}
\]

For a line \(x\subset U\), define

\[
k_x=\dim\operatorname{Ann}(\beta\bmod x)^q,
\qquad
\rho_x=k_x-k.
\tag{3}
\]

Then every line satisfies

\[
\boxed{
k\le k_x\le L-3q+1,
\qquad
0\le\rho_x\le L-k-3q+1.
}
\tag{4}
\]

All dimensions here are raw kernel dimensions. In particular, the incoming coefficient line has not been subtracted from \(k\), \(k_x\), or \(L\).

The earlier elementary injection into a two-plane quotient gives only \(k_x\le L\). The gain in (4) is exactly \(3q-1\); its remaining upper bound is still exponentially large in \(q\).

## Bundle on the quotient projective space

Fix a line \(x\subset U\), and set

\[
W=U/x,\qquad \dim W=3q,\qquad \theta=\beta\bmod x,
\qquad K_\theta=\operatorname{Ann}(\theta)^q,
\qquad k_\theta=\dim K_\theta=k_x.
\]

Hypothesis (1) says that, for every line \(\ell\subset W\), the coefficient \(\gamma_\ell=\theta\bmod\ell\) on \(W/\ell\) is injective in degree \(q-1\). In particular, \(\theta\) itself is injective in degree \(q-1\): a nonzero degree-\((q-1)\) annihilator would retain a nonzero image on some line quotient and violate that assertion.

On \(P=\mathbb P(W)\), use the universal sequence

\[
0\longrightarrow\mathcal O_P(-1)
\longrightarrow W\otimes\mathcal O_P
\longrightarrow Q\longrightarrow0.
\tag{5}
\]

Thus \(Q\) has rank \(3q-1\). Write \(H=c_1(\mathcal O_P(1))\), so that

\[
A^*(P)=\mathbb Z[H]/(H^{3q}).
\tag{6}
\]

The coefficient \(\theta\) induces a bundle map

\[
\Lambda^qQ\xrightarrow{\ \theta\ }\Lambda^{2q}Q.
\tag{7}
\]

On a fiber, its transpose under top-wedge pairing is multiplication by \(\gamma_\ell\) from degree \(q-1\) to degree \(2q-1\), up to the fixed sign and determinant line. The assumed injection therefore makes (7) surjective on every fiber. Its kernel

\[
0\longrightarrow\mathcal K
\longrightarrow\Lambda^qQ
\longrightarrow\Lambda^{2q}Q
\longrightarrow0
\tag{8}
\]

is a vector bundle. The two right-hand ranks are \(2L\) and \(L\), so \(\operatorname{rank}\mathcal K=L\).

Projection supplies a map

\[
K_\theta\otimes\mathcal O_P\longrightarrow\mathcal K.
\tag{9}
\]

It is injective on every fiber. Indeed, a kernel vector would be a cycle \(\ell a\in K_\theta\) divisible by the line \(\ell\). Its coefficient \(a\bmod\ell\) would be a degree-\((q-1)\) annihilator of \(\gamma_\ell\), and is therefore zero. Consequently (9) is a subbundle, and

\[
\mathcal G=\mathcal K/(K_\theta\otimes\mathcal O_P)
\tag{10}
\]

is a vector bundle of rank \(L-k_\theta\), with

\[
c(\mathcal G)=c(\mathcal K)
=\frac{c(\Lambda^qQ)}{c(\Lambda^{2q}Q)}.
\tag{11}
\]

## Symplectic reduction

The quotient bundle in (10) has a natural nondegenerate alternating form valued in the fixed line \(\det W\). After choosing a volume form on \(W\), it is a symplectic bundle in the usual sense.

To see this intrinsically, define the alternating form

\[
B_\theta(a,b)=\operatorname{top}(\theta ab)
\quad\text{on }\Lambda^qW.
\tag{12}
\]

It is alternating because \(q\) is odd, and its radical is exactly \(K_\theta\). Hence

\[
\mathbb H_\theta=\Lambda^qW/K_\theta
\tag{13}
\]

is a symplectic vector space of dimension

\[
\binom{3q}{q}-k_\theta=3L-k_\theta.
\]

For a line \(\ell\subset W\), the space

\[
F_\ell=\ell\Lambda^{q-1}(W/\ell)\subset\Lambda^qW
\tag{14}
\]

is isotropic for (12). Its intersection with \(K_\theta\) is zero by the same lower-injection argument used for (9). Thus the bundle

\[
F=\mathcal O_P(-1)\otimes\Lambda^{q-1}Q
\tag{15}
\]

embeds as an isotropic rank-\(L\) subbundle of the constant symplectic bundle \(\mathbb H_\theta\otimes\mathcal O_P\).

Under the projection \(\Lambda^qW\to\Lambda^q(W/\ell)\), the orthogonal space \(F_\ell^\perp\) is the inverse image of \(\operatorname{Ann}(\gamma_\ell)^q\). This follows by pairing with every \(\ell a\) in (14): the resulting condition is exactly \(\gamma_\ell\bar b=0\). It follows that

\[
F^\perp/F\cong\mathcal G,
\tag{16}
\]

where the orthogonal is taken after passage to (13). This proves the asserted nondegeneracy and gives the parity constraint

\[
L-k_\theta\equiv0\pmod2.
\tag{17}
\]

The symplectic form is untwisted: its value line is the constant determinant line of \(W\), not \(\mathcal O_P(1)\).

## Chern polynomial

Put \(E_0=\Lambda^qQ\). The exterior-power sequence associated to (5), together with \(\det Q\cong\det W\otimes\mathcal O_P(1)\), gives in \(K^0(P)\)

\[
[\Lambda^{2q}Q]
=\binom{3q}{2q}[\mathcal O_P]-[E_0^*].
\tag{18}
\]

Fixed one-dimensional vector-space factors do not affect this identity or its Chern classes. Therefore

\[
[\mathcal K]=[E_0]+[E_0^*]-3L[\mathcal O_P],
\qquad
c(\mathcal K)=c(E_0)c(E_0^*).
\tag{19}
\]

The generating identity

\[
\lambda_z(Q)=\frac{(1+z)^{3q}}{1+z\mathcal O_P(-1)}
\]

gives

\[
[E_0]
=\sum_{i=0}^q(-1)^i\binom{3q}{q-i}[\mathcal O_P(-i)].
\tag{20}
\]

Combining (19) and (20), and writing

\[
A_i=\binom{3q}{q-i}\quad(1\le i\le q),
\]

yields the exact truncated product

\[
\boxed{
c(\mathcal G)=c(\mathcal K)
=\prod_{i=1}^q(1-i^2H^2)^{(-1)^iA_i}
\quad\text{in }\mathbb Z[H]/(H^{3q}).
}
\tag{21}
\]

Negative exponents are interpreted as formal power series and then truncated. In particular all odd Chern classes vanish. For later use, define real integers \(a_m\) by

\[
\prod_{i=1}^q(1-i^2t)^{(-1)^iA_i}
=\sum_{m\ge0}a_mt^m.
\tag{22}
\]

Then \(c_{2m}(\mathcal G)=a_mH^{2m}\) whenever \(2m\le3q-1\).

## Uniform positivity

For every integer \(q\ge27\), not only odd \(q\), the coefficients in (22) satisfy

\[
a_m>\frac{70}{71}\frac{b_1^m}{m!}>0
\qquad
\left(1\le m\le\left\lfloor\frac{3q-1}{2}\right\rfloor\right),
\tag{23}
\]

where

\[
b_j=\sum_{i=1}^q(-1)^{i+1}A_i i^{2j},
\qquad
\log\left(\sum_{m\ge0}a_mt^m\right)
=\sum_{j\ge1}\frac{b_j}{j}t^j.
\tag{24}
\]

Here is a direct analytic proof, with bounds uniform in both \(q\) and \(m\).

First,

\[
b_1
=\binom{3q-3}{q-1}-\binom{3q-3}{q-2}
=\frac{q}{q-1}\binom{3q-3}{q-2}>0.
\tag{25}
\]

For the first equality, multiply

\[
\sum_{i\ge1}(-1)^{i+1}i^2z^i
=\frac{z(1-z)}{(1+z)^3}
\]

by \((1+z)^{3q}\) and take the coefficient of \(z^q\). Also,

\[
\frac{b_1}{A_1}
=\frac{2q(2q+1)}{3(3q-1)(3q-2)}
>\frac4{27}.
\tag{26}
\]

Since \(A_{i+1}/A_i=(q-i)/(2q+i+1)<1/2\), this implies

\[
\sum_{i=1}^qA_i<2A_1<\frac{27}{2}b_1,
\qquad
|b_j|<\frac{27}{2}b_1q^{2j}.
\tag{27}
\]

The elementary product bound \(\binom Nk\ge(N/k)^k\) gives

\[
b_1>3^{q-2}\ge2187q^6
\qquad(q\ge27).
\tag{28}
\]

For the last comparison, the ratio \(3^{q-2}/q^6\) is increasing for real \(q\ge27\), since its logarithmic derivative is \(\log3-6/q>0\). At the lower endpoint it is exactly \(3^{25}/27^6=3^7=2187\). This calibrates a single uniform inequality; no coefficient instance or finite list of parameters is being tested.

Fix \(m\) in the range of (23), and put

\[
y=\frac{mq^2}{b_1}.
\]

Equations (28) and \(m<3q/2\) give \(0<y<1/(1458q^3)<1/2\). Consequently

\[
\begin{aligned}
S_m
&:=\sum_{j=2}^m\frac{|b_j|m^j}{j b_1^j}\\
&<\frac{27}{2}b_1\sum_{j=2}^{\infty}\frac{y^j}{j}\\
&\le\frac{27}{4}b_1\frac{y^2}{1-y}\\
&<\frac{27}{2}\frac{m^2q^4}{b_1}
<\frac{243}{8}\frac{q^6}{b_1}
<\frac1{72}.
\end{aligned}
\tag{29}
\]

For \(m=1\), take \(S_1=0\). Finally expand

\[
\sum_{m\ge0}a_mt^m
=\exp(b_1t)\exp\left(\sum_{j\ge2}\frac{b_j}{j}t^j\right).
\]

The first exponential alone contributes \(b_1^m/m!\) to \(a_m\). A nonconstant term from the second exponential is indexed by integers \(e_j\ge0\), \(j\ge2\), with \(d=\sum j e_j\le m\). Dividing its absolute contribution by \(b_1^m/m!\) and using \(m!/(m-d)!\le m^d\) bounds it by

\[
\prod_{j=2}^m
\frac1{e_j!}
\left(\frac{|b_j|m^j}{j b_1^j}\right)^{e_j}.
\]

Summing over all nonzero index tuples, including those with \(d>m\) to obtain an upper bound, proves

\[
\frac{|a_m-b_1^m/m!|}{b_1^m/m!}
\le e^{S_m}-1
<e^{1/72}-1
<\frac1{71}.
\tag{30}
\]

The last inequality follows from \(e^u<1/(1-u)\) for \(0<u<1\). This proves (23).

## Kernel cap and scope

Return to odd \(q\ge27\). Then \(3q-1\) is even, and (23) gives

\[
c_{3q-1}(\mathcal G)
=a_{(3q-1)/2}H^{3q-1}\ne0
\quad\text{on }\mathbb P(W).
\tag{31}
\]

A vector bundle of rank below \(3q-1\) has zero Chern class in that degree. Therefore

\[
L-k_\theta=\operatorname{rank}\mathcal G\ge3q-1.
\tag{32}
\]

This proves the upper bound for \(k_x=k_\theta\) in (4), uniformly in the original line \(x\). Projection \(\operatorname{Ann}(\beta)^q\to\operatorname{Ann}(\theta)^q\) is injective: a lost cycle would be divisible by \(x\) and would yield a degree-\((q-1)\) annihilator of \(\theta\), which was excluded above. Hence \(k\le k_x\), and subtracting \(k\) proves the stated bound for \(\rho_x\).

The bundle construction, symplectic reduction, product formula (21), and positive second Chern class (25) hold for every odd \(q\ge3\) under the same injection hypothesis. In that range they already give \(k_x\le L-2\). The full top-Chern cap (4) is asserted here only for \(q\ge27\), where the uniform positivity proof applies.

The result neither supplies the all-two-plane injection hypothesis nor proves that \(\rho_x\) is uniformly small. Its contribution is the exact symplectic bundle constraint and the resulting linear improvement to the raw-kernel cap. The base-gap codimension target and the full RC proposition remain unresolved.
