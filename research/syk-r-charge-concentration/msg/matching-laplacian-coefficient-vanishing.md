# Coefficient vanishing from the matching Laplacian

Date: 2026-10-08.

Status: complete analytic proof submitted for root review. Separate independent checks passed for the local spectral inequality and cutoff arithmetic, and for the actual operator, global representation bound, and Veronese transfer. This note extends a coefficient-degree vanishing interval; it proves no new RC parameter pair or all-degree width theorem. No rank trial or plethysm scan is used.

The full unit entry, input guide, fixed conjecture, accepted [Veronese bridge](../work/veronese-bridge.md), saturation note, and width progress and literature audit were read. The new estimate uses the genuine matching Laplacian; its [noncentrality](matching-laplacian-noncentrality.md) is consistent with the argument because an auxiliary Johnson operator, rather than the Laplacian itself, is bounded through class sums.

## Statement

Let \(q\ge3\) be odd and \(s\ge2q+1\). Define

\[
M=\binom{s-2}{q-2},\qquad
a=\frac{M+1}{(q-2)(s-1)},\qquad
b=qa-1.
\tag{1}
\]

Both \(a\) and \(b\) are positive. For \(d\ge1\), let \(\mathsf M_q(qd+s)\) be the matching complex of the complete \(q\)-uniform hypergraph on \(qd+s\) vertices.

**Theorem.** If an integer \(w\ge s\) satisfies

\[
\binom{s}{q}>as(w-s)+bd,
\tag{2}
\]

then \(\widetilde H_{d-1}(\mathsf M_q(qd+s);\mathbb C)\) contains no irreducible Specht constituent \([\mu]\) with \(\mu_1\le w\).

For the universal exterior cohomology \(\mathcal H_{d,p}\) in the accepted bridge, take \(N=s+p\). Then

\[
\boxed{
\binom{s}{q}>asp+bd
\quad\Longrightarrow\quad
\mathcal H_{d,p}=0.
}
\tag{3}
\]

The coefficient-degree-zero group also vanishes under \(s\ge2q+1\).

**Strict-lower-region corollary.** For every odd \(q\ge5\) and every pair of integers \(p\ge q\), \(N\ge2p+q+1\),

\[
\boxed{
\mathcal H_{d,p}=0
\qquad\text{for every }0\le d\le6p-7.
}
\tag{4}
\]

In particular, at the first boundary \(N=3q+1\), \(p=q\), the matching homology in (2) with \(s=2q+1\) has no constituent of width at most \(3q+1\) for \(0\le d\le6q-7\). This improves the previously recorded general interval \(d\le q+2\). For \(q=3\), the first-boundary spectral estimate gives \(d\le6\); the accepted all-dimensional cubic theorem is stronger.

## Actual local operator

Write \(n=qd+s\), and give the chain space \(C_{d-1}\) its orthonormal oriented-simplex basis. A bracket \([A_1,\ldots,A_d]\) orients the ordering of the disjoint \(q\)-blocks; vertices inside a block have no orientation. The boundary is

\[
\partial[A_1,\ldots,A_d]
=\sum_{i=1}^d(-1)^{i-1}[A_1,\ldots,\widehat{A_i},\ldots,A_d].
\]

Choose one orientation for each \((d-1)\)-block matching \(\tau\). The unoccupied ground set \(U_\tau\) has \(m=s+q\) vertices. Let \(L_\tau\) be the vector space with orthonormal basis the \(q\)-subsets of \(U_\tau\), and define the isometry

\[
i_\tau:L_\tau\longrightarrow C_{d-1},
\qquad e_B\longmapsto[B,\tau].
\]

On each \(L_\tau\), let \(U\) be the all-ones matrix, let \(K\) be the disjointness matrix, and let \(J\) be the single-vertex-exchange matrix:

\[
K_{AB}=\mathbf1_{A\cap B=\varnothing},
\qquad
J_{AB}=\mathbf1_{|A\cap B|=q-1}.
\]

Every \(d\)-matching lies in exactly \(d\) of the fibers, so

