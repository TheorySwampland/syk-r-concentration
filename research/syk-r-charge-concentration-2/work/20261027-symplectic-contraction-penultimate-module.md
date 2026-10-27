# Symplectic contraction forces a penultimate module

Date: 2026-10-27. Author: Lacia.

Status: an explicit injection from every Cartan coefficient quotient of the actual coefficient ideal into the penultimate-level submodule of the joint quotient. In particular that submodule is already nonzero in polynomial degree two and in the exterior degree of the actual residual potential. These results await independent review. They do not put the constructed classes in the actual residual-placement space.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. This note uses the new [deleted-socle theorem](20261027-forced-socle-in-deleted-joint-quotient.md), the [uniform Cartan-level theorem](20261027-symplectic-quotient-cartan-level.md), and the [exact coefficient sequence](20261027-coefficient-quotient-and-normal-endpoint.md). No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual coefficient module

Let

$$
q=2s+3\ge7,\qquad N=\dim W=3q-3,\qquad
E=\Lambda W,\qquad D=L^s,
$$

where $L$ is symplectic. Keep the same actual pair

$$
\alpha\in E_{q-1},\qquad\beta\in E_q,
\qquad F=E/(D),\qquad I=(\alpha,\beta)F,\qquad Q=F/I.
$$

Put $T=2q-4$, $a=q-3$, and $S=\operatorname{Sym}(W^*)$. For any coefficient module $V$, use

$$
\mathcal C(V)=\frac{S\otimes V}{v(S\otimes V)},
\qquad
\mathcal C(V)_{d,r}=C_d(V)_r,
$$

where $d$ is polynomial degree, $r$ is exterior degree, and the denominator raises both degrees by one. This is a bigraded module rather than an assertion of universal-vector exactness.

Work on the common actual coefficient open of the cited theorems. In particular

$$
I\cong R_\alpha\langle q-1\rangle
\oplus R_\beta\langle q\rangle,
\quad
R_\alpha=F/F_{\ge q-2},\quad
R_\beta=E/E_{\ge q-3},
\tag{1}
$$

with the usual parity convention on the odd shifted summand. Each $C_d(I)$ is level of top exterior degree $T$. For $d\ge1$, this follows by truncating the level modules $C_d(F)$ and $C_d(E)$ to degrees $a$ and $a-1$, respectively. For $d=0$, the same truncation argument uses the level algebras $F$ and $E$.

The coefficient sequence is exact in every polynomial and exterior degree:

$$
0\longrightarrow\mathcal C(I)
\longrightarrow\mathcal C(F)
\longrightarrow\mathcal C(Q)\longrightarrow0.
\tag{2}
$$

## Contraction map

Let $\lambda(v)\in S_1\otimes W^*$ be the symplectic dual covector uniquely specified by

$$
\iota_{\lambda(v)}L=v.
$$

Write $\iota=\iota_{\lambda(v)}$. It raises polynomial degree by one and lowers exterior degree by one. The symplectic duality is alternating, so

$$
\lambda(v)(v)=0,\qquad
\iota(vk)=-v\iota k,
\qquad
\iota(Dk)=s\,vL^{s-1}k+D\iota k.
\tag{3}
$$

Consequently the following map is well defined:

$$
\boxed{
\mathfrak c:\mathcal C(I)\longrightarrow\mathcal C(Q),
\qquad[k]\longmapsto[\iota k],
\qquad\deg\mathfrak c=(1,-1).
}
\tag{4}
$$

A representative of $k\in I\subset F$ is determined only modulo $D$. The last identity in (3) shows that changing this representative changes the output by a coefficient-ideal term and a universal-vector boundary. The second identity shows that universal-vector boundaries in the source also map to boundaries.

The map is $S$-linear and is an odd exterior-module map. For a constant vector $w$, contraction gives

$$
\iota(wk)=\lambda(v)(w)k-w\iota k.
$$

The first term is zero in $Q$ because $k\in I$. Hence

