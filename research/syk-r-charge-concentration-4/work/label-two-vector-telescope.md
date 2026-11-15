# Every label-two one-site vector has an exact boundary value

Date: 2026-11-15. Status: the scalar Gram sign, closed vector coefficient, and its complete zero set below have uniform derivations, pending independent review. They evaluate the interior label-two sums left in [the extremal calculation](label-two-extremal-vector.md). The actual crossed radical, its antisymmetric lift, and the full compound normal remain separate obligations.

The [entry](../ENTRY.md) was reread in full. This argument uses the complete signed harmonic weights from the cited calculation, with their actual Frobenius normalization. No finite physical-parameter enumeration or numerical rank certificate is used.

## The complete one-site result

Put $m=s+1$, $h\ge\max\{2,m\}$, and

$$
j=h+m-1-2a,\qquad0\le a\le m-1,
\qquad H=h(h+1),\qquad J=j(j+1).
$$

Use the sphere-orthonormal Pfaffian coordinates, sphere-normalized harmonic parameter $R=Q^af_j$, and the complete matrix-potential normalization of [the preceding note](label-two-extremal-vector.md). Set

$$
\begin{aligned}
C_a&=2^{h+m-1}a!\left(\frac32\right)_{h+m-a-1},\\
\kappa_m&=2^m(m-1)!(2m+1)!!,\\
S&=H+J,\qquad A=H-J,\qquad K=(m+1)(m+2),\\
F(x)&=-x^4+(2S+1)x^2-A^2\\
&=[x^2-(h-j)^2][(h+j+1)^2-x^2],\\
D&=\frac{A^2-2SK+K^2}{m+2}.
\end{aligned}
\tag{1}
$$

For electric parity $h+j+\ell$ even, define the exact nonnegative scalar coupling weight

$$
A_\ell=(2h+1)(2\ell+1)
\begin{pmatrix}h&j&\ell\\0&0&0\end{pmatrix}^{\!2}.
$$

Let

$$
\mathcal A=\sum_{\substack{|h-j|\le\ell\le m-1\\h+j+\ell\ {m even}}}A_\ell,
\qquad
\mathcal B=\frac{A_{m-1}F(m)}{2m-1}.
\tag{2}
$$

Every coefficient in (2) is explicit by the zero-index factorial formula; in particular $A_{m-1}>0$. The one-site contractions of the actual full embedding satisfy

$$
\boxed{
\Gamma_a=\frac{C_a^2}{\kappa_m}\bigl[-\mathcal B+D\mathcal A\bigr]<0,
}
\tag{3}
$$

and the vector contraction has the closed boundary value

$$
\boxed{
\gamma_a
=-\frac{C_a^2 A_{m-1}F(m)F(m+2)}
{4J\kappa_m(m+2)(2m-1)}.
}
\tag{4}
$$

The full zero classification is

$$
\boxed{
\gamma_a<0\ \text{unless }h=m,\ a=m-1,\ j=1;
\qquad \gamma_{m-1}=0\ \text{at that canonical endpoint}.
}
\tag{5}
$$

Thus every interior vector coefficient is nonzero with the same sign as the two noncanonical extremal coefficients. No scalar Gram vanishes, including the canonical endpoint. The ratio is also exact:

$$
\boxed{
\frac{\gamma_a}{\Gamma_a}
=\frac{\mathcal B F(m+2)}
{4J(m+2)(\mathcal B-D\mathcal A)}.
}
\tag{6}
$$

The partial sum in (3) and (6) has only positive terms. The vector coefficient (4) requires only one boundary coupling weight and no remaining sum.

## The two adjacent angular weights

Let $d=|h-j|$ and $p=h+j+1$. In the total-magnetic-weight-zero space of $R_h\otimes R_j$, use the coupled basis $|\ell,0\rangle$. The operator $J_{A,z}$ has zero diagonal there, and phases can be fixed so that its adjacent entries are

$$
\boxed{
b_\ell
=\langle\ell+1,0|J_{A,z}|\ell,0\rangle
=\frac12\sqrt{
\frac{[(\ell+1)^2-d^2][p^2-(\ell+1)^2]}
{(2\ell+1)(2\ell+3)}}.
}
\tag{7}
$$

The formula follows from the rank-one selection rule and the vector Casimir identity, with the two triangle boundaries fixed by $b_{d-1}=b_{h+j}=0$. It is the unequal-spin counterpart of the retained dual Jacobi coefficient. In particular $b_\ell^2=F(\ell+1)/[4(2\ell+1)(2\ell+3)]$.

