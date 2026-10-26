# The commutator of two symbols with a common odd factor

Date: 2026-10-27. Author: Lacia research team.

Status: an exact uniform rank calculation and an injective highest-weight component of the actual commutator map. The common odd factor does not give commuting operators. This does not bound the full moving radical.

The unit entry was reread in full. No finite instance, numerical rank calculation, or review of an unchanged result is used.

## Statement

Retain the [actual operator](symplectic-residual-commutator-boundary.md), with

\[
p=2m+1,\quad m\ge2,\quad \dim H=6m+4,
\quad H=P\oplus Q,
\]

\[
\omega=\sum_i e_if_i,\qquad L=\omega\wedge-,
\qquad D=L^{m+1}|_{\Lambda^pH},
\qquad J_a=D^{-1}L L_a.
\]

Here \(e_i\in P\), \(f_i\in Q\) is a symplectic basis. Partition the pair indices as

\[
G\sqcup\{1,2\}\sqcup T,
\qquad |G|=2m-1,\qquad |T|=m+1.
\]

Write \(E_G=\prod_{g\in G}e_g\), \(F_G=\prod_{g\in G}f_g\), with the same order in both products, and put \(z_i=e_if_i\), \(Z_I=\prod_{i\in I}z_i\). For

\[
\boxed{a=E_Ge_1,\qquad b=E_Ge_2,}
\tag{1}
\]

one has

\[
\boxed{\operatorname{rank}[J_a,J_b]=4m+6=2p+4.}
\tag{2}
\]

Thus two decomposable symbols with a common factor of odd degree \(2m-1\) need not commute. More precisely, every independent pair of decomposable \(2m\)-forms whose supports meet in dimension \(2m-1\) and whose joint support is isotropic has the rank (2), by symplectic equivariance and rescaling.

## Inverse coefficient

The squarefree inverse calculation from the [pure Lagrangian note](symplectic-pure-lagrangian-commutator.md) applies in the following general form. In \(N=2k+d\) commuting square-zero variables, the matrix of

\[
L^d:\langle Z_I:|I|=k\rangle
\longrightarrow\langle Z_J:|J|=N-k\rangle
\]

becomes \(d!K\) after complementing target subsets, where \(K_{I,J}=\mathbf1_{I\cap J=\varnothing}\). For the values \(d=k+1\) and \(d=k+2\) used below,

\[
(K^{-1})_{I,J}=g_{|I\cap J|},
\qquad
g_t=\frac{(-1)^t d(d+t-1)!(k-t)!}{(d+k)!}.
\tag{3}
\]

The same uniform finite-difference proof verifies (3): for \(\ell=k-|I\cap J|\ge1\), the off-diagonal convolution is a nonzero constant times

\[
\sum_{t=0}^{\ell}(-1)^t\binom\ell t
(d-\ell+t+1)_{\ell-1}=0.
\]

The diagonal convolution is \(1\). All factorial arguments in this calculation are nonnegative for the stated values of \(d\).

Suppose \(A,B\) partition the variables, \(|B|=k+1\), and \(|A|=k+d-1\). In the solution of

\[
L^d y=LZ_A,
\tag{4}
\]

the complementary nonzero coordinates of the right side are exactly the \(k\)-subsets of \(B\), all with coefficient one. Thus the coefficients needed below follow by summing (3).

First, with \(k=m\), \(d=m+1\), \(|A|=2m\), and \(|B|=m+1\), they are

\[
\begin{aligned}
[Z_I]y&=c_0:=\frac{(-1)^m}{2(2m+1)m!},
&&I\subset B,\quad |I|=m,\\
[Z_I]y&=c_1:=\frac{(-1)^{m-1}}{(2m+1)(2m-1)m!},
&&|I\cap A|=1,\quad |I\cap B|=m-1.
\end{aligned}
\tag{5}
\]

Indeed, the respective sums are

\[
\frac{g_m+mg_{m-1}}{(m+1)!},
\qquad
\frac{2g_{m-1}+(m-1)g_{m-2}}{(m+1)!}.
\]

Second, with \(k=m-1\), \(d=m+1\), \(|A|=2m-1\), and \(|B|=m\), one has

\[
[Z_I]y=c_*:=\frac{(-1)^{m-1}}{2(2m-1)m!}
\qquad(I\subset B,\ |I|=m-1).
\tag{6}
\]

These are inverse coefficients of the genuine Lefschetz map; the following calculation retains both composition orders.

