# Odd auxiliary witnesses do not lift to higher order

Date: 2026-10-06. Author: Lacia (`/root/critical_pfaffian`). Status: complete analytic specialization of the accepted uniform primitive parity theorem, prepared for fresh whole-source review. The parent requested a comparison with the accepted even-auxiliary stability theorem and then asked whether a strong nineteen-variable nonic seed with thirteen auxiliaries could close dimension thirty-two. Contributor `/root/upstream_map` identified the decisive odd primitive blocks; `/root/critical_pfaffian/invariant_test` independently checked the full tables and closure argument. These are contributor checks. No exterior matrix, coefficient candidate, rank trial, certificate replay, aggregate edit, or earlier frozen-source edit was performed. The Markdown style skill is applied.

## Result

The accepted eleven-variable septic witness does not extend to all higher odd interaction orders through the complete one-quadratic coefficient family. Neither can a successful fifteen-variable septic witness. For every odd $q\ge9$, all three auxiliary dimensions

$$
s=11,13,15
$$

have an unavoidable odd-dimensional alternating primitive block. This remains true with every permitted higher auxiliary coefficient and the linear auxiliary term present. The obstruction is to this family, conditional on the old strong full-depth premise; it is not a counterexample to generic RC.

At septic order $q=7$, the parity obstruction sets are empty. The eleven-variable positive witness is already accepted through its complete review. The fifteen-variable positive witness is still treated as conditional on its separate complete review at the time of this note. Empty parity at thirteen variables does not certify a witness, and the recorded failed specialization there is not a generic nonexistence result.

The proposed nonic route from an independently strong nineteen-variable seed to dimension thirty-two with thirteen auxiliaries also fails in this complete family. Its global smaller critical map has even size $11628$, but a required primitive alternating block has odd size $299$. The nineteen-variable strong seed is a separate, parity-allowed existence problem; the accepted depth theorem would give it depth three if its independent strong existence were supplied.

## Complete family and required window

Let

$$
q=2h+3\ge7,\qquad
n=2m+q-2,\qquad m\ge1,
$$

and suppose an actual pair $(D,L)$ is strong of full quadratic depth $h$, with $D\in\Lambda^qV$ and $\dim V=n$. Its complete paired string list is

$$
\text{bottoms }m+j,m+j+1,\qquad
r=h+1-j,\qquad 0\le j\le h.
\tag{1}
$$

Write $a_j(m)>0$ for the multiplicity of each of the two strings in row $j$. Strict positivity, and the dependence of these multiplicities only on $q,m$, are part of the accepted [uniform model theorem](odd-q-quadratic-model-reduction.md) and its [complete review](odd-q-quadratic-model-reduction-review.md).

Let $s=2k+1$, $\dim X=s$. The full permitted family is

$$
F=D+\sum_{\ell=0}^{\min(h,k-1)}L^{h-\ell}A_{2\ell+3}
+L^{h+1}\eta_1,
\qquad
A_{2\ell+3}\in\Lambda^{2\ell+3}X,\quad \eta_1\in X.
\tag{2}
$$

In particular the top auxiliary coefficient $A_s$ is included whenever $q\ge s$. Coefficients of exterior degree above $s$ are identically zero. Every coefficient in (2) is an actual exterior form and the same $L$ appears throughout.

On a string of length $r$, the exact model is

$$
R_r\otimes\Lambda X,\qquad
R_r=\mathbf C[t]/(t^r),\quad |t|=2,
\qquad
\delta_h=\sum_{\ell=0}^{\min(h,k-1)}t^{h-\ell}A_{2\ell+3}.
\tag{3}
$$

The linear term has vanished because $t^{h+1}=0$ on every old string. This is a consequence of the exact one-operator theorem applied to the entire family, not a truncation of a transfer series. The common old-parity sign on a string does not affect kernels.

The ambient dimension is $N=2m+q+2k-1$, and the required integer GCW interval is

$$
[m+k,m+q+k-1].
\tag{4}
$$

Equivalently, on the smaller symplectic model of dimension $q-3+s$, the required support is the stronger interval $[k,k+q-2]$. Ordinary GCW on that odd-dimensional smaller space would permit two extra endpoints and is insufficient.

## Square primitive map and cohomology bound

At the last excluded lower degree

$$
p_-=m+k-1,
$$

