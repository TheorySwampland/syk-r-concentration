# Covariant detection inside the joint primitive source

Date: 2026-10-28. Status: the placement and detection results below are proved by general identities; independent review is pending. The full joint-primitive injection, critical determinant scalar, and RC remain unresolved.

The top filtered Bethe-row problem has transpose source $K_p=\ker f\cap\ker f_a$ in degree $p$ on $3p-1$ Boolean sites. A narrower rational-Vandermonde rectangle lies in this actual joint kernel. Its covariant family is faithful, giving the uniform restriction bound

$$
\operatorname{rank}(M_h|_{K_p})\ge
\left\lceil\frac1{p+1}\binom{2p-2}{p}\right\rceil
\qquad(p\ge3)
$$

at every distinct ambient configuration. The entire invariant sector of this narrower rectangle is injected by the fixed map, as is an explicit submodule generated from its low-degree highest vectors. These are actual top-layer source statements. They do not infer full rank of one component from faithfulness of its whole covariant family.

## Joint primitive setup

Let

$$
N=3p-1,\qquad
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
f=\sum_i f_i,\quad f_a=\sum_i a_i f_i,
$$

$$
L=\sum_i z_i,\qquad W_a=\sum_i a_i z_i,\qquad
P_p=\ker(f:(T_N)_p\to(T_N)_{p-1}),
$$

$$
K_p=P_p\cap\ker f_a,\qquad
h(a)=\pi_p(W_a^p),\qquad M_h(k)=h(a)k.
$$

The site parameters are distinct. The [filtered row theorem](gaudin-row-closure.md) identifies surjectivity of the top actual row symbol with injectivity of $M_h|_{K_p}$, and gives $\dim K_p=\binom N{p-2}$ on its specified generic open. The rank lower bound below needs no extension of that dimension assertion to every distinct configuration.

Write $F_a(t)=\prod_i(t-a_i)$. For a symmetric polynomial $P$ in $p$ variables define

