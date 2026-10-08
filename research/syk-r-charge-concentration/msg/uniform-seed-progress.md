# Uniform even-source seed progress

Date: 2026-10-06. Author: Lacia. This note records a new uniform obstruction to two natural seed families and identifies the remaining positive construction problem. It proves no additional RC parameter pair and does not settle the fixed conjecture. No numerical multiplication-rank search, change to the immutable input, or alteration of a previously accepted artifact was used. The unit entry, input guide, and fixed conjecture were read before the investigation. The Markdown style skill is applied.

## Seed target

Let $q$ be odd, let $p$ be even with $2\le p<q$, and put $N=q+2p$. The desired strong seed is an actual form $C\in\Lambda^qV$ whose critical map

$$
M_C:\Lambda^pV\longrightarrow\Lambda^{p+q}V
$$

is invertible. Fixing a nonzero top covector identifies $C$ with a covariant $2p$-form $F$ by

$$
F(x\wedge y)=\mathrm{vol}(C\wedge x\wedge y),
\qquad x,y\in\Lambda^pV.
$$

Thus the target is equivalently nondegeneracy of the symmetric middle pairing $B_F(x,y)=F(x\wedge y)$. There are no incoming boundaries at degree $p$, since $p<q$. Invertibility at degree $p$ implies injectivity in every smaller degree: a nonzero lower-degree kernel vector can be wedged with a suitable complementary monomial to give a nonzero degree-$p$ kernel vector. Exterior duality gives surjectivity in the upper excluded degrees. Therefore the resulting cohomology lies in $p+1,\ldots,p+q-1$.

The accepted input already gives the following positive range. These are dependencies, not new results of this note.

| Source degree | Uniform seed coverage | Primary source |
| --- | --- | --- |
| $p=2$ | Every odd $q\ge3$. | [Inverse four-form construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-seeds.md). |
| $p=4$ | Every odd $q\ge5$. | Adjacent $q=5$ seed below; [separate $q=7$ closure](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure.md); [quartic tail $q\ge9$](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-even-source-refined-incidence-and-quartic-tail.md). |
| Every even $p\ge2$ | Adjacent case $q=p+1$, equivalently $N=3p+1$. | [Adjacent Laughlin construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md). |

Consequently the first remaining interior case is $p=6,q=9,N=21$. For each fixed $q=2s+1$, strong existence for the finite alphabet $p=2,4,\ldots,2s$ would supply the full premise of the accepted [depth and first-gap theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md). Its conclusion would be GCW at $3q+1$ and the degree-$q$ vanishing tail, rather than all-dimensional RC. The accepted [pointwise two-variable extension theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-two-variable-pointwise-stability-tail.md) reaches only its stated tail and does not fill the missing interior interval.

## Binary quadratic obstruction

**Theorem.** Let $V$ have odd dimension $N=2m+1$, let $p=2k$ with $2\le p\le m+1$, and let $\omega_0,\omega_1\in\Lambda^2V^*$. For every homogeneous polynomial $P$ of degree $p$ in two variables, the covariant form

$$
F=P(\omega_0,\omega_1)\in\Lambda^{2p}V^*
$$

satisfies

$$
\boxed{\operatorname{corank}B_F\ge\binom{m}{k}\binom{m}{k-1}.}
$$

This includes arbitrary mixed monomials, arbitrary coefficients, dependent or degenerate pencils, and repeated factors. In the seed range $N=q+2p$, $q>p$, the hypothesis $p\le m+1$ holds automatically and the lower bound is positive. Thus no member of the entire binary quadratic polynomial family is a strong seed.

### Polynomial radical

Fix a nonzero volume covector and define $r(t)\in V\otimes\mathbb C[t]$ by

$$
\iota_{r(t)}\mathrm{vol}=\frac{(\omega_0+t\omega_1)^m}{m!},
\qquad r(t)=\sum_{i=0}^m t^i r_i.
$$

Every coefficient $r_i$ is polynomial in the coefficients of the two forms. Since $(\omega_0+t\omega_1)^{m+1}=0$, contraction with an arbitrary vector gives

$$
(\iota_v(\omega_0+t\omega_1))\wedge(\omega_0+t\omega_1)^m=0.
$$

The identity $\lambda\wedge\iota_r\mathrm{vol}=\lambda(r)\mathrm{vol}$ for one-forms proves

$$
(\omega_0+t\omega_1)(r(t),v)=0.
$$

The $m+1$ vectors $r_0,\ldots,r_m$ are independent on a nonempty open set of pairs. To see nonemptiness explicitly, use a basis $a_0,\ldots,a_m,b_0,\ldots,b_{m-1}$ and the pair

$$
\omega_0=\sum_{i=0}^{m-1}a_i^*\wedge b_i^*,
\qquad
\omega_1=\sum_{i=0}^{m-1}a_{i+1}^*\wedge b_i^*.
$$

Its volume-defined radical vector, up to a constant nonzero factor, is

$$
r(t)=\sum_{i=0}^m(-t)^{m-i}a_i.
$$

Indeed, the displayed vector lies in the radical, and its $a_m$ coefficient agrees up to a nonzero constant with the complementary maximal minor. Its coefficients therefore form a basis of the $(m+1)$-dimensional $a$-space. Independence is the nonvanishing of one maximal minor of the coefficient matrix, so it holds on a nonempty Zariski-open set.

### Common isotropic subspace

Use two independent formal parameters $t,s$. The radical identities for $r(t)$ and $r(s)$ and alternation give

$$
\begin{aligned}
\omega_0(r(t),r(s))+t\omega_1(r(t),r(s))&=0,\\
\omega_0(r(t),r(s))+s\omega_1(r(t),r(s))&=0.
\end{aligned}
$$

