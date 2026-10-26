# Higher symbol tests for the full moving radical

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform rank theorem for distinct symbol levels, a higher-test complete-intersection criterion, and an exact generic intersection with the higher test sector, awaiting independent review. The full radical dimension remains unresolved.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used. Scalar dimension formulas supply the explicit degree-four threshold.

## Statement

Let

\[
p=2m+1,\qquad h=3m+2,\qquad \dim H=6m+4,
\]

with symplectic form \(\omega\), and write

\[
L=\omega\wedge-,\quad X=\Lambda^pH,\quad
Y=\Lambda^{2m}H,\quad a_0=\omega^m,
\quad Y_s=L^{m-s}\Lambda^{2s}H.
\]

Use the actual operators

\[
D=L^{m+1}|_X,
\qquad J_a=D^{-1}L L_a,
\]

and the actual Schur family

\[
\Omega(u,v)=\int_H\omega^{m+1}uv,
\qquad
S_\beta(a,b)=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\tag{1}
\]

For \(1\le s<m\), define

\[
T_{m,s}=\dim(Y_s/\mathbb C a_0)
=\binom{6m+4}{2s}-1,
\]

\[
R_{m,s}=
\binom{2(m-s)}{m-s+1}
\left[
\binom{2m+4}{m-s}-\binom{2m+4}{m-s-2}
\right].
\tag{2}
\]

**Higher-test theorem.** For every \(a\notin Y_s\) and every \(b\in Y_s\setminus\mathbb C a_0\),

\[
\boxed{\operatorname{rank}[J_a,J_b]\ge2R_{m,s}.}
\tag{3}
\]

For each fixed \(a\notin Y_s\), its actual scalar equations against the entire test sector,

\[
S_\beta(a,b)=0\qquad(b\in Y_s),
\tag{4}
\]

have common-zero codimension at least

\[
\boxed{\min(T_{m,s},R_{m,s}).}
\tag{5}
\]

Whenever \(R_{m,s}\ge T_{m,s}\), a basis of these \(T_{m,s}\) quadrics is a regular sequence, and the generic full radical satisfies

\[
\boxed{\ker S_\beta\cap Y_s=\mathbb C a_0.}
\tag{6}
\]

For the degree-four test sector \(s=2\), the inequality holds for every \(m\ge6\). Thus, for every odd \(p\ge13\), equations (4) have complete-intersection height

\[
\binom{3p+1}{4}-1,
\]

and the generic full radical meets \(Y_2=\omega^{m-2}\Lambda^4H\) exactly in the forced line.

## A squarefree inverse formula

The coefficient calculation uses the following uniform identity. Work in the commutative squarefree algebra on \(N=e+2t\) pair variables \(z_i\), with \(L=\sum_i z_i\). Partition the indices into sets \(A,B\) of sizes

\[
|A|=e+t-q=\tau+t,
\qquad |B|=q+t,
\qquad \tau=e-q.
\]

For the parameters below, \(e>t\ge1\) and \(0\le q<e\). The unique degree-\(t\) solution of

\[
L^e y=L^qZ_A
\]

has, for every \(t\)-subset \(I\), coefficient

\[
\boxed{
[Z_I]y
=\frac{(-1)^j(\tau)_j(q+t-j)!}{(e+t)!},
\qquad j=|I\cap B|.
}
\tag{7}
\]

Here \((x)_j\) is the rising factorial.

To prove (7), identify degree-\((N-t)\) monomials with their complementary \(t\)-subsets. The matrix of \(L^e\) is \(e!K\), where \(K_{I,J}=\mathbf1_{I\cap J=\varnothing}\). Its inverse has entries \(g_{|I\cap J|}\), with

\[
g_j=\frac{(-1)^j e(e+j-1)!(t-j)!}{(e+t)!}.
\]

Indeed, for \(|I\cap J|=\rho\), the matrix product is

\[
\sum_j\binom{t-\rho}{j}\binom{e+\rho}{t-j}g_j.
\]

It equals one if \(\rho=t\). Otherwise, putting \(\ell=t-\rho\), it is the constant

\[
\frac{e(e+t-\ell)!}{(e+t)!}
\]

