# Common cubic annihilator of a zero-product pair

Date: 2026-10-22. Author: Lacia research team. Status: uniform theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note bounds the full zero-product family killed by one common nonzero cubic coefficient. Degeneration reduces the coefficient to a decomposable cubic, while retaining all output components. The three leading minors and the remaining correction equation together give a positive dimension gap. It absorbs every moving cubic coefficient for all odd $q\ge7$.

## Statement

Let $q\ge5$ be odd and put

\[
n=3q+1,\qquad M=\binom nq,\qquad
p=q-1,\qquad m=n-3=3p+1,\qquad A=\binom mp.
\]

For $0\ne B\in\Lambda^3V$, where $\dim V=n$, define

\[
\mathcal A_q^{(3)}(B)
=\{(h,d)\in(\Lambda^qV)^2:Bh=Bd=hd=0\}.
\tag{1}
\]

**Theorem.** Every nonzero cubic coefficient satisfies

\[
\dim\mathcal A_q^{(3)}(B)\le M-g(p)A,
\tag{2}
\]

where

\[
g(p)=
\frac{(p+2)(33p^3+14p^2-38p-24)}
{2(p+1)(2p+3)(3p+2)(7p+8)}
>\frac15.
\tag{3}
\]

For every odd $q\ge7$,

\[
\dim\bigcup_{0\ne B\in\Lambda^3V}\mathcal A_q^{(3)}(B)<M-n.
\tag{4}
\]

No independence or factorlessness assumption on the outputs is needed. The fixed-coefficient estimate holds for all odd $q\ge5$; the moving-family comparison proved here is for odd $q\ge7$.

## Degeneration

Every nonzero cubic form has an orbit degeneration to a decomposable cubic. Choose a coordinate three-plane on which its volume coefficient is nonzero, fix that plane, and scale its complement to zero. The limit is a nonzero multiple of $x_1x_2x_3$.

The equations (1) define a closed output cone over $\mathbb P(\Lambda^3V)$. Its projectivization in the pair $(h,d)$ is proper over that coefficient space. Fiber dimension is upper semicontinuous, and changes of coordinates identify fibers along an orbit. Consequently,

\[
\dim\mathcal A_q^{(3)}(B)
\le\dim\mathcal A_q^{(3)}(x_1x_2x_3).
\tag{5}
\]

The outputs are allowed to vanish in this argument. Projective fiber dimension differs from affine cone dimension by one whenever the fiber is nonzero, and the zero-only case causes no exception.

## Carrier expansion

Write

\[
V=S\oplus W,\qquad S=\langle x_1,x_2,x_3\rangle,
\qquad \Omega=x_1x_2x_3,
\]

and choose the complementary two-forms

\[
\widehat x_1=x_2x_3,\qquad
\widehat x_2=-x_1x_3,\qquad
\widehat x_3=x_1x_2.
\]

Thus $x_i\widehat x_i=\Omega$. Multiplication by $\Omega$ kills exactly the positive-$S$-degree components. Hence $\Omega h=\Omega d=0$ gives the full normal form

\[
\begin{aligned}
h&=\sum_{i=1}^3x_iP_i+\sum_{i=1}^3\widehat x_iU_i+\Omega H,\\
d&=\sum_{i=1}^3x_iQ_i+\sum_{i=1}^3\widehat x_iV_i+\Omega D,
\end{aligned}
\tag{6}
\]

where

\[
\begin{gathered}
P_i,Q_i\in\Lambda^pW,\qquad
U_i,V_i\in\Lambda^{p-1}W,\\
H,D\in\Lambda^{p-2}W.
\end{gathered}
\]

The leading degree $p$ is even. The $S$-degree-two part of $hd=0$ is precisely

\[
P_iQ_j-P_jQ_i=0\qquad(1\le i<j\le3),
\tag{7}
\]

the three minors of the two-by-three leading matrix. Its $S$-degree-three part is

