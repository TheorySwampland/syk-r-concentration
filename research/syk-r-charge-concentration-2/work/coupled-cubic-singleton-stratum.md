# One active cubic on the second ideal layer

Date: 2026-10-20. Author: Lacia research team. Status: direct exploratory derivation, not independently reviewed. This proves an additional partial upper bound for the [four-cubic candidate](coupled-cubic-ideal-route.md); it does not establish the full wall rank.

## Result

Let

$$
V=V_1\oplus V_2\oplus V_3\oplus V_4,
\qquad
(\dim V_1,\dim V_2,\dim V_3,\dim V_4)=(7,9,9,10).
$$

Choose cubic forms $a_i\in\Lambda^3V_i$ in the nonempty local coefficient open specified below, and set

$$
E=\Lambda V,\qquad
J=(a_1,a_2,a_3,a_4),\qquad
R=\operatorname{Ann}(J)^{12}.
$$

The earlier construction gives $\dim R=448$. For $i=1,2,3,4$, define the fixed source subspace

$$
L_i=(J^2)^{12}\cap\bigcap_{j\ne i}\ker(a_j:E^{12}\longrightarrow E^{15}).
\tag{1}
$$

On a nonempty open of the actual coefficient space $J^{11}$, the coefficient

$$
C=\sum_{i=1}^4 a_i b_i,\qquad b_i\in\Lambda^8V
\tag{2}
$$

satisfies, simultaneously for all four $i$,

$$
\boxed{\quad \ker(C|_{L_i})=R\cap(J^2)^{12}.\quad}
\tag{3}
$$

The common kernel on the right has dimension $205$. The dimensions are

| Active block | $\dim L_i$ | Dimension after the fixed kernel |
| ---: | ---: | ---: |
| $7$ | $107414$ | $107209$ |
| First $9$ | $169694$ | $169489$ |
| Second $9$ | $169694$ | $169489$ |
| $10$ | $177398$ | $177193$ |

This coefficient open intersects the incoming-separation open and the third-layer injection open established in the main route. Thus one actual coefficient satisfies all of these conclusions. The extra local geometric open used here is proved nonempty, but the stored small rational cubic sample has not been tested against these additional geometric conditions.

The statement excludes every extra second-layer cycle on which at most one $a_i$ acts nontrivially. It does not exclude cycles with two or more active cubic actions, and it does not bound the kernel on all of $E^{12}$.

## Rank of multiplication by a nonsimple form

Let $0\ne\eta\in\Lambda^k W$, where $\dim W=n$, $n\ge k+2$, and suppose $\eta$ is not decomposable. For every $p$,

$$
\operatorname{rank}\bigl(\eta:\Lambda^pW\longrightarrow\Lambda^{p+k}W\bigr)
\ge
\binom{n-k}{p}+2\binom{n-k-2}{p-1}.
\tag{4}
$$

Binomial coefficients outside their usual range are zero. Here is a degeneration proof, including the reduction to a two-form.

Choose a nonzero coefficient of $\eta$, and use it as the coefficient of $e_1\cdots e_k$. A change of the $e_i$ by vectors in a complementary space removes every term having exactly one complementary factor. After scaling,

$$
\eta=e_1\cdots e_k+\eta_2+\eta_3+\cdots,
$$

where $\eta_r$ has exactly $r$ complementary factors. Since $\eta$ is not decomposable, some $\eta_r$ is nonzero; choose the smallest such $r\ge2$ and one nonzero term in it.

Retain two of that term's complementary vectors as independent vectors $x,y$. Project its other $r-2$ complementary vectors to $t$ times distinct missing $e_i$; project all other complementary vectors to zero. This is a linear projection onto a $(k+2)$-space containing the original $e_i$. The projected $k$-form has a nonzero two-complement term at order $t^{r-2}$, while its one-complement terms start at order $t^{r-1}$. A decomposable form in the chart with nonzero $e_1\cdots e_k$ coefficient has its two-complement coefficients equal to quadratic expressions in its one-complement coefficients, divided by that leading coefficient. Therefore this projection is nonsimple for generic $t$.

