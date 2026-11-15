# The exact one-site vector contraction

Date: 2026-11-15. Status: the complete vector contraction and its uniform bounds below are proved from the retained fused spectrum, pending independent review. They evaluate the internal-vector scalar left open in [the ordinary Gram calculation](depth-zero-one-site-gram.md). The actual critical-lift correction in the full self-normal remains necessary; no all-label compound injection is claimed here.

The [entry](../ENTRY.md) was read in full. The argument is symbolic in both labels and uses no finite physical-parameter enumeration or numerical rank certificate. The fixed Frobenius normalization and algebraic transpose are those of [the formal crossing](depth-zero-formal-crossing.md) and [the fused spectrum](depth-zero-fused-spectrum.md).

## Contraction theorem

Let $c\ge2$, $h\ge2c-1$, $H=h(h+1)$, and

$$
F_c(H)=\prod_{r=0}^{c}[H-r(r+1)].
$$

Write $Y=Y_c^{(0)}:R_h\to R_h\otimes B_0$ for the complete middle-kernel embedding, and $Q$ for its full algebraic transpose row. Let $\mathbf J_{\mathrm a}$ act on the output auxiliary factor and $\mathbf J$ on the parameter copy of $R_h$. Then

$$
\boxed{
QJ_{\mathrm a,i}Y=\gamma_c(h)J_i,
\qquad
\gamma_c(h)=(c!)^2\frac{(c+1)F_c(H)}{H}>0.
}
\tag{1}
$$

In the same normalization, the accepted scalar contraction is

$$
QY=\Gamma_c(h)I,
\qquad
\Gamma_c(h)=(c!)^2F_c'(H).
\tag{2}
$$

These are contractions with the actual invariant transpose. Replacing it by a compact Hermitian adjoint would change the intermediate signs and would not give the proof below.

## The vector transition weight

Put $j=c/2$, $J=j(j+1)$, and use the multiplicity-free coupled decomposition

$$
R_h\otimes R_j=\bigoplus_{k=a}^{b}R_k,
\qquad a=h-j,\quad b=h+j.
$$

Let $P_k$ be the compact orthogonal projector onto $R_k$. Define the nonnegative transition weight

$$
S_{k\ell}=\sum_{i=1}^{3}
\operatorname{Tr}(P_kJ_{\mathrm a,i}P_\ell J_{\mathrm a,i}).
\tag{3}
$$

This compact product is used only to compute matrix-element magnitudes; the invariant-transpose eigenvalue signs will be restored explicitly below. The vector selection rule leaves only $\ell=k,k\pm1$. The scalar projection of $\mathbf J_{\mathrm a}$ onto the coupled spin is

$$
P_k\mathbf J_{\mathrm a}P_k
=\frac{k(k+1)+H-J}{2k(k+1)}\mathbf J_{\mathrm{tot}}P_k.
$$

Consequently

$$
S_{kk}
=\frac{(2k+1)[k(k+1)+H-J]^2}{4k(k+1)}.
\tag{4}
$$

The adjacent weight is

$$
\boxed{
S_{k,k+1}
=\frac{[(h+j+1)^2-(k+1)^2]
[(k+1)^2-(h-j)^2]}{4(k+1)}.
}
\tag{5}
$$

For completeness, this follows without an imported reduced-matrix-element convention. Tracing $\sum_iJ_{\mathrm a,i}^2=H$ on $R_k$ gives

$$
S_{k-1,k}+S_{kk}+S_{k,k+1}=(2k+1)H.
\tag{6}
$$

The lower boundary is $S_{a-1,a}=0$. Substitution of (4) into (6) determines the adjacent weight successively and uniquely; direct expansion of (5) verifies that recurrence and its lower boundary. Its upper boundary $S_{b,b+1}=0$ is explicit. All denominators are nonzero because $a=h-c/2>0$ in the physical range.

## Retained signed trace

Let $R=\operatorname{Op}_c(Y)$ and $R'=R^{t_{\mathrm a}}$. The exact body trace identity gives

