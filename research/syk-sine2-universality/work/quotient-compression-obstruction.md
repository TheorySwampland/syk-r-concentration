# An actual obstruction to quotient definiteness

Research date: 2026-11-15. Status: an exact filtered rank certificate and an analytic completion prove the actual quartic counterexample below, pending independent review. The example has Hessian rank at least \(4000\). It does not refute the rank-zero/rank-one sufficient criterion or central-density finiteness.

## Result and precise scope

There is an actual \(N=26\) positive-parity quartic Hamiltonian \(H_*\) with a simple zero at a quartic-flat state \(\psi\), for which

\[
E/E_{\rm spin}\ne0,
\]

and no complete-annihilator compression is strictly positive or strictly negative definite on that quotient.

More precisely, there is a unit vector \(v\in E\), orthogonal to the entire Spin tangent space, such that

\[
\langle v,Kv\rangle=0
\qquad\text{for every }K\in\mathcal V_4.
\tag{1}
\]

Thus \([v][v]^T\) is a nonzero rank-one positive-semidefinite dual certificate annihilating the quotient compression space in [balanced critical averaging](balanced-critical-average.md). This disproves universal strict quotient definiteness at arbitrary actual simple critical zeros.

It does not show that every compression is either indefinite or identically zero: a nonzero semidefinite compression with a kernel is not excluded by a rank-one dual certificate. The proved statement is precisely the absence of a strictly definite compression.

## State and selected supports

Use the \(N=26\) extended-Golay-plus-pair stabilizer state from [stabilizer rank witness](stabilizer-rank-witness.md), with the same phase-aware stabilizer-frame convention. Its code contains no weight-four or weight-six word. Its only weight-two word is the final pair \(\{25,26\}\). Let \(\psi\) be the positive-parity prescribed stabilizer eigenstate.

Take the stabilizing octad \(S\), completion tetrad \(A\), and target tetrad \(C\) with hexadecimal support words

\[
S:\ \mathtt{0x1f25},
\qquad
A:\ \mathtt{0x125},
\qquad
C:\ \mathtt{0x27}.
\]

In one-based Majorana labels,

\[
\begin{aligned}
\operatorname{supp}S&=\{1,3,6,9,10,11,12,13\},\\
A&=\{1,3,6,9\},\\
C&=\{1,2,3,6\}.
\end{aligned}
\tag{2}
\]

Define

\[
\phi=Q_C\psi,\qquad v=i\phi.
\tag{3}
\]

Because \(|C\cap\operatorname{supp}S|=3\), the state \(\phi\) belongs to the negative \(S\) sector. Also

\[
A\triangle C=\{2,9\},
\qquad
\mathtt{0x125}\mathbin{\mathrm{xor}}\mathtt{0x27}
=\mathtt{0x102}.
\tag{4}
\]

These two-Majorana labels are distinct from the final parity pair.

## A filtered compressed rank certificate

Start with the genuine quartic annihilator generators

\[
K_{d,B}=Q_B(I-S_d),
\qquad |d|=8,\quad B\subset d,\quad |B|=4.
\]

Retain only those satisfying both

\[
|B\cap\operatorname{supp}S|\equiv0\pmod2,
\qquad
|d\cap C|\equiv0\pmod2.
\tag{5}
\]

The first condition makes the generator commute with \(S\). The second makes \(S_d\phi=\phi\), so every retained generator annihilates both \(\psi\) and \(\phi\).

The bounded script [quotient-compression-probe.py](quotient-compression-probe.py), adapted from the existing exact stabilizer-rank machinery, formed one integer combination of \(256\) such generators. It used \(487\) distinct nonzero quartic coefficients. On the positive total-parity, positive-\(S\) sector, the matrix has dimension \(2048\), an exactly zero first row and column, and

\[
\operatorname{rank}_{\mathbb F_{257}}H_0=2047.
\tag{6}
\]

The reduction sends \(i\) to \(16\), with \(16^2=-1\bmod257\). Thus the complementary Gaussian-integer minor is nonzero over \(\mathbb C\), proving that the compressed kernel is exactly the line through \(\psi\).

The rank computation took approximately \(1.33\) seconds. No full \(4096\times4096\) matrix or eigenvalue calculation was needed. The exact generator list, phases, coefficient vector, selected supports, and completion coefficients are saved in [quotient-compression-certificate.json](quotient-compression-certificate.json). The saved coefficient list is authoritative.

The executed command was

    uv run --with numpy --with python-flint python research/syk-sine2-universality/work/quotient-compression-probe.py --count 256 --output research/syk-sine2-universality/work/quotient-compression-certificate.json

The script also accepts a saved certificate for replay and enforces the \(2048\)-dimensional sector bound. No additional parameter search was performed after (6).

## Completion to a genuine simple zero

The coefficient \(\ell^1\)-norm of the certified \(H_0\) is

\[
L=2034.
\]

