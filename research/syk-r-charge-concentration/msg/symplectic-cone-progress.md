# Symplectic cone at the next critical dimension

Date: 2026-10-06. Frozen exploratory source for fresh complete review. The exact kernel, shift invariance, and pure-type obstruction were independently derived by the `matching_probe` child in the [type report](symplectic-type-probe.md). The two-volume rank formula was independently derived by the `width_literature` branch and its `symplectic_rank` child in the [primitive-block proof](../work/symplectic-two-volume-rank.md); the branch also directly audited the separate homological Lefschetz proof below. No unrestricted strong existence theorem or new RC range is claimed.

## Result

For the fixed symplectic slice
\[
q=2k+1\ge3,\quad N=3q+2,\quad
V=W\oplus\mathbb Cz,\quad \dim W=3q+1=2m,\quad m=3k+2,
\]
\[
C=\eta+z\omega^k,\qquad \eta\in\Lambda^qW,
\]
the strong endpoint question is exactly nondegeneracy of a symmetric quadratic form on
\[
\Lambda^qW/(\omega^kW+\mathbb C\eta).
\]
The quotient is valid with its displayed dimension when \(\eta\notin\omega^kW\). The unrestricted question remains open here.

Two narrower conclusions are rigorous.

* A holomorphic plus antiholomorphic choice fails for every odd \(q\ge5\), even after adding any \(\omega^k\ell\). At \(q=5\) it leaves at least \(2200\) endpoint cohomology classes beyond the incoming boundary.
* A two-volume specialization gives the exact residual rank
  \[
  2\binom{2q+1}{q}-4q-3.
  \]
  It supplies a genuine generic rank lower bound in the entire symplectic slice. In that specialization, the induced symplectic power on old homology is already an isomorphism: all remaining endpoint classes come from the old first-gap homology.

The degree being studied is \(p=q+1=(N-q)/2\), an allowed zero-index endpoint of the fixed closed GCW window. Thus failure of a strong endpoint witness does not refute either RC or GCW. Success at this one dimension would likewise not prove universal RC.

## Exact reduction

Write \(L=\omega\wedge-\). Linear symplectic Lefschetz gives an isomorphism
\[
A=L^k:\Lambda^{q+1}W\longrightarrow\Lambda^{2q}W,
\]
because \(m-(q+1)=k\). For \(v\in\Lambda^qW\), put
\[
B_\eta(v)=\eta v,\qquad
F_\eta(v)=A^{-1}(\eta v),\qquad
R_\eta(v)=\eta F_\eta(v).
\]
The final output has degree \(2q+1\), dual to degree \(q\) on \(W\). Under the corresponding top-wedge pairings, the full middle map has block form
\[
\begin{pmatrix}A&B_\eta\\ B_\eta^t&0\end{pmatrix},
\]
up to the harmless consistent signs used to identify the two summands with their duals. Its Schur complement is \(-B_\eta^tA^{-1}B_\eta\). In particular,
\[
\operatorname{rank}d_C^{q+1}
=\binom{3q+1}{q+1}+\operatorname{rank}R_\eta.
\]

These assertions can be checked without choosing any pairing sign. Write an input as \(u+zv\), with \(u\in\Lambda^{q+1}W\), \(v\in\Lambda^qW\). Then
\[
C(u+zv)=\eta u+z(L^ku-\eta v).
\]
Hence projection onto \(v\) identifies the full kernel with \(\ker R_\eta\), with inverse \(v\mapsto F_\eta(v)+zv\).

The symmetric pairing itself can be written
\[
S_\eta(v,w)=\int_W F_\eta(v)\,\eta w
=\int_W F_\eta(v)L^kF_\eta(w).
\]
The equality proves symmetry because \(q+1\) is even. Its associated map differs from \(R_\eta\), under a chosen wedge duality, at most by a common sign.

