# An explicit even port for the longest weighted block

Date: 2026-10-06. Author: Lacia, `/root/critical_pfaffian/p10_boundary_audit`. Status: analytic contributor result, awaiting fresh whole-source review. The parent proposed the weighted power and its Schur calculation; the author checked its actual cohomology quotient and scope. Contributor `physical_semistability_counterexample` independently checked the weighted endpoint calculation and cone support. The author and contributors `nc_rank_gap` and `physical_semistability_counterexample` derived or checked the cubic comparison below. None is an uninvolved reviewer. No differential matrix, numerical rank trial, determinant trial, certificate replay, or generator inspection was performed.

For every odd $q=2r+1$, the longest weighted block on six exterior variables has an explicit coefficient of the form $(t+Q)^r$ whose primary action is invertible. This advances that individual block by two exterior variables. For $r\ge2$, this is a new even-power witness on the same old tuple used by the accepted odd-action construction. The resulting block has odd-dimensional bottom cohomology, so a second advance cannot use a single even primary action. No simultaneous all-block closure or new physical concentration range is asserted.

## Accepted input

The [common-kernel source](two-variable-common-kernel-progress.md) already constructs the old weighted tuple and an injective mixed-power odd coefficient for every $r\ge2$. The [quadratic-depth source](two-variable-quadratic-depth-obstruction.md) already proves the conditional power-cone support advance and its failure to preserve a chosen quadratic, including the explicit cubic cross quadratic. The [two-variable criterion](two-variable-auxiliary-induction-criterion.md) retains all incoming boundaries and allows two primary actions together with their actual secondary correction. Those mechanisms and the cubic scalar odd-action failure are not new here.

All five complete files below were read, and their hashes were checked. The two reviews accept the cited sources at these bindings.

