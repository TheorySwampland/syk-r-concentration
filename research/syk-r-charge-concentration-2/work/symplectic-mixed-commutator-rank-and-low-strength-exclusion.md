# Mixed commutator rank and low-strength radical exclusion

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform mixed-commutator rank theorem, an actual complete-intersection statement, and exclusions from the generic full moving radical, awaiting independent review. These results do not bound the dimension of the full radical.

The unit entry was reread in full. The argument uses no finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result. The numerical quantities appearing in the growth argument are evaluations of scalar dimension formulas.

## Statement

Let

\[
p=2m+1,\qquad m\ge2,\qquad h=3m+2,
\qquad \dim H=2h=6m+4,
\]

and let \(\omega\) be symplectic. Write

\[
L=\omega\wedge-,\quad X=\Lambda^pH,\quad
Y=\Lambda^{2m}H,\quad a_0=\omega^m,
\quad D=L^{m+1}|_X.
\]

Retain the actual operators and Schur form

\[
J_a=D^{-1}L L_a,
\qquad \Omega(u,v)=\int_H\omega^{m+1}uv,
\]

\[
S_\beta(a,b)=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\tag{1}
\]

The symbol filtration and quadratic sector are

\[
Y_r=L^{m-r}\Lambda^{2r}H,
\qquad
Y_1=\mathbb C a_0\oplus L^{m-1}Z,
\qquad Z=P_H^2.
\]

For \(\theta\in Z\), abbreviate \(\mathcal J_\theta=J_{L^{m-1}\theta}\). Put

\[
d=\dim Z=(3m+1)(6m+5),
\]

\[
\mathcal R_m=
\binom{2m-2}{m}
\left[
\binom{2m+4}{m-1}-\binom{2m+4}{m-3}
\right].
\tag{2}
\]

**Mixed rank theorem.** For every \(a\in Y\setminus Y_1\) and every nonzero \(\theta\in Z\),

\[
\boxed{
\operatorname{rank}[J_a,\mathcal J_\theta]
\ge2\mathcal R_m.
}
\tag{3}
\]

Consequently, for each fixed \(a\notin Y_1\), the actual mixed quadrics

\[
q_{a,\theta}(\beta)
=\frac12\Omega\bigl(\beta,[J_a,\mathcal J_\theta]\beta\bigr)
\qquad(\theta\in Z)
\tag{4}
\]

span a \(d\)-dimensional space whose common zero locus has codimension at least

\[
\boxed{c_m=\min(d,\mathcal R_m).}
\tag{5}
\]

For \(m\ge4\), one has \(c_m=d\), and any basis of (4) is a regular sequence. In terms of the generic full radical, the following conclusions hold for fixed \(\omega\):

* For every odd \(p\ge7\), \(\ker S_\beta\) contains no nonzero decomposable \(2m\)-form, and
    \[
    \ker S_\beta\cap Y_1=\mathbb C a_0.
    \tag{6}
    \]
* For every odd \(p\ge9\), \(\ker S_\beta\) contains no nonzero form of exterior border rank at most two.

Here exterior border rank at most two means a limit of sums of two decomposable \(2m\)-forms. The assertions concern the full radical because its equations include all the mixed scalar equations (4). No mixed vector equation \([J_a,\mathcal J_\theta]\beta=0\) is assumed.

## A highest-weight rank witness

Fix \(2\le r\le m\), choose a symplectic basis \(e_i,f_i\), and put

\[
\alpha_r=e_1\cdots e_{2r},
\qquad a_r=L^{m-r}\alpha_r,
\qquad \theta=e_1e_2.
\]

Let \(G=\{3,\ldots,2r\}\), and let \(W\) be the symplectic complement of the first \(2r\) planes. Thus

\[
\dim W=6m+4-4r.
\]

For each \(S\subset G\) with \(|S|=r\), consider the input subspace

\[
U_S=f_1f_2F_S P_W^k,
\qquad k=2m-r-1=p-r-2,
\qquad F_S=\prod_{i\in S}f_i.
\tag{7}
\]

