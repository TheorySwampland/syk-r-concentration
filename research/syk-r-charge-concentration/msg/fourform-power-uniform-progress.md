# Generic four-form power: uniform question and exact extension gap

Date: 2026-10-06. Scope: characteristic zero, with genericity over \(\mathbb C\). This investigation does not prove or refute the proposed uniform power theorem. It records the precise determinant question, primary-source boundaries, two exact reductions, and obstructions to simpler induction arguments. No large matrix was formed and no accepted certificate was replayed.

## Outcome

Let \(N\) be odd, \(k\ge1\), \(p=2k\), and \(N\ge6k+1\). For a covariant four-form \(\Theta\), the target is nonsingularity of

\[
B_{\Theta^k}(x,y)=\Theta^k(x\wedge y),
\qquad x,y\in\Lambda^{2k}V.
\tag{1}
\]

The bounded archive and primary-literature search found no theorem establishing this for a generic unrestricted \(\Theta\) throughout the stated range. Ordinary even-degree exterior Lefschetz theorems do not imply it: a single explicit four-form can have maximal-rank ordinary multiplication by every power and still have a singular pairing (1).

The positive conclusions imported here are exactly:

* \(k=1\), every odd \(N\ge7\), from the accepted [inverse-four-form seed theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-fourform-seeds.tex).
* \((k,N)=(3,21)\), from the accepted [corrected Casimir four-form certificate](casimir-strong-nonic-seed.md) and its [independent review](nonic-casimir-review.md). Its one witness proves generic success in the full four-form coefficient space at this pair, as well as on its recorded pencil.

The accepted adjacent Laughlin seed theorem concerns a general inverse \(4k\)-form, not necessarily a power of a four-form. The [reviewed Casimir comparison](casimir-uniform-analysis.md) already disproves identifying its uncorrected power with that adjacent witness at \((N,p)=(13,4)\).

A dimension induction must control the actual cubic coefficients in a four-form extension. The precise mixed extension formula below contains an additional quadratic term that an unrestricted higher-degree extension does not have when its two-auxiliary coefficient is held fixed. The required nonvanishing statement for that constrained extension remains unproved.

## Determinant and genericity

Put \(q=N-4k\), so \(q>2k\). Fix a volume \(\nu\), and define the odd multivector \(C_\Theta\in\Lambda^qV\) by

\[
\nu(C_\Theta\wedge u)=\Theta^k(u),
\qquad u\in\Lambda^{4k}V.
\]

Because \(p=2k\) is even, the exact pairing is

\[
B_{\Theta^k}(x,y)
=\nu(C_\Theta\wedge x\wedge y)
=\nu(x\wedge C_\Theta\wedge y).
\]

Thus (1) is nonsingular exactly when multiplication by \(C_\Theta\) is an isomorphism from \(\Lambda^pV\) to \(\Lambda^{N-p}V\). This uses the volume dual of \(\Theta^k\), not multiplication by \(\Theta^k\) itself.

In fixed bases define

\[
\mathcal D_{N,k}(\Theta)=\det B_{\Theta^k},
\qquad M=\binom N{2k}.
\tag{2}
\]

It is a homogeneous polynomial of degree \(kM\), possibly identically zero. For pullback by \(g\in\operatorname{GL}(V)\),

\[
\mathcal D_{N,k}(g^*\Theta)
=(\det g)^{\,2\binom{N-1}{2k-1}}\mathcal D_{N,k}(\Theta).
\tag{3}
\]

Indeed the matrix transforms by congruence with \(\Lambda^{2k}g\), whose determinant is \((\det g)^{\binom{N-1}{2k-1}}\). The proposed generic assertion is therefore exactly the assertion that (2) is not the zero polynomial for every requested pair.

One witness proves nonvanishing for its own pair. Openness alone supplies neither a witness at another \(N\) nor one at another \(k\). For \(k\ge2\) in this range,

\[
\binom N4<\binom N{4k}.
\]

Consequently the map \(\Theta\mapsto\Theta^k\) is not dominant onto all inverse \(4k\)-forms. A nonempty open set in that larger space need not meet this image. The already established successes for arbitrary inverse forms cannot be restricted to powers without an additional argument.

## Archive and primary-source boundary

