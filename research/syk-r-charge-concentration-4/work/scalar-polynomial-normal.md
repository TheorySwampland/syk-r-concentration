# A genuine deformation closes scalar depth three at coefficient rank four

Date: 2026-11-01. Status: a new uniform derivation, pending independent review. For every odd \(q\ge9\), a nonempty actual-net open has no nonzero scalar-depth-three raw source of coefficient rank at most four. When \(q\equiv3\pmod4\), the same depth has complete generic raw injection. The even-dimensional spin-parameter case uses a genuine off-diagonal deformation, the full harmonic quotient, the determinantal tangent space, and a clean special fiber that also controls ramified branches.

The unit [entry](../ENTRY.md) was read in full. The fixed representation calculations below have arbitrary external multiplicities and therefore establish infinite physical families; they are not an enumeration of physical \((q,N)\) pairs. Higher scalar depths are not settled by this note.

## Actual scalar module and two auxiliary representations

Write \(q=2h+1\ge9\). The complete scalar depth-three source and target are

\[
B=(A_3)_2=S_2,
\qquad B'=(A_3)_4=S_4/\mathcal H_4,
\qquad S=\mathbb C[x,y,z],
\tag{1}
\]

where \(\mathcal H_4\) is the entire Cartan orbit of \(x^4\). Multiplication by \(\Delta=xz-y^2\) identifies \(B\) with \(B'\). Every operator below uses this complete quotient.

For even \(h\ge4\), take

\[
U=R_2\oplus(T\otimes L),
\qquad R_2=\operatorname{Sym}^4\mathbb C^2,
\qquad T=\operatorname{Sym}^1\mathbb C^2,
\qquad \dim L=h-2.
\tag{2}
\]

The dimension of \(L\) is even and at least two. Equip it with a symplectic form; its product with the alternating form on \(T\) is symmetric. Together with the invariant symmetric form on \(R_2\), this makes

\[
\Omega_*=xF-yH-zE
\tag{3}
\]

an actual alternating net of dimension \(q\). The entire auxiliary exterior square consists of \(\Lambda^2R_2\), \(R_2\otimes T\), and the two symmetry types inside \(T\otimes T\), with all multiplicities retained.

For odd \(h\ge5\), use the same construction with \(R_3=\operatorname{Sym}^6\mathbb C^2\) and \(\dim L=h-3\). Again every multiplicity is retained. These are the same actual orthogonal representation constructions used in [the scalar rank-three theorem](scalar-three-chain.md).

## Complete fixed-block kernel

Normalize the compound by \(\Delta^{-1}\) on (1). Its exact polynomial formula before quotienting is

\[
x^2FF-xyFH-xzFE+y^2HH+yzHE+z^2EE.
\tag{4}
\]

The source and target quotient are specified completely by the square matrix

\[
\left[\Delta S_2\ \middle|\ [t^0](x+2ty+t^2z)^4,\ldots,
[t^8](x+2ty+t^2z)^4\right]
\tag{5}
\]

in the full monomial basis of \(S_4\). Inverting (5) and retaining its first six coordinates gives the actual normalized map. There is no smaller target or selected harmonic relation.

The following table records the determinants of its complete highest multiplicity blocks. The first entry of each pair is twice the total spin. A zero determinant is accompanied by its full characteristic polynomial in that multiplicity block.

| Auxiliary type | Highest weight and determinant |
| --- | --- |
| \(\Lambda^2R_2\) | \(10:16/7;\ 8:-24/7;\ 6:-32256/245;\ 4:0\) with characteristic polynomial \(t(t-32/7)\); \(2:3072/35\) |
| \(R_2\otimes T\) | \(9:-4/7;\ 7:-40/7;\ 5:192/35;\ 3:-288/35;\ 1:0\) with characteristic polynomial \(t(t-2)\) |
| \(T\otimes T\) | \(6:-1/7;\ 4:-1;\ 2:-1;\ 0:1\) |
| \(\Lambda^2R_3\) | \(14:12/7;\ 12:-72/7;\ 10:-20736/49;\ 8:-1152/49;\ 6:-663552/343;\ 4:2880/49;\ 2:102912/49\) |
| \(R_3\otimes T\) | \(11:-6/7;\ 9:-72/7;\ 7:144/7;\ 5:-192/7;\ 3:-16/7;\ 1:8/7\) |

Every highest block has dimension at most four. The full exact block matrices and the coefficient formula (5) are retained in [scalar-polynomial-normal.json](scalar-polynomial-normal.json); [the symbolic script](scalar-polynomial-normal.py) constructs them by the actual raising operators and verifies that each normalized image lies in its complete highest space. This is a calculation of the fixed representation types with arbitrary multiplicities, not a list of physical exterior-rank instances.

For the even-\(h\) witness, put

\[
P_2(x,y,z)=(zu^2-2yuv+xv^2)^2
\in R_2\otimes S_2.
\tag{6}
\]

It satisfies \(\Omega_*P_2=0\), and its five coefficient vectors span \(R_2\). The table shows that the complete kernels are

\[
\ker K_{\Lambda^2R_2}=\{P_2\wedge v:v\in R_2\},
\qquad
\ker K_{R_2\otimes T}=P_2\otimes T,
\qquad
\ker K_{T\otimes T}=0.
\tag{7}
\]

Indeed the displayed polynomial kernels have dimensions five and two, respectively, and occupy exactly the unique zero highest blocks in the table. Hence, after restoring \(L\), the entire scalar-depth-three kernel is

\[
\boxed{\ker K_{\Omega_*}=\{P_2\wedge v:v\in U\}.}
\tag{8}
\]

If \(v\in R_2\setminus\{0\}\), this tensor has coefficient rank four. If \(v\notin R_2\), its coefficient rank is five: the map \(R_2\to\Lambda^2U\), \(w\mapsto w\wedge v\), is then injective. Therefore the complete projective rank-at-most-four special fiber is exactly

\[
\boxed{Y=\mathbb P(R_2),\qquad [v]\longmapsto[P_2\wedge v].}
\tag{9}
\]

In contrast, every block in the odd-\(h\), \(R_3\)-based witness is invertible. Thus that witness already has complete scalar-depth-three injection, without a coefficient-rank restriction.

## Actual off-diagonal direction and the full rank tangent

Return to (2). Choose a nonzero \(\ell\in L\). An arbitrary

\[
D(x,y,z):R_2\longrightarrow T\otimes\mathbb C\ell,
\qquad D\in S_1\otimes\operatorname{Hom}(R_2,T),
\tag{10}
\]

has thirty coefficients. Complete it with the negative adjoint block to obtain an actual skew-adjoint net direction \(\dot\Omega_D\). The remaining blocks are zero. This defines the actual family \(\Omega_\varepsilon=\Omega_*+\varepsilon\dot\Omega_D\).

For \(v\ne0\), write \(a_v=P_2\wedge v\), let \(K_v=v\wedge R_2\), and let \(S_v\subset B\) be the four-dimensional body coefficient span of \(a_v\). If \(a_v+\varepsilon a_1\) remains of coefficient rank at most four to first order, its tangent condition is

\[
a_1\in K_v\otimes B+\Lambda^2U\otimes S_v.
\tag{11}
\]

The cross block \(R_2\otimes T\otimes\ell\) is disjoint from \(K_v\). Thus its component of any allowed repair lies in

\[
(R_2\otimes T)\otimes S_v,
\tag{12}
\]

of dimension forty. The first normal in this block is, up to a fixed irrelevant overall sign,

\[
N_v(D)=-\Omega_{R_2}v\otimes D(P_2)
\quad\text{in }(R_2\otimes T)\otimes B'.
\tag{13}
\]

No other old auxiliary block can contribute to this projected repair equation, because the old net is block diagonal. Accordingly the relevant obstruction is the class of (13) modulo the actual image of (12), not merely its unprojected nonvanishing.

This quotient is smaller than the full compound cokernel: it permits only repairs tangent to the rank-at-most-four variety. In fact the full kernel-to-cokernel first normal at this witness vanishes for every actual skew-adjoint direction. For any two old kernel vectors \(P_2\wedge v,P_2\wedge w\), the pointwise auxiliary pairing gives

\[
\langle P_2\wedge w,\dot\Omega P_2\wedge\Omega_*v\rangle=0,
\]

because \(\langle P_2,\dot\Omega P_2\rangle=0\) by skew-adjointness and \(\langle P_2,\Omega_*v\rangle=0\) by \(\Omega_*P_2=0\). The actual body Frobenius pairing preserves this polynomial zero. Since (8) is the entire kernel and the compound is self-adjoint for the complete auxiliary/body pairing, the first derivative therefore lies in the full old image. The six conditions below say precisely that such unrestricted repairs cannot be chosen in the constrained subspace (12). No nonzero full-cokernel first normal is asserted or needed in this proof.

## Six independent normal conditions at the highest vector

Let \(f_i=u^{4-i}v^i\), and choose the highest point \(v=f_0\). Formula (6) has coefficients

\[
(z^2,-4yz,2xz+4y^2,-4xy,x^2),
\]

so

\[
S_{f_0}=\langle x^2,xy,xz+2y^2,yz\rangle.
\tag{14}
\]

Write the coefficients of (10) as \(d^a_{i,L}\), meaning that the coefficient of the body linear form \(L\in\{x,y,z\}\) in the \(t_a\)-component of \(Df_i\) is \(d^a_{i,L}\), \(a=0,1\).

The actual repair map on (12) is injective. Its source dimensions by total weights \(9,7,5,3,1,-1,-3,-5,-7\) are

\[
1,3,5,7,8,7,5,3,1,
\]

and each weight block has full column rank. The exact matrices from (4)–(5), their nonzero selected maximal minors, and the annihilating target functionals are retained in the same artifact.

Modulo this forty-dimensional repair image, the thirty normal columns have rank six. A complete independent list of their vanishing conditions is

\[
\begin{aligned}
L_5={}&d^0_{1,x}+\tfrac14d^0_{2,y}+\tfrac14d^1_{2,x}
+d^0_{3,z}+d^1_{3,y}+\tfrac58d^1_{4,z},\\
L_{3,1}={}&d^0_{0,x}+2d^0_{2,z}+2d^1_{2,y},\\
L_{3,2}={}&d^0_{1,y}+d^1_{1,x}-d^0_{2,z}-d^1_{2,y}+d^1_{3,z},\\
L_1={}&d^0_{0,y}+d^1_{0,x}-4d^0_{1,z}-4d^1_{1,y}+6d^1_{2,z},\\
L_{-1}={}&d^0_{0,z}+d^1_{0,y}-4d^1_{1,z},\\
L_{-3}={}&d^1_{0,z}.
\end{aligned}
\tag{15}
\]

The subscripts are the resulting total target weights. At weight three, the two displayed conditions are independent; all other displayed weights contribute one. The exact cokernel functionals yielding (15) vanish on the complete repair matrices, so (15) retains every first-order correction allowed by (11).

For clarity, the full weight counts are

| Target weight | Target dimension | Repair rank | Additional normal rank |
| --- | --- | --- | --- |
| \(9\) | 1 | 1 | 0 |
| \(7\) | 3 | 3 | 0 |
| \(5\) | 6 | 5 | 1 |
| \(3\) | 9 | 7 | 2 |
| \(1\) | 11 | 8 | 1 |
| \(-1\) | 11 | 7 | 1 |
| \(-3\) | 9 | 5 | 1 |
| \(-5\) | 6 | 3 | 0 |
| \(-7\) | 3 | 1 | 0 |
| \(-9\) | 1 | 0 | 0 |

Thus the joint image has dimension forty-six, with normal quotient dimension six. All displayed values are consequences of one fixed complete representation calculation; they remain unchanged for every permitted external multiplicity \(L\).

## Uniformity over every literal source

The spaces \(S_v\) form a rank-four vector bundle on \(\mathbb P(R_2)\): under the nondegenerate coefficient pairing from (6), they are the hyperplanes in the five-dimensional harmonic quadratic space annihilating \(v\). The repair maps (12) form an equivariant vector-bundle map to a constant sixty-dimensional target.

Its rank-deficient locus is closed and Borel-stable. A nonempty such locus would contain the unique Borel-fixed point \([f_0]\) of \(\mathbb P(R_2)\), contradicting the full repair rank just proved. Therefore the repair map is injective at every \([v]\), and its cokernels form a rank-twenty bundle.

The induced normal maps from the full thirty-dimensional direction space to this cokernel bundle are likewise equivariant. The locus where their rank is at most five is closed and Borel-stable, hence would again contain \([f_0]\). Equation (15) excludes it. Thus

\[
\boxed{\operatorname{rank}\bigl(D\mapsto[N_v(D)]\bigr)\ge6
\quad\text{for every }[v]\in\mathbb P(R_2).}
\tag{16}
\]

The incidence of pairs \((D,[v])\) with zero obstruction has dimension at most \(30-6+4=28\). Projection from the projective factor is proper, so its image is a proper closed subset of the thirty-dimensional direction space. Consequently one nonempty open of actual off-diagonal directions has no rank-four first-order lift at any point of (9).

## The special fiber is clean, including ramified branches

A tangent-only assertion would not suffice if an escaping branch could be ramified. Here the complete kernel (8) supplies the additional clean-fiber condition.

At \(a_v\), an old kernel direction is \(P_2\wedge w\), \(w\in U\). If \(w\notin R_2\), its cross-block body coefficients span the full five-dimensional harmonic space, and their image modulo \(S_v\) is nonzero. It fails (11). Every \(w\in R_2\) gives a tangent direction to the family (9). Hence

\[
\boxed{\ker K_{\Omega_*}\cap T_{a_v}(\operatorname{rank}\le4)
=\{P_2\wedge w:w\in R_2\}.}
\tag{17}
\]

The rank-four stratum is smooth, the special fiber (9) is smooth, and (17) identifies its entire scheme-theoretic tangent. Thus the fiber is a clean intersection of the rank variety with the old linear kernel.

Here is the local argument that retains ramification. Choose local coordinates \((y,z)\) on the smooth rank-four stratum, with the special fiber given by \(z=0\). The derivative of the old equation in the normal \(z\) directions is injective by (17). If a formal branch had \(\varepsilon=t^m\), the first nonzero normal coordinate \(z(t)\) could not have order less than \(m\): its coefficient would lie in the kernel of that injective derivative. At order \(m\), the equation would require exactly a rank-tangent repair of \(N_v(D)\), contrary to the chosen direction from (16). This argument allows arbitrary lower-order movement in \(y(t)\) along the special fiber.

Therefore no branch of rank-at-most-four raw sources dominates the parameter line through \(\varepsilon=0\). The projective bad-source incidence is proper over that line, so a nonempty parameter open has no nonzero such source. This is an actual deformation conclusion, not only a first-order diagnostic.

## Generic scalar-depth-three projection

For even \(h\ge4\), the preceding actual family supplies a witness to absence of rank-at-most-four sources in the entire scalar-depth-three module. Proper projection of the projective bad-source incidence to full actual-net space gives a nonempty Zariski-open set with this absence.

For odd \(h\ge5\), the complete fixed-block table already supplies full injection at the \(R_3\)-based witness, hence a nonempty generic full-injection open. The witness families need not themselves lie in other required generic opens; their complements are genuine opens in the same irreducible space of original alternating matrices.

Project a full raw source to the scalar depth-three block and apply an arbitrary functional on its complete symplectic multiplicity factor. This preserves the actual equation and cannot increase coefficient rank. The simultaneous statement is therefore:

**Theorem.** For every odd \(q\ge9\), one nonempty actual-net open satisfies

\[
\boxed{
K_\Omega a=0,\quad t(a)\le4
\quad\Longrightarrow\quad
\operatorname{pr}_{b=0,\ s=3}a=0.}
\tag{18}
\]

For \(q\equiv3\pmod4\), \(q\ge11\), this depth has complete generic injection, so its projection vanishes for every raw source without a rank bound.

This does not settle the scalar depths \(s\ge4\), including higher-degree polynomial multiples \(fP_2\wedge v\) at the special reducible witness. Their harmonic target and determinantal tangent must be retained separately. No eta boundary, primitive repair, higher corrected differential, or full RC conclusion is removed by (18).