Subtracting and using that $\mathbb C[t,s]$ is an integral domain shows that both pairings vanish identically. Comparing coefficients yields

$$
\omega_0(r_i,r_j)=\omega_1(r_i,r_j)=0
\quad\text{for every }i,j.
$$

On the nonempty open set above, therefore, $U=\langle r_0,\ldots,r_m\rangle$ is a common isotropic subspace of dimension $m+1$. This argument proves the common isotropy directly and requires no classification theorem for skew pencils.

### Filtration bound

Each product of $p$ forms that vanish on $U\times U$ vanishes whenever more than $p$ of its $2p$ inputs lie in $U$: every pairing of the inputs then has a pair contained in $U$. This applies to every monomial of $P$, hence to $F$.

Choose a complement $W$ of dimension $m$ and decompose

$$
\Lambda^pV=\bigoplus_{i=0}^p E_i,
\qquad
E_i=\Lambda^iU\wedge\Lambda^{p-i}W,
\qquad
d_i=\dim E_i=\binom{m+1}{i}\binom{m}{p-i}.
$$

Let $A=\bigoplus_{i=k+1}^{p}E_i$ and $B=\bigoplus_{i=k}^{p}E_i$. Since every pair of arguments from $A\times B$ contains at least $2k+1=p+1$ inputs in $U$, the middle map sends $A$ into $\operatorname{Ann}(B)$. Thus

$$
\begin{aligned}
\dim\ker B_F
&\ge\dim A-\dim\operatorname{Ann}(B)\\
&=\sum_{a=k+1}^p(d_a-d_{p-a}).
\end{aligned}
$$

Pascal's identity gives

$$
d_a-d_{p-a}=T_a-T_{a+1},
\qquad
T_a=\binom{m}{a-1}\binom{m}{p-a}.
$$

The sum telescopes to $T_{k+1}-T_{p+1}=\binom{m}{k}\binom{m}{k-1}$, with out-of-range binomial coefficients interpreted as zero. This proves the bound on the nonempty open set of pairs, simultaneously for all $P$.

### Closure

The entries of the middle matrix are polynomial in the two forms and the $p+1$ coefficients of $P$. The condition that its rank is at most

$$
\binom{N}{p}-\binom{m}{k}\binom{m}{k-1}
$$

is closed, being defined by minors. Those minors vanish on the product of a dense open subset of the pair space with the whole polynomial coefficient space. Since the full parameter space is irreducible affine space, they vanish identically. The same bound therefore holds for every pair and polynomial, including degenerate pencils. The closure step transfers the rank inequality; it does not assert independence of the radical coefficients at every pair.

At the first missing interior seed, $p=6,N=21,m=10,k=3$, this obstruction is

$$
\operatorname{corank}B_F\ge\binom{10}{3}\binom{10}{2}=5400.
$$

For comparison, using only $\Lambda^pU$ would give the weaker bound $\binom{m}{p-1}=252$. The filtration is essential to the stronger result.

## Sum of powers obstruction

**Proposition.** Let $N$ be odd and $1\le s\le p<N$. For arbitrary two-forms $\omega_i$ and coefficients $c_i$, the form

$$
F=\sum_{i=1}^s c_i\omega_i^p
$$

satisfies

$$
\boxed{\operatorname{corank}B_F\ge\binom{N-s}{p-s}.}
$$

Choose a nonzero radical vector $v_i$ for each skew form; odd dimension guarantees one. Put $D=\langle v_1,\ldots,v_s\rangle$, with $d=\dim D\le s$, and choose a complement $W$. Every element of

$$
K_D=\Lambda^dD\wedge\Lambda^{p-d}W
$$

is divisible by each $v_i$. Since $\iota_{v_i}(\omega_i^p)=0$, contraction by every element of $K_D$ annihilates $F$. Therefore

$$
\dim\ker B_F\ge\dim K_D=\binom{N-d}{p-d}\ge\binom{N-s}{p-s}.
$$

The last inequality follows because $\binom{N-d}{p-d}$ decreases as $d$ increases from $0$ to $p$. Dependence of the radical lines strengthens the estimate. One must use a volume of their actual span, rather than wedge a possibly dependent list of vectors.

In particular, replacing a binary family by three independent pure powers still cannot produce a seed when $p\ge4$. The elementary common-radical argument alone requires at least $p+1$ pure powers; that necessary condition is not an existence theorem. The binary polynomial theorem is different: it excludes all mixed binary monomials regardless of a presentation as a sum of powers.

## Remaining construction problem

The binary obstruction leaves open general homogeneous polynomials in three or more actual quadratic forms with mixed monomials, as well as unrestricted covariant $2p$-forms. No nondegeneracy claim is made for either class. In particular, absence of the common isotropic filtration or common radical volume is insufficient to prove invertibility.

The direct two-variable extension route remains subject to the accepted [genuine mixed-coefficient Schur criterion](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-two-variable-genuine-mixed-repair.md). It retains the inverse-projected physical multiplication block and the moving radical of the chosen correction. The proofs above neither replace those operators by free matrices nor supply their required transversality.

Both new results concern prescribed construction families. They do not bound the rank of a generic unrestricted critical matrix and are not counterexamples to RC. A uniform positive construction of the interior strong seeds, beginning with $p=6,q=9,N=21$, remains unproved here.

## Review

The [independent binary-family review](uniform-seed-binary-review.md) reconstructs the radical, common-isotropy, filtration, telescoping, closure, and sum-of-powers arguments and accepts both stated bounds. A further mathematical subreview independently checked the main filtration proof. The review does not claim a finite certificate replay or a new RC range.
