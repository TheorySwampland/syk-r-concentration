# Dimension of the full forced normal target

Date: 2026-10-27. Author: Lacia research team. Status: exact dimension at the positive two-power specialization, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite physical instance, enumeration, or numerical rank calculation is used.

The full target of the actual forced normal map has asymptotically $9/2$ times the source dimension. Thus the shortage of the highest-singleton detector outputs is not a shortage in the complete target. This does not establish injectivity for one actual coefficient.

## Statement

Retain the notation of the [full primitive radical theorem](20261027-full-power-primitive-radical.md):

\[
q=2s+3,\quad s\ge2,\quad n=3s+3,\quad N=2n,
\quad D=L^s,\quad \alpha=A^{s+1},\quad
P=P_L^{2s+4}W,
\]

where $L=\sum_i e_if_i$ and $A=\sum_i\lambda_i e_if_i$ have positive pairwise distinct weights. Let

\[
S_\alpha=C_\alpha(\Lambda^{2s}W/\mathbb CD),
\qquad
\Pi:P\longrightarrow S_\alpha^{\perp_J},
\qquad
\mathcal E=A^s\Pi P.
\]

Every actual coefficient map

\[
Q_\beta=A^s\Pi C_\beta:
V=\Lambda^{2s-1}W\longrightarrow\mathcal E
\]

takes values in this fixed space. Its dimension is

\[
\boxed{
\dim\mathcal E
=\binom N{2s+2}-2\binom N{2s}
+\binom N{2s-2}-\binom N2+3.
}
\tag{1}
\]

In particular,

\[
\frac{\dim\mathcal E}{\dim V}\longrightarrow\frac92
\qquad(s\longrightarrow\infty).
\tag{2}
\]

Here $\mathcal E$ is the full target of the normal operator $A^s\Pi$. Equality between $\mathcal E$ and the span of the actual images $Q_\beta(V)$ is not needed or asserted.

## Boolean rank

Fix a singleton pattern of size $2a$, with $0\le a\le s$, and a singleton orientation. Put

\[
j=s-a,\qquad m=3s+3-2a=s+2j+3,
\qquad T_m=\mathbb C[z_1,\ldots,z_m]/(z_i^2).
\]

The primitive sector of $P$ is the Boolean primitive space of paired degree $j+2$. Its dimension is

\[
p_{m,j}=\binom m{j+2}-\binom m{j+1}.
\]

Let $r_{m,j}$ be the rank of $A^s$ on that primitive sector. Boolean top duality gives

\[
\dim\ker(A^s|P_{m,j+2})
=\dim(T_m/(L^s,A^s))_{s+j+1}.
\tag{3}
\]

Indeed, the annihilator of the primitive space in degree $s+j+1$ is $L^s(T_m)_{j+1}$. Both $L^s$ and $A^s$ are injective from degree $j+1$ to degree $s+j+1$, since the two degrees sum to $m-1$. If their image intersection has dimension $h$, duality gives $r_{m,j}=\binom m{j+1}-h$, whereas the quotient on the right of (3) has dimension $\binom m{j+2}-2\binom m{j+1}+h$.

We claim that

\[
\begin{aligned}
\dim(T_m/(L^s,A^s))_{s+j+1}
={}&\binom m{j+2}-2\binom m{j+1}+\binom mj\\
&+\mathbf1_{j=s-1}+(m-2)\mathbf1_{j=s}.
\end{aligned}
\tag{4}
\]

This follows from the same rational-normal-curve calculation used for the [unequal two-power kernel](20261025-two-power-primitive-kernel.md). Details of the changed parameters are included to fix the equal-power boundary terms.

Set $d=s+j+1$ and $M=m-1$. Apolarity identifies the quotient in (4) with degree-$d$ hypersurfaces in $\mathbb P^M$ at the $m$ coordinate points and $[L],[A]$, with multiplicities

\[
((d-1)^m,j+2,j+2).
\tag{5}
\]

These $M+3$ marked points lie on the rational normal curve parametrized by the coordinate polynomials $\prod_{r\ne i}(t-\lambda_r^{-1})$. Its curve multiplicity is $j+2$, and its exceeding number is zero. All multiplicities in (5) are at least $j+2$, because $s\ge2$.

