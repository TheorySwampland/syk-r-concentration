# Actual row constraints and the interpolation-width response

Date: 2026-10-28. Status: the explicit row formulas, parameter-independent descent theorem, actual image criterion for width, and differentiation obstruction below are proved; independent review is pending. No implication from every full kernel to rectangle width or to vanishing of all normal lifts is claimed.

The unit [entry](../ENTRY.md) was reread in full. This note complements [full-kernel-rectangle-descent.md](full-kernel-rectangle-descent.md) and [full-kernel-normal-jet.md](full-kernel-normal-jet.md). It tests the actual rows against the prescribed width contractions, retaining parameter dependence. No finite parameter instance, numerical rank, result-record edit, or commit is used.

## Full multiplier and normalization

Fix $p\ge2$, $N=3p-1$, and let $a_1,\ldots,a_N$ be distinct indeterminates. Put

$$
F_a(t)=\prod_{i=1}^N(t-a_i),\qquad
\Delta_I=\prod_{\substack{i<j\\i,j\in I}}(a_j-a_i),\qquad
r_I=\frac{\Delta_I^2}{\prod_{i\in I}F_a'(a_i)}.
\tag{1}
$$

Work first over $L=\mathbb C(a_1,\ldots,a_N)$. In the Boolean ring $T_N$, let $f=\sum f_i$, $P_p=\ker(f|(T_N)_p)$, $W_a=\sum_i a_i z_i$, and

$$
h(a)=\pi_pW_a^p.
$$

The full actual maps, in the two transpose conventions, are

$$
M_a:P_p\longrightarrow(T_N)_{2p},
\quad k\longmapsto h(a)k,
$$

$$
A_a:(T_N)_{p-1}\longrightarrow P_p,
\quad\beta\longmapsto\pi_p\star(h(a)\beta).
\tag{2}
$$

Their adjunction is the literal Boolean top pairing:

$$
\langle k,A_a\beta\rangle
=[z_{[N]}]\,k\,h(a)\,\beta.
\tag{3}
$$

Here coefficient pairings are bilinear over $L$, as required for algebraic transpose. Statements involving a norm later use the Hermitian coefficient metric after specializing the site parameters to real values.

A polynomial full-kernel section means a vector $k(a)\in\mathbb C[a]\otimes P_p$ satisfying $M_ak(a)=0$ identically. A pointwise scalar multiplier of $k$ is permitted, but does not change its normalized width over $L$.

The complete interpolation construction in the jet note associates a unique symmetric polynomial $P_a(X_1,\ldots,X_p)$ of separate degree at most $N-p=2p-1$ with

$$
k_I(a)=r_I(a)P_a(a_I).
\tag{4}
$$

The coefficients of $P_a$ lie in $L$ and generally depend on every site parameter. The interpolation variables $X$ and the coefficient parameters $a$ must remain distinct.

## What the primitive rows actually say

For a fixed $(p-1)$-subset $J$, write $Y=a_J$ and let $S=a_{J^c}$ be the complementary alphabet of size $2p$. Put

$$
F_Y(t)=\prod_{y\in Y}(t-y),\qquad
F_S(t)=\prod_{s\in S}(t-s).
$$

The ratio of the normalization factors is

$$
\frac{r_{J\cup\{i\}}}{r_J}
=\frac{F_Y(a_i)^2}{F_a'(a_i)}
=\frac{F_Y(a_i)}{F_S'(a_i)}
\qquad(i\notin J).
$$

Consequently the full primitive equation is exactly

$$
\boxed{
\frac{(fk)_J}{r_J}
=\sum_{s\in S}
\frac{F_Y(s)P_a(Y,s)}{F_S'(s)}
=\sum_{j=0}^{p-1}
h_j(S)[x^{2p-1+j}]
\bigl(F_Y(x)P_a(Y,x)\bigr)=0.}
\tag{5}
$$

The second equality is the polynomial Lagrange identity. Its upper limit follows from the complete width $2p-1$ in (4). The coefficient functions in the final expression may depend on $S$ through $a$; no coefficient separation is implied.

There is a useful positive subcase.

**Theorem.** Suppose $P(X)$ has coefficients in $\mathbb C$, independent of all site parameters, and separate degree at most $2p-1$. If $R_p[P](a)$ is primitive for all distinct parameters, then $P$ has separate degree at most $p-1$.

Indeed, fix $Y$ and vary the complementary alphabet $S$ in (5). The coefficients of the complete functions $h_j(S)$ are now independent of $S$. Since those complete functions have distinct homogeneous degrees, every displayed coefficient must vanish. Hence

$$
\deg_x\bigl(F_Y(x)P(Y,x)\bigr)\le2p-2.
$$

The monic factor $F_Y$ has degree $p-1$, so $\deg_xP(Y,x)\le p-1$. Symmetry gives the same bound in every variable. Polynomial continuation from the distinct locus proves the assertion.

This theorem is not valid with the word “independent” removed. In the general case (5) is one correlated moment equation per $J$, not the separate vanishing of its summands.

## The full product rows retain the same moving coefficients

The other equation defining a full kernel is also explicit. Relabel a $p$-subset of $S$ by $C$ and its complement in $S$ by $I=S\setminus C$. The ratio in (1), including the complement sign, gives

$$
\boxed{
\frac{(M_ak)_{J^c}}{r_J}
=
-\sum_{\substack{C\subset S\\|C|=p}}
\frac{
h_C(a)\,\prod_{c\in C}F_Y(c)\,P_a(S\setminus C)
}{
\prod_{c\in C,\ i\in S\setminus C}(c-i)
}
=0.}
\tag{6}
$$

For example, the sign follows from
$r_I/r_J=(-1)^{p-1}\prod_{c\in C}F_Y(c)/
\prod_{i\in I,c\in C}(i-c)$
and reversing the $p^2$ cross factors.

The actual coefficient in (6), before any coinvariant specialization, is

$$
h_C(a)
=p!\sum_{j=0}^{p}
\frac{(-1)^j j!}{(p+1)_j}
\sum_{\substack{K\subset C\\|K|=p-j}}
a_K\,e_j(a_{K^c}).
\tag{7}
$$

Both factorials from repeated Boolean raising and lowering have been included. Thus (6) is a specified divided-symmetrization row with its full parameter dependence. Replacing $P_a$ by a fixed polynomial, or replacing $h_C(a)$ by a coefficient depending only on $C$, would change the equation.

Equations (5)--(7), for every $J$, are precisely the primitive and full-product equations in this normalization. They do not yet split into the width contractions below.

## The exact image test for full rows to imply width

The companion descent note proves that (4) belongs to the rectangle span of separate width $p-1$ exactly when

$$
\mathcal W_{J,s}(k)
:=\sum_{i\notin J}
\frac{a_i^s\,k_{J\cup\{i\}}}
{\prod_{j\in J}(a_i-a_j)}
=0
\quad
\left(
|J|=p-1,\quad0\le s\le p-1
\right).
\tag{8}
$$

These are the Vandermonde exterior contractions, up to nonzero common row factors. In particular,

$$
\mathcal W_{J,s}(g(a)k)=g(a)\mathcal W_{J,s}(k)
\tag{9}
$$

for every scalar rational function $g$. A nonzero scalar multiplier cannot repair a failed width test.

The precise additional theorem needed from the actual full rows can be expressed as an actual image problem. Define

$$
v_{J,s}(a)=
\sum_{i\notin J}
\frac{a_i^s}{\prod_{j\in J}(a_i-a_j)}z_{J\cup\{i\}}
\in L\otimes(T_N)_p.
\tag{10}
$$

Since $k$ is primitive, $\mathcal W_{J,s}(k)=\langle\pi_pv_{J,s},k\rangle$. By the perfect pairing (3),

$$
\boxed{
\ker M_a\subseteq\bigcap_{J,s}\ker\mathcal W_{J,s}
\quad\Longleftrightarrow\quad
\pi_pv_{J,s}\in\operatorname{im}A_a
\text{ for every }J,s.}
\tag{11}
$$

In concrete terms, (11) asks for rational vectors $\beta_{J,s}(a)$ satisfying the specified equations

$$
\boxed{A_a\beta_{J,s}(a)=\pi_pv_{J,s}(a).}
\tag{12}
$$

The forward implication in (11) uses annihilator equals image for the transpose of the actual finite matrix over $L$. It does not replace $A_a$ by a matrix of the same size or assert that it is invertible. No construction of all the preimages in (12) is presently known.

One combination of the tests is supplied by primitiveness alone. If

$$
F_Y(t)=\sum_{s=0}^{p-1}d_s(Y)t^s,
$$

then

$$
\sum_s d_s(Y)v_{J,s}
=\sum_{i\notin J}z_{J\cup\{i\}}
=Lz_J,
\qquad
\sum_s d_s(Y)\pi_pv_{J,s}=0.
\tag{13}
$$

Thus the ordinary primitive row accounts for one correlated combination per $J$, as (5) also records. The other contraction rows cannot be obtained by treating those coefficients as independent.

## The specified contraction vectors are polarized coefficients at new weights

The right side of (12) has a useful exact interpretation. Fix $J,s$ and define new weights

$$
b_i^{J,s}=\frac{a_i^s}{F_Y(a_i)}
\quad(i\notin J);
$$

the values at indices in $J$ may be arbitrary. Regard $h(t)=\pi_p(\sum t_i z_i)^p$ as a polynomial in independent variables $t_i$. Then

$$
\boxed{
\pi_pv_{J,s}(a)
=\frac1{p!}
\left(\prod_{j\in J}\partial_{t_j}\right)
h(t)\bigg|_{t=b^{J,s}}.}
\tag{14}
$$

Only one Boolean factor remains after the $p-1$ distinct derivatives, and all terms using an index already in $J$ vanish by $z_j^2=0$.

Formula (14) does not solve (12). A polynomial kernel provides
$h(b)k(b)=0$, not a relation pairing the derivative in (14) with $k(a)$. Differentiating the genuine full kernel gives

$$
\left.
\sum_{E\subseteq J}
(\partial_{t_E}h(t))\,
(\partial_{t_{J\setminus E}}k(t))
\right|_{t=b^{J,s}}
=0.
\tag{15}
$$

The changed evaluation point and every source derivative in (15) remain. They cannot be replaced by the single desired term in (14). This is a concrete form of the parameter-transport obligation.

## A necessary scalar row and a moving primitive example

The full rows do imply the weighted top-lowering equation

$$
\boxed{f_a^pk(a)=0.}
\tag{16}
$$

Indeed, test $M_ak=0$ against $L^{p-1}$. The primitive Hodge identity gives
$[z_{[N]}]h\,k\,L^{p-1}
=(-1)^p(p-1)!\langle h,k\rangle$.
Since $k$ is primitive,
$\langle h,k\rangle=\langle W_a^p,k\rangle=f_a^pk$.

Every normalized rectangle vector also satisfies (16). One direct proof uses a Schur basis $s_\lambda$, $\lambda\subseteq((p-1)^p)$, and Cauchy--Binet for

$$
\sum_{|I|=p}r_I\,a_I\,s_\lambda(a_I).
$$

The resulting $p\times p$ moment determinant has first-row entries
$\sum_i a_i^{\lambda_j+p-j+1}/F_a'(a_i)$.
Their exponents are at most $2p-1\le N-2$, so the entire first row is zero by Lagrange interpolation. Multiplication by scalar coefficients in $L$ preserves this identity.

This also gives an explicit limitation of the primitive-only descent argument. For distinct real weights, the actual moving section $h(a)$ is primitive and nonzero, while

$$
f_a^ph(a)
=\langle W_a^p,h(a)\rangle
=\|h(a)\|^2>0.
\tag{17}
$$

It therefore fails the rectangle-width conditions. This section is not a full kernel, precisely because it fails the necessary full row (16). It is not a counterexample to the desired full-kernel implication; it shows why the parameter-independent hypothesis in the earlier theorem cannot simply be omitted.

## Source derivatives are unavoidable for a nonzero polynomial kernel

There is no nonzero parameter-independent vector killed by every $M_a$:

$$
\boxed{\bigcap_{a\ {\rm distinct}}\ker M_a=\{0\}.}
\tag{18}
$$

The vectors $W_a^p$ span $(T_N)_p$, since their squarefree parameter monomials are independent, so $h(a)$ spans $P_p$. If $u\in P_p$ were killed by all $h(a)$, it would be killed by every primitive multiplier, including $\overline u$. But

$$
[z_{[N]}]u\,\overline u\,L^{p-1}
=(-1)^p(p-1)!\|u\|^2
$$

is nonzero for $u\ne0$, a contradiction. Restriction to distinct parameters does not change the span, by polynomial continuation.

There is likewise no common constant kernel for $A_a$. Products of two primitive vectors span $(T_N)_{2p}$: for any $2p$-subset, pair its indices and square the product of pair differences. The result is $(-2)^p$ times that subset monomial. Equation (3) and the perfect top pairing then prove the assertion.

It follows that no nonzero polynomial kernel submodule for either family can be stable under all parameter partial derivatives. Otherwise a nonzero vector of least polynomial degree could be differentiated to a lower-degree kernel vector, eventually producing a nonzero constant kernel. Equivalently, a hypothetical nonzero kernel section must have an iterated source derivative leaving the kernel; for a section of least degree, some first derivative already does so.

This statement concerns the actual family. It is not an identification of ordinary parameter differentiation with the canonical square-normal response. It explains why dropping source jets from (15) is an additional assertion, not a consequence of polynomial kernel origin.

## What has and has not crossed the bridge

For parameter-independent normalized sources, the primitive equations force rectangle width, and the exact full action then gives a constant rectangle kernel. For general moving sources, the width question is exactly the specified actual-image problem (12). Scalar rescaling leaves its obstruction unchanged.

Once a rectangle kernel has been extracted, the converse in [the descent note](full-kernel-rectangle-descent.md) supplies a genuine polynomial full-kernel lift already. Therefore full-kernel origin is not an extra condition on that class of rectangle sources. The stronger all-multiplier identities $\Theta_\eta(Q)=0$ still require the complete transverse-response matching in [the normal-jet note](full-kernel-normal-jet.md), including its normalization and source corrections.

No full-row factorization proving all the image inclusions (12), and no theorem matching those transverse responses to zero, is established here. These are two distinct missing implications. The ordinary torsion theorem and the faithful source detector on the forward rectangle branch do not remove either condition.

The new [first-placement calculation](gamma-first-placement.md) supplies a concrete target for the latter comparison: under its stated hypothesis $\gamma_n=0$, $n\ge4$, the normalized first rectangle candidate has a nonzero canonical lift $\Theta_{a_0^n}$. Its converse polynomial full-kernel lift would therefore have identically vanishing full-row jets but that specified nonzero transverse normalization response. This is conditional on the unresolved scalar hypothesis, not a constructed counterexample. It shows exactly why any proposed identification of the two responses must retain, and compute, the moving-source correction.
