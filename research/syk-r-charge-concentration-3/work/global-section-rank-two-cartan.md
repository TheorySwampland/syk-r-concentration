# The actual Cartan test for a minimal rank-two response

Date: 2026-10-28. Status: the Grassmann-line fiber calculation and exclusion of the fixed rank-two response with a one-dimensional generic first kernel are proved below. The separate general two-output criterion has additional rank-stratum and carrier hypotheses stated explicitly. Dense first-kernel image alone is not treated as dense global-kernel image.

The unit [entry](../ENTRY.md) was reread in full. The actual shared base, full coefficient slots, constant first term, paired source lifts, and Cartan equation are retained. No finite physical parameter enumeration or numerical exterior rank certificate is used.

## The Grassmann-line shadow

Put $p=2s\ge4$ and let

$$
\lambda_1=\rho\wedge a,\qquad \lambda_2=\rho\wedge b,
\qquad 0\ne\rho\in\Lambda^{p-1}R,\qquad\dim R=p-1,
$$

where $a,b$ are independent modulo $R\subset W^*$. The contraction shadow of this critical Grassmann line is

$$
N=\Lambda^{p-1}R\oplus a\Lambda^{p-2}R\oplus b\Lambda^{p-2}R,
\qquad\dim N=2p-1.
\tag{1}
$$

For $\rho_v:\mathcal E\to\mathcal A_v$, $\tau\mapsto v\tau$, one has

$$
\boxed{N\cap\operatorname{ann}(\ker\rho_v)
=\operatorname{span}\{\iota_v\lambda_1,\iota_v\lambda_2\}
\quad(v|_R\ne0).}
\tag{2}
$$

Indeed, choose $r_0\in R$ with $v(r_0)=1$, write $R=\mathbf k r_0\oplus R'$ with $v|_{R'}=0$, and replace $a,b$ by $a',b'$ annihilated by $v$. A basis of $N$ consists of

$$
r_0\det R',\ a'\det R',\ b'\det R',\
r_0a'\Lambda^{p-3}R',\ r_0b'\Lambda^{p-3}R'.
$$

Contraction has independent nonzero images on every displayed group containing $r_0$. Its kernel is the span of $a'\det R',b'\det R'$, proving (2). Thus for a source with this response row space,

$$
\boxed{\rho_v(\ker E_k)=\ker\lambda_1\cap\ker\lambda_2
\quad\text{inside }\mathcal A_v.}
\tag{3}
$$

The affine version retains the two corresponding offsets. This is a codimension-two image, unlike the preceding rank-one fiber.

## The fixed rank-two response branch

Let $K\subseteq K_1$ be a fixed actual source space with $\dim K=2p$. Suppose the full first equation has generic rank $2p-1$ and

$$
\Phi_\tau=c+E_\tau,\qquad
\boxed{\Gamma_k=\alpha(k)\Gamma_0,
\quad\Gamma_0=q_1\otimes\lambda_1+q_2\otimes\lambda_2,}
\tag{4}
$$

where $q_1,q_2$ are independent actual joint-column quotient classes and $\alpha:K\to\mathbf k$ is nonzero. Thus $\Gamma_0$ has rank two, while the image of $k\mapsto\Gamma_k$ is a line. Assume the first-kernel line fills $\mathbb P(K)$, as in the dense-image branch.

**Theorem.** This branch has no generic actual global kernel section.

Write

$$
E_0(\tau)=(t_1,t_2),\qquad t_j(v)=\lambda_j(v\tau_a).
$$

Its image, embedded in the compatible first target using $q_1,q_2$, is

$$
\boxed{\mathcal T=
\{(c a+r_1,c b+r_2):c\in\mathbf k,\ r_1,r_2\in R\},
\qquad\dim\mathcal T=2p-1.}
\tag{5}
$$

The common coefficient comes from the shadow vector $\rho$; the other two shadow summands in (1) supply independent $r_1,r_2$. Fixed signs can be absorbed in these coordinates.