Write

$$
f_\ell=\langle h,0;j,0\mid\ell,0\rangle,
\qquad
g_\ell=\langle h,1;j,-1\mid\ell,0\rangle.
$$

The product vector $|h,0\rangle\otimes|j,0\rangle$ has $J_{A,z}$ eigenvalue zero. Consequently

$$
b_\ell f_{\ell+1}+b_{\ell-1}f_{\ell-1}=0.
\tag{8}
$$

Its nonzero coordinates have electric parity $h+j+\ell$ even. At a neighboring odd coordinate, (8) proves the exact electric-weight ratio

$$
\boxed{
\frac{A_{\ell+2}}{A_\ell}
=\frac{(2\ell+5)F(\ell+1)}{(2\ell+1)F(\ell+2)}.
}
\tag{9}
$$

All weights in the indicated interior electric range are nonzero; alternatively this is immediate from their zero-index factorial formula.

The relation to the odd magnetic weight follows by acting once with total Casimir and then with $J_{A,z}$. On the product vector, the off-diagonal part of total Casimir gives
$\sqrt{HJ}(|1,-1\rangle+|-1,1\rangle)$.
Acting with $J_{A,z}$ changes the plus sign to a minus. At magnetic parity, the two reversed coordinates have opposite signs, so

$$
2\sqrt{HJ}\,g_\ell
=b_\ell(\ell+1)(\ell+2)f_{\ell+1}
+b_{\ell-1}(\ell-1)\ell f_{\ell-1}.
$$

Use (8) to subtract the two Casimir eigenvalues. This gives

$$
\sqrt{HJ}\,g_\ell=(2\ell+1)b_\ell f_{\ell+1}
=-(2\ell+1)b_{\ell-1}f_{\ell-1}.
\tag{10}
$$

In the normalization of the previous note, $A_\ell=(2h+1)f_\ell^2$ and $B_\ell=(2h+1)HJg_\ell^2$. Squaring (10) therefore proves

$$
\boxed{
B_{\ell+1}
=\frac{(2\ell+3)F(\ell+1)}{4(2\ell+1)}A_\ell
}
\tag{11}
$$

for every electric $\ell$. This identifies the magnetic contribution with the preceding electric weight while preserving its original negative Frobenius sign.

## Exact paired summand

The retained harmonic formula has electric body spins

$$
\ell=d,d+2,\ldots,m-1
$$

and magnetic body spins $\ell+1$ paired with them. Put $L=\ell(\ell+1)$ and $L^+=(\ell+1)(\ell+2)$. After (11), the electric and magnetic weights, divided by the common positive $C_a^2/\kappa_m$, are $A_\ell e_\ell$ and $A_\ell b_\ell^{\rm F}$, where

$$
\begin{aligned}
e_\ell&=\frac{(K-L)(KL-A^2)}{(m+2)L},\\
b_\ell^{\rm F}&=-\frac{(m+1)(2\ell+3)F(\ell+1)}
{(2\ell+1)(\ell+1)(\ell+2)}.
\end{aligned}
\tag{12}
$$

The superscript distinguishes the signed magnetic coefficient from the positive Jacobi entry in (7). When $\ell=0$, necessarily $h=j$ and $A=0$; the electric term in (12) has the retained removable value $K^2/(m+2)$.

Thus the complete scalar and vector sums are

$$
\begin{aligned}
\frac{\kappa_m}{C_a^2}\Gamma_a
&=\sum_\ell A_\ell(e_\ell+b_\ell^{\rm F}),\\
\frac{2J\kappa_m}{C_a^2}\gamma_a
&=\sum_\ell A_\ell
\left[(S-L)e_\ell+(S-L^+)b_\ell^{\rm F}\right].
\end{aligned}
\tag{13}
$$

No individual paired vector summand is assumed to have a sign. The exact telescope below is what controls the full vector sum.

## Two rational flux identities

For a rational function $R$, define

$$
q_R(\ell)=\frac{A_\ell F(\ell+1)}{2\ell+1}R(\ell+1).
$$

Equation (9) gives

$$
\boxed{
q_R(\ell)-q_R(\ell-2)
=\frac{A_\ell}{2\ell+1}
\left[F(\ell+1)R(\ell+1)-F(\ell)R(\ell-1)\right].
}
\tag{14}
$$

