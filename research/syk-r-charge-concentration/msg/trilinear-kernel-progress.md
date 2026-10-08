# Trilinear endpoint kernel

Date: 2026-10-06. Author: Lacia. Scope: odd $q\ge3$, $V=\mathbb C^{3q}$, $W=\Lambda^qV$. This is a structural investigation of the fixed alternating trilinear form $\omega(x,y,z)=[xyz]_{\mathrm{top}}$, not a new finite rank search. The current [kernel geometry](kernel-geometry-progress.md), [kernel-leaf test](kernel-leaf-regularity-test.md), [conormal progress](conormal-inequality-progress.md), and [conormal incidence](kernel-incidence.md) were read before making the statements below. No new RC parameter or generic regular-kernel theorem is proved.

## Outcome

The trilinear formulation supplies a useful organization of the endpoint problem, but its universal identities are already accounted for by the accepted commuting-operator reduction. General alternating three-forms can have arbitrarily large generic contraction kernels. More strongly, an accepted adjacent Laughlin construction gives, for every odd $q\ge3$, a lower-regular physical $B$ on $3q$ variables contained in a square-zero subspace $K\subseteq\operatorname{Ann}^q(B)$ of dimension $2q+2$. This $K$ is a proper subspace of the full annihilator and $B$ is not globally maximal rank. Any successful dimension argument must use those missing maximal-kernel hypotheses essentially.

There is a precise obstruction to extending the cubic $E_8$ explanation: for every odd $q\ge5$, the direct $\mathbb Z/3\mathbb Z$-graded candidate

$$
\mathfrak{sl}(V)\oplus\Lambda^qV\oplus\Lambda^{2q}V
$$

cannot be a Lie algebra with the standard degree-zero action and both natural nonzero same-degree exterior brackets. A three-monomial Jacobi identity fails, independently of normalization. This excludes that exact extension, not a larger graded or Kac–Moody construction.

The unresolved exterior-specific question remains whether generic maximal-rank kernel leaves avoid the lower-singular locus, or whether their dimension can be bounded directly. The known pointwise cubic failure of complete leaf regularity remains in force.

## Fixed tensor and established reduction

Fix a nonzero volume on $V$, put $M=\binom{3q}{q}$, and define

$$
A_B(x,y)=\omega(B,x,y),\qquad K_B=\ker A_B=\operatorname{Ann}^q(B).
$$

The tensor $\omega$ has zero radical: if $x\ne0$, choose a nonzero coefficient on a $q$-set and split its $2q$-element complement into two $q$-sets. Pairing with the corresponding two monomials gives a nonzero value of $\omega$.

Let $B$ lie in the globally maximal endpoint-rank open and write $K=K_B$, $k=\dim K$. The accepted [commuting-kernel source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md) proves the following facts for contractions of any fixed alternating three-form with zero radical, with literal exterior multiplication supplying the displayed interpretation here:

* $K^2=0$ in $\Lambda^{2q}V$.
* The quotient $U=W/K$ is symplectic under $A_B$.
* For $\alpha\in K$, the identity $B S_\alpha[x]=\alpha x$ defines an injective linear map $K\to\operatorname{End}(U)$; $S_B=1$ and the operators are symplectic self-adjoint and pairwise commuting.
* If $\lambda_j\in K^*$ are the distinct joint characters, normalized by $\lambda_j(B)=1$, then

$$
\operatorname{Pf}(A_\alpha|_U)/\operatorname{Pf}(A_B|_U)
=\prod_j\lambda_j(\alpha)^{m_j},\qquad
\dim K_\alpha=k+\dim\ker S_\alpha.
$$

Nilpotent parts need not vanish. The exponent $m_j$ is half the associated primary-space dimension; it is not automatically half the rank jump at a general point of $\lambda_j=0$.

For $\alpha\in K$ on the maximal-rank open, the inclusion $K\subseteq K_\alpha$ and equality of dimensions give $K_\alpha=K$. Thus the rational kernel map has the already known linear fibers, with a finite union of hyperplanes removed on each fiber. This observation is a restatement of the established reduction, not an additional constraint on $k$.

The desired numerical target in this investigation is $k\le q+1$, equivalently $h_B^q\le q$. Complete lower regularity of every nonzero member of $K$ is a different sufficient route through [the regular-kernel cone theorem](../work/regular-kernel-cone.md). Neither statement follows from the facts just listed.

## General three-form comparison

