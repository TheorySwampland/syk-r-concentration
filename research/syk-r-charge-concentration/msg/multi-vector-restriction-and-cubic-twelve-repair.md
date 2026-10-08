# Multi-vector restriction and the cubic twelve-variable repair

Date: 2026-10-06. Author: Lacia, `/root/upstream_map/bgg_structure`. Status: complete analytic source, awaiting a fresh whole-source review. The parent requested a correction to a proposed large-kernel incidence argument. The resulting restriction identity instead gives a quantitative coefficient-evaluation bound and a positive mixed repair. Contributors `kernel_module_audit` and `/root/upstream_map/linear_auxiliary_scope` independently checked the restriction argument and cubic construction; the latter supplied the all-vector rank calculation below. These are contributor checks, not an uninvolved review. No numerical rank trial, matrix construction, coefficient search, certificate replay, aggregate edit, or commit was performed. The Markdown style skill is applied.

The principal conclusion is an exact restriction theorem, including incoming boundaries, for every odd degree at least three. It gives an explicit lower bound for the actual odd-coefficient evaluation rank in every weighted block. A small common primary kernel can consequently be repaired by varying the actual odd coefficient, regardless of the fixed secondary operation. At the cubic twelve-variable benchmark the bound is seven, while a full generic old-tuple-and-primary-pair open has common kernel dimension at most three. This proves the mixed repair there by a valid incidence argument. Dimension fourteen was already accepted; no new RC dimension or unrestricted induction is claimed.

## Restriction theorem

Work over a field of characteristic zero. Let

$$
A=R_r\otimes\Lambda X,\qquad R_r=\mathbf k[t]/(t^r),\qquad |t|=2,
\qquad \dim X=s,
$$

and let $D\in A^q$ be homogeneous of odd degree $q\ge3$. Write $H_D=H(A,\mu_D)$ and assume only

$$
H_D^p=0\qquad(p<\ell).
\tag{1}
$$

No upper support hypothesis is needed. For a vector subspace $L\subset X$ of dimension $k$, let $A_L=R_r\otimes\Lambda(X/L)$ and let $D_L$ be the quotient of $D$. Multiplication by a volume of $L$ is independent of the chosen lifts from $A_L$ and induces a canonical map with determinant-line factor. For every

$$
j\le\ell+q-3,
$$

it gives an isomorphism

$$
\boxed{
\det(L)\otimes H_{D_L}^{j-k}
\xrightarrow{\ \sim\ }
\bigcap_{v\in L}\ker\bigl(\mu_v:H_D^j\longrightarrow H_D^{j+1}\bigr).
}
\tag{2}
$$

The same wedge map is injective into $H_D^{j+1}$ from $\det(L)\otimes H_{D_L}^{j+1-k}$. In addition,

$$
H_{D_L}^p=0\qquad(p<\ell-k).
\tag{3}
$$

Choosing an ordered basis $v_1,\ldots,v_k$ of $L$ identifies (2) with $[a]\mapsto[v_1\cdots v_k a]$. Negative homogeneous degrees are zero. These assertions include $r=1$, the ordinary exterior algebra, and impose no restriction such as $k<q$.

### One-vector proof

Choose $0\ne v\in X$ and a complement $Y$, and write

$$
A=(R_r\otimes\Lambda Y)\otimes\Lambda(v),\qquad
D=F+vB,\qquad |B|=q-1.
$$

Put $V=H(R_r\otimes\Lambda Y,\mu_F)$. The ordinary cone sequence, with its actual incoming map, contains

$$
V^{p-q}\xrightarrow{\ B\ }V^{p-1}
\xrightarrow{\ i_p\ }H_D^p
\xrightarrow{\ \pi_p\ }V^p
\xrightarrow{\ B\ }V^{p+q-1},
\tag{4}
$$

where $i_p$ is represented by wedge multiplication by $v$. The fixed signs of the cone do not affect the kernels or injections used below.

For $p<\ell$, (1) makes the first map in (4) surjective onto $V^{p-1}$. Thus

$$
V^a=B V^{a-q+1}\qquad(a<\ell-1).
$$

Descending to negative degrees proves $V^{<\ell-1}=0$. If $j\le\ell+q-3$, the two incoming sources for $i_j$ and $i_{j+1}$ vanish because