$$
\mathfrak c(w[k])=-w\mathfrak c([k]).
\tag{5}
$$

In particular its kernel and image are exterior submodules. Since the source vanishes above degree $T$, its image vanishes above degree $T-1$.

## Injection on the top degree

The top coefficient component of the source is the following finitely generated $S$-module:

$$
\mathcal H:=\mathcal C(I)_T
\cong\mathcal C(F)_a\oplus\mathcal C(E)_{a-1}.
\tag{6}
$$

Both summands are torsion-free over $S$. Lower universal-vector exactness gives injections

$$
\mathcal C(F)_a\xrightarrow{v}S\otimes F_{a+1},
\qquad
\mathcal C(E)_{a-1}\xrightarrow{v}S\otimes E_a,
\tag{7}
$$

with their polynomial-degree shifts understood. The required degrees are strictly below the respective tops. Thus a kernel of (4) on $\mathcal H$ would have to remain visible over the fraction field unless it were zero.

Let $K=\operatorname{Frac}(S)$ and regard $v$ as a nonzero vector over $K$. Choose a symplectic partner $f$ and write

$$
W_K=\langle v,f\rangle\oplus U,
\qquad L=vf+L_U,
\qquad B=\Lambda U/(L_U^s).
$$

The deleted quotient is $F_K/(v)=B\otimes\Lambda(f)$, with $B$ of top degree $t=T-1$. Every top-degree element of this quotient is uniquely $fx$ with $x\in B_t$. The contraction in (3) descends through $(v)$ and obeys

$$
\iota f=-1,\qquad\iota U=0,
\qquad\iota(fx)=-x.
\tag{8}
$$

Localization preserves (2). Thus $\mathcal H_K$ is the actual top coefficient-ideal image inside $F_K/(v)$. The [deleted-socle theorem](20261027-forced-socle-in-deleted-joint-quotient.md) proves that the entire pure $B_t$ subspace injects into $Q_K/(v)$. Its argument applies at the generic vector on the stated coefficient open. Equations (8) and (2) therefore make

$$
\mathfrak c:\mathcal H_K\longrightarrow\mathcal C(Q)_{T-1}\otimes_S K
$$

injective. Torsion-freeness in (7) proves injection already over $S$.

The rank of this top source, and hence of its image, is

$$
\boxed{
\operatorname{rank}_S\mathcal H
=\binom{N-1}{a}-1+\binom{N-1}{a-1}
=\binom Na-1.
}
\tag{9}
$$

Here the deleted coefficient $D$ removes exactly one dimension in exterior degree $a$. This is the rank of the constructed submodule, not a claim that it exhausts the entire penultimate socle.

## Injection in every degree

Fix a polynomial degree $d$. Equation (5) makes the kernel of

$$
\mathfrak c_d:C_d(I)\longrightarrow C_{d+1}(Q)
$$

an exterior submodule, with the exterior degree shifted by minus one in the target. Every nonzero submodule of a finite graded exterior module meets its socle. Since $C_d(I)$ is level of degree $T$, a nonzero kernel would have a nonzero element in degree $T$. The top-degree injection just proved rules this out. Therefore

$$
\boxed{
\mathfrak c_d:C_d(I)_r\hookrightarrow C_{d+1}(Q)_{r-1}
\qquad\text{for every }d\ge0\text{ and every }r.
}
\tag{10}
$$

Its image is level of top exterior degree $T-1$. It is contained in the largest submodule of $C_{d+1}(Q)$ missing degree $T$, since it has no component in that degree. In particular, multiplication from its degree-$r-1$ piece by $E_{T-r+1}$ is zero.

This produces a forced penultimate module in every positive polynomial degree. It strengthens the mere existence of such a module after clearing denominators.

## The actual quadratic potential degree

For the normal obstruction one uses $M=C_2(Q)$ and

$$
\mathcal L_q=\{c\in M_q:E_{q-4}c=0\text{ in }M_T\}.
$$

