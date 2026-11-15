# Coherent mobility remaining after five projections

Date: 2026-11-15. Status: an explicit actual-quartic independence witness and a polynomial lower bound for residual global mobility, pending independent review. The estimates prove that the five-direction subtraction does not reduce the entire diagonal mobility measure to an order-one measure. They do not locate the remaining mass at the spectral center, and therefore do not refute the local unitary contact criterion.

## Result

For sufficiently large target sizes \(N=8k+2\ge26\), let \(Q=Q_4\) remove the gradient span of

\[
r=\tau H^2,\qquad \tau H^3,\qquad
Y=\tau(P_4H^2)^2,\qquad F_{22},\qquad F.
\]

Let \(K^Q\) be the residual eigenvalue covariance and put \(S_5=\tau H^5\). There are positive constants \(c,c_0\), independent of \(N\), such that

\[
\boxed{\qquad
\mathbb P\left\{\|Q\nabla_J S_5\|^2\ge cM^{-17},\quad
\lambda_{\max}(K^Q)\ge cD M^{-17}\right\}\ge c_0.
\qquad}
\tag{1}
\]

The exponent is deliberately crude. Its significance is that it is fixed, while \(D\) grows exponentially. For the established fixed-fraction cutoff \(\chi\), equal to one except on an exponentially rare event,

\[
\boxed{\qquad
\mathbb E\operatorname{Tr}(\chi^2K^Q)
=\int_{\mathbb R}\kappa_\chi(E)\,dE
\ge cD M^{-17}.
\qquad}
\tag{2}
\]

Thus the total residual mobility-weighted mass diverges along the asymptotic sequence. In contrast, a globally unitary covariance \(a_ND^{-1}I\), with order-one \(a_N\), would have total mass of order one. No such global comparison is available after these five projections.

The lower bound concerns an additional direction detected by the fourth spectral-power vector. It supplies neither a sharp size for that direction nor a central profile. A large global residual mobility can coexist with a much smaller central mobility, and coherent contributions can also cancel in the complete signed loop hierarchy.

## Five-cycle quartic family

Take five disjoint Majorana pairs, with commuting Hermitian bilinears

\[
Z_j=-i\gamma_{2j-1}\gamma_{2j},\qquad j\in\mathbb Z/5\mathbb Z.
\]

Use the actual quartic family

\[
H(a)=\sum_{j=1}^5a_jZ_jZ_{j+1},\qquad a_j>0,
\quad x_j=a_j^2,\quad P=\prod_{j=1}^5a_j.
\tag{3}
\]

The signs agree with \(Q_A=-\gamma_{i_1}\gamma_{i_2}\gamma_{i_3}\gamma_{i_4}\) when the two Majorana pairs are placed in increasing order. All five quartics commute, and their product is the identity. Their only nonempty subset with product equal to the identity is the complete five-cycle. Consequently

\[
\tau H^3=0,\qquad
S_5=120P.
\tag{4}
\]

The restriction \(N\ge26\) is a convenient way to avoid any volume-element trace alias through degree five; all monomials used here are supported on ten Majoranas in any case.

Write \(s_j=x_{j-1}+x_{j+1}\) and

\[
R_2=\sum_jx_j,\qquad R_4=\sum_jx_j^2,
\qquad A_4=\sum_jx_jx_{j+1}.
\]

The three quartic invariants on this family are

\[
Y=4A_4,\qquad
F_{22}=6R_4+4A_4,\qquad
L_4:=\operatorname{Tr}L^2=4R_4+4A_4.
\tag{5}
\]

Here \(L_{ij}=\langle\iota_i h,\iota_jh\rangle\), as in the one-body note. Replacing \(F\) by \(L_4\) does not change the old gradient span, because \(F=L_4-16r^2/N\).

For (5), \(P_4H^2\) consists of the five chord quartics \(Z_jZ_{j+2}\), with coefficients \(2a_ja_{j+1}\). The principal pair block of \(\Phi(h)\) is the weighted five-cycle adjacency matrix. Its remaining nonzero blocks are the two signed two-by-two matchings associated with each edge quartic, giving the stated fourth trace. The one-body matrix is diagonal: each of the two Majoranas in pair \(j\) has diagonal entry \(x_{j-1}+x_j\). These observations prove all three formulas directly.

## The full five-gradient rank

It is necessary to check the full gradient span, rather than only restrictions of the scalar invariants to the five-cycle family. In the following calculation, gradients are taken in the full quartic coefficient variable \(h\), before the normalization \(h=J/\sqrt M\). Define the homogeneous raw fields

