# The all-line gap bounds annihilator generator degrees

Date: 2026-10-22. Author: Lacia research team. Status: complete theoretical deductions from the stated quotient-gap hypotheses; a last-generator bound in terms of line-quotient cohomology growth, but no uniform growth bound or new RC vanishing. The entry was reread in full. No finite-parameter rank computation or instance enumeration was performed.

Let \(q\ge5\) be odd, let \(V\) have dimension \(n=3q+1\), and put
\[
E=\Lambda V,\qquad \beta\in E_q,\qquad
K=\operatorname{Ann}_E(\beta),\qquad Q=E/(\beta).
\]
Assume that, for every line \(\mathbb Cx\subset V\),
\[
\beta\bmod x:\Lambda^{q-1}(V/\mathbb Cx)
\longrightarrow\Lambda^{2q-1}(V/\mathbb Cx)
\quad\text{is injective}.
\tag{1}
\]
The [base-gap conormal note](base-gap-conormal-degree-obstruction.md) proves that every potentially obstructing bad component of coefficient codimension at most \(2n\) meets this open.

Then
\[
\boxed{\operatorname{soc}(Q)_d=0\qquad(d\le2q-2).}
\tag{2}
\]
Consequently the minimal generators of \(K\) occur only in degrees
\[
\boxed{q,\quad q+1,\quad q+2.}
\tag{3}
\]
The space \(G_\beta=K_{q+2}/(VK_{q+1})\) is therefore the last possible generator layer. The argument does not determine its dimension.

## Primitive proof

Injection in (1) implies injection in every smaller source degree: a nonzero lower-degree annihilator has a nonzero exterior multiple of degree \(q-1\).

It follows that
\[
K_j\cap xE_{j-1}=0\qquad(1\le j\le q,\ x\ne0).
\tag{4}
\]
Indeed, write a supposed cycle as \(x\eta\), with \(\eta\) represented on \(V/\mathbb Cx\). Its cycle equation becomes \((\beta\bmod x)\eta=0\), and (1) and its lower-degree consequence give \(\eta=0\). In particular \(K_j=0\) for \(j<q\): a nonzero such cycle could be multiplied nontrivially by a vector to produce a nonzero line-factor cycle of degree at most \(q\), contradicting (4).

Now take a homogeneous socle class \([z]\in Q_d\) with \(d\le2q-2\). If \(d<q-1\), the equations \(xz\in(\beta)\) have degree below \(q\), so \(xz=0\) for every \(x\). Since \(d<n\), this forces \(z=0\).

For \(q-1\le d\le2q-2\), put \(s=d+1-q\), so \(0\le s\le q-1\). For every \(x\in V\), there is a primitive
\[
xz=\beta P_x,\qquad P_x\in E_s.
\tag{5}
\]
The preceding injectivity of multiplication by \(\beta\) in degree \(s\) makes this primitive unique. Hence \(x\mapsto P_x\) is linear. Multiplying (5) by \(x\), using oddness of \(q\), gives
\[
\beta(xP_x)=0.
\]
The form \(xP_x\) has degree \(s+1\le q\) and a linear factor. Equation (4) therefore implies \(xP_x=0\). Polarization yields
\[
xP_y+yP_x=0\qquad(x,y\in V).
\tag{6}
\]

For completeness, choose a basis \(e_i\) and its dual contractions \(\iota_i\). Sum the contractions of \(xP_{e_i}+e_iP_x=0\) to obtain
\[
(n-s+1)P_x=x\sum_i\iota_iP_{e_i}.
\]
Thus
\[
P_x=xh,\qquad
h=\frac1{n-s+1}\sum_i\iota_iP_{e_i}\in E_{s-1}.
\tag{7}
\]
For \(s=0\), the contraction sum is zero and (7) means \(P_x=0\). Substituting (7) into (5), again using oddness of \(q\), gives \(x(z+\beta h)=0\) for every \(x\). A form of degree \(d<n\) killed by every vector is zero, so \(z=-\beta h\). The socle class vanishes, proving (2).

## Generator consequence and limit

Top-wedge pairing identifies \(K_j^*\) with \(Q_{n-j}\), up to the fixed determinant line. Dualizing multiplication by all vectors gives
\[
\left(K_j/(VK_{j-1})\right)^*
\cong\operatorname{soc}(Q)_{n-j}.
\tag{8}
\]
For \(j\ge q+3\), the degree \(n-j\) is at most \(2q-2\), so (2) eliminates these minimal generators. For \(j<q\), \(K_j=0\) already. This proves (3); equivalently, the socle of \(Q\) is supported only in degrees \(2q-1,2q,2q+1\).

