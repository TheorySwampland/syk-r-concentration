# All-state Clifford localization of a vanishing Hessian

Date: 2026-11-15. Status: exact all-state identities and contact constraints are derived, pending independent review. No rank-zero exclusion or new local density theorem is claimed. The entry was reread in full.

## Result

The real Clifford representation extends the filtered-compression identity from [real core states](filtered-clifford-rank.md) to **every** quartic-flat state at the target sizes \(N\equiv2\pmod8\). The selected parity eigenvector remains complex; its real representative lies in a full Clifford module whose zero eigenspace is a real two-plane.

For a simple critical zero, let \(r\) be the real quartic error rank and \(p_{\mathrm{eff}}\) the dimension of the projective Spin tangent. There is a canonically specified residual real space \(Z\), with compression \(C_Z=P_ZH|_Z:Z\to Z\), such that

\[
\boxed{
\operatorname{rank}\operatorname{Hess}\lambda
=r-p_{\mathrm{eff}}-\dim\ker C_Z,
\qquad
E/E_{\mathrm{spin}}\simeq\ker C_Z.
}
\tag{1}
\]

The phase correction is explicit:

\[
\boxed{
\|\mu_2(\psi)\|_2^2\le1,\qquad
p_{\mathrm{eff}}=
\begin{cases}
\binom N2,&\|\mu_2(\psi)\|_2<1,\\
\binom N2-1,&\|\mu_2(\psi)\|_2=1.
\end{cases}
}
\tag{2}
\]

At Hessian rank zero, every invertible actual quartic direction \(A\) also forces the unique zero Jordan block of \(A^{-1}H\) to have size at least three. A nonzero cubic eigenvalue term is equivalent to size exactly three for at least one such direction.

Neither the nullity in (1) nor these Jordan lengths has been bounded sufficiently to exclude an actual rank-zero point. The covariance identity controls \(HW\), while the Hessian controls \(H^{-1}W\); a positive-sign implication between them is not available.

## A real representative of every selected-parity spinor

Put \(n=N/2=4k+1\) and \(D=2^{n-1}\). The full complex Clifford module has dimension \(2D\), and the selected complex parity space has dimension \(D\).

Here is a direct construction of a common real form. In the standard Jordan–Wigner representation, the odd-indexed Majoranas are real and the even-indexed ones are imaginary. Let

\[
U=\gamma_1\gamma_3\cdots\gamma_{N-1},
\qquad {\cal T}=U{\cal K},
\]

where \({\cal K}\) is entrywise conjugation. There are \(n=4k+1\) factors in \(U\). Thus \(U\) is real, \(U^2=I\), and \({\cal T}^2=I\). Conjugation by \(U\) preserves every odd-indexed Majorana and reverses every even-indexed one. The conjugation \({\cal K}\) supplies the second reversal for the even indices, so \({\cal T}\) commutes with all Majoranas.

In a \({\cal T}\)-fixed orthonormal basis, all \(\gamma_i\) are real symmetric. Work in this real space \(V_{\mathbb R}\), of dimension \(2D\).

The parity operator \(P\) is purely imaginary. Set

\[
J=iP,\qquad
J^T=-J,\quad J^2=-I,\quad P=-iJ.
\]

Every even Clifford operator commutes with \(J\). The map

\[
\iota(v)=\frac{v-iJv}{\sqrt2}
\tag{3}
\]

is a real isometry from \(V_{\mathbb R}\) onto the positive-parity complex space, regarded as a real inner-product space. It obeys

\[
\iota(Jv)=i\iota(v),\qquad
\operatorname{Re}\langle\iota(v),\iota(w)\rangle=v^Tw.
\]

Every positive-parity unit vector therefore has the form \(\psi=\iota(v)\) for a real unit vector \(v\). This does not require a real core, a tensor factorization, or a stabilizer state.

If \(Q\) is a real symmetric even operator, then

\[
\langle\psi,Q\psi\rangle=v^TQv.
\tag{4}
\]

Indeed, the potentially imaginary term is \(v^TJQv=0\), because \(JQ\) is real skew-symmetric.

For a real quartic Hamiltonian with a simple zero in positive parity,

