# The actual higher-contraction differential

Date: 2026-10-28. Status: the cubic map, the complete higher primitive recursion, the source and target gradings, the actual polar-cycle test, and the uniform cubic-source exclusion below are proved. The remaining higher critical quotient is not determined. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The [Jacobian degeneration](direct-principal-jacobian-degeneration.md), [vector-field rigidity criterion](vector-field-rigidity.md#general-degree-criterion), [critical first-homology bound](jacobian-critical-row-dimension.md), and [bottom polar boundary](jacobian-bottom-polar-boundary.md) are inputs. No finite parameter case or numerical rank is used. The same full generic C determines every contraction and every gradient throughout.

The concrete new consequence is that, for every odd $q\ge25$ at $N=3q+3$, the actual cubic incoming map to $H_1(\mathcal J_C;E)_{2q+1}$ is zero. Its source vanishes by a uniform generic Jacobian-injectivity theorem. The target is nonzero and its final term is zero by the actual polar-boundary theorem. Hence some effective contraction order at least five must act nontrivially in its elimination.

## The complete polar differential

Let $q\ge3$ be odd, $E=\Lambda V$, and use the two physical copies x,y. Retain

$$
P_t=\frac{C(x+t y)-C(x-t y)}{2t}
=\sum_{s=0}^{(q-1)/2}t^{2s}C^{[2s+1]}.
\tag{1}
$$

Write

$$
D_r=M_{C^{[r]}}\quad(r\text{ odd}),
\qquad D_r=0\quad(r>q).
\tag{2}
$$

Each $C^{[r]}$ has x-degree $q-r$, y-degree r, and odd total physical degree q. Thus

$$
D_rD_s+D_sD_r=0
\quad(r,s\text{ odd}).
\tag{3}
$$

In particular $D_1^2=0$ and each $D_r$ anticommutes with $D_1$. The leading differential $D_1$ is the full correlated Jacobian Koszul differential after the Hodge conversion recorded in the input note.

Filter the actual $P_1$-complex by y-degree. The filtration is finite. Its first nonzero differential is $D_1$; later effective differentials have odd normal orders $3,5,\ldots$. The exchange involution $\sigma(y)=-y$ anticommutes with every $D_r$. An effective differential of normal order r changes the exchange sign by $(-1)^r$, so even normal orders are zero. Equivalently one can use $s=t^2$ in (1); the nth perturbation differential has effective normal order $2n+1$.

The term “effective” includes all lower-order primitive corrections. It does not mean multiplication by the one raw polar form of that order.

## The cubic map in the ordinary Koszul convention

Let $J_i=\iota_{e_i^*}C$ and

$$
K_i=E(-(q-1)i)\otimes\Lambda^iV^*.
$$

Let $\partial_v$ denote contraction of a formal Koszul exterior generator by $v\in V$. For an ordered subset $I=\{i_1<\cdots<i_r\}$, use reverse order in both contractions and put

$$
\mathfrak d_r(a\otimes\eta)
=\sum_{|I|=r}
(\iota_{e_{i_r}^*}\cdots\iota_{e_{i_1}^*}C)a
\otimes
\partial_{e_{i_r}}\cdots\partial_{e_{i_1}}\eta.
\tag{4}
$$

For odd r, the coefficient in parentheses has even degree. Thus $\mathfrak d_1$ is the ordinary Jacobian Koszul differential, and the operators in (4) anticommute pairwise.

Suppose a term has exterior coefficient degree k, Koszul degree i, and internal degree $w=k+(q-1)i$. Its y-degree is $N-i$. The Hodge complement sends wedge by $y_I$ to $(-1)^{r(i-1)}$ times the reverse contraction in (4); moving those y-generators past a contributes $(-1)^{rk}$. For odd r their product is $(-1)^{k+i-1}$. Conjugating by the input note's degreewise normalization

$$
(-1)^{wi+i(i-1)/2}
$$

therefore sends

$$
\boxed{D_{2s+1}\longmapsto(-1)^s\mathfrak d_{2s+1}.}
\tag{5}
$$

The internal degree change is $-2sq$, so its parity does not alter the normalization. In this convention the full transported family is

$$
\mathfrak d_1-t^2\mathfrak d_3+t^4\mathfrak d_5-\cdots.
\tag{6}
$$

Consequently the first higher map is literally

$$
\boxed{
\Delta_3:H_i(\mathcal J_C;E)_w
\longrightarrow H_{i-3}(\mathcal J_C;E)_{w-2q},
\qquad [z]\longmapsto[-\mathfrak d_3z].
}
\tag{7}
$$

It is well-defined because $\mathfrak d_1\mathfrak d_3+\mathfrak d_3\mathfrak d_1=0$. Changing z by a $\mathfrak d_1$-boundary changes its image by another such boundary. Formula (7) uses the actual triple contractions of C, not an arbitrary map with those dimensions.

## The fifth-order map needs a primitive

It is simplest to state the recursion first in the physical convention (2), where no Hodge signs enter. Let $z_0$ be a $D_1$-cycle. Its cubic image vanishes in $D_1$-homology exactly when there is an actual primitive $z_1$ satisfying

$$
D_1z_1=-D_3z_0.
\tag{8}
$$

The fifth-order obstruction is

$$
\boxed{\Delta_5[z_0]=[D_5z_0+D_3z_1],}
\tag{9}
$$

on the page after the cubic differential. The displayed expression is a $D_1$-cycle: using (3) and (8),

$$
D_1(D_5z_0+D_3z_1)
=-D_3D_1z_1=D_3^2z_0=0.
$$

Changing $z_1$ by a $D_1$-cycle changes (9) by an incoming cubic image, exactly the ambiguity already quotiented on that page. Thus bare multiplication by $C^{[5]}$ is not the fifth-order page map on all cubic-null classes.

In the ordinary Koszul convention, (8)–(9) become

$$
\mathfrak d_1z_1=\mathfrak d_3z_0,
\qquad
\Delta_5[z_0]=[\mathfrak d_5z_0-\mathfrak d_3z_1].
\tag{10}
$$

If the fifth-order image is also zero, choose $z_2$ with

$$
D_1z_2=-(D_5z_0+D_3z_1).
$$

Then the next obstruction is

$$
\boxed{\Delta_7[z_0]=[D_7z_0+D_5z_1+D_3z_2].}
\tag{11}
$$

Even when $q=5$ and $D_7=0$, the last two terms remain. The stopping point of the raw polar expansion is not a stopping point of the effective differential calculation.

## All later corrections and their degrees

For a prospective lift

$$
z(t)=\sum_{n\ge0}t^{2n}z_n,
$$

define the order-n residual

$$
R_n=\sum_{s=1}^{\min(n,(q-1)/2)}D_{2s+1}z_{n-s}.
\tag{12}
$$

The successive conditions are

$$
D_1z_0=0,
\qquad D_1z_n=-R_n.
\tag{13}
$$

If (13) holds through $n-1$, equations (3) make $R_n$ a $D_1$-cycle. Its class, with the lower-page image ambiguities retained, is the actual effective order-$(2n+1)$ differential. This describes every primitive correction, including those after the last nonzero raw contraction.

If $z_0$ has bidegree $(k,r_y)$ in x,y, then $z_n$ has bidegree

$$
(k-2n,r_y+2n).
\tag{14}
$$

Thus the lifts are finite in any fixed bidegree. In the Koszul convention they have indices

$$
(i-2n,w-2nq),
$$

and the obstruction has indices

$$
\boxed{
\Delta_{2n+1}:(i,w)\longrightarrow
(i-2n-1,w-2nq).
}
\tag{15}
$$

Every lift has the same exchange sign as $z_0$; the obstruction has the opposite sign. Equations (12)–(15) give page maps on the successive subquotients, not separately defined maps on every initial Koszul class.

## The actual tensor cycles pass the obstruction tests

For actual principal cycles $C\alpha=C\beta=0$, set

$$
z_{\alpha\beta}(t)=\alpha(x+t y)\beta(x-t y).
\tag{16}
$$

It satisfies $P_tz_{\alpha\beta}(t)=0$ literally. Write $z_{\alpha\beta}(t)=\sum_m t^m z_m$. Each coefficient equation is

$$
\boxed{
D_1z_m+D_3z_{m-2}+D_5z_{m-4}+\cdots=0,
}
\tag{17}
$$

where negative indices mean zero. Its even and odd t-parts separately satisfy this system.

For example, if a chosen exchange component has its first possibly nonzero coefficient $z_\ell$, then

$$
D_3z_\ell=-D_1z_{\ell+2},
$$

and, with this actual primitive,

$$
D_5z_\ell+D_3z_{\ell+2}=-D_1z_{\ell+4}.
\tag{18}
$$

All later tests vanish in the same way using (17). These equations test the actual images on the polarized tensor-square representatives while retaining the same C in every term.

They do not assert that the raw $z_\ell$ is a nonzero permanent symbol. It may be a Jacobian boundary, or may disappear through an incoming higher differential; changing the full representative can move its first nonzero filtered symbol. Nonzero tensor classes have a nonzero final filtered symbol because the physical filtration is finite, but its position is not determined by (17) alone.

For full generic C with $N=2p+q+1$ and $H_C^{<p}=0$, the [actual first polar-boundary theorem](jacobian-bottom-polar-boundary.md) subtracts the full boundary $2tP_t\zeta_{\alpha\beta}$ and removes the y-degree-zero and y-degree-one symbols. It proves that the critical dual positions $j=0,1$ have zero final term. That input is stronger than the raw obstruction-null equations (17); it retains all odd boundary tails rather than subtracting only $D_1\zeta$.

## The critical first-homology source

At $N=3q+3$, the dual critical row has entries

$$
H_j(\mathcal J_C;E)_{qj+q+1}.
$$

An effective odd order r maps this row out to indices

$$
(j-r,\ q(j-r)+2q+1).
\tag{19}
$$

Its possible incoming source for the position j is a subquotient of

$$
\boxed{
H_{j+r}(\mathcal J_C;E)_{q(j+r)+1}.
}
\tag{20}
$$

The source has exterior coefficient degree $j+r+1$. For $j=1$, there is no outgoing effective map, since $r\ge3$. The first incoming map is therefore exactly

$$
\boxed{
\Delta_3:
H_4(\mathcal J_C;E)_{4q+1}
\longrightarrow H_1(\mathcal J_C;E)_{2q+1}.
}
\tag{21}
$$

Its source has coefficient degree five and positive exchange sign; its target has negative exchange sign, since N is even. Later possible incoming sources have the form

$$
H_{r+1}(\mathcal J_C;E)_{q(r+1)+1},
\qquad r=5,7,\ldots,
\tag{22}
$$

with coefficient degree $r+2$. Degree constraints allow only $r\le N-3$. The page maps in (22) include the primitive corrections in (12), even if $r>q$.

## A uniform vanishing theorem for the cubic source

**Theorem.** For every odd $q\ge25$ and $N=3q+3$, on a nonempty open of the full coefficient space,

$$
\boxed{
V^*\otimes E_5\longrightarrow E_{q+4},
\qquad (\eta_i)_i\longmapsto\sum_i\eta_iJ_i
\quad\text{is injective}.}
\tag{23}
$$

Consequently the actual source in (21) is zero.

**Proof.** Apply the saved [general vector-field criterion](vector-field-rigidity.md#general-degree-criterion) with physical derivation degree $k=4$. Its parameter dimension modulo Euler fields is

$$
r_{N,4}=N\binom N5-\binom N4,
$$

and its sufficient codimension bound is

$$
b_{N,q,4}
=\min\left\{\binom{3q-3}{q-1},\binom{2q-1}{q}\right\}.
\tag{24}
$$

Both binomials dominate $\binom{2q-2}{q-1}$, so

$$
b_{N,q,4}\ge\frac{4^{q-1}}{2q-1}.
\tag{25}
$$

For every real $q\ge24$, the elementary estimate $2^q\ge q^5$ holds: the logarithm of their ratio is increasing there, and at 24 the inequality is $2^9>3^5$ after cancelling $2^{15}$. Therefore

$$
b_{N,q,4}\ge\frac{q^9}{8},
\qquad
r_{N,4}<\frac{N^6}{120}\le\frac{(4q)^6}{120}.
\tag{26}
$$

The first quantity exceeds the second whenever $15q^3>4096$, in particular throughout $q\ge24$. These are scalar inequalities for the complete symbolic range, not exterior rank checks. The criterion consequently gives

$$
C\Theta(C)=0\quad\Longrightarrow\quad
\Theta=\Theta_\phi,
\qquad\phi\in E_4,
\tag{27}
$$

on a nonempty full coefficient open.

Generic multiplication $C:E_4\to E_{q+4}$ is injective in this range. One may use the established lower gap through q; alternatively extend a concentration witness from dimension $3q+2$ by one unused variable and apply upper semicontinuity in degree four. There is no incoming principal boundary because $4<q$.

If $\sum_i\eta_iJ_i=0$, the actual derivation $\Theta=\sum_i\eta_i\iota_i$ has degree four and satisfies (27). Its Euler form gives $\Theta(C)=q\phi C=0$, so $\phi=0$ by that injectivity. Hence $\Theta=0$ and every $\eta_i=0$. This proves (23). $\square$

The passage from (23) to the Koszul source is literal. If a positive-degree Koszul chain $z\in E_5\otimes\Lambda^iV^*$ is a cycle, extract the coefficient of each $(i-1)$-subset in $\mathfrak d_1z=0$. It is a relation $\sum_j J_j a_j=0$ with $a_j\in E_5$. Equation (23) makes each coefficient zero, and every coefficient of z occurs in one such relation. Thus

$$
\boxed{
\ker\bigl(\mathfrak d_1:E_5\otimes\Lambda^iV^*
\longrightarrow E_{q+4}\otimes\Lambda^{i-1}V^*\bigr)=0
\quad(i>0).
}
\tag{28}
$$

In particular

$$
\boxed{H_4(\mathcal J_C;E)_{4q+1}=0
\qquad(q\ge25\text{ odd},\ N=3q+3).}
\tag{29}
$$

## A later effective contraction is genuinely necessary

The [uniform dimension theorem](jacobian-critical-row-dimension.md) proves

$$
H_1(\mathcal J_C;E)_{2q+1}\ne0
\qquad(q\ge5\text{ odd},\ N=3q+3)
\tag{30}
$$

for every actual C. The [polar-boundary theorem](jacobian-bottom-polar-boundary.md) proves that its final critical term is zero for full generic C at this wall, without assuming RC.

For odd $q\ge25$, (29) removes its only cubic incoming source, while its Koszul degree one permits no outgoing higher map. Therefore its entire nonzero first-page group survives the cubic transfer. To reach its proved zero final term, at least one of the actual effective maps (22), of order at least five, must have nonzero image into the successive quotient of that group.

This establishes a genuine requirement on the higher-contraction mechanism. It does not identify the first nonzero later order, prove that any one raw $C^{[r]}$ is surjective, or eliminate the higher critical positions that can contain the actual tensor-square defect. The primitive system (12) remains necessary for those questions.
