# Gaudin transport and the rank of a quotient power

Date: 2026-10-23. Author: Lacia research team. The unit entry was reread in full. The result is not independently reviewed.

## Status

The rank of every multiplication map by a power of a pencil member on the Boolean quotient below is constant on the entire configuration space of pairwise distinct complex parameters. An explicit formula determines this rank for powers at least two. In particular, for every such parameter configuration and every nonzero source space,

\[
M^s:B_j\longrightarrow B_{j+s}
\quad\text{is injective if and only if}\quad
3j+2s\leq\ell,
\qquad s\geq2.
\]

The transport argument is elementary. The dimension formula uses the theorem of Laface, Postinghel, and Santana Sánchez on fat points on a rational normal curve, with its effectiveness and non-redundancy hypotheses verified explicitly. This result concerns powers on a quotient by one pencil member; it does not by itself prove the corresponding assertion for every binary form acting on the original Boolean algebra, or settle the R-charge concentration problem.

## Setup

Work over \(\mathbb C\). Let

\[
T=\mathbb C[z_1,\ldots,z_\ell]/(z_1^2,\ldots,z_\ell^2),
\qquad
L_0=\sum_{i=1}^{\ell}z_i,
\qquad
B=T/(L_0),
\qquad
M=\sum_{i=1}^{\ell}\lambda_i z_i,
\]

where the \(\lambda_i\) are pairwise distinct. Write \(h=\lfloor\ell/2\rfloor\). The ordinary Boolean Lefschetz decomposition gives

\[
\dim B_r=b_r:=\binom{\ell}{r}-\binom{\ell}{r-1}
\quad(0\leq r\leq h),
\qquad B_r=0\quad(r>h).
\]

We set \(b_r=0\) for \(r<0\); every nonnegative index used in the rank formula below is at most \(h\). The Lefschetz statement follows, for example, by using multiplication by \(L_0\), Boolean contraction \(\sum_i\partial_i\), and their commutator \(\ell-2\deg\) as the standard \(\mathfrak{sl}_2\) action on \((\mathbb C^2)^{\otimes\ell}\).

For \(i\neq k\), let \(\sigma_{ik}\) permute the two variables. Set

\[
H_i=\sum_{k\neq i}\frac{\sigma_{ik}}{\lambda_i-\lambda_k}.
\]

Each \(H_i\) preserves degree and commutes with multiplication by \(L_0\), so it induces an operator on every \(B_r\).

## Commutator

Let \(N_i\) be the Boolean number operator: \(N_i z_S=z_S\) if \(i\in S\), and \(N_i z_S=0\) otherwise. On \(T_j\), the exact identity is

\[
[H_i,M]=L_0(1-2N_i)-(\ell-2j)z_i.
\tag{1}
\]

Indeed,

\[
[H_i,M]=\sum_{k\neq i}(z_k-z_i)\sigma_{ik}.
\]

Applied to a squarefree monomial \(z_S\), with \(|S|=j\), this gives \(-L_0z_S\) when \(i\in S\), and \(L_0z_S-(\ell-2j)z_i z_S\) when \(i\notin S\). Thus (1) descends to

\[
[H_i,M]\big|_{B_j}=-(\ell-2j)z_i.
\tag{2}
\]

For every integer \(s\geq1\), expand the commutator of a power and use (2) in its successive input degrees. This yields

\[
\begin{aligned}
[H_i,M^s]\big|_{B_j}
&=-\sum_{r=0}^{s-1}(\ell-2j-2r)z_iM^{s-1}\\
&=-s(\ell-2j-s+1)z_iM^{s-1}.
\end{aligned}
\tag{3}
\]

Here the commutator means the difference between the action of \(H_i\) on the target and on the source.

## Rank transport

Fix \(j\geq0\) and \(s\geq1\), and denote the matrix of \(M^s:B_j\to B_{j+s}\) by \(A(\lambda)\). Put

\[
c=\ell-2j-s+1.
\]

Differentiation of the multiplication operator gives

