# Uniform support of the actual gauged graph image

Date: 2026-10-28. Status: the exact generating expression and the four-row support bounds below are proved. Stability under the complete Schur recursion is not proved. Independent review is pending.

The [finite source gauge](collision-source-gauge.md) gives a prescribed section of the complete exponential coupled graph in the actual source. Its full four-row image has bounded C/D support at every parameter order. The C primitive index is at most six and the D primitive index is at least $q-10$. An equivariant inverse on the old image preserves this rectangle. Further coefficient actions on the repaired source still have to be controlled; the result is not a closed-state or higher-normal vanishing theorem.

This note combines that source gauge with the exact [Möbius resolvent identity](mobius-collision-resolvent.md). The same actual affine weights, coefficient projectors, and four augmented rows are used throughout.

## Source skeleton retained by both even lowerings

Keep all notation from the source-gauge note. Write $\mathcal D_t^D$ for its restriction to D and let

$$
a_i=d+t w_i,\qquad \lambda_i=a_i/d=1+t\beta w_i\quad(i\in D).
$$

The even source, its first and second ordinary lowerings, and the odd source are sums of terms of the form

$$
c_C(t)Y^h\mathcal D_t^D Tz,
\tag{1}
$$

where $c_C(t)$ is a C polynomial, $h\ge0$, and T is a product of at most two weighted deletion operators. One may take T from the span of

$$
1,\quad F_D,\quad F_D^2,\quad M_D,\quad M_DF_D.
\tag{2}
$$

The gauge formulas (12)–(13) in the source note prove (1) for the sources themselves. For the even lowerings, use $f\mathcal D_t=\mathcal D_tf_t$ and commute $f_t$ through X or Y. The only extra D Euler terms reduce by

$$
H_wz=-YF_Dz,\qquad
H_wF_Dz=-\tfrac12YF_D^2z+M_Dz,\qquad
H_wF_D^2z=2M_DF_Dz.
\tag{3}
$$

These follow from the top primitive identity and $[F_D,H_w]=-2M_D$. The new term in the second lowering is $M_DF_D^lz$ with $0\le l\le2$; its final case vanishes because $M_DF_D^2z=0$. The global height-three source correction has a primitive gauged bottom, so its ordinary lowerings only reduce the outside L power. This proves (1)–(2) for every actual source term appearing in the four augmented rows.

## A two-resolvent generating expression

Use the exact D coefficient product

$$
E_D(s,u)=\prod_{i\in D}(1+sa_i(z_i+u)),\qquad
P_D(su)=\prod_{i\in D}(1+sua_i),
$$

and put $b_i=sa_i/(1+sua_i)$. Introduce a further variable $\nu$ to retain arbitrary outside powers of Y. Diagonal conjugation gives

$$
E_D(s,u)e^{\nu Y}\mathcal D_t^D Tz
=P_D(su)\mathcal D_t^D e^{W_p}Tz,
$$

$$
\boxed{p_i=\frac{b_i+\nu}{\lambda_i}
=\frac{sd}{1+sua_i}+\frac{\nu d}{a_i}.}
\tag{4}
$$

The two summands of p are fractional linear functions of the same w. By the Möbius invariance of $\ker F_D^3$ at D middle degree, each associated lowering has cube zero on z. They commute. Every term in the fifth power of their sum contains at least three copies of one summand, so

$$
F_p^5z=0.
\tag{5}
$$

The middle-degree multiplication identity then gives

$$
e^{W_p}z
=\sum_{r=0}^4\frac{(-1)^rY^{2r}}{r!(2r)!}F_p^rz.
\tag{6}
$$

For a weighted deletion $F_\omega$, the exact spin conjugation is

$$
e^{W_p}F_\omega e^{-W_p}
=J_\omega(p):=F_\omega-H_{\omega p}-Z_{\omega p^2}.
\tag{7}
$$

For a product T of $\ell$ such operators, let $J_T(p)$ be the corresponding product. Equations (4)–(7) yield the complete finite expression

$$
\boxed{
E_D(s,u)e^{\nu Y}\mathcal D_t^D Tz
=P_D(su)\mathcal D_t^D J_T(p)
\sum_{r=0}^4\frac{(-1)^rY^{2r}}{r!(2r)!}F_p^rz.}
\tag{8}
$$

All auxiliary variables and all rational coefficients are retained. This is an identity before extracting any coefficient, applying any target quotient, or selecting a graph coordinate.

Each term in (6) has D degree $q+r$. Each factor in (7) changes that degree by at most one. The diagonal gauge preserves degree. Hence, for $\ell\le2$,

$$
\boxed{
E_D(s,u)e^{\nu Y}\mathcal D_t^D Tz
\text{ has D degree only in }[q-2,q+6].}
\tag{9}
$$

The actual finite degree range is also clipped by $0\le\deg_D\le2q$.

## Every actual coefficient row is covered

