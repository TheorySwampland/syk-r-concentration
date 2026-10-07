# Compatibility of matching channels

Date: 2026-10-08.

Status: complete analytic contributor result, submitted for root review. Independent contributor checks passed for the two-block representation argument, exceptional quintic identities, and the realizable cycle family. This note proves compatibility and limitation statements about actual chains in every coefficient degree. It does not prove a new RC case or an all-degree harmonic width gap. No rank trial or plethysm scan is used.

The unit entry and the current [matching-Laplacian source](matching-laplacian-coefficient-vanishing.md) were read. A bounded search of current and archived work for Gelfand, Tsetlin, Garland, and channel compatibility found no predecessor to the argument below; matches concerning auxiliary Fierz channels address a different object. This is a local duplication check, not a literature novelty claim.

## Result and notation

Throughout, \(q\ge5\) is odd, \(s\ge2q+1\), and \(n=qd+s\). Let \(C_{d-1}\) be the oriented matching-chain space. For a \((d-1)\)-block face \(\tau\), write

\[
i_\tau e_A=[A,\tau],
\qquad x_\tau=i_\tau^*v.
\]

The local ground set has \(s+q\) vertices. Denote its Johnson and disjointness operators by \(J\) and \(K\), and its orthogonal channel projections by \(P_j\), \(0\le j\le q\). Their eigenvalues are

\[
x_j=(q-j)(s-j)-j,
\qquad k_j=(-1)^j\binom{s-j}{q-j}.
\]

Set

\[
J_{\rm glob}=\sum_\tau i_\tau J i_\tau^*,
\quad
K_{\rm glob}=\sum_\tau i_\tau K i_\tau^*,
\quad
c_s=\binom sq.
\]

The preceding source proves

\[
\sum_\tau i_\tau i_\tau^*=dI,
\qquad
\Delta v=c_sv-K_{\rm glob}v\quad(\partial v=0).
\tag{1}
\]

Its local affine inequality is an equality precisely on the channels \(2,q\).

**Compatibility theorem.** Suppose \(d\ge2\) and every local vector \(x_\tau\) has channel support contained in \(\{2,q\}\). Then every \(x_\tau\) is pure channel \(q\). In particular, simultaneous equality in all local affine inequalities cannot have a positive channel-\(2\) component.

The theorem has no width hypothesis. Such pure-channel-\(q\) cycles actually exist for every \(d\); they have Laplacian eigenvalue \(c_s+d\) and are not harmonic.

A different realizable family has width \(s+1\), local channels \(q-1,q\), and

\[
J_{\rm glob}=s-q+1-(q-1)d,
\qquad K_{\rm glob}=s-q+1,
\qquad \Delta=c_s-(s-q+1)>0.
\tag{2}
\]

It rules out every estimate

\[
K_{\rm glob}\le aJ_{\rm glob}+BI,
\qquad a>0,
\tag{3}
\]

on all bounded-width cycles simultaneously for all \(d\), when \(a,B\) depend only on \(q,s\). This obstruction applies to estimates on all cycles. It does not rule out an estimate using harmonicity as an additional hypothesis.

## Two-block reduction

Fix an oriented \((d-2)\)-block face \(\rho\). On its remaining \(s+2q\) vertices, define

\[
f_\rho(A,B)=v([A,B,\rho])
\qquad(A\cap B=\varnothing).
\]

This is antisymmetric in \(A,B\). For each fixed \(B\), its row as a function of \(A\) is exactly the local vector for the face \([B,\rho]\), up to the harmless choice of face orientation. Thus it suffices to prove:

**Two-block lemma.** An antisymmetric function on ordered disjoint \(q\)-sets in \(s+2q\) vertices, whose every row uses only channels \(2,q\), has every row pure channel \(q\).

Every global local face occurs in some such reduction when \(d\ge2\). The lemma therefore proves the compatibility theorem. Channel \(0\) is absent under its hypothesis, so these functions and global chains are cycles automatically.

## The actual multiplicity space

