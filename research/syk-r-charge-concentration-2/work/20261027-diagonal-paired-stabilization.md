# Diagonal paired stabilization and critical kernel bound

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform generic kernel bound of order $\binom{3s+3}{s}/(2s)$ in the critical paired sector, and diagonal multiplication injection in every pair dimension $n\ge3s+4$. The argument is complete below and awaits independent review. It does not prove paired injection at the critical dimension $n=3s+3$.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank calculation is used. The proof uses the same invariant tensor estimate as the [diagonal singleton theorem](20261027-diagonal-singleton-primitive-injection.md), with a different coefficient representation.

## Statement

Let $s\ge1$, $n\ge3s+4$, and

$$
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),
\qquad L=\sum_i z_i.
\tag{1}
$$

Let $\mathcal P_r\subset(T_n)_r$ be the kernel of Boolean lowering $\sum_i\partial_i$. For generic $\alpha\in(T_n)_{s+1}$,

$$
\boxed{
\alpha u\in L^s(T_n)_{s+1},\quad u\in(T_n)_s
\quad\Longrightarrow\quad u\in\mathbb CL^s.
}
\tag{2}
$$

In fact it suffices to test only the primitive-degree-$(s+2)$ component of $\alpha u$. In the Lefschetz decomposition of $(T_n)_{2s+1}$, this component is

$$
L^{s-1}\mathcal P_{s+2}.
\tag{3}
$$

Thus generic $\alpha$ makes the following map injective:

$$
\boxed{
\operatorname{pr}_{s+2}(\alpha\,{-}):
(T_n)_s/\mathbb CL^s\hookrightarrow L^{s-1}\mathcal P_{s+2}.
}
\tag{4}
$$

All other primitive components of the target may be discarded for this statement. Since $L^s(T_n)_{s+1}$ only has primitive degrees at most $s+1$, (4) implies (2).

## Actual tensor

Put $k=s+2$ and define

$$
A=(T_n)_{s+1}/L^s(T_n)_1,
\qquad B=(T_n)_s/\mathbb CL^s,
\qquad P=\mathcal P_k.
\tag{5}
$$

The trilinear tensor dual to (4) is

$$
(\alpha,u,p)\longmapsto
\operatorname{top}_{T_n}\!\left(
L^{n-3s-3}\alpha u p
\right),
\qquad (\alpha,u,p)\in A\otimes B\otimes P.
\tag{6}
$$

The exponent is nonnegative. The invariant top pairing identifies the dual of (3) with $L^{n-3s-3}\mathcal P_k$, so (6) retains precisely the indicated primitive component. It vanishes on both quotients removed in (5).

Boolean Lefschetz decomposition gives the multiplicity-free symmetric-group representations

$$
A=\bigoplus_{a=2}^{s+1}L^{s+1-a}\mathcal P_a,
\qquad
B=\bigoplus_{j=1}^{s}L^{s-j}\mathcal P_j.
\tag{7}
$$

Here $\mathcal P_r$ is the irreducible representation with partition $(n-r,r)$. The coupling of the $a$ and $j$ factors in (7) to $P$ is nonzero exactly when

$$
a+j\ge s+2=k.
\tag{8}
$$

Necessity follows from primitive degree. The following construction proves sufficiency, including the odd parity case.

If $a+j+k$ is even, use

$$
\frac{a+j-k}{2},\qquad
\frac{a+k-j}{2},\qquad
\frac{j+k-a}{2}
$$

disjoint two-variable blocks shared, respectively, by the coefficient and source, the coefficient and target, and the source and target. In each shared block place $x-y$ in the two indicated slots. Their product is $-2xy$.

If $a+j+k$ is odd, first use one three-variable block shared by all three slots, with factors $x-y,x-y,x-z$. Their product is $2xyz$. Reduce all three requested degrees by one and apply the even construction to the remainder. The block counts remain nonnegative: $a+j-k$ is then a positive odd integer, and the other two triangle inequalities are strict because $k>a,j$.

Each slot is a product of harmonic factors on disjoint variables, hence harmonic. The construction uses exactly $a+j+k\le3s+3\le n$ variables. Its product is a nonzero scalar times their squarefree product. The powers of $L$ already present in (6) and (7) have total exponent $n-a-j-k$, so the resulting top coefficient is nonzero. This proves (8) without a parameter instance calculation.

## Balancing

Reindex the coefficient by $i=s+2-a$. Equation (8) is the triangular support $i\le j$, with $1\le i,j\le s$. The coefficient dimensions strictly decrease with $i$, and the source dimensions strictly increase with $j$.

For the latter assertions, the adjacent primitive ratio is

$$
\frac{\dim\mathcal P_r}{\dim\mathcal P_{r-1}}
=\frac{(n-2r+1)(n-r+2)}{r(n-2r+3)}.
\tag{9}
$$

For $1\le r\le s+1$ and $n\ge3s+4$, its right side is at least