\[
H\psi=0,\qquad
\ker_{\mathbb R}H=K:=\operatorname{span}_{\mathbb R}\{v,Jv\}.
\tag{5}
\]

The inverse on the selected complex \(\psi^\perp\) is exactly the real inverse of \(H|_{K^\perp}\) under (3).

## The quadratic frame and the phase bound

Assume quartic flatness:

\[
v^TQ_Av=0\qquad(|A|=4).
\tag{6}
\]

Define

\[
X_{ij}=\gamma_i\gamma_j,\qquad
U_2=\operatorname{span}_{\mathbb R}\{X_{ij}v:i<j\},
\qquad
W=\operatorname{span}_{\mathbb R}\{Q_Av:|A|=4\}.
\]

The \(p=\binom N2\) vectors \(X_{ij}v\) are real orthonormal. For two different pairs, their Gram product is either a raw grade-two skew-symmetric monomial or a signed quartic. Its expectation vanishes by skew-symmetry or (6).

Moreover,

\[
U_2\perp W,\qquad v\perp U_2,\qquad W\subset K^\perp.
\tag{7}
\]

For the first assertion,

\[
\langle Xv,Qv\rangle_{\mathbb R}
=\frac12v^T[Q,X]v=0,
\]

since \([Q,X]\) is quartic. The orthogonality of \(W\) to \(Jv\) follows from the skew-symmetry of \(JQ\).

Choose Hermitian quadratic observables \(-iX_{ij}\), and write

\[
\mu_{ij}=\langle\psi,-iX_{ij}\psi\rangle
=\langle Jv,X_{ij}v\rangle_{\mathbb R}.
\tag{8}
\]

Bessel's inequality in the orthonormal quadratic frame gives

\[
\sum_{i<j}\mu_{ij}^2\le\|Jv\|^2=1.
\tag{9}
\]

Changing the convention from \(-iX_{ij}\) to \(iX_{ij}\) reverses all these coordinates and leaves (9) unchanged.

The projective Spin tangent is

\[
S=P_{K^\perp}U_2
=\operatorname{span}_{\mathbb R}
\{X_{ij}v-\mu_{ij}Jv\}.
\tag{10}
\]

The displayed frame has Gram matrix

\[
I_p-\mu_2\mu_2^T.
\]

Its rank is \(p\) when \(\|\mu_2\|<1\), and \(p-1\) at equality. This proves (2), including the exact loss of one dimension caused by the phase direction.

### The equality case supplies a quadratic stabilizer

Equality in (9) is equivalent to

\[
Jv=\sum_{i<j}\mu_{ij}X_{ij}v.
\]

Consequently the Hermitian quadratic

\[
B=-i\sum_{i<j}\mu_{ij}X_{ij}
\]

satisfies

\[
B\psi=\psi,\qquad \sum_{i<j}\mu_{ij}^2=1.
\tag{11}
\]

The square of a real-coefficient Hermitian quadratic has only scalar and quartic Clifford grades. Its scalar coefficient here is one, so

\[
B^2-I\in{\cal V}_4,\qquad (B^2-I)\psi=0.
\tag{12}
\]

This is an actual quartic annihilator, although it can be the zero operator, for example when \(B\) is a single quadratic involution. Equations (11)–(12) do not classify the equality states or imply a parity-pair factorization.

## The phase-corrected complementary compression

Let \(H\in{\cal V}_4\) obey (5)–(6), and let

\[
R=(H|_{K^\perp})^{-1},\qquad r=\dim_{\mathbb R}W.
\]

The eigenvalue Hessian in real coefficient directions is

\[
{\cal B}(A,B)
=-2\langle Av,RBv\rangle_{\mathbb R}.
\tag{13}
\]

Its rank equals that of the real symmetric inverse compression \(P_WR|_W\), because the quartic coefficient-to-error map surjects onto \(W\).

For every quadratic \(X\),

\[
HXv=[H,X]v\in W.
\]

Since \(H\) kills \(Jv\), this gives

\[
HS\subset W.
\tag{14}
\]

The spaces \(W\) and \(S\) are orthogonal. Define