\[
\sum_{i=1}^3(P_iV_i-Q_iU_i)=0.
\tag{8}
\]

The sign in (8) comes from moving the odd coefficient $U_i$ past $x_i$. Larger $S$-degree products vanish, so (7) and (8) are the complete product equation. In particular $H,D$ are free.

Put

\[
b=\binom m{p-1},\qquad c=\binom m{p+1},\qquad
d_+=\binom m{p+2},\qquad d_-=\binom m{p-2}.
\tag{9}
\]

For the tuple $f=(P_1,P_2,P_3,Q_1,Q_2,Q_3)$, let $r(f)$ be the rank of the full horizontal multiplication map

\[
L_f:(\Lambda^{p-1}W)^6\longrightarrow\Lambda^{2p-1}W,
\qquad (z_i)\longmapsto\sum_{i=1}^6f_i z_i.
\tag{10}
\]

The six correction coefficients in (8) range independently, and their signs do not affect this rank. Thus the exact correction fiber dimension over $f$, including $H,D$, is

\[
6b-r(f)+2d_-.
\tag{11}
\]

## Leading minor

Let $\mathcal Y\subset(\Lambda^pW)^6$ be the leading zero locus (7). Then

\[
\boxed{\quad
\dim\mathcal Y\le D_{\mathrm{lead}}
=6A\frac{1+2A/c}{2+2A/c}
=\frac{3(4p+3)}{3p+2}A.
\quad}
\tag{12}
\]

To prove this, first polarize the three minors on the six-dimensional coordinate space $(P_1,P_2,P_3,Q_1,Q_2,Q_3)$. Each polar matrix has four nonzero entries, all of absolute value $1/2$. Different minors have disjoint matrix supports, and each coordinate appears in two minors. Hence their polar matrices $N_{12},N_{13},N_{23}$ satisfy

\[
\sum_{i<j}N_{ij}N_{ij}^*=\frac12 I_6,
\qquad
\bigl(\langle N_{ij},N_{kl}\rangle\bigr)=I_3.
\tag{13}
\]

The squared norm of this coefficient tensor is $3$. Tensor it with top wedge on $W$ in exterior degrees $(p,p,p+1)$. The resulting polar tensor has slot dimensions $6A,6A,3c$ and, after normalization, scalar Gram operators

\[
\frac{I}{6A},\qquad\frac{I}{6A},\qquad\frac{I}{3c}.
\tag{14}
\]

For the exterior factors, the scalar Gram statement follows from equal monomial slice counts and disjoint supports of different basis slices.

We use restriction projections on the three dual tensor slots. If a tensor vanishes on three chosen subspaces, their commuting orthogonal projections satisfy $P_1P_2P_3\tau=0$ and $P_1+P_2+P_3\le2I+P_1P_2P_3$. Taking the inner product with the normalized tensor bounds the sum of the three projected squared norms by $2$. Scalar Gram operators turn these norms into normalized subspace dimensions.

At a smooth rank-$\rho$ stratum $Y\subset\mathcal Y$ of the polar map, the actual tangent space is contained in its kernel, giving

\[
\dim Y\le6A-\rho.
\tag{15}
\]

Differentiating a local constant-rank kernel section also gives vanishing of the polar tensor on tangent, kernel, and left-kernel subspaces. The commuting orthogonal projection inequality, using (14), therefore yields

\[
\frac{\dim Y}{6A}
+\frac{6A-\rho}{6A}
+\frac{3c-\rho}{3c}\le2,
\]

or

\[
\dim Y\le\left(1+\frac{2A}{c}\right)\rho.
\tag{16}
\]

The smaller of the right sides of (15) and (16) is at most their common value at their intersection. This proves the first expression in (12); the identity $c/A=(2p+1)/(p+1)$ gives the second. Smooth constant-rank strata cover the reduced variety, so no reduced-equation or complete-intersection assumption is required.

## Correction rank

The full horizontal map (10) is represented, after top-wedge duality, by

