# Linear endomorphism and rank-three saturation

Date: 2026-10-27. Author: Lacia research team.

Status: a complete description of degree-one endomorphisms of the actual full principal kernel, their self-adjointness, and an unconditional rank-three exclusion for linear saturation, awaiting independent review. The same wedge argument gives a determinant-degree bound using actual linear sections and quadratic image generators. No Gram nondegeneracy hypothesis is needed for these exclusions.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank calculation, or independent recheck of an unchanged theorem is used.

## Full principal kernel

Let $q\ge5$ be odd, $\dim R=n=3q-2$, $E=\Lambda R$, $S=\operatorname{Sym}(R^*)$, and $x\in S_1\otimes R$ the universal vector. Fix a balanced coefficient $\gamma\in E_q$, with

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1},
\qquad Q=E/(\gamma),\qquad e=2q-2.
$$

Write $A=H_\gamma^q$ and retain the full polynomial kernel

$$
\mathscr K=\ker\bigl[S\otimes A\xrightarrow{x}S(1)\otimes H_\gamma^{q+1}\bigr].
$$

Its complete minimal resolution is $2$-linear, with

$$
F_i=S(-i-2)\otimes Q^{e-i},\qquad 0\le i\le e,
\qquad
\mathscr K_2\cong Q^e,
\qquad \mathscr K_0=\mathscr K_1=0.
\tag{1}
$$

