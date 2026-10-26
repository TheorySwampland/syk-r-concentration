# A nonzero pure Lagrangian commutator of small rank

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual exterior commutator with rank between \(8\) and \(6p+2\), awaiting independent review. The pure Lagrangian symbol sector is not a commuting family. No bounded endpoint nullity or dominance statement for the bad incidence locus follows.

The unit entry was reread in full. No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Use the [actual commutator family](symplectic-residual-commutator-boundary.md), with

\[
p=2m+1,\qquad m\ge2,\qquad \dim H=6m+4,
\qquad H=P\oplus Q,
\]

where \(P,Q\) are complementary Lagrangian subspaces. Choose symplectic basis vectors \(e_i\in P\), \(f_i\in Q\), and put

\[
z_i=e_if_i,\qquad \omega=\sum_i z_i,
\qquad L=\omega\wedge-,\qquad
D=L^{m+1}:\Lambda^pH\xrightarrow{\sim}\Lambda^{2p+1}H.
\]

For \(a\in\Lambda^{2m}H\), set

\[
J_a=D^{-1}(\omega a\wedge-),\qquad C_{a,b}=[J_a,J_b].
\]

Partition the \(3m+2\) symplectic pair indices as

\[
G\sqcup\{1,2,3,4\}\sqcup T,
\qquad |G|=2m-2,\qquad |T|=m.
\]

Order the indices in \(G\), and define \(E_G=\prod_{g\in G}e_g\), \(F_G=\prod_{g\in G}f_g\), and \(Z_U=\prod_{i\in U}z_i\). The products defining \(E_G,F_G\) use the same order. Let

\[
\boxed{a=E_Ge_1e_2,\qquad b=E_Ge_3e_4.}
\tag{1}
\]

Both symbols belong to \(\Lambda^{2m}P\). They satisfy

\[
\boxed{8\le\operatorname{rank}C_{a,b}\le12m+8=6p+2.}
\tag{2}
\]

In particular, the commutator polynomial does not vanish identically on \(\Lambda^{2m}P\times\Lambda^{2m}P\). Its zero locus there is a proper Zariski closed subset, although this does not classify that subset.

## An inverse coefficient

The required Lefschetz inverse coefficient has a uniform combinatorial calculation. Let \(k\ge1\), let \(N=3k+2\), and work in the commutative squarefree algebra on \(z_1,\ldots,z_N\), so \(z_i^2=0\). Write \(L=\sum_i z_i\), set \(d=k+2\), and partition the indices into sets \(A,B\) with

\[
|A|=2k+1,\qquad |B|=k+1.
\]

The unique degree-\(k\) solution of

\[
L^d y=LZ_A
\tag{3}
\]

has, for every \(I\subset B\) of size \(k\), coefficient

\[
[Z_I]y=\frac{(-1)^k}{2(2k+1)(k+1)!}.
\tag{4}
\]

To prove this, identify degree-\((N-k)\) monomials with their complementary \(k\)-subsets. The matrix of \(L^d\) is \(d!K\), where

\[
K_{I,J}=\mathbf 1_{I\cap J=\varnothing}.
\]

Its inverse has entries \((K^{-1})_{I,J}=g_{|I\cap J|}\), where

\[
g_t=
\frac{(-1)^t\binom{d+t-1}{t}}
{\binom{d+k}{k}\binom{k}{t}}
=\frac{(-1)^t d(d+t-1)!(k-t)!}{(d+k)!}.
\tag{5}
\]

Indeed, if \(r=|I\cap J|\), matrix multiplication gives

\[
(KK^{-1})_{I,J}
=\sum_{t=0}^{k-r}\binom{k-r}{t}\binom{d+r}{k-t}g_t.
\tag{6}
\]

For \(r=k\), the sum equals \(1\). For \(\ell=k-r\ge1\), it is

\[
\frac{d(d+k-\ell)!}{(d+k)!}
\sum_{t=0}^{\ell}(-1)^t\binom{\ell}{t}
(d-\ell+t+1)_{\ell-1}=0.
\tag{7}
\]

Here \((x)_j\) denotes the rising factorial. The last sum is the \(\ell\)-th finite difference of a polynomial of degree \(\ell-1\). Thus (5) is an inverse, and no individual finite instance is needed.

The nonzero complementary coordinates of \(LZ_A\) are exactly the \(k\)-subsets of \(B\), all with coefficient \(1\). For fixed \(I\subset B\), one such subset is \(I\), and the other \(k\) have intersection size \(k-1\) with \(I\). Consequently,

\[
[Z_I]y
=\frac{g_k+kg_{k-1}}{d!}
=\frac{(-1)^k}{(d+k)(d+k-1)(d-2)!},
\]

which is (4) after substituting \(d=k+2\).

## Actual nonzero coefficient

Set

\[
u=F_Gf_1f_2f_3,\qquad v=f_1f_2e_4,
\qquad \varepsilon=(-1)^{m-1}.
\]

The exterior signs give \(E_GF_G=\varepsilon Z_G\) and

\[
bu=-\varepsilon vZ_Gz_3.
\tag{8}
\]

The symplectic diagonal torus scales \(e_i\) and \(f_i\) inversely. Since \(D\) commutes with this torus, every monomial of \(J_bu\) has the singleton factor \(v\), with all other factors paired. The available pair set is

