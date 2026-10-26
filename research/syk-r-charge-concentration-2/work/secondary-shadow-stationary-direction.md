# Stationary direction of the actual secondary shadow

Date: 2026-10-27. Author: Lacia research team. Status: a first-equation variation constraint and a motion bound, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The primitive correction in [secondary-shadow-primitive-correction.md](secondary-shadow-primitive-correction.md) cannot simply be removed from the source-shadow bound. This note retains that correction and differentiates its defining source relation under full actual $H$ variation. If a coefficient direction leaves the cohomological radical stationary to first order, it must send every primitive correction into a specific boundary space determined by the actual source shadow. This also gives a literal exterior-product containment and an exponential lower bound on the motion of a nonzero correction. It does not give an upper bound on the correction dimension.

## Coupled space

Let $q\ge29$ be odd, $N=3q-3$, and $E=\Lambda W$. Fix a coefficient $\eta\in E^q$ on the open where

$$
\eta:E^t\longrightarrow E^{q+t}
\quad\text{is injective for }t\le q-2.
\tag{1}
$$

Vary $H$ in the open subset of the full space $E^{q-5}$ on which

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{2}
$$

Work at a general point of a nonempty open where all ranks and dimensions used below are constant. Put

$$
\mathcal C=\mathsf H_\eta^{q+1},\qquad
R=\ker\overline H\subset\mathcal C,\qquad
K=\ker(\eta H^{-1}\eta)\subset E^{q-4}.
\tag{3}
$$

As before, $R\cong K/HW$. A cycle representative $d$ of a radical class has an actual source $c$, unique after the choice of representative, with

$$
Hd=\eta c,\qquad \eta d=0.
\tag{4}
$$

Fix a linear section from $\mathcal C$ to the literal cycle space $Z_\eta^{q+1}$. Let $\widetilde R$ be the resulting representatives and define

$$
F_R=W\widetilde R+\eta E^2
\subset Z_\eta^{q+2},
$$

$$
\mathcal S_1=(WK+HE^2)/HE^2,
\qquad
D=F_R\cap\ker H.
\tag{5}
$$

The space $F_R$ is independent of the section: changing a representative by a boundary in $\eta W$ changes its linear multiples by elements of $\eta E^2$. The space $D$ is precisely the unique literal representative space $\mathcal D_1$ from the primitive-correction note. In particular, all of its elements are actual shadow corrections, with the first equation retained.

Write $s=\dim\mathcal S_1$, $\delta=\dim D$, and $m=\dim(WR)$ in cohomology. Directly from (4), with the sign from passing a vector through odd $\eta$, one has

$$
B_R:=HF_R=\eta(WK+HE^2).
\tag{6}
$$

Signs do not affect this subspace equality. The injectivity in (1), and the low-degree injectivity implied by (2), give

$$
\dim B_R=s+\binom N2,
\qquad
\dim F_R=m+\binom N2,
\qquad
m=s+\delta.
\tag{7}
$$

Thus $B_R$ is the particular boundary space selected by the source shadow. Replacing it by all boundaries would lose information.

## Radical motion

Let

$$
\beta:E^{q-5}\longrightarrow\operatorname{Hom}(R,\mathcal C/R)
\tag{8}
$$

be the differential of the map $H\mapsto R(H)$ into its Grassmannian. Set

$$
T_R=\ker\beta,\qquad g_R=\operatorname{rank}\beta.
\tag{9}
$$

These are, respectively, the actual coefficient directions along which $R$ is stationary to first order and the dimension of its first-order motion. There is an exact exterior description of them. Define

$$
P_R=\operatorname{span}\{de:d\in\widetilde R,\ e\in Z_\eta^{q+1}\}
\subset E^{2q+2}.
\tag{10}
$$

Products in (10) are well defined on cohomology representatives, since a boundary annihilates every cycle. Under the perfect exterior pairing between $E^{q-5}$ and $E^{2q+2}$,

$$
\boxed{T_R=P_R^\perp,\qquad g_R=\dim P_R.}
\tag{11}
$$

To prove (11), use the symmetric form

$$
b_H([d],[e])=\int Hde
\tag{12}
$$

on $\mathcal C$. Its radical is $R$. If $d(H)$ is a local radical section and $\Phi\in E^{q-5}$, differentiation gives

$$
b_H(\dot d,e)=-\int\Phi de
\quad\text{for every }[e]\in\mathcal C.
\tag{13}
$$

The induced form on $\mathcal C/R$ is nondegenerate. Therefore $\beta(\Phi)=0$ exactly when the right side of (13) vanishes for every radical vector and every cycle class. This is (11). The same identity with $e\in R$, and all actual $\Phi$, also recovers the familiar literal relation $\widetilde R^{\,2}=0$ at a general full-$H$ point.

## Stationary-direction theorem

**Theorem.** At the general point specified above,

