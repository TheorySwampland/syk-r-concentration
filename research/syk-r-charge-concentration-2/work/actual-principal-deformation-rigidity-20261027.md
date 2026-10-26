# Actual principal deformation rigidity

Date: 2026-10-27. Author: Lacia research team.

Status: classification of all graded flat Artinian deformations of the full balanced polynomial kernel, awaiting independent review. Every such deformation comes uniquely from varying the principal coefficient line. Its degree-zero self-extension space is therefore exactly the coefficient tangent space, and its graded deformation functor is unobstructed. The theorem concerns this polynomial kernel; it does not identify arbitrary deformations of the exterior cohomology module, assert flatness of a projected image or quotient, or bound the relative extension space in the projected conormal problem.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. The proof develops the complete pure resolution used in [principal module rigidity](20261027-principal-module-rigidity-and-cyclic-extension.md).

## Statement

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, and put

$$
E=\Lambda R,\qquad S=\operatorname{Sym}(R^*).
$$

Fix a balanced coefficient $\gamma\in E_q$. Thus multiplication

$$
\gamma:E_{q-1}\xrightarrow{\sim}E_{2q-1}
$$

is invertible. Write $H_\gamma=\operatorname{Ann}(\gamma)/(\gamma)$ and

$$
\mathscr K_\gamma
=\ker\left[S\otimes H_\gamma^q
\xrightarrow{x\wedge}S(1)\otimes H_\gamma^{q+1}\right].
\tag{1}
$$

For a local Artinian $\mathbb C$-algebra $T$ with residue field $\mathbb C$, a graded deformation means a finitely generated graded $S_T=S\otimes T$-module $\mathscr K_T$, flat over $T$, together with an identification $\mathscr K_T\otimes_T\mathbb C\cong\mathscr K_\gamma$. Isomorphisms respect this identification.

**Theorem.** There is a natural bijection

$$
\boxed{
\left\{\text{graded flat deformations of }\mathscr K_\gamma
\text{ over }T\right\}/\cong
\ \longleftrightarrow\
\left\{\text{rank-one direct summands }
\mathcal G_T\subset E_q\otimes T:
\mathcal G_T\otimes\mathbb C=\mathbb C\gamma\right\}.
}
\tag{2}
$$

The right side is the set of $T$-points of the formal neighborhood of $[\gamma]$ in $\mathbb P(E_q)$. The correspondence sends a coefficient lift $\gamma_T$ to the full balanced kernel for that coefficient. A change of the generator of $\mathcal G_T$ by a unit does not change the module.

In particular the coefficient Kodaira–Spencer map is an isomorphism

$$
\boxed{
E_q/\mathbb C\gamma
\xrightarrow{\sim}
\operatorname{Ext}^1_S(\mathscr K_\gamma,\mathscr K_\gamma)_0.
}
\tag{3}
$$

The graded deformation functor is formally smooth of dimension $\binom{3q-2}{q}-1$. This does not assert that the entire group $\operatorname{Ext}^2_S(\mathscr K_\gamma,\mathscr K_\gamma)_0$ vanishes.

## Pure resolution

