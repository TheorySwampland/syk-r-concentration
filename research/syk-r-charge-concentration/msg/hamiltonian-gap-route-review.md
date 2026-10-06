# Exterior Hamiltonian whole-source review

Date: 2026-10-06. Reviewer: Lacia, `/root/critical_pfaffian/q9_schur_criterion`. Verdict: **PASS for the complete frozen analytic source and its contributor dependency, with the finite-domain and asymptotic readings specified below. No mathematical correction is required.**

The Gaussian moment identities, high-probability core-state obstruction, sample-trace and fixed-norm conclusions, exact normal-order identity, finite dense-sign gap criterion, and charge-scalar obstruction are valid. The source does not prove a gap reaching the cohomology window. Full all-dimensional RC remains unresolved.

## Source binding

Both sources were read in full. The review is bound to these exact bytes:

| Source | SHA-256 |
| --- | --- |
| [Hamiltonian route](hamiltonian-gap-route.md) | `849bd7834fed5a5dc1e9ec5a401cf560689ee0504674e36ba6c3afe05dd2d112` |
| [Moment contributor](hamiltonian-moment-contributor.md) | `c25e7c20bcbda81abbe5f9a7928afc52ff36a774f213321b38b38c76a70e521b` |

The reviewer did not contribute to either source's construction, moment argument, core-state strengthening, or coefficient estimate. Two fresh, narrowly assigned reviewers independently checked the normal-order/scalar argument and the core-state probability argument. Neither identified an issue. Their checks supplement the whole-source audit here; the earlier contributor checks are not treated as fresh acceptance.

No numerical matrix, rank trial, certificate reconstruction, or old certificate replay was performed. No reviewed source was edited. The Markdown style skill was used for this new report.

