# Faithfulness from the even placement condition

Date: 2026-10-27. Author: Lacia.

Status: on one nonempty open of full coefficient triples, a potential with even-column-annihilated residual cannot disappear in the joint Cartan quotient, in any polynomial degree. The residual need not annihilate the other two coefficients. This strengthens the placement hypothesis in the preceding potential-faithfulness theorem, while requiring a generic odd coefficient. These results await independent review and do not prove normal detection.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The new [primitive-separation theorem](20261027-primitive-separation-and-contraction-exclusion.md) supplies the witness. No finite exterior instance, enumeration, numerical rank calculation, or new review of an unchanged result is used.

## Statement

Let $q\ge7$ be odd, $N=\dim W=3q-3$, $E=\Lambda W$, and $S=\operatorname{Sym}(W^*)$. Allow the full coefficients

$$
D\in E_{q-3},\qquad\alpha\in E_{q-1},\qquad\beta\in E_q,
\qquad Q=E/(D,\alpha,\beta).
$$

Write $v\in S_1\otimes W$ for the universal vector and

$$
C_d(V)_r=\frac{S_d\otimes V_r}{v(S_{d-1}\otimes V_{r-1})},
\qquad S_{-1}=0.
$$

**Theorem.** There is one nonempty Zariski open of full coefficient triples, independent of $d$, such that

$$
\boxed{
\bigl(\operatorname{Ann}_{C_d(E)}D\bigr)_q
\longrightarrow C_d(Q)_q
\quad\text{is injective for every }d\ge0.
}
\tag{1}
$$

Equivalently, if a polynomial potential $g(v)\in S_d\otimes E_q$ satisfies

$$
Dvg(v)=0,\qquad [g]=0\text{ in }C_d(Q)_q,
$$

then $vg(v)=0$. Ambient vector-Koszul exactness then makes $g$ a universal-vector boundary, including the zero conclusion when $d=0$.

## A finite deleted coefficient map

Fix one nonzero vector $e\in W$, put $W_e=W/\mathbb Ce$, and use bars for projected coefficients. Consider the two finite maps

$$
F_e:\Lambda^3W_e\oplus W_e\oplus\mathbb C
\longrightarrow\Lambda^qW_e,
\qquad(c,u,t)\longmapsto\overline D c+\overline\alpha u+\overline\beta t,
$$

$$
G_e=\overline D F_e:
\Lambda^3W_e\oplus W_e\oplus\mathbb C
\longrightarrow\Lambda^{2q-3}W_e.
\tag{2}
$$

The sufficient coefficient condition is simply injectivity of $G_e$. It implies both injectivity of $F_e$ and

$$
\operatorname{im}F_e\cap\operatorname{Ann}(\overline D)_q=0.
\tag{3}
$$

All entries in (2) are polynomial in the full coefficient triple. A single witness for this finite injection therefore supplies a nonempty full coefficient open.

## Power witness for the finite injection

Write $q=2s+3$, take $D=L^s$, and split

$$
W=\langle e,f\rangle\oplus U,
\qquad L=ef+L_U,
\qquad \dim U=3q-5.
$$

On $W_e=U\oplus\mathbb Cf$, put $D_U=L_U^s$ and

$$
\overline\alpha=b+fa,\qquad
\overline\beta=d+fc,
\qquad
\deg(a,b,c,d)=(q-2,q-1,q-1,q).
$$

The [primitive-separation theorem](20261027-primitive-separation-and-contraction-exclusion.md) gives a nonempty coefficient open on which the full map

$$
A_U:\Lambda^3U\oplus\Lambda^2U\oplus U\oplus U\oplus\mathbb C
\longrightarrow\Lambda^qU,
$$

$$
A_U(c_3,A_2,u_1,w_1,t)
=D_Uc_3+aA_2+bu_1+cw_1+dt
$$

satisfies

$$
\boxed{D_UA_U\text{ is injective}.}
\tag{4}
$$

In particular $A_U$ is injective. This is the stronger even-annihilator separation in that theorem, including its uniform endpoint deformation.

Write a source of $F_e$ as $(c_3+fc_2,u_1+fu_0,t)$. If $G_e$ kills it, the component without $f$ is

$$
D_U(D_Uc_3+bu_1+dt)=0.
$$

Equation (4) gives $c_3=u_1=t=0$. Its $f$-component then reduces to

$$
D_U(D_Uc_2+bu_0)=0.
$$

The map $D_U:\Lambda^{q-1}U\to\Lambda^{2q-4}U$ is the central Lefschetz isomorphism. Thus $D_Uc_2+bu_0=0$. Multiplying this relation by any $w\in U$ and using injectivity of $A_U$ in (4) gives $wc_2=0$ and $wu_0=0$. Since $u_0$ is scalar, it is zero; low-degree injectivity of $D_U$ then gives $c_2=0$. This proves that $G_e$ is injective.

The four projected coefficient components are unrestricted coordinates of $(\alpha,\beta)$, so they can be chosen in the nonempty open of (4). The finite injection (2) therefore has a power witness and promotes by its nonzero maximal minor to a nonempty open of arbitrary $(D,\alpha,\beta)$.

## One coefficient open for all polynomial degrees

Fix a triple on that open. Near the fixed vector $e$, the deleted maps (2) can be written in a rational coordinate trivialization of $W/v$. A maximal minor nonzero at $e$ remains nonzero on a nonempty open of vectors. Consequently (3) holds for a generic nonzero vector for this same coefficient triple.

Suppose now that $[g]=0$ in $C_d(Q)_q$. By definition there is a representation

$$
g=vc+DA_3+\alpha B_1+\beta f_d,
\tag{5}
$$

where the exterior degrees of $A_3,B_1,f_d$ are $3,1,0$ and their polynomial degree is $d$. The first term has polynomial degree $d$ as well, with $c$ of degree $d-1$; it is absent for $d=0$.

Evaluate at a vector $v_0$ in the open just obtained and quotient by that vector. Equation (5) places $\overline{g(v_0)}$ in $\operatorname{im}F_{v_0}$. The residual condition $Dv_0g(v_0)=0$ implies

$$
\overline D\,\overline{g(v_0)}=0
\quad\text{in }\Lambda(W/\mathbb Cv_0),
$$

because the kernel of multiplication by a nonzero exterior vector is its principal ideal. Equation (3) gives $\overline{g(v_0)}=0$, and hence $v_0g(v_0)=0$.

This holds on a nonempty open of vectors, so the polynomial $vg(v)$ is identically zero. The argument uses the same finite coefficient minor for every polynomial degree; no bound on $d$ or infinite intersection of coefficient opens is required. Ambient vector-Koszul exactness completes the proof of (1).

## Relation to the contraction quotient

At the fixed power, the companion primitive-separation theorem proves more: the actual even-placement space in (1) also avoids the entire forced [symplectic-contraction submodule](20261027-symplectic-contraction-penultimate-module.md). Thus its map to the quotient by that submodule remains injective in every polynomial degree. That stronger quotient uses the power-specific contraction identity.

The present finite-minor argument promotes plain faithfulness to the full even-coefficient space. It does not define a corresponding contraction operator for arbitrary $D$, and it does not prove that the remaining leading-normal map is injective. The explicit penultimate module and the additional actual normal-form equations remain distinct from the placement condition addressed here.