times

\[
\sum_{j=0}^{\ell}(-1)^j\binom\ell j
(e-\ell+j+1)_{\ell-1}=0,
\]

an \(\ell\)-th finite difference of a polynomial of degree \(\ell-1\).

The complementary coordinates of \(L^qZ_A\) are \(q!\) on the \(t\)-subsets of \(B\), and zero elsewhere. Summing the inverse entries gives (7). The simplification is the binomial convolution

\[
\sum_{\ell}(-1)^\ell\binom j\ell
\frac{(e)_\ell}{(q-j+\ell)!}
=\frac{j!}{q!}\sum_\ell
\binom{-e}{\ell}\binom q{j-\ell}
=\frac{(-1)^j(\tau)_j}{q!},
\]

with reciprocal negative factorials interpreted as zero. This proof retains arbitrary parameters throughout.

## Nested highest-weight symbol

Fix \(1\le s<r\le m\), and choose a symplectic basis \(e_i,f_i\). Set

\[
\alpha=e_1\cdots e_{2r},
\qquad \delta=e_1\cdots e_{2s},
\qquad a=L^{m-r}\alpha,
\qquad b=L^{m-s}\delta.
\]

Put \(d=r-s\), and let

\[
I=\{1,\ldots,2s\},
\qquad G=\{2s+1,\ldots,2r\},
\qquad |G|=2d.
\]

Let \(W\) be the symplectic complement of the first \(2r\) planes. For each \(S\subset G\) with \(|S|=d+1\), consider the input space

\[
F_IF_S P_W^k,
\qquad k=2m-r-s,
\qquad \dim W=6m+4-4r.
\tag{8}
\]

The commutator on this space is equivariant for \(\operatorname{Sp}(W)\). A nonzero highest-weight coefficient therefore proves injection on the entire primitive factor.

Choose \(w=E_T\in P_W^k\) with \(|T|=k\), and write

\[
u=F_IF_SE_T,
\qquad v=E_{G\setminus S}E_T.
\]

The remaining pair indices of \(W\) form a set \(B\) of size

\[
\ell:=|B|=m-d+2.
\]

The degree of the singleton factor \(v\) is \(p-2s-2\). Define \(\sigma\in\{1,-1\}\) by

\[
\alpha F_SE_T=\sigma E_IvZ_S.
\]

Since \(E_IF_I=(-1)^sZ_I\), one has

\[
J_au=\sigma(-1)^s v y_a.
\]

The pair polynomial \(y_a\) has degree \(s+1\) and satisfies

\[
L^{m+1}y_a=L^{m-r+1}Z_{I\cup S}.
\]

Formula (7) gives, for a pair monomial with \(j\) indices in \(B\),

\[
c_j^a=\frac{(-1)^j(r)_j(\ell-j)!}{(m+s+2)!}.
\tag{9}
\]

Likewise,

\[
J_bu=(-1)^s F_SE_Ty_b,
\]

where \(y_b\) has degree \(s\). Its distinguished pair set is \(I\), and the complementary active pair set has size \(m+1\). Formula (7) gives

\[
c_j^b=\frac{(-1)^j(s)_j(m+1-j)!}{(m+s+1)!}.
\tag{10}
\]

Choose \(J\subset B\) with \(|J|=\ell-1\), and use the target monomial

\[
M=E_IvZ_SZ_J.
\]

Multiplication by \(\alpha\) kills all pair terms of \(y_b\) except those supported entirely in \(B\). Writing

\[
K_s=\binom{2s-1}{s}=\frac{(s)_s}{s!},
\qquad q_s=m-s+1,
\]

the first composition has coefficient

\[
[M](DJ_aJ_bu)
=\frac{\sigma K_s q_s!(\ell-1)!}{(m+s+1)!}.
\tag{11}
\]

For the reverse composition, multiplication by \(\delta\) removes pair monomials containing an index in \(I\). Equations (9) and the remaining power of \(L\) give

\[
[M](DJ_bJ_au)
=\frac{\sigma(-1)^s q_s!(\ell-1)!}{(m+s+2)!}
\sum_j(-1)^j
\binom{d+1}{s+1-j}\frac{(r)_j(\ell-j)}{j!}.
\tag{12}
\]

