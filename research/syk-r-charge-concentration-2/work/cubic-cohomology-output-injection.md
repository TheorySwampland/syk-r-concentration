# Cubic cohomology output injection

Date: 2026-10-27. Author: Lacia research team. Status: a simultaneous actual quotient-row theorem and a cohomological restriction on every extra secondary output, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [cubic-annihilator theorem](cubic-output-annihilator-exclusion.md) proves a stronger quotient-row assertion for cubics outside $XW$, but handles $XW$ only for literal annihilation. A low-degree row on each line quotient closes this remaining summand. For actual cycles, the resulting theorem rules out cubic products that become boundaries, not merely cubic products that are zero. It also gives a proper full-middle-form promotion because the augmented row has a constant forced kernel.

## Simultaneous quotient row

Work over $\mathbb C$. Put

$$
q=2p+5,\qquad p\ge12,\qquad N=6p+12,\qquad E=\Lambda W,
\qquad H_0=X^p,\qquad T_\eta=H_0^{-1}\eta,
\tag{1}
$$

where $X$ is fixed and symplectic and $\dim W=N$.

**Quotient-row theorem.** One nonempty Zariski-open set of actual coefficients satisfies, simultaneously for every nonzero $h\in E^3$ and every source $c\in E^{q-4}$,

$$
\boxed{
hT_\eta c\in\eta E^4
\quad\Longleftrightarrow\quad
c\in H_0W.
}
\tag{2}
$$

Thus, for every nonzero cubic, the actual map

$$
E^{q-4}/H_0W\longrightarrow E^{q+4}/\eta E^4,
\qquad[c]\longmapsto[hT_\eta c]
\tag{3}
$$

is injective. The assertion retains the same coefficient in the first output and in the target boundary space.

The theorem is proved first at the fixed power $H_0$. It then promotes to a nonempty open of full actual pairs $(H,\eta)$ with a middle-isomorphism $H$, replacing $H_0W,T_\eta$ by $HW,H^{-1}\eta$. The proper augmented-row argument for this additional assertion is given below; no specialization of a larger-rank middle-form open is assumed.

## Cubic row on a line quotient

The following auxiliary statement only needs $p\ge3$. For a line $\ell=\mathbb Cx$, put $Q=W/\ell$, and let $\bar X,\bar\eta$ be the quotient forms.

**Line-quotient row.** For generic full $\eta$, simultaneously for every line,

$$
\boxed{
\bar\eta a\in\bar X\Lambda^{q+1}Q,\quad a\in\Lambda^3Q
\quad\Longrightarrow\quad
a\in\bar XQ.
}
\tag{4}
$$

Equivalently, the row

$$
\Lambda^3Q/\bar XQ
\longrightarrow
\Lambda^{q+3}Q/\bar X\Lambda^{q+1}Q
\tag{5}
$$

given by the same actual $\bar\eta$ is injective.

Choose local Darboux coordinates

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad X=L+xy,
\qquad Q=U\oplus\mathbb Cy,
\qquad \dim U=M=6p+10,
\tag{6}
$$

where $L$ is symplectic. Denote its primitive spaces by $P_U^j$. The source and target in (5) have the Lefschetz descriptions

$$
P_U^3\oplus yP_U^2,
\qquad
P_U^{q+3}\oplus yP_U^{q+2}.
\tag{7}
$$

These degrees lie at or below the primitive midpoint for $p\ge3$. Write $\bar\eta=\eta_0+y\eta_1$. Only the primitive part of $\eta_0$ contributes modulo $L$, and it can vary freely in $P_U^q$. For a source $a_0+ya_1$, the two components of the row are

$$
\pi_{q+3}(\eta_0a_0),
\qquad
\pi_{q+2}(\eta_1a_0-\eta_0a_1).
\tag{8}
$$

Consequently it is enough that the two maps with the same coefficient $\eta_0$,

$$
P_U^3\longrightarrow P_U^{q+3},
\qquad
P_U^2\longrightarrow P_U^{q+2},
\tag{9}
$$

be injective. The first then gives $a_0=0$, after which the second gives $a_1=0$; the other coefficient block causes no loss.

For a highest-weight source $x_1x_2x_3\in P_U^3$, restrict the coefficient to the primitive $q$-forms on the symplectic complement of these three pairs. Wedging by the displayed source is injective on that space and remains primitive. Hence the coefficient slice has rank at least

$$
L_p:=\dim P_{\mathbb C^{6p+4}}^q.
\tag{10}
$$

The primitive cubic representation is irreducible, and every nonzero projective orbit closure contains its highest-weight line. Rank cannot increase under specialization, so (10) holds for every nonzero cubic source. The same argument for $x_1x_2\in P_U^2$ uses a larger symplectic complement and gives at least $L_p$ as well.

This rank exceeds all source and line parameters by a uniform margin. Set $a=6p+4\ge22$. The primitive fraction is

