# Uniform Gram bound for the joint deleted map

Date: 2026-10-27. Author: Lacia research team.

Status: the scalar dimension inequality below is proved for every \(s\ge1\), with all source and coefficient quotients retained. The actual coupling normalization and the global joint-socle argument are separate. This note proves no tensor injection from dimensions alone. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Exact dimension

Set

\[
N=6s+4,\qquad m=3s+2,\qquad E^j=\Lambda^jV,
\qquad \dim V=N,\qquad D=L^s.
\]

The four source slots have dimensions \(u,v,v,w\), where

\[
u=\dim(E^{2s}/\mathbb CD)=\binom N{2s}-1,
\qquad
v=\binom N{2s-1},\qquad
w=\binom N{2s-2}.
\tag{1}
\]

The full actual coefficient quotient dimensions are

\[
\begin{aligned}
b&=\dim(E^{2s+1}/DE^1)=\binom N{2s+1}-N,\\
a&=\dim(E^{2s+2}/DE^2)=\binom N{2s+2}-\binom N2,\\
c&=\dim(E^{2s+3}/DE^3)=\binom N{2s+3}-\binom N3.
\end{aligned}
\tag{2}
\]

There are two separate coefficient slots of dimension \(a\). The symplectic Lefschetz injections on the indicated low source degrees justify the subtractions in (2). The target dimension is

\[
t=\dim P^{2s+3}_V
=\binom N{2s+3}-\binom N{2s+1}.
\tag{3}
\]

**Theorem.** All denominators in

\[
\theta_s=
\max\left\{\frac ub,\frac va,\frac wc\right\}
+\frac{u+2v+w}{t}
\tag{4}
\]

are positive, and

\[
\boxed{\qquad \theta_s<\frac{10}{11}<1
\qquad(s\ge1).\qquad}
\tag{5}
\]

In particular each coefficient ratio is less than \(1/2\), and the target ratio is also less than \(1/2\). Moreover \(\theta_s\to7/8\) as \(s\to\infty\).

## Target ratio

Put \(K=\binom N{2s}\) and \(P=u+2v+w\). Pascal's identity gives

\[
P=\binom{N+2}{2s}-1.
\]

The exact ratios to \(K\) are

\[
\frac{P+1}{K}
=\frac{(6s+6)(6s+5)}{(4s+6)(4s+5)},
\qquad
\frac tK=\frac{4s(6s+5)}{(2s+1)(2s+3)}.
\tag{6}
\]

Subtracting twice the first expression from the second yields the useful exact identity

\[
\boxed{\qquad
t-2P
=2+\frac{2(s-1)(6s+5)}{(2s+1)(4s+5)}K>0.
\qquad}
\tag{7}
\]

Thus \(P/t<1/2\) for every \(s\ge1\). The scalar subtraction in (1) supplies the strictly positive term \(2\), including when the other term vanishes.

For the sharper joint bound, (6) also gives

\[
\frac Pt
=F_s-\frac1t<F_s,
\qquad
F_s=\frac{3(s+1)(2s+1)}{4s(4s+5)}.
\tag{8}
\]

## Coefficient ratio

Binomial unimodality in the displayed range gives

\[
K\ge\binom N2,
\qquad
\binom N3\le\binom N{2s+1}.
\tag{9}
\]

Since \(N-1=3(2s+1)\), the first coefficient satisfies

\[
b-2u=\frac{2K}{2s+1}-N+2
\ge 2N+2>0.
\tag{10}
\]

A sharper convenient bound follows from \(N/K\le2/(N-1)\):

\[
\frac ub
<\frac{K}{b}
\le U_s,
\qquad U_s=\frac{6s+3}{12s+10}<\frac12.
\tag{11}
\]

For the two even-coefficient slots,

\[
\binom N{2s+2}
=\left(4+\frac{2}{2s+1}\right)K,
\qquad
v=\frac{2s}{4s+5}K<\frac K2.
\]

Equations (2), (9) imply \(a>3K\), so

\[
\frac va<\frac16.
\tag{12}
\]

Finally, (9) gives \(c\ge t>0\), and the exact quotient is

\[
\frac wc\le\frac wt
=\frac{4s^2-1}{4(4s+5)(6s+5)}<\frac1{24}.
\tag{13}
\]

Since \(U_s>1/6\), equations (11)--(13) prove

\[
\max\left\{\frac ub,\frac va,\frac wc\right\}<U_s.
\tag{14}
\]

They also establish positivity of the coefficient dimensions without discarding any of their quotient terms.

## Uniform margin

The remaining comparison is the exact factorization

\[
\boxed{\qquad
\frac{10}{11}-U_s-F_s
=\frac{(s-1)(72s^2+376s+330)}
{44s(4s+5)(12s+10)}\ge0.
\qquad}
\tag{15}
\]

Combining the strict bounds (8), (14) with (15) proves (5) for every \(s\ge1\). This is one symbolic inequality, with no exceptional exterior case or numerical rank input.

For the limiting value, consecutive binomial ratios give

\[
\frac vK\longrightarrow\frac12,\quad
\frac wK\longrightarrow\frac14,\quad
\frac bK\longrightarrow2,\quad
\frac aK\longrightarrow4,\quad
\frac cK\longrightarrow8,\quad
\frac tK\longrightarrow6.
\]

The fixed low-degree binomial subtractions in (2) are negligible relative to \(K\). Therefore the three coefficient ratios tend to \(1/2,1/8,1/32\), while the target ratio tends to \(3/8\), proving \(\theta_s\to7/8\).

The conclusion concerns exactly the full coefficient quotients (2). Replacing them by only their highest primitive summands changes the denominators and is not covered by this estimate. Applying (5) to the actual joint deleted tensor still requires its coefficient balancing and nonzero-coupling statement.