$$
j-q\le\ell-3<\ell-1,
\qquad
j+1-q\le\ell-2<\ell-1.
\tag{5}
$$

Consequently both $i_j:V^{j-1}\to H_D^j$ and $i_{j+1}:V^j\to H_D^{j+1}$ are injective. On cohomology, multiplication by $v$ factors as $i_{j+1}\pi_j$. Exactness of (4) therefore gives

$$
\ker(\mu_v:H_D^j\to H_D^{j+1})
=\ker\pi_j=\operatorname{im}i_j
\simeq V^{j-1}.
\tag{6}
$$

In the bottom degree $j=\ell$, the two explicitly removed boundary sources are $V^{\ell-q}$ and $V^{\ell+1-q}$, both below $\ell-1$. In particular, the proof never discards a potentially nonzero incoming quotient merely because the tested class is at the bottom of the original cohomology.

### Iteration

After quotienting by one vector, the lower gap drops by at most one. Replace $(\ell,j)$ by $(\ell-1,j-1)$; the inequality $j-\ell\le q-3$ is unchanged. Thus the same one-vector argument applies at every subsequent quotient.

The next-degree injectivity in (5) is essential. For another vector $w\in Y$ and a restricted class $[a]\in V^{j-1}$,

$$
w\,[va]=0\text{ in }H_D^{j+1}
\quad\Longleftrightarrow\quad
w[a]=0\text{ in }V^j,
\tag{7}
$$

because the wedge inclusion in that next degree is injective. It follows inductively that the remaining vector-kernel conditions are tested faithfully on the successive quotient. This proves (2), the asserted next-degree injection, and (3). Each step uses only the two vanishing sources in (5); their indices do not accumulate a restriction on $k$.

The previously reviewed one-vector restriction criterion proves the corresponding injectivity equivalence using (4). The new content here is the exact kernel identification throughout the degree range, its faithful iteration, and the consequences below.

## Coefficient-evaluation bound

For $0\ne a\in H_D^j$ with $j\le\ell+q-3$, define its vector annihilator

$$
L_a=\{v\in X:va=0\text{ in }H_D^{j+1}\}.
$$

If $\dim L_a>j$, (2) would identify a common-kernel space containing $a$ with a negative-degree quotient group. Hence

$$
\boxed{
\dim L_a\le\min(s,j),\qquad
\operatorname{rank}(X\to H_D^{j+1},\ v\mapsto va)\ge s-j.
}
\tag{8}
$$

This is a statement about multiplication modulo the actual $D$-boundaries. It is stronger than merely asserting that the common kernel of every vector is zero in the relevant range.

For a nonzero bottom class $a\in H_D^\ell$, let $\epsilon(a)$ denote the rank of the actual odd-coefficient evaluation

$$
A^{q-2}\longrightarrow H_D^{\ell+q-2},\qquad E\longmapsto Ea.
$$

Then

$$
\boxed{\ \epsilon(a)\ge\max\{0,s-\ell-q+3\}.\ }
\tag{9}
$$

To prove the nontrivial case, put $e_0=s-\ell-q+3>0$. Starting at $a$, choose successive vectors whose products remain nonzero until obtaining

$$
0\ne b\in\Lambda^{q-3}X\cdot a,
\qquad |b|=\ell+q-3.
$$

At every earlier step the current degree is at most $\ell+q-4<s$, and (8) prevents the whole of $X$ from annihilating the current nonzero class. Thus every choice exists. Apply (8) again to $b$ to obtain $\dim Xb\ge e_0$. The space $Xb$ is contained in $\Lambda^{q-2}X\cdot a$, which in turn is contained in the image of the full allowed weighted coefficient space. This proves (9). For $q=3$, no preliminary vector is needed and $b=a$.

For the standard weighted block parameters $q=2h+3$, $s=2k$, and $\ell=k-h+r-2$, the lower bound is

$$
\epsilon(a)\ge\max\{0,k-h-r+2\}.
\tag{10}
$$

This deduction needs only (1), not an upper support band or the separate weighted-socle theorem. It uses pure exterior coefficients, already present in $A^{q-2}$; multiplication by a power of $t$ is not presumed injective.

