# The cubic primitive map is an isomorphism in every positive label

Date: 2026-11-01. Status: the universal isomorphism and its adjoint consequences below have complete derivations, pending independent review. The body map governing the retained cubic axial normal identifies the middle primitive space with the exact spin-one commutator kernel, for every $M_{s,2c}$ with $s\ge0,c\ge1$. No full cubic Schur injection or RC conclusion is asserted.

The unit [entry](../ENTRY.md) was reread in full. This continues the actual primitive factorization of [axial-star-schur.md](axial-star-schur.md) and the exact all-label rank theorem in [body-commutator-rank.md](body-commutator-rank.md). The argument is in the complete actual $\mathfrak{sp}_4$ module and its Koszul complex. It uses no finite physical-parameter test or matrix campaign.

## Full body notation

Fix

$$
M=M_{s,2c},\qquad m=s+c,\qquad
\mathcal B=M_{m-1},\quad\mathcal B_0=M_m,\quad\mathcal B_+=M_{m+1}.
$$

Let $e=y$, and choose the Lefschetz lowering operator $f$ with $[e,f]=H_y$. The three spaces have $H_y$-weights $-2,0,2$. Put

$$
\mathcal P=\ker(e:\mathcal B_0\to\mathcal B_+),
\qquad
\mathcal B_0=e\mathcal B\oplus\mathcal P,
$$

and let $\Pi$ be the corresponding primitive projector. Thus $e$ and $f$ both kill $\mathcal P$. The flavor raising and lowering operators satisfy the actual $\mathfrak{sp}_4$ relations

$$
[E,e]=x,\qquad [F,e]=z,
\qquad [f,x]=-2E,\qquad[f,z]=-2F.
\tag{1}
$$

The normalized critical operators and primitive columns are

$$
A=(e^2)^{-1}ex,\qquad B=(e^2)^{-1}ez,
\qquad R_x=(e^2)^{-1}x|_{\mathcal P},\quad
R_z=(e^2)^{-1}z|_{\mathcal P}.
$$

Define the actual cubic body map

$$
\boxed{W=A R_z-B R_x:\mathcal P\longrightarrow\mathcal B.}
\tag{2}
$$

Let $\mathcal W=\mathcal B_{J=1}$ and

$$
\mathcal K=\ker[A,B]\cap\mathcal W.
$$

The preceding rank theorem gives $\dim\mathcal P=\dim\mathcal K=s+1$. Their flavor character is the same polynomial

$$
D_s(t)=\sum_{i=0}^s t^{2s-4i}.
\tag{3}
$$

The complementary image of the commutator in $\mathcal W$ has character $(t^2+t^{-2})D_s$, with disjoint flavor-weight parity modulo four.

## Exact quadratic enveloping operator

For $p\in\mathcal P$, the vector $zp$ is killed by $e$ at weight two, so it is the top of a Lefschetz spin-one string. Its inverse image $R_zp$ is the bottom of that same string. Therefore

$$
f e^2R_zp=2eR_zp.
$$

On the other hand, (1) and $fp=0$ give $fzp=-2Fp$. Hence

$$
\boxed{eR_zp=-Fp,\qquad eR_xp=-Ep.}
\tag{4}
$$

Using the actual commutativity of $e,x,z$ in (2), we obtain the universal identity

$$
\boxed{e^2Wp=(zE-xF)p.}
\tag{5}
$$

Thus the map is represented by a definite quadratic element of the actual enveloping algebra, not by an independently chosen multiplicity matrix.

The right side is killed by $e$:

$$
e(zE-xF)p=-zx p+xz p=0.
$$

Consequently $Wp\in\mathcal W$. The operator $zE-xF$ preserves the flavor Cartan weight, so (3) and the disjoint weight sets imply

$$
W\mathcal P\subset\mathcal K.
\tag{6}
$$

This retains the entire primitive multiplicity space; no scalar highest vector is singled out.

## Injectivity from the complete Koszul gap

Suppose $Wp=0$. By (5), $zEp-xFp=0$. In the actual Koszul complex for $x,y,z$, form the two-chain

$$
\zeta=-Ep\,\epsilon_y\wedge\epsilon_z
-p\,\epsilon_x\wedge\epsilon_z
-Fp\,\epsilon_x\wedge\epsilon_y.
\tag{7}
$$

