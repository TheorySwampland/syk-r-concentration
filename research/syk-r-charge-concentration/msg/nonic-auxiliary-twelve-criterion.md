# Nonic auxiliary twelve criterion

Date: 2026-10-06. Contributor: Lacia. This note proves analytic existence of genuine auxiliary forms satisfying the twelve-variable low-degree criterion. It checks all source components and signs independently. It contributes to the construction and is not a final independent review of the assembled dimension-37 result. No numerical probe is used.

## Model and required degree

Let $\dim X=12$, let $\deg t=2$, and let $R_r=\mathbb C[t]/(t^r)$. For actual exterior forms

$$
\tau\in\Lambda^9X,\qquad\sigma\in\Lambda^7X,
\qquad\rho\in\Lambda^5X,\qquad\Psi\in\Lambda^3X,
$$

put $\delta=\tau+t\sigma+t^2\rho+t^3\Psi$. The odd exterior degrees and even degree of $t$ give $\delta^2=0$.

Assume the base module has the possible shifted strings

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

On a string of shift $a$, relative degree $d$ means total degree $a+d$, with source

$$
M_r^d=\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X.
$$

For total degrees at most thirteen, the full requirement is:

| Shift $a$ | Length $r$ | Relative degree $d$ |
| --- | ---: | --- |
| 9 | 4 | $0,1,2,3,4$ |
| 10 | 4 | $0,1,2,3$ |
| 10 | 3 | $0,1,2,3$ |
| 11 | 3 | $0,1,2$ |
| 11 | 2 | $0,1,2$ |
| 12 | 2 | $0,1$ |
| 12 | 1 | $0,1$ |
| 13 | 1 | $0$ |

Unlike the ten-variable criterion, the string beginning in degree thirteen now contributes a source. There are still no incoming terms: a degree-nine incoming differential would begin in total degree at most four, whereas every string begins in degree at least nine.

## Four map criterion

Multiplication is on the left. If the tensor convention orders the base before the auxiliary exterior factor, its only additional sign is the common scalar $(-1)^a$ on a string beginning in degree $a$: every auxiliary coefficient has odd degree and the powers of $t$ are even. There is no alternating sign between the following rows.

The four maximal relative degrees are $(r,d)=(1,1),(2,2),(3,3),(4,4)$. Their maps are

$$
\begin{aligned}
J_1:&\quad X\longrightarrow\Lambda^{10}X,
&x&\longmapsto\tau\wedge x;\\
J_2:&\quad\Lambda^2X\oplus t\mathbb C\longrightarrow\Lambda^{11}X\oplus t\Lambda^9X,
&(\alpha,c)&\longmapsto(\tau\wedge\alpha,\sigma\wedge\alpha+\tau c);\\
J_3:&\quad\Lambda^3X\oplus tX\longrightarrow\Lambda^{12}X\oplus t\Lambda^{10}X\oplus t^2\Lambda^8X,
&(\alpha,\beta)&\longmapsto(\tau\wedge\alpha,
\sigma\wedge\alpha+\tau\wedge\beta,
\rho\wedge\alpha+\sigma\wedge\beta);\\
J_4:&\quad\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbb C
\longrightarrow t\Lambda^{11}X\oplus t^2\Lambda^9X\oplus t^3\Lambda^7X,
&(\alpha,\beta,c)&\longmapsto(\sigma\wedge\alpha+\tau\wedge\beta,
\rho\wedge\alpha+\sigma\wedge\beta+\tau c,
\Psi\wedge\alpha+\rho\wedge\beta+\sigma c).
\end{aligned}
$$

Their respective source and target dimensions are

$$
12\to66,\qquad67\to232,\qquad232\to562,\qquad562\to1024.
$$

In particular, $J_3$ includes the $t^0\Lambda^{12}X$ row $\tau\wedge\alpha$. This row is nonzero in principle in twelve auxiliary dimensions. The witness below already proves injectivity from its other two rows, so retaining this additional row only strengthens the conclusion. For $J_4$, the $t^0\Lambda^{13}X$ row vanishes by dimension.

For each fixed $r$, injectivity in the maximal listed relative degree $D$ implies all the lower required injections. If $0\ne x=\sum_i t^ix_i$ in a lower degree $d$ were killed, choose a nonzero $x_i$ and an auxiliary monomial $u$ of degree $D-d$ with $x_i\wedge u\ne0$. This is possible because its final exterior degree is $D-2i\le4<12$. Then $x\wedge u\ne0$ but $\delta(x\wedge u)=0$, a contradiction. Thus the table is equivalent to simultaneous injectivity of these four maps.

## Elementary open condition

There exist $\sigma\in\Lambda^7X$ with $\sigma\wedge-:\Lambda^2X\to\Lambda^9X$ injective. For any fixed nonzero $a\in\Lambda^2X$, choose a basis with

$$
a=e_0\wedge e_1+a',\qquad a'\in\Lambda^2W,\quad\dim W=10.
$$

The linear map $\sigma\mapsto a\wedge\sigma$ has rank at least $\binom{10}{7}=120$: restriction to $\Lambda^7W$ followed by projection to $e_0\wedge e_1\wedge\Lambda^7W$ is injective. The bad incidence of pairs $([a],\sigma)$ with $a\wedge\sigma=0$ therefore has dimension at most

$$
\dim\mathbb P(\Lambda^2X)+\dim\Lambda^7X-120
=65+792-120=737<792.
$$

Its projection is a proper subset of $\Lambda^7X$. Therefore degree-two injectivity holds on a nonempty open set of seven-forms. This also follows from accepted GCW at $(N,q)=(12,7)$, but that dependency is unnecessary here.

