# Rank of the actual decomposable coefficient pencil

Date: 2026-10-27. Author: Lacia.

## Status

This note proves a uniform rank bound for every actual coefficient quadric \(\Phi(u,v)\), using simultaneous highest-weight degeneration of its two source vectors. The bound comes from a nondegenerate coefficient block in the explicit highest cross pairing. It avoids estimating arbitrary quadrics in the entire invariant image.

As a consequence, the restriction of the secondary form to the bottom \(s\) primitive source blocks is generically nondegenerate whenever \(p\ge3s-1\), improving the earlier sufficient range \(p\ge14s+5\). Asymptotically, every tail fraction \(s/p\) bounded strictly below \(0.432175942\ldots\) is covered. The bottom block alone is generically nondegenerate for every \(p\ge2\), equivalently every odd \(q\ge9\).

The unit entry was reread in full. The proof is uniform and uses no finite exterior instance, representation enumeration, or numerical rank calculation. Full secondary nondegeneracy remains open.

## Actual coefficient pencil

Use the notation and the actual middle inverse of [secondary-primitive-tail-nondegeneracy.md](secondary-primitive-tail-nondegeneracy.md):

\[
q=2p+5,\qquad N=6p+12=2n,\qquad H=L^p,\qquad V=P_W^q.
\]

For \(1\le s\le p\), put

\[
S_s=\bigoplus_{j=1}^{s}P_W^{2j+1},
\qquad
\iota_j(u)=L^{p-j}u,
\qquad
\sigma_s=\dim S_s=\binom N{2s+1}-N.
\tag{1}
\]

The actual coefficient quadric associated to \(u,v\in S_s\) is

\[
\Phi(u,v)(\theta)
=b_\theta(\iota u,\iota v)
=\int_W(\theta\iota u)(L^p)^{-1}(\theta\iota v).
\tag{2}
\]

The rank of \(\Phi(u,v)\) below means its symmetric matrix rank as a quadratic form on the coefficient space \(V\). The map \(\Phi\) is equivariant for \(\operatorname{Sp}(W)\).

For an odd integer \(t\) with \(3\le t\le2p+1\), define

\[
\mathcal R_t
=\dim P_{\mathbb C^{N-2t}}^{q-t}
=\binom{N-2t}{q-t}-\binom{N-2t}{q-t-2}.
\tag{3}
\]

The symplectic space appearing here has half-dimension \(n-t\); the primitive degree \(q-t\) has Lefschetz length \(p+1\).

## Highest cross block

**Proposition.** Let \(u_r\in P_W^r\) and \(u_t\in P_W^t\) be highest vectors for the same symplectic Borel subgroup, where \(3\le r\le t\le2p+1\) are odd. Then

\[
\boxed{
\operatorname{rank}\Phi(u_r,u_r)=\mathcal R_r,
\qquad
\operatorname{rank}\Phi(u_r,u_t)\ge2\mathcal R_t
\quad(r<t).
}
\tag{4}
\]

We strengthen the scalar computation in the cited primitive-tail note to a pairing on an entire coefficient subspace. Retain its notation

\[
r=2a+1,\qquad t=r+2h,\qquad
W=F\oplus B\oplus U,
\]

where \(F\) consists of \(r\) symplectic pairs, \(B\) of \(2h\) pairs, and \(U\) of the remaining \(n-t\) pairs. Write

\[
f=x_1\cdots x_r,\quad y=y_1\cdots y_r,\quad
X=x_{r+1}\cdots x_t,\quad Y=y_{r+1}\cdots y_t,
\]

so \(u_r=f\) and \(u_t=fX\). Let

\[
E=P_U^{q-t},
\qquad
Q_U(\beta_1,\beta_2)=\int_U L_U^{p+1}\beta_1\beta_2.
\tag{5}
\]

The degree \(q-t\) is even, so \(Q_U\) is nondegenerate and symmetric. In particular, \(\dim E=\mathcal R_t\).

For \(\beta\in E\), define

\[
\alpha(\beta)=\sum_{j=0}^{h}c_jL_B^jL_U^{h-j}\beta,
\qquad
c_0=1,\qquad
c_{j+1}
=-\frac{(h-j)(p-h+j+2)}{(j+1)(2h-j)}c_j.
\tag{6}
\]

