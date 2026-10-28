# Actual hook differential and its socle connecting map

Date: 2026-10-28. Status: the two-channel operator and exact hook-strand socle sequence below are proved from the stated inherited inputs; independent review is pending. Their connecting-map kernel remains unknown. No actual first-wall vanishing or nonvanishing is established.

The unit [entry](../ENTRY.md) was read in full. This note refines the actual differential on the [determinant-hook detection ray](matching-superposed-isolation.md#one-determinant-hook-ray-detects-every-first-wall-defect). The exterior-Pieri trace decomposition is inherited from [the vector-field note](vector-field-rigidity.md#highest-weight-reduction-of-the-coefficient-fiber); the new calculation identifies its two coefficient labels on this ray, retains the off-diagonal operator, and computes the resulting connecting map. No finite physical $(q,N)$ enumeration or numerical rank calculation is used.

## Hook and sign dictionary

Let $q\ge5$ be odd, and put

$$
N=3q+3,\qquad
g=\gcd(N,q)=\gcd(3,q),\qquad
d=N/g,\qquad c=q/g.
\tag{1}
$$

For an integer $k\ge0$, write

$$
a=ck,\qquad m=1+dk,\qquad
\lambda=(N^a,N-1),\qquad
\nu=\lambda'=((a+1)^{N-1},a).
\tag{2}
$$

Let $V=\mathbb C^N$, $S=\operatorname{Sym}((\Lambda^qV)^*)$, and let $\mathcal C\in S_1\otimes\Lambda^qV$ be the tautological form. The original universal differential is

$$
\delta(\alpha)=\mathcal C\wedge\alpha.
\tag{3}
$$

Set $p_t=1+q(t+1)$ and $j_t=m+t$ for $t=-1,0,1,2$. The entire strand has exterior degrees

$$
1,\quad q+1,\quad 2q+1,\quad N-2.
\tag{4}
$$

The original irreducible type corresponding to (2) is

$$
(\mathbb S_\nu V)^*\otimes\det V
=\det^{-a}V.
\tag{5}
$$

Indeed $qj_t=aN+p_t-1$. Consequently the full hook multiplicity space at stage $t$ is

$$
\mathcal B_t^a
=\operatorname{Hom}_{\mathrm{GL}(V)}
\left(\det^{-a}V,\,
S_{j_t}\otimes\Lambda^{p_t}V\right).
\tag{6}
$$

Equivalently, its elements are homogeneous polynomial functions $F(\mathcal C;v)$ of degree $j_t$ in $\mathcal C$, linear in $v$, with

$$
F(u\mathcal C;uv)=\det(u)^a\,uF(\mathcal C;v)
\qquad(u\in\mathrm{GL}(V)).
\tag{7}
$$

The differential on (6) is exactly $F\mapsto\mathcal C\wedge F$, with the same $\mathcal C$ in all three arrows.

For completeness, the [accepted clone/sign identification](../../syk-r-charge-concentration-2/work/universal-cycle-matching-complex.md#incidence-sign-and-coefficient-multiplicity) uses $M=qm+2q+2$ and positive chain terms

$$
\operatorname{Sym}^{j}(\Lambda^qV)\otimes\Lambda^{M-qj}V,
\qquad
d_j=\sum_{|I|=q}\partial_{x_I}\otimes(e_I\wedge-).
\tag{8}
$$

A matching face with $j$ edges is oriented by its edge order and belongs to augmented chain degree $j-1$. With the clone-orbit normalization $\Phi_j$ of that source,

$$
\Phi_{j-1}\partial=(-1)^{j-1}d_j\Phi_j.
\tag{9}
$$

Repeated edges of color $I$ contribute the derivative multiplicity $a_I$. Stage multiplication by $(-1)^{\binom j2}$ identifies (9) with $d_j$. Under the apolar pairing $\langle t^A,x^A\rangle=A!$ and the exterior determinant pairing, the transpose of (3) is

$$
\delta_j^*=(-1)^{N-M+j-1}d_j.
\tag{10}
$$

Thus $(-1)^{j(N-M)}\Phi_j$ identifies matching chains with the determinant-dual universal strand. The ordinary-monomial dual basis is $x^A/A!$, so no coefficient multiplicity is lost. Finally the total symmetric-group sign twist transposes the partition: the original type (5) corresponds to $[\lambda]$ in actual matching homology, not to $[\nu]$. In particular,

$$
\dim H^0(\mathcal B_\bullet^a)
=\dim\operatorname{Hom}_{\mathfrak S_M}
\left([\lambda],\widetilde H_{m-1}(\mathcal M_q(M);\mathbb C)\right).
\tag{11}
$$

For sufficiently large $k$, (2) meets all inherited restrictions: $\lambda_1=N$, $\ell(\lambda)=a+1\le m-q-1$, $m\ge6q$, and

$$
\tau_q(\lambda)
=\sum_i\max(\lambda_i-q,0)
=(N-q)(a+1)-1\ge7q+2.
\tag{12}
$$

The accepted one-ray theorem and first-wall torsionfreeness make eventual nonzero homology in (11) equivalent to a generic first-wall defect.

## The two coefficient labels

For any $1\le p\le N-1$, define

$$
J_p:\Lambda^{p-1}V\longrightarrow\operatorname{Hom}(V,\Lambda^pV),
\qquad
J_p(\alpha)(v)=v\wedge\alpha,
\tag{13}
$$

and

$$
\tau_p(F)=\sum_{i=1}^N\iota_{e_i^*}F(e_i),
\qquad
c_p=N-p+1.
\tag{14}
$$

These are independent of the chosen dual bases, and

$$
\tau_pJ_p=c_p I,\qquad
P_p=I-\frac{J_p\tau_p}{c_p},\qquad
Q_p=\ker\tau_p.
\tag{15}
$$

Thus $F=J_p\alpha+X$ uniquely, where $\alpha=\tau_pF/c_p$ and $X=P_pF\in Q_p$. The inherited exterior-Pieri decomposition identifies the two summands as $\Lambda^{p-1}V$ and the irreducible module of highest weight $(1^p,0^{N-p-1},-1)$.

On the hook strand (6), this gives precisely two possible Schur labels in the positive coefficient representation $\operatorname{Sym}^j(\Lambda^qV)$:

$$
\begin{aligned}
\mu_0(p,a)&=((a+1)^{p-1},a^{N-p+1}),\\
\mu_1(p,a)&=((a+1)^p,a^{N-p-1},a-1).
\end{aligned}
\tag{16}
$$

Indeed the polynomial map (7) is a $\mathrm{GL}(V)$ map from $\operatorname{Sym}^j(\Lambda^qV)$ to $\det^a(\Lambda^pV\otimes V^*)$. Formula (16) is the pair of highest weights of that target. Equivalently, these are the two possibilities from the vertical-strip rule for $\nu/\mu$ of size $N-p$. The second term is absent if $a=0$, since it is then nonpolynomial.

The two labels in (16) do not assert multiplicity one in $\operatorname{Sym}^j(\Lambda^qV)$. Every plethysm multiplicity of each label is retained.

Define the scalar and tracefree spaces at each stage by

$$
\begin{aligned}
\mathcal A_t^a
&=\operatorname{Hom}_{\mathrm{GL}(V)}
\left(\det^{-a},S_{j_t}\otimes\Lambda^{p_t-1}V\right),\\
\mathcal Q_t^a
&=\left\{F\in\mathcal B_t^a:\tau_{p_t}F=0\right\}.
\end{aligned}
\tag{17}
$$

The decomposition (15) gives $\mathcal B_t^a=J_{p_t}\mathcal A_t^a\oplus\mathcal Q_t^a$. It preserves the coefficient degree and determinant weight.

## Full projected differential

For $F:V\to\Lambda^pV$, define the actual exterior Jacobian action

$$
K_{\mathcal C}(F)
=\sum_i(\iota_{e_i^*}\mathcal C)\wedge F(e_i).
\tag{18}
$$

The word Jacobian here refers only to the derivation of the exterior algebra with coefficients $F(e_i)$: if $\Theta_F=\sum_i F(e_i)\iota_{e_i^*}$, then $\Theta_F(\mathcal C)=K_{\mathcal C}(F)$. There is no differentiation of the coefficient functions $F(\mathcal C;e_i)$. The factors $\iota_{e_i^*}\mathcal C$ have even exterior degree, so their order relative to $F(e_i)$ introduces no sign.

Since $q$ is odd, the exact identities are

$$
\delta J_p=-J_{p+q}\delta,
\qquad
\tau_{p+q}(\delta F)
=K_{\mathcal C}(F)-\mathcal C\wedge\tau_pF.
\tag{19}
$$

For example $K_{\mathcal C}(J_p\alpha)=q\,\mathcal C\wedge\alpha$, and $q-c_p=-c_{p+q}$, confirming the first identity after taking trace.

On $\mathcal Q_t^a$ put

$$
T_p(X)=\frac{K_{\mathcal C}(X)}{c_{p+q}},
\qquad
D_p(X)=P_{p+q}(\mathcal C\wedge X)
=\mathcal C\wedge X-J_{p+q}T_p(X).
\tag{20}
$$

The actual differential in the coordinates $F=J_p\alpha+X$ is therefore

$$
\boxed{
\begin{pmatrix}\alpha\\X\end{pmatrix}
\longmapsto
\begin{pmatrix}
-\delta&T_p\\
0&D_p
\end{pmatrix}
\begin{pmatrix}\alpha\\X\end{pmatrix}.
}
\tag{21}
$$

The three denominators $c_{p+q}$ at $p=1,q+1,2q+1$ are respectively

$$
2q+3,\qquad q+3,\qquad3.
\tag{22}
$$

In particular the incoming tracefree coefficient is $Q_1=\mathfrak{sl}(V)$, and for an element $A(\mathcal C)$ of that coefficient space,

$$
D_1(A)(v)
=\mathcal C\wedge A(v)
-\frac{v\wedge A(\mathcal C)}{2q+3}.
\tag{23}
$$

Here $A(\mathcal C)$ denotes the exterior derivation action of the matrix $A(\mathcal C)$ on the $q$-form $\mathcal C$, as specified after (18).

Formula (21) gives a short exact sequence of actual complexes,

$$
0\longrightarrow
(\mathcal A_\bullet^a,-\delta)
\xrightarrow{J}
(\mathcal B_\bullet^a,\delta)
\longrightarrow
(\mathcal Q_\bullet^a,D)
\longrightarrow0.
\tag{24}
$$

There are four terms in both the scalar and hook strands for $q\ge5$. No further scalar term occurs because $4q>N$.

The square-zero relations are

$$
D_{p+q}D_p=0,
\qquad
-\delta T_p+T_{p+q}D_p=0.
\tag{25}
$$

They follow directly from (19) and $\delta^2=0$. Thus $D$ alone is the induced quotient differential, while the off-diagonal $K_{\mathcal C}$ in $T$ is the extension data. Replacing (21) by two unrelated diagonal maps discards that data.

## Exact socle connecting map

Write $\mathcal H_j^b$ for universal homology at coefficient degree $j$ and exterior degree $b$. Exterior multiplication by $V$ preserves $j$ and induces its usual graded action on $\mathcal H$. Let

$$
(\operatorname{Soc}_E\mathcal H)_j^b
=\left\{h\in\mathcal H_j^b:v\wedge h=0
\text{ for every }v\in V\right\}.
\tag{26}
$$

At the middle tracefree term $p=q+1$, a cycle $X$ satisfies

$$
\mathcal C\wedge X(v)=v\wedge T,
\qquad
T=\frac{K_{\mathcal C}(X)}{q+3}
\in S_{m+1}\otimes\Lambda^{2q}V.
\tag{27}
$$

Applying $\delta$ once more gives $J_{3q+1}(\mathcal C\wedge T)=0$. The map $J_{3q+1}$ is injective, with trace scalar $3$, so $\mathcal C\wedge T=0$. Equation (27) says that every vector times $[T]$ is a boundary. The connecting map of (24) is therefore

$$
\partial_{\mathrm{soc}}[X]
=\left[\frac{K_{\mathcal C}(X)}{q+3}\right].
\tag{28}
$$

Its image is contained in the determinant-$(-a)$ scalar component of (26). The relation in (25) also shows directly that quotient boundaries change (28) by scalar boundaries.

This image is exactly that component. To prove surjectivity with the polynomial grading intact, take

$$
\eta\in
\operatorname{Hom}_{\mathrm{GL}(V)}
\left(\det^{-a},
(\operatorname{Soc}_E\mathcal H)_{m+1}^{2q}\right).
\tag{29}
$$

All chain spaces at the displayed degree are finite-dimensional rational $\mathrm{GL}(V)$ representations. Exactness of invariants in characteristic zero first gives an equivariant polynomial cycle representative $T$ of $\eta$ in $S_{m+1}\otimes\Lambda^{2q}V$. The socle condition says that the equivariant map $v\mapsto v\wedge T$ lands in

$$
B_{m+1}^{2q+1}
=\delta\left(S_m\otimes\Lambda^{q+1}V\right).
\tag{30}
$$

The surjection in (30) admits an equivariant lift on the required $\det^{-a}V$ component: equivalently, average any linear section over a compact form of $\mathrm{GL}(V)$, or use exactness of $\operatorname{Hom}_{\mathrm{GL}(V)}(\det^{-a}V,-)$. It produces $F\in\mathcal B_0^a$, homogeneous of coefficient degree exactly $m$, satisfying

$$
\mathcal C\wedge F(v)=v\wedge T.
\tag{31}
$$

No $S$-linear section or rational primitive is asserted. Set

$$
\alpha=\frac{\tau_{q+1}F}{2q+3},
\qquad
X=F-J_{q+1}\alpha.
\tag{32}
$$

Then $\tau_{q+1}X=0$, and (19) gives

$$
\mathcal C\wedge X(v)
=v\wedge\left(T+\mathcal C\wedge\alpha\right).
\tag{33}
$$

Taking trace identifies $T_{q+1}(X)=T+\mathcal C\wedge\alpha$, so $D_{q+1}X=0$ and $\partial_{\mathrm{soc}}[X]=[T]=\eta$. The trace correction preserves the cohomology class of $T$, not its chosen representative.

The inherited generic lower gap gives $H^q=0$ at $N=3q+3$. Its universal version follows by the same primitive-scalar-column argument used in [the accepted degree-$q$ input](universal-capelli-threshold.md#the-all-deficit-obstruction): the universal module embeds in the torsionfree quotient by $1\mapsto\mathcal C$, so generic vanishing implies $\mathcal H_j^q=0$ for every $j$. Using this input in the long exact sequence of (24) gives the precise result.

**Theorem.** At every fixed $k\ge0$ in (2), there is an exact sequence

$$
\boxed{
0\longrightarrow
\operatorname{Hom}_{\mathrm{GL}(V)}
\left(\det^{-a}V,\mathcal H_m^{q+1}\right)
\longrightarrow
H^0(\mathcal Q_\bullet^a,D)
\xrightarrow{\ \partial_{\mathrm{soc}}\ }
\operatorname{Hom}_{\mathrm{GL}(V)}
\left(\det^{-a},
(\operatorname{Soc}_E\mathcal H)_{m+1}^{2q}\right)
\longrightarrow0.
}
\tag{34}
$$

The first term is the actual matching-homology multiplicity space in (11), up to the determinant-dual identification. The second term is the homology of the full projected differential (20), not a single chosen coefficient vector. The right term is the exact socle component (29).

## Relation to the generator gap and remaining kernel

After specialization to a generic coefficient and choosing a volume form, the inherited [socle/generator duality](generic-generator-gap.md#dual-generator-bound) gives

$$
\operatorname{Soc}(H_{\mathcal C})^{2q}
\simeq
\left(
H_{\mathcal C}^{q+3}/
V H_{\mathcal C}^{q+2}
\right)^*.
\tag{35}
$$

The same note proves that a hypothetical first-wall defect has bottom degree $q+1$ and generator gap exactly two. Thus (34) is a hook-strand refinement of the existing generator-gap/socle mechanism: it gives an explicit tracefree lift and its connecting operator at the fixed polynomial coefficient degree. It is not an independent solution of the generator problem.

In particular a nonzero class in $H^0(\mathcal Q_\bullet^a,D)$ alone is not a counterexample. Such a class can map nontrivially to the socle term in (34). The desired first-wall exactness on this hook is precisely injectivity of $\partial_{\mathrm{soc}}$: every tracefree cycle whose $K_{\mathcal C}/(q+3)$ is a scalar boundary must be an incoming tracefree boundary. This injectivity is not proved here.

Equivalently, the unresolved polynomial implication is the following. Given $X\in\mathcal Q_0^a$ and $\beta\in\mathcal A_0^a$ satisfying

$$
D_{q+1}X=0,\qquad
K_{\mathcal C}(X)=(q+3)\mathcal C\wedge\beta,
\tag{36}
$$

one must produce a tracefree $A\in\mathcal Q_{-1}^a$, homogeneous of coefficient degree $m-1$, such that

$$
X(v)
=\mathcal C\wedge A(v)
-\frac{v\wedge A(\mathcal C)}{2q+3}.
\tag{37}
$$

The associated actual universal cycle is $F=X+J_{q+1}\beta$, since (19) gives $\delta F=0$. If it is an incoming boundary, applying $P_{q+1}$ gives (37). Conversely (37) makes the class of $X$ zero in the middle quotient homology, and the injection in (34) makes the class of $F$ zero. Thus (36)--(37) reformulates precisely the unknown kernel; it is not a weaker chain-occurrence condition.

The [generic invariant-field model](matching-hook-descent.md) preserves the same differential and its residual rank, and [the gradient endpoint splitting](matching-hook-differential.md) supplies projections that eliminate the lower and upper endpoint images after localization. Those constructions can be combined with (21); neither permits dropping $T_p$ before homology is taken. The unknown kernel in (34) remains the actual first-wall question, with the full coefficient multiplicities and all three maps retained.
