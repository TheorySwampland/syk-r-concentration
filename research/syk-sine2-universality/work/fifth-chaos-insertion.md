# Fifth scalar chaos and its insertion profile

Date: 2026-11-15. Status: exact Wick subtraction, a finite exact contraction count, a mesoscopic annealed profile, and a quantitative projection-overlap bound, pending independent review. The profile is not proved at microscopic resolution.

## Convention and exact subtraction

Take sufficiently large target sizes \(N=8k+2\ge26\), so that twenty Majorana-index slots cannot produce a parity-volume trace. Write
\[
M=\binom N4,\quad h=J/\sqrt M,\quad r=\|h\|^2,\quad
F_3=\tau H^3,\quad S_5=\tau H^5,
\]
\[
b_A=\tau(Q_AH^2),\quad k_A=\tau(Q_AH^4),\quad
\mathcal S(X)=M^{-1}\sum_AQ_AXQ_A.
\]
The quartic covariance eigenvalue is
\[
\mathcal S(H)=\kappa H,\qquad
\kappa=1-2\alpha,\qquad
\alpha=\frac{4\binom{N-4}{3}+4(N-4)}M=O(N^{-1}).
\]
Let \(\ell=6\binom{N-4}{2}\) and \(y=\mathbb E\|b\|^2=2\ell/M\).

The exact Gaussian chaos decomposition is
\[
\boxed{\qquad
k^{[2]}=3(1+\kappa)b,\qquad k^{[0]}=0,
\qquad C_G:=k-3(1+\kappa)b=k^{[4]}.
\qquad}
\tag{1}
\]
There are six possible one-pair contractions in \(H^4\). Three adjacent contractions give \(H^2\); the pairs in positions \((1,3),(2,4)\) give \(\kappa H^2\); and the outer pair gives \(\mathcal S(H^2)\), whose quartic projection is \(\kappa b\). The double contractions have zero quartic projection. This proves (1).

Equivalently,
\[
S_5^{[3]}=5(1+\kappa)F_3,\qquad
T_G:=S_5-5(1+\kappa)F_3=S_5^{[5]},\qquad
C_G=\frac{\sqrt M}{5}\nabla T_G.
\tag{2}
\]
In particular \(C_G\) is exactly orthogonal in Gaussian \(L^2\) to \(b\), not merely asymptotically orthogonal.

The homogeneous harmonic refinement supplied by the radial calculation is
\[
\beta=\frac{5(1+\kappa)}{1+6/M},\qquad
T_h=S_5-\beta rF_3,
\qquad
C_h=\frac{\sqrt M}{5}\nabla T_h
=k-\frac\beta5(2F_3h+3rb).
\tag{3}
\]
Indeed \(\Delta S_5=10(1+\kappa)F_3\) and \(\Delta(rF_3)=2(1+6/M)F_3\). Thus \(T_h\) is homogeneous harmonic of degree five, and \(C_h\) is homogeneous harmonic and pure Gaussian chaos of degree four. Its projected value is exactly \(Q_4C_h=Q_4k\).

## Exact leading norm count

Define the symmetric real trace kernel
\[
t_{A_0\ldots A_4}=\frac1{5!}\sum_{\pi\in S_5}
\tau(Q_{A_{\pi(0)}}\cdots Q_{A_{\pi(4)}}).
\]
Cyclicity makes it identical to symmetrization over the last four slots with the first fixed. Wick isometry gives
\[
\zeta_G:=\mathbb E\|C_G\|^2
=\frac{4!}{M^4}\sum_{A_0,\ldots,A_4}t_{A_0\ldots A_4}^2.
\tag{4}
\]
In a nonzero trace, every Majorana index appears an even number of times. The leading contribution has ten distinct indices, each appearing twice. It is represented by a loop-free four-regular multigraph on five labeled vertices. If its edge multiplicities are \(e_{ab}\), then assigning distinct physical indices to its edges has multiplicity
\((N)_{10}/\prod_{a<b}e_{ab}!\).

The magnitude of the symmetrized trace is determined by the odd-edge graph. Define
\[
s(G)=\frac1{5!}\sum_{\pi\in S_5}
(-1)^{\sum_{a<b}e_{ab}\,\mathbf1_{\{\pi^{-1}(a)>\pi^{-1}(b)\}}}.
\]
The unsymmetrized scalar Clifford product contributes a sign of modulus one, so its square drops out. The exact finite enumeration is:

| Graph type | \(s(G)\) | Number | \(\sum s(G)^2/\prod e_{ab}!\) |
| --- | ---: | ---: | ---: |
| Disconnected | \(1\) | 10 | \(5/96\) |
| Connected | \(-1/3\) | 30 | \(25/108\) |
| Connected | \(0\) | 46 | \(0\) |
| Connected | \(1/3\) | 60 | \(25/54\) |
| Connected | \(1\) | 12 | \(3/8\) |

