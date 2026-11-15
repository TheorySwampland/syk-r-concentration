# One-body contraction of the Gaussian four-form

Research date: 2026-11-15. Status: exact Wick identities and contraction counts, pending independent review. These identify the size and annealed overlap of the \((3,1,0)\) invariant gradient. They do not establish its adaptive Gram concentration or microscopic contact estimate.

## Convention and result

Let \(V=\Lambda^4\mathbb R^N\), with the increasing-index wedge basis orthonormal, let \(M=\binom N4\), and write

\[
h=M^{-1/2}J,\qquad J\sim N(0,I_M),\qquad R^2=\|h\|^2.
\]

Define the real symmetric contraction matrix

\[
L_{ij}=\langle\iota_{e_i}h,\iota_{e_j}h\rangle_{\Lambda^3},
\qquad
C=L-\frac{4R^2}{N}I_N,\qquad F=\operatorname{Tr}C^2.
\tag{1}
\]

The inner product on \(\Lambda^3\) sums over unordered increasing triples. Thus no hidden \(3!\) occurs, and \(\operatorname{Tr}L=4R^2\). The scalar \(F\) in this note is distinct from the cubic spectral trace denoted \(F\) in some earlier notes.

Use the abbreviations

\[
\begin{aligned}
k&=\binom{N-2}{3},&
d_s&=\frac{(N-1)(N+2)}2,\\
s&=\frac{k d_s}{M}
=\frac{2(N-4)(N+2)}N,&
t&=\frac{3N}{2}-4-\frac{16}{N}
=s-\frac N2.
\end{aligned}
\tag{2}
\]

Then

\[
\boxed{\quad
f_N:=\mathbb EF
=\frac{2s}{M}
=\frac{4(N-4)(N+2)}{NM}.
\quad}
\tag{3}
\]

The exact chaos decomposition is

\[
\boxed{\quad
F^{[2]}=2f_N(R^2-1),\qquad
F^{[4]}=F-2f_NR^2+f_N.
\quad}
\tag{4}
\]

The variances are

\[
\boxed{\quad
\operatorname{Var}F^{[4]}
=\frac{8s(k+2t)}{M^3},\qquad
\operatorname{Var}F
=\frac{8s(k+2t+4s)}{M^3}.
\quad}
\tag{5}
\]

For the scaled pure third-chaos gradient

\[
d=\frac{\sqrt M}{2}\nabla_JF^{[4]},
\]

one has

\[
\boxed{\quad
\mathbb E\|d\|_2^2
=\zeta_F:=\frac{8s(k+2t)}{M^2}.
\quad}
\tag{6}
\]

In particular,

\[
f_N=\frac{96}{N^3}+O(N^{-4}),\qquad
\operatorname{Var}F=\frac{36864}{N^8}+O(N^{-9}),\qquad
\zeta_F=\frac{1536}{N^4}+O(N^{-5}).
\tag{7}
\]

Thus \(\operatorname{Var}F/f_N^2=4N^{-2}+O(N^{-3})\). Although the mean contraction is smaller than \(\mathbb EY\), its pure third-chaos gradient has the same \(N^{-2}\) coefficient-norm scale as the previously studied \(Y\) gradient.

## Quadratic-form representation

Let \(\rho(S)\) be the induced infinitesimal action of an \(N\times N\) matrix \(S\) on \(\Lambda^4\):

\[
\rho(E_{ij})=e_i\wedge\iota_{e_j},\qquad \rho(I_N)=4I_M.
\]

Define symmetric coefficient-space matrices

\[
\mathsf B_{ij}
=
\rho\!\left(\frac{E_{ij}+E_{ji}}2\right)
-\frac4N\delta_{ij}I_M.
\tag{8}
\]

Then

\[
C_{ij}=h^\top\mathsf B_{ij}h,\qquad
\operatorname{Tr}_V\mathsf B_{ij}=0,\qquad
F=M^{-2}\sum_{i,j}(J^\top\mathsf B_{ij}J)^2.
\tag{9}
\]

All sums over \(i,j\) are ordered; off-diagonal symmetric entries are therefore counted twice.

The elementary trace identities are

\[
\operatorname{Tr}_V(\mathsf B_{ij}\mathsf B_{kl})
=
k\left[
\frac{\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}2
-\frac{\delta_{ij}\delta_{kl}}N
\right],
\tag{10}
\]

\[
\sum_{i,j}\mathsf B_{ij}^2=sI_M.
\tag{11}
\]

For (10), an off-diagonal \(\mathsf B_{ij}\) swaps \(i\) and \(j\) on each four-set containing exactly one of them, with amplitude \(1/2\); there are \(2k\) such sets, giving squared trace \(k/2\). Diagonal traces follow by counting four-sets containing one or both specified indices. Equivariance then gives the displayed symmetric-traceless projector.

