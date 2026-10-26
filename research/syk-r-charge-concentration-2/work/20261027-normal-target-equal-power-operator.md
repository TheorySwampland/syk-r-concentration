# Equal-power operator for the normal target

Date: 2026-10-27. Author: Lacia research team. Status: an exact dual target and explicit injective relation operator, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The normal target has a canonical presentation by the equal-power primitive multiplication map. An explicit operator accounts for all but $\binom{\dim W}{2}-2$ dimensions of its relation space. After quotienting by one quadratic form, these explicit relations become multiplication by a second quadratic form. The actual coefficient map still contains a fixed primitive transfer operator; it is not replaced by ordinary multiplication in an unrelated quotient.

## Canonical dual target

Retain

\[
s\ge2,\quad n=3s+3,\quad N=2n,\quad
E=\Lambda W,\quad D=L^s,\quad \alpha=A^{s+1},
\quad P=P_L^{2s+4}W,
\]

where $A=\sum_i\lambda_i e_if_i$ has positive pairwise distinct weights. Define the equal-power primitive map

\[
F:E^{2s+2}\longrightarrow P,
\qquad
A^sy\equiv L^{s-1}F(y)\pmod{L^sE^{2s+2}}.
\tag{1}
\]

Let $S=C_\alpha(E^{2s}/\mathbb CD)$, and let $\Pi:P\to S^{\perp_J}$ be the existing primitive orthogonal projection. The [full normal target](20261027-forced-normal-target-dimension.md) is $\mathcal E=A^s\Pi P$.

**Proposition.** Exterior top pairing gives the canonical presentation

\[
\boxed{
\mathcal E^*\cong
E^{2s+2}/\bigl(\ker F+A E^{2s}\bigr).
}
\tag{2}
\]

Indeed, for $p\in P$ and $y\in E^{2s+2}$,

\[
\operatorname{top}_W(yA^sp)=J(F(y),p).
\tag{3}
\]

The discarded $L^s$ term in (1) pairs trivially with the primitive $p$. Also

\[
F(Au)=C_\alpha(u),\qquad F(AE^{2s})=S.
\tag{4}
\]

Thus $y$ annihilates $A^s\Pi P$ precisely when $F(y)\in S$, proving (2).

The same calculation retains the actual odd coefficient. For $\beta\in E^{2s+3}$ and $w\in V=E^{2s-1}$, the transpose of $Q_\beta=A^s\Pi C_\beta$ is

\[
\boxed{
Q_\beta^*:[y]\longmapsto \beta\,\Pi F(y)
\quad\text{in }V^*\cong E^{4s+7},
}
\tag{5}
\]

up to the fixed exterior top-pairing convention. In particular, the transfer $\Pi F$ is independent of $\beta$, but it cannot be removed from (5).

## Injective relation operator

Write

\[
A^{[2]}=\sum_i\lambda_i^2e_if_i,
\qquad H_A=[\Lambda_L,A],
\qquad C=(s+1)(s+2).
\]

Here $A^{[2]}$ is a two-form, whereas $A^2$ is a four-form. Define

\[
\boxed{
\widetilde R_s
=A^{[2]}-\frac{A H_A}{s+1}
-\frac{A^2\Lambda_L}{(s+1)(s+2)}
:E^{2s}\longrightarrow E^{2s+2}.
}
\tag{6}
\]

**Theorem.** The operator is injective, its image lies in $\ker F$, and

\[
\boxed{
A^s\widetilde R_s
=-\frac{\Lambda_L A^{s+2}}{(s+1)(s+2)}.
}
\tag{7}
\]

The [two-power operator commutator](20261025-two-power-kernel-operator.md#commutator-identity) gives

\[
\Lambda_LA^r=A^r\Lambda_L+rA^{r-1}H_A-r(r-1)A^{r-2}A^{[2]}.
\]

Taking $r=s+2$ proves (7). Moreover,

\[
L^{s+1}:E^{2s+2}\xrightarrow{\sim}E^{4s+4},
\]

and on its source the Lefschetz commutator gives

\[
\Lambda_LL^{s+1}
=L^s\bigl(L\Lambda_L+(s+1)\operatorname{id}\bigr).
\tag{8}
\]

Consequently (7) is divisible by $L^s$, and hence $F\widetilde R_s=0$. An explicit companion is

\[
\widetilde B_s
=-\frac{L\Lambda_L+(s+1)\operatorname{id}}{(s+1)(s+2)}
(L^{s+1})^{-1}A^{s+2},
\qquad
A^s\widetilde R_s=L^s\widetilde B_s.
\tag{9}
\]

Multiplication by $A^{s+2}$ is injective on $E^{2s}$, since $2s+(s+2)=3s+2\le n$. Contraction $\Lambda_L$ is injective on $E^{4s+4}$, which lies above the middle degree. Thus (7) proves injectivity of $\widetilde R_s$.

## Size of the remaining relation

The [full target rank formula](20261027-forced-normal-target-dimension.md#exterior-reconstruction), together with (3), gives

\[
\operatorname{rank}F
=\binom N{2s+2}-\binom N{2s}-\binom N2+2.
\]

Therefore

\[
\boxed{
\dim\bigl(\ker F/\operatorname{im}\widetilde R_s\bigr)
=\binom N2-2.
}
\tag{10}
\]

In particular, most of the exponentially large relation space has an explicit injective parametrization. The remaining quotient has quadratic dimension in $N$.

Modulo $A E^{2s}$, formula (6) becomes multiplication by $A^{[2]}$. Thus

\[
A E^{2s}+\operatorname{im}\widetilde R_s
=A E^{2s}+A^{[2]}E^{2s}.
\tag{11}
\]

Combining (2), (10), and (11) yields a natural surjection

\[
\boxed{
\bigl(E/(A,A^{[2]})\bigr)^{2s+2}
\twoheadrightarrow\mathcal E^*,
\qquad
\dim\ker\le\binom N2-2.
}
\tag{12}
\]

The relations $D E^2\subset\ker F$ provide part of this residual kernel. Equality $\ker F=\operatorname{im}\widetilde R_s+D E^2$ is not proved here; dimensions alone do not establish it. Nor does (12) make (5) an ordinary quotient multiplication map. The exact residual is the remaining relation subspace together with the fixed transfer $\Pi F$ acting before multiplication by the same actual $\beta$.