The commutator restricted to \(U_S\) is equivariant for \(\operatorname{Sp}(W)\), and \(P_W^k\) is irreducible. The following coefficient calculation shows that this restriction is nonzero, and hence injective.

Choose the highest-weight input \(w=E_T\in P_W^k\), where \(T\) consists of \(k\) pair indices in \(W\), and put

\[
u=f_1f_2F_SE_T,
\qquad v=E_{G\setminus S}E_T.
\]

The singleton factor \(v\) has degree \(2m-3\). The unoccupied pair indices are

\[
A=\{1,2\}\cup S,
\qquad B=\{
\text{pair indices in }W\text{ outside }T
\},
\]

with

\[
|A|=r+2,
\qquad b:=|B|=m-r+3,
\qquad q:=m-r+1=b-2.
\]

Write \(z_i=e_if_i\) and \(Z_I=\prod_{i\in I}z_i\). Define the exterior sign \(\sigma\in\{1,-1\}\) by

\[
\alpha_r F_SE_T=\sigma e_1e_2vZ_S.
\]

Then

\[
\alpha_r u=-\sigma vZ_A,
\qquad
J_{a_r}u=-\sigma v y,
\]

where \(y\) is the unique squarefree degree-two solution on \(A\cup B\) of

\[
L^{m+1}y=L^qZ_A.
\tag{8}
\]

For a two-element set \(I\subset A\cup B\), its coefficient in \(y\) is

\[
[Z_I]y=
\begin{cases}
c_0=\dfrac{q!b(b-1)}{(m+3)!},&I\subset A,\\[4pt]
c_1=-\dfrac{q!r(b-1)}{(m+3)!},&|I\cap A|=|I\cap B|=1,\\[4pt]
c_2=\dfrac{q!r(r+1)}{(m+3)!},&I\subset B.
\end{cases}
\tag{9}
\]

This identity is checked uniformly by comparing degree-\((m+3)\) monomials according to whether their omitted two-element set has type \(AA\), \(AB\), or \(BB\). The first two coefficients of \(L^{m+1}y\) are zero, and the last is \(q!\), exactly as in \(L^qZ_A\). Lefschetz invertibility in (8) proves uniqueness. Thus (9) is a symbolic inverse calculation, not an instance enumeration.

Since \(u\) is primitive, the [quadratic operator formula](symplectic-quadratic-sector-minimal-corank.md) gives

\[
\mathcal J_\theta u
=\frac1{m+1}
\left[-(z_1+z_2)+\frac{L}{m+2}\right]F_SE_T.
\tag{10}
\]

Choose \(J\subset B\) with \(|J|=b-1=q+1\), and consider the target monomial

\[
M=e_1e_2vZ_SZ_J.
\]

In the first order of composition, multiplication by \(\alpha_r\) kills all terms of (10) except those using \(L_B\). Therefore

\[
[M]\bigl(DJ_{a_r}\mathcal J_\theta u\bigr)
=\frac{\sigma q!(b-1)}{(m+1)(m+2)}.
\tag{11}
\]

In the reverse order, multiplication by \(\theta\) kills the \(z_1,z_2\) terms of \(y\). The relevant coefficient of \(L^my\) is

\[
m!\left[
\binom r2c_0+r(b-1)c_1+\binom{b-1}{2}c_2
\right]
=-\frac{q!r(b-1)}{(m+1)(m+2)(m+3)}.
\]

The sign in \(J_{a_r}u=-\sigma vy\) consequently gives

\[
[M]\bigl(D\mathcal J_\theta J_{a_r}u\bigr)
=\frac{\sigma q!r(b-1)}{(m+1)(m+2)(m+3)}.
\tag{12}
\]

Subtracting (12) from (11), and using \(b=m+3-r\), proves

\[
\boxed{
[M]\bigl(D[J_{a_r},\mathcal J_\theta]u\bigr)
=\frac{\sigma q!b(b-1)}{(m+1)(m+2)(m+3)}\ne0.
}
\tag{13}
\]

Thus the commutator is injective on each copy (7).

## Independent block and adjoint block

The diagonal torus on the first \(2r\) symplectic planes gives the commutator weight