The finite sum is

\[
(-1)^sK_s\left[r-\ell\frac{s-1}{s+1}\right].
\tag{13}
\]

Indeed, the sum without \(\ell-j\) is the coefficient of \(z^{s+1}\) in \((1+z)^{d+1}(1+z)^{-r}=(1+z)^{1-s}\); the sum weighted by \(j\) is the corresponding coefficient after applying \(z\,d/dz\) to the second factor. This yields

\[
\ell\binom{1-s}{s+1}+r\binom{-s}{s},
\]

which is (13).

Since \(m+s+2-r=\ell\), subtracting (12) from (11) proves the exact nonzero coefficient

\[
\boxed{
[M]\bigl(D[J_a,J_b]u\bigr)
=\sigma\frac{2s}{s+1}
\binom{2s-1}{s}
\frac{(m-s+1)!\,\ell!}{(m+s+2)!}\ne0.
}
\tag{14}
\]

In particular, the Cartan component of this actual mixed commutator does not vanish for any two distinct symbol levels.

## Rank from the primitive block

The domain primitive factor in (8) is irreducible: its degree satisfies

\[
\frac12\dim W-k=m+2-r+s>0.
\]

Thus (14) proves injection on each copy (8). The torus on the first \(2r\) planes gives the commutator weight

\[
2\sum_{i\in I}\varepsilon_i+\sum_{i\in G}\varepsilon_i.
\]

For the copy indexed by \(S\), its input and output weights are

\[
\lambda_S=-\sum_{i\in I}\varepsilon_i-
\sum_{i\in S}\varepsilon_i,
\qquad
\mu_S=\sum_{i\in I}\varepsilon_i+
\sum_{i\in G\setminus S}\varepsilon_i.
\]

Distinct \(S\) give independent output weight spaces. Moreover, \(\Omega\)-skew-adjointness supplies a block of equal rank from \(-\mu_S\) to \(-\lambda_S\). The original output weights have \(d-1\) positive entries on \(G\), whereas these adjoint output weights have \(d+1\); the two collections are disjoint. Therefore

\[
\boxed{
\operatorname{rank}[J_{L^{m-r}\alpha},J_{L^{m-s}\delta}]
\ge
2\binom{2(r-s)}{r-s+1}
\dim P^{2m-r-s}(\mathbb C^{6m+4-4r}).
}
\tag{15}
\]

This lower bound concerns a uniform family of actual exterior operators and uses their original shared inverse \(D^{-1}\).

## General symbol and lower test level

If \(a\in Y_r\setminus Y_{r-1}\) and \(b\in Y_s\setminus Y_{s-1}\), with \(r>s\), their top primitive components belong to the irreducible modules \(P_H^{2r}\) and \(P_H^{2s}\). One generic symplectic transformation makes both highest-weight coordinates nonzero. A regular positive cocharacter, with independent projective normalizations, then degenerates the pair to the nested pair used above. The higher highest weight dominates every lower primitive component of its symbol. Conjugation preserves rank, and rank cannot increase at the limit. Thus (15) holds for every pair in these two symbol strata, including symbols with lower primitive components.

For fixed \(m,s\), the lower bound in (15) is minimized at \(r=m\). Decreasing \(r\) by one adds a symplectic four-space to the primitive factor and increases its degree by one. Primitive multiplication gives a factor of at least four. If \(d=r-s\ge2\), the binomial ratio satisfies

\[
4\frac{\binom{2d-2}{d}}{\binom{2d}{d+1}}
=\frac{4(d+1)(d-1)}{2d(2d-1)}\ge1.
\]

This proves the lower bound \(2R_{m,s}\) for arbitrary higher \(a\) and a test symbol with top level \(s\).

Lower test levels only improve this bound. To see this, let \(N=2m+4\) and \(u=m-s\), so

\[
R_{m,s}=\binom{2u}{u+1}\dim P^u(\mathbb C^N).
\]

For \(1\le u\le m-2\), increasing \(u\) by one multiplies the binomial factor by

