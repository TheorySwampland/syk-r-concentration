# Secondary incidence on the nearby quintic stratum

Date: 2026-10-06. Author: Lacia (`conormal_factor`). Status: analytic contributor source, awaiting fresh complete review. The parent `generic_obstruction` derived the full table below, and the author independently checked its primary ranks, complete odd-action quotients, and secondary fiber dimensions. The rank-one secondary calculation was also independently derived by the author. The original positive class and its value $\eta=4$ were independently found by `conormal_counterexample`, `generic_obstruction`, and the author; their [frozen positive-class source](two-variable-secondary-positive-stratum.md) is bound below and is not yet treated as accepted. These participants are contributors, not uninvolved reviewers. No numerical rank trial, coefficient search, certificate replay, or earlier source edit was performed.

This note completes one bounded calculation on the same fixed old block. It does not extend the calculation to other bases or claim a new RC parameter. Its conclusion is that the secondary codimension varies nontrivially nearby, but is never needed for the coarse sufficient incidence inequality on this old bottom.

## Fixed block and result

Let $X=V\oplus W$, where $\dim V=\dim W=3$. Choose nonzero volumes $\alpha\in\Lambda^3V$ and $\beta\in\Lambda^3W$, and put
\[
A=\mathbb C[t]/(t^2)\otimes\Lambda X,
\qquad |t|=2,\qquad
\sigma=\alpha+\beta,\qquad \delta=t\sigma.
\tag{1}
\]
This is the actual weighted block with $q=5$, $r=2$, $s=6$, and $\ell=2$. Its Frobenius top degree is eight. Multiplication by $\delta$ is nonzero on degree zero and injective on degree one: the two summands of $\sigma X$ have distinct bidegrees $(3,1)$ and $(1,3)$, and each has dimension three. Hence $H^0=H^1=0$, and Frobenius duality gives support in $[2,6]$.

There is no incoming boundary in degree two. Its complete cycle space is
\[
U=H^2=(V\wedge W)\oplus\mathbb Ct,\qquad u=10.
\tag{2}
\]
Write a nonzero bottom representative as
\[
a=\gamma t+\omega,\qquad \omega\in V\wedge W,
\]
and let $d$ be the rank of the $3\times3$ cross matrix of $\omega$. The complete table is

| Bottom stratum | $d$ | Projective stratum dimension | $\rho(a)$ | $\epsilon(a)$ | $\eta(a)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\gamma\ne0$ | 0 | 0 | 9 | 19 | 4 |
| $\gamma\ne0$ | 1 | 5 | 9 | 19 | 6 |
| $\gamma\ne0$ | 2 | 8 | 10 | 21 | 4 |
| $\gamma\ne0$ | 3 | 9 | 10 | 25 | 0 |
| $\gamma=0$ | 1 | 4 | 5 | 8 | 0 |
| $\gamma=0$ | 2 | 7 | 7 | 12 | 0 |
| $\gamma=0$ | 3 | 8 | 10 | 12 | 0 |

The matrix-rank locus has affine dimension $d(6-d)$. Normalizing $\gamma=1$ gives the first four stratum dimensions; projectivizing a nonzero cross matrix gives the last three. These are rank strata, not an assertion that the full $\mathrm{GL}(V)\times\mathrm{GL}(W)$ preserves a fixed normalized $\sigma$. Blockwise changes of basis may rescale the two volumes separately. Every argument below remains valid with both volume coefficients nonzero, so the rank normal forms do not require that false symmetry assumption. In particular, the full-rank open with $\gamma\ne0$ need not be a single orbit for the subgroup fixing $\sigma$.

## Complete coefficient and quotient

The allowed even and odd coefficient spaces are
\[
P=A^4=\Lambda^4X\oplus t\Lambda^2X,
\qquad \dim P=30,
\]
\[
Q=A^3=\Lambda^3X\oplus tX.
\tag{3}
\]
The notation $Q_2,R_2$ below denotes individual ordinary quadratic forms, not the odd space $Q$ in (3). The actual incoming images give
\[
H^6=\frac{\Lambda^6X\oplus t\Lambda^4X}{t\sigma X},
\qquad
G:=H^5=\frac{\Lambda^5X\oplus t\Lambda^3X}{\mathbb Ct\sigma}.
\tag{4}
\]
In both degrees the outgoing map is zero. Thus $\dim G=25$. We use the exact definitions
\[
P_a=\{B\in P:[Ba]=0\},\quad
L_a=\{[Ea]:E\in Q\}\subset G,
\]
\[
Y_a=\{(B,C)\in P_a^2:[Bc-Cb]\in L_a\},\qquad
\eta(a)=\operatorname{codim}_{P_a^2}Y_a,
\tag{5}
\]
where $\delta b=Ba$ and $\delta c=Ca$. Here the degree-one primitives are unique, since multiplication by $\delta$ is injective on $X$. In particular, the calculation retains the full incoming images and every allowed coefficient in (3).

