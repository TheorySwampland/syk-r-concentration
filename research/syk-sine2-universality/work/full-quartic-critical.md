# Critical zeros of the full quartic pencil

Research date: 2026-11-15. Status: two exact local/algebraic reductions and one targeted stabilizer calculation are established as research derivations, pending independent review. No all-\(N\) Wegner bound or microscopic count-moment estimate is proved.

The later [annihilator tests](annihilator-cubic-test.md) give cubic and rational-minor criteria for excluding the persistent product case below. An actual octad construction proves the exclusion for a simple critical pair commuting with an octad that stabilizes its eigenvector, without requiring a product state.

## A sharper rank-two criterion

Consider a real-analytic simple eigenvalue branch \(\lambda(J)\) of the full quartic pencil, with a critical zero at \(J^0\). Suppose its real Hessian has rank two and is indefinite. Analytic Morse splitting, followed by a linear change of the two nondegenerate coordinates, gives local coordinates in which

\[
\lambda(x,y,w)=xy+h(w),
\qquad
h(0)=0,\quad Dh(0)=D^2h(0)=0.
\tag{1}
\]

The coefficient Gaussian law becomes a smooth strictly positive density in these coordinates. On any sufficiently small compact coordinate box it is bounded above, and on a smaller box it is bounded below.

The local spectral density is bounded if \(h\) is not identically zero as an analytic germ. Thus indefinite Hessian rank two is not itself an obstruction to finite central density.

### Proof of bounded density when the residual varies

The pushforward of bounded two-dimensional density on a fixed box under \((x,y)\mapsto xy\) is bounded by

\[
C\left(1+\log_+\frac1{|s|}\right).
\tag{2}
\]

This follows directly by fixing \(x\ne0\), using \(y=s/x\), and integrating \(dx/|x|\) on the allowed interval.

If \(h\) is a nonconstant analytic germ, some directional derivative of finite order \(r\) is nonzero at the origin. Rotate the residual coordinates and shrink the box so that

\[
|\partial_{w_1}^{\,r}h(w)|\ge c>0.
\]

The one-dimensional derivative sublevel estimate, on every fixed slice in the other residual coordinates, implies

\[
\operatorname{vol}\{w:|h(w)-E|\le\epsilon\}
\le C\epsilon^{1/r},
\tag{3}
\]

uniformly in \(E\in\mathbb R\) and sufficiently small \(\epsilon>0\). Subtracting \(E\) does not change the derivative bound. The estimate can be proved by the elementary divided-difference/Rolle argument: a function with its \(r\)-th derivative bounded away from zero cannot remain in an interval of width \(2\epsilon\) on a set of length exceeding \(C_r(\epsilon/c)^{1/r}\).

Layer cake now yields a uniform bound

\[
\begin{aligned}
\int \log_+\frac1{|h(w)-E|}\,dw
&=\int_0^\infty
\operatorname{vol}\{|h(w)-E|<e^{-u}\}\,du\\
&\le C_0+C\int_{u_0}^{\infty}e^{-u/r}\,du<\infty.
\end{aligned}
\tag{4}
\]

Integrating (2) with \(s=E-h(w)\) proves a uniform local density bound. No independence of the transformed coordinates is required; boundedness of the joint density is enough.

### The genuinely divergent rank-two case

If \(h\equiv0\), a positive lower bound on the transformed coefficient density gives

\[
\operatorname{vol}\{(x,y,w):|xy|\le t\}
\asymp t\log(1/t)
\]

in a small box. This local contribution produces an infinite central Poisson boundary value.

Therefore, within the simple-zero indefinite-rank-two case, the obstruction is precisely an **exact product normal crossing that persists in all residual directions**. Equivalently, the local branch is analytically equivalent to \(xy\) with unused parameters. It is stronger than merely having an indefinite quadratic term at one critical point.

For the full quartic family, a proof that the residual \(h\) never vanishes identically at such a point would remove this case from the density problem. That full-quartic statement has not been proved. Rank-zero and rank-one simple critical points, and multiple zero eigenvalues, remain separate issues.

## Exact stabilizer annihilator

Let \(N=8k+2\), \(n=N/2\), and let \(C\subset\mathbb F_2^N\) be the even self-dual binary code of a pure positive-parity Majorana stabilizer state \(\psi\). Assume that \(C\) has no word of weight four, so that every quartic expectation of \(\psi\) vanishes.

For each \(c\in C\), choose the Hermitian stabilizer \(S_c\) with \(S_c\psi=\psi\), consistently so that the stabilizers form a group. Define

\[
C_8=\operatorname{span}_{\mathbb F_2}
\{c\in C:|c|=8\}.
\tag{5}
\]

The complete real quartic annihilator of \(\psi\) is

\[
\mathcal A_\psi
=
\operatorname{span}_{\mathbb R}
\left\{
Q_A(I-S_c):
c\in C,\ |c|=8,\ A\subset c,\ |A|=4
\right\}.
\tag{6}
\]

Each displayed operator is quartic: if \(B=c\setminus A\), then \(Q_AS_c\) is a signed \(Q_B\). Because \(A\) and \(B\) are disjoint, they commute.

