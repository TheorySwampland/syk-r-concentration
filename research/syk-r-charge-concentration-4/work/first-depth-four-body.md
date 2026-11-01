# The full first-depth label-four body pairing

Date: 2026-11-01. Status: complete exact body construction, pending independent review. The full twenty-one-dimensional source quotient, target quotient, perfect Frobenius pairing, and both spin-two multiplicities are retained. The auxiliary/body compound rank remains a separate question.

The [entry](../ENTRY.md) was reread in full. The complete body presentation is the accepted [spin-body resolution](../../syk-r-charge-concentration-3/work/spin-body-tor.md). The present fixed body calculation selects no physical auxiliary-spin instance and uses no numerical rank certificate or costly symbolic matrix process.

## Actual source and target

Put $S=\mathbb C[x,y,z]$ and write $g_r=e^{4-r}f^r$ for $0\le r\le4$. The actual module is

$$
M_{1,4}=
\frac{S\otimes\operatorname{Sym}^4\mathbb C^2}
{\left\langle\operatorname{Sym}^8\mathbb C^2\right\rangle},
$$

where the first relation is the complete coefficient orbit of

$$
(x+2ty+t^2z)^2(e+tf)^4.
\tag{1}
$$

Its relative resolution shifts are $0,2,7,9$, with ranks $5,9,9,5$. Hence

$$
\operatorname{Hilb}(M_{1,4};t)
=\frac{5-9t^2+9t^7-5t^9}{(1-t)^3}.
$$

In particular, the critical source and target are

$$
\boxed{
(M_{1,4})_2=(S_2\otimes V_4)/V_8,\qquad
(M_{1,4})_4=(S_4\otimes V_4)/(S_2V_8),
\qquad\dim=21.}
\tag{2}
$$

Here $V_m=\operatorname{Sym}^m\mathbb C^2$. There is already a genuine source relation in (2); treating the source as the free thirty-dimensional space would change the problem.

For physical auxiliary spin $h\ge4$, this multiplicity belongs to the complete symplectic type

$$
V_{\operatorname{Sp}_{2h+2}}(2^{h-4},1^4).
$$

Its bottom physical degree is $2h-4$, so the two levels in (2) have exactly the required physical degrees $2h$ and $2h+4$.

## Exact matrix inverse form

Use dual coefficient variables $X,Y,Z$ and put

$$
Q_{\mathrm d}=XZ-\frac{Y^2}{4},
\qquad
J=\begin{pmatrix}Z&-Y/2\\-Y/2&X\end{pmatrix}.
$$

The full actual Frobenius matrix on the generators $g_r$ is

$$
\boxed{
G_{rt}(X,Y,Z)
=
\frac{Q_{\mathrm d}}{\binom4r\binom4t}
[a^rb^t]\left(Z-\frac Y2(a+b)+Xab\right)^4,
\qquad0\le r,t\le4.}
\tag{3}
$$

All entries have total degree six. The binomial factors are necessary: the coherent generator is
$(e+af)^4=\sum_r\binom4r a^r g_r$.

There are two direct ways to read (3). On coherent spinors $\xi=e+af$ and $\eta=e+bf$, the quartic-generator pairing is the fourth symmetric power of $\xi^{\mathsf T}J\eta$. In the actual exterior realization, four singly occupied symplectic slots supply those four adjugate factors. The one remaining unoccupied slot supplies $Q_{\mathrm d}$. Any doubled occupied slots contribute one common nonzero channel normalization. Thus (3) is the actual exterior Frobenius pairing up to that fixed normalization.

For complementary polynomial representatives $u=\sum_r u_rg_r$ and $v=\sum_t v_tg_t$, the pairing is

$$
\boxed{
\mathscr F(u,v)=
\sum_{r,t}(u_rv_t)(\partial_X,\partial_Y,\partial_Z)
G_{rt}(X,Y,Z)\big|_0.}
\tag{4}
$$

A completely explicit coefficient formula for (3) is

$$
\begin{aligned}
G_{rt}
={}&\frac{Q_{\mathrm d}}{\binom4r\binom4t}
\sum_{k=\max(0,r+t-4)}^{\min(r,t)}
\frac{4!}
{(4-r-t+k)!(r-k)!(t-k)!k!}\\
&\hspace{35mm}\times
Z^{4-r-t+k}\left(-\frac Y2\right)^{r+t-2k}X^k.
\end{aligned}
\tag{5}
$$

Thus the matrix retains every generator pair, including off-diagonal ones.

## Every Cartan relation is retained

The highest relation in (1) is $x^2e^4$. The first row of (3) is

$$
G_{0t}=Q_{\mathrm d}Z^{4-t}\left(-\frac Y2\right)^t.
$$

Its $X$ degree is at most one. Therefore $\partial_X^2G_{0t}=0$ for every $t$, so the highest relation is annihilated.

The coherent construction (3) is $\operatorname{SL}_2$ covariant. The full relation component $V_8$ is the orbit of that highest relation, and hence every coefficient of (1) is annihilated as well. Its polynomial multiples remain annihilated because constant-coefficient derivatives commute. Symmetry of $G$ gives the same assertion in the second slot.