\[
\frac{(2u+2)(2u+1)}{u(u+2)}>\frac72,
\]

and the primitive dimension by

\[
\frac{(N-2u)(N-u+2)}{(N-2u+2)(u+1)}>\frac79.
\]

Their product exceeds one. Hence \(R_{m,t}\ge R_{m,s}\) whenever \(1\le t\le s\). Any nonzero class in \(Y_s/\mathbb C a_0\) has such a top level \(t\). This proves the entire-test-space assertion (3).

## Quadric height and complete intersection

For fixed \(a\notin Y_s\), equation (3) makes the map

\[
Y_s/\mathbb C a_0\longrightarrow\operatorname{End}(X),
\qquad b\longmapsto[J_a,J_b]
\]

injective. Multiplication by the invertible matrix of \(\Omega\) identifies these skew-adjoint commutators with the symmetric matrices of the quadrics (4), preserving rank. The quadric space has dimension \(T_{m,s}\), and every nonzero member has rank at least \(2R_{m,s}\).

The [quadric-height lemma](symplectic-mixed-commutator-rank-and-low-strength-exclusion.md) states that a \(k\)-dimensional space of quadrics of minimum matrix rank \(r\) has common-zero codimension at least \(\min(k,\lceil r/2\rceil)\). Its proof compares the incidence of vanishing gradients over a hypothetical component of small codimension. Applying it here gives (5). If \(R_{m,s}\ge T_{m,s}\), the ideal has height equal to its number of generators. Since the ambient polynomial ring is Cohen–Macaulay, any basis of these quadrics is a regular sequence.

For each fixed \(s\), this inequality holds for all sufficiently large \(m\). Indeed, primitive multiplication by a symplectic two-space gives

\[
R_{m+1,s}
\ge
\frac{2(2u+2)(2u+1)}{u(u+2)}R_{m,s}
>7R_{m,s},
\qquad u=m-s,
\]

whereas \(T_{m,s}\) is a polynomial of degree \(2s\) in \(m\).

For \(s=2\), the explicit scalar inequality starts at

\[
R_{6,2}
=\binom85\left(\binom{16}{4}-\binom{16}{2}\right)
=95200
>\binom{40}{4}-1=91389=T_{6,2}.
\]

For \(m\ge6\), the binomial formula gives \(T_{m+1,2}<3T_{m,2}\), while the displayed rank bound grows by more than seven. Thus the complete-intersection assertion holds for every \(m\ge6\), proving the stated odd-\(p\ge13\) threshold.

## Exact intersection with the test sector

Assume \(R_{m,s}\ge T_{m,s}\). Choose a linear complement of \(Y_s\) in \(Y\). Its dimension exceeds \(T_{m,s}\). Indeed, since \(m>s\), binomial monotonicity gives

\[
\dim Y\ge\binom{6m+4}{2s+2}
>4\binom{6m+4}{2s}=4\dim Y_s.
\]

Choose a \(T_{m,s}\)-dimensional subspace \(E\) of this complement. For each fixed nonzero class \([b]\in\mathbb P(Y_s/\mathbb C a_0)\), the quadrics

\[
\beta\longmapsto S_\beta(a,b),
\qquad a\in E,
\]

form an injectively parametrized space of dimension \(T_{m,s}\), with minimum matrix rank at least \(2R_{m,s}\ge2T_{m,s}\). Their common zero locus therefore has codimension at least \(T_{m,s}\). The condition \(b\in\ker S_\beta\) implies all these actual scalar equations.

Letting \([b]\) vary costs only \(T_{m,s}-1\) dimensions. The resulting projective incidence has coefficient image of positive codimension. Thus the generic full radical contains no nonzero class from \(Y_s/\mathbb C a_0\), proving (6).

## Remaining boundary

The theorem scales the available scalar-equation height with an entire higher symbol test space, and removes that entire space from the nonforced part of the generic full radical whenever the rank criterion holds. It does not show that every higher symbol can be excluded: the unrestricted symbol parameter space remains much larger, and low-rank commutators can occur when both symbols lie near the highest level. No bounded total corank is asserted.