$$
QJ_{\mathrm a,i}Y
=(-1)^c(c!)^2\operatorname{Tr}_{R_j}(R'J_{\mathrm a,i}R).
\tag{7}
$$

Equivariance makes (7) a scalar multiple of $J_i$, since the vector representation occurs once in $\operatorname{End}(R_h)$. Pairing with $J_i$ and summing over $i$ therefore gives

$$
H(2h+1)\gamma_c(h)
=(-1)^c(c!)^2\sum_i
\operatorname{Tr}_{R_h\otimes R_j}
(R'J_{\mathrm a,i}RJ_{\mathrm a,i}).
\tag{8}
$$

The fused eigenvalues on $k=h+c/2-m$, $0\le m\le c$, are

$$
r_m=(-1)^{c+m}h_{\underline m}(h+1)_{c-m},
\qquad
r'_m=(-1)^m(h+c+1)_{\underline m}(h-c)_{c-m}.
\tag{9}
$$

In the following formulas $r_k,r'_k$ mean these same eigenvalues indexed by coupled spin. Set

$$
D_k=k(k+1)-J,
\qquad
p_k=(-1)^cr'_kr_k=\frac{F_c(H)}{D_k}.
\tag{10}
$$

For an adjacent pair $k,k+1$, put $x=k-j$. Cancellation of the products in (9) gives

$$
\frac{r_{k+1}}{r_k}=-\frac{x+c+1}{x+1},
\qquad
\frac{r'_{k+1}}{r'_k}=-\frac{x}{x+c+2}.
$$

Thus the actual signed mixed coefficient is negative:

$$
\begin{aligned}
q_k
&:=(-1)^c(r'_kr_{k+1}+r'_{k+1}r_k)\\
&=-F_c(H)\left[
\frac1{x(x+1)}
+\frac1{(x+c+1)(x+c+2)}\right].
\end{aligned}
\tag{11}
$$

In particular no positivity of the complete signed trace is presumed. Since $D_k=x(x+c+1)$ and $D_{k+1}=(x+1)(x+c+2)$, equation (11) yields the useful exact identity

$$
\boxed{
p_k+p_{k+1}-q_k
=\frac{4F_c(H)(k+1)^2}{D_kD_{k+1}}.
}
\tag{12}
$$

## Complete telescoping evaluation

Let $N$ denote the signed trace in (8) before its factor $(c!)^2$. Equations (3), (8), and (11) give

$$
N=\sum_{k=a}^{b}p_kS_{kk}
+\sum_{k=a}^{b-1}q_kS_{k,k+1}.
$$

Using (6) and then (12), this becomes

$$
\frac{N}{F_c(H)}
=H\sum_{k=a}^{b}\frac{2k+1}{D_k}
-\sum_{k=a}^{b-1}
\frac{(k+1)A_kB_k}{D_kD_{k+1}},
\tag{13}
$$

where

$$
A_k=(h+j+1)^2-(k+1)^2,
\qquad B_k=(k+1)^2-(h-j)^2.
$$

With $y=k+1$, elementary expansion gives

$$
A_kB_k
=-D_kD_{k+1}+H(2y^2-H+2J),
$$

$$
\frac{y(2y^2-H+2J)}{D_kD_{k+1}}
=\frac{y}{D_k}+\frac{y}{D_{k+1}}
+\frac{4J-H}{2}\left(\frac1{D_k}-\frac1{D_{k+1}}\right).
\tag{14}
$$

The interior coefficients of $1/D_k$ cancel in (13). Also $\sum_{k=a}^{b-1}(k+1)=j(2h+1)$. Therefore the full trace is reduced exactly to its two endpoints:

$$
\frac{N}{F_c(H)}
=H\left(\frac{a}{D_a}+\frac{b+1}{D_b}\right)
+j(2h+1)
-\frac{H(4J-H)}2\left(\frac1{D_a}-\frac1{D_b}\right).
\tag{15}
$$

Here

$$
D_a=(h-c)(h+1),\qquad D_b=h(h+c+1).
$$

Substitution of $a=h-c/2$, $b=h+c/2$, and $J=c(c+2)/4$ in (15) gives the rational identity

$$
\boxed{N=(c+1)(2h+1)F_c(H).}
\tag{16}
$$

Combining (8) and (16) proves (1). Every division above has strictly positive denominator for $h\ge2c-1$, $c\ge2$.

## Exact body contribution and bound

The ratio of the vector and scalar contractions is

$$
\rho_c(h):=\frac{\gamma_c(h)}{\Gamma_c(h)}
=\frac{c+1}{H\displaystyle\sum_{r=0}^{c}
[H-r(r+1)]^{-1}}.
\tag{17}
$$

The individual reciprocal denominators lie between $1/H$ and $1/[H-c(c+1)]$, with strict inequality for at least one summand at either end. Hence

$$
\boxed{
1-\frac{c(c+1)}H<\rho_c(h)<1,
\qquad \rho_c(h)>\frac12
\quad(h\ge2c-1).
}
\tag{18}
$$

For the last inequality, $c(c+1)/H\le(c+1)/(2(2c-1))\le1/2$ for $c\ge2$, and the first inequality in (18) is strict.

Let $\mathbf J_{\mathrm b}$ be the full middle-body angular momentum. The actual intertwining identity is $(\mathbf J_{\mathrm a}+\mathbf J_{\mathrm b})Y=Y\mathbf J$. Consequently

$$
\boxed{
QJ_{\mathrm b,i}Y=(\Gamma_c(h)-\gamma_c(h))J_i.
}
\tag{19}
$$

There is also an exact quadratic contraction. On the image of $Y$, the total and auxiliary Casimirs both equal $H$, so $2\mathbf J_{\mathrm a}\cdot\mathbf J_{\mathrm b}=-\mathbf J_{\mathrm b}^{,2}$. Contracting $\mathbf J_{\mathrm a}\cdot\mathbf J_{\mathrm{tot}}$ with $Q$ and using (1) therefore gives

$$
\boxed{
Q\mathbf J_{\mathrm b}^{,2}Y
=2H(\Gamma_c(h)-\gamma_c(h))I.
}
\tag{20}
$$

Both final scalars in (19)–(20) are positive in the displayed normalization. Their derivation explicitly includes the negative adjacent terms in (11); it does not make the crossed two-site pairing positive.

## Remaining normal

Equations (1), (19), and (20) remove the previously unspecified one-site vector contraction. They do not evaluate the complete scalar $\langle\tau X^\vee,VWX\rangle$ in [the invariant self-normal](depth-zero-formal-normal.md): that expression still contains the actual critical lift $X$, including the $DX$ contribution and the crossed two-site placement. A nonzero or positive one-site scalar cannot by itself exclude cancellation with that retained repair term.

The next concrete task is to use (1) inside the complete lift formula and identify the remaining repair contribution, or to bound it strictly using a compatible actual image/cokernel identity. Generic all-label depth-zero injection and the universal RC proposition remain open.
