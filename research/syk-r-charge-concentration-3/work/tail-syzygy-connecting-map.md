# The two-tail connecting class of a lifted linear syzygy

Date: 2026-10-28. Status: frozen. The actual two-tail kernel, next-degree restriction sequence, and connecting class for a specified correlated lift are proved. A bare lower linear syzygy has a canonical lift with zero connecting class; identifying another source lift with the universal origin detector remains an additional obligation. Independent review is pending. No finite enumeration or numerical rank computation is used.

The unit [entry](../ENTRY.md) was reread in full. This continues [adjacent-square-restriction.md](adjacent-square-restriction.md) one dimension down and one source degree up. It keeps the permitted square-image denominator and does not replace it by an unrestricted ordinary boundary module.

## Tail coordinate and critical inverse

Fix $n\ge2$ and write

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

Put

$$
t=a_n,\qquad v=a_{n-1},\qquad
U=B_{2n-1},\qquad V=B_{2n},
\qquad A_j=\alpha_j(S_j),\qquad I_j=\ker\alpha_j.
\tag{1}
$$

The accepted critical map $\alpha_n:S_n\to R_{2n}$ is an isomorphism. The maps in degrees at most n are injective, and those in degrees at least n are surjective. The actual tail images are

$$
\alpha(U)=2vt,\qquad\alpha(V)=t^2.
\tag{2}
$$

Let $S^-=\mathbb C[B_0,\ldots,B_{2n-2}]$ and $R^-=\mathbb C[a_0,\ldots,a_{n-1}]$. Denote tail restriction by $\rho:S\to S^-$ and its specified polynomial section by $\iota$. The lower square map is $\alpha^-$, with equation space $I_j^-=\ker\alpha_j^-$.

## The exact two-tail kernel

Suppose

$$
\Theta\in I_{n+1}\cap(U,V),\qquad
\Theta=UL+VM,\qquad L,M\in S_n.
\tag{3}
$$

Put $A=\alpha_n(L)$ and $B=\alpha_n(M)$. The identity $\alpha(\Theta)=0$ gives $2vA+tB=0$ after canceling t. Since t and v are relatively prime in R, there is a unique $Z\in R_{2n-1}$ with

$$
\boxed{A=tZ,\qquad B=-2vZ.}
\tag{4}
$$

Changing the tail decomposition in (3) replaces $(L,M)$ by $(L+VK,M-UK)$ for some $K\in S_{n-1}$. Accordingly Z changes by $t\alpha_{n-1}(K)$, not by an arbitrary element of $tR_{2n-2}$.

**Theorem.** The actual connecting map is an isomorphism

$$
\boxed{
\tau_n:I_{n+1}\cap(U,V)
\xrightarrow{\sim}\frac{R_{2n-1}}{tA_{n-1}},
\qquad\tau_n(\Theta)=[Z].}
\tag{5}
$$

Its explicit inverse is

$$
\boxed{
[Z]\longmapsto
U\alpha_n^{-1}(tZ)
+V\alpha_n^{-1}(-2vZ).}
\tag{6}
$$

**Proof.** The preceding decomposition argument proves that (5) is well defined. Formula (6) gives a tail polynomial with zero square substitution and has connecting class $[Z]$. If $Z=t\alpha_{n-1}(K)$, critical injectivity gives

$$
\alpha_n^{-1}(tZ)=VK,\qquad
\alpha_n^{-1}(-2vZ)=-UK,
$$

so (6) is zero. Conversely, a zero polynomial in (6) is the ordinary syzygy between the independent U and V coordinates, hence has exactly this form. This proves both directions of (5). $\square$

The corresponding actual tail Koszul generator is

$$
t e_U-2v e_V.
\tag{7}
$$

It has ordinary internal degree three and jet weight $3n-1$. Its unrestricted ordinary boundary multiples are $tR$, whereas the degree under consideration permits only $tA_{n-1}$. The distinction is the exact sequence

