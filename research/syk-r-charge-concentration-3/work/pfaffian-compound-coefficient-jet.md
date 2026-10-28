# A coefficient-jet gap for the second compound

Date: 2026-10-28. Status: the coefficient-degree gap, injectivity of critical restriction, and first transverse quotient constraint below are proved. They do not eliminate critical or higher coefficient degrees, and they do not prove second-compound injection.

The unit [entry](../ENTRY.md) was reread for this continuation. This note is separate from the frozen [first-matrix quotient reduction](pfaffian-second-variation.md). It uses a factorable locus only to extract exact jets of a polynomial section of the full independent-entry family; no factorable matrix is proposed as an injective witness. No finite physical parameter rank calculation is used.

## Independent parameters and the scalar kernel

Let $q=2h+1\ge7$, $\dim W=2q+3$, $\dim U=q$, and $M=H_\eta(W)$ for full generic eta. Let $L=\Lambda^2W$, let $P$ be the polynomial ring on $\Lambda^2U^*\otimes L$, and let $\Omega$ be the universal alternating matrix of actual two-forms. We study homogeneous polynomial sections

$$
a\in P_m\otimes\Lambda^2U\otimes M^{q-1},
\qquad
(\Lambda^2\Omega)a=0\text{ in }M^{q+3}.
\tag{1}
$$

Coefficient degree $m$ means degree in the independent actual-entry coefficients, not exterior degree. Coefficients may depend rationally on eta. The eta boundary quotient in (1) remains present.

For a scalar generic alternating matrix $A$, write $p(A)$ for its maximal-Pfaffian null vector. The accepted [scalar second-compound kernel](pfaffian-third-residual.md) gives

$$
\ker(\Lambda^2A)=p(A)\wedge\bigl(\mathbb C[A]\otimes U\bigr).
\tag{2}
$$

Every coordinate of $p(A)$ has scalar coefficient degree $h$. Thus the scalar kernel has no homogeneous section below degree $h$, and its degree-$h$ part is exactly $p(A)\wedge U$. The latter parametrization by constant $U$ is injective: a fixed vector cannot be proportional to $p(A)$ for every generic $A$.

Fix a maximal-rank two-form $\beta$. The proved [simultaneous square theorem](pfaffian-independent-incidence.md) gives

$$
\beta^2:M^{q-1}\hookrightarrow M^{q+3}.
\tag{3}
$$

The same full-generic eta open supplies (3) for every maximal-rank beta. On the factorable coefficient locus $\Omega=A\beta$, equation (1) becomes

$$
\beta^2(\Lambda^2A)a(A\beta)=0.
\tag{4}
$$

Injectivity (3) permits canceling this one square, giving a scalar compound equation on the restriction.

## All transverse jets exclude coefficient degrees below h

**Theorem.** For every odd $q=2h+1\ge7$,

$$
\boxed{
\ker(\Lambda^2\Omega\text{ on }P\otimes\Lambda^2U\otimes M^{q-1})_m=0
\qquad(m<h).}
\tag{5}
$$

To prove this, first restrict a section of degree $m<h$ to $A\beta$. By (2)--(4), its restriction is zero. Now suppose every derivative of order less than $j$ vanishes on this factorable locus. Differentiate (1) in any $j$ constant coefficient directions. Every Leibniz term involving a positive derivative of $\Lambda^2\Omega$ contains a derivative of $a$ of order less than $j$, and vanishes there by induction. The surviving equation is

$$
\beta^2(\Lambda^2A)(D_1\cdots D_j a)(A\beta)=0.
\tag{6}
$$

After using (3), this is a scalar compound kernel of $A$ degree $m-j<h$. Equation (2) forces it to vanish. Induction applies to every collection of directions through order $m$. Those order-$m$ derivatives recover the entire coefficient tensor of $a$, proving $a=0$.

This proof keeps the section's full coefficient dependence. It does not assume that its first restriction or its normal derivatives are coefficient-constant. It also gives the same statement for polynomial dependence on both eta and the actual-entry coefficients: localize in the eta coefficients to apply the argument, then use torsionfreeness of the universal eta cohomology in degree $q-1<q$ to descend the zero section. Thus (5) is a genuine universal polynomial gap.

## Critical restriction is faithful

At degree $m=h$, the same argument starts with the following useful conditional statement:

$$
\boxed{
a(A\beta)=0\text{ for every scalar }A
\quad\Longrightarrow\quad a=0.}
\tag{7}
$$

Indeed, once the zero-th derivative vanishes, every derivative of order $j\ge1$ has scalar $A$ degree $h-j<h$, and the induction (6) applies. Thus restriction to one fixed maximal-rank factorable locus is injective on the entire critical kernel space.

By (2)--(4), every critical section has a unique restriction

$$
\boxed{a(A\beta)=p(A)\wedge v_\beta,
\qquad v_\beta\in U\otimes M^{q-1}.}
\tag{8}
$$

Allowing beta to vary, $v_\beta$ is a homogeneous degree-$h$ polynomial function of its actual two-form coefficients. This follows by applying a fixed linear inverse to the injective finite-dimensional coefficient map $v\mapsto p(A)\wedge v$.

