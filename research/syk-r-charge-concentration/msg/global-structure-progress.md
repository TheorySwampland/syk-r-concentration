# Global structure investigation

Date: 2026-10-06. This investigation concerns the full RC quantifiers, beyond the first incoming-boundary layer and independent of finite determinant searches. It uses no rank experiment or accepted-certificate replay. The complete conjecture remains unresolved. The new results below identify structural constraints that cannot supply a contradiction and one precise Jacobian replacement that is false generically.

## Outcome

The strongest new conclusion is a uniform consistency theorem. For every odd $q\ge3$ and every even $N\ge q$, the formal RC profile can be realized by an actual ordinary exterior square-zero ideal $L$, its actual annihilator $K=\operatorname{Ann}(L)$, and the module $K/L$. There is a compatible degree-$q$ self-dual linear differential with exactly these image and kernel ideals. What fails is the identity that would make the differential multiplication by a single form.

This closes a possible global refutation route based only on unrestricted exterior Hilbert-function inequalities, even after adding square-zero boundary multiplication, an annihilator cycle ideal, and top-pairing duality. In particular the September 2026 exterior Hilbert-function convex-hull theorem does not create a large-$N$ inconsistency in the conjectured profile. Principal-specific restrictions remain available; this is not a claim that all numerical methods are powerless.

A separate exact calculation shows that the natural Jacobian socle in $E/(C)$ is larger than $H_C$ for every form without a linear factor. Generically it has a forced off-window class whenever $N>3q$. Thus replacing principal cohomology by this socle and proving central support would aim at a false statement.

## What was already known

The [imported map](upstream-map.md), prior literature audits, fixed baseline, and relevant BGG, resonance, root-of-unity, and differential-module sources were read before developing these deductions. Three archive boundaries are essential.

* The [weighted Koszul normal form](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/weighted-koszul-exterior-normal-form.md) already identifies odd-form cohomology with the minimal generator degrees of a weighted differential-module resolution having residue-field homology. Minimal cancellation need not retain a free flag. The rank theorems requiring a flag therefore do not transfer automatically.
* The [linear BGG calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/generator-gap-betti.md) already leaves quadratic transfer terms of exactly the degree needed to support a first-failure pattern. Linear-fiber exactness or support of the full weighted object cannot be substituted for a proof of generic purity.
* The [root-of-unity comparison](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-q-complex-primary.md) already has the desired central cohomology, but [its ordinary-exterior obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-ordinary-exterior-obstructions.md) excludes linear CAR transport and explains why unrestricted graded transport is itself a realization problem. No such transport is asserted here.

The prior [abstract self-dual rank theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-abstract-self-dual-rank-realization-oct4.md) already rules out a scalar parity or pairing inconsistency. The added result below retains actual exterior ideals and their annihilator quotient, which that abstract construction did not require.

## Uniform exterior realization

Write $P^{\mathrm{RC}}_{N,q}$ for the required even-dimensional cohomology polynomial and

$$
A^{\mathrm{RC}}_{N,q}(t)
=\frac{(1+t)^N+t^qP^{\mathrm{RC}}_{N,q}(t)}{1+t^q}.
$$

The [complete first proof](quantum-exterior-hilbert-realization.md), with a [full source-bound PASS review](quantum-exterior-hilbert-realization-review.md), realizes $A^{\mathrm{RC}}_{N,q}$ as the Hilbert polynomial of an ordinary exterior quotient. Its new step is short but retains a useful distinction.

Choose a primitive $2q$-th root $\omega$ and the quantum exterior algebra with $x_i^2=0$, $x_ix_j=\omega x_jx_i$ for $i>j$. The known comparison differential is exactly left multiplication by

$$
c=(x_1+\cdots+x_N)^q.
$$

The proof includes an elementary two-string calculation showing that its $q$-power cohomology lies in $|p-N/2|\le(q-1)/2$. For even $N$ this gives precisely the RC Euler profile. The quotient by the principal **right** ideal $cA_\omega$ therefore has Hilbert polynomial $A^{\mathrm{RC}}_{N,q}$.

Taking leading supports of every element of this right ideal gives an upward-closed family of squarefree monomials. The same support family spans an ordinary exterior monomial ideal with identical Hilbert function. This establishes genuine ordinary quotient realizability, not merely positivity of the coefficients.

The [stronger proof](square-zero-lex-hilbert-realization.md) then takes the ordinary lex ideal $L$ with these dimensions. Put $m_p=\dim L_p=r_{p-q}$. Formal rank reciprocity gives

$$
m_p+m_{N-p}=\binom Np-h_p\le\binom Np.
$$

Complementation reverses lex order, so the lex segments in degrees $p$ and $N-p$ contain no complementary supports. This makes $L$ top-isotropic. Since $L$ is an ideal, top isotropy implies $L^2=0$. Hence

$$
K=\operatorname{Ann}(L)=L^\perp,\qquad
\dim(K/L)^p=\binom Np-m_p-m_{N-p}=h_p.
$$

The ambient top pairing is perfect on $K/L$. The quotient is an actual exterior module with the complete formal RC support and dimensions.

Finally, perfect pairings between $E/K$ in degrees $p$ and $N-q-p$ define a degree-$q$ map $d$ with image $L$, kernel $K$, and the exact principal adjoint sign. Because $N-q$ is odd, these degrees have no fixed pair, so there is no middle parity obstruction. This supplies all the simultaneous structures stated in the outcome.

The missing condition is explicit:

$$
dM_v+M_vd=0\qquad(v\in V).
$$

