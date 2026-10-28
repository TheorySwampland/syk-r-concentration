# Full width quadratic coupling for the rectangle map

Date: 2026-10-28. Status: the full-width power coupling theorem and centered differential lemma below are proved by the displayed arguments; independent review remains pending. Full rectangle injectivity and RC remain unresolved.

The unit entry was reread in full for this continuation from commit `ef11b79`. The proof uses the actual covariant family and the lower-width invariant injection already established in [rectangle-cartan.md](rectangle-cartan.md). It proves joint nonvanishing of the full actual output on the full-width spaces $M_N^kI_{n,n-2k}$ for every $1\le k\le\lfloor n/2\rfloor$. The first power has the explicit differential formula (11); the general power is controlled by a positive Bernstein coefficient at the first nonzero collision jet. Neither proof uses target dimension or applies a smaller rectangle theorem to a nonsymmetric derivative.

## Actual full width source

Fix $n\ge2$, put $N=n+1$, and let

$$
I_{n,n-2}=\left(\operatorname{Sym}^{N}
(\operatorname{Sym}^{n-2}\mathbb C^2)\right)^{\mathrm{SL}_2}.
$$

In the symmetric polynomial model, a member $I$ has separate degree at most $n-2$, total degree

$$
d_I=\frac{(n-2)(n+1)}2,
$$

and satisfies $\mathsf e_XI=\mathsf f_{X,n-2}I=0$. The space is zero if this degree is not an integer. Define

$$
M_N(X)=N\sum_{i=1}^{N}X_i^2-\left(\sum_{i=1}^{N}X_i\right)^2
=\sum_{i<j}(X_i-X_j)^2.
\tag{1}
$$

Then $P=M_NI$ is a highest vector in the original width-$n$ rectangle, of degree $d_I+2$ and highest weight

$$
\ell=n(n+1)-2(d_I+2)=2n-2.
\tag{2}
$$

Every nonzero such $P$ has **exact separate degree $n$**. For $n>2$, a nonzero invariant $I$ cannot have separate degree at most $n-3$: its degree would be strictly above the middle of that smaller polynomial representation, where total differentiation is injective. Thus $I$ has exact width $n-2$. Since $[X_1^2]M_N=n\ne0$, the leading coefficient of the product is nonzero. At $n=2$, $I$ is constant and the same conclusion is immediate.

**Theorem.** The actual fixed rectangle map is injective on this full-width source space:

$$
\boxed{\Psi_p\big|_{M_N I_{n,n-2}}\text{ is injective for every }n\ge2,
\qquad p=n+1.}
\tag{3}
$$

The proof is given after the differential lemma. No assumption about the boundary component being separately injective is used.

## A centered differential operator without polynomial kernel

Let $z_1+\cdots+z_n=0$, put $p_2(z)=\sum_i z_i^2$, and define the tangent vector field

$$
\mathcal D_n=
\sum_{i=1}^{n}\left(z_i^2-\frac{p_2(z)}n\right)\partial_{z_i}.
\tag{4}
$$

Its coefficients sum to zero, so it is well-defined on the centered polynomial ring. It raises homogeneous degree by one.

**Lemma.** For every real number

$$
\tau>\frac{(n-2)^2}{4n(n-1)},
\tag{5}
$$

the operator $\mathcal D_n^2+\tau p_2$ is injective on the entire complex centered polynomial ring.

**Proof.** It suffices to consider a nonzero homogeneous polynomial $G$ of degree $m$. Use coordinates adapted to a one-versus-$(n-1)$ collision:

$$
z_1=\frac{n-1}{n}t,
\qquad
z_i=w_i-\frac tn\quad(2\le i\le n),
\qquad
\sum_{i=2}^{n}w_i=0.
$$

Writing $q_2=\sum_{i=2}^{n}w_i^2$, direct substitution gives

$$
p_2=\frac{n-1}{n}t^2+q_2,
$$

$$
\mathcal D_n
=\left(\frac{n-2}{n}t^2-\frac{q_2}{n-1}\right)\partial_t
\; +\mathcal D_{n-1}(w)-\frac2n t\mathsf E_w,
\tag{6}
$$

where $\mathsf E_w$ is the transverse Euler operator. For $n=2$, the centered $w$-space is zero-dimensional and the terms involving it are zero.