Put $a=2q-2$ and $Q_\gamma=E/(\gamma)$. The [complete balanced resolution](balanced-kernel-resolution-and-jet-quotient.md#complete-linear-resolution) is

$$
0\longrightarrow S(-2q)\otimes Q_\gamma^0
\longrightarrow\cdots\longrightarrow
S(-3)\otimes Q_\gamma^{a-1}
\longrightarrow S(-2)\otimes Q_\gamma^a
\longrightarrow\mathscr K_\gamma\longrightarrow0.
\tag{4}
$$

Every differential is multiplication by the universal vector. In homological degree $i$, the free term has the single shift $-2-i$ and coefficient space $Q_\gamma^{a-i}$. The last coefficient space is $Q_\gamma^0=\mathbb C$.

The relevant quotient dimensions use only the incoming injections

$$
\gamma:E_{j-q}\hookrightarrow E_j
\qquad(q\le j\le a),
\tag{5}
$$

whose source degrees are at most $q-2$. All coefficient lifts over an Artinian base retain these split injections: an injective maximal minor at the closed point remains a unit. Hence each truncated quotient $(E_T/(\gamma_T))_j$, $0\le j\le a$, is free over $T$.

## Lifting an arbitrary deformation

Let $\mathscr K_T$ be a deformation in (2). Its minimal free resolution over $S_T$ has the same terms and shifts as (4). The following elementary lifting argument provides the needed relative statement.

Choose lifts of the degree-two minimal generators to obtain a surjection from the corresponding free $S_T$-module onto $\mathscr K_T$. Graded Nakayama gives surjectivity because it holds after reduction. Its kernel is $T$-flat: in a short exact sequence with a free middle term and a flat quotient, the kernel is flat. Reduction therefore preserves this exact sequence and identifies the reduced kernel with the first syzygy in (4).

Repeat this procedure with the minimal generators of each reduced syzygy. At every stage, its prescribed generator degree and rank are those in (4), and the newly formed kernel is again $T$-flat. At the final stage, the reduced syzygy is the free module $S(-2q)$. Lifting its generator gives an isomorphism from $S_T(-2q)$: the kernel is flat, has zero reduction, and vanishes by Nakayama. Thus the process terminates with a free resolution

$$
0\longrightarrow S_T(-2q)\otimes_T Q_T^0
\longrightarrow\cdots\longrightarrow
S_T(-2)\otimes_T Q_T^a
\longrightarrow\mathscr K_T\longrightarrow0,
\tag{6}
$$

where each $Q_T^j$ is free over $T$ and reduces to $Q_\gamma^j$.

The shifts force all differentials in (6) to have polynomial degree one. Writing them as $\sum_i x_i d_i$, the relation that successive differentials compose to zero gives

$$
d_i^2=0,\qquad d_i d_j+d_j d_i=0.
\tag{7}
$$

Thus the coefficient spaces form a truncated graded module

$$
Q_T=\bigoplus_{j=0}^{a}Q_T^j
$$

over the actual exterior algebra $E_T=E\otimes T$. Its action reduces to the usual action on $(E/(\gamma))_{\le a}$.

## Recovering the principal relation

Choose a generator of the free rank-one space $Q_T^0$ lifting $1\in Q_\gamma^0$. Exterior multiplication supplies maps

$$
E_j\otimes T\longrightarrow Q_T^j.
$$

They are surjective by Nakayama, since their reductions are surjective. Let $I_T^j$ be their kernels. These kernels are free over $T$, because their quotients are free. For $j<q$ the maps are isomorphisms, while $I_T^q$ is a free rank-one direct summand of $E_q\otimes T$. Choose its generator $\gamma_T$ reducing to $\gamma$.

For $q\le j\le a$, multiplication gives

$$
(E_{j-q}\otimes T)\gamma_T\subseteq I_T^j.
$$

After reduction the inclusion is an equality, because the original ideal is principal. The cokernel is a finite $T$-module with zero reduction, so Nakayama gives

$$
\boxed{
I_T^j=\gamma_T(E_{j-q}\otimes T),\qquad
Q_T^j\cong(E_T/(\gamma_T))_j
\quad(0\le j\le a).
}
\tag{8}
$$

This recovers a coefficient line from every deformation. It uses cyclicity and the actual principal relation, not only the numerical ranks of the resolution.

## Uniqueness and converse

Comparison maps between two resolutions (6) lifting a degree-zero module map exist because the terms are free. They are unique. Indeed, a degree-zero chain homotopy would have components from the term of shift $-2-i$ to the next term of shift $-3-i$. Its entries would have polynomial degree $-1$, so every such component is zero.

Moreover every degree-zero comparison map has constant entries in $T$. Hence it is an exterior-module map between the recovered coefficient modules in (8). Since these modules are generated by their degree-zero element, it is determined by one scalar. An isomorphism has a unit scalar and preserves the relation line $T\gamma_T$. Thus two deformations are isomorphic exactly when their recovered coefficient lines agree. Their degree-zero automorphisms are scalar units; automorphisms reducing to the identity are the units in $1+\mathfrak m_T$.

Conversely, start with any lifted coefficient line and choose $\gamma_T$. By (5), every term $(E_T/(\gamma_T))_j$ through $j=a$ is $T$-free. Form the universal-vector complex in (6) from these coefficient spaces. In each polynomial degree it is a bounded complex of finite free $T$-modules whose reduction is (4), exact away from its final cokernel. Lifting invertible blocks of the reduced complex and splitting them successively proves exactness in positive homological degree and freeness of the final cokernel over $T$. Equivalently, this is the elementary local flatness argument applied degree by degree. Its cokernel therefore defines a graded flat deformation.

This construction is the actual balanced coefficient family. The universal-vector and quadratic-factor maps defining (4) are algebraic on the balanced coefficient open. Each graded kernel piece has constant dimension there by (4), so these kernels commute with base change, including the Artinian coefficient lifts just used. Hence the constructed cokernel agrees with (1) for the lifted principal coefficient.

The construction and recovery are inverse and commute with base change, proving (2).

## Tangent and lifting consequence

Take $T=\mathbb C[\varepsilon]/(\varepsilon^2)$. A coefficient line lift has a generator

$$
\gamma+\varepsilon\xi,
$$

with $\xi$ determined modulo $\mathbb C\gamma$. Graded first-order flat module deformations are classified by $\operatorname{Ext}^1_S(\mathscr K_\gamma,\mathscr K_\gamma)_0$: a self-extension carries the dual-number action $\varepsilon=\iota\circ\pi$, and its kernel and image agree, which gives flatness over the dual numbers. Therefore (2) proves (3).

For every surjection of local Artinian bases $T'\twoheadrightarrow T$, a generator $\gamma_T$ lifts coefficient by coefficient to $\gamma_{T'}$. Its reduction is still balanced, so its defining central determinant remains a unit and the construction above applies. Every graded deformation therefore lifts. The formal parameter space is exactly the formal neighborhood of $[\gamma]$ in projective coefficient space.

