# Finite normal preimage for the full rectangle kernel

Date: 2026-10-28. Status: the quotient-preserving normalization, uniform preimage bound, and complete retained-variable recurrence below are proved. They do not show that the final simultaneous symmetric intersection is zero. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was used.

The [ordered row homotopy](corrected-dunkl-homotopy.md) supplies an exact generator for each individual row kernel. Its cumulant coefficients have increasing retained-variable width, which makes a direct global width argument difficult. The normalization below has the same image and replaces those coefficients by polynomials of retained-variable width at most two. It gives a finite ambient space for every actual kernel preimage, without imposing a low total degree or a smaller source width.

The [coefficient descent](rectangle-coefficient-descent.md) treats transverse layers in elementary coefficients. The recurrence here instead concerns a retained root variable and the uniquely normalized row preimage; it keeps all source exchange conditions separately.

## Polynomial normalization of the row generator

Fix $n\ge2$, put $N=n+1$, and let $x$ be distinguished among the source variables. Write $Y=(Y_1,\ldots,Y_n)$ and $D=\partial_x$. Retain

$$
\mu_r(Y)=\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}},
\qquad
M_Y(t)=\sum_{r=0}^{2n}\frac{\mu_r(Y)}{r!}t^r,
\qquad
R=x-\frac{M_Y'(D)}{M_Y(D)}.
$$

The inverse of $M_Y(D)$ is locally finite on polynomials in $x$. Define

$$
\boxed{S=R M_Y(D)=xM_Y(D)-M_Y'(D).}
\tag{1}
$$

This is right multiplication by an invertible operator, so it preserves the row-kernel image. More explicitly, the prior homotopy gives

$$
\boxed{
\ker\bigl(\Psi:\mathbb C[Y][x]_{\le m}\to\mathbb C[Y]\bigr)
=S\bigl(\mathbb C[Y][x]_{\le m-1}\bigr),
\qquad 0\le m\le2n.}
\tag{2}
$$

Here $\Psi P=\sum_r\mu_r[x^r]P$ is the actual distinguished row, without a symmetry assumption on $P$. The map $S$ is injective: on a polynomial of distinguished degree $m-1$, its degree-$m$ coefficient equals that polynomial's leading coefficient. Thus the preimage in (2) is unique and polynomial in all retained variables.

Every coefficient of $S$ has separate degree at most two in each $Y_j$, since the same is true of $e_r[Y\sqcup Y]$. If $P$ is symmetric in the retained variables, uniqueness makes its preimage symmetric in them as well.

## Exact quadratic expansion in a retained root

Choose one retained root $a$, and let $Z$ be the other $n-1$ roots. Set

$$
c=2n(2n-1),\qquad
B(t)=\sum_{s=0}^{2n-2}\frac{e_s[Z\sqcup Z]}{(2n-2)_{\downarrow s}}t^s.
\tag{3}
$$

This is the smaller normalized moment polynomial; it is written directly with falling factorials. For $n=2$, it is the literal one-root polynomial $1+Z_1t+Z_1^2t^2/2$. No lower-dimensional injectivity theorem is being assumed.

Since

$$
e_r[(Z,a)\sqcup(Z,a)]
=e_r[Z\sqcup Z]+2a\,e_{r-1}[Z\sqcup Z]+a^2e_{r-2}[Z\sqcup Z],
$$

one has the exact operator expansion

$$
M_{Z,a}(D)=C_0(D)+aC_1(D)+a^2C_2(D),
\tag{4}
$$

where primes below differentiate the formal argument of $B$:

$$
\boxed{
\begin{aligned}
C_0(t)&=\frac{cB(t)-2(2n-1)tB'(t)+t^2B''(t)}c,\\
C_1(t)&=\frac{2t\bigl((2n-1)B(t)-tB'(t)\bigr)}c,\\
C_2(t)&=\frac{t^2B(t)}c.
\end{aligned}}
\tag{5}
$$

For example, the coefficient ratio in the first line is

$$
\frac{(2n-2)_{\downarrow s}}{(2n)_{\downarrow s}}
=\frac{(2n-s)(2n-s-1)}{2n(2n-1)}.
$$

The other two lines follow from the corresponding shifts by one and two. All sums stop at the displayed moment degrees; derivatives beyond a polynomial's distinguished degree act as zero.

Define $S_j=xC_j(D)-C_j'(D)$. Then

$$
\boxed{S=S_0+aS_1+a^2S_2.}
\tag{6}
$$

Consequently, writing a preimage as $Q=\sum_{k\ge0}a^kQ_k(Z,x)$, the complete coefficient recurrence is

$$
\boxed{[a^m]P=S_0Q_m+S_1Q_{m-1}+S_2Q_{m-2},\qquad P=SQ.}
\tag{7}
$$

Coefficients with negative indices are zero. In particular, every condition imposing retained width at most $n$ includes both lower-layer terms in (7).

## Uniform bound on every actual preimage

**Theorem.** Suppose $0\ne P\in\ker\Psi$ has separate degree at most $n$ in all $N$ source variables. Let $P=SQ$ be its unique preimage from (2). Then

$$
\boxed{
\deg_xQ\le n-1,\qquad
\deg_{x,Y_j}Q\le2n-1\quad(1\le j\le n).}
\tag{8}
$$

Here $\deg_{x,Y_j}$ is total degree in that pair, with all other variables treated as coefficients. In particular every retained variable has degree at most $2n-1$ in $Q$.

**Proof.** The distinguished bound is (2). Fix $a=Y_j$ and filter by total degree in $(x,a)$. In (4)–(5), every coefficient containing a positive root degree in $Z$ lowers the increase in this binary degree. The associated top operator of $S$ is therefore exactly

$$
\boxed{
S^{\mathrm{top}}
=x+\frac an(xD-1)
+\frac{a^2}{2n(2n-1)}(xD^2-2D).}
\tag{9}
$$

It increases binary degree by one. It is injective on polynomials in $(x,a)$ over $\mathbb C[Z]$: if the highest $x$ power in a nonzero input is $x^r$, only the first summand in (9) produces $x^{r+1}$, with unchanged nonzero coefficient. Thus the top binary component cannot cancel. Hence

$$
\deg_{x,a}(SQ)=\deg_{x,a}Q+1.
$$

Since $P$ has separate degree at most $n$ in $x$ and $a$, its binary degree is at most $2n$, proving (8). $\square$

This argument bounds the complete preimage. It does not assert that its retained width is at most $n-1$ or $n$, which would require additional normal-layer information.

## Gauge with a constant and cubic leading kernel

The leading retained coefficient in (7) has a particularly simple exact normal form. Put

$$
b(t)=\frac{B'(t)}{B(t)},\qquad
U=B(D)^2Q,\qquad V=B(D)P.
\tag{10}
$$

These gauges are polynomial automorphisms on every bounded distinguished degree and preserve the degree in $a$. Define

$$
\begin{aligned}
v_0(t)&=\frac{c-2(2n-1)tb(t)+t^2\bigl(b'(t)+b(t)^2\bigr)}c,\\
v_1(t)&=\frac{2t\bigl((2n-1)-tb(t)\bigr)}c,\\
v_2(t)&=\frac{t^2}c,
\qquad A_j=xv_j(D)-v_j'(D).
\end{aligned}
\tag{11}
$$

Because $C_j=Bv_j$, direct conjugation gives $BS_jB^{-2}=A_j$. Thus all three normal layers become

$$
\boxed{V_m=A_0U_m+A_1U_{m-1}+A_2U_{m-2},}
\tag{12}
$$

with

$$
\boxed{A_2=\frac{xD^2-2D}{c},\qquad
A_2x^r=\frac{r(r-3)}c x^{r-1}.}
\tag{13}
$$

Suppose $K=\deg_aQ=\deg_aU$ and $K+2>n$. The highest normal equation in (12) forces

$$
\boxed{U_K=A(Z)+C(Z)x^3.}
\tag{14}
$$

The cubic term is absent when the distinguished bound $n-1$ is less than three. Formula (14) is the full kernel of the leading operator, not a statement that this leading equation alone solves the actual source problem. The binary bound (8), also preserved by the gauge, further gives $K\le2n-1$ for the constant term and $K\le2n-4$ when the cubic coefficient is nonzero.

For completeness, the next layer can also be written without an implicit inverse. Write $b(t)=b_0+b_1t+b_2t^2+\cdots$. When $K+1>n$, equations (11)–(14) give

$$
\boxed{
\begin{aligned}
U_{K-1}={}&-(2n-1)A\,x\\
&+C\bigl(-(2n-1)x^4+12b_1x^2+24b_2x\bigr)\\
&+A_1^{\mathrm{free}}(Z)+C_1^{\mathrm{free}}(Z)x^3.
\end{aligned}}
\tag{15}
$$

Every term in (15) must respect the same distinguished degree bound; if a displayed degree exceeds that bound, its coefficient must vanish. To verify the formula, use

$$
cA_1(1)=-2(2n-1),\qquad
cA_1(x^3)=4(2n-1)x^3+24b_1x+48b_2
$$

in $A_2U_{K-1}=-A_1U_K$, and then apply (13). The two free terms are exactly $\ker A_2$. At subsequent layers the $A_0U_{m}$ term in (12) is essential and is not dropped.

Since $K\le2n-1$, the complete retained-width condition is the finite system

$$
\boxed{A_0U_m+A_1U_{m-1}+A_2U_{m-2}=0,
\qquad n+1\le m\le2n+1.}
\tag{16}
$$

It must hold for each retained variable $a$, using the corresponding smaller alphabet $Z$ and gauge. This is equivalent to the retained width condition on $P$, because $B(D)$ and its inverse are independent of $a$ and preserve its degree.

## Exact global compatibility

The normalization is covariant under permutations of all source variables. For a symmetric kernel polynomial $P$, let $S_i$ be (1) with $X_i$ distinguished and write $P=S_iQ_i$. Uniqueness implies

$$
Q_j=s_{ij}Q_i.
\tag{17}
$$

Conversely, choose one distinguished variable $x$ and a polynomial $Q$ symmetric in the other $n$ variables. The original full rectangle kernel is in bijection with the $Q$ satisfying all of the following exact conditions:

* the finite preimage bounds (8);
* every retained-variable width equation (16), with $P=SQ$;
* the source exchange equations $(1-s_{x,Y_j})SQ=0$ for $1\le j\le n$.

The map in this bijection is $Q\mapsto SQ$. Its injectivity is the monic distinguished-degree statement following (2). The displayed conditions make its image symmetric and of the original width, while (2) makes the distinguished row zero. Permutation covariance then makes every row zero. The converse follows from uniqueness and the preceding bounds and recurrence.

Thus there is no relaxation to unrelated row coefficients, an unbounded preimage, or only the first normal equation. The constant and cubic possibilities in (14) explain why the leading normal alone is not injective. The complete finite system (16) together with the exchange equations has not been proved to have only the zero solution, and no nonzero solution has been constructed. Full rectangle injectivity and RC remain unresolved.