It would imply $d=M_{d(1)}$ and a principal image ideal. But for $N\ge q+3$, every monomial realizer of this Hilbert function has exactly one degree-$q$ generator and $q$ additional degree-$(q+1)$ minimal generators. Thus the constructed image is nonprincipal and cannot satisfy that condition. The consistency theorem supplies no ordinary principal witness.

The stronger source has also passed a [complete source-bound independent review](square-zero-lex-hilbert-realization-review.md). The source is frozen at SHA-256 `34692107694b1ca1c9adad9adbbc25cfa6d2be869b81273f055b809181bb1ce7`; the review is `c49564c32a86802278588dd55e8c3fc6f52d236d47d3731adc9a7253b2984154`. Canonical acceptance remains the research lead's decision.

## Jacobian replacement obstruction

The independently reviewed [BGG and Jacobian report](bgg-global-structure.md), with its [source-bound review](bgg-global-structure-review.md), gives a second actual-principal result. Let

$$
I=\operatorname{Ann}_E(C),\qquad
J_C=(\iota_fC:f\in V^*),\qquad
Q_C=0:_{E/(C)}J_C.
$$

The contraction identity

$$
\iota_fM_C+M_C\iota_f=M_{\iota_fC}
$$

proves $J_CH_C=0$ and a canonical inclusion $H_C\subseteq Q_C$. Frobenius duality gives the exact surplus

$$
(Q_C/H_C)^p
\cong\bigl((C)/(J_CI)\bigr)^{N-p,*}.
$$

Consequently $Q_C=H_C$ holds **exactly when $C$ has a linear factor**. If $C$ has no linear factor, $(J_CI)^q=0$ while $(C)^q$ is one-dimensional, so

$$
\dim(Q_C/H_C)^{N-q}=1.
$$

No-linear-factor forms form a nonempty generic open for $N\ge2q$. For $N>3q$, the degree $N-q$ is strictly above the GCW window. Thus generic central support for the whole $Q_C$ is false. This does not contradict concentration of its submodule $H_C$.

The report also checks two related pitfalls. First-derivative null-homotopy cannot be iterated to claim that all higher derivatives annihilate cohomology: a generic cubic on six variables gives an explicit second derivative acting nontrivially. Second, $M_C$ is not a derivation because $M_C(1)=C$, and every positive-degree element of the exterior algebra is nilpotent. Polynomial hypersurface theorems requiring a regular potential or a genuine isolated singularity therefore need a separate applicability argument.

## Current primary-source assessment

The [new literature audit](exterior-hypersurface-literature.md) checked the primary statements and their versions after reading the imported audits. It found no uniform odd-principal theorem or generic counterexample beyond the accepted inputs; this is a bounded search conclusion.

The exact relationship with the principal-ideal literature is

$$
(1+t^q)\operatorname{Hilb}(E/(C),t)
=(1+t)^N+t^q\operatorname{Hilb}(H_C,t).
$$

For even $N$, GCW is exactly equality with Lundqvist–Nicklasson's uncorrected lower polynomial $B_{N,q}$. For odd $N$, GCW permits the single quotient correction

$$
\operatorname{Hilb}(E/(C),t)
=B_{N,q}(t)+\varepsilon t^{(N+q)/2}.
$$

This changes cohomology only at the two allowed zero-index endpoints. The known $(21,11)$ and $(9,3)$ defects therefore remain irrelevant as strict RC counterexamples. The inspected lower Hilbert bound does not supply the matching upper bound.

The source new to the archive pass is Snellman's [September 2026 convex-hull theorem](https://arxiv.org/html/2609.23605v1#S5). Its rank-one condition for quotients without linear relations is exactly normalized Hilbert-function monotonicity,

$$
1=\frac{a_1}{N}\ge\frac{a_2}{\binom N2}\ge\cdots\ge a_N\ge0.
$$

The uniform ordinary quotient realization above proves compatibility with this condition and the stronger complete exterior Hilbert-function restrictions for every even $N$. Large $N$ creates no contradiction from those unrestricted constraints.

Other checks preserve their narrower scopes: Fröberg–Löfwall's current v3 gives genericity/openness, not an odd principal formula; Boij–Lundqvist's result concerns two quadrics; Nguyen's exterior hypersurface classification concerns Koszul quadratic quotients. The [full audit](exterior-hypersurface-literature.md) provides exact theorem numbers and primary links.

## Precise continuation

A genuinely stronger theorem than Hilbert compatibility is still needed. The construction gives a concrete geometric question: can an ordinary exterior principal ideal realize $A^{\mathrm{RC}}_{N,q}$ for every even $N,q$? More concretely, it would suffice to lift one monomial ideal with this Hilbert function to $(C)$ inside the ordinary exterior algebra while preserving the Hilbert function. Lifting the specific lex ideal constructed here is a stronger candidate and is not asserted to be necessary or automatically possible. The existing quantum deformation does not perform this lifting.

On the BGG side, generic purity of the weighted minimal differential-module generator degrees is exactly GCW. A useful theorem must retain its higher contraction maps and nonlinear transfer terms. The weaker condition that the full weighted object is supported at the origin is automatic for every $C$ and cannot decide concentration.

The Jacobian calculation gives a different sufficient target: prove $Q_C^p=0$ generically only for $p<(N-q)/2$. Its high-degree surplus does not contradict this lower-only condition. The exact formula above records the additional quotient that this stronger target must control; no such lower-vanishing theorem is established here.

These are precise remaining statements, rather than consequences of the cited frameworks. No argument in this report proves or refutes full RC, and this route adds no finite concentration range.
