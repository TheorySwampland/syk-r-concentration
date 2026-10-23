# Fixed syzygy on a Schubert surface

Date: 2026-10-23. Author: Lacia research team. Status: exact surface reduction and transverse identities; the sufficient common-kernel bound is not proved. The unit entry was reread in full. No finite instance or numerical rank calculation was performed.

Keep the same fixed three-space $W=\langle\beta,h,u\rangle\subset\Lambda^qT$ as in the [Schubert-line note](fixed-syzygy-schubert-line.md), with $\dim T=3q+1$, $W^2=0$, and the established uniform quotient gaps. Put $r=q-2$. The purpose here is to relate all lines inside one actual Schubert surface, retaining their shared coefficients.

## Intrinsic surface map

Fix a general three-plane $A\subset T$, put $R=T/A$, and choose a splitting only for the calculation. In a basis $x_1,x_2,x_3$ of $A$, write
\[
w_i=b_i+\sum_{j=1}^3x_jc_{ij}+\text{terms of $A$-degree at least two}.
\]
Define
\[
M_s:W\otimes\Lambda^sR\longrightarrow\Lambda^{q+s}R,
\qquad M_s(a)=\sum_i b_i a_i,
\qquad Z_s=\ker M_s,\quad C_s=\operatorname{coker}M_s.
\]
The three transverse maps are
\[
P_j:Z_r\longrightarrow C_{r-1},\qquad
P_j(a)=\left[\sum_i c_{ij}a_i\right].
\]
Together they give an intrinsic map
\[
\Phi_A:Z_r\longrightarrow A\otimes C_{r-1},
\qquad \Phi_A(a)=\sum_jx_j\otimes P_j(a),
\qquad g_A=\dim\ker\Phi_A.
\tag{1}
\]
To check independence of the splitting, changing a lift of $R$ modifies $c_{ij}$ by a contraction $\iota_f b_i$. For $a\in Z_r$, contraction of $\sum_i b_i a_i=0$ shows that $\sum_i(\iota_f b_i)a_i$ belongs to $\operatorname{im}M_{r-1}$. Thus the class in (1) is unchanged.

The surface
\[
\Sigma_A=\operatorname{Gr}(2,A)\cong\mathbb P(A^*)
\]
has restricted quotient bundle $R\otimes\mathcal O\oplus\mathcal O(1)$. Its multiplication map has the same block form as on a line. In particular, if
\[
\mathcal E_A=\ker\left(\mathcal P_A:Z_r\otimes\mathcal O
\longrightarrow C_{r-1}\otimes\mathcal O(1)\right),
\qquad \mathcal P_A(\lambda)=\sum_j\lambda(x_j)P_j,
\]
then the actual restricted multiplication kernel splits noncanonically as
\[
Z_{r-1}\otimes\mathcal O(1)\oplus\mathcal E_A.
\tag{2}
\]
The splitting uses a constant inverse of $M_{r-1}$ on a chosen complementary source, exactly as in the line calculation. Also
\[
g_A=h^0(\Sigma_A,\mathcal E_A).
\tag{3}
\]
Indeed, a section of $Z_r\otimes\mathcal O$ is constant, and its three linear coefficients must all vanish.

## Two-direction rank

A line in $\Sigma_A$ determined by $A_1\subset A$ is $\mathbb P(\operatorname{ann}(A_1))$. Thus varying $A_1$ supplies an arbitrary general two-dimensional subspace of the three-dimensional transverse parameter space $A^*$. Write $a=\dim Z_r$ and let $j_0(\ell)$ be the dimension of the constant kernel of its pencil. Then
\[
\boxed{\qquad j_0(\ell)\le\frac{a+2g_A}{3}
\quad\text{for a general line }\ell\subset\Sigma_A.\qquad}
\tag{4}
\]
Here is a rank proof that uses the actual three maps. Choose three general parameter directions and let $V_1,V_2,V_3\subset Z_r^*$ be the row spaces of the corresponding maps. Their total span has dimension $a-g_A$. Every pair has the same generic span dimension $\rho_2=a-j_0(\ell)$. Submodularity gives
\[
\dim(V_1+V_2)+\dim(V_1+V_3)+\dim(V_2+V_3)
\ge2\dim(V_1+V_2+V_3).
\]
For completeness, the first two terms are at least $\dim(V_1+V_2+V_3)+\dim V_1$, and $\dim V_1+\dim(V_2+V_3)$ is at least the total-span dimension. Hence $3\rho_2\ge2(a-g_A)$, proving (4). No transverse block has been replaced independently.