$$
0\longrightarrow
\frac{tR_{2n-2}}{tA_{n-1}}
\longrightarrow\frac{R_{2n-1}}{tA_{n-1}}
\longrightarrow\frac{R_{2n-1}}{tR_{2n-2}}
\longrightarrow0.
\tag{8}
$$

Thus vanishing of the ordinary tail homology class would only say $t\mid Z$; it would not prove the permitted-boundary condition $Z\in tA_{n-1}$.

If $\Theta$ has jet weight w, then Z has jet weight $w-(3n-1)$. In particular the kernel in (5) has no weight below $3n-1$. Its first weight is represented explicitly by (6) with $Z=a_0^{2n-1}$, a nonzero class since it is not divisible by t.

## Restriction in the next source degree

The same two-row restriction diagram used in the preceding note, now in source degree $n+1$, gives

$$
\boxed{
0\longrightarrow I_{n+1}\cap(U,V)
\longrightarrow I_{n+1}
\xrightarrow{\rho} I_{n+1}^-
\xrightarrow{\delta}\frac{R_{2n+1}}{(v,t)R_{2n}}
\longrightarrow0.}
\tag{9}
$$

Here the actual image of the tail-coordinate space is $t(2vR_{2n}+tR_{2n})$, because its coefficient degree is n and $A_n=R_{2n}$. The upper square map in degree $n+1$ is surjective, and its kernel is $I_{n+1}$, so the snake lemma yields (9). Explicitly,

$$
\delta(F)=\left[\frac{\alpha_{n+1}(\iota F)}t\right].
\tag{10}
$$

The numerator is polynomial and divisible by t. This map lowers jet weight by n. Equations (5) and (9) together give the complete restriction sequence with the two-tail kernel retained, rather than discarding that kernel when a lower linear syzygy appears.

## A specified correlated lift of a linear syzygy

For $h\in R_{2n-1}$ set

$$
\Gamma_n(h)=\rho\alpha_n^{-1}(th)\in I_n^-.
\tag{11}
$$

The earlier critical restriction sequence identifies its quotient by $vA_{n-1}+tA_{n-1}$ with $I_n^-$. Now retain a specified tuple $h_r\in R_{2n-1}$, $0\le r\le n$, satisfying the actual source row relation

$$
\sum_{r=0}^{n}b_rh_r=0.
\tag{12}
$$

Define

$$
P_r=\alpha_n^{-1}(th_r),\qquad
v_r=\Gamma_n(h_r),\qquad
\Theta=\sum_{r=0}^{n}B_rP_r.
\tag{13}
$$

Equation (12) gives $\Theta\in I_{n+1}$. The further condition

$$
\boxed{\sum_{r=0}^{n}B_rv_r=0\quad\text{in the independent ring }S^-}
\tag{14}
$$

is a literal linear syzygy among the actual minimal lower equations. It is equivalent to $\Theta\in(U,V)$, not to $\Theta=0$.

Choose actual tail decompositions

$$
P_r=\iota v_r+UL_r+VM_r,\qquad L_r,M_r\in S_{n-1}.
\tag{15}
$$

Under (14), the decomposition of $\Theta$ is

$$
L=\sum_rB_rL_r,\qquad M=\sum_rB_rM_r.
$$

Equations (12), (14), and (4) produce the canonical class

$$
\boxed{
\mathfrak c(h_0,\ldots,h_n)=[Z]\in R_{2n-1}/tA_{n-1},
\quad
tZ=\sum_rb_r\alpha_{n-1}(L_r),\quad
-2vZ=\sum_rb_r\alpha_{n-1}(M_r).}
\tag{16}
$$

Division by t in this formula is made only after the full correlated sum. It is not a divisibility assertion for each summand. The ambiguity in (15) changes Z by the permitted denominator in (16). By (5),

$$
\boxed{\mathfrak c(h_0,\ldots,h_n)=0
\quad\Longleftrightarrow\quad\Theta=0.}
\tag{17}
$$