A projection is a degeneration under invertible linear transformations, after choosing a complement to its kernel. On the resulting $(k+2)$-space, top-wedge duality identifies the projected $k$-form with a two-form of rank at least four. Degenerating this two-form to rank four gives, up to a basis change and scalar, the $k$-form

$$
e_1\cdots e_{k-2}(uv+xy).
$$

Multiplication by $uv+xy$ on its four-dimensional support has ranks $1,4,1$ in source degrees $0,1,2$. Tensoring with the remaining $n-k-2$ variables gives rank

$$
\binom{n-k-2}{p}
+4\binom{n-k-2}{p-1}
+\binom{n-k-2}{p-2},
$$

which equals the right side of (4). Rank cannot increase under the two degenerations, proving (4).

For the application,

$$
(n,k,p)=(35,15,8),
\qquad
\binom{20}{8}+2\binom{18}{7}=189618.
\tag{5}
$$

## Local geometric open

The following conditions hold on a nonempty open in the product of the four local cubic spaces.

* Multiplication by each $a_i$ is injective in degrees below three, and its degree-three kernel has dimension $28,4,4,1$, respectively. The [exact local rational certificate](coupled-cubic-local-certificate.json) proves nonemptiness of these rank conditions.
* Neither nine-dimensional cubic admits a decomposable nonzero element in its degree-three annihilator.
* For each nine- or ten-dimensional cubic, its degree-four image $a_iV_i$ contains no nonzero decomposable four-form.

For the second condition, a decomposable three-form is the volume of a three-plane $F\subset\mathbb C^9$. The equation $a_i\wedge\operatorname{vol}_F=0$ says that the image of $a_i$ in $\Lambda^3(\mathbb C^9/F)$ is zero. It imposes $\binom63=20$ independent linear conditions on the cubic. The parameter space of $F$ has dimension $\dim\operatorname{Gr}(3,9)=18$. The projective incidence therefore has proper image in the cubic coefficient space. Its complement is the desired nonempty open.

For the third condition in dimension $n=9$ or $10$, suppose $a_iv$ is a nonzero decomposable four-form. It contains the factor $v$, so the image of $a_i$ on the quotient by $\mathbb Cv$ is a decomposable cubic. For fixed $[v]$, the preimage of the decomposable cubic cone has dimension at most

$$
\binom{n-1}{2}+3(n-4)+1.
$$

Allowing the $n-1$ dimensional choice of $[v]$ gives total dimension at most

$$
\binom{n-1}{2}+4n-12.
$$

This is $52<84=\binom93$ when $n=9$ and $64<120=\binom{10}3$ when $n=10$. Including the zero quotient does not enlarge these bounds. Projective incidence again gives a proper closed bad locus.

The seven-dimensional cubic is nonsimple on the recorded rank open, since a decomposable cubic cannot inject $\Lambda^2\mathbb C^7$. The ten-dimensional degree-three annihilator is its own incoming line, also spanned by a nonsimple cubic. All these nonempty opens intersect because the full local coefficient space is irreducible.

## No simple element in the relevant socle

On this local open,

$$
\bigl(J\cap\operatorname{Ann}(J)\bigr)^{15}
\quad\text{contains no nonzero decomposable form}.
\tag{6}
$$

Suppose instead that it contains such a form $\eta$. Scale the four blocks by a generic one-parameter subgroup. A nonzero initial form $\eta_0$ remains decomposable and remains in both $J$ and $\operatorname{Ann}(J)$, because both spaces are graded by the four block degrees. Its support plane is invariant under the block torus, so

$$
\eta_0=\sigma_1\sigma_2\sigma_3\sigma_4
$$

with each $\sigma_i$ a nonzero decomposable local form.

The annihilator condition gives $a_i\sigma_i=0$ for every $i$. All local annihilators start in degree three. The two nine-dimensional degree-three annihilators contain no decomposable form, and the ten-dimensional one is the nonsimple incoming line. Hence

$$
(\deg\sigma_1,\deg\sigma_2,\deg\sigma_3,\deg\sigma_4)
\ge(3,4,4,4).
$$

Since the total degree is fifteen, equality holds. But $\sigma_1$ cannot lie in $(a_1)^3=\mathbb Ca_1$, and the other three $\sigma_i$ cannot lie in $(a_i)^4=a_iV_i$. Each therefore has nonzero image in $E_i/(a_i)$. Their tensor product has nonzero image in

