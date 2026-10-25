# Actual multiplier rank and high-factor incidence

Date: 2026-10-25. Author: Lacia research team.

Status: proved consequences of the balanced principal-generation and linear-shadow theorems, awaiting independent review. Full actual multiplier span detects every column class. Eight generic actual multipliers detect the locus with at least $q-2$ linear annihilators. Every decomposable multiplier has an exact coefficient-independent column rank, which makes any ten decomposable multipliers insufficient for odd $q\ge11$. No bound sufficient for ten unrestricted multipliers on the remaining locus is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, and put $E=\Lambda R$. Assume that $\gamma\in E_q$ is balanced:

$$
\gamma:E_j\longrightarrow E_{j+q}
\quad\text{is injective for }j\le q-1.
$$

Write $H=\operatorname{Ann}(\gamma)/(\gamma)$, $A=H^q$, $B=H^{q+1}$, and $P=E_{q-3}$. Exterior duality identifies $H^{2q-2}=A^*$ and $H^{2q-3}=B^*$, after choosing a volume on $R$.

For $0\ne b\in B$, define the actual multiplier rank

$$
\rho(b)=\operatorname{rank}\left(P\longrightarrow A^*,\quad D\longmapsto Db\right).
\tag{1}
$$

All maps in this note retain the principal boundary spaces.

## Full span