\[
\tau((f_i),(z_i),w)=\sum_{i=1}^6\operatorname{top}(f_i z_i w),
\tag{17}
\]

with slot dimensions $6A,6b,d_+$. All three Gram operators are scalar, including the direct-sum indices. On a rank-$r$ coefficient stratum, constant-rank differentiation annihilates tangent, kernel, and left kernel, whose dimensions are respectively $\dim Y_r,6b-r,d_+-r$. The same projection inequality gives

\[
\frac{\dim Y_r}{6A}
+\frac{6b-r}{6b}
+\frac{d_+-r}{d_+}\le2.
\]

Therefore

\[
\boxed{\quad
\dim Y_r\le\Delta_6r,\qquad
\Delta_6=\frac Ab+\frac{6A}{d_+}
=\frac{(p+1)(7p+8)}{p(2p+1)}.
\quad}
\tag{18}
\]

This applies in particular to rank strata inside the leading minor variety. Combining (12), (18), and the exact fiber dimension (11), and using $\Delta_6>1$, gives

\[
\begin{aligned}
\dim\mathcal A_q^{(3)}(\Omega)
&\le6b+2d_-+
\max_r\bigl[\min(D_{\mathrm{lead}},\Delta_6r)-r\bigr]\\
&\le6b+2d_-+
\left(1-\frac1{\Delta_6}\right)D_{\mathrm{lead}}.
\end{aligned}
\tag{19}
\]

All six middle coefficients and both final coefficients are retained in this count. In particular it controls their full union over varying leading coefficients, rather than an individual translate.

## Uniform gap

Pascal's identity gives

\[
M=\binom{m+3}{p+1}=c+3A+3b+d_-.
\tag{20}
\]

Using (9), (12), and (18), subtraction of (19) from (20) simplifies exactly to $g(p)A$, with $g$ given in (3). For $t=p-4\ge0$,

\[
g(p)-\frac15
=
\frac{81t^4+1334t^3+7612t^2+16712t+9360}
{10(p+1)(2p+3)(3p+2)(7p+8)}>0.
\tag{21}
\]

This proves (2) for the decomposable coefficient; (5) proves it for every nonzero cubic.

For odd $q\ge7$, one has $p\ge6$ and $m\ge19$. Binomial monotonicity gives $A\ge\binom m5$, and

\[
\begin{aligned}
\frac{\binom m5}{\binom{m+3}{3}}
&=
\frac m{m+3}\frac{m-1}{m+2}\frac{m-2}{m+1}
\frac{(m-3)(m-4)}{20}\\
&\ge
\frac{19}{22}\frac{18}{21}\frac{17}{20}
\frac{16\cdot15}{20}
=\frac{2907}{385}>7.
\end{aligned}
\tag{22}
\]

Writing $n=m+3\ge22$, it follows that

\[
g(p)A>\frac A5>
\frac75\binom n3>
\binom n3+n-1.
\tag{23}
\]

The last inequality follows from $\frac25\binom n3>n-1$, equivalently $n(n-2)>15$.

The coefficient varies over $\mathbb P(\Lambda^3V)$, of dimension $\binom n3-1$. Adding this complete parameter cost to (2), and using (23), proves (4). No additional output-pencil basis parameter is required, because both outputs are annihilated by the same coefficient and the condition is invariant under all changes of their ordered basis.

## Scope

The theorem excludes the full moving common-cubic-annihilator zero-product family for every odd $q\ge7$. It concerns actual nonzero evaluated cubic coefficients and includes all spectator variables and residual translations. At $q=5$, the fixed-coefficient estimate (2) remains valid, but the moving comparison above is not claimed.

A relation annihilating only one output, or a space of genuinely independent cubic coefficient columns, is a different incidence. This note does not assert that every cubic-column presentation has a common annihilator. Evaluations where the relevant cubic coefficient vanishes, presentations using still lower input degrees, the full residual incidence bound, and the general RC assertion remain separate problems.