| Source or review | SHA-256 |
| --- | --- |
| [Common-kernel source](two-variable-common-kernel-progress.md) | `a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345` |
| [Common-kernel review](two-variable-common-kernel-review.md) | `c3eeafdb1626448de317be8154212f6686248413894dd105072b4395ea2c574e` |
| [Quadratic-depth source](two-variable-quadratic-depth-obstruction.md) | `30a208c129d5b7310e38b18b0f45454e3f19411bad6bd8dec6688590ffd07a4c` |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| [Even-auxiliary review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

## Actual weighted endpoint

Let $A,B$ be three-dimensional spaces with bases $a_i,b_i$, and set

$$
X=A\oplus B,\qquad
\sigma=a_1a_2a_3+b_1b_2b_3,\qquad
Q=\sum_{i=1}^3a_ib_i.
$$

For $r\ge2$, put

$$
M_r=\mathbb C[t]/(t^r)\otimes\Lambda X,
\qquad |t|=2,\qquad q=2r+1,
\qquad \delta=t^{r-1}\sigma.
\tag{1}
$$

The longest-block parameters are $h=r-1$, $s=6$, and $\ell=2$. Write $U=H(M_r,\mu_\delta)$. The differential is nonzero on degree zero and injective on degree one: the $A$ and $B$ components of $\sigma X$ have distinct exterior bidegrees $(1,3)$ and $(3,1)$. The Frobenius functional

$$
\lambda=[t^{r-1}a_1a_2a_3b_1b_2b_3]
$$

has top degree $\nu=2r+4$. Thus duality proves

$$
\operatorname{supp}U\subseteq[2,2r+2]=[2,q+1].
\tag{2}
$$

Let $V=A\wedge B\cong A\otimes B$. The cross space $V$ is killed by $\sigma$, while multiplication by $\sigma$ on $\Lambda^2A$ and $\Lambda^2B$ is injective into distinct exterior bidegrees. The pure $t$ class is killed by truncation. Degree two has no incoming differential, so

$$
U^2=V\oplus\mathbb Ct,\qquad \dim U^2=10.
\tag{3}
$$

Its complementary endpoint is the actual quotient

$$
U^{2r+2}
=\frac{t^{r-1}\Lambda^4X\oplus t^{r-2}\Lambda^6X}
{t^{r-1}\sigma X}.
\tag{4}
$$

All numerator elements are closed, and the displayed denominator is the entire incoming image. It has dimension six, so (4) also has dimension ten. Frobenius duality identifies it with $(U^2)^*$.

For cross forms $u=\sum U_{ij}a_ib_j$ and $v=\sum V_{ij}a_ib_j$, define

$$
S_Q(u,v)=[a_1a_2a_3b_1b_2b_3](Quv).
$$

Direct exterior multiplication gives

$$
S_Q(u,v)=\operatorname{tr}(UV)-\operatorname{tr}(U)\operatorname{tr}(V).
\tag{5}
$$

Indeed, moving the three $B$ factors past the $A$ factors contributes a minus sign, and contracting the two three-dimensional alternating tensors gives the difference of the two trace expressions. Under the coefficientwise pairing of matrices, (5) corresponds to $U\mapsto U^{\mathsf T}-\operatorname{tr}(U)I_3$. A zero image forces $U$ to be scalar and then zero by taking traces. Hence $S_Q$ is nondegenerate. The fixed orientation gives

$$
K:=S_Q(Q,Q)=[a_1a_2a_3b_1b_2b_3](Q^3)=-6.
\tag{6}
$$

## Explicit power witness

Take the actual even coefficient

$$
P=(t+Q)^r\in M_r^{q-1}.
\tag{7}
$$

The pure $t^r$ term vanishes, so this is an allowed weighted coefficient. Test its induced endpoint action against (3) using the perfect pairing. On $V\oplus\mathbb Ct$, the bilinear form $([u],[v])\mapsto\lambda(Puv)$ has blocks

$$
\begin{pmatrix}
rS_Q & \binom r2 S_Q(-,Q)\\
\binom r2 S_Q(Q,-) & \binom r3 K
\end{pmatrix}.
\tag{8}
$$

Each coefficient follows by selecting the unique possible exterior degree: one factor of $Q$ for $V\times V$, two for $V\times\mathbb Ct$, and three for $\mathbb Ct\times\mathbb Ct$. In particular, the lower-right entry is zero when $r=2$; its nondegeneracy comes from the cross term.

Since $rS_Q$ is nondegenerate, completing the square leaves the scalar

$$
\left(\binom r3-\frac{\binom r2^2}{r}\right)K
=-\frac{r(r-1)(r+1)}{12}K
=\frac{r(r-1)(r+1)}2\ne0.
\tag{9}
$$

Consequently

$$
\boxed{(t+Q)^r:U^2\xrightarrow{\sim}U^{2r+2}
\quad\text{for every }r\ge2.}
\tag{10}
$$

This proves an isomorphism on the actual cohomology quotient (4), not just a chain-level injection.

The calculation also gives a two-scalar criterion for a small actual coefficient family. For $r\ge3$, let

$$
P_{\alpha,\beta,\gamma}
=\alpha t^{r-1}Q+\beta t^{r-2}Q^2+\gamma t^{r-3}Q^3.
$$

Its endpoint action is invertible if and only if

$$
\alpha\ne0,\qquad \alpha\gamma-\beta^2\ne0.
\tag{11}
$$

When $\alpha=0$, the restriction from the nine-dimensional $V$ has image of dimension at most one, so invertibility is impossible. When $\alpha\ne0$, the same square completion proves (11). For $r=2$, omit the last term and set $\gamma=0$; the criterion becomes $\alpha\beta\ne0$. The power in (7) has $(\alpha,\beta,\gamma)=(r,\binom r2,\binom r3)$.

For $r=1$, $t=0$, $q=3$, and $U^2=V$ has dimension nine. The already accepted cubic calculation is exactly $P=Q$ and (5); thus the construction includes this endpoint separately.

## Support advance and limitation

Adjoin exterior generators $x,y$ and use

$$
\delta'=t^{r-1}\sigma+x(t+Q)^r,
\tag{12}
$$

with $y$ free. The exact bottom criterion has primary stack $(P,0)$ and zero secondary coefficient. Equation (10), or the accepted cubic endpoint at $r=1$, therefore gives

$$
\operatorname{supp}H(M_r\otimes\Lambda(x,y),\delta')
\subseteq[3,2r+3]=[3,q+2].
\tag{13}
$$

Before adjoining $y$, the ordinary cone has support in $[3,2r+2]$: its degree-two cohomology is the kernel of the invertible endpoint map, and its top extreme vanishes by duality. Tensoring the free exterior factor gives (13). This is an explicit advance from $s=6$ to $s=8$ for every longest block.

The power witness supplies only the endpoint map, not all centered Lefschetz powers. Its output also cannot support another advance by a single even primary coefficient. For $r\ge2$, the old degree-three space is

$$
U^3=\ker(\sigma:\Lambda^3X\to\Lambda^6X)\oplus tX,
\qquad \dim U^3=19+6=25.
$$

There is no incoming degree-three differential. The cone exact sequence and (2) give a short exact sequence with outer terms $xU^2$ and $U^3$ in degree three. Adding $y$ changes nothing in that degree because the cone has zero degree-two cohomology. Thus the output bottom has dimension $10+25=35$. For $r=1$, the same count is $9+18=27$.

Every even coefficient of degree $q-1$ on the new algebra induces an alternating endpoint pairing on degree-three cohomology: exchanging the two degree-three factors changes its sign. An alternating form in dimension $35$, or $27$, is singular. This excludes every single even primary action on this output, including every quadratic power. The unrestricted two-primary-plus-secondary criterion is unaffected.

The displayed tuple is also not a simultaneous all-length witness. If $r\ge2$ and (12) is reduced modulo $t^{r-1}$, the old term disappears and the differential has the exterior factor $x$. Therefore the degree-one class $[x]$ survives, whereas that shorter block on eight exterior variables requires bottom degree two. The common-coefficient open argument permits this individual longest-block witness to intersect a separately established old good locus; it does not by itself construct successful extensions of all remaining blocks. The previously accepted bounded eight-variable closure is not enlarged here.

## Cubic family comparison

The same cubic on six variables gives a direct comparison with semistability and noncommuting coefficients. This comparison concerns the full odd linear coefficient family, whereas (10) uses an even coefficient.

For $r=1$, tensoring the two volume complexes gives the actual cohomology module

$$
U=(\Lambda^1A\oplus\Lambda^2A)
\otimes(\Lambda^1B\oplus\Lambda^2B).
\tag{14}
$$

It has dimensions $(9,18,9)$ in degrees $(2,3,4)$, is generated in degree two, and has vector socle only in degree four. Its Frobenius pairing has top degree six. Thus this is a principal exterior cohomology module with the required central support and stronger than top-two socle confinement.

Let $T_v:U^2\to U^3$ be multiplication by $v\in X$. Choose orthonormal bases of the exterior powers. For a basis vector $a_i$, let $L_i:A\to\Lambda^2A$ be exterior multiplication by $a_i$. Elementary wedge identities give

$$
\sum_{i=1}^3L_i^*L_i=2I_A,
\qquad \sum_{i=1}^3L_iL_i^*=2I_{\Lambda^2A}.
$$

The analogous identities on $B$ show that the six coefficient maps satisfy

$$
\sum_{v\in\{a_i,b_i\}}T_v^*T_v=4I_{U^2},
\qquad
\sum_{v\in\{a_i,b_i\}}T_vT_v^*=2I_{U^3}.
\tag{15}
$$

For a subspace $S\subseteq U^2$, write $W=XS\subseteq U^3$ and let $P_S,P_W$ be orthogonal projections. Since $T_vS\subseteq W$,

$$
4\dim S=\sum_v\|T_vP_S\|_{\mathrm{HS}}^2
\le\sum_v\|P_WT_v\|_{\mathrm{HS}}^2
=2\dim W.
$$

Hence this actual family satisfies the normalized rectangular semistability inequality

$$
\boxed{\dim(XS)\ge2\dim S\quad\text{for every }S\subseteq U^2.}
\tag{16}
$$

Nevertheless every scalar member $T_v$ is noninjective on its nine-dimensional source. Writing $v=a+b$, the class $ab$ is a nonzero kernel vector when both components are nonzero; the one-component case has a three-dimensional kernel, and $v=0$ is immediate. This scalar failure was already established in the accepted criterion.

One can also exhibit an injective size-two amplification without invoking a general noncommutative-rank theorem. In source basis $(a_1,a_2,a_3)$ and target basis $(a_2a_3,a_3a_1,a_1a_2)$, multiplication by $z_1a_1+z_2a_2+z_3a_3$ is

$$
\begin{pmatrix}0&-z_3&z_2\\z_3&0&-z_1\\-z_2&z_1&0\end{pmatrix}.
$$

Set

$$
D=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
F=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad (z_1,z_2,z_3)=(-F,D,-I_2).
$$

The amplified map on $A\otimes\mathbb C^2$ is

$$
\mathcal S=\begin{pmatrix}0&I_2&D\\-I_2&0&F\\-D&-F&0\end{pmatrix}.
\tag{17}
$$

A kernel vector $(u,v,w)$ satisfies $v=-Dw$, $u=Fw$, and $(FD-DF)w=0$. But

$$
FD-DF=\begin{pmatrix}0&-2\\2&0\end{pmatrix}
$$

is invertible. Thus (17) is invertible. Tensoring it with $I_B$ gives an injective map from $U^2\otimes\mathbb C^2$ into the first summand $(\Lambda^2A\otimes B)\otimes\mathbb C^2$ of $U^3\otimes\mathbb C^2$.

The noncommuting coefficient choice has therefore removed the scalar odd-action kernel, even though no scalar choice does. Self-duality, the actual exterior-module structure, central support, socle confinement, normalized semistability, and this explicit full-column-rank amplification still do not imply an injective scalar odd coefficient. The even port (10) supplies the positive action needed for the stated one-step support advance.
