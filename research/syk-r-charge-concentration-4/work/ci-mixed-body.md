# The actual third body operator between complete-intersection components

Date: 2026-11-01. Status: complete symbolic polynomial realization and four-neighbor action formula, pending independent review. The formulas retain the entire body representation, its grading, and every CI boundary. They do not prove injection of the mixed cycle map or of the full compound.

The [entry](../ENTRY.md) was reread in full. The accepted [body representation](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md) and the [complete CI restriction](body-cross-kernel.md) fix the actual module $M_{s,2c}$. The [depth-zero polynomial model](depth-zero-body-model.md) fixes the root normalization used below. No physical parameter enumeration, sample rank, or numerical calculation is used.

## A polynomial model retaining the actual symplectic action

Take two copies of the symplectic fundamental representation, with independent polynomial coordinates

$$
(p,q,\bar p,\bar q),\qquad
(P,Q,\bar P,\bar Q).
$$

Bars here distinguish independent variables; they are not complex conjugation. Define the three commuting actual raising operators

$$
\boxed{
\begin{aligned}
x&=p\partial_{\bar p}+P\partial_{\bar P},\\
z&=q\partial_{\bar q}+Q\partial_{\bar Q},\\
y&=-\frac12\left(
p\partial_{\bar q}+q\partial_{\bar p}
+P\partial_{\bar Q}+Q\partial_{\bar P}\right).
\end{aligned}}
\tag{1}
$$

For the first copy alone, the substitution $(p,q,\bar p,\bar q)=(u,-v,f,e)$ gives exactly $x=u\partial_f$, $z=-v\partial_e$, $y=(v\partial_f-u\partial_e)/2$ in the established depth-zero model. Thus the factor $-1/2$ is part of the actual body convention.

Let $\mathscr H_{s,c}$ be the simultaneous kernel, in polynomial bidegree $(s+2c,s)$ of the two copies, of

$$
\mathcal E=p\partial_P+q\partial_Q+
\bar p\partial_{\bar P}+\bar q\partial_{\bar Q}
$$

and

$$
\mathcal C=
\partial_p\partial_{\bar P}-\partial_{\bar p}\partial_P
+\partial_q\partial_{\bar Q}-\partial_{\bar q}\partial_Q.
\tag{2}
$$

The first is the Young highest-weight condition between the two copies; the second removes the symplectic trace. Both conditions commute with the diagonal $\mathfrak{sp}_4$ action. The space contains the full symplectic highest vector

$$
p^{2c}(pQ-qP)^s
$$

of partition weight $(s+2c,s)$.

The explicit highest-vector count below shows that $\mathscr H_{s,c}$ has exactly the complete CI character of $M_{s,2c}$. It follows that

$$
\boxed{\mathscr H_{s,c}\cong M_{s,2c}}
\tag{3}
$$

as actual $\mathfrak{sp}_4$ modules, with (1) as the three body multipliers. This is a full representation model, not only a realization of selected CI vectors.

## An explicit highest vector for every CI component

Put

$$
\theta=pQ-qP,
\qquad D_x=p\bar P-\bar pP,
\qquad D_z=q\bar Q-\bar qQ.
$$

The joint kernel of $x,z,\mathcal E$ in the polynomial ring is

$$
\mathbb C[p,q,\theta,D_x,D_z].
\tag{4}
$$

For example, the kernel of $p\partial_{\bar p}+P\partial_{\bar P}$ is $\mathbb C[p,P,D_x]$: localizing at $p$ first gives this description with $p^{-1}$, and polynomiality removes every negative power, since the specialization $D_x=-\bar pP$ at $p=0$ has dense image in the $(P,D_x)$ plane. The other long-root factor is identical. The same argument for $p\partial_P+q\partial_Q$ leaves $p,q,\theta$, while $D_x,D_z$ are already killed by $\mathcal E$. This proves (4) without discarding a polynomial boundary.

Choose