Since $M^{q-1}$ has no incoming eta boundary, (8) also holds literally for the unique exterior representatives. Consequently the unique three-form primitive of $(\Lambda^2\Omega)a$ vanishes on the factorable locus itself. Its transverse derivatives need not vanish.

## The first normal equation retains its eta repair

Take a constant transverse direction $\dot\Omega=D\xi$, where $D$ is any scalar alternating matrix and $\xi\in\Lambda^2W$. Write

$$
c=(D\xi\cdot\partial_\Omega)a\big|_{\Omega=A\beta}.
$$

The derivative of the compound applied to (8) has only one surviving term, because $Ap(A)=0$. Therefore the literal first normal equation is

$$
\boxed{
\beta^2(\Lambda^2A)c
+\beta\xi\bigl(Dp(A)\wedge Av_\beta\bigr)
=\eta\gamma_1,}
\tag{9}
$$

where $\gamma_1$ is the unique differentiated three-form primitive. The coefficient degree of $c$ in $A$ is $h-1$. Neither the second term in (9) nor $\gamma_1$ can be discarded just because that degree is below the scalar kernel threshold.

Define the actual cohomology quotient

$$
Q_\beta=M^{q+3}/\beta^2M^{q-1}.
$$

Projecting (9) to $Q_\beta$ gives a concrete necessary condition. For fixed beta and xi, put $\bar v$ equal to the componentwise image of $v_\beta$ under

$$
x\longmapsto[\beta\xi x]\in Q_\beta.
$$

Then

$$
Dp(A)\wedge A\bar v=0
\qquad\text{for every scalar alternating }D.
\tag{10}
$$

For generic $A$, the vectors $Dp(A)$ range over the hyperplane $p(A)^\perp\subset U^*$, which has dimension $q-1\ge2$. Also $A\bar v$ belongs to that hyperplane, componentwise in $Q_\beta$. Equation (10) therefore forces $A\bar v=0$. Hence $\bar v$ is proportional to $p(A)$. But $\bar v$ is independent of $A$, while the line $\mathbb Cp(A)$ varies over a dense open of $\mathbb P(U)$. Thus $\bar v=0$.

We have proved that every component of the critical restriction satisfies

$$
\boxed{
v_{\beta,i}\in\mathcal D_\beta,
\qquad
\mathcal D_\beta=
\{x\in M^{q-1}:\beta\Lambda^2W\,x\subseteq\beta^2M^{q-1}\}.}
\tag{11}
$$

This deduction retains the eta repair through the cohomology quotient $Q_\beta$. It does not replace (9) by a literal divisibility statement in the exterior algebra.

## The precise first permitted socle obstruction

The square injection (3) extends to every source degree at most $q-1$: multiply a hypothetical lower kernel to degree $q-1$ and use the low socle vanishing, exactly as in the accepted lower-range first-matrix argument. Put

$$
L_\beta=M/\beta^2M.
$$

The same quotient Koszul-division argument then gives

$$
\boxed{\operatorname{Soc}(L_\beta)^d=0\qquad(d\le q+1).}
\tag{12}
$$

Explicitly, a socle class represented by $x\in M^d$ has unique relations $vx=\beta^2y(v)$ with $y(v)\in M^{d-3}$. Square injection in degrees $d-3$ and $d-2$ makes $y$ linear and gives $v y(v)=0$. Here $d-2\le q-1<q$, so this equality is literal. Koszul division writes $y(v)=va$; the eta cycle condition gives $\eta a=0$, and the low socle vanishing of $M$ makes $x-\beta^2a=0$. Degrees with negative primitives are handled by that same low socle vanishing.

The evident product subspace $\beta M^{q-3}$ is contained in $\mathcal D_\beta$. Multiplication by beta induces an injection

$$
\mathcal D_\beta/\beta M^{q-3}\hookrightarrow L_\beta^{q+1}.
$$

Indeed, if $\beta x=\beta^2y$, injectivity of beta on $M^{q-1}$ gives $x=\beta y$. The image is annihilated by $\Lambda^2W$, so every vector descendant is in $\operatorname{Soc}(L_\beta)^{q+2}$. Equation (12) makes the descendant map injective. Consequently

$$
\boxed{
\mathcal D_\beta/\beta M^{q-3}
\hookrightarrow
W^*\otimes\operatorname{Soc}(M/\beta^2M)^{q+2},
\qquad[x]\longmapsto\bigl(w\mapsto[w\beta x]\bigr).}
\tag{13}
$$

The degree $q+2$ on the right is the first socle degree not excluded by (12). Thus (11) does not establish $\mathcal D_\beta=\beta M^{q-3}$, much less $v_\beta=0$. Even the evident product subspace can be nonzero in the relevant range. The first normal equation has isolated an actual quotient obstruction rather than produced a first-compound kernel in its already excluded degree range.

The completed gain is uniform exclusion of every coefficient degree below $h$, faithful critical restriction (7), and the exact critical condition (11)--(13). A full second-compound theorem must still eliminate critical sections satisfying these conditions and all sections of larger coefficient degree, or prove a whole-independent-family obstruction. The all-degree goal remains open.