The upstream [symplectic Schur calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md) and its [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) already treat the minimal dimension \(N=6k+1\). The current [odd symplectic analysis](odd-symplectic-seed-schur.md) and its [whole review](odd-symplectic-seed-review.md) extend its contraction inverse and low-primitive obstruction throughout \(N\ge6k+1\). Their positive results allow arbitrary high-degree mixed coefficients, a freedom absent in a prescribed four-form power.

Likewise, the upstream [balanced two-variable extension](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-two-variable-balanced-extension-obstruction.md) and [genuine mixed repair](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-two-variable-genuine-mixed-repair.md) already supply the unrestricted extension mechanism. The distinction in this note is its restriction to actual four-form coefficients and the resulting quadratic correction, not a claim to have discovered the general Schur argument.

The following primary texts were checked directly.

| Source | Verified scope and relevance |
| --- | --- |
| [Moreno-Socías–Snellman, Theorem 5.2 and 5.3](https://arxiv.org/html/math/0007089v3#S5) | Generic even-degree exterior multiplication has maximal rank in every degree, giving the principal-ideal Hilbert series. These are wedge-multiplication maps on the full exterior algebra, not the middle contraction of a power with its own inputs. |
| [Kim–Rhoades, Theorem 3.2](https://arxiv.org/html/2003.10031v2#S3) | Powers of the canonical degree-two element give complementary bigraded isomorphisms on \(\Lambda(V\oplus V^*)\). The ambient dimension is even and the operator is ordinary multiplication. It supplies no odd-dimensional four-form-power theorem. |
| [Arrondo–Bernardi–Macias Marques–Mourrain, Definition 4](https://arxiv.org/html/1811.12725v2#S1) | Their skew-catalecticant is the contraction of a fixed alternating tensor by a variable exterior covector. After exchanging \(V\) and \(V^*\), (1) is its middle instance for the tensor \(\Theta^k\). The definition and decomposition results do not assert full rank on this family of powers. |
| [Marchesi–Miró-Roig, Example 2.5 and Question 6.3](https://arxiv.org/html/2501.15635v2#S6) | The paper recalls symplectic-power maximal-rank contractions and asks the broader generic principal-ideal rank question. Its contraction lowers multivector degree by a fixed form degree; it does not establish (1) for powers on the smaller coefficient space. |

The search included generic even forms, exterior Lefschetz theory, skew catalecticants, four-form powers, area-metric powers, and hyperpfaffian compounds. The outcome is a bounded failure to locate the needed theorem, not a literature-priority claim or a proof that no such theorem exists.

## Ordinary Lefschetz does not imply the target

Let \(V=W\oplus\mathbb CZ\), \(\dim W=2m=N-1\), and take a symplectic two-form \(\omega\) on \(W\), extended by zero on \(Z\). Set

\[
\Theta=\omega^2.
\tag{4}
\]

For every \(s\ge1\), ordinary multiplication by \(\Theta^s=\omega^{2s}\) decomposes into the symplectic Lefschetz maps on old degrees \(r\) and \(r-1\). Both blocks are injective when \(r\le m-2s\); both are surjective when \(r\ge m-2s+1\), with the boundary block at equality an isomorphism. These are exactly the injective and surjective ranges dictated by

\[
\binom Nr\le\binom N{r+4s}
\quad\Longleftrightarrow\quad
2r+4s\le N
\]

when both degrees are in range. The zero-target cases are immediate, and the zeroth power acts as the identity. Thus every ordinary multiplication map by every power of (4) has maximal rank.

Nevertheless \(\Theta^k\) uses no \(Z\)-coordinate. Its middle pairing kills \(Z\wedge\Lambda^{2k-1}W\). The horizontal pairing on \(\Lambda^{2k}W\) is nonsingular by the symplectic contraction formula: on \(L^jP^{2k-2j}\), after symplectic identification, its eigenvalue is

\[
(-1)^{k-j}(2k)!\binom{m-2k+j}{j},
\qquad 0\le j\le k,
\]

and all these scalars are nonzero since \(m\ge3k\). Hence the full radical and corank are exactly

\[
\boxed{\operatorname{rad}B_{\Theta^k}
=Z\wedge\Lambda^{2k-1}W,\qquad
\operatorname{corank}B_{\Theta^k}=\binom{N-1}{2k-1}>0.}
\tag{5}
\]

This is an explicit nonimplication, not a generic counterexample.

Even nonsingularity of the degree-two pairing \(B_\Theta\) does not propagate to its higher powers. The [quaternionic family](quaternionic-seed-progress.md) has nonsingular \(B_\Theta\) in every dimension \(4m+3\) when both its coefficients are nonzero, but every higher even middle pairing has the vertical-volume radical proved there. Whenever \(4m+3\ge6k+1\), this gives a counterexample to that proposed implication within the requested range.

## One-variable Schur reduction

For the general odd-dimensional four-form write

\[
V=W\oplus\mathbb CZ,\qquad
\Theta=\Phi+z\tau,
\qquad \Phi\in\Lambda^4W^*,\quad \tau\in\Lambda^3W^*,
\quad z(Z)=1.
\]

Since \((z\tau)^2=0\),

\[
\Theta^k=\Phi^k+kz\tau\Phi^{k-1}.
\tag{6}
\]

Let \(A_\Phi=B_{\Phi^k}\) on \(X=\Lambda^{2k}W\), and define

\[
T_{\Phi,\tau}:\Lambda^{2k-1}W\longrightarrow X^*,
\qquad
T_{\Phi,\tau}(u)(x)=k(\tau\Phi^{k-1})(x\wedge u).
\]

In the order \(X\oplus Z\Lambda^{2k-1}W\), the matrix is

\[
\begin{pmatrix}A_\Phi&T_{\Phi,\tau}\\
T_{\Phi,\tau}^{\mathsf T}&0\end{pmatrix}.
\tag{7}
\]

The old degree \(2k\) is even, so both displayed off-diagonal signs are positive. On the nonempty open set where \(A_\Phi\) is nonsingular, (7) is nonsingular precisely when

\[
\boxed{T_{\Phi,\tau}^{\mathsf T}A_\Phi^{-1}T_{\Phi,\tau}
\text{ is nonsingular}.}
\tag{8}
\]

The open set is nonempty because \(\Phi=\omega^2\) works on the even-dimensional \(W\). Moreover, existence of a nonsingular full pairing is equivalent to existence with \(A_\Phi\) nonsingular: two nonempty opens in the irreducible \((\Phi,\tau)\) coefficient space intersect.

Thus (8) is an exact reduction of the generic question. Its columns, however, are contractions of \(\tau\Phi^{k-1}\) with \(\tau\) of degree three. They are not arbitrary columns, nor contractions of an arbitrary \((4k-1)\)-form. The uniform missing assertion is that this actual constrained Gram determinant is not identically zero as \((\Phi,\tau)\) vary.

The symplectic specialization of the leading block cannot establish this for \(k\ge2\). If \(\Phi=\omega^2\), equation (6) becomes the already excluded cubic-power family, and the reviewed odd symplectic calculation gives

\[
\operatorname{corank}B_{\Theta^k}\ge
\binom{N-3}{2k-3}>0
\qquad\text{for every }\tau.
\tag{9}
\]

Consequently, a successful general Schur argument must vary \(\Phi\) as well. Making only its vertical cubic generic leaves this entire special slice singular.

## Two-variable induction and its precise gap

Suppose an old odd-dimensional \(\Theta\) already has nonsingular pairing \(A=B_{\Theta^k}\). Add auxiliary covectors \(e,f\), and use the general four-form extension

\[
\Theta'=\Theta+e\alpha+f\beta+ef\gamma,
\qquad
\alpha,\beta\in\Lambda^3V^*,\quad\gamma\in\Lambda^2V^*.
\]

Set

\[
U=k\alpha\Theta^{k-1},\quad
H=k\beta\Theta^{k-1},\quad
R=k\gamma\Theta^{k-1}-k(k-1)\alpha\beta\Theta^{k-2},
\tag{10}
\]

where the last term is omitted when \(k=1\). Then

\[
\Theta'^k=\Theta^k+eU+fH+efR.
\]

The negative sign in (10) is forced by \((e\alpha)(f\beta)=-ef\alpha\beta\). Define \(Y=\Lambda^{2k-1}V\), \(Z_0=\Lambda^{2k-2}V\), and the evaluation matrices

\[
P(y)(x)=U(xy),\quad Q(y)(x)=H(xy),\quad
L(w)(x)=R(xw),\quad J(y,y')=R(yy').
\]

Here \(J^{\mathsf T}=-J\). On
\(\Lambda^{2k}V\oplus EY\oplus FY\oplus EFZ_0\), the exact middle matrix is

\[
\boxed{
\begin{pmatrix}
A&P&Q&L\\
P^{\mathsf T}&0&-J&0\\
Q^{\mathsf T}&J&0&0\\
L^{\mathsf T}&0&0&0
\end{pmatrix}.}
\tag{11}
\]

The [companion extension calculation](fourform-power-two-variable-extension.md) derives its full Schur criterion with these signs. In the balanced case \(\alpha=\beta=0\), nonsingularity is equivalent to nonsingularity of both \(J\) and \(L^{\mathsf T}A^{-1}L\). The first is impossible whenever \(\binom N{2k-1}\) is odd. This occurs in infinitely many admissible odd dimensions for each \(k\); in particular,

\[
\binom{21}{5}=20349
\]

rules out every balanced extension of the accepted \(k=3,N=21\) witness to dimension 23.

Genuine mixed cubic coefficients are therefore necessary at those steps. Cubics of the form \(\iota_u\Theta\) can be removed by a shear. At a parity-obstructed step, the companion proves that the classes of \(\alpha,\beta\) must be linearly independent modulo
\(\{\iota_u\Theta:u\in V\}\).

There is also a precise sufficient perturbation criterion. Start with \(\gamma\) and scale the two mixed cubics by \(t\). Write

\[
R(t)=R_0+t^2R_2,\quad
R_0=k\gamma\Theta^{k-1},\quad
R_2=-k(k-1)\alpha\beta\Theta^{k-2}.
\]

Use subscripts \(0,2\) for the associated \(L,J\), and suppose
\(G_0=L_0^{\mathsf T}A^{-1}L_0\) is nonsingular. Define

\[
\Pi_0=A^{-1}-A^{-1}L_0G_0^{-1}L_0^{\mathsf T}A^{-1},
\quad T=[P\ Q],\quad
\mathcal J_i=\begin{pmatrix}0&-J_i\\J_i&0\end{pmatrix},
\quad D=\ker J_0.
\]

After eliminating the nonsingular blocks, the leading pairing on \(D\oplus D\) is

\[
t^2\left.
\bigl(\mathcal J_2-T^{\mathsf T}\Pi_0T\bigr)
\right|_{D\oplus D}+O(t^4).
\tag{12}
\]

If the coefficient of \(t^2\) in (12) is nonsingular, the extension succeeds for all but finitely many \(t\). For a larger radical, the additional \(\mathcal J_2\) term cannot be discarded merely because the Gram term is nonsingular.

If \(D=\mathbb C\kappa\), alternation gives \(J_2(\kappa,\kappa)=0\), so the extra term vanishes on \(D\oplus D\). Put

\[
\mathcal W_\kappa=
\{x\mapsto k(\alpha\Theta^{k-1})(x\kappa):
\alpha\in\Lambda^3V^*\}.
\]

Under the two premises \(G_0\) nonsingular and \(\dim D=1\), a nonsingular leading repair exists exactly when

\[
\boxed{\operatorname{rank}
\left(\left.\Pi_0\right|_{\mathcal W_\kappa}\right)\ge2.}
\tag{13}
\]

This is the rank of a restricted symmetric bilinear form, not merely the dimension of \(\mathcal W_\kappa\) or the rank of its evaluation map. No uniform construction of \(\gamma\) satisfying those premises and (13) has been obtained for \(k\ge2\).

## Remaining assertion

A completed proof could establish the constrained determinant in (8) directly for every \((N,k)\), or produce starting power forms and verify the actual extension criterion (11) at every subsequent odd dimension. The sufficient conditions (12)–(13) isolate one concrete route, but neither their hypotheses nor their nonvanishing follow from the old pairing alone.

Even a completed \(N\)-induction would need appropriate starting forms for each \(k\). The adjacent unrestricted Laughlin witnesses do not supply those power forms, and the accepted \((3,21)\) case is not the minimal \((3,19)\) case. The present work therefore adds no uniform power theorem and no new RC range.

The archive translation and the ordinary-power counterexample were independently checked by a source auditor. The exact extension expansion, block signs, balanced parity obstruction, contraction shear, and power-specific second-order term received the component checks recorded in the companion note. These checks establish the reductions and their stated limits; they do not establish the missing determinant nonvanishing.