First-image density forces $c(K)\subseteq\mathcal T$. If $c|_{\ker\alpha}$ had a nonzero kernel, that vector would span the generic first kernel and make it fixed; the fixed Cartan theorem would already exclude a global section. Thus in a putative surviving branch it is an isomorphism. Let $z:\mathcal T\to\ker\alpha$ be its inverse, and choose $k_*$ with $\alpha(k_*)=1$, adjusted by $z(c(k_*))$ so that $c(k_*)=0$. The complete first generator is

$$
\boxed{k_\tau=k_*-z(E_0(\tau)).}
\tag{6}
$$

Every $z(t)$ is an actual invisible source with its unique transport through the same $J$. Its constant first image is $t$, so it has not been declared first compatible by itself.

## The highest consequence of the full second equation

A generic global survivor makes the complete exact second obstruction vanish on (6). Its polynomial extension has degree at most two in the omitted coefficients and is genuine on this generator. The highest source term is $-z(E_0(\tau))$, whose free correction is the unique actual invisible-source correction. The degree-three equation is consequently

$$
\boxed{\mathcal P_{z(E_0(\tau))}(\tau)=0.}
\tag{7}
$$

The constant first term and all lower-degree second terms are retained before this extraction. For each fixed $t\in\mathcal T$, it gives the entire affine-fiber identity

$$
\mathcal P_{z(t)}(\tau)=0\quad(E_0(\tau)=t).
\tag{8}
$$

Set $Q_t(\theta)=F_\theta T_{z(t)}(\theta)\in\bar T$. It is quadratic in the raw coefficient tuple and linear in $t$. Multiplication of (8) by the universal vector gives its zero identity on the projected fiber.

## A slice factor depending on two offsets

For $v|_R\ne0$, (2) makes the projected fiber exactly

$$
\{\theta\in\mathcal A_v:
\lambda_1(\theta_a)=t_1(v),\quad
\lambda_2(\theta_a)=t_2(v)\}.
\tag{9}
$$

The evaluation $\mathcal T\to\mathbf k^2$, $t\mapsto(t_1(v),t_2(v))$, is surjective. When that pair is nonzero, scaling (9) and using homogeneous quadraticity makes $Q_t$ vanish on the hyperplane

$$
D_v(t,\theta)=t_2(v)\lambda_1(\theta_a)-t_1(v)\lambda_2(\theta_a)=0.
$$

Thus it is divisible by $D_v(t,-)$. Since both $Q_t$ and $D_v(t,-)$ are linear in $t$, and the latter forms span two dimensions, there is one linear quotient $R_v:\mathcal A_v\to\bar T$, independent of $t$, such that

$$
\boxed{Q_t(\theta)=D_v(t,\theta)R_v(\theta).}
\tag{10}
$$

For completeness, compare two parameters with independent $D_v$ forms and all their scalar linear combinations. The difference of their linear quotients would have to be divisible by infinitely many distinct linear forms, so it is zero. Linearity extends (10) also to parameters with zero evaluation pair.

## Two overlapping slices force zero

Take $v,w$ with independent restrictions to $R$. The same fixed response on the raw intersection gives

$$
D_v(t,\theta)R_v(\theta)=D_w(t,\theta)R_w(\theta)
\quad(t\in\mathcal T).
\tag{11}
$$

If $(\lambda_1(\theta_a),\lambda_2(\theta_a))\ne(0,0)$, the two functionals $D_v(-,\theta),D_w(-,\theta)$ on $\mathcal T$ are independent. Their restrictions to the independent two $R$ components in (5) are

$$
(-\lambda_2(\theta_a)v|_R,\lambda_1(\theta_a)v|_R)
$$

and the analogous pair with $w$. Equation (11) therefore forces $R_v(\theta)=R_w(\theta)=0$.

This functional condition is dense in the intersection: double contraction of $\rho\wedge a$ by $v,w$ has the nonzero component $(\iota_w\iota_v\rho)\wedge a$. Linearity extends the zero identity to the whole intersection.

For fixed generic $v$, choose a basis $w_i$ of $W$ with each $w_i|_R$ independent of $v|_R$. Such choices exist since $\dim R=p-1\ge3$. The intersections span every coefficient slot of $\mathcal A_v$:

$$
vE_{a_g-1}=\sum_i vw_iE_{a_g-2}.
$$

Hence $R_v=0$. Equation (10), followed by polynomial dependence on $v$, gives $F_{v\tau}T_{z(t)}(v\tau)=0$ for every $v,\tau,t$. Uniform fixed-cycle faithfulness then gives $z(t)=0$ for every $t$, contradicting its isomorphism property. This proves the theorem.

## A separate general two-output criterion

The fiber calculation (2)--(3) also applies when the Grassmann line varies with $k$ and the output has two fixed directions. It does not automatically produce two common linear response maps.

Suppose a leading cycle vanishes on the **entire** linear fiber $\ker E_k$ for generic $k$. On a fixed generic vector slice, write the two-row evaluation matrix

$$
A_v(\theta)=\bigl(\lambda_{j,k_i}(\theta)\bigr)_{j=1,2;\ i=1,\ldots,h}.
$$

A sufficient rank-stratum hypothesis is

$$
\boxed{\operatorname{codim}\{\operatorname{rank}A_v<2\}\ge2,
\qquad\operatorname{codim}\{A_v=0\}\ge3.}
\tag{12}
$$

Let $m=\dim\mathcal A_v$. Over the rank-two open, the incidence $A_v(\theta)k=0$ is an irreducible projective kernel bundle of dimension $m+h-3$. Over the rank-one and rank-zero loci its dimension is at most $m+h-4$ by (12). For generic $k$, the two independent restricted row functionals cut a linear slice of dimension $m-2$. Thus the component dominating the source is the same main component as that dominating the slice. The quadratic cycle row therefore belongs to the generic row span of $A_v$.

Its two rational row coefficients are polynomial: at each height-one prime some two-by-two minor is invertible, so Cramer's rule gives regularity there; a polynomial UFD has no rational function with poles only in codimension at least two. Homogeneity makes both coefficients linear in $\theta$.

Gluing additionally requires row rank two on generic pairwise vector-slice intersections. Isolating the two carrier values additionally requires row rank two on a dense open of the critical coefficient Grassmannian. Under these explicit hypotheses, uniqueness on overlaps gives two global linear response maps. The individual and nested actual carrier theorems make them fixed multipliers. Gauging them away makes the transports pure critical; critical product classification then supplies an injective derivation family with two actual response rows. [global-section-response-dimension.md](global-section-response-dimension.md) excludes that family when its source dimension exceeds two.

These conditions must be proved for the actual normal form. They are not supplied by the phrase “rank-two response.”

## Two algebraic failure mechanisms and the global-source boundary

These illustrations concern only polynomial row modules, not exterior models or physical parameter instances. The matrix and quadratic row

$$
A=\begin{pmatrix}x&0&z\\0&x&w\end{pmatrix},\qquad Q=t(w,-z,0)
$$

satisfy $Qk=0$ on the entire fiber $Ak=0$ for generic $k_3\ne0$. Their unique rational row coefficients are $(tw/x,-tz/x)$, with a genuine divisor pole; no polynomial coefficients exist. Here the rank-drop locus contains $x=0$.

There is also a component obstruction to dropping the second clause of (12). For a pencil $A=xA_0+yA_1$ with row rank two whenever $(x,y)\ne(0,0)$, a generic source can have the fiber $x=y=0$. A quadratic row $x^2\gamma$ vanishes on those generic-source fibers without necessarily belonging to the generic row span. The source-dominating incidence can lie over the codimension-two rank-zero locus. The second clause of (12) prevents this separate phenomenon.

Finally, when the first kernel has dimension greater than one, dense projection of its projective bundle onto the source does not imply the same projection for the global-kernel incidence or vanishing on whole first fibers. The actual theorem above avoids this gap by its one-dimensional generic first kernel and complete generator (6). The separate criterion requires whole-fiber leading-cycle vanishing as an additional hypothesis. No higher-corank global exclusion is inferred merely from dense first-kernel image.