\[
\gamma=2\varepsilon_1+2\varepsilon_2+
\sum_{i\in G}\varepsilon_i.
\]

The input and output weights of the block (7) are

\[
\lambda_S=-\varepsilon_1-\varepsilon_2-
\sum_{i\in S}\varepsilon_i,
\qquad
\mu_S=\varepsilon_1+\varepsilon_2+
\sum_{i\in G\setminus S}\varepsilon_i.
\]

Distinct \(S\) give distinct output weight spaces. This already gives rank at least

\[
A_{m,r}:=
\binom{2r-2}{r}
\dim P^{2m-r-1}(\mathbb C^{6m+4-4r}).
\tag{14}
\]

There is a second disjoint set of blocks. The commutator is \(\Omega\)-skew-adjoint, and \(\Omega\) pairs opposite torus weight spaces nondegenerately. Thus each block from \(\lambda_S\) to \(\mu_S\) has an adjoint block of equal rank from \(-\mu_S\) to \(-\lambda_S\). The original output weights have \(r-2\) positive entries on \(G\), whereas the adjoint output weights have \(r\). They are disjoint. Consequently,

\[
\boxed{
\operatorname{rank}[J_{a_r},\mathcal J_\theta]
\ge2A_{m,r}.
}
\tag{15}
\]

For fixed \(m\), these bounds are minimized at \(r=m\). Indeed, decreasing \(r\) by one adds a symplectic four-space and raises the primitive degree in (14) by one. Primitive multiplication supplies an injection

\[
P^k(W)\otimes P^1(\mathbb C^4)
\hookrightarrow P^{k+1}(W\oplus\mathbb C^4).
\]

For \(r\ge3\),

\[
4\frac{\binom{2r-4}{r-1}}{\binom{2r-2}{r}}
=\frac{4r(r-2)}{(2r-2)(2r-3)}\ge1.
\]

Hence \(A_{m,r-1}\ge A_{m,r}\), and

\[
A_{m,r}\ge A_{m,m}=\mathcal R_m.
\tag{16}
\]

## General symbol by degeneration

Let \(a\in Y_r\setminus Y_{r-1}\) with \(r\ge2\), and let \(0\ne\theta\in Z\). The top primitive component of \(a\) lies in the irreducible representation \(L^{m-r}P_H^{2r}\). After applying one generic symplectic transformation, both that component and \(\theta\) have nonzero highest-weight coordinates.

Choose a regular positive cocharacter with strictly decreasing positive weights on \(e_1,\ldots,e_h\). The highest weight \(\varpi_{2r}\) strictly dominates every \(\varpi_{2s}\) with \(s<r\) under this cocharacter. After independent projective normalizations, the pair \((a,\theta)\) therefore degenerates to

\[
(L^{m-r}e_1\cdots e_{2r},e_1e_2).
\]

Equivariance sends the corresponding commutator along conjugation, up to a nonzero scalar. Its rank is constant before the limit and cannot increase at the limit. Equations (15)–(16) prove (3).

In particular, no higher symbol commutes with a nonzero primitive quadratic symbol. Together with the injective quadratic commutator map proved in the [quadratic-sector note](symplectic-quadratic-sector-minimal-corank.md), this gives the exact centralizer inside \(Y_1\):

\[
\{b\in Y_1:[J_a,J_b]=0\}=
\begin{cases}
\mathbb C a_0,&a\notin Y_1,\\
\operatorname{span}(a_0,a),&a\in Y_1\setminus\mathbb C a_0,\\
Y_1,&a\in\mathbb C a_0.
\end{cases}
\tag{17}
\]

## Height of the actual quadrics

The following elementary lemma turns a minimum matrix rank into a simultaneous scalar-equation bound.

**Lemma.** Let \(V\) be a \(k\)-dimensional space of quadratic forms on an \(N\)-dimensional vector space. Suppose every nonzero member has matrix rank at least \(r\). Then their common zero locus has codimension at least

\[
\min(k,\lceil r/2\rceil).
\tag{18}
\]

