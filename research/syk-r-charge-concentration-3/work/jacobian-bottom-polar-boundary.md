# The first polar boundary and the reduced critical row

Date: 2026-10-28. Status: the actual boundary normalization, elimination of the two lowest limiting Koszul positions, reduced exchange inequalities, and unbounded-order consequence below are proved. No remaining critical row is proved to vanish.

The [entry](../ENTRY.md) was reread in full. Inputs are the [actual Jacobian degeneration](direct-principal-jacobian-degeneration.md), the all-dimension simultaneous-cycle identities in [active-cycle-integrability.md](active-cycle-integrability.md), and the [uniform critical-row dimension bound](jacobian-critical-row-dimension.md). The [higher-contraction calculation](jacobian-higher-contraction.md) records the actual page maps and their primitive corrections. No finite parameter computation is used.

## Actual bottom-cycle input

Let $q\ge5$ be odd, $N=2p+q+1$, and $p\ge q+1$. Work with full generic C and assume only that

$$
H_C^{<p}=0.
\tag{1}
$$

This includes a hypothetical first failure. At the first wall $p=q+1$, (1) is already established independently of whether the defect exists. Write $A=H_C^p$ and $h=\dim A$.

For actual bottom cycles $\alpha,\beta$, the saved simultaneous-cycle theorem gives

$$
\alpha\beta=0,
\qquad
(\iota_\xi\alpha)\beta=(\iota_\xi C)\zeta_{\alpha\beta},
\qquad
C\zeta_{\alpha\beta}=0,
\tag{2}
$$

where $\zeta_{\alpha\beta}$ has physical degree $2p-q$ and

$$
\zeta_{\beta\alpha}=(-1)^{p+1}\zeta_{\alpha\beta}.
\tag{3}
$$

These are literal representative identities. They are not obtained by replacing the Jacobian generators with independent even forms.

## Subtract the full boundary

Retain the actual family

$$
P_t=\frac{C(x+t y)-C(x-t y)}{2t}
=\sum_{r\text{ odd}}t^{r-1}C^{[r]}.
$$

For the polarized tensor cycle put

$$
z_{\alpha\beta}(t)=\alpha(x+t y)\beta(x-t y)
=\sum_r t^r z_r.
\tag{4}
$$

It satisfies $P_tz_{\alpha\beta}(t)=0$ exactly. Formula (2) makes $z_0=0$. Contracting $\alpha\beta=0$ gives

$$
\alpha^{[1]}\beta+\alpha\beta^{[1]}=0,
$$

so the first coefficient is

$$
\begin{aligned}
z_1&=\alpha^{[1]}\beta-\alpha\beta^{[1]}\\
&=2\sum_i y_i(\iota_i\alpha)\beta
=2C^{[1]}\zeta_{\alpha\beta}.
\end{aligned}
\tag{5}
$$

The required correction is the full principal boundary

$$
\boxed{
Z_{\alpha\beta}(t)
=z_{\alpha\beta}(t)-2tP_t\zeta_{\alpha\beta}.
}
\tag{6}
$$

This is a polynomial family of cycles representing the same class on every nonzero fiber. Its constant and linear coefficients vanish. Explicitly its coefficient in odd degree r is $z_r-2C^{[r]}\zeta_{\alpha\beta}$, while its even coefficients remain $z_r$. Thus (6) retains the cubic, quintic, and all later boundary tails. Subtracting only $2tC^{[1]}\zeta$ would not be a boundary for the deformed complex.

At $t=1$, the cycles (4) span all of $H_P^{2p}\simeq A\otimes A$ by Künneth and (1). Equation (6) therefore proves that every such class has a representative of y-degree at least two.

## Exchange parity and the limiting filtration

Let $\sigma(y)=-y$ and $\sigma(x)=x$. Under Künneth its action on $A\otimes A$ is $(-1)^p$ times factor exchange. The positive eigenspace has dimension

$$
h_+=\frac{h(h+(-1)^p)}2,
\qquad
h_-=\frac{h(h-(-1)^p)}2
\tag{7}
$$

is the negative eigenspace dimension.

Positive exchange representatives contain only even y-degrees; their constant term is already zero. Negative exchange representatives contain only odd y-degrees. Formula (3) shows that the correction in (6) has exactly the negative exchange sign required for this component. Consequently

$$
\boxed{
H_P^{2p,+}\text{ is represented in y-degree }\ge2,
\qquad
H_P^{2p,-}\text{ is represented in y-degree }\ge3.
}
\tag{8}
$$

