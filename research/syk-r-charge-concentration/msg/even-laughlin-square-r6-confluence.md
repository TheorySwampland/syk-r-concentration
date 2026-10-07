# Even Laughlin square at order six

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/square_confluence`. Status: complete contributor derivation; whole-source and coefficient-checker audit passed by `/root/principal_resolution_mechanism/deformation_check`. The Read–Rezayi identification, uniqueness proof, and confluence-to-residue reduction were independently checked by `/root/principal_resolution_mechanism/square_confluence/coefficient_route`; the parent also checked the complete source and reran the coefficient checker. No rank matrix, parameter scan, genericity assertion, aggregate edit, or commit is used. The Markdown style skill is applied.

Put

\[
W=\operatorname{Sym}^{15}\mathbb C^2,\qquad A=\Delta_6^3\in\Lambda^6W.
\]

**Proposition.** The critical map

\[
A^2\wedge-:\Lambda^2W\longrightarrow\Lambda^{14}W
\tag{1}
\]

is an isomorphism. Together with the accepted [first-power result](even-laughlin-first-lefschetz.md), every multiplication map by every power of this explicit $A$ has maximal rank.

The only prior mathematical input specific to this family is $A^2\ne0$, proved in the linked first-power note. The proof below first identifies the square by an elementary clustering argument, then detects each of the eight irreducible source summands by one explicit confluent functional.

## Cluster identity

For positive integers $t,s$, define the ordered-block polynomial

\[
R_{t,s}(z_1,\ldots,z_{ts})
=\sum_{\substack{I_1\sqcup\cdots\sqcup I_t=[ts]\\|I_a|=s}}
\prod_{a=1}^t\Delta(z_{I_a})^2.
\tag{2}
\]

It is symmetric, has separate degree at most $2(s-1)$, and vanishes whenever $t+1$ coordinates coincide. It is nonzero: all summands are strictly positive at pairwise distinct real coordinates.

**Uniqueness lemma.** The symmetric polynomials in $ts$ variables of separate degree at most $2(s-1)$ that vanish whenever $t+1$ coordinates coincide form exactly the line spanned by $R_{t,s}$.

Here is a direct proof. If a symmetric polynomial vanishes on a $(j+1)$-fold diagonal, its restriction with $j$ coordinates equal to $y$ has a double zero at every remaining coordinate $z_i=y$. Indeed, differentiating the identically zero $(j+1)$-fold restriction with respect to its common coordinate gives $(j+1)$ times any one of the equal partial derivatives. Consequently,

\[
\prod_{i>j}(z_i-y)^2
\quad\hbox{divides}\quad
P(y^j,z_{j+1},\ldots,z_{ts}).
\tag{3}
\]

Restriction of $t$ coordinates to $y$ is injective on the stated space. Otherwise choose the largest $j<t$ whose restriction is nonzero. Equation (3) would force $y$-degree at least $2(ts-j)$, while the available degree is at most $2j(s-1)$, contradicting $ts>js$.

For the $t$-fold restriction, the divisor in (3) exhausts the possible $y$-degree. Thus

\[
P(y^t,z_{t+1},\ldots,z_{ts})
=\prod_{i>t}(z_i-y)^2\,Q(z_{t+1},\ldots,z_{ts}),
\tag{4}
\]

where $Q$ is independent of $y$, has separate degree at most $2(s-2)$, and retains the $(t+1)$-fold vanishing condition. The condition on $Q$ follows by specializing a remaining cluster away from $y$, then using polynomial identity. Induction on $s$, starting with constants at $s=1$, proves the lemma.

Now let $r=2s$ be any even integer and use $A=\Delta_r^3$ in its natural binary-form space. Its nonzero square is an alternating polynomial in $4s$ variables. The quotient $A^2/\Delta_{4s}$ is symmetric and has separate degree at most

\[
(6s-3)-(4s-1)=2(s-1).
\]

On any fivefold diagonal, every shuffle summand in $A^2$ has vanishing order at least

\[
3\left[\binom32+\binom22\right]=12.
\]

The full Vandermonde has order $\binom52=10$. Comparing lowest homogeneous terms in coordinates transverse to the diagonal shows that the quotient has order at least two; the coefficient ring is a domain, so these orders add under multiplication. The uniqueness lemma therefore gives

\[
A^2=c_r\,\Delta_{2r}R_{4,r/2},\qquad c_r\ne0.
\tag{5}
\]

This is the fermionic four-cluster Read–Rezayi identity. Equation (5) is proved here from clustering and the accepted nonzero-square result; no external normalization convention is needed.

## Confluent functional

Specialize to $r=6$. Write a source in $\Lambda^2W$ as

\[
\Delta_2(u,v)P(u,v),\qquad P(u,v)=P(v,u),
\qquad \deg_uP,\deg_vP\le14.
\]

Dividing the actual exterior shuffle by $\Delta_{14}$, and discarding the nonzero scalar $c_6$ in (5), gives

\[
H(P)(z)
=\sum_{\substack{X\sqcup Y=[14]\\|X|=2}}
\frac{P(z_X)R_{4,3}(z_Y)}
{\prod_{i\in X,j\in Y}(z_j-z_i)}.
\tag{6}
\]

The expression is a symmetric polynomial of separate degree at most two. Its kernel is $SL_2$-stable, since (6) is the actual wedge map by an invariant form in polynomial coordinates.

Conflate the target variables as

\[
z=(0,0,0,0,0,1,1,1,1,1,y_1,y_2,y_3,y_4).
\tag{7}
\]

Only source assignments containing one coordinate from each fivefold cluster survive. To justify this without taking limits of individually singular shuffle terms, first group the alternating numerator by the number of source coordinates in each cluster and by its free-coordinate membership. Each group is closed under permutations within either cluster, so its numerator is alternating in each cluster and divisible by both local Vandermondes. The resulting grouped quotient is regular at (7). An omitted cluster places all five coordinates in the Read–Rezayi block, giving numerator order at least twelve there, while its local Vandermonde has order ten. The regular grouped quotient retains at least two extra orders and vanishes at confluence. With two source coordinates and two clusters, every surviving group has exactly one in each cluster, and all four $y$ coordinates belong to the Read–Rezayi block.

Take the coefficient of $y_1^2y_2^2y_3^2y_4^2$. The cross denominator in (6) is monic of degree two in each $y_a$, while the numerator has degree at most four in each $y_a$. Therefore the numerator must supply four powers of each $y_a$. These finite leading-coefficient operations commute with the local residues and confluence used below: their pole positions are independent of $y$, and the Laurent expansion at each $y_a=\infty$ is coefficientwise. In the four-block sum (2), the required numerator term is possible only when each block contains exactly one of the four free coordinates. A block containing $\ell$ free coordinates has their total degree at most $5\ell-\ell^2$, strictly less than $4\ell$ when $\ell\ge2$. The remaining eight coordinates are consequently paired within four blocks.

Define the eight-variable hafnian polynomial

\[
B(w_1,\ldots,w_8)
=\sum_{\text{perfect matchings }M}\prod_{\{i,j\}\in M}(w_j-w_i)^2.
\tag{8}
\]

The highest-free-coordinate coefficient is a nonzero constant multiple of the two-source shuffle using $B$ on the eight remaining coordinates. More precisely, the ordered-block convention (2) supplies the positive factor $(4!)^2$: choose a free coordinate for each labeled block and label the four pairs. Hence it suffices to use any nonzero normalization of this confluent shuffle.

Here is an explicit residue formula for that normalization. For a virtual alphabet $Z-\{u,v\}$, symmetric polynomials are evaluated by deleting $u,v$ from the generating product; at a residue where $u,v$ are actual members of $Z$, this is ordinary deletion. For $Z=\{0^5,1^5\}$ set

\[
\mathcal B(u,v)
=\sum_{\ell=0}^4 c_\ell\,[a^{8-2\ell}b^\ell]
\frac{(1+a+b)^5}
{(1+au+bu^2)(1+av+bv^2)},
\qquad
(c_0,c_1,c_2,c_3,c_4)=(1680,-120,24,-12,24).
\tag{9}
\]

The fractions in (9) are expanded formally at $a=b=0$. To verify (9), the coefficient of a monomial of type $2^\ell1^{8-2\ell}0^\ell$ in (8) is

\[
c_\ell=\ell!\,(-2)^{4-\ell}(7-2\ell)!!.
\]

Each zero exponent must pair with a square exponent, in $\ell!$ ways, and the remaining linear exponents pair in $(7-2\ell)!!$ ways, each contributing $-2$. The convention $(-1)!!=1$ gives the endpoint.

Put

\[
\mathcal K(\alpha,\beta)
=\frac{(1+\beta-\alpha)^2\mathcal B(\alpha,1+\beta)}
{(1-\alpha)^5(1+\beta)^5},
\qquad
\mathcal L(P)=[\alpha^4\beta^4]\,
\mathcal K(\alpha,\beta)P(\alpha,1+\beta).
\tag{10}
\]

Then $H(P)=0$ implies $\mathcal L(P)=0$. For completeness, start with distinct cluster nodes and express the sum selecting one source node from each cluster as the product of the two residues at those clusters of

\[
-\frac{P(u,v)(v-u)^2 B(Z-\{u,v\})}
{\prod_{z\in Z}(z-u)(z-v)}\,du\,dv.
\tag{11}
\]

At a selected pair $u,v$, the two simple-pole residues give the shuffle denominator because their mutual factors multiply to $-(v-u)^2$. Passing to the confluent poles at $u=0,v=1$ is legitimate. Substituting $u=\alpha,v=1+\beta$ gives

\[
\prod_{z\in Z}(z-u)(z-v)
=-\alpha^5\beta^5(1-\alpha)^5(1+\beta)^5,
\]

so (11) becomes exactly the coefficient formula (10). All source assignments outside these two local residue contours vanish in the confluence by the omitted-cluster argument above.

## Coefficient identity

Only the $5\times5$ truncation $K_{ij}=[\alpha^i\beta^j]\mathcal K$ is needed. Equations (9)–(10) give the following finite binomial expansion, with rows indexed by $i=0,\ldots,4$ and columns by $j=0,\ldots,4$:

\[
(K_{ij})=
\begin{pmatrix}
24&-120&360&-840&1680\\
120&-540&1440&-2940&5040\\
360&-1440&3360&-5880&8400\\
840&-2940&5880&-8400&8400\\
1680&-5040&8400&-8400&0
\end{pmatrix}.
\tag{12}
\]

This is a coefficient table for one local residue, not the matrix of the exterior map. Using $e^{\underline q}=e(e-1)\cdots(e-q+1)$, it gives

\[
\begin{aligned}
\mathcal L((v-u)^e)
&=\sum_{i,j=0}^4 K_{4-i,4-j}
\frac{(-1)^i e^{\underline{i+j}}}{i!j!}\\
&=\frac1{24}e(e-2)(e-4)(e-6)
(e-11)(e-13)(e-15)(e-17).
\end{aligned}
\tag{13}
\]

Equation (13) is a polynomial identity in $e$; applying it to nonnegative integer $e$ is ordinary coefficient extraction. The companion [exact coefficient checker](../work/square-r6-confluence/check_coefficient.py) reconstructs (12) from (9), proves (13) symbolically, and verifies the four constants below. It performs no rank computation.

## Irreducible detection

The source is $\operatorname{Sym}^2(\operatorname{Sym}^{14}\mathbb C^2)$. Its multiplicity-free $SL_2$ decomposition has eight summands with highest weights

\[
28,24,20,16,12,8,4,0.
\]

Lowest-degree vectors can be chosen as

\[
P_j(u,v)=(v-u)^{2j},\qquad 0\le j\le7.
\tag{14}
\]

Indeed $E=\partial_u+\partial_v$ kills them, and their strings under

\[
F_{14}=14(u+v)-u^2\partial_u-v^2\partial_v
\]

have distinct highest weights $28-4j$; their dimensions add to $120$, the source dimension.

For $4\le j\le7$, equation (13) is nonzero at $e=2j$. Hence these four summands cannot lie in the kernel of $H$.

For $0\le j\le3$, put $\ell_j=8-2j$ and use the descendant

\[
Q_j=\frac{F_{14}^{\ell_j}}{\ell_j!}P_j
=(v-u)^{2j}\sum_{h=0}^{\ell_j}
\binom{14-2j}{h}\binom{14-2j}{\ell_j-h}
u^h v^{\ell_j-h}.
\tag{15}
\]

The formula follows by conjugating $F_{14}$ by $(v-u)^{2j}$, which changes its parameter to $14-2j$, and expanding the raising string of $1$. Direct substitution in the finite coefficient formula (10), equivalently (12), gives

\[
\begin{array}{c|rrrr}
j&0&1&2&3\\\hline
\mathcal L(Q_j)&3027024&1330560&476280&120960
\end{array}.
\tag{16}
\]

All four values are nonzero. Thus none of the eight irreducible summands can be contained in the $SL_2$-stable kernel. By complete reducibility and multiplicity one, that kernel is zero. Source and target in (1) both have dimension $120$, proving the proposition.

Injection in lower degree follows by wedging a hypothetical killed source with a suitable basis vector until degree two; nonzero extension is obtained by isolating a nonzero basis coefficient. Top exterior pairing gives surjectivity in degree at least two. The first-power maps were already maximal rank, and powers $A^a$ with $a\ge3$ have degree above $16$. This proves the stated complete-power assertion at $r=6$.

## Remaining scope

The cluster identity (5) is uniform in even $r$. The residue proof of the critical square is established here only for $r=6$; it uses the multiplicity-free two-variable source. In $k=(r-2)/2$ variables, fivefold confluence suggests a fourth power of the top Dunkl product with parameter $-5$, but no multivariable operator identity or stable-kernel theorem for that power is asserted here.

A tempting general extension of first-power ideal descent is false: regularity of $\kappa$ and $D+\kappa j\notin\{0,\ldots,t-1\}$ do not by themselves exclude an $F_D$-stable kernel of $C_\kappa^t$. For example, at two variables, $\kappa=0,t=2,D=2$, the nonzero polynomial $(x_1-x_2)^2$ is killed by both $F_2$ and $(\partial_1\partial_2)^2$. This obstruction does not affect the explicit irreducible detection above.