## Affine odd-coefficient repair

In this section work over an algebraically closed field of characteristic zero. Here is the incidence statement used after the primary coefficients have been fixed. Let $K$ and $G$ be finite-dimensional vector spaces, let $Q$ be the actual allowed odd-coefficient space, and suppose multiplication gives a bilinear map $Q\times K\to G$. Fix the actual linear secondary map $\kappa:K\to G$. Suppose that for every $0\ne a\in K$,

$$
\operatorname{rank}(Q\to G,\ E\mapsto Ea)\ge e_0>0,
\qquad \dim K\le e_0.
\tag{11}
$$

Then a nonempty Zariski-open set of actual $E\in Q$ makes

$$
a\longmapsto Ea+\kappa(a)
\tag{12}
$$

injective on $K$. For $K=0$ the assertion is immediate. Otherwise the bad incidence in $\mathbb P(K)\times Q$ is defined by $Ea=-\kappa(a)$. For a fixed class its coefficient fiber is either empty or an affine space of codimension at least $e_0$. Therefore

$$
\dim I\le(\dim K-1)+\dim Q-e_0<\dim Q.
\tag{13}
$$

The equations are homogeneous in $a$; projectivity of $\mathbb P(K)$ makes the coefficient image closed. It is proper by (13), proving the assertion.

For the reviewed two-variable extension $D+xB+yC+xyE$, take $K=\ker\mu_B\cap\ker\mu_C$ on the old bottom. Its intrinsic secondary operation is linear in $a$ once $B,C$ are fixed. Formula (12) is exactly the remaining bottom obstruction, with every incoming boundary retained. The proof neither replaces this operation by a free map nor requires it to vanish. Combining (9) and (11) supplies the sufficient weighted criterion

$$
\dim K\le s-\ell-q+3>0.
\tag{14}
$$

This is an incidence argument on the already fixed primary kernel, rather than on all of $\mathbb P(H_D^\ell)$ with both primary coefficients still free.

## Cubic twelve-variable application

Work over $\mathbb C$. Let $X$ have dimension twelve and let $\delta\in\Lambda^3X$ be good, so its cohomology is supported in degrees $5,6,7$. The exact indices give

$$
\dim H_\delta^5=243,\qquad
\dim H_\delta^6=486,\qquad
\dim H_\delta^7=243.
$$

The coefficient spaces are $P=\Lambda^2X$ of dimension $66$ and $Q=X$ of dimension $12$. Formula (9) gives the uniform bound

$$
\boxed{\ \epsilon(a)\ge7\quad(0\ne a\in H_\delta^5).\ }
\tag{15}
$$

Thus any actual primary pair whose common kernel has dimension at most seven admits a nonempty open of vector coefficients $E$ repairing the complete stack.

### A small primary kernel

Write $X=V\oplus\mathbf kz$, with $\dim V=11$. Choose a strong cubic $D\in\Lambda^3V$, so

$$
H_D=H_D^5\oplus H_D^6,\qquad
\dim H_D^5=\dim H_D^6=243.
\tag{16}
$$