For \(h=0\), this means \(\alpha(\beta)=\beta\). The contraction calculation in the cited note shows that \(\alpha(\beta)\) is primitive of degree \(q-r\) on \(B\oplus U\). Define two linear embeddings into the actual primitive coefficient space:

\[
J_1(\beta)=y\alpha(\beta),\qquad
J_2(\beta)=yY\beta
\quad\in V.
\tag{7}
\]

The first map is injective because its \(L_B\)-degree-zero term is \(yL_U^h\beta\), and \(h\le p-1\) is below the Lefschetz length \(p+1\). The second map is visibly injective.

Let \(A_a\ne0\) be the inverse endpoint coefficient from equations (4)–(5) of the primitive-tail note, and put \(\kappa_B=\int_BXY\ne0\), with \(\kappa_B=1\) when \(h=0\). Its cross calculation is bilinear in the two inputs \(\beta_1,\beta_2\). It therefore gives

\[
\frac12\left[
\Phi(u_r,u_t)(J_1\beta_1+J_2\beta_2)
-\Phi(u_r,u_t)(J_1\beta_1)
-\Phi(u_r,u_t)(J_2\beta_2)
\right]
=\frac{\kappa_B A_a}{r!}\,
Q_U(\beta_1,\beta_2).
\tag{8}
\]

More explicitly, the two mixed products in the actual middle inverse each contribute \(\kappa_B A_a Q_U(\beta_1,\beta_2)/r!\), exactly as in equation (14) of the cited note. No Lefschetz power is cancelled outside that inverse.

If \(h>0\), both pure terms in (8) vanish. Indeed, the diagonal torus on the \(B\) pairs fixes \(J_1(E)\), gives \(J_2(E)\) the character of \(Y\), and gives \(u_t\) the opposite character of \(X\), while fixing \(u_r\). Weight balance rules out two \(J_1\) arguments or two \(J_2\) arguments in \(\Phi(u_r,u_t)\). The two coefficient subspaces have distinct torus characters and are disjoint. Thus its matrix on \(J_1(E)\oplus J_2(E)\) has zero diagonal blocks and a nondegenerate off-diagonal block proportional to \(Q_U\). Its rank is \(2\dim E\).

If \(h=0\), the two embeddings coincide. The same actual inverse calculation gives

\[
\Phi(u_r,u_r)(J_1\beta)
=\frac{A_a}{r!}Q_U(\beta,\beta),
\tag{9}
\]

which has rank \(\dim E\). This is also the rank on the full coefficient space. Indeed, \(u_r^2\) has weight \(+2\) on each of the \(r\) coordinates belonging to \(F\), whereas every coefficient exterior weight on each such coordinate lies in \(\{-1,0,1\}\). An invariant pairing can therefore be nonzero only when both coefficient arguments have weight \(-1\) on every \(F\) coordinate. The corresponding primitive coefficient subspace is exactly \(yP_U^{q-r}=J_1(E)\); all other coefficient weight spaces are radical. This proves (4), including the equality on the diagonal.

## Simultaneous source degeneration

**Theorem.** For nonzero \(u,v\in S_s\), let \(r_u,r_v\) be the largest primitive degrees in their respective nonzero components. Then

\[
\boxed{
\operatorname{rank}\Phi(u,v)
\ge \mathcal R_{\max(r_u,r_v)}.
}
\tag{10}
\]

When \(r_u\ne r_v\), the right side can be replaced by \(2\mathcal R_{\max(r_u,r_v)}\).

Choose one group translate for which the highest coordinates of both the \(P^{r_u}\) component of \(u\) and the \(P^{r_v}\) component of \(v\) are nonzero. Such a translate exists: each condition defines a nonempty Zariski-open subset of the connected group \(\operatorname{Sp}(W)\), by irreducibility of the corresponding primitive representation.

A regular dominant cocharacter with positive standard coordinates gives highest weight \(\omega_d\) a strictly increasing weight as the primitive degree \(d\) increases. Within \(P^d\), its highest-weight line has strictly larger cocharacter weight than all other weight spaces. Hence, after separate scalar normalizations, the same cocharacter degenerates the translated pair \((u,v)\) to nonzero highest vectors in \(P^{r_u}\) and \(P^{r_v}\).