## Nonzero $t$ coefficient

Normalize $a=t+\omega$. Write $B=F+tQ_2$, with $F\in\Lambda^4X$. Since $\sigma\omega=0$, the primary condition is equivalent to
\[
\boxed{
B=\sigma b-Q_2\omega+tQ_2,
\qquad b\in X,\quad Q_2\in\Lambda^2X,
\quad Q_2\omega^2=0.
}
\tag{6}
\]
Indeed, $Ba=F\omega+t(F+Q_2\omega)$ is the boundary $t\sigma b$ precisely when $F=\sigma b-Q_2\omega$ and $Q_2\omega^2=0$. The parameters in (6) are unique.

If $d=0,1$, then $\omega^2=0$, so $\dim P_a=6+15=21$ and $\rho=9$. If $d=2,3$, then the nonzero four-form $\omega^2$ gives a nonzero scalar functional on $\Lambda^2X$ by top pairing. Thus $\dim P_a=6+14=20$ and $\rho=10$.

For $E=\zeta+tz\in Q$, one has
\[
Ea=\zeta\omega+t(\zeta+z\omega).
\]
Consequently the map
\[
\xi+t\zeta\longmapsto[\xi-\omega\zeta]
\]
induces the exact isomorphism
\[
\boxed{G/L_a\simeq\Lambda^5X/(\omega^2X).}
\tag{7}
\]
It kills the boundary $t\sigma$ because $\omega\sigma=0$. It kills every $Ea$ because its value there is $-\omega^2z$. Conversely, if $\xi-\omega\zeta=\omega^2z$, choose the odd coefficient with cubic part $\zeta+\omega z$ and linear part $-z$; its action is exactly $\xi+t\zeta$. This proves the kernel assertion in (7), not merely a dimension agreement.

The dimensions of $\omega^2X$ at $d=0,1,2,3$ are respectively $0,0,2,6$. At rank two, $\omega^2$ is a volume on its four-dimensional support and only the two complementary vectors survive its product. At rank three, $\omega$ is symplectic on $X$ and multiplication by $\omega^2$ identifies $X$ with $\Lambda^5X$. Formula (7) therefore gives $\epsilon=19,19,21,25$.

For the two primary parameters $(b,Q_2)$ and $(c,R_2)$, direct multiplication gives
\[
Bc-Cb=2\sigma bc+(t-\omega)(Q_2c-R_2b).
\]
Under (7), the complete projected secondary value is
\[
\boxed{
\overline\kappa_a(B,C)
=2[\sigma bc-\omega(Q_2c-R_2b)]
\quad\text{in }\Lambda^5X/(\omega^2X),
\quad Q_2\omega^2=R_2\omega^2=0.
}
\tag{8}
\]
The terms involving $Q_2,R_2$ are retained in all the following zero-locus calculations.

### Rank zero

Here $\omega=0$. The zero condition in (8) is
\[
b_V\wedge c_V=0,\qquad b_W\wedge c_W=0.
\]
Each pair of dependent vectors in a three-space forms a $3\times2$ rank-at-most-one locus of dimension four. The compatible $(b,c)$ base therefore has dimension eight, while the two quadratic forms are unrestricted and contribute thirty. Thus
\[
\dim Y_a=38,\quad \dim P_a^2=42,\quad \eta=4.
\tag{9}
\]
This is the positive class already derived in the frozen companion source, reproduced here to complete the table.

### Rank one

Choose coordinates with $\omega=v_1w_1$, and decompose
\[
X=Z\oplus N,\quad
Z=\langle v_1,w_1\rangle,\quad
N=V'\oplus W',\quad \dim V'=\dim W'=2.
\]
Write $b=b_Z+y$, $c=c_Z+z$, with $y,z\in N$, and put $j=\dim\langle y,z\rangle$.

The linear map from the thirty quadratic parameters $(Q_2,R_2)$ to the secondary target has image
\[
v_1w_1\bigl(\Lambda^2N\wedge z+\Lambda^2N\wedge y\bigr).
\tag{10}
\]
Its rank is four when $j=2$, three when $j=1$, and zero when $j=0$. For example, two independent vectors of a four-space give distinct three-dimensional spaces $y\wedge\Lambda^2N$ and $z\wedge\Lambda^2N$ inside $\Lambda^3N$, whose sum is all of that four-dimensional target. The quadratic components outside $\Lambda^2N$ make no contribution to (10), but remain free parameters in its fibers.