## Allowed input

Write \(C=[J_a,J_b]\) and decompose

\[
X=\Lambda^pH=\bigoplus_{j=0}^p X_j,
\qquad X_j=\Lambda^jP\otimes\Lambda^{p-j}Q.
\]

Each \(J_a\) in (1) has Hodge shift \((m,-m)\), so \(C\) has shift \((2m,-2m)\). Its only possible nonzero blocks are

\[
C_0:X_0\longrightarrow X_{p-1},
\qquad C_1:X_1\longrightarrow X_p.
\tag{7}
\]

The symplectic pairing \(\Omega(u,v)=\int_H\omega^{m+1}uv\) pairs \(X_j\) with \(X_{p-j}\) nondegenerately. Since \(C\) is \(\Omega\)-skew-adjoint,

\[
\operatorname{rank}C=2\operatorname{rank}C_0.
\tag{8}
\]

The diagonal symplectic torus gives \(C\) weight \(+2\) on \(G\), \(+1\) on \(1,2\), and zero on \(T\). A pure \(Q\)-basis input that omits any \(g\in G\) would produce weight \(+2\) at that plane, impossible for an exterior monomial. The input must therefore contain \(F_G\), leaving two factors. Both remaining factors cannot be in \(T\), because the target has \(Q\)-degree one. Hence the only possible nonzero pure \(Q\) inputs are

\[
u_0=F_Gf_1f_2,
\qquad
u_{i,t}=F_Gf_if_t\quad(i=1,2,\ t\in T).
\tag{9}
\]

There are \(1+2(m+1)=2m+3\) of them. Their output torus weights are all distinct: \(+G\) for \(u_0\), and \(+G+\{3-i\}-\{t\}\) for \(u_{i,t}\). It remains to show that each survives.

## Input with both distinguished factors

Put \(\varepsilon=(-1)^{m-1}\), so \(E_GF_G=\varepsilon Z_G\). Since \(|G|\) is odd,

\[
bu_0=\varepsilon f_1Z_Gz_2,
\qquad
au_0=-\varepsilon f_2Z_Gz_1.
\tag{10}
\]

The torus therefore forces

\[
J_bu_0=\varepsilon f_1y,
\qquad
J_au_0=-\varepsilon f_2x,
\]

where \(y\) solves (4) on \(G\cup\{2\}\cup T\), with \(A=G\cup\{2\}\), \(B=T\), and \((k,d)=(m,m+1)\). The element \(x\) is obtained by exchanging \(1,2\).

Multiplication by the next symbol kills every term containing a \(G\)-index. Since \(af_1=E_Gz_1\) and \(bf_2=E_Gz_2\),

\[
DCu_0=\varepsilon E_G L(z_1y+z_2x).
\tag{11}
\]

In particular, only the \(c_0\) terms of \(y\) can contribute to \(E_Gz_1Z_T\). Each of the \(m+1\) subsets of \(T\) of size \(m\) contributes once, giving

\[
\boxed{
[E_Gz_1Z_T](DCu_0)
=\varepsilon(m+1)c_0
=-\frac{m+1}{2(2m+1)m!}\ne0.
}
\tag{12}
\]

Thus \(u_0\) survives.

## Input with a spectator factor

Fix \(t\in T\), put \(B=T\setminus\{t\}\), and take

\[
u=u_{1,t}=F_Gf_1f_t,
\qquad v=f_1f_te_2,
\qquad w=E_Ge_2f_t.
\]

The exterior products are

\[
bu=-\varepsilon vZ_G,
\qquad au=-\varepsilon f_tZ_Gz_1,
\qquad av=-wz_1,
\qquad bf_t=w.
\tag{13}
\]

For the first composition order, write \(J_bu=-\varepsilon vy\). The remaining pair set is \(G\cup B\), and \(y\) solves (4) with \(A=G\), \((k,d)=(m-1,m+1)\). Formula (6) shows

\[
[wz_1Z_B](LaJ_bu)=\varepsilon m c_*.
\tag{14}
\]

For the reverse order, write \(J_au=-\varepsilon f_tx\). Here \(x\) solves (4) with \(A=G\cup\{1\}\), complementary set \(\{2\}\cup B\), and \((k,d)=(m,m+1)\). Multiplication by \(b\) kills all terms containing a \(G\)-index or \(z_2\). In the coefficient of \(z_1Z_B\) after one multiplication by \(L\), the surviving choices are \(Z_B\), with coefficient \(c_0\), and the \(m\) choices \(z_1Z_{B\setminus\{s\}}\), each with coefficient \(c_1\). Thus