**Proof.** If an irreducible component has codimension \(c<k\), the gradients of the quadrics have rank at most \(c\) at its generic point. The incidence of a point of this component and a projective linear combination whose gradient vanishes has dimension at least

\[
N-c+(k-c-1)=N+k-2c-1.
\]

For each nonzero combination, the zero-gradient fiber has dimension at most \(N-r\). The same incidence therefore has dimension at most \(N-r+k-1\). Thus \(r\le2c\), proving (18). \(\square\)

For fixed \(a\notin Y_1\), the map \(\theta\mapsto[J_a,\mathcal J_\theta]\) is injective by (3). Multiplication by the invertible matrix of \(\Omega\) identifies these skew-adjoint commutators with the symmetric matrices of the quadrics (4), preserving rank. Their dimension is therefore \(d\), and every nonzero member has rank at least \(2\mathcal R_m\). The lemma proves (5).

The scalar dimension formulas give

\[
\mathcal R_3=176,
\qquad d_3=230,
\qquad
\mathcal R_4=3120,
\qquad d_4=377.
\]

For subsequent values, primitive multiplication by a symplectic two-space and the binomial ratio give

\[
\mathcal R_{m+1}
\ge
\frac{2(2m)(2m-1)}{(m+1)(m-1)}\mathcal R_m
>7\mathcal R_m
\qquad(m\ge3),
\]

whereas \(d_{m+1}<2d_m\). Hence \(\mathcal R_m\ge d_m\) for all \(m\ge4\). In that range, the ideal of the \(d\) mixed quadrics has height \(d\); the polynomial ring is Cohen–Macaulay, so any basis is a regular sequence.

## Small family in the full radical

Let \(\mathcal A\subset\mathbb P(Y)\) be a projective family of dimension less than \(c_m\), disjoint from \(\mathbb P(Y_1)\). For each \([a]\in\mathcal A\), the condition \(a\in\ker S_\beta\) implies all equations (4), so its coefficient locus has codimension at least \(c_m\). The incidence over \(\mathcal A\) has dimension strictly smaller than \(\dim X\). Its projection is closed because \(\mathcal A\) is projective. Thus a generic \(\beta\) has

\[
\mathbb P(\ker S_\beta)\cap\mathcal A=\varnothing.
\tag{19}
\]

This argument uses the original mixed scalar equations. It does not replace them by their vector-valued derivatives.

## Support of a Lefschetz multiple

To apply (19) to low border rank, one needs to keep that family away from \(Y_1\). The following support estimate does this.

**Support lemma.** Every nonzero \(a\in L\Lambda^{2m-2}H\) has

\[
\boxed{\dim\operatorname{supp}(a)\ge4m+6.}
\tag{20}
\]

Here the support is the smallest subspace \(U\subset H\) with \(a\in\Lambda^{2m}U\).

First, for any nonzero primitive \(\delta\in P_H^k\), with \(k<h\), the map

\[
H\longrightarrow P_H^{k+1},
\qquad v\longmapsto P_{k+1}(v\delta)
\]

has rank at least \(2h-k\), and hence kernel dimension at most \(k\). To see this, a nonempty closed symplectic rank locus in \(\mathbb P(P_H^k)\) degenerates to the highest-weight line \(\delta=e_1\cdots e_k\). At that line, precisely \(e_1,\ldots,e_k\) kill the primitive product. Every other basis vector has a nonzero image, and these images have distinct torus weights. For \(f_i\), \(i\le k\), primitive projection has a coefficient proportional to \(1-1/(h-k+1)\ne0\); vectors from the complementary planes already give primitive products. The case \(k=0\) is immediate.

Now write \(a=L^j\gamma\) with maximal \(j\ge1\), and put \(k=2m-2j\). The top primitive component \(\delta=P_k\gamma\) is nonzero. If \(U=\operatorname{supp}(a)\) and \(\xi\in U^{\mathrm{ann}}\subset H^*\), contraction gives

\[
0=\iota_\xi a
=L^{j-1}\bigl(j(\iota_\xi\omega)\gamma+L\iota_\xi\gamma\bigr).
\]