When $j=2$, the two target directions outside $v_1w_1\Lambda^3N$ impose exactly
\[
\det(y_{V'},z_{V'})=0,
\qquad \det(y_{W'},z_{W'})=0.
\tag{11}
\]
The two $2\times2$ rank-at-most-one loci have dimensions three each. Their product has dimension six, and its $j=2$ part is a nonempty open subset: the two nonzero block pairs can have distinct proportionality constants. Including the four coordinates of $b_Z,c_Z$, the compatible base has dimension ten. Equation (10) is then surjective onto the remaining four target directions, giving quadratic fibers of dimension $30-4=26$.

When $j=1$, (11) is automatic. The remaining component of $\sigma bc$ lies in the image (10): writing one of $y,z$ as a multiple of the other shows that this component has their common vector as an exterior factor. The rank-one $4\times2$ locus for $(y,z)$ has dimension five; including $b_Z,c_Z$ gives base dimension nine and quadratic fiber dimension $30-3=27$.

When $j=0$, both $b,c$ lie in $Z$. Then $\sigma bc=0$, because each summand would have at least three factors from the two-space $Z$. The base dimension is four and the quadratic fiber dimension is thirty. Thus the three parts have dimensions
\[
10+26=36,\qquad 9+27=36,\qquad 4+30=34.
\]
They exhaust $Y_a$, proving
\[
\dim Y_a=36,\quad \dim P_a^2=42,\quad \eta=6.
\tag{12}
\]

### Rank two

Let $Y\subset X$ be the four-dimensional symplectic support of $\omega$, and write $X=Y\oplus Z$ with $\dim Z=2$. One may take $Y=\langle v_1,v_2,w_1,w_2\rangle$ and $Z=\langle v_3,w_3\rangle$. The actual cubic $\sigma$ belongs to $\Lambda^2Y\wedge Z$. Here
\[
\Lambda^5X/(\omega^2X)\simeq\Lambda^3Y\wedge\Lambda^2Z,
\tag{13}
\]
a four-dimensional space. The constraint $Q_2\omega^2=0$ is exactly the vanishing of the $\Lambda^2Z$ component of $Q_2$. Hence each quadratic parameter has dimension fourteen.

If $(b_Z,c_Z)\ne(0,0)$, the quadratic-parameter map in (8) is surjective onto (13). For instance, when $c_Z\ne0$, the $Y\wedge Z$ component of $Q_2$ gives every element of $Y\wedge\Lambda^2Z$ after multiplication by $c_Z$, and multiplication by $\omega$ identifies $Y$ with $\Lambda^3Y$. This base is a nonempty open subset of the twelve-dimensional $(b,c)$ space. Its fibers have dimension $28-4=24$, for a total of thirty-six.

If $b_Z=c_Z=0$, the secondary value vanishes automatically in (13). The term $\sigma bc$ has only one $Z$ factor, and the terms $\omega Q_2c$, $\omega R_2b$ have at most one; their possible degree-five parts lie in the removed space $\Lambda^4Y\wedge Z=\omega^2X$. This base has dimension eight, with all twenty-eight quadratic parameters free, again giving thirty-six. Consequently
\[
\dim Y_a=36,\quad \dim P_a^2=40,\quad \eta=4.
\tag{14}
\]

### Rank three

The quotient (7) is zero. Thus every primary pair belongs to $Y_a$, and $\eta=0$.

## Zero $t$ coefficient

Now $a=\omega\ne0$. For $B=F+tQ_2$, the primary condition is
\[
F\omega=0,\qquad Q_2\omega=\sigma b
\quad\text{for a unique }b\in X.
\tag{15}
\]
The first equation cuts a hyperplane in $\Lambda^4X$: multiplication by a nonzero $\omega$ pairs nontrivially with that space. Its solution space has dimension fourteen.

Write
\[
K_\omega=\{D\in V\wedge W:D\omega=0\}.
\]
The second equation in (15) allows exactly
\[
Q_2\in\Lambda^2V\oplus K_\omega\oplus\Lambda^2W.
\tag{16}
\]
In rank-one, rank-two, and rank-three normal forms, $\dim K_\omega$ is respectively five, three, and zero:

* For $\omega=v_1w_1$, it is $v_1\wedge W+V\wedge w_1$.
* For $\omega=v_1w_1+v_2w_2$, it is the trace-zero $2\times2$ cross block on $\langle v_1,v_2,w_1,w_2\rangle$.
* For a full-rank cross form, it is zero. At the identity matrix, the cross multiplication map identifies, up to invertible sign choices in the exterior bases, with $D\mapsto(\operatorname{tr}D)I-D^{\mathsf T}$. Its kernel is zero in characteristic zero.

Thus $\dim P_a=14+(6+\dim K_\omega)$, giving $\rho=5,7,10$.

