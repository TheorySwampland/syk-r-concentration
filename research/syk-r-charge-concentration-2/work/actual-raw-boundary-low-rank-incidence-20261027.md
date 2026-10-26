# Raw boundary absorption and a low-rank incidence

Date: 2026-10-27. Author: Lacia research team.

Status: a quantitative necessary condition for absorption of actual raw top syzygies, awaiting independent review. In the low multiplier-rank interval, any nonzero absorption forces a family of dimension at least $2q-1$ of quadratic relations involving at most three first-colon vectors. These relations have nonzero actual projected quadrics; they cannot be ordinary linear syzygies already present in the full contraction module. Each relation is equivalent to one explicit constrained linear operator involving the original $b$ and balanced inverse. No exclusion of this incidence or unconditional upper bound for absorption is proved.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual absorption

Let $q\ge19$ be odd and set

$$
n=3q-2,\quad t=q-3,\quad a=2q-2,\quad p=a+1=2q-1,
\qquad E=\Lambda R,\quad S=\operatorname{Sym}(R^*).
$$

Fix a balanced coefficient $\gamma\in E_q$, its inverse

$$
\Gamma^{-1}:E_{2q-1}\xrightarrow{\sim}E_{q-1},
$$

and a nonzero actual cycle class $b\in H_\gamma^{q+1}$. A cycle representative, also denoted $b$, is fixed. Retain

$$
\begin{gathered}
J=\ker(E_t\xrightarrow{b}H_\gamma^{2q-2}),\qquad
\widehat B=J^\perp=bH_\gamma^q\subset E_{2q+1},\qquad r=\dim\widehat B,\\
M=M_J=\ker\bigl[S\otimes\widehat B
\xrightarrow{x\wedge}S(1)\otimes E_{2q+2}\bigr],\\
P=b\mathscr K_\gamma\subset M,
\qquad r\le q^2-9.
\end{gathered}
\tag{1}
$$

The raw module $P$ has $P_1=0$. Its quadratic generators are the actual polynomials

$$
x\longmapsto b\kappa_x(u),\qquad
\kappa_x(u)=x\Gamma^{-1}(xu),\qquad
[u]\in Q^a,\qquad Q=E/(\gamma).
\tag{2}
$$

The full source $Q^a$ in (2) includes the extra scalar quadratic direction. It is not replaced by its cohomological hyperplane.

Define the absorption space

$$
\mathcal A_b=
\ker\left[
\operatorname{Tor}^S_a(P,\mathbb C)_{a+2}
\longrightarrow\operatorname{Tor}^S_a(M,\mathbb C)_{a+2}
\right].
\tag{3}
$$

