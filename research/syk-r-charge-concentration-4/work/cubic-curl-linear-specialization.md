# The cubic curl under a common linear factor

Date: 2026-11-01. Status: the exact specialized-kernel isomorphism, its bundle description, and the retained odd-endpoint closure below have complete derivations, pending independent review. The older endpoint in the resulting symmetric operator is allowed by RC and is not assumed zero. No all-dimension cubic RC conclusion is claimed.

The unit [entry](../ENTRY.md) was reread in full. The [actual endpoint-action bridge](cubic-endpoint-action.md), [full quotient-plane transfer](all-dimension-plane.md), and preceding lower-gap cone identities are accepted inputs. No finite physical instances or numerical ranks are computed.

## The actual specialization

Put $b=p-1$ and split the odd predecessor as

$$
V=V_0\oplus\mathbb Cz,\qquad
\dim V_0=2p=2b+2,
\qquad C=C_0+zB.
$$

Assume the even predecessor $C_0$ is concentrated, and write

$$
M=H_{C_0}(V_0),\qquad
A=H_C^b\hookrightarrow M^b.
$$

The actual cone identifies this image with

$$
A=\ker(\overline B:M^b\to M^{b+2}).
\tag{1}
$$

Choose independent $v_1,v_2,v_3\in V_0$, set $L=\langle v_1,v_2,v_3\rangle$, and specialize the three quadratic curl coefficients to

$$
B_i^{\mathrm{curl}}=zv_i.
$$

The target injection in the endpoint-action theorem gives

$$
B_i^{\mathrm{curl}}a_j=B_j^{\mathrm{curl}}a_i
\quad\Longleftrightarrow\quad
v_i a_j=v_j a_i\quad\text{in }M^{b+1}.
\tag{2}
$$

The problem is therefore an actual linear-action curl on a subspace of the even bottom cohomology. It is not a curl for three independently chosen matrices.

## The older odd endpoint and the full transfer

Choose a complement $W'$ to $L$ in $V_0$, so $\dim W'=2b-1$, and decompose

$$
C_0=\eta+C_1+C_2+C_3,
\qquad C_j\in\Lambda^jL\otimes\Lambda^{3-j}W'.
\tag{3}
$$

