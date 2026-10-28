# A faithful source-square incidence defect

Date: 2026-10-28. Status: the kernel theorem and the full-source separation theorem below are proved. The implication from the all-$\Theta$ condition to vanishing of this defect is not proved. The unit entry was reread in full. No finite parameter enumeration or numerical rank certificate was used.

This note isolates a source-side detector for the normalization defect. It retains the actual square maps, every incidence coefficient, and the two highest powers of the auxiliary root. It does not replace the restricted primitive condition in [rectangle-derived-conductor.md](rectangle-derived-conductor.md).

## Coordinate and power map

Fix $n\ge2$ and put $N=n+1$. Write

$$
F(t)=\sum_{i=0}^{n}a_i t^{n-i},\qquad
G(t)=\sum_{i=0}^{N}g_i t^{N-i},
$$

and let $R_F=\mathbb C[a_0,\ldots,a_n]$ and $R_G=\mathbb C[g_0,\ldots,g_N]$. The independent square-coordinate rings are

$$
S_F=\mathbb C[B_0,\ldots,B_{2n}],\qquad
S_G=\mathbb C[C_0,\ldots,C_{2N}].
$$

The actual power maps are

$$
\alpha^{[n]}(B_r)=b_r:=\sum_{i+j=r}a_i a_j,
\qquad
\alpha^{[N]}(C_r)=\beta_r:=\sum_{i+j=r}g_i g_j.
\tag{1}
$$