The rectangular probability theorem was checked directly in [Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, Theorem 1.5, page 5](https://arxiv.org/pdf/1004.4389). It gives the prefactor equal to the sum of the two matrix dimensions and variance equal to the maximum of the two matrix-square sums. Independent scalar Gaussian or Rademacher coefficients are the hypothesis; independent matrix entries are not required. The stated flattenings meet exactly that hypothesis.

## Domain and Hamiltonian

The finite coefficient model is read with $N\ge q$, as explicitly stated in the contributor. Let

$$
D_p=\binom Np,\quad X=\binom pq,\quad Y=\binom{N-p}{q},\quad A=X+Y,\quad K=\binom Nq,\quad\mu=vA.
$$

Every divided bound is read on $A>0$, including the Markov ratio $b_M/(2A-b_M)$. If $A=0$, both the incoming and outgoing exterior maps at degree $p$ are zero, so $H_p=0$ for every coefficient. The undivided identities remain valid; no ratio or Markov expression with denominator zero is intended. The author confirmed this reading while leaving the source frozen.

Oddness gives $Q^2=(Q^\dagger)^2=0$. The identity

$$
\langle u,H_pu\rangle=\|Qu\|^2+\|Q^\dagger u\|^2
$$

is exact with the shared coefficient tensor. Finite-dimensional orthogonal decomposition identifies its kernel with $\ker Q_p/\operatorname{im}Q_{p-q}$. Thus a positive operator lower bound really proves cohomology vanishing, including the incoming image when present.

## Mean and Wick moment

The occupied and empty projector counts are correct. On degree $p$, their sums are $XI$ and $YI$, so $\mathbb EH_p=vAI$.

Nilpotence makes the two mixed products in $H^2$ identically zero. For $(QQ^\dagger)^2$, the direct complex-Gaussian Wick pairing contributes $v^2X^2I$. The exchange pairing gives

$$
v^2\sum_{I,J}L_IL_J^\dagger L_JL_I^\dagger
=v^2X\binom{N-p+q}{q}I,
$$

because the middle empty-projector sum acts after $L_I^\dagger$, in degree $p-q$. The other square similarly gives $v^2[Y^2+Y\binom{p+q}{q}]I$. Subtracting the mean square therefore yields exactly

$$
\mathbb E(H_p-\mu I)^2=v^2SI,
\qquad
S=X\binom{N-p+q}{q}+Y\binom{p+q}{q}-2XY.
$$

The contributor's overlap expression also checks. Vandermonde expansion of $\binom{N-p+q}{q}-\binom{N-p}{q}$ and the identity

$$
\binom pq\binom qt=\binom pt\binom{p-t}{q-t}
$$

give its first summand for $1\le t\le q$; interchanging $p$ and $N-p$ gives the second. The missing $t=0$ part is precisely the cancellation for disjoint odd-degree supports.

For $p/N=\alpha_N$ in the bulk, expanding the binomial differences gives

$$
S=\frac{q^2}{(q!)^2}N^{2q-1}
[\alpha_N(1-\alpha_N)]^{q-1}+O_q(N^{2q-2}).
$$

Together with

$$
A=\frac{N^q}{q!}[\alpha_N^q+(1-\alpha_N)^q]+O_q(N^{q-1}),
$$

this proves the stated relative second-moment expansion, including the coefficient $q^2/N$ at half filling. The expected spectral-fraction bound follows by applying the scalar inequality $\mathbf1_{|\lambda-\mu|>\varepsilon\mu}\le(\lambda-\mu)^2/(\varepsilon^2\mu^2)$ to each eigenvalue. It asserts trace clustering, not absence of an exceptional eigenvalue.

## Exact sample trace

For $I\ne J$, the corresponding coefficient term changes an occupation set and has zero trace. The trace of the $I=J$ term is independent of $I$. Counting the fully occupied and empty states gives

$$
\tau_p(H_p)=\frac AK\|C\|^2.
$$

For circular Gaussians, $\|C\|^2/v$ is a sum of $K$ independent mean-one exponentials. Consequently $\tau_p(H_p)/\mu$ has mean one and variance $1/K$. Expanding around the random scalar $\tau_p(H_p)$ gives the samplewise identity

$$
\tau_p[(H_p-\tau_p(H_p)I)^2]
=\tau_p[(H_p-\mu I)^2]-(\tau_p(H_p)-\mu)^2.
$$

Taking expectation yields exactly $v^2(S-A^2/K)$. No independence between the trace and the rest of the spectrum is assumed.

## Core state and conditional mean

The remainder of $(1+t)^M$ modulo $1+t^q$ records the Euler characteristics of the residue complexes. If all its coefficients vanished, $1+t^q$ would divide $(1+t)^M$, contrary to evaluation at a root of $1+t^q$ other than $-1$. This proves nonzero core cohomology for every core coefficient, including $M<q$.

A measurable homogeneous harmonic unit vector can be selected as stated. For example, the zero-eigenspace projector is the pointwise limit of $\exp(-sH)$ as $s\to\infty$, hence is Borel measurable. Taking the first degree with a nonzero projector and then the first nonzero projected basis vector gives the required selection. With $M=\min(p,N-p)$ and $0\le h\le M$, the spectator degree $p-h$ lies in $[0,N-M]$.

For $u=\psi\wedge e_J$, both core actions vanish as vectors. Thus the Rayleigh quotient has no core-external cross term. Conditional Gaussian covariance and projector counting give exactly

$$
\mathbb E_{\mathrm{ext}}R
=v\left[A-\binom hq-\binom{M-h}{q}\right].
$$

The use of a harmonic superposition causes no change: the sums of core projectors are scalar on its degree. Discrete convexity of $h\mapsto\binom hq$ gives the stated minimum $b_M$ at the two middle integers. The expectation inequalities and the contributor's Markov bound then follow. In particular, for $A>0$,

$$
1-\frac{A-b_M}{A-b_M/2}=\frac{b_M}{2A-b_M}
$$

is the stated lower probability. This argument already obstructs vanishing relative operator error with positive limiting probability.

## Conditional variance and probability

The strengthening to probability tending to one is valid and does not assume independence between the full incoming and outgoing matrices.

After conditioning on the core and the selected state, group external coefficients by their nonempty spectator support $S$. In the outgoing action, only $S\subset W\setminus J$ contributes, with spectator output $J\cup S$. In the incoming action, only $S\subset J$ contributes, with output $J\setminus S$. Within each action different supports give orthogonal outputs. The active incoming and outgoing groups cannot coincide because $S$ is nonempty. Distinct groups consist of independent scalar coefficients, so the Rayleigh quotient is a sum of independent positive Gaussian quadratic forms.

For core degree $r=q-|S|\le q-1$, the outgoing Gram trace is $\binom{M-h}{r}$ and the incoming trace is $\binom hr$. Each positive Gram norm is at most its trace and hence at most

$$
L_M=\sum_{r=0}^{q-1}\binom Mr.
$$

Incoming blocks are written using conjugated Gaussian coefficients. Transposing their Gram matrices leaves positivity, norm, trace, and trace of the square unchanged, so the same circular-Gaussian variance formula applies. Therefore

$$
\operatorname{Var}(R\mid C_0)
\le vL_M\mathbb E(R\mid C_0)
\le v^2L_MA.
$$

The conditional mean is at most $\mu-vb_M$. For $b_M>0$, the event $R>\mu-vb_M/2$ is consequently contained in an upper fluctuation by more than $vb_M/2$ from that conditional mean. Chebyshev gives failure probability at most $4L_MA/b_M^2$, uniformly over every selected core and state. Integrating over the core and using $\lambda_{\min}(H_p)\le R$ proves exactly the displayed finite probability bound.

At fixed bulk filling, $b_M$ and $A$ both have order $N^q$, while $L_M=O_q(N^{q-1})$. Their ratios give the stated constant

$$
c_q(\alpha)=\frac{2^{1-q}\min(\alpha,1-\alpha)^q}{\alpha^q+(1-\alpha)^q}
$$

and failure bound $O_{q,\alpha}(N^{-1})$. In fact every fixed relative threshold smaller than $c_q(\alpha)/2$ has probability tending to one; the source's $c_q(\alpha)/4$ threshold is safely within this range.

The sample-trace conclusion follows from the triangle inequality and $\tau_p(H_p)/\mu\to1$ in probability, without an independence requirement. For a unit coefficient direction $D=C/\|C\|$, the exact identity is

$$
\frac{\|H_p(D)-(A/K)I\|}{A/K}
=\frac{\|H_p(C)-\tau_p(H_p(C))I\|}{\tau_p(H_p(C))}.
$$

A normalized circular Gaussian is uniform on the complex coefficient sphere. This proves the fixed-norm version with the same asymptotic thresholds. The result supplies low outliers relative to the mean; it does not claim they have zero energy or disprove a constant lower gap outside the desired window.

## Normal ordering and positive lift

The normal-order convention, complex conjugation, and lack of factorials are correct. For a contraction set $K$ in a term with supports $I=A\sqcup K$ and $J=B\sqcup K$, the uncontracted degree is $|A|=|B|=r$. The term with exactly those contractions has sign

$$
\operatorname{sgn}(A,K)\operatorname{sgn}(B,K)
(-1)^{r^2+2r|K|}
=(-1)^r\operatorname{sgn}(A,K)\operatorname{sgn}(B,K).
$$

Its coefficient is $c_I\overline{c_J}$. Increasing subsets count each contraction once, giving $(-1)^r(F_rF_r^\dagger)_{A,B}$. The top term is $(-1)^qQQ^\dagger=-QQ^\dagger$, so it cancels in $H$ exactly as claimed. The decomposable cubic check agrees with the empty-or-full projector.

With the stated coproduct convention,

$$
\Delta_{p,r}u=\sum_{|A|=r}e_A\otimes a_Au.
$$

This gives $\Delta^\dagger(G\otimes I)\Delta=\mathcal L_r(G)$ with $G$, not a transpose, and subset counting gives $\Delta^\dagger\Delta=\binom prI$. The positive lifts and their norm bounds therefore follow. Discarding the even positive terms gives the stated sufficient operator lower bound while retaining one common tensor throughout.

## Dense coefficient criterion

For a fixed coefficient support $I$, the flattening matrix is a signed partial permutation: each row subset determines one complementary column subset. Thus the two matrix-square sums are diagonal, with constants $\binom{N-r}{q-r}$ and $\binom{N-q+r}{r}$ exactly as stated.

The checked rectangular theorem gives the norm threshold $2s_r\log(d_r/\delta_r)$ for Rademacher coefficients. For circular Gaussians, use the real Gaussian coefficients of the two self-adjoint dilation matrices associated with $P_I^{(r)}$ and $iP_I^{(r)}$. Both squares have the same diagonal blocks. The factor $v/2$ and the two real series combine to give variance exactly $vs_r$, with no extra factor of two in the dimension prefactor. This proves the contributor's Gaussian threshold as well.

For signs, there are $(q-1)/2$ odd indices, each allocated failure probability $1/(q-1)$. The union bound gives success probability at least $1/2$ for one actual shared sign tensor. Once these finitely many flattening bounds hold, the deterministic estimate applies simultaneously to every $p$; no independence between flattenings or additional union over charge is needed.

For Gaussians, applying Markov's inequality to $\exp(-\|C\|^2/v)$ gives

$$
\Pr(\|C\|^2<vK/2)\le e^{K/2}2^{-K}
=\exp[-K(\log2-1/2)].
$$

Combining this event with the flattening events proves the contributor's complete finite Gaussian lower bound.

For fixed $q$ and positive $p$, each normalized negative summand is bounded by

$$
O_q\!\left(\frac{p^r\log N}{N^{\min(r,q-r)}}\right).
$$

For $q\ge5$, set $S_N=(N^2/\log N)^{1/(q-2)}$. At $p=O(S_N)$, every odd index below $q-2$ contributes $o(1)$ after division by $K$: its power of $N$ is strictly negative. The final index contributes $O((p/S_N)^{q-2})$. Thus $p=o(S_N)$ makes the total subtraction $o(K)$ and proves the advertised positive-bracket regime. For $q=3$ there is only $r=1$, giving $p=o(N/\log N)$.

The source's statement that the highest index controls the scale is read at this critical envelope. It is not a claim that this term dominates at every smaller $p$: for example, at bounded $p$ a lower-index term can be larger. The author confirmed this precise reading. The sufficient filling range needs no correction.

The disjoint-volume comparison is also valid. Odd disjoint volume operators have vanishing cross anticommutators, so the Hamiltonian is the sum of commuting empty-or-full block projectors. At charge $p$, at most $p$ blocks are nonempty, proving $H_p\ge(b-p)I$. Each $q$-block has cohomology in degrees $1,\ldots,q-1$, and the remaining spectators have zero differential. Tensor-product cohomology is therefore supported in $[b,N-b]$. This already gives a stronger linear generic range than the stated sublinear dense-sign criterion.

## Exact charge-scalar obstruction

The independence proof for number-preserving normal-ordered monomials is valid. Terms of order greater than $r$ vanish on $\Lambda^rV$. After the lower orders have been removed, order $r$ acts there by the coefficient matrix itself, since $a_A^\dagger a_B$ restricts to the matrix unit $|A\rangle\langle B|$. Successive restriction therefore proves uniqueness at every order.

Conjugation by $U(N)$ preserves each fixed order, since creators and annihilators transform separately. If $H$ is scalar on every charge space, it commutes with this action. Uniqueness then makes the top coefficient $G_{q-1}$ invariant on the irreducible $\Lambda^{q-1}V$, hence scalar. In the stated range,

$$
2\le q-1\le N-2,
\qquad
\operatorname{rank}G_{q-1}\le N<\binom N{q-1}.
$$

The scalar must be zero. Positivity of $F_{q-1}F_{q-1}^\dagger$ then forces $F_{q-1}=0$, and every coefficient of $C$ occurs in this flattening, so $C=0$. The stated $N=q$ volume-form exception is real. The argument excludes an exact function of charge, not a diagonalization using further representation labels.

## Scope and disposition

The cited archive passages were checked at their stated scope. The universal supersymmetry example allows special forms with wide cohomology, the row construction leaves strict positivity of its weighted Laplacian unproved, the Cartan cubic source derives a genuine Casimir identity, and the higher-primitive audit retains the extra degree-five Clifford component and alternating positive terms. None supplies the missing Gaussian extreme-spectrum estimate. The source's report of a bounded literature search is not interpreted as a theorem of literature nonexistence; this review does not make such a claim either.

**Final disposition: PASS.** The source correctly distinguishes normalized-trace clustering from an operator lower-edge estimate and proves that vanishing relative scalar error fails with high probability at every fixed bulk filling. Its dense coefficient estimate is a valid quantitative sufficient criterion with a weaker filling range. Neither obstruction rules out a suitable constant relative gap outside the window, and neither construction establishes the full all-dimensional RC conjecture.
