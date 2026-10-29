# The uniform gap forced by a volume-type Cartan fiber

Date: 2026-10-28. Status: the exact global-fiber codimension formula, the conditional source-image exclusion, and the dense-global-image bounds below are proved from the new quantitative relative Cartan theorem. They apply to arbitrary first and global corank. They do not assert that a proper global image is dense or that every response is volume-type.

The unit [entry](../ENTRY.md) was reread in full. The shared actual base, all coefficient slots, affine first constant, exact second equation, and one common source section are retained. No finite physical parameter instance or numerical rank calculation is used.

## The two volume types and their relative bound

Put $p=2s\ge4$. A volume-type coefficient tuple has one of the following forms:

$$
\lambda=(\omega_U,0,0,0),
\qquad\dim U=p,
\tag{1}
$$

or

$$
\lambda=(\alpha,b\omega_U,c\omega_U,0),
\qquad\dim U=p+1,
\quad\alpha\in\Lambda^pU,
\quad(b,c)\ne(0,0).
\tag{2}
$$

Their joint support dimensions are respectively $m=p$ and $m=p+1$. The contraction map and its homogeneous first fiber are

$$
f_\lambda:\mathcal E\to U,
\qquad f_\lambda(\tau)(v)=\lambda(v\tau),
\qquad F_\lambda=\ker f_\lambda.
\tag{3}
$$

Thus $F_\lambda$ has codimension $m$, and its conormal is $N=\partial\lambda$. The new [relative Cartan codimension theorem](global-section-relative-cartan-codimension.md) gives the following exact alternative for a fixed source and its genuine leading cycles on this fiber:

$$
\boxed{
Q_{k,v}|_{F_\lambda}=0\text{ for every }v,
\quad\text{or every common cycle zero component has codimension}
\ge m-1\text{ in }F_\lambda.
}
\tag{4}
$$

Its proof uses the actual quotient $\mathcal E^*/N$: for every nonzero class $\mu$ there, the bad-vector locus

$$
\{v:\iota_v\mu\in\iota_vN\}
$$

has codimension at least $m-2$. Projective incidence then detects every relative conormal space of dimension at most $m-2$. The gradient and common-radical argument proves (4).

The same note proves the full affine statement separately. If the exact second equation has a component of relative codimension $c$ on a nonempty affine first fiber, dilating that component produces an equidimensional cone inside the quadratic leading potential and hence inside its cycles. Therefore

$$
\boxed{c\le m-2
\quad\Longrightarrow\quad Q_{k,v}|_{F_\lambda}=0\text{ for every }v.}
\tag{5}
$$

This implication retains all lower-degree second terms before degeneration. It does not replace the full affine equation by a homogeneous model.

## The exact global-fiber codimension

Let $K\subseteq K_1$ be a fixed actual source space, $h=\dim K$, and let the complete first map have generic rank $R$ and corank $f=h-R$. Suppose the generic actual global subspace in its first kernel has dimension $g>0$. Write

$$
Y=\overline{\{[k]:0\ne k\text{ is the line value of a generic global section}\}}
\subseteq\mathbb P(K),
\qquad d=\dim Y.
$$

More precisely, $Y$ is the image closure of the projectivized generic global-kernel bundle over the omitted coefficient open. Its source is irreducible of dimension $\dim\mathcal E+g-1$, so the generic fiber over $Y$ has dimension $\dim\mathcal E+g-1-d$.

Assume that the response at a generic point $[k]\in Y$ has rank one and a volume-type tuple of support dimension $m$. Its complete first-compatible omitted fiber is a nonempty affine space of dimension $\dim\mathcal E-m$. Consequently its global fiber has exact relative codimension

$$
\boxed{c=d-m-g+1.}
\tag{6}
$$

In particular $c\ge0$. The source can vary with the omitted tuple; (6) is obtained by fixing a generic point of its image and applying the fiber-dimension theorem.

The exact second equation is polynomial of degree at most two on this fixed first fiber. Its quadratic translation part is the actual generalized-transport cycle on $F_{\lambda(k)}$. Combining (5) and (6),