The [balanced principal-generation theorem](balanced-transverse-lift.md#balanced-principal-generation) proves

$$
\operatorname{Ann}(\gamma)=E\operatorname{Ann}(\gamma)^q.
$$

Quotienting by $(\gamma)$ gives $H=EA$, and therefore

$$
\boxed{E_{q-3}A=H^{2q-3}.}
\tag{2}
$$

Dualizing (2) proves that the full family of actual multipliers $D\in P$ separates $B$, for every balanced coefficient. This is a corollary of the existing generation theorem; it does not supply a bounded-size separating family.

There is also an exact literal rank formulation. Choose cycle representatives $\widetilde a\in\operatorname{Ann}(\gamma)^q$ and $\widetilde b\in\operatorname{Ann}(\gamma)^{q+1}$. The map

$$
\nu_b:A\longrightarrow E_{2q+1},\qquad
a\longmapsto\widetilde a\widetilde b
\tag{3}
$$

is independent of these representatives: changing either representative by its incoming $\gamma$-boundary gives zero after multiplication by the other cycle. The perfect pairing $E_{q-3}\otimes E_{2q+1}\to\det R$ identifies (3) with the transpose of (1). Consequently

$$
\boxed{\rho(b)=\operatorname{rank}\nu_b.}
\tag{4}
$$

Thus the missing rank strata are actual cross-annihilator strata of the principal degree-$q$ cycle space.

## Uniform rank

Every nonzero $b\in B$ satisfies

$$
\boxed{\rho(b)\ge q+1.}
\tag{5}
$$

Indeed, (2) and duality give some $D$ with $Db\ne0$. Since $P=R E_{q-4}$, some $F\in E_{q-4}$ has $w=Fb\ne0$ in $H^{2q-3}$. The [sharp linear-shadow theorem](balanced-linear-shadow-threshold.md#sharp-rank-of-one-class) gives

$$
\operatorname{rank}\left(R\longrightarrow H^{2q-2},\quad x\longmapsto xw\right)\ge q+1.
$$

This map is the restriction of (1) along $x\mapsto xF$, proving (5).

## Linear annihilator and boundary

Let $L\subset R$ have dimension $\ell$ and annihilate $b$ cohomologically. Put $S=R/L$ and $\bar\gamma=\gamma\bmod L$. The relative Cartan argument of the [linear-shadow quotient formula](balanced-linear-shadow-threshold.md#exact-quotient-formula), applied here in degree $q+1$, gives

$$
\boxed{
(0:_H L)^{q+1}\cong\det L\otimes H_{\bar\gamma}^{q+1-\ell}.
}
\tag{6}
$$

For clarity, the primitives now have degree two: $x\widetilde b=\gamma a_x$. Their uniqueness and the degree-three lower gap give $xa_y+ya_x=0$. Relative Cartan contraction writes $a_x=xc$ for a single degree-one form $c$. Thus $\widetilde b+\gamma c=\operatorname{vol}_L t$. The same lower gap shows that boundaries divisible by $\operatorname{vol}_L$ come precisely from quotient boundaries, proving (6).

Choose the resulting representative

$$
b_0=\operatorname{vol}_L t\in E_{q+1}.
$$

If an actual multiplier product is a boundary,

$$
Db_0=\gamma a_D,\qquad a_D\in E_{q-2},
\tag{7}
$$

then every $x\in L$ gives $\gamma(xa_D)=0$. Balancedness in degree $q-1$ therefore forces $xa_D=0$. Hence

$$
\boxed{
a_D\in\det L\otimes\Lambda^{q-2-\ell}S.
}
\tag{8}
$$

This is a restriction on the actual boundary primitive, rather than an ambient-cycle replacement.

Multiplication by any nonzero degree-$(q+1)$ form has ambient rank at least $\binom{2q-3}{q-3}$ in multiplier degree $q-3$. To see this directly, choose a nonzero coordinate coefficient on an index set $I$ of size $q+1$, and multiply by the degree-$(q-3)$ monomials on the complement of $I$. Projection onto the components containing all of $I$ makes their images independent.

The boundary intersection in (7) has dimension at most $\binom{n-\ell}{q-2-\ell}$ by (8). Consequently

$$
\boxed{
\rho(b)\ge
\binom{2q-3}{q-3}
-\binom{3q-2-\ell}{q-2-\ell}.
}
\tag{9}
$$

Binomial coefficients with negative lower index are zero. In particular, $\ell\ge q-1$ gives the full ambient binomial lower bound, while $\ell=q-2$ loses at most one dimension. One may combine (9) with (5) when the displayed difference is small or negative.

## High-factor incidence

**Theorem.** For every balanced $\gamma$, eight generic actual multipliers in $E_{q-3}$ jointly detect every nonzero $b\in B$ satisfying

$$
\dim\{x\in R:xb=0\text{ in }H\}\ge q-2.
\tag{10}
$$

Let $X\subset\mathbb P(B)$ be the closed locus in (10). Choose a $(q-2)$-plane $L$ in the linear annihilator. Formula (6) represents $b$ by $\operatorname{vol}_L t$ with $t\in\Lambda^3(R/L)$. The projective bundle of these representatives over $\operatorname{Gr}(q-2,R)$ therefore gives

$$
\dim X\le d_q:=2q(q-2)+\binom{2q}{3}-1.
\tag{11}
$$

Formula (9) gives the uniform lower rank on this locus

$$
\rho(b)\ge r_q:=\binom{2q-3}{q-3}-1.
\tag{12}
$$

For each fixed $[b]\in X$, the tuples $(D_1,\ldots,D_8)\in P^8$ killing $b$ form a linear space of codimension $8\rho(b)$. Thus the incidence of such tuples and classes has dimension at most

$$
8\dim P+d_q-8r_q.
$$

The scalar inequality

$$
8r_q>d_q
\tag{13}
$$

holds for every odd $q\ge5$. For $q\ge7$, put $c_q=\binom{2q-3}{3}$. Binomial unimodality gives $r_q\ge c_q-1$, while

$$
2q(q-2)\le c_q,
\qquad
\binom{2q}{3}\le3c_q.
$$

These inequalities give $d_q\le4c_q-1<8(c_q-1)$. At the remaining endpoint, (13) is the elementary scalar inequality $160>149$. This checks only the displayed binomial comparison and uses no exterior instance.

The incidence projection to $P^8$ is therefore a proper closed subset, proving the theorem.

## Decomposable multiplier

There is also an exact rank statement on the Grassmannian of actual decomposable multipliers. For every $(q-3)$-plane $L\subset R$ and nonzero $D=\operatorname{vol}_L$,

$$
\boxed{
\operatorname{rank}\left(D:B\longrightarrow H^{2q-2}\right)
=\dim H_{\gamma\bmod L}^{q+1}
=\binom{2q+1}{q}-2q-2.
}
\tag{14}
$$

This holds for every balanced $\gamma$ and every such $L$.

First, quotienting by any $k\le q-3$ directions preserves injectivity of the quotient coefficient through degree $q-1-k$. Indeed, a quotient cycle in that range would become a nonzero $\gamma$-cycle after multiplication by the volume of the $k$-plane, contradicting balancedness. Exterior duality on the quotient then gives vanishing of its cohomology in every degree at least $2q-1$.

For one further line quotient, write its predecessor coefficient as $\beta=\delta+x\alpha$. The principal cone sequence places the cokernel of restriction $H_\beta^{q+1}\to H_\delta^{q+1}$ inside the target of multiplication by $\alpha$, namely $H_\delta^{2q}$. The preceding vanishing makes this restriction surjective. Iterating along a flag in $L$ therefore gives a surjection

$$
B\longrightarrow H_{\gamma\bmod L}^{q+1}.
$$

Multiplication by $\operatorname{vol}_L$ maps the latter quotient cohomology injectively into $H^{2q-2}$. To retain the boundary check, suppose $\operatorname{vol}_L u=\gamma a$ with $\deg a=q-2$. Multiplication by every $x\in L$ and the degree-$(q-1)$ lower gap force $a=\operatorname{vol}_L c$, with $\deg c=1$. Thus $u$ is precisely a quotient boundary. The actual column factors as this surjection followed by this injection.

Finally, $R/L$ has dimension $2q+1$, and its coefficient injects through degree two. The incoming boundary map into degree $q+1$ consequently has rank $2q+1$, while the outgoing map to the one-dimensional top degree has rank one. This proves the last equality in (14).

**Corollary.** For every balanced $\gamma$ and every odd $q\ge11$, any ten decomposable degree-$(q-3)$ multipliers have a nonzero common kernel on $B$.

Balancedness and exterior duality give

$$
\dim B=\binom{3q-2}{q+1}-\binom{3q-2}{q-3}-(3q-2).
$$

With $n=3q-2$, the scalar comparisons

$$
\frac{\binom n{q-3}}{\binom n{q+1}}
=\frac{(q+1)q(q-1)(q-2)}{(2q-2)(2q-1)(2q)(2q+1)}
<\frac1{16},
\qquad
\frac n{\binom n{q+1}}
\le\frac6{(n-1)(n-2)}<\frac1{16}
$$

hold for all $q\ge5$. In the first inequality, pair $(q+1)(q-2)$ against $(2q+1)(2q-2)$, and $q(q-1)$ against $(2q)(2q-1)$; each ratio is less than $1/4$. Hence

$$
\dim B>\frac78\binom{3q-2}{q+1}
>\frac78\binom{3q-2}{q}.
$$

For $q\ge7$,

$$
\frac{\binom{3q-2}{q}}{\binom{2q+1}{q}}
=\prod_{j=0}^{q-1}\frac{3q-2-j}{2q+1-j}
\ge\left(\frac{3q-2}{2q+1}\right)^q
>\left(\frac54\right)^q.
$$

Since $\frac78(\frac54)^{11}>10$, these inequalities give

$$
\dim B>10\binom{2q+1}{q}
>10\left[\binom{2q+1}{q}-2q-2\right]
\qquad(q\ge11).
$$

The sum of the ten exact ranks in (14) is therefore smaller than $\dim B$. This is an actual principal-cohomology obstruction to a decomposable-multiplier construction. It does not apply to unrestricted multipliers or to powers of nondecomposable two-forms.

## Remaining rank stratum

For the full column problem, define

$$
X_r=\{[b]\in\mathbb P(B):\rho(b)\le r\}.
$$

The standard incidence argument proves that $k$ generic actual multipliers detect all of $B$ if

$$
\dim X_r<kr
\quad\text{for every nonempty }X_r.
\tag{15}
$$

The uniform estimate (5) removes $r\le q$. The high-factor theorem handles the locus (10). Neither result supplies the estimates (15) with $k=10$ on classes having at most $q-3$ linear annihilators. Full generation, pure top socle, and separate single-column maximal rank do not fill that gap. No ten-multiplier theorem on all of $B$, or new RC range, follows from this note.