Take $d=1$, $r=q+1$ in (10). Since $q\ge7$, the relevant source degrees two and one lie below the coefficient relations and truncations in (1). Thus

$$
\boxed{
C_1(E)_2\oplus C_1(E)_1
\hookrightarrow\mathcal L_q.
}
\tag{11}
$$

Writing $A(v)\in S_1\otimes E_2$ and $B(v)\in S_1\otimes E_1$, the image is represented, modulo the coefficient ideal and universal-vector boundaries, by

$$
\iota\bigl(\alpha A(v)+\beta B(v)\bigr)
\equiv(\iota\alpha)A(v)+(\iota\beta)B(v)
\quad\text{in }C_2(Q)_q.
\tag{12}
$$

The terms containing an uncontracted coefficient vanish in $Q$. The source quotient in (11) retains the exact universal-vector relations of $A$ and $B$.

Multiplication by the universal vector is injective on constant ambient forms in these degrees. Consequently

$$
\boxed{
\dim\mathcal L_q
\ge N\binom N2-N+N^2-1.
}
\tag{13}
$$

Thus the leading-normal failure submodule is necessarily nonzero in the precise quadratic potential degree. Its vanishing cannot be a valid generic target at the power coefficient.

## Actual placement remains necessary

The [faithful-potential theorem](20261027-actual-invisible-potential-elimination.md) injects the actual ambient placement

$$
\mathcal V=(\operatorname{Ann}_{C_2(E)}(D,\alpha,\beta))_q
$$

into $C_2(Q)_q$. The compatible normal forms impose further equations on this space. The classes in (12) have not been shown to come from $\mathcal V$, and their universal-vector products need not annihilate $D$, $\alpha$, and $\beta$.

Accordingly (11) does not construct a surviving actual cubic residual and does not refute RC. It identifies an explicit, unavoidable part of the ambient failure module against which the actual placement conditions must be tested. The remaining possibilities include exclusion of that intersection, detection through another block of the full column normal map, and analysis of any penultimate module beyond the image of (10).

The construction uses the symplectic contraction identity $\iota D=s\,vL^{s-1}$ and is asserted at the power coefficient with generic actual $(\alpha,\beta)$. No promotion of this particular contraction map to an arbitrary even $D$ is claimed.

The companion [primitive-separation theorem](20261027-primitive-separation-and-contraction-exclusion.md) now proves that the constructed image has zero intersection with the actual placement image, even under the weaker condition $Dvg=0$ alone. The entire constructed module can therefore be removed while preserving faithfulness of actual residuals. This does not identify the rest of the penultimate module.

## Explicit quotient after removing the image

The source $\mathcal C(I)$ is generated over $S\otimes E$ by the classes of $\alpha$ and $\beta$. Equation (5) shows that its image under contraction is generated by $\iota\alpha$ and $\iota\beta$. Consequently the quotient by the constructed image is explicitly

$$
\boxed{
\mathcal C(Q)/\operatorname{im}\mathfrak c
\cong\frac{S\otimes E}{(v,D,\alpha,\beta,\iota\alpha,\iota\beta)}.
}
\tag{14}
$$

The two contraction relations have polynomial degree one and exterior degrees $q-2,q-1$. This is an equality of bigraded modules with the indicated coefficient action.

At the generic vector, use the split $F_K/(v)=B\otimes\Lambda(f)$ from (8), and write $\overline\alpha=\alpha_0+f\alpha_1$, $\overline\beta=\beta_0+f\beta_1$. Their contractions are $-\alpha_1,-\beta_1$. Therefore the localization of (14) is

$$
\boxed{
\bigl(B/(\alpha_0,\alpha_1,\beta_0,\beta_1)\bigr)\otimes\Lambda(f).
}
\tag{15}
$$

This supplies a concrete remaining quotient. The four-coefficient quotient of $B$ has not been proved level, and (15) does not remove a possible additional penultimate socle. The primitive-separation theorem supplies faithfulness on the actual degree-$q$ placement, rather than a levelness assertion for (14).