## Intrinsic meaning of the mixed coefficient test

Retain a fixed multiplier $D$ and an actual pair $(\gamma,b)$ on the open of the [mixed-curvature theorem](20261025-generic-fixed-column-mixed-curvature.md). Its relation space $\mathcal R_{D,b}$ has the literal map

$$
\Psi_{D,b}:\mathcal R_{D,b}\longrightarrow
\operatorname{Ann}(\gamma)^{2q-2}.
\tag{9}
$$

Top-wedge pairing identifies

$$
\operatorname{Ann}(\gamma)^{2q-2}
=\{\eta\in E_{2q-2}:\gamma\eta=0\}
\cong(E_q/\mathbb C\gamma)^*.
$$

Using (3), the same actual map can therefore be written intrinsically as

$$
\boxed{
\Psi_{D,b}:\mathcal R_{D,b}\longrightarrow
\operatorname{Ext}^1_S(\mathscr K_\gamma,\mathscr K_\gamma)_0^*.
}
\tag{10}
$$

For a tangent variation of the actual pair, the identity in the mixed-curvature note is precisely

$$
\left\langle
\operatorname{KS}(\dot\gamma),\Psi_{D,b}(z)
\right\rangle=0
\qquad(z\in\mathcal R_{D,b}).
\tag{11}
$$

The new consequence is that coefficient variation tests every graded first-order deformation direction of the full polynomial kernel. There are no additional ambient graded kernel directions absent from (11). A nonzero mixed value gives a nonzero covector on this full deformation space, and obstructs lifting an appropriate ambient kernel direction together with the specified actual rank data.

This exhaustiveness concerns the ambient directions only. It does not say that (9) exhausts all conormals of a rank stratum, that every first-order pair deformation lifts, or that a projected image or quotient is flat. In particular, the vanishing of (9) on the simultaneous generic coefficient open does not imply vanishing of the remaining relative extension space

$$
\operatorname{Hom}^0_E(Eb,H_\gamma)/\mathbb Cb
\cong
\ker\left[
\operatorname{Ext}^1_E(H_\gamma/Eb,H_\gamma)_0
\longrightarrow
\operatorname{Ext}^1_E(H_\gamma,H_\gamma)_0
\right].
\tag{12}
$$

Equation (12) concerns deformations relative to a cyclic submodule, while (2) classifies deformations of the full polynomial kernel. No automatic comparison identifying their obstruction groups is made. The canonical decomposable normalization and the distinguished Betti boundary still need to control this relative information before a projected $9\rho$ estimate follows.

## Exact relative image condition

There is a precise additional condition for the actual projected pair. Fix a multiplier kernel $J$ and its constant-kernel space

$$
V_J=\{v\in H_\gamma^{q+1}:Jv=0\}.
$$

Choose $b\in V_J$ with kernel exactly $J$. Under the fixed volume pairing, the literal image

