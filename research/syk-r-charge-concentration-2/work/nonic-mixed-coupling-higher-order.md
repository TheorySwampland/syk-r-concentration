# Mixed coupling higher-order reduction

Status: the reduction below is an exact algebraic certificate protocol for the actual exterior pencil. It handles two old blocks with kernels, removes the full moving incoming image, and gives a finite stopping bound. It does not assert that every unresolved mixed character reaches the target at second order, or at any prescribed low order. No matrix job or repeat of the completed pilot was performed.

The physical coefficient is \(C(t)=C_0+tC_1\), with \(C_1\) of the newly permitted old character \(1033\). The [local coupling note](nonic-mixed-coupling-route.md) constructs permitted coefficients and explains why its explicit local injections alone do not establish nondegeneracy on the moving old kernels. The present note supplies the reduction needed for those kernels.

## Two-kernel second stage

Work over a field \(\mathbb k\) of characteristic different from two. For a pair of old characters, write the actual wall pencil as

\[
M(t)=
\begin{pmatrix}
A&tG\\
-tG^{\mathsf T}&D
\end{pmatrix},
\qquad
A^{\mathsf T}=-A,\quad D^{\mathsf T}=-D.
\tag{1}
\]

Every entry of \(G\) is obtained from the same physical exterior coefficient \(C_1\). Its entries are not independent parameters.

Let \(K_A,K_D\) be full column bases for the two old radicals. The first-order form on their direct sum is

\[
F=
\begin{pmatrix}
0&T\\
-T^{\mathsf T}&0
\end{pmatrix},
\qquad
T=K_A^{\mathsf T}GK_D.
\tag{2}
\]

Put \(r=\operatorname{rank}T\), choose full column bases

\[
L_A:\ker T^{\mathsf T},\qquad L_D:\ker T,
\]

and define the physical right-hand sides

\[
V=G^{\mathsf T}K_A L_A,\qquad
W=GK_D L_D.
\tag{3}
\]

They satisfy

\[
K_D^{\mathsf T}V=0,\qquad K_A^{\mathsf T}W=0.
\tag{4}
\]

Thus the equations

\[
DX=V,\qquad AY=W
\tag{5}
\]

are consistent. Any solutions may be used. Form

\[
H_A=V^{\mathsf T}X,\qquad
H_D=W^{\mathsf T}Y.
\tag{6}
\]

These matrices are alternating: for example \(V=DX\) gives \(V^{\mathsf T}X=-X^{\mathsf T}DX\). They are independent of the choices of solutions, since changing \(X\) by an old radical vector pairs to zero with \(V\), and similarly for \(Y\).

The resulting rank certificate is

\[
\boxed{
\operatorname{rank}_{\mathbb k(t)}M(t)
\ \ge\
\operatorname{rank}A+\operatorname{rank}D
+2r+\operatorname{rank}H_A+\operatorname{rank}H_D.
}
\tag{7}
\]

In particular, the second stage needs only applications of the physical cross block, a kernel calculation on \(T\), and compatible solves using the already retained old factors. It does not require construction or factorization of a new full old complement.

For the proof, choose constant complements to the old radicals and eliminate their invertible old forms. The residual first coefficient is (2). Its kernel is precisely the direct sum of \(K_A L_A\) and \(K_D L_D\). The second coefficient restricted to this kernel is block diagonal, with blocks (6). Eliminating a nonsingular first-order block contributes its first correction to the remaining form at order three, so it does not change this second coefficient. The general calculation below makes this order statement explicit.

## Reuse of a retained rank minor

Suppose an alternating old matrix \(A\) has dimension \(n\), rank \(r\), and a stored kernel basis \(K\) with identity rows

\[
K[I,:]=I_{n-r}.
\]

Let \(J=I^{\mathrm c}\), let \(E_J\) embed the coordinates \(J\), and let \(S_I\) select the rows \(I\). Then

\[
A[J,J]\text{ is invertible},\qquad
P=I_n-KS_I,\qquad
h=E_J\,A[J,J]^{-1}E_J^{\mathsf T}
\tag{8}
\]

