# Canonical transport and the extension–Betti bridge

Date: 2026-10-27. Author: Lacia. Status: exact transport, uniqueness, and extension-map statements, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

Canonical normalization leaves the distinguished Betti obstruction unchanged and makes any possible colon lift unique. For a fixed small multiplier kernel, the entire constant-kernel motion injects linearly into one common Betti group. The principal extension obstruction is consequently identified with the quotient of this actual distinguished-class space by its original line. Principal-module rigidity also forbids every degree-zero return map from the small projected factor module, or its saturation, to the ambient balanced kernel.

These statements distinguish the raw image, its saturation, and the full contraction kernel. They do not show that the distinguished class vanishes or bound the dimension of its moving family sufficiently for the projected conormal estimate.

## Actual setup

Let $q\ge5$ be odd, $\dim R=m=3q-2$, $E=\Lambda R$, and $\ell=q-3$. Fix a balanced coefficient $\gamma\in E_q$ on the coefficient open of the [canonical normalization theorem](20261027-hyperplane-incidence-primitive-alignment.md). Write

$$
H=\operatorname{Ann}(\gamma)/(\gamma),
\qquad A=H^q,
\qquad \Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
$$

Fix $0\ne b\in H^{q+1}$ and

$$
J=\ker(E_\ell\xrightarrow{b}H^{2q-2}),
\qquad r=\operatorname{codim}J\le2q(q-3).
\tag{1}
$$

Let $J_{\mathrm{dec}}$ be the span of the decomposable elements of $J$. Every hyperplane in $R$ contains a support of such an element. The canonical representative $b^\circ$ satisfies

$$
F b^\circ=0\qquad(F\in J_{\mathrm{dec}}).
\tag{2}
$$

Its actual primitive map $P_b^\circ:J\to E_{q-2}$ therefore vanishes on $J_{\mathrm{dec}}$.

Fix a volume on $R$ and identify $J^\perp$ with the literal image

$$
\widehat B=b^\circ A\subset E_{2q+1}.
$$

Put $S=\operatorname{Sym}(R^*)$, with universal vector $v$, and define the common contraction kernel

$$
M_J=\ker\left[S\otimes\widehat B\xrightarrow{v\wedge}
S(1)\otimes E_{2q+2}\right].
\tag{3}
$$

The ambient balanced kernel and its actual quadratic factors are

$$
\mathscr K=\ker\left[S\otimes A\xrightarrow{v\wedge}
S(1)\otimes H^{q+1}\right],
\qquad
\kappa_v(u)=\left[v\Gamma^{-1}(vu)\right].
\tag{4}
$$

As in the [distinguished-obstruction note](actual-distinguished-betti-obstruction-20261027.md), write

$$
P_b=b^\circ\mathscr K\subseteq N_b=P_b^{\mathrm{sat}}\subseteq M_J,
$$

and retain the class

$$
\zeta_b=[z_b]\in
\operatorname{Tor}^{S}_{2q-2}(M_J,\mathbb C)_{2q},
\qquad
z_b(u)(v)=b^\circ v\Gamma^{-1}(vu).
\tag{5}
$$

Here $P_b$ denotes a polynomial module, while $P_b^\circ$ denotes the primitive map in (2).

## Literal invariance under normalization

For any boundary change $\widetilde b\mapsto\widetilde b+\gamma c$, all of the following remain literally unchanged:

$$
\boxed{
\widetilde b A,\qquad P_b,\qquad N_b,\qquad M_J,
\qquad z_b,\qquad\zeta_b.
}
\tag{6}
$$

Every vector in $A$ is represented by a $\gamma$-cycle, so multiplication by $\gamma c$ kills it. The same applies to every actual factor representative $v\Gamma^{-1}(vu)$. In particular, its contribution to (5) is zero before passing to any quotient. This proves (6).

The normalization changes the full primitive operator only by vector multiplication. If $\widetilde b=b^\circ+\gamma u$, then