$$
\boxed{T_R D\subset B_R=\eta(WK+HE^2).}
\tag{14}
$$

In particular, for every $z\in D$, the map

$$
E^{q-5}\longrightarrow E^{2q-3}/B_R,
\qquad \Phi\longmapsto[\Phi z]
\tag{15}
$$

factors through the actual radical differential $\beta$.

**Proof.** The constant-rank assumption makes $R(H)$, $F_{R(H)}$, and $D(H)$ local vector subbundles. Extend $z$ to a local section $z(H)\in D(H)$. Since $Hz(H)=0$,

$$
H\dot z=-\Phi z.
\tag{16}
$$

Write this section locally as

$$
z(H)=\sum_i v_i(H)d_i(H)+\eta b(H),
\tag{17}
$$

where the $d_i(H)$ are cycle representatives from the fixed linear section of local radical sections. For $\Phi\in T_R$, each $\dot d_i$ lies in $\widetilde R$ at the base point. Differentiating (17) consequently gives

$$
\dot z\in W\widetilde R+\eta E^2=F_R.
\tag{18}
$$

Both the changes in the vectors $v_i$ and the boundary repair $\eta\dot b$ are included here. Equations (16) and (18) give (14). The factorization follows because (15) vanishes on $\ker\beta$. $\square$

This proof uses the moving source-shadow relation and its boundary repair. Differentiating $D\widetilde R=0$ alone would not produce the specified target $B_R$ in (14): those product identities already follow termwise from (17), $\widetilde R^{\,2}=0$, and $\eta\widetilde R=0$.

There is a useful dual formulation. Let

$$
U_R=B_R^\perp\subset E^q
\tag{19}
$$

under the pairing with $E^{2q-3}$. Then (11) and (14) imply

$$
\boxed{U_R D\subset P_R,\qquad
\operatorname{codim}_{E^q}U_R=s+\binom N2.}
\tag{20}
$$

Indeed, $u\in U_R$, $z\in D$, and $\Phi\in T_R$ satisfy $\int u\Phi z=0$. Hence $uz$ annihilates $T_R$, whose annihilator is exactly $P_R$. Equation (20) is a collective literal exterior-product containment; it retains the actual source shadow through the definition of $U_R$.

## Exponential motion floor

For every nonzero $z\in E^{q+2}$, ordinary exterior multiplication satisfies

$$
\rho(z):=\operatorname{rank}\bigl(E^{q-5}\xrightarrow{\,z\,}E^{2q-3}\bigr)
\ge L_q:=\binom{2q-5}{q-5}.
\tag{21}
$$

One proof degenerates a nonzero leading monomial of $z$ to a decomposable form by a diagonal one-parameter action. Rank can only drop in that limit, and multiplication by a decomposable $(q+2)$-form has rank $\binom{N-q-2}{q-5}=L_q$.

If $D\ne0$, choose $0\ne z\in D$. By (15), the rank after quotienting the target by $B_R$ is at most $g_R$. Quotienting loses at most $\dim B_R$. Therefore

$$
\boxed{g_R+s+\binom N2\ge L_q.}
\tag{22}
$$

Equivalently, using (7),

$$
g_R\ge L_q-m+\delta-\binom N2
\ge L_q-N\dim R+\delta-\binom N2.
\tag{23}
$$

Negative right sides simply give no additional bound. In particular, a nonzero correction cannot coexist with a source shadow and radical motion whose dimensions sum to less than $L_q-\binom N2$.

There is also a bound for the correction's own motion. Let

$$
\gamma:E^{q-5}\longrightarrow
\operatorname{Hom}(D,Z_\eta^{q+2}/D)
\tag{24}
$$

be the differential of $H\mapsto D(H)$. For fixed $0\ne z\in D$, equation (16) says that composing the evaluation $\gamma_z$ with the well-defined map induced by $H$ is $\Phi\mapsto-\Phi z$. Thus

$$
\boxed{\operatorname{rank}\gamma\ge
\operatorname{rank}\gamma_z\ge\rho(z)\ge L_q
\quad\text{whenever }D\ne0.}
\tag{25}
$$

The exponential quantity in (21)--(25) comes from literal multiplication, rather than the much smaller known cohomological multiplier bound. The price in (22) is the exact source-shadow boundary dimension, including the $\binom N2$ boundary repairs.

## Scope

Equations (14) and (20) are new constraints on the actual primitive correction, and (22)--(25) quantify the motion needed to accommodate one. They apply on a general full-$H$ constant-rank open for fixed generic $\eta$. They are not specialized to $H=X^{(q-5)/2}$ without an additional specialization argument.

No upper bound for $\delta$ is proved. A large source shadow can absorb the floor in (22), and substantial radical motion is not itself a contradiction. In particular these statements neither establish low-matrix-rank avoidance for the source-shadow map nor exclude a one-factor source modulo $HW$. The corrected radical bound from the primitive-correction note therefore remains conditional on further control of $D$.
