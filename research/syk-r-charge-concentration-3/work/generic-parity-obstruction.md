# Scope of the top-wedge parity obstruction

Date: 2026-10-28. Status: general argument complete; independent review pending. This is an obstruction to a proposed disproof method, not a proof of RC and not a counterexample. No finite parameter enumeration or numerical rank calculation is used.

## Statement

Let $q\ge3$ be odd, let $N\ge q$, and fix $E^p=\Lambda^p\mathbb C^N$ together with a nonzero volume functional. Write

$$
\langle x,y\rangle=\operatorname{vol}(x\wedge y),
\qquad x\in E^p,\quad y\in E^{N-p}.
\tag{1}
$$

Consider the larger class of abstract degree-$q$ differentials $D$ on these fixed graded vector spaces satisfying

$$
D^2=0,
\qquad
\langle Dx,y\rangle=(-1)^p\langle x,Dy\rangle
\quad(x\in E^p,\ y\in E^{N-p-q}).
\tag{2}
$$

Every exterior multiplication differential $d_C=C\wedge(-)$ satisfies (2). The abstract class imposes no exterior-module relation on $D$.

**Theorem.** For every admissible $(N,q)$ there exists a $D$ satisfying (2) whose cohomology obeys the displayed [RC proposition](../input/39-syk-r-charge-concentration.md) in every nonzero-index residue and vanishes outside the closed window

$$
|2p-N|\le q.
\tag{3}
$$

For odd $N$, put $b=(N-q)/2$ and

$$
t=\sum_{k=0}^{\lfloor b/q\rfloor}(-1)^k\binom N{b-kq}.
\tag{4}
$$

The constructed cohomology in the sole zero-index residue consists of equal endpoint dimensions

$$
h_D^b=h_D^{b+q}=\varepsilon,
\qquad
\varepsilon=
\begin{cases}
0,&b\text{ even},\\
t\bmod2,&b\text{ odd},
\end{cases}
\tag{5}
$$

and is zero at every other degree of that residue. Thus dimension, square-zero, grading, exact top-wedge adjoint signs, and all parity constraints obtained solely from those data are jointly consistent with RC for all parameters. A structural generic counterexample must use another property of exterior multiplication.

## Index sign