The total is \(323/288\), the connected total is \(77/72\), and the disconnected total is \(5/96\). The 158 graphs are enumerated with exact integer and rational arithmetic by [fifth-chaos-graph.py](fifth-chaos-graph.py); run `uv run research/syk-sine2-universality/work/fifth-chaos-graph.py` from the repository root. The program recursively assigns the ten edge multiplicities subject to degree four at each vertex, and then sums all 120 permutation signs. No random numerical sampling is used.

All configurations with an index occurring four or more times use at most nine distinct indices, so their contribution is \(O(N^9/M^4)\). Therefore
\[
\boxed{\qquad
\zeta_G=\frac{323}{12}\frac{(N)_{10}}{M^4}
+O\!\left(\frac{N^9}{M^4}\right)
\sim8{,}930{,}304\,N^{-6}.
\qquad}
\tag{5}
\]
In contrast, the raw frame satisfies
\[
\mathbb E\|k\|^2=9(1+\kappa)^2y+\zeta_G,
\]
whose leading term is \(36y\sim5184N^{-2}\).

The angular components in
\[
T_G=T_h+\beta(r-1-6/M)F_3
\]
are orthogonal. Since \(\operatorname{Var}F_3=3y/M\), Gaussian radial moments give the exact norm subtraction
\[
\boxed{\qquad
\zeta_h:=\mathbb E\|C_h\|^2
=\zeta_G-\frac{30(1+\kappa)^2y}{M+6}.
\qquad}
\tag{6}
\]
The subtracted leading constant is \(414{,}720N^{-6}\), precisely the disconnected \((2+3)\)-vertex contribution in the table. Hence
\[
\boxed{\qquad
\zeta_h=\frac{77}{3}\frac{(N)_{10}}{M^4}
+O\!\left(\frac{N^9}{M^4}\right)
\sim8{,}515{,}584\,N^{-6}.
\qquad}
\tag{7}
\]

## Four integration-by-parts insertion

Write \(\mathbf C_G=\sum_A(C_G)_AQ_A\) and \(G_z=(H-z)^{-1}\), \(\eta=|\operatorname{Im}z|>0\). Four Gaussian integrations by parts give the exact formula
\[
\mathbb E\tau(\mathbf C_GG_z)
=\frac{24}{M^4}\sum_{A,B_1,\ldots,B_4}t_{AB_1\ldots B_4}
\mathbb E\tau(Q_AG_zQ_{B_1}G_zQ_{B_2}G_zQ_{B_3}G_zQ_{B_4}G_z).
\tag{8}
\]
Move the four quartic matrices to the left of all five resolvents, using ten commutations. The main term is
\[
\frac{24}{M^4}\sum t_{AB_1\ldots B_4}
\tau(Q_AQ_{B_1}\cdots Q_{B_4})\,\mathbb E\tau G_z^5
=\zeta_G\,\mathbb E\tau G_z^5.
\]
Here a nonzero symmetrized trace requires zero symmetric difference of the five labels, so the corresponding Clifford product is scalar. Symmetrization in the four input labels then replaces the unsymmetrized trace by \(t\) inside the sum.

Every commutation error contains six resolvents and one \([H,Q_B]\). This commutator is linear in the Gaussian coefficients and has nonzero summands only for the \(\alpha M\) labels anticommuting with \(Q_B\). Integrating that linear Gaussian coefficient by parts differentiates one of the six resolvents. The resulting bound for each error term is
\[
\left|\mathbb E\tau(\text{six resolvents and one }[H,Q_B])\right|
\le12\alpha\eta^{-7}.
\]
This uses the signed Gaussian expectation before taking absolute values; a direct Cauchy–Schwarz estimate would instead lose \(\sqrt\alpha\eta^{-6}\).

Every nonzero \(t\) is an integer multiple of \(1/24\), so \(|t|\le24t^2\). Summing the errors in (8) therefore proves
\[
\boxed{\qquad
\mathbb E\tau(\mathbf C_GG_z)
=\zeta_G\,\mathbb E\tau G_z^5
+O(\zeta_G\alpha\eta^{-7}).
\qquad}
\tag{9}
\]

The same statement holds for the harmonic field:
\[
\boxed{\qquad
\mathbb E\tau(\mathbf C_hG_z)
=\zeta_h\,\mathbb E\tau G_z^5
+O(\zeta_h\alpha\eta^{-7}).
\qquad}
\tag{10}
\]
For completeness, its symmetric kernel is
\[
p_{A_0\ldots A_4}=t_{A_0\ldots A_4}
-\frac\beta{10}\sum_{a<b}\mathbf1_{A_a=A_b}
\tau\!\left(\prod_{c\ne a,b}Q_{A_c}\right).
\tag{11}
\]
It is bounded uniformly and supported on zero symmetric difference. Thus its absolute coefficient sum is \(O(N^{10})\). Equations (5)–(7) make this \(O(M^4\zeta_h)\), which controls the commutation errors as above. The commuting main coefficient is the Gaussian inner product \(\mathbb E\langle C_h,C_G\rangle=\zeta_h\), by the orthogonal angular decomposition. This proves (10) without assuming a lower bound on individual nonzero entries of \(p\).

