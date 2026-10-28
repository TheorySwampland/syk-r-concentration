# A persistent common functional fixes the radical envelope

Date: 2026-10-28. Status: the fixed-envelope theorem and exact generic column-defect formula below are proved; independent review is pending. They require persistence of the common-functional type for the entire generic B radical at a fixed coefficient C. They do not assert that every actual radical has that type, or that the remaining D defect is at most one.

This note continues [product-proper-shadow.md](product-proper-shadow.md) and leaves all earlier notes unchanged. No finite-instance calculation or generic arbitrary-matrix replacement is used.

## Fixed coefficient and persistent type

Fix an even-dimensional RC coefficient $C\in\Lambda^qV$, with odd $q\ge5$, and put

$$
k=q-1,\qquad p=\frac{N-q+1}{2},\qquad
A=H_C^p,\qquad J=H_C^{p+1}.
$$

The argument concerns the actual product map on A and the actual family

$$
F_B:A\longrightarrow A^*,\qquad
F_B(a)(b)=b_B(a,b)=\operatorname{top}(Bab),
\qquad B\in\Lambda^kV.
$$

The bilinear form has symmetry

$$
b_B(b,a)=(-1)^p b_B(a,b).
$$

Assume

$$
P_0=\{a\in A:aA=0\text{ literally}\}=0.
\tag{1}
$$

Let $\mathcal O$ be a nonempty Zariski-open subset of the full B coefficient space where $F_B$ has maximal rank and

$$
\dim R_B=r\ge2,\qquad R_B=\ker F_B.
$$

The additional hypothesis is that the **entire** radical has common-functional product type throughout this open:

$$
\boxed{ab=\lambda_B(b)\omega_{B,a}
\qquad(a\in R_B,\ b\in A),\qquad 0\ne\lambda_B\in A^*.}
\tag{2}
$$

For each B the map $a\mapsto\omega_{B,a}$ is linear and injective by (1). Thus $[\lambda_B]\in\mathbb P(A^*)$ is uniquely determined. After shrinking $\mathcal O$, it is an algebraic map and admits a locally normalized lift. This follows directly by extracting the common rank-one factor of the product tensor on the kernel bundle.

Hypothesis (2) is stronger than finding a compressed residual at one pair $(B,D)$. It is a persistent type assumption with C fixed.

## The functional annihilates its radical

For each B in $\mathcal O$,

$$
\boxed{\lambda_B|_{R_B}=0.}
\tag{3}
$$

Indeed graded commutativity gives, for $a,a'\in R_B$,

