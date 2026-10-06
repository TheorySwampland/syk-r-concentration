# Uniform seed binary review

Date: 2026-10-06. Reviewer: Lacia. This is an independent mathematical review of a proposed obstruction for even-source strong seeds. It is not a finite certificate replay. The unit entry, input guide, and fixed conjecture were read in full during the preceding review; the Markdown style skill remains applied.

## Verdict

**Accepted, with a stronger bound.** Let $V$ be a complex vector space of odd dimension $N=2m+1$, let $p=2k$ with $2\le p\le m+1$, and let $\omega_0,\omega_1\in\Lambda^2V^*$. For every homogeneous degree-$p$ polynomial $P$ in two variables, put

$$
F=P(\omega_0,\omega_1)\in\Lambda^{2p}V^*,
\qquad L_F:\Lambda^pV\longrightarrow(\Lambda^pV)^*,
\qquad L_F(x)(y)=F(x\wedge y).
$$

Then

$$
\boxed{\operatorname{corank}L_F\ge\binom{m}{k}\binom{m}{k-1}.}
$$

This applies to every pair and every polynomial, including degenerate pencils and repeated polynomial factors. It improves the proposed bound $\binom{m}{p-1}$ when $p>2$. The weaker bound is also valid for every integer $1\le p\le m+1$.

A separate elementary obstruction holds for sums of powers: if $1\le s\le p$ and

$$
F=\sum_{i=1}^s c_i\omega_i^p,
$$

then

$$
\boxed{\operatorname{corank}L_F\ge\binom{N-s}{p-s}.}
$$

Neither statement concerns a generic unrestricted $2p$-form, and neither is a counterexample to RC.

## Polynomial radical

Fix a nonzero volume form $\mathrm{vol}\in\Lambda^{2m+1}V^*$. For the pencil $\omega(t)=\omega_0+t\omega_1$, define the vector polynomial $r(t)$ by

$$
\iota_{r(t)}\mathrm{vol}=\frac{\omega(t)^m}{m!},
\qquad r(t)=\sum_{i=0}^m t^i r_i.
$$

This is well-defined because contraction with $\mathrm{vol}$ is an isomorphism $V\simeq\Lambda^{2m}V^*$. Its coefficients depend polynomially on the coefficients of $\omega_0,\omega_1$.

The identity $\omega(t)^{m+1}=0$ gives, for every vector $v$,

$$
0=\iota_v\bigl(\omega(t)^{m+1}\bigr)
=(m+1)(\iota_v\omega(t))\wedge\omega(t)^m.
$$

Using $\lambda\wedge\iota_r\mathrm{vol}=\lambda(r)\mathrm{vol}$ for a one-form $\lambda$, this proves $\omega(t)(v,r(t))=0$. Hence $r(t)$ lies in the radical of the pencil over $\mathbb C[t]$.

The coefficient vectors $r_0,\ldots,r_m$ are independent on a nonempty Zariski-open set of pairs. To exhibit that set, choose a basis

$$
a_0,\ldots,a_m,b_0,\ldots,b_{m-1}
$$

and take

$$
\omega_0=\sum_{i=0}^{m-1}a_i^*\wedge b_i^*,
\qquad
\omega_1=\sum_{i=0}^{m-1}a_{i+1}^*\wedge b_i^*.
$$

Its polynomial radical vector is, up to a fixed nonzero scalar determined by the volume convention,

$$
r(t)=\sum_{i=0}^m(-t)^{m-i}a_i.
$$

Indeed, its pairing with $b_i$ is $(-t)^{m-i}+t(-t)^{m-i-1}=0$, and its pairing with all $a_i$ is zero. The coefficient of $a_m$ in the volume-defined radical is a nonzero constant, as seen from the complementary maximal minor, so no additional polynomial factor occurs. Thus its $m+1$ coefficients form a basis of $\langle a_0,\ldots,a_m\rangle$. Independence is the nonvanishing of a maximal minor of the coefficient matrix and is therefore a nonempty open condition.

## Common isotropic subspace

For any pencil, including one whose radical coefficients are dependent, the span of those coefficients is isotropic for both forms. An argument with two independent indeterminates avoids any boundary issue in the coefficient recurrence.

Since $r(t)$ is radical for $\omega(t)$ and $r(s)$ is radical for $\omega(s)$, skew symmetry gives

$$
\omega_0(r(t),r(s))+t\omega_1(r(t),r(s))=0,
\qquad
\omega_0(r(t),r(s))+s\omega_1(r(t),r(s))=0.
$$

Subtracting gives $(t-s)\omega_1(r(t),r(s))=0$. The polynomial ring $\mathbb C[t,s]$ is an integral domain, so both pairings vanish identically. Comparing coefficients yields

$$
\omega_0(r_i,r_j)=\omega_1(r_i,r_j)=0
\qquad\text{for all }i,j.
$$

On the nonempty open set identified above, therefore,

$$
U=\langle r_0,\ldots,r_m\rangle
$$

is a common isotropic subspace of dimension $m+1$.

## Isotropic filtration

Every product of $p$ two-forms that vanish on $U\times U$ vanishes whenever at least $p+1$ of its $2p$ vector inputs belong to $U$. In each exterior-product pairing of those inputs, at least one pair then lies in $U\times U$. By linearity, this applies to $F=P(\omega_0,\omega_1)$.

