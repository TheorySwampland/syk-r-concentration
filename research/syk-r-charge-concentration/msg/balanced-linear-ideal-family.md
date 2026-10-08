# Balanced linear ideal family

Date: 2026-10-07. Author: Lacia, `/root/balanced_linear_ideal_family`. Status: bounded analytic contribution; the cubic construction has a separate [component audit](balanced-linear-ideal-cubic-audit.md), while this complete note awaits fresh whole-source review. The fixed conjecture, `ENTRY.md`, and `input/README.md` were read. The Markdown style skill is applied. No numerical rank trial, coefficient scan, accepted-certificate replay, input edit, aggregate edit, or commit was performed.

## Result

Let $q\ge3$ be odd, let $V=U\oplus W$ have dimension $N\ge q$, and put

$$
r=\left\lceil\frac{N-q}{2}\right\rceil,
\qquad \dim U=r,
\qquad \mathcal L_{U,q}=(U)\cap\Lambda^qV
=\bigoplus_{j=1}^{\min(q,r)}\Lambda^jU\otimes\Lambda^{q-j}W.
\tag{1}
$$

Write $b(C)=\min\{p:H_C^p\ne0\}$ for actual cohomology, with all incoming boundaries removed. The accepted [linear quotient bound](positive-coefficient-family.md) gives $b(C)\le r$ on (1). Since exterior duality gives $h_C^p=h_C^{N-p}$, a coefficient in (1) satisfies GCW exactly when $b(C)=r$.

The following positive statement holds in unbounded dimension, and in fact in every cubic dimension:

$$
\boxed{\quad q=3:\quad b(C)=r\text{ on a nonempty Zariski-open subset of }\mathcal L_{U,3},\quad N\ge3.\quad}
\tag{2}
$$

Thus the full balanced ideal family is not subject to a general obstruction analogous to the commuting-pair or low auxiliary-degree obstruction. Result (2) is a new property of witnesses derived from the accepted cubic construction; it proves no new RC parameter pair. It does not establish (2) for $q\ge5$, and the bounded all-order test below finds neither an unavoidable obstruction nor a sufficient uniform higher-order mechanism.

For odd $N$, (2) deliberately permits nonzero cohomology at the two closed-window endpoints. Indeed $b(C)=r$ forces a nonzero lower endpoint in this family. Thus its generic cohomology need not equal the generic cohomology of the full coefficient space in that zero-index residue. It nevertheless satisfies GCW and the fixed RC requirements.

## Exact all-order reduction

For an arbitrary flag $0=U_0\subset U_1\subset\cdots\subset U_r=U$, choose adapted coordinates $u_1,\ldots,u_r$ and let $C_k$ be the image of $C$ after setting $u_{k+1},\ldots,u_r$ to zero. More intrinsically, any complete flag of quotients of $U$ may be used. Then

$$
C_0=0\text{ on }W,\qquad
C_k=C_{k-1}+u_k B_k,\qquad \deg B_k=q-1.
\tag{3}
$$

The actual one-variable cone sequence is

$$
0\longrightarrow\operatorname{coker}\bigl(B_k:H_{C_{k-1}}^{p-q}\to H_{C_{k-1}}^{p-1}\bigr)
\longrightarrow H_{C_k}^p
\longrightarrow\ker\bigl(B_k:H_{C_{k-1}}^p\to H_{C_{k-1}}^{p+q-1}\bigr)
\longrightarrow0.
\tag{4}
$$

It implies $b(C_{k-1})\le b(C_k)\le b(C_{k-1})+1$. Consequently

$$
b(C)=r\quad\Longrightarrow\quad b(C_k)=k\quad\text{for every }k\text{ and every such quotient flag}.
\tag{5}
$$

For a fixed flag, the converse is equivalent to the following successive injectivity conditions. If $b(C_{k-1})=k-1$, the cokernel term in (4) is zero at $p=k-1$, and

$$
H_{C_k}^{k-1}
\simeq
\ker\bigl(B_k:H_{C_{k-1}}^{k-1}\to H_{C_{k-1}}^{k+q-2}\bigr).
\tag{6}
$$

Thus $b(C_k)=k$ exactly when the displayed actual induced map is injective. This is an exact reduction, not an assertion that generic even coefficients automatically act injectively. The old cohomology spaces and their induced actions depend on the preceding actual coefficients.

Under saturation, the bottom cone injection at each stage gives

$$
0\ne [u_1\cdots u_k]\in H_{C_k}^{k}.
\tag{7}
$$

