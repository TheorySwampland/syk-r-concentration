# Double commutator route

Status: exact algebra and a second-moment obstruction to a direct mean-field argument. This does not prove or disprove the research proposition.

## Setup

Let $C=\binom N4$, write $H=C^{-1/2}\sum_{|I|=4}J_I Q_I$ with $Q_I=-\gamma_I$, and let $A$ be a fixed Hermitian Clifford monomial of even degree $s\ge2$, normalized by $A^2=I$. Its support is $S$. Use the normalized Hilbert–Schmidt norm $\|B\|_{2,\tau}^2=\tau(B^*B)$, where $\tau=2^{-N/2}\operatorname{Tr}$. The corresponding parity-sector norm has the same calculations for fixed $s$ and sufficiently large $N$.

For every eigenvector $\psi$ of $H$,

$$
\langle\psi,[H,[H,A]]\psi\rangle=0.
$$

Thus an approximation $[H,[H,A]]=\lambda_s A+R$ with $\|R\|_{\mathrm{op}}=o(\lambda_s)$ would prove a uniform bound for this observable. The calculation below rules out that particular approximation.

## Mean

Quartic monomials $Q_I$ and $A$ anticommute exactly when $|I\cap S|$ is odd. Put

$$
a_s=\sum_{\substack{j=1,3}}\binom sj\binom{N-s}{4-j}.
$$

Since $[Q_I,[Q_I,A]]=4A$ in the anticommuting case and zero otherwise,

$$
\mathbb E[H,[H,A]]=\lambda_s A,
\qquad
\lambda_s=\frac{4a_s}{C}
=\frac{16s}{N}+O_s(N^{-2}).
$$

The disorder mean is diagonal in Clifford degree. The needed statement, however, concerns the random double commutator.

## Exact fluctuation count

Define $R=[H,[H,A]]-\lambda_s A$. For distinct quartic supports $I,J$, let

$$
B_{IJ}=[Q_I,[Q_J,A]]+[Q_J,[Q_I,A]].
$$

Write $\epsilon_I=(-1)^{|I\cap S|}$ and $\eta_{IJ}=(-1)^{|I\cap J|}$. Direct multiplication gives the following exhaustive possibilities.

| Relation to $A$ | Relation of $Q_I,Q_J$ | $B_{IJ}$ up to orientation sign | $\|B_{IJ}\|_{2,\tau}^2$ |
| --- | --- | --- | --- |
| Both commute | Either | $0$ | $0$ |
| Exactly one anticommutes | Commute | $0$ | $0$ |
| Exactly one anticommutes | Anticommute | $4Q_IQ_JA$ | $16$ |
| Both anticommute | Anticommute | $0$ | $0$ |
| Both anticommute | Commute | $8Q_IQ_JA$ | $64$ |

For example, when both anticommute,

$$
B_{IJ}=4(1+\eta_{IJ})Q_IQ_JA.
$$

Let $b_s$ count unordered pairs with exactly one odd intersection with $S$ and odd mutual intersection. Let $d_s$ count unordered distinct pairs with both intersections with $S$ odd and mutual intersection even. Then

$$
R=\frac4C\sum_{I:\epsilon_I=-1}(J_I^2-1)A
+\frac1C\sum_{I<J}J_IJ_JB_{IJ}.
$$

The displayed Gaussian quadratic monomials are mutually orthogonal in $L^2$ of disorder. Consequently, even when different pairs produce the same Clifford monomial,

$$
\boxed{\quad
\mathbb E\|R\|_{2,\tau}^2
=\frac{32a_s+16b_s+64d_s}{C^2}.
\quad}
$$

An exact finite-$N$ formula for the pair counts is available without enumerating quartic supports. Fix $j=|J\cap S|\in\{1,3\}$, and split $I$ among the four sets $J\cap S$, $S\setminus J$, $J\setminus S$, and the remaining indices. For nonnegative $r,t,u,v$ with $r+t+u+v=4$, set

$$
M_j(r,t,u,v)=\binom jr\binom{s-j}t\binom{4-j}u\binom{N-s-4+j}v.
$$

Use the convention that invalid binomial coefficients vanish. Then

$$
b_s=\sum_{j=1,3}\binom sj\binom{N-s}{4-j}
\sum_{\substack{r+t+u+v=4\\r+t\ \mathrm{even}\\r+u\ \mathrm{odd}}}M_j(r,t,u,v),
$$

$$
d_s=\frac12\left[
\sum_{j=1,3}\binom sj\binom{N-s}{4-j}
\sum_{\substack{r+t+u+v=4\\r+t\ \mathrm{odd}\\r+u\ \mathrm{even}}}M_j(r,t,u,v)-a_s
\right].
$$