### Why all real relations are included

Quartic error vectors \(Q_A\psi\) and \(Q_B\psi\) belong to the same complex stabilizer-syndrome line exactly when \(A\triangle B\in C\). Different syndrome lines are orthogonal. Within a line, the vectors differ by phases in \(\{\pm1,\pm i\}\).

A real linear relation splits into separate relations in the real and imaginary phase classes. Each such relation is generated by differences of two vectors with relative phase \(\pm1\). These pairs commute. For distinct quartic supports, the symmetric-difference weight is one of \(2,4,6,8\). Weights two and six correspond to an odd intersection and hence an imaginary relative phase. Weight four is excluded by hypothesis. Only weight eight remains.

Thus every real annihilator relation is a linear combination of the generators in (6). Conversely, every generator in (6) annihilates \(\psi\). This proves the equality.

The distinction between real and complex coefficients is essential. A weight-six stabilizer can identify two quartic errors up to a factor of \(i\); it does not yield a real-coefficient annihilator relation.

## A necessary condition for a simple zero

Because \(Q_A\) is invertible,

\[
\ker\bigl(Q_A(I-S_c)\bigr)=\ker(I-S_c).
\]

Taking the intersection over (6) shows that the common kernel of every quartic Hamiltonian annihilating \(\psi\), inside positive parity, is exactly the joint prescribed eigenspace of the weight-eight stabilizers and parity.

Let \(p\) be the all-ones parity word. Its dimension is

\[
\dim_{\mathbb C}
\bigcap_{H\in\mathcal A_\psi}\ker(H|_{\mathcal H_+})
=
2^{n-\dim(C_8+\operatorname{span}\{p\})}.
\tag{7}
\]

Since \(C\) is self-orthogonal, the map \(c\mapsto |c|/2\bmod2\) is linear on \(C\). Its kernel is the doubly-even subcode

\[
C_0=\{c\in C:|c|\equiv0\pmod4\}.
\]

The parity word has weight \(N\equiv2\pmod4\), so \(\dim C_0=n-1\) and \(p\notin C_0\). Since \(C_8\subset C_0\), equation (7) becomes

\[
\dim_{\mathbb C}\text{ common kernel}
=
2^{n-1-\dim C_8}.
\tag{8}
\]

Consequently a quartic Hamiltonian can have \(\psi\) as a simple zero eigenvector only if

\[
C_8=C_0.
\tag{9}
\]

If (9) fails, every annihilating quartic Hamiltonian has at least two zero eigenvectors in the selected parity block. If (9) holds, the common kernel is only the line through \(\psi\); this does not by itself imply that some individual annihilator has no additional zero eigenvalue.

This criterion concerns arbitrary quartic-flat stabilizer states, including codes that do not split into the blocks used in [the protected-family theorem](graded-stratum.md).

## One nonproduct counterexample screen

A targeted calculation tested whether the preceding necessary condition leaves a small-state candidate for a low-Hessian-rank counterexample. It used the nonproduct self-dual \([26,13,6]\) code with generator

\[
G=(I_{13}\mid D),
\]

where \(D\) is circulant with first row \(0010111110111\). This construction is given in [Buyuklieva, *New binary extremal self-dual codes with lengths 50 and 52*](https://www.math.bas.bg/serdica/1999/1999-185-190.pdf), page 189.

The exact integer calculation [nonproduct-critical-probe.py](nonproduct-critical-probe.py), run with uv on 2026-11-15, checks self-duality and obtains

\[
\begin{aligned}
W_C(z)={}&1+52z^6+390z^8+1313z^{10}+2340z^{12}\\
&+2340z^{14}+1313z^{16}+390z^{18}+52z^{20}+z^{26}.
\end{aligned}
\]

The weight-eight span has dimension \(12\), so (9) holds. However, the full quartic tangent map has real rank \(6643\), with an \(8307\)-dimensional annihilator. The existing inverse-form dimension bound therefore gives, at any simple zero with this eigenvector,

\[
\operatorname{rank}\operatorname{Hess}\lambda
\ge2(6643)-2(4096-1)=5096.
\]

This candidate cannot refute the proposed simple-critical Hessian bound. The tangent-rank calculation itself did not assert existence of a simple-zero annihilator. The later [exact annihilator certificate](stabilizer-rank-witness.md) supplies an integer witness, proves generic compressed and full corank one, and thereby makes this high-Hessian-rank stratum nonempty. The original script preserves the tangent calculation; repeating it at the same code supplies no additional evidence toward the asymptotic theorem.

## What is still missing

The refined rank-two result removes a stronger-than-necessary requirement from the local analysis. The stabilizer criterion removes candidate simple-zero states whose quartic annihilator necessarily has a larger common kernel. Neither controls every critical state of the full quartic pencil.

An all-\(N\) central-density proof still needs an actual quartic argument excluding or integrating the persistent product branch, lower-Hessian-rank branches, and multiple-zero strata. Moreover, an arbitrary finite constant depending on \(N\) would settle only finite central density; microscopic resolvent moment estimates require quantitative growth control beyond these local results.
