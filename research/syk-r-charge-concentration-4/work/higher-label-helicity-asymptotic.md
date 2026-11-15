# Fixed-depth helicity asymptotics reduce to a finite binomial form

Date: 2026-11-15. Status: the complete leading source polynomial, finite-spin rotation limit, and uniform leading formulas for the actual one-site scalars below have derivations. Their finite leading form has not been evaluated or proved nonzero at general body label. The separate coherent sign theorem now proves the eventual common sign directly. Independent review is pending.

The [entry](../ENTRY.md) was reread in full. The exact source and contraction formula are those of [the helicity transfer](higher-label-helicity-transfer.md). The full polynomial cutoff and constrained body inverse are retained through that theorem. No finite physical-parameter enumeration or numerical rank certificate is used.

## Fixed labels and actual normalization

Fix $s\ge0$ and $c\ge1$. For each $a\in\{0,\ldots,s\}$ put

$$
\delta=s-2a,\qquad j=h+\delta,\qquad m=s+c,
\qquad
C_{h,s,a}=2^{h+s}a!\left(\frac32\right)_{h+s-a}.
$$

Let $h$ tend to infinity through integers in the physical range. All source and body normalizations remain the exact ones in the helicity-transfer note. In particular the reciprocal spherical weights $\lambda_\mu^{-1}(s,c)$ are fixed constants in this limit.

For the intermediate rank-$r$ source amplitude, define

$$
\boxed{
v^{(r)}_\mu
=\lim_{h\to\infty}
\frac{z^{(r)}_\mu(h,s,a)}{C_{h,s,a}h^r}.
}
\tag{1}
$$

The limit exists. In fact the exact finite recurrence gives the same expression with error $O(h^{-1})$ after the displayed normalization, for every $r\le c$ and every helicity. For fixed $(s,c)$ these error bounds are uniform over the finite set of $a$.

## Exact leading source polynomial

Use the coherent binary encoding

$$
V_r(z)=\sum_{\mu=-r}^{r}
 v^{(r)}_\mu\sqrt{\binom{2r}{r+\mu}}\,z^{r+\mu}.
$$

Then the entire leading vector has the closed formula

$$
\boxed{
V_r(z)=2^{r/2}
\sum_{k=0}^{r}\binom rk
(a+1)_k(s-a+1)_{r-k}
(z-1)^{2(r-k)}(z+1)^{2k}.
}
\tag{2}
$$

Consequently

$$
\boxed{
v^{(r)}_\mu
=\frac{2^{r/2}}{\sqrt{\binom{2r}{r+\mu}}}
[z^{r+\mu}]
\sum_{k=0}^{r}\binom rk
(a+1)_k(s-a+1)_{r-k}
(z-1)^{2(r-k)}(z+1)^{2k}.
}
\tag{3}
$$

This is a finite binomial expression for every helicity, not only for the extreme ones. The amplitudes are symmetric under $\mu\mapsto-\mu$ in the retained phase convention.

To prove it, divide the exact raising matrix by $h$. Its diagonal tends to $-2\delta n_{r,\mu}$, and its neighboring square roots lose their factor $h$ while retaining all generator-spin factors. Passing to the binary encoding gives the exact leading recurrence

$$
\begin{aligned}
V_{r+1}(z)=\sqrt2\bigl\{&z(1-z^2)V_r'(z)\\
&+[(s+r+2)+(s+3r+2)z^2-2\delta z]V_r(z)\bigr\},
\qquad V_0=1.
\end{aligned}
\tag{4}
$$

For example, the diagonal source term contributes $-2\sqrt2\delta zV_r$, and the two neighboring terms contribute the remaining multiplication and derivative terms. Their binomial factors are the exact ones from the normalized STF raising matrix.

The polynomials are palindromic. Write $V_r(z)=z^rP_r(t)$ with $t=(z+z^{-1})/2$. Equation (4) becomes

$$
P_{r+1}(t)=2\sqrt2\left[(1-t^2)P_r'(t)
+((s+2r+2)t-\delta)P_r(t)\right].
\tag{5}
$$

Set

$$
w(t)=(1-t)^{-a-1}(1+t)^{-s+a-1}.
$$

Its logarithmic derivative satisfies
$(1-t^2)w'/w=(s+2)t-\delta$.
Thus (5) has the exact Rodrigues solution

$$
P_r(t)=(2\sqrt2)^r(1-t^2)^r w(t)^{-1}\frac{d^rw}{dt^r}.
$$

Leibniz expansion and
$1-t=-(z-1)^2/(2z)$,
$1+t=(z+1)^2/(2z)$
give (2). This establishes the formula at every symbolic rank.

Formula (2) also has a useful rotation interpretation. Before the spin-$r$ rotation by $\pi/2$, the vector is supported only on weights $2k-r$, with coefficients

$$
\frac{2^{3r/2}\binom rk(a+1)_k(s-a+1)_{r-k}}
{\sqrt{\binom{2r}{2k}}}>0.
\tag{6}
$$

This positivity belongs to the rotated source coordinate vector. It does not make the inverse body pairing positive and does not determine the signs of the final contractions.

## Exact small-spin rotation limit

For integers $L\ge0$ and $|\delta|,|\mu|\le L$, define the real rotation coefficient

$$
\boxed{
D^{(L)}_{\delta\mu}
=2^{-L}
\sqrt{\frac{\binom{2L}{L+\mu}}{\binom{2L}{L+\delta}}}
[z^{L+\delta}]\,(z-1)^{L-\mu}(z+1)^{L+\mu}.
}
\tag{7}
$$

