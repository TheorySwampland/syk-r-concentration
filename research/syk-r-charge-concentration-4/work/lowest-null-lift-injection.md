# Every lowest null-power lift has an injective primitive node

Date: 2026-11-15. Status: the uniform body injection for every null power is proved below, pending independent review. The final row-product calculation is an exact conditional interface and dimension constraint; no all-terminal or RC conclusion is asserted.

The [entry](../ENTRY.md) was reread in full. The complete [CI branching and third-operator action](ci-mixed-body.md), the [first lower-lift injection](primitive-null-lift-injection.md), and the [two-plane annihilator gap](body-middle-two-plane.md) are accepted inputs. No finite physical parameter instance or numerical rank is computed.

## The whole lowest lift space

Let $M=M_{s,2c}$, with $s\ge0$, $c\ge1$, and middle degree $m=s+c$. For every integer $r\ge0$, define

$$
Q_r=\operatorname{Ann}_M(z^{r+1})_{s-r}.
\tag{1}
$$

The convention is that a negative body degree is zero. In the actual normalized CI basis, the complete space in (1) is

$$
\boxed{
Q_r=\operatorname{span}\left\{
b_{0,\mu-c-r}^{\mu,c}:c+r\le\mu\le s+c
\right\},
\qquad\dim Q_r=\max(s-r+1,0).
}
\tag{2}
$$

Indeed, the CI component $(\mu,j)$ has rectangle bounds $\mu+j,\mu-j$ and grading shift $s+c-\mu$. A vector in actual degree $s-r$ has local exponents $i,k$ satisfying $i+k=\mu-c-r$. The condition $z^{r+1}=0$ requires $k\ge\mu-j-r$. Combining these inequalities gives $j\ge c+i$. Since $j\le c$ and $i\ge0$, necessarily $j=c$, $i=0$, and $k=\mu-c-r$. Its nonnegativity gives the lower bound in (2). Thus no additional lowest lift is omitted.

## Uniform primitive injection

For every nonnull node $f=x+ty$, $t\ne0$, the actual map

$$
\boxed{
J_{f,r}:Q_r\longrightarrow M_m/fM_{m-1},
\qquad Q\longmapsto[y^{c+r}Q]
\quad\text{is injective}.}
\tag{3}
$$

When $r>s$, the domain is zero. For $r=0$, the map is an isomorphism between two $(s+1)$-dimensional spaces. For $r=1$, it is the previously proved lower-lift injection; (3) treats all higher powers in the same actual body representation.

Let $F$ be the flavor lowering operator, with $[F,x]=2y$, $[F,y]=z$, and $[F,z]=0$. It preserves degree and commutes with $z$, so it preserves the entire space $Q_r$. Set $\alpha=t/2$ and $g=\exp(\alpha F)$. Then

$$
g^{-1}fg=x-\alpha^2z=:f_0,
\qquad g^{-1}yg=y-\alpha z.
\tag{4}
$$

Conjugation therefore identifies the rank of (3) with that of

$$
Q_r\longrightarrow M_m/f_0M_{m-1},
\qquad Q\longmapsto[(y-\alpha z)^{c+r}Q].
\tag{5}
$$

The actual quotient by $f_0$ has one line in each balanced CI component $(\nu,0)$, $c\le\nu\le s+c$, and none in the unbalanced components. The balanced quotient line is represented by $z^\nu$; it is nonzero because $x=\alpha^2z$ modulo $f_0$.

## The extreme CI coefficient never cancels

Start with the basis vector indexed by $\mu$ in (2). A left $y$ step lowers the CI imbalance by one. A right step raises it by one; upward and downward steps change $\mu$ by one and preserve imbalance; multiplication by $z$ preserves both indices.

Reaching a balanced component requires at least $c$ left steps. With $c+r$ total steps, the final balanced component consequently satisfies

$$
\nu\ge\mu-r.
\tag{6}
$$

Equality in (6) requires exactly $c$ left steps and $r$ downward steps, with no right step, upward step, or $z$ factor. Thus the component $(\mu-r,0)$ comes solely from $y^{c+r}$ in (5).

All orders of these $c$ left and $r$ downward steps are valid. Initially the $z$ exponent is $r$ below the top of its CI rectangle. A left step increases the exponent and the rectangle's top by one, keeping this gap unchanged. A downward step decreases the top by one without changing the exponent, decreasing the gap by one. At each intermediate point the gap is the number of downward steps still to occur, so it is nonnegative. The $x$ exponent remains zero. Also $\mu\ge c+r$ ensures that every downward step begins at a component strictly above the lower $\mu=c$ boundary.

