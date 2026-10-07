# Mixed compatibility and exchange

Date: 2026-10-07. Author: Lacia, `/root/mixed_compatibility_exchange`, with exact exterior-block and explicit-cubic contributions from `/root/mixed_compatibility_exchange/volume_compatibility`. Status: new analytic contributor result, not independently reviewed. The exploration entry, input guide, and complete fixed conjecture were read. The Markdown style skill was applied. No numerical rank trial, coefficient scan, old certificate replay, input edit, aggregate edit, or commit was performed.

The target remains full generic RC. The present result concerns the actual five-variable volume inputs and the three-auxiliary mixed fusion of [the vector repair](mixed-fusion-vector-repair.md) and [the cubic repair](mixed-cubic-repair-mechanism.md). It establishes compatible actual coefficients and repairs the entire auxiliary-degree-one primary kernel at the strong thirteen-variable endpoint. It does not establish strongness, an output cubic isomorphism, or either direction of a recursively preserved exchange.

## Outcome

For the volume-five vector inputs there is an actual mixed quadratic with invertible \(\Gamma\), but **no** mixed quadratic makes either of the stronger square maps \(P,R\) invertible. Every full-rank mixed tensor gives both maps rank forty rather than fifty. Thus those strong sufficient hypotheses cannot be used at this seed.

Their ten-dimensional kernels on each side can nevertheless be repaired by an explicit actual \(E_{13}\). Together with the previously accepted vector cubics, the same coefficients give an injective secondary obstruction on the **whole** seventy-dimensional auxiliary-degree-one primary kernel. The new cubic breaks the diagonal symplectic symmetry; retaining that symmetry in \(E_{13}\) would leave at least ten endpoint classes. The actual coefficients and complete small exterior calculation appear below.

The auxiliary-degree-zero critical source remains. In particular, the calculation does not supply the final tertiary pairing or a strong thirteen-variable witness, and no arbitrary matrix is substituted for that missing physical operation.

## Actual seed and coefficient

Let \(W_1,W_2\) be copies of a four-dimensional symplectic space with matched bases \(a,b,c,d\), and put

\[
\omega=ab+cd,\qquad \nu=\omega^2/2=abcd,
\qquad V_i=W_i\oplus\mathbb C v_i,
\qquad C_i=v_i\nu_i,\qquad L_i=\omega_i.
\tag{1}
\]

The actual cohomology of each volume form is \(H_{C_i}^p=\Lambda^pV_i\) for \(1\le p\le4\), and zero elsewhere. Write

\[
(B_i,J_i,D_i,T_i)=(\Lambda^1V_i,\Lambda^2V_i,\Lambda^3V_i,\Lambda^4V_i),
\qquad (\dim B_i,\dim J_i,\dim D_i,\dim T_i)=(5,10,10,5).
\]

Put \(K_i=\ker(L_i:J_i\to T_i)=P^2W_i\). The known actual vector decomposition is

\[
D_i=L_iB_i\oplus v_iK_i.
\tag{2}
\]

Define the matched mixed tensor

\[
J=a_1b_2-b_1a_2+c_1d_2-d_1c_2,
\qquad \Omega=J+\lambda v_1v_2,\qquad \lambda\ne0.
\tag{3}
\]

The use of \(J\) for this displayed mixed tensor is distinct from the cohomology space \(J_i\). All formulas below use tensor order \(V_1\), then \(V_2\). Let

\[
A_1=\Omega L_2,\qquad A_2=L_1L_2,\qquad A_3=\Omega L_1,
\]

and take the actual quintic

\[
F=C_1+C_2+x_1A_1+x_2A_2+x_3A_3
 +x_1x_2E_{12}+x_1x_3E_{13}+x_2x_3E_{23}+x_1x_2x_3Q.
\tag{4}
\]

Here \(Q\) can be any old quadratic. The same-coefficient choice used for the repair is