the string beginning at $m+j$ has virtual source degree

$$
d_j=k-1-j,
\qquad
E_{h,j}=\bigoplus_{0\le i<r}t^i\Lambda^{d_j-2i}X,
\qquad r=h+1-j.
\tag{5}
$$

Negative exterior degrees contribute zero. The Frobenius top of $R_r\otimes\Lambda X$ has degree

$$
T=s+2(r-1)=q+2d_j.
$$

Consequently multiplication by $\delta_h$ from degree $d_j$ is square through the perfect top pairing. For $u,v\in E_{h,j}$, put

$$
B_{h,j}(u,v)=[t^{r-1}\operatorname{vol}_X](u\delta_hv).
$$

Graded commutativity gives

$$
B_{h,j}(v,u)=(-1)^{d_j}B_{h,j}(u,v).
\tag{6}
$$

Its dimension is

$$
M_{h,j}(k)=\sum_{i=0}^{\min(h-j,\lfloor d_j/2\rfloor)}
\binom{2k+1}{d_j-2i}.
\tag{7}
$$

Thus odd $d_j$ and odd $M_{h,j}(k)$ force a nonzero kernel, independently of all actual coefficients.

For $k=5,6,7$ and $q\ge7$, the incoming physical degree is

$$
p_--q=m+k-1-q<m.
$$

There is no incoming model boundary. Every forced block kernel survives in actual cohomology. Independent strings contribute additively with multiplicity $a_j(m)$. Set

$$
J_{h,k}=\{j:0\le j\le\min(h,k-1),\ d_j\text{ odd},\ M_{h,j}(k)\text{ odd}\}.
$$

The accepted parity theorem therefore gives

$$
\boxed{
h_F^{m+k-1}=h_F^{m+q+k}
\ge\sum_{j\in J_{h,k}}a_j(m).}
\tag{8}
$$

The equality is actual exterior duality, since the two degrees sum to $N$. Both degrees are one step outside (4).

## Exact parity table

All binomial values below are dimensions of source spaces; no multiplication rank is evaluated.

| Auxiliary dimension | Septic $h=2$ | Nonic $h=3$ | $h=4$ | Every $h\ge5$ |
| --- | --- | --- | --- | --- |
| $s=11$ | $J=\varnothing$ | $J=\{3\}$ | $J=\{3\}$ | $J=\{3\}$ |
| $s=13$ | $J=\varnothing$ | $J=\{2\}$ | $J=\{2,4\}$ | $J=\{2,4\}$ |
| $s=15$ | $J=\varnothing$ | $J=\{1,3\}$ | $J=\{1\}$ | $J=\{1,5\}$ |

For eleven auxiliaries, only $j=1,3$ have odd tested degree. Row $j=1$ has dimension $\binom{11}{3}+\binom{11}{1}=176$ for every $h\ge2$. Row $j=3$ first appears at $h=3$ and has source $X$ of dimension eleven. Its differential is exactly

$$
X\longrightarrow t^{r-1}\Lambda^{10}X,
\qquad x\longmapsto t^{r-1}A_9x,
\qquad r=h-2.
\tag{9}
$$

Higher auxiliary coefficients vanish on this source by exterior degree. Hence, for every $q\ge9$,

$$
\boxed{h_F^{m+4}=h_F^{m+q+5}\ge a_3(m)>0.}
\tag{10}
$$

For thirteen auxiliaries, the alternating rows are $j=0,2,4$. Row zero has even dimension $1287+286+13=1586$ throughout $h\ge2$. Row two has dimension $286$ at $h=2$ and $286+13=299$ for every $h\ge3$. Row four first appears at $h=4$ with dimension thirteen. Thus

$$
h_F^{m+5}=h_F^{m+q+6}\ge
\begin{cases}
a_2(m),&q=9,\\
a_2(m)+a_4(m),&q\ge11.
\end{cases}
\tag{11}
$$

For fifteen auxiliaries, the alternating rows are $j=1,3,5$. Their complete changes are

$$
\begin{array}{c|c|c|c}
j&d_j&\text{first source}&\text{later source}\\ \hline
1&5&\binom{15}{5}+\binom{15}{3}=3458\quad(h=2)
&3458+15=3473\quad(h\ge3)\\
3&3&\binom{15}{3}=455\quad(h=3)
&455+15=470\quad(h\ge4)\\
5&1&15\quad(h=5)&15\quad(h\ge5).
\end{array}
$$