Identity (11) can also be checked directly on each wedge basis vector. The diagonal terms contribute \(4-16/N\). The ordered off-diagonal swaps contribute \(2(N-4)\). Their sum is \(s\).

It follows that

\[
\sum_{i,j}\operatorname{Tr}\mathsf B_{ij}^2=k d_s=sM,
\]

and

\[
\sum_{i,j,k,l}
\left(\operatorname{Tr}\mathsf B_{ij}\mathsf B_{kl}\right)^2
=k^2d_s.
\tag{12}
\]

## Sandwich contraction

Define the coefficient-space map

\[
\mathcal T(X)=\sum_{i,j}\mathsf B_{ij}X\mathsf B_{ij}.
\]

It acts on every \(\mathsf B_{kl}\) by

\[
\mathcal T(\mathsf B_{kl})=t\,\mathsf B_{kl}.
\tag{13}
\]

Here is a direct way to obtain the constant. Before subtracting the trace part in (8), call the map \(\mathcal T_0\). For a diagonal matrix \(X\) indexed by four-sets \(A\),

\[
(\mathcal T_0X)_A
=
4X_A+\frac12
\sum_{i\in A,\ j\notin A}X_{A-\{i\}+\{j\}}.
\]

For \(X_A=\mathbf1_{\{l\in A\}}-4/N\), the Johnson-graph sum has eigenvalue \(4(N-4)-N=3N-16\). Thus the eigenvalue of \(\mathcal T_0\) is \(3N/2-4\).

Subtracting the trace part in (8) changes \(\mathcal T_0(X)\) by \(-16X/N\), since \(\sum_i\rho(E_{ii})=4I_M\). This proves (13) for diagonal \(\mathsf B_{ll}\). Orthogonal covariance and diagonalization of symmetric matrices extend it to the entire symmetric-traceless image in (8).

Consequently,

\[
\sum_{i,j,k,l}
\operatorname{Tr}
(\mathsf B_{ij}\mathsf B_{kl}\mathsf B_{ij}\mathsf B_{kl})
=t\,k d_s.
\tag{14}
\]

## Wick computation

For centered quadratic forms \(Q_B=J^\top BJ\), \(Q_D=J^\top DJ\), with \(B,D\) symmetric and traceless,

\[
\operatorname{Cov}(Q_B^2,Q_D^2)
=
8(\operatorname{Tr}BD)^2
+32\operatorname{Tr}(B^2D^2)
+16\operatorname{Tr}(BDBD).
\tag{15}
\]

Their second-chaos contractions are \(4:J^\top B^2J:\) and \(4:J^\top D^2J:\). Removing their covariance cancels the middle term in (15). Therefore

\[
\operatorname{Cov}\bigl((Q_B^2)^{[4]},(Q_D^2)^{[4]}\bigr)
=
8(\operatorname{Tr}BD)^2+16\operatorname{Tr}(BDBD).
\tag{16}
\]

Equations (9), (11) give

\[
\mathbb EF=\frac{2s}{M},
\qquad
F^{[2]}=\frac{4s}{M^2}(|J|^2-M)
=2f_N(R^2-1).
\]

Using (12), (14), and (16),

\[
\operatorname{Var}F^{[4]}
=
M^{-4}\left(8k^2d_s+16tkd_s\right)
=\frac{8s(k+2t)}{M^3}.
\]

Finally,

\[
\operatorname{Var}F^{[2]}
=4f_N^2\operatorname{Var}R^2
=\frac{8f_N^2}{M}
=\frac{32s^2}{M^3},
\]

which proves the total variance in (5).

## Gradient formula and norm

Because \(C\) is traceless,

\[
\sum_{i,j}C_{ij}\mathsf B_{ij}=\rho(C).
\]

Differentiating (1) in coefficient space gives

\[
\nabla_hF=4\rho(C)h.
\]

Thus the scaled chaos gradient has the explicit form

\[
\boxed{\quad d=2\rho(C)h-2f_Nh.\quad}
\tag{17}
\]

Its coefficients are pure third Gaussian chaos. The Ornstein–Uhlenbeck Dirichlet identity for fourth chaos yields

\[
\mathbb E\|d\|_2^2
=\frac M4\mathbb E\|\nabla_JF^{[4]}\|_2^2
=M\operatorname{Var}F^{[4]},
\]

proving (6).

Two useful pointwise identities are

\[
h\cdot d=2(F-f_NR^2),
\tag{18}
\]

and

\[
\|d\|_2^2
=
4\langle h,\rho(C)^2h\rangle-8f_NF+4f_N^2R^2.
\tag{19}
\]

They use \(\langle h,\rho(C)h\rangle=\operatorname{Tr}(CL)=F\).

Fixed-chaos moment control gives, for every fixed finite \(q\),