\[
\begin{aligned}
E_{23}&=v_1\omega_2,& E_{12}&=\omega_1v_2,\\
E_{13}&=\theta_{21}+\theta_{12},&
\theta_{21}&=\omega_1a_2+(b_1c_1)b_2,\\
&&\theta_{12}&=a_1\omega_2+b_1(b_2c_2).
\end{aligned}
\tag{5}
\]

Changing an overall sign of one cubic to match the auxiliary orientation changes none of the injection statements. No entries of its induced maps are selected independently.

## Compatible \(\Gamma\) and the unavoidable square-map defect

Let \(g\) be defined by \(u\omega x=g(u,x)\nu\), and identify the two copies of \(W\). Then \(g(J)=4\). Write \(\beta_i(x)=v_i\omega_i x\), so \(T_i=\beta_i(W_i)\oplus\mathbb C\nu_i\). The actual map

\[
\Gamma=(\Omega L_1L_2)_*:B_1\otimes B_2\longrightarrow T_1\otimes T_2
\tag{6}
\]

has the following blocks. On \(W\otimes W\), its \(\beta_1\beta_2\) component is \(-\lambda I\), and its \(\nu_1\nu_2\) component is \(-g\). The vector \(v_1v_2\) maps to \(-J\) in \(\beta_1\beta_2\). The spaces \(W_1v_2\) and \(v_1W_2\) map isomorphically to \(\nu_1\beta_2(W)\) and \(\beta_1(W)\nu_2\), respectively, with fixed opposite signs. Consequently the fifteen-dimensional \(\ker g\) block is \(-\lambda I\), while on \(\mathbb C J\oplus\mathbb C(v_1v_2)\) the matrix is

\[
\begin{pmatrix}-\lambda&-1\\-4&0\end{pmatrix}.
\tag{7}
\]

Thus \(\Gamma\) is invertible for every \(\lambda\ne0\); its rank at \(\lambda=0\) is ten. These are actual exterior multiplication blocks.

Now consider

\[
P=(\Omega L_2)_*:J_1\otimes B_2\to D_1\otimes T_2,
\qquad
R=(\Omega L_1)_*:B_1\otimes J_2\to T_1\otimes D_2.
\tag{8}
\]

For \(P\), split the source into

\[
\begin{array}{c|cccc}
\text{source}&\mathcal A=\Lambda^2W_1\otimes W_2&
\mathcal B=\Lambda^2W_1\otimes v_2&
\mathcal C=v_1W_1\otimes W_2&
\mathcal D=v_1W_1\otimes v_2\\
\text{dimension}&24&6&16&4.
\end{array}
\]

Identify \(v_2\Lambda^3W_2\) with \(W\) through \(y\mapsto v_2\omega_2y\). Its four target components, in order, are

\[
\Lambda^3W_1\otimes\nu_2,\quad
\Lambda^3W_1\otimes v_2\Lambda^3W_2,\quad
v_1\Lambda^2W_1\otimes\nu_2,\quad
v_1\Lambda^2W_1\otimes v_2\Lambda^3W_2.
\]

The map is

\[
(A,B,C,D)\longmapsto
\bigl(f(A),\ g_2(B),\ h(C),\ \lambda A+k(D)\bigr),
\tag{9}
\]

where, writing \(J=\sum u\otimes z\),

\[
\begin{aligned}
f(\alpha\otimes y)&=-y\wedge\alpha,&
g_2(\alpha)&=-\sum u\wedge\alpha\otimes z,\\
h(x\otimes y)&=y\wedge x,&
k(x)&=\sum u\wedge x\otimes z.
\end{aligned}
\tag{10}
\]

The map \(g_2\) is injective: its vanishing says \(u\wedge\alpha=0\) for every \(u\in W\), hence \(\alpha=0\). The map \(h\) is surjective with kernel \(\operatorname{Sym}^2W\). Finally,

\[
fk(x)=2\omega\wedge x
\tag{11}
\]

is an isomorphism. For \(\lambda\ne0\), the \((\mathcal A,\mathcal D)\) block in (9) is therefore invertible. It follows that

\[
\operatorname{rank}P=40,
\qquad
\ker P=v_1\operatorname{Sym}^2W
 \subset v_1W_1\otimes W_2.
\tag{12}
\]

