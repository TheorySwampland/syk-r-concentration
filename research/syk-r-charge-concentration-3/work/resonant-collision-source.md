# Explicit sources on the collision resonance family

Date: 2026-10-28. Status: the source construction and contraction identities below are proved directly; independent review pending.

For every auxiliary collision parameter $q=3i$ with $i\ge3$, there are explicit actual leading sources for which both resonance residues are nonzero:

$$
\boxed{\lambda_C=(i-1)!,\qquad \lambda_D=(2i)!.}
\tag{1}
$$

The formulas hold for every pairwise-distinct configuration of the actual C and D direction weights, using the same weights in $f_u$ and $f_{u^2}$. The leading sources belong to the complete first- and second-normal kernel. Their nonzero primitive square-lift classes follow from the already proved repair criterion; no claim about the remaining third string coefficient or the full RC proposition is made here.

## One triple

On a Boolean algebra let $f_a$ delete site a, and write

$$
f=\sum_a f_a,\qquad F=\sum_a u_af_a,\qquad
M=\sum_a u_a^2f_a.
$$

For an ordered triple $T=(a,b,c)$ with distinct weights, put

$$
\ell_T=(u_b-u_c)z_a+(u_c-u_a)z_b+(u_a-u_b)z_c,
$$

$$
\Delta_T=(u_a-u_b)(u_a-u_c)(u_b-u_c),
\qquad \tau_T=\frac{\ell_T}{\Delta_T}.
\tag{2}
$$

The three coefficient sums give

$$
f\ell_T=0,\qquad F\ell_T=0,
$$

$$
M\ell_T
=u_a^2(u_b-u_c)+u_b^2(u_c-u_a)+u_c^2(u_a-u_b)
=\Delta_T.
$$

Consequently

$$
\boxed{f\tau_T=F\tau_T=0,\qquad M\tau_T=1.}
\tag{3}
$$

The normalization fixes the Vandermonde sign in the residue calculation.

## Product on disjoint support

Boolean deletion is not a derivation of arbitrary products. It does obey the usual product rule when the factors use disjoint sets of sites: each site can occur in at most one factor, and deletion of a squarefree monomial therefore acts on that factor alone.

For m disjoint triples, define

$$
\eta_m=\prod_{t=1}^m\tau_{T_t}.
$$

Equations (3) and the disjoint-support rule prove

$$
f\eta_m=F\eta_m=0,
$$

$$
M^k\eta_m
=k!\sum_{\substack{S\subseteq\{1,\ldots,m\}\\|S|=k}}
\prod_{t\notin S}\tau_{T_t},
\qquad 0\le k\le m.
\tag{4}
$$

Indeed each factor can be differentiated at most once, because it is linear and its first M derivative is one. For each selected k-element set of factors, the k deletion orders give the factor $k!$. In particular

$$
\boxed{M^m\eta_m=m!\ne0.}
\tag{5}
$$

## The actual C and D source

Take $q=3i$, $i\ge3$, with C containing $3i$ sites and D containing $6i$ sites. Let their actual direction weights be v and w, respectively, pairwise distinct within each block. Set $F_C=f_v$, $M_C=f_{v^2}$ and $F_D=f_w$, $M_D=f_{w^2}$.

Partition D into $2i$ disjoint triples and form

$$
\eta=\prod_{t=1}^{2i}\tau_{D_t}(w).
$$

Then

$$
\boxed{\eta\in P_{2i}(T_D)\cap\ker F_D,
\qquad M_D^{2i}\eta=(2i)!.}
\tag{6}
$$

On C, choose $i-1$ disjoint triples and put

$$
\alpha=\prod_{t=1}^{i-1}\tau_{C_t}(v).
$$

Use two sites a,b of the remaining triple to define

$$
\theta=\frac{z_a-z_b}{v_a-v_b},\qquad
\xi=\theta\alpha.
\tag{7}
$$

The supports of $\theta$ and $\alpha$ are disjoint. Also $f_C\theta=0$ and $F_C\theta=1$. Therefore

$$
\boxed{\xi\in P_i(T_C),\qquad F_C\xi=\alpha,
\qquad F_C^2\xi=0,}
\tag{8}
$$

$$
\boxed{M_C^{i-1}F_C\xi=M_C^{i-1}\alpha=(i-1)!.}
\tag{9}
$$