\[
[wz_1Z_B](LbJ_au)=-\varepsilon(c_0+mc_1).
\tag{15}
\]

Subtracting (15) from (14) gives

\[
[wz_1Z_B](DCu)
=\varepsilon(mc_*+c_0+mc_1)
=\frac{2m^2+m+1}{2(2m-1)(2m+1)m!}.
\tag{16}
\]

The output torus weight and Hodge degree leave only the single monomial \(w\). Its available pair set is \(\{1\}\cup B\), of size \(m+1\), so

\[
Dw=(m+1)!wz_1Z_B.
\]

Consequently,

\[
\boxed{
Cu_{1,t}
=\frac{2m^2+m+1}
{2(2m-1)(2m+1)m!(m+1)!}\,E_Ge_2f_t\ne0.
}
\tag{17}
\]

Exchanging \(1,2\) changes \(C\) to \(-C\), so all \(u_{2,t}\) survive as well. All \(2m+3\) permitted inputs in (9) have nonzero images in distinct weights. Hence \(\operatorname{rank}C_0=2m+3\), and (8) proves (2).

## Highest-weight component

Consider the actual equivariant map

\[
\Phi:\Lambda^2(P_H^{2m})\longrightarrow\operatorname{End}(X),
\qquad
\Phi(a\wedge b)=[J_a,J_b].
\tag{18}
\]

The wedge here is in the symbol vector space. Order the common indices before \(1,2\). Then \(T_0=a\wedge b\) is a highest-weight vector of weight

\[
\lambda=\varpi_{2m-1}+\varpi_{2m+1}.
\tag{19}
\]

Indeed, its weight is twice each common basis weight and once each distinguished basis weight. Raising \(e_2\) to \(e_1\) makes the two symbol factors proportional; other positive-root actions either vanish inside a decomposable factor or have no input on these pure \(P\)-forms. Let \(V_\lambda\) be the irreducible submodule generated by \(T_0\). Equation (2) proves that \(\Phi|_{V_\lambda}\) is nonzero, and therefore injective.

Every nonzero projective orbit closure in this irreducible module contains its highest-weight line. Equivariance and semicontinuity of matrix rank therefore give the exact minimum

\[
\boxed{
\min_{0\ne T\in V_\lambda}\operatorname{rank}\Phi(T)=4m+6.
}
\tag{20}
\]

This is a statement about one actual irreducible component of the high-symbol commutator map. It does not assert injectivity of the entire map (18).

The projective highest-weight orbit is the isotropic flag variety

\[
G\subset W\subset H,
\qquad \dim G=2m-1,\qquad\dim W=2m+1.
\]

The symbol pencil recovers \(G\) as its common support and \(W\) as its joint support, so the stabilizer is exactly this flag stabilizer. Its dimension is

\[
\begin{aligned}
\dim\operatorname{IG}(2m+1,H)
+\dim\operatorname{Gr}(2m-1,2m+1)
&=(2m+1)(3m+3)+(4m-2)\\
&=6m^2+13m+1.
\end{aligned}
\tag{21}
\]

Choosing an ordered independent projective basis of the symbol pencil adds two dimensions. Thus the corresponding ordered projective pair stratum has dimension \(6m^2+13m+3\), and every pair on it has the small nonzero rank (2).

## Scope for the full radical

This candidate does not supply a commuting-pair stratum: it supplies an explicit nonzero high-symbol commutator with exact linear rank, and identifies a whole irreducible component on which the commutator map is injective. The highest-weight orbit attaining the minimum in (20) consists of pencils of decomposable symbols; uniqueness of that rank-minimizing orbit is not asserted.

The [mixed scalar exclusion](symplectic-mixed-commutator-rank-and-low-strength-exclusion.md) already keeps every nonzero decomposable symbol out of the generic full radical for odd \(p\ge7\). Therefore this low-rank pair stratum cannot be realized by two radical symbols in that range. It remains relevant to the geometry of low-rank commutators, but its existence does not force a full-radical obstruction.

The dimensions in (21) do not classify the full low-rank locus in (18), or its intersection with the commutator space attached to a general high-complexity symbol. Those larger strata, and the scalar quadric incidence over them, remain the missing estimate.
