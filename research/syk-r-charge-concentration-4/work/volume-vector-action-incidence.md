# Vector-action incidence for the highest nonvolume coefficient

Date: 2026-11-15. Status: the full-coefficient action floor, quotient-stratum estimate, and exact projection-kernel reduction below have complete derivations, pending independent review. They control the map into body cohomology that precedes the volume resolvent. They do not prove injection of the complete resolvent or RC.

The [entry](../ENTRY.md) was reread in full. Inputs are the [interior relation model](odd-volume-interior-relation.md), its [exact body-cohomology transfer](odd-volume-cohomology-transfer.md), and the accepted [initial-layer factor theorem](primitive-two-variable.md#the-factor-theorem-extends-through-the-initial-layer). No finite physical instance or numerical rank is used.

## Actual coefficient family

Use the first-failure notation

$$
q=2h+1\ge5,\qquad p\ge q+1,\qquad
\dim W=2p+1,\qquad A=H_c,
\qquad \operatorname{supp}A\subseteq[p-h,p+h+1].
$$

Fix $c,C_1,\ldots,C_{q-2}$, so the complete interior map $M:S\to T$ is fixed. Write

$$
Z=\ker M,\qquad U=A^p,\qquad
S_1=L\otimes A^{p-1},\qquad
\pi_1:Z\longrightarrow S_1.
$$

Choose a basis $x_1,\ldots,x_q$ of $L$ and normalize the complementary $(q-1)$-forms $\widehat x_i$ so that the exterior signs are absorbed into the independent vectors $w_i$. Vary

$$
C_{q-1}=\sum_{i=1}^q\widehat x_i\,w_i,
\qquad (w_1,\ldots,w_q)\in W^q.
$$

The complete transfer gives the actual affine family

$$
\boxed{R_w(a)=R_{\rm base}(a)+\sum_{i=1}^q w_i a_i,
\qquad \pi_1(a)=\sum_i x_i\otimes a_i.}
\tag{1}
$$

Indeed $C_{q-1}$ occurs in $D_{q-1}$ only through its literal multiplication, and among the top-row maps $D_{q-r}|_{S_r}$ only $r=1$ can contain it. Every other contribution to $R$ depends solely on the already fixed lower components. No source correction of $M$ varies with $w$.

## An all-q vector-action floor

For every $0\ne a\in A^{p-1}$, the initial-layer factor theorem applies: its degree $p-1$ is at most $(p-h)+q-3$. It identifies the annihilator of every $\ell$-plane $K\subset W$ with

$$
\det K\otimes H_{c\bmod K}^{p-1-\ell}(W/K).
\tag{2}
$$

Consequently

$$
\dim\operatorname{Ann}_W(a)\le p-1,
\qquad \dim(Wa)\ge p+2.
\tag{3}
$$

The annihilator dimension $p-2$ is impossible. It would give a representative $\det K\wedge v$ with a nonzero quotient vector $v$, providing an additional literal linear annihilator. Thus vector-action rank $p+3$ does not occur.

The minimum rank $p+2$ has an exact coefficient-incidence description. It requires an annihilator $K$ of dimension $p-1$ and a nonzero quotient class in degree zero, hence

$$
c\bmod K=0\quad\text{on a quotient of dimension }p+2.
$$

The universal incidence has coefficient codimension $\binom{p+2}{q}$ over a Grassmannian of dimension $(p-1)(p+2)$. In the complete range under consideration,

$$
\binom{p+2}{q}>(p-1)(p+2).
\tag{4}
$$

For a symbolic proof, set $t=p+2\ge q+3$. At $t=q+3$, the ratio of the two sides is $(q+2)(q+1)/(6q)>1$ for $q\ge5$. The ratio $\binom tq/[t(t-3)]$ increases with $t$, since its successive quotient is

$$
\frac{t(t-3)}{(t+1-q)(t-2)}>1,
$$

equivalently $(q-2)t-2q+2>0$. This proves (4) uniformly.

The incidence therefore has proper image in the full body coefficient space. Intersecting its complement with the available concentration open proves

$$
\boxed{\dim(Wa)\ge p+4
\quad\text{for every }0\ne a\in H_c^{p-1},
\quad q\ge5,\ p\ge q+1,}
\tag{5}
$$

on one nonempty full-coefficient open. This is simultaneous over all coefficient-dependent classes. It does not assume that every quotient of $c$ is generic. The cubic endpoint results concern a different interaction and are not rederived here.

## General annihilator stratum

There is an explicit refinement of (5). For $0\le r\le p-1$, put

$$
\ell=p-1-r,\qquad m=p+2+r,
\qquad b_{m,q,r}=\sum_{j\ge1}(-1)^{j-1}\binom m{r-jq}.
$$

Let $\Sigma_r(c)\subset\mathbb P(A^{p-1})$ be the stratum with exact annihilator dimension $\ell$, so its vector-action rank is $p+2+r$. Formula (2) identifies it with quotient classes of degree $r$ having zero linear annihilator. Repeated quotienting gives a lower cohomology gap below

$$
(p-h)-\ell=r-h+1.
$$

All incoming degrees $r-jq$, $j\ge1$, lie below that gap. Exactness in those degrees therefore makes the dimension of the incoming boundary space precisely $b_{m,q,r}$.

For every nonzero $r$-form $\eta$ on the quotient, multiplication by $\eta$ on $q$-forms has rank at least

$$
\binom{m-r}{q}=\binom{p+2}{q}.
$$

The proof selects a nonzero coordinate coefficient of $\eta$ and restricts the input to a complementary $(m-r)$-plane. Counting quotient cycle representatives, subtracting their full incoming-boundary fiber, and adding the Grassmannian dimension now gives, for generic ambient $c$,

$$
\boxed{\dim\Sigma_r(c)\le
(p-1-r)(p+2+r)+\binom{p+2+r}{r}-1
-b_{p+2+r,q,r}-\binom{p+2}{q}.}
\tag{6}
$$

A negative bound means that the stratum is absent. This is the same actual quotient-incidence mechanism as the predecessor's [annihilator incidence theorem](../../syk-r-charge-concentration-3/work/radical-annihilator-incidence.md), applied inside the initial layer rather than only at the bottom degree. Special quotient coefficients and their boundary spaces remain in the count.

For each fixed odd $q\ge5$, the right side is negative for every $0\le r<q$ once $p$ is sufficiently large: the subtracted binomial has degree $q$ in $p$, whereas the positive terms have degree at most $\max(2,q-1)$. Thus (6) gives the explicit sufficient inequalities for the stronger eventual floor

$$
\dim(Wa)\ge p+q+2.
\tag{7}
$$

No uniform numerical onset is asserted beyond checking the displayed symbolic inequalities, and no bound on the dimension of $A^{p-1}$ follows from this action floor.

## Exact fixed projection kernel

Set

$$
K_0=\ker\pi_1,\qquad
F_0=K_0\cap\ker R_{\rm base},\qquad
J_0=R_{\rm base}(K_0),\qquad
P=\pi_1(Z).
\tag{8}
$$

Every vector of $F_0$ is killed by (1) for every $w$. Under the transfer identification, it therefore supplies a permanent bottom class for every scalar volume coefficient $f$ as well. Varying $C_{q-1}$ or $f$ cannot repair it while the lower components remain fixed.

If $F_0=0$, choose a section $s:P\to Z$ of $\pi_1$. Then $R_w$ is injective precisely when the induced map

$$
\overline R_w:P\longrightarrow U/J_0,
\qquad
\overline R_w(a)=R_{\rm base}(s(a))+\sum_iw_i a_i\pmod{J_0}
\tag{9}
$$

is injective. The map is independent of the section modulo $J_0$. Indeed a zero of (9) has its image in $J_0$, and the unique corresponding element of $K_0$ cancels that image to give a kernel vector of $R_w$; the reverse implication is immediate.

For a fixed nonzero tuple $a=(a_i)\in P$, let

$$
\rho(a)=\dim\frac{W\operatorname{span}(a_1,\ldots,a_q)+J_0}{J_0}.
\tag{10}
$$

The equation $\overline R_w(a)=0$ is either empty or an affine subspace of $W^q$ of codimension exactly $\rho(a)$. This follows because the independent $w_i$ evaluate onto the actual sum $\sum_iWa_i$, and then one takes the fixed quotient by $J_0$. It is not the rank of a matrix with independently adjustable target entries.

Accordingly, the sufficient incidence condition is

$$
\dim\{[a]\in\mathbb P(P):\rho(a)=r\}<r
\quad\text{for every nonempty solvable stratum}.
\tag{11}
$$

If every nonzero class in $A^{p-1}$ has vector-action rank at least $\mu$, then $\rho(a)\ge\max(0,\mu-\dim J_0)$. This proves generic injection of $R_w$ whenever $F_0=0$ and $\dim Z\le\mu$. With (5), one may take $\mu=p+4$ in the complete stated range; larger floors supplied by (6) can be substituted.

## Generic residual bound

The same conclusion has a useful form even when $F_0\ne0$. Let $z=\dim Z$, $f_0=\dim F_0$, and take $w$ where (1) has its maximum rank. Its ordinary first-normal equation gives

$$
\sum_iW a_i\subseteq\operatorname{im}R_w
\qquad(a\in\ker R_w).
\tag{12}
$$

To prove it, vary $w$ in any constant coefficient direction and differentiate a local kernel section on the maximal-rank open. The resulting variation of $R_w(a)$ lies in the old image. This retains the moving source; no constant-kernel assumption is made.

If the kernel is contained in $K_0$, it equals $F_0$. Otherwise it contains a vector with some $a_i\ne0$, and (12) gives $\operatorname{rank}R_w\ge\mu$. Therefore

$$
\boxed{f_0\le\dim\ker R_w\le\max\{f_0,z-\mu\}
\quad\text{for generic }w.}
\tag{13}
$$

In particular $z-f_0\le\mu$ forces the generic kernel to be exactly the fixed invisible space $F_0$. The condition $F_0=0$, $z\le p+4$ is a sufficient criterion for the first necessary resolvent condition $R_w$ injective.

The complete volume problem still requires injection of

$$
\overline B(fI-S_0)^{-1}R_w
$$

on $Z$. Equations (5)–(13) neither bound $z$ uniformly nor show that the resolvent image avoids $\ker\overline B$. They isolate the precise part invisible to the highest nonvolume coefficient and the actual rank budget available on its visible projection.
