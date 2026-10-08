# Residue index for the even auxiliary block

Date: 2026-10-06. Author: Lacia (`/root/upstream_map/even_auxiliary_index`). Status: complete analytic obstruction audit; no actual-form existence theorem is asserted. The parent requested the residue-index and parity test for a possible induction in the even auxiliary dimension, then the stronger quadratic-depth test. The child `parity_audit` independently checked the pairing and quadratic-depth arguments as a contributing checker. No multiplication matrix, numerical rank computation, certificate replay, or aggregate edit was used. The finite parity table uses exact binomial arithmetic; formula (17) was also checked against direct binomial residue sums for odd $3\le q\le59$ and even $2\le s\le18$, covering 157905 index coefficients without a differential matrix.

## Statement

Let

$$
q=2h+3\ge3,\qquad 1\le r\le h+1,\qquad s\ge0\text{ even},
$$

and put

$$
M=\mathbb C[t]/(t^r)\otimes\Lambda X_s,\quad |t|=2,
\qquad m_d=\dim M^d=\sum_{i=0}^{r-1}\binom{s}{d-2i}.
$$

The actual differential under consideration is multiplication by

$$
\delta=\sum_{i=0}^{r-1}t^iA_{q-2i},\qquad A_{q-2i}\in\Lambda^{q-2i}X_s.
$$

Every coefficient has positive odd exterior degree, so $\delta^2=0$. Set

$$
T=s+2r-2,\quad n=T/2,\quad b=(q-1)/2=h+1,
\quad \ell=n-b=s/2-h+r-2,\quad a=\ell-1.
$$

The desired cohomology interval is

$$
W=[\ell,T-\ell]\cap\mathbb Z=[n-b,n+b]\cap\mathbb Z.
$$

It contains exactly $q$ consecutive degrees. For its representative $c$ of a residue, the forced cohomology multiplicity is

$$
J_c=\sum_{k\in\mathbb Z}(-1)^km_{c+kq}.
\tag{1}
$$

All these integers are nonnegative. If $s\ge2$, then $J_c>0$ exactly when $c\in W\cap[0,T]$. In particular, if $\ell\ge0$, all $q$ residue indices are nonzero and have the sign required for concentration in $W$. When $s=0$, the only nonzero indices are the $r$ coefficient-one terms in degrees $0,2,\ldots,2r-2$.

All lower and upper exactness rank budgets, the Frobenius adjoint condition, and the associated parity requirements are simultaneously compatible with this profile. Thus none of these restrictions obstructs the even auxiliary family, at any even $s$, including when $a\ge q$. This is a statement about the index and abstract compatible complexes; it does not construct the actual coefficients $A_{q-2i}$.

## Positive recurrence

Write the centered Hilbert Laurent polynomial as

$$
C_s(z)=z^{-n}(1+z)^s\sum_{i=0}^{r-1}z^{2i}.
$$

Reduce it modulo $1+z^q$ into the unique representative supported on $-b\le j\le b$:

$$
V_s(z)=\sum_{j=-b}^{b}v_s(j)z^j,
\qquad v_s(j)=J_{n+j}.
\tag{2}
$$

Indeed, replacing $z^{j+kq}$ by $(-1)^kz^j$ gives exactly (1). Both $C_s$ and this unique representative are invariant under $z\mapsto z^{-1}$, so $v_s(j)=v_s(-j)$.

For $s=0$, all exponents $2i-(r-1)$ already lie strictly inside $[-b,b]$, because $r-1\le h=b-1$. Therefore

$$
v_0(j)=
\begin{cases}
1,&j\in\{-(r-1),-(r-1)+2,\ldots,r-1\},\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
$$

Increasing $s$ by two increases $n$ by one, whence

$$
C_{s+2}(z)=(z^{-1}+2+z)C_s(z).
$$

The only terms requiring reduction are $z^{b+1}=-z^{-b}$ and $z^{-b-1}=-z^b$. Symmetry cancels one of the two diagonal copies at each endpoint. Thus

$$
\begin{aligned}
v_{s+2}(j)&=v_s(j-1)+2v_s(j)+v_s(j+1),&&-b<j<b,\\
v_{s+2}(-b)&=v_s(-b)+v_s(-b+1),\\
v_{s+2}(b)&=v_s(b-1)+v_s(b).
\end{aligned}
\tag{4}
$$