The nonempty strong-eleven open is an accepted finite premise. Choose independent fixed $v,w\in V$. The restriction $\Lambda^3V\to\Lambda^3(V/\langle v,w\rangle)$ is surjective. Consequently the strong open intersects the pullback of the nonempty open on which the cubic-nine endpoint has dimension three. This last value is a separate accepted premise: [Lundqvist–Nicklasson, Proposition 4.4 and its proof](https://arxiv.org/html/1803.03563v1#S4) give $\dim(E_9/(F))_6=4$ generically. Since both $\Lambda^3$ and $\Lambda^6$ have dimension $84$, the outgoing kernel has dimension four, and its actual incoming image is the nonzero line $\mathbf kF$. Hence $h_F^3=3$.

Use such a $D$ as $\delta$ on $X$, with $z$ free, and put

$$
B=zv,\qquad C=zw.
\tag{17}
$$

The old cohomology is $H_D\otimes\Lambda(z)$, so this is a good twelve-variable tuple. Its bottom is $H_D^5$, and the two primary actions are, up to harmless signs, $z\mu_v$ and $z\mu_w$ into $zH_D^6$. By (2),

$$
K=\ker\mu_B\cap\ker\mu_C
\simeq\det\langle v,w\rangle\otimes
H_{D\bmod\langle v,w\rangle}^{3},
\qquad \dim K=3.
\tag{18}
$$

On the nonempty good-old open, all old differential ranks and cohomology dimensions are constant. The induced primary maps are algebraic bundle maps. Thus $\dim K\le3$ is open in the full product of the good-old locus and $P^2$. The witness (17) proves that this open is nonempty, and hence dense. For every pair in this open, (15) and the affine repair lemma give a nonempty open of $E$ making the complete stack injective, with its actual secondary term retained.

The reviewed exact two-variable criterion then gives cohomology supported in $[6,8]$ for the fourteen-variable cubic. The new-support condition is also open in its full coefficient space. The construction therefore establishes generic mixed repair, rather than only success inside the family (17).

### Independent primary directions and an explicit vector repair

The displayed primary choices are independent modulo the global primary-action kernel. Here is the needed limited calculation, without using a classification of its incidence strata. For any strong $D$ as in (16) and any $0\ne v\in V$, (3) gives quotient vanishing below degree four. Duality on its ten-dimensional quotient gives support $[4,6]$. Its residue indices are $81,162,81$. Formula (6) consequently gives

$$
\dim\ker(\mu_v:H_D^5\to H_D^6)=81,
\qquad \operatorname{rank}\mu_v=162.
\tag{19}
$$

These are exact cone-and-index deductions for every nonzero vector, not new matrix computations. In particular $v\mapsto\mu_v$ is faithful. For $\delta=D$ on $V\oplus\mathbf kz$, every element of $\Lambda^2V$ acts by zero on the old bottom because $H_D^7=0$, while $zv$ acts through $z\mu_v$. Hence

$$
P_0=\ker(P\to\operatorname{Hom}(H_\delta^5,H_\delta^7))
=\Lambda^2V.
\tag{20}
$$

Independent $v,w$ therefore give independent images of $B,C$ in $P/P_0$.

There is also a repair with no $z$ component in $E$. Fix $u\in V$ independent of $v,w$, and impose in addition that the eight-dimensional quotient by $\langle v,w,u\rangle$ has no degree-two cohomology. This is a nonempty open: a strong seven-variable cubic plus one spectator supplies a good cubic-eight witness. Both quotient maps are surjective, so this open, the preceding cubic-nine open, and the strong-eleven open have a nonempty intersection in the same full space $\Lambda^3V$.

For $a\in K$, choose actual primitives $D b_0=va$ and $D c_0=wa$. In the old twelve-variable algebra, primitives for $Ba,Ca$ can be taken to be $-zb_0,-zc_0$ when $z$ is written on the left. Both cross-products in the secondary expression vanish literally because $z^2=0$. Therefore $\kappa|_K=0$. With

$$
E=u,
$$

the complete bottom kernel is exactly

$$
\bigcap_{a\in\{v,w,u\}}\ker\mu_a\big|_{H_D^5}
\simeq\det\langle v,w,u\rangle\otimes
H_{D\bmod\langle v,w,u\rangle}^{2}=0.
\tag{21}
$$

Thus $D+xzv+yzw+xyu$ is an actual successful mixed extension with independent primary directions modulo $P_0$ and with $E$ entirely in the old eleven-space. The construction is specific to cubics: $zv$ has degree two, so this coefficient formula is not asserted for higher odd $q$.

## Small bad fiber and scope

For the same old tuple and the same primary pair, instead set $E=0$. The secondary still vanishes, and (18) gives a complete bottom kernel of dimension three. Its projective incidence fiber is exactly $\mathbb P^2$. Thus a uniform lower bound of four or more for all bad kernels is false even at the stated twelve-variable benchmark. Any irreducible bad coefficient component containing this point has generic kernel dimension at most three, by upper semicontinuity. This observation does not identify a dominant component; the generic repair proved above instead shows that the full bad coefficient image is proper.

Independently of the cubic-nine endpoint theorem, the same construction has a weaker self-contained version. A sum of three disjoint volume cubics on nine variables has $h^3=3^3=27$, so $h^3\le27$ holds on a nonempty open. For every nonzero cubic on nine variables, its degree-three multiplication is an alternating map on an $84$-dimensional space and has the cubic itself in its kernel. Its nullity is even and at least two, so subtracting the incoming line gives $h^3\ge1$. Intersecting these quotient opens with the strong-eleven and good-eight opens produces the same pair with $1\le\dim K\le27$ at $E=0$ and zero full kernel at $E=u$. The exact three-dimensional statement and the generic small-primary-kernel application use Proposition 4.4 as specified above.

The reason a socle argument does not provide a large bottom fiber is also concrete. Spectator projection induces an exterior-module map from the extended cohomology to the old one. Its full image is a submodule, but its degree-five part is only the bottom kernel. Multiplication sends those classes to higher degrees; it does not produce additional degree-five classes. Alternating primary pairings on the odd-dimensional old bottom constrain each individual primary map, not the dimension of their intersection after the secondary and odd action.

The new general content is (2), (9), and the affine repair criterion. The cubic application recovers an already accepted concentration dimension using these criteria and an actual independent-primary construction. The source proves no uniform existence of sufficiently small primary kernels at all dimensions or higher odd orders. The separate componentwise projection-fiber correction is not assumed or reproduced here.

## Source binding

The complete one-vector source and its complete review were read, as were the complete mixed-incidence source and review and the complete two-variable criterion. The exact cone sequence and complete bottom-stack criterion are used at their accepted scopes. The new proofs above are independently given, rather than inferred from an unproved large-kernel assertion.

The complete primary Proposition 4.4 and proof in Lundqvist–Nicklasson, *On generic principal ideals in the Exterior algebra*, arXiv:1803.03563v1, 9 March 2018, were read at the versioned link above. The complete archived primary-source review was also read. That proposition, not the all-dimensional cubic GCW theorem, supplies $h_9^3=3$. Its published finite calculation is imported as an established premise; it was not replayed. The quotient-to-cohomology conversion and the one-dimensional incoming subtraction are displayed above.

The complete constructive source and G2 port review were read. Only the accepted strong-seven profile and existence of a strong-eleven form are imported from them. Their unrelated construction, compatibility, and historical status claims are not additional premises. The complete all-cubic manuscript, its transcription review, and its final corrected-source addendum were read for scope comparison; that theorem is deliberately not used to infer the cubic-nine zero-index endpoint.

Paths below are relative to the research unit.

| Source or review | SHA-256 | Used scope |
| --- | --- | --- |
| [One-vector restriction source](two-variable-common-kernel-progress.md) | `a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345` | Prior cone and restriction criterion |
| [Complete one-vector review](two-variable-common-kernel-review.md) | `c3eeafdb1626448de317be8154212f6686248413894dd105072b4395ea2c574e` | Accepted incoming-aware scope |
| [Mixed incidence](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` | Actual secondary operation and incidence comparison |
| [Mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` | Accepted complete-stack geometry |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Exact bottom kernel and support equivalence |
| [Archived primary-source review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/literature.md) | `54c4124de322cb949889a0cd5bf095cf8b2a60520a507cda005a41457595ce6d` | Section 2, cubic-nine exception in Proposition 4.4 |
| [Constructive source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/constructive.md) | `fe0ebd7ab364def274abfa43652fb4bc3e2a0e1325f3156ec33c22758a8524a5` | Strong-seven profile and strong-eleven existence only |
| [G2 port and seed review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/g2-port-independent-review.md) | `332110e0d0d61d6f19405e79e99edde80b6c0f6f77b624437e0dca4d0161ea01` | Independent acceptance of those finite premises |
| [All-cubic manuscript](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` | Scope comparison only; not a cubic-nine endpoint premise |
| [Transcription review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cubic-all-dimensions-tex-transcription-independent-review.md) | `d80117458f63f70e24f296e7d6946b0131d3e3859ee779cbde4ec61292f6bc54` | Complete theorem and endpoint boundary |
| [Final source addendum](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cubic-all-dimensions-tex-final-status-addendum.md) | `6f8468f03d689fd0703fda0752041e17a86449256ba2ea7b79346d765136b5a4` | Final corrected manuscript binding |

Every new assertion in this note requires the same fresh complete-source review before promotion.
