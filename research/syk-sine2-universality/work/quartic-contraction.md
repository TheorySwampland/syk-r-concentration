# Quartic contraction

Date: 2026-11-15. Status: exact algebraic derivation. The coefficient-matching operator has a dimension-independent norm bound. This note does not itself prove a density or microscopic universality statement.

## Convention

Use \(N=8k+2\geq18\), \(M=\binom N4\), and the normalized positive-block trace \(\tau\). For an increasing quartic set \(A\), let

\[
Q_A=-\prod_{a\in A}\gamma_a,\qquad
(\mathsf T_A)_{BC}=\tau(Q_AQ_BQ_C),\qquad
\mathsf T(J)=\sum_AJ_A\mathsf T_A.
\]

The coefficients \(J=(J_A)\) and \(x=(x_A)\) are arbitrary real vectors in \(\mathbb R^M\), with their usual Euclidean norms. A product of three quartic monomials has support at most twelve, less than \(N\). Hence the positive-block trace is nonzero exactly when \(A\triangle B\triangle C=\varnothing\). In that case every pair of supports intersects in two indices, all three monomials commute, and the trace is a real sign. The tensor is fully symmetric in \(A,B,C\).

The restriction \(N\geq18\) avoids volume-element aliases in the positive-block trace at \(N=10\). The purely exterior-algebra formula below does not have a dimension restriction; its identification with the displayed positive-block trace does.

## Pair flattening

Identify \(\mathbb R^M\) with \(\Lambda^4\mathbb R^N\), giving every increasing wedge basis vector norm one. Extend \(J_{ijkl}\) fully antisymmetrically from its increasing-index coefficients, with zero entries for repeated indices.

Let \(\Phi(J)\) be the real matrix on \(\Lambda^2\mathbb R^N\), in the orthonormal increasing-pair basis, defined by

\[
\Phi(J)_{(ij),(kl)}=J_{ijkl},
\qquad i<j,\quad k<l.
\tag{1}
\]

Swapping the two pairs is an even permutation, so \(\Phi(J)\) is symmetric. Each increasing quartic coefficient occurs in six matrix entries, one for each ordered partition into two increasing pairs. Thus

\[
\|\Phi(J)\|_{\mathrm F}^2=6\|J\|_2^2,\qquad
\Phi^*\Phi=6I.
\tag{2}
\]

Here \(\Phi^*\) is the adjoint for the Euclidean coefficient inner product and the Frobenius matrix inner product. Explicitly, for \(a<b<c<d\),

\[
\begin{aligned}
(\Phi^*B)_{abcd}
={}&B_{ab,cd}-B_{ac,bd}+B_{ad,bc}\\
&+B_{bc,ad}-B_{bd,ac}+B_{cd,ab}.
\end{aligned}
\tag{3}
\]

In particular, \(\|\Phi\|=\|\Phi^*\|=\sqrt6\).

## Exact coefficient contraction

With the stated sign convention,

\[
\boxed{\quad
\mathsf T(J)x=\Phi^*\bigl(\Phi(J)\Phi(x)\bigr).
\quad}
\tag{4}
\]

Although the matrix product need not be symmetric, the adjoint in (3) automatically retains its symmetric part. Thus the right side is unchanged by exchanging \(J,x\).

To prove (4), fix two quartic labels \(A,B\). An entry of the matrix product can contribute to an increasing quartic output \(C\) only through three pairwise disjoint increasing pairs \(p,r,q\) with

\[
A=p\cup r,\qquad B=r\cup q,\qquad C=p\cup q.
\]

This is precisely the condition \(|A\cap B|=2\), \(C=A\triangle B\). There is exactly one ordered matrix-product summand for this ordered pair of input labels. Write \(\varepsilon(p,r;A)\) for the sign of the permutation ordering the concatenated increasing pairs \(p,r\) into \(A\), and similarly for the other pairs. The coefficient contributed by (3) is

\[
\varepsilon(p,q;C)\varepsilon(p,r;A)\varepsilon(r,q;B).
\]

The same sign is obtained from Clifford multiplication. Put \(\gamma_p=\gamma_{p_1}\gamma_{p_2}\), and note \(\gamma_r^2=-I\). Then

\[
\begin{aligned}
Q_AQ_B
&=\varepsilon(p,r;A)\varepsilon(r,q;B)
\gamma_p\gamma_r\gamma_r\gamma_q\\
&=-\varepsilon(p,r;A)\varepsilon(r,q;B)\gamma_p\gamma_q\\
&=\varepsilon(p,r;A)\varepsilon(r,q;B)
\varepsilon(p,q;C)Q_C.
\end{aligned}
\]

Taking the normalized trace after multiplication by \(Q_C\) gives the coefficient in (4). Terms not satisfying this pair decomposition vanish on both sides.