$$
c\le m\le s+c,\qquad -c\le j\le c,
$$

and write

$$
A=m+j,\qquad B=m-j,\qquad
d=s+c-m,\qquad k=m-c,
\qquad \alpha=c+j,\quad\beta=c-j.
\tag{5}
$$

Define the degree-$d$ polynomial

$$
G_{A,B,d}(D_x,D_z)=\sum_{i=0}^d g_iD_x^iD_z^{d-i},
\qquad g_0=1,
$$

by the exact recurrence

$$
\boxed{
g_{i+1}=-g_i\,
\frac{(d-i)(B+d-i+1)}{(i+1)(A+i+2)}.}
\tag{6}
$$

Equivalently,

$$
g_i=(-1)^i\binom di
\frac{(B+d+1)_{\underline i}}{(A+2)_i}.
$$

The complete CI highest vector is

$$
\boxed{
v_{m,j}=p^\alpha q^\beta\theta^kG_{A,B,d}(D_x,D_z).}
\tag{7}
$$

It has long-root highest weights $(A,B)$ and lies in the required polynomial bidegree. All denominators in (6) are positive integers in the stated range.

To verify the trace condition, put $H=p^\alpha q^\beta\theta^k$. Its degrees in $(p,P)$ and $(q,Q)$ are respectively $A,B$. The two trace operators act by

$$
\mathcal C_x(HD_x^iD_z^{d-i})
=i(A+i+1)HD_x^{i-1}D_z^{d-i},
$$

$$
\mathcal C_z(HD_x^iD_z^{d-i})
=(d-i)(B+d-i+1)HD_x^iD_z^{d-i-1}.
$$

Their sum vanishes exactly when (6) holds. Its kernel on this $d+1$ dimensional highest-weight space is one dimensional. Conversely, bidegree and weights in (4) force the form $HG$ with exactly the parameters (5). Therefore (7) lists every joint long-root highest vector in $\mathscr H_{s,c}$, once each.

Complete reducibility now gives

$$
\mathscr H_{s,c}\big|_{\mathfrak{sl}_2\oplus\mathfrak{sl}_2}
=\bigoplus_{m=c}^{s+c}\ \bigoplus_{j=-c}^{c}
\operatorname{Sym}^{m+j}\mathbb C^2
\otimes\operatorname{Sym}^{m-j}\mathbb C^2.
$$

This is the full character already derived from the type-$C_2$ Weyl formula in [body-cross-kernel.md](body-cross-kernel.md). The cyclic symplectic highest-weight submodule generated by $p^{2c}\theta^s$ has that same character and dimension, proving (3).

## The CI basis and its grading

Let the long-root lowering operators be

$$
f_x=\bar p\partial_p+\bar P\partial_P,
\qquad
f_z=\bar q\partial_q+\bar Q\partial_Q.
$$

For $0\le i\le A$, $0\le \ell\le B$, define

$$
\boxed{
b_{i,\ell}^{m,j}
=\frac{i!\,\ell!}
{(A-i)!(B-\ell)!A!B!}
f_x^{A-i}f_z^{B-\ell}v_{m,j}.}
\tag{8}
$$

This normalization gives

$$
xb_{i,\ell}^{m,j}=b_{i+1,\ell}^{m,j},
\qquad
zb_{i,\ell}^{m,j}=b_{i,\ell+1}^{m,j},
\qquad
b_{A,B}^{m,j}=v_{m,j},
\tag{9}
$$

with a basis vector outside its actual rectangle set equal to zero. Thus this component is literally the CI $\mathbb C[x,z]/(x^{A+1},z^{B+1})$, in the monomial normalization used by the cross-kernel calculation.

The full relative body degree of $b_{i,\ell}^{m,j}$ is

$$
s+c-m+i+\ell.
\tag{10}
$$

In particular the critical body degree $s+c-1$ is exactly $i+\ell=m-1$. The middle degree is $i+\ell=m$, and every grading shift is retained.