The differentials are actual multiplication by $x$. These facts are the [complete principal resolution](balanced-kernel-resolution-and-jet-quotient.md#complete-linear-resolution); its proof uses only the balanced injections and applies here at $q=5$ as well. In particular the scalar quadratic generator is retained.

Use the canonical literal model

$$
\boxed{
\mathscr K_d
\cong\{a\in S_d\otimes E_q:\gamma a=0,\ xa=0\}.
}
\tag{2}
$$

Indeed, a cohomological kernel representative has $xa=\gamma p$ for a polynomial vector $p$. The lower principal injection gives $xp=0$, so $p=x\lambda$ for a scalar polynomial $\lambda$. Replacing $a$ by $a+\gamma\lambda$ makes it literally killed by $x$. This representative is unique, because $x\gamma\lambda=0$ forces $\lambda=0$. This is the [full self-dual literal model](actual-first-strand-and-principal-gamma-kernel-20261027.md#actual-column-parameter), not a quotient discarding the scalar direction.

For $u\in Q^e$, the generator is

$$
\kappa_u(x)=x\Gamma^{-1}(xu).
\tag{3}
$$

The notation $\kappa$ will also denote its $S$-linear extension to polynomial parameters.

## Every degree-one endomorphism

For $c\in E_{q-1}$ define, on (2),

$$
\boxed{
T_c(a)=x\Gamma^{-1}(ca).
}
\tag{4}
$$

This is an $S$-linear map $\mathscr K\to\mathscr K(1)$. Its output is killed by $x$, and

$$
\gamma T_c(a)=-xca=-cxa=0,
$$

because $q-1$ is even. Thus (4) really takes values in the literal principal kernel.

**Theorem.** The map in (4) is a canonical linear isomorphism

$$
\boxed{
E_{q-1}\xrightarrow{\sim}
\operatorname{Hom}^0_S(\mathscr K,\mathscr K(1)),
\qquad c\longmapsto T_c.
}
\tag{5}
$$

Here is the exhaustion argument. Write $d$ for the ordinary polynomial Koszul differential on $\Lambda^iR^*\otimes\mathscr K_j$. View such a tensor as a map $E_i\to\mathscr K_j$, so $d$ is precomposition with $x$. Contraction by $\gamma$ is precomposition with multiplication by $\gamma$ and anticommutes with $d$.

The first presentation in (1) identifies a degree-one endomorphism with a tensor

$$
z\in\Lambda^eR^*\otimes\mathscr K_3,
\qquad dz=0,\qquad\gamma z=0.
\tag{6}
$$

The last equation makes the generator map descend from $E_e$ to $Q^e$, and the Koszul equation makes it kill the actual linear relations.

The $2$-linear resolution gives

$$
\operatorname{Tor}^S_e(\mathscr K,\mathbb C)_{e+3}=0.
$$

Hence $z=dY$ for a tensor $Y\in\Lambda^{e+1}R^*\otimes\mathscr K_2$. This lift is unique: the cycle space in that position is zero, since $e+1$ exceeds the projective dimension and there are no incoming tensors with coefficients in $\mathscr K_1$.

Now $\gamma z=0$ is equivalent to $d(\gamma Y)=0$. Balancedness makes

$$
\gamma:\Lambda^{2q-1}R^*\xrightarrow{\sim}\Lambda^{q-1}R^*
$$

an isomorphism, dual to $\Gamma$. Therefore (6) is canonically identified with the entire linear-strand cycle space

$$
\begin{aligned}
Z_{q-1}(\mathscr K)_2
&=\ker\bigl[d:\Lambda^{q-1}R^*\otimes\mathscr K_2
\to\Lambda^{q-2}R^*\otimes\mathscr K_3\bigr]\\
&\cong\operatorname{Tor}^S_{q-1}(\mathscr K,\mathbb C)_{q+1}
\cong Q^{q-1}=E_{q-1}.
\end{aligned}
\tag{7}
$$

The absence of incoming boundaries again uses $\mathscr K_1=0$.

To identify the operator attached to $c$, its standard cycle in (7) evaluates $w\in E_{q-1}$ as $\kappa_{wc}$. Define

$$
Y_c(v)=\kappa_{c\Gamma^{-1}(v)}
\qquad(v\in E_{2q-1}).
$$

Then $(\gamma Y_c)(w)=\kappa_{cw}$, exactly that standard cycle. For $u\in E_e$,

$$
\begin{aligned}
(dY_c)(u)
&=Y_c(xu)
=\kappa_{c\Gamma^{-1}(xu)}\\
&=x\Gamma^{-1}\bigl(xc\Gamma^{-1}(xu)\bigr)
=T_c(\kappa_u).
\end{aligned}
\tag{8}
$$

This proves both the explicit formula and the bijection in (5).

As a scalar check, for $\varphi\in R^*$, Cartan's identity on a literal section satisfying $\gamma a=xa=0$ gives

$$
\boxed{T_{\iota_\varphi\gamma}(a)=\varphi(x)a.}
\tag{9}
$$

Thus ordinary multiplication by a linear polynomial occurs inside (5) with its expected actual coefficient.

## Self-adjointness and the skew gap

The principal kernel has its canonical symmetric pairing with values in $S(-2)$, equivalently the [orthogonal bundle structure](balanced-kernel-orthogonal-line-geometry.md#orthogonal-description) on $\mathscr K(1)$. On a fiber, write literal sections as $a=xv$ and $a'=xw$, with $v,w$ of exterior degree $q-1$. The pairing is induced by

$$
g_\gamma(v,w)=\operatorname{top}(\gamma vw).
$$

For $T_c(a)=xv'$ one can take $v'=\Gamma^{-1}(cxv)$. Therefore

$$
g_\gamma(v',w)
=\operatorname{top}(cxvw)
=g_\gamma(v,\Gamma^{-1}(cxw)),
\tag{10}
$$

using the even degrees of $c,v,w$. This proves that every $T_c$ is self-adjoint. The fiber identity gives the corresponding identity of polynomial module maps.

Negative-degree endomorphisms vanish because $\mathscr K$ is generated in degree two and has no part below degree two. Degree-zero endomorphisms are scalar by [principal simplicity](actual-principal-simplicity-and-forced-gram-divisor-20261027.md#simplicity-forbids-a-constant-determinant). Combining these facts with (5)--(10), over characteristic zero, gives

$$
\boxed{
\{T:\mathscr K\to\mathscr K(s):T\text{ is skew-adjoint}\}=0
\qquad(s\le1).
}
\tag{11}
$$

## Rank-three linear saturation vanishes

For one actual nonzero $b\in H_\gamma^{q+1}$ put

$$
\widehat B=bA,\qquad r=\dim\widehat B,\qquad
P=b\mathscr K,\qquad N=P_K\cap(S\otimes\widehat B),
\qquad K=\operatorname{Frac}(S).
$$

Write $h=\operatorname{rank}N$, $\det N=S(-a)$, and let $\beta:\mathscr K\to N$ be the actual multiplication map. The [actual Plücker bound](actual-principal-simplicity-and-forced-gram-divisor-20261027.md#a-linear-plucker-image-is-too-small) gives $a\ge2$ when $r>h+1$.

Assume $h=3$ and take a hypothetical nonzero $z\in N_1$. The determinant pairing defines an alternating map

$$
\chi_z:N\longrightarrow N^*(1-a),
\qquad \chi_z(u)(v)=\det(z,u,v).
\tag{12}
$$

Pulling (12) back by $\beta$ and applying principal self-duality gives a skew-adjoint degree-$(3-a)$ endomorphism

$$
\mathscr K\xrightarrow{\beta}N
\xrightarrow{\chi_z}N^*(1-a)
\xrightarrow{\beta^*(1-a)}\mathscr K^*(1-a)
\xrightarrow{\alpha(1-a)}\mathscr K(3-a).
\tag{13}
$$

If $r>4$, then $a\ge2$, so (11) makes (13) zero. But $\beta_K$ is surjective, and on the three-dimensional space $N_K$ a nonzero $z$ gives a nonzero alternating form $\det(z,-,-)$. Its pullback cannot be zero. This contradiction proves

$$
\boxed{\operatorname{rank}N=3,\quad r>4\quad\Longrightarrow\quad N_1=0.}
\tag{14}
$$

The proof does not use Gram nondegeneracy, a discriminant calculation, or local freeness of $N$ at every prime. The determinant map is defined through the reflexive determinant, and its nonvanishing is checked over $K$.

## The same wedge bound in higher rank

Suppose $h\ge3$ and that $N_1$ contains $j$ sections independent over $K$, where $1\le j\le h-2$. Since the actual quadratic generators $P_2$ span $N_K$, extend them by $h-2-j$ actual quadratic sections to obtain a nonzero wedge

$$
w\in\Lambda^{h-2}N,
\qquad \deg w=j+2(h-2-j)=2h-4-j.
$$

The alternating pairing $\det(w,-,-)$ pulls back to a nonzero skew-adjoint endomorphism of $\mathscr K$ of degree

$$
2h-2-j-a.
$$

Equation (11) forces that degree to be at least two. Consequently

$$
\boxed{
j\text{ independent actual linear sections},\quad1\le j\le h-2
\quad\Longrightarrow\quad a\le2h-j-4.
}
\tag{15}
$$

This bound also requires no Gram hypothesis. In the nondegenerate Gram branch, a quadratic discriminant means $a=h-1$. Taking $j=h-2$ in (15) then gives the specific restriction

$$
\boxed{
\deg\Delta_b=2
\quad\Longrightarrow\quad
\operatorname{rank}_K(SN_1)_K\le h-3.
}
\tag{16}
$$

For the target interval $q(q-3)+1\le r\le q^2-9$, one has $r>4$. Together with the [rank-two exclusion](actual-linear-saturation-and-gram-residue-20261027.md#quantitative-range-and-a-rank-two-endpoint) and the impossibility of rank one, (14) shows that a nonzero $N_1$ requires $h\ge4$. These results remove a further actual saturation alternative; they do not exclude higher-rank residues, establish the projected $9\rho$ bound, or give a new RC range.