Use the descending bounded filtration by y-degree on the actual P-complex. Its first homology is the correlated Jacobian Koszul homology, and its limit is the associated graded of actual P-cohomology. Since every class has the representative (6), the limiting associated-graded components in y-degrees zero and one are zero. This conclusion takes the finite physical filtration before any identification of homology; it does not assert flat specialization.

The Hodge complement in the original degeneration sends y-degree r to Koszul degree $i=N-r$. Koszul Frobenius duality then sends it to the dual critical index $j=N-i=r$. This is also a duality of the full filtered P-complex: top wedge pairs total degrees d and $2N-d$, pairs y-degrees r and $N-r$, and makes multiplication by the full odd form P adjoint up to the fixed degree sign. The annihilator of the descending y-filtration $F^r$ is $F^{N-r+1}$. Hence the duality passes to every spectral page and its finite limit, rather than being only a first-page dimension identity. Thus

$$
\boxed{
\text{The critical dual positions }j=0,1\text{ have zero final term.}
}
\tag{9}
$$

In particular the necessarily nonzero first-wall group $H_1(\mathcal J_C;E)_{2q+1}$ is entirely temporary. Its elimination is required even when RC is true; its initial dimension cannot measure a principal defect.

## The forced exchange row begins later

Dimensions of limiting filtered pieces are bounded by the corresponding first-page dimensions. Applying this to (8) sharpens the original necessary inequalities to

$$
\boxed{
\begin{aligned}
\sum_{\substack{2\le j\le2p\\j\text{ even}}}
\dim H_j(\mathcal J_C;E)_{qj+q+1}
&\ge \frac{h(h+(-1)^p)}2,\\
\sum_{\substack{3\le j\le2p\\j\text{ odd}}}
\dim H_j(\mathcal J_C;E)_{qj+q+1}
&\ge \frac{h(h-(-1)^p)}2.
\end{aligned}}
\tag{10}
$$

The degree-zero Jacobian quotient and the homological-degree-one row can both be removed from the forced bound. In particular, an odd-p first failure requires genuinely higher odd Koszul homology with $j\ge3$. Formula (10) still supplies no vanishing theorem for those groups.

## No fixed effective contraction order can exhaust the temporary first row

At the first wall, the dual critical $H_1(\mathcal J_C;E)_{2q+1}$ has no outgoing higher differential: every effective order is an odd $r\ge3$ and decreases the Koszul index by r. Its possible incoming order-r source is a subquotient of

$$
H_{r+1}(\mathcal J_C;E)_{q(r+1)+1}.
\tag{11}
$$

That source has exterior coefficient degree $r+2$, so its dimension is at most

$$
\binom N{r+1}\binom N{r+2}.
\tag{12}
$$

Every primitive correction is included in the effective order-r differential. Raw contractions stop at r=q, but effective orders may exceed q through successive repairs; (11) refers to the latter.

For any fixed R, the cumulative image of all effective orders $r\le R$ is therefore bounded by

$$
\sum_{\substack{3\le r\le R\\r\text{ odd}}}
\binom N{r+1}\binom N{r+2}
=O_R(N^{2R+3}).
\tag{13}
$$

In contrast, the lower bound in the [dimension note](jacobian-critical-row-dimension.md) grows exponentially along $N=3q+3$. Indeed

$$
\binom N{q+2}
\ge\left(\frac N{q+2}\right)^{q+2}
\ge (5/2)^{q+2}
\qquad(q\ge5),
$$

where the first inequality follows by comparing the factors $(N-i)/(q+2-i)$ individually with $N/(q+2)$. The subtracted term $\binom N2\binom N3$ is polynomial. Therefore, for every fixed R and all sufficiently large odd q, (13) is smaller than the dimension that (9) forces to be eliminated.

It follows that the effective orders needed for elimination of this actual first row are unbounded as q grows. This is a theorem about the temporary gradient-Koszul classes, not an argument for or against RC. It explains why calculating only the raw cubic differential cannot supply a uniform cancellation statement.

The [polarization-transfer note](jacobian-polarization-transfer.md) identifies the next even symbol as the canonical permanent class $\nu=[-2\alpha^{[1]}\beta^{[1]}]$, whose image is precisely the y-degree-two associated graded piece. It does not establish its rank. The remaining task is the actual surviving quotient in the higher positions of (10), including this symbol, the odd cubic symbol, and all higher-contraction boundaries. The normalization (6) removes two positions but does not eliminate the bottom tensor-square cohomology itself.