The notation on the right uses the matched \(W_1,W_2\). Exchanging the factors gives \(\operatorname{rank}R=40\) and its exchanged symmetric kernel. At \(\lambda=0\), the ranks of both maps are twenty.

There is also a uniform conclusion for **all** actual \(\Omega\in V_1\otimes V_2\). The formula for \(P\) depends on \(L_2\), and not on \(L_1\). A change in \(GL(V_1)\) therefore transports any full-rank mixed tensor to (3), with \(\lambda=1\), and changes only the bases of the exterior source and target of \(P\). The volume cohomology in the relevant degrees is the full exterior power, so this does not assume any extra cohomology covariance. Thus every full-rank \(\Omega\) has rank forty. Polynomial closedness of the rank-at-most-forty condition gives that bound for every \(\Omega\), including singular tensors. The exchanged argument applies to \(R\). In particular, no choice of \(\Omega\) makes \(P\) or \(R\) invertible at this seed.

This does not prevent injectivity of the three-column primary map \(T\), which already follows here from (6), nor the weaker restrictions needed for GCW. Indeed (9) proves that \(P\) is injective on \(K_1\otimes B_2\): its \(K_1\otimes W_2\) part is detected by \(\lambda A\), and its \(K_1\otimes v_2\) part by \(g_2\), in distinct target components. The exchanged restriction is also injective. The separate [weak-window source](weak-window-induction.md) uses precisely these weaker actual properties.

## Complete auxiliary-degree-one primary kernel

The strong thirteen-variable endpoint is degree four. Contract the old volume-sum complex to its actual cohomology \(H=H_{C_1}\otimes H_{C_2}\). Its degree-four source has old/auxiliary degrees \((4,0),(3,1),(2,2)\). There is no incoming cohomology or physical chain in total degree \(-1\).

Write

\[
X=J_1\otimes B_2,\qquad Y=B_1\otimes J_2,
\qquad G=(L_1L_2)_*|_X,\qquad H_2=(L_1L_2)_*|_Y.
\]

For a source \(\sum_jx_j(u_j+v_j)\), with \(u_j\in X\), \(v_j\in Y\), the primary equations are, after fixed auxiliary basis signs,

\[
Gu_1=0,\quad H_2v_3=0,
\quad Pu_2=H_2v_1,\quad Rv_1=0,
\quad Pu_3=0,\quad Gu_3=Rv_2.
\tag{13}
\]

The cokernel of \(P\) is the ten-dimensional symmetric quotient of the second target component in (9): under the identifications by \(\omega_i\), the image of \(g_2\) is the antisymmetric six-dimensional subspace of \(W\otimes W\). The map \(H_2\) takes \(\ker R\) isomorphically to its symmetric complement. Consequently \(H_2(\ker R)\cap\operatorname{im}P=0\). The exchanged statement is \(G(\ker P)\cap\operatorname{im}R=0\).

Equation (13) therefore has exactly the kernel

\[
\mathcal K_1=
x_1(K_1\otimes B_2)
\oplus x_3(B_1\otimes K_2)
\oplus x_2\bigl(v_1\operatorname{Sym}^2W\oplus v_2\operatorname{Sym}^2W\bigr),
\tag{14}
\]

of dimension \(25+25+10+10=70\). The last summand is the missing sector that would be incorrectly discarded by assuming \(P,R\) invertible.

Every class in (14) has a literal cycle representative before the cubic coefficients are added. On the first two sectors this follows from \(\omega_iK_i=0\). On \(v_1\operatorname{Sym}^2W\), both \(A_1\) and \(A_3\) vanish literally: their remaining contractions are exterior antisymmetrizations of a symmetric tensor. The same holds for the exchanged sector; \(A_2\) is killed by the repeated auxiliary \(x_2\). Thus the quartic-only secondary operation on (14) vanishes modulo the primary image. No unspecified contraction term needs to be neglected here.

## Actual cubic repair in the primary quotient