$$
\Gamma^{-1}(F\widetilde b)
=\Gamma^{-1}(F b^\circ)-Fu
\qquad(F\in E_{q-2}),
$$

because $q-2$ and $q$ are odd. Thus canonical normalization fixes a gauge for a possible lift; it does not itself remove the distinguished obstruction.

## Unique possible colon lift

Let $\mathcal Q$ be the quotient bundle on $X=\mathbb P(R)$, put $\mathcal K_J=\widetilde M_J$, and retain

$$
\mathcal E=\Lambda^\ell\mathcal Q,
\qquad \mathcal T=\Lambda^{\ell+1}\mathcal Q,
\qquad \mathcal F=\Lambda^{\ell+2}\mathcal Q(1).
$$

**Proposition.** Under (1),

$$
\boxed{H^0(X,\mathcal T\otimes\mathcal K_J)=0.}
\tag{7}
$$

The inclusion $\mathcal K_J\subseteq\mathcal E^*$ embeds this section space into

$$
H^0(X,\mathcal Hom(\mathcal E,\mathcal T))=R.
$$

A section in the smaller space is multiplication by a vector $u$ and vanishes on the projected image of $J$. Consequently $Fu=0$ for every $F\in J$. For a decomposable $F$ with support $L$, this means $u\in L$. Hyperplane coverage makes the intersection of all these supports zero: a hyperplane avoiding a nonzero $u$ could contain none of them. Hence $u=0$, proving (7).

In the exterior Euler sequence defining the lifting class, (7) says that the global lift map is injective. Equivalently, in the Koszul description,

$$
\Lambda^{2q-1}R^*\otimes(M_J)_1
\longrightarrow\Lambda^{2q-2}R^*\otimes(M_J)_2
\tag{8}
$$

is injective. Since $(M_J)_0=0$, this also gives the adjacent first-strand vanishing

$$
\boxed{\operatorname{Tor}^{S}_{2q-1}(M_J,\mathbb C)_{2q}=0.}
\tag{9}
$$

The uniqueness uses the actual kernel geometry through (7), not merely Koszul exactness in an ambient free module.

Recall the exterior description

$$
(M_J)_1\cong G_J,
\qquad G_J=\{c\in E_{2q}:Rc\subseteq\widehat B\},
\qquad c\longmapsto(v\longmapsto vc).
\tag{10}
$$

Cancellation of (5) is equivalent to a linear map $L:E_{2q-1}\to G_J$ satisfying

$$
b^\circ v\Gamma^{-1}(vu)=vL(vu)
\qquad(u\in E_{2q-2},\ v\in R).
\tag{11}
$$

By (8), there is at most one such $L$. If it exists, it is forced to be

$$
\boxed{L(z)=b^\circ\Gamma^{-1}(z).}
\tag{12}
$$

To prove this conclusion, vanishing of $\zeta_b$ gives primitive alignment on $J$. The normalized primitive already vanishes on $J_{\mathrm{dec}}$, so its aligning vector belongs to every decomposable support and is zero. Hence $P_b^\circ=0$ on all of $J$. Taking the transpose of this zero primitive map gives

$$
b^\circ E_q=b^\circ\operatorname{Ann}(\gamma)^q=\widehat B.
$$

Equivalently, $b^\circ\Gamma^{-1}(z)$ belongs to $G_J$ for every $z$. It satisfies (11) since $b^\circ$ has even degree, proving (12); uniqueness follows from (8).

Thus the full criterion in this gauge is

$$
\boxed{
\zeta_b=0
\iff P_b^\circ|_J=0
\iff b^\circ E_q=\widehat B
\iff b^\circ E_{q-1}\subseteq G_J.
}
\tag{13}
$$

These are equivalent tests. No inclusion in the last two tests is inferred solely from the decomposable vanishing (2).

## Common Betti group for a fixed kernel

Define the actual constant-kernel space

$$
V_J=\{c\in H^{q+1}:Jc=0\}.
$$

For every $c\in V_J$, literal top pairing gives $cA\subseteq\widehat B$. The same module $M_J$ therefore receives all actual cycles