Consequently

$$
\boxed{
h_F^{m+6}=h_F^{m+q+7}\ge
\begin{cases}
a_1(m)+a_3(m),&q=9,\\
a_1(m),&q=11,\\
a_1(m)+a_5(m),&q\ge13.
\end{cases}}
\tag{12}
$$

This proves permanent failure at all $q\ge9$ for each of the three auxiliary dimensions. It does not assert that (8) is the exact defect dimension; additional kernels may exist.

## Every newly appearing component

The source change, rather than a missing coefficient specialization, prevents the septic lift. The following tables retain the scalar components as well as the odd vector components responsible for the obstruction. Each listed source is permanent once its final entry appears.

At $s=11$:

| Deficit $j$ | Source at first occurrence or at $h=2$ | Additional component |
| --- | --- | --- |
| $0$ | $\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbf C$, dimension $386$ at $h=2$ | None |
| $1$ | $\Lambda^3X\oplus tX$, dimension $176$ at $h=2$ | None |
| $2$ | $\Lambda^2X$, dimension $55$ at $h=2$ | $t\mathbf C$ at $h=3$, giving $56$ |
| $3$ | $X$, dimension $11$ at $h=3$ | None |
| $4$ | $\mathbf C$, dimension $1$ at $h=4$ | None |

At $s=13$:

| Deficit $j$ | Source at first occurrence or at $h=2$ | Additional component |
| --- | --- | --- |
| $0$ | $\Lambda^5X\oplus t\Lambda^3X\oplus t^2X$, dimension $1586$ at $h=2$ | None |
| $1$ | $\Lambda^4X\oplus t\Lambda^2X$, dimension $793$ at $h=2$ | $t^2\mathbf C$ at $h=3$, giving $794$ |
| $2$ | $\Lambda^3X$, dimension $286$ at $h=2$ | $tX$ at $h=3$, giving $299$ |
| $3$ | $\Lambda^2X$, dimension $78$ at $h=3$ | $t\mathbf C$ at $h=4$, giving $79$ |
| $4$ | $X$, dimension $13$ at $h=4$ | None |
| $5$ | $\mathbf C$, dimension $1$ at $h=5$ | None |

At $s=15$:

| Deficit $j$ | Source at first occurrence or at $h=2$ | Additional component |
| --- | --- | --- |
| $0$ | $\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X$, dimension $6475$ at $h=2$ | $t^3\mathbf C$ at $h=3$, giving $6476$ |
| $1$ | $\Lambda^5X\oplus t\Lambda^3X$, dimension $3458$ at $h=2$ | $t^2X$ at $h=3$, giving $3473$ |
| $2$ | $\Lambda^4X$, dimension $1365$ at $h=2$ | $t\Lambda^2X$ at $h=3$, giving $1470$; $t^2\mathbf C$ at $h=4$, giving $1471$ |
| $3$ | $\Lambda^3X$, dimension $455$ at $h=3$ | $tX$ at $h=4$, giving $470$ |
| $4$ | $\Lambda^2X$, dimension $105$ at $h=4$ | $t\mathbf C$ at $h=5$, giving $106$ |
| $5$ | $X$, dimension $15$ at $h=5$ | None |
| $6$ | $\mathbf C$, dimension $1$ at $h=6$ | None |

The symmetric scalar additions do not themselves force singularity, but they invalidate an argument that silently identifies the old and new sources. At $s=15,j=1$, the new $t^2X$ is decisive: the odd-degree source changes from an even dimension to an odd dimension, so no choice of the new coefficients can repair it.

## Why the even-auxiliary stability proof does not transfer

The accepted [even-auxiliary theorem](odd-q-larger-auxiliary-extension.md) and its [complete review](odd-q-larger-auxiliary-extension-review.md) require, for a block lifted from an old parameter $h_0$,

$$
r_0=h_0+1-j>\left\lfloor\frac{d_j}{2}\right\rfloor.
\tag{13}
$$

This says that the old source already contains every possible component of the tested total degree. Only then does $\delta_h=t^{h-h_0}\delta_{h_0}$ identify the new map with the old map followed by an injective target shift. Enlarging $R_{r_0}$ may otherwise introduce real source components that the shifted old map does not control.

