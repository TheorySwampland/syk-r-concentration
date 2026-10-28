# The actual descendant equation and the transient degree bound

Date: 2026-10-28. Status: the explicit descendant equation, its finite horizontal normalization, and the relative degree bound below are proved. No unconditional increasing lower bound on the degree of $G_r$ has been obtained. This bounded continuation does not prove the first-wall group vanishes.

The [entry](../ENTRY.md) was reread in full. The [actual differential](coefficient-change-of-rings-differential.md) and [physical edge bridge](coefficient-physical-edge-map.md) are inputs. This note retains their actual F-linear resolution and shared exterior multiplication. It does not invoke an ascending-chain argument for the descending filtration.

## The two different filtrations

Assume $q\ge5$ is odd and $N=3q+3$. Continue to use $E=\Lambda V$, $T=E_q$, $S=\operatorname{Sym}(T^*)$, $R=\Lambda(T)$, $F=\bigoplus_aE_{aq}$, and the actual resolution

$$
P_i=F(-i)\otimes K_i\longrightarrow M_2,
\qquad K_0=E_2.
\tag{1}
$$

The descending page filtration is

$$
G_2\supseteq G_3\supseteq\cdots,
\qquad G_2=E_2^*\otimes\mathscr H^{q+3}.
\tag{2}
$$

The edge theorem proves, degree by degree before assembling modules,

$$
G_\infty:=\bigcap_rG_r
=\Phi(\mathscr H^{q+1}),
\qquad
\Phi(\alpha)(B)=B\alpha,
\tag{3}
$$

and $\Phi$ is injective. The other filtration in this note is ordinary coefficient degree in $S$. Neither filtration may be replaced by the other without a displayed argument.

## The actual higher coefficient

Write $\partial_K$ for the dual first-slot map of the actual F-resolution. If $\omega:K_i\to E_s$ and $\kappa\in K_{i+1}$ has first-slot expansion $\sum t\otimes\kappa_t$, then

$$
(\partial_K\omega)(\kappa)=\sum_t t\,\omega(\kappa_t).
\tag{4}
$$

It increases physical degree by $q$. The actual adjacent quadratic relations give $\partial_K^2=0$, and oddness of $q$ gives $C\partial_K=-\partial_KC$.

Fix an initial coefficient degree $d$. An excess-two total cochain is a tuple of actual forms

$$
\omega_i\in K_i^*\otimes S_{d-i}\otimes E_{q+3},
\qquad 0\le i\le d.
\tag{5}
$$

There are no further terms because $S_{d-i}=0$ for $i>d$. Formula (5) is obtained directly from total internal degree $d+2$: the horizontal degree is $i$, the Cartan degree is $d-i$, and the F-degree is two.

Use top-wedge duality without the degreewise normalization (8) of the edge note, and conjugate the dual Cartan component $(i,j)$ by $(-1)^{ij}$ as in the differential note. On input F-degree $a$, the resulting total dual differential is the horizontal map $\partial_K$ plus the vertical map $(-1)^{i+a-1}C$. Thus the complete cocycle equation for (5) is

$$
\boxed{
C\omega_0=0,
\qquad
C\omega_i=(-1)^i\partial_K\omega_{i-1}\quad(1\le i\le d),
\qquad
\partial_K\omega_d=0.
}
\tag{6}
$$

Every extra column consumes exactly one coefficient degree. The coefficients in (4) are actual $q$-form wedge operators; the equation is not a system with independent matrix entries.

For a page-$r$ representative, the same equation is imposed through column $r-1$, with the remaining last horizontal residual left unrestricted. Equivalently, a representative of $(G_r)_d$ has a partial tuple $\omega_0,\ldots,\omega_{r-1}$ satisfying the corresponding equations in (6), with negative coefficient-degree terms set to zero. Choices and the earlier-page boundary identifications are those of the actual filtered total complex. At $r=2$, existence of the first lift is automatic by the Cartan null-homotopy from the differential note.

## The actual boundary and finite normalization

Since $F_3^*=E_3$ and $F_4=0$ in this range, a total boundary acting on (5) comes from

$$
\eta_i\in K_i^*\otimes S_{d-i-1}\otimes E_3,
\qquad 0\le i\le d-1,
\tag{7}
$$

and changes the descendant by

$$
\boxed{
\omega_i\longmapsto
\omega_i+(-1)^iC\eta_i+\partial_K\eta_{i-1},
\qquad \eta_{-1}=0.
}
\tag{8}
$$

The signs in (8) preserve (6) because $C\partial_K=-\partial_KC$. Both terms in (8) have coefficient degree $d-i$, so this boundary operation does not create a positive coefficient-degree gain.