\[
\sum_\tau i_\tau i_\tau^*=dI.
\tag{5}
\]

The actual upper and lower Laplacians satisfy

\[
\partial^*\partial=\sum_\tau i_\tau U i_\tau^*,
\qquad
\partial\partial^*=\binom{s}{q}I-\sum_\tau i_\tau K i_\tau^*.
\tag{6}
\]

Indeed, the lower term deletes one block and then inserts any block disjoint from the surviving matching. Placing the new block into the deleted slot cancels the two orientation signs. The upper term has \(\binom{s}{q}\) diagonal cofaces and the opposite sign on a replacement disjoint from the removed block. These are exactly the two terms in (6), including their diagonal coefficients. Thus

\[
\Delta=\binom{s}{q}I+\sum_\tau i_\tau(U-K)i_\tau^*.
\tag{7}
\]

For a cycle \(v\), the coefficient of \(\partial v\) at \(\tau\) is the sum of the coordinates of \(i_\tau^*v\). Hence every local vector \(i_\tau^*v\) has mean zero, and

\[
\Delta v=\binom{s}{q}v-\sum_\tau i_\tau K i_\tau^*v
\qquad(\partial v=0).
\tag{8}
\]

No identification of \(\Delta\) with a group-algebra element is used.

## Local spectral inequality

The \(q\)-subset space on \(m=s+q\) vertices has orthogonal channels indexed by \(j=0,\ldots,q\), with simultaneous eigenvalues

\[
x_j=(q-j)(s-j)-j
\quad\text{for }J,
\qquad
k_j=(-1)^j\binom{s-j}{q-j}
\quad\text{for }K.
\tag{9}
\]

The channel \(j=0\) consists of constants. Here is an elementary derivation, including completeness. On functions on subsets, let \(D\) sum over one-element extensions and let \(R=D^*\) sum over one-element deletions. On the level of \(j\)-subsets,

\[
DR-RD=(m-2j)I.
\]

For \(j<m/2\), this makes \(R\) injective, because \(\|Rh\|^2=\|Dh\|^2+(m-2j)\|h\|^2\). Thus \(D\) onto the preceding level is surjective for \(j\le q\), and its kernel \(H_j\) has dimension \(\binom mj-\binom m{j-1}\). For \(h\in H_j\), define

\[
\Phi_jh(B)=\sum_{\substack{I\subseteq B\\|I|=j}}h(I).
\]

Up to a factorial, this is \(R^{q-j}h\), and it is nonzero when \(h\ne0\). For example, induction using the commutator gives

\[
DR^r h=r(m-2j-r+1)R^{r-1}h;
\]

all the displayed scalar factors are positive for \(1\le r\le q-j\), since \(s\ge q\).

Iterating the equation \(Dh=0\) shows that \(\sum_{I\supseteq T}h(I)=0\) whenever \(|T|<j\). Consequently inclusion-exclusion gives

\[
\sum_{I\subseteq B^c}h(I)=(-1)^j\sum_{I\subseteq B}h(I).
\]

Each \(j\)-subset of \(B^c\) lies in exactly \(\binom{s-j}{q-j}\) disjoint \(q\)-subsets, proving the \(K\)-eigenvalue in (9). For \(J\), the contributions of old \(j\)-subsets total \(s(q-j)\Phi_jh(B)\). Those using the inserted vertex total

\[
(q-j+1)
\sum_{\substack{I\subseteq B\\|I|=j-1}}
\sum_{u\notin B}h(I\cup\{u\})
=-j(q-j+1)\Phi_jh(B),
\]

again by \(Dh=0\). This proves the \(J\)-eigenvalue. These eigenvalues are distinct, since \(x_j-x_{j+1}=m-2j>0\). The images of the \(H_j\) are therefore orthogonal; their dimensions sum to \(\binom mq\), proving completeness. Mean zero removes exactly \(j=0\).

We claim that on this mean-zero space,

\[
\boxed{K\le aJ+bI,}
\tag{10}
\]

