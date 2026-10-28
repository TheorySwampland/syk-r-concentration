# An actual Cauchy complete intersection for the square lift

Date: 2026-10-28. Status: the exact square-coordinate form, generic reduced complete intersection, explicit Artinian reduction, squarefree basis, placement of the original truncated row, and surviving normal socle below are proved. The full restricted Koszul annihilation problem is not closed. The unit entry was reread in full; all arguments are uniform in $n$, with no finite parameter enumeration or numerical rank certificate.

The all-$h$ recovery problem remains the actual module condition in [rectangle-conormal-closure.md](rectangle-conormal-closure.md), and its scheme-theoretic source consequence is retained from [rectangle-jet-contraction.md](rectangle-jet-contraction.md). This note constructs an exact complete intersection from the same square map. In particular it retains the tangent correction to the diagonal second fundamental form.

## Exact square coordinate

Fix a monic squarefree binary form in affine notation,

$$
F_0(t)=\prod_{i=1}^{n}(t-y_i),\qquad
P_i(t)=\frac{F_0(t)}{t-y_i},\qquad n\ge2.
$$

Every degree-at-most-$n$ form has a unique expression

$$
F(t)=sF_0(t)+\sum_{i=1}^{n}\xi_iP_i(t),
\qquad
\frac{F(t)}{F_0(t)}=s+\sum_i\frac{\xi_i}{t-y_i}.
\tag{1}
$$

Define the skew Cauchy matrix $C$ by

$$
C_{ij}=\frac1{y_i-y_j}\quad(i\ne j),\qquad C_{ii}=0.
$$

Partial fractions give the exact identity

$$
\boxed{\frac{F(t)^2}{F_0(t)^2}
=z+\sum_i\left(\frac{2t_i}{t-y_i}+\frac{w_i}{(t-y_i)^2}\right),}
\tag{2}
$$

where

$$
\boxed{z=s^2,\qquad w_i=\xi_i^2,\qquad
t_i=\xi_i\left(s+\sum_{j\ne i}C_{ij}\xi_j\right).}
\tag{3}
$$

For example, the mixed term uses

$$
\frac1{(t-y_i)(t-y_j)}
=\frac1{y_i-y_j}\left(\frac1{t-y_i}-\frac1{t-y_j}\right).
$$

The $2n+1$ coefficients $z,t_i,w_i$ are linear coordinates on the full space of degree-at-most-$2n$ binary forms: uniqueness of partial fractions proves that they are independent and exhaustive. Thus (3) is the complete original square linear series after invertible changes of source and target coordinates. It is not just a second-order approximation.

At $F=F_0$, the point is $(s,\xi)=(1,0)$ and $(z,t,w)=(1,0,0)$. The tangent directions in (2) are $F_0^2$ and $2F_0P_i$, while the normal coordinate direction $w_i$ is exactly $P_i^2$, with the top two coefficients zero. Consequently the canonical normal derivatives in [paired-normal-operator.md](paired-normal-operator.md) are the ordinary derivatives with respect to these $w_i$ coordinates. The Cauchy contribution in $t_i$ is retained throughout.

## Uniform Pfaffian nonvanishing

For an index set $I$, write $C_I$ for the corresponding principal submatrix. The following rational functions of distinct $y_i$ are nonzero identically:

* $\operatorname{Pf}(C_I)$ when $|I|$ is even;
* $\operatorname{Pf}\begin{pmatrix}C_I&\mathbf1\\-\mathbf1^T&0\end{pmatrix}$ when $|I|$ is odd.

For the first statement, partition $I$ into pairs and let the two parameters in each pair approach one another with independent small differences, keeping the pair centers distinct. The Pfaffian term using exactly these pairs has pole order one in every small difference. Every other matching misses at least one of these poles. Its leading coefficient is therefore nonzero.

For the second statement, pair all but one parameter in the same way and pair the remaining index with the appended constant column. The same unique leading matching proves nonvanishing. These are symbolic degenerations proving rational identities are nonzero, not evaluations of individual rank matrices.