Every coefficient multiplier $H,fH,f^2H,G$ is a fixed finite linear combination of terms

$$
L^b f^m W(t)^n.
\tag{10}
$$

For G this is the ordinary primitive projector. For H it follows directly from the inherited exact formula

$$
H=\sigma_q^{-1}S_{2,q+1}(W(t)^{q+1}),\qquad
S_{2,q+1}=\sum_{k=0}^{q+1}
\frac{(-1)^kL^kf^k}{k!(q+2)_k}.
$$

Ordinary lowering of a term $L^bf^mW^n$ remains a linear combination of terms of the same form, by the unweighted Lefschetz commutator. The coefficients $f^mW^n$ are precisely extracted from

$$
e^{uf}e^{sW(t)}
=\prod_{i\in C\sqcup D}(1+sa_i(z_i+u)).
$$

The C factor changes no D degree. Every outside L power expands into C powers and outside Y powers, which are retained by $e^{\nu Y}$ in (8). Combining (1) and (8) therefore proves (9) for each of the four complete rows of

$$
\mathfrak A_{H(t)}\bigl(J_E(t)\phi_\Gamma,J_P(t)\beta_\Gamma\bigr).
\tag{11}
$$

In particular, the cross term $-GJ_P\beta_\Gamma$ and both derivative terms in the third even row are included. No lower-source correction in the prescribed source gauge has been omitted.

The row degrees are $2q+2,2q+1,2q,2q+1$. Since C has q sites, the sharper row supports and C primitive bounds are

$$
\boxed{
\begin{array}{c|c|c}
\text{Row}&\text{Possible D degree}&\text{C primitive index}\\ \hline
a_0&q+2\ \text{through}\ q+6&i_C\le4\\
a_1&q+1\ \text{through}\ q+6&i_C\le5\\
a_2-G\beta&q\ \text{through}\ q+6&i_C\le6\\
a_-&q+1\ \text{through}\ q+6&i_C\le5.
\end{array}}
\tag{12}
$$

For the last column, a C polynomial of degree e contains only primitives with index $i_C\le q-e$. Insert the upper D-degree bound and the fixed total degree. Thus these are complete source-image support bounds on one actual parameter curve, rather than bounds on selected primitive symbols.

## A bounded D primitive range

An independent spin estimate controls the D primitive index, which is the quantity preserved by the old-image inverse. For this purpose set $\nu=0$ in (4). There is now only one Möbius summand, so the sum in (6) stops at $r=2$.

The vector $\mathcal D_t^Dz$ has D spin at most two: it has degree q and is killed by $f_D^3$, by the exact source-gauge identity. Moreover

$$
\mathcal D_t^D Y^{2r}F_p^rz
=Z_\lambda^{2r}F_{p/\lambda}^r\mathcal D_t^Dz.
\tag{13}
$$

Every weighted Z,F,H is a tensor operator of spin one under the ordinary D Lefschetz $\mathfrak{sl}_2$. Diagonal conjugation of (7) retains that property:

$$
\mathcal D_t^D J_\omega(p)(\mathcal D_t^D)^{-1}
=F_{\omega/\lambda}-H_{\omega p}-Z_{\omega p^2\lambda}.
$$

Equation (13) uses $3r$ such operators, and $J_T$ adds at most $\ell\le2$. Applying at most eight spin-one operators to a vector with spin at most two produces only spins at most ten. Outside powers of the ordinary Y preserve spin and can now be restored without enlarging the bound. Thus every actual row in (11) satisfies

$$
\boxed{i_D\ge\max(0,q-10).}
\tag{14}
$$

The bound is uniform rather than claimed sharp. It uses the actual source gauge and all coefficient correlations. In particular it does not follow merely from the total-degree support in (12).

## What survives the old-image inverse

At the base the actual map is equivariant for the independent C and D permutation groups. Its old-image partial inverse may therefore be chosen to preserve the primitive pair $(i_C,i_D)$, as in the saved collision calculations. Equations (12)–(14) imply that both the old-image projection of (11) and its selected old preimage lie in the fixed rectangle

$$
\boxed{0\le i_C\le6,\qquad q-10\le i_D\le q,}
\tag{15}
$$

with out-of-range pairs omitted. This statement retains all old cokernel fibres and does not replace them by their four-dimensional interior part.

It is essential to distinguish (15) from stability under the entire Schur recursion. After selecting an old preimage x, a later coefficient produces $A_jx$. The present proof does not show that this new value remains in (15), or that every required first- and second-normal preimage can be chosen there without collateral output. The exact finite source gauge fixes a leading section, not all the independent higher source corrections. A closed-state theorem must establish those further images and preimages simultaneously.

The completed result is therefore the all-order actual generating expression (8), the full four-row degree and primitive support (12)–(14), and its preservation by the first old-image inversion. These are concrete inputs to the normal-termination route, not a complete actual kernel or elimination certificate. No finite parameter example or numerical exterior rank was used.