$$
\boxed{d-m-g+1\le m-2
\quad\Longrightarrow\quad
Q_{k,v}|_{F_{\lambda(k)}}=0
\text{ for generic }[k]\in Y\text{ and every }v.}
\tag{7}
$$

No assertion that the entire first fiber is global is needed. The quantitative relative bound supplies the vanishing even when the global fiber is cut out by several additional conditions.

## When the fiber conclusion excludes the actual family

Assume in addition that $Y$ spans $\mathbb P(K)$ and that the actual coefficient response has one common output on all of $K$:

$$
\Gamma_k=q\otimes\lambda(k),\qquad0\ne q\in\bar T^2/JP.
\tag{8}
$$

Compatibility and the spanning assumption also make the constant first map have output $q$. The unique generalized transports use one representative of that same $q$.

If $\dim\lambda(K)\ge2$, impose the following explicit source-image condition: for generic $v$, the projective base locus of the linear system

$$
\{\lambda(-)(\theta):\theta\in\mathcal A_v\}\subseteq K^*
\tag{9}
$$

has intersection with $Y$ of codimension at least two. By the hyperplane-section lemma in [global-section-third-shadow-cartan.md](global-section-third-shadow-cartan.md), a general member then has a reduced section spanning its hyperplane. A sufficient numerical condition is

$$
\operatorname{rank}[k\mapsto\lambda(k)|_{\mathcal A_v}]>h-d,
\tag{10}
$$

since its projective base then has dimension smaller than $d-1$. This condition is stated rather than inferred from nondegeneracy alone.

Under (7), the exact volume double-contraction identity projects $F_{\lambda(k)}$ to the hyperplane $\lambda(k)(\theta)=0$ on $\mathcal A_v$. Thus the linear map in $k$,

$$
k\longmapsto Q_k(\theta),
$$

vanishes on the general reduced hyperplane section of $Y$. Its spanning property makes that map proportional to $\lambda(-)(\theta)$ on the entire source $K$. Two independent restricted linear functionals remove rational denominators and give a common coefficient-linear quotient. The raw vector-slice overlap argument then glues it to one map $\mathcal R$ with

$$
F_\theta T_k(\theta)=\lambda(k)(\theta)\mathcal R(\theta)
\quad\text{for all }k\in K\text{ on all common-vector slices}.
\tag{11}
$$

The reusable [actual common-response exclusion](global-section-joint-support-closure.md) contradicts (11). It retains the prescribed carrier quotient and uses the same fixed multiplier, endpoints, and actual derivation family.

The case $\dim\lambda(K)=1$ does not require (9). Write $\lambda(k)=a(k)\lambda_0$. Its translation fiber is the same $F_{\lambda_0}$ for every generic source. The source-linearity of the cycles and the spanning of $Y$ extend (7) to every $k\in K$. Choose a nonzero $z\in\ker a$; such a vector exists here because the positive response and a global kernel require $h\ge m+1>1$.

This $z$ is invisible, and its cycles vanish on $F_{\lambda_0}$. The actual tuple $\lambda_0$ annihilates ineffective inputs and both pencil directions. For pure type (1), the saved single-functional sharp-transport and individual derivation theorem make $z=0$. For mixed type (2), one-functional division and the common carrier gauge make the corrected transport pure critical; its active odd input forces the gauge multiplier to be zero, after which fixed-cycle faithfulness again gives $z=0$. This is the zero-fiber faithfulness argument in [global-section-two-kernel-volume.md](global-section-two-kernel-volume.md), and it needs only the cycle identity, not a full Cartan boundary. Both conclusions contradict the choice of $z$.

We have therefore proved the following uniform statement.

**Theorem.** Under (8), a spanning global source image, and either the base-locus condition (9) or a one-dimensional coefficient-functional image, a generic nonzero global kernel with volume-type response must satisfy

$$
\boxed{d-m-g+1\ge m-1,
\qquad\text{equivalently}\qquad g\le d-2m+2.}
\tag{12}
$$

This excludes every relative global-fiber gap from zero through $m-2$ at once. It is not merely the codimension-one case used for the preceding source threshold.

## Dense global image gives an unconditional version within these response types