\[
b=P_4H^2,\quad
c_Y=\tfrac12\nabla_hY,\quad
d_{22}=\tfrac14\nabla_hF_{22},\quad
d_L=\tfrac12\nabla_hL_4.
\]

On the five-cycle family their only nonzero components lie on cycle edges or chords. For a chord from \(j\) to \(j+2\), put

\[
t_j=a_{j+2}a_{j+3}a_{j+4}=P/(a_ja_{j+1}).
\]

The components are

\[
\begin{array}{c|c|c}
\text{field}&\text{edge }j&\text{chord }(j,j+2)\\ \hline
h&a_j&0\\
b&0&2a_ja_{j+1}\\
c_Y&4a_js_j&8t_j\\
d_{22}&6a_jx_j+2a_js_j&2t_j\\
d_L&8a_jx_j+4a_js_j&0.
\end{array}
\tag{6}
\]

For the chord entries of \(c_Y\), the matching contraction has two ways to split the long three-edge path into one edge and a two-edge chord. The factor \(c_Y=2\mathsf T(h)b\) gives \(8t_j\). The corresponding principal-pair matrix entry of \(\Phi(h)^3\), together with its transpose, gives \(2t_j\) in \(d_{22}\). The diagonal one-body contraction gives no chord entry. No further quartic components occur: the pair matrices outside the principal five-pair block have disjoint matching supports, and the one-body matrix is diagonal.

The combinations

\[
c_Y-4d_{22},\qquad d_L
\]

are edge-supported and span the vectors \((a_jx_j)_j\) and \((a_js_j)_j\). A second combination is purely chord-supported:

\[
c_Y+4d_{22}-3d_L=(16t_j)_{\mathrm{chord}}.
\tag{7}
\]

Thus the old five-gradient span is exactly the direct sum of

\[
\operatorname{span}\{(a_j),(a_jx_j),(a_js_j)\}
\quad\text{on edges}
\]

and

\[
\operatorname{span}\{(a_ja_{j+1}),(t_j)\}
\quad\text{on chords},
\]

provided those displayed vectors have the stated ranks. The pure-chaos subtractions in \(c,d_{22},d_F\) only add multiples of \(h\); the preceding span is therefore the same span removed by \(Q_4\).

Choose \(x=(1,2,3,4,5)\). The edge vectors \(1,x,s\), with \(s=(7,4,6,8,5)\), have rank three; the determinant on their first three coordinates is five. The chord ratios are
\(t_j/(a_ja_{j+1})=P/(x_jx_{j+1})\), which are not constant. The full old span consequently has rank five at this actual quartic point.

## The sixth direction is independent

Equation (4) gives the edge components

\[
(\nabla_hS_5)_j=120P/a_j.
\]

After dividing each edge coordinate by \(a_j\), independence from the old edge span is the independence of \(1/x\) from \(1,x,s\). At the chosen point,

\[
\det\begin{pmatrix}
1&1&1&1\\
1&2&3&4\\
7&4&6&8\\
1&1/2&1/3&1/4
\end{pmatrix}=\frac5{12}\ne0.
\tag{8}
\]

The old chord-supported directions do not alter this conclusion. Taking four edge coordinates and two chord coordinates for which the two chord vectors are independent therefore supplies a nonzero six-by-six minor of

\[
\bigl(\nabla r,\nabla\tau H^3,\nabla Y,
\nabla F_{22},\nabla L_4,\nabla S_5\bigr).
\tag{9}
\]

This proves actual differential independence, not merely linear independence of invariant polynomial names. In particular, \(Q_4\nabla S_5\) is not identically zero.

## A uniform polynomial lower bound

Keep the six coefficient coordinates in the preceding nonzero minor, embedded in every larger target system. The scalar degrees in (9) are \(2,3,4,4,4,5\). In standard Gaussian \(J\)-coordinates, the minor has the form

\[
\Delta_N(J)=M^{-11}P_N(J),
\tag{10}
\]

where \(P_N\) is a nonzero homogeneous polynomial of degree sixteen. The unnormalized Clifford traces and pair/one-body contractions have integer coefficients. The nonzero restriction to the ten-Majorana witness therefore guarantees a nonzero integer monomial coefficient of \(P_N\), independently of \(N\). The top-degree Hermite projection retains that coefficient, so

\[
\mathbb E\Delta_N^2\ge M^{-22}.
\tag{11}
\]