\[
S=G\sqcup\{3\}\sqcup T,
\qquad |S|=3m-1.
\]

Writing \(L_S=\sum_{i\in S}z_i\), equation (8) therefore gives

\[
J_bu=-\varepsilon vy,
\qquad L_S^{m+1}y=L_SZ_{G\cup\{3\}},
\qquad \deg_z y=m-1.
\tag{9}
\]

Apply (4) with \(k=m-1\), \(A=G\cup\{3\}\), and \(B=T\). For each \(I\subset T\) of size \(m-1\),

\[
[Z_I]y=c_m:=\frac{(-1)^{m-1}}{2(2m-1)m!}.
\tag{10}
\]

Also \(av=-E_Ge_4z_1z_2\). In \(LaJ_bu\), terms of \(y\) containing a \(G\)-index vanish, while those containing \(z_3\) cannot contribute to the monomial

\[
M=E_Ge_4z_1z_2Z_T.
\]

The \(m\) subsets \(I\subset T\) of size \(m-1\) each contribute \(\varepsilon c_m\), through the one missing factor supplied by \(L_T\). Hence

\[
[M](LaJ_bu)=\varepsilon m c_m
=\frac{1}{2(2m-1)(m-1)!}.
\tag{11}
\]

On the other hand, the torus weight of \(J_au\) is \(-1\) at index \(3\) and zero elsewhere. Every monomial of \(J_au\) contains \(f_3\), so every nonzero monomial of \(LbJ_au\) contains \(z_3\). It cannot contribute to \(M\). Since

\[
DC_{a,b}u=L(aJ_bu-bJ_au),
\]

we obtain the explicit nonzero coefficient

\[
\boxed{[M](DC_{a,b}u)=\frac{1}{2(2m-1)(m-1)!}.}
\tag{12}
\]

This proves noncommutativity for every \(m\ge2\).

## Rank bound

Let \(X_j=\Lambda^jP\otimes\Lambda^{p-j}Q\subset\Lambda^pH\). A pure \(P\)-symbol has Hodge shift \((m,-m)\) under \(J_a\), because multiplication by \(\omega a\) has shift \((2m+1,1)\), while \(D\) has shift \((m+1,m+1)\). Thus \(C_{a,b}\) has shift \((2m,-2m)\). Its only possibly nonzero blocks are

\[
C_0:X_0\longrightarrow X_{p-1},
\qquad C_1:X_1\longrightarrow X_p.
\tag{13}
\]

The pairing \(\Omega\) pairs \(X_j\) nondegenerately with \(X_{p-j}\). Since \(C_{a,b}\) is \(\Omega\)-skew-adjoint, the blocks in (13) are adjoints up to sign. Therefore

\[
\operatorname{rank}C_{a,b}=2\operatorname{rank}C_0.
\tag{14}
\]

The permutations \(1\leftrightarrow2\), \(3\leftrightarrow4\), and \((1,2)\leftrightarrow(3,4)\) preserve \(C_{a,b}\) up to a sign and act transitively on the four distinguished indices. Equation (12) therefore implies that each

\[
u_t=F_G\prod_{j\in\{1,2,3,4\}\setminus\{t\}}f_j,
\qquad t\in\{1,2,3,4\},
\]

has nonzero image. These images have distinct torus weights: weight \(+1\) on \(G\cup\{t\}\), zero elsewhere. They are independent, so \(\operatorname{rank}C_0\ge4\). Equation (14) gives the lower bound in (2).

For the upper bound, the torus weight of \(C_{a,b}\) is \(+2\) on \(G\), \(+1\) on \(F=\{1,2,3,4\}\), and zero on \(T\). A pure \(Q\)-basis vector has the form \(f_I\), where \(|I|=p\). If any \(g\in G\) is missing from \(I\), its image would have torus weight \(+2\) at \(g\), which is impossible for an exterior monomial. Thus every possibly surviving \(I\) contains \(G\), leaving three indices in \(F\cup T\).

An index in \(I\cap T\) gives weight \(-1\) in the image. The target \(X_{p-1}\) has \(Q\)-degree one, so at most one of the remaining three indices can lie in \(T\). The potentially surviving inputs are consequently confined to

\[
I=G\cup I_F,\quad |I_F|=3,
\qquad\text{or}\qquad
I=G\cup I_F\cup\{t\},\quad |I_F|=2,\quad t\in T.
\]

There are \(4+6m\) such basis vectors. This gives

\[
\operatorname{rank}C_0\le4+6m,
\]

and (14) proves the upper bound in (2).

## Consequence for incidence

This actual family rules out the assertion that all symbols in \(\Lambda^{2m}P\) commute. It also shows that nonzero commutators in the full symbol space can have rank only linear in \(p\), despite \(\dim\Lambda^pH=\binom{3p+1}{p}\). Thus a uniform exponential rank lower bound for every noncommuting pair in the full symbol space is false.

The small rank occurs on a particular symbol stratum. Its existence alone does not determine the dimension or dominance of the bad pair-incidence projection, nor does it produce a moving radical for generic \(\beta\). The [Lefschetz localization](symplectic-commutator-lefschetz-localization.md), the shared coefficient in the actual Schur family, and the relevant symbol-stratum dimension must still be used in any endpoint argument.