If $b=\dim Z_{r-1}$, the elementary minimal-index bound from the line note gives
\[
\boxed{\qquad
s_r(T/L,W_L)_{\mathrm{gen},\ell}
\le b+\frac{a+j_0(\ell)}2
\le b+\frac{2a+g_A}{3}.
\qquad}
\tag{5}
\]
The [principal-cap criterion](principal-cap-schubert-criterion.md) combines (5) with the stronger raw-kernel cap and proves that $g_A\le\tfrac12\binom{3q-1}{q-2}$ on one suitable general three-plane would suffice in its stated range. Such a bound on $g_A$ is not established here.

## Socle image

There is an additional constraint on the target of the actual transverse maps. Choose $A$ in the open set where $\dim Z_r(T/A)$ is locally constant. With $I=(W_R)\subset\Lambda R$, one has
\[
\boxed{\qquad
\operatorname{im}P_j\subset
\operatorname{soc}(\Lambda R/I)_{q+r-1}
\subset C_{r-1}.
\qquad}
\tag{6}
\]
To prove it, fix $a\in Z_r$, $v\in R$, and vary $A$ by replacing $x_j$ with $x_j-tv$. In the corresponding fixed quotient coordinates, $b_i$ has derivative $v c_{ij}$. The constant-rank kernel bundle extends $a$ to a local section $a(t)$. Differentiating its relation gives
\[
M_r\dot a+v\sum_i c_{ij}a_i=0.
\]
Therefore every $v\in R$ kills the class $P_j(a)$ in $\Lambda R/I$, proving (6). This argument uses a general three-plane and does not assert a tangent identity at a rank-jump point.

The identities $W^2=0$ also give the stronger literal relation
\[
b_k\sum_i c_{ij}a_i=c_{kj}\sum_i b_i a_i=0.
\tag{7}
\]
Thus the representatives lie in the common annihilator as well. Since $\dim R=3q-2$ and $q+r-1=2q-3$, top duality identifies the dual of the socle in (6) with
\[
\frac{\operatorname{Ann}(W_R)^{q+1}}
{R\operatorname{Ann}(W_R)^q}.
\tag{8}
\]
In particular, (6) compresses the target to a specific annihilator-generator quotient. It supplies an upper bound on possible transverse rank, rather than the lower bound needed to control $g_A$. A large arbitrary target cannot be used to justify rank for this pencil.

## Balanced transverse operator

The [restriction-core theorem](restriction-core-quotient-cap.md) ensures that a general $A$ can additionally be chosen so that
\[
B:\Lambda^{q-1}R\longrightarrow\Lambda^{2q-1}R,
\qquad B(e)=\beta_R e,
\]
is invertible. Set $E=\Lambda^{q-1}R$ and equip it with the nondegenerate symmetric pairing $\langle e,f\rangle=\operatorname{top}(\beta_R ef)$. For $w\in W_R$, define
\[
A_w=B^{-1}\circ(w\wedge):E\longrightarrow E.
\tag{9}
\]
Every $A_w$ is self-adjoint for this pairing, because $q-1$ is even, and $A_{\beta_R}=1$.

Write $c_j$ for the first transverse coefficient of $\beta$. The equations $\beta h=\beta u=0$ determine the first transverse coefficients of the other two generators uniquely:
\[
c_{h,j}=A_hc_j,\qquad c_{u,j}=A_uc_j.
\]
The remaining first-order equation from $hu=0$ is exactly
\[
\boxed{\qquad [A_h,A_u]c_j=0\quad(j=1,2,3).\qquad}
\tag{10}
\]
Indeed, that equation is $hA_uc_j-uA_hc_j=0$, and applying $B^{-1}$ gives (10). For $a=(a_\beta,a_h,a_u)\in Z_r$, the actual surface maps are therefore
\[
P_j(a)=\bigl[c_ja_\beta+(A_hc_j)a_h+(A_uc_j)a_u\bigr].
\tag{11}
\]
This realizes all three transverse maps using the same two self-adjoint operators and three vectors in their commutator kernel. Their ranks and the common kernel in (1) remain to be bounded. Higher transverse coefficients impose further equations; omitting them does not authorize treating the $c_j$ as an unrestricted independent sample.
