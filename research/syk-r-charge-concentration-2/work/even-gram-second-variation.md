# Even Gram second variation

Date: 2026-10-25. Author: Lacia research team. Status: an actual second-jet rank constraint, awaiting independent review.

The unit [entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used. This note continues the [even-source conormal](source-factor-even-block-barrier.md#actual-conormal-target), the [dual Gram rank theorem](dual-gram-highest-weight-rank.md#statement), and the [bounded sum exclusion](source-factor-sum-exclusion.md).

The new condition controls the dual Gram rank of every diagonal conormal zero at a small-codimension stratum. The normal curvature of that stratum disappears from the second variation precisely because the diagonal product vanishes. A remaining large radical must therefore contain a large linear space of sources having both high border sum length and small actual dual Gram rank. No exclusion of that joint locus is proved here.

## Setup

Let $q=2p+5\ge11$ be odd. Fix a symplectic space $U$ with two-form $L$ and dimension $M=3q-5$, and put

$$
\mathcal A=\Lambda^{q-5}U/\mathbb CL^p,
\qquad
\mathcal E=\Lambda^{q-1}U,
\qquad
\mathcal P=P_U^{q+1}.
\tag{1}
$$

Use the actual projected multiplication and primitive pairing

$$
L^{p-1}R_\delta(a)=\Pi(\delta a),
\qquad
Q(z,z')=\int_U L^{p-1}zz',
\qquad
G_\delta=R_\delta^*QR_\delta,
\tag{2}
$$

where $\delta\in\mathcal E$. For fixed $a\in\mathcal A$, its dual Gram form on the coefficient space is

$$
D_a(\gamma,\tau)
=Q(R_\gamma(a),R_\tau(a)).
\tag{3}
$$

The exact exterior adjoint formula identifies $D_a$ with the linear coefficient map

$$
\mathcal E\longrightarrow\mathcal E^*\cong\Lambda^{2q-4}U,
\qquad
\gamma\longmapsto aR_\gamma(a).
\tag{4}
$$

In particular, the cited dual Gram theorem gives

$$
r_a:=\operatorname{rank}D_a\ge D_q:=\binom{q+5}{4}
\qquad(a\ne0).
\tag{5}
$$

Let $Z\subseteq\mathcal E$ be a smooth locally closed stratum on which $G_\delta$ has constant corank $j$. Fix $\delta\in Z$, and write

$$
T=T_\delta Z,\qquad
c=\operatorname{codim}_{\mathcal E}Z,
\qquad
K=\ker G_\delta,
\qquad
A_q=\dim\mathcal A=\binom{3q-5}{q-5}-1.
\tag{6}
$$

Here $c$ is the coefficient-stratum codimension. The conormal product span may have dimension strictly smaller than $c$.

## Source repair

For $a\in K$, extend $a$ locally to a section of the radical bundle over $Z$. Its derivative defines an intrinsic linear map

$$
\mathcal B_a:T\longrightarrow\mathcal A/K,
\qquad
\mathcal B_a(\gamma)=[\partial_\gamma a].
\tag{7}
$$

The class in (7) does not depend on the chosen local extension: the derivative of a radical section vanishing at the base point lies in $K$. Denote by $\overline G_\delta$ the nondegenerate form induced on $\mathcal A/K$. Differentiating the radical equation gives

$$
\overline G_\delta(\mathcal B_a(\gamma),[u])
=-(\partial_\gamma G)_\delta(a,u)
\qquad(u\in\mathcal A).
\tag{8}
$$

The right side vanishes on $u\in K$ because $\gamma$ is tangent to a constant-corank stratum. Thus (8) also characterizes (7) without choosing local kernel sections.

This repair has a literal exterior equation. Put $z_a=R_\delta(a)$ and choose any representative $b_\gamma$ of $\mathcal B_a(\gamma)$. Then

$$
\boxed{
\delta\bigl(R_\gamma(a)+R_\delta(b_\gamma)\bigr)
=-\gamma z_a.
}
\tag{9}
$$

Indeed, $G_\delta a=0$ is equivalent to $\delta z_a=0$, by the primitive adjoint formula and exterior duality. Differentiating this identity gives (9). Its primitive output is well defined modulo $R_\delta(K)$, which is annihilated by $\delta$.

## Second variation at a diagonal zero

**Theorem.** Suppose $a\in K\setminus\{0\}$ satisfies the literal diagonal identity

$$
a z_a=0.
\tag{10}
$$

Then the restriction of its actual dual Gram form to the full stratum tangent space factors through the source repair:

$$
\boxed{
D_a|_{T\times T}
=\mathcal B_a^*\overline G_\delta\mathcal B_a.
}
\tag{11}
$$

Consequently,

$$
\boxed{
r_a-2c
\le\operatorname{rank}\mathcal B_a
\le A_q-j,
\qquad
r_a\le A_q-j+2c.
}
\tag{12}
$$

In particular every such source requires at least $D_q-2c$ independent first-order repairs modulo the radical, whenever this number is positive.

To prove (11), take a local curve $\delta(t)$ in $Z$ with $\delta(0)=\delta$, $\delta'(0)=\gamma$, and $\delta''(0)=\sigma$. Extend $a$ to a local radical section $a(t)$ along the curve, and write $b=a'(0)$. Differentiate

$$
G_{\delta(t)}(a(t),a(t))=0
$$

twice. Since $a$ is radical and the coefficient dependence of $G$ is quadratic, the result is

$$
0=2D_a(\gamma,\gamma)
+(\partial_\sigma G)_\delta(a,a)
+4(\partial_\gamma G)_\delta(a,b)
+2G_\delta(b,b).
\tag{13}
$$

Equation (8) makes the third term $-4G_\delta(b,b)$. The acceleration term is

$$
(\partial_\sigma G)_\delta(a,a)
=2\int_U\sigma\,a z_a=0
\tag{14}
$$

by (10). Hence $D_a(\gamma,\gamma)=G_\delta(b,b)$. Polarization in $\gamma$ proves (11).

The cancellation in (14) is essential: the coefficient stratum need not be linear, and its acceleration cannot otherwise be discarded. More generally, the difference between the two sides of (11) is the contraction of the stratum's normal second fundamental form with $-a z_a$.

Restricting a bilinear form to a subspace of codimension $c$ lowers its rank by at most $2c$. Thus

$$
r_a-2c\le\operatorname{rank}(D_a|_T)
\le\operatorname{rank}\mathcal B_a
\le\dim(\mathcal A/K),
$$

which proves (12). The lower bound in (5) is the specific exterior input that turns this second-jet identity into a uniform quantitative constraint.

## Entire isotropic subspace

Let

$$
\mathcal C_K
=\operatorname{span}\{a z_{a'}+a'z_a:a,a'\in K\},
\qquad e=\dim\mathcal C_K.
$$

First variation gives $e\le c$. The preceding bounded-sum note supplies a subspace $\mathcal L\subseteq K$ with

$$
\dim\mathcal L\ge\left\lfloor\frac{j}{e+1}\right\rfloor,
\qquad
a z_{a'}+a'z_a=0\quad(a,a'\in\mathcal L).
\tag{15}
$$

Every nonzero $a\in\mathcal L$ satisfies (10), so (12) holds for all such $a$. In particular,

$$
\boxed{
\mathbb P(\mathcal L)
\subseteq
\{[a]\in\mathbb P(\mathcal A):
\operatorname{rank}D_a\le A_q-j+2c\}.
}
\tag{16}
$$

The coefficient rank locus in (16) is the actual quadratic dual Gram locus, not a freely chosen determinantal variety.

Polarizing (11) in the source gives the compatible mixed identity

$$
\begin{aligned}
&Q(R_\gamma(a),R_\tau(a'))
+Q(R_\gamma(a'),R_\tau(a))
\\
&\qquad=
\overline G_\delta(\mathcal B_a(\gamma),\mathcal B_{a'}(\tau))
+\overline G_\delta(\mathcal B_{a'}(\gamma),\mathcal B_a(\tau))
\end{aligned}
\tag{17}
$$

for $a,a'\in\mathcal L$ and $\gamma,\tau\in T$. This is a symmetrized relation; it does not assert separate equality or orthogonality of its individual cross terms.

On the simultaneous row open, the earlier exterior consequences also remain available:

$$
\mathcal L^2R_\delta(\mathcal L)=0,
\qquad
\delta R_\delta(\mathcal L)=0,
\qquad
R_\delta(\mathcal L)\subseteq\mathcal P,
\qquad
\dim R_\delta(\mathcal L)=\dim\mathcal L.
\tag{18}
$$

## Scale at the surviving source-factor stratum

Put $N=3q-3$ and assume $q\ge31$. Only coefficient strata of codimension $c\le N-1$ can survive a dimension count that allows the line to move. The even-block barrier requires

$$
j>
\left\lfloor\frac{R_q^{\rm row}}{128}-2N\right\rfloor,
\qquad
R_q^{\rm row}=\binom{q-6}{(q-7)/2}.
\tag{19}
$$

The uniform scalar bound proved there is $R_q^{\rm row}>576N$. Since $j$ is integral, (19) implies $j>5N/2>2c$.

Write $C_q=\dim\mathcal E=\binom{3q-5}{q-1}$. The adjacent-binomial identity

$$
\frac{\binom{3q-5}{q-5}}{C_q}
=\frac{(q-1)(q-2)(q-3)(q-4)}
{(2q-3)(2q-2)(2q-1)(2q)}
<\frac1{16}
\tag{20}
$$

gives $A_q<C_q/16$. Therefore (15)--(16) imply

$$
\boxed{
\dim\mathcal L\ge\left\lfloor\frac jN\right\rfloor,
\qquad
D_q\le\operatorname{rank}D_a
\le A_q-j+2c
<\frac{C_q}{16}
\quad(0\ne a\in\mathcal L).
}
\tag{21}
$$

At the same time, (12) gives the uniform source-motion requirement

$$
\boxed{
\operatorname{rank}\mathcal B_a
\ge D_q-2N+2
\quad(0\ne a\in\mathcal L).
}
\tag{22}
$$

On the generic coefficient open from the bounded-sum theorem, every nonzero source in this $\mathcal L$ also has border sum length greater than

$$
T_q=
\left\lfloor
\frac{\binom{q+5}{4}-3q+4}{2q(q-5)+1}
\right\rfloor
\ge\left\lfloor\frac{q^2}{48}\right\rfloor.
\tag{23}
$$

Thus a remaining stratum forces a large linear space inside a severe low-rank cone of the actual dual Gram, outside the bounded-sum cone, while retaining all products in (18).

## Remaining issue

The uniform quartic lower rank in (5) does not contradict (21), because $A_q$ grows exponentially. A further proof could exclude sufficiently large linear spaces in the joint locus specified by (18), (21), and (23), or prove a stronger dual Gram rank bound for sources with such large border sum length.

The repair estimate (22) also identifies what a higher-order argument must control: source derivatives already span many directions in $\mathcal A/K$. They need not remain inside $\mathcal L$, so its product identities cannot simply be applied to subsequent derivatives. No automatic higher-order vanishing or generic matrix transversality is inferred. The full source-factor exclusion and R-charge concentration problem remain open.