$$
R_p[P](a)=\sum_{|I|=p}
\frac{\Delta(a_I)^2P(a_I)}{\prod_{i\in I}F_a'(a_i)}z_I.
\tag{1}
$$

Restrict its domain to

$$
\mathcal V_p=
\mathbb C[X_1,\ldots,X_p]^{S_p}_{\deg_{X_i}\le p-2}.
$$

## Exact placement in the joint kernel

**Proposition.** For every $P\in\mathcal V_p$,

$$
R_p[P](a)\in K_p.
\tag{2}
$$

For a fixed $(p-1)$-subset $J$, the coefficient of $z_J$ after applying $f_a$ to (1), up to its fixed nonzero factor, is

$$
\sum_{i\notin J}
\frac{a_i\prod_{j\in J}(a_i-a_j)^2P(a_J,a_i)}{F_a'(a_i)}.
$$

The summand numerator is the value of the polynomial

$$
t\prod_{j\in J}(t-a_j)^2P(a_J,t),
$$

whose degree is at most $1+2p-2+p-2=3p-3=N-2$. It vanishes at all sites indexed by $J$. The Lagrange identity $\sum_iQ(a_i)/F_a'(a_i)=0$ for $\deg Q\le N-2$ proves the assertion for $f_a$. Omitting the leading factor $t$ proves it for $f$.

The inherited Vandermonde exterior-power argument makes $R_p[-](a)$ injective on this rectangle at every distinct configuration. Thus (2) places a source space of exact dimension

$$
\dim\mathcal V_p=\binom{2p-2}{p}
\tag{3}
$$

inside $K_p$. No equality with all of $K_p$ is asserted.

## The actual fixed operator and its covariant family

For $Y=(y_1,\ldots,y_{p-1})$, put

$$
\mu_j(Y)=\frac{e_j(Y\sqcup Y)}{\binom{2p-2}{j}},
\qquad 0\le j\le2p-2,
$$

$$
\Psi^{(k)}P(Y)=\sum_{r=0}^{p-2}\mu_{r+k}(Y)[x^r]P(Y,x),
\qquad 0\le k\le p.
\tag{4}
$$

The fixed component $\Psi^{(0)}$ is exactly the restriction of the inherited rectangle operator. Its identification with actual multiplication is

$$
[\star(hR_p[P])]_J
=-\frac{p!p}{2p-1}[R_{p-1}]_J\,\Psi^{(0)}P(a_J),
\qquad |J|=p-1.
\tag{5}
$$

Every output in (4) has separate degree at most $p$. Evaluation on the $(p-1)$-subsets of the $N$ distinct sites is injective on that output space by the same Vandermonde exterior-power argument. Thus (5) identifies the kernel and rank of the actual restriction with those of $\Psi^{(0)}$.

The source and target root operators are

$$
e_X=\sum_{i=1}^p\partial_{X_i},\quad
f_X=\sum_{i=1}^p\left(X_i^2\partial_{X_i}-(p-2)X_i\right),
$$

$$
e_Y=\sum_{i=1}^{p-1}\partial_{y_i},\quad
f_Y=\sum_{i=1}^{p-1}\left(y_i^2\partial_{y_i}-py_i\right).
$$

Direct coefficient differentiation gives

$$
\boxed{
e_Y\Psi^{(k)}-\Psi^{(k)}e_X=k\Psi^{(k-1)},\qquad
f_Y\Psi^{(k)}-\Psi^{(k)}f_X=-(p-k)\Psi^{(k+1)}.}
\tag{6}
$$

For the second identity, the normalized elementary moments satisfy

$$
\sum_i y_i^2\partial_{y_i}\mu_j
=2e_1(Y)\mu_j-(2p-2-j)\mu_{j+1}.
$$

Insert $P(Y,x)=\sum_r c_r(Y)x^r$. The $e_1(Y)$ terms cancel because source and target separate degrees differ by two. The remaining coefficient is $-(2p-2-r-k)+(r-p+2)=-(p-k)$. This proves the actual normalization in (6).

Consequently (4) defines a specified equivariant map

$$
\operatorname{Sym}^{p}(\operatorname{Sym}^{p-2}\mathbb C^2)
\otimes\operatorname{Sym}^{p}\mathbb C^2
\longrightarrow
\operatorname{Sym}^{p-1}(\operatorname{Sym}^{p}\mathbb C^2).
\tag{7}
$$

This is the narrower-width case of the general family in [high-moment-rectangle.md](high-moment-rectangle.md). The coefficient argument above specifies which map is being used.

## Faithfulness and a uniform restriction rank

For $p\ge3$, set $n=p-1\ge2$. The [apolar matrix theorem](dirichlet-structure.md) proves that

$$
H_n(Y)=(\mu_{r+k}(Y))_{0\le r,k\le n}
$$

is invertible over $\mathbb C(Y)$. If all components in (4) vanish, their first $p$ rows are $H_n$ times the coefficient column of $P(Y,x)$ padded by a zero final coefficient. Invertibility makes that column zero. Hence

$$
\bigcap_{k=0}^{p}\ker\Psi^{(k)}=0.
\tag{8}
$$

Choose $p+1$ distinct pure binary forms spanning $\operatorname{Sym}^p\mathbb C^2$. Their associated maps in (7) have zero common kernel by (8), and all have the same rank as $\Psi^{(0)}$ by equivariance. Stacking them yields

$$
\boxed{
\operatorname{rank}\Psi^{(0)}\ge
\left\lceil\frac1{p+1}\binom{2p-2}{p}\right\rceil.}
\tag{9}
$$

Equations (2), (5), and (9) prove the restriction bound stated at the beginning. It holds at every distinct ambient configuration because the actual restriction identification does. At $p=2$, the narrower rectangle consists only of constants and its known nonzero rational-Vandermonde image handles that endpoint directly.

## An entire invariant sector

Let $D=p(p-2)$ and $\mathcal V_p^{\mathrm{inv}}=\ker e_X\cap\ker f_X$. If $P$ belongs to this space and $\Psi^{(0)}P=0$, the second identity in (6) successively forces all the other components to vanish. Equation (8) then gives $P=0$. Therefore

$$
\boxed{M_h\text{ injects }R_p[\mathcal V_p^{\mathrm{inv}}](a).}
\tag{10}
$$

Its exact dimension is zero for odd $D$, and for even $D$ it is

$$
\nu_p=[t^{D/2}](1-t)\begin{bmatrix}2p-2\\p\end{bmatrix}_t.
\tag{11}
$$

This follows by subtracting the adjacent middle weight multiplicities in the source rectangle $((p-2)^p)$. A zero value is allowed. The result injects an actual subspace of the joint kernel, not merely a formal representation of the same dimension.

## A jointly detected source submodule

The inherited stable accretivity theorem proves injection of the actual fixed operator in every total degree $d\le p-1$: finite evaluation in $p-1$ variables is faithful there, and the stable lift is invertible. This applies unchanged to the narrower source.

For $p\ge4$, the source highest degrees through $p-1$ lie below its middle $D/2$. Their multiplicities are

$$
m_d=\operatorname{part}(d)-\operatorname{part}(d-1)
\quad(0\le d\le p-2),
$$

$$
m_{p-1}=\operatorname{part}(p-1)-\operatorname{part}(p-2)-1.
$$

Here $\operatorname{part}(-1)=0$. The subtraction by one in the last line removes the sole partition exceeding the width $p-2$ in that degree. Since $\ker\Psi^{(0)}$ is $e_X$-invariant, injection of these whole highest spaces implies joint injection of their complete source strings. The certified dimension is

$$
\begin{aligned}
R_p^{\mathrm{strip}}
&=\sum_{d=0}^{p-1}(D-2d+1)m_d\\
&=(p-1)(p-3)\bigl(\operatorname{part}(p-1)-1\bigr)
+2\sum_{d=0}^{p-2}\operatorname{part}(d).
\end{aligned}
\tag{12}
$$

The same expression applies at $p=3$: the source is the single irreducible $\operatorname{Sym}^3\mathbb C^2$, and the already detected constant highest vector generates that whole string. This endpoint argument uses representation structure rather than a physical rank computation.

For $p\ge4$, the invariant highest degree $D/2$ differs from the strip degrees, so (10) adds its multiplicity safely. Consequently an explicit jointly injected submodule inside $K_p$ has dimension

$$
R_p^{\mathrm{strip}}+\nu_p.
\tag{13}
$$

The rank lower bound (9) concerns the whole narrower restriction and is not added to (13), because their detected images may overlap. The larger of the two bounds may be used.

## Connection and determinant boundary

There is also a genuine connection on the whole joint primitive source. The inherited Gaudin commutator transposed from quotient multiplication gives

$$
[G_i,f_a]=(N-2p+2)f_i=(p+1)f_i.
$$

Since $\partial_{a_i}f_a=f_i$, the kernel of $f_a:P_p\to P_{p-1}$ is preserved by $\partial_{a_i}-G_i/(p+1)$ on its constant-rank open. The vector $R_p[1](a)$ lies in that kernel by (2) and has the known nonzero multiplier image. This provides a concrete source for a possible restricted transport argument.

The coefficient $h$ has a different connection, with coupling $1/(2p)$ and opposite action sign after its scalar normalization. Boolean multiplication retains the product-defect term. No connection preserving $\ker(M_h|_{K_p})$ has been proved, and the source connection alone does not establish restricted injectivity.

The determinant identity $\det M_h=c_p\Delta(a)^{\kappa_p}$ still leaves $c_p$ undecided. No identification of the actual full matrix with a Saito basis, a quasi-invariant free-module basis, or a fixed-parameter Cherednik resolution is established here. The new complete result is the actual joint-primitive placement and uniform covariant detection above. Full injection on $K_p$ would still require the remaining source directions and fixed-component kernels to be controlled, and would leave the lower filtered row lifts in the universal determinant problem.