\[
\partial_{\lambda_i}A=sz_iM^{s-1}
=-\frac1c\left(H_i^{(j+s)}A-AH_i^{(j)}\right),
\qquad c\neq0.
\tag{4}
\]

Along a piecewise smooth path \(\lambda(t)\) through pairwise distinct configurations, set

\[
K_r(t)=\sum_i\dot\lambda_i(t)H_i^{(r)}(\lambda(t)).
\]

Solve the two invertible linear transport equations

\[
G_r'=-c^{-1}K_rG_r,
\qquad G_r(0)=1,
\qquad r=j,j+s.
\]

Equation (4) and uniqueness for linear ordinary differential equations imply

\[
A(\lambda(t))=G_{j+s}(t)A(\lambda(0))G_j(t)^{-1}.
\tag{5}
\]

Consequently the rank is constant along the path. The complex ordered configuration space is path connected, so the rank is constant for all pairwise distinct \(\lambda_i\). Flatness of the transport connection is not needed for this conclusion.

If \(c=0\), then

\[
j+s=\frac{\ell+s+1}{2}>\frac\ell2,
\]

so the target is zero. Thus there is no exceptional nonzero target at the apparent denominator in (4).

**Rank uniformity.** For every \(j\geq0\) and \(s\geq1\), the rank of \(M^s:B_j\to B_{j+s}\) equals its generic rank at every configuration of pairwise distinct complex parameters.

## Exact dimension

Assume now that

\[
s\geq2,
\qquad k=j+s\leq h,
\qquad c=\ell-2j-s+1=\ell-2k+s+1.
\tag{6}
\]

In particular \(c\geq s+1\geq3\). Then

\[
\boxed{\displaystyle
\dim\ker(M^s:B_j\longrightarrow B_k)
=\sum_{t\geq1}\left(b_{k-tc}-b_{j-tc}\right).
}
\tag{7}
\]

The sum is finite because all negative subscripts contribute zero. Equivalently,

\[
\dim(B/(M^s))_k
=\sum_{t\geq0}\left(b_{k-tc}-b_{j-tc}\right).
\tag{8}
\]

### Curve realization

Let \(V=\mathbb C^\ell/\mathbb C(1,\ldots,1)\), and let \(v_i\in V\) be the images of the standard coordinate vectors. They satisfy \(\sum_i v_i=0\). Eliminating \(L_0\) identifies

\[
B/(M^s)=\operatorname{Sym}(V)/(v_1^2,\ldots,v_\ell^2,v_*^s),
\qquad v_*=\sum_i\lambda_i v_i.
\]

These \(\ell+1\) projective points lie on a rational normal curve in \(\mathbb P(V)=\mathbb P^{\ell-2}\). An explicit parametrization is

\[
P(t)=\prod_{i=1}^{\ell}(t-\lambda_i),
\qquad
C(t)=\sum_i\frac{P(t)}{t-\lambda_i}v_i.
\tag{9}
\]

The coefficient of \(t^{\ell-1}\) cancels, while the coefficient of \(t^{\ell-2}\) is \(v_*\). Moreover,

\[
C(\lambda_i)=P'(\lambda_i)v_i.
\]

In the basis \(v_1,\ldots,v_{\ell-1}\), the coordinates of \(C(t)\) are nonzero constants times

\[
\frac{P(t)}{(t-\lambda_i)(t-\lambda_\ell)},
\qquad 1\leq i\leq\ell-1.
\]

Evaluation at \(\lambda_1,\ldots,\lambda_{\ell-1}\) proves that these form a basis of the polynomials of degree at most \(\ell-2\). Thus (9) is a rational normal curve, and \([v_*]\) is its point at infinity.

### Fat point application

Set \(N=\ell-2\). Apolarity identifies the degree \(k\) dual of the quotient in (8) with degree \(k\) forms on \(\mathbb P^N\) having multiplicities

\[
(m_1,\ldots,m_{\ell+1})
=\bigl((k-1)^\ell,j+1\bigr)
\tag{10}
\]

