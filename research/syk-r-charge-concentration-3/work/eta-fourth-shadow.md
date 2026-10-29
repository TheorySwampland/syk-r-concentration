# Fourth exterior shadow for the eta incidence

Date: 2026-10-28. Status: the sharp small-dimension bound and its nonmonomial equality case are proved, together with the sharp second value for pencils when $q\ge7$. The exact numerical spectator bound is also proved throughout the requested range $1\le t\le\binom q2$. No general equality classification at those larger dimensions is asserted. The new derivations have not received a separate independent review.

The [unit entry](../ENTRY.md) was reread in full. Existing first-shadow classifications are used as inputs. No finite exterior matrix, physical-parameter enumeration, or numerical rank certificate is used.

## Actual multiplication rank and Hodge degree

Let $q\ge7$ be odd, put

$$
\dim W=n=2q+3,\qquad b=q-1,\qquad d=n-b=q+4,
$$

and let $S\subset\Lambda^bW$ have dimension $t$. Define

$$
R_4^W(S)=\dim\bigl(S\wedge\Lambda^4W\bigr).
\tag{1}
$$

This is the rank of the simultaneous eta-multiplication condition: the adjoint of
$\eta\mapsto(\alpha\mapsto\eta\alpha)$, with $\eta\in\Lambda^qW$ and $\alpha\in S$, has image $S\wedge\Lambda^4W$ under top exterior pairing.

Choose a volume form and use Poincaré duality to identify $S$ with
$L\subset\Lambda^dW^*$, up to one fixed determinant factor. Then

$$
\boxed{R_4^W(S)=\dim\partial^4L,}
\tag{2}
$$

where $\partial^j$ denotes the span of all $j$ successive contractions. This is a literal upper-product/lower-shadow duality; no quotient or independent replacement of the coefficient tensor is made.

## Numerical lower shadow input