For effectiveness, put $d'=m-d=j+2$ and let $A'$ have reciprocal coordinates. Project the rational normal curve through the coordinate points, $[L]$, and $[A']$ from the secant line joining its last two points. The image is a rational normal curve of degree $m-3=s+2j\ge2j+2$. Its standard Hankel determinant of size $d'$ is a nonzero degree-$d'$ polynomial with multiplicity at least $d'-1$ along the curve. Pull it back to a cone from that secant line. The resulting polynomial $F$ has multiplicity $d'$ at $L,A'$ and multiplicity at least $d'-1$ at each coordinate point. The coordinate multiplicities make $F$ squarefree. Therefore

\[
G(x)=\left(\prod_{i=1}^m x_i\right)
F(x_1^{-1},\ldots,x_m^{-1})
\]

is a nonzero degree-$d$ polynomial with all multiplicities in (5). Inversion preserves the multiplicities at $L,A$, and squarefreeness gives the required coordinate multiplicities.

The hypotheses of [Laface–Postinghel–Santana Sánchez, Theorem 2.1](https://arxiv.org/html/2205.04184#S2.Thmtheorem2.1) consequently hold. With $b$ coordinate points, $\epsilon,\delta\in\{0,1\}$ distinguished points, and secant index $t$, its summand is

\[
(-1)^{b+\epsilon+\delta}\binom mb
\binom{M+d-2b-s(\epsilon+\delta)-(s+1)t}{M}.
\tag{6}
\]

Every nonzero term satisfies $2b+s(\epsilon+\delta)+(s+1)t\le d$. Since $s\ge2$, this implies

\[
b+\epsilon+\delta+2t\le\frac{2d}{3}<M,
\]

so extending the summation introduces no forbidden nonzero term. Summing (6) gives the coefficient

\[
[x^d]\frac{(1+x)^m(1-x^s)^2}{1-x^{s+1}}.
\tag{7}
\]

Only $t=0,1$ contribute. Formula (7) is

\[
\binom m{j+2}-2\binom m{j+1}+\binom m{j-s+1}
+\binom mj-2\binom m{j-s},
\]

which is (4). Combining (3) and (4) yields

\[
\boxed{
r_{m,j}=\binom m{j+1}-\binom mj
-\mathbf1_{j=s-1}-(m-2)\mathbf1_{j=s}.
}
\tag{8}
\]

There are two remaining singleton sizes. For size $2s+2$, the primitive paired degree is one on $s+1$ neutral pairs; multiplication by $A^s$ has rank one because the weights are not all equal. For size $2s+4$, it has rank zero because there are only $s-1$ neutral pairs. Thus the binomial part of (8), with negative lower indices interpreted as zero, also gives these two ranks.

## Exterior reconstruction

Sum (8) over singleton patterns and orientations. The binomial terms reconstruct $\Lambda^{2s+2}W$ and $\Lambda^{2s}W$. The correction for $j=s-1$ has two singleton pairs and contributes $4\binom n2$. The correction for $j=s$ has no singleton and contributes $n-2$. Hence

\[
\boxed{
\operatorname{rank}(A^s|P)
=\binom N{2s+2}-\binom N{2s}-\binom N2+2.
}
\tag{9}
\]

The existing [two-power kernel formula](20261025-two-power-primitive-kernel.md#statement) gives

\[
\dim S_\alpha=\binom N{2s}-1-\binom N{2s-2}.
\tag{10}
\]

The [full primitive radical theorem](20261027-full-power-primitive-radical.md#full-primitive-radical) and positivity give

\[
\ker(A^s|P)\subset S_\alpha^{\perp_J},
\qquad P=S_\alpha\oplus S_\alpha^{\perp_J}.
\]

It follows that $A^s$ is injective on $S_\alpha$ and that its two displayed image summands intersect trivially. Subtracting (10) from (9) proves (1).

To obtain (2), divide (1) by $\binom N{2s-1}$. The three non-polynomial ratios tend respectively to $8,2,1/2$, and the polynomial correction tends to zero.

## Consequence for the detector

The [universal coefficient detector](20261027-full-power-primitive-radical.md#universal-actual-coefficient-detector) retains only output sectors with $2s+2$ singleton pairs. Their combined rank capacity is

\[
h_s=2^{2s+2}\binom{3s+3}{2s+2}.
\]

Stirling's formula gives

\[
\frac{h_s}{\dim V}
\sim8\sqrt2\left(\frac{16}{27}\right)^{s+1}.
\tag{11}
\]

Thus those outputs cannot by themselves make one coefficient map injective for all $s$, even though their collection over varying coefficients detects every fixed source. The lower singleton sectors supply the missing target capacity in (1). A proof of injectivity for one $Q_\beta$ must control how the same actual coefficient acts across these sectors; neither (1) nor the universal common-kernel theorem supplies that control.
