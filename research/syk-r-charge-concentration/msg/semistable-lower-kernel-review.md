# Semistable lower-kernel review

Date: 2026-10-06. Independent whole-source review by Lacia (`semistable_review`), with an additional independent check of the maximal-rank tangent implication by `tangent_check`.

Reviewed source: [semistable-lower-kernel.md](../work/semistable-lower-kernel.md), read in full at SHA-256 `bc72aeb03770a9ac9a28e61edae46f380e1e9d2e336fa18e5b46d7f2cb3194fb`.

**Verdict: accept all stated mathematical conclusions in the stated scope.** No substantive correction is required. The result concerns odd $q\ge5$, $\dim V=3q$, and the complex exterior representation. It disproves the proposed implication from lower noninjectivity to instability and proves that this particular whole projective orbit is avoided by a generic degree-$q$ kernel. It does not settle generic regularity or enlarge the accepted RC range.

## Lower noninjectivity

The displayed $\eta=x_1\cdots x_{q-3}y_1z_1$ has degree $(q-3)+1+1=q-1$, is nonzero, and contains a vector from each of $X,Y,Z$. Each summand of $B=a+b+d$ therefore wedges to zero with $\eta$ separately. There is no cancellation or quotient issue: this is an actual nonzero kernel vector for $B\wedge-:\Lambda^{q-1}V\to\Lambda^{2q-1}V$. Its degree is below the lower endpoint $q$ at $N=3q$; there are no incoming boundaries in degree $q-1$.

The construction uses $q-3\ge1$ to meet $X$. It does not provide a degree-two kernel vector when $q=3$, consistent with the stated restriction.

## Hermitian norm proof

For a Hermitian $H$, the infinitesimal exterior action replaces one exterior factor at a time. A cross inner product between two disjoint block volumes requires replacing all $q$ factors, so it vanishes for $q\ge2$. Within a block volume, only diagonal replacement contributes to its inner product with itself. Summing over the three disjoint blocks gives exactly

\[
\langle B,d\rho(H)B\rangle=\operatorname{tr}H.
\]

There is no missing factor of $q$: each of the $3q$ diagonal entries appears once. For trace-zero $H$, spectral decomposition of the Hermitian operator $d\rho(H)$ gives

\[
f_H(t)=\sum_\lambda \|B_\lambda\|^2e^{2\lambda t},
\qquad f_H''(t)=4\sum_\lambda \lambda^2\|B_\lambda\|^2e^{2\lambda t}\ge0,
\qquad f_H'(0)=0.
\]

Thus $f_H(1)\ge f_H(0)=3$. For $g\in\operatorname{SL}(V)$, polar decomposition has $g=Ue^H$ with $H$ Hermitian and $\operatorname{tr}H=\log|\det g|=0$. The induced $U$ is unitary, proving the claimed norm lower bound for every element of the whole special-linear group, rather than only a fixed diagonal torus.