$$
\widehat B=bH_\gamma^q=J^\perp\subset E_{2q+1}
$$

is fixed throughout this rank-open part of $V_J$. For every $v\in V_J$, one has $vH_\gamma^q\subseteq\widehat B$. Hence literal multiplication defines maps into one fixed free module

$$
\pi_v:\mathscr K_\gamma\longrightarrow F=S\otimes\widehat B.
$$

Where the rank threshold of the [canonical normalization theorem](20261027-hyperplane-incidence-primitive-alignment.md#family-and-image-motion) holds, these maps can use its linear family of normalized representatives $v^\circ$. The maps themselves do not depend on the representative, because the product of a $\gamma$-boundary with an actual $\gamma$-cycle is zero.

Put

$$
P=\operatorname{im}\pi_b,\qquad L_b=\ker\pi_b.
$$

For the first-order actual projection $\pi_b+\varepsilon\pi_v$, with the source $\mathscr K_\gamma$ and target $F$ held fixed, its image $P_\varepsilon$ is flat over the dual numbers if and only if

$$
\boxed{\pi_v(L_b)\subseteq P.}
\tag{13}
$$

Indeed, inside $F\otimes\mathbb C[\varepsilon]/(\varepsilon^2)$ one has

$$
P_\varepsilon\cap\varepsilon F
=\varepsilon\bigl(P+\pi_v(L_b)\bigr),
\qquad
\varepsilon P_\varepsilon=\varepsilon P.
$$

Equality of these two spaces is exactly flatness over the dual numbers. Thus no flatness assumption is concealed in (13). Its failure is the actual map

$$
V_J\longrightarrow\operatorname{Hom}_S(L_b,F/P)_0,
\qquad v\longmapsto\pi_v|_{L_b}\bmod P.
\tag{14}
$$

Generic flatness does permit (13) on a nonempty open subset of a fixed $V_J$: apply it to the cokernel of the universal map $\pi_v$ over that linear parameter space, then restrict to the rank-open subset with kernel $J$. On this open, the cokernel and the image commute with base change, and every tangent direction $v\in V_J$ satisfies (13). This statement applies at general points of this actual family; it does not assert flatness at every point or for an arbitrary proposed projection.

Even when (13) holds, there remains a relative extension class. Applying $\operatorname{Hom}_S(-,P)$ to $0\to L_b\to\mathscr K_\gamma\to P\to0$ gives

$$
\operatorname{Hom}_S(\mathscr K_\gamma,P)_0
\longrightarrow\operatorname{Hom}_S(L_b,P)_0
\xrightarrow{\partial}\operatorname{Ext}^1_S(P,P)_0
\longrightarrow\operatorname{Ext}^1_S(\mathscr K_\gamma,P)_0.
$$

The actual class

$$
\boxed{e_v=\partial(\pi_v|_{L_b})}
\tag{15}
$$

is, up to the usual extension sign, the deformation class of $P_\varepsilon$. It vanishes exactly when $\pi_v|_{L_b}$ extends to a map $\mathscr K_\gamma\to P$. Its target is a self-extension group of the projected image, and its pullback to $\operatorname{Ext}^1_S(\mathscr K_\gamma,P)_0$ is zero. It is not a class in the ambient group (3).

In fact all these actual image variations already keep $\gamma$ and $\mathscr K_\gamma$ constant, so their ambient Kodaira–Spencer class is zero. With the target $F$ fixed, the map $v\mapsto\pi_v$ is injective: if $\pi_v=0$, the factor spaces of $\mathscr K_\gamma$ span $H_\gamma^q$, whence $vH_\gamma^q=0$ and $v=0$ by the actual perfect pairing and principal generation. Since the source has only scalar degree-zero automorphisms, source equivalence removes exactly the direction $\mathbb Cb$ from this actual presentation family.

Thus ambient deformation rigidity cannot alone force the forgetful tangent map for projected pairs to be injective. One must additionally control (15) and the remaining changes of the embedding $P\subset F$, or prove a concrete relation that eliminates the actual directions $V_J/\mathbb Cb$. Neither mixed-curvature vanishing nor decomposable normalization has yet supplied that relation. This is the exact relative limitation of the new rigidity theorem, rather than an assumed return map from $P$ to $\mathscr K_\gamma$.