In particular, a generic odd $C_I$ has one-dimensional kernel with all coordinates nonzero. Its Pfaffian kernel vector $v$ also satisfies $\mathbf1^Tv\ne0$, since the latter is, up to sign, the augmented Pfaffian above. A generic even $C_I$ is invertible, and every coordinate of $-C_I^{-1}\mathbf1$ is nonzero: those coordinates are ratios of the corresponding augmented Pfaffians to $\operatorname{Pf}(C_I)$.

For each fixed $n$, these statements and the additional nonzero factors used below hold on one nonempty Zariski open subset of the distinct-root configuration space. There are finitely many symbolic index sets, and the product of their nonzero rational numerators is nonzero in the parameter field.

## Classification of the complete intersection

Consider the $n$ actual tangent quadrics in projective $n$-space,

$$
t_i=\xi_i\left(s+(C\xi)_i\right)=0,
\qquad [s:\xi_1:\cdots:\xi_n]\in\mathbb P^n.
\tag{4}
$$

**Theorem.** On the common generic open above, (4) is a reduced complete intersection of $2^n$ projective points. Its points have the following exhaustive uniform description:

$$
\boxed{\begin{array}{ll}
s=1:&\operatorname{supp}(\xi)=I\text{ even},\quad
\xi_I=-C_I^{-1}\mathbf1,\quad \xi_{I^c}=0;\\[2mm]
s=0:&\operatorname{supp}(\xi)=I\text{ odd},\quad
\xi_I\in\ker C_I\setminus\{0\},\quad \xi_{I^c}=0.
\end{array}}
\tag{5}
$$

The empty even set gives $[1:0:\cdots:0]$.

**Proof of the classification.** Let $I$ be the nonzero support. If $s\ne0$, normalize $s=1$. Its active equations are $C_I\xi_I=-\mathbf1$. Even $I$ gives the unique displayed solution. For odd $I$, a kernel vector $v$ has $v^T\mathbf1\ne0$, so this system is inconsistent. All coordinates of an even-support solution are nonzero by the Pfaffian statement.

If $s=0$, the active equation is $C_I\xi_I=0$. Even $I$ is impossible, and odd $I$ gives exactly one projective solution with that support. This covers every projective point of (4).

**Proof of reducedness.** At a finite even-support point, the active block of the affine Jacobian in the $\xi$ variables is $\operatorname{diag}(\xi_I)C_I$, which is invertible. Each inactive diagonal is

$$
1+\sum_{j\in I}\frac{\xi_j}{y_i-y_j}.
$$

It is a nonzero rational function of the outside parameter $y_i$, since its limit at infinity is one. Hence the full Jacobian is invertible on the common generic open.

At an infinite odd-support point, the active Jacobian, apart from the invertible diagonal $\operatorname{diag}(\xi_I)$, is $[\mathbf1\ C_I]$. It has full row rank: the unique left kernel vector of $C_I$ pairs nontrivially with $\mathbf1$. Its only projective kernel is the radial vector. Each inactive diagonal is $\sum_{j\in I}\xi_j/(y_i-y_j)$, a nonzero rational function with nonzero residues. Thus every projective point is nonsingular.

There are $2^{n-1}$ even and $2^{n-1}$ odd supports. The zero scheme is finite and reduced, so its homogeneous ideal has height $n$. The $n$ quadrics form a regular sequence in $\mathbb C[s,\xi_1,\ldots,\xi_n]$, proving the complete-intersection assertion. $\square$

## An explicit Artinian reduction

Put

$$
L=\sum_i\xi_i,\qquad \ell=s+L.
$$

At every finite point in (5),

$$
L=-\mathbf1^TC_I^{-1}\mathbf1=0
$$

because $C_I^{-1}$ is skew. At every infinite point, $L\ne0$ by the augmented Pfaffian. Thus $\ell$ avoids all the projective points of the complete intersection; no unspecified generic linear form is needed.

Eliminating $s=-L$, its Artinian reduction is

$$
\mathcal A_y=\frac{\mathbb C[\xi_1,\ldots,\xi_n]}{(q_1,\ldots,q_n)},
\qquad
\boxed{q_i=\xi_i\left(L-\sum_jC_{ij}\xi_j\right).}
\tag{6}
$$

The sign in (6) is the harmless common negative of the restricted $t_i$. This is a quadratic Artinian complete intersection, and hence