satisfy

\[
hA=P,\qquad Ah=P^{\mathsf T},\qquad
h^{\mathsf T}=-h,\qquad hP^{\mathsf T}=h.
\tag{9}
\]

To prove invertibility in (8), suppose \(x\) is supported on \(J\) and \(Ax\) vanishes on \(J\). The identity \(K^{\mathsf T}Ax=0\), together with \(K[I,:]=I\), forces \(Ax\) to vanish also on \(I\). Hence \(x\in\ker A\); its zero \(I\)-coordinates force \(x=0\). In the coordinate order \(J,I\), writing \(K=(K_J,I)^{\mathsf T}\), the relation \(AK=0\) gives

\[
A=
\begin{pmatrix}
B&-BK_J\\
-K_J^{\mathsf T}B&K_J^{\mathsf T}BK_J
\end{pmatrix},
\qquad B=A[J,J].
\]

Direct multiplication proves (9).

There is no need to refactor this principal matrix if a suitable old maximal minor has already been stored. Suppose \(A[R,J]\) is a retained invertible \(r\times r\) minor. For a compatible right-hand side \(y\), meaning \(K^{\mathsf T}y=0\), set

\[
x_I=0,\qquad
x_J=A[R,J]^{-1}y_R.
\tag{10}
\]

Then \(Ax=y\) and \(x=hy\). Indeed the selected columns span \(\operatorname{im}A\), and their selected rows determine their coefficients uniquely. This includes the usual elimination convention in which the complement of the pivot columns is the identity-row set of the stored kernel.

For a general right-hand side, apply (10) to \(P^{\mathsf T}y\), which is compatible because \(PK=0\). The result is still \(hy\), by (9). Thus arbitrary applications of the regular inverse can also be implemented using the same retained rank minor.

The preceding statement is an exact algebraic reuse rule. It requires the retained factor, its row and column permutations, and the stored kernel normalization to refer to the same original matrix.

## Exact residual series

Choose a constant basis consisting of an old nonsingular complement \(H\) followed by the full old kernel \(K\), separately in the two old character spaces. In that basis write

\[
M(t)=
\begin{pmatrix}
D_0+tD_1&tE\\
-tE^{\mathsf T}&tF
\end{pmatrix},
\qquad D_0\text{ invertible}.
\tag{11}
\]

Exact Schur elimination gives the alternating residual

\[
\boxed{
S(t)=tF+t^2E^{\mathsf T}(D_0+tD_1)^{-1}E.
}
\tag{12}
\]

Its coefficient matrices can be generated without a new factorization. Set

\[
Y_0=D_0^{-1}E,\qquad
Y_{j+1}=-D_0^{-1}D_1Y_j.
\tag{13}
\]

Then

\[
S(t)=tF+\sum_{j\ge0}t^{j+2}E^{\mathsf T}Y_j.
\tag{14}
\]

Only old-factor solves and multiplication by the physical perturbation occur in (13). Formula (7) is cheaper than constructing this entire series when two stages suffice.

The mixed character structure supplies a useful parity. Let \(\mathcal J\) act by \(+1\) on one old character and by \(-1\) on the other. The physical pencil obeys

\[
M(-t)=\mathcal J M(t)\mathcal J.
\]

Since the old complement and kernel bases were chosen separately in each character, their Schur residual obeys the same identity. Its odd coefficients join the two old characters; its even coefficients act within each character. In particular the second coefficient is block diagonal, which explains the separate forms \(H_A,H_D\).

## First pivot and further order

Choose a constant basis on the old kernel in which the rank-\(2r\) first-order form has a nonsingular block \(P_1\) and zero complementary block. In this basis write

\[
S(t)=t
\begin{pmatrix}
P_1+tP_2+\cdots&tE_2+t^2E_3+\cdots\\
-tE_2^{\mathsf T}-t^2E_3^{\mathsf T}+\cdots&
tQ_2+t^2Q_3+\cdots
\end{pmatrix}.
\tag{15}
\]