$$
\frac{L_p}{\binom a{2p+5}}
=1-\frac{(2p+5)(2p+4)}{(4p+1)(4p)}
>\frac14,
\tag{11}
$$

since $8p^2-15p-20>0$ for $p\ge3$. Binomial unimodality gives $\binom a{2p+5}\ge\binom a6$. Also

$$
\binom a6
=\frac{\binom a3\binom{a-3}3}{20},
\qquad
\binom a3>\frac13\binom{a+6}3,
\qquad
\binom{a-3}3\ge\binom{19}3=969.
$$

The middle inequality follows by bounding the three adjacent ratios below by $5/7$. Therefore

$$
\boxed{L_p>\frac{969}{240}\binom M3>4\binom M3.}
\tag{12}
$$

For either map in (9), a fixed nonzero source imposes at least $L_p$ coefficient conditions. Its projective source space costs less than $\binom M3$ dimensions. The union of the two failure images consequently has fixed-line codimension at least $L_p-\binom M3+1$. Passing to the full coefficient and allowing the line to move leaves codimension at least

$$
L_p-\binom M3-N+2>0.
\tag{13}
$$

The row (5) is intrinsic to $Q$ and $\bar X$; its source and target quotients have constant rank over the line space. Thus proper projective source incidence gives one open for every line. Local Darboux complements add no parameter cost. This proves (4).

## Closing the symplectic cubic summand

For $h\notin XW$, assertion (2) is exactly the stronger augmented-row result of the cubic-annihilator note, valid for $p\ge12$. It remains to prove it for $h=Xx$, $x\ne0$.

Intersect that coefficient open with (4), the simultaneous line-output open, and the moving-quotient gap used in the three-plane theorem. The last condition makes $\bar\eta$ injective in degree four on every line quotient. To see this from the stated three-plane gap, first descend to any three-plane containing the line and then use the least degree in the two additional quotient directions. The three-plane coefficient is injective through degree $q-4\ge4$, so every putative degree-four kernel vanishes.

Suppose, with actual $d=T_\eta c$,

$$
Xx d=\eta b,\qquad b\in E^4.
\tag{14}
$$

Modulo $x$, quotient injection gives $\bar b=0$, so write $b=xa$ with $a\in E^3$. Since $\eta$ is odd, (14) becomes

$$
x(Xd+\eta a)=0.
\tag{15}
$$

After passing to $Q=W/\mathbb Cx$, this says $\bar\eta\bar a\in\bar X\Lambda^{q+1}Q$. The line-quotient row (4) gives $\bar a=\bar X\bar w$ for some $\bar w\in Q$. Lifting yields

$$
a=Xw+x\alpha,\qquad b=xXw
\tag{16}
$$

for an actual $w\in W$ and $\alpha\in E^2$. Substitute into (14), retaining the sign:

$$
Xx d=\eta xXw=-Xx\eta w,
\qquad Xx(d+\eta w)=0.
\tag{17}
$$

Multiplication by $X$ is injective in degree $q+2=2p+7$ for $p\ge2$. Hence $x(d+\eta w)=0$, so $d+\eta w$ is divisible by $x$. But

$$
d+\eta w=T_\eta(c+H_0w).
$$

The line-output theorem now forces $c+H_0w\in\mathbb CH_0x$, and therefore $c\in H_0W$. This proves the missing direction of (2) on $XW$.

Conversely, for every cubic and every $v\in W$,

$$
hT_\eta(H_0v)=h\eta v=-\eta hv\in\eta E^4.
\tag{18}
$$

Thus (2) is an equivalence for all nonzero cubics on a single coefficient open. The lower quotient gap, the line-quotient row, and the outside-$XW$ row were all imposed simultaneously before choosing $h,x,c$.

## Proper full-middle-form promotion

Keep $H$ on the open where its middle multiplication is invertible. For every cubic form use the actual block matrix

$$
\mathscr A_{H,h,\eta}:E^4\oplus E^{q-4}\longrightarrow E^{q+4},
\qquad(b,c)\longmapsto\eta b+hH^{-1}(\eta c).
\tag{19}
$$

It always contains the forced kernel

$$
\{(hv,Hv):v\in W\},
\tag{20}
$$

of dimension $N$. The cancellation is $\eta hv+h\eta v=0$. Multiplication by $H$ on $W$ is injective on the middle-isomorphism open, so this forced dimension is constant.

At the fixed-power witness above, the degree-four coefficient injection and (2) make (20) the entire kernel for every nonzero cubic. Indeed, if (19) kills $(b,c)$, then $c=Hv$ and $\eta(b-hv)=0$, whence $b=hv$.

The condition that (19) have rank less than

$$
\dim E^4+\dim E^{q-4}-N
\tag{21}
$$