For an arbitrary $M$-dimensional coefficient space, a general alternating three-form has a contraction with the smallest kernel allowed by parity: dimension one for odd $M$ and dimension two for even $M$. This comparison is elementary. For a fixed $b\ne0$, write $W=\mathbb Cb\oplus U$ and choose

$$
\widetilde\omega=b^*\wedge\sigma+\tau,
\qquad \sigma\in\Lambda^2U^*,\quad\tau\in\Lambda^3U^*.
$$

Then $\iota_b\widetilde\omega=\sigma$, and a maximal-rank $\sigma$ gives the claimed nullity. Openness and the unavoidable radical vector $b$ give the generic statement. This varies $\widetilde\omega$ in the full space $\Lambda^3W^*$; the physical problem instead fixes the very special exterior tensor $\omega$ and varies $B\in W$. The accepted cubic value $M=84$, $k=4$, already disproves transfer of the generic-three-form conclusion to the fixed exterior tensor, whose parity-minimal nullity would be two.

A complementary example shows how little a universal upper bound can say. Let

$$
W=\bigoplus_{i=1}^s U_i,\qquad \dim U_i=3,
\qquad \widetilde\omega=\sum_{i=1}^s\operatorname{vol}_{U_i}.
$$

This three-form has zero radical. For $b=(b_1,\ldots,b_s)$ with every $b_i\ne0$, contraction is block diagonal of rank $2s$, and

$$
K_b=\bigoplus_{i=1}^s\mathbb Cb_i,
\qquad \dim K_b=s,\qquad
\widetilde\omega(K_b,K_b,W)=0.
$$

Thus a zero-radical three-form can have arbitrarily large generic square-zero contraction kernels. This is an abstract three-form example, not an exterior counterexample or a substitute for the lower-degree maps in the physical problem.

## Large exterior square-zero subspace

There is an actual uniform exterior obstruction to using only the two hypotheses $K^2=0$ and “$K$ contains a lower-regular $B$.” The [square-zero companion](square-zero-structure.md) derives an exponential-dimensional construction from reviewed upstream Laughlin inputs. The smaller pencil below is enough to disprove the linear bound and does not need the external square-power theorem.

Let $E=\mathbb C[z]_{\le3q-3}$, so $\dim E=3q-2$, and take the accepted adjacent Laughlin form $D\in\Lambda^qE$. Its multiplication map in degree $q-1$ is an isomorphism. The accepted polynomial-plane cycle theorem gives

$$
\alpha_f=f^2\wedge zf^2\wedge\cdots\wedge z^{q-1}f^2
\in\operatorname{Ann}^q_E(D)
\qquad(\deg f\le q-1).
$$

Put

$$
P=\operatorname{span}\{\alpha_{s+tz}:(s,t)\in\mathbb C^2\}.
$$

Every vector in $P$ is supported on the $(q+2)$-dimensional one-particle space $\mathbb C[z]_{\le q+1}$. Since $q+2<2q$, it follows that $P^2=0$. Moreover,

$$
\dim P=2q+1.
$$

For this last equality, the alternating-polynomial expression for $\alpha_{s+tz}$ is

$$
\Delta_q(x_1,\ldots,x_q)\prod_{i=1}^q(s+tx_i)^2.
$$

The coefficients of $s^{2q-j}t^j$, $0\le j\le2q$, are nonzero alternating polynomials of distinct total degrees, hence linearly independent. These coefficients span the same space as the values of the homogeneous vector-valued polynomial, proving the dimension.

The adjacent isomorphism forces $D$ to have full one-particle support in $E$: otherwise restricting to a hyperplane would inject $\Lambda^{q-1}\mathbb C^{3q-3}$ into the smaller space $\Lambda^{2q-1}\mathbb C^{3q-3}$. Consequently $D\notin P$. Extend $E$ by two spectators to $V$, set $B=D$, and define

$$
K=\mathbb CB\oplus P\subseteq\operatorname{Ann}^q_V(B).
$$

The lower injection survives the two spectators by their exterior-degree decomposition; injectivity in all smaller old degrees follows from the degree-$(q-1)$ injection. Thus

$$
B:\Lambda^{q-1}V\hookrightarrow\Lambda^{2q-1}V,
\qquad K^2=0,
\qquad \dim K=2q+2>q+1.
$$