Eliminating the first block gives

\[
S_{\mathrm{next}}(t)
=t^2Q_2
+t^3\left(Q_3+E_2^{\mathsf T}P_1^{-1}E_2\right)
+O(t^4).
\tag{16}
\]

Therefore the second-stage form is exactly \(Q_2\), the second coefficient restricted to \(\ker F\). Third order already requires the correction displayed in (16). Restricting every later original coefficient to the last kernel, while omitting the earlier-pivot corrections, would not be an exact procedure.

The recursive rule is as follows. For the current alternating series, find its least nonzero order \(\nu\), factor out \(t^\nu\), and use a constant congruence to split a nonsingular principal block of its leading coefficient. The factored series has the form

\[
\begin{pmatrix}
P(t)&Q(t)\\
-Q(t)^{\mathsf T}&R(t)
\end{pmatrix},
\qquad
P(0)\text{ invertible},\quad Q(0)=R(0)=0.
\]

Keep the pivot rank and replace the current residual by

\[
t^\nu\left(R(t)+Q(t)^{\mathsf T}P(t)^{-1}Q(t)\right).
\tag{17}
\]

The generic rank is the sum of all retained pivot ranks plus the generic rank of the last residual. Every pivot rank is even. A zero coefficient at one intermediate order is not evidence of stabilization.

Different complement choices or kernel bases change the effective forms by the corresponding invertible congruences. The pivot ranks and the finite valuation data are intrinsic; a particular list of coefficient matrices need not be.

## Moving incoming image

For the nonic wall, let

\[
B(t):\Lambda^2\longrightarrow\Lambda^{11},
\qquad B(t)u=C(t)\wedge u.
\]

Restrict its source to the relevant merged character. Both \(M(t)\) and \(B(t)=B_0+tB_1\) are affine in the same physical coefficients. Oddness gives the exact chain identity

\[
M(t)B(t)=0.
\tag{18}
\]

Equivalently, its three coefficient identities are

\[
M_0B_0=0,\qquad M_0B_1+M_1B_0=0,\qquad M_1B_1=0.
\tag{19}
\]

In the constant \(H,K\) basis of (11), write \(B=(B_H,B_K)^{\mathsf T}\). Equations (11) and (18) imply

\[
B_H(t)=-(D_0+tD_1)^{-1}tE B_K(t),
\qquad S(t)B_K(t)=0.
\tag{20}
\]

Consequently

\[
d:=\operatorname{rank}_{\mathbb k(t)}B(t)
=\operatorname{rank}_{\mathbb k(t)}B_K(t).
\tag{21}
\]

The projected incoming matrix \(B_K(t)\) is affine because the basis was constant.

Choose \(d\) incoming columns \(L\) and \(d\) old-kernel coordinate rows \(I\) such that

\[
\Delta(t)=\det B_K(t)[I,L]\ne0
\quad\text{in }\mathbb k[t],
\tag{22}
\]

and let \(J\) be the other old-kernel coordinates. The pivot \(\Delta(0)\) is allowed to vanish. Normalize those incoming columns over \(\mathbb k(t)\) to make their rows \(I\) the identity, and complete them by the constant coordinate vectors \(H\cup J\). This is an invertible rational basis. Its incoming columns lie in the radical, so congruence gives

\[
\boxed{
M(t)\ \sim_{\mathbb k(t)}\
0_d\ \oplus\
M(t)[H\cup J,H\cup J].
}
\tag{23}
\]

This removes the entire moving incoming image by a fixed principal deletion from the constant-basis physical pencil. The retained matrix is still a linear alternating pencil; its exact Schur complement is \(S(t)[J,J]\). In particular

\[
\dim H^{11}_{\mathrm{generic}}
=\operatorname{corank}_{\mathbb k(t)}
M(t)[H\cup J,H\cup J].
\tag{24}
\]