Starting at septic $h_0=2$, the eleven-variable rows $j=0,1$ meet (13), but row $j=2$ does not. More decisively, row $j=3$ does not yet exist at all. At fifteen variables none of the three septic rows satisfies (13): their lengths are $3,2,1$, while their tested degrees are $6,5,4$. The new scalar and vector components are those listed above.

One could still hope to establish all finitely many enlarged maps separately and then use stabilization. That is impossible here because the complete new rank-open condition is empty for the odd alternating blocks. A finite intersection of opens cannot remove an identically singular required block. The obstruction persists after full source stabilization and after all top auxiliary coefficients have become available.

## Extension to arbitrary old coefficients

Fix $q,m$ and suppose at least one old strong full-depth pair exists. Such pairs form a nonempty open of the full irreducible $(D,L)$ parameter space. Strongness fixes the cohomology dimensions by residue Euler characteristics; the finitely many depth injections are open maps of the corresponding cohomology bundles. The accepted uniform theorem supplies this parameter-space argument.

For every good pair and every auxiliary tuple, (10), (11), or (12) holds. For every parameter value, good or otherwise,

$$
h_F^p=\dim\Lambda^p(V\oplus X)
-\operatorname{rank}d_{p-q}(F)-\operatorname{rank}d_p(F).
$$

The rank sum is the rank of a polynomial block-diagonal matrix, so $h_F^p\ge b$ is closed. The dense good-pair product therefore extends each bound to every old $D,L$ and every permitted auxiliary tuple in those same dimensions. This does not extend the string decomposition or the no-incoming statement to bad old pairs; the rank formula retains both differentials there.

If existence of an old good pair is missing, this closure step is conditional. The primitive-block obstruction already proves that any such pair, if supplied, would fail through (2). Neither statement obstructs arbitrary ambient $q$-forms, a second independent old operator, or other mixed old coefficients.

## The proposed nineteen-variable nonic route

For $q=9$, a strong form on nineteen variables has bottom $m=6$, support $[6,13]$, and critical map

$$
D:\Lambda^5\mathbf C^{19}\longrightarrow\Lambda^{14}\mathbf C^{19}.
\tag{14}
$$

There is no incoming degree at the critical source. The perfect top pairing is alternating of size $\binom{19}{5}=11628$, which is even. Thus parity does not forbid the unrestricted strong seed. Nonsingularity of (14) would give lower injection through degree five by right-wedging, and duality would give the upper vanishing. It is exactly the independent strong-existence prerequisite, not a consequence of even size.

The accepted seventeen-variable nonic pair has strong bottom five and depth three. Its critical source is degree four; the critical source degree must not be substituted for the cohomology bottom. Adding two variables gives

$$
d=1,\qquad h=3,\qquad q=9,\qquad d+2h=7\le8=q-1.
$$

For the three weighted cones at target bottom six, the source degrees are $6,7,8$, the powers are $3,2,1$, and the cokernel targets at the spectator point are

$$
5+1+6-9-i=3-i,\qquad i=0,1,2.
\tag{15}
$$

These are $3,2,1$, all below the actual old bottom five. Hence the accepted depth theorem applies if a strong nineteen-variable target independently exists. Intersecting its strong open with the three weighted-cone opens gives a single rank-eighteen quadratic and an actual strong target with

$$
L^3:H^6\hookrightarrow H^{12},\qquad
L^2:H^7\hookrightarrow H^{11},\qquad
L:H^8\hookrightarrow H^{10}.
\tag{16}
$$

No depth is claimed for a particular prospective torus witness, and no nineteen-variable strong existence is supplied here.

Even granting (14)--(16), thirteen auxiliaries cannot close dimension thirty-two. The four primitive critical source spaces have dimensions

$$
1586,\quad794,\quad299,\quad78
\tag{17}
$$

at deficits $j=0,1,2,3$. The $j=2$ block is the alternating pairing on

$$
\Lambda^3X\oplus tX,\qquad \dim X=13,
$$

of odd dimension $299$. For the hypothetical old strong pair, the first-half cohomology dimensions and their successive differences are

$$
(h^6,h^7,h^8,h^9)=(23256,49419,75411,92358),
$$