Outside that range it is zero. This is the normalized spin-$L$ rotation matrix at angle $\pi/2$, with its phase convention fixed by the displayed binary substitution.

For fixed $\delta,\mu,L$,

$$
\boxed{
(2h+1)
\begin{pmatrix}h&h+\delta&L\\0&\mu&-\mu\end{pmatrix}^{\!2}
=[D^{(L)}_{\delta\mu}]^2+O(h^{-1}).
}
\tag{8}
$$

Here is a direct factorial derivation. In the Racah sum set its summation index equal to $h-r$. The surviving finite range is determined by

$$
r\ge0,\quad \delta+\mu+r\ge0,\quad
r\le L-\delta,\quad r\le L-\mu.
$$

The large factorial ratio in each summand is

$$
\frac{h!\sqrt{(h+\delta+\mu)!(h+\delta-\mu)!}}
{(h-r)!(h+\delta-L+r)!}
=h^L[1+O(h^{-1})].
$$

The triangle factor is
$(2h)^{-L-1/2}\sqrt{(L-\delta)!(L+\delta)!}[1+O(h^{-1})]$.
After multiplication by $\sqrt{2h+1}$, the remaining coefficient, up to a common sign, is

$$
2^{-L}\sqrt{(L-\delta)!(L+\delta)!(L-\mu)!(L+\mu)!}
\sum_r\frac{(-1)^r}
{r!(\delta+\mu+r)!(L-\delta-r)!(L-\mu-r)!}.
$$

This is exactly the binomial coefficient expression (7). The common sign disappears after squaring. The sum is finite independently of $h$, so the stated error is uniform on any fixed finite set of $(\delta,\mu,L)$.

## The common leading form of both actual scalars

Define the fully explicit finite number

$$
\boxed{
\mathcal G_{s,c,a}
=\sum_{L=0}^{s+c}(2L+1)
\sum_{\mu=-c}^{c}
\lambda_\mu^{-1}(s,c)
[v^{(c)}_\mu]^2[D^{(L)}_{\delta\mu}]^2,
\qquad\delta=s-2a,
}
\tag{9}
$$

where

$$
\lambda_\mu^{-1}(s,c)
=(-1)^\mu
\frac{2(m+1-\mu)!(m+1+\mu)!}
{(2m+2)!\,s!\,(m+c+1)!}.
$$

Every term of (9) is given by factorials and finite binomial coefficients from (3) and (7). The reciprocal-weight signs remain; no infinite-spin or pointwise positivity is substituted.

The actual one-site scalars obey

$$
\boxed{
\frac{\Gamma_a(h,s,c)}{C_{h,s,a}^2h^{2c}}
=\mathcal G_{s,c,a}+O(h^{-1}),
\qquad
\frac{\gamma_a(h,s,c)}{C_{h,s,a}^2h^{2c}}
=\mathcal G_{s,c,a}+O(h^{-1}).
}
\tag{10}
$$

Indeed substitute (1) and (8) into the exact finite helicity sum. The scalar expression gives the first formula. In the vector expression, the additional Landé factor satisfies

$$
\frac{h(h+1)+(h+\delta)(h+\delta+1)-L(L+1)}
{2(h+\delta)(h+\delta+1)}
=1+O(h^{-1})
$$

for every retained $L$. All sums are finite at fixed $(s,c)$, proving both estimates and their uniformity over $a=0,\ldots,s$.

The upper limit $L=s+c$ in (9) is the actual total-body-spin cutoff. The exact orbital-cutoff cancellation from the helicity-transfer theorem is used only inside those retained blocks. No statement about discarded higher total spins enters the limit.

## Exact implication and remaining sign

If the finite numbers $\mathcal G_{s,c,a}$ are all nonzero and have one sign for a fixed $(s,c)$, then (10) proves that every actual $\Gamma_a$ and $\gamma_a$ has that same sign for all sufficiently large physical $h$, simultaneously over all $a$. This is an exact consequence of the proved uniform error estimate. It is not a claim that the needed sign premise has been established here.

The source formula (2) and the rotation formula (7) reduce that premise to a finite binomial identity with symbolic $s,c,a$. A possible product suggested by the completed scalar and label-two cases is

$$
\mathcal G_{s,c,a}\stackrel{?}{=}
(-2)^c\,
\frac{(2a+1)!(2s-2a+1)!}
{4^s(a!)^2((s-a)!)^2(2s+1)!}
\frac{(a+\tfrac32)_c(s-a+\tfrac32)_c}
{((s+3)/2)_c(s+\tfrac32)_c}.
$$

This formula is recorded only as a conjectural evaluation target beyond the completed cases. The finite form (9), the asymptotic statement (10), and the conditional eventual-sign implication do not rely on it.

The separate [coherent one-site sign theorem](higher-label-eventual-sign.md) now proves that every actual $\Gamma_a,\gamma_a$ has sign $(-1)^c$ once $h+1\ge18(s+c)(s+c+1)$, using the exact primitive Frobenius signature and quantitative localization. It therefore removes the need to assume a nonzero leading constant in order to obtain eventual one-site signs. Combining that theorem with (10) yields $(-1)^c\mathcal G_{s,c,a}\ge0$; strict nonvanishing and the conjectural closed value of this particular leading coefficient remain separate unevaluated questions.