For $L\subset\Lambda^dV$ of dimension $t$, diagonal monomial degeneration cannot increase any $\dim\partial^jL$. We use the numerical Kruskal–Katona theorem for the limiting set family, in the iterated-shadow form of [Serra–Vena, Theorem 1, page 2](https://arxiv.org/pdf/2304.05145#page=2). If

$$
t=\binom{a_0}{d}+\binom{a_1}{d-1}+\cdots
$$

is its canonical binomial expansion, the $j$th shadow is at least the sum obtained by lowering each lower index by $j$. An initial colex family attains this bound simultaneously for all $j$.

For $1\le t\le d+1$, the resulting numerical minimum is

$$
\boxed{
M_j(d,t)=
\binom{d+1}{j+1}-\binom{d+1-t}{j+1}
=\sum_{i=0}^{t-1}\binom{d-i}{j},
\qquad 1\le j<d.}
\tag{3}
$$

We also put $M_0(d,t)=t$. Binomial coefficients with a negative lower index or lower index above the nonnegative upper index are zero.

Thus, in the original variables,

$$
\boxed{
R_4^W(S)\ge
\binom{q+5}{5}-\binom{q+5-t}{5}
\qquad(1\le t\le q+5).}
\tag{4}
$$

The formula includes its plateau at the larger $t$ values. Numerical strictness of a first-shadow bound alone would not classify equality on that plateau.

## Nonmonomial equality for every small-dimensional higher shadow

**Theorem.** Let $1\le j<d$ and $1\le t\le d+1$. Equality in (3) holds precisely as follows:

* For $t=1$, $L$ is a decomposable line.
* For $2\le t\le d+1$, $L\subset\Lambda^dH$ for one $(d+1)$-plane $H$; that is, $L$ is beta.

The statement concerns the original subspace, not only its monomial limit.

Here is a contraction induction proving it. Whenever $\iota_v|_L$ is injective, put $A=\iota_vL$. On $\partial^jL$, contraction by $v$ has image $\partial^jA$ and kernel containing $\partial^{j-1}A$. Hence

$$
\boxed{\dim\partial^jL
\ge\dim\partial^jA+\dim\partial^{j-1}A.}
\tag{5}
$$

For $t\le d$, generic contraction is injective, as proved in [shadow-space-equality.md](shadow-space-equality.md#support-and-a-generic-contraction). Pascal's identity gives

$$
M_j(d-1,t)+M_{j-1}(d-1,t)=M_j(d,t).
\tag{6}
$$

Fix $j$ and induct on $d$. At $d=j+1$, the $j$th shadow is the collective vector support. Its required dimension is $d$ when $t=1$, and $d+1$ when $t\ge2$. This gives the stated decomposable or beta classification directly.

At $d\ge j+2$ and $t\le d$, equality in (5)--(6) forces equality for $\partial^jA$. The induction hypothesis makes every form of every generic $A$ decomposable. The established first-contraction criterion then makes every form of $L$ decomposable.

The remaining endpoint is $t=d+1$. If generic contraction is not injective, the endpoint incidence lemma in the same reference already forces every form of $L$ to be decomposable. If it is injective, write $e=d-1$. Then $A$ has degree $e$ and dimension $e+2$, with binomial expansion

$$
e+2=\binom{e+1}{e}+\binom{e-1}{e-1}.
$$

Its $j$th and $(j-1)$st numerical bounds in (5) add to

$$
\binom{d+1}{j+1}+\binom{d-1}{j}
>M_j(d,d+1).
\tag{7}
$$

This contradicts equality, so again every form is decomposable.

It remains to distinguish alpha from beta. A non-beta decomposable linear space has
$L=\rho\wedge U$, with $\deg\rho=d-1$ and $\dim U=t\ge3$. Its exact higher shadow is

$$
\dim\partial^jL=
t\binom{d-1}{j}+\binom{d-1}{j-1}.
$$

Its excess over (3) is

$$
\boxed{
\sum_{i=2}^{t-1}
\left[\binom{d-1}{j}-\binom{d-i}{j}\right]>0,}
\tag{8}
$$

because $d\ge j+1$. Thus only beta remains. Conversely a coordinate beta space attains (3), and $\mathrm{GL}(H)$ is transitive on its $t$-subspaces, so every beta space attains it. This completes the equality proof, including the plateau.

## Equality in the original upper-product space

Under the duality (2), beta equality with $t\ge2$ is equivalent to

$$
\boxed{
S=\gamma_B\wedge U,\qquad
\dim B=q-2,\quad
0\ne\gamma_B\in\Lambda^{q-2}B,\quad
U\subset W/B,\quad \dim U=t.}
\tag{9}
$$

The common factor $B$ and total supporting space $F$, of dimension $q-2+t$, are intrinsic for $t\ge2$. For $t=1$, equality simply says that the single $(q-1)$-form is decomposable; choosing a hyperplane inside its support is not intrinsic.

Formula (4) can also be read directly from (9). In $W/B$, of dimension $q+5$, the upper product consists of the five-forms having at least one factor in $U$. Its dimension is exactly the difference of binomial coefficients in (4).

The equality locus for $t\ge2$ is the flag family
$B_{q-2}\subset F_{q-2+t}\subset W$. Its dimension is

$$
(q-2)(q+5)+t(q+5-t).
\tag{10}
$$

## Exact higher shadows of a secant or tangent pencil

Suppose $\dim L=2$ and $\dim\partial L=2d$. The complete classification in [shadow-pencil-equality.md](shadow-pencil-equality.md) gives a secant or tangent pencil with common factor of degree $d-r$, where $r\ge2$.

For either type, every higher shadow has the same exact formula:

$$
\boxed{
\dim\partial^jL=
2\binom dj-\binom{d-r}{j-r}.}
\tag{11}
$$

For a secant pencil, each volume form contributes $\binom dj$ derivatives, and their intersection is the $(d-j)$th exterior power of their common $(d-r)$-space.

For a tangent pencil write $L=\langle\rho,T\rho\rangle$, where $\rho$ is the volume of a $d$-space $Y$ and $T:Y\to F$ has rank $r$, with kernel $C$ of dimension $d-r$. Derivatives involving one replacement direction already belong to $\partial^j\rho=\Lambda^{d-j}Y$, and two replacement contractions vanish. Derivatives only in original directions give

$$
T(\Lambda^{d-j}Y)\subset\Lambda^{d-j-1}Y\wedge F.
$$

Their kernel is exactly $\Lambda^{d-j}C$: the independent replacement components say that every contraction along the active original directions is zero. This new component therefore has dimension
$\binom dj-\binom{d-r}{j-r}$ and is independent of the old shadow. This proves (11) for the tangent pencil, without relying on semicontinuity to claim equality.

For $j=4$, the subtraction in (11) is

$$
\begin{cases}
\binom{d-2}{2},&r=2,\\
d-3,&r=3,\\
1,&r=4,\\
0,&r\ge5.
\end{cases}
\tag{12}
$$

The smallest fourth shadow in this non-beta class is therefore uniquely attained at $r=2$.

## A larger first shadow cannot give the second value

If $\dim\partial L\ge2d+1$, choose a $(2d+1)$-subspace of that first shadow. Its exterior degree is $d-1$, and its canonical binomial expansion is

$$
2d+1=
\binom d{d-1}
+\binom{d-1}{d-2}
+\binom{d-3}{d-3}
+\binom{d-4}{d-4}.
$$

Applying the third-shadow inequality gives

$$
\boxed{
\dim\partial^4L\ge
\binom d4+\binom{d-1}4
+\binom{d-3}3+\binom{d-4}3.}
\tag{13}
$$

The beta pencil minimum is $M_4(d,2)=\binom d4+\binom{d-1}4$. The proposed second value from $r=2$ exceeds it by $\binom{d-2}3$. The excess of (13) over that second value is exactly

$$
\begin{aligned}
\binom{d-3}3+\binom{d-4}3-\binom{d-2}3
&=\binom{d-4}3-\binom{d-3}2\\
&=\frac{(d-4)(d^2-14d+39)}6.
\end{aligned}
\tag{14}
$$

For $d\ge11$, write $d=11+z$. The second factor is $z^2+8z+6>0$. Thus (13) is strictly larger than the second value throughout the required $q\ge7$ range. This is a uniform scalar identity, not a finite rank check.

**Sharp pencil theorem.** If $q\ge7$ and $S$ is a two-dimensional space that is not of the minimum form (9), then

$$
\boxed{
R_4^W(S)\ge
2\binom{q+4}{4}-\binom{q+2}{2}.}
\tag{15}
$$

The gap from the minimum is exactly

$$
\boxed{\binom{q+2}{3}.}
\tag{16}
$$

Equality holds precisely for the $r=2$ secant or tangent pencil. In upper-product coordinates this is

$$
S=\gamma_B\wedge M,\qquad
\dim B=q-3,\quad
M\subset\Lambda^2(F/B),\quad
\dim F=q+1,\quad \dim M=2,
\tag{17}
$$

where $\dim(F/B)=4$ and the projective line $\mathbb P(M)$ is not contained in the Klein quadric. It is either secant to that quadric or tangent at its unique decomposable point. The endpoints can require a quadratic field extension; their rationality is not assumed.

Both constructions exist in the ambient dimension $2q+3$ for every stated $q$. No full classification of values above (15) is claimed.

## The fixed spectator must be retained

Now suppose $W=Z\oplus\mathbf kz$ and the actual source satisfies $S\subset\Lambda^{q-1}Z$, with $\dim Z=2q+2$. Direct exterior decomposition gives

$$
\boxed{
R_4^W(S)=R_4^Z(S)+R_3^Z(S).}
\tag{18}
$$

Equivalently, write $\zeta(z)=1$ and let $L_Z\subset\Lambda^eZ^*$ be the Hodge image of $S$, where

$$
e=q+3=d-1.
$$

Then $L_W=\zeta\wedge L_Z$ and

$$
\partial_W^4L_W=
\zeta\wedge\partial_Z^4L_Z
\ \oplus\ \partial_Z^3L_Z.
\tag{19}
$$

Thus the full eta incidence uses the sum of the third and fourth shadows of $L_Z$. Neither summand is discarded.

For $1\le t\le e+1=d=q+4$, (4) remains sharp with the spectator. Its equality family is (9) with the entire supporting flag inside $Z$. For $t=d+1=q+5$, that unrestricted equality would require total support $W$ and is impossible inside $Z$. The sharp numerical bound at this first additional value is instead

$$
\boxed{
R_4^W(S)\ge
\binom{d+1}{5}+\binom{d-1}{4}.}
\tag{20}
$$

This is also a special case of the full-range formula below. No nonmonomial equality classification is asserted at this spectator endpoint.

The two-dimensional second minimum (15) remains sharp with the spectator: the flag in (17) can be chosen inside $Z$. If a separate actual argument excludes every source pencil containing a decomposable vector, then both the minimum and all secant/tangent first-shadow strata disappear. In that situation the explicit larger bound (13), not merely (15), applies.

## Sharp spectator minimum throughout the actual rank range

Keep $e=q+3$ and let

$$
1\le t\le\binom q2.
$$

In fact the following formula holds throughout $1\le t<\binom{e+2}{2}$. Define

$$
T_\ell=\frac{\ell(2e+3-\ell)}2
=\sum_{i=0}^{\ell-1}(e+1-i).
$$

Choose the unique $\ell$ with $T_\ell\le t<T_{\ell+1}$ and put

$$
r=t-T_\ell,\qquad 0\le r<e+1-\ell.
\tag{21}
$$

Thus at a block endpoint the remainder is zero in the next block. The canonical $e$-binomial expansion of $t$ is

$$
t=
\sum_{i=0}^{\ell-1}\binom{e+1-i}{e-i}
+\sum_{j=0}^{r-1}\binom{e-\ell-j}{e-\ell-j}.
\tag{22}
$$

The stated range makes the last lower index positive. Applying Kruskal–Katona separately to the third and fourth shadows of $L_Z$ and adding them gives

$$
\begin{aligned}
R_4^W(S)
&\ge
\sum_{i=0}^{\ell-1}\binom{e+2-i}{5}
+\sum_{j=0}^{r-1}\binom{e+1-\ell-j}{4}\\
&=
\boxed{
\binom{e+3}{6}-\binom{e+3-\ell}{6}
+\binom{e+2-\ell}{5}-\binom{e+2-\ell-r}{5}.}
\end{aligned}
\tag{23}
$$

The first equality uses Pascal's identity on each binomial term; the second is the hockey-stick sum. Formula (22) is canonical because each full block uses the largest permitted upper index, and the remainder is smaller than the next block size, forcing the descending unit terms.

The bound is the exact numerical minimum. The same initial colex monomial space $L_Z$ attains both shadow bounds simultaneously. It is supported on at most $e+2$ coordinate directions; these fit inside $Z^*$ because $\dim Z=2e-4\ge e+2$ in the stated range. Hodge duality produces an actual subspace $S\subset\Lambda^{q-1}Z$ attaining (23).

This sharpness is for the unrestricted source-subspace problem with the spectator retained. Additional actual cycle or image constraints may exclude all such minimizers. No further equality geometry for the larger values of $t$ is asserted here.

## Scope

The note supplies the exact rank minimum and nonmonomial equality for $1\le t\le q+5$ in the unrestricted $W$ problem, the sharp non-beta pencil second value for every odd $q\ge7$, and the sharp numerical spectator formula (23) throughout $1\le t\le\binom q2$.

The multiplication coefficient and source still have to satisfy the separate actual incidence constraints. A low-shadow model is not asserted to occur in the eta kernel, and no concentration conclusion is inferred from these exterior estimates alone.