Let $k$ be the first nonzero transverse degree in $G$. Its leading term is $t^{m-k}g_k(w)$, with $g_k\ne0$. Put $\kappa=(n-2)/n$ and $a=\kappa m-k$. The terms $\mathcal D_{n-1}$ and $q_2\partial_t$ strictly raise transverse degree. Therefore the first transverse term of $\mathcal D_nG$ is

$$
a\,t^{m-k+1}g_k(w),
$$

and the first transverse term of $(\mathcal D_n^2+\tau p_2)G$ is

$$
\left(a(a+\kappa)+\tau\frac{n-1}{n}\right)
t^{m-k+2}g_k(w).
\tag{7}
$$

Here

$$
a(a+\kappa)+\tau\frac{n-1}{n}
\ge-\frac{\kappa^2}{4}+\tau\frac{n-1}{n}>0
$$

by (5). Thus the leading transverse coefficient cannot vanish. This argument uses a positive real scalar multiplying a nonzero complex coefficient polynomial; it imposes no reality condition on $G$. Homogeneous degrees do not mix because the operator raises degree by two, proving the lemma for arbitrary polynomials. $\square$

## Exact coupling calculation

For $I\in I_{n,n-2}$, retain all actual auxiliary components

$$
G_k(Y)=\sum_{r=0}^{n-2}
\frac{e_{r+k}(Y\sqcup Y)}{\binom{2n}{r+k}}
[x^r]I(Y,x),
\qquad 0\le k\le n+2,
$$

and put $G=G_0=\Psi_pI$. The lower-width invariant theorem gives $G\ne0$ whenever $I\ne0$. Since $I$ is invariant for width $n-2$, the exact covariance identity gives

$$
G_1=-\frac1{n+2}\mathsf f_{Y,n}G,
\qquad
G_2=\frac1{(n+2)(n+1)}\mathsf f_{Y,n}^2G,
\tag{8}
$$

with

$$
\mathsf f_{Y,n}=
\sum_{i=1}^{n}(Y_i^2\partial_{Y_i}-nY_i).
$$

The polynomial $G$ is translation invariant and homogeneous of degree $d_I$. It is highest of weight $n+2$ in the width-$n$ target representation.

For $s_1=\sum_iY_i$ and $s_2=\sum_iY_i^2$, the literal appended-variable expression is

$$
M_N(Y,x)=Ns_2-s_1^2-2s_1x+nx^2.
$$

Consequently the full fixed output, before any projection to a boundary quotient, is

$$
\boxed{
\Psi_p(M_NI)
=(Ns_2-s_1^2)G
+\frac{2s_1}{n+2}\mathsf f_{Y,n}G
+\frac{n}{(n+2)(n+1)}\mathsf f_{Y,n}^2G.}
\tag{9}
$$

Center the output variables by $Y_i=s+z_i$, with $s=s_1/n$ and $\sum_i z_i=0$. For any centered homogeneous $G$ of degree $d_I$,

$$
\mathsf f_{Y,n}G
=\mathcal D_nG+(2d_I-n^2)sG
=\mathcal D_nG-(n+2)sG.
$$

The exact coordinate expression for $\sum_iY_i^2\partial_{Y_i}$ is

$$
\left(s^2+\frac{p_2(z)}n\right)\partial_s
+\mathcal D_n+2s\mathsf E_z.
$$

It follows, retaining the derivative of the linear $s$ term, that

$$
\left.\mathsf f_{Y,n}^2G\right|_{s=0}
=\mathcal D_n^2G-\frac{n+2}{n}p_2(z)G.
\tag{10}
$$

Substitution into (9) now yields the exact centered output

$$
\boxed{
\left.\Psi_p(M_NI)\right|_{s=0}
=\frac{n}{(n+1)(n+2)}
\left(\mathcal D_n^2+(n+2)^2p_2(z)\right)G.}
\tag{11}
$$

The coefficient $(n+2)^2$ satisfies (5). The lemma and $G\ne0$ therefore prove (3). Equation (11) controls the complete output; in the exact Cartan sequence from [cartan-tensor.md](cartan-tensor.md), its interior and boundary components cannot both vanish on this source space.

## Every quadratic power

The same coupling mechanism extends to all powers allowed by the original width. For $1\le k\le\lfloor n/2\rfloor$, put