The initially proposed bound follows immediately: contraction by $\Lambda^pU$ sends $F$ into $\Lambda^p\operatorname{Ann}(U)$, since one further input from $U$ forces zero. Consequently, for $1\le p\le m+1$,

$$
\dim\ker L_F\ge\binom{m+1}{p}-\binom{m}{p}
=\binom{m}{p-1}.
$$

For the stronger even-degree bound, choose any complement $W$ to $U$ and decompose

$$
\Lambda^pV=\bigoplus_{i=0}^{p}E_i,
\qquad E_i=\Lambda^iU\wedge\Lambda^{p-i}W,
\qquad d_i=\dim E_i=\binom{m+1}{i}\binom{m}{p-i}.
$$

Terms with out-of-range binomial indices are zero. Write $p=2k$ and put

$$
A=\bigoplus_{i=k+1}^{p}E_i,
\qquad B=\bigoplus_{i=k}^{p}E_i.
$$

Every pair $x\in A$, $y\in B$ has more than $p$ inputs from $U$, so $L_F(A)\subset\operatorname{Ann}(B)$. Rank-nullity for the restriction to $A$ gives

$$
\begin{aligned}
\dim\ker L_F
&\ge\dim A-\dim\operatorname{Ann}(B)\\
&=\sum_{i=k+1}^{p}d_i-\sum_{i=0}^{k-1}d_i\\
&=\sum_{a=k+1}^{p}(d_a-d_{p-a}).
\end{aligned}
$$

By Pascal's identity,

$$
\begin{aligned}
d_a-d_{p-a}
&=\binom{m}{a-1}\binom{m}{p-a}
 -\binom{m}{a}\binom{m}{p-a-1}\\
&=T_a-T_{a+1},
\qquad T_a=\binom{m}{a-1}\binom{m}{p-a}.
\end{aligned}
$$

The sum telescopes to

$$
T_{k+1}-T_{p+1}
=\binom{m}{k}\binom{m}{k-1},
$$

as claimed. This bound uses only common isotropy and dimensions; it makes no assertion that the bound is sharp for every polynomial or every pair.

## Extension to every pair

The proof so far applies on the nonempty open set where the radical coefficients are independent, for every polynomial $P$. The matrix entries of $L_{P(\omega_0,\omega_1)}$ are polynomial in the two forms and the $p+1$ coefficients of $P$.

For any fixed proposed corank lower bound $K$, the condition

$$
\operatorname{rank}L_F\le\binom{N}{p}-K
$$

is the simultaneous vanishing of all minors of size $\binom{N}{p}-K+1$. Those polynomials vanish on the product of the nonempty open set of pairs with the entire polynomial coefficient space. That product is dense in the full irreducible affine parameter space, so every such minor vanishes identically. The same corank bound therefore holds for all pairs and all $P$.

This step does not assert that every degenerate pencil has independent radical coefficients. It transfers a polynomial rank inequality from the verified dense family.

## Sum of powers

Let $F=\sum_{i=1}^s c_i\omega_i^p$ with $1\le s\le p$. Since $N$ is odd, each skew form $\omega_i$ has a nonzero radical vector $v_i$. Put

$$
D=\langle v_1,\ldots,v_s\rangle,
\qquad d=\dim D\le s,
$$

and choose a complement $W$ to $D$. The subspace

$$
K_D=\Lambda^dD\wedge\Lambda^{p-d}W\subset\Lambda^pV
$$

has dimension $\binom{N-d}{p-d}$. Every element of $K_D$ is divisible, as an exterior multivector, by each $v_i$. Since

$$
\iota_{v_i}(\omega_i^p)=p(\iota_{v_i}\omega_i)\wedge\omega_i^{p-1}=0,
$$

contraction by every element of $K_D$ annihilates each summand and hence $F$. Thus

$$
\operatorname{corank}L_F\ge\binom{N-d}{p-d}\ge\binom{N-s}{p-s}.
$$

For the second inequality, the function $f(d)=\binom{N-d}{p-d}$ is nonincreasing over $0\le d\le p$, since $f(d+1)/f(d)=(p-d)/(N-d)\le1$. Dependence among the chosen radical lines strengthens the bound; it does not invalidate the argument. Wedge the basis of their actual span, rather than a possibly dependent list of all chosen vectors.

## Scope for seed construction

For the intended seed dimension $N=q+2p$ with odd $q$ and even $p<q$, a volume form identifies an exterior $q$-form with a covariant $2p$-form. The middle wedge pairing of the seed has the same rank as $L_F$. Therefore neither binary homogeneous polynomials in two covariant two-forms nor sums of at most $p$ powers can give an invertible middle map.

For example, $p=6$ and $N=21$ give $m=10$ and the binary-family corank bound

$$
\binom{10}{3}\binom{10}{2}=5,400,
$$

which is stronger than the initial bound $\binom{10}{5}=252$. This is a structural exclusion of candidate seed families. It does not constrain a generic unrestricted seven-, nine-, or other odd-degree exterior form beyond membership in those families, and it does not establish or refute RC.

A separate mathematical subreview independently derived the filtration bound and checked the radical-vector argument. No computational rank test, source search, input edit, or commit was needed for this review.