$$
\boxed{\operatorname{Hilb}(\mathcal A_y,t)=(1+t)^n,\qquad
\mathcal A_{y,d}\otimes\mathcal A_{y,n-d}\longrightarrow\mathcal A_{y,n}
\text{ is a perfect pairing}.}
\tag{7}
$$

The socle has degree $n$ and dimension one.

There is a direct principal-minor description. Let $M=\mathbf1\mathbf1^T-C$, so $q_i=\xi_i(M\xi)_i$. For every principal set $I$,

$$
\boxed{\det M_I=
\begin{cases}
\operatorname{Pf}(C_I)^2,&|I|\text{ even},\\[1mm]
\displaystyle\operatorname{Pf}\begin{pmatrix}C_I&\mathbf1\\-\mathbf1^T&0\end{pmatrix}^{\!2},&|I|\text{ odd}.
\end{cases}}
\tag{8}
$$

For even size, apply the determinant lemma and $\mathbf1^TC_I^{-1}\mathbf1=0$. For odd size, the adjugate of $C_I$ is the outer square of its Pfaffian kernel vector; the rank-one determinant formula gives the second line. Thus every principal minor is nonzero on the same generic open.

## Squarefree basis with the actual correction

**Theorem.** The classes

$$
\boxed{\xi_I=\prod_{i\in I}\xi_i\qquad(I\subseteq\{1,\ldots,n\})}
\tag{9}
$$

form a graded basis of $\mathcal A_y$.

To prove spanning, filter monomials by their support. Fix a support $I$ and consider the relations $q_i\xi_I/\xi_i$ for $i\in I$. Modulo monomials with strictly larger support, they say

$$
\xi_I\sum_{j\in I}M_{ij}\xi_j=0.
$$

The matrix $M_I$ is invertible, so every $\xi_I\xi_j$, $j\in I$, reduces to terms of strictly larger support. The same holds after multiplying by any monomial supported in $I$. Thus every monomial with a repeated variable reduces, after finitely many support increases, to squarefree monomials of the same degree. The Hilbert function (7) has exactly $\binom nd$ dimensions in degree $d$, equal to the number of squarefree monomials of that degree. Spanning therefore gives a basis. In particular $\xi_1\cdots\xi_n$ is a nonzero socle generator.

The distinguished linear form $L$ is not a Lefschetz element of this algebra. Skew symmetry gives the exact identity

$$
\boxed{\sum_iq_i=L^2,\qquad L^2=0\text{ in }\mathcal A_y.}
\tag{10}
$$

The class of $L$ is nonzero by (9). Consequently the perfect pairing in (7) must not be replaced by a claim that multiplication by powers of this particular $L$ is injective.

## Placement of the original truncated square row

Write the original square coefficient as $b_r=[t^{2n-r}]F(t)^2$. Equation (2) gives the exact linear-coordinate dictionary

$$
\boxed{b_r=z[t^{2n-r}]F_0^2
+2\sum_i t_i[t^{2n-r}]F_0P_i
+\sum_i w_i[t^{2n-r}]P_i^2.}
\tag{11}
$$

In the Artinian reduction, $t_i=0$, $s=-L$, and $z=s^2=L^2=0$. Therefore

$$
\boxed{b_0=b_1=0,\qquad
b_r=\sum_i d_{ri}w_i\quad(2\le r\le n),
\qquad d_{ri}=[t^{2n-r}]P_i(t)^2.}
\tag{12}
$$

The coefficient rows in (12) are known exactly. If $F_0=t^n+a_1t^{n-1}+\cdots$, the coefficient of $t^{n-1-j}$ in $P_i$ is

$$
p_j(y_i)=\sum_{l=0}^{j}a_l y_i^{j-l},\qquad a_0=1.
$$

Thus $d_{ri}=\sum_{u+v=r-2}p_u(y_i)p_v(y_i)$ is a common polynomial in $y_i$ of degree $r-2$, with leading coefficient $r-1$. The $n-1$ rows for $r=2,\ldots,n$ consequently have the same row span as the Vandermonde rows of degrees $0,\ldots,n-2$. Lagrange interpolation gives