$$
z_c(u)(v)=c^\circ v\Gamma^{-1}(vu).
$$

The canonical normalization is linear on $V_J$, and (6) also shows that these tensors are intrinsically linear in the cohomology class. Thus there is a linear map

$$
\mathcal Z_J:V_J\longrightarrow
\operatorname{Tor}^{S}_{2q-2}(M_J,\mathbb C)_{2q},
\qquad c\longmapsto\zeta_c.
\tag{14}
$$

Here the target uses the fixed $J$, even if $c$ has a larger multiplier kernel. Its zero class is equivalent to alignment of the primitives of $c$ on this fixed $J$.

**Theorem.** If, in addition to (1),

$$
r<R_q:=\binom{2q-3}{q-3},
$$

then $\mathcal Z_J$ is injective.

Suppose $\zeta_c=0$. Alignment on $J$, followed by the common canonical normalization, gives $Jc^\circ=0$ literally. If $c\ne0$, then $c^\circ\ne0$. The standard nonzero-coefficient multiplication minor gives

$$
\operatorname{rank}(c^\circ:E_\ell\to E_{2q-2})\ge R_q.
$$

But its kernel contains $J$, so this rank is at most $r$, a contradiction. Hence $c=0$, proving injectivity.

Consequently every nontrivial constant-kernel direction has a nonzero distinguished class independent from the original one:

$$
\boxed{
V_J/\mathbb Cb\hookrightarrow
\operatorname{Tor}^{S}_{2q-2}(M_J,\mathbb C)_{2q}/\mathbb C\zeta_b.
}
\tag{15}
$$

## Principal extension bridge

Let $C_b=Eb\subset H$ and $Q_b=H/C_b$. The [principal rigidity theorem](20261027-principal-module-rigidity-and-cyclic-extension.md) gives

$$
\operatorname{End}_E^0(H)=\mathbb C,
\qquad V_J=\operatorname{Hom}_E^0(C_b,H),
$$

and the connecting map identifies

$$
\mathfrak E_b:=
\ker\left[\operatorname{Ext}^1_E(Q_b,H)_0
\longrightarrow\operatorname{Ext}^1_E(H,H)_0\right]
\cong V_J/\mathbb Cb.
\tag{16}
$$

Combining (15) and (16) gives a canonical injection

$$
\boxed{
\mathfrak E_b\hookrightarrow
\operatorname{Tor}^{S}_{2q-2}(M_J,\mathbb C)_{2q}/\mathbb C\zeta_b.
}
\tag{17}
$$

Its image is exactly $\mathcal Z_J(V_J)/\mathbb C\zeta_b$. Thus it identifies the extension obstruction with an actual family of distinguished syzygies. It does not identify $\mathfrak E_b$ with the whole Betti quotient or bound that family's dimension.

In particular, a scalar extension of $C_b\to H$ corresponds to the original line $\mathbb C\zeta_b$. A nontrivial projective motion with constant $J$ gives a nonzero class in both quotients (16) and (17).

## No degree-zero return map

There is a separate restriction on attempts to use principal rigidity to lift a projected factor module back to the ambient kernel.

The ambient rank is

$$
d=\operatorname{rank}_S\mathscr K
=\binom{3q-3}{q-1}-\binom{3q-3}{q-2}
=\frac{q}{2q-1}\binom{3q-3}{q-1}.
\tag{18}
$$

For completeness, write $R=W\oplus\mathbb Cv$ and $\eta=\gamma\bmod v$. Balancedness makes multiplication by $\eta$ injective in degree $q-2$, and top pairing on $W$ makes it surjective in degree $q-1$. The unique factor representatives identify $K_v$ with $v\operatorname{Ann}(\eta)^{q-1}$, giving (18). In particular this fiber dimension is constant.

Also

$$
d\ge\frac{q(3q-3)(3q-4)}{2(2q-1)}>2q(q-3).
\tag{19}
$$