$$
s=n-2k,\qquad
a=s+2=n-2k+2,\qquad
m=2n-s=n+2k,
$$

and take $I\in I_{n,s}$. Write $G_r=\Phi_{n,s}^{(r)}I$, $G=G_0$, using the actual lower-width covariant family from [rectangle-cartan.md](rectangle-cartan.md). Its invariant theorem and covariance give

$$
I\ne0\Longrightarrow G\ne0,
\qquad
G_r=\frac{(-1)^r}{(m)_{\downarrow r}}\mathsf f_{Y,a}^{r}G.
\tag{12}
$$

Here $(m)_{\downarrow r}=m(m-1)\cdots(m-r+1)$, and only $r\le2k\le m$ will be used. The polynomial $G$ is translation invariant, homogeneous of degree $d_I=s(n+1)/2$, and has separate degree at most $a$.

**Power coupling theorem.** For every $n\ge2$ and $1\le k\le\lfloor n/2\rfloor$,

$$
\boxed{\Psi_p\big|_{M_N^k I_{n,n-2k}}\text{ is injective}.}
\tag{13}
$$

Every nonzero source in (13) has exact width $n$ and original highest weight $2k(n-1)$.

**Proof.** Use output coordinates

$$
Y_1=u,\qquad Y_i=v+w_i\quad(2\le i\le n),
\qquad\sum_{i=2}^{n}w_i=0.
$$

Let $j$ be the first nonzero transverse degree of $G$. Translation invariance and homogeneity force its leading term to have the form

$$
G_{\mathrm{lead}}=(u-v)^h g_j(w),
\qquad h=d_I-j,\qquad g_j\ne0.
\tag{14}
$$

The separate bound in $u$ gives $0\le h\le a$. Set $A=a-h$. Thus $A$ is an integer with $0\le A\le a\le m$; the last inequality uses $k\ge1$.

The raising operator preserves the transverse-order filtration. Its part preserving degree $j$ acts on the coefficient in $u,v$ as

$$
u^2\partial_u+v^2\partial_v
-au-\bigl(a(n-1)-2j\bigr)v.
\tag{15}
$$

Indeed, the other terms involve the centered quadratic vector field in $w$ or its quadratic power sum and strictly increase transverse degree. Exponentiating (15) on (14) gives

$$
\bigl(e^{z\mathsf f_{Y,a}}G\bigr)_{\mathrm{lead}}
=(1-zu)^A(1-zv)^{m-A}(u-v)^h g_j(w),
\tag{16}
$$

because

$$
a(n-1)-2j-h=m-A,
\qquad an-2d_I=m.
$$

At $v=0$, equations (12) and (16) imply

$$
(G_r)_{\mathrm{lead}}
=\frac{(A)_{\downarrow r}}{(m)_{\downarrow r}}
u^r\,u^h g_j(w).
\tag{17}
$$

For $r>A$, the numerator is zero, which correctly means that this component has higher transverse order.

At $w=0$ and $v=0$, the appended quadratic becomes

$$
M_N(Y,x)=nu^2-2ux+nx^2.
$$

Put $q(y)=n-2y+ny^2$ and $q(y)^k=\sum_{r=0}^{2k}q_r y^r$. Multiplication by $M_N^k$ uses the literal moments $G_r$, so the first transverse coefficient of the complete output is

$$
\bigl(\Psi_p(M_N^kI)\bigr)_{\mathrm{lead},\,v=0}
=S_{n,k,A}\,u^{h+2k}g_j(w),
$$

$$
S_{n,k,A}
=\sum_{r=0}^{2k}q_r
\frac{(A)_{\downarrow r}}{(m)_{\downarrow r}}.
\tag{18}
$$

This scalar is a strictly positive Bernstein coefficient. For the degree-$m$ Bernstein basis

$$
B_A^m(y)=\binom mA y^A(1-y)^{m-A},
$$

the monomial identity

$$
y^r=\sum_{A=0}^{m}
\frac{\binom Ar}{\binom mr}B_A^m(y)
$$

shows that (18) is the coefficient at $B_A^m$ of $q^k$. The degree-two Bernstein coefficients of $q$ are

$$
q=nB_0^2+(n-1)B_1^2+(2n-2)B_2^2.
\tag{19}
$$