Equivalently, $v_{s+2}=Bv_s$, where $B$ is the $q$ by $q$ tridiagonal matrix with off-diagonal entries one, interior diagonal entries two, and endpoint diagonal entries one. This is an index recurrence, not a differential matrix. All its entries are nonnegative, so (3) proves nonnegativity for every even $s$.

Put $s=2k$. Every vertex of the path underlying $B$ has a positive loop. Therefore $B^kv_0$ is positive precisely at vertices of distance at most $k$ from the support of (3). For $k\ge1$, the distance-one neighborhoods fill the gaps between consecutive initial vertices. Consequently

$$
v_{2k}(j)>0
\quad\Longleftrightarrow\quad
|j|\le\min\{b,r-1+k\}=\min\{b,n\}.
\tag{5}
$$

This is the stated strict-positivity range. In particular, $n\ge b$, equivalently $\ell\ge0$, makes every entry positive. If $n<b$, then $T<q$, every differential is zero for degree reasons, and (1) simply recovers the original Hilbert coefficients in the physical degree range.

## Confined-walk interpretation

The recurrence has a direct version of the archived ordinary-exterior image-sum proof. Define

$$
u_s(x)=\binom{s}{(s+x)/2},\qquad
F_s(x)=\sum_{k\in\mathbb Z}(-1)^ku_s(x+2kq),
$$

with inadmissible binomial coefficients zero. Then

$$
G_s(x)=\sum_{i=0}^{r-1}F_s\bigl(x+2(r-1)-4i\bigr)
\tag{6}
$$

satisfies the nearest-neighbor recurrence. The symmetric initial locations

$$
Y=\{-2(r-1),-2(r-1)+4,\ldots,2(r-1)\}\subset(-q,q)
$$

give $G_s(q)=G_s(-q)=0$: pair $i$ with $r-1-i$ and use evenness and antiperiodicity of $F_s$. At time zero there are no periodic aliases inside $(-q,q)$. Hence $G_s(x)$ counts length-$s$ walks confined to $-q<x<q$, starting at any point of $Y$ and ending at $x$. Substitution gives

$$
J_c=G_s\bigl(2(c-n)\bigr).
\tag{7}
$$

This also proves nonnegativity directly. Taking two walk steps on the even vertices gives exactly (4); the endpoint has only one two-step return path, while each interior even vertex has two.

## Incoming boundary

For $s\ge2$, the Hilbert coefficients $m_d$ are symmetric and unimodal. Indeed,

$$
(1+z)^2\sum_{i=0}^{r-1}z^{2i}
=1+2z+2z^2+\cdots+2z^{2r-1}+z^{2r}
$$

has that property, and multiplying a symmetric unimodal polynomial by $1+z$ preserves it. Define

$$
\tau_p=\sum_{j\ge0}(-1)^jm_{p-jq},\qquad \tau_p=0\quad(p<0).
\tag{8}
$$

For $0\le p\le a<n$, the terms decrease along $p,p-q,p-2q,\ldots$. Pairing consecutive terms proves $\tau_p\ge0$; the identity $\tau_p=m_p-\tau_{p-q}$ also proves $\tau_p\le m_p$.

The uniquely forced lower rank under exactness is $\tau_p$. Define the entire prospective rank vector by

$$
\rho_p=
\begin{cases}
\tau_p,&p\le a,\\
\tau_{T-q-p},&p\ge a+1.
\end{cases}
\tag{9}
$$

It is zero outside the available arrow range. Since $(T-q)/2=a+1/2$, this vector has the exact adjoint symmetry $\rho_p=\rho_{T-q-p}$. Its formal cohomology dimensions are

$$
m_p-\rho_{p-q}-\rho_p=
\begin{cases}
0,&p\notin W,\\
J_p,&p\in W.
\end{cases}
\tag{10}
$$

For the second line, $p-q$ and $T-q-p$ are both at most $a$, and expansion of (8) gives the full bilateral sum (1). The proved nonnegativity of $J_p$ therefore supplies every square-zero dimension budget, including the central ones. For $s=0$, $T<q$ and the zero rank vector gives the stated profile directly.

In particular, once $a\ge q$, the required boundary condition is

$$
\dim\ker(\delta:M^a\longrightarrow M^{a+q})
=\tau_{a-q},\qquad
\operatorname{rank}(\delta|_{M^a})=\tau_a.
\tag{11}
$$