If \(d\) equals the number of incoming source columns, the nonzero pivot (22) certifies the full incoming rank. Otherwise one must also certify that the remaining incoming columns lie in the rational span of the selected ones. A claimed generic incoming rank cannot be replaced by the rank of \(B(0)\) without evidence.

No saturation is needed for (23). If a regular limiting incoming lattice is desired separately, select \(d\) generically independent affine columns, use constant column changes to place the kernel of their constant term last, and divide those zero-constant columns by \(t\). The columns remain affine. The minimum valuation of their nonzero maximal minors starts at most \(d\) and decreases by the number of columns divided, so at most \(d\) such divisions produce a full-rank constant term. This limiting lattice removes \(d-\operatorname{rank}B(0)\) additional limiting directions when that difference is positive. It must not be identified with the physical incoming image at \(t=0\).

## Finite certificate

The [finite-order theorem](nonic-mixed-coupling-finite-order.md) applies to the retained linear pencil in (23). If its initial rank is \(2s_0\), every positive alternating Smith exponent is at most

\[
L=s_0+1.
\tag{25}
\]

The old nonsingular complement was retained, so \(2s_0\) is the known old rank. Thus the recursive obstruction procedure terminates after finitely many coefficient stages. The bound belongs to the linear pencil; the rational Schur entries themselves must not be treated as degree-one polynomials.

A compact rank certificate consists of the following data.

* Preserve the literal physical coefficient lists, field, basis order, and old rank factors and kernels.
* Preserve the actual incoming columns, the identities (19), a nonzero pivot (22), and any required full-span identities.
* Preserve each constant kernel change, each selected nonsingular leading pivot, its nonzero minor, and the finite series recurrence used for the next residual.
* Record the sum of pivot ranks and the resulting raw-nullity and cohomology upper bounds. If the desired upper bound is already attained, no further series stage is needed.

For a direct finite polynomial certificate, every principal \(2s\)-Pfaffian of the retained linear pencil has degree at most \(s\). A nonzero coefficient proves the corresponding generic rank. Vanishing through degree \(s\) proves that particular Pfaffian is identically zero; it does not prove all rank-\(2s\) minors vanish unless all of them are covered.

For a chosen principal minor retaining the old nonsingular complement, the Pfaffian Schur identity gives

\[
\operatorname{pf}M_{\mathrm{selected}}(t)
=\pm\operatorname{pf}(D_0+tD_1)\,
\operatorname{pf}S_{\mathrm{selected}}(t).
\tag{26}
\]

The first factor has nonzero constant term. Hence the leading valuation and nonvanishing supplied by the residual pivot procedure certify a nonzero polynomial Pfaffian of the actual retained linear pencil.

If this certificate is computed modulo \(251\), a nonzero modular coefficient of that polynomial minor lifts to a nonzero integer coefficient for the same integer physical coefficient lists. It therefore proves the characteristic-zero generic rank lower bound. Denominators introduced by old solves or incoming normalization are handled by their retained nonzero minors; they do not create independent physical parameters.

## Scope beyond the pilot

The method is uniform for odd-\(q\) walls with

\[
n=3q+4,\qquad p=q+2,
\]

because \(2p+q=n\), \(p\) is odd, the wall pairing is alternating, and the incoming map is again from degree \(p-q=2\). It supplies a finite certificate format for each \(q\), not a proof that a chosen coefficient family has the desired rank for every \(q\).

For a different wall \(n=2p+q\), the pairing has symmetry \((-1)^p\). If \(p\) is even it is symmetric, so the Schur and moving-incoming arguments survive with their corresponding signs, but the alternating Pfaffian bound and even-rank conclusions do not apply verbatim.

There is no general bound on the required order in terms of the old nullity alone. The delayed-lift example in the finite-order note has old nullity two and an arbitrarily late first nonzero obstruction, even with the mixed block pattern and an invertible partner. Therefore an assertion that all eighteen mixed characters disappear in two stages would require additional information about their actual exterior coefficients. The completed pilot supplies such information for its own orbit; the present reduction specifies what must be measured or proved for the remaining ones.
