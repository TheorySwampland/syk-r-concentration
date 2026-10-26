# Linear saturation, socle, and a rational lift

Date: 2026-10-27. Author: Lacia. Status: exact criteria in the original coefficient and column, together with a uniform degree bound for a rational certificate, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

A degree-one vector in the fraction-field saturation is a particular low-degree socle class in a module presented by the same pair $(\gamma,b)$. The additional condition is that this socle class become a boundary for a general vector. The entire quotient $M/P$ is the polynomial vector cohomology of the literal common annihilator in exterior degree $q+1$. Thus $N_1$ is exactly its degree-two polynomial torsion. A nonzero saturation vector has a rational lift with denominator degree at most twice the actual generic image rank. A polynomial lift of degree one is impossible. These statements retain the gap between rational and polynomial lifting; they do not exclude the saturation vector.

## Actual module

Let $q\ge5$ be odd, $\dim R=n=3q-2$, $E=\Lambda R$, and $S=\operatorname{Sym}(R^*)$. Fix one balanced coefficient $\gamma\in E_q$ and one nonzero class $[b]\in H_\gamma^{q+1}$, with a cycle representative $b$. Write

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1},
\qquad
A=H_\gamma^q,
\qquad
J=\ker(E_{q-3}\xrightarrow{b}H_\gamma^{2q-2}),
$$

$$
\widehat B=J^\perp=bA\subset E_{2q+1},
\qquad
M=\ker[S\otimes\widehat B\xrightarrow{x\wedge}S(1)\otimes E_{2q+2}],
\qquad P=b\mathscr K_\gamma\subset M.
$$

Here $x$ is the universal vector and $\mathscr K_\gamma$ is the actual balanced quadratic kernel. Its generators are

$$
\kappa_u(x)=x\Gamma^{-1}(xu),
\qquad [u]\in Q^{2q-2},\qquad Q=E/(\gamma).
\tag{1}
$$

They are literal $\gamma$-cycles killed by $x$. The source in (1) includes its scalar quadratic direction.

Put $\mathbb F=\operatorname{Frac}(S)$ and define

$$
N=(\mathbb F P)\cap(S\otimes\widehat B),
\qquad
G=\{c\in E_{2q}:Rc\subset\widehat B\}
=\{c\in E_{2q}:Jc=0\}.
\tag{2}
$$

Thus $M_1=\{xc:c\in G\}$, and $N\subset M$. Saturation in (2) is with respect to the fraction field, not merely the irrelevant ideal. Let

$$
G_N=\{c\in G:xc\in N_1\};
$$

the map $c\mapsto xc$ identifies $G_N$ with $N_1$.

## A socle class for one actual presentation

Use right $E$-modules, and let $E(s)_d=E_{d+s}$. Define

$$
\mathcal D=\operatorname{coker}\left[
E\xrightarrow{\ f\ }E(q)\oplus E(q+1)\right],
\qquad f(w)=(\gamma w,bw).
\tag{3}
$$

This is a right-module map of degree zero. For $c\in E_{2q}$, put

$$
v_c=[(0,c)]\in\mathcal D_{q-1}.
$$

The map $c\mapsto v_c$ is injective: if $(0,c)=f(w)$, then $w\in E_{q-1}$ and $\gamma w=0$, so balance gives $w=0$ and $c=0$.

The first-colon condition has the exact socle description

$$
\boxed{c\in G\quad\Longleftrightarrow\quad v_cR=0.}
\tag{4}
$$

Indeed, $v_cx=0$ means that for some $a_x\in E_q$,

$$
\gamma a_x=0,
\qquad ba_x=xc.
\tag{5}
$$

Since $b\gamma=0$, the image of $b:\operatorname{Ann}(\gamma)^q\to E_{2q+1}$ is exactly $\widehat B$. Thus (5) for every $x$ is precisely (2). Equation (4) describes the socle classes with representative $(0,c)$; it makes no assertion that every socle class of $\mathcal D$ has that representative.

## The additional boundary condition

For any $c\in G$, the following conditions are equivalent:

$$
\boxed{
\begin{aligned}
&c\in G_N;\\
&v_c\in\mathcal D_{q-2}x\quad\text{for general }x\in R;\\
&\bar c\in\bar b\,\operatorname{Ann}(\bar\gamma)^{q-1}
\quad\text{in }\Lambda^{2q}(R/\mathbb Cx)
\quad\text{for general }x.
\end{aligned}}
\tag{6}
$$

Bars in the last line denote the actual quotient by $x$. The product there is literal exterior multiplication.

For the first equivalence, over the open where the polynomial maps have constant rank, the image $P_x$ is