To check the boundary issue directly, if $D\alpha=0$ represents a nonzero bottom class of degree $b$, and $u\alpha=(D+uB)(v+uw)$, comparison gives $Dv=0$ and $\alpha=Bv-Dw$. Here $\deg v=b+1-q<b$, so $v=Dz$, and $\alpha=D(Bz-w)$, a contradiction. This proves the injection used in (7). In particular, $b(C)=r$ forces the volume of $U$ to survive; merely exhibiting that volume as a cycle never proves saturation.

There is also an exact filtration model retaining every coefficient in (1). Write

$$
C=\sum_{j=1}^{q}C_j,
\qquad C_j\in\Lambda^jU\otimes\Lambda^{q-j}W,
\qquad d_j=C_j\wedge-.
\tag{8}
$$

The $U$-degree filtration is a finite multicomplex: $d_j$ has bidegree $(j,q-j)$, and the total odd exterior degrees imply $d_i d_j+d_jd_i=0$. The first nonzero differential is

$$
d_1=\sum_{i=1}^r u_i B_i\wedge-,
\qquad B_i\in\Lambda^{q-1}W.
\tag{9}
$$

Its cohomology is the cochain Koszul cohomology of the actual commuting even forms $B_i$ on $\Lambda W$. It is only the first page of the full calculation.

For clarity, choose a homogeneous contraction of the $d_1$ complex onto its cohomology, with inclusion $i$, projection $\pi$, and homotopy $h$ satisfying $d_1h+hd_1=1-i\pi$. The homotopy has bidegree $(-1,1-q)$. Put $\delta=\sum_{j\ge2}d_j$. Since $h\delta$ strictly raises $U$-degree, the finite homological perturbation formula is

$$
D=\pi\delta(1+h\delta)^{-1}i
=\sum_{n\ge0}(-1)^n\pi\delta(h\delta)^n i.
\tag{10}
$$

It computes the cohomology of the full $C$ complex on $H(d_1)$, and retains the original total degree shift $q$. A term containing $n+1$ insertions of respective $U$-degrees $j_0,\ldots,j_n$ has net bidegree

$$
\left(s,q-s\right),\qquad s=j_0+\cdots+j_n-n.
\tag{11}
$$

In particular $s$ can exceed $q$, even though the original coefficient has no $C_s$ slot. Such transferred terms can lower $W$-degree. On the spectral sequence, a possible differential into the class of $\operatorname{vol}_U$ has source bidegree $(r-s,s-q)$ with $s\ge q$. Therefore neither the absence of an original coefficient of $U$-degree greater than $q$, nor the low $W$-degree of the volume, by itself proves that this class survives every page. Conversely, a pure-$U$ term $C_q$ does not by itself make the volume an actual boundary: the same prospective preimage has other components under the full differential.

Equations (4), (6), and (10) preserve incoming boundaries. They supply no independent reason for all the required maps to have the desired ranks when $q\ge5$.

## Small cubic seed has a large zero quotient

We need an ideal property of the accepted cubic seeds, not a new calculation of their cohomology.

Every cubic in seven variables has a zero quotient of dimension four. Equivalently, its dual alternating trilinear form has a four-dimensional isotropic subspace. The elementary greedy argument constructs an isotropic $k$-plane and imposes at most $\binom{k}{2}$ linear conditions on a new vector. For $k\le3$, the solution space has dimension at least $7-\binom{k}{2}>k$, so the construction reaches four. Thus every cubic in dimension seven belongs to some ideal generated by three linear forms.

Every cubic in eleven variables similarly has a zero quotient of dimension six, although the elementary greedy bound is insufficient for that assertion. Here is a direct algebraic incidence proof.

Let $V=U\oplus W$ with $\dim U=5$ and $\dim W=6$, and choose bases $u_1,\ldots,u_5$ and $e_1,\ldots,e_6$. Set

$$
\begin{aligned}
B_1&=e_1e_2,&B_2&=e_3e_4,&B_3&=e_5e_6,\\
B_4&=e_1e_3+e_1e_5+e_3e_5,
&B_5&=e_2e_4+e_2e_6+e_4e_6,
\end{aligned}
\qquad C_*=\sum_{i=1}^5u_iB_i.
\tag{12}
$$

The tangent map obtained by varying the quotient kernel is, up to a harmless global sign,

$$
W^{\oplus5}\longrightarrow\Lambda^3W,
\qquad (\ell_1,\ldots,\ell_5)\longmapsto\sum_i\ell_iB_i.
\tag{13}
$$

The first three forms in (12) span, after multiplication by $W$, the twelve cubic monomials containing one of the pairs $12,34,56$. The remaining quotient has basis