with \(a,b\) from (1). The line gives equality at \(j=2\) and \(j=q\). To check all other even \(j\), put

\[
t=s-q\ge q+1,
\qquad
\ell=q-j,
\qquad
f(\ell)=\frac{\binom{t+\ell}{\ell}+1}{\ell(t+\ell+1)}.
\]

Since \(x_j+q=\ell(t+\ell+1)\), the required inequality is \(f(\ell)\le f(q-2)=a\), for \(1\le\ell\le q-2\). In fact \(f\) is increasing throughout this interval. First, \(f(1)=1\), and

\[
f(2)\ge f(1)
\quad\Longleftrightarrow\quad t^2-t-8\ge0,
\]

which holds under the present hypotheses whenever this comparison is needed. For \(2\le\ell\le q-3\), set \(A=\binom{t+\ell}{\ell}\) and \(A'=\binom{t+\ell+1}{\ell+1}\). Since \(t\ge\ell+3\) and \(A\ge\ell+1\),

\[
A'-2A
=A\frac{t-\ell-1}{\ell+1}\ge2,
\qquad
\frac{A'+1}{A+1}>2.
\]

In contrast,

\[
\frac{(\ell+1)(t+\ell+2)}{\ell(t+\ell+1)}<2,
\]

because the difference after multiplying by the denominator is \((\ell-1)(t+\ell+1)-(\ell+1)>0\). Hence \(f(\ell+1)>f(\ell)\). When \(q=3\), the interval consists only of \(\ell=1\), and the same conclusion is immediate.

This also gives \(a\ge1\) and \(b\ge q-1>0\). For odd \(j<q\), the eigenvalue \(k_j\) is negative, while

\[
x_j\ge x_{q-1}=s-2q+2>0.
\]

Thus (10) holds there as well. At \(j=q\), it is the equality \(-1=-aq+b\). This completes the proof of (10).

## Global Johnson bound

Set

\[
J_{\mathrm{glob}}=\sum_\tau i_\tau J i_\tau^*.
\]

Let \(\Omega_n\) act by the sum of all transpositions in \(\mathfrak S_n\). Let \(\Omega_{\mathrm{occ}}\) act on each input matching by the sum of transpositions whose two vertices both lie in its occupied support. Then the exact identity is

\[
J_{\mathrm{glob}}
=\Omega_n-\Omega_{\mathrm{occ}}-\binom{s}{2}I.
\tag{11}
\]

Both sides sum exactly the exchanges of one occupied vertex with one free vertex. In particular, if \(T\) is the occupied-block exchange operator from the noncentrality note, then

\[
\Omega_{\mathrm{occ}}=T+d\binom q2 I.
\]

The genuine exchange contribution is included; it is not discarded or bounded without justification.

Let \(V_d\) be the oriented perfect-matching representation on \(qd\) vertices. Fixing occupied support gives

\[
C_{d-1}
\cong
\operatorname{Ind}_{\mathfrak S_{qd}\times\mathfrak S_s}^{\mathfrak S_n}
(V_d\boxtimes\mathbf1).
\]

Decompose \(V_d\) into irreducibles \([\alpha]\). The operator \(\Omega_{\mathrm{occ}}\) acts on the corresponding induced summand by the content sum

\[
\kappa(\alpha)=\sum_{(r,c)\in\alpha}(c-r).
\]

Pieri's rule says that any resulting \([\mu]\) has \(\mu/\alpha\) a horizontal strip of size \(s\). Thus (11) acts on this \((\mu,\alpha)\)-summand by

\[
\kappa(\mu)-\kappa(\alpha)-\binom s2.
\]

If \(\mu_1\le w\), the \(s\) strip boxes occupy distinct columns at most \(w\), and each content is at most its column minus one. Hence

\[
\kappa(\mu)-\kappa(\alpha)
\le\sum_{c=w-s+1}^{w}(c-1)
=sw-\frac{s(s+1)}2.
\]

It follows that, on the whole sum of chain isotypic components of width at most \(w\),

\[
\boxed{J_{\mathrm{glob}}\le s(w-s)I.}
\tag{12}
\]

This is an operator inequality on the actual chain space. It does not require \(J_{\mathrm{glob}}\) to preserve the cycle subspace.

## Harmonic and Veronese consequence

For a cycle \(v\) supported on widths at most \(w\), apply (10) to every mean-zero vector \(i_\tau^*v\), then use (5), (8), and (12):

\[
\begin{aligned}
\langle v,\Delta v\rangle
&\ge\binom{s}{q}\|v\|^2
-a\langle v,J_{\mathrm{glob}}v\rangle-bd\|v\|^2\\
&\ge\left[\binom{s}{q}-as(w-s)-bd\right]\|v\|^2.
\end{aligned}
\tag{13}
\]

Finite-dimensional simplicial homology is the harmonic subspace \(\ker\Delta\). The action and its orthogonal isotypic projections commute with \(\Delta\). Therefore strict positivity in (13) excludes every such homological constituent and proves (2).

To transfer the result, let \(V=\mathbb C^N\), \(S=\operatorname{Sym}((\Lambda^qV)^*)\), and let \(\mathcal C\in S_1\otimes\Lambda^qV\) be the universal form. The coefficient module is

\[
\mathcal H_{d,p}
=\frac{\ker(\mathcal C\wedge-:S_d\otimes\Lambda^pV
\to S_{d+1}\otimes\Lambda^{p+q}V)}
{\mathcal C\wedge(S_{d-1}\otimes\Lambda^{p-q}V)}.
\]

Writing \(s=N-p\), the accepted bridge identifies

\[
\mathcal H_{d,p}^*\otimes\det V
\cong
\bigoplus_{\mu_1\le N}
(\mathbf S_{\mu'}V)^{\oplus m_\mu(d,s,q)},
\]

where \(m_\mu(d,s,q)\) is the multiplicity in \(\widetilde H_{d-1}(\mathsf M_q(qd+s);\mathbb C)\). Taking \(w=N=s+p\) in (2) proves (3). The only evaluation cutoff is \(\mu_1\le N\); no bounded auxiliary dimension is imposed before transposition. Saturation is not needed for this sufficient coefficient-degree vanishing statement. For \(d=0\), the matching complex on \(s\ge q\) vertices is nonempty, so its reduced homology in degree \(-1\) is zero.

## Uniform cutoff below the central window

Fix odd \(q\ge5\), \(p\ge q\), and \(s=N-p\ge p+q+1\). Put

\[
d_0=6p-7,
\qquad
L=(q-2)(s-1),
\qquad
M=\binom{s-2}{q-2}.
\]

Since \(b>0\), it suffices to prove (3) at \(d=d_0\). Multiplying its margin by \(L>0\) gives

\[
L\left[\binom{s}{q}-asp-bd_0\right]
=M A(s)+B(s),
\tag{14}
\]

where

\[
\begin{aligned}
A(s)&=\frac{(q-2)s(s-1)^2}{q(q-1)}-sp-qd_0,\\
B(s)&=\bigl[(q-2)(s-1)-q\bigr]d_0-sp.
\end{aligned}
\]

For the smallest permitted \(s_0=p+q+1\), write \(u=p-q\in\mathbb Z_{\ge0}\). Direct expansion gives

\[
\begin{aligned}
q(q-1)A(s_0)
={}&2q^2(q-7)
+q(3q^2-12q-7)u\\
&+(5q^2-10q-2)u^2+(q-2)u^3,
\\[2mm]
B(s_0)
={}&2q(q-1)(6q-17)
+(18q^2-52q+13)u\\
&+(6q-13)u^2.
\end{aligned}
\tag{15}
\]

For \(q\ge7\), the first expression is nonnegative and the second is positive. For \(q=5\) and \(u\ge1\), the first becomes

\[
-100+40u+73u^2+3u^3\ge16>0,
\]

and the second remains positive. Thus \(M A(s_0)+B(s_0)>0\) except for the case \(q=p=5\), which will be checked separately.

The positivity propagates to every larger permitted integer \(s\). Indeed,

\[
\begin{aligned}
A'(s)&=\frac{(q-2)(s-1)(3s-1)}{q(q-1)}-p>0,\\
B'(s)&=(q-2)(6p-7)-p>0.
\end{aligned}
\tag{16}
\]

For the first inequality, \(s-1\ge q\) and \(3s-1>3p\), so the positive term exceeds \(3(q-2)p/(q-1)>p\). For the second, it is at least \(17p-21>0\), since \(q\ge5\). The binomial coefficient \(M\) is positive and increasing for integer \(s\). Once \(A(s_0)\ge0\), equations (15) and (16) therefore imply \(M A(s)+B(s)>0\) for all \(s\ge s_0\).

For the exceptional pair \(q=p=5\), the initial value is \(s_0=11\), and

\[
A(11)=-5,\qquad B(11)=520,\qquad M=84,
\qquad M A(11)+B(11)=100>0.
\]

At the next integer,

\[
A(12)=\frac{214}{5}>0,
\qquad B(12)=584>0.
\]

The preceding monotonicity argument now applies for every integer \(s\ge12\). This completes the strict positivity proof in all cases. Equation (3) proves (4) for \(1\le d\le d_0\), and the already checked degree-zero case includes \(d=0\).

The expansions in (15), derivative in (16), and exceptional values were also checked by exact symbolic simplification. No finite parameter enumeration is needed for their positivity.

## First-boundary specialization

Set \(s=2q+1\), \(p=q\), and now write \(M=\binom{2q-1}{q-2}\). Then

\[
a=\frac{M+1}{2q(q-2)},
\qquad
b=\frac{M+5-2q}{2(q-2)}>0.
\]

Using

\[
\binom{2q+1}{q}
=\frac{2(2q+1)}{q-1}M,
\]

condition (3) is exactly \(d<D(q)\), where

\[
D(q)=
\frac{(2q+1)\left[\dfrac{3q-7}{q-1}M-1\right]}
{M+5-2q}.
\tag{17}
\]

The strict-lower-region proof implies \(D(q)>6q-7\) for every odd \(q\ge5\). For example, the exact threshold at \(q=5\) is \(1837/79\), so the theorem includes \(d\le23\). This is direct arithmetic from (17), not a representation scan.

For \(q=3\), (1) gives \(a=1\), \(b=2\). With \(s=7\), \(p=3\), the margin in (13) is \(14-2d\), yielding \(d\le6\). Equality at \(d=7\) gives only semidefiniteness and is not a vanishing conclusion from this argument.

## Limitation

The positive intercept is unavoidable for a local affine estimate of this form. The two mean-zero channels \(j=2,q\) have eigenvalue pairs

\[
(x,M),\quad(-q,-1),
\qquad x=(q-2)(s-2)-2.
\]

Any affine majorant \(K\le\widetilde aJ+\widetilde bI\) must satisfy

\[
\widetilde b\ge\frac{qM-x}{x+q}
=b\ge\frac{2}{q-2}>0,
\]

by combining these two scalar inequalities with weights \(q/(x+q)\) and \(x/(x+q)\). The last bound follows from \(M\ge s-2\) and \(x+q=(q-2)(s-1)\). Thus (10) attains the smallest possible intercept, but the resulting \(bd\) term still limits this certificate at fixed \(q,s\). This local mixture need not be realizable by an actual matching-chain vector; it provides no homology class or counterexample.

In the strict lower region covered by (4), any nonzero homogeneous universal class must have coefficient degree at least \(6p-6\). A generic obstruction would require such a polynomial class after clearing denominators and taking homogeneous components. This is a lower bound on the degree of a possible obstruction, not a proof that no obstruction exists.

At the first boundary, the accepted bridge and saturation require all coefficient degrees, or the much larger single degree supplied by the Cramer-rule reduction. The interval (4) reaches neither requirement. It therefore advances the coefficient-degree obstruction threshold without establishing generic physical-degree exactness or full RC.
