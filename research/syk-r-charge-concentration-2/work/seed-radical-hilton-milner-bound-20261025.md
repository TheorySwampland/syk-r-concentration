# Hilton–Milner bound for the seed radical

Date: 2026-10-25. Author: Lacia. Status: direct theoretical deduction using a verified primary-source theorem, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The raw-radical bound is unconditional on the accepted full-coefficient seed open. The additional rank estimate uses the generic incidence hypotheses stated below.

## Raw radical

Let $q\ge3$ be odd, $N=3q+1$, $p=q+1$, and $E=\Lambda V$ with $\dim V=N$. Work on the accepted seed open, where $\beta:V\to E_p$ is injective. Retain

\[
\mathcal R_\beta
=\{a\in K_\beta^p:aK_\beta^p=0\},
\qquad
K_\beta^p=\ker(\beta:E_p\to E_{2q+1}),
\qquad
R_\beta=\mathcal R_\beta/(\beta V).
\]

Put

\[
d=\dim\mathcal R_\beta,
\qquad
D_q=\binom{3q}{q}-\binom{2q-1}{q}+1.
\]

Then

\[
\boxed{\qquad
d\le D_q,
\qquad
\dim R_\beta\le D_q-(3q+1).
\qquad}
\tag{1}
\]

Indeed, $\mathcal R_\beta^2=0$ literally, since every member annihilates all of $K_\beta^p$. Moreover, $\mathcal R_\beta$ has no common nonzero annihilating vector. If $v\mathcal R_\beta=0$, the inclusion $\beta V\subseteq\mathcal R_\beta$ gives

\[
v\beta V=0.
\]

A form of degree $p<N$ annihilated by every vector of $V$ must be zero, so $v\beta=0$. Injectivity of $\beta:V\to E_p$ implies $v=0$.

Bulavka, Gandini, and Woodroofe's [*A Hilton–Milner theorem for exterior algebras*, Theorem 1.5](https://arxiv.org/html/2406.17857v2) applies to an actual self-annihilating subspace $L\subseteq\Lambda^kV$ with no common nonzero annihilating vector, provided $k\le N/2$. It gives

\[
\dim L\le\binom{N-1}{k-1}-\binom{N-k-1}{k-1}+1.
\tag{2}
\]

There is no parity restriction on $k$. Applying (2) with $k=p=q+1$ proves the first inequality in (1). The second follows from $\dim\beta V=N$. In particular, this argument does not assume that a monomial degeneration preserves the absence of a common linear annihilator; that issue is handled inside the cited exterior theorem.

For $M=\binom{3q+1}{q}$, formula (1) reads

\[
d\le\frac{2q+1}{3q+1}M-\binom{2q-1}{q}+1.
\tag{3}
\]

This bounds the common radical itself, independently of whether its full derivative image vanishes. Its scale is still exponential in $q$; it is not the small common-kernel estimate required by the unresolved multiplier construction.

## Exterior shadow

For every subspace $L\subseteq E_q$, one has

\[
\boxed{\qquad
\dim(VL)\ge\frac{N-q}{q+1}\dim L
=\frac{2q+1}{q+1}\dim L.
\qquad}
\tag{4}
\]

To see this without selecting finite instances, put $B=VL$ and take a diagonal Grassmannian degeneration of the pair $(L,B)$ to monomial subspaces $(L_0,B_0)$. The closed incidence condition $VL\subseteq B$ becomes $VL_0\subseteq B_0$, so $\dim(VL)\ge\dim(VL_0)$. If $L_0$ has support family $\mathcal F\subseteq\binom{[N]}q$, its upper shadow contains at least $(N-q)|\mathcal F|/(q+1)$ sets: count incidences between $I\in\mathcal F$ and the $(q+1)$-sets containing $I$. This proves (4).

## Incidence consequence

Use the generic incidence setup of [the incidence-tangent note](seed-radical-incidence-tangent-20261025.md). At a general pair $(\beta,a)$, put

\[
K=\operatorname{Ann}(a)^q,
\quad k=\dim K,
\quad r=r_q(a)=M-k,
\quad s=\operatorname{rank}G_a.
\]

The required conclusions from that note are

\[
\dim T_aX=r+d+s,
\qquad
\dim F_a=k-s,
\qquad
V\langle F_a\rangle\subseteq T_aX,
\tag{5}
\]

where $F_a$ is a general local coefficient fiber with $a$ fixed, and $\langle F_a\rangle\subseteq K$ denotes its linear span. In particular $\dim\langle F_a\rangle\ge k-s$. Formula (5) is a generic incidence statement; it is not assumed at an isolated exceptional pair.

Let $\alpha=(2q+1)/(q+1)$. Applying (4) to $\langle F_a\rangle$ gives

\[
\alpha(k-s)\le\dim T_aX=M-k+d+s.
\]

Therefore

\[
\boxed{\qquad
k-s\le\frac{q+1}{3q+2}(M+d)
\le\frac{q+1}{3q+2}(M+D_q).
\qquad}
\tag{6}
\]

Equivalently, there is an explicit lower bound coupling the multiplication rank and the full derivative rank:

\[
\boxed{\qquad
r_q(a)+\operatorname{rank}G_a
\ge
\frac{2q(2q+1)}{(3q+2)(3q+1)}M
+\frac{q+1}{3q+2}\left(\binom{2q-1}{q}-1\right).
\qquad}
\tag{7}
\]

No cubic-vanishing assumption on $K$ is needed for (6)–(7). They use the incoming directions along the actual coefficient fiber, the exterior-shadow estimate, and the unconditional raw-radical bound.

In the generic zero-image branch $s=0$, this specializes to

\[
\boxed{\qquad
\dim K
\le
\frac{(q+1)(5q+2)}{(3q+2)(3q+1)}M
-\frac{q+1}{3q+2}\left(\binom{2q-1}{q}-1\right).
\qquad}
\tag{8}
\]

In particular,

\[
\limsup_{q\to\infty}\frac{\dim K}{M}\le\frac59,
\qquad
\liminf_{q\to\infty}\frac{r_q(a)}M\ge\frac49
\tag{9}
\]

along this branch. These are consequences of the actual annihilator/incidence structure. They do not prove the Erdős matching conjecture for arbitrary cube-zero exterior subspaces, which lack that additional structure.

## Remaining condition

Equation (1) is a new direct bound on the actual seed common radical. Equation (7) prevents both $r_q(a)$ and $\operatorname{rank}G_a$ from being too small on the generic incidence locus. Equation (8) sharpens the dimension estimate in the zero-image branch to asymptotic proportion $5/9$.

The unrestricted cube-zero estimate in the [matching-bound note](cube-zero-exterior-matching-bound-20261025.md) remains separate: it applies whenever $K^3=0$, including generic low-derivative-rank situations supplied by the incidence argument. None of these estimates forces $R_\beta=0$, bounds it on the scale needed for a jointly injective primary pair, or establishes a new RC range.