A fully explicit choice in (15) is

$$
L_r=\frac{P_r-P_r|_{U=0}}U,
\qquad
M_r=\frac{P_r|_{U=0}-\iota v_r}V.
\tag{18}
$$

Both are polynomial. This fixes a representative of (16) without changing the class.

## Why the bare syzygy does not determine this class

For any tuple $v_r\in I_n^-$ satisfying (14), there is a canonical balanced lift

$$
h_r^{\mathrm{can}}=\frac{\alpha_n(\iota v_r)}t.
\tag{19}
$$

It is polynomial, and its upper inverse is exactly $P_r^{\mathrm{can}}=\iota v_r$. The literal syzygy (14) then gives both $\sum b_rh_r^{\mathrm{can}}=0$ and $\Theta^{\mathrm{can}}=0$. Consequently its connecting class is zero.

For the specified source lift, (15) measures the exact difference:

$$
\boxed{h_r-h_r^{\mathrm{can}}
=2v\alpha_{n-1}(L_r)+t\alpha_{n-1}(M_r).}
\tag{20}
$$

Thus (16) is the connecting class of this correlated difference, not an invariant attached to the lower linear syzygy independently of its actual coefficient lifts. A nonzero origin-tail class cannot be extracted merely by declaring (14) to be a syzygy.

For the highest-source family, the specified coefficients are

$$
h_r=\frac{(-1)^r}{(2n)_{\underline r}}
a_0^{n-1}\mathsf L_a^r f.
\tag{21}
$$

Then (13) is exactly the full pairing for the multiplier $a_0^{n-1}a_n$. The actual row-killed premise supplies (12). The all-pairing premise would supply $\Theta=0$, hence (14) and (17); tail restriction alone supplies only (14). If f has jet weight q, then $\Theta$ has weight $q+n$ and its Z has weight $q-2n+1$. In particular, under (14), a weight $q<2n-1$ forces this particular full $\Theta$ to vanish by the grading in (5). No source-tail identity is inferred from that vanishing.

## The correlated odd-commutator family

The second supplied family lies in the current first equation space. For its actual correlated coefficients $g_r\in R_{2n-1}$, put

$$
P_{j,r}=\alpha_n^{-1}(a_jg_r)\quad(j=0,1),\qquad
C_r=B_0P_{1,r}-\frac{B_1}{2}P_{0,r}\in I_{n+1}.
\tag{22}
$$

In the source application, $g_r=a_0^{n-2}a_nc_r$ and the full all-pairing premise gives

$$
\sum_rB_rC_r
=B_0\Theta_{a_0^{n-2}a_1a_n}
-\frac{B_1}{2}\Theta_{a_0^{n-1}a_n}=0.
\tag{23}
$$

These are the given correlated coefficients; no independent choice of the $C_r$ is made.

Apply the adjacent restriction one dimension up, with $N=n+1$, upper coefficient ring $R_G$, and upper tail $u=g_N$. Define

$$
\sigma_{j,r}=\alpha_n^G(\iota P_{j,r}),\qquad
\chi_r=\frac{g_0^2\sigma_{1,r}-g_0g_1\sigma_{0,r}}u.
\tag{24}
$$

The numerator is $\alpha_N^G(\iota C_r)$ and is divisible by u. Hence its upper critical inverse is literally

$$
(\alpha_N^G)^{-1}(u\chi_r)=\iota C_r.
\tag{25}
$$

When (23) holds, these canonical lifts satisfy the upper actual row relation, but their full lifted polynomial is already $\iota(\sum B_rC_r)=0$. Therefore the two-tail connecting class of this canonical family is zero.

This does not assert that the universal origin detector is zero. It shows exactly what a comparison must add: a second specified source lift, together with its actual difference from (24) in the tail square-image denominator. No equality between that difference class and the universal source-tail class, and no implication from all rectangle pairings to the origin detector, is proved by the linear syzygy alone.
