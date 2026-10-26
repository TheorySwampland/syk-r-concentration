# Primitive Hodge raw infinity reduction

Date: 2026-10-27. Author: Lacia research team.

Status: generic raw linear infinity compatibility, modulo the fixed vector-Koszul family, is supported only at total rotation weights $\pm1,\pm3$ inside the full primitive Hodge-zero even family. A primitive paired witness also gives an explicit global dimension bound for this quotient. The proof lifts the actual four coefficient blocks of the existing three-image argument to globally primitive coefficients. The odd-coefficient endpoint calculation identifies a limitation of one separate coefficient-rank argument.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The accepted [Gaussian symbol table](20261027-hodge-linear-symbol-gram-table.md) is used without re-review.

## Fixed raw source

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\qquad L=\sum_i z_i,
\qquad D=L^s.
$$

Let $J$ denote the simultaneous compact rotation, and write $W=X\oplus Y$ for its eigenvalues $+i,-i$. Put

$$
B=\Lambda^{2s}W/\mathbb CD,\qquad
P=P_L^{2s+4}W,\qquad
\mathcal A=P^{s+1,s+1}\subset P_L^{2s+2}W.
$$

For the actual primitive multiplication map

$$
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod{L^s},
$$

the raw linear infinity map is

$$
\boxed{
\mathscr R_\alpha:W^*\otimes B\longrightarrow
\operatorname{Sym}^3W^*\otimes\Lambda^{4s+6}W,
\qquad
u_1\longmapsto\bigl[v\mapsto\alpha\rho_vC_\alpha(u_1(v))\bigr].
}
\tag{1}
$$

Its entries are quadratic polynomials in the same actual $\alpha$. No strong primitive-symbol condition is substituted for (1).

The two extreme total rotation-weight source spaces are fixed independently of $\alpha$:

$$
\mathcal U_+=\operatorname{Hom}(Y,\Lambda^{2s}X)
\simeq X\otimes\Lambda^{2s}X,
\qquad
\mathcal U_-=\operatorname{Hom}(X,\Lambda^{2s}Y).
\tag{2}
$$

Their total weights are $2s+1$ and $-(2s+1)$. The scalar quotient does not affect either space.

**Theorem.** For every $s\ge1$, a nonempty real Zariski-open subset of $\mathcal A$ satisfies

$$
\boxed{
\ker\mathscr R_\alpha\cap\mathcal U_+
=\ker\mathscr R_\alpha\cap\mathcal U_-=0.
}
\tag{3}
$$

The witness proving this nonemptiness is real primitive paired. Thus (3) lies in the same irreducible Hodge coefficient space as the forced-branch and strong-symbol results, and its open may be intersected with their established nonempty opens. The theorem does not identify those other results with a diagonal-family witness.

## Primitive paired witness space

Use the subspace

$$
\mathcal A_{\rm pair}
=\ker\bigl[\Lambda:(T_{[n]})_{s+1}\to(T_{[n]})_s\bigr]
\subset\mathcal A,
\qquad
T_I=\mathbb C[z_i:i\in I]/(z_i^2).
$$