## The four-neighbor formula

For the parameters (5), put

$$
\boxed{
\begin{aligned}
u_{m,j}&=\frac{d(2m+d+3)}{2(A+2)},\\[2pt]
r_{m,j}&=-\frac{(c-j)(A+d+2)(B+d+1)}{2B(A+2)(B+1)},\\[2pt]
l_{m,j}&=-\frac{c+j}{2A},\\[2pt]
v_{m,j}^{\mathrm{down}}&=-\frac{(m-c)(m+c+1)}{2AB(B+1)}.
\end{aligned}}
\tag{11}
$$

The letter $v_{m,j}^{\mathrm{down}}$ in (11) is a scalar coefficient and is distinct from the highest vector $v_{m,j}$ in (7).

**Actual third-operator theorem.** The complete action is

$$
\boxed{
\begin{aligned}
yb_{i,\ell}^{m,j}={}&
u_{m,j}\,b_{i+1,\ell+1}^{m+1,j}
+r_{m,j}\,b_{i+1,\ell}^{m,j+1}\\
&+l_{m,j}\,b_{i,\ell+1}^{m,j-1}
+v_{m,j}^{\mathrm{down}}\,b_{i,\ell}^{m-1,j}.
\end{aligned}}
\tag{12}
$$

Only existing neighbors are included:

* The upward term occurs only when $m<s+c$.
* The right term occurs only when $j<c$.
* The left term occurs only when $j>-c$.
* The downward term occurs only when $m>c$.

For every included term its denominator in (11) is nonzero, and its coefficient is nonzero. An absent term is omitted before evaluating its formula, so no boundary value is interpreted as $0/0$. Inside an existing neighbor, its CI rectangle convention in (9) removes exactly the truncated monomials.

Equivalently, for a CI polynomial $F(x,z)$ in component $(m,j)$, apply

$$
\boxed{
yF\longmapsto
u_{m,j}\,xzF\big|_{m+1,j}
+r_{m,j}\,xF\big|_{m,j+1}
+l_{m,j}\,zF\big|_{m,j-1}
+v_{m,j}^{\mathrm{down}}F\big|_{m-1,j},}
\tag{13}
$$

reducing each term in its own target CI. Formula (10) makes every term increase the full body degree by exactly one.

## Derivation of the coefficients

The adjoint long-root action makes $y$ the highest component of a $(1,1)$ tensor: it has Cartan weight $(1,1)$, commutes with $x,z$, and its double lowering commutator vanishes in either long-root direction. Thus a component $(A,B)$ can reach only $(A\pm1,B\pm1)$. These are precisely the four neighbors in (12). Since $y$ commutes with $x,z$, each allowed map has the monomial shift displayed there and one constant coefficient. It suffices to determine those four constants near the CI top.

First,

$$
yD_x=-\theta/2,
\qquad yD_z=\theta/2,
\qquad yp=yq=y\theta=0.
$$

Hence $yv_{m,j}$ is $(\theta/2)(\partial_{D_z}-\partial_{D_x})G$ times $H$. Its leading $D_z^{d-1}$ coefficient is

$$
\frac{d-g_1}{2}
=\frac{d(2m+d+3)}{2(A+2)}=u_{m,j},
$$

which proves the first row of (11).

For the other constants use

$$
[y,f_z]=-\tfrac12 C_+,
\quad C_+=p\partial_q+P\partial_Q
-\bar q\partial_{\bar p}-\bar Q\partial_{\bar P},
$$

$$
[y,f_x]=-\tfrac12 C_-,
\quad C_-=q\partial_p+Q\partial_P
-\bar p\partial_{\bar q}-\bar P\partial_{\bar Q}.
$$

Evaluate the resulting highest-vector identities at

$$
\bar p=\bar q=\bar P=0,
$$

retaining $\bar Q$ as a variable. Then $D_x=0$, $D_z=q\bar Q$, and every highest vector has the nonzero leading coefficient prescribed by $g_0=1$. The needed coefficient identities are

