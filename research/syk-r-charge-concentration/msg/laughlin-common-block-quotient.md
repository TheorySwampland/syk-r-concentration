# Laughlin common block quotient

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/square_confluence`, recording the root-orbital coefficient and quotient mechanism supplied by `/root/principal_resolution_mechanism`, and the general tuple and odd-complex extensions supplied by `/root`. The explicit offset separation and coefficient argument have independent developmental checks by `/root/principal_resolution_mechanism/deformation_check` and `/root/principal_resolution_mechanism/square_confluence/quotient_support_check`. Status: complete contributor derivation; whole-source contributor checks passed by the author, `/root/principal_resolution_mechanism`, `/root/principal_resolution_mechanism/deformation_check`, and `/root`; frozen for fresh review. No finite rank scan, aggregate edit, or commit is used. The Markdown style skill is applied.

For every fixed exterior order and every fixed finite collection of its adjacent coefficients, sufficiently large odd Laughlin exponents admit one explicit common quotient to disjoint sums of volumes. This yields eventual Koszul exactness in every fixed coefficient range for even order. For odd order it directly yields eventual cohomology vanishing in every fixed physical degree range. The ranges are fixed before the exponent grows; this does not prove the moving concentration window.

## Common quotient theorem

Fix integers $r\ge2$, $J\ge0$, and $t\ge1$. For positive odd $m$, put

\[
d_0=m(r-1),\qquad V_{m,J}=\mathbb C[u]_{\le d_0+J},
\]

and define the alternating forms

\[
A_j(U)=\Delta_r(U)^m[z^j]\prod_{a=1}^r(1-zu_a)^m
\in\Lambda^rV_{m,J},\qquad 0\le j\le J.
\tag{1}
\]

**Theorem.** For all sufficiently large odd $m$, there is one surjective linear map

\[
\phi_m:V_{m,J}\longrightarrow
W=\bigoplus_{j=0}^J\bigoplus_{b=1}^t U_{j,b},
\qquad\dim U_{j,b}=r,
\tag{2}
\]

such that

\[
(\Lambda^r\phi_m)(A_j)
=B_j:=\sum_{b=1}^t\operatorname{vol}_{j,b},
\qquad 0\le j\le J.
\tag{3}
\]

Here all block spaces are disjoint, and each volume is the wedge of a specified basis of its block. The quotient is a coordinate projection followed by independent rescaling of one retained orbital in each block. Its retained orbital indices are given explicitly below. The threshold depends only on the fixed $r,J,t$; no nontriangular hypothesis is needed.

## Explicit orbital separation

Number the $(J+1)t$ blocks by $b=1,\ldots,B$, where $B=(J+1)t$, and assign each a color $j_b\in\{0,\ldots,J\}$, with exactly $t$ blocks of each color. Put

\[
H=rJ+3,\qquad
P_{b,a}=H^{(b-1)(r-1)+a}\quad(1\le a<r).
\tag{4}
\]

Define fixed integer offsets by

\[
\delta_{b,1}=P_{b,1},\qquad
\delta_{b,a}=P_{b,a}-P_{b,a-1}\quad(1<a<r),\qquad
\delta_{b,r}=j_b-P_{b,r-1}.
\tag{5}
\]

Their proper prefix sums are $P_{b,a}>J$, and their full sum is $j_b$. The retained orbitals in block $b$ are

\[
n_{b,a}=(a-1)m+\delta_{b,a},\qquad 1\le a\le r.
\tag{6}
\]

Let $D=\max_{b,a}|\delta_{b,a}|$. For

\[
m>rD+J,
\tag{7}
\]

the bands indexed by $a$ are disjoint and ordered, since $m>2D$. Within each band all retained orbitals are distinct. For $a=1$ the offsets strictly increase with $b$; for $1<a<r$ they are $(H-1)H^{(b-1)(r-1)+a-1}$ and likewise strictly increase. For $a=r$, the offsets $j_b-H^{b(r-1)}$ are distinct because the successive powers differ by more than $J$. Moreover $n_{b,1}>0$, $n_{b,r}<d_0$, and the ordering of the bands places every retained orbital in $[0,d_0]$.

The key property is that no unintended set of $r$ retained orbitals has the total degree of any $A_j$. To prove this, let $\varepsilon_{b,a}\in\{0,1\}$ indicate a selected set of exactly $r$ labels. For $h\in\{0,\ldots,J\}$, its offset sum satisfies

\[
\sum_{b,a}\varepsilon_{b,a}\delta_{b,a}-h
=\sum_{b,a<r}(\varepsilon_{b,a}-\varepsilon_{b,a+1})
H^{(b-1)(r-1)+a}
+\sum_bj_b\varepsilon_{b,r}-h.
\tag{8}
\]

The constant term on the right lies between $-J$ and $rJ$, hence has absolute value less than $H$. If (8) is zero, reduction modulo $H$ first makes this constant zero. Successively dividing by $H$ and reducing modulo $H$ then makes every coefficient $\varepsilon_{b,a}-\varepsilon_{b,a+1}\in\{-1,0,1\}$ zero. Thus each block is either wholly selected or absent. Since exactly $r$ labels were selected, there is exactly one whole block, and its color is $h$.

Each $A_h$ has total polynomial degree

\[
m\binom r2+h.
\tag{9}
\]

The selected orbitals have total degree $m\sum\varepsilon_{b,a}(a-1)+\sum\varepsilon_{b,a}\delta_{b,a}$. If their band sum differs from $\binom r2$, equality with (9) would force $m\le rD+J$, contrary to (7). If the band sum agrees, equality forces the offset sum to be $h$, and (8) proves that the selection is precisely one block of color $h$. Consequently coordinate projection onto the retained orbitals leaves only the prescribed blocks in each $A_h$.

## Retained coefficient

It remains to prove that every prescribed block has nonzero coefficient for all sufficiently large odd $m$. We prove a slightly more general coefficient statement. Fix $j\ge0$ and integer offsets $\delta_1,\ldots,\delta_r$ with total sum $j$ and positive proper prefix sums

\[
P_a=\sum_{i=1}^a\delta_i>0\quad(a<r),
\qquad Q=\sum_{a=1}^{r-1}P_a.
\]

Consider the coefficient of $\prod_a u_a^{(a-1)m+\delta_a}$ in the polynomial defining $A_j$. Expanding

\[
\Delta_r(U)^m
=\left(\prod_{a=1}^r u_a^{(a-1)m}\right)
\prod_{a<c}(1-u_a/u_c)^m
\]

and $\prod_a(1-zu_a)^m$, write $n_{ac}\ge0$ for the chosen exponent of $u_a/u_c$ and $k_a\ge0$ for the chosen exponent of $zu_a$. The coefficient is the finite sum

\[
F_{\delta,j}(m)
=\sum_{\mathcal F(\delta,j)}
(-1)^{\sum_{a<c}n_{ac}+j}
\prod_{a<c}\binom m{n_{ac}}\prod_a\binom m{k_a},
\tag{10}
\]

where the summation constraints are

\[
\sum_a k_a=j,\qquad
\delta_a=k_a+\sum_{c>a}n_{ac}-\sum_{b<a}n_{ba}.
\tag{11}
\]

This is a polynomial in $m$. To see finiteness independently of $m$, summing (11) over the first $a$ indices gives

\[
P_a=K_a+\sum_{b\le a<c}n_{bc},
\qquad K_a=\sum_{b\le a}k_b.
\tag{12}
\]

Every flow exponent $n_{bc}$ is bounded by a prefix sum across which it passes, and each $k_a\le j$. Terms with an exponent greater than a nonnegative integer $m$ vanish automatically through their binomial coefficient, so (10) agrees with the actual coefficient whenever the orbital exponents are nonnegative.

Let $N=\sum_{a<c}n_{ac}$. Summing (12) gives

\[
N\le\sum_{a<c}(c-a)n_{ac}
=Q-\sum_{a<r}K_a
=Q-\sum_{a<r}(r-a)k_a.
\tag{13}
\]

Every summand of (10) has polynomial degree $N+j\le Q+j$. Equality is possible only when all $k_a=0$ for $a<r$, hence $k_r=j$, and every nonzero flow connects adjacent indices. These conditions uniquely determine

\[
n_{a,a+1}=P_a,\qquad n_{ac}=0\ (c>a+1),
\qquad k_r=j,\qquad k_a=0\ (a<r).
\tag{14}
\]

This is an admissible flow. It is the unique term of maximal degree, so

\[
\deg_mF_{\delta,j}=Q+j,\qquad
[m^{Q+j}]F_{\delta,j}
=\frac{(-1)^{Q+j}}{j!\prod_{a<r}P_a!}\ne0.
\tag{15}
\]

Thus every retained block coefficient is a nonzero polynomial in $m$. There are finitely many blocks, so all their coefficients are nonzero for every sufficiently large positive integer $m$, and in particular for every sufficiently large odd $m$. This threshold is constructive: one may combine (7) with ordinary coefficient root bounds for the explicitly finite polynomials (10). No assertion that all dominated Vandermonde coefficients are nonzero is used.

## One normalized quotient

For block $b$, let $F_b(m)=F_{\delta_b,j_b}(m)$, and choose a target basis $w_{b,1},\ldots,w_{b,r}$. Once (7) and all $F_b(m)\ne0$ hold, define a single linear map on the monomial basis by

\[
\phi_m(u^{n_{b,1}})=F_b(m)^{-1}w_{b,1},\qquad
\phi_m(u^{n_{b,a}})=w_{b,a}\quad(a>1),
\tag{16}
\]

and send every other orbital to zero. All retained indices are distinct, so this is well-defined and surjective. Their order within a block agrees with $a=1,\ldots,r$, so the increasing Slater coefficient of that block is exactly the coefficient computed in (10). The separation argument removes every other retained monomial. Therefore

\[
(\Lambda^r\phi_m)(A_j)
=\sum_{b:j_b=j}w_{b,1}\wedge\cdots\wedge w_{b,r}.
\]

This is (3), proving the theorem. The same map, extended by zero on any additional spectator directions, gives the same common quotient after arbitrary finite-dimensional enlargement of the source.

## Fixed-target universality

Fix $r\ge2$, $J\ge0$, and a target dimension $n\ge0$. For all sufficiently large odd $m$, every ordered tuple $(G_0,\ldots,G_J)\in(\Lambda^r\mathbb C^n)^{J+1}$ is obtained from $(A_0,\ldots,A_J)$ by one common linear map $V_{m,J}\to\mathbb C^n$. The threshold depends only on $r,J,n$, not on the target coefficients.

If $n<r$, the target tuple is zero and the zero map suffices. Otherwise take $t=\binom nr$ in the common quotient theorem. Index the $t$ blocks of each color by the increasing $r$-subsets $I$ of a fixed basis of $\mathbb C^n$. Expand $G_j=\sum_I g_{j,I}e_I$. On the block for $(j,I)$, send its first basis vector to $g_{j,I}e_{i_1}$ and its other basis vectors to $e_{i_2},\ldots,e_{i_r}$. This sends its volume to $g_{j,I}e_I$, including when the coefficient is zero. The direct sum of these block maps, composed with the one quotient (16), gives the required common map for the entire ordered tuple.

## Even-order Koszul consequence

Fix an even $r\ge2$, an integer $J\ge0$, and a coefficient cutoff $K\ge0$. Take $t=K+1$ in the theorem. For every sufficiently large odd $m$, the actual sequence

\[
\Lambda^2\mathbb C^{J+1}\otimes\Lambda^{p-r}V_{m,J}
\xrightarrow{d_2}
\mathbb C^{J+1}\otimes\Lambda^pV_{m,J}
\xrightarrow{d_1}
\Lambda^{p+r}V_{m,J}
\tag{17}
\]

is exact at the middle for every $0\le p\le K$. Here negative exterior degrees mean zero,

\[
d_1(e_j\otimes\beta)=A_j\wedge\beta,
\qquad
d_2((e_i\wedge e_j)\otimes\gamma)
=e_i\otimes(A_j\wedge\gamma)-e_j\otimes(A_i\wedge\gamma).
\]

This also holds after arbitrary finite-dimensional spectator enlargement.

We recall the complete block argument underlying this consequence from the [exterior Koszul bridge](exterior-strength-koszul-bridge.md). For one color, $B$ is a sum of $t$ disjoint even $r$-volumes. In each block, split its exterior algebra into $\operatorname{span}\{1,\operatorname{vol}\}$ and the partial degrees $1,\ldots,r-1$. The first summand is a standard two-dimensional $\mathfrak{sl}_2$ representation with wedge by the volume as raising operator; the other summands are killed. In a sector with $s$ partial blocks of total degree $a\ge s$ and $h$ full blocks, the source degree is $p=a+rh$. On the remaining $t-s$ standard factors the raising operator is injective when $2h<t-s$, which follows from $s+2h\le p\le K<t$. Thus $B$ wedges injectively through coefficient degree $K$.

The Koszul complex for the different colors is the tensor product of their two-term multiplication complexes. By Künneth, its first homology contains one annihilator factor and zero-th homology factors from the other colors. The annihilator factor starts in coefficient degree at least $t=K+1$, and the other factors have nonnegative degree. This proves exactness of (17) for the target tuple through $K$, including after tensoring with any spectator exterior algebra.

Finally split the common quotient as $V_{m,J}=W\oplus Z$, and scale $Z$ by $\tau$ while fixing $W$. Applied to the original tuple, this gives a polynomial family whose special fiber at $\tau=0$ is the block tuple with spectators, and whose nonzero fibers are all invertibly equivalent to the original tuple. In each fixed degree, the dimension of middle homology is the dimension of its term minus the ranks of its incoming and outgoing differentials. It is upper semicontinuous and zero at the special fiber, hence zero at a nonzero fiber. Equivalence of all nonzero fibers proves (17).

In particular, taking $J=2$ and $K=r$ proves the complete three-coefficient degree-$r$ Koszul statement for every fixed even $r$ and all sufficiently large odd $m$. Its coefficients are arbitrary elements of $\Lambda^rV_{m,2}$, not merely elements of the span of $A_0,A_1,A_2$.

## Odd-order cohomology consequence

Fix an odd $q\ge3$ and a physical degree cutoff $K\ge0$. Put

\[
V_m=\mathbb C[u]_{\le m(q-1)},\qquad C_m=\Delta_q^m.
\]

For every sufficiently large odd $m$,

\[
\boxed{H^p(\Lambda V_m,C_m\wedge-)=0
\qquad\text{for every }0\le p\le K.}
\tag{18}
\]

The same statement holds after every finite-dimensional spectator enlargement. No nontriangular restriction, first-jet theorem, or derivative-compatibility argument is needed.

Apply the common quotient theorem with $r=q$, $J=0$, and $t=K+1$. Its image is $B=\sum_{b=1}^t\operatorname{vol}_b$ on $t$ disjoint $q$-dimensional blocks. On one block, the differential $\operatorname{vol}_b\wedge-$ pairs $1$ with $\operatorname{vol}_b$ and vanishes on all partial exterior degrees. Hence its cohomology is exactly

\[
\bigoplus_{a=1}^{q-1}\Lambda^a U_b.
\]

Because $q$ is odd, wedge multiplication by $B$ is the graded tensor-product differential of these block complexes. One may either apply Künneth or split each block explicitly into its contractible pair $\operatorname{span}\{1,\operatorname{vol}_b\}$ and its zero-differential partial degrees. Every cohomology tensor uses a partial degree from each of the $t$ blocks, so its total physical degree is at least $t$. Spectator degrees are nonnegative and cannot lower this bound. Thus the block differential has zero cohomology through degree $K$ even with spectators.

Use the same quotient splitting and scaling degeneration as above. All forms in the family have odd exterior degree, so their wedge squares are zero and each fiber is an actual complex. In degree $p$, the cohomology dimension is

\[
\dim\Lambda^pV_m
-\operatorname{rank}(C_m(\tau)\wedge-:\Lambda^pV_m\to\Lambda^{p+q}V_m)
-\operatorname{rank}(C_m(\tau)\wedge-:\Lambda^{p-q}V_m\to\Lambda^pV_m).
\]

Upper semicontinuity and equivalence of all nonzero fibers transfer the block vanishing to the original $C_m$. This proves (18).

## Scope

The quantifiers are: first fix $r,J,t$, then take all sufficiently large odd $m$ for the common quotient; first fix the order and the coefficient or physical degree cutoff, then take all sufficiently large odd $m$ for either exactness consequence. The construction gives finite, computable thresholds through explicit offsets and nonzero coefficient polynomials, but no economical bound is claimed.

In particular the odd-order statement proves eventual exactness at every fixed degree, including $p=q+1$, for the explicit Laughlin family. It does not control a degree cutoff growing proportionally to $\dim V_m$, and therefore does not establish the full concentration window or universal RC. The proof neither infers ordinary exterior strength from translation degeneration nor requires a closedness assertion about strength.