All are at least $n-1>0$. Products of Bernstein basis polynomials have nonnegative coefficients in the basis of the summed degree. The coefficients multiplying the products are convex weights, as follows by applying the same product rule to $1\cdot1=1$. Thus every degree-$2k$ Bernstein coefficient of $q^k$ is at least $(n-1)^k$. Degree elevation from $2k$ to $m\ge2k$ is again a convex averaging, so

$$
\boxed{S_{n,k,A}\ge(n-1)^k>0.}
\tag{20}
$$

The nonzero complex coefficient polynomial $g_j$ in (18) therefore survives. This proves (13).

A nonzero invariant $I$ has exact width $s$, by the same middle-degree argument used for the first power (with a constant when $s=0$). Since $M_N^k$ has nonzero leading coefficient $n^kX_1^{2k}$, the product has exact width $s+2k=n$. Its degree is $sN/2+2k$, so its original highest weight is $nN-sN-4k=2k(n-1)$. $\square$

## A multiplier criterion

The same proof gives a criterion for a fixed homogeneous translation-invariant multiplier $Q$ of exact width $t$, where $1\le t\le n$. Set $s=n-t$, $a=s+2$, $m=n+t$, and

$$
q(y)=Q(1,\underbrace{0,\ldots,0}_{n-1},y).
$$

Suppose every degree-$m$ Bernstein coefficient of $q$ at indices $0\le A\le a$ is nonzero. Then

$$
\boxed{\Psi_p\big|_{Q I_{n,s}}\text{ is injective}.}
\tag{21}
$$

A common strict sign for all degree-$m$ coefficients is a sufficient condition. To prove (21), repeat (14)–(18); if $b=\deg Q$, the surviving transverse term is the corresponding Bernstein coefficient times $u^{h+b}g_j(w)$. It cannot vanish. Every nonzero source has exact width $s+t=n$ and original highest weight $t(n+1)-2b$. No assertion is made when the two-outlier restriction $q$ is zero or when a required Bernstein coefficient vanishes.

This criterion includes the power theorem through $Q=M_N^k$, $t=2k$, and (19)–(20).

## Multiplicity and source string

The new highest multiplicity is exactly

$$
\boxed{
\dim(M_NI_{n,n-2})=m_{n,n-2}
=[t^{(n-2)(n+1)/2}](1-t)
\begin{bmatrix}2n-1\\n+1\end{bmatrix}_t,}
\tag{22}
$$

with value zero when the middle degree is not integral. Multiplication by $M_N$ is injective in the polynomial ring, so the equality of dimensions is literal.

The original width-$n$ source submodule generated by this highest space is jointly injected as well. Its highest weight is $2n-2$, hence its dimension is

$$
\boxed{(2n-1)m_{n,n-2}.}
\tag{23}
$$

Indeed, the fixed-map kernel is invariant under total differentiation. A nonzero kernel inside that submodule would contain a nonzero highest vector, contradicting (3).

For the full power family, the highest multiplicity at $k$ is $m_{n,n-2k}$, with the exact formula already given in [rectangle-cartan.md](rectangle-cartan.md), and its original highest weight is $2k(n-1)$. The source submodules for distinct $k$ have distinct highest degrees. Their sum is jointly injected by the same highest-vector argument, with certified dimension

$$
\boxed{
\sum_{k=1}^{\lfloor n/2\rfloor}
\bigl(2k(n-1)+1\bigr)m_{n,n-2k}.}
\tag{24}
$$

The original invariant sector $k=0$ may also be included, by its earlier theorem. Against unrelated previously counted spaces, add a multiplicity only when its highest degree was absent; otherwise take the larger certified multiplicity unless joint image independence has been proved.

## Continuation boundary

The new mechanism couples full-width quadratic powers to arbitrary invariant multiplicity spaces and proves nonvanishing of their complete actual outputs. The first power has an explicit centered differential operator without polynomial kernel; all powers have a strictly positive first transverse coefficient. Neither argument assumes separate injectivity of the boundary functional, and neither supplies full rank on the rest of an arbitrary Cartan multiplicity space.

The remaining target is full width-$n$ injectivity. Other complete highest factors require their own coupled output formula; the positive Bernstein coefficient proved for $M_N^k$ is not asserted for an arbitrary highest factor. No finite exterior instances, numerical ranks, or external literature theorem enter the proof.
