# Nonic concentration in dimension twenty-eight and twenty-nine

Date: 2026-10-06. Lacia's candidate theorem, submitted for independent certificate replay and a separate proof review. The source files and certificate identified below are frozen. This note proves the mathematical assembly from the certificate to the exact RC object in the fixed conjecture; it does not prove universal RC.

## Statement

For a generic $B\in\Lambda^9\mathbb C^{27}$,

$$
\dim H_B^9\leq2.
$$

Combining this bound with the accepted uniform principal-image coefficient-rank theorem proves generic closed-window exactness, and hence the fixed RC statement, at $(N,q)=(28,9)$ and $(29,9)$. Together with the accepted short range, this gives RC for every $9\leq N\leq29$ at $q=9$.

The certificate does not determine whether the generic endpoint multiplicity at $N=27$ is $0$ or $2$. It does not prove GCW at $N=30$, where degree ten becomes a new required vanishing.

## Frozen evidence

| Artifact | SHA-256 | Role |
| --- | --- | --- |
| [Nonic color certificate](critical-pfaffian-q9-certificate.json) | `c8c8c4a3e2440d7ddc8be58efb601329955246e0f3bdd1114090e56d468d8868` | Ordered exhaustive colors, counts, omitted vertices, and tail matching |
| [Search source](critical-pfaffian-q9.cpp) | `2ce8048d12f3a094ba518333d30f7d78e5c9d592798d9dbfd74662dc967dc3f5` | Reproducible construction; not its own independent verifier |
| [Accepted rank-$q$ source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-refinement.md) | `280edfc859a159485b94388af5ecacfd4ff4bcca9bef12d09e60b97198fa3ddc` | Uniform coefficient rank for one generic form and every nonboundary endpoint class |
| [Source-bound rank-$q$ review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-algebraic-review.md) | `914dc5cc4df2c570c99d18806715087d6bbce844444b7b2629cee0044a8fcdd7` | Accepted independent proof audit |

The rank-$q$ result is accepted in item 64 of the [upstream report](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md). Both its source and full review were read for this assembly. The stronger rank-$q+1$ refinement is unnecessary.

The [search record](critical-pfaffian-q9.md) and [bounded-search summary](critical-pfaffian-q9-search-summary.json) preserve the construction details and failed attempts to obtain the stronger one-vertex omission. Those failures are not part of the proof and give no lower bound on generic endpoint cohomology.

## Symbolic minor certificate

Let $\mathcal X$ be the set of nine-element subsets of $[27]$, so

$$
M=|\mathcal X|=\binom{27}{9}=4,686,825.
$$

Write $B=\sum_{S\in\mathcal X}c_Se_S$. Pair multiplication $B\wedge(-):\Lambda^9\to\Lambda^{18}$ with the top volume. Its actual alternating matrix is

$$
A(c)_{I,J}=\begin{cases}
\tau(I,J,S)c_S,&I\cap J=\varnothing,\quad S=[27]\setminus(I\cup J),\\
0,&I\cap J\ne\varnothing,
\end{cases}
$$

where $\tau(I,J,S)=\pm1$ is the exterior orientation sign. All appearances of one coefficient retain the same variable; no edge variables have been made independent.

The certificate records $21,600$ distinct ordered colors. At stage $i$, it selects every color-$S_i$ edge whose endpoints remain available, records their number $a_i>0$, and removes all their endpoints. Edges of one color form a matching because one endpoint and the color uniquely determine the other endpoint.

After the full sequence, the only three omitted support masks are

$$
15,204,758,\qquad34,180,124,\qquad79,767,577,
$$

with bit $j$ corresponding to original coordinate $j+1$. Thus the removed set $T$ has size

$$
|T|=M-3=4,686,822=2\cdot2,343,411.
$$

The retained matching has $2,343,411$ edges. The monomial

$$
\prod_{i=1}^{21600}c_{S_i}^{a_i}
$$

has coefficient exactly $+1$ or $-1$ in $\operatorname{Pf}(A_T)$. To prove uniqueness, every perfect matching of $T$ with these color multiplicities must contain all $a_1$ edges of the first color: there are exactly $a_1$ such edges available in the full initial vertex set, and all their endpoints belong to $T$. Delete them and repeat with the next color. Induction forces precisely the recorded matching. Its single Pfaffian term is a product of signs, so cannot vanish or cancel.

Consequently $\operatorname{Pf}(A_T)$ is a nonzero polynomial over $\mathbb Z$, and hence over $\mathbb C$. Its nonvanishing defines a nonempty Zariski-open set $U_{\mathrm{cert}}$ on which

$$
\operatorname{rank}A(c)\geq M-3,\qquad
\dim\operatorname{Ann}^9(B)\leq3,\qquad
\dim H_B^9\leq2. \tag{1}
$$

Here the last equality uses the one-dimensional boundary line $\mathbb CB$; every form in $U_{\mathrm{cert}}$ is nonzero. Since $M$ is odd and the matrix is alternating, the generic radical is either one- or three-dimensional. The certificate asserts the upper bound, not equality to three.

## Lower-degree vanishing from the same endpoint bound

The endpoint bound already forces the strict lower gap; this step needs no additional upstream generic-injection input.

Suppose $0\ne\alpha\in\Lambda^p\mathbb C^{27}$ satisfies $B\alpha=0$ for some $p<9$. Then