is closed. It is homogeneous in $h$: scaling $h$ only rescales the $c$ columns. Hence it defines a closed bad incidence over the projective cubic space $\mathbb P(E^3)$. Its coefficient projection is closed by properness. The simultaneous fixed-power witness misses that image, giving a nonempty full-$(H,\eta)$ open on which (20) is the entire kernel for every nonzero cubic.

This proves the asserted full-pair version of (2). In particular it is a promotion from an actual rank witness, not an assumption that a generic full-$H$ conormal identity holds at the special power.

## Consequence for actual cycle classes

For an odd coefficient let

$$
\mathsf H_\eta^a
=\ker(\eta:E^a\to E^{a+q})/\eta E^{a-q}
\tag{22}
$$

be its exterior cohomology. Suppose $c$ is an extra secondary source and set

$$
d=H^{-1}(\eta c),\qquad \eta d=0,\qquad c\notin HW.
\tag{23}
$$

For every cubic $h$, its product with $d$ is again a cycle because $\eta h=-h\eta$. The quotient-row theorem says

$$
0\ne h\in E^3
\quad\Longrightarrow\quad
hd\notin\eta E^4.
$$

Thus

$$
\boxed{
E^3\longrightarrow\mathsf H_\eta^{q+4},
\qquad h\longmapsto[hd]
\quad\text{is injective for every nonzero extra output class.}
}
\tag{24}
$$

This assertion uses the actual cycle equation to interpret the target as cohomology. It concerns nonzero products modulo boundaries, which is stronger than the literal annihilator conclusion.

The same holds in degrees one and two. If a nonzero $a\in E^j$, $j\in\{1,2\}$, satisfied $ad\in\eta E^{j+1}$, choose $u\in E^{3-j}$ with $ua\ne0$. Such a choice exists by taking a nonzero coordinate of $a$ and completing it to degree three. Multiplying the boundary relation by $u$ would give

$$
(ua)d\in\eta E^4,
$$

contradicting (24). Consequently

$$
\boxed{
E^j\longrightarrow\mathsf H_\eta^{q+1+j},
\qquad a\longmapsto[ad]
\quad\text{is injective for }j=1,2,3.
}
\tag{25}
$$

These statements are independent of the output representative: replacing $d$ by $d+\eta v$ changes each product by a boundary. No claim that the full tensor product of $E^3$ with the radical injects is made; (24) asserts injection in each nonzero output direction, and equivalently in the radical direction for each nonzero cubic.

## Actual middle-form pairing

The remaining first-equation coupling has an exact cohomological form. On the ordinary lower-gap open, put

$$
\mathcal C_\eta=\mathsf H_\eta^{q+1},
\qquad
A=\binom N{q+1},\quad B=\binom N{q-4}.
$$

Exterior duality identifies $\mathsf H_\eta^{2q-4}$ with $\mathcal C_\eta^*$. Since $H$ is even, multiplication by $H$ induces a symmetric linear map

$$
\overline H:\mathcal C_\eta\longrightarrow\mathcal C_\eta^*,
\qquad
\mathfrak b_H([d],[e])=\int_W Hde.
\tag{26}
$$

The pairing is independent of representatives because $d,e$ are cycles. For fixed $\eta$, it is linear in the actual coefficient $H$. The lower gap makes $\eta:E^{q-4}\to E^{2q-4}$ injective, and its dual has rank $B$; also $\eta W$ has dimension $N$. Hence

$$
\dim\mathcal C_\eta=A-B-N.
\tag{27}
$$

There is an exact identification

$$
\boxed{
\mathcal K_{H,\eta}/HW\xrightarrow{\sim}\ker\overline H,
\qquad[c]\longmapsto[H^{-1}(\eta c)].
}
\tag{28}
$$

For surjectivity, a radical class is precisely a cycle $d$ with $Hd=\eta c$. For injectivity, if its output is $\eta v$, then $\eta(c-Hv)=0$, and the lower gap forces $c=Hv$.

Therefore (25) is a restriction on every nonzero vector in the actual radical of (26), for generic pairs and already at the fixed power. It gives the cyclic submodule generated by each such vector its full exterior Hilbert function in degrees zero through three. It does not prove the symmetric map (26) is nonsingular. The [cycle/product obstruction](cycle-product-output-complexity-obstruction.md) constructs many high-complexity square-zero cycle spaces, but its extra directions deliberately do not lie in this radical. Equation (28) retains the coupling that those examples omit.

## Scope

For odd $q\ge29$, every extra actual secondary output has no cohomological annihilator in degrees one, two, or three. The cubic statement is simultaneous over all cubics, including the symplectic summand $XW$, and all forced translations are retained by the augmented row. A proper determinantal argument supplies a full-pair open as well as the fixed-power statement.

This is a stronger module restriction than output complexity or pairwise zero products alone. No implication from this low-degree injectivity to vanishing of the entire radical is proved. Full secondary-kernel minimality and R-charge concentration remain open.
