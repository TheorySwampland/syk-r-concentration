# The actual last-slot pair and its remaining quotient

Date: 2026-10-28. Status: the universal coefficient reduction, exact graph-extension interface, and dimension comparison below are proved. Generic two-copy surjectivity and the remaining rank-stratum incidence are unresolved. This batch was frozen at Owner's weekly-quota stop threshold; no further investigation is represented as completed.

The unit [entry](../ENTRY.md) was reread in full. This continues [actual-pencil-plane-incidence.md](actual-pencil-plane-incidence.md) with the same actual base, multiplication tensor, and common quotient. The companion [pair-syzygy note](last-slot-pair-syzygy.md) gives a uniform obstruction family. No finite exterior instance, numerical rank, independent target replacement, RESULT edit, or commit is used.

## Fixed quotient and two-source map

Set $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, $D=L^s$, and

$$
T=(E/(D))_{2p},\qquad C:Z\hookrightarrow T,\qquad J_0=CZ,
\qquad \overline T=T/J_0.
$$

The actual base coefficient degrees are $p+1,p+2,p+2,p+3$ for $a_0,b_0,c_0,d_0$. Its source is $Z=E_{p-1}\oplus E_{p-2}^{\oplus2}\oplus E_{p-3}$, with the fixed signs of the pinned line reduction. Put $V=E_{p-2}$ and $P=Q\oplus V$, where $Q=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}$.

For an independent pair $u,v\in V$, the last-slot evaluation is literally

$$
M_{u,v}:E_{p+2}\longrightarrow\overline T^2,
\qquad \theta\longmapsto([\theta u],[\theta v]).
\tag{1}
$$

The two coordinates share both the coefficient $\theta$ and the base quotient. Individual surjectivity of the two coordinate maps is insufficient to make (1) surjective, as the companion note proves uniformly.

## A forced coefficient kernel with exact dimension

For every actual injective base, define

$$
B_0=DE_2+a_0W+\mathbb Cb_0+\mathbb Cc_0\subset E_{p+2}.
$$

Every vector in $B_0$ annihilates all of V after passage to $\overline T$. For example, $(a_0w)u$ is the base image of $wu\in E_{p-1}$, while $b_0u$ and $c_0u$ are base images from the two $E_{p-2}$ summands. Thus every map (1) factors through

$$
\boxed{A_d^{\rm red}=E_{p+2}/B_0.}
\tag{2}
$$

The indicated sum has exact dimension

$$
\boxed{\dim B_0=\binom N2+N+2.}
\tag{3}
$$

Indeed suppose $D\xi+a_0w+\alpha b_0+\gamma c_0=0$. Multiply by $u_*=L^{s-1}$ and pass to T. Base injectivity implies $wu_*=0$, $\alpha u_*=0$, and $\gamma u_*=0$, irrespective of the fixed base signs. Lefschetz injectivity on W gives $w=0$, and $u_*\ne0$ gives $\alpha=\gamma=0$. Finally D is injective on $E_2$, so $\xi=0$. This proof uses the actual C and does not assign a general position to its image.

Equation (2) is the degree-$p+2$ piece of the actual quotient $E/(D,a_0,b_0,c_0,d_0)$; the last generator has larger degree. It only identifies a universal kernel, not the complete kernel for any fixed source pair.

## The dimension comparison remains permissive

Write $K_s=\binom{6s+2}{2s}$, $b=\dim T$, $z=\dim Z$, and $t=b-z$. The exact pinned dimensions give

$$
\boxed{
\dim A_d^{\rm red}-2t
=\frac{4s^3-6s^2+14s+15}{(s+1)(4s+3)(4s+5)}K_s
-\binom{6s+2}{2}-(6s+2)-2>0.}
\tag{4}
$$

Here the positivity is uniform for $s\ge2$. One elementary verification uses $K_s\ge\binom{6s+2}{4}$. After that replacement, the numerator over the positive denominator $2(s+1)(4s+3)(4s+5)$ is

$$
432s^7-504s^6+708s^5-70s^4-2788s^3-2489s^2-935s-150.
$$

At $s=2+x$ this equals

$$
432x^7+5544x^6+30948x^5+97730x^4+186252x^3
+205087x^2+106821x+10296,
$$

which is positive for $x\ge0$. These are symbolic dimension identities, not finite-parameter rank calculations. Thus even after the forced kernel (3), dimensions do not rule out surjectivity of (1). They supply no actual witness.

## Exact deficiency and graph extension

Top exterior pairing identifies

$$
J=\overline T^*
=\operatorname{Ann}_E(D,a_0,b_0,c_0,d_0)_{p+2}.
$$

For $U=\langle u,v\rangle\subset V$, the dual deficiency is exactly

$$
\boxed{A_U=\{(\lambda,\mu)\in J^2:u\lambda+v\mu=0\}.}
\tag{5}
$$

The product identity in (5) is literal in $E_{2p}$; a multiple of D cannot be discarded from that identity. It is equivalent to vanishing against every unrestricted last-slot coefficient in (1).

Every source plane H whose projection to V has dimension two is the graph of a unique map $\varphi:U\to Q$. Choose $u_0=u+\varphi(u)$ and $u_1=v+\varphi(v)$. Let $\varphi_g$ denote its three Q components, with their actual source degrees. Then

$$
\boxed{
E_H^\perp=
\left\{(\lambda,\mu)\in A_U:
\varphi_g(u)\lambda+\varphi_g(v)\mu=0
\text{ for each Q slot }g\right\}.}
\tag{6}
$$

Each further equality is also literal in its appropriate exterior degree. This is the complete contribution of the mixed source components, rather than an image replacement or a tensor with independent target columns.

Put $a_H=\dim E_H^\perp$ and let $b_H$ be the dimension of the span of its two coordinate projections in J. Duality gives the exact formulas

$$
e(H)=2t-a_H,\qquad c(H)=t-b_H,
\qquad 2e(H)-c(H)=3t-2a_H+b_H.
\tag{7}
$$

If (1) is surjective then $A_U=0$ and all graph extensions over U have full evaluation. More generally (6), followed by (7), is the actual deficiency-stratum input needed for the existing plane incidence theorem. A nonzero $A_U$ by itself does not imply that any graph extension survives: the Q equations can remove it.

## Frozen continuation boundary

The companion [last-slot-pair-syzygy.md](last-slot-pair-syzygy.md) constructs planes with two individually full-evaluation sources but a positive joint deficiency for every injective base. Therefore no theorem asserting simultaneous two-copy surjectivity for every such plane can hold on a generic-base open.

The remaining possibility is surjectivity for a generic actual pair and base, or a sufficient codimension estimate for the loci in (6). Neither is proved in this batch. The forced coefficient reduction and the permissive dimension comparison do not settle it. The exact obligations remain the actual rank strata of (6), with the common base and all mixed source components retained.
