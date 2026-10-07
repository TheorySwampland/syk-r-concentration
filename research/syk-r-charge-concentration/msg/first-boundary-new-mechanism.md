# First-boundary resonance test

This bounded analytic pass does not prove or refute the first incoming boundary. It tests the recent Koszul-module/resonance and exterior Hilton–Milner theorems against the actual multiplication tensor and proves that their available hypotheses or bounds do not imply the target. No physical rank computation, parameter enumeration, or certificate replay was used. No new RC dimension is claimed.

The target is, for odd $q\ge5$, $n=3q+1$, $V=\mathbb C^n$, and generic $C\in W=\Lambda^qV$,

\[
\ker\{C\wedge-:W\longrightarrow\Lambda^{2q}V\}=\mathbb CC.
\tag{1}
\]

The accepted lower-degree injection and polynomial-cycle results are imported from [Accepted result, items 1–3](../output/RESULT.md), without re-auditing them. The calculation below keeps the incoming line $\mathbb CC$ throughout.

## Actual Koszul differential

Let $\mu:\Lambda^2W\to\Lambda^{2q}V$ be exterior multiplication; oddness of $q$ makes this alternating. Put $P=W^*$ and $K=\operatorname{im}\mu^*\subset\Lambda^2P$. The map $\mu$ is surjective, since each exterior $2q$-monomial is a product of two disjoint $q$-monomials. Thus

\[
K^\perp=\ker\mu,
\qquad
\dim K=\binom n{2q}.
\]

Over $S=\operatorname{Sym}P$, consider the ordinary Koszul-module presentation

\[
M=\frac{\ker\{P\otimes S\xrightarrow{\delta_1}S\}}
{\operatorname{im}\{K\otimes S\xrightarrow{\delta_2}P\otimes S\}}.
\tag{2}
\]

Here polynomial degree shifts have been suppressed, and $\delta_1$ evaluates a linear functional on the universal coefficient. With the convention $\delta_2(u\wedge v)=u(C)v-v(C)u$, the specialization of $\delta_2\mu^*$ at $C$ is the dual of the actual map $\alpha\mapsto C\wedge\alpha$, up to an irrelevant overall sign. Indeed, for $\lambda\in(\Lambda^{2q}V)^*$, its value on $\alpha$ is $\lambda(C\wedge\alpha)$.

On the complement of the coefficient origin, $\delta_1$ is locally split surjective. Consequently tensoring (2) with the residue field at a nonzero $C$ gives

\[
\dim(M\otimes_S\mathbb C_C)
=\dim W-1-\operatorname{rank}(C\wedge-)
=h_C^q.
\tag{3}
\]

Thus (1) asks that $M$ have rank zero over $S$, not that $M$ vanish in all sufficiently large polynomial degrees. Its nonzero-coefficient support is the resonance locus

\[
\mathcal R=\{C:\exists D\notin\mathbb CC,\ C\wedge D=0\}\cup\{0\}.
\tag{4}
\]

The associated Grassmannian section is

\[
\mathcal B=\operatorname{Gr}(2,W)\cap\mathbb P(\ker\mu).
\tag{5}
\]

These identifications make the tested literature relevant, but are not themselves additional progress toward (1).

## Failed hypothesis of the recent vanishing theorem