Let $H=H_\eta(W')$. On the full generic predecessor open,

$$
\operatorname{supp}H\subseteq[b-2,b+1].
$$

Use the notation

$$
P=H^{b-2},\qquad Q=H^{b-1},\qquad
R=H^b,\qquad S=H^{b+1}.
\tag{4}
$$

Thus $P$ is the earlier odd-dimensional tied endpoint; concentration does not force it to vanish. Top-wedge duality identifies $R\simeq Q^*$ and $S\simeq P^*$, up to a constant determinant line.

Choose a contraction $(I,\Pi,h)$ of the actual $\eta$-complex onto $H$, and extend it with the exterior signs to $\Lambda L\otimes\Lambda W'$. Let $T_j$ be multiplication by $C_j$. The exact transferred differential on $\Lambda L\otimes H$ is

$$
\begin{aligned}
D_1&=\Pi T_1I,\\
D_2&=\Pi T_2I-\Pi T_1hT_1I,\\
D_3&=\Pi T_3I-\Pi T_1hT_2I-\Pi T_2hT_1I
+\Pi T_1hT_1hT_1I.
\end{aligned}
\tag{5}
$$

Every term of higher $L$-degree is zero. This transfer is exterior-linear for multiplication by vectors in $L$, because the original contraction is extended from the body $W'$. Hence the action in (2) remains literal multiplication by the $v_i$ in this model.

Write

$$
C_1=\sum_i v_i\beta_i,\qquad
\overline\beta_i:P\to R.
$$

Each of these three chosen maps is injective on the common generic open. Indeed, the coefficient $\eta+v_i\beta_i$ is a full generic cubic in the smaller even dimension $2b$. Its cohomology below degree $b-1$ vanishes, so its cone sequence makes

$$
\boxed{\overline\beta_i:P\hookrightarrow R\qquad(i=1,2,3).}
\tag{6}
$$

Only these three fixed-basis maps are asserted injective. A coefficient-dependent combination $\sum t_i\overline\beta_i$ may have a kernel, and all such directions remain in the analysis below.

At physical degree $b$, the transferred source is exactly

$$
R\oplus(L\otimes Q)\oplus(\Lambda^2L\otimes P).
\tag{7}
$$

There is no incoming transferred source in degree $b-3$. Thus every class of $M^b$ has a unique representative in the kernel of $D=D_1+D_2+D_3$ on (7). At physical degree $b+1$, all incoming boundaries come from $P$ in degree $b-2$.

## Every curl primitive vanishes

Let $a_1,a_2,a_3\in M^b$ satisfy (2), and use their unique transferred cycle representatives $\widetilde a_i$ in (7). Each curl relation has an actual primitive

$$
v_i\widetilde a_j-v_j\widetilde a_i=D\rho_{ij},
\qquad \rho_{ij}\in P.
\tag{8}
$$

Fix the third index $k\notin\{i,j\}$. In $L$-degree one, the left side of (8) has only the $v_i$ and $v_j$ components. The coefficient of $v_k$ on the right is exactly $\overline\beta_k\rho_{ij}$. By (6),

$$
\rho_{ij}=0.
$$

Consequently the cohomological curl is automatically strict in these transferred coordinates:

$$
\boxed{v_i\widetilde a_j=v_j\widetilde a_i\quad\text{literally}.}
\tag{9}
$$

This conclusion uses the actual incoming space $P$ and its third coefficient map. It does not discard a primitive on the grounds that its degree is supposedly below the older endpoint.

For three independent odd exterior generators, (9) implies

$$
\Lambda^2L\,\widetilde a_i=0\qquad(i=1,2,3).
\tag{10}
$$

If the two multiplying indices include $i$, multiply the corresponding curl relation by that generator. If all three indices are distinct, cycle the three equalities and anticommutations to obtain a term equal to its own negative; characteristic zero makes it vanish. In the free $\Lambda L$-factor, (10) kills the $L$-degree-zero and degree-one parts of (7). There is no degree-three part in (7). Thus every $\widetilde a_i$ lies in $\Lambda^2L\otimes P$.

Fix a volume $\nu=v_1v_2v_3$, and write

$$
\widetilde a_i=\sum_j(\iota_j\nu)\,s_{ij},
\qquad s_{ij}\in P,
\tag{11}
$$

where $v_i\iota_j\nu=\delta_{ij}\nu$. Equation (9) says exactly $s_{ij}=s_{ji}$. Since all these representatives have $L$-degree two, their cycle equation retains only $D_1$ and becomes

$$
\sum_j\overline\beta_j s_{ij}=0\qquad(i=1,2,3).
\tag{12}
$$

## The exact symmetric kernel

Define the actual operator

$$
\Psi_\beta:\operatorname{Sym}^2L^*\otimes P
\longrightarrow L^*\otimes R,
\qquad
(s_{ij})\longmapsto
\left(\sum_j\overline\beta_j s_{ij}\right)_i.
\tag{13}
$$

The fixed determinant factor from (11) is suppressed. Equations (8)–(12), and their converse, prove

$$
\boxed{
\{(a_i)\in(M^b)^3:v_i a_j=v_j a_i\}
\simeq\ker\Psi_\beta.
}
\tag{14}
$$

The converse is literal: a symmetric array in (13)'s kernel defines the representatives (11); (12) makes them cycles, (9) gives their curl, and no incoming boundary exists at degree $b$. Thus (14) is an isomorphism, not only a necessary projection condition.

The new operator has source dimension $6\dim P$ and target dimension $3\dim R$. It is different from the original curl on $3\dim A$ source coordinates. Its three coefficient maps are the actual quadratic actions on the same earlier endpoint $P$.

## A coherent-sheaf description

On the coefficient plane $\mathbb P(L^*)$, form the actual net map

$$
\beta:P\otimes\mathcal O(-1)\longrightarrow R\otimes\mathcal O,
\qquad \beta(t)=\sum_i t_i\overline\beta_i,
$$

and let $\mathcal E_\beta=\operatorname{coker}\beta$. The map is injective as a sheaf because it is injective at the three selected points in (6), hence has full generic rank. It need not be injective on every fiber. The cokernel, including its rank-drop structure, is retained.

Twist its exact presentation by $\mathcal O(-4)$. Since the intermediate cohomology of line bundles on $\mathbb P^2$ vanishes,

$$
H^1(\mathcal E_\beta(-4))
\simeq\ker\left[
P\otimes H^2(\mathcal O(-5))
\longrightarrow R\otimes H^2(\mathcal O(-4))
\right].
$$

After fixing determinant lines and using divided-power coordinates, the displayed map is exactly (13). Hence

$$
\boxed{\ker\Psi_\beta\simeq H^1(\mathbb P(L^*),\mathcal E_\beta(-4)).}
\tag{15}
$$

No stability, local freeness, or generic-independent-entry assumption is used. In particular, a general vanishing theorem for arbitrary Steiner bundles cannot be substituted for (15) without proving its hypotheses for this actual net.

## The external quadratic coefficient is still required

The original odd endpoint is the subspace (1), not all of $M^b$. For $s\in\ker\Psi_\beta$, let $\alpha_i(s)$ be the row class (11). The actual specialized curl is therefore

$$
\boxed{
\mathcal K_{\mathrm{special}}
\simeq
\left\{s\in\ker\Psi_\beta:
\overline B\alpha_i(s)=0\text{ in }M^{b+2}
\text{ for every }i\right\}.
}
\tag{16}
$$

The external $B$ is independent of the components of $C_0$, but its action has the actual target boundary quotient. To record that quotient explicitly, decompose $B=B^{(0)}+B^{(1)}+B^{(2)}$ by $L$-degree, and write $R_j$ for multiplication by $B^{(j)}$. The induced chain map is obtained by the same transfer as (5). On a row $\alpha\in\Lambda^2L\otimes P$, only the following terms survive:

$$
\begin{aligned}
\mathcal B_0&=\Pi R_0I,\\
\mathcal B_1&=\Pi R_1I-\Pi R_0hT_1I-\Pi T_1hR_0I,\\
B_H\alpha&=\mathcal B_0\alpha+\mathcal B_1\alpha.
\end{aligned}
\tag{17}
$$

They have $L$-degrees two and three, respectively. The quadratic $B^{(2)}$ part and all higher corrections vanish here by $\dim L=3$.

The complete incoming source in degree $b+2$ is $Q\oplus(L\otimes P)$ in degree $b-1$. Thus $\overline B\alpha=0$ is exactly the existence of $u\in Q$ and $w\in L\otimes P$ satisfying

$$
\boxed{
D_1u=0,\qquad
\mathcal B_0\alpha=D_2u+D_1w,\qquad
\mathcal B_1\alpha=D_3u+D_2w.
}
\tag{18}
$$

All three rows and the operators in (5) and (17) are actual. In particular, neither injectivity of a body component of $B$ nor its raw action on $P$ permits deleting the terms on the right of (18). This is the retained obstruction after the symmetric-kernel reduction.

## The independent body step

The companion [body-quadratic bridge](cubic-curl-body-bridge.md) records the exact principal cancellation for $B^{(0)}=\beta_i$ and the smaller-even change of body $Y=\eta+z\beta_0$. Its linear-form homology retains the older endpoint in dimensions $(\dim P,2\dim P,\dim P)$ and has trivial induced exterior action; the higher transferred corrections remain required. These facts do not by themselves prove injection of an independent body quadratic on (16).

## Source-rank consequence

The coefficient rank of the original curl triple is the row-flattening rank of the symmetric $P$-valued array in (13), by the injective realization (11).

If this rank is one, symmetry forces

$$
s_{ij}=\lambda_i\lambda_j a,
\qquad 0\ne a\in P,
\qquad 0\ne\lambda\in L^*.
$$

Equation (12) becomes

$$
\boxed{\beta(\lambda)a=0.}
\tag{19}
$$

Thus a rank-one specialized source requires a rank-drop point of the actual earlier quadratic net. It is not excluded merely because the three fixed-basis maps in (6) are injective.

If the source rank is two, a change of basis puts its symmetric array in a two-by-two corner. The remaining equations are

$$
\beta_1 a+\beta_2 c=0,
\qquad
\beta_1 c+\beta_2 d=0,
\qquad a,c,d\in P.
\tag{20}
$$

They retain a two-step relation for the same actual pencil. When that coefficient line contains a full-rank point, let $\mathcal E_{12}$ be the cokernel of its injective sheaf map $P\otimes\mathcal O(-1)\to R\otimes\mathcal O$ on $\mathbb P^1$. Twisting by $\mathcal O(-3)$ and taking cohomology identifies the kernel in (20) with

$$
H^0(\mathbb P^1,\mathcal E_{12}(-3)).
\tag{21}
$$

A line lying entirely in the net's rank-drop locus requires its sheaf kernel to be retained and is not covered by that short exact presentation. Equations (19)–(21) are actual source constraints, not generic pencil classifications replacing the exterior action.

## The open continuation

The specialization has been computed exactly: the complete even-bottom curl is the symmetric six-copy operator (13), or the coherent-sheaf group (15); the actual odd endpoint additionally imposes (18) on every row. The earlier endpoint $P=H_\eta^{b-2}$ is an allowed tied group, so none of these formulas proves it zero.

A useful next step would prove vanishing of the actual group (15), or show that its realized rows are removed by the full external-$B$ condition (18), or construct a transverse perturbation of the three quadratic curl coefficients with a nonzero induced map on the remaining kernel and cokernel. No such vanishing or transverse injection is asserted here. The full primitive operators are the data that such a continuation must retain.
