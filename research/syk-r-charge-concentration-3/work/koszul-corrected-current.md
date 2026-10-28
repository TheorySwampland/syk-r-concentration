# Last-variable regularity of the corrected current quotient

Date: 2026-10-28. Status: the corrected current quotient below is proved last-variable regular uniformly. It still only surjects onto the actual first-coefficient image of ordinary $H_1$; equality is not proved and no ordinary critical-torsion conclusion is inferred from the quotient's regularity.

The explicit next-current boundary and its proper quotient are established in [koszul-conormal-current.md](koszul-conormal-current.md). The annihilator mechanism below was identified jointly with the parent research branch. It uses the actual BGK first-coefficient formula, not a generic matrix or a finite-rank calculation.

## The corrected module

Let $m\ge1$ and put

$$
B=\frac{\mathbb C[x_0,\ldots,x_{m-1}]}{(f_0,\ldots,f_{m-1})},
\qquad
f_r=\sum_{i+j=r}x_i x_j.
\tag{1}
$$

Write $t=x_m$ and let $D_0$ be the B-module on $v_0,\ldots,v_{m-1}$ with relations

$$
p_r=\sum_{i+j=r}x_i v_j=0,
\qquad
q_r=\sum_{i+j=r}(i+2)(j-i)x_i v_j=0,
\qquad0\le r\le m-1.
\tag{2}
$$

The earlier current module is

$$
\mathcal D=(D_0\oplus Bv_m)[t].
$$

Its next current has the form

$$
q_m=y-m(m+2)t v_0,
\tag{3}
$$

where

$$
y=2m x_0v_m+
\sum_{i=1}^{m-1}(i+2)(m-2i)x_i v_{m-i}
\in D_0\oplus Bv_m.
\tag{4}
$$

Set $\mathcal D'=\mathcal D/(q_m)$. This is the corrected quotient which, by the actual boundary in the preceding note, still surjects onto $a_0H_1$ when $m=n-2$.

## The first-variable annihilator kills the first current generator

**Lemma.** One has

$$
\boxed{\operatorname{Ann}_B(x_0)\,v_0=0\quad\text{in }D_0.}
\tag{5}
$$

For $m\ge3$, the accepted BGK first-coefficient identity gives

$$
\operatorname{Ann}_B(x_0)
=(x_0,x_1,g_4,\ldots,g_m),
\qquad
g_r=\sum_{\substack{i+j=r\\i,j\ge2}}x_i x_j.
\tag{6}
$$

An empty range contributes no generator. The relation $p_0$ gives $x_0v_0=0$. For $m\ge2$, the two weight-one relations are

$$
x_0v_1+x_1v_0=0,
\qquad 2x_0v_1-3x_1v_0=0.
$$

Thus $x_1v_0=0$ in characteristic zero. For $r<m$, the relation $f_r=0$ in B now gives $g_rv_0=0$.

The final possible generator $g_m$ is killed by a uniform current identity. Use the finite series

$$
X_0(z)=\sum_{i=0}^{m-1}x_i z^i,
\qquad V_0(z)=\sum_{j=0}^{m-1}v_jz^j,
\qquad\Theta=z\partial_z.
$$

Every coefficient of $X_0V_0$ of weight at most $m-1$ vanishes by (2), and $\Theta X_0$ has no constant coefficient. Therefore

$$
0=[z^m](\Theta X_0)(X_0V_0)
=\frac12[z^m]\Theta(X_0^2)V_0.
\tag{7}
$$

All contributions from $f_r$ with $r<m$ vanish in B. The remaining term is

$$
\frac m2\left([z^m]X_0^2\right)v_0.
$$

The missing $x_m$ is absent from $X_0$, so $[z^m]X_0^2=\sum_{i=1}^{m-1}x_i x_{m-i}$. Its terms containing $x_1$ kill $v_0$, leaving $g_mv_0=0$. Together with (6), this proves (5).

The degenerate lengths use the same generators without an unavailable shifted ideal: for $m=1$, $\operatorname{Ann}_B(x_0)=(x_0)$; for $m=2$, it is $(x_0,x_1)$. The displayed $p_0$ and, where present, the two weight-one relations prove (5) directly. These are exact empty-range endpoint identities, not numerical ranks or example enumeration.

## A polynomial-pencil lemma

Let F be a module over a commutative ring B, and let $y,v\in F$. Suppose

$$
\operatorname{Ann}_B(y)\subseteq\operatorname{Ann}_B(v).
\tag{8}
$$

Then multiplication by t is injective on

$$
F[t]/B[t](y-tv).
\tag{9}
$$

Indeed suppose $t f(t)=(y-tv)h(t)$. Write $h(t)=h_0+t h_+(t)$. Comparing constant coefficients gives $yh_0=0$, so (8) gives $vh_0=0$ as well. Consequently $(y-tv)h_0=0$. Canceling t in the polynomial module $F[t]$ yields $f(t)=(y-tv)h_+(t)$, proving injectivity. This excludes all t-power torsion, since one-step injectivity can be iterated.

## Application to the actual corrected current

The $v_m$ coordinate of y in (4) is $2m x_0$ in a free B summand. Therefore

$$
\operatorname{Ann}_B(y)
\subseteq\operatorname{Ann}_B(x_0)
\subseteq\operatorname{Ann}_B(v_0),
\tag{10}
$$

where the last inclusion is the proved lemma. Apply (8)--(9) with $v=m(m+2)v_0$. This proves

$$
\boxed{t\text{ is regular on }\mathcal D'=\mathcal D/(q_m).}
\tag{11}
$$

If $m=0$, the defining-current ranges are empty and the analogous module is simply the free polynomial module $\mathbb C[t]v_0$, so its regularity is immediate.

## Exact scope

In the original notation, $m=n-2$ and $t=a_n$. The completed statements are

$$
\mathcal D'\twoheadrightarrow a_0H_1(K),
\qquad (0:_{\mathcal D'}a_n^\infty)=0.
\tag{12}
$$

The actual boundary from [koszul-conormal-current.md](koszul-conormal-current.md) proves that this corrected quotient is necessary. The present argument proves its last-variable regularity despite its explicit $a_n$-dependent last relation. Further relations in the first-coefficient intersection can still produce torsion in its image. Establishing $\mathcal D'\simeq a_0H_1$, proving that any remaining kernel is $a_n$-saturated, or directly proving injectivity of the conormal map on the actual image remains necessary for the ordinary torsion target.
