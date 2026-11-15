# Deep body ideals still retain the full eta-shadow obstruction

Date: 2026-11-15. Status: the exact shadow minimum and the eta-closed families below are proved uniformly through body-ideal power $h-3$, pending independent review. They delimit what the new growing ideal floor can imply without the remaining actual compound equations. They do not exhibit an actual compound kernel or an RC counterexample.

The [entry](../ENTRY.md) was reread in full. The inputs are the accepted [sharp spectator-shadow theorem](../../syk-r-charge-concentration-3/work/eta-fourth-shadow.md) and [body-ideal interface](../../syk-r-charge-concentration-3/work/eta-body-ideal-shadow.md). The present argument extends the latter from the first ideal power to an entire range of powers; it does not reprove the shadow theorem. The [growing raw-kernel floor](raw-growing-ideal-layer.md) is retained with its full physical scope. No finite physical parameter enumeration or numerical rank is used.

## Actual ideal power and eta target

Put $q=2h+1\ge9$, let $U$ have dimension $q$, and set

$$
A=\Lambda^2U,\qquad a=\binom q2,\qquad
Z=E\otimes H_2,\qquad \dim E=q+1,\qquad
W=Z\oplus\mathbb Cz.
$$

Here $E$ is symplectic, and the three actual invariant body two-forms span

$$
\mathcal L=\langle B_+,B_0,B_-\rangle,\qquad
\mathfrak I=(\mathcal L).
$$

For $1\le k\le h$, write the literal exterior source subspace

$$
J_k=(\mathfrak I^k)^{q-1}
=\mathcal L^k\wedge\Lambda^{q-1-2k}Z.
\tag{1}
$$

For a coefficient span $S\subset J_k$, the full eta-evaluation rank is

$$
R(S)=\dim(S\wedge\Lambda^4W)
=\dim(S\wedge\Lambda^4Z)+\dim(S\wedge\Lambda^3Z).
\tag{2}
$$

Both spectator terms in (2) are retained. Denote its sharp unrestricted minimum at dimension $t$ by $B_q(t)$, as in the cited shadow theorem.

## Every numerical minimum survives through power \(h-3\)

The actual conic form $B_+$ is nondegenerate on the half-space $Z_+=E\otimes e_+$, of dimension $q+1=2h+2$. For every

$$
1\le k\le h-3,
$$

symplectic Lefschetz gives a surjection

$$
\boxed{
B_+^k:\Lambda^{q-3-2k}Z_+
\twoheadrightarrow\Lambda^{q-3}Z_+.
}
\tag{3}
$$

Indeed the target degree is $2h-2$, and the symplectic middle degree is $h+1$. The surjective condition for a $k$th power is $2h-2\ge h+1+k$, exactly the displayed range. At $k=h-3$ this is the central Lefschetz isomorphism from degree four.

Choose any nonzero decomposable $\gamma\in\Lambda^{q-3}Z_+$ and put $B=\operatorname{supp}\gamma$. Equation (3) gives $\gamma=B_+^k\xi$ for an actual exterior form $\xi$. Hence

$$
\boxed{\gamma\wedge\Lambda^2(Z/B)\subset J_k.}
\tag{4}
$$

The quotient $Z/B$ has dimension $q+5$. Up to its fixed determinant factor, Hodge duality identifies a two-form space in that quotient with a degree-$(q+3)$ form space. The sharp spectator theorem realizes every minimum $B_q(t)$, $1\le t\le a$, by an initial colex space on precisely that many directions. Taking its inverse Hodge image inside (4) retains the actual spectator contribution (2).

Thus the exact minimum remains unchanged:

$$
\boxed{
\min_{\substack{S\subset J_k\\\dim S=t}}R(S)=B_q(t),
\qquad
1\le k\le h-3,\quad1\le t\le\binom q2.
}
\tag{5}
$$

The lower inequality is the accepted theorem for arbitrary coefficient spans; (4) constructs equality inside the actual deeper ideal. This is stronger than a comparison of ambient dimensions: every rank in the entire auxiliary range still attains its sharp eta-shadow minimum.

The familiar beta equality spaces and the first nonminimum pencil geometries are also retained in (4). Generic eta may independently exclude them through the accepted support and border-rank arguments. Their presence here means that ideal-power membership alone has not improved that prior pruning.

## Every eta still has a large closed subspace in the deep ideal

The mixed actual body form $B_0$ is nondegenerate on all of $Z$, whose symplectic middle degree is $q+1=2h+2$. Its $k$th power is injective from degree $q-1-2k$ to degree $q-1$ for every $k\le h$. Define

$$
J_k^0=B_0^k\Lambda^{q-1-2k}Z\subset J_k.
$$

Then

$$
\boxed{\dim J_k^0=\binom{2q+2}{q-1-2k}.}
\tag{6}
$$

For any full $\eta\in\Lambda^qW$, let

$$
K_\eta^{(k)}=\{\alpha\in J_k^0:\eta\wedge\alpha=0\}.
$$

The actual target is $\Lambda^{2q-1}W$, of dimension $\binom{2q+3}{4}$. Consequently

$$
\dim K_\eta^{(k)}
\ge\binom{2q+2}{q-1-2k}-\binom{2q+3}{4}.
\tag{7}
$$

Throughout $k\le h-3$, the source degree in (6) is between six and the binomial middle. Therefore

$$
\binom{2q+2}{q-1-2k}\ge\binom{2q+2}{6}.
$$

The exact ratio