$$
P_x=\{ba:\gamma a=0,\ xa=0,\ a\in E_q\}.
\tag{7}
$$

The literal realization in (7) agrees with the cohomological kernel. If $xa=\gamma z$ represents a cohomological factor cycle, balanced injection in degree two gives $xz=0$, hence $z$ is a scalar multiple of $x$. Adding the corresponding scalar multiple of $\gamma$ to $a$ makes $xa=0$ literally. This adjustment does not change $ba$. The literal representative is unique modulo this correction because $x\gamma\ne0$.

Membership $xc\in N$ is generic membership $xc\in P_x$. Write a representative in (7) as $a=xw$ with $w\in E_{q-1}$. Its two equations become

$$
\gamma w\in xE_{2q-2},
\qquad bw-c\in xE_{2q-1}.
\tag{8}
$$

On the other hand, $v_c\in\mathcal D_{q-2}x$ means exactly that $(0,c)$ differs from $(\gamma w,bw)$ by a pair of right multiples of $x$ in the two free summands of (3). This is (8), with harmless degree signs. Reducing (8) modulo $x$ proves the last equivalence in (6).

The quantifier in (6) is generic, and the lift may depend rationally on $x$. A statement about only divisorial rank drop does not replace it.

## A connecting obstruction in the common annihilator

Let

$$
C=\operatorname{Ann}_E(\gamma)\cap\operatorname{Ann}_E(b).
$$

For fixed $x$, define the vector cohomology by the right-multiplication differential,

$$
H_x^d(C)=\frac{\ker(C_d\xrightarrow{\cdot x}C_{d+1})}{C_{d-1}x}.
$$

Given $c\in G$, choose $a_x$ as in (5). Then $a_xx\in C_{q+1}$ and $(a_xx)x=0$. Changing $a_x$ changes this element by a boundary from $C_qx$. Therefore

$$
\partial_x(c)=[a_xx]\in H_x^{q+1}(C)
\tag{9}
$$

is well defined. It is the two-step connecting class for

$$
0\longrightarrow C\longrightarrow E
\xrightarrow{f}E(q)\oplus E(q+1)
\longrightarrow\mathcal D\longrightarrow0.
$$

One has the exact criterion

$$
\boxed{c\in G_N\quad\Longleftrightarrow\quad
\partial_x(c)=0\text{ for general }x.}
\tag{10}
$$

If (9) vanishes, choose $d_x\in C_q$ with $a_xx=d_xx$. Then $a_x-d_x$ is killed by $x$, remains a $\gamma$-cycle, and has product $xc$ with $b$. Equation (7) proves generic membership. The converse follows by choosing $a_x$ already killed by $x$.

Thus the socle condition alone is only $c\in G$. Linear fraction-field saturation is the additional vanishing of the specific connecting class (9). This distinction keeps the literal common annihilator and all principal boundaries.

## The entire polynomial obstruction

Let $\delta$ denote right multiplication by the universal vector. Keep its polynomial degree explicit, and define

$$
\mathcal H_d=
\frac{\ker[S_d\otimes C_{q+1}\xrightarrow{\delta}S_{d+1}\otimes C_{q+2}]}
{\delta(S_{d-1}\otimes C_q)}.
\tag{10a}
$$

These spaces form a graded $S$-module $\mathcal H$. There is a natural graded isomorphism

$$
\boxed{(M/P)_d\cong\mathcal H_{d+1}.}
\tag{10b}
$$

For $z\in M_d$, choose a polynomial lift $a\in S_d\otimes\operatorname{Ann}(\gamma)^q$ with $ba=z$. Then $\delta a\in S_{d+1}\otimes C_{q+1}$ is a cycle. Changing the lift changes its class by a boundary from $C_q$. The resulting map has kernel exactly $P_d$: its class is zero precisely when subtracting an element of $S_d\otimes C_q$ makes $a$ a literal factor cycle.