Gaussian hypercontractivity for a polynomial of degree at most sixteen gives

\[
\mathbb E\Delta_N^4
\le3^{32}(\mathbb E\Delta_N^2)^2.
\]

Paley–Zygmund consequently yields a constant \(p_0>0\), independent of \(N\), such that

\[
\mathbb P\{\Delta_N^2\ge\tfrac12M^{-22}\}\ge p_0.
\tag{12}
\]

Let \(G_5\) be the Gram matrix of the first five gradients in (9). Their deterministic coefficient contraction bounds give

\[
\|\nabla_Jr\|\le C M^{-1/2}r^{1/2},\quad
\|\nabla_J\tau H^3\|\le C M^{-1/2}r,
\]

\[
\|\nabla_JY\|+\|\nabla_JF_{22}\|+\|\nabla_JL_4\|
\le C M^{-1/2}r^{3/2}.
\]

Hadamard's inequality therefore implies

\[
\det G_5\le C M^{-5}r^{12}.
\tag{13}
\]

The Gaussian radius satisfies \(\mathbb P(r>2)\le Ce^{-cM}\). On \(r\le2\), the six-gradient Gram determinant, which is at least \(\Delta_N^2\), also equals

\[
\det G_5\,\|Q_4\nabla_JS_5\|^2.
\]

Combining (12)–(13) gives

\[
\mathbb P\{\|Q_4\nabla_JS_5\|^2\ge cM^{-17}\}
\ge p_0/2
\tag{14}
\]

for all sufficiently large target sizes. The exponent seventeen is obtained from a single fixed minor and a coarse Gram upper bound; no sharp asymptotic normalization is claimed.

## Covariance and total mobility consequence

Let \(G\) be the coefficient-by-eigenvalue gradient matrix, whose columns are \(\nabla\lambda_i\). Then

\[
K^Q=G^\top QG,
\qquad
\nabla_JS_5=\frac5D G\lambda^4.
\]

Consequently the exact Rayleigh identity is

\[
\boxed{\qquad
\frac{(\lambda^4)^\top K^Q\lambda^4}{\|\lambda^4\|^2}
=\frac{D}{25\tau H^8}\|Q\nabla_JS_5\|^2.
\qquad}
\tag{15}
\]

The existing null directions \(1,\lambda,\lambda^2,\lambda^3\) can be subtracted from \(\lambda^4\), decreasing its denominator and leaving its numerator unchanged. Thus this is a genuinely additional covariance direction.

Wick expansion gives \(\mathbb E\tau H^8\le105\). Choose a sufficiently large fixed bound on \(\tau H^8\), so its exceptional probability is less than \(p_0/8\). Intersecting it with the event in (14) proves (1). The probability that \(\chi\ne1\) is exponentially small and therefore does not remove this constant-probability event. Since \(\operatorname{Tr}K^Q\ge\lambda_{\max}(K^Q)\), taking expectation proves (2).

## Interpretation and remaining step

This calculation gives a quantitative reason not to identify complete cubic-chaos subtraction with complete removal of coherent spectral noise. The residual already contains another spectral-moment direction with polynomially small coefficient gradient but exponentially amplified eigenvalue-space covariance. The proof does not rely on a numerical probe or an assumed eigenvector distribution.

The lower bound is global. It does not prove that \(\kappa_\chi(0)\) exceeds order one, identify a central translation profile, or preclude cancellation against a one-point drift in the complete loop hierarchy. A central conclusion would require a resolvent-weighted insertion profile for this new residual field, with its dependence on the earlier projections retained. The present theorem supplies a definite nonvanishing direction and scale bound for that task, rather than assuming it away.

The complementary [mobility-wedge Rice theorem](mobility-wedge-rice.md) bounds determinant-weighted factorial measures for several levels. Such determinants detect independent gradient directions, while the coherent direction proved here can correlate many levels. A determinant estimate alone cannot upper-bound its linear off-diagonal contact contribution.

## Source

* [Quartic contraction](quartic-contraction.md): pair flattening and the coefficient-matching bound used in (6) and (13).
* [One-body control](one-body-control.md): the exact old gradient span, its cutoff, and polynomial spectral null directions.
* [Pair-invariant control](pair-invariant-control.md): normalization of the pair and one-body invariants.
* [Weighted density circle](weighted-density-circle.md): definition of the mobility-weighted measure in (2).

The cycle witness, minor bound, and covariance lower bound are analytic derivations. No numerical run was performed.