Its differential is zero. Indeed its three coefficients are

$$
zp+yFp=0,\qquad zEp-xFp=0,\qquad -yEp-xp=0,
$$

where the first and last identities are exactly $yp=0$ together with $[E,y]=x$, $[F,y]=z$.

The internal degree of (7) is $m+2=s+c+2$. The complete actual resolution in [spin-body-tor.md](../../syk-r-charge-concentration-3/work/spin-body-tor.md), equations (7)–(9), places its second Koszul homology only in degree $s+2c+2$. Because $c\ge1$, that degree is strictly larger. Thus (7) is a boundary:

$$
\zeta=\partial(w\,\epsilon_x\wedge\epsilon_y\wedge\epsilon_z)
\qquad\text{for some }w\in M_{m-1}.
$$

Comparison of its coefficients gives

$$
-Ep=xw,\qquad p=yw,\qquad -Fp=zw.
\tag{8}
$$

In particular $p\in e\mathcal B\cap\mathcal P$. The direct Lefschetz decomposition makes this intersection zero. Therefore $p=0$.

Combining injectivity, (6), and the dimensions in (3) proves:

**Theorem.** For every $s\ge0,c\ge1$,

$$
\boxed{W:\mathcal P\xrightarrow{\sim}\mathcal K.}
\tag{9}
$$

There is no exceptional depth, highest weight, or positive even label in (9). The scalar label $c=0$ remains separate because its Koszul degrees coincide rather than giving the strict gap used above.

## The next middle-annihilator generator is explicit

Let $\mathcal N=\operatorname{Ann}_y(M)$ and $T=\mathbb C[x,z]$. At degree $m$, $\mathcal N_m=\mathcal P$. At degree $m+1$, only the top lines of the Lefschetz spin-one strings occur, so $\dim\mathcal N_{m+1}=3(s+1)$.

The previous primitive injection proves that $x\mathcal P$ and $z\mathcal P$ are disjoint, with total dimension $2(s+1)$. Equation (5) supplies a third injective copy, with the opposite flavor-weight parity. Therefore

$$
\boxed{
\mathcal N_{m+1}
=x\mathcal P\oplus z\mathcal P\oplus(zE-xF)\mathcal P.}
\tag{10}
$$

In particular the quotient $\mathcal N_{m+1}/T_1\mathcal N_m$ has the canonical actual representative $(zE-xF)\mathcal P$. The map (9) is exactly its identification with the critical commutator kernel by $(y^2)^{-1}$. This describes the full new generator copy without imposing a coordinatewise scalar identification on its multiplicities.

## Adjoint map and the paired cubic block

Use the nondegenerate primitive pairing and critical pairing $G$ from [body-commutator-rank.md](body-commutator-rank.md). With $L_x=\Pi x$ and $L_z=\Pi z$, one has $R_i=L_i^*$ and $A^*=A$, $B^*=B$. Thus

$$
N:=L_xB-L_zA=-W^*.
\tag{11}
$$

The restriction of $G$ to $\mathcal K$ is nondegenerate. To see this, the spin-one part is orthogonal to $eM_{m-2}$: moving the three $e$ factors in $G(v,ew)=\langle v,e^3w\rangle$ to a spin-one vector $v$ gives zero. Within that nondegenerate spin-one part, $\mathcal K$ is orthogonal to the commutator image because the commutator is $G$-skew-adjoint. Their already proved direct-sum decomposition makes both restricted forms nondegenerate.

Consequently (9) and (11) give

$$
\boxed{N|_{\mathcal K}:\mathcal K\xrightarrow{\sim}\mathcal P,
\qquad NW=-W^*W\text{ is invertible on }\mathcal P.}
\tag{12}
$$

The map $N$ kills the complementary commutator image and every $J\ge2$ body component. Thus any actual cubic auxiliary subblock that reduces to these two reciprocal maps has no remaining body defect on the indicated pair. The precise auxiliary incidence and signs belong to the full higher-Schur derivation; equation (12) does not assert that every survivor of the complete quadratic Schur term is covered by such a pair.

All statements tensor with the full physical symplectic multiplicity of the channel. No eta-cycle, incoming-boundary, primitive-repair, or higher-compound conclusion is inferred from this body isomorphism alone.
