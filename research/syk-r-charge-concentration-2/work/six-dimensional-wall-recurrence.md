# Six-dimensional wall recurrence

Date: 2026-10-20. Status: direct conditional recurrence, not independently reviewed. The unit's `ENTRY.md` was read in full. No matrix was constructed.

The six-variable symplectic extension has an exact four-block recurrence on old cohomology. Its second and third blocks contain actual connecting corrections; their coefficients cannot be chosen independently. The recurrence also exposes an old balanced endpoint which the usual lower-degree gap does not remove.

## Setting

Let \(q\ge3\) be odd, \(t\in\{1,2\}\), \(p=q+t\), and \(\dim V=n=2p+q\). Let \(W\) be symplectic of dimension six, with quadratic form \(\omega\). Put

\[
Q=q+2,\qquad p'=p+2,\qquad n'=n+6=2p'+Q,
\]

and use actual independent old-space forms

\[
C'=\alpha+\beta\omega+\gamma\omega^2+\delta\omega^3,
\quad
\deg(\alpha,\beta,\gamma,\delta)=(Q,Q-2,Q-4,Q-6).
\tag{1}
\]

A negative-degree coefficient is zero. In particular \(\delta=0\) when \(q=3\).

All coefficients in (1) have odd degree, so multiplication by \(C'\) squares to zero without an extra compatibility equation.

Symplectic primitive decomposition gives

\[
\Lambda W
=\bigoplus_{j=0}^3 P^j(W)\otimes
\mathbb C[u]/(u^{4-j}),
\qquad \deg u=2,
\]

with multiplicities \(1,6,14,14\). On the \(j\)-th multiplicity complex the actual differential is

\[
D_j=\alpha+\beta u+\gamma u^2+\delta u^3
\pmod {u^{4-j}}.
\tag{2}
\]

The old-space degree in the wall source at position \(r\) is \(p+2-j-2r\).

## Transfer to old cohomology

Write \(H^a=H_\alpha^a(V)\). Choose a contraction of the finite \(\alpha\)-complex onto its cohomology: maps \(i,\pi,h\) satisfying

\[
\alpha h+h\alpha=1-i\pi,\qquad
\pi i=1,\qquad h^2=hi=\pi h=0.
\]

Here \(h\) lowers degree by \(Q\). Such a contraction is obtained by choosing complements to boundaries and cycles in each degree.

Define operators on the actual old cohomology by

\[
\begin{aligned}
b_1&=\pi\beta i,\\
b_2&=\pi(\gamma-\beta h\beta)i,\\
b_3&=\pi(\delta-\beta h\gamma-\gamma h\beta
                +\beta h\beta h\beta)i.
\end{aligned}
\tag{3}
\]

Their old-space degrees are \(Q-2,Q-4,Q-6\). Each string (2) is homotopy equivalent to

\[
u b_1+u^2b_2+u^3b_3
\quad\text{on }H^\bullet[u]/(u^{4-j}).
\tag{4}
\]

This finite transfer follows by expanding
\(\pi\Delta(1+h\Delta)^{-1}i\), where
\(\Delta=\beta u+\gamma u^2+\delta u^3\).
The series terminates because \(u^{4-j}=0\). The corresponding cycle lift is \((1+h\Delta)^{-1}i\), so (4) preserves the incoming quotient as well as cycles.

The signs can also be checked without a perturbation convention. For
\(y=(1+h\Delta)^{-1}ix\), the equation \(y=ix-h\Delta y\), the contraction identity, and \((\alpha+\Delta)^2=0\) imply
\[
(1+h\Delta)(\alpha+\Delta)y
=i\pi\Delta y.
\]
Thus the lifted differential is exactly
\(\pi\Delta(1+h\Delta)^{-1}i\). Its successive terms are
\(\pi\Delta i-\pi\Delta h\Delta i+\pi\Delta h\Delta h\Delta i\), giving (3).
The full transferred contraction uses
\[
i'=(1+h\Delta)^{-1}i,\qquad
\pi'=\pi(1+\Delta h)^{-1},\qquad
h'=(1+h\Delta)^{-1}h,
\]
and satisfies
\((\alpha+\Delta)h'+h'(\alpha+\Delta)=1-i'\pi'\).
No cyclic choice of \(h\) is needed for any nullity formula below.

The individual expressions in (3) depend on the chosen contraction, but the resulting cohomology and all nullities below do not. In particular \(b_2\) is not simply multiplication by \(\gamma\), and \(b_3\) is not simply multiplication by \(\delta\).

## Exact wall formula under the old gap

Assume

\[
H_\alpha^a=0\qquad(a\le p-2).
\tag{5}
\]

Top-wedge duality then also gives \(H_\alpha^a=0\) for \(a\ge p+q+2\). The inherited RC range supplies (5) on a nonempty full coefficient open for \(\alpha\): its interaction order is \(Q\), its dimension is \(3Q+2t-6\), and its lower closed-window endpoint is \(p-1\). This does not imply vanishing at that endpoint.

Set

\[
A=H^{p-1},\quad B=H^p,\quad E=H^{p+1},\quad F=H^{p+2}.
\]

Use top-wedge duality to label the corresponding high-degree groups by

\[
A^\vee=H^{p+q+1},\quad
B^\vee=H^{p+q},\quad
E^\vee=H^{p+q-1},\quad
F^\vee=H^{p+q-2}.
\]

These labels denote the canonical nondegenerate pairings, not independently chosen vector spaces. Form the following actual transferred operators:

\[
\begin{aligned}
M_2 &: B\longrightarrow B^\vee,
&M_2&=b_1,\\[2mm]
M_1 &: E\oplus A\longrightarrow A^\vee\oplus E^\vee,
&M_1&=
\begin{pmatrix}
b_1|_E&0\\
b_2|_E&b_1|_A
\end{pmatrix},\\[2mm]
M_0 &: F\oplus B\longrightarrow B^\vee\oplus F^\vee,
&M_0&=
\begin{pmatrix}
b_2|_F&b_1|_B\\
b_3|_F&b_2|_B
\end{pmatrix}.
\end{aligned}
\tag{6}
\]

Then

\[
\boxed{\;
h_{C'}^{p+2}
=14\dim A+14\dim\ker M_2
+6\dim\ker M_1+\dim\ker M_0.
\;}
\tag{7}
\]

To prove (7), apply (5) to the wall source of (4). The surviving positions are:

| Primitive degree | Surviving source position | Surviving target position |
| --- | --- | --- |
| \(j=0\) | \(r=0:F,\ r=1:B\) | \(r=2:B^\vee,\ r=3:F^\vee\) |
| \(j=1\) | \(r=0:E,\ r=1:A\) | \(r=1:A^\vee,\ r=2:E^\vee\) |
| \(j=2\) | \(r=0:B\) | \(r=1:B^\vee\) |
| \(j=3\) | \(r=0:A\) | none |

Their differentials are exactly (6). The incoming total degree is \(p'-Q=t\). Every old degree in that incoming term is at most \(t\le p-2\), so the transferred incoming term is zero. Thus its actual incoming boundaries have already been removed by the contraction; no raw kernel is being mistaken for cohomology. Taking the primitive multiplicities proves the formula.

The raw wall kernel consequently satisfies

\[
\dim\ker(C':\Lambda^{p+2}\to\Lambda^{p+q+4})
\le \binom{n+6}{t}
+14\dim A+14\dim\ker M_2
+6\dim\ker M_1+\dim\ker M_0.
\tag{8}
\]

Equality in the incoming term holds whenever the actual incoming map is injective. Such injectivity is not needed for this upper bound.

## General corank compression

The useful compression permits a radical in \(b_1|_B\). First, for arbitrary finite-dimensional maps, the block operator
\[
\begin{pmatrix}\Sigma&U\\V&0\end{pmatrix}
:F\oplus K\longrightarrow G\oplus C
\]
has exact nullity
\[
\dim\ker U+
\dim\ker\!\left(
\overline\Sigma:\ker V\longrightarrow G/\operatorname{im}U
\right),
\tag{9}
\]
where \(\overline\Sigma\) is the restriction of \(\Sigma\) followed by the quotient. Indeed, a kernel vector satisfies \(Vx=0\) and \(\Sigma x+Uy=0\). Such a \(y\) exists exactly when \(\overline\Sigma x=0\), and its space of choices has dimension \(\dim\ker U\).

For \(M_1\), put
\[
U_A=b_1|_A,\qquad V_A=b_1|_E,\qquad
r_A=\operatorname{rank}U_A,
\]
and define the actual compressed second map
\[
\widehat\Gamma:
\ker V_A\longrightarrow E^\vee/\operatorname{im}U_A,
\qquad
\widehat\Gamma=[b_2|_E].
\tag{10}
\]
Swapping its target rows identifies \(M_1\) with (9), so
\(\dim\ker M_1=\dim A-r_A+\dim\ker\widehat\Gamma\).

For \(M_0\), let \(S=b_1|_B\), \(K=\ker S\), and \(\tau=\dim K\). Choose complements
\[
B=B_0\oplus K,\qquad
B^\vee=R\oplus C,\qquad R=\operatorname{im}S,
\]
with projections \(P_R,P_C\). The actual restriction
\(S_0:B_0\to R\) is invertible. Eliminating this block leaves
\[
U_K=b_2|_K,\qquad
V_K=P_Cb_2|_F,\qquad
\Sigma=b_3|_F-b_2|_{B_0}S_0^{-1}P_Rb_2|_F.
\]
Set \(r_K=\operatorname{rank}U_K\), and define
\[
\widehat\Sigma:
\ker V_K\longrightarrow F^\vee/\operatorname{im}U_K,
\qquad
\widehat\Sigma=[\Sigma].
\tag{11}
\]
Equation (9) gives
\(\dim\ker M_0=\tau-r_K+\dim\ker\widehat\Sigma\).
Consequently, writing \(a=\dim A\), the full recurrence is
\[
\boxed{\;
h_{C'}^{p+2}
=14a+14\tau
+6\bigl(a-r_A+\dim\ker\widehat\Gamma\bigr)
+\bigl(\tau-r_K+\dim\ker\widehat\Sigma\bigr).
\;}
\tag{12}
\]
This identity uses arbitrary complements and requires no transpose convention for the transferred operators. If the two off-diagonal maps in either block have full rank equal to the dimension of its auxiliary space, its compressed map is square. Nonsingularity then removes that block's contribution.

Thus a useful sufficient condition consists of an actual \(\alpha\) satisfying the low gap and controlled endpoint \(a\), a small radical \(\tau\) for the actual induced \(b_1\), and full rank of the actual maps \(\widehat\Gamma,\widehat\Sigma\), together with the displayed off-diagonal ranks. These conditions retain all shared coefficients. The old cohomology of \(\beta\) is not \(K=\ker(b_1:H_\alpha^p\to H_\alpha^{p+q})\), and a small old \(\beta\)-cohomology does not establish any of these new ranks.

For the step \(q=9,t=2,p=11,n=31\) to \(Q=11,p'=13,n'=37\), the low gap gives
\[
\dim B=\binom{31}{11}-\binom{31}{9}-1
=64{,}512{,}239.
\]
The induced \(b_1|_B\) is alternating under top-wedge duality because \(p=11\) is odd. Therefore \(\tau\ge1\), and an invertible \(b_1|_B\) is impossible here. The viable minimal case \(a=0,\tau=1\), with
\(\operatorname{rank}U_K=\operatorname{rank}V_K=1\) and both compressed maps nonsingular, gives exactly \(h_{C'}^{13}=14\). This is a sufficient condition on one actual coefficient tuple, not an existence claim.

## An invertible special case

Suppose additionally that \(A=0\) and \(b_1:B\to B^\vee\) is invertible. Define

\[
T_2=b_2:E\longrightarrow E^\vee
\]

and the actual third connecting return

\[
T_3=b_3|_F
-b_2|_B\,(b_1|_B)^{-1}b_2|_F
:\ F\longrightarrow F^\vee.
\tag{13}
\]

Eliminating the \(B\)-block of \(M_0\) gives the exact simplification

\[
\boxed{\;
h_{C'}^{p+2}=6\dim\ker T_2+\dim\ker T_3.
\;}
\tag{14}
\]

Thus nondegeneracy of these two actual connecting forms proves the new wall gap. Small nullities give the corresponding quantitative recurrence.

The second term of (13) is indispensable even though \(b_3\) already contains the corrections in (3). It comes from eliminating the nondegenerate old-cohomology \(B\)-block, a different operation from eliminating \(\alpha\)-boundaries.

These are conditional rank requirements on the joint tuple \((\alpha,\beta,\gamma,\delta)\). No independence is assigned to the several occurrences of \(\beta,\gamma,\delta\), and no claim is made that the stated nondegeneracies are attained.

## Present nonic target

Take the old data \(q=7,t=2,p=9,n=25\). Then \(Q=9,p'=11,n'=31\). Under (5), the old groups have

\[
\dim B=1562274,\qquad
\dim E=3091635,\qquad
\dim F=4403970.
\]

These follow from

\[
\dim H_\alpha^a
=\binom{25}{a}
-\binom{25}{16-a}
-\binom{25}{a-9},
\qquad a=9,10,11,
\]

using the low-degree gap and incoming injection. The low gap alone does not determine the endpoint \(A=H_\alpha^8\), but an already accepted explicit construction makes \(A=0\).

Indeed, the accepted adjacent Laughlin theorem applies to every odd interaction order \(Q\ge3\). On
\[
V_Q=\operatorname{Sym}^{3Q-3}\mathbb C^2,
\qquad \dim V_Q=3Q-2,
\]
use the unscaled monomial basis \(e_j=z^j\), \(0\le j\le3Q-3\). Define the actual exterior coefficient \(\alpha_Q\in\Lambda^Q V_Q\) by its alternating-polynomial representative
\[
\alpha_Q(z_1,\ldots,z_Q)
=\Delta_Q(z_1,\ldots,z_Q)^3,
\qquad
\Delta_Q=\prod_{i<j}(z_j-z_i).
\tag{15a}
\]
Precisely, expand \(\Delta_Q^3\) in the increasing Slater basis \(\det(z_i^{j_k})\), and use the same coefficients on \(e_{j_1}\wedge\cdots\wedge e_{j_Q}\).
The theorem proves that
\[
\alpha_Q\wedge-:
\Lambda^{Q-1}V_Q\longrightarrow\Lambda^{2Q-1}V_Q
\quad\text{is an isomorphism}.
\tag{15b}
\]
Wedge extension then gives injection in every smaller source degree, and top duality gives strong support \([Q,2Q-2]\). Thus \(Q=9\) supplies exactly the required degree-eight isomorphism on \(V_{25}\), including the low gap, and the same conditions hold on a nonempty open in the full coefficient space. More generally, every secondary step \(t=2\) has \(n=3Q-2\) and \(p-1=Q-1\), so this theorem supplies \(A=0\) throughout that branch of the recurrence.

This is an inherited accepted theorem, not a new review or an inference from the zero-index RC exception. Its original [ideal-descent proof, Section 8](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), is bound to SHA-256 `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`; the [complete algebraic review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-uniform-algebraic-review.md) is bound to `64933d8d6cd93596003dd27b0a2c1ebcc785cb944364333241931cce4846f128` and explicitly uses no finite exterior-rank calculation as a premise. The old unit's [accepted seed-bridge review](../../syk-r-charge-concentration/msg/nonic-seed-bridge-review.md#strong-alphabet) records this precise degree-eight isomorphism. This input does not depend on the present FFPACK path, on the numerical strong-21 seed, or on depth inheritance.

The sufficient weighted target in (7) is

\[
14\dim A+14\dim\ker M_2
+6\dim\ker M_1+\dim\ker M_0\le454.
\tag{15}
\]

Together with (8), this would give raw corank at most
\(\binom{31}{2}+454=919\).
In particular \(\dim A\le32\) is necessary within this family, and (15b) already supplies the stronger attainable choice \(A=0\). For that choice, if \(M_2\) is invertible, (15) reduces to
\(6\dim\ker T_2+\dim\ker T_3\le454\).
The remaining existence questions concern the actual induced odd coefficient pairing and the two connecting returns, not this endpoint.

The displayed cohomology dimensions show that this is an algebraic recurrence, not yet a reduction to small numerical matrices.

## Restriction on the first induced pairing

For a strong \(\alpha\) on \(V_{25}\), the first unresolved map is the actual alternating pairing, written here with the coefficient first:
\[
b_\beta:B\longrightarrow B^\vee,\qquad
B=H_\alpha^9,\qquad
b_\beta([x],[y])=\operatorname{top}_V(\beta xy),
\quad \beta\in\Lambda^7V.
\]
This ordering differs from \(\operatorname{top}(x\beta y)\) by one overall minus sign and has the same radical as \(M_2\).
Since (7) contains \(14\dim\ker b_\beta\), the present allowance requires
\(\dim\ker b_\beta\le32\), independently of the later connecting returns.

This is already the precise family studied in the accepted [primary resultant-pairing source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-primary-resultant-pairing.md), with its [complete passing review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-primary-resultant-pairing-jack-review.md). At the Laughlin point its actual cycles have the spanning model
\[
x_f=f^2\wedge zf^2\wedge\cdots\wedge z^8f^2,
\qquad \deg f\le8.
\]
For monic \(f\) of degree eight and \(\deg g\le8\) with nonzero resultant, put \(A_f=\mathbb C[z]/(f^2)\), let \(\pi_f:V\to A_f\) be remainder, and let \(M_{g^{-2}}\) multiply by \(g^{-2}\bmod f^2\). The existing exact formula is
\[
b_\beta(x_f,x_g)=
\operatorname{Res}(f,g)^4
[z^9\wedge\cdots\wedge z^{15}]
\bigl(\Lambda^7(M_{g^{-2}}\pi_f)\bigr)(\beta).
\tag{15c}
\]
Its cleared identity extends polynomially to every pair. The same source proves that the full parameter map \(\Lambda^7V\to\Lambda^2B^*\) is injective, so every nonzero \(\beta\) gives rank at least two. It explicitly leaves small corank for general \(\beta\) open. Thus the old model provides actual coordinates, without establishing the needed nonsingularity or reducing it to a small representation matrix. These are inherited analytic results and do not depend on the present FFPACK path.

The old [multivector coefficient-action bound](../../syk-r-charge-concentration/msg/weighted-small-corank-primary-contributor.md) also gives \(\operatorname{rank}(\beta\mapsto\beta[x])\ge25-9-9+3=10\) for each nonzero \([x]\in B\). Its projective-incidence argument repairs a prescribed subspace of dimension at most ten. This is a bound on the coefficient action at a fixed class, not a small-corank result for one pairing on all \(1{,}562{,}274\) dimensions of \(B\).

The following restricted choices cannot meet the required bound.

### Linear factor

For any strong \(\alpha\), suppose \(\beta=\lambda\theta\), with \(0\ne\lambda\in V\) and \(\theta\in\Lambda^6V\). Choose \(V=\mathbb C\lambda\oplus U\), and let \(\bar\alpha\) be the image of \(\alpha\) in \(\Lambda^9U\). Put
\[
K=\ker\!\left(\bar\alpha:
\Lambda^8U\longrightarrow\Lambda^{17}U\right).
\]
For \(x\in K\), the actual vector \(\lambda x\) is an \(\alpha\)-cycle, and \(\beta(\lambda x)=0\). The map
\[
K\longrightarrow B,\qquad x\longmapsto[\lambda x]
\]
is injective. Indeed, the only incoming boundary in degree nine is a scalar multiple of \(\alpha\), and \(\alpha\notin\lambda\Lambda^8V\): such a factor would contradict its degree-eight injectivity. Consequently
\[
\dim\ker b_\beta\ge\dim K
\ge\binom{24}{8}-\binom{24}{17}
=735471-346104=389367.
\tag{16a}
\]
In particular, \(\beta=\lambda L^3\) cannot transfer the accepted even-power depth injection into the required odd pairing. The old [seed-bridge depth theorem](../../syk-r-charge-concentration/msg/nonic-seed-bridge.md#depth-inheritance) controls \(L^3:H_\alpha^9\to H_\alpha^{15}\), whereas the present map has target \(H_\alpha^{16}\). Multiplying by a linear factor introduces precisely the obstruction above.

### Invariant coefficient at the Laughlin point

Fix the explicit \(\alpha=\Delta_9^3\). It is \(SL_2\)-invariant: its homogeneous representative is the product of the cubed pair determinants in nine binary variables. Strongness and equivariance give the representation identity
\[
[B]=[\Lambda^9(\operatorname{Sym}^{24}\mathbb C^2)]
-[\Lambda^7(\operatorname{Sym}^{24}\mathbb C^2)]-[\mathbb C].
\tag{16b}
\]
The first exterior power has unique highest weight
\[
24+22+\cdots+8=144,
\]
while the subtracted seventh exterior power has highest weight \(126\). Thus \(B\) contains exactly one copy of \(\operatorname{Sym}^{144}\mathbb C^2\).

If \(\beta\) is also \(SL_2\)-invariant, then \(b_\beta\) is an invariant alternating pairing. The invariant form on \(\operatorname{Sym}^{144}\mathbb C^2\) is symmetric, and there is no second copy of this irreducible with which it could pair. Schur's lemma therefore places this entire summand in the radical:
\[
\dim\ker b_\beta\ge145,\qquad
h_{C'}^{11}\ge14\cdot145=2030>454.
\tag{16c}
\]
The same highest-weight argument applies to every odd \(Q\ge3\) at the adjacent Laughlin point: the unique top summand in \(H_{\alpha_Q}^Q\) is \(\operatorname{Sym}^{2Q(Q-1)}\), so every invariant coefficient of degree \(Q-2\) induces a pairing with radical dimension at least \(2Q(Q-1)+1\).

### Reciprocal coefficient

The same accepted primary-pairing source already excludes a further explicit slice. Write
\[
\operatorname{Alt}(\beta)=\Delta_7^3R,
\]
where \(R\) is symmetric with separate degree at most six. If
\[
\left(\prod_{i=1}^7z_i\right)^6
R(z_1^{-1},\ldots,z_7^{-1})=R(z_1,\ldots,z_7),
\]
then basis reversal forces \(b_\beta\) to pair opposite reversal eigenspaces of \(B\). Their dimension imbalance gives
\[
\dim\ker b_\beta\ge\binom{13}{4}-1=714.
\tag{16d}
\]
This assertion concerns the reciprocal slice only; the full sextic coefficient space contains anti-reciprocal elements for which that argument does not apply.

### Anti-reciprocal coefficient

The already accepted [sextic resultant-structure source, Section 3](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-primary-sextic-resultant-structure.md), with its [passing review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-primary-sextic-resultant-structure-jack-review.md), identifies a different obstruction for anti-reciprocal coefficients of homogeneous middle degree. The following nonic evaluation sharpens its zero-weight term.

Fix the conventions
\[
\mathcal R e_j=e_{24-j},\qquad
\mathcal J_6R=\left(\prod_{i=1}^7z_i\right)^6R(z_1^{-1},\ldots,z_7^{-1}).
\]
Then \(\mathcal R\alpha=\alpha\) and
\(\operatorname{Alt}(\mathcal R\beta)=-\Delta_7^3\mathcal J_6R\).
Thus anti-reciprocity means \(\mathcal J_6R=-R\), but the actual exterior coefficient has \(\mathcal R\beta=+\beta\). Its pairing is \(\mathcal R\)-invariant. On all of \(B\), the reversal eigenspace dimensions are
\[
\dim B^+=781494,\qquad \dim B^-=780780.
\]
Both are even, so reversal alone gives no positive alternating-parity bound for the general, possibly nonhomogeneous anti-reciprocal family.

If in addition \(\deg R=21\), then \(\beta\) has torus weight zero. Use half-weight units \(12-j\) on \(e_j\), and write \(B=\bigoplus_w B_w\). The only pairings are between \(B_w\) and \(B_{-w}\), and \(\mathcal R\) identifies these two spaces. For \(w>0\), the form \(b_\beta(x,\mathcal R y)\) on \(B_w\) is alternating, so odd \(\dim B_w\) forces two radical vectors. At weight zero the pairing splits further into alternating forms on \(B_0^+\) and \(B_0^-\). Therefore
\[
\tau\ge
2\sum_{w>0}(\dim B_w\bmod2)
+(\dim B_0^+\bmod2)+(\dim B_0^-\bmod2).
\tag{16e}
\]
The finite integer character count is specified completely by
\[
P(u,t)=\prod_{j=-12}^{12}(1+ut^j),\qquad
c_w=[u^9t^w]P-[u^7t^w]P-\delta_{w0}.
\]
It gives \(c_0=33884\), and exactly \(35\) positive weights with odd \(c_w\):
\[
\{4,8,10,12,14,15,16,19,23,24,26,28,29,34,35,36,38,39,
40,41,42,44,45,50,51,53,59,63,65,66,67,68,69,71,72\}.
\]
All nonzero weights are exchanged by reversal. Its trace \(714\) is consequently entirely on \(B_0\), giving
\[
\dim B_0^+=17299,\qquad \dim B_0^-=16585.
\]
Both are odd. Hence every homogeneous degree-\(21\) anti-reciprocal coefficient satisfies
\[
\boxed{\tau\ge72,\qquad h_{C'}^{11}\ge14\cdot72=1008>454.}
\tag{16f}
\]
The old parity formula already gives \(70\); retaining reversal on the zero-weight block gives the additional two. This count uses only coefficients of the displayed 25-factor polynomial, not a multiplication matrix.

A homogeneous middle-degree mixture of reciprocal and anti-reciprocal parts retains weight zero but has neither fixed reversal sign. The blocks on \(B_w\) need no longer be alternating after identifying opposite weights, and the full zero-weight space has even dimension. Thus neither (16d) nor (16e) applies automatically to that mixture. Nonhomogeneous anti-reciprocal coefficients also lose the separate weight-block argument. These statements remove those particular symmetry obstructions; they do not establish attainable rank, because every block still comes from the same actual \(\beta\).

These restrictions are analytic and use no multiplication-rank computation or representation scan. They leave arbitrary \(\beta\) open. The accepted strong endpoint, even-power depth statements, and faithful resultant model do not supply maximal rank for this independent odd coefficient.

## Why old beta exactness alone is insufficient

For arbitrary coefficients in (1), the \(j=3\) chain has length one. Its differential is exactly \(\alpha\), and its wall incoming degree is \(t-3<0\). Hence the permanent contribution is exactly

\[
14\dim\ker(\alpha:\Lambda^{p-1}V\to\Lambda^{p+q+1}V).
\tag{16}
\]

When \(\alpha=0\), the stronger direct summand
\[
P^3(W)\otimes\Lambda^{k-3}V\subset H_{C'}^k
\]
survives in every degree \(k\), irrespective of \(\beta,\gamma,\delta\). In particular \(h^3\ge14\). The new zero-index residue is \(t\bmod Q\), whereas \(3\not\equiv t\bmod Q\); degree three is off-center. Therefore the entire \(\alpha=0\) family fails RC.

The unperturbed choice \(C'=\beta\omega\) makes the failure of a beta-only transfer explicit. Write
\(K_\beta^a=\ker(\beta|_{\Lambda^aV})\) and
\(Q_\beta^a=\Lambda^aV/\beta\Lambda^{a-q}V\).
Its four exact wall multiplicity spaces are

\[
\begin{array}{c|l}
j&\text{wall cohomology}\\ \hline
0&K_\beta^{p+2}\oplus H_\beta^p\oplus H_\beta^{p-2}\oplus Q_\beta^{p-4}\\
1&K_\beta^{p+1}\oplus H_\beta^{p-1}\oplus Q_\beta^{p-3}\\
2&K_\beta^p\oplus Q_\beta^{p-2}\\
3&\Lambda^{p-1}V.
\end{array}
\tag{17}
\]

This follows directly from the shift \(u\beta\): the first position has no incoming arrow, the last has no outgoing arrow, and intermediate positions contribute ordinary beta cohomology. Even an old gap below \(p\) removes only the interior cohomology terms, leaving the boundary spaces.

The remaining task is therefore to obtain the joint rank conditions in (6), equivalently the compressed conditions in (12), for one actual coefficient tuple. Old single-coefficient RC does not establish them.