At the remaining degree \(d=2q-1\), the primitives in (5) have degree \(q\). They are no longer unique, because they may be changed by elements of \(K_q\), and \(xP_x\) has degree \(q+1\), outside the range of (4). Thus the proof stops exactly at
\[
G_\beta^*\cong\operatorname{soc}(Q)_{2q-1}.
\]
It supplies no upper bound on \(g_\beta=\dim G_\beta\). The quantitative bridge \(R>2n^2+g_\beta\) in the [exceptional-quotient rank note](exceptional-quotient-scalar-rank.md#remaining-obstruction) therefore remains unproved.

## Bound from the two-plane gap

There is a quantitative improvement under the stronger hypothesis
\[
\beta\bmod U:\Lambda^{q-1}(V/U)
\longrightarrow\Lambda^{2q-1}(V/U)
\quad\text{is injective for every }U\in\operatorname{Gr}(2,V).
\tag{9}
\]
Fix any line \(\mathbb Cx\), choose \(V=\mathbb Cx\oplus W\), and write
\[
\beta=\gamma+xA,\qquad
\gamma\in\Lambda^qW,\quad A\in\Lambda^{q-1}W,\quad \dim W=3q.
\]
Put \(h_\gamma=\dim H_\gamma^q\) and \(h_\beta=\dim H_\beta^q\). Then
\[
\boxed{\quad g_\beta\le n(h_\gamma-h_\beta).\quad}
\tag{10}
\]
This holds for every line \(x\). In particular, \(h_\gamma=h_\beta\) for one line implies \(G_\beta=0\).

To prove it, first observe that (9) makes \(\gamma\) satisfy the all-line hypothesis on \(W\). The primitive proof above applies unchanged in dimension \(3q\), giving \(\operatorname{soc}(\Lambda W/(\gamma))_d=0\) for \(d\le2q-2\). In this dimension, the duality (8) therefore eliminates annihilator generators in every degree at least \(q+2\). Consequently
\[
H_\gamma^{q+2}=W H_\gamma^{q+1}.
\tag{11}
\]
Here passage from the annihilator to cohomology retains generation, because the incoming space \(\gamma\Lambda^2W\) is already generated by \(W(\gamma W)\).

Write \(H^j=H_\gamma^j\) and let
\[
\mu_j:H^j\longrightarrow H^{j+q-1},\qquad [u]\longmapsto[Au].
\]
The form \(A\) has even degree, so it commutes with \(\gamma\), and these maps are well-defined. The cone decomposition \(\beta=\gamma+xA\) gives
\[
H_\beta^q=\ker\mu_q,
\tag{12}
\]
\[
0\longrightarrow xH^q
\longrightarrow H_\beta^{q+1}
\longrightarrow\ker\mu_{q+1}
\longrightarrow0,
\tag{13}
\]
\[
0\longrightarrow xH^{q+1}
\longrightarrow H_\beta^{q+2}
\longrightarrow H^{q+2}
\longrightarrow0.
\tag{14}
\]
The lower-gap hypothesis makes \(H^j=0\) for \(j<q\), removing the incoming connecting maps in these degrees. Top-wedge duality in dimension \(3q\) gives \(H^{2q+1}=0\), which supplies surjectivity on the right of (14).

The same duality pairs \(H^q\) with \(H^{2q}\), and \(H^{q+1}\) with \(H^{2q-1}\). Since \(A\) is even, \(\mu_q\) and \(\mu_{q+1}\) are transposes under these pairings. Hence
\[
\rho:=\operatorname{rank}\mu_{q+1}
=\operatorname{rank}\mu_q
=h_\gamma-h_\beta.
\tag{15}
\]
Thus the liftable subspace
\[
L_x:=\ker\mu_{q+1}\subset H^{q+1}
\]
has codimension \(\rho\).

The incoming boundaries also give \(G_\beta=H_\beta^{q+2}/(V H_\beta^{q+1})\). Projection in (14) sends \(V H_\beta^{q+1}\) precisely onto \(W L_x\). It therefore induces a surjection
\[
G_\beta\longrightarrow H^{q+2}/(W L_x).
\]
By (11), this last quotient is generated by products of \(W\) with \(H^{q+1}/L_x\), so its dimension is at most \((n-1)\rho\).

The kernel of this surjection is a quotient of the \(xH^{q+1}\) term in (14). Multiplication by \(x\) on (13) has image exactly \(xL_x\): a lift of \([u]\in L_x\) becomes \(x[u]\), while the \(xH^q\) term is killed. Thus \(xL_x\subset V H_\beta^{q+1}\), and the residual \(x\)-part has dimension at most
\[
\dim(H^{q+1}/L_x)=\rho.
\]
Adding the two contributions proves (10).

Under (9), the sufficient conormal comparison \(R>2n^2+g_\beta\) would consequently follow from
\[
R>n(2n+\rho),\qquad
\rho=h_{\beta\bmod x}^q-h_\beta^q,
\]
for one line \(x\). The strengthened quotient gap therefore bounds the final generator layer by the growth of the degree-\(q\) kernel on a line quotient. It does not itself give a uniform upper bound on that growth: (13) only lifts \(\ker\mu_{q+1}\), and the rank \(\rho\) of the omitted part remains uncontrolled.
