# Review of the longest weighted block even port

Date: 2026-10-06. Reviewer: Lacia, /root/critical_pfaffian/q9_schur_criterion. **PASS for the complete frozen source, without correction.**

The actual coefficient $(t+Q)^r$ gives the claimed endpoint isomorphism for every $r\ge2$, with the cubic case valid separately. This supplies an explicit individual longest-block advance from six to eight exterior variables. The stated obstruction to another advance using one even primary action alone, the shorter-block failure of this tuple, and the cubic semistability and noncommuting-coefficient comparison are all justified. No simultaneous all-block extension or new physical concentration range is established.

## Source binding and independence

The complete [source](longest-weighted-block-even-port.md) was read after freeze at SHA-256

    799e83a17957c7a987b42bb86a85dc0ae2a3c3ef7818fd46a1d65d28f0d856fd

All five direct premise and review files were read in full, and their current hashes match the source:

| Source or review | SHA-256 |
| --- | --- |
| [Common-kernel source](two-variable-common-kernel-progress.md) | a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345 |
| [Common-kernel review](two-variable-common-kernel-review.md) | c3eeafdb1626448de317be8154212f6686248413894dd105072b4395ea2c574e |
| [Quadratic-depth source](two-variable-quadratic-depth-obstruction.md) | 30a208c129d5b7310e38b18b0f45454e3f19411bad6bd8dec6688590ffd07a4c |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | 325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb |
| [Even-auxiliary review](even-auxiliary-induction-review.md) | e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1 |

The accepted common-kernel package already gives the old weighted tuple and a different, mixed-power odd coefficient that advances the same individual block for $r\ge2$. The quadratic-depth package already gives the conditional power-cone advance, the fixed-quadratic inheritance obstruction, and the cubic cross-quadratic isomorphism. The accepted two-variable criterion retains all incoming boundaries and the actual secondary operation. Those results are used at their stated scopes; the new source correctly credits them.

This reviewer did not derive, draft, or developmentally check the new source. Its named author, parent, and contributing checkers are not counted as fresh reviewers. A newly delegated uninvolved component reviewer, longest_even_port_check, independently checked the endpoint quotient, signs, power witness, support advance, parity obstruction, and shorter truncation, returning PASS without correction. This reviewer independently checked the complete source, including the cubic comparison, and the full direct dependency assembly.

Verification used analytic exterior algebra, the exact cone sequence, and hash checks only. No differential matrix construction, numerical rank or determinant trial, count replay, historical certificate replay, or generator inspection was performed. The Markdown style skill was applied to this report. Only this review was written; the source, earlier review, aggregate, and input files were preserved, and no commit was made.

## Actual old cohomology and endpoint pairing

For $r\ge2$, the multiplier $\delta=t^{r-1}\sigma$ has degree $2r+1=q$ in $M_r=R_r\otimes\Lambda(A\oplus B)$. It is nonzero on degree zero. On degree one, the $A$ and $B$ inputs have images in the distinct exterior bidegrees $(1,3)$ and $(3,1)$, with each component injective. Thus $U^0=U^1=0$.

The top coefficient functional has degree $\nu=2r+4$. Its perfect pairing descends to cohomology: a boundary multiplied by a cycle is literally zero, and the image/kernel adjoint relation gives nondegeneracy. Duality then yields the stated support containment $[2,2r+2]$.

In degree two, the cross forms $V=A\wedge B$ are killed by both volume terms. The pure $t$ class is killed by truncation. Multiplication by $\sigma$ is injective on each of $\Lambda^2A$ and $\Lambda^2B$, with outputs in distinct bidegrees. Since the incoming degree $2-q$ is negative,

$$
U^2=V\oplus\mathbb Ct,\qquad \dim U^2=9+1=10.
$$

At the other endpoint, degree considerations give exactly

$$
M_r^{2r+2}=t^{r-1}\Lambda^4X\oplus t^{r-2}\Lambda^6X.
$$

Every element is closed. The entire incoming source is $M_r^1=X$, whose image is $t^{r-1}\sigma X$, of dimension six. Consequently the actual quotient has dimension $15+1-6=10$ and pairs perfectly with $U^2$. There is no omitted incoming summand or extra numerator component.

The fixed old-first volume convention gives

$$
S_Q(u,v)=\operatorname{tr}(UV)-\operatorname{tr}(U)\operatorname{tr}(V).
$$

Moving three interspersed $B$ factors to the right contributes the minus sign. For example, the product of three distinct diagonal cross forms has coefficient $-1$, consistent with this formula. Under coefficientwise matrix pairing, the corresponding linear operator is

$$
U\longmapsto U^{\mathsf T}-\operatorname{tr}(U)I_3.
$$