$$
\lambda_B(a')\omega_{B,a}
=(-1)^p\lambda_B(a)\omega_{B,a'}.
$$

If $\lambda_B$ were nonzero on the radical, all the product forms $\omega_{B,a}$ would be proportional, contradicting the injective map from a space of dimension $r\ge2$. This proves (3), and also gives $R_B^2=0$ literally in this persistent branch.

Since $F_B$ has the displayed symmetry, its image is $R_B^\perp$. Hence (3) permits a choice of u, unique modulo $R_B$, such that

$$
F_B(u)=\lambda_B.
\tag{4}
$$

The class u is outside $R_B$.

## Constancy under actual B variation

**Theorem.** The projective functional $[\lambda_B]$ is constant on $\mathcal O$.

**Proof.** Fix a point B, abbreviate $R=R_B$, $\lambda=\lambda_B$, and choose u as in (4). Let $B'$ be any actual coefficient direction. For each $a\in R$, choose a local kernel section $a(s)\in R_{B+sB'}$ with $a(0)=a$. Differentiating its kernel equation gives

$$
F_B(\dot a)=-F_{B'}(a)
=-c_a\lambda,
\qquad c_a=\operatorname{top}(B'\omega_{B,a}).
$$

Therefore

$$
\dot a=-c_a u+r_a,\qquad r_a\in R.
\tag{5}
$$

Normalize $\lambda_{B+sB'}$ locally, and differentiate (2) against a fixed $b\in H_\lambda:=\ker\lambda$. The term containing the derivative of $\omega$ vanishes because $\lambda(b)=0$, while $r_ab=0$ by (2). The resulting literal identity is

$$
\boxed{-c_a\,ub=\dot\lambda(b)\omega_{B,a}
\qquad(a\in R,\ b\in H_\lambda).}
\tag{6}
$$

If the functional $a\mapsto c_a$ is zero, any nonzero a in (6) gives $\dot\lambda|_{H_\lambda}=0$. Otherwise it has a nonzero kernel because $r\ge2$, and choosing a nonzero a in that kernel gives the same conclusion. The injectivity of the product map ensures $\omega_{B,a}\ne0$ in either case.

Thus every actual B direction satisfies $\dot\lambda\in\mathbb C\lambda$: the differential of $B\mapsto[\lambda_B]$ is zero. Over characteristic zero, a rational map from the irreducible coefficient open with zero differential is constant. Equivalently, normalize by $\lambda_B(b_0)=1$ on an affine chart; all derivatives of its rational coordinate functions vanish, so those functions are constant. $\square$

Fix the resulting nonzero functional $\lambda$ from now on. The argument uses all actual B directions; no unrelated family of bilinear matrices is introduced.

## The fixed envelope

Define the degree-p common-functional envelope

$$
M= M_\lambda^p
:=\{h\in A:hH_\lambda=0\text{ literally}\}.
\tag{7}
$$

This is the degree-p part of the actual linked module described in [product-proper-shadow.md](product-proper-shadow.md#the-linked-cyclic-quotient-required-by-actual-realization). It is fixed because C and $\lambda$ are fixed.

Choose $b_0\in A$ with $\lambda(b_0)=1$. Every $h\in M$ satisfies

$$
hb=\lambda(b)\omega_h,
\qquad \omega_h=hb_0.
\tag{8}
$$

The map $h\mapsto\omega_h$ is injective: if $hb_0=0$, then $hA=0$, so $h=0$ by (1).

**Theorem.** For B in the persistent open,

$$
\boxed{\dim M=r+1,\qquad
R_B\subset M\text{ is a hyperplane},\qquad
M\subseteq\ker\lambda,\qquad M^2=0\text{ literally}.}
\tag{9}
$$

**Proof.** Certainly $R_B\subseteq M$. Choose a coefficient direction $B'$ for which $c_a\ne0$ for some a. Such a direction exists because the literal form $\omega_{B,a}$ is nonzero and the complementary ambient wedge pairing is perfect. Since the functional has already been shown projectively constant, (6) gives $uH_\lambda=0$, hence $u\in M$.

By (8), $F_B(M)\subseteq\mathbb C\lambda$. Equation (4) shows that this image is nonzero. Its kernel is $M\cap R_B=R_B$. Therefore

$$
0\longrightarrow R_B\longrightarrow M
\xrightarrow{\ F_B\ }\mathbb C\lambda\longrightarrow0,
$$

which proves $\dim M=r+1$ and the hyperplane assertion.

For any $h\in M$, choose $0\ne a\in R_B$. On one hand, $ah=\lambda(h)\omega_{B,a}$. On the other, $ha=\lambda(a)\omega_h=0$ by (3). Graded commutativity and $\omega_{B,a}\ne0$ give $\lambda(h)=0$. Thus $M\subseteq H_\lambda$, and (8) now gives $M^2=0$. $\square$

In particular the entire varying radical lies in one fixed literal zero-product subspace of dimension one larger. No bound on r has been deduced.

## Actual hyperplane freedom

Define

$$
\beta_B\in M^*,\qquad
\beta_B(h)=\operatorname{top}(B\omega_h).
$$

Then

$$
\boxed{F_B|_M=\lambda\otimes\beta_B,
\qquad R_B=\ker(\beta_B|_M)\quad(B\in\mathcal O).}
\tag{10}
$$

Most importantly, the actual full coefficient map is surjective:

$$
\boxed{\Lambda^kV\longrightarrow M^*,\qquad B\longmapsto\beta_B
\quad\text{is onto}.}
\tag{11}
$$

Indeed $M\hookrightarrow\Lambda^{2p}V$, $h\mapsto\omega_h$, is injective by (1). Dualize this injection using the perfect ambient pairing $\Lambda^kV\times\Lambda^{2p}V\to\mathbb C$. This gives exactly (11).

Thus the hyperplane freedom in (10) is supplied by the original exterior coefficient B. It does not come from replacing $F_B$ by a generic matrix. Intersecting with the maximal-rank and persistent-type open retains a nonempty generic set of these hyperplanes.

The corresponding actual complementary product space

$$
W_\lambda=\{\star\omega_h:h\in M\}
$$

is fixed of dimension $r+1$. The product spaces of the generic B radicals are its generic hyperplanes. In particular, a proper-space model for an entire persistent radical must be compatible with this one-dimension-larger actual linked envelope.

## Exact reduction of the column defect

Let D range over its actual odd coefficient space $\Lambda^{q-2}V$, and set

$$
\kappa=\dim\ker(D:M\to J^*)
\quad\text{at a generic D}.
\tag{12}
$$

This is the minimum kernel dimension of the actual D family on the fixed space M, not the kernel dimension of an arbitrary map with the same source and target.

**Theorem.** For an independent generic pair of actual coefficients $(B,D)$,

$$
\boxed{\dim\ker\bigl(A\xrightarrow{(B,D)}A^*\oplus J^*\bigr)
=\max\{\kappa-1,0\}.}
\tag{13}
$$

**Proof.** For B in $\mathcal O$, equations (9)--(10) give the exact kernel identity

$$
\ker(B,D)
=\ker(D|_M)\cap\ker\beta_B.
\tag{14}
$$

For D on its maximum-rank open, $\ker(D|_M)$ has dimension $\kappa$. If $\kappa=0$, the intersection is zero. If $\kappa>0$, surjectivity (11) says that the restriction of $\beta_B$ to this fixed kernel is nonzero for B in a nonempty open. Intersecting with $\mathcal O$ leaves a nonempty open, and its kernel on that $\kappa$-space has dimension $\kappa-1$.

Over the generic-D open these kernels form a vector bundle. The condition that $\beta_B$ restrict nontrivially is an open condition on the product of the actual coefficient spaces, and is nonempty in each D fiber. Hence the formula holds for independent generic B and D, proving (13). $\square$

Consequently the column is generically injective exactly when

$$
\boxed{\dim\ker(D|_M)\le1\quad\text{for generic actual D}.}
\tag{15}
$$

If the possible D kernel is a line, a generic actual B avoids it by (11). This is an exact reduction under the persistent-type hypothesis. It is not a claim of universal corank one for either B or D.

## A persistent annihilator of higher codimension

There is a broader fixed-envelope statement. Replace (2) by the following persistent hypothesis on a nonempty generic B open: for every $0\ne a\in R_B$, its literal bottom annihilator is the same subspace

$$
\operatorname{Ann}_A(a)=H_B\subseteq A,
\qquad \operatorname{codim}_A H_B=h,
\qquad r>h\ge1.
\tag{16}
$$

Equivalently, each nonzero a defines an injective actual product map $A/H_B\to\Lambda^{2p}V$. The common-functional theorem is the case $h=1$.

**Theorem.** Under (16), $H_B$ is constant on the generic B open. For the resulting fixed H, put $M_H=\operatorname{Ann}_A(H)$. Then

$$
\boxed{
M_H=F_B^{-1}(H^\perp),\qquad
\dim M_H=r+h,\qquad
R_B=\ker(F_B|_{M_H}),\qquad
M_H\subseteq H,\qquad M_H^2=0.}
\tag{17}
$$

**Proof of constancy.** The [actual maximal-rank radical-product theorem](frobenius-radical.md#product-constraint-at-maximal-coefficient-rank) gives $R_B^2=0$, so $R_B\subseteq H_B$. For a coefficient direction $B'$, the normal derivative of a kernel section is determined by

$$
F_B(\dot a)=-F_{B'}(a).
$$

Because $aH_B=0$, the right side belongs to $H_B^\perp$. Thus the induced derivative

$$
R_B\longrightarrow F_B^{-1}(H_B^\perp)/R_B
$$

has rank at most h. Since $r>h$, choose a nonzero a in its kernel. Its kernel section can then be differentiated with $\dot a\in R_B$. For any local section $b(s)\in H_{B+sB'}$, differentiate $a(s)b(s)=0$. The term $\dot a\,b$ vanishes, and hence $a\dot b=0$. The exact annihilator assumption in (16) forces $\dot b\in H_B$. Every normal derivative of the Grassmannian-valued map $B\mapsto H_B$ is zero. The same characteristic-zero argument as before makes H constant.

**Proof of the envelope formula.** Now every differentiated kernel section satisfies $\dot a\in M_H$, because H is fixed and $a(s)H=0$. Fix $0\ne a\in R_B$. The coefficient map

$$
\Lambda^kV\longrightarrow H^\perp,\qquad
B'\longmapsto F_{B'}(a)
$$

is onto: it is the ambient top-pairing dual of the injective product map $A/H\to\Lambda^{2p}V$ supplied by (16). The kernel derivative equation therefore gives $F_B(M_H)=H^\perp$.

One already has $M_H\subseteq F_B^{-1}(H^\perp)$ and $R_B\subseteq M_H$. The map onto $H^\perp$ has kernel R, so $\dim M_H=r+h$; this is the full dimension of the preimage, proving its equality in (17). Finally, for $m\in M_H$ and $0\ne a\in R_B\subseteq H$, one has $ma=0$. Graded commutativity gives $am=0$, and (16) forces $m\in H$. It follows that $M_H^2=0$. $\square$

In particular $r+2h\le\dim A$, since $M_H\subseteq H$ and $\dim H=\dim A-h$. This is a necessary dimension constraint on this persistent type.

## Repair in the higher-codimension frame

For generic B the exact column kernel is now

$$
\boxed{\ker(B,D)=\ker(D|_{M_H})\cap\ker(F_B|_{M_H}),
\qquad F_B(M_H)\subseteq H^\perp.}
\tag{18}
$$

Let $K_D=\ker(D|_{M_H})$, of generic dimension $\kappa_H$. The remaining map is the actual restriction

$$
F_B|_{K_D}:K_D\longrightarrow H^\perp.
\tag{19}
$$

Its target has dimension h, but (16) does not replace its coefficient family by arbitrary h-row matrices. In particular, without a further rank condition, the exact $h=1$ formula does not extend by simply subtracting h.

One explicit sufficient rank condition is

$$
\operatorname{rank}\left(A/H\xrightarrow{\ b\mapsto mb\ }\Lambda^{2p}V\right)=h
\qquad(0\ne m\in K_D).
\tag{20}
$$

Under (20), the actual family (19) has maximum rank $\min\{\kappa_H,h\}$. To see this, choose B of maximum restricted rank $\rho$. If $\rho<\min\{\kappa_H,h\}$, take a nonzero m in its kernel. The first normal equation for that same coefficient family puts $F_{B'}(m)$ in the fixed $\rho$-dimensional image for every $B'$. But the ambient duality in (20) makes $B'\mapsto F_{B'}(m)$ surjective onto $H^\perp$, a contradiction. Thus the asserted maximum rank follows.

If (20) holds on the generic-D kernel, it gives the genuine formula $\dim\ker(B,D)=\max\{\kappa_H-h,0\}$. It is an additional evaluation-rank hypothesis, not a consequence of (16), which only controls nonzero vectors in $R_B$. For $h=1$, (1) supplies the needed evaluation rank on every nonzero vector of $M_H$, recovering (13).

## A product-span constraint

Let $W_B=\operatorname{span}(R_B A)\subseteq\Lambda^{2p}V$ under (16). Then

$$
\boxed{\dim W_B\ge r+h-1.}
\tag{21}
$$

For $h=1$, this is the injectivity of the product map from R. For $h\ge2$, the r-dimensional linear space of maps

$$
R_B\hookrightarrow\operatorname{Hom}(A/H,W_B),\qquad
a\longmapsto(b\mapsto ab)
$$

has rank h at every nonzero point. Its projectivization avoids the rank-at-most-$h-1$ determinantal locus, of codimension $\dim W_B-h+1$. The projective intersection dimension theorem therefore gives $r-1<\dim W_B-h+1$, which is exactly (21).

Every complementary actual product belongs to $\ker\mathcal J_C$, where $\mathcal J_C(\Omega)=\iota_\Omega C$. Consequently

$$
\boxed{r+h-1\le\binom Nk-\operatorname{rank}\mathcal J_C.}
\tag{22}
$$

If C is concise, meaning its essential support is all of V, then $\operatorname{rank}\mathcal J_C=N$ and the right side is $\binom Nk-N$. Conciseness is stated as a separate condition; it is not imposed on an initial coefficient whose degree forces smaller support. Bound (22) constrains this persistent compression type and does not bound all odd endpoints.

## The remaining realization problem

The persistent generic-B hypothesis has converted a moving arbitrary-dimensional radical into a fixed linked envelope. In the common-functional case, the actual B coefficient supplies every hyperplane parameter. In the higher-codimension frame, the surviving coefficient family is precisely (19), with the additional rank issue explicit. The actual D action on either envelope, including its primitive image, remains to be controlled. Its generic kernel is not bounded by the arguments here.

Nor has persistence of the common-functional type been proved for every generic B radical. A compressed kernel at one coefficient pair does not satisfy the hypothesis used in differentiating (2). To use this reduction in a full-C argument, one must either establish that persistent type on a dominating coefficient incidence, exclude its actual linked envelope under full C variation, or prove the D bound in (15) for the envelopes that occur. The incoming cohomology quotient and those realization obligations remain intact.