$$
(a_0,a_1,a_2,a_3)=(23256,26163,25992,16947).
$$

They follow directly from the alternating binomial Euler sums. Formula (11) yields

$$
\boxed{h_F^{11}=h_F^{21}\ge25992,}
\tag{18}
$$

outside the required $[12,20]$ window. Under the independent old-seed existence premise, closure extends this bound to all old nineteen-variable coefficients in family (2).

The smaller symplectic model makes the distinction from (14) explicit. It has $W\oplus X$ of dimension $6+13=19$, but its coefficients have the restricted form

$$
C'=A_9+\omega A_7+\omega^2A_5+\omega^3A_3.
\tag{19}
$$

The symplectic primitive multiplicities at deficits $0,1,2,3$ are $1,6,14,14$. The full critical source dimension decomposes as

$$
11628=1586+6\cdot794+14\cdot299+14\cdot78.
$$

The primitive direct decomposition preserves the differential in (19). Its odd $299$ block therefore gives at least fourteen degree-five kernel vectors for every coefficient choice, despite the even total dimension. Since $5<9$, they are not boundaries. This obstructs (19), not the unrestricted nineteen-variable problem (14).

## Combinatorial size of the separate seed problem

For orientation only, give the nineteen coordinates weights $-9,-8,\ldots,9$. A weight-zero actual nonic has

$$
[z^9x^0]\prod_{a=-9}^{9}(1+zx^a)=2934
$$

available coefficients. Its alternating critical pairing pairs source weight $w$ with weight $-w$. The source multiplicities are

$$
c_w=[z^5x^w]\prod_{a=-9}^{9}(1+zx^a),\qquad c_{-w}=c_w.
$$

For weights $w=0,\ldots,35$, their list is

$$
\begin{aligned}
&(414,414,408,402,390,379,362,346,325,306,283,262,\\
&238,217,194,174,152,134,115,99,83,70,57,47,37,30,\\
&23,18,13,10,7,5,3,2,1,1).
\end{aligned}
$$

Thus a torus-restricted criterion would retain thirty-six square blocks, the zero block being alternating of even size $414$. The largest block is $414$, the sum of retained squared sizes is $1821813$, and the sum of cubes is $627028503$. Over any chosen finite field with entries stored in two bytes, the raw retained arrays would occupy $3643626$ bytes. This is only a representation size; it is not a process-memory or runtime claim.

These counts came from enumerating exterior subsets and their weight sums. No coefficient values, matrix entries, determinants, or ranks were generated. Every block would have to pass for a future torus certificate, and parity alone supplies no such success. The present route obstruction removes the proposed thirteen-auxiliary application even if this separate seed were later established.

## Frozen dependency and scope

| Source | SHA-256 | Complete review SHA-256 |
| --- | --- | --- |
| [Uniform one-quadratic model](odd-q-quadratic-model-reduction.md) | `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef` | `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0` |
| [Even-auxiliary stability theorem](odd-q-larger-auxiliary-extension.md) | `0a8e625aaaed60cabcbbfc5c5cbd38985ddf11a762820674af4afe476dd35673` | `6b8af5316fc969a5296682ebb5c36f4890708cb644cee9f78585a6bfec99e23a` |
| [Nonic seed and exact-operator assembly](nonic-seed-bridge.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| [General depth theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md) | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| [Accepted eleven-variable septic source](septic-eleven-auxiliary-extension.md) | `d4849dec68eb0da259cf75e15890049b0af096d255dd03af46feb2ef4f9658ab` | `55d802260b71efecc3fb8edf46ad83e673a5cb9db144ff2da9e34698dd95abe5` |

The parity obstruction uses only the accepted uniform model and its complete review. The separate depth prerequisite imports the already accepted seventeen-variable strong/full-depth pair through the nonic assembly and its complete review; it supplies no new strong seed. The eleven-variable positive result is context for why a stability lift was considered, rather than a premise of the obstruction. No fifteen-variable certificate is a premise of any negative result in this note.

The new conclusion is the complete specialization and its precise limit: within the full one-quadratic family, the septic witnesses at eleven or fifteen auxiliaries cannot be stabilized to any $q\ge9$. The analogous thirteen-variable nonic proposal also fails. These statements leave unrestricted strong-seed existence, two-operator constructions, and full universal RC unresolved.