Equivariance and bilinearity then degenerate \(\Phi(u,v)\), up to a scalar, to the nonzero highest cross quadric in (4). Matrix rank cannot increase in this limit. Equation (10), including its factor-two refinement, follows.

The numbers \(\mathcal R_t\) are nonincreasing as the odd degree \(t\) increases. To see this, split two symplectic pairs from a space of dimension \(N-2t\). Multiplication by their isotropic highest two-form embeds
\(P_{\mathbb C^{N-2t-4}}^{q-t-2}\) into
\(P_{\mathbb C^{N-2t}}^{q-t}\).
Thus every actual pencil member on \(S_s\) satisfies

\[
\boxed{
\operatorname{rank}\Phi(u,v)\ge\mathcal R_{2s+1}>0
\qquad(u,v\ne0).
}
\tag{11}
\]

The lower bound is attained by taking both sources to be the highest vector of \(P^{2s+1}\). Thus \(\mathcal R_{2s+1}\) is the exact minimum rank among all nonzero actual decomposable pencil members on \(S_s\).

In particular, the map \(v\mapsto\Phi(u,v)\) is injective for every fixed \(u\ne0\). This recovers the source-independence theorem while providing the stronger coefficient rank estimate needed below.

## Exact nondegeneracy criterion

**Theorem.** Put \(r=2s+1\). If

\[
\boxed{
\binom{N-2r}{q-r}-\binom{N-2r}{q-r-2}
>2\left(\binom Nr-N\right)-2,
}
\tag{12}
\]

then the actual secondary form restricted to \(S_s\) is generically nondegenerate for primitive coefficient \(\theta\in P_W^q\). The same conclusion holds for generic full coefficient \(\eta\) at \(H=L^p\).

For fixed \(u\ne0\), its radical equations are the \(\sigma_s\)-dimensional pencil
\(\Phi(u,S_s)\). Every nonzero member has rank at least \(\mathcal R_r\), by (11). Under (12), the complete-intersection lemma in [secondary-bottom-gram-nondegeneracy.md](secondary-bottom-gram-nondegeneracy.md) therefore gives

\[
\operatorname{codim}_V
\{\theta:b_\theta(\iota u,\iota S_s)=0\}
=\sigma_s.
\tag{13}
\]

The actual radical incidence in \(V\times\mathbb P(S_s)\) has dimension at most
\((\dim V-\sigma_s)+(\sigma_s-1)=\dim V-1\).
Its projection to \(V\) is closed and proper. This proves generic nondegeneracy for primitive coefficients. The same restricted determinant is a polynomial on the full coefficient space and already nonzero on this subfamily, so its nonvanishing also defines a nonempty open for full \(\eta\).

The equations in (13) are the full radical equations \(B_\theta u=0\). No argument replaces them by the single scalar equation \(b_\theta(u,v)=0\), and no derivative is declared zero merely because one source vector is radical.

## Uniform linear range

**Corollary.** For every \(s\ge1\) and \(p\ge3s-1\), the actual secondary form restricted to \(S_s\) is generically nondegenerate.

Write

\[
r=2s+1,\qquad M=N-2r,\qquad k=q-r.
\]

The primitive coefficient block has dimension

\[
\mathcal R_r
=\binom Mk
\frac{(M+1)(2p+4)}{(M-k+2)(M-k+1)}
>\frac34\binom Mk.
\tag{14}
\]

Indeed, \(k\le M/3\) is equivalent to \(r\ge3\), and
\(\binom M{k-2}/\binom Mk=k(k-1)/[(M-k+2)(M-k+1)]<(k/(M-k))^2\le1/4\).

The hypothesis \(p\ge3s-1\) gives \(M\ge7r-3\) and \(k\ge2r\). Also \(k\le M/2\), so binomial unimodality gives \(\binom Mk\ge\binom M{2r}\). The exact product ratio is

\[
\frac{\binom M{2r}}{\binom{M+2r}r}
=\prod_{j=1}^{r}
\frac{(M-2r+j)(M-r+j)}
{(r+j)(M+r+j)}
\ge\left(\frac{13}{9}\right)^r.
\tag{15}
\]