The passage from ordinary closure to Zariski closure is valid over $\mathbb C$. Algebraic-group orbits are locally closed; for the connected group $\operatorname{SL}(V)$ the closure is irreducible. See [Milne, *Algebraic Groups*, Proposition 1.65(b) and the following orbit discussion](https://www.jmilne.org/math/Books/iAG2022.pdf). Equality between analytic and Zariski closure for a locally constructible subset is stated in [SGA 1, Exposé XII, Proposition 2.2](https://arxiv.org/pdf/math/0206203v2#page=258). These facts justify the exact bridge used in the source. The norm bound excludes zero from that common closure, proving semistability.

An optional editorial precision is to say “the $\operatorname{SL}(V)$ orbit has irreducible closure,” because irreducibility of an orbit closure is not a statement about arbitrary disconnected algebraic groups. The present application already uses a connected group, so this causes no gap. The argument does not require a classification of closed orbits, stabilizers, or invariant polynomials.

## Cohomology and degree-$q$ rank

On one block the only nonzero differential is the isomorphism from degree zero to degree $q$. All degrees $1,\ldots,q-1$ survive. The exterior tensor decomposition has the tensor differential with the usual parity sign, since $q$ is odd. Splitting each factor into its zero-differential cohomology part and its contractible two-term part shows that every tensor summand containing a contractible factor is contractible. Hence

\[
P_B(t)=\big((1+t)^q-1-t^q\big)^3
\]

is the actual graded cohomology polynomial.

Writing $A=\binom{3q}{q}$ and $b_q=\binom{2q}{q}$, direct coefficient extraction gives

\[
[t^q]P_B(t)=A-3(b_q+1)+3(1+2)-3=A-3b_q+3.
\]

The degree-zero differential has one-dimensional image $\mathbb CB$, and $B^2=0$ because $q$ is odd. Therefore

\[
\dim\operatorname{Ann}^q(B)=h_B^q+1=A-3b_q+4,
\qquad r_q(B)=3b_q-4.
\]

These are ranks and dimensions of the displayed special form. No generic-rank interpretation is being attached to them.

## Failure of global maximality

Both displayed monomials $u,v$ have degree $q$, meet all three blocks, and have disjoint support. Consequently $Bu=Bv=0$ and $uv\ne0$.

The tangent implication used to deduce failure of global maximality is correct. Here is a full linear-algebra justification. Set $W=\Lambda^qV$, choose a nonzero volume functional on $\Lambda^{3q}V$, and use it to pair $\Lambda^{2q}V$ perfectly with $W$. Let $K=\ker L_B$, where $L_B(w)=Bw$. If $r=\operatorname{rank}L_B$ is globally maximal in the linear pencil, every $(r+1)$-minor of $L_B+tL_C$ vanishes identically in $t$ for every $C\in W$. In bases putting $L_B$ into a rank-$r$ normal form, the coefficients of $t$ in the minors formed by the invertible $r\times r$ block and one extra row and column force

\[
L_C(K)\subseteq\operatorname{im}L_B.
\]

The annihilator of $\operatorname{im}L_B$ under the volume pairing is exactly $K$: annihilating all $Bw$ is equivalent by perfect duality to $Bv=0$. Thus for every $u,v\in K$ and every $C\in W$,

\[
\operatorname{vol}(Cuv)=0.
\]

Perfect duality between $\Lambda^qV$ and $\Lambda^{2q}V$ then gives $uv=0$. The source's actual $u,v$ contradict this conclusion, so the displayed $B$ is not globally maximal. No smoothness assumption on a rank scheme is needed for this proof.

## Orbit incidence

The block-diagonal subgroup $\operatorname{SL}(X)\times\operatorname{SL}(Y)\times\operatorname{SL}(Z)$ fixes each volume separately. Its dimension is $3(q^2-1)$, and $\dim\operatorname{GL}(V)=9q^2$. The upper bound $6q^2+3$ for the affine orbit dimension therefore follows without identifying the full stabilizer.

All nonzero scalar multiples of $B$ belong to this affine orbit: over $\mathbb C$, a scalar matrix acts on $\Lambda^qV$ by an arbitrary prescribed nonzero $q$th power. Projection to the projective orbit has one-dimensional fibers, yielding the valid upper bound

\[
\dim\mathcal O\le6q^2+2.
\]

Wedge multiplication has constant rank $3b_q-4$ along this orbit by equivariance. The incidence over $\mathcal O$ is therefore a vector bundle of fiber dimension $A-3b_q+4$; equivalently, the usual constant-rank kernel construction gives the same dimension bound. Consequently its dimension is at most $A-3b_q+6q^2+6$. Although $\mathcal O$ need not be closed in the ambient projective space, the incidence is of finite type, its image is constructible, and taking the image closure does not raise dimension beyond that of the incidence. Thus the codimension estimate in the full affine coefficient space is valid.

The positivity calculation is also correct:

\[
3\binom{2q}{q}-6q^2-6
\ge3\binom{2q}{3}-6q^2-6
=4q^2(q-3)+2q-6>0
\]

for $q\ge5$. The stated exact lower bounds evaluate to $600$ for $q=5$ and $9996$ for $q=7$. These are lower bounds on the codimension, not claims of equality.

## Scope

The incidence argument produces a nonempty Zariski-open set of $C\in\Lambda^qV$ whose kernel contains no point of this entire projective orbit. It covers arbitrary changes of the three complementary blocks and arbitrary nonzero relative volume coefficients, all of which remain in the same orbit. It makes no assertion about degenerate boundary orbits with larger annihilators. Taking the closure of the image of the original incidence is not the same as replacing the orbit by its closure and then forming a new incidence.

The special $B$ is therefore a valid semistable, lower-noninjective form, but it is neither a maximal-rank witness nor a counterexample to the proposed generic regular-kernel premise. All of these distinctions are preserved in the source. The original RC conjecture remains outside the conclusion of this note.

No input or source file was edited, no commit was made, and no matrix computation was required; the claims admit the direct symbolic checks recorded above.

## Review rebind

The source's optional connectedness precision was inspected on 2026-10-06. Its closure sentence now explicitly identifies the connected group $\operatorname{SL}(V)$, whose orbit is locally closed with irreducible closure. This wording resolves the editorial point above and is correct. The acceptance verdict is rebound to source SHA-256 `7a4dc1abe9a2a272249e5f5d80601956862a4a9195a710337739ebe2bb8c06e8`, confirmed directly. This focused recheck did not repeat the accepted derivations or change their scope.