It is not an injection requirement. At the first crossing $a=q$, equivalently $s=3q-2r+3$, one has $\tau_{a-q}=m_0=1$ and $\tau_a=m_q-1$. Subsequent crossings retain all the preceding alternating terms in (8). Neither positivity proof truncates these incoming contributions.

## Pairing and parity

Let $\lambda$ extract $t^{r-1}\operatorname{vol}_{X_s}$. The Frobenius pairing $\langle x,y\rangle=\lambda(xy)$ has top degree $T$ and satisfies

$$
\langle\delta x,y\rangle=(-1)^{|x|}\langle x,\delta y\rangle.
\tag{12}
$$

The residue involution $c\mapsto T-c$ has exactly one fixed residue, represented in $W$ by $n$. Also $J_c=J_{T-c}$. No differential is self-paired, because $2p+q=T$ has no integral solution: $T$ is even and $q$ is odd. Thus no individual differential rank has an alternating-matrix parity restriction.

The induced nondegenerate pairing on $H^n$ has symmetry $(-1)^n$. Its forced dimension satisfies

$$
J_n=m_n+2\sum_{k\ge1}(-1)^km_{n-kq}\equiv m_n\pmod2.
$$

In $m_n=\sum_{i=0}^{r-1}\binom{s}{n-2i}$, the involution $i\mapsto r-1-i$ pairs equal terms. If $r$ is odd, the sole unpaired term is $\binom{s}{s/2}$, which is even for positive even $s$. Therefore $J_n$ is even for every $s\ge2$, including every alternating-middle case. If $s=0$ and $n$ is odd, $m_n=J_n=0$.

These statements exhaust the parity restrictions imposed by dimension, the square-zero condition, and the Frobenius adjoint law. The archived abstract realization theorem applies to the rank vector (9): its nonnegative dimension budgets are (10), its adjoint symmetry is explicit, and there is no fixed arrow requiring even rank. It therefore realizes the entire proposed profile on the fixed paired graded space underlying $M$. It imposes no compatibility with multiplication by $t$ or by auxiliary generators, so this realization does not produce an actual $\delta$ of the required form.

For completeness, if $\beta\in\{0,\ldots,q-1\}$ and $c=\beta+kq\in W$, the usual residue index obeys $\chi_\beta=(-1)^kJ_c$, and the physical fermion-parity index is $(-1)^\beta\chi_\beta=(-1)^cJ_c$. For $s>0$ their total is zero, as follows either from $(1-1)^s\sum_{i<r}1=0$ or by evaluating the residue-polynomial identity at $z=-1$. This adds no independent obstruction.

## Additional quadratic depth is obstructed

The preceding compatibility statement does not include a Lefschetz requirement for an actual even quadratic $Q$, such as $Q=t+\lambda$ with $\lambda\in\Lambda^2X_s$. Assume a good block $U=H(M,\delta)$ has the desired support. Requiring every map

$$
Q^{b-j}:U^{\ell+j}\longrightarrow U^{\ell+2b-j},
\qquad 0\le j\le b,
\tag{13}
$$

to be an isomorphism adds a genuine parity condition. The associated perfect-pairing matrix on the source has symmetry $(-1)^{\ell+j}$. Therefore every odd source degree $c\in[\ell,n]$ must have even $J_c$. In particular, the bottom map $Q^b$ is impossible whenever $\ell$ and $J_\ell$ are both odd.

The primitive dimension inequalities themselves do hold. For $s=2$, the vector $v_2$ is the symmetric unimodal sequence of the displayed polynomial with coefficients $1,2,\ldots,2,1$, padded with zeros. Recurrence (4) preserves symmetry and unimodality: interior adjacent differences remain nonnegative sums of old adjacent differences; the first adjacent difference at an endpoint is a sum of two old entries; and the difference adjacent to the center is $v_s(0)-v_s(-2)$ when $b\ge2$. The case $b=1$ follows directly from the endpoint formula. Thus $J_c$ is nondecreasing for $c\le n$, and all prospective primitive dimensions $J_c-J_{c-2}$ are nonnegative, taking the preceding term to be zero outside $W$.

A simple parity obstruction already covers a broad range. If

$$
1\le\ell\le b,
$$