Its kernel is zero: a zero image makes $U$ scalar, and tracing gives $\operatorname{tr}(U)=3\operatorname{tr}(U)$, hence $U=0$ in characteristic zero. Thus $S_Q$ is nondegenerate. For $Q$ itself the coefficient matrix is $I_3$, so $S_Q(Q,Q)=3-9=-6$. Both the orientation and the normalization used in the power calculation are correct.

## Explicit all-order coefficient

The coefficient $P=(t+Q)^r$ is an actual allowed element of degree $q-1$. Its pure $t^r$ term vanishes in $R_r$, and its surviving terms have positive exterior degree. It commutes with $\delta$, so it induces the claimed cohomology action.

Pairing this action on $V\oplus\mathbb Ct$ with the top functional gives exactly

$$
\begin{pmatrix}
rS_Q&\binom r2 S_Q(-,Q)\\
\binom r2 S_Q(Q,-)&\binom r3 K
\end{pmatrix},
\qquad K=-6.
$$

The $V\times V$ entry requires one factor of $Q$ to reach exterior degree six; the mixed entry requires two; the $t\times t$ entry requires three. Their remaining $t$ powers are respectively $r-1$, $r-2$, and $r-3$ before multiplying the inputs. This proves the three binomial coefficients, including the zero lower-right entry at $r=2$.

The Schur complement of $rS_Q$ is

$$
\left(\binom r3-\frac{\binom r2^2}{r}\right)K
=-\frac{r(r-1)(r+1)}{12}K
=\frac{r(r-1)(r+1)}2.
$$

It is nonzero for every $r\ge2$. In particular, the mixed entry repairs the zero lower-right entry when $r=2$. Because the pairing is on the actual endpoint cohomology quotient, this proves the claimed isomorphism there. It is an explicit uniform coefficient witness, with nonvanishing proved, rather than an unresolved determinant condition.

For the three-term family with coefficients $\alpha,\beta,\gamma$, the identical calculation gives Schur complement $(\gamma-\beta^2/\alpha)K$ when $\alpha\ne0$. If $\alpha=0$, the nine-dimensional $V$ part has image of dimension at most one, so invertibility is impossible. Thus the exact criterion is $\alpha\ne0$ and $\alpha\gamma-\beta^2\ne0$. At $r=2$, omitting the last term gives precisely $\alpha\beta\ne0$. The power coefficient has the stated binomial parameters.

At $r=1$, $t$ is zero and the degree-two cohomology is the nine-dimensional cross space alone. The same $S_Q$ calculation proves the accepted cubic map $Q:U^2\to U^4$ is an isomorphism. The source correctly treats this separately rather than applying its ten-dimensional formula at $r=1$.

## Cone support and next-step limitation

The first extension $\delta+xP$ is an ordinary cone for the even action $P$. At degree two its cokernel term is zero, and its kernel term is the kernel of the proved endpoint isomorphism. Thus its degree-two cohomology vanishes. There is no cohomology below degree two before removing that endpoint. Duality for the first cone, whose top degree is $2r+5$, removes the opposite endpoint as well. Its support is therefore contained in $[3,2r+2]$.

The free exterior factor $y$ shifts this support by zero or one, giving exactly the stated containment $[3,2r+3]=[3,q+2]$. This is also the accepted two-variable criterion with primary stack $(P,0)$ and vanishing secondary action.

The output bottom dimension is computed on actual cohomology. For $r\ge2$, degree three has

$$
U^3=\ker(\sigma:\Lambda^3X\to\Lambda^6X)\oplus tX.
$$

The first map has rank one and the second summand is killed by truncation. There is no incoming degree-three map because $q\ge5$, so the dimension is $19+6=25$. At $r=1$, the kernel in $\Lambda^3X$ still has dimension 19, but the incoming line $\mathbb C\sigma$ must be removed, giving 18.

The degree-three cone sequence has left term $xU^2$: its earlier source is zero. Its right term is all of $U^3$, since the action target is above the old support. Hence the new bottom has dimension $10+25=35$ for $r\ge2$, and $9+18=27$ for $r=1$. Adjoining $y$ adds no class in that degree because the first cone has zero degree-two cohomology.

On the eight-variable weighted algebra the Frobenius top is $2r+6$. Every even coefficient of degree $q-1=2r$ pairs its degree-three endpoint action with another degree-three input. Exchanging those inputs introduces a minus sign. Thus every such pairing is alternating on dimension 35 or 27 and is singular.

The precise consequence is that no single even primary action can itself be injective at this output bottom. It does not exclude combining primary actions, nor a nonzero secondary action that repairs a common kernel. It also does not establish any centered-power statement at the other old degrees. The source preserves these distinctions.