The [harmonic extension theorem](20261027-primitive-paired-constant-witness.md#harmonic-extension) proves that generic coefficients in this actual subspace make $C_\alpha$ injective on every nonzero singleton source sector. All of these rank opens have real points.

For real paired $\alpha$ in that open, the [one-pair test](20261027-diagonal-linear-infinity-intersection.md#one-pair-test) applies to the raw equation itself. It removes every $\operatorname{Sym}^2\langle e_i,f_i\rangle$ factor from the raw linear kernel. Every remaining irreducible type under

$$
G=\prod_i\operatorname{SL}(\langle e_i,f_i\rangle)
$$

is therefore

$$
V_I=\bigotimes_{i\in I}\langle e_i,f_i\rangle,
\qquad |I|\text{ odd},\quad |I|\le2s+1.
\tag{4}
$$

The missing step is to eliminate the top type $|I|=2s+1$ while retaining global primitivity of $\alpha$. The construction below supplies this step inside $\mathcal A_{\rm pair}$.

## Harmonic edge construction

Fix an odd singleton set $I$ with $|I|=2s+1$, and put $U=I^c$, so $|U|=s+2$. At this top type, the raw multiplicity has only inside coefficients, one scalar for each $i\in I$; there are no outside coefficients and no vector-Koszul contribution.

Write the restrictions of a diagonal coefficient as

$$
\alpha|_{U\cup\{i\}}=\alpha_0+z_i\alpha_i.
$$

When $\alpha_0=0$, the common primitive output space and coefficient projection are

$$
\mathcal H_U=\ker\bigl[\Lambda_U^2:(T_U)_2\to(T_U)_0\bigr],
\qquad
\varphi:(T_U)_s\longrightarrow\mathcal H_U,
\qquad \ker\varphi=\mathbb CL_U^s.
\tag{5}
$$

This is the map from the [top-type calculation](20261027-diagonal-linear-infinity-intersection.md#highest-odd-type), after renaming the extra pair. It is surjective, with

$$
\dim\mathcal H_U=\binom{s+2}{2}-1=\frac{s(s+3)}2\ge2.
$$

The actual one-dimensional inside map at $i$ sends its scalar source to $\varphi(\alpha_i)$. The real mixed-cube argument forces every one of these inside primitive images to have the same value. Therefore it suffices that all these vectors be nonzero and that two of their lines be distinct.

For distinct $i,j\in I$, choose an $s$-subset $H\subset U$ and distinct auxiliary indices $j_u\in I\setminus\{i,j\}$, one for each $u\in H$. Such indices exist because $2s-1\ge s$. Define

$$
\boxed{
\Gamma_{i,j;H}
=(z_i-z_j)\prod_{u\in H}(z_u-z_{j_u}).
}
\tag{6}
$$

All difference factors have disjoint variable supports. Their total Boolean lowering is zero, so (6) is a global primitive paired coefficient of degree $s+1$. Its restriction to $U$ is zero. Its only nonzero coefficients involving precisely one variable from $I$ are

$$
(\Gamma_{i,j;H})_i=z_H,\qquad
(\Gamma_{i,j;H})_j=-z_H.
\tag{7}
$$

Any choice of an auxiliary variable produces at least two variables from $I$ and consequently does not alter (7).

Choose two $s$-subsets $H_1,H_2\subset U$ whose images $h_1=\varphi(z_{H_1})$, $h_2=\varphi(z_{H_2})$ are linearly independent. They exist because the monomials span $(T_U)_s$ and (5) is surjective onto a space of dimension at least two. Fix a reference index $j_0\in I$, and use one edge (6) for every $i\in I\setminus\{j_0\}$. Assign $H_i=H_2$ at one of these indices and $H_i=H_1$ at all the others. Set

$$
\boxed{
\alpha^{(I)}=\sum_{i\in I\setminus\{j_0\}}
\Gamma_{i,j_0;H_i}\in\mathcal A_{\rm pair}.
}
\tag{8}
$$

Every edge may choose its own auxiliary indices. Equations (7)--(8) give

$$
\varphi(\alpha_i^{(I)})\in\{h_1,h_2\}
\quad(i\ne j_0),\qquad
\varphi(\alpha_{j_0}^{(I)})
=-(|I|-2)h_1-h_2.
\tag{9}
$$

Every vector in (9) is nonzero, and two are linearly independent. Using all reference edges matters: a sum of only two edges would leave zero inside maps at the other indices and would not be an injection witness.

The actual mixed-cube equality now puts the common primitive value in the intersection of two distinct lines, so that value is zero. Every inside scalar is then zero because its one-dimensional map in (9) is nonzero. Thus $\alpha^{(I)}$ kills the entire raw multiplicity of $V_I$.

## Fixed-source promotion

For each fixed top set $I$, injection on its raw multiplicity is a rank-open condition in the actual linear coefficient space $\mathcal A_{\rm pair}$. It is nonempty by (8). Intersect these finitely many opens over all top sets $I$, and intersect with the nonzero-singleton injection open used for the one-pair test. The coefficient space is irreducible, all conditions are defined over the reals, and all are nonempty, so this intersection has a real point.

At such a coefficient, every surviving raw type has $|I|\le2s-1$ in (4). The total rotation weights of $V_I$ lie between $-|I|$ and $|I|$. Hence the raw kernel has no total weight $\pm(2s+1)$, proving (3) at one actual primitive paired coefficient.

Finally, restrict the fixed-source polynomial map (1) to $\mathcal U_+\oplus\mathcal U_-$ and allow $\alpha$ to range over the full $\mathcal A=P^{s+1,s+1}$. The witness gives a nonzero maximal minor. Its nonvanishing proves (3) on a nonempty open of this same full Hodge family. This is an ordinary fixed-source rank argument; it makes no assertion about continuing a moving kernel or preserving diagonal representation types after leaving the paired subspace.

## Odd-coefficient endpoint assessment

There is also an exact description of the proposed pure-$Y$ odd-coefficient detector. At total weight $2s+1$, the primitive family has only a $Y$-input component,

$$
P_Y\in X\otimes P^{2s+2,2},\qquad
q_Y(y)=\rho_yP_Y(y)\in
\operatorname{Sym}^3X\otimes P^{2s+1,3}.
\tag{10}
$$

The source decomposes into the two adjacent primitive representations

$$
P^{2s+3,2},\qquad P^{2s+2,1},
$$

and the pure $Y$-slot hook $\mathcal H_Y$ from the Gaussian table. The first representation is absent at $s=1$. The map (10) kills both adjacent primitive representations: they are respectively the restrictions of $\iota_vh$ and $\pi_k(vg)$, each of which has $\rho_yP_Y(y)=0$. It is nonzero on the hook. Indeed, take

$$
P_Y(y)=y_1\,x_Iy_J,
\qquad |I|=2s+2,\quad 1\in I,\quad |J|=2,
\quad I\cap J=\varnothing,
\tag{11}
$$

where $y_1$ in front denotes the parameter coordinate. This is a highest vector of the hook, and evaluation of its cubic symbol at the basis vector $y_1$ is nonzero. Irreducibility therefore proves

$$
\boxed{
\ker q_Y=P^{2s+3,2}\oplus P^{2s+2,1},
\qquad q_Y|_{\mathcal H_Y}\text{ is injective}.
}
\tag{12}
$$

For comparison, the Gaussian form on the two adjacent primitive summands of this single $Y$-input slot is negative, with normalized values $-2$ and $-(s+2)$, respectively. Thus a valid same-family argument forcing $q_Y=0$ would eliminate an actual raw solution at this weight. The theorem above achieves the extreme raw elimination by a different, even-coefficient witness.

Let $\beta_+\in P^{s+2,s+1}$ be one primitive odd coefficient. Its product with (10) has exterior bidegree $(n,s+4)$ and satisfies

$$
y\wedge\bigl(\beta_+q_Y(y)\bigr)=0.
$$

Using $\det X\otimes\Lambda^{s+4}Y\simeq\Lambda^{2s-1}X$, the output therefore lies in the polynomial Koszul kernel

$$
\boxed{
\ker\left[
\iota_y:\operatorname{Sym}^3X\otimes\Lambda^{2s-1}X
\longrightarrow\operatorname{Sym}^4X\otimes\Lambda^{2s-2}X
\right]
\simeq\mathbb S_{(3,1^{2s-1})}X.
}
\tag{13}
$$

The other Pieri summand, $\mathbb S_{(4,1^{2s-2})}X$, is absent. This follows from polynomial Koszul exactness, or from the two-summand Pieri decomposition and nonvanishing of contraction on the latter highest vector.

The highest vector (11) also gives a uniform limitation on a minimum-rank incidence strategy. In order for a monomial of $\beta_+$ to contribute to $\beta_+q_Y$, its $X$-support must be $I^c\cup\{j\}$ for some $j\in I$, and its $Y$-support must avoid the two fixed indices in $J$. Consequently

$$
\operatorname{rank}\bigl[\beta_+\mapsto\beta_+q_Y\bigr]
\le(2s+2)\binom{3s+1}{s+1}.
\tag{14}
$$

Primitivity can only reduce this upper bound. The full actual extreme source has dimension

$$
\dim\mathcal U_+=(3s+3)\binom{3s+3}{2s},
$$

and the ratio of (14) to this source dimension is

$$
\boxed{
\frac{2(s+2)(s+3)}{9(s+1)(3s+2)}<1
\qquad(s\ge1).
}
\tag{15}
$$

After clearing denominators, the difference is $25s^2+35s+6>0$. Thus a coefficient-rank lower bound valid uniformly on the whole ambient positive hook cannot by itself absorb the entire actual source dimension through the crude projective-source estimate. This does not obstruct a refined incidence that retains the actual $\alpha$-image and its low-rank strata. It also does not contradict the even-coefficient witness (8).

## Primitive completion of four coefficient blocks

The same coefficient family also supports the complete [three-image infinity argument](20261027-three-image-linear-infinity-intersection.md). This requires realizing four specified coefficient blocks while retaining global primitivity; a harmonic extension supplies precisely the required freedom.

Fix an odd singleton set $I$ and write

$$
|I|=2a+1,\qquad j=s-a\ge1,\qquad a\ge2,\qquad
U=I^c,\qquad m=|U|=s+2j+2,\qquad r=|I|=2a+1.
\tag{16}
$$

Choose three distinct indices $i_1,i_2,i_3\in I$. The coefficient spaces used in the three-image theorem are

$$
\begin{aligned}
\mathcal E_0&=
L_U^a\mathcal P_{j+1}(T_U)
\oplus L_U^{a-1}\mathcal P_{j+2}(T_U)
\subset (T_U)_{s+1},\\
\mathcal E_1&=
L_U^{a-1}\mathcal P_{j+1}(T_U)
\oplus L_U^{a-2}\mathcal P_{j+2}(T_U)
\subset (T_U)_s.
\end{aligned}
\tag{17}
$$

For a paired coefficient, let $\alpha_0$ be its restriction to $U$, and let $\alpha_i$ be the coefficient of $z_i$ in its restriction to $U\cup\{i\}$.

**Primitive completion lemma.** Every tuple

$$
(\eta_0,\eta_1,\eta_2,\eta_3)\in
\mathcal E_0\oplus\mathcal E_1^{\oplus3}
$$

is realized by one globally primitive paired coefficient:

$$
\boxed{
\alpha\in\mathcal A_{\rm pair},\qquad
\alpha_0=\eta_0,\qquad
\alpha_{i_\nu}=\eta_\nu\quad(\nu=1,2,3).
}
\tag{18}
$$

The completion may have higher $I$-degree terms. Those terms do not enter the four restrictions in (18).

To prove this, let $h\in\mathcal P_d(T_U)$, let $g\in\mathcal P_e(T_I)$, and suppose

$$
t=s+1-d-e,\qquad
0\le t\le\min(m-2d,r-2e).
$$

There is an explicit primitive extension

$$
\begin{aligned}
\mathcal H(h,g)
&=\sum_{\ell=0}^t c_\ell
L_U^{t-\ell}h\,L_I^\ell g,\qquad c_0=1,\\
c_{\ell+1}
&=-c_\ell
\frac{(t-\ell)(m-2d-t+\ell+1)}
{(\ell+1)(r-2e-\ell)}.
\end{aligned}
\tag{19}
$$

The standard Boolean Lefschetz formula

$$
\Lambda_U L_U^b h=b(m-2d-b+1)L_U^{b-1}h
$$

and its counterpart on $I$ show that adjacent terms in (19) cancel under $\Lambda_U+\Lambda_I$. The string bounds make every denominator nonzero and every leading term legitimate.

First set $e=0$, $g=1$, and take $d=j+1$ or $j+2$. Then $t=a$ or $a-1$, respectively. Formula (19) has

$$
\alpha_0=L_U^t h,\qquad
\alpha_i=-\frac{t(m-2d-t+1)}r\,L_U^{t-1}h
\quad(i\in I).
\tag{20}
$$

Thus these extensions realize every desired $\eta_0$ in (17), with a known common correction to its first restrictions.

Next set $e=1$, take

$$
g=\sum_{i\in I}b_i z_i,\qquad \sum_{i\in I}b_i=0,
$$

and keep the same two choices of $d$. Now $t=a-1$ or $a-2$. The constant restriction is zero, and the first restrictions are exactly

$$
\alpha_0=0,\qquad \alpha_i=b_iL_U^t h.
\tag{21}
$$

The three numbers $b_{i_1},b_{i_2},b_{i_3}$ can be assigned arbitrarily: use one unselected index of $I$ to balance their sum. Such an index exists since $r\ge5$. Applying (21) independently to a basis of each of the two harmonic spaces corrects the first restrictions from (20) to any prescribed tuple.

For completeness, all the required string bounds hold. At $d=j+1$, the neutral string length is $m-2d=s$ and the largest extension power is $a\le s$. At $d=j+2$, it is $s-2$, and the largest power is $a-1\le s-2$ because $j\ge1$. The $I$ string lengths are $r=2a+1$ for $e=0$ and $r-2=2a-1$ for $e=1$, exceeding their respective extension powers. This proves (18) without imposing any additional relation on the four specified blocks.

## Three actual primitive images

Use the notation of the cited three-image theorem,

$$
Q=\frac{(T_U)_{s+j}}{L_U^s(T_U)_j},
\qquad
M_U=(L_U^s:(T_U)_{j+1}\longrightarrow(T_U)_{s+j+1})^{-1}.
$$

After identifying the extra pair in each of the three restrictions, the actual image map has the form

$$
x+z_{i_\nu}w\longmapsto
\left[
\alpha_{i_\nu}x
-sL_U^{s-1}M_U(\alpha_0x)+\alpha_0w
\right]\in Q.
\tag{22}
$$

The previous theorem proves generic injection of its three-image comparison map by using coefficients $\eta_0\in\mathcal E_0$, $\eta_\nu\in\mathcal E_1$, then deforming $\alpha_0=t\eta_0$, $\alpha_{i_\nu}=\eta_\nu$. Its source rescaling and limiting injective map use only these four blocks. The completion lemma realizes that entire coefficient family inside $\mathcal A_{\rm pair}$, including every value of the deformation parameter $t$. Therefore the same nonzero maximal minor proves the same three-image conclusion inside the globally primitive paired coefficient family.

Intersect with the already established nonzero-singleton injection open in $\mathcal A_{\rm pair}$. The actual raw multiplicity injection into the common-image intersection then gives

$$
\boxed{
\mathcal I_{\alpha,I}=\kappa(T_U)_{j-1},
\qquad
\kappa(w)(v)=v\,e_Iw,
\qquad |I|\ge5.
}
\tag{23}
$$

Here $e_I$ denotes a chosen highest vector in $V_I$; its full $G$-orbit gives the corresponding statement for the whole isotypic component. The case $j=0$ is the harmonic edge theorem above and has zero right-hand side. Each rank open is nonempty in the same irreducible $\mathcal A_{\rm pair}$, so the finitely many choices of $I$ and the one-pair conditions hold simultaneously at one real coefficient. This imports the actual raw theorem, not a replacement by the stronger primitive-symbol condition.

## Four remaining total weights

Let

$$
\mathcal F=
\{u_1(v)=v\xi:\xi\in\Lambda^{2s-1}W\}
\subset W^*\otimes B.
$$

This is a fixed subspace, independent of $\alpha$, and is contained in $\ker\mathscr R_\alpha$ for every even coefficient: the product $(v\alpha)(v\xi)$ is identically zero. Consequently (1) descends to a polynomial matrix on the fixed quotient $(W^*\otimes B)/\mathcal F$.

At the real primitive paired coefficient furnished by (23), the one-pair test removes the $\operatorname{Sym}^2$ factors, and (23) removes every excess odd type of cardinality at least five. Only the types $V_I$ with $|I|=1$ or $3$ can remain in the quotient. Their total rotation weights are contained in $\{-3,-1,1,3\}$. Restricting the fixed quotient matrix to all the other total weights gives a nonzero maximal minor at this coefficient. The same minor remains a nonzero polynomial when $\alpha$ ranges over the full $\mathcal A$.

Thus the following statement holds on a nonempty real Zariski-open subset of the full primitive Hodge-zero coefficient family:

$$
\boxed{
\bigl(\ker\mathscr R_\alpha/\mathcal F\bigr)_t=0
\qquad\text{for every }t\notin\{-3,-1,1,3\}.
}
\tag{24}
$$

The quotient here is legitimate because $\mathcal F$ is an actual kernel for every coefficient. This rank-open promotion does not require a moving-kernel inclusion argument. It also retains the absolute extreme vanishing (3), since $\mathcal F$ itself has no weights $\pm(2s+1)$.

## Global dimension bound

The same witness gives a useful bound for the entire raw quotient, stronger than merely retaining four weight spaces of the full exterior source. After the one-pair test, the source multiplicity for an odd set $I$, with the parameters in (16), lies in

$$
\bigoplus_{i\in I}(T_{U\cup\{i\}})_j
\;\oplus\!
\bigoplus_{i\in U}(T_{U\setminus\{i\}})_{j-1},
$$

with one scalar $D$ line removed when $|I|=1$. This is the fixed multiplicity calculation in the [linear infinity intersection theorem](20261027-diagonal-linear-infinity-intersection.md#multiplicity-space). In particular, put

$$
\begin{aligned}
d_1&=\binom{3s+3}{s}
+(3s+2)\binom{3s+1}{s-1}-1,\\
d_3&=3\binom{3s+1}{s-1}
+3s\binom{3s-1}{s-2},\\
\mathfrak B_s&=2n\,d_1+8\binom n3\,d_3.
\end{aligned}
\tag{25}
$$

As usual, a negative lower binomial index means zero. The factors $2$ and $8$ are the dimensions of $V_I$ for $|I|=1$ and $3$, and the other factors count their possible index sets. Quotienting these source multiplicities by their forced subspaces can only improve the bound. At the primitive paired witness, therefore,

$$
\dim(\ker\mathscr R_\alpha/\mathcal F)\le\mathfrak B_s.
$$

Upper semicontinuity of the kernel dimension for the fixed quotient matrix promotes this bound to a nonempty open of the full Hodge family. Intersecting with the open in (24) yields

$$
\boxed{
\dim(\ker\mathscr R_\alpha/\mathcal F)
\le\mathfrak B_s
<2n^4\binom ns
\le2n^4\left(\frac{27}{4}\right)^{s+1}.
}
\tag{26}
$$

For the elementary coarse estimate, each of $d_1,d_3$ is at most $n\binom ns$. Thus

$$
\mathfrak B_s
\le\left(2n^2+8n\binom n3\right)\binom ns
<2n^4\binom ns
$$

for $n\ge6$. Also

$$
\frac{\binom{3s+3}{s}}{\binom{3s}{s}}
=\prod_{\ell=1}^3\frac{3s+\ell}{2s+\ell}
<\frac{27}{8},
\qquad
\binom{3s}{s}\le\left(\frac{27}{4}\right)^s.
$$

The last inequality is the single coefficient estimate in the binomial theorem evaluated at $1/2$. These inequalities prove (26) uniformly.

In particular, the actual cubic residual space

$$
\mathcal Q_\alpha=
\left\{v\mapsto\rho_vC_\alpha(u_1(v)):
u_1\in\ker\mathscr R_\alpha\right\}
$$

has dimension at most $\mathfrak B_s$, because the map defining it kills $\mathcal F$. This last bound does not require strong-symbol socle vanishing. When that established vanishing is also imposed, its residual map has no additional kernel modulo $\mathcal F$.

## Scope

The proved raw result uses one actual even coefficient in the full primitive Hodge-zero family. Modulo the fixed vector-Koszul source, only total weights $\pm1,\pm3$ remain, and the whole residual space has the explicit bound (26). The odd-coefficient endpoint calculation concerns a separate extreme-weight strategy and does not limit an incidence argument using this much smaller actual residual space.

Eliminating that residual requires an additional equation. The full-pencil equations supply the same-coefficient odd annihilation condition; the [unrestricted odd-coefficient incidence argument](20261027-unrestricted-odd-linear-kernel-vanishing.md) combines it with this bound and the same-family strong and forced results to prove full reduced linear-kernel vanishing for odd $q\ge23$. No finite-family model is substituted for the actual coefficient spaces in these conclusions.