then $c=T-q=2\ell-1$ is odd and lies in $[\ell,n]$, while $c<q$. All odd-degree $m_c$ are even: modulo two, $(1+z)^s\sum_{i<r}z^{2i}$ has only even exponents. The residue through $c$ has exactly the two possible terms $m_c$ and $m_T=1$. Hence

$$
J_{2\ell-1}=m_{2\ell-1}-1\equiv1\pmod2.
\tag{14}
$$

Consequently full depth (13) is impossible throughout this range, even though the original concentration profile is index-compatible.

There is also an infinite obstruction class for every fixed odd $q$. Let

$$
f=\operatorname{ord}_q(2),\quad P=2^f-1,\quad
k=1+(2j+1)P,\quad s=2k,\quad j\ge0.
\tag{15}
$$

In $\mathbb F_2[z]/(z^q-1)$, Frobenius gives $(1+z)^{P+1}=1+z$, so positive powers of $1+z$ have period dividing $P$. Therefore

$$
(1+z)^{2k}\sum_{i=0}^{r-1}z^{2i}
\equiv(1+z)^2\sum_{i=0}^{r-1}z^{2i}
=1+z^{2r}.
\tag{16}
$$

Since $q\mid P$ and $P/q$ is odd, write $k-1=Lq$ with $L$ odd. The two nonzero residue coefficients in (16) are represented in $W$ by

$$
c_-=Lq=n-r,\qquad c_+=Lq+2r=n+r.
$$

Both degrees are odd, and both indices are odd. They lie in $W$ because $r\le b$. Thus $Q^r:U^{n-r}\to U^{n+r}$ is impossible for every allowed $r$ in this entire arithmetic class. For the longest block $r=b=h+1$, one has $c_-=\ell=k-1$, so even its bottom map $Q^{h+1}$ is impossible. The first value in (15) is $s=2^{f+1}$; further simple examples are $s=2^{af+1}$ for every positive integer $a$.

For example, at $q=3,r=1,s=8$, the forced bottom degree is $\ell=3$ and its multiplicity is $27$. This good-block profile cannot have an injective quadratic map from degree three to degree five because its paired matrix is alternating of odd size.

## Complete parity formula and finite range

The following gives an exact symbolic test at every parameter. Put $s=2k\ge2$ and let $u\preceq k-1$ mean that every binary digit of $u$ is bounded by the corresponding digit of $k-1$. In characteristic two,

$$
(1+z)^{2k}\sum_{i=0}^{r-1}z^{2i}
=(1+z^2)^{k-1}(1+z^{2r})
=\sum_{u\preceq k-1}\bigl(z^{2u}+z^{2(u+r)}\bigr).
$$

Therefore, for every central representative $c$,

$$
J_c\bmod2
=\sum_{u\preceq k-1}
\left(\mathbf1_{2u\equiv c\ (\mathrm{mod}\ q)}
+\mathbf1_{2(u+r)\equiv c\ (\mathrm{mod}\ q)}\right)\bmod2.
\tag{17}
$$

The full-depth parity test fails precisely when (17) is one for some odd $c\in[\ell,n]$. The bottom-only parity test fails precisely when $\ell$ is odd and (17) is one at $c=\ell$. These are tests for the parity obstruction, not sufficient criteria for actual depth.

Here are the exact failing block lengths $r$ for full depth, obtained by (17) and independently matching direct binomial residue sums. A dash means that this parity test permits every block. At $s=2$ all entries would be dashes.

| $q$ | $s=4$ | $s=6$ | $s=8$ | $s=10$ | $s=12$ | $s=14$ | $s=16$ | $s=18$ |
|---:|:---|:---|:---|:---|:---|:---|:---|:---|
| $7$ | $3$ | $2,3$ | $1,2,3$ | $1,2$ | $1,2$ | $1,2$ | $1,2,3$ | $1,2,3$ |
| $9$ | $4$ | $3,4$ | $2,3,4$ | $1,2,3,4$ | $1,2,3,4$ | $1,2,3,4$ | $1,2,3,4$ | $1,2,3,4$ |
| $11$ | $5$ | $4,5$ | $3,4,5$ | $2,3,4,5$ | $1,2,3,4,5$ | $1,2,3,4,5$ | $1,2,3,4,5$ | $1,2,4,5$ |
| $13$ | $6$ | $5,6$ | $4,5,6$ | $3,4,5,6$ | $2,3,4,5,6$ | $1,2,3,4,5,6$ | $1,2,3,4,5,6$ | $1,2,3,4,6$ |
| $15$ | $7$ | $6,7$ | $5,6,7$ | $4,5,6,7$ | $3,4,5,6,7$ | $2,3,4,5,6,7$ | $1,2,3,4,5,6,7$ | $1,2,3,4,5,6$ |