There also exist $\tau\in\Lambda^9X$ with $\tau\wedge-:X\to\Lambda^{10}X$ injective. Choose a basis and let the covariant three-form

$$
G=e^0\wedge e^1\wedge e^2
+e^3\wedge e^4\wedge e^5
+e^6\wedge e^7\wedge e^8
+e^9\wedge e^{10}\wedge e^{11}
$$

be the volume dual of $\tau$. Its twelve contraction images have distinct supporting coordinate pairs, so $x\mapsto\iota_xG$ is injective. Volume duality gives the asserted injection for $\tau$. It follows that this is another nonempty open condition.

## Hardest map

Use accepted cubic GCW at $(N,q)=(12,3)$, whose scope is recorded in the [input guide](../input/README.md), to choose $\Psi\in\Lambda^3X$ satisfying

$$
\ker(\Psi\wedge-:\Lambda^4X\to\Lambda^7X)=\Psi\wedge X,
\qquad
\Psi\wedge-:\Lambda^2X\to\Lambda^5X\text{ injective}.
$$

The cubic closed window is $[9/2,15/2]$, so degrees two and four lie outside it. Top-wedge duality then gives surjectivity of

$$
\Psi\wedge-:\Lambda^7X\longrightarrow\Lambda^{10}X.
$$

In even dimension twelve, the space $\Lambda^{10}X$ contains forms $F$ for which $F\wedge-:X\to\Lambda^{11}X$ is injective. Under volume duality, this map is contraction by an alternating two-form on $X$, and one can choose that two-form nondegenerate. This parity check matters: the corresponding alternating matrix has even order twelve.

Consequently the condition

$$
(\sigma\wedge\Psi)\wedge-:X\longrightarrow\Lambda^{11}X
\quad\text{injective}
$$

is a nonempty open condition on $\sigma$: the map $\sigma\mapsto\sigma\wedge\Psi$ is surjective, and its target contains the nonempty nondegeneracy open just described. Intersect it with the nonempty open where $\sigma\wedge-:\Lambda^2X\to\Lambda^9X$ is injective. Both conditions can therefore hold for the same $\sigma$.

They automatically imply $\sigma\notin\Psi\wedge\Lambda^4X$. Indeed, membership would give $\sigma\wedge\Psi=0$ because $\Psi^2=0$, contradicting nondegeneracy. Thus the separately proposed exclusion from $\Psi\wedge\Lambda^4X$ is valid but redundant. Its properness also follows directly from $\dim(\Psi\wedge\Lambda^4X)=495-12=483<792$.

Set $\rho=0$ and let $\tau$ be arbitrary. If $J_4(\alpha,\beta,c)=0$, its final row is

$$
\Psi\wedge\alpha+\sigma c=0.
$$

The exclusion just established forces $c=0$, and the cubic kernel identity gives $\alpha=\Psi\wedge a$ for some $a\in X$. The second row reduces to $\sigma\wedge\beta=0$, so $\beta=0$. The first row then gives $\sigma\wedge\Psi\wedge a=0$, and its nondegeneracy forces $a=0$. Hence $J_4$ is injective.

## Remaining map

For $J_3$, set $\sigma=0$. Accepted GCW at $(N,q)=(12,5)$ supplies a five-form $\rho$ with $\rho\wedge-:\Lambda^3X\to\Lambda^8X$ injective: degree three lies below its closed window $[7/2,17/2]$, and there is no incoming degree. Choose $\tau$ with the degree-one injectivity proved above. The second and third rows of $J_3$ become $\tau\wedge\beta$ and $\rho\wedge\alpha$ and force $\beta=\alpha=0$. Its additional first row causes no restriction on this reasoning. The form $\Psi$ is arbitrary for this witness.

For $J_2$, choose $\sigma$ with degree-two injectivity and then choose

$$
\tau\notin\sigma\wedge\Lambda^2X.
$$

This is possible because that image has dimension 66 inside the 220-dimensional $\Lambda^9X$. The second row $\sigma\wedge\alpha+\tau c=0$ then forces $c=\alpha=0$, independently of the first row. The forms $\rho,\Psi$ are arbitrary for this witness.

For $J_1$, take any $\tau$ from the explicit degree-one injectivity open above.

## Common actual tuple

All four rank conditions are polynomial open conditions on the same irreducible affine space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

Each has been proved nonempty. Their finite intersection is therefore nonempty, yielding one common tuple of actual coefficient forms satisfying every required injection. Using $\rho=0$ for the $J_4$ witness and $\sigma=0$ for the $J_3$ witness is legitimate: those different choices establish nonemptiness of opens in the same parameter space, not simultaneous restrictions on the final tuple.

Thus the analytic criterion is achieved without constructing a large matrix. The external generic dependencies are only cubic GCW at $(12,3)$ and quintic GCW at $(12,5)$, both within the accepted input ranges. The other injectivity conditions were proved directly.

## Assembly boundary

Provided the one-quadratic formality and the specified base-string decomposition identify the actual corrected differential with this model, the common tuple proves vanishing in all total degrees at most thirteen. For a nonic form in dimension $25+12=37$, top-wedge duality then gives vanishing above degree twenty-three. This is the closed window $[14,23]$ at $(N,q)=(37,9)$.

Those formality and base-string premises remain separate assembly responsibilities. A mathematical subreview independently checked the full table, the previously omitted $\tau\alpha$ row, all four dimensions, the signs, the incidence argument, and the open-set intersection. No hidden compatibility obstruction was found. No prior artifact or input was modified, and no numerical probe or commit was performed by this contributor.