Equations (6) and (9) give exactly the two scalar residues (1), not merely nonzero dimensions for their possible images.

Every coefficient in these vectors is rational in the actual weights with denominator a product of within-triple differences. Thus the same formula works throughout the distinct-weight locus. Centering either weight vector changes neither the vectors nor their residues: the coefficients in (2) and (7) use only differences, F is unchanged on primitives, and $M\mapsto M+2cF+c^2f$ agrees with M on every joint first-kernel vector on which a residue is evaluated.

## Complete quadratic normal kernel

The pair of primitive degrees is $(i,j)=(i,2i)$, with capacities

$$
A=q-2i=i\ge3,\qquad B=2q-2j=2i.
$$

Put $x=\xi\eta$. It lies in the tensor family

$$
K_{C,2}\otimes K_{D,1}
\subset\mathcal J_{i,2i}
$$

classified in [quadratic collision kernel](quadratic-collision-kernel.md). Explicitly,

$$
F_C^2\xi\otimes\eta=0,\qquad
F_C\xi\otimes F_D\eta=0,\qquad
\xi\otimes F_D^2\eta=0.
\tag{10}
$$

The two actual old-kernel embeddings are

$$
\boxed{x_m=(Lx,q^2x/4),\qquad
x_h=((Y-2X)x,0).}
\tag{11}
$$

The middle primitive x is killed by the ordinary lowering. The highest vector is also primitive, since $f(Yx)=2ix$ and $f(Xx)=ix$. Their old kernel equations follow from the pair capacity $A+B=q$: $LG_0x=0$ and $G_0(Y-2X)x=0$ exceed that capacity by one.

The support theorem in [quadratic collision kernel](quadratic-collision-kernel.md) applies to (10). Hence both vectors (11) lie in the complete first- and second-normal kernel, including the degree-preserving parts of the first source lift. No boundary graph or leading bare-source repair is needed in this interior range.

## Primitive square-lift class

Let $a=M_D\eta$. Both $\alpha$ and a are primitive and killed by their respective first weighted lowerings. Their residue evaluations are

$$
M_C^{i-1}\alpha=(i-1)!,\qquad
M_D^{2i-1}a=(2i)!.
\tag{12}
$$

Use the already proved [exact primitive repair criterion](higher-moment-direction.md), equations (15)–(16), only to interpret these explicit identities. Its hypotheses hold here: on C, $N=3i$, $r=i$, $N-2r=i\ge3$; on D, $N=6i$, $r=2i$, $N-2r=2i\ge6$. The criterion gives

$$
\boxed{\alpha\notin F_C^2P_{i+1}(T_C),\qquad
a\notin F_D^2P_{2i+1}(T_D).}
\tag{13}
$$

These are actual primitive square-lift obstructions. The C vector is already in $\operatorname{im}F_C\cap\ker F_C$, since $\alpha=F_C\xi$. The D vector is in the corresponding numerator as well: the primitive lift from [quadratic collision kernel](quadratic-collision-kernel.md) gives a primitive F-preimage of $M_D\eta$ whenever $\eta\in\ker F_D$.

The [resonance reduction](interior-mixed-residual.md) identifies both resulting quotient spaces as one-dimensional when $q=3i$. Thus (12) supplies explicit nonzero representatives of both scalar field classes. Rescaling $\xi$ by $1/(i-1)!$ and $\eta$ by $1/(2i)!$ normalizes their residues to one if desired. The remaining two-coordinate third string coefficient still has to be evaluated after all CD lower images.

## Uniform power witness

As a byproduct, for any $j\ge1$ and $N\ge3j$, choose j disjoint triples among the N sites and ignore any unused sites. Formula (4) gives

$$
\boxed{M^j:\ker f\cap\ker F\cap(T_N)_j\longrightarrow\mathbb C
\text{ is onto},}
\tag{14}
$$

at every configuration where the chosen triple weights are distinct. The explicit vector $\eta_j/j!$ maps to one. This proves the top-moment power statement directly at its uniform threshold while retaining the exact dependence $M=f_{u^2}$.

Clearing the displayed difference denominators turns all source vectors into polynomial weight fields with nonzero polynomial residues. The construction therefore persists on any further nonempty open of actual direction parameters required by the normal analysis. It supplies explicit leading sources and field classes, not a full-rank coefficient witness for RC.