$$
\frac{\binom{2q+2}{6}}{\binom{2q+3}{4}}
=\frac{(2q-1)(2q-2)(2q-3)}{30(2q+3)}
\ge\frac{136}{21}>6
\qquad(q\ge9)
$$

is the same symbolic inequality used in the first-power interface. Combining it with (7) yields

$$
\boxed{
\dim K_\eta^{(k)}
>5\binom{2q+3}{4}
\ge5\binom q2>a
\qquad\text{for every }\eta.
}
\tag{8}
$$

In particular, for every $1\le t\le a$ there is a positive-dimensional family

$$
\boxed{\operatorname{Gr}(t,K_\eta^{(k)})}
\tag{9}
$$

of distinct coefficient spans of dimension $t$ lying in the actual deep body ideal and killed by that same full eta. The dimension is $t(\dim K_\eta^{(k)}-t)$; it counts spans themselves, not multiple tensors representing one span.

On the accepted generic eta open, those spans automatically obey its support and border-rank exclusions. Choosing $t\ge4$ also respects the numerical coefficient-rank floor for an actual raw source. Neither fact imposes the missing ordinary-compound equation on these constructed spans.

## Consequence for the new growing floor

The proved generic raw kernel lies in $A\otimes J_{k(h)}$, where

$$
k(h)=\max\{3,\lfloor(h/2^{48})^{1/17}\rfloor-1\}.
$$

For every $h\ge6$, one has $k(h)\le h-3$. The constant term has that property, and the root term does as well because $(h-2)^{17}\ge h$ in this range. Hence both (5) and (8) apply to the ideal appearing in the new raw-kernel theorem throughout this unbounded range.

The conclusion is precise. The growing ideal floor is a complete actual exclusion of many body channels, but replacing its remaining compound kernel by all of $A\otimes J_{k(h)}$ would still allow every sharp numerical eta-shadow minimum and eta-closed coefficient spans of every auxiliary rank. Even an ideal floor as deep as $h-3$ would retain these two obstructions.

No constructed span in (9) is asserted to be the coefficient span of a vector satisfying $\Lambda^2\Omega\,x=0$. The actual first-image intersection, antisymmetric lift, and coefficient dependence remain available constraints and are exactly what an improved eta argument must use. The endpoint powers $h-2,h-1,h$ are not classified by (5); no conclusion about them follows by extending the conic surjectivity beyond its valid range.

This result changes the next useful question from improving an ideal-only shadow estimate to controlling the actual coefficient-span image inside that ideal, or proving a sufficient weighted-kernel theorem. It does not weaken the growing-floor injection theorem and does not provide a generic RC counterexample.

## Large primitive types exceed even the full eta target

There is also a limitation on replacing the coarse quartic budget by a more flexible span-image argument. The entire raw eta map has target dimension

$$
D_\eta=\binom q2\binom{2q+3}{4}
=h(2h+1)\binom{4h+5}{4}.
$$

The primitive physical type has dimension

$$
w_c=\dim V_{\operatorname{Sp}_{2h+2}}(1^{2c})
=\binom{2h+2}{2c}-\binom{2h+2}{2c-2}.
$$

The following sufficient comparison is uniform in both labels:

$$
\boxed{
h\ge512,\qquad4\le c\le\lfloor h/2\rfloor
\quad\Longrightarrow\quad w_c>D_\eta.
}
\tag{10}
$$

To prove it, put $r=h+1$ and

$$
f_j=\binom{2r}{j}-\binom{2r}{j-2}
=\frac{r-j+1}{r+1}\binom{2r+2}{j},
\qquad0\le j\le r.
$$

The two positive factors in the last expression are log-concave, so the minimum on $8\le j\le r$ occurs at an endpoint. For $r\ge21$,

$$
\frac{\binom{2r+2}{r}}{\binom{2r+2}{8}}
\ge\frac{\binom{2r+2}{10}}{\binom{2r+2}{8}}
=\frac{(2r-6)(2r-7)}{90}\ge r-7,
$$

where the last difference after multiplication by $90$ is $4(r-8)(r-21)\ge0$. Hence $f_r\ge f_8$ and $w_c=f_{2c}\ge f_8$ throughout (10).

For $h\ge14$,

$$
f_8=\frac{h-6}{h+2}\binom{2h+4}{8}
\ge\frac{(3h/2)^8}{2\cdot8!}.
$$

The binomial product uses its smallest numerator factor $2h-3\ge3h/2$. Meanwhile, for $h\ge5$,

$$
D_\eta\le3h^2\frac{(5h)^4}{24}=\frac{625}{8}h^6.
$$

The former bound exceeds the latter when
$3^6h^2>2^{13}5^5\cdot7$.
For every $h\ge512$, this follows from the exact integer inequality
$3^6\cdot2^5=23328>21875=5^5\cdot7$.
This proves (10) without evaluating a physical compound.

If any one of those actual primitive multiplicity kernels is nonzero, its full physical tensor factor already has dimension at least $w_c$. Thus no eta can be injective on that raw channel, irrespective of a refined coefficient-span parameterization. Any strategy requiring injection on the full raw kernel must completely remove those channels by an actual-net argument.

This is a necessary condition for that eta-injection strategy, not a necessity theorem for every possible proof of RC. It neither asserts that such an actual generic multiplicity kernel exists nor replaces the full incoming cohomological quotient. It explains why the surviving large primitive factors remain a substantive target even after an unbounded initial-layer exclusion.