If \(P_4=(1/6)\Phi^*\) denotes extraction of the orthogonally projected four-form coefficients from a pair matrix, (4) can equivalently be written as

\[
\mathsf T(J)x=6P_4\bigl(\Phi(J)\Phi(x)\bigr).
\]

The matrix orthogonal projection itself is \(\Phi P_4=(1/6)\Phi\Phi^*\).

## Dimension-independent operator bound

Equations (2) and (4) immediately imply the safe bound

\[
\|\mathsf T(J)x\|_2
\leq\sqrt6\|\Phi(J)\Phi(x)\|_{\mathrm F}
\leq6\sqrt6\,\|J\|_2\|x\|_2.
\tag{5}
\]

There is a sharper constant. For any real unit bivector \(v\in\Lambda^2\mathbb R^N\), the normalization in (1) gives exactly

\[
v^\top\Phi(J)v=\langle J,v\wedge v\rangle.
\tag{6}
\]

An orthogonal change of coordinates puts a real bivector into canonical form

\[
v=\sum_{\alpha=1}^r s_\alpha
e_{2\alpha-1}\wedge e_{2\alpha},
\qquad \sum_\alpha s_\alpha^2=1.
\]

The different four-form summands in its wedge square are orthogonal, so

\[
\|v\wedge v\|_2^2
=4\sum_{\alpha<\beta}s_\alpha^2s_\beta^2
=2\left(1-\sum_\alpha s_\alpha^4\right)
\leq2.
\tag{7}
\]

Because \(\Phi(J)\) is real symmetric, (6)–(7) imply

\[
\|\Phi(J)\|_{\mathrm{op}}\leq\sqrt2\,\|J\|_2.
\tag{8}
\]

Combining (2), (4), and (8),

\[
\boxed{\quad
\|\mathsf T(J)\|_{\mathrm{op}}\leq6\sqrt2\,\|J\|_2.
\quad}
\tag{9}
\]

This estimate is deterministic and dimension-independent. No probabilistic independence or typical-coefficient assumption is used.

## A rank consequence

The signed-matching identities in [quartic norm concentration](quartic-norm-concentration.md) give

\[
\operatorname{Tr}\mathsf T_A=0,\qquad
\operatorname{Tr}(\mathsf T_A\mathsf T_B)
=\ell\delta_{AB},\qquad
\ell=6\binom{N-4}{2}.
\]

For completeness, a nonzero entry of \(\mathsf T_A\) sends \(B\) to \(A\triangle B\), with \(|A\cap B|=2\). There are \(\ell\) such labels, each with coefficient of absolute value one. Two different shifts cannot return a label to itself, proving Hilbert–Schmidt orthogonality of the different matching matrices.

Consequently

\[
\operatorname{Tr}\mathsf T(J)=0,\qquad
\|\mathsf T(J)\|_{\mathrm F}^2=\ell\|J\|_2^2.
\]

For every nonzero \(J\), (9) yields

\[
\operatorname{rank}\mathsf T(J)
\geq\frac{\ell}{72}.
\tag{10}
\]

A uniform variant survives an arbitrary scalar shift. For real \(s\),

\[
\begin{aligned}
\|\mathsf T(J)-sI\|_{\mathrm F}^2
&=\ell\|J\|_2^2+Ms^2,\\
\|\mathsf T(J)-sI\|_{\mathrm{op}}
&\leq6\sqrt2\|J\|_2+|s|.
\end{aligned}
\]

Minimizing the resulting ratio over \(|s|/\|J\|_2\geq0\), or applying Cauchy–Schwarz to the denominator, gives

\[
\boxed{\quad
\operatorname{rank}\bigl(\mathsf T(J)-sI\bigr)
\geq \frac{\ell M}{\ell+72M}.
\quad}
\tag{11}
\]

If \(P\) projects onto any codimension-one subspace, the difference between a matrix \(A\) and \(PAP\) has rank at most two. Therefore the compression of \(\mathsf T(J)-sI\) to that subspace has rank at least the right side of (11) minus two. This is an algebraic input for a spherical Hessian analysis; any resulting integrability claim requires the separate geometric argument.

There is a sharper conclusion when \(J\) is itself an eigenvector of \(\mathsf T(J)\), as occurs in the critical-point equation \(\mathsf T(J)J=tJ\). Symmetry makes \(J^\perp\) invariant under every shifted matrix \(\mathsf T(J)-sI\). Its block decomposition along \(\mathbb RJ\oplus J^\perp\) loses at most one rank upon tangent restriction. In this case,

\[
\operatorname{rank}\left((\mathsf T(J)-sI)|_{J^\perp}\right)
\geq\left\lceil\frac{\ell M}{\ell+72M}\right\rceil-1.
\tag{12}
\]

In particular, (12) applies to the shift \(s=t/2\) in the angular derivative of the projected cubic gradient.
