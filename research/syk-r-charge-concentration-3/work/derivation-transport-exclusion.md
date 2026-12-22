# Corank exclusion for actual derivation transport

Date: 2026-10-28. Status: a uniform generic-pair theorem and simultaneous exclusion of a broad derivation branch are proved below. Derivations in the remaining large-corank locus are not eliminated, and universal RC remains unresolved.

For generic critical coefficients $\alpha,\beta$, any actual derivation transport through the same injective base must have top-representation corank greater than $\frac16\binom{6s+2}{2s}$. This excludes all invertible top actions, every scalar shift of a spectrally nonresonant regular-semisimple symplectic derivation, and a family of partially supported semisimple actions. The derivation may depend arbitrarily on the actual coefficients: the argument establishes one coefficient open on which the corank restriction holds simultaneously for every derivation.

## Actual condition

Use the pure critical derivation branch from [quadratic-jet-separation.md](quadratic-jet-separation.md). Put

$$
N=6s+2=2n,\qquad n=3s+1,\qquad s\ge2,
\qquad D=L_W^s,
$$

$$
V=\Lambda^{2s}W/\mathbb CD,
\qquad T=(\Lambda W/(D))_{4s}.
$$

The actual base is $C:Z\hookrightarrow T$. Write

$$
K_s=\binom{6s+2}{2s},\qquad
b_s=\dim T=\frac{3s}{s+1}K_s,\qquad
c_s=\dim Z=\binom{6s+4}{2s-1}.
\tag{1}
$$

The two critical first-layer coefficients are $\alpha=a_f$ and $\beta=-a_e$. A derivation transport must satisfy

$$
\delta L_W\in\mathbb CL_W,
\qquad
\delta(\alpha\theta),\ \delta(\beta\theta)\in CZ
\quad(\theta\in V).
\tag{2}
$$

The first condition makes the action $\delta_T$ on $T$ well defined. The other coefficient slots are not changed or replaced. The theorem below only needs the actual image condition in (2), so it is stronger than a calculation for independently fixed $\delta$.

## A large image for two actual multipliers

Define

$$
r_s=K_s-1-\binom{6s+2}{2s-2},\qquad
m_s=\left\lceil2r_s-\frac{r_s^2}{b_s}\right\rceil.
\tag{3}
$$

**Theorem.** There is a nonempty Zariski open of the full coefficient-pair space $(\Lambda^{2s}W)^2$ on which

$$
\boxed{\dim(\alpha V+\beta V)\ge m_s.}
\tag{4}
$$

The inherited [symplectic-power kernel theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-power-kernel.md), at the pinned cache commit `3849a09`, gives one actual multiplier $\alpha_0=A^s$ for which

$$
\operatorname{rank}(\alpha_0:V\to T)=r_s.
$$

That theorem is used only to supply this rank witness. Its known failure to give single-coefficient injection is retained.

The target is the irreducible symplectic representation $L_W^{s-1}P_L^{2s+2}W$. Choose an invariant positive Hermitian form for a compact symplectic group, and let $U_0=\alpha_0V\subset T$. For its orthogonal projector $\Pi$, irreducibility gives

$$
\int g\Pi g^{-1}\,dg=\frac{r_s}{b_s}\operatorname{id}_T.
$$

Consequently

$$
\int\operatorname{tr}(\Pi g\Pi g^{-1})\,dg
=\frac{r_s^2}{b_s}.
$$

For every $g$, the intersection $U_0\cap gU_0$ contributes eigenvalue one to this product of projections, so

$$
\dim(U_0\cap gU_0)\le\operatorname{tr}(\Pi g\Pi g^{-1}).
$$

At some $g$ the trace is at most its average. Hence

$$
\dim(U_0+gU_0)\ge
2r_s-\left\lfloor\frac{r_s^2}{b_s}\right\rfloor=m_s.
$$

The second subspace is the actual multiplication image $(g\alpha_0)V$, because the source and target constructions are symplectic-equivariant. This supplies a pair witness. A nonvanishing minor of the joint actual multiplication map proves the nonempty full coefficient open in (4).

## A uniform margin beyond the base

**Theorem.** For every $s\ge2$,

$$
\boxed{m_s-c_s>\frac{K_s}{6}.}
\tag{5}
$$

The consecutive-binomial ratios give

$$
\frac{\binom{6s+2}{2s-2}}{K_s}
=\frac{2s(2s-1)}{(4s+3)(4s+4)}<\frac14,
$$

$$
2K_s\le b_s<3K_s,
\qquad
\frac{c_s}{b_s}
=\frac{(3s+2)(2s+1)}{(4s+5)(4s+3)}<\frac38.
\tag{6}
$$

Set $K=K_s$ and $r_0=3K/4-1$. Then $r_s>r_0$. The function $2r-r^2/b-3b/8$ increases with $r$ for $0<r<b$, and decreases with $b$ when $r\le K$ and $b\ge2K$. Therefore

$$
\begin{aligned}
m_s-c_s
&\ge2r_s-\frac{r_s^2}{b_s}-c_s\\
&>2r_0-\frac{r_0^2}{3K}-\frac{9K}{8}\\
&=\frac{3K}{16}-\frac32-\frac1{3K}
>\frac K6.
\end{aligned}
\tag{7}
$$

For the last inequality, $K\ge\binom{N}{2}\ge91$, and $K^2-72K-16>0$ in this range. This proves (5) without a finite parameter check.

The exact margin is asymptotically larger:

$$
\boxed{m_s-c_s=\left(\frac3{16}+o(1)\right)K_s.}
\tag{8}
$$