The dimension argument needs the sign of the Euler index at the nearest central degree. For completeness, the absorbing-walk proof recorded in [the one-factor Koszul note](balanced-koszul.md#index-sign-from-an-absorbing-walk) gives it uniformly.

For $k\equiv N\pmod2$, set

$$
F_N(k)=\sum_{j\in\mathbb Z}(-1)^j
\binom N{(N+k)/2+jq},
\tag{6}
$$

with out-of-range binomial coefficients zero, and set $F_N(k)=0$ for the other parity. Symmetry, reindexing, and Pascal's identity give

$$
F_N(-k)=F_N(k),\qquad
F_N(k+2q)=-F_N(k),\qquad
F_N(\pm q)=0,
\tag{7}
$$

$$
F_{N+1}(k)=F_N(k-1)+F_N(k+1).
\tag{8}
$$

On $|k|<q$, the initial condition is $F_0(k)=\mathbf1_{k=0}$. Consequently $F_N(k)$ counts nearest-neighbor walks of length $N$ from zero to $k$ staying in $(-q,q)$. It is positive whenever $|k|<q$, $N\ge|k|$, and $k\equiv N\pmod2$: take the direct walk and insert two-step backtracks at zero. The assumption $q\ge3$ keeps those backtracks inside the interval.

If $p=a+cq$, then

$$
F_N(2p-N)=(-1)^c\chi_a(N,q).
\tag{9}
$$

Each residue has exactly one representative in the strict window $|2p-N|<q$, except for the tied odd-$N$ residue with representatives $b,b+q$ on the boundary. Equation (9) therefore proves that all the other indices are nonzero and have the sign required for cohomology at their unique central degree. The tied residue has index zero by (7).

## Unpaired residue construction

Reflection $p\mapsto N-p$ sends residue $a$ to $a^\vee=N-a\pmod q$. As $q$ is odd, exactly one residue is fixed by this reflection. All the other residues occur in pairs.

First consider a residue with chain degrees $a+jq$, $0\le j\le L$, dimensions

$$
n_j=\binom N{a+jq},
\tag{10}
$$

and unique closest central position $c$. The sequence is nondecreasing up to $c$ and nonincreasing afterwards. This follows from binomial symmetry and monotonicity with the distance from $N/2$.

Let $r_j$ denote the proposed rank from position $j$ to $j+1$. Determine the lower ranks by

$$
r_{-1}=0,\qquad r_j=n_j-r_{j-1}\quad(0\le j<c),
\tag{11}
$$

and the upper ranks by

$$
r_L=0,\qquad r_{j-1}=n_j-r_j\quad(L\ge j>c).
\tag{12}
$$

Monotonicity proves inductively that these ranks are nonnegative and do not exceed the adjacent dimensions. At the central position, the remaining dimension is

$$
h=n_c-r_{c-1}-r_c
=(-1)^c\sum_{j=0}^L(-1)^j n_j
=|\chi_a(N,q)|>0.
\tag{13}
$$

The last equality follows from (9). In particular, $r_{c-1}+r_c\le n_c$.

Choose decompositions

$$
E^{a+jq}=B_j\oplus H_j\oplus L_j,
\qquad
\dim B_j=r_{j-1},\quad \dim L_j=r_j,
\tag{14}
$$

where $H_j=0$ except for the central $H_c$ of dimension $h$. Map $L_j$ isomorphically onto $B_{j+1}$ and annihilate $B_j\oplus H_j$. This gives a square-zero differential with exactly the desired cohomology on this chain.

For one representative of each pair $a\ne a^\vee$, make this construction freely and define the other chain by the adjoint relation (2). That relation is consistent under taking the adjoint twice: graded symmetry of (1) and oddness of $q$ supply the same sign on the reflected arrow. The square of the reflected differential is zero because it is, up to sign, the adjoint of the first square. The cohomology on the second chain is the dual of the first under reflection, so its unique surviving degree is also the closest central degree and its dimension is its own absolute Euler index.

It remains to construct the single selfdual chain.

## Even ambient dimension

Suppose $N=2m$. The selfdual residue has a middle vertex $E^m$. Construct all arrows below it using (11). Let $R$ be the incoming rank into $E^m$; set $R=0$ if the preceding degree is absent. Reflection will make the outgoing rank equal to $R$. The central cohomology dimension required by (13) is

$$
h=\binom{2m}m-2R=|\chi_a(2m,q)|>0.
\tag{15}
$$

The actual fixed pairing on $E^m$ has symmetry $(-1)^m$. Choose an isotropic subspace $U\subset E^m$ of dimension $R$ and arrange for it to be the image of the incoming arrow. Such a subspace exists:

* If $m$ is even, the pairing is nondegenerate symmetric over $\mathbb C$, and (15) gives $R\le\lfloor\dim E^m/2\rfloor$.
* If $m$ is odd, the pairing is alternating, and $\binom{2m}m=2\binom{2m-1}{m-1}$ is even. Again (15) gives the required isotropic dimension bound. In this case $h$ is automatically even.

Define every arrow above the middle by (2). The only new square-zero condition occurs across the middle and is precisely isotropy of $U$: if $A$ is the incoming arrow, then its signed adjoint composed with $A$ vanishes exactly when $\langle Ax,Ay\rangle=0$ for all $x,y$.

The middle cohomology is $U^\perp/U$, with dimension (15), and all other degrees of this chain are exact. This also identifies the entire central parity constraint: when $m$ is odd, the induced pairing on cohomology is alternating, but the Euler-required dimension already has even parity.

## Odd ambient dimension

Suppose $N$ is odd. The selfdual chain has two middle vertices $E^b,E^{b+q}$, where $b=(N-q)/2$. It is the zero-index residue. Construct the lower arrows by (11), up to but excluding the central arrow, and construct the upper arrows by adjunction.

Let

$$
U=\operatorname{im}D_{b-q}\subset E^b,
\qquad \dim U=R,
\qquad T=E^b/U.
\tag{16}
$$

The lower rank recurrence gives

$$
\dim T=\binom Nb-R
=\sum_{k=0}^{\lfloor b/q\rfloor}(-1)^k\binom N{b-kq}
=t.
\tag{17}
$$

The adjoint relation identifies $\ker D_{b+q}$ with the annihilator $U^\perp\subset E^{b+q}$ and hence with $T^*$. Thus the remaining central arrow must factor as

$$
E^b\longrightarrow T
\xrightarrow{\beta}T^*
\simeq U^\perp\longrightarrow E^{b+q}.
\tag{18}
$$

The adjoint condition on this arrow says exactly that the bilinear form

$$
B(\bar x,\bar y)=\langle D_bx,y\rangle
\tag{19}
$$

has symmetry $(-1)^b$. Indeed,

$$
\langle D_bx,y\rangle
=(-1)^b\langle x,D_by\rangle
=(-1)^b\langle D_by,x\rangle,
\tag{20}
$$

because $b(b+q)$ is even. Factorization (18) makes both square-zero relations across the middle automatic.

If $b$ is even, choose a nondegenerate symmetric form on $T$. If $b$ is odd, choose an alternating form of rank $2\lfloor t/2\rfloor$. The cohomology at each of the two central vertices has dimension

$$
t-\operatorname{rank}\beta=\varepsilon,
\tag{21}
$$

where $\varepsilon$ is (5). Every other vertex of the selfdual chain is exact. The construction now proves the theorem.

There is also a useful necessary conclusion for an actual exterior multiplier. Whenever its selfdual odd-$N$ chain is exact at every degree below $b$, top-wedge duality makes it exact above $b+q$, and the same reduction applies. If $b$ is odd, then

$$
h_C^b=h_C^{b+q}\equiv t\pmod2.
\tag{22}
$$

The parity belongs to the reduced dimension $t$, not necessarily to the unreduced binomial coefficient $\binom Nb$. It can force an endpoint pair even when the unreduced central block has even size. This is still fully compatible with RC and with the closed window.

## Invariance under compatible cancellation

The immediate transpose check in the [inherited obstruction note](../../syk-r-charge-concentration-2/work/obstruction-route.md) locates a selfpaired arrow at $2p+q=N$. The construction above strengthens that check by realizing all residues simultaneously and by computing the dimension after the exact lower part has been removed.

A homogeneous cancellation of contractible summands preserves the physical degree of the differential, namely $q$. If cancellation also respects (1)--(2), the surviving pairing continues to pair only degrees adding to $N$. Reflection therefore acts on the surviving vertices and arrows by

$$
p\longmapsto N-p,
\qquad
(p\longrightarrow p+q)\longmapsto
(N-p-q\longrightarrow N-p).
\tag{23}
$$

There are only two possible fixed locations:

* A fixed vertex requires $p=N/2$. Its inherited symmetric or alternating cohomology pairing is the even-$N$ situation above.
* A fixed arrow requires $p=(N-q)/2$. Since $q$ is odd, this requires odd $N$ and is exactly the tied endpoint arrow. Its inherited symmetric or alternating quotient block is (18).

Away from these locations, the inherited pairing identifies two different graded spaces or two different arrows. It equates their ranks or dimensions, but does not itself impose even rank on either member. The constructed complex shows that all such equalities and the fixed-location parity constraints can hold simultaneously with RC. Hence no grading-preserving cancellation using only top-wedge duality can convert these constraints into a universal off-center nonzero-index defect.

This is a statement about constraints inherited solely from (1)--(2). It does not classify extra bilinear forms supplied by a special symmetry, identifications between representation multiplicity spaces, or covariants of the coefficient $C$. Those are additional structures and are outside the theorem.

## Remaining distinction from exterior multiplication

The constructed $D$ need not be multiplication by an element of $E^q$. In particular, exterior multiplication has the additional identity

$$
d_C(v\wedge x)=-v\wedge d_C(x)
\qquad(v\in V),
\tag{24}
$$

which was never imposed. Conversely, a degree-$q$ linear map satisfying (24) is determined by $D(1)$ and equals multiplication by that $q$-form. Thus the omitted relation is substantive: it supplies exactly the exterior-module structure that an actual witness or an actual obstruction must address.

The theorem neither proves that the abstract differential lies in the exterior-multiplication family nor proves that a deformation into that family exists. It rules out a universal generic-disproof argument based only on the dimensions, square-zero equation, and the inherited top-wedge parity. An exterior-module syzygy, parameter-dependent covariant, or additional representation constraint could still force cohomology that is absent from these abstract complexes; establishing such an obstruction remains open here.