The two components of an odd action on $\omega$ are independent:
\[
E\omega=\zeta\omega+tz\omega,
\qquad E=\zeta+tz.
\]
Multiplication $X\xrightarrow{\omega}\Lambda^3X$ has rank four at cross rank one and rank six at cross rank at least two. By top pairing, the map $\Lambda^3X\xrightarrow{\omega}\Lambda^5X$ has the same rank. Moreover $X\omega$ has mixed bidegrees, so it does not meet the line $\mathbb C\sigma$. Therefore $\epsilon=8,12,12$, and
\[
G/L_a\simeq
\frac{\Lambda^5X}{\omega\Lambda^3X}
\oplus
t\frac{\Lambda^3X}{\mathbb C\sigma+X\omega}.
\tag{17}
\]

### Cubic component

We first prove that the $t$ component of every secondary value is zero in (17). This is a complete calculation on the two-volume cubic, included here only as a lemma for the fixed quintic block.

Choose volume-normalized bases and write $\omega=\sum m_{ij}v_iw_j$. Put
\[
F_i=\iota_{v_i^*}\alpha,\quad
G_j=\iota_{w_j^*}\beta,\quad
u_i=\sum_jm_{ij}w_j,\quad
z_j=\sum_im_{ij}v_i.
\]
The unique primitives for the quadratic coefficients $F_i,G_j,D\in K_\omega$ in (15) are respectively $u_i,-z_j,0$. With the usual alternating symbol $\varepsilon_{ijk}$, their pairwise secondary products satisfy
\[
\begin{aligned}
F_i u_j-F_j u_i&=-\varepsilon_{ijk}v_k\omega,\\
G_i(-z_j)-G_j(-z_i)&=-\varepsilon_{ijk}w_k\omega,\\
F_i(-z_j)-G_j u_i&=-m_{ij}\sigma.
\end{aligned}
\tag{18}
\]
Repeated indices in the first two identities give zero, and the remaining index $k$ is summed. These identities follow directly by expanding the two three-dimensional volumes. Thus pairs of pure quadratic coefficients give only $X\omega+\mathbb C\sigma$. Two coefficients from $K_\omega$ give zero.

The only other terms are $D u_i$ or $D z_j$ with $D\in K_\omega$. At rank one, $D\in v_1W+Vw_1$ and all primitives lie in $\langle v_1,w_1\rangle$, so these products lie in $X\omega$. At rank two, both $D$ and all primitives lie in the four-dimensional support $Y$ of $\omega$, and $\Lambda^3Y=\omega Y$. At rank three, $K_\omega=0$. This proves in every case that
\[
Q_2c-R_2b\in X\omega+\mathbb C\sigma.
\tag{19}
\]

### Degree-five component

The remaining projected secondary value is the class of $Fc-Gb$ in $\Lambda^5X/(\omega\Lambda^3X)$, where $F\omega=G\omega=0$. At cross rank at least two, multiplication by $\omega$ on $X$ is injective, so its top-pairing dual $\Lambda^3X\to\Lambda^5X$ is surjective. That quotient is zero.

At rank one, put $Z=\langle v_1,w_1\rangle$. The primitives $b,c$ belong to $Z$, and the annihilator of $\omega\Lambda^3X$ under the perfect pairing with $X$ is exactly $Z$. For $z\in Z$, the two-vector $cz$ is a scalar multiple of $\omega$, so $Fcz=0$ by (15); likewise $Gbz=0$. Hence both $Fc$ and $Gb$ belong to $\omega\Lambda^3X$.

Together with (19), this shows that the entire secondary value lies in the full direct-action space $L_a$ for every primary pair. Therefore
\[
\boxed{\gamma=0\quad\Longrightarrow\quad Y_a=P_a^2,\qquad \eta(a)=0.}
\tag{20}
\]

## Incidence consequence and limit

Across every projective bottom stratum in the table,
\[
2\rho(a)+\epsilon(a)\ge18>10=u.
\tag{21}
\]
In particular, the coarse sufficient mixed-incidence inequality already holds on this entire old bottom without any secondary contribution. The positive values $\eta=4,6,4$ on the first three nonzero-$t$ strata are exact additional fiber codimensions, but none is decisive for this base's incidence test. This bounded calculation therefore supplies no example where the secondary term repairs a failed coarse dimension inequality. It gives no uniform result for larger old blocks and no new RC coverage.

## Source binding

The following complete sources were read, and their hashes were taken before this source was frozen. The positive-stratum source is a frozen contributor result awaiting its own fresh review; the present proof supplies the nearby calculation explicitly rather than promoting that status.

| Source in `msg/` | SHA-256 |
| --- | --- |
| `two-variable-secondary-positive-stratum.md` | `c77f35ec5a0aed8ed61269da2471a60ab9cd16277a410cce6ebde2c783878c6d` |
| `two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |

No contributor named above is presented as a fresh reviewer. A complete uninvolved review remains required before accepting the new table.