$$
E/J\cong\bigotimes_{i=1}^4 E_i/(a_i),
$$

contradicting $\eta_0\in J$. This proves (6).

## Source dimension

For each local cubic complex, write a vector-space decomposition

$$
E_i=F_i\oplus a_iF_i\oplus H_i,
$$

where $F_i$ represents the free multiplication strings, $a_iF_i$ is the image, and $H_i$ represents cubic cohomology. Let $f_i(t)$ be the Hilbert polynomial of $F_i$, equal to the local multiplication-rank polynomial. The recorded local ranks and exterior duality give

$$
\begin{aligned}
f_7(t)&=1+7t+21t^2+7t^3+t^4,\\
f_9(t)&=1+9t+36t^2+80t^3+36t^4+9t^5+t^6,\\
f_{10}(t)&=1+10t+45t^2+119t^3+119t^4+45t^5+10t^6+t^7.
\end{aligned}
$$

The image and cohomology polynomials are $i_i=t^3f_i$ and $h_i=(1+t)^{\dim V_i}-(1+t^3)f_i$. In the tensor product decomposition, $J^2$ is the sum of states with at least two image factors. A local annihilator condition forbids the $F_i$ state at that position. Thus the coefficient of $t^{12}$ in the following finite sum gives $\dim L_i$:

$$
\sum_{\substack{s\in\{F,I,H\}^4\\
                 \#\{j:s_j=I\}\ge2\\
                 s_j\ne F\ (j\ne i)}}
\prod_{j=1}^4
\begin{cases}
f_j(t),&s_j=F,\\
i_j(t),&s_j=I,\\
h_j(t),&s_j=H.
\end{cases}
\tag{7}
$$

Forbidding $F$ in every position gives $205$ instead. These are exactly the numbers in the result table. They are reproducible using [the coefficient-count script](coupled-cubic-singleton-census.py) and its [saved record](coupled-cubic-singleton-census.json); no large exterior multiplication matrix is built.

## Actual coefficient incidence

Fix $\alpha\in L_i\setminus R$. Every $a_j\alpha$ with $j\ne i$ is zero. Since $\alpha\notin R$, the form

$$
\eta=a_i\alpha
$$

is nonzero. It has degree fifteen, lies in $J^3\subset J$, and is annihilated by every $a_j$. By (6), it is not decomposable. Equation (5) gives

$$
\operatorname{rank}\left[
(\Lambda^8V)^4\longrightarrow\Lambda^{23}V,\quad
(b_1,\ldots,b_4)\longmapsto
\left(\sum_j a_jb_j\right)\alpha
\right]\ge189618.
\tag{8}
$$

This uses the actual shared coefficient tuple: the map in (8) is simply multiplication by $\eta$ on the $i$th multiplier. It does not replace physical entries by an arbitrary matrix.

The fixed subspace $R\cap L_i=R\cap(J^2)^{12}$ is killed by every coefficient. Consequently the incidence of an additional kernel vector can be parameterized by

$$
\mathbb P\!\left(L_i/(R\cap L_i)\right),
$$

whose largest dimension is $177192<189618$. Each point imposes at least $189618$ independent linear conditions on the coefficient tuple. The incidence has dimension strictly smaller than the tuple parameter space, so its projective image is proper. Taking the complement for all four $i$ proves (3).

The tuple-to-coefficient map $(\Lambda^8V)^4\to J^{11}$ is surjective. The bad conditions depend only on $C$, so the conclusion descends to a nonempty open in the actual coefficient space $J^{11}$. Finite intersections with the other established coefficient opens remain nonempty.

## Remaining scope

The complete second layer has dimension $9010001$, and its fixed common-annihilator part has dimension $205$. The four subspaces in (1) do not exhaust it. Their sum is not automatically covered by (3), because a sum can have several nonzero cubic actions and cancellation between their coefficient images.

The new result closes the one-active-cubic part of that layer. The full coefficient still needs a proof that its remaining symmetric quotient has nullity at most $112$, as stated in the main route. Neither the generic full-wall rank nor a new RC parameter is asserted here.