$$
e_{135},e_{136},e_{145},e_{146},e_{235},e_{236},e_{245},e_{246}.
$$

Modulo those twelve monomials, multiplication of $B_4$ by $e_1,e_2,e_4,e_6$ gives respectively $e_{135},e_{235},-e_{145},e_{136}$; multiplication of $B_5$ by $e_2,e_1,e_3,e_5$ gives $e_{246},e_{146},-e_{236},e_{245}$. Thus (13) is surjective, by an explicit basis argument rather than a numerical rank trial.

Consider the incidence variety

$$
\mathcal I=\{(C,U')\in\Lambda^3V\times\operatorname{Gr}(5,V):
C\text{ maps to zero in }\Lambda^3(V/U')\}.
\tag{14}
$$

It is a vector bundle over the Grassmannian. Surjectivity of (13) says that the differential of the projection $\mathcal I\to\Lambda^3V$ is surjective at $(C_*,U)$: arbitrary infinitesimal pure-$W$ coefficient changes can be canceled by varying $U$. The projection is therefore dominant. It is also proper, since (14) is closed in the product with the projective Grassmannian. Its image is closed and dense, hence is the whole coefficient space. This proves the assertion for every cubic in eleven variables over $\mathbb C$.

## Structured cubic compatibility

The accepted [cubic all-dimensional proof](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) supplies five nonempty open loop or edge conditions

$$
L_7,\quad L_{11},\quad L_{15},\quad E_{7,11},\quad E_{11,15}.
\tag{15}
$$

A strong cubic in dimension $n=2m+1\equiv3\pmod4$ has cohomology only in degrees $m,m+1$. Compatible strong inputs admit a strong cone

$$
F=D_1+D_2+z\omega,
\tag{16}
$$

and the accepted four-pair closure lemma preserves compatible finite families, including their self-pairs. These cohomological and compatibility facts are imported exactly as accepted; none of their finite certificates is recomputed here.

There is a genuine restriction issue at dimension fifteen: an arbitrary nonempty open in the full fifteen-variable coefficient space need not meet a prescribed double family. The actual source resolves this issue. The accepted [eleven/fifteen compatibility source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-11-15-compatibility.md), section 1, uses the fifteen-variable form given by the G2 double at fusion parameter one; its section 5 explicitly holds the physical forms fixed and varies only outer coupling coefficients. Its [final independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-11-15-certificate-final-independent-review.md) accepts that fixed-double compatibility statement. Thus $E_{11,15}$ is known to be nonempty in the actual double family, not just somewhere in the full fifteen-variable space.

Here is the simultaneous-open argument with that family retained. Let $S_n$ denote the full strong cubic locus and let

$$
X=\{(D_7,D_{11},\omega)\in S_7\times S_{11}\times\mathbb A^{49}:
F_{D_7,D_7}(\omega)\text{ is invertible}\}.
\tag{17}
$$

The last coordinates specify the mixed two-form between two copies of the seven-dimensional space. The set $X$ is nonempty, open, and irreducible. Its projection onto $L_7\times S_{11}$ is surjective. On it define $B_{15}=D_7(x)+D_7(y)+z\omega$, which is strong by the cone theorem.

All five conditions in (15), now evaluated on $(D_7,D_{11},B_{15})$, have nonempty open inverse images in $X$. The first is automatic; the second and fourth are nonempty by the projection and irreducibility of the full seed spaces. The third is nonempty by the accepted self-fusion closure lemma: a self-compatible seven-dimensional seed has some self-compatible strong double. The fifth is nonempty by the fixed-double certificate just identified. Their finite intersection in $X$ is therefore nonempty.

By the preceding incidence argument, the resulting $D_7,D_{11}$ belong to ideals of ranks three and five respectively. Equation (16) shows that $B_{15}$ belongs to an ideal of rank seven: use the two rank-three ideals and the line spanned by $z$. Hence the accepted coherent seed triple can be chosen with ideal ranks

$$
3,\quad5,\quad7,
\tag{18}
$$

which equal their respective bottom cohomological degrees. This step does not assume that a generic fifteen-variable cubic has such a zero quotient.

## Fusion and dimension assembly

More generally, suppose strong inputs in dimensions $n_i=2m_i+1$ belong to ideals generated by $m_i$-dimensional spaces $U_i$. The actual fused form (16) belongs to the ideal generated by

$$
U_1\oplus U_2\oplus\mathbb Cz,
\qquad \dim(U_1\oplus U_2\oplus\mathbb Cz)=m_1+m_2+1
=\frac{(n_1+n_2+1)-1}{2}.
\tag{19}
$$

Thus the required ideal property persists under every coefficient choice used by the accepted fusion and compatibility closure. Applying exactly the accepted overlapping-clique construction to the coherent triple (18) gives a strong cubic in every $n\equiv3\pmod4$, $n\ge7$, with an ideal of rank $(n-1)/2$. The accepted interval calculation is that binary trees with $L=2^k$ leaves in the $7/11$ clique realize $(n+1)/4\in[2L,3L]$, and the $11/15$ clique realizes $[3L,4L]$. Consecutive powers of two cover every integer at least two. The remaining $n=3$ seed is a volume form, which is strong and lies in a rank-one ideal.

Now build the balanced witnesses.

* If $N\equiv0\pmod4$, add one zero spectator to a strong witness in dimension $N-1$. Its bottom and ideal rank are $r=(N-2)/2$, and its support becomes $[r,r+2]$.
* If $N\equiv2\pmod4$, take the sum on disjoint spaces of a three-variable volume and a strong witness in dimension $N-3$. The exact tensor-product cohomology has bottom $1+(N-4)/2=r=(N-2)/2$ and support $[r,r+2]$. The direct sum of the two ideal-generating spaces has dimension $r$. This includes $N=6$ as the sum of two volumes.
* If $N\ge5$ is odd, add one zero spectator to the balanced even-dimensional witness at $N-1$. Its ideal rank and bottom remain $r=(N-3)/2$, and its support is contained in $[r,r+3]$.
* At $N=3$, $r=0$ and the only form in (1) is zero. Its support $[0,3]$ is the full closed window, and $b=0=r$.

The spectator and direct-sum assertions concern actual cohomology: the exterior complexes split as tensor products, so their incoming images are already accounted for by the ordinary Künneth decomposition over $\mathbb C$.

Each construction supplies a witness with some $r$-dimensional generating subspace. A linear change of coordinates sends that subspace to the fixed $U$ in (1) without changing cohomology. Finally, $h_C^p=\binom Np-r_{p-q}(C)-r_p(C)$ is upper semicontinuous on the affine linear space $\mathcal L_{U,3}$. The finitely many conditions $h_C^p=0$ for $p<r$ define a nonempty open set containing the witness. The ideal bound gives $b(C)\le r$ everywhere on this space, so that open has $b(C)=r$. Duality proves GCW and the fixed index argument proves RC. This completes (2).

## Archive boundary and higher-order status

The full [commuting-pair source](novel-bridge.md) and [degree-band obstruction](degree-raising-join-and-channel-obstruction.md) were read. Their hypotheses differ from (1): the former restricts the $W$ coefficients to a common algebra of paired two-forms and has only $U$-degree one; the latter restricts the permitted bidegrees to a band lying strictly below half the total interaction degree. Formula (1) permits every positive $U$-degree through $q$ and arbitrary actual $W$ coefficients. Neither protected-sector argument applies to it. The all-cubic theorem above confirms that extending those exclusions to this full family would be false.

The need to retain the higher components is visible in a simple specialization of the archived pure-bidegree argument. At even $N=2r+q-1$, put $w=\dim W=r+q-1$ and retain only $C_1$. The pure-$W$ source $\Lambda^{r-1}W$ maps to $U\otimes\Lambda^{w-1}W$, and no pure-$W$ cycle can be an incoming boundary because every boundary has positive $U$-degree. Hence

$$
h_{C_1}^{r-1}\ge \binom wq-rw.
\tag{20}
$$

Positivity of the right side forces failure below the window. For example it is positive for $q=3,r\ge6$ and for $q=5,r\ge4$. This is an explicit balanced-parameter instance of the earlier exclusion, not a new independent obstruction theorem. In particular the first Koszul page cannot replace the full coefficient in the all-cubic positive result.

For $q\ge5$, the full ideal family remains undecided. The cubic argument uses the accepted two-adjacent-degree strong cohomology and its specific mixed linear-port fusion theorem. No higher-order version is supplied by (19), which only checks ideal membership, or by genericity. The exact all-flag criterion (6) and full transfer (10) expose the missing control but do not discharge it. In particular, this note makes no claim that all first-page Koszul classes survive, that higher transferred terms have generic independent ranks, or that the cubic argument lifts interaction order.

The bounded test therefore ends with a verified positive family result in all cubic dimensions and an exact incoming-aware formulation for higher odd orders. It does not prove full `conj:RC`, refute it, enlarge its accepted dimension range, or eliminate the full balanced ideal family for higher order.