The incoming boundaries correspond exactly to
\[
K_\eta=L^kW+\mathbb C\eta\subseteq\ker R_\eta.
\]
Indeed \(F_\eta(L^kw)=\eta w\), \(F_\eta(\eta)=0\), and \(\eta^2=0\). Thus
\[
\boxed{H_C^{q+1}\simeq\ker R_\eta/K_\eta.}
\]
For \(\eta\notin L^kW\), the incoming map \(C:V\to\Lambda^{q+1}V\) is injective and \(\dim K_\eta=N\). Consequently
\[
\operatorname{corank}d_C^{q+1}
=\operatorname{corank}R_\eta
=N+h_C^{q+1}.
\]
If \(\eta\in L^kW\), then \(\dim K_\eta=N-1\); this exceptional subspace must not be silently assigned an \(N\)-dimensional boundary.

## Parameter quotient and primitive condition

For any \(\ell\in W\),
\[
F_{\eta+L^k\ell}(v)=F_\eta(v)+\ell v.
\]
Since \(\eta\ell=-\ell\eta\), the two cross terms cancel in the residual operator:
\[
\boxed{R_{\eta+L^k\ell}=R_\eta,
\qquad K_{\eta+L^k\ell}=K_\eta.}
\]
Thus the quadratic matrix depends only on \(\eta\bmod L^kW\), and the fixed radical \(L^kW\) can be removed before studying its moving radical line \(\mathbb C[\eta]\). This is the algebraic effect of replacing \(z\) by \(z+\ell\).

A nonzero top primitive component of \(\eta\) is necessary for strong success. More generally, suppose
\[
\eta\in L^a\Lambda^{q-2a}W,
\qquad 1\le a\le k.
\]
Then \(C=L^a\kappa\) for a nonzero odd form \(\kappa\) of degree \(d=q-2a\), and \(\kappa^2=0\). Therefore
\[
\kappa\Lambda^{q+1-d}V\subseteq\ker d_C^{q+1}.
\]
Fix a nonzero coefficient \(\kappa_I\) and restrict its multiplication matrix to columns indexed by \((q+1-d)\)-subsets disjoint from \(I\), and rows obtained by adjoining \(I\). This is a diagonal minor with nonzero diagonal coefficient \(\kappa_I\). It proves
\[
\operatorname{corank}d_C^{q+1}
\ge\binom{N-d}{q+1-d},
\qquad
h_C^{q+1}\ge\binom{N-d}{q+1-d}-N>0.
\]
For the final positivity, let \(r=2a+1\ge3\) and \(n=N-d=4k+4+2a\). We have \(3\le r\le n/2\), so \(\binom nr\ge\binom n3\ge\binom{4k+6}3>6k+5=N\). The bound subtracts at most \(N\) incoming dimensions and remains valid in the exceptional case above. In particular, \(\eta\in L\Lambda^{q-2}W\) cannot succeed. Generic mixed \(\eta\) avoids this subspace, so this is not an obstruction to the whole slice.

An exact inverse is available for further calculations. In the primitive decomposition
\[
\Lambda^{q+1}W=\bigoplus_{j=0}^{k+1}L^jP^{2k+2-2j},
\]
let \(P_j\) be the source projector and normalize the lowering operator \(\Lambda\) by
\[
\Lambda L^a\rho_\ell=a(m-\ell-a+1)L^{a-1}\rho_\ell.
\]
Then
\[
F_\eta(v)=\sum_{j=0}^{k+1}
\left(\frac{j!}{(k+j)!}\right)^2P_j\Lambda^k(\eta v).
\]
The projectors are polynomials in \(L\Lambda\), with distinct eigenvalues \(j(k+j+1)\). This inversion formula supplies no positivity statement. The Lefschetz pairing in \(S_\eta\) is not a positive definite inner product, and injectivity of \(B_\eta\) modulo its elementary kernel would not establish nondegeneracy of the image pairing.

## Exact first-gap dependency

Write \(H_\eta\) for the wedge cohomology on \(W\), and \(a=\omega^k\). The physical cone sequence at degree \(q+1\) is
\[
0\longrightarrow
\operatorname{coker}\bigl(a:H_\eta^1\to H_\eta^q\bigr)
\longrightarrow H_C^{q+1}
\longrightarrow
\ker\bigl(a:H_\eta^{q+1}\to H_\eta^{2q}\bigr)
\longrightarrow0.
\]
The condition \(H_\eta^1=0\) is nonempty Zariski-open: two nonzero pure components \(\eta_X+\eta_Y\) on a decomposition with sufficiently large halves already make \(\eta:W\to\Lambda^{q+1}W\) injective, as checked below. On that open,
\[
\boxed{h_C^{q+1}=h_\eta^q+
\operatorname{nullity}\bigl(\omega^k:H_\eta^{q+1}\to H_\eta^{2q}\bigr).}
\]
Exterior duality on dimension \(3q+1\) makes the latter a square paired symmetric map. Therefore generic strong success of this fixed slice requires both:

* first-gap exactness \(H_\eta^q=0\) in dimension \(3q+1\);
* nondegeneracy of the induced \(\omega^k\) pairing on \(H_\eta^{q+1}\).

The construction does not bypass the preceding first-gap problem. Its second condition is a separate homological Lefschetz assertion, which ordinary Lefschetz on the exterior algebra does not establish for arbitrary \(\eta\).

## Pure type obstruction

Let \(W=X\oplus Y\), \(\dim X=\dim Y=m=3k+2\), with \(\omega\) of type \((1,1)\), and suppose
\[
\eta=\eta_X+\eta_Y,
\qquad 0\ne\eta_X\in\Lambda^qX,
\quad0\ne\eta_Y\in\Lambda^qY.
\]
The source bitype \((k,k+1)\) contains the kernel
\[
\ker(\eta_X:\Lambda^kX\to\Lambda^{m-1}X)
\otimes
\ker(\eta_Y:\Lambda^{k+1}Y\to\Lambda^mY)
\]
of \(B_\eta\), with dimension at least
\[
\left(\binom mk-m\right)
\left(\binom m{k+1}-1\right).
\]
The swapped bitype supplies a disjoint second copy. These vectors remain independent modulo \(K_\eta\). In fact \(\eta\) has extreme bitypes distinct from both copies, and \(B_\eta(L^kw)=0\) implies \(\eta w=0\) by the Lefschetz isomorphism. The cross bitypes in \(\eta(w_X+w_Y)\) force \(w_X=w_Y=0\), since both pure components are nonzero.

Consequently
\[
\boxed{h_C^{q+1}\ge
2\left(\binom{3k+2}{k}-(3k+2)\right)
\left(\binom{3k+2}{k+1}-1\right).}
\]
It is positive for \(k\ge2\). The values for \(q=5,7,9\) are \(2200,101332,3949974\). The proof requires no complex conjugation, so it includes a holomorphic form plus its antiholomorphic conjugate. Shift invariance extends it after every addition \(\omega^k\ell\).

The bound is zero at \(q=3\) and does not exclude every pure-type choice there. If only one pure component is nonzero, a separate bitype argument gives
\[
\operatorname{rank}R_\eta\le\binom mq,
\qquad h_C^{q+1}\ge\binom{2m}{q}-\binom mq-(2m+1)>0,
\]
including \(q=3\). The full details are in the [type report](symplectic-type-probe.md).

## A symbolic generic rank lower bound

Split
\[
W=X_0\oplus Y_0\oplus T,
\qquad \dim X_0=\dim Y_0=q,\quad \dim T=q+1,
\]
and take Darboux pairs \(a_i,b_i\) between \(X_0,Y_0\), with a symplectic form \(\omega_T\) on \(T\). Put
\[
\omega=\sum_{i=1}^q a_ib_i+\omega_T,
\qquad \eta=A+B,
\quad A=a_1\cdots a_q,\quad B=b_1\cdots b_q.
\]
In this specialization, \(H_\eta^1=0\), and \(\eta\notin L^kW\). The first statement follows either from the cross-type argument or from the following cohomology computation; the second follows from its pure extreme bitypes.

The one-volume differential on a \(q\)-dimensional space pairs \(1\) with its volume and has cohomology \(\bigoplus_{i=1}^{q-1}\Lambda^i\). Künneth therefore identifies the active cohomology with the interior bidegrees
\[
E=\bigoplus_{1\le a,b\le q-1}\Lambda^aX_0\otimes\Lambda^bY_0,
\]
and the full old cohomology is \(E\otimes\Lambda T\). The cross-symplectic form acts on \(E\) by its ordinary wedge operator followed by projection onto these interior bidegrees: a term reaching bidegree \(q\) in either factor is an incoming boundary.

