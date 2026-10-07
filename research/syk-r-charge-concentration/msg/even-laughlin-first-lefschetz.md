# Even Laughlin Lefschetz map

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism`. Status: analytic contributor lemma. No matrix computation, parameter scan, or genericity assertion about an invariant slice is used. The Markdown style skill is applied.

Let $r\ge2$ be even and $m\ge3$ odd. Put

\[
W=\operatorname{Sym}^{m(r-1)}\mathbb C^2,
\qquad n=\dim W=m(r-1)+1,
\qquad A=\Delta_r^m\in\Lambda^rW.
\]

**Proposition.** Multiplication by this explicit $A$ is injective in every source degree $0\le k\le r-1$. In particular, when $m=3$, it is injective throughout the entire first-power Lefschetz range

\[
0\le k\le\frac{n-r}{2}=r-1,
\]

is an isomorphism at $k=r-1$, and is surjective for $k\ge r-1$ with $k+r\le n$.

The parity extension is important: the accepted [rational-pole proof](generalized-laughlin-rational-pole-induction.md) states its exterior application for an odd physical form, but that proof does not require the physical form to be odd. Its scalar rational theorem applies in every number of variables. Only the exponent $m$ must be odd to make the Vandermonde power alternating.

## Proof

Put $p=r-1$, now odd. Represent a source in $\Lambda^pW$ by $\Delta_pP$, where $P$ is symmetric and has separate degree at most

\[
D=m(r-1)-(p-1)=(m-1)p+1.
\]

The actual exterior shuffle for $A\wedge\Delta_pP$, divided by the full Vandermonde in $2p+1$ variables, is

\[
H(P)(z)=
\sum_{X\sqcup Y=[2p+1],\ |X|=p}
\frac{\Delta(z_Y)^{m-1}P(z_X)}
{\prod_{i\in X,j\in Y}(z_j-z_i)}.
\tag{1}
\]

Let $K=\ker H$. The binary-bracket expression for $A$ is $SL_2$-invariant, so $K$ is stable under $F_{p,D}=\sum_i(Dx_i-x_i^2\partial_i)$.

Use the paired confluence with one free coordinate,

\[
H(P)(x_1,x_1,\ldots,x_p,x_p,y).
\]

Exactly the assignments placing $y$ and one member of every pair into the $A$ block contribute to the product of the pair separations. An assignment putting a complete pair in that block vanishes to order at least $m\ge3$; if $y$ is omitted, such a doubled assignment is forced. This counting argument is independent of the parity of $p$.

Set $R=\Delta_p^{-(m-1)}P$. The coefficient of the highest possible free-coordinate power, $y^{(m-2)p}$, is

\[
(-1)^{p(p-1)/2+p}\Delta_p^{2m-4}\mathcal I_{p,m}R,
\tag{2}
\]

with the matching operator of the rational-pole theorem. To check the parity-sensitive step, use commuting square-zero variables $\epsilon_i$. The relevant coefficient is

\[
(-1)^{p(p-1)/2}\Delta_p^{-4}[\epsilon_1\cdots\epsilon_p]
\Delta_p(x+\epsilon)^m\Delta_p(x-\epsilon)^mR(x-\epsilon).
\]

The two Vandermonde factors give the pair factors $1+2m\epsilon_i\epsilon_j/(x_i-x_j)^2$. Each matching leaves $p-2|M|$ derivatives of $R(x-\epsilon)$, with the common sign $(-1)^p$. This proves (2), retaining the sign for odd $p$.

For $P\in K$, (2) gives $\mathcal I_{p,m}R=0$. Conjugating the raising operator gives parameter

\[
D-(m-1)(p-1)=m.
\]

Thus $\Delta_p^{-(m-1)}K$ is an $F_{p,m}$-stable symmetric rational subspace with only diagonal poles, killed by $\mathcal I_{p,m}$. The accepted rational theorem forces it to be zero. Hence $A\wedge-$ is injective at degree $r-1$.

If a nonzero lower-degree source were killed, wedging it with a suitable basis monomial would give a nonzero killed source in degree $r-1$. Such a monomial exists by isolating a nonzero coefficient and choosing disjoint additional indices. Thus all lower maps are injective. At $m=3$, the critical source and target dimensions agree. Top exterior pairing identifies the transpose of the degree-$k$ map with the degree-$(n-k-r)$ map, giving the stated surjectivity.

## Nonzero square

The first-power injection has a uniform higher-power consequence:

\[
A^2\ne0
\qquad(r\ge2\text{ even},\ m\ge3\text{ odd}).
\]

Indeed, suppose $A^2=0$. For every $f\in W^*$, contraction is a graded derivation and $r$ is even, so

\[
0=\iota_f(A^2)=2A\wedge\iota_fA.
\]

Since $\iota_fA\in\Lambda^{r-1}W$, the proposition forces $\iota_fA=0$ for every $f$. This contradicts $A\ne0$.

This proves the required second-power injection in source degree zero for the entire family. It does not by itself prove that $A^2$ has maximal rank in positive source degree.

## Complete power case

For $r=2$, the form is symplectic for every odd $m$. In the basis $v_j=z^j$, its anti-diagonal entries are nonzero multiples of $(-1)^j\binom mj$ for $j<m-j$. They pair all $m+1$ basis vectors. The ordinary symplectic Lefschetz theorem consequently gives

\[
A^a:\Lambda^kW\hookrightarrow\Lambda^{k+2a}W
\qquad\left(k\le\frac n2-a\right).
\]

There is also one complete nonquadratic case:

\[
(r,m,n)=(4,3,10),\qquad W=\operatorname{Sym}^{9}\mathbb C^2.
\]

Every multiplication map by every power of $A$ has maximal rank. The first power is covered by the proposition. For the second power, $\Lambda^8W\simeq\Lambda^2W^*$ as $SL_2$-modules, since $\det W$ is trivial. By irreducibility of $W$ and its odd highest weight, the invariant subspace of $\Lambda^2W^*$ is one-dimensional, spanned by its invariant nondegenerate alternating form. Consequently $(\Lambda^8W)^{SL_2}$ is one-dimensional. If $\omega\in\Lambda^2W$ is the corresponding inverse symplectic bivector, then $\omega^4$ is a nonzero vector in this line. The nonzero-square result and invariance of $A$ now imply

\[
A^2=c\omega^4\qquad(c\ne0).
\]

Symplectic Lefschetz gives an isomorphism $A^2:W\to\Lambda^9W$, injection in source degree zero, and surjection in source degree two. These exhaust the second-power maps with nonzero target. Every power $A^a$ with $a\ge3$ has degree greater than $\dim W$ and hence only zero targets.

## Scope

The first-power proposition is a parity extension of the accepted rational-pole argument; the nonzero square and the complete $(4,3,10)$ power case are consequences of that extension. For $r\ge4$, this proves the full first-power assertion at $m=3$, and fixed-degree injection through $r-1$ at larger odd $m$. For $m=3$ and $r\ge6$, the remaining critical second-power map has source degree $(r-2)/2$. No proof is given here for that map, nor for first-power injection through $(n-r)/2$ when $m>3$. Composing the proved first-power injections is insufficient once an intermediate source exceeds $r-1$. No conclusion about the full odd-form jet quotient or generic RC follows without those additional steps.