\[
Z=(K\oplus W\oplus S)^\perp.
\tag{15}
\]

Thus

\[
K^\perp=W\oplus S\oplus Z,\qquad
\dim Z=2D-2-r-p_{\mathrm{eff}}.
\]

By (14) and symmetry of \(H\), its compression to \(W^\perp\cap K^\perp=S\oplus Z\) is

\[
0_S\oplus C_Z,\qquad C_Z=P_ZH|_Z.
\tag{16}
\]

For any invertible symmetric operator, the kernel of its inverse compression to \(W\) is the image under the operator of the kernel of the complementary compression. Here this says

\[
\ker(P_WR|_W)=H\bigl(S\oplus\ker C_Z\bigr).
\tag{17}
\]

To check it directly, \(w\in W\) belongs to the left side precisely when \(Rw\in W^\perp\). Putting \(u=Rw\), this means \(u\in W^\perp\) and \(Hu\in W\), precisely the kernel condition in (16). The converse is the same implication reversed.

Invertibility of \(H|_{K^\perp}\) preserves dimensions in (17), proving

\[
\operatorname{rank}{\cal B}
=r-p_{\mathrm{eff}}-\dim\ker C_Z.
\tag{18}
\]

The inverse-tangent radical has the sharper exact description

\[
E=RW\cap W^{\perp_{\mathbb R}}
=S\oplus\ker C_Z.
\tag{19}
\]

Under (3), \(S\) is exactly \(E_{\mathrm{spin}}\) in [balanced critical averaging](balanced-critical-average.md). Hence (18)–(19) prove (1) for arbitrary target-model states.

### What rank zero would require

At a hypothetical rank-zero point,

\[
\dim\ker C_Z=r-p_{\mathrm{eff}}.
\tag{20}
\]

The general frame bound still gives \(r\ge\binom{N-1}{3}\), but the residual space \(Z\) can be exponentially larger than this polynomial rank.

There is a small additional inertia restriction. The operator \(R\) commutes with \(J\), so its positive and negative real indices are even. Their sum is \(2D-2\), with \(D-1\) odd. A real totally isotropic subspace for \(R\) therefore has dimension at most \(D-2\). Rank zero makes \(W\) such a subspace, and consequently requires

\[
r\le D-2.
\tag{21}
\]

This can exclude rank zero when an independent error-rank estimate is sufficiently strong. It does not provide an asymptotic exclusion for the full quartic family.

## The filtered action does not yet close the residual space

For an even grade \(s\), write

\[
U_s=\operatorname{span}_{\mathbb R}\{\gamma_Av:|A|=s\}.
\]

Using \(Hv=0\), the Clifford commutator gives the exact inclusion

\[
HU_s\subset U_{s-2}+U_{s+2}.
\tag{22}
\]

Only intersections of odd size contribute to the commutator of a quartic with an even monomial. Their possible sizes are one and three, giving grades \(s+2\) and \(s-2\). In particular,

\[
HU_2\subset U_4,\qquad
HU_4\subset U_2+U_6.
\]

However, the spaces \(U_s\) are not an orthogonal grading of the spinor module. Higher Clifford correlations can make their images overlap and can create pairings between nominal grades. Equation (22) cannot be treated as an orthogonal tridiagonal block matrix without proving those additional relations.

At the real \(24\)-Majorana core studied in [the closed-frame note](filtered-clifford-rank.md), dimension saturation removes the residual space. No corresponding all-state closure follows from (7), (9), or (22) at general target \(N\).

## Exact Jordan contact at rank zero

Return to the selected complex parity space. Let \(A\in{\cal V}_4\) be invertible, and put

\[
L=A^{-1}H.
\]

Its zero eigenspace is one-dimensional, with right vector \(\psi\) and left row \(\psi^\dagger A\). Flatness gives \(\psi^\dagger A\psi=0\).

Suppose the complete quartic Hessian is zero. Define

\[
u_1=RA\psi,\qquad u_2=RAu_1.
\tag{23}
\]

The first equation is solvable because \(A\psi\perp\psi\), and

\[
Lu_1=\psi.
\]

The second equation is solvable because