Encode a pair \((A,B)\) by a three-color word, with colors \(1=A\), \(2=\text{free}\), \(3=B\). The weight is \((q,s,q)\). Schur–Weyl decomposition identifies the ordered-pair permutation module with

\[
\bigoplus_{\substack{\mu\vdash s+2q\\\ell(\mu)\le3}}
[\mu]\otimes L(\mu)_{(q,s,q)}.
\tag{4}
\]

Color interchange \(W=(1\ 3)\) swaps the two occupied blocks. Antisymmetric functions are exactly its \(-1\)-eigenspace. All row-channel projections act on the second factor in (4).

Put \(m=s+q\). A Gelfand–Tsetlin basis for this weight space has middle row \((m-j,j)\) and bottom entry \(q\). Its index interval is

\[
\ell_\mu=\max(\mu_3,m-\mu_1)
\le j\le
u_\mu=\min(q,\mu_2).
\tag{5}
\]

The remaining interlacing upper bound \(j\le m-\mu_2\) is redundant. Indeed a nonzero weight space here has \(\mu_1\ge s\), hence \(\mu_2\le2q\), while \(m-\mu_2\ge s-q\ge q+1\). The local channel label is exactly this \(j\), because the first two colors form the two-row representation \((m-j,j)\).

Use the standard matrix units \(E_{ab}\) of \(\mathfrak{gl}_3\). Define

\[
X=E_{21}E_{12}=J_{A,\mathrm{free}}+sI,
\qquad
Z=E_{23}E_{32}=J_{B,\mathrm{free}}+sI.
\tag{6}
\]

The order of these products matters: their diagonal word contribution is \(s\). On the basis vector \(e_j\),

\[
Xe_j=t_je_j,
\qquad
t_j=(s-j)(q-j+1),
\qquad Z=WXW.
\tag{7}
\]

In particular \(t_q=s-q\), not zero. If \(Wf=-f\) and \(f\) is supported on channels \(2,q\), then

\[
p(X)f=p(Z)f=0,
\qquad p(t)=(t-t_2)(t-t_q).
\tag{8}
\]

This uses conjugation and the antisymmetry of the actual vector; it does not assume that an exchange involution preserves coordinate support.

## Tridiagonal calculation

