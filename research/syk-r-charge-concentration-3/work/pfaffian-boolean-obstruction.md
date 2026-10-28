# Obstruction to a Boolean two-form specialization

Date: 2026-10-28. Status: the uniform actual-family obstruction below has a complete algebraic proof; independent review remains pending. It excludes the specified specialization with every Pfaffian normal retained. It does not obstruct unrestricted exterior two-form entries or refute RC.

The unit [entry](../ENTRY.md) was reread in full during continuation from `28623f0`. No finite $(q,N)$ enumeration, numerical rank calculation, or independent audit is used. The argument concerns the actual exterior differential and its incoming image.

## Complete family

Let $q\ge3$ be odd and put $L=q+1$. Split

$$
W=\bigoplus_{a=1}^{L}\langle x_a,y_a\rangle\oplus\mathbb Cz,
\qquad \dim W=2q+3,
\qquad\dim U=q.
$$

Set $\omega_a=x_a\wedge y_a$. Choose arbitrary scalar alternating forms $A_a\in\Lambda^2U^*$, and let

$$
\Omega=\sum_{a=1}^{L}\omega_a\,\iota_{A_a},
\qquad
\Psi=\exp(\Omega)\omega_U
=\sum_{k=0}^{(q-1)/2}P_k,
\qquad
C=\eta+\Psi,
\tag{1}
$$

where $\eta\in\Lambda^qW$ is arbitrary. Equivalently, every actual two-form entry of the skew matrix is a linear combination of the same $L$ disjoint Darboux products $\omega_a$. All higher Pfaffian components in (1) are present. The matrices $A_a$ need not commute and need not have a common kernel.

Write $K_a=\ker(A_a:U\to U^*)$. Since q is odd, $\dim K_a\ge1$ for every a.

## An actual annihilator of every Pfaffian component

For each a, let $S_a\subseteq\Lambda^qW$ be the space spanned by exterior monomials which contain exactly one of $x_b,y_b$ for each $b\ne a$, and contain neither vector of the a-th pair and no z. Thus

$$
\dim S_a=2^q,
\qquad
\omega_bS_a=0\quad(b\ne a).
$$

Define the direct sum

$$
\mathsf K=\bigoplus_{a=1}^{L}K_a\otimes S_a
\subseteq U\otimes\Lambda^qW\subseteq\Lambda^{q+1}(U\oplus W).
\tag{2}
$$

Different $S_a$ have distinct pair-occupation multidegrees, so this sum is direct even when the $K_a$ intersect. Consequently

$$
\dim\mathsf K=2^q\sum_a\dim K_a\ge(q+1)2^q.
\tag{3}
$$

**Lemma.** Every element of $\mathsf K$ is annihilated by $\Psi$.

For $v\in K_a$ and $s\in S_a$, the volume term $P_0vs$ vanishes because $\omega_Uv=0$. In $P_1vs$, every term with index $b\ne a$ vanishes by $\omega_bs=0$. The remaining term vanishes because

$$
(\iota_{A_a}\omega_U)\wedge v=0
\quad\Longleftrightarrow\quad A_a(v,-)=0,
$$

by exterior volume duality. For $k\ge2$, a nonzero coefficient product in $P_k$ requires k distinct $\omega_b$, since $\omega_b^2=0$. Such a product includes some $b\ne a$ and therefore annihilates s. This proves the lemma for all Pfaffian components, rather than for a truncation.

## Cohomology lower bound

On $\mathsf K$, the full cycle equation is now precisely

$$
C\alpha=0\quad\Longleftrightarrow\quad\eta\alpha=0.
$$

The latter map lands in $U\otimes\Lambda^{2q}W$, of dimension $q\binom{2q+3}{3}$. Hence

$$
\dim\bigl(\mathsf K\cap\ker C\bigr)
\ge 2^q\sum_a\dim K_a-q\binom{2q+3}{3}.
\tag{4}
$$

The incoming image is retained. If $Cv\in\mathsf K$, write $v=v_U+v_W$. Its U-degree-q component is $\omega_Uv_W$, whereas $\mathsf K$ has U degree one. Thus $v_W=0$. The U-degree-$(q-1)$ component then gives

$$
(\iota_{A_a}\omega_U)\wedge v_U=0
\quad\text{for every }a,
$$

because the $\omega_a$ are independent. Therefore $v_U\in\bigcap_aK_a$. The incoming intersection with $\mathsf K$ has dimension at most $\dim\bigcap_aK_a\le q$. Combining this with (4) proves

$$
\boxed{
h_C^{q+1}\ge
2^q\sum_a\dim K_a
-q\binom{2q+3}{3}
-\dim\bigcap_aK_a.
}
\tag{5}
$$

In particular,

$$
\boxed{
h_C^{q+1}\ge
(q+1)2^q-q\binom{2q+3}{3}-q>0
\qquad\text{for every odd }q\ge13.}
\tag{6}
$$

For positivity, divide the middle term by $q+1$ and use

$$
\frac{q}{q+1}\binom{2q+3}{3}
=\frac{q(2q+1)(2q+3)}3.
$$

The ratio $2^q/[q(2q+1)(2q+3)]$ increases for integer $q\ge4$, since its successive ratio exceeds one exactly when $2q^2-5q-5>0$. At the endpoint $q=13$, the stronger inequality
$3\cdot2^{13}>2\cdot13\cdot27\cdot29$ holds. It therefore holds for every $q\ge13$, leaving more than the final subtraction q in (6). This is a uniform elementary inequality, not an exterior instance computation.

## Consequence and remaining family

At $N=3q+3$, physical degree $q+1$ is strictly below the closed RC window. Thus every coefficient in (1) fails first-wall exactness for odd $q\ge13$, for arbitrary full $\eta$ and arbitrary scalar alternating matrices $A_a$.

This includes the proposed spin-h or Gaudin choice of $A_a$. Noncommuting auxiliary matrices do not remove the occupation sectors used in (2). A scalar harmonic-ideal identity, or an injectivity statement restricted to one Boolean degree sector, cannot eliminate these actual cycles.

The obstruction does not cover arbitrary $\beta_{ij}\in\Lambda^2W$. Off-diagonal two-forms mixing different Darboux planes need not annihilate $S_a$, so the key lemma can fail in the unrestricted family. The remaining Pfaffian specialization must retain those directions and its actual compound-matrix/Tor kernels. No conclusion about generic RC in the full coefficient space is drawn.