The actual coefficients used in these paths are

$$
L_{\mu,j}=-\frac{c+j}{2(\mu+j)},\qquad
V_{\mu,j}=-\frac{(\mu-c)(\mu+c+1)}
{2(\mu+j)(\mu-j)(\mu-j+1)}.
\tag{7}
$$

Every left or downward coefficient on an allowed path is negative and nonzero. At a downward step, $\mu>c$ and $\mu-j>0$, so none of its denominators or numerator factors vanishes. Therefore every path contributing to the extreme balanced component has the same sign $(-1)^{c+r}$ and nonzero magnitude.

Equivalently, if $\mathscr W_{c,r}$ is the finite set of words having $c$ left letters and $r$ down letters, the extreme coefficient is exactly

$$
\boxed{
\Gamma_{\mu,c,r}=
\sum_{w\in\mathscr W_{c,r}}
\prod_{\text{steps of }w}\text{the corresponding coefficient in (7)},
\qquad(-1)^{c+r}\Gamma_{\mu,c,r}>0.
}
\tag{8}
$$

The product is evaluated at the successive actual CI indices along the word. Every word is retained; no component or boundary is replaced by a formal unlimited path.

Select the target rows $\nu=c,\ldots,s+c-r$ and source columns $\mu=c+r,\ldots,s+c$. Equation (6) makes this square submatrix triangular, and (8) makes every diagonal entry nonzero. This proves (5), hence (3), uniformly in all stated parameters.

## Conditional interface for a higher terminal repair

The body theorem (3) is unconditional. Its use in a higher full-source argument still requires actual auxiliary support, source elimination, and a corrected normal exposing this map.

One exact prospective interface can be stated without assuming those missing steps. Suppose a repaired terminal source of length at most $r$ has its top output killed by $z^{r+1}$ and its root output killed by $z^r$, and suppose the actual full source and repair have already been confined to a consecutive active tail of size $c+r$. Put

$$
Z=z^{r+1}W,
\qquad P=DZ.
$$

The homogeneous top and root equations then give, on every tail row,

$$
f_jP_{ij}+zP_{i,j-1}=0,
\qquad P_{i,b-1}=P_{i,l}=0.
\tag{9}
$$

The initial zero in (9) requires the full support statement; it must not be inferred merely from an upper-row calculation. The row entries have actual degree $m+r+1$. If the literal prefix product of degree $c+r-1$ is injective on the endpoint null annihilator, it kills the last possible row entry, and the same product kills every preceding entry by right-to-left descent. In binary Cartan notation the required map is

$$
\boxed{
G:(\mathcal C_{2c,s})_{c+r+1}
\longrightarrow(\mathcal C_{2c,s})_{2c+2r},
\qquad\deg G=c+r-1.
}
\tag{10}
$$

Under this actual injectivity hypothesis, (9) gives $DZ=0$. Skewness gives the transposed equations. If $r<c$, the two-plane annihilator gap applies to each entry of $Z$ at degree $m+r<s+2c$. Corner induction then gives $Z=0$, so the full repair lies in $\operatorname{Ann}(z^{r+1})$. This is an exact conditional implication; it does not supply head elimination, product injection, or the constrained old kernel at general $r$.

For $0\le r<c$ and $s\ge2r$, the source and target dimensions of (10) are respectively

$$
(c+r+2)(s+1),\qquad(2c+1)(s-2r+1).
$$

If $s<2r$, the target is zero while the source is nonzero, so this product cannot be injective.

Thus a necessary dimension condition is

$$
\boxed{(c-r-1)s\ge4cr+3r-c+1.}
\tag{11}
$$

At $r=1$, this recovers the exact second-relation condition $(c-2)s\ge3c+4$. At $r=c-1$ with $c\ge2$, (11) is impossible: its left side is zero and its right side is $4c^2-2c-2>0$. Therefore this particular injective-product mechanism cannot cover every higher terminal layer, even though the primitive body map (3) remains injective. A dimension inequality is not used as a sufficient rank theorem.

The uniform result here is the actual primitive detector (3), with complete domain and CI boundary. The general auxiliary gluing and full corrected-rank mechanisms remain necessary before inferring further terminal injection or RC concentration.