The needed generator formulas are [Molev, Theorem 2.3, equations (2.5)–(2.7)](https://www.maths.usyd.edu.au/u/pubs/publist/preprints/2002/molev-18.pdf), with \(l_{ki}=\lambda_{ki}-i+1\). Proposition 2.4 gives orthogonality. The formulas and normalization were checked in the primary text; the following specialization is derived directly from them.

Write \(z=m-j\). Applying \(E_{32}\) lowers one middle-row entry, and then \(E_{23}\) raises one. Thus \(Z\) is tridiagonal in \(j\). The coefficient of \(e_{j+1}\) in \(Ze_j\) is

\[
U_j=
\frac{(s-j)(\mu_1-j+1)(\mu_2-j)(j-\mu_3+1)}
{(m-2j+1)(m-2j)}.
\tag{9}
\]

For completeness, the path first lowers \(z\), with coefficient \((z-q)/(z-j+1)\), and then raises \(j\). The second factor is

\[
\frac{(\mu_1-j+1)(\mu_2-j)(j-\mu_3+1)}{z-j}.
\]

Their product is (9). Every factor is strictly positive whenever \(j,j+1\) are both allowed by (5). Since \(Z\) is self-adjoint for the compact-unitary inner product, the reverse adjacent coefficients are also nonzero. Positive normalization of the orthogonal basis gives a real symmetric tridiagonal matrix with positive adjacent entries. In particular it is irreducible, and no single coordinate vector is an eigenvector unless the whole interval is a singleton.

The diagonal entry, obtained by lowering and restoring the same middle-row entry, is

\[
\begin{aligned}
D_j={}&
\frac{(z-q)(\mu_1-z+1)(z-\mu_2)(z-\mu_3+1)}
{(z-j+1)(z-j)}\\
&+
\frac{(q-j+1)(\mu_1-j+2)(\mu_2-j+1)(j-\mu_3)}
{(z-j+1)(z-j+2)}.
\end{aligned}
\tag{10}
\]

All denominators used here are nonzero under \(s\ge2q+1\). The boundary zeros in the numerators account for impermissible intermediate patterns.

## Proof of the two-block lemma

Work in one multiplicity space in (4); an additional coefficient in \([\mu]\) does not affect the argument.

If channel \(2\) is absent, there is nothing to prove. If channel \(2\) is present but channel \(q\) is absent, a candidate is a single coordinate vector \(f=f_2e_2\). Because \(Wf=-f\), equation (7) makes it a common \(X,Z\)-eigenvector. Irreducibility from (9) excludes this unless the interval is the singleton \(\{2\}\). Formula (5) then forces

\[
\mu=(s+2q-4,2,2).
\]

Its \(GL_3\)-module is \(\det^2\otimes\operatorname{Sym}^{s+2q-6}\mathbb C^3\). The weight \((q,s,q)\) has one monomial, with equal exponents on colors \(1,3\). The determinant square and this monomial are both \(W\)-even. Hence it contains no antisymmetric vector.

If both channels occur, their interlacing conditions force precisely

\[
\mu=(s+q-a,q+a-b,b),
\qquad 0\le b\le a\le2.
\tag{11}
\]

Indeed \(\mu_1\ge m-2\), \(\mu_2\ge q\), and \(\mu_3\le2\), while the total size is \(m+q\). The interval (5) is now \(a,\ldots,q\), and write \(f=f_2e_2+f_qe_q\).

For \(q\ge7\), the coefficient at coordinate \(4\) in \(p(Z)f\) is

\[
Z_{4,3}Z_{3,2}f_2.
\]

The entry at \(q\) is at distance at least three and cannot contribute to a quadratic polynomial in a tridiagonal matrix. The displayed product is nonzero, so (8) forces \(f_2=0\). The remaining single coordinate \(f_qe_q\) cannot be a common \(X,Z\)-eigenvector on the nonsingleton interval. Thus it too vanishes in these mixed sectors.

It remains to handle \(q=5\).

* If \(a=0\), coordinate \(0\) of \(p(Z)f\) gives \(Z_{0,1}Z_{1,2}f_2=0\). This again kills \(f_2\), followed by \(f_5\).
* If \(a=1\), the two shapes are \((s+4,6,0)\) and \((s+4,5,1)\). Coordinate \(1\) gives

    \[
    Z_{1,2}(D_1+D_2-t_2-t_5)f_2=0.
    \]

    Substitution in (10) yields, respectively,

    \[
    D_1+D_2-t_2-t_5
    =-\frac{2(s^2+s-36)}{s+1},
    \qquad
    -\frac{2(s^2+s-18)}{s+1}.
    \]

    Both are nonzero for \(s\ge11\). These identities were independently derived from the generator formulas and checked by exact symbolic simplification. Hence \(f_2=f_5=0\).
* If \(a=2\), the interval is \(2,3,4,5\). The spectrum of \(Z\) is \(t_2>t_3>t_4>t_5\), because \(Z=WXW\). Therefore \(\ker p(Z)\) is the span of its largest- and smallest-eigenvalue vectors. A real symmetric irreducible tridiagonal matrix with positive adjacent entries has a strictly one-sign eigenvector at its largest eigenvalue; at its smallest eigenvalue the coordinates have strictly alternating signs. This follows by adding a scalar to apply Perron–Frobenius, and then conjugating \(-Z\) by the alternating-sign diagonal matrix. A nonzero linear combination of these two eigenvectors cannot vanish at two adjacent coordinates: the required coefficient ratios there have opposite signs. But \(f_2e_2+f_5e_5\) vanishes at coordinates \(3,4\). Thus (8) forces \(f=0\).

All sectors with a channel-\(2\) component have been excluded. This proves the two-block lemma and the all-degree compatibility theorem.

As a check on what survives at \(d=2\), a pure channel-\(q\) antisymmetric vector must have the singleton interval \(\{q\}\). Formula (5) gives the shapes \((s,2q-r,r)\), \(0\le r\le q\). Pieri for the two occupied blocks forces their intermediate shape \((2q-r,r)\), whose block-interchange sign is \((-1)^r\). Thus the surviving space is

\[
\bigoplus_{\substack{1\le r\le q\\r\text{ odd}}}
[s,2q-r,r],
\]

with one copy of each constituent. Its Laplacian eigenvalue is \(c_s+2\), in agreement with (1).

## Realizable cycles in every degree

Let \(V_d\) be the oriented perfect-\(q\)-matching representation on \(qd\) vertices. It contains a copy of \([\alpha]\), \(\alpha=(q^d)\). An explicit check avoids computing a plethysm: fill a rectangle of \(d\) rows and \(q\) columns by distinct vertices, orient its row matching, and alternate over its column group. The coefficient of the original oriented matching is \(d!\). The contributing column permutations must be the same row permutation \(\pi\) in every column, and their total sign, including the matching orientation, is \(\operatorname{sgn}(\pi)^{q+1}=1\). The column-alternated vector is therefore nonzero. It is the image of a rectangular polytabloid, proving the claimed Specht occurrence.

The full chain module is

\[
\operatorname{Ind}_{\mathfrak S_{qd}\times\mathfrak S_s}^{\mathfrak S_n}
(V_d\boxtimes\mathbf1).
\]

Fix this rectangular copy. Pieri supplies a nonzero simultaneous \((\mu,\alpha)\)-summand whenever \(\mu/\alpha\) is a horizontal \(s\)-strip. On it, the exact occupied-support identity in the preceding source gives

\[
J_{\rm glob}=\kappa(\mu)-\kappa(\alpha)-\binom s2,
\tag{12}
\]

where \(\kappa\) is the sum of box contents.

The local restriction \(i_\tau^*\) intertwines the symmetric group on the remaining \(s+q\) vertices. Every partition in the restriction of \([\mu]\) is contained in \(\mu\). Its local two-row channel \((s+q-j,j)\) must therefore have first row at most \(\mu_1\).

For

\[
\mu^{(0)}=(s,q^d),
\]

Pieri's added boxes occupy top-row columns \(q+1,\ldots,s\) and new-bottom-row columns \(1,\ldots,q\). Width \(s\) forces every local channel to be \(q\). Every vector in the chosen summand is a cycle, and

\[
J_{\rm glob}=-qd,
\qquad K_{\rm glob}=-d,
\qquad \Delta=c_s+d.
\tag{13}
\]

For the more informative family

\[
\mu^{(1)}=(s+1,q^{d-1},q-1),
\tag{14}
\]

the added boxes occupy top-row columns \(q+1,\ldots,s+1\) and new-bottom-row columns \(1,\ldots,q-1\). They form a horizontal strip of size \(s\), including when \(d=1\). Width \(s+1\) forces the local channels to lie in \(\{q-1,q\}\). The constant channel is absent, so every vector is again a cycle.

On these two channels, oddness of \(q\) gives the exact relation

\[
K=J+(q-1)I.
\]

The content of the strip is

\[
\kappa(\mu^{(1)})-\kappa(\alpha)
=\binom{s+1}{2}-(q-1)(d+1).
\]

Equations (1) and (12) now give precisely (2). For a unit vector in this summand, the total channel masses are

\[
\begin{aligned}
\sum_\tau\|P_{q-1}x_\tau\|^2
&=\frac{d+s-q+1}{s-q+2},\\
\sum_\tau\|P_qx_\tau\|^2
&=\frac{(s-q+1)(d-1)}{s-q+2}.
\end{aligned}
\tag{15}
\]

These follow by solving their sum \(d\) and their \(K\)-weighted sum \(s-q+1\). Thus an actual positive even-channel mass can grow linearly with \(d\) at bounded width. Both families are boundaries, since their positive Laplacian eigenvalue and cycle condition give \(v=\lambda^{-1}\partial\partial^*v\).

Applying (3) to (14) would require

\[
s-q+1\le a\bigl[s-q+1-(q-1)d\bigr]+B,
\]

which is false for sufficiently large \(d\). This proves the claimed no-go for degree-independent positive-slope Johnson estimates on all cycles, including cycles of width at most \(s+q\).

## Exact localization identity

More generally fix \(1\le k\le d\). For every oriented \((d-k)\)-block face \(\rho\), let \(L_\rho v\) be the \(k\)-block chain on the remaining \(qk+s\) vertices, with coefficient convention

\[
(L_\rho v)([A_1,\ldots,A_k])
=v([A_1,\ldots,A_k,\rho]).
\]

Let \(\Delta_k\) be the actual matching Laplacian on that local chain space. Direct coefficient counting gives the full-chain identities

\[
\sum_\rho L_\rho^*L_\rho=\binom dk I,
\tag{16}
\]

\[
\boxed{
\sum_\rho L_\rho^*\Delta_k L_\rho
=\binom{d-1}{k-1}\Delta_d
+\binom{d-1}{k}c_sI.
}
\tag{17}
\]

A diagonal term occurs \(\binom dk\) times and has local coefficient \(k+c_s\). A one-block replacement occurs \(\binom{d-1}{k-1}\) times. The identity

\[
\binom dk(k+c_s)
=\binom{d-1}{k-1}(d+c_s)+\binom{d-1}{k}c_s
\]

checks the remaining diagonal term. These are all coefficients of the true Laplacian, proving (17), including orientation signs. Thus the formula is stronger than a quadratic-form identity restricted to cycles.

If \(v\) is a cycle, each \(L_\rho v\) is a cycle: its boundary coefficients are the corresponding global boundary coefficients. It need not be coclosed. If \(v\) has width at most \(w\), so does each localization. Indeed \(L_\rho\) intertwines the symmetric group fixing the occupied support of \(\rho\), and every partition in the restriction of a Specht module \([\mu]\) has first row at most \(\mu_1\). No unproved width bound for a residual shape is being assumed.

For a nonzero harmonic \(v\), equations (16)–(17) give the exact average local Rayleigh quotient

\[
\frac{\sum_\rho\langle L_\rho v,\Delta_kL_\rho v\rangle}
{\sum_\rho\|L_\rho v\|^2}
=\left(1-\frac kd\right)c_s.
\tag{18}
\]

In particular the two-block localizations of a harmonic global vector usually are not harmonic: their average energy is \((1-2/d)c_s\).

Let \(\lambda_k(w)\) be the least local cycle Rayleigh quotient among widths at most \(w\). Equation (18) implies

\[
\lambda_k(w)\le\left(1-\frac kd\right)c_s
\]

whenever a global harmonic vector of that width exists. If a fixed local gap satisfies \(\lambda_k(w)<c_s\), this comparison alone supplies only the finite necessary bound

\[
d\ge\frac{kc_s}{c_s-\lambda_k(w)}.
\]

The realizable family (14), applied with \(d=k\), shows

\[
\lambda_k(w)\le c_s-(s-q+1)<c_s
\qquad(w\ge s+1).
\tag{19}
\]

Thus a fixed-link minimum-gap argument cannot reach the threshold \(c_s\) on the whole bounded-width cycle space. Equation (19) does not rule out using link size growing with \(d\), a more structured collection of local vectors, or additional harmonic equations.

## Remaining harmonic input

The two-block theorem excludes a positive \(j=2\) component only at exact simultaneous affine equality. It does not control the amount of departure from equality strongly enough to give an all-degree harmonic gap. Other even channels remain, and (15) shows that their mass need not stay bounded on actual cycles.

The explicit cycles above have \(K_{\rm glob}\)-eigenvalues \(-d\) or \(s-q+1\), whereas a harmonic cycle would require \(K_{\rm glob}v=c_sv\). They therefore neither produce a homology class nor refute the desired width exclusion. A forward argument still needs a quantitative restriction using that harmonic equation, together with overlapping-fiber compatibility and the target width. Neither local channel support alone, a fixed-link gap, nor a positive-slope Johnson estimate on all cycles supplies that missing premise.