$$
\begin{aligned}
C_+v_{m,j}&\rightsquigarrow\beta+2u_{m,j},\\
f_zv_{m+1,j}&\rightsquigarrow k+1,\\
C_-v_{m,j}&\rightsquigarrow\alpha,\\
yf_xf_zv_{m,j}&\rightsquigarrow-\tfrac12k(\alpha+1),\\
f_zv_{m,j-1}&\rightsquigarrow k.
\end{aligned}
\tag{14}
$$

Each arrow records the coefficient after the common monomial of the target highest vector is factored out. For the first identity, differentiation of $H$ contributes $\beta$, and differentiation of $G$ contributes $d-g_1=2u_{m,j}$. The second and fifth use $\partial_Q\theta=p$ and $\bar Q=D_z/q$. The third differentiates only $p^\alpha$. The fourth uses $[y,f_x]f_z$, since the terms with a remaining $f_x$ vanish on the displayed specialization. These are polynomial coefficient extractions, not evaluations of a physical matrix.

Since $b_{A,B-1}=f_zv/B$, subtracting its known upward component gives

$$
r_{m,j}
=\frac{u_{m,j}(k+1)}{B(B+1)}
-\frac{\beta+2u_{m,j}}{2B}
=-\frac{\beta(A+d+2)(B+d+1)}{2B(A+2)(B+1)}.
$$

Similarly $b_{A-1,B}=f_xv/A$ gives $l_{m,j}=-\alpha/(2A)$. Finally $b_{A-1,B-1}=f_xf_zv/(AB)$, after subtraction of its three known neighbors, gives

$$
v_{m,j}^{\mathrm{down}}
=-\frac{k(\alpha+1)}{2AB}
-\frac{k\,l_{m,j}}{B+1}
=-\frac{(m-c)(m+c+1)}{2AB(B+1)}.
$$

This proves every coefficient in (11). The tensor selection rule and commutation with $x,z$ then give (12) on the whole CI rectangle, including every boundary.

## Use in the actual mixed pairing

Equations (8), (12), and (13) directly act on the unequal-string transport families and the balanced residue-class basis of [ci-cross-lattice.md](ci-cross-lattice.md). No additional Clebsch--Gordan choice is required. The coefficients of all four neighbors are correlated by the same body representation and the same root operator; they cannot be varied independently.

The third form generally mixes the CI components. Composing (12) gives its actual quadratic action, with intermediate CI boundaries retained, so it also fixes the correlations between the mixed $H_0$ terms and the $P_0$ term in an actual compound family. The full physical symplectic multiplicity is restored by tensoring with its identity action.

The four-neighbor selection gives a further fixed-source consequence for the [Kronecker-extension obstruction](cycle-mixed-interface.md). An unequal cross-kernel source in a component with $|j|\ge2$ can reach no balanced target in one $y$ action. The $x,z$ parts of an arbitrary third linear form preserve its unequal CI component as well. The mixed-image theorem therefore makes the whole cross-kernel space supported on $|j|\ge2$ lie in $\ker H_0$ for every alternating $\Xi$.

Its dimension is

$$
\boxed{
2h\sum_{m=c}^{s+c}\sum_{d=2}^{c}(m-d+1)
=h(c-1)(s+1)(s+c)\qquad(c\ge2).}
\tag{15}
$$

This is one fixed cross-source space as $\Xi$ varies. Its full raw representatives still have the unique parameter-dependent repair $(0,f,-g_\Xi)$ from the mixed-image theorem; no fixed raw source is inferred. For label two $c=1$, this particular subspace is absent, and the positive varying-kernel bound of the mixed-image theorem remains the applicable statement.

This model is useful after a proposed net family has been reduced to a genuine mixed-body question. It supplies no generic-rank assertion by itself, and does not remove an actual family obstruction or any remaining incoming, eta, or higher-compound correction.
