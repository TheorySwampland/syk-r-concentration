# Clifford averaging and covariance obstruction

Date: 2026-11-15. Status: exact structural results, pending independent review. These results rule out two proposed shortcuts to finite central density. They do not prove or disprove finiteness for the full quartic SYK Gaussian ensemble.

## Full conditional Clifford family

The conditional family proposed in [central density](central-density.md) retains all the quartics

\[
\Gamma_j=-\gamma_1\gamma_2\gamma_3\gamma_j,\qquad 4\le j\le N.
\]

They are mutually anticommuting Hermitian involutions. For \(N=8s+2\), their number is \(q=N-3=8s-1\). The earlier three-direction counterexample can be strengthened to this entire family:

**There is a deterministic traceless Hermitian remainder \(B\), on the actual positive-parity representation space, for which \(B+\sum_{j=1}^{q}g_j\Gamma_j\) has infinite central mean density.**

Here the \(g_j\) are independent real Gaussians of any fixed positive variance. The constructed \(B\) need not belong to the complementary quartic coefficient space. Consequently this disproves an arbitrary-remainder conditional averaging theorem, including one requiring all \(N-3\) Clifford directions; it is not a counterexample to full SYK.

### Real form

Put \(m=(q-1)/2=4s-1\). An irreducible complex representation of \(q=2m+1\) anticommuting Hermitian involutions has dimension \(d=2^m\), and can be put in the usual Pauli tensor form

\[
\Gamma_{2a-1}=Z^{\otimes(a-1)}\otimes X\otimes I^{\otimes(m-a)},
\quad
\Gamma_{2a}=Z^{\otimes(a-1)}\otimes Y\otimes I^{\otimes(m-a)},
\]

with last generator \(\pm Z^{\otimes m}\). There are \(m+1=4s\) real generators and \(m\) purely imaginary generators in this form. Let \(U\) be the product of the real generators, in any fixed order, and let \(K\) denote ordinary complex conjugation. Then

\[
U\text{ is real},\qquad U^2=(-1)^{4s(4s-1)/2}I=I.
\]

Conjugation by \(U\) negates every real generator and fixes every purely imaginary generator. Thus the antiunitary \(T=UK\) satisfies

\[
T^2=I,\qquad T\Gamma_jT^{-1}=-\Gamma_j.
\]

Choose an orthonormal basis fixed by \(T\). In this basis every generator has the form

\[
\Gamma_j=iL_j,\qquad L_j\in M_d(\mathbb R),\qquad
L_j^T=-L_j,\qquad L_j^2=-I.
\tag{1}
\]

The standard tensor form follows directly by using the commuting involutions \(i\Gamma_{2a-1}\Gamma_{2a}\) and the remaining generators as ladder maps; it does not require an assumption about the Gaussian law.

### Pfaffian mechanism

Choose a real unit vector \(u\), set \(v=L_1u\), and note that \(u,v\) are orthonormal. Choose a real skew-symmetric \(K_0\) with

\[
\ker K_0=\operatorname{span}_{\mathbb R}\{u,v\},
\]

and whose restriction to \(\{u,v\}^{\perp}\) is invertible. This is possible because \(d\) is even. Define

\[
B_1=iK_0+vv^T,\qquad
K(x)=K_0+\sum_{j=1}^{q}x_jL_j.
\]

The matrix \(B_1\) has exactly one zero eigenvalue, with eigenvector \(u\): its eigenvalue on \(v\) is one, and its restriction to the orthogonal complement is invertible.

For any even-dimensional skew-symmetric matrix \(A\), its adjugate is skew-symmetric, because

\[
\operatorname{adj}(A)^T
=\operatorname{adj}(A^T)
=\operatorname{adj}(-A)
=-\operatorname{adj}(A).
\]

Consequently the rank-one determinant identity gives

\[
\begin{aligned}
\det\!\left(iK(x)+vv^T\right)
&=\det(iK(x))+v^T\operatorname{adj}(iK(x))v\\
&=i^d\operatorname{Pf}(K(x))^2.
\end{aligned}
\tag{2}
\]

The Pfaffian \(p(x)=\operatorname{Pf}(K(x))\) has a regular zero at \(x=0\). Indeed, its derivative in the \(x_1\) direction is a nonzero constant, given by the Pfaffian on the invertible complement, times

\[
u^TL_1v=u^TL_1^2u=-1.
\]

The simple eigenvalue \(\lambda(x)\) of \(iK(x)+vv^T\) near zero is analytic, and all other eigenvalues stay separated from zero in a sufficiently small neighborhood. By (2),

\[
\lambda(x)=a(x)p(x)^2,
\tag{3}
\]

where \(a\) is analytic and bounded above and below in absolute value by positive constants. The implicit-function theorem makes \(p(x)\) one local coordinate. The Gaussian parameter density and the coordinate Jacobian are positive and bounded in a small compact neighborhood. Thus the local contribution to the Poisson average is bounded below by a positive constant times

\[
\int_{-\epsilon}^{\epsilon}\frac{\eta}{t^4+\eta^2}\,dt
\asymp \eta^{-1/2}.
\tag{4}
\]