Reducing the displayed tuple modulo $t^{r-1}$, for $r\ge2$, removes the old term and leaves a differential with exterior factor $x$. The nonzero degree-one element $x$ is then closed and has no incoming boundary. For this shorter length at eight exterior variables, the required bottom is degree two, so the reduced tuple fails its block condition. The common-space open argument permits an individual new-block witness to intersect a separately known old good locus, but it still requires successful witnesses for every remaining length. Neither that missing input nor a larger simultaneous closure is supplied here.

## Cubic semistability comparison

For the cubic sum of the two volume forms, each three-variable volume complex has cohomology in degrees one and two. Their tensor product gives the exact module

$$
U=(\Lambda^1A\oplus\Lambda^2A)\otimes
(\Lambda^1B\oplus\Lambda^2B),
$$

with dimensions $(9,18,9)$ in degrees $(2,3,4)$ and the cohomological top pairing of degree six. The exterior action generates both upper degrees from degree two. There is no vector socle in degree two: the common kernel of all wedge maps on the $A$ factor is zero. In degree three, $A$ multiplication detects the $A\otimes\Lambda^2B$ component and $B$ multiplication detects the $\Lambda^2A\otimes B$ component, independently. Their common kernel is zero. All degree-four classes are killed by vectors. Thus the claimed socle statement and the stronger-than-top-two confinement are correct.

With orthonormal exterior bases, the maps $L_i:A\to\Lambda^2A$ obey both adjoint identities with constant two. On each basis vector of $A$, exactly two $L_i$ act nontrivially; on each basis two-form, exactly its two constituent indices contribute to the other identity. The same holds for $B$.

The three $A$ actions land in the first summand of $U^3$, and the three $B$ actions land in the second. Their harmless tensor sign does not affect the adjoint sums. It follows that

$$
\sum_vT_v^*T_v=4I_{U^2},
\qquad
\sum_vT_vT_v^*=2I_{U^3}.
$$

For an arbitrary subspace $S$, put $W=XS$. The equality $P_WT_vP_S=T_vP_S$ and the Hilbert--Schmidt contraction under right multiplication by $P_S$ give

$$
4\dim S
=\sum_v\|P_WT_vP_S\|_{\rm HS}^2
\le\sum_v\|P_WT_v\|_{\rm HS}^2
=2\dim W.
$$

This proves the normalized rectangular inequality for every subspace, with no genericity restriction on $S$ and no appeal to an unverified matrix-space theorem.

Every scalar action nevertheless has a kernel. If $v=a+b$ has both components nonzero, the nonzero cross class $ab$ is killed. For a pure nonzero $a$, the kernel is $\mathbb Ca\otimes B$, of dimension three; the pure $b$ case is analogous. The zero action is immediate. These degree-two classes have no incoming cubic boundary. Thus the source has an actual principal exterior-module counterexample to the claimed scalar-injectivity implication, rather than an abstract matrix-space example.

## Explicit noncommuting amplification

In the source and target bases specified in the note, the scalar wedge matrix on $A$ has the displayed skew form. Substituting $(-F,D,-I_2)$ in its three coefficient slots gives

$$
\mathcal S=
\begin{pmatrix}
0&I_2&D\\
-I_2&0&F\\
-D&-F&0
\end{pmatrix}.
$$

Its kernel equations imply $v=-Dw$ and $u=Fw$, followed by $(FD-DF)w=0$. The displayed commutator has determinant four, so $w=u=v=0$. This is an exact symbolic inverse argument for the specified coefficients; no rank experiment is needed.

Up to the ordering of tensor factors, tensoring this map with $I_B$ is a size-two amplification of the actual $A$-coefficient subfamily of $T_v$. It injects $U^2\otimes\mathbb C^2$ into the first summand of $U^3\otimes\mathbb C^2$; the three $B$ coefficients are simply zero. Hence the larger actual family has an injective size-two amplification, while its every scalar member remains noninjective.

The comparison therefore justifies precisely the stated limit: self-duality, actual exterior-module structure, central support, socle confinement, the normalized all-subspace inequality, and this explicit amplification do not imply an injective scalar odd action. No general noncommutative-rank theorem or scalar realization principle is assumed. The successful even coefficient belongs to a different allowed action space, as the source states.

## Disposition

**PASS at SHA-256 799e83a17957c7a987b42bb86a85dc0ae2a3c3ef7818fd46a1d65d28f0d856fd, without correction.** The source supplies a positive actual endpoint mechanism for every longest weighted block at six variables and proves its one-step support consequence. It also proves the stated limitations of this output and a concrete cubic comparison separating scalar odd actions from noncommuting amplification.

The result does not give all centered powers, a repeated single-primary construction, simultaneous success for shorter blocks, or a new physical GCW/RC range. Those are separate missing assertions, not consequences of the exhibited endpoint isomorphism.
