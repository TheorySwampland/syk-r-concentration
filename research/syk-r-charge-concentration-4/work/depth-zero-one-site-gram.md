# The exact ordinary one-site Gram scalar

Date: 2026-11-01. Status: the closed scalar and its positivity below have a complete uniform derivation. This is the ordinary one-site embedding contraction. It does not evaluate the crossed normal, the internal vector contraction, or the critical-lift repair.

The [entry](../ENTRY.md) was reread in the current exploration. The accepted inputs are the exact [fused eigenvalues and Frobenius trace normalization](depth-zero-fused-spectrum.md) and the algebraic obstruction row in [depth-zero-formal-crossing.md](depth-zero-formal-crossing.md). No fixed-label table or numerical rank calculation is used.

## Exact scalar

Let $c\ge2$, $h\ge2c-1$, $H=h(h+1)$, $U=R_h$, and $W=\operatorname{Sym}^c\mathbb C^2$. Write $Y=Y_c^{(0)}$, $R=\operatorname{Op}_c(Y)$, and let $Q$ be the complete one-site algebraic transpose row of the formal-crossing note. Equivariance makes

$$
QY=\Gamma_c(h)\operatorname{id}_U.
$$

Put

$$
F_c(H)=\prod_{r=0}^{c}\bigl(H-r(r+1)\bigr).
$$

Then

$$
\boxed{\Gamma_c(h)=(c!)^2F_c'(H)>0.}
\tag{1}
$$

The positivity uses the precise fixed Frobenius normalization of the cited fused-spectrum note.

## Trace evaluation

The coupled-spin summand indexed by $j$, $0\le j\le c$, has spin $h+c/2-j$ and dimension

$$
d_j=2h+c-2j+1.
$$

The accepted eigenvalues are

$$
r_j=(-1)^{c+j}h_{\underline j}(h+1)_{c-j},
\qquad
r'_j=(-1)^j(h+c+1)_{\underline j}(h-c)_{c-j}.
\tag{2}
$$

The exact Frobenius normalization therefore gives

$$
\Gamma_c(h)
=\frac{(-1)^c(c!)^2}{2h+1}
\sum_{j=0}^{c}d_jr_jr'_j.
\tag{3}
$$

Set $p_j=(-1)^cr_jr'_j>0$. Direct cancellation of the factorial products gives

$$
\frac{p_j}{p_{j-1}}
=\frac{(h-j+1)(h+c-j+2)}
{(h-j)(h+c-j+1)}.
$$

Consequently

$$
p_j
=\frac{D_{h,c}}{(h-j)(h+c-j+1)},
\qquad
D_{h,c}=\prod_{r=-c}^{c+1}(h+r)=F_c(H).
\tag{4}
$$

Since $d_j=(h-j)+(h+c-j+1)$, summing (4) gives

$$
\begin{aligned}
\sum_{j=0}^{c}d_jp_j
&=D_{h,c}
\left[
\sum_{j=0}^{c}\frac1{h-j}
+\sum_{j=0}^{c}\frac1{h+c-j+1}
\right]\\
&=D_{h,c}\sum_{r=-c}^{c+1}\frac1{h+r}
=\frac{d}{dh}F_c(h(h+1))\\
&=(2h+1)F_c'(H).
\end{aligned}
\tag{5}
$$

Substitution into (3) proves (1). Every factor $H-r(r+1)$ in $F_c$ is positive in the physical range, because $h\ge2c-1>c$. Its derivative is a sum of positive products, proving strict positivity.

Equivalently, if $s=c/2$ and $\mathcal C=(\mathbf J_U+\mathbf J_W)^2$, equation (4) records the exact coupled resolvent identity

$$
R^{t_U}R
=(-1)^cD_{h,c}\bigl(\mathcal C-s(s+1)\bigr)^{-1}.
\tag{6}
$$

Indeed the denominator on the $j$th summand is precisely $(h-j)(h+c-j+1)>0$.

## Remaining scalar

The internal vector contraction has the form

$$
QJ_{U,i}Y=\gamma_c(h)J_{U,i}
$$

by equivariance, but it is not evaluated by (3). Its trace involves $R^{t_U}J_{U,i}R$, including neighboring coupled-spin transitions. The positivity of $R^{t_U}R$ after the common sign in (6) does not automatically give the sign of that vector contraction.

More substantially, the [actual self-normal](depth-zero-formal-normal.md) also contains the full critical lift through its $DX$ contribution. Neither (1) nor (6) removes that term or proves nonvanishing of $\kappa_c(h,T)$. The exact positive scalar (1) is a completed normalization input for that remaining calculation.