Indeed $r_s/K_s\to3/4$, $b_s/K_s\to3$, and $c_s/K_s\to9/8$; the ceiling contributes a bounded error.

## Simultaneous exclusion of small corank

Fix any pair in the open (4), and any actual injective base. Let $U_{\alpha,\beta}=\alpha V+\beta V$. If a linear operator $\Delta:T\to T$ satisfies $\Delta U_{\alpha,\beta}\subseteq CZ$, then

$$
\dim U_{\alpha,\beta}-\dim\ker\Delta
\le\dim\Delta U_{\alpha,\beta}\le c_s.
$$

Thus

$$
\boxed{\operatorname{corank}\Delta\ge m_s-c_s>\frac{K_s}{6}.}
\tag{9}
$$

Apply this to $\Delta=\delta_T$ in (2). It proves the stated restriction for every actual conformal symplectic derivation transport on this one coefficient open. No incidence count over the derivations, and no independence between $\delta$ and the coefficients, is needed.

This is a corank theorem for the full representation on $T$. It does not confuse the dimension or rank of the underlying endomorphism on $W$ with its typically exponential representation rank.

## Exclusion of a semisimple spectral branch

Let $h\in\mathfrak{sp}(W)$ be semisimple. In a Darboux eigenbasis write its vector eigenvalues as

$$
\lambda_1,\ldots,\lambda_n,-\lambda_1,\ldots,-\lambda_n.
$$

Assume that distinct weights occurring in $P_L^{2s+2}W$ have distinct values under these $\lambda_i$. This is a nonempty open condition in a Cartan subalgebra: only finitely many proper linear hyperplanes are excluded. In particular it implies the usual regular-semisimple condition.

For any scalar $a$, put $\delta=h+a\operatorname{id}_W$. On $T$, the scalar summand acts by $4sa$. Hence the kernel of $\delta_T$ is either zero or one weight space of $P_L^{2s+2}W$.

Every such weight space has dimension at most $\binom n{s+1}$. To see this, a weight of the ambient $\Lambda^{2s+2}W$ specifies $r$ unpaired eigenvectors; the remaining factors are complete Darboux pairs, giving multiplicity

$$
\binom{n-r}{(2s+2-r)/2}\le\binom n{s+1}.
$$

The primitive component cannot have larger multiplicity. With $B_s=\binom{3s+1}{s}$, Vandermonde gives $K_s\ge B_s^2$, while

$$
\binom n{s+1}=\frac{2s+1}{s+1}B_s<2B_s,
\qquad B_s\ge21.
$$

Therefore

$$
\boxed{\operatorname{corank}\delta_T
\le\binom n{s+1}<\frac{2K_s}{21}<\frac{K_s}{6}.}
\tag{10}
$$

Equations (9)--(10) exclude all these derivations simultaneously, including scalar shifts chosen to make one representation eigenvalue zero. This is stronger than excluding only invertible $\delta_T$.

For comparison, when $a=0$ the only zero weight under this spectral hypothesis has multiplicity

$$
\binom{3s+1}{s+1}-\binom{3s+1}{s}
=\frac{s}{s+1}\binom{3s+1}{s},
$$

which is also far below the required corank.

## A partially supported semisimple branch

There is a further explicit exclusion when $s\ge16$. Suppose the semisimple symplectic part has at least nine active Darboux pairs, the remaining vector eigenvalues are zero, and the distinct signed weight patterns on the active pairs have distinct eigenvalues. Again this is a finite-hyperplane nonresonance condition on the active eigenvalues. Allow an arbitrary scalar shift.

A zero eigenspace of the shifted action then fixes the occupancy pattern on every active pair: empty or full for weight zero, and one specified vector for a signed weight. Its dimension in the exterior power is bounded by counting the patterns on any nine active pairs.

Choose uniformly a $(2s+2)$-element subset of the $6s+2$ eigenvectors. After the patterns of $j\le8$ pairs have been fixed, the remaining occupation ratio $p=k'/N'$ lies in $[1/5,1/2]$, because $j\le s/2$. The conditional probability of a specified zero pattern on the next pair is

$$
1-\frac{2k'(N'-k')}{N'(N'-1)}
\le1-2p(1-p)\le\frac{17}{25}<\frac7{10}.
$$

A specified signed pattern has probability $k'(N'-k')/(N'(N'-1))$, which is at most $N'/(4(N'-1))<7/10$. Thus any prescribed pattern on nine pairs has probability at most $(7/10)^9<1/24$; the last inequality is the integer identity $24\cdot7^9<10^9$.

Finally,

$$
\binom{6s+2}{2s+2}<4K_s.
$$

The resulting representation kernel has dimension less than $K_s/6$, and (9) excludes it. This covers semisimple parts supported on only eighteen or more vector dimensions, without requiring all $6s+2$ vector eigenvalues to be nonzero. It does not cover resonances that merge several weight patterns.

## Remaining branch

Any surviving derivation transport must lie in the proper determinantal locus

$$
\operatorname{corank}(\delta_T)\ge m_s-c_s.
$$

Small nilpotent orbits and sufficiently resonant semisimple elements can have such large representation kernels, so they are not removed by this argument. The stronger universal condition $\delta(T)\subseteq CZ$ is a different obligation and is being treated separately; it is not substituted for the actual pair condition (2).

The present result excludes a genuine coefficient-dependent branch while retaining the same actual base. It does not prove that every remaining large-corank derivation is realizable, and it does not establish injectivity of the full quadratic second-jet obstruction. No finite exterior instance, numerical rank certificate, or independent audit was used.