[Aprodu–Farkas–Raicu–Suciu, *The effective Chen Ranks Conjecture*, arXiv:2512.10160v1](https://arxiv.org/html/2512.10160v1), equations (1.2)–(1.5), Theorem 1.1, and Theorem 1.4, give the following applicable-source facts. Eventual vanishing of a Koszul module is equivalent to resonance consisting only of the origin. Their main effective formula assumes strongly isotropic resonance, which in particular is a finite union of isotropic linear subspaces. A separate formula assumes the Grassmannian section is finite. The hypotheses and statements were checked in the primary text on 7 October 2026.

All three possibilities are excluded for the present tensor, independently of the truth of (1).

First, fix $0\ne x\in V$ and set

\[
U_x=x\wedge\Lambda^{q-1}V,
\qquad a=\dim U_x=\binom{n-1}{q-1}.
\]

Every pair in $U_x$ has zero exterior product. Since $a\ge2$, $U_x\subset\mathcal R$, so the resonance is not just the origin. Moreover,

\[
\operatorname{Gr}(2,U_x)\subset\mathcal B,
\qquad \dim\mathcal B\ge2a-4>0.
\tag{6}
\]

This excludes both eventual module vanishing and the finite-section theorem. It does not contradict rank-zero torsion for $M$, which is the required conclusion.

Second, $\mathcal R$ is $\operatorname{GL}(V)$-stable. Suppose it were a finite union of linear subspaces. The connected group $\operatorname{GL}(V)$ fixes each of its finitely many irreducible components. Every such linear component is therefore an invariant subspace of $\Lambda^qV$. This representation is irreducible: diagonal weight projections isolate a nonzero exterior monomial in any invariant subspace, and permutations then supply every monomial. Since $\mathcal R$ contains nonzero points, the supposed finite linear union must be all of $W$.

But $W$ is not isotropic under $\mu$: two disjoint $q$-monomials have nonzero product. Therefore $\mathcal R$ can never satisfy the isotropic-linear, hence strongly isotropic, hypothesis. If (1) holds, its nonzero proper resonance necessarily has nonlinear components; if (1) fails and $\mathcal R=W$, that component is nonisotropic. This is an actual incompatibility, not an unverified technical condition that could be assumed away.

There is also a quantitative warning against replacing the physical section by a general linear section. Write $m=\binom nq$. Since

\[
\dim K=\frac{2q+1}{q+1}m,
\]

the expected dimension of a general section of the same codimension is

\[
2m-4-\dim K=\frac{m}{q+1}-4.
\]

The actual sub-Grassmannian in (6) exceeds this number by

\[
2\binom{3q}{q-1}-\frac{m}{q+1}
=\frac{(2q+1)(q-1)}{(3q+1)(q+1)}m>0.
\tag{7}
\]

Thus even a generic-section theorem with a favorable conclusion cannot be transferred to this tensor by parameter counting. The fixed common-factor family alone forces a large excess intersection. Equation (7) is a bound on this tested geometric mechanism, not a generic cohomology lower bound.

## Failed implication from the exterior Hilton–Milner theorem

[Bulavka–Gandini–Woodroofe, *A Hilton–Milner theorem for exterior algebras*](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/tlm3.70022), Theorems 1.5 and 1.7, give respectively

\[
\dim L\le\binom{n-1}{q-1}-\binom{n-q-1}{q-1}+1
\tag{8}
\]

for self-annihilating $L\subset\Lambda^qV$ with no common annihilating one-form, and

\[
\dim A+\dim B\le\binom nq-\binom{n-q}q+1
\tag{9}
\]

for nonzero cross-annihilating $A,B\subset\Lambda^qV$. These statements were checked in the primary published article on 7 October 2026.

On the accepted generic degree-one injection open, a pencil $L=\langle C,D\rangle$ witnessing failure of (1) has no common annihilating one-form, so (8) genuinely applies. It only bounds its vector-space dimension, already equal to two; its right side at $n=3q+1$ is much larger than two. It does not bound the parameter-space dimension of the family of such pencils. Applying (9) to $A=\mathbb CC$ and $B=\operatorname{Ann}^q(C)$ gives only

\[
\dim\operatorname{Ann}^q(C)
\le m-\binom{2q+1}q,
\tag{10}
\]

which leaves a large possible generic defect. One cannot apply the self-annihilating bound to the entire annihilator without a separate proof that its members annihilate one another; $C\wedge B=0$ only proves cross-annihilation with the line $\mathbb CC$.

## Stop condition

The tested modern mechanism supplies no nonempty good coefficient open, no uniform endpoint estimate, and no controlled polynomial-degree generator bound. The precise missing input is a bound on the image in $\mathbb P(W)$ of the incidence of actual isotropic pencils, or a new torsion theorem for the specific module (2). Neither follows from (8)–(10), and the available effective resonance hypotheses fail by (6)–(7) and the connected-group argument. The bounded pass stops here; it does not promote these equivalent descriptions to a proof strategy already known to close.