Use the two explicitly specified functions

$$
\boxed{
R_0(x)=-\frac{m+1}{x+1},
\qquad
R_1(x)=(m+1)\left(x+2-\frac S{x+1}\right)+\frac D2.
}
\tag{15}
$$

Direct substitution of (1), (12), and (15) proves the rational identities

$$
\boxed{
A_\ell(e_\ell+b_\ell^{\rm F})
=q_{R_0}(\ell)-q_{R_0}(\ell-2)+DA_\ell,
}
\tag{16}
$$

$$
\boxed{
A_\ell\left[(S-L)e_\ell+(S-L^+)b_\ell^{\rm F}\right]
=q_{R_1}(\ell)-q_{R_1}(\ell-2).
}
\tag{17}
$$

For an algebraic verification, cancel the common $A_\ell$, substitute $x=\ell+1$, and multiply by $(m+2)x(x-1)(x+1)(2x-1)$. Both identities reduce to equality of polynomials using $K=(m+1)(m+2)$ and $(m+2)D=A^2-2SK+K^2$. Thus (16)–(17) hold for arbitrary symbolic labels wherever the denominators are nonzero, and extend to the removable endpoint just specified. They are not fitted to a table of parameter values.

At the lower triangle boundary $d>0$, the lower flux is zero because $F(d)=0$ and $R_i(d-1)$ is finite. If $d=0$, then $A=0$ and $F(x)=x^2(2S+1-x^2)$. The product $F(x)R_i(x-1)$ tends to zero for either function in (15), despite its removable $1/x$ factor. This proves the same zero lower flux without discarding a boundary term.

At the upper electric index $m-1$,

$$
R_0(m)=-1,
\qquad
R_1(m)=K-S+\frac D2=-\frac{F(m+2)}{2(m+2)}.
\tag{18}
$$

Summing (16)–(17), using their actual lower boundaries and (18), gives exactly (3) and (4).

## Uniform sign and the only zero

The physical parameter range gives

$$
|h-j|\le m-1,\qquad h+j\ge m+1,\qquad j\ge1.
$$

Therefore $F(m)>0$ and $F(m+2)\ge0$. The latter vanishes precisely when $h+j+1=m+2$, since $|h-j|<m+2$. Because $h\ge m$ and $j\ge1$, equality forces $h=m,j=1$, and the parameter formula then forces $a=m-1$. This proves the sign and complete zero statement (5).

To prove the strict sign in (3), it remains to check $D<0$. The elementary angular-momentum triangle inequalities imply

$$
|\sqrt H-\sqrt J|\le\sqrt{d(d+1)}
\le\sqrt{m(m-1)}<\sqrt K.
$$

For example, if $h=j+d$, the first inequality follows by squaring
$\sqrt{h(h+1)}\le\sqrt{j(j+1)}+\sqrt{d(d+1)}$;
the required cross inequality is $jd\le\sqrt{j(j+1)d(d+1)}$.
At the other end,

$$
\sqrt H+\sqrt J>\sqrt{(h+j)(h+j+1)}\ge\sqrt K,
$$

where the first inequality is strict since $h,j>0$. Thus

$$
(\sqrt H-\sqrt J)^2<K<(\sqrt H+\sqrt J)^2,
$$

and hence

$$
(m+2)D
=[K-(\sqrt H-\sqrt J)^2]
[K-(\sqrt H+\sqrt J)^2]<0.
$$

The boundary weight $\mathcal B$ and the partial sum $\mathcal A$ in (2) are both positive. Equation (3) is therefore strictly negative for every one-site constituent.

## Consequence for the remaining normal

The actual one-site scalar Gram is nondegenerate on the full label-two next kernel. With the fixed real spherical parameter form, all of its scalar blocks are negative. The vector compression has strictly negative coefficients on every parameter spin except the canonical $R_1$ at $h=m$, where it is identically zero. Rank-one selection already removes the off-diagonal parameter-spin blocks.

These statements close the label-two one-site scalar calculation. They do not make the whole compound normal definite: its diagonal ambient entries still contain

$$
\frac{\gamma_a}{2}
[T(T+1)+j_a(j_a+1)-h(h+1)],
$$

and the actual kernel is a correlated subspace selected by the crossed image condition and its antisymmetric critical lift. Restriction of that signed diagonal form, inter-root spin-two couplings, and the other positive body labels remain part of the full research objective.