This projected operator is itself Lefschetz, centered at total degree \(q\). To see this, choose the ordinary symplectic primitive basis on \(X_0\oplus Y_0\) separately in each bidegree. A primitive vector of bidegree \((a,b)\), \(a+b\le q\), generates a string running from \((a,b)\) to \((q-b,q-a)\). If \(a,b\ge1\), the whole string lies in \(E\). If at least one of \(a,b\) is zero, deleting the first and last entries leaves exactly its intersection with \(E\); strings of length at most two disappear. Every retained string is still symmetric around degree \(q\), and the projected raising map is nonzero between its successive entries. The full primitive string decomposition is direct, so these retained strings decompose \(E\).

Each retained string admits the standard finite-dimensional \(\mathfrak{sl}_2\) structure with this raising operator. Tensoring with the ordinary Lefschetz decomposition on \(\Lambda T\) and using the characteristic-zero tensor decomposition of \(\mathfrak{sl}_2\) modules proves Lefschetz for the sum \(\omega\), centered at
\[
q+(q+1)/2=(3q+1)/2=m.
\]
Since \(q+1=m-k\), this proves the actual homological isomorphism
\[
\omega^k:H_\eta^{q+1}\overset\sim\longrightarrow H_\eta^{2q}.
\]
The cone sequence now gives \(h_C^{q+1}=h_\eta^q\). The old Hilbert polynomial is
\[
\bigl((1+t)^q-1-t^q\bigr)^2(1+t)^{q+1},
\]
whose degree-\(q\) coefficient is
\[
h_\eta^q=\binom{3q+1}{q}-2\binom{2q+1}{q}+q+1.
\]
Subtracting this and the \(N=3q+2\) incoming dimensions from the residual dimension gives
\[
\boxed{\operatorname{rank}R_{A+B}=2\binom{2q+1}{q}-4q-3.}
\]
It equals \(55\) at \(q=3\) and \(901\) at \(q=5\). A separate [actual exterior-matrix computation](symplectic-two-volume-q3-check.py) at \(q=3\), modulo \(1009\), gave residual rank \(55\); the proof above is symbolic and does not use this finite check. The independent [primitive-block proof](../work/symplectic-two-volume-rank.md) also identifies the exact special radical as \(\ker(\eta\wedge-)\oplus L^kW\), consistent with the absence of any extra homological pairing kernel here.

Rank openness in the affine \(\eta\)-space therefore gives, for generic unrestricted mixed \(\eta\),
\[
\boxed{\operatorname{rank}d_C^{q+1}\ge
\binom{3q+1}{q+1}+2\binom{2q+1}{q}-4q-3.}
\]
Equivalently, generic residual corank is at most
\[
\binom{3q+1}{q}-2\binom{2q+1}{q}+4q+3.
\]
Together with the forced radical, its current rigorous bounds are
\[
N\le\operatorname{corank}R_\eta
\le\binom{3q+1}{q}-2\binom{2q+1}{q}+4q+3.
\]
The upper bound is far above \(N\); it is a constructive rank bound, not a universal excess-kernel assertion. In particular, the exact two-volume calculation should not be mistaken for the generic rank.

## Remaining question

The existing [all-dimension cubic result](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) gives a strong form at \((N,q)=(11,3)\). In this cubic case a generic hyperplane coefficient is an arbitrary nondegenerate two-form, hence can be carried to the fixed \(\omega\) by a linear change of the old variables. Intersecting these two nonempty opens shows that the present fixed symplectic slice does have generic strong success for \(q=3\). Thus there is no structural failure valid for all odd \(q\) in the ansatz itself.

For \(q\ge5\), fixing the coefficient to the special power \(\omega^k\) is a much stronger restriction than choosing a general \((q-1)\)-form. No argument here proves that the induced symmetric quotient form is generically nondegenerate, and no argument proves universal extra kernel for unrestricted mixed \(\eta\). A successful construction must introduce enough mixed type to remove the old first-gap classes while retaining or restoring the homological Lefschetz isomorphism. Primitive inversion is explicit, but positivity alone does not supply either of these two requirements.