$$
\boxed{\operatorname{span}\{(d_{ri})_i:2\le r\le n\}
=\left\{\lambda\in\mathbb C^n:
\sum_i\frac{\lambda_i}{F_0'(y_i)}=0\right\}.}
\tag{13}
$$

For the displayed annihilator, compare the coefficient of $t^{n-1}$ in the Lagrange interpolation formula for $t^k$, $0\le k\le n-2$. Its codimension is one, and the Vandermonde rank proves equality.

Equation (13) is a statement about the coefficient directions before taking any additional relations among the classes $w_i=\xi_i^2$ in $\mathcal A_y$. It keeps the exact original sequence $b_0,\ldots,b_n$: it is not the whole tangent complete intersection and is not all of its normal directions.

## A surviving normal socle

Put

$$
W_j=\sum_i y_i^j\xi_i^2,\qquad
\overline{\mathcal A}_y=\mathcal A_y/(W_0,\ldots,W_{n-2}),
\qquad u=W_{n-1}.
$$

By (12)–(13), this is exactly the quotient of $\mathcal A_y$ by the image of the original half ideal $(b_0,\ldots,b_n)$. The Vandermonde inverse and the leading coefficient in Lagrange interpolation give

$$
\boxed{\xi_i^2=\frac{u}{F_0'(y_i)}\quad\text{in }\overline{\mathcal A}_y.}
\tag{14}
$$

Indeed, the vector of square classes satisfies the $n-1$ equations $W_j=0$, and the kernel of those Vandermonde rows is spanned by $(1/F_0'(y_i))_i$. The identity $\sum_i y_i^{n-1}/F_0'(y_i)=1$ fixes the scalar as $u$.

**Theorem.** For generic parameters and every $n\ge3$, $u$ is a nonzero degree-two socle class of $\overline{\mathcal A}_y$:

$$
\boxed{u\ne0,\qquad u\xi_i=0\ (1\le i\le n),\qquad u^2=0.}
\tag{15}
$$

To prove annihilation, multiply $q_i=\xi_i(M\xi)_i$ by $\xi_i$ and use (14). Since $F_0'(y_i)\ne0$,

$$
u(M\xi)_i=0\qquad\text{for every }i.
$$

Invertibility of $M$ gives $u\xi_i=0$ for every $i$, and then $u^2=0$.

For nonvanishing, first show that the $n$ square classes $\xi_i^2$ are independent in $\mathcal A_{y,2}$ when $n\ge3$. Any relation would have the form

$$
\sum_i\lambda_i\xi_i^2=\sum_i\lambda_iq_i,
$$

where the equality of coefficients on the diagonal fixes the same $\lambda_i$ on the right. The cross coefficients then impose

$$
\lambda_i(1-C_{ij})+\lambda_j(1+C_{ij})=0\qquad(i\ne j).
\tag{16}
$$

Work on the additional generic open where $y_i-y_j\ne\pm1$. If one $\lambda_i$ is zero, (16) forces every coefficient to be zero. Otherwise apply (16) around any three distinct indices. Writing $\delta_{ij}=y_i-y_j$, their sum around the cycle is zero, whereas consistency would require

$$
\prod_{\mathrm{cycle}}(1-\delta_{ij})
=\prod_{\mathrm{cycle}}(1+\delta_{ij}).
$$

The difference of the two sides is $-2\delta_{ij}\delta_{jk}\delta_{ki}\ne0$. This is a contradiction. Thus the square classes are independent. The $n$ Vandermonde combinations $W_0,\ldots,W_{n-1}$ are therefore independent in degree two. Quotienting by only the first $n-1$ leaves $u\ne0$, proving (15).

This class is one explicit socle direction; no assertion that it is the entire socle or the entire quotient is made. In particular it is an actual obstruction to obtaining all-$h$ detection merely from the perfect complete-intersection pairing: every multiplier of positive degree kills this nonzero residual class.

## Complete moment identity in the residual quotient

The Cauchy correction also gives a useful exact recurrence. Put $P_k=\sum_i y_i^k\xi_i$, so $P_0=L$. Multiplying $q_i=0$ by $y_i^k$ and summing gives, for $k\ge1$,

$$
\boxed{2LP_k=\sum_{a=0}^{k-1}P_aP_{k-1-a}-kW_{k-1}.}
\tag{17}
$$

For the proof, symmetrize the Cauchy sum over $i<j$ and use $(y_i^k-y_j^k)/(y_i-y_j)=\sum_{a=0}^{k-1}y_i^ay_j^{k-1-a}$. The diagonal terms in the product of moments are exactly $kW_{k-1}$.

In $\overline{\mathcal A}_y$, (14) yields the full retained correction

$$
W_{k-1}=u\sum_i\frac{y_i^{k-1}}{F_0'(y_i)}
=u\,h_{k-n}(Y),
\tag{18}
$$

where $h_j$ is the complete symmetric function, $h_0=1$, and $h_j=0$ for $j<0$. The final identity follows by expanding the partial fraction decomposition of $1/F_0(t)$ at infinity. Thus the first omitted normal term appears at $k=n$ as $-nu$ in (17); setting every $W_j$ to zero would remove the nonzero socle class (15).

## Vanishing above the residual degree window

There is nevertheless a uniform upper degree bound for this actual half quotient:

$$
\boxed{(\overline{\mathcal A}_y)_d=0
\qquad\text{for }d>\max\left\{2,\left\lfloor\frac{n+1}{2}\right\rfloor\right\},
\quad n\ge3.}
\tag{19}
$$

For $d\ge3$, every degree-$d$ monomial with a repeated variable is zero: by (14) its square factor becomes a scalar multiple of $u$, and its remaining positive-degree factor kills $u$ by (15). Thus degree $d$ is a quotient of the degree-$d$ piece of the Boolean algebra

$$
T=\mathbb C[\xi_1,\ldots,\xi_n]/(\xi_1^2,\ldots,\xi_n^2).
$$

Moreover $L^2=0$ is retained. Hence there is a surjection

$$
\boxed{(T/(L^2))_d\twoheadrightarrow(\overline{\mathcal A}_y)_d
\qquad(d\ge3).}
\tag{20}
$$

The standard Boolean $\mathfrak{sl}_2$ action has $L=\sum_i\xi_i$ as its raising operator. Its strings extend from degree $j$ to degree $n-j$. If $d\ge\lceil(n+2)/2\rceil$, every string containing degree $d$ also contains degree $d-2$, because $j\le n-d\le d-2$. Therefore $L^2:T_{d-2}\to T_d$ is surjective. Apply (20) to obtain (19).

In particular, $(\overline{\mathcal A}_y)_n=0$ for every $n\ge3$. This is a degreewise vanishing statement for the explicitly constructed half-placement quotient, not for the original rectangle source or the restricted Koszul module. The nonzero degree-two socle class (15) remains.

## The remaining all-$h$ placement

The square-power inverse is unchanged by the coordinate transformations (1)–(3). The new complete intersection and its pairing therefore belong to the actual square geometry used in the normalization lift. They supply an explicit squarefree model with every Cauchy correction retained.

However, the recovery module is still

$$
\frac{\ker\delta_1(b_0,\ldots,b_n)}
{\delta_2(J^{n-1}\otimes\Lambda^2E_0)},
$$

with the source constrained by $c_r=(-1)^r[x^r]Q((t-x)F)/\binom{2n}{r}$. The perfect pairing of $\mathcal A_y$ does not identify this denominator with the complete-intersection ideal. Equations (12)–(13) explicitly show the placement issue: the actual half row loses its first two coefficient directions and retains a codimension-one family of normal directions after the reduction. Moreover, (10) prevents using the distinguished linear form for an unsupported Lefschetz step.

The surviving class (15) sharpens the placement issue. It is annihilated by every positive-degree multiplier in the actual half-placement quotient, so the existence of the complete-intersection pairing cannot itself rule out multiplication annihilators after that quotient. A closure argument must either show that the descended restricted Koszul class cannot enter this residual direction, or detect it before taking this quotient while retaining its full correction.

No such map, iterated scheme-ideal descent, or structural nonzero rectangle kernel has been proved here. The residual class $u$ has not been lifted to a nonzero descended $Q$ satisfying the original all-$h$ equations. The separate implication from an ordinary row kernel to vanishing of every corrected normal response also remains open. No full rectangle or RC conclusion is claimed.