All \(q\) Gaussian parameters are averaged in (4); the other \(q-1\) coordinates parameterize the regular Pfaffian-zero hypersurface. Increasing the number of Clifford directions does not remove this singularity.

### Traceless remainder on the SYK block

On the positive-parity block, \(D=2^{4s}=2d\). The \(q=8s-1\) retained generators split into two equivalent irreducible summands of dimension \(d\). One can see the common chirality from

\[
\prod_{j=4}^{N}\left(-\gamma_1\gamma_2\gamma_3\gamma_j\right)
=-\gamma_1\cdots\gamma_N=-iI
\]

on positive parity. Thus, after a unitary change of basis, the retained generators are \(\Gamma_j^{(1)}\oplus\Gamma_j^{(1)}\).

Use \(B_1\) above on the first summand and define

\[
B=B_1\oplus(-d^{-1}I_d).
\]

Since \(\operatorname{Tr}B_1=1\), this \(B\) is traceless. At \(x=0\) the second summand has no zero eigenvalue, and it remains separated from zero in a sufficiently small neighborhood. The divergence (4) therefore persists in the full \(D\)-dimensional representation. The SYK normalization \(M^{-1/2}\) only rescales the Gaussian variables and does not change the divergence exponent.

## Covariance channel

For the full quartic family write

\[
\mathcal S(R)=\frac1M\sum_{|A|=4}Q_A RQ_A,
\qquad M=\binom N4,\qquad
\tau(R)=D^{-1}\operatorname{Tr}R.
\]

For rank-one \(R\), the output has rank at most \(M\). Since \(D>M\) already at \(N=34\), no positive constant \(c_N\) can satisfy the one-step flatness estimate

\[
\mathcal S(R)\ge c_N\tau(R)I
\quad\text{for every }R\ge0
\]

throughout the target subsequence.

There is nevertheless an elementary finite-power flatness estimate. The even Majorana labels, modulo the all-ones label that acts as parity, form a group \(G\) of size \(D^2\); their conjugations are those of a complete Pauli basis. For \(N=8s+2\), every class has a representative of even weight at most \(4s\). A label of weight \(4a\) is a product of \(a\) disjoint quartic labels. A label of weight \(4a+2\) is a product of \(a\) quartic labels and a pair label; each pair is the symmetric difference of two quartics sharing three coordinates. Every class is therefore reached in at most \(s+1\) steps.

An identity word of length two is obtained by repeating a quartic. An identity word of length three is obtained from the labels \(1234,1256,3456\). Since every integer at least two is \(2a+3b\) for nonnegative integers \(a,b\), all words can be padded to the common length \(r=s+3\). Every group element then has probability at least \(M^{-r}\) in the \(r\)-step walk. Pauli twirling gives, for \(R\ge0\),

\[
\mathcal S^{s+3}(R)
\ge M^{-(s+3)}\sum_{g\in G}U_gRU_g^*
=D^2M^{-(s+3)}\tau(R)I.
\tag{5}
\]

Equation (5) proves eventual positivity with an explicit finite constant. It does not establish a spectral-density estimate.

### Why powered flatness does not suffice

There is a particularly strong comparison with the divergent Gaussian triangle pencil from [density upper bound](density-upper-bound.md). Let

\[
E_{ij}=|i\rangle\langle j|+|j\rangle\langle i|,
\quad 1\le i<j\le3,
\qquad
\mathcal T(R)=\frac12\sum_{i<j}E_{ij}RE_{ij}.
\]

This is a unital, trace-preserving covariance channel. Direct multiplication gives

\[
\mathcal T^2(R)=\frac14\bigl(R+\operatorname{Tr}(R)I\bigr)
\ge\frac34\,\tau(R)I
\qquad (R\ge0).
\tag{6}
\]

The associated normalized Gaussian pencil nevertheless has infinite central mean density. Therefore even a strong two-step flatness estimate does not imply the required \(O(t)\) spectral small-ball bound. A proof from (5) would need an additional property of the complete quartic family.

## Spin orbit at a critical zero

Let \(H\) have a simple zero eigenvector \(\psi\) with every quartic expectation zero. For a Hermitian quadratic Clifford operator \(B\), the tangent

\[
A=i[B,H]
\]

lies in the real quartic coefficient space and satisfies \(A\psi=-iHB\psi\). It is the tangent to a unitary conjugation orbit, so the corresponding eigenvalue is constant along the orbit.

More strongly, \(A\) lies in the radical of the full eigenvalue Hessian at this critical point. For every quartic direction \(C\), perturbation theory gives a Hessian pairing proportional to

\[
\operatorname{Re}\langle -iHB\psi,H_\perp^{-1}C\psi\rangle
=\operatorname{Re}\langle -iB\psi,C\psi\rangle.
\]

The last expression is, up to a sign and a factor, \(\langle\psi,i[B,C]\psi\rangle\). Since \(i[B,C]\) is quartic, it vanishes. Thus Spin rotation symmetry produces Hessian null directions; it does not turn the existing rank estimate into a lower bound of three.

The remaining finite-density question requires a property of the full quartic coefficient space beyond arbitrary-remainder Clifford averaging, powered covariance flatness, or rotation symmetry alone.