The first inequality uses $\binom{3q-3}{q-1}\ge\binom{3q-3}{2}$. After clearing the positive factors, the second follows from

$$
(3q-3)(3q-4)-4(2q-1)(q-3)=q(q+7)>0.
$$

**Proposition.** For every nonzero $c\in V_J$, let $P_c=c^\circ\mathscr K$ and $N_c=P_c^{\mathrm{sat}}$. Under (1),

$$
\boxed{
\operatorname{Hom}_S^0(P_c,\mathscr K)=0,
\qquad \operatorname{Hom}_S^0(N_c,\mathscr K)=0.
}
\tag{20}
$$

Indeed, the actual surjection $f_c:\mathscr K\twoheadrightarrow P_c$ has rank at most $r<d$. If $g:P_c\to\mathscr K$ has degree zero, then $gf_c$ is scalar by principal rigidity of $\mathscr K$. A nonzero scalar would make $f_c$ injective, contradicting its rank. The zero scalar makes $g=0$ by surjectivity. A map from $N_c$ restricts to zero on $P_c$; since $N_c/P_c$ is torsion and $\mathscr K$ is torsion-free, it too is zero.

Every degree-zero map $M_J\to\mathscr K$ therefore kills $P_c$ and factors through $M_J/P_c$. In particular, such a map cannot transport the nonzero raw distinguished class back to the ambient last syzygy.

Statement (20) concerns degree-zero maps to $\mathscr K$. It makes no assertion about a map from a twisted dual module; the symmetry of the quadratic factor map supplies a dual relation, not the return map excluded here.

## Conditional scheme interface

Assume additionally the scheme-alignment statement for the fixed-kernel family, as supplied by the separate scheme argument in the range $r\le(q-3)(q+3)$. Let $\mathscr A$ be the Plücker coordinate ring and put

$$
T_J=H^0_{\mathfrak m}\bigl(\mathscr A/(J^\perp)\bigr)_1,
\qquad
\bigl(\mathscr A/(J^\perp)\bigr)_1=J^*.
$$

Scheme alignment says that the scalar components of the normalized primitive vanish after sheafification on the projective linear section. Consequently

$$
\boxed{
P_c^\circ\in E_{q-2}\otimes T_J
\qquad(c\in V_J).
}
\tag{21}
$$

The two linear maps $c\mapsto P_c^\circ$ and $c\mapsto\zeta_c$ have the same kernel by (13), applied with the fixed $J$. They therefore canonically identify their actual images:

$$
\boxed{
\{P_c^\circ:c\in V_J\}
\xrightarrow{\sim}
\{\zeta_c:c\in V_J\},
\qquad P_c^\circ\longmapsto\zeta_c.
}
\tag{22}
$$

Both parametrizations are injective when $r<R_q$. Equation (22) is an identification of these actual image spaces only. It supplies no map on all of $E_{q-2}\otimes T_J$, no bound on $T_J$, and no assertion that an arbitrary vertex-torsion tensor satisfies the principal primitive equation.

## Remaining relation

The canonical gauge gives the unique candidate (12), but does not prove that its values lie in $G_J$. Equivalently, it does not prove the literal equality $b^\circ E_q=b^\circ A$. The extension bridge (17) identifies the constant-kernel part of image motion, but supplies no dimension bound for its actual image in the Betti quotient.

The vanishing test (13) requires the normalized primitive to vanish on the full vector space $J$. Vanishing on the entire projective Grassmannian linear-section scheme can still leave a contribution from degree-one torsion supported at the irrelevant vertex of its Plücker coordinate quotient. Beyond the actual-image identification (22), no map from the full vertex-torsion tensor space to the degree-one colon boundary in (11) is established here.

Thus principal rigidity cannot be used by inserting an unproved degree-zero return lift: those lifts are ruled out by (20) throughout the range (1). A further argument must control the actual family $\mathcal Z_J(V_J)$, the relative linear boundary in the preceding distinguished-obstruction note, or the more general tangent directions whose kernel moves. No new RC range or projected $9\rho$ estimate is claimed.