Subscripts on $\alpha$ denote homogeneous degree in the independent square coordinates. The established [Raicu–Sam–Weyman–Yang theorem, version 2, Theorem 1.4](https://arxiv.org/html/2602.15175v2#S1.Thmtheorem1.4) gives the two critical isomorphisms

$$
\alpha_n^{[n]}:(S_F)_n\xrightarrow{\sim}(R_F)_{2n},
\qquad
\alpha_N^{[N]}:(S_G)_N\xrightarrow{\sim}(R_G)_{2N}.
\tag{2}
$$

Let $I^{[n]}=\ker\alpha^{[n]}$. In particular, $I^{[n]}_j=0$ for $j\le n$, while $I^{[n]}_N$ is the first possible equation space.

Incidence with one linear factor is

$$
G=(t-x)F,\qquad g_j=a_j-xa_{j-1},
\tag{3}
$$

where $a_{-1}=a_N=0$. Squaring this incidence gives the independent-coordinate substitution

$$
\boxed{C_r(B,x)=B_r-2xB_{r-1}+x^2B_{r-2},\qquad 0\le r\le2N,}
\tag{4}
$$

where $B_r=0$ outside $0\le r\le2n$. Formula (4) is an identity for the full coefficient vector, including its last two entries.

## Definition and equation-space placement

For an arbitrary $W\in(R_G)_{2n}$ define

$$
U_W(C):=(\alpha_N^{[N]})^{-1}\bigl(g_0^2W(g)\bigr)\in(S_G)_N,
\tag{5}
$$

and define coefficientwise in $x$

$$
K_W(B,x):=(\alpha_n^{[n]})^{-1}\bigl(W(a_j-xa_{j-1})\bigr)\in(S_F)_n[x].
\tag{6}
$$

Both inverses exist by (2). Set

$$
\boxed{E_W(B,x):=U_W(C(B,x))-B_0K_W(B,x).}
\tag{7}
$$

The construction is linear in $W$. Its degree and placement are

$$
\boxed{E_W\in I^{[n]}_N[x],\qquad
\deg_xE_W\le2N=2n+2,\qquad\deg_xK_W\le2n.}
\tag{8}
$$

Indeed, both terms of (7) have $B$-degree $N$. After applying $\alpha^{[n]}$, each becomes $a_0^2W((t-x)F)$, since $g_0=a_0$. Their difference is zero. Formula (4) gives the $2N$ bound, while (3) and the coefficient degree of $W$ give the $2n$ bound for (6).

The coefficients of $x^{2n+1}$ and $x^{2n+2}$ in (7) come entirely from the first term. They are genuine minimal-equation corrections and are not discarded.

## Exact kernel theorem

Let

$$
J_G^{\mathrm{full}}=(\beta_0,\ldots,\beta_{2N})\subset R_G.
$$

Then

$$
\boxed{E_W=0
\quad\Longleftrightarrow\quad
W\in\alpha_n^{[N]}((S_G)_n)
=\bigl((J_G^{\mathrm{full}})^n\bigr)_{2n}.}
\tag{9}
$$

The adjective “full” distinguishes this ideal from the truncated first-half square ideal. Every square coefficient is used in (9).

For the forward construction, suppose $W=\alpha_n^{[N]}V$ with $V\in(S_G)_n$. Critical injectivity in (2) gives $U_W=C_0V$. Applying the lower critical isomorphism to (6) gives $K_W=V(C(B,x))$. As $C_0(B,x)=B_0$, equation (7) is zero.

Conversely, suppose $E_W=0$. Setting $B_0=0$ in (7) shows that $U_W(C(B,x))=0$ on this incidence. We claim that $C_0$ divides $U_W$.

Write $\overline U$ for $U_W$ at $C_0=0$. It is homogeneous of coefficient degree $N$ in $C_1,\ldots,C_{2N}$. A polynomial in $t$ of degree $2N-1$ with a finite double root $x$ has the form

$$
(t-x)^2\sum_{r=1}^{2n}B_r t^{2n-r}.
$$

Thus $\overline U$ vanishes on every degree-$(2N-1)$ polynomial with a double root. Restrict to the monic chart $C_1=1$ and express the remaining coefficients as elementary symmetric functions of $2N-1$ independent roots $z_1,\ldots,z_{2N-1}$. The resulting root polynomial $P$ is symmetric and has separate degree at most $N$ in every $z_i$.

For every pair $i<j$, the polynomial $P$ vanishes at $z_i=z_j$. Hence $z_i-z_j$ divides $P$. The quotient by this linear factor is antisymmetric under the transposition of $z_i,z_j$, so vanishes again at their equality. Therefore $(z_i-z_j)^2$ divides $P$. These distinct irreducible factors are relatively prime, and consequently

$$
\prod_{i<j}(z_i-z_j)^2\mid P.
\tag{10}
$$

The divisor in (10) has degree $2(2N-2)=4N-4$ in each root, which is larger than $N$. Separate-degree comparison forces $P=0$. The root-to-coefficient map is dominant, so $\overline U$ vanishes on the monic chart. Homogeneity then makes it vanish on the dense chart $C_1\ne0$, and hence everywhere. This proves the claim.

Write $U_W=C_0V$ with $V\in(S_G)_n$. Applying $\alpha^{[N]}$ gives

$$
g_0^2W=g_0^2\alpha_n^{[N]}V.
$$

Cancellation in $R_G$ gives the required source membership, completing the proof of (9).

In particular, (7) gives an injective linear map of the entire top source normalization defect:

$$
\boxed{\frac{(R_G)_{2n}}{\alpha_n^{[N]}((S_G)_n)}
\hookrightarrow I_N^{[n]}[x]_{\le2n+2}.}
\tag{11}
$$

The proof does not use a restricted source family, a generic matrix assertion, or a finite-rank computation.

## Separation of every nonzero original source

The established power-ideal resolution, [Raicu–Sam–Weyman–Yang, Theorem 5.2](https://arxiv.org/html/2602.15175v2#S5.Thmtheorem5.2), applied at form degree $N$ and power $N-1=n$, says that

$$
R_G/(J_G^{\mathrm{full}})^n
\quad\text{is Artinian with its entire socle in degree }2N-2=2n.
\tag{12}
$$

The same degree deduction from the last resolution shift is recorded at parameter $n$ in [rectangle-conormal-closure.md](rectangle-conormal-closure.md). Here the form degree is $N=n+1$.

Every nonzero $Q\in(R_G)_n$ survives in (12), because the ideal starts in degree $2n$. The nonzero submodule it generates has a nonzero socle element. That element is in degree $2n$, so some homogeneous $H\in(R_G)_n$ satisfies

$$
QH\notin(J_G^{\mathrm{full}})^n.
$$

By (9), this is exactly $E_{QH}\ne0$. We have therefore proved the full-source assertion

$$
\boxed{Q\longmapsto\bigl(H\longmapsto E_{QH}\bigr)
\text{ is injective on }(R_G)_n.}
\tag{13}
$$

This assertion concerns the complete degree-$n$ coefficient source. It imposes no low-width factorization or special family on $Q$ or on the separating multiplier $H$.

## Exact product-convolution obligation

For the actual descended source and an arbitrary same-degree multiplier, write

$$
Q((t-x)F)=\sum_{r=0}^{n}f_r(F)x^r,
\qquad
H((t-x)F)=\sum_{s=0}^{n}h_s(F)x^s.
\tag{14}
$$

The coefficientwise inverse in (6) is exactly

$$
\boxed{K_{QH}(B,x)=\sum_{r,s=0}^{n}x^{r+s}
(\alpha_n^{[n]})^{-1}(h_sf_r).}
\tag{15}
$$

By contrast, the available all-$\Theta$ hypothesis is

$$
\boxed{\Theta_h(Q):=\sum_{r=0}^{n}
\frac{(-1)^rB_r}{\binom{2n}{r}}
(\alpha_n^{[n]})^{-1}(hf_r)=0
\qquad\text{for every }h\in(R_F)_n.}
\tag{16}
$$

In particular one may substitute every $h_s$ from (14), but (16) contracts the first index with normalized square coordinates, whereas (15) uses the sum of the two indices as the power of $x$. Availability of the coefficient multipliers alone is not an identity converting one contraction into the other.

The remaining implication that would combine with (13) is

$$
\boxed{\bigl[\Theta_h(Q)=0\text{ for every }h\in(R_F)_n\bigr]
\ \Longrightarrow\
\bigl[E_{QH}=0\text{ for every }H\in(R_G)_n\bigr].}
\tag{17}
$$

No proof of (17) is claimed. A valid proof must retain all multiplier derivatives, all factors $(-1)^r/\binom{2n}{r}$, and the two highest $x$ layers in (8). Since $E_{QH}=E_{HQ}$, a product-rule identity may also contain transpose terms involving $\Theta_{h}(H)$; these cannot be discarded using a hypothesis imposed only on $Q$.

Finally, coefficientwise pullback membership in the smaller full square ideal is automatic and does not prove (17). Indeed, the lower critical isomorphism gives $(J_F^{\mathrm{full}})^n=\mathfrak m_F^{2n}$, so every coefficient of $W((t-x)F)$ already lies in its degree-$2n$ part for every $W\in(R_G)_{2n}$. The missing source compatibility is exactly the equation-valued correction (7).

The faithful source detector (13) is complete. The all-$\Theta$ bridge (17), the separate ordinary-row-to-all-normal-vanishing implication, and the full research problem remain unresolved.