The auxiliary-degree-two primary source is \(B_1\otimes B_2\otimes\Lambda^2\langle x_1,x_2,x_3\rangle\). Its map to top auxiliary degree is

\[
T:(B_1\otimes B_2)^{\oplus3}\longrightarrow H^6,
\qquad (z_1,z_2,z_3)\longmapsto A_1z_1+A_2z_2+A_3z_3.
\tag{15}
\]

Its three images occupy distinct old bidegrees, and (6) makes each injective. In particular \(\dim\operatorname{coker}T=200-75=125\). The actual decomposition from the cubic-repair source is

\[
\operatorname{coker}T\simeq
(K_1\otimes T_2)
\oplus\frac{D_1\otimes D_2}{L_1B_1\otimes L_2B_2}
\oplus(T_1\otimes K_2).
\tag{16}
\]

On the first two sectors of (14), the choices \(E_{23}=v_1\omega_2\), \(E_{12}=\omega_1v_2\) have the previously established independent middle images

\[
(v_1K_1)\otimes(L_2B_2),
\qquad
(L_1B_1)\otimes(v_2K_2).
\tag{17}
\]

Both maps are injective, and their total image is fifty-dimensional. The coefficient \(E_{13}\) does not act on these two sectors because their leading auxiliary monomials already contain \(x_1\) or \(x_3\).

For the extra sector \(x_2v_1\operatorname{Sym}^2W\), only \(E_{13}\) contributes. Its \(\theta_{21}\) action lies in

\[
Z=\beta_1(W)\otimes\Lambda^2W_2\subset T_1\otimes J_2.
\]

The relevant quotient of \(Z\) is **not** the product quotient \(W\otimes(\Lambda^2W/\mathbb C\omega)\). Its intersection with the primary image is exactly

\[
Z\cap A_3(B_1\otimes B_2)=A_3(v_1\otimes W_2).
\tag{18}
\]

For example, apply \(1\otimes L_2\) to a vector in the intersection. Its image lies in \(\beta_1(W)\otimes\nu_2\), whose inverse under \(\Gamma\) is \(v_1\otimes W_2\). This proves (18) without choosing an artificial complement. After identifying \(\beta_1(W)\) with \(W\), this four-dimensional image is, up to one harmless global sign,

\[
\mathcal H(z)=a\otimes(b\wedge z)-b\otimes(a\wedge z)
 +c\otimes(d\wedge z)-d\otimes(c\wedge z).
\tag{19}
\]

Define \(A:W\to W\) by \(x\wedge bc=\omega\wedge A(x)\). Then

\[
A(a)=c,\quad A(d)=b,\quad A(b)=A(c)=0.
\]

The one actual coefficient \(\theta_{21}\) in (5) induces

\[
f_{\theta}(X)=(I\otimes(\_\wedge a)+A\otimes(\_\wedge b))X
\quad\text{in }(W\otimes\Lambda^2W)/\mathcal H(W),
\qquad X\in\operatorname{Sym}^2W.
\tag{20}
\]

Here is a complete small coefficient proof of its injectivity. Let \(X_a,X_b,X_c,X_d\) be the columns of the symmetric matrix \(X\), and suppose \(f_\theta(X)=\mathcal H(z)\), with \(z=pa+qb+rc+sd\). In the second-factor order \(ab,ac,ad,bc,bd,cd\), the two sides have columns

\[
\begin{array}{c|cc}
&f_\theta(X)&\mathcal H(z)\\\hline
ab&-X_b+AX_a&-pa-qb\\
ac&-X_c&-rb+pd\\
ad&-X_d&-sb-pc\\
bc&-AX_c&ra+qd\\
bd&-AX_d&sa-qc\\
cd&0&-rc-sd.
\end{array}
\tag{21}
\]

The last row forces \(r=s=0\). The \(ac,ad\) rows give \(X_c=-pd\), \(X_d=pc\); symmetry forces \(p=0\). The \(bc\) row then forces \(q=0\). The tensor is now supported on \(\langle a,b\rangle\), so write \(X=x\,aa+y(ab+ba)+t\,bb\). The \(ab\) row is \(xc-ya-tb=0\), hence \(X=0\). This verifies the actual quotient injection, not just an unprojected multiplication rank.