$$
\alpha\Lambda^{9-p}\mathbb C^{27}\subset\operatorname{Ann}^9(B).
$$

Multiplication by any nonzero $p$-form in degree $t$ has rank at least $\binom{27-p}{t}$. Indeed choose one nonzero coefficient supported on a $p$-set $S$, restrict source monomials to $S^c$, and project targets to those containing $S$. Only that coefficient contributes, and the resulting map is injective on $\Lambda^t\mathbb C^{S^c}$.

With $t=9-p\geq1$, this implies

$$
\dim\operatorname{Ann}^9(B)\geq\binom{27-p}{9-p}
=\binom{18+t}{t}\geq19,
$$

contradicting (1). Thus every $B\in U_{\mathrm{cert}}$ has

$$
H_B^p=0\qquad(p<9). \tag{2}
$$

## One common generic form

The accepted principal-image theorem, Section 4 of the bound source, gives a nonempty open set $U_{\mathrm{rank}}\subset\Lambda^9\mathbb C^{27}$ such that, for each fixed $B$ in that set,

$$
\dim\frac{\alpha\Lambda^8\mathbb C^{27}+B\Lambda^8\mathbb C^{27}}{B\Lambda^8\mathbb C^{27}}\geq9
\qquad\text{for every }\alpha\notin\mathbb CB. \tag{3}
$$

The quantifier is uniform over all $\alpha$ after $B$ is fixed. Its hypotheses include generic injection for $B$ and its generic line quotients; these are supplied by that accepted theorem, not inferred for every sparse certificate specialization.

The affine coefficient space is irreducible, so the two nonempty open sets $U_{\mathrm{cert}}$ and $U_{\mathrm{rank}}$ intersect. Choose one $B$ in their intersection. Let

$$
H=H_B^9,\qquad h=\dim H\leq2,\qquad Q=\Lambda^8\mathbb C^{27}.
$$

For every nonzero $[\alpha]\in H$, its coefficient evaluation is

$$
T_{[\alpha]}:Q\longrightarrow H_B^{17},\qquad
\eta\longmapsto[\eta\alpha].
$$

Because $B\alpha=0$, all values are cycles, and their rank is exactly the quotient dimension in (3). Therefore

$$
\operatorname{rank}T_{[\alpha]}\geq9. \tag{4}
$$

If $h=0$, every action is already injective. Otherwise the incidence of $([\alpha],\eta)\in\mathbb P(H)\times Q$ with $T_{[\alpha]}(\eta)=0$ has dimension at most

$$
(h-1)+\dim Q-9\leq\dim Q-8.
$$

The incidence is closed and its projection to $Q$ is closed because $\mathbb P(H)$ is projective. It is therefore a proper closed subset of $Q$. For every $\eta$ outside it, the single action

$$
\eta:H_B^9\longrightarrow H_B^{17}
$$

is injective. This conclusion requires neither a basis of the endpoint cohomology nor independently adjustable matrix entries.

## Dimension twenty-eight

Set $V_{28}=\mathbb C^{27}\oplus\mathbb Cz$ and choose

$$
C=B+z\wedge\eta\in\Lambda^9V_{28}
$$

with $B$ and $\eta$ as above. The actual wedge differential on $x+z\wedge y$ is

$$
C\wedge(x+z\wedge y)=B\wedge x+z\wedge(\eta\wedge x-B\wedge y).
$$

It yields the exact cohomology sequence

$$
H_B^{p-9}\xrightarrow{\eta}H_B^{p-1}\longrightarrow H_C^p
\longrightarrow H_B^p\xrightarrow{\eta}H_B^{p+8}.
$$

Using (2), all $H_C^p$ vanish for $p<9$. At $p=9$, $H_B^8=0$ identifies

$$
H_C^9\cong\ker\bigl(\eta:H_B^9\longrightarrow H_B^{17}\bigr)=0.
$$

Perfect top pairing gives $h_C^p=h_C^{28-p}$, so $H_C^p=0$ also for $p\geq19$. This actual form has cohomology supported in

$$
10\leq p\leq18,
$$

which is exactly the integer part of the closed GCW interval $[9.5,18.5]$ for $(N,q)=(28,9)$. Each required vanishing is an open rank condition, so their finite intersection is a nonempty Zariski-open dense subset of the full coefficient space. Hence $\mathrm{GCW}_{28,9}$ holds. The fixed conjecture's Euler-index identity then gives $\mathrm{RC}_{28,9}$ with the required multiplicities in every nonzero-index residue.

## Dimension twenty-nine

Extend the actual witness $C$ by a free spectator $w$. Its cohomology is

$$
H_C^p(V_{28}\oplus\mathbb Cw)
\cong H_C^p(V_{28})\oplus w\wedge H_C^{p-1}(V_{28}).
$$

The support is contained in $10\leq p\leq19$, precisely the closed GCW window for $(N,q)=(29,9)$. Openness yields $\mathrm{GCW}_{29,9}$ and hence $\mathrm{RC}_{29,9}$ on a nonempty full-parameter-space open set. The possible endpoint groups at degrees ten and nineteen belong to the zero-index residue and are allowed.

Additional free spectators preserve vanishing in degree nine, giving generic $H_C^9=0$ in every dimension $N\geq28$. They do not prove the full moving GCW window in all larger dimensions. In particular the next new lower degree is ten at $N=30$.