## Hermite-four central profile

Let \(m_G(z)=\int\rho_G(x)(x-z)^{-1}dx\), with \(\rho_G(x)=(2\pi)^{-1/2}e^{-x^2/2}\). The supplied local-law source proves
\(|\mathbb E\tau G_z-m_G(z)|\le C\alpha\eta^{-2}\) when \(\alpha\le c\eta^2\). Cauchy's estimate on a radius-\(\eta/2\) disk yields
\[
\mathbb E\tau G_z^5=\frac1{24}m_G^{(4)}(z)+O(\alpha\eta^{-6}).
\]
Consequently, for either \((\mathbf C,\zeta)=(\mathbf C_G,\zeta_G)\) or \((\mathbf C_h,\zeta_h)\), and \(0<\eta\le1\),
\[
\boxed{\qquad
\frac{\mathbb E\tau(\mathbf CG_z)}\zeta
=\frac1{24}m_G^{(4)}(z)+O(\alpha\eta^{-7}).
\qquad}
\tag{12}
\]
In particular, if \(\eta_N\downarrow0\) and \(\alpha_N\eta_N^{-7}\to0\), then at the center
\[
\boxed{\qquad
\frac1{\pi\zeta}\operatorname{Im}\mathbb E\tau[\mathbf C(H-i\eta_N)^{-1}]
\longrightarrow\frac{\rho_G^{(4)}(0)}{24}
=\frac{\rho_G(0)}8.
\qquad}
\tag{13}
\]
More generally the limiting mesoscopic profile is
\(\operatorname{He}_4(E)\rho_G(E)/24\), where \(\operatorname{He}_4(E)=E^4-6E^2+3\). A permitted power-law regulator is \(\eta_N=N^{-\delta}\) with \(0<\delta<1/7\). Neither (12) nor (13) permits exponentially microscopic height.

## Harmonic Hessian bound

The harmonic subtraction also gives the coefficient-space operator estimate
\[
\boxed{\qquad
\|\|D_JC_h\|_{\mathrm{op}}\|_{L^q}
\le C_qN^{-4}(\log N)^{3/2}
\qquad(q<\infty\text{ fixed}).
\qquad}
\tag{14}
\]
Here is a deterministic tensor bound proving the relevant scale. The cubic Gaussian matrix \(D_JC_h\) has symmetric five-index kernel \(4M^{-2}p_{AB CDE}\). Its only matrix flattening types, up to symmetry, are one index against four and two against three.

For the one-against-four flattening, a fixed quartic label admits \(O(N^6)\) compatible four-tuples, while a four-tuple determines the remaining label uniquely by symmetric difference. The Schur row/column bound gives norm \(O(N^3/M^2)=O(N^{-5})\).

For the two-against-three flattening, first take distinct row labels \(A,B\) with \(|A\cap B|=r\le3\). There are \(O(N^{2+r})\) compatible column triples per row and \(O(N^r)\) compatible row pairs per column. Their Schur bound is
\[
O(N^{1+r}/M^2)\le O(N^{-4}).
\]
These counts follow by fixing the symmetric difference \(A\triangle B\), of size \(8-2r\), and allocating the remaining even occurrences among the twelve column-index slots.

The diagonal row \(A=B\) would give the larger bound \(O(N^{-3})\) without harmonic subtraction. A compatible column triple \(C,D,E\) is a quartic triangle on six physical indices. If \(A\) is disjoint from those six indices, (11) reduces its coefficient to
\[
\left(1-\frac\beta{10}\right)\tau(Q_CQ_DQ_E),
\qquad
1-\frac\beta{10}=\frac{\alpha+6/M}{1+6/M}=O(N^{-1}).
\]
The unrestricted row and column counts are \(O(N^6)\) and \(O(N^4)\), so this coefficient improves the bound to \(O(N^{-4})\). If \(A\) intersects the triangle, the counts drop to \(O(N^5)\) and \(O(N^3)\), giving the same bound without coefficient cancellation. This controls all flattenings.

To pass to (14), decouple the cubic harmonic Gaussian polynomial using three independent Gaussian vectors. Conditional expectation on their normalized sum reproduces the coupled harmonic polynomial up to the fixed factor \(3^{-3/2}\), so Jensen gives a dimension-free decoupling constant. Apply the rectangular Gaussian-series operator-norm moment bound successively to the three independent Gaussian families. The square functions at each step are horizontal or vertical block matrices; after three steps their deterministic operators are precisely the flattenings just bounded. All block dimensions are at most a fixed power of \(M\). The three Gaussian-series factors therefore contribute \(O_q((\log M)^{3/2})\), proving (14).

