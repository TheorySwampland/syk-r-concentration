# Nonstabilization of the actual coefficient filtration

Date: 2026-10-28. Status: the uniform rank separation, nonstabilization, and relative coefficient-degree bound below are proved. They do not prove first-wall vanishing.

The [entry](../ENTRY.md) was reread in full. This note uses the proved [finite-page persistence](coefficient-change-of-rings-differential.md#every-fixed-page-retains-the-obstruction) and [physical augmentation bridge](coefficient-physical-edge-map.md). It does not repeat their chain calculations. No finite parameter computation or numerical rank is used.

Let $q\ge5$ be odd, $N=3q+3$, $S=\operatorname{Sym}((\Lambda^qV)^*)$, and write $\mathscr H^a$ for universal cohomology in physical degree $a$. The actual dual column-zero excess-two filtration is

$$
G_2=(\Lambda^2V)^*\otimes\mathscr H^{q+3}
\supseteq G_3\supseteq\cdots.
\tag{1}
$$

The two input notes prove

$$
\operatorname{rank}_S G_r
=\binom N2 h_{\mathrm{gen}}^{q+3}
\quad(r<\infty),
\qquad
G_\infty:=\bigcap_{r\ge2}G_r
\simeq\mathscr H^{q+1}.
\tag{2}
$$

The second statement is an actual augmentation-chain identification, followed by the known no-socle and torsion-freeness inputs. It is not obtained by localizing the infinite intersection.

## A strict rank gap independent of RC

The inherited generic lower gap through degree $q$ and physical duality make the residue-three complex generically exact in physical degrees $3$, $2q+3$, and $3q+3$. Its central degree therefore has dimension

$$
h_{\mathrm{gen}}^{q+3}
=\binom N{q+3}-\binom Nq-\binom N3+1.
\tag{3}
$$

This equality is already known independently of the first-wall defect. For every integer $q\ge5$,

$$
\frac{\binom N{q+3}}{\binom Nq}
=\frac{(2q+3)(2q+2)(2q+1)}{(q+1)(q+2)(q+3)}>5,
\tag{4}
$$

because the numerator minus five times the denominator is

$$
3(q+1)(q^2-3q-8)>0.
$$

Also $\binom N3\le\binom Nq$, while

$$
\frac{\binom N{q+1}}{\binom Nq}
=\frac{2q+3}{q+1}<3.
$$

Consequently

$$
\boxed{
h_{\mathrm{gen}}^{q+3}
>3\binom Nq
>\binom N{q+1}
\ge h_{\mathrm{gen}}^{q+1}.
}
\tag{5}
$$

In particular, the ranks in (2) satisfy

$$
\boxed{
\operatorname{rank}_S G_r>
\operatorname{rank}_S G_\infty
\qquad\text{for every finite }r.
}
\tag{6}
$$

This does not assume that the defect vanishes. Even a nonzero defect has strictly smaller rank than every finite stage of the compatibility filtration.

## The filtration never stabilizes

If the descending sequence (1) stabilized at a finite stage $r_0$, its intersection would equal $G_{r_0}$, contrary to (6). Thus

$$
\boxed{
\text{For every }r\text{ there is }s>r\text{ with }G_s\subsetneq G_r.
}
\tag{7}
$$

No claim is made that every consecutive inclusion is strict. Equation (7) proves that this actual descending chain has infinitely many strict drops, whether RC holds or fails. Noetherianity of the polynomial ring supplies an ascending-chain condition; it cannot be used to terminate (1).

## The quantitative bound is relative to the actual defect

For initial coefficient degree $d$, the dual column-zero term has total internal degree $d+2$. A differential entering the original column-zero term on page $r$ would start in Cartan index $d-r+1$. Hence there is no such differential for $r>d+1$. Equivalently, the dual compatibility filtration in this fixed degree has stabilized by page $d+2$:

$$
(G_r)_d=(G_\infty)_d
\qquad(r\ge d+2).
\tag{8}
$$

Every statement here takes the fixed-degree finite filtration first. There is no localization before an unbounded spectral limit. Formula (8) gives

$$
\boxed{
(G_r/G_\infty)_d=0
\qquad(d<r-1).
}
\tag{9}
$$

Together, (6) and (9) say that the temporary quotient has positive generic rank on every finite page while its least possible coefficient degree tends to infinity. Each quotient is a finitely generated graded S-module. In particular its Castelnuovo–Mumford regularity is at least $r-1$, since a nonzero module whose components below $r-1$ vanish has no minimal generator in a lower degree.

This is an upper restriction only after quotienting by the genuine bottom-cycle image. It does not give $(G_r)_d=0$ for $d<r-1$: a nonzero element of $G_\infty\simeq\mathscr H^{q+1}$ remains at its fixed degree on every page. The [actual lift recursion](coefficient-intersection-lift-filtration.md) makes this limitation literal: a bottom cycle $\alpha$ has column-zero representative $B\mapsto B\alpha$ and all higher lift corrections equal to zero.

The remaining separation problem is therefore exactly the elimination of these strict bottom-cycle solutions. Neither a finite-page rank argument, the Noetherian ascending-chain condition, nor the relative degree bound (9) eliminates them.