The subtraction removes $I=J$; the factor $1/2$ makes the pairs unordered.

## Leading fluctuation

For fixed $s$, the leading configurations in $b_s$ have one support containing exactly one element of $S$, the other containing none, and exactly one shared element outside $S$. The leading configurations in $d_s$ have each support containing a different single element of $S$ and the two supports disjoint. Therefore

$$
b_s=\frac{s}{12}N^6+O_s(N^5),
\qquad
d_s=\frac{s(s-1)}{72}N^6+O_s(N^5).
$$

It follows that

$$
\mathbb E\|R\|_{2,\tau}^2
=\frac{256s(2s+1)}{N^2}+O_s(N^{-3}),
\qquad
\frac{\mathbb E\|R\|_{2,\tau}^2}{\lambda_s^2}
\longrightarrow 2+\frac1s.
$$

For the one-mode polarization, $s=2$, the ratio tends to $5/2$.

This also obstructs convergence in probability, rather than only convergence of the second moment. Every real coordinate of the Hermitian matrix $R$ is in the second homogeneous Gaussian chaos. The Gaussian hypercontractive estimate $\|f\|_{L^4}\le3\|f\|_{L^2}$, followed by Cauchy–Schwarz across an orthonormal matrix basis, gives

$$
\mathbb E\|R\|_{2,\tau}^4
\le81\bigl(\mathbb E\|R\|_{2,\tau}^2\bigr)^2.
$$

Paley–Zygmund then yields

$$
\Pr\left[
\|R\|_{2,\tau}^2\ge\tfrac12\mathbb E\|R\|_{2,\tau}^2
\right]\ge\frac1{324}.
$$

Since $\|R\|_{\mathrm{op}}\ge\|R\|_{2,\tau}$, the ratio $\|R\|_{\mathrm{op}}/\lambda_s$ does not tend to zero in probability. No eigenstate conclusion follows by simply bounding the remainder in operator norm after replacing the double commutator by its disorder mean.

## Degree structure and remaining possibility

The commutator with a quartic Hamiltonian changes Clifford degree by $+2$ or $-2$: nonzero commutators require intersection size $1$ or $3$. Therefore the double commutator maps degree $s$ into degrees $s-4$, $s$, and $s+4$.

Both leading fluctuation configurations identified above have output support $I\mathbin\triangle J\mathbin\triangle S$ of size $s+4$. In particular, if $\Pi_r$ denotes projection onto Clifford degree $r$, then

$$
\mathbb E\|\Pi_{s+4}R\|_{2,\tau}^2
=\frac{256s(2s+1)}{N^2}+O_s(N^{-3}),
$$

whereas the sum of the other degree contributions is $O_s(N^{-3})$. This identifies the obstruction as leakage into higher-body observables, not a leading random correction within the original degree.

For $s=2$ the split can be made exact. Write $a=2\binom{N-2}{3}$, so $\lambda_2=32(N-4)/(N(N-1))$. The pairs producing degree $2$ have counts $b_{\mathrm{low}}=a(N-2)$ and $d_{\mathrm{low}}=3a(N-5)/2$. Hence

$$
\mathbb E\|\Pi_2R\|_{2,\tau}^2
=\frac{16a(7N-30)}{C^2}
=\frac{21504}{N^4}+O(N^{-5}),
$$

$$
\mathbb E\|\Pi_6R\|_{2,\tau}^2
=\frac{16a\left[5\binom{N-5}{3}+7\binom{N-5}{2}\right]}{C^2}.
$$

The original-degree noise is therefore especially small for a fixed bilinear input, although this columnwise statement alone is not an operator-norm bound for the whole grade-$2$ superoperator block.

One could try a hierarchy of commutator identities, or a random preconditioner acting on Clifford degree. That requires a new estimate: after the first step, the observable coefficients depend on the same disorder as $H$, so an independent-copy mean calculation cannot be iterated. Moreover, the exact superoperator $[H,[H,\cdot]]$ has a large kernel consisting of operators commuting with $H$. Controlling how its kernel projects onto low Clifford degree is itself the substantive ETH issue. No contraction of that hierarchy has been established here.

## Source and scope

The model and target are taken from [the authoritative problem statement](../input/63-syk-strong-subsystem-eth.md). The algebra and counting above are derived in this exploration. They apply to all energies and do not use the central-band restriction. They exclude a particular proof shortcut and locate a concrete higher-degree coupling that any commutator-based proof must control.

As a finite combinatorial diagnostic, direct enumeration of all quartic-support pairs at $N=10$ gives $(a_s,b_s,d_s)=(112,5376,3080)$ for $s=2$ and $(104,5504,2700)$ for $s=4$, agreeing with the displayed finite-$N$ formula. This check is supporting evidence for the count, not a substitute for the derivation.