Exchanging the factors gives the same injection for \(\theta_{12}\) on \(v_2\operatorname{Sym}^2W\), in the other outer quotient of (16). The cross actions do not spoil this argument. For example, \(\theta_{21}\) on \(v_2\operatorname{Sym}^2W\) lands in

\[
\Lambda^3W_1\otimes v_2\Lambda^2W_2
\subset (L_1B_1\otimes L_2B_2)
 +(L_1B_1\otimes v_2K_2),
\tag{22}
\]

which is already removed by (15) and (17). The exchanged cross action has the same property. Thus, after quotienting by the fifty repair images, the two new ten-dimensional sectors map injectively into distinct outer summands. Consequently the full secondary map

\[
\boxed{\mathcal K_1\longrightarrow\operatorname{coker}T
\quad\text{is injective for the same actual coefficients (1), (3), (5).}}
\tag{23}
\]

A correction in auxiliary degree two changes the residual by exactly \(\operatorname{im}T\). There is no auxiliary-degree-three source in total degree four because the old cohomology starts at degree two. Therefore (23) proves that no nonzero endpoint cycle can have leading auxiliary degree one. Sources with a nonzero auxiliary-degree-zero component are a separate remaining problem.

## Why the symmetry-breaking coefficient is needed

For this fixed \(\Omega\), restrict only \(E_{13}\) to be invariant under the diagonal \(Sp(W)\). It must then have the form

\[
E_{13}=v_1(\alpha\omega_1+\beta J+\gamma\omega_2)
 +v_2(\alpha'\omega_1+\beta'J+\gamma'\omega_2).
\tag{24}
\]

On the twenty-dimensional literal sector \(x_2(v_1\operatorname{Sym}^2W\oplus v_2\operatorname{Sym}^2W)\), neither \(E_{12},E_{23}\) nor \(Q\) acts; repeated auxiliary variables kill them. The terms involving \(\omega_1,\omega_2\) in (24) have residuals in \(\operatorname{im}T\). This follows directly by applying \(A_1,A_3\) to the same symmetric tensor: their \(J\)-contractions vanish, and their \(\lambda v_1v_2\) terms give exactly those residuals. The remaining two terms depend only on one linear combination of the two symmetric tensors, through \(v_1v_2J\). Their combined rank is at most ten.

Thus every such invariant \(E_{13}\), even with unrestricted \(E_{12},E_{23},Q\), leaves at least ten independent degree-four cycles. A residual in \(\operatorname{im}T\) is canceled by an auxiliary-degree-two correction, on which all higher coefficients vanish. There are no incoming degree-four boundaries. This is a direct exterior obstruction; it is not an assertion that arbitrary noninvariant cubics fail. The explicit (5) escapes it and proves (23).

## Remaining exchange requirement

For the same volume seed, the primary auxiliary-degree-zero source in endpoint degree four is \(H^4\), of dimension two hundred. Its three outgoing quartic components have total rank seventy-five in distinct source bidegrees. Its primary kernel therefore has dimension one hundred twenty-five. The injective map (23) is dual to a surjective secondary restriction, leaving a fifty-five-dimensional associated graded source for the last obstruction. That last obstruction includes the actual top quadratic and the cubic-dependent homotopy terms; its nondegeneracy has not been proved here. The number fifty-five is only the remaining dimension, not a proposed arbitrary symmetric matrix.

Even a proof of strongness at this coefficient would still need an actual cubic bottom-to-top isomorphism before it supplied the proposed vector-to-cubic exchange. The already accepted separate existence of strong thirteen-variable cubic data does not identify that data with this mixed construction. Conversely, the impossibility of \(P,R\) being invertible does not exclude this candidate, since (23) explicitly repairs their whole extra primary kernel.

The concrete next requirement is therefore the physical auxiliary-degree-zero obstruction for (1), (3), (5), retaining its full transfer and common coefficients. A recursive exchange, and full generic RC, remain open.