The exactness of the actual F-resolution gives, for every $i\ge1$, exactness at the middle term of

$$
K_{i-1}^*\otimes E_3
\xrightarrow{\partial_K}
K_i^*\otimes E_{q+3}
\xrightarrow{\partial_K}
K_{i+1}^*\otimes E_{2q+3}.
\tag{9}
$$

Indeed (9) is the dual of one fixed-internal-degree segment of the F-free resolution. It is exact over the ground field, and remains exact after tensoring with any coefficient-degree piece of $S$.

Suppose the full equation (6) holds. The terminal condition and (9) give an $\eta_{d-1}$ with $\partial_K\eta_{d-1}=-\omega_d$. Apply (8) to remove $\omega_d$. The cocycle equation now makes the new last component horizontally closed. Repeat downward. After finitely many such steps, the tuple is equivalent to

$$
(\omega'_0,0,\ldots,0),
\qquad C\omega'_0=0,
\qquad \partial_K\omega'_0=0.
\tag{10}
$$

At column zero, horizontal exactness is the dual augmentation statement

$$
\ker\bigl(\partial_K:E_2^*\otimes E_{q+3}
\to K_1^*\otimes E_{2q+3}\bigr)
=\{B\mapsto B\alpha:\alpha\in E_{q+1}\}.
\tag{11}
$$

Thus $\omega'_0(B)=B\alpha$ for a polynomial $\alpha\in S_d\otimes E_{q+1}$. The next-degree dual augmentation is injective as a map of vector spaces, so $C\omega'_0=0$ implies $C\alpha=0$. The zeroth change in (8) is a $C$-boundary. This gives an explicit finite normalization behind the edge-image theorem (3), retaining every boundary and actual coefficient.

This normalization works only after the terminal equation has been imposed. For a partial tuple, the final component need not be horizontally closed, so (9) cannot be used to remove it. Treating partial compatibility as full compatibility at this step would assume the desired missing transgression vanishes.

## The exact relative degree bound

At coefficient degree $d$, no descendant beyond column $d$ exists. The last possible condition is the terminal equation in (6), detected by page $d+2$. Therefore

$$
\boxed{(G_r)_d=(G_\infty)_d\qquad\text{for }r\ge d+2.}
\tag{12}
$$

Equivalently, the transient quotient has the precise uniform lower-degree bound

$$
\boxed{
\operatorname{indeg}(G_r/G_\infty)\ge r-1,
\qquad
G_r\subseteq G_\infty+(G_2)_{\ge r-1}.
}
\tag{13}
$$

Here $(G_2)_{\ge r-1}$ means the coefficient-degree truncation. It is not an assertion that $G_r$ lies in a high power of the coefficient maximal ideal. The proof of (12)--(13) is the bounded coefficient grading of the actual descendant equation, not a Noetherian claim about descending chains.

Removing $G_\infty$ from the right side of (13) is exactly the unresolved step. Since (3) is injective, that removal for all $r$ would imply $\mathscr H^{q+1}=0$. Conversely, if that universal group vanishes, (13) already gives the unconditional lower bound $\operatorname{indeg}G_r\ge r-1$. Thus the relative estimate does not establish vanishing by itself.

## Why lift length does not force an absolute degree gain

There is an actual strict solution that every proposed degree-growth argument must retain. For any polynomial physical cycle $\alpha$,

$$
\omega_0(B)=B\alpha,
\qquad \omega_i=0\quad(i>0)
\tag{14}
$$

satisfies every equation (6). The first horizontal equation is the literal relation

$$
\sum t(B\alpha)=\left(\sum tB\right)\alpha=0
\qquad\left(\sum t\otimes B\in K_1\right),
\tag{15}
$$

and all later equations are zero. Hence actual bottom cycles do not require increasingly many nonzero descendants. Counting the number of potential lifts, or the derivatives used in a chosen homotopy, cannot alone force their coefficient degree to increase with the page.

This is not an abstract alternative module: (14)--(15) use the actual exterior multiplier, actual resolution, and actual cycle equation. They do not assert that a nonzero first-wall cycle exists. They isolate the exact class of solutions that a new vanishing argument must exclude rather than eliminate by lift bookkeeping.

The bounded continuation therefore supplies the explicit higher coefficients (5)--(8), their finite normal form (10)--(11), and the relative separation (13). It supplies no unconditional function $b(r)\to\infty$ with $(G_r)_d=0$ for $d<b(r)$. Such a statement would require a new restriction on the strict physical cycles in (14), beyond the all-order overlap system itself.