Now suppose the global source image is all of $\mathbb P(K)$, and its generic response is volume-type. No common output needs to be assumed.

The augmented actual matrix $(\Gamma_k,c(k))$ has rank one for every generic source by compatibility, hence throughout its linear image. A rank-one linear matrix space has a common output or a common column factor. The latter would make the full first kernel fixed, because its first map has the form

$$
Q(k)\otimes\bigl(b_0+f_{\lambda_0}(\tau)\bigr).
$$

Its global image would lie in the proper fixed space $\ker Q$, contradicting density. Thus the common output (8) follows.

If the coefficient-functional image has dimension at least two, its contractions have rank at least two for generic $v$: pointwise proportionality of two contraction maps of rank at least two would make the original tuples proportional. Therefore the base locus in (9) has codimension at least two in $Y=\mathbb P(K)$. The scalar-functional alternative was handled separately above.

Density of the global image implies density of the first image. Comparing the dimension of the projectivized first-kernel bundle with its affine source fibers gives $R=m$ and $f=h-m$. Formula (6) becomes

$$
c=f-g.
$$

Thus (12) gives

$$
\boxed{f-g\ge m-1,
\qquad g\le h-2m+1.}
\tag{13}
$$

In the two actual volume cases this says

$$
\boxed{
\begin{array}{c|c|c|c}
\text{generic response}&R&m&\text{necessary bound for a dense global image}\\ \hline
\text{pure critical volume}&p&p&g\le h-2p+1\\
\text{mixed odd volume}&p+1&p+1&g\le h-2p-1.
\end{array}}
\tag{14}
$$

Consequently no positive global kernel of pure volume type can have dense image when $h\le2p-1$, and none of mixed volume type can have dense image when $h\le2p+1$. These statements allow arbitrary first and global corank. They are stronger than a dense first-line statement, but retain the volume-type and dense-global-image hypotheses.

## Comparing the first image with a proper global image

Let $Y_F$ be the first-kernel source image, and suppose its generic response and the generic response on $Y$ have the same volume support dimension $m$. Put $e=\dim Y_F-\dim Y$. The first incidence has dimension $\dim\mathcal E+f-1$, so

$$
\dim Y_F=m+f-1.
$$

Equation (6) then becomes the exact relation

$$
\boxed{c=f-g-e.}
\tag{15}
$$

Under the common-output and source-image conditions of the theorem, survival requires

$$
\boxed{f-g\ge e+m-1.}
\tag{16}
$$

Thus for a pure critical volume it excludes $f-g\le e+p-2$, and for a mixed odd volume it excludes $f-g\le e+p-1$. When $Y=Y_F$, take $e=0$. If the response support changes on the proper global image, use (6) directly; formula (15) is not asserted across such a rank-stratum change.

## A fixed invisible family on one annihilating volume fiber

There is also a useful coefficient-rank consequence independent of a moving global image. Fix one actual volume-type tuple $\lambda$ annihilating ineffective inputs and both pencil directions. Let $Z_0\subseteq Z_{\mathrm{inv}}$ be any fixed invisible source subspace.

Zero-fiber faithfulness above excludes the first alternative of (4) for every nonzero $z\in Z_0$. Hence every fixed-source relative Cartan zero locus on $F_\lambda$ has codimension at least $m-1$. Projective incidence over a fixed subspace of $Z_0$ of dimension at most $m-1$ then gives generic injection on that subspace. Equivalently,

$$
\boxed{\operatorname{rank}_{\mathrm{gen},\,\tau\in F_\lambda}
(\mathcal P_\tau|_{Z_0})
\ge\min\{\dim Z_0,m-1\}.}
\tag{17}
$$

This is a relative estimate on one prescribed free fiber, not the already known absolute estimate on unrestricted omitted coefficients. It may be used in cancellation arguments while retaining every fixed invisible direction.

All conclusions are over the fixed generic actual coefficient field and remain valid after field extension. The needed open conditions spread through the actual coefficient family. No stronger unrestricted global bound or RC conclusion is inferred from these conditional image statements alone.

No RESULT edit or commit was made.