This is the part of the raw top strand that becomes a boundary in the full contraction module. The [first-strand theorem](actual-first-strand-and-principal-gamma-kernel-20261027.md#isomorphism-on-the-boundary-space) shows that $\gamma$ acts injectively on this space as a literal cycle and carries its full ambient boundary space isomorphically to the lower boundary space. Thus (3) can contribute directly to the raw coefficient-action burden.

## First-colon dimension

Use the exterior realization of the degree-one kernel:

$$
G=\{c\in E_{2q}:Rc\subseteq\widehat B\}
=\{c\in E_{2q}:Jc=0\},\qquad
G\xrightarrow{\sim}M_1,\quad c\longmapsto xc.
\tag{4}
$$

For the second equality, $Rc\subseteq J^\perp$ means that every vector annihilates $Fc\in E_{n-1}$ for every $F\in J$; top pairing makes this equivalent to $Fc=0$. Write $m=\dim G$.

Under volume duality, $G$ is a subspace of $\Lambda^{q-2}R^*$ whose contraction shadow lies in the volume dual of $\widehat B$. Therefore the established [exterior Kruskal--Katona bound](fixed-column-contraction-shadow-amplification-20261025.md#generic-contraction-kernel) gives

$$
\boxed{r\ge\operatorname{sh}_{q-2}(m).}
\tag{5}
$$

The following explicit values fix the relevant threshold:

$$
\begin{aligned}
\operatorname{sh}_{q-2}(2q)&=q^2-q-11,\\
\operatorname{sh}_{q-2}(2q+1)&=q^2-18,\\
\operatorname{sh}_{q-2}(2q+2)&=q^2+q-26.
\end{aligned}
\tag{6}
$$

For completeness, put $k=q-2$. The canonical $k$-binomial expansion of $2q+j=2k+4+j$, for $j=0,1,2$, is

$$
\binom{k+1}{k}+\binom{k}{k-1}
+\sum_{h=0}^{2+j}\binom{k-2-h}{k-2-h}.
$$

Its lower shadow has size

$$
k^2+\sum_{h=0}^{2+j}(k-2-h),
$$

which gives (6). All displayed indices are valid in the stated range. Since $q\ge19$ makes $q^2+q-26>q^2-9$, (1), (5), and monotonicity give

$$
\boxed{m\le2q+1=p+2.}
\tag{7}
$$

The stronger intervals in (6) will give rank-two and rank-one variants below.

## Actual quadratic relation space

Regard a tensor $C\in R^*\otimes G$ as a linear polynomial $C(x)\in E_{2q}$. Define

$$
\mu:R^*\otimes G\longrightarrow M_2,
\qquad C\longmapsto\bigl(x\longmapsto xC(x)\bigr),
$$

and its actual relation subspace

$$
\mathcal R_b=\mu^{-1}(P_2)\subset R^*\otimes G.
\tag{8}
$$

The rank of $C$ means the ordinary rank of its linear map $R\to G$. Equivalently, it is the least number of terms in an expression

$$
C(x)=\sum_{j=1}^{s}\ell_j(x)c_j,
\qquad \ell_j\in R^*,\quad c_j\in G.
\tag{9}
$$

Write $\Sigma_{\le s}$ for the determinantal cone of tensors of rank at most $s$. All dimension statements below are affine dimensions of cones in $R^*\otimes G$. A nonzero such cone of affine dimension $d$ has projectivization of dimension $d-1$.

## Forced low-rank incidence

**Theorem.** Under (1),

$$
\boxed{
\mathcal A_b\ne0
\quad\Longrightarrow\quad
\dim\bigl(\mathcal R_b\cap\Sigma_{\le3}\bigr)\ge2q-1.
}
\tag{10}
$$

There are two stronger alternatives:

$$
\begin{aligned}
r\le q^2-19,\quad\mathcal A_b\ne0
&\Longrightarrow
\dim\bigl(\mathcal R_b\cap\Sigma_{\le2}\bigr)\ge2q-1,\\
r\le q^2-q-12,\quad\mathcal A_b\ne0
&\Longrightarrow
\dim\bigl(\mathcal R_b\cap\Sigma_{\le1}\bigr)\ge2q-1.
\end{aligned}
\tag{11}
$$

Here the rank-one conclusion is a necessary incidence condition, not a claim that such relations are impossible.

To prove the theorem, put $T=(M/P)(1)$, with $T_d=(M/P)_{d+1}$. This is a nonnegatively graded module and

$$
T_0=G,\qquad T_1=M_2/P_2,
\qquad\ker(S_1\otimes T_0\to T_1)=\mathcal R_b.
\tag{12}
$$

The linear Koszul group $K_{p,0}(T)$ is the space of tensors $\delta\in\Lambda^pR^*\otimes M_1$ whose differential lies in $\Lambda^{p-1}R^*\otimes P_2$. The high differential is injective by the [first-strand vanishing](actual-first-strand-and-principal-gamma-kernel-20261027.md#entire-first-linear-strand). Indeed, the hypothesis $r<\binom{2q-3}{q}$ there follows from (1); for $q\ge7$ this binomial is at least $\binom{q+4}{4}>q^2$. Consequently

$$
\boxed{K_{p,0}(T)\xrightarrow{\ d\ }\mathcal A_b\text{ is an isomorphism}.}
\tag{13}
$$

We use [Green, *The Eisenbud--Koh--Stillman Conjecture on Linear Syzygies*, Theorem 4](https://arxiv.org/pdf/alg-geom/9602020): for a nonnegatively graded module with degree-zero dimension $p$, nonvanishing of $K_{p,0}$ forces its affine rank-one relation locus to have dimension at least $p$.

If $m<p$, adjoin $p-m$ free degree-zero generators. The positive Koszul group is unchanged, and every rank-one relation still lies in the original $G$, so this theorem applies directly.

If $m\ge p$, choose $0\ne\alpha\in K_{p,0}(T)$ and a general subspace $L\subset G$ of dimension $m-p\le2$. Form $\overline T=T/(SL)$. Its degree-zero dimension is $p$. The image of $\alpha$ remains nonzero: it is zero as a tensor exactly when its nonzero coefficient span is contained in $L$, a proper closed condition on this Grassmannian. The image is still a Koszul cycle, and it cannot become a boundary because $\overline T_{-1}=0$.

The theorem now gives an affine family of dimension at least $p$ of rank-one relations in $S_1\otimes(G/L)$. Every such relation lifts to $\mathcal R_b$ by subtracting a tensor in $S_1\otimes L$. Choose a linear section of this surjection between relation spaces. The section preserves the family's dimension, and every lifted coefficient space is contained in $L+\mathbb Cc$ for one lift $c\in G$. Its tensor rank is therefore at most $m-p+1\le3$.

The shadow thresholds in (6) similarly give $m\le p+1$ and $m\le p$ in the respective intervals of (11). This proves (10)--(11).

More precisely, when $m>p$, for a general subspace $L\subset G$ of dimension $m-p\le2$, the forced relations may be taken to have coefficient space contained in $L+\mathbb Cc$ for a varying $c\in G$. This retains the common general subspace in Green's conclusion.

## The relation has a nonzero projected quadric

The low-rank cones in (10)--(11) cannot be supplied by ordinary linear syzygies already present in $M$. If $\mu(C)=0$, universal-vector Koszul exactness gives

$$
C(x)=xh\qquad\text{for one }h\in E_{2q-1}.
\tag{14}
$$

If $C\ne0$, then $h\ne0$, and the literal multiplication minor gives

$$
\boxed{\operatorname{rank}C=\dim(Rh)\ge n-(2q-1)=q-1.}
\tag{15}
$$

In particular, every nonzero rank-at-most-three member of $\mathcal R_b$ has a nonzero image in $P_2$. Moreover, two rank-at-most-three tensors with the same image differ by a kernel tensor of rank at most six. Since $q\ge19$, (15) makes this difference zero. Thus

$$
\boxed{\mu\text{ is injective on }\mathcal R_b\cap\Sigma_{\le3}.}
\tag{16}
$$

The projectivized cone maps to $\mathbb P(P_2)$ without a base point and injectively on points. Its image therefore has the same dimension. Under nonzero absorption, (10) consequently supplies a projective family of dimension at least $2q-2$ of nonzero actual projected quadrics, each with a uniquely determined coefficient tensor of rank at most three. This is stronger than merely finding low-rank syzygies of the ambient contraction module.

## Constrained linear operator

The equations defining these quadrics retain a useful first-order form. For $C(x)=\sum_{j=1}^s\ell_j(x)c_j$ with $c_j\in G$, membership in $\mathcal R_b$ means that some $u\in E_a$ satisfies

$$
b\kappa_x(u)=x\sum_{j=1}^s\ell_j(x)c_j.
\tag{17}
$$

Since $b$ has even degree, universal-vector Koszul division gives the equivalent identity

$$
\boxed{
b\Gamma^{-1}(xu)
=\sum_{j=1}^s\ell_j(x)c_j+xh
\quad\text{for every }x\in R,
\quad h\in E_{2q-1}\text{ constant}.
}
\tag{18}
$$

There is one $h$ for the whole polynomial, and it is unique for fixed $u$ and $C$. Indeed, the difference between the left side and $C(x)$ is a linear polynomial of exterior degree $2q$ killed by $x$. Its Koszul preimage has polynomial degree zero. A constant $(2q-1)$-form killed by every vector is zero, proving uniqueness. Changing $u$ by a principal boundary changes only this constant correction and does not change the projected quadric.

The low-rank target can therefore be written as the actual operator

$$
L_{u,h}:R\longrightarrow E_{2q},
\qquad x\longmapsto b\Gamma^{-1}(xu)-xh,
\tag{19}
$$

subject to $L_{u,h}(R)\subseteq G$ and $\operatorname{rank}L_{u,h}\le3$, or the smaller ranks in (11).

There is an equivalent constraint involving the unique actual primitive

$$
\pi:J\longrightarrow E_{q-2},\qquad Fb=\gamma\pi(F).
$$

The image condition in (19) is exactly

$$
\boxed{Fh=\pi(F)u\qquad(F\in J).}
\tag{20}
$$

Indeed, the exterior signs with $t$ even give

$$
F\bigl(b\Gamma^{-1}(xu)-xh\bigr)
=x\bigl(\pi(F)u-Fh\bigr).
$$

The bracket has exterior degree $n-2$, so being killed by every vector is equivalent to its vanishing. Equation (4) then proves the equivalence. Thus (18) is a constrained pencil for the same actual primitive and coefficient, not an arbitrary low-rank matrix model.

## Scope

The contrapositive of (10) is a usable zero-absorption criterion: if the actual rank-at-most-three relation locus in (8) has affine dimension below $2q-1$, then $\mathcal A_b=0$. Equations (18)--(20) express the remaining incidence entirely through the original principal inverse, cycle representative, and primitive.

No such upper dimension bound or rank-one exclusion is proved here. The argument also does not show that nonzero raw coefficient action must be absorbed: some may remain nonzero in the full contraction module. Its contribution is to constrain any absorption that does occur by a large family of nonzero actual quadrics arising from operators of rank at most three, while keeping the scalar quadratic source and all degree-one boundary terms.