For the stabilizer phase in the certificate,

\[
Q_AS=-Q_{A'},
\qquad
A'=\{10,11,12,13\},
\qquad \operatorname{mask}(A')=\mathtt{0x1e00}.
\]

Set

\[
K_A=Q_A(I-S)=Q_A+Q_{A'},
\qquad
H_*=H_0+2035K_A.
\tag{7}
\]

On the positive \(S\) sector, \(K_A\) vanishes, so (6) is unchanged. On the negative sector, \(K_A=2Q_A\). The smallest singular value there is at least

\[
2(2035)-\|H_0\|
\ge4070-2034=2036.
\tag{8}
\]

Therefore \(H_*\) has exactly one zero on the full positive-parity Hilbert space, with eigenvector \(\psi\). All coefficients are real quartic coefficients of the actual model.

By (5), \(H_0\phi=0\). Since \(S\phi=-\phi\),

\[
H_*\phi=2(2035)Q_AQ_C\psi.
\tag{9}
\]

The product \(Q_AQ_C\) is a sign times the anti-Hermitian quadratic monomial \(\gamma_2\gamma_9\), by (4).

## Membership in the inverse-tangent radical

Let

\[
W=\{Q\psi:Q\in\mathcal V_4\}_{\mathbb R},
\qquad
R=(H_*|_{\psi^\perp})^{-1},
\qquad
E=RW\cap W^{\perp_{\mathbb R}}.
\]

First, \(v\) is complex-orthogonal to \(\psi\), since \(\psi\) has zero quartic expectations.

Second, \(v\in W^{\perp_{\mathbb R}}\). For a quartic \(Q_B\), if \(Q_C,Q_B\) commute then
\(\langle\psi,Q_CQ_B\psi\rangle\) is real, so its multiplication by \(-i\) has zero real part. If they anticommute, \(C\triangle B\) has weight two or six. The code has no weight-six word; a weight-two difference cannot be the final pair, because \(C\) is supported inside the first twenty-four indices and toggling the final pair would make a six-set rather than a quartic. In that case the stabilizer expectation is zero. Thus

\[
\operatorname{Re}\langle iQ_C\psi,Q_B\psi\rangle=0
\]

for every quartic \(B\).

Third, \(H_*v\in W\). The final-pair bilinear has a fixed eigenvalue on \(\psi\). Consequently multiplication of the quadratic vector
\(i\gamma_2\gamma_9\psi\)
by that stabilizer expresses it, up to a real sign, as the quartic vector

\[
Q_{\{2,9,25,26\}}\psi.
\]

Equation (9) therefore gives

\[
H_*v=\pm4070\,Q_{\{2,9,25,26\}}\psi\in W.
\tag{10}
\]

Since the zero is simple and \(v\perp\psi\), \(v=R(H_*v)\). Combining the three steps proves \(v\in E\).

This uses the full quartic tangent space, including the last-pair quartic in (10), even though the certified Hamiltonian itself acts only on the first twenty-four Majoranas.

## The class of \(v\) survives the Spin quotient

For every quadratic Spin generator \(X=\gamma_j\gamma_k\), the overlap
\(\langle Q_C\psi,X\psi\rangle\)
is a stabilizer expectation with support of size two, four, or six. The size-two possibility lies inside the first twenty-four coordinates and cannot be the final pair. All these expectations vanish.

Therefore

\[
\langle v,P_{\psi^\perp}X\psi\rangle=0
\quad\text{for every quadratic }X.
\tag{11}
\]

In particular, \(v\) is orthogonal to \(E_{\rm spin}\), has norm one, and represents a nonzero quotient class.

Finally, Pauli conjugation by \(Q_C\) sends every quartic to itself up to a sign. Thus \(v=iQ_C\psi\) is itself quartic-flat:

\[
\langle v,Q_Bv\rangle
=
\langle\psi,Q_CQ_BQ_C\psi\rangle
=
\pm\langle\psi,Q_B\psi\rangle=0.
\]

This proves (1). Hence the nonzero class \([v]\) supplies the promised rank-one positive-semidefinite dual obstruction for the complete annihilator, not merely the filtered subspace used to build \(H_*\).

## Interpretation

The construction shows that removing the forced Spin radical does not universally restore strict definiteness. A second flat state can lie in the inverse-tangent radical and survive the quotient.

The actual Hessian at this \(N=26\) witness has rank at least \(4000\), by the established Golay tangent-rank estimate. It is therefore already covered by the high-Hessian-rank local-density mechanism. This is not a rank-zero or rank-one counterexample, and it does not invalidate the sufficient criterion in [balanced critical averaging](balanced-critical-average.md).

The counterexample does establish that quotient positivity needs an additional hypothesis; it cannot be inferred from full quartic structure, a simple zero, quartic flatness, and removal of Spin directions alone. The block extension and its scope are summarized in [quotient positivity scope](quotient-positivity-scope.md).