at the points of (9). To see the correspondence directly, move a linear form \(v\) to the first coordinate: annihilation by the differential operator \(v^a\) means that no degree \(k\) monomial has first-coordinate exponent at least \(a\), which is precisely vanishing of order \(k-a+1\) at \([v]\).

The rational normal curve theorem used here is [Laface–Postinghel–Santana Sánchez, Theorem 2.1](https://arxiv.org/html/2205.04184#S2.Thmtheorem2.1). For \(N+3\) points, an effective system with \(m_i\geq\sum_a m_a-Nk\) has dimension

\[
\sum_{t=0}^{\lfloor N/2\rfloor}
\ \sum_{\substack{I\subseteq\{1,\ldots,N+3\}\\|I|\leq N-2t}}
(-1)^{|I|}
\binom{N+\sum_{i\in I}m_i+t\sum_a m_a-tNk-tk-|I|k+k-|I|-2t}{N}.
\tag{11}
\]

The specialization follows from their definitions (1.2), (1.3), (1.4), and (2.2): the exceeding number is zero and their recursive function reduces to \(F_t(a,N+3,0,N)=\binom aN\). Binomial coefficients with upper entry below \(N\) are zero. The same specialization appears in [Boij–Lundqvist, Theorem 2.1](https://arxiv.org/html/2608.22823v1#S2.Thmtheorem2.1).

Both hypotheses hold for (10). First,

\[
\sum_a m_a-Nk=3j+2s-\ell+1,
\qquad
\min_a m_a=j+1,
\]

and their difference is \(\ell-2k\geq0\). Second, the system is effective: choose standard rational normal curve coordinates \(x_0,\ldots,x_N\). Since \(N\geq2k-2\), the nonzero Hankel determinant

\[
\det(x_{a+b})_{0\leq a,b\leq k-1}
\tag{12}
\]

has degree \(k\) and multiplicity at least \(k-1\) at every point of the curve. Indeed, the Hankel matrix has rank at most one there, so every term of order less than \(k-1\) in its determinant expansion vanishes. It therefore meets all multiplicities in (10), because \(j+1\leq k-1\). Its nonvanishing follows, for instance, from the unique antidiagonal term after specializing \(x_{k-1}=1\) and all other \(x_a=0\).

### Summation

Let \(a\) be the number of square-generator points in \(I\), and let \(\epsilon\in\{0,1\}\) indicate whether \(I\) contains the last point. Substituting (10) into the upper entry of (11) gives

\[
N+k-tc-2a-s\epsilon.
\]

The bounds on \(I\) and \(t\) can be removed without changing the sum. A nonzero binomial coefficient requires

\[
2a+s\epsilon+tc\leq k.
\]

Since \(s\geq2\), \(c\geq3\), and \(\ell\geq2k\geq4\), this implies

\[
a+\epsilon+2t
\leq\frac23(2a+s\epsilon+tc)
\leq\frac{2k}{3}
\leq\frac\ell3
\leq\ell-2=N.
\]

Now use the formal power series identity

\[
\begin{aligned}
\sum_{a\geq0}(-1)^a\binom\ell a\binom{N+d-2a}{N}
&=[x^d]\frac{(1-x^2)^\ell}{(1-x)^{N+1}}\\
&=[x^d](1-x)(1+x)^\ell\\
&=b_d.
\end{aligned}
\]

Summing over \(\epsilon\) proves (8). The exact sequence for multiplication by \(M^s\) then gives

\[
\dim\ker M^s=b_j-b_k+\dim(B/(M^s))_k,
\]

which is (7).

## Sharp injection range

For \(s\geq2\), if \(3j+2s\leq\ell\), then \(k\leq h\) and

\[
k-c=3j+2s-\ell-1<0.
\]

Every term in (7) vanishes, proving injection.

Suppose \(2s\leq\ell\), and set

\[
j_0=\left\lfloor\frac{\ell-2s}{3}\right\rfloor+1.
\tag{13}
\]

This is the first degree violating the injection inequality. If \(j_0+s>h\), its target is zero and its source is nonzero. Otherwise, at this degree put

\[
d=3j_0+2s-\ell-1\in\{0,1,2\}.
\]

Because \(c\geq s+1\geq3\), only \(t=1\) contributes to (7), giving

\[
\dim\ker(M^s:B_{j_0}\to B_{j_0+s})=b_d-b_{d-s}>0.
\tag{14}
\]

To propagate failure to every larger nonzero source degree, it remains to exclude a socle of \(B\) below degree \(h\). The next elementary argument supplies this step.

### Level property

Under coefficient pairing, the dual of \(B_r\) is the space \(\mathcal H_r\) of squarefree homogeneous polynomials \(F(x_1,\ldots,x_\ell)\) satisfying

\[
\left(\sum_i\partial_{x_i}\right)F=0.
\]

It has dimension \(b_r\). Products of \(r\) differences using disjoint pairs of indices span \(\mathcal H_r\). Here is a basis argument: for every subset \(S=\{s_1<\cdots<s_r\}\) with \(s_a\geq2a\), greedily choose distinct \(t_a<s_a\) outside \(S\), and form

\[
F_S=\prod_{a=1}^r(x_{s_a}-x_{t_a}).
\]

Each \(F_S\) is harmonic and squarefree. With the variables ordered by their indices, its leading monomial is \(x_S\), so these polynomials are independent. The reflection principle counts the indexing subsets as \(\binom\ell r-\binom\ell{r-1}=b_r\), proving that they form a basis.

Any such product of \(r<h\) differences can be extended to a product of \(h\) differences by pairing unused indices. Differentiating once in one variable from each new pair recovers the original product. Thus every \(\mathcal H_r\) is spanned by derivatives of \(\mathcal H_h\). Dualizing, \(B\) has no socle below degree \(h\).

The annihilator \(\operatorname{ann}_B(M^s)\) is a homogeneous ideal. A nonzero element in this ideal in a degree below \(h\) has some nonzero product by a degree-one generator, and that product is again in the ideal. Therefore the kernel at (13) forces a nonzero kernel in every degree through \(h\). If \(2s>\ell\), every map already has zero target.

Combining these cases proves the sharp statement

\[
\boxed{\displaystyle
M^s:B_j\longrightarrow B_{j+s}\text{ is injective}
\iff 3j+2s\leq\ell,
\quad s\geq2,\quad 0\leq j\leq\lfloor\ell/2\rfloor.
}
\tag{15}
\]

## Ambient limitation

At the requested ambient boundary $\ell=2j+s+1$, one has $B_{j+s}=0$ for every $s\ge2$. Thus the quotient map in the theorem is zero at that boundary and cannot serve directly as an injective test for $f(L_0,M):T_j\to T_{j+s}$.

The full commutator also identifies the terms that a transfer must retain. Put $h_i=1-2N_i$. For an arbitrary homogeneous binary form $f$ evaluated at $(L_0,M)$, summing (1) through its monomials gives the exact identity on $T_j$

\[
[H_i,f(L_0,M)]
=-(\ell-2j)z_i f_Y
+z_i(M-\lambda_iL_0)f_{YY}
+L_0 f_Yh_i.
\tag{16}
\]

Here $h_i$ acts on the source before multiplication by $f_Y$. The derivative of the ambient multiplier is $\partial_{\lambda_i}f(L_0,M)=z_i f_Y$. For a pure power modulo $L_0$, (16) reduces to the scalar transport equation already proved. For a general ambient binary form, the other terms remain and have not been absorbed into a source and target transport equation.

## Scope

The commutator and rank uniformity apply to every positive power, including \(s=1\). Formula (7) and the sharp criterion (15) were proved here for \(s\geq2\). All conclusions hold at every pairwise distinct complex configuration. No finite parameter instances, matrix rank computations, or numerical witnesses enter the argument.

For the broader pencil problem, the quotient \(B\) and its annihilator are essential: a general binary form \(f(L_0,M)\) on \(T\) is a different multiplication map. The rank theorem above identifies a complete family that Gaudin transport controls, together with the exact point at which quotient-power injection fails.