For every $q\ge17$ and even $2\le s=2k\le18$, the full-depth failing lengths are exactly

$$
\max\{1,b+2-k\}\le r\le b,
\tag{18}
$$

with an empty range permitted. Indeed, these are precisely $\ell\ge1$, and $\ell\le k-1\le8\le b$, so (14) applies. If $\ell\le0$, then $T<q$, the differential is zero, and all odd-degree dimensions are even. The table and (18) together cover every odd $q\ge7$ in this finite auxiliary range. In particular, some block obstructs simultaneous full quadratic depth for every even $4\le s\le18$.

For comparison, the bottom-only failing lengths are fewer:

| $q$ | $s=4$ | $s=6$ | $s=8$ | $s=10$ | $s=12$ | $s=14$ | $s=16$ | $s=18$ |
|---:|:---|:---|:---|:---|:---|:---|:---|:---|
| $7$ | $3$ | $2$ | $1,3$ | — | — | — | $3$ | $2$ |
| $9$ | $4$ | $3$ | $2,4$ | $1$ | $2$ | $1,3$ | $4$ | $3$ |
| $11$ | $5$ | $4$ | $3,5$ | $2$ | $1,3$ | $4$ | $3,5$ | $2$ |
| $13$ | $6$ | $5$ | $4,6$ | $3$ | $2,4$ | $1,5$ | $2,4,6$ | $1$ |
| $15$ | $7$ | $6$ | $5,7$ | $4$ | $3,5$ | $2,6$ | $1,3,5,7$ | — |

At the accepted auxiliary size $(q,s)=(7,18)$, concrete obstructions are $J_7=28763$ for $r=1$ and the map $Q^2$, $J_7=18767$ for $r=2$ and its bottom map $Q^3$, and $J_9=67081$ for $r=3$ and the map $Q^2$. All three are odd-dimensional alternating pairings. These counts do not challenge the accepted concentration construction; they show that its good blocks cannot additionally have the full depth (13).

For $q\ge17$ and $s=2k\le18$, its uniform bottom-only test simplifies to

$$
\ell\ge1\text{ odd},\qquad
\binom{k-1}{(\ell-1)/2}\equiv1\pmod2.
\tag{19}
$$

Indeed, $\ell<q$ and the relevant upper term is $m_{\ell-1}$; also $(\ell-1)/2<r$ in this range, so the term $z^{2r}$ cannot contribute to that low coefficient. Formula (19) can equivalently be read as the binary condition $(\ell-1)/2\preceq k-1$.

## Archive pointer

* [Frozen baseline](../input/conjectures.baseline.tex), the exact-index lemma beginning at line 84 and its walk proof beginning at line 96: the ordinary-exterior signed image sum used in (6).
* [Parity audit](parity-audit.md), “Pairing identity,” “Even-dimensional middle cohomology,” and “Abstract realization”: the precise difference between an odd-top-degree fixed differential and an even-top-degree middle cohomology pairing.
* [Abstract self-dual rank realization](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-abstract-self-dual-rank-realization-oct4.md), Theorem 1 in Section 2, beginning at line 67: necessary and sufficient rank-vector constraints on an arbitrary fixed paired graded space. The paired-block construction is independent of binomial dimensions. Section 3, beginning at line 210, contains its ordinary-exterior specialization and the walk argument at lines 280–292.
* [Whole-source review of that theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-abstract-self-dual-rank-realization-full-fresh-review-20261004.md), Sections 2–4 and the passing conclusion: independently checks the general rank theorem and the binomial index application.
* [Exact block closure](one-quadratic-block-closure.md), “Exact finite block condition,” equation (1), and the boundary qualification at line 86: the present $\ell$ is its lower endpoint for even $s$, and exactness must retain incoming boundaries.

The positive initial comb and the recurrence (4) provide the additional argument needed for $\mathbb C[t]/(t^r)\otimes\Lambda X_s$; the ordinary-exterior index lemma alone does not directly evaluate these weighted block indices.