Consequently (4) descends to both quotients in (2), with all their relations. The following exact reference metric proves that it is perfect, so no further invisible quotient is introduced.

## Complete highest basis and the two spin-two copies

Put

$$
\Delta=xz-y^2,\qquad I=xf^2-2yef+ze^2.
$$

A complete highest basis of the source quotient is

$$
\boxed{
\begin{array}{c|c|c}
\text{Label}&\text{Highest vector}&\text{Spin}\\ \hline
A&x^2e^3f-xye^4&3\\
B&xIe^2&2\\
C&\Delta e^4&2\\
D&I(xef-ye^2)&1\\
E&I^2&0.
\end{array}}
\tag{6}
$$

The raising action is $E_By=x$, $E_Bz=2y$, $E_Bf=e$. Direct application kills every vector in (6). They have the listed weights.

Completeness follows from

$$
S_2(R_1)\otimes R_2
=(R_2\oplus R_0)\otimes R_2
=R_4\oplus R_3\oplus R_2\oplus R_1\oplus R_0\oplus R_2.
$$

The source relation removes precisely $R_4$. The two remaining highest vectors $B,C$ are independent: $B$ contains an $x^2e^2f^2$ term, while $C$ has only the generator $e^4$. No nonzero highest vector of spin two can belong to the removed spin-four relation. Thus the source is exactly

$$
\boxed{R_3\oplus R_2\oplus R_2\oplus R_1\oplus R_0.}
\tag{7}
$$

In particular the two spin-two copies must not be identified.

## A nonsingular actual reference metric

Let $\mathsf w$ be the diagonal Weyl element,

$$
x\leftrightarrow z,\qquad y\mapsto-y,\qquad
e\mapsto f,\quad f\mapsto-e.
$$

For the invariant quadratic multiplier $\Delta$, compute

$$
\mathcal G_\Delta(u,v)=\mathscr F(\mathsf wu,\Delta v).
$$

On the ordered highest basis $(A,B,C,D,E)$, the exact matrix is

$$
\boxed{
\mathcal G_\Delta=
\begin{pmatrix}
6&0&0&0&0\\
0&14&-21&0&0\\
0&-21&63/4&0&0\\
0&0&0&-210&0\\
0&0&0&0&1050
\end{pmatrix}.}
\tag{8}
$$

This uses precisely the normalization in (3), without an additional rescaling of the generator basis. The spin-two determinant is

$$
14\cdot\frac{63}{4}-21^2=-\frac{441}{2}\ne0.
$$

The remaining three scalar blocks are nonzero. Since $\Delta$ is invariant, (8) is the full matrix of multiplicity pairings; the corresponding invariant form on each irreducible spin factor is nondegenerate. Therefore $\mathcal G_\Delta$ is nondegenerate on all twenty-one source dimensions.

It follows directly that

$$
\boxed{
\Delta:(M_{1,4})_2\xrightarrow{\sim}(M_{1,4})_4,}
\tag{9}
$$

and that (4) is a perfect source-target pairing. Indeed a kernel of $\Delta$ would annihilate the nondegenerate composition (8), and source and target have the same dimension. This simultaneously proves perfection and the absence of any further kernel in the body pairing.

For reproducibility, [first_depth_four_body.py](first_depth_four_body.py) evaluates (5) using exact rational numbers only and derives (8). Its [output artifact](first-depth-four-body.json) records the raw normalization and the spin-two determinant. This is one fixed body-module identity, independent of the unbounded physical auxiliary spin.

## Complete quadratic-operator interface

For any actual quadratic polynomial $p(x,y,z)$, define

$$
D_p=\Delta^{-1}\circ(p\wedge-)
\quad\text{on }(M_{1,4})_2.
$$

Equations (3)--(9) determine this entire operator through

$$
\boxed{
\mathcal G_\Delta(u,D_pv)=\mathscr F(\mathsf wu,pv).}
\tag{10}
$$

Equivalently one first applies $p(\partial_X,\partial_Y,\partial_Z)$ to the full matrix (3), then differentiates by the degree-two source coefficients. Formula (8), extended by lowering in each actual spin summand, supplies the inverse reference metric. This retains the off-diagonal $B,C$ entries and all target relations.

For one actual net $\Omega=xF-yH-zE$, the normalized ordinary compound is consequently

$$
\begin{aligned}
(1\otimes\Delta^{-1})\Lambda^2\Omega
={}&FF\otimes D_{x^2}
-FH\otimes D_{xy}
-FE\otimes D_{xz}\\
&+HH\otimes D_{y^2}
+HE\otimes D_{yz}
+EE\otimes D_{z^2}.
\end{aligned}
\tag{11}
$$

Every repeated coefficient in (11) comes from that same net. The complete body spin content (7) gives stable highest multiplicities eleven for odd total spin and ten for even total spin, after the actual Clebsch–Gordan ranges are imposed. Their determinant and normal calculations remain separate; the perfect body pairing does not determine those auxiliary/body ranks by itself.

All statements above tensor with the entire physical symplectic multiplicity. No eta-cohomology or full RC conclusion is claimed.