$$
\frac{(s+3)(2s+5)}{(s+5)(s+1)}>1.
$$

The strict triangular transport argument from [corank-two alignment](20261025-corank-two-primitive-alignment.md#gram-balancing) therefore applies. Invariant Hermitian metrics can be chosen so that the slot Gram operators of (6) satisfy

$$
G_B=I_B,\qquad
G_A=\frac ba I_A,\qquad
G_P=\frac bc I_P,
\tag{10}
$$

where

$$
a=\binom n{s+1}-n,
\qquad b=\binom ns-1,
\qquad c=\binom n{s+2}-\binom n{s+1}.
\tag{11}
$$

For completeness, the transport row margins are $(b/a)\dim A_i$ and its column margins are $\dim B_j$. Strict monotonicity implies all proper prefix inequalities. A positive transport matrix exists on the triangular support, and entropy minimization relative to the nonzero block norms realizes it by row and column rescaling. Irreducibility of $P$ then gives its scalar Gram operator by total trace.

The needed dimension inequalities are

$$
\boxed{a>2b,\qquad c>2b.}
\tag{12}
$$

Indeed,

$$
\frac{c}{\binom ns}
=\frac{(n-s)(n-2s-3)}{(s+1)(s+2)}\ge2,
\tag{13}
$$

with equality at $n=3s+4$. For the coefficient dimension,

$$
a-2b
=\frac{n-3s-2}{s+1}\binom ns-n+2
\ge\frac2{s+1}\binom ns-n+2>0.
\tag{14}
$$

The last inequality follows from $\binom ns\ge n(s+1)/2$: for $s=1$ this is equality, while for $s\ge2$ it follows from $\binom ns\ge\binom n2$ and $n-1\ge s+1$. Consequently

$$
\theta:=\frac ba+\frac bc<1.
\tag{15}
$$

## Incidence

Let $Y\subset B\setminus\{0\}$ be a smooth conic stratum on which the coefficient-to-target map $C_u:A\to P$ has rank $r$. Differentiating a local section of its kernel makes (6) vanish on the product of $T_uY$, $\ker C_u$, and $\ker C_u^*$. The three commuting slot projections and (10) give

$$
\dim Y\le\left(\frac ba+\frac bc\right)r=\theta r.
\tag{16}
$$

For fixed $[u]$, the equation $C_\alpha u=0$ imposes $r$ independent linear coefficient conditions. The corresponding projective source stratum has dimension at most $\theta r-1$, so its bad-coefficient incidence has dimension strictly less than $a$. A finite smooth rank stratification and proper projection over $\mathbb P(B)$ prove generic injection in (4).

The same nonempty open is valid in the full space $(T_n)_{s+1}$ because the coefficient subspace removed in (5) acts trivially.

## Critical kernel bound

Now set $n=3s+3$, retain the dimensions $a,b,c$ in (11), and let $k_{\rm gen}$ be the generic dimension of the kernel of the paired map. Then

$$
\boxed{
k_{\rm gen}\le
\min\left\{
\binom n{s-1},
\left\lfloor b-\frac{ac}{a+c}\right\rfloor
\right\}.
}
\tag{17}
$$

The first term is the existing [two-power kernel bound](20261025-two-power-primitive-kernel.md), followed by rank semicontinuity. The second term uses the source-dimension constraint in addition to the balanced tensor estimate. The latter bound strictly improves the first for every $s\ge2$.

The tensor (6) and its nonzero triangular coupling proof remain valid at this dimension, now with no extra dual power of $L$. The primitive dimensions in (7) still increase strictly: the ratio in (9) is bounded below by $2(s+2)^2/((s+4)(s+1))>1$. Thus the balancing (10) still holds, with

$$
\theta=b/a+b/c.
$$

Here is the general incidence argument retaining the extra constraint. If $\theta\le1$, the preceding projective incidence proof gives generic injection. Suppose instead that $\theta>1$ and the generic coefficient kernel has positive dimension $k$. Over a nonempty coefficient open its projectivization is a projective bundle of fiber dimension $k-1$. Its closure is an irreducible incidence component of dimension $a+k-1$ dominating the coefficient space.

Let $r$ be the generic rank of the coefficient-to-target map at its source projection. After restricting to a smooth rank stratum, that source projection has projective dimension at most

$$
\min\{b-1,\theta r-1\}.
$$

The coefficient fiber over a fixed source has dimension $a-r$. Consequently

$$
a+k-1\le a-r+\min\{b-1,\theta r-1\},
\qquad
k\le\min\{b-r,(\theta-1)r\}.
\tag{18}
$$

The two affine bounds intersect at $r=b/\theta$. For every real $r$ their minimum is at most $b-b/\theta$. Therefore

$$
\boxed{k\le\left\lfloor b-\frac b\theta\right\rfloor
=\left\lfloor b-\frac{ac}{a+c}\right\rfloor.}
\tag{19}
$$

No dominance of the entire incidence variety is assumed: the argument uses the component obtained from the generic kernel bundle. Possible larger components over exceptional coefficients do not enter (18).

For a precise expansion, write $C=\binom ns$, $a_0=\binom n{s+1}=a+n$, and set $K=b-ac/(a+c)$. The adjacent-binomial ratios give

$$
\boxed{
K=\frac{s+2}{2(s+1)^2}C-1
+\frac{n c^2}{(a_0+c)(a+c)}.
}
\tag{20}
$$

At the critical dimension $c<a$. Indeed,

$$
a-c=\frac{2(2s+3)}{(s+1)(s+2)}C-n>0,
$$

using $C\ge\binom n2$ for $s\ge2$; for $s=1$ the same displayed expression is positive directly. Also $c/(a_0+c)=s/(2(s+1))$. Hence the final correction in (20) is strictly between zero and $3s/4$, and

$$
\boxed{
k_{\rm gen}<\frac{s+2}{2(s+1)^2}\binom{3s+3}{s}
+\frac{3s}{4}-1
=\left(\frac1{2s}+O(s^{-2})\right)\binom{3s+3}{s}+O(s).
}
\tag{21}
$$

The expression in (20) is positive, so $\theta>1$ here as used in (19). For example, this follows uniformly from its first term: when $s\ge2$, $C\ge n(n-1)/2$ makes $(s+2)C/(2(s+1)^2)>1$, and at $s=1$ the same inequality follows from $C=n=6$.

To verify the strict improvement over the power specialization without any finite rank calculation, put $P_s=s^3+s^2-3s-4$. Since $\binom n{s-1}=sC/(2(s+2))$, (20) and the correction bound give

$$
\binom n{s-1}-K
>\frac{C P_s}{2(s+2)(s+1)^2}+1-\frac{3s}{4}.
\tag{22}
$$

For $s\ge2$, replace $C$ by $n(n-1)/2$. After multiplication by the positive denominator $4(s+1)(s+2)$, the resulting lower bound is

$$
9s^4+12s^3-26s^2-48s-16
=9(s-2)^4+84(s-2)^3+262(s-2)^2+280(s-2)+24>0.
$$

This proves the claimed strict improvement for the whole range $s\ge2$.

Finally, intersect this coefficient open with the previously proved [nonzero-singleton injection open](20261027-diagonal-singleton-primitive-injection.md). On the resulting critical diagonal open, every exterior kernel vector is paired, so (17) also bounds the entire reduced kernel of the actual primitive multiplication map $C_\alpha$.

## Exterior consequence

Let

$$
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,
\qquad D=L^s,
\qquad n\ge3s+4.
$$

For generic diagonal $\alpha\in(T_n)_{s+1}$ one also has the full exterior implication

$$
\boxed{
\alpha u\in D\Lambda^{2s+2}W,\quad u\in\Lambda^{2s}W
\quad\Longrightarrow\quad u\in\mathbb CD.
}
\tag{23}
$$

The all-paired source is (2). For a nonzero singleton sector with $2a$ occupied indices, put $j=s-a$, $m=n-2a$, and $k=j+2$. Use the coefficient subspace $L_m^{a-1}\mathcal P_k$, and project the target to $L_m^{s-1}\mathcal P_k$. The disjoint-block coupling argument in the [singleton theorem](20261027-diagonal-singleton-primitive-injection.md#nonzero-coupling) remains nonzero with the extra unused variables absorbed by the dual Lefschetz power. It normalizes the source Gram to the identity and both other slot Gram operators to $b_0/c_0$, where

$$
b_0=\binom mj,
\qquad c_0=\binom m{j+2}-\binom m{j+1}.
$$

Here $m\ge s+2j+4$ and $s\ge j+1$, so

$$
\frac{c_0}{b_0}
=\frac{(m-j)(m-2j-3)}{(j+1)(j+2)}
\ge\frac{(s+j+4)(s+1)}{(j+1)(j+2)}>2.
\tag{24}
$$

The same incidence estimate proves injection on each such sector. The restrictions of the original diagonal coefficient space to every neutral index set are surjective. The finitely many good opens therefore intersect, proving (17) simultaneously.

## Critical boundary

The fixed-column dimension in the original problem is $n=3s+3$. At that dimension the paired primitive target has

$$
\frac{c}{\binom ns}
=\frac{s(2s+3)}{(s+1)(s+2)}<2.
\tag{25}
$$

The strict estimate (15) is no longer available from this normalization. The quantitative bound (17) is the replacement, while generic paired injection at this dimension remains unresolved.

Removing an additional pair does not preserve the injection established above. Such a restriction removes output equations and introduces new source compatibility, so no descent to $n=3s+3$ is claimed. Positive-degree kernels of the actual fixed-column pencil and the RC statement remain open.