\[
\langle\psi,Au_1\rangle
=\langle A\psi,RA\psi\rangle=0
\]

by the vanishing Hessian. Hence

\[
Lu_2=u_1.
\tag{24}
\]

Thus the unique zero Jordan block of \(L\) has size at least three.

The obstruction to extending this chain by one more vector is

\[
\langle\psi,Au_2\rangle
=\langle u_1,Au_1\rangle.
\tag{25}
\]

For the simple eigenvalue branch of \(H+tA\), the quadratic term vanishes, and ordinary Schur expansion gives

\[
\lambda(H+tA)
=t^3\langle RA\psi,A\,RA\psi\rangle+O(t^4).
\tag{26}
\]

Therefore the cubic coefficient is nonzero exactly when the zero Jordan block of \(A^{-1}H\) has size exactly three. If it is zero, the chain extends and that block has size at least four.

Invertible quartic directions form a dense open subset of the real quartic space, because the determinant polynomial is nonzero at every quartic monomial. The cubic coefficient in (26) is a homogeneous polynomial in the coefficients of \(A\). It follows that

\[
\begin{aligned}
&\text{the full cubic eigenvalue tensor is nonzero}\\
&\quad\Longleftrightarrow
\text{some invertible quartic }A
\text{ has a size-three zero Jordan block in }A^{-1}H.
\end{aligned}
\tag{27}
\]

For an individual quartic involution \(Q_A\), this is the actual pivot \(Q_AH\). The reduction keeps the full quartic constraint, but does not establish a bound on the Jordan lengths. Nor would a merely nonzero cubic, without a suitable integrability analysis, automatically prove bounded density at a rank-zero point.

## Why the direct twirl has not supplied a contradiction

For every individual quartic monomial,

\[
\langle Q_A\psi,HQ_A\psi\rangle=0,
\tag{28}
\]

because \(Q_AHQ_A\) remains quartic and \(\psi\) is flat. Rank zero adds

\[
\operatorname{Re}\langle Q_A\psi,RQ_B\psi\rangle=0
\qquad\text{for all }A,B.
\tag{29}
\]

Both are indefinite-form constraints. Neither says that \(HQ_A\psi\) or \(RQ_A\psi\) vanishes.

For comparison, write \(H=\sum_AJ_AQ_A\) without variance normalization, and let

\[
{\cal S}(X)=\frac1M\sum_AQ_AXQ_A.
\]

The channel acts on Clifford grade \(\ell\) by

\[
\kappa_\ell
=\frac1{\binom N4}
\sum_{j=0}^{4}(-1)^j
\binom{\ell}{j}\binom{N-\ell}{4-j}.
\]

In particular \({\cal S}(H)=\kappa_4H\). Moreover, \(H^2\) has grades zero, four, and eight. Its scalar part is \(\|J\|_2^2I\), and \(H\psi=0\) with quartic flatness gives

\[
\langle\psi,(H^2)_{[8]}\psi\rangle=-\|J\|_2^2.
\]

Consequently

\[
\frac1M\sum_A\|HQ_A\psi\|^2
=(1-\kappa_8)\|J\|_2^2>0.
\tag{30}
\]

This positive identity rules out annihilation of the entire quartic error span by a nonzero \(H\). It controls \(HW\). The Hessian-zero condition controls \(RW\), with \(R=H^{-1}\) only off the kernel. There is no valid replacement of \(H\) by \(R\) in the grade-four channel eigenoperator identity: \(R\) generally has many Clifford grades.

Thus (30) does not contradict (20), (24), or (29). Establishing such a contradiction would require an additional actual-model relation controlling the residual compression or the inverse-weighted Clifford moments.

## Remaining gap

The real representation, the phase bound, and the complementary-compression formula hold for all target-model states. They remove the real-core restriction from the structural reduction, but they do not remove its residual kernel.

An all-state rank-zero exclusion would now require showing that (20) cannot occur at a simple quartic zero, or otherwise integrating the higher-order contact described by (23)–(27). The low-grade frame and the direct covariance channel have not done this. General central-density finiteness, including multiple-zero strata, remains unresolved.