Each factor increases with \(M\): after setting \(z=M-2r+j\), the variable part is \(z(z+r)/(z+3r)\), which has positive derivative. At \(M=7r-3\), each factor is at least
\((5r-2)(6r-2)/[2r(9r-3)]\ge13/9\).
The last inequality follows by cross-multiplication: its numerator difference is \(12(3r-1)(r-3)\ge0\). This proves (15).

Combining (14)–(15) yields

\[
\mathcal R_r
>\frac34\left(\frac{13}{9}\right)^r\binom Nr
\ge\frac{2197}{972}\binom Nr
>2\sigma_s-2.
\tag{16}
\]

Criterion (12) proves the corollary.

## Bottom block

**Corollary.** For every \(p\ge2\), equivalently every odd \(q\ge9\), the entire bottom primitive block \(L^{p-1}P_W^3\) is generically nondegenerate.

This is the case \(s=1\) of the uniform range \(p\ge3s-1\). It improves the earlier sufficient range \(q\ge19\) in the bottom Gram note. The argument covers all \(p\ge2\) at once and does not use a finite-instance rank computation.

## Asymptotic fraction

The exact rank criterion gives a larger asymptotic range than the uniform corollary. Let

\[
h(x)=-x\log x-(1-x)\log(1-x),
\qquad
F(a)=(6-4a)h\!\left(\frac{2-2a}{6-4a}\right)-6h(a/3)
\quad(0\le a\le1),
\tag{17}
\]

with the continuous endpoint convention for entropy. There is a unique number \(a_*\in(0,1)\) satisfying

\[
\boxed{F(a_*)=0,\qquad a_*\approx0.432175942.}
\tag{18}
\]

Indeed, \(F(0)=6h(1/3)>0\), \(F(1)=-6h(1/3)<0\), and

\[
F'(a)
=2\log\!\left(
\frac{(2-2a)(4-2a)(2a)}
{(6-4a)^2(6-2a)}
\right)<0
\qquad(0<a<1).
\tag{19}
\]

The first two numerator factors have sum \(6-4a\), so their product divided by \((6-4a)^2\) is at most \(1/4\); the remaining ratio \(2a/(6-2a)\) is less than \(1/2\). This proves strict decrease and uniqueness. The decimal in (18) describes this single analytic constant, rather than a finite exterior instance.

**Corollary.** For each fixed \(0<a<a_*\), the actual secondary form is generically nondegenerate on every tail \(S_s\) with \(1\le s\le ap\), once \(p\) is sufficiently large depending on \(a\).

To prove this, set \(b=s/p\). The integer parameters in the exact criterion are

\[
N=6p+12,\qquad r=2bp+1,\qquad
M=(6-4b)p+10,\qquad k=(2-2b)p+4.
\]

The uniform entropy estimate \(\log\binom mk=mh(k/m)+O(\log(m+1))\), together with \(3/4<\mathcal R_r/\binom Mk<1\), gives

\[
\log\frac{\mathcal R_r}{\binom Nr}
=pF(b)+O(\log p).
\tag{20}
\]

The error is uniform for \(1\le s\le ap\). One may obtain the entropy estimate directly from Stirling bounds; shifting the binomial parameters by the fixed displayed constants changes their logarithms by only \(O(\log p)\), including when \(s\) stays bounded. Since \(F(b)\ge F(a)>0\), the ratio in (20) tends uniformly to infinity. It eventually exceeds \(2\), which implies (12).

For a sequence with \(s/p\to a>a_*\), equation (20) instead shows that \(\mathcal R_r/\sigma_s\) tends exponentially to zero. Thus the uniform minimum-rank criterion (12) eventually fails along that sequence. Because (11) is attained, this failure is a genuine limit of this particular sufficient criterion. It is not a claim that the corresponding secondary restriction is degenerate: the full system of radical equations can still have the required codimension without the uniform quadric-rank hypothesis.

## Scope

The structural estimate (10) records the largest active primitive degree of each source vector and applies before any restriction to a fixed tail. The sufficient range \(p\ge3s-1\) follows by using the worst such degree in \(S_s\), and the entropy corollary gives every asymptotic tail fraction strictly below \(a_*\).

The result proves nondegeneracy of the specified restriction. It does not exclude a radical involving higher primitive blocks. Eliminating the tail still leaves its actual Schur complement, whose coefficient relations must be retained. Full secondary minimality, zero leading \(H\)-Hilbert rank, and the original RC conclusion are not established here.