For surjectivity, the universal-vector complex of $\operatorname{Ann}(\gamma)$ is exact at exterior degree $q+1$ in every polynomial degree. This follows from the [interior polynomial exactness theorem](20261025-fixed-column-generator-layer.md#interior-polynomial-exactness) for $H_\gamma$ and ordinary Koszul exactness for its principal submodule $\gamma Q$: in the relevant degrees, the latter complex is the ordinary exterior complex in degrees zero, one, and two. Therefore any cycle representing (10a) is $\delta a$ for a polynomial $\gamma$-cycle $a$ in exterior degree $q$. Its product $ba$ lies in $M_d$, proving surjectivity. These constructions commute with polynomial multiplication.

Since $M$ is torsion-free and $N=M\cap P_{\mathbb F}$, the $S$-torsion submodule of $M/P$ is exactly $N/P$. Consequently (10b) gives

$$
\boxed{
N_1\cong\operatorname{tors}_S(\mathcal H)_2.
}
\tag{10c}
$$

Here $P_1=0$ is retained. In fact $G\cong\mathcal H_2$: choose a fixed linear section of $b:\operatorname{Ann}(\gamma)^q\twoheadrightarrow\widehat B$ and apply it to $xc$. This produces a linear polynomial $a(x)$, and $\delta a(x)$ is a quadratic polynomial representative of (9). Its class is nonzero whenever $c\ne0$. Equation (10c) distinguishes those actual quadratic classes that become zero over the fraction field. Torsion here means annihilation by an arbitrary nonzero polynomial; it is not restricted to torsion supported at the irrelevant vertex.

## A bounded rational certificate

Write $h=\operatorname{rank}_{\mathbb F}P$. For every $0\ne c\in G_N$, there are a nonzero homogeneous polynomial $\Delta$ and a polynomial family $u(x)\in S\otimes Q^{2q-2}$ with

$$
\boxed{
\deg\Delta=2h,
\qquad \deg u=2h-1,
\qquad
b\kappa_{u(x)}(x)=\Delta(x)\,xc.
}
\tag{11}
$$

Choose an actual polynomial representative of $u(x)$. Then (6) admits the homogeneous rational lift

$$
w(x)=\frac{\Gamma^{-1}(xu(x))}{\Delta(x)}\in\mathbb F\otimes E_{q-1},
\qquad \deg w=0.
\tag{12}
$$

To prove (11), choose $h$ quadratic generators of $P$ that are independent over $\mathbb F$, and $h$ constant target rows on which their determinant $\Delta$ is nonzero. This determinant has degree $2h$. Cramer's rule expresses $xc$ as their linear combination with numerators of degree $2h-1$ and denominator $\Delta$. These columns span $P_{\mathbb F}$, so equality on the chosen rows is equality in the whole target. Combining their source parameters gives $u(x)$ and proves (11). Cancelling a common factor can lower the denominator degree; no lower bound or optimality is asserted.

For the small-rank interval

$$
q\ge19,
\qquad r=\dim\widehat B\le q^2-9,
$$

one has $h\le2q-1$. Indeed, $h\le\operatorname{rank}M$, and the [derivative-shadow endpoint](actual-absorption-image-plane-support-20261027.md#near-linear-rank-of-the-actual-raw-image) gives $\operatorname{rank}M\le2q-1$ in this interval. Hence the rational denominator in (12) can be chosen with

$$
\boxed{\deg\Delta\le4q-2.}
\tag{13}
$$

This is an actual bounded-degree certificate involving the original $\Gamma^{-1}$ and $b$, rather than an unrestricted rational matrix model.

Under (10b), the same $\Delta$ annihilates the nonzero quadratic polynomial class corresponding to $c$. Indeed, a linear lift $a(x)$ of $xc$ and the factor cycle $\kappa_{u(x)}(x)$ in (11) differ after multiplying the former by $\Delta$ by an element of $S_{2h+1}\otimes C_q$. Applying $\delta$ makes $\Delta\delta a(x)$ a boundary in (10a). Thus (13) also bounds the degree of an annihilator certificate for that particular torsion class.

## The polynomial lifting gap

A nonzero $c\in G_N$ has no polynomial lift $a(x)$ of degree one satisfying

$$
\gamma a(x)=0,
\qquad xa(x)=0,
\qquad ba(x)=xc.
\tag{14}
$$

Universal-vector Koszul exactness would give $a(x)=xw$ for a constant $w\in E_{q-1}$. Then $x\gamma w=0$ for every vector $x$. Since $\deg(\gamma w)=2q-1<n$, this forces $\gamma w=0$, and balancedness gives $w=0$. Equation (14) would force $c=0$.

Equivalently, the rational $w(x)$ in (12) cannot be replaced by a homogeneous polynomial of degree zero. Its variation and poles carry essential information. A result excluding linear polynomial kernels alone therefore does not exclude $N_1$ without an additional lifting argument.

The [companion extension constraint](actual-linear-saturation-reflexive-extension-20261027.md) addresses the global module geometry of these degree-one vectors. Neither criterion (10), the torsion identification (10c), nor the certificate (11) proves that the connecting class must remain nonzero over the fraction field, that $N_1=0$, or that a surviving saturation vector forces the projected $9\rho$ estimate. They give an explicit finite-degree and socle target for the missing argument.
