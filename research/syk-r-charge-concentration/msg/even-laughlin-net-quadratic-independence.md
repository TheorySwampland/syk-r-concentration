# Even Laughlin coefficient net

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/square_confluence`, with the quadratic-product separation supplied by `/root/principal_resolution_mechanism/square_confluence/coefficient_route` and the translation degeneration and linear-syzygy consequence supplied by `/root/principal_resolution_mechanism`. Status: complete contributor derivation; parent and author whole-source readbacks passed, and `/root/principal_resolution_mechanism/square_confluence/coefficient_route` independently checked all three assertions, the top contraction sign, arbitrary enlargement, and the all-odd-$m$ scope. No rank scan, aggregate edit, commit, or change to earlier frozen sources is used. The Markdown style skill is applied.

Let $r\ge2$ be even and $m\ge3$ odd. Put

\[
d_0=m(r-1),\qquad W=\mathbb C[u]_{\le d_0+2},
\qquad
A_j(U)=\Delta_r(U)^m[z^j]\prod_{i=1}^r(1-zu_i)^m,
\quad j=0,1,2,
\]

and $L=\operatorname{span}\{A_0,A_1,A_2\}\subset\Lambda^rW$. These three forms are independent, as follows also from the derivative formulas below. Let $V$ be any finite-dimensional enlargement of $W$.

**Proposition.** The actual coefficient net has the following properties.

* Every nonzero $A\in L$ wedges injectively in source degrees $0\le k\le r-1$ on $\Lambda V$. If $m$ is nontriangular, meaning $2m\ne a(a+1)$ for every integer $a\ge0$, injection also holds at $k=r$.
* If $r\ge4$, a linear-coefficient relation $\sum_{i=0}^2 A_i\wedge v_i=0$ with $v_i\in V$ forces all $v_i=0$.
* Multiplication $\operatorname{Sym}^2L\longrightarrow\Lambda^{2r}V$ is injective. Consequently a degree-$r$ relation $A_0\wedge\chi-A_1\wedge\psi+A_2\wedge\delta=0$ whose coefficients already belong to $L$ is a Koszul relation.

The first two conclusions do not identify arbitrary degree-$r$ relation coefficients. The exact remaining gap is recorded at the end.

## Dependency

The accepted [even Laughlin first-power result](even-laughlin-first-lefschetz.md) gives injection by $A_0$ through degree $r-1$ on its natural space $\mathbb C[u]_{\le d_0}$, and also proves $A_0^2\ne0$. These injections persist after adjoining spectator directions: decompose an exterior power by the number of spectator factors and apply the original injection on each summand. For nontriangular $m$, the accepted [own-degree injection](even-laughlin-nontriangular-injection.md) similarly gives injection through degree $r$ on every finite-dimensional enlargement. No nontriangular hypothesis is used in the remaining parts of this note.

## Translation degeneration

Set $M=mr$ and let $E=\sum_i\partial_{u_i}$ be the derivation induced by differentiation on the polynomial space. Translation invariance of $\Delta_r$ and direct differentiation of the three coefficient polynomials give

\[
EA_0=0,\qquad EA_1=-MA_0,\qquad EA_2=-(M-1)A_1.
\tag{1}
\]

For example, writing $e_1=\sum_i u_i$ and $p_2=\sum_i u_i^2$, their factors after $\Delta_r^m$ are $1$, $-me_1$, and $(m^2e_1^2-mp_2)/2$. Thus

\[
\begin{aligned}
e^{tE}A_0&=A_0,\\
e^{tE}A_1&=A_1-MtA_0,\\
e^{tE}A_2&=A_2-(M-1)tA_1+\tfrac12M(M-1)t^2A_0.
\end{aligned}
\tag{2}
\]

Every nonzero element of $L$ therefore degenerates projectively to $A_0$ under translation: divide by its highest nonzero power of $t$ in (2) and its nonzero leading scalar, then let $t\to\infty$. Translation is an invertible linear map on $W$; extend it by the identity on a chosen spectator complement in $V$. Exterior multiplication by the translated form has the same rank as multiplication by the original form. A full-size nonzero minor of the injective map for $A_0$ stays nonzero for some finite member of the convergent normalized family. Rank constancy along the translated orbit proves the first assertion.

## Linear coefficient

Suppose $r\ge4$ and $\sum_iA_i\wedge v_i=0$ is a nonzero linear-coefficient relation. Let $T=\operatorname{span}\{v_0,v_1,v_2\}$ have dimension $s\in\{1,2,3\}$. Expressing the $v_i$ in a basis $t_1,\ldots,t_s$ of $T$ rewrites the relation as

\[
\sum_{j=1}^s B_j\wedge t_j=0,
\]

where the $B_j$ are independent nonzero elements of $L$. Choose a complement to $T$ in $V$. The component with precisely one factor from $T$ shows that every $B_j$ has zero image in $\Lambda^r(V/T)$, hence lies in $T\wedge\Lambda^{r-1}V$. It follows that

\[
B_j\wedge(t_1\wedge\cdots\wedge t_s)=0.
\]

The source is nonzero and has degree $s\le3\le r-1$, contradicting the first assertion. This proves the second assertion.

## Quadratic product

Each $A_j$ has total polynomial degree $w+j$, where $w=mr(r-1)/2$. Thus the six products $A_i\wedge A_j$, $i\le j$, have distinct total degrees except for $A_0\wedge A_2$ and $A_1^2$.

These two products are independent by a top-orbital coefficient. Let $b=u^{d_0+2}$ and write $\iota_b$ for contraction by its coefficient covector. The forms $A_0,A_1$ omit this orbital. The coefficient of the last variable to degree $d_0+2$ in $A_2$ is exactly $\binom m2\Delta_{r-1}^m$: its Vandermonde contributes its highest possible power $d_0$, and its quadratic coefficient factor must supply the remaining two powers. In the increasing exterior convention,

\[
\iota_b A_2=(-1)^{r-1}\binom m2\Delta_{r-1}^m.
\]

Therefore

\[
\iota_b(A_1^2)=0,
\qquad
\iota_b(A_0\wedge A_2)
=(-1)^{r-1}\binom m2 A_0\wedge\Delta_{r-1}^m\ne0.
\tag{3}
\]

The final nonvanishing uses injection by $A_0$ in source degree $r-1$ and $\Delta_{r-1}^m\ne0$.

All six products are nonzero. First $A_0^2\ne0$ is an accepted dependency, and (1) implies

\[
\begin{aligned}
E(A_0\wedge A_1)&=-M A_0^2,\\
E(A_1^2)&=-2M A_0\wedge A_1,\\
E(A_1\wedge A_2)&=-M A_0\wedge A_2-(M-1)A_1^2,\\
E(A_2^2)&=-2(M-1)A_1\wedge A_2.
\end{aligned}
\tag{4}
\]

The first two lines give the nonvanishing of $A_0A_1$ and $A_1^2$. Together with (3), this makes $A_0A_2$ and $A_1^2$ linearly independent. The last two lines then prove the nonvanishing of $A_1A_2$ and $A_2^2$. Total-degree separation now proves that all six products are independent, giving the third assertion.

Because $r$ is even, wedge multiplication on $L\otimes L$ factors through $\operatorname{Sym}^2L$. Its kernel is therefore exactly $\Lambda^2L$. Explicitly, when $\chi,\psi,\delta\in L$, every relation has the form

\[
(\chi,\psi,\delta)
=a(A_1,A_0,0)+b(A_2,0,-A_0)+c(0,A_2,A_1).
\tag{5}
\]

In particular the translation-annihilated quadratic candidate

\[
A_0A_2-\frac{M-1}{2M}A_1^2
\]

is nonzero.

## Remaining gap

For even $r\ge4$, the degree-$r$ syzygy problem allows arbitrary coefficients $\chi,\psi,\delta\in\Lambda^rV$. This note does not prove that those coefficients belong to $L$, or that an actual cycle's three coefficients satisfy the shared-scalar condition needed for derivative closure. The uniform injection of each individual net element and the absence of linear-coefficient syzygies do not supply that missing assertion. Thus (5) is established only after coefficient membership has been justified; no new odd-form exactness or generic RC range is claimed.