## Projection overlap

Let \(\Pi=I-Q_4\) be the span projection onto the old raw fields \(h,b,c,d_{22},d_F\). The preceding estimate implies
\[
\boxed{\qquad
\|\Pi C_h\|_{L^2}\le CN^{-4}(\log N)^{3/2}.
\qquad}
\tag{15}
\]
First, Euler's identity gives \(C_h\cdot h=T_h=O_{L^2}(N^{-5})\). All other raw overlaps have mean zero because their Gaussian degrees differ from four. Gaussian Poincaré and the product rule, using (14) and the previous field derivative bounds, give
\[
\begin{aligned}
C_h\cdot b&=O_{L^2}(N^{-5}(\log N)^{3/2}),\\
C_h\cdot c,\ C_h\cdot d_{22},\ C_h\cdot d_F
&=O_{L^2}(N^{-6}(\log N)^{3/2}).
\end{aligned}
\]
The old field norms have deterministic scales \(1,N^{-1},N^{-2},N^{-2},N^{-2}\). On their well-conditioned normalized Gram event, the squared projection norm is bounded by a fixed constant times the sum of squared normalized overlaps. On the complement, use \(\|\Pi C_h\|\le\|C_h\|\), fixed-degree hypercontractivity, and the established \(e^{-cN^{4/3}}\) bad-set probability. This proves (15) without uncut inverse Gram moments. In particular,
\[
\mathbb E\|Q_4C_h\|^2=\zeta_h+O(N^{-8}(\log N)^3).
\tag{16}
\]
The same Jacobian estimate and Gaussian Poincaré give
\[
\operatorname{Var}(\|C_h\|^2)
\le4\mathbb E\|DC_h\|_{\mathrm{op}}^2\|C_h\|^2
=O(N^{-14}(\log N)^3).
\]
Writing \(Z_Q=\|Q_4C_h\|^2=\|C_h\|^2-\|\Pi C_h\|^2\), equations (7), (15), and this variance bound imply the quantitative concentration statement
\[
\boxed{\qquad
\left\|\frac{Z_Q}{\zeta_h}-1\right\|_{L^1}
\le C\left(N^{-1}(\log N)^{3/2}+N^{-2}(\log N)^3\right)
\longrightarrow0.
\qquad}
\tag{17}
\]

There is an exact useful qualification for transferring the profile. Both \(C_h\) and \(Q_4C_h\) have Gaussian chaos gap four, the latter by the complete equivariant-module lemma. Therefore \(\Pi C_h\) also has that gap, and
\[
\left|\mathbb E\langle\Pi C_h,q(z)\rangle_{\mathrm{bil}}\right|
\le CN^{-4}(\log N)^{3/2}\,
\|q_{\ge4}(z)\|_{L^2}.
\tag{18}
\]
The full resolvent-frame norm should not be substituted if a sharper high-chaos bound is available. This note establishes (18), but does not claim the projected mesoscopic or microscopic profile without the requisite quantitative bound on \(q_{\ge4}\).

For the fourth chaos alone, the proof of (8)–(10) also gives the vector estimate
\[
\left\|q^{[4]}(z)-\mathbb E\tau G_z^5\,C_G\right\|_{L^q(\ell^2)}
\le C_qN^{-3}\alpha\eta^{-7}.
\tag{19}
\]
Indeed its coefficient tensor is zero unless \(A\triangle B_1\triangle\cdots\triangle B_4=\varnothing\), by Clifford sign-character symmetry. On that support the per-index commutation error is \(O(\alpha\eta^{-7})\) before the factor \(M^{-2}\). There are \(O(N^{10})\) supported ordered tuples. Wick isometry gives the \(L^2\) bound in (19), and fixed-degree Gaussian hypercontractivity gives every fixed \(L^q\) bound. This argument uses scalarity only for the completely transported Clifford product; the intervening insertion matrices need not commute. The higher-chaos tail and complete projected profile are separate inputs, developed in central-fifth-mode.md.

## Source

* [One-body control](one-body-control.md): the old raw fields, their normalized Gram event, and derivative estimates.
* [Residual chaos gap](residual-chaos-gap.md): the actual equivariant-module gap used in (17).
* [Supplied local-law source](../input/arxiv-2608.03771v3/source/main.tex), Lemma `lem:expect`: the averaged Gaussian-profile estimate used in (12).
* [Fifth-chaos graph calculation](fifth-chaos-graph.py): exact finite enumeration underlying (5)–(7).

The new calculation is exact combinatorics and analytic estimation. No random numerical experiment was performed.