This does not contradict a bound for a full globally maximal-rank annihilator. Indeed, $\alpha_1$ and $\alpha_{z^{q-1}}$ are both in the full annihilator of $B$, while their underlying monomial index ranges $[0,q-1]$ and $[2q-2,3q-3]$ are disjoint. Their product is nonzero. Hence the full annihilator is not square-zero, and the established maximal-rank theorem proves that $B$ is not globally maximal rank. This distinction is essential: the example excludes a weakened classification premise, while leaving the actual maximal-kernel question open. Requiring $K$ to be inclusion-maximal among square-zero subspaces does not repair the weakened premise: extend this $K$ to such a subspace in the finite-dimensional exterior power, retaining $B$ and at least its original dimension.

## Direct graded Lie obstruction

The cubic comparison is genuine: Borovoi, de Graaf, and Lê construct the $E_8$ grading with degree-zero algebra $\mathfrak{sl}_9$ and degree-one representation $\Lambda^3\mathbb C^9$ in Section 4 of [Classification of real trivectors in dimension nine](https://arxiv.org/abs/2108.00790). The following elementary argument isolates a failure of its direct higher-degree analogue.

Suppose $q\ge5$ is odd and a $\mathbb Z/3\mathbb Z$-graded Lie algebra has underlying graded vector space

$$
\mathfrak g_0=\mathfrak{sl}(V),\qquad
\mathfrak g_1=\Lambda^qV,\qquad
\mathfrak g_2=\Lambda^{2q}V,
$$

with the standard action of $\mathfrak g_0$. Assume the maps $[\mathfrak g_1,\mathfrak g_1]\to\mathfrak g_2$ and $[\mathfrak g_2,\mathfrak g_2]\to\mathfrak g_1$ are nonzero scalar multiples of wedge and dual wedge respectively. The latter uses volume to identify $\Lambda^{2q}V\simeq\Lambda^qV^*$ and $\Lambda^{2q}V^*\simeq\Lambda^qV$. Allow any equivariant mixed bracket into $\mathfrak{sl}(V)$.

Partition a basis index set into three disjoint $q$-sets $A,B,C$. Choose a $q$-set $D\subset A\cup B$ with

$$
2\le a:=|D\cap A|\le q-2.
$$

Put $x=e_A$, $z=e_B$, and $y=e_{V\setminus D}\in\mathfrak g_2$. On the diagonal torus of $\mathrm{SL}(V)$, the weight of a mixed bracket $[x,y]$ is

$$
\varepsilon_A-\varepsilon_D.
$$

It has $q-a\ge2$ positive and $q-a\ge2$ negative coordinates. Similarly, $[z,y]$ has $a\ge2$ positive and negative coordinates. Neither is zero nor a root $\varepsilon_i-\varepsilon_j$ of $\mathfrak{sl}(V)$. Both mixed brackets consequently vanish. Equality of torus characters cannot hide a determinant twist here: the displayed weights and the weights of $\mathfrak{sl}(V)$ all have coordinate sum zero, so equality modulo the all-ones vector is actual equality.

On the other hand, $[x,z]$ is a nonzero multiple of $e_{A\cup B}$. Under the dual-volume identification, it is supported on $C$, while $y$ is supported on $D$. Since $C\cap D=\varnothing$, dual wedge is nonzero, so

$$
[[x,z],y]\ne0,
\qquad [[z,y],x]=[[y,x],z]=0.
$$

This contradicts Jacobi. Signs and the two nonzero scalar normalizations cannot change a sum with exactly one nonzero term.

At $q=3$ no integer $a$ satisfies the displayed inequalities, so this obstruction does not contradict $E_8$. It also does not exclude a graded algebra with additional representations in degree zero or either other grade, a different same-grade bracket, or a construction whose further degrees absorb these Jacobi terms. Such an enlargement would need a separate mechanism connecting its structure to the original contraction kernel.

## Constant-rank boundary

The quotient family on $U$ cannot have constant maximal rank on the whole projectivization of any linear subspace $E\subseteq K$ containing $B$ with $\dim E\ge2$. Its Pfaffian is a positive-degree homogeneous polynomial, nonzero at $B$, so it vanishes somewhere on $\mathbb P(E)$ over $\mathbb C$. More precisely, the established factorization makes this degeneracy set a union of hyperplanes. The quotient rank is positive because the original exterior three-form has zero radical.

Accordingly, results for projective linear spaces consisting entirely of matrices of one nonzero rank cannot be applied directly to $\mathbb P(K)$ or to such an $E$. Removing the degeneracy divisor gives a constant-rank open set, but does not give the complete projective family required in those results. Endpoint rank degeneration on the leaf is compatible with lower-degree injectivity; the two notions must not be conflated.

## Source-based geometric comparison

The [literature companion](trilinear-literature.md) records five primary sources, their exact hypotheses, and a separate scope check. Gow's maximal-rank theorem for spaces of bilinear forms supplies external provenance for the already accepted square-zero kernel calculation. The two applicable numerical consequences are

$$
k\le\binom r2,\qquad
\operatorname{codim}_{\mathbb P(W)}D_{\mathrm{rank}}\le2k+1,
$$

where $r=M-k$ and the second assertion assumes a nonempty endpoint rank-drop locus. The first follows from Draisma–Shaw's theorem on 2-singular spaces and is weaker than the elementary exterior-shadow bound $r\ge\binom{2q}{q}$. The second follows by restricting to a general projective linear space avoiding the rank-drop locus and applying Graham's constant-rank bound. It is an upper codimension bound, whereas the lower-bad incidence argument needs a lower bound. These source applications do not estimate $k$ by a function linear in $q$.

There is also a precise formulation of the linear-congruence issue. Let

$$
X_\omega=\{\ell\in\operatorname{Gr}(2,W):\omega(\Lambda^2\ell,W)=0\}.
$$

For $k\ge2$, singular lines through a regular point $[B]$ are parametrized by $\mathbb P(K_B/\mathbb CB)$ of dimension $k-2$. Counting the incidence with regular points, whose fibers over lines are open subsets of $\mathbb P^1$, gives

$$
\dim X_\omega^{\mathrm{reg}}=M+k-4.
$$

Thus the desired bound $k\le q+1$ is equivalent, when $k\ge2$, to $\dim X_\omega^{\mathrm{reg}}\le M+q-3$. No estimate of that strength is supplied here. De Poi–Faenzi–Mezzetti–Ranestad obtain expected dimension $M-2$ for a general three-form; their genericity hypothesis cannot be transferred to this fixed tensor. Already at the cubic exterior endpoint, the regular-line locus has dimension $84$, whereas the expected congruence dimension is $82$.

Finally, when $k\ge3$, a three-dimensional $E\subseteq K$ containing $B$ cannot yield a trisymplectic structure on $U$ in the sense of Jardim–Verbitsky: its degeneracy set is a union of lines in $\mathbb P(E)$ by the existing Pfaffian factorization, whereas the cited definition requires containment in a smooth conic. This is a terminology and applicability obstruction, not a bound on the physical kernel.

## Remaining exterior question

The all-locus implication

$$
B\text{ has maximal endpoint rank and is lower regular}
\quad\Longrightarrow\quad
\text{every nonzero }\alpha\in K_B\text{ is lower regular}
$$

is already false for actual cubics, by [the kernel-leaf counterexample](kernel-leaf-regularity-test.md). A generic statement for higher odd $q$ remains open. The present three-form formulation does not repair that quantifier gap.

The retained sufficient incidence estimate is the one in [the conormal note](kernel-incidence.md): at a general point of every lower-bad stratum reachable from a globally maximal-rank, lower-regular $B$, put $L=\operatorname{Ann}^q(\alpha)$, $R=\operatorname{Ann}^{q-1}(\alpha)$, $T=\operatorname{Ann}^{q+1}(\alpha)$, and seek

$$
\dim(L^2+RT)\ge\dim L.
$$

The current [conormal examples](conormal-inequality-progress.md) show why both reachability hypotheses matter. No theorem about arbitrary alternating three-forms establishes this inequality: the spaces $R$ and $T$ are additional graded exterior data. Likewise, a direct bound on $k$ must use more than the universal square-zero and commuting-operator identities. The Jacobi obstruction above makes the simplest cubic Lie extension unavailable, but does not decide either remaining exterior target.

## Review status

The earlier kernel, conormal, and adjacent Laughlin statements are cited as accepted inputs rather than re-audited. The new graded Jacobi argument passed a separate [elementary check](graded-jacobi-check.md). The [literature companion](trilinear-literature.md) received an independent scope check, including its geometric deductions. The [square-zero companion](square-zero-structure.md) records the uniform construction and its exact upstream input inventory. These component checks do not constitute an uninvolved whole-source review of this assembled note. No claim of literature novelty is made.