\[
\|\|d\|_2\|_{L^q}=O_q(N^{-2}),
\qquad
\|F-f_N\|_{L^q}=O_q(N^{-4}).
\tag{20}
\]

If \(D_F=\sum_A d_AQ_A\) denotes the associated physical quartic matrix, the deterministic quartic norm bound used in the preceding work implies

\[
\|\|D_F\|_{\mathrm{op}}\|_{L^q}=O_q(N^{-1}).
\]

This is a coefficient-field estimate; no adaptive projection has yet been differentiated.

## Exact overlap with the \(Y\) direction

Let

\[
Y=\tau(P_4(H^2))^2,\qquad
c=\frac{\sqrt M}{2}\nabla_JY^{[4]},
\]

as in [third-direction control](third-direction-control.md). Use its signed matching matrices \(\mathsf T_A\):

\[
Y=M^{-2}\sum_A(J^\top\mathsf T_AJ)^2,\qquad
\operatorname{Tr}\mathsf T_A^2=\ell,\qquad
\ell=6\binom{N-4}{2}.
\]

The first mixed trace term vanishes:

\[
\operatorname{Tr}(\mathsf B_{ij}\mathsf T_A)=0.
\tag{21}
\]

An off-diagonal \(\mathsf B_{ij}\) changes a four-set by a two-set, whereas \(\mathsf T_A\) changes it by the four-set \(A\); a diagonal \(\mathsf B_{ii}\) also cannot close that shift.

The remaining sandwich eigenvalue is

\[
\mathcal T(\mathsf T_A)=u\,\mathsf T_A,
\qquad
u=N-6-\frac{16}{N}.
\tag{22}
\]

For a nonzero entry indexed by four-sets \(B,D\) with \(B\triangle D=A\), their common part has size two. The diagonal contribution is \(2-16/N\). A swap applied to both endpoint sets preserves the four-set shift. There are \(2(N-6)\) swaps between the common two-set and the outside, each with positive relative sign, and four swaps between \(B\setminus D\) and \(D\setminus B\), each with negative relative sign. Ordered off-diagonal indices contribute weight \(1/2\) per swap. Their total is therefore

\[
2-\frac{16}{N}
+\frac12\left[2(N-6)-4\right]
=N-6-\frac{16}{N}.
\]

The signs can also be read from the skew rotation generator: it commutes with the four-form \(A\) in both cases, but the symmetric swap changes relative sign when the two endpoints have opposite occupancies. An exact integer sign count at \(N=6,7,8,10\) gave the uncentered values \(0,1,2,4\), respectively, in agreement with \(N-6\); the preceding count is the all-\(N\) derivation.

Applying (16), (21), and (22) gives

\[
\boxed{\quad
\operatorname{Cov}(F^{[4]},Y^{[4]})
=\frac{16\ell u}{M^3},
\qquad
\mathbb E(d\cdot c)=\frac{16\ell u}{M^2}.
\quad}
\tag{23}
\]

For completeness, the total covariance includes the shared radial second chaos:

\[
\operatorname{Cov}(F,Y)
=\frac{16\ell u}{M^3}
+\frac{8f_Ny_N}{M},
\qquad y_N=\frac{2\ell}{M}.
\]

The earlier exact norm is

\[
\zeta_Y=\mathbb E\|c\|_2^2
=\frac{8\ell(\ell+2\nu_N)}{M^2},
\qquad
\nu_N=\binom{N-6}{2}+8(N-6)+1.
\]

Hence

\[
\mathbb E(d\cdot c)=\frac{27648}{N^5}+O(N^{-6}),
\qquad
\frac{\mathbb E(d\cdot c)}{\sqrt{\zeta_F\zeta_Y}}
=\frac3N+O(N^{-2}).
\tag{24}
\]

Thus the two cubic coefficient fields are asymptotically orthogonal in the annealed \(L^2\) inner product, even though their individual norm scales agree. This does not imply concentration of their pointwise Gram matrix or control after the previously imposed adaptive projections.

## Relation to the invariant closure

The polynomial \(\operatorname{Tr}L^2\) contracts the four four-forms along the \((3,1,0)\) graph: adjacent factors share three contraction indices and the remaining adjacent pair shares one. Subtracting \(16R^4/N\) only removes a radial quartic invariant,

\[
F=\operatorname{Tr}L^2-\frac{16}{N}R^4.
\]

Consequently its nonradial gradient realizes the same contraction direction specified abstractly in [third-chaos structure](third-chaos-structure.md), with the normalization fixed by the unordered-triple convention in (1).

The new formulas determine its exact mean, chaos subtraction, variance, coefficient norm, and annealed overlap with the \(Y\) field. The separate [complete projection argument](one-body-control.md) now proves the pointwise Gram concentration, lower tail, adaptive drift, and centered microscopic loop bound. Those conclusions require its additional estimates and do not follow from the expectation identities alone.