Lefschetz injection cancels \(L^{j-1}\). Modulo \(L\), this says

\[
P_{k+1}\bigl((\iota_\xi\omega)\delta\bigr)=0.
\]

The symplectic identification \(H^*\to H\) is injective, so the preceding primitive-symbol bound gives \(\dim U^{\mathrm{ann}}\le k\). Therefore

\[
\dim U\ge2h-k=6m+4-2m+2j\ge4m+6,
\]

proving (20).

Every sum of two decomposable \(2m\)-forms is supported on a subspace of dimension at most \(4m\). The same holds for its border closure: forms with support dimension at most \(4m\) constitute a closed subspace variety, the projective image of a projective bundle over \(\operatorname{Gr}(4m,H)\). Thus no nonzero form of exterior border rank at most two lies in \(L\Lambda^{2m-2}H\), and in particular none lies in \(Y_1\).

## Decomposable and border-rank-two exclusion

The projective decomposable family has dimension

\[
g_m=\dim\operatorname{Gr}(2m,H)=8m^2+8m.
\]

For \(m=3\), one has \(g_3=96<c_3=176\). For \(m\ge4\),

\[
g_m<d_m=c_m.
\]

The support lemma places the decomposable family outside \(Y_1\). Equation (19) therefore excludes every nonzero decomposable symbol from the generic full radical for all \(m\ge3\), or odd \(p\ge7\).

The second secant family has projective dimension at most \(2g_m+1\). For every \(m\ge4\),

\[
d_m-(2g_m+1)=2m^2+5m+4>0.
\]

The support lemma again supplies disjointness from \(Y_1\). Equation (19) excludes all its nonzero points from the generic full radical. This proves the exterior-border-rank-two exclusion for odd \(p\ge9\).

## Exact intersection with the quadratic sector

Fix \(0\ne\theta\in Z\), and now vary \(b\) over the full symbol space \(Y\). Equation (17), together with the quadratic-sector commutator theorem, shows

\[
\{b\in Y:[\mathcal J_\theta,J_b]=0\}
=\operatorname{span}(a_0,L^{m-1}\theta).
\tag{21}
\]

Consequently the full quadric space

\[
b\longmapsto
\frac12\Omega\bigl(\beta,[\mathcal J_\theta,J_b]\beta\bigr)
\]

has dimension \(\dim Y-2\). A nonzero member coming from \(b\notin Y_1\) has rank at least \(2\mathcal R_m\). If \(b\in Y_1\) and its class is not proportional to \(\theta\), its rank is at least

\[
R_p^{\mathrm{quad}}
=\binom{3p-5}{p-2}-\binom{3p-5}{p-4}
\]

by the [quadratic-sector theorem](symplectic-quadratic-sector-minimal-corank.md). For odd \(p\ge7\), that proof gives \(R_p^{\mathrm{quad}}>2d\): its initial dimension is \(3808>460\), and its growth factor is at least fourteen while \(d\) grows by less than two.

For \(m\ge4\), both rank bounds are therefore at least \(2d\). Select any \(d\)-dimensional subspace of this full quadric space. The height lemma shows that the coefficient locus on which \(L^{m-1}\theta\in\ker S_\beta\) has codimension at least \(d\). Letting \([\theta]\) vary in \(\mathbb P(Z)\) costs only \(d-1\) dimensions. Its incidence cannot dominate \(X\). Hence the generic full radical meets \(Y_1\) only in the forced line.

When \(p=7\), the same conclusion follows from the already proved restricted corank-one theorem: \(S_\beta|_{Y_1}\) has radical exactly \(\mathbb C a_0\). This establishes (6) for every odd \(p\ge7\).

## Remaining boundary

The new bounds retain the full moving radical and remove concrete symbol families from it. They also show that every fixed higher symbol imposes a complete intersection of mixed quadratic equations once \(p\ge9\). The dimension of the full higher-symbol parameter space is nevertheless much larger than the number \(d\) of quadratic-sector equations. A nontrivial radical may still move through symbols of higher exterior border rank and avoid \(Y_1\). No bound on its total dimension, and no endpoint corank bound, follows from this note.
