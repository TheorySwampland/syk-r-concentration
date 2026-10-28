# Finite differential criterion for the descended row intersection

Date: 2026-10-28. Continuation from `68090d7`, after rereading the unit entry in full. Status: the differential criterion, pole bound, generator identities, and first-branch sufficiency theorem below are proved, with one stated Koszul-module literature input. The resulting unrestricted intersection is not proved zero. No lower-width or factor family is substituted for the full source.

The [global row presentation](rectangle-descent.md) gives every polynomial moment syzygy by its linear and Koszul generators. The [residue equation](descent-frame.md) retains the nonzero boundary term. This note first gives a finite differential condition for arbitrary polynomial descent. It then proves that, inside the actual bounded parabolic source, the single first-branch condition already imposes the complete symmetric descent. The unrestricted kernel is consequently reduced to a first-order remainder map on the entire global row module.

## Root incidence derivation

Work on the monic chart. Put $N=n+1$, $n\ge2$, and

$$
F(t)=t^n+a_1t^{n-1}+\cdots+a_n,
\qquad
G(t)=(t-x)F(t)=t^N+g_1t^{N-1}+\cdots+g_N.
$$

Thus

$$
g_j=a_j-xa_{j-1},\quad 1\le j\le n,
\qquad g_N=-xa_n,
\qquad a_0=1.
\tag{1}
$$

For $1\le j\le n$, define

$$
q_j(a,x)=\sum_{r=0}^{j-1}a_rx^{j-1-r},
\qquad
\mathscr V=\partial_x+\sum_{j=1}^{n}q_j(a,x)\partial_{a_j}.
\tag{2}
$$

Direct substitution gives

$$
\mathscr Vg_j=0\ (j\le n),\qquad
\mathscr Vg_N=-F(x),\qquad
\mathscr VF(x)=2F'(x).
\tag{3}
$$

The last prime differentiates $F(t)$ in $t$ and then sets $t=x$. Equivalently, on the incidence $G'(x)=F(x)$ and $G''(x)=2F'(x)$.

Let

$$
\mathscr H_i=\sum_{j=i}^{n}x^{j-i}\partial_{a_j}
\quad(1\le i\le n),\qquad \mathscr H_N=0.
$$

The actual coefficient derivatives are the rational derivations

$$
\boxed{
\mathscr D_i=\mathscr H_i-
\frac{x^{N-i}}{F(x)}\mathscr V,
\qquad 1\le i\le N.}
\tag{4}
$$

They satisfy $\mathscr D_ig_j=\delta_{ij}$ and

$$
\mathscr D_ix=-\frac{x^{N-i}}{F(x)}.
$$

Consequently the $\mathscr D_i$ commute: they are the unique extensions of $\partial_{g_i}$ from $\mathbb C(g_1,\ldots,g_N)$ to its separable root-incidence field. In particular,

$$
\mathscr D_N=-F(x)^{-1}\mathscr V.
\tag{5}
$$

For a genuine descendant $P(a,x)=Q(g)$,

$$
\mathscr D_iP=(\partial_{g_i}Q)(g).
\tag{6}
$$

Thus its first branch condition is $F(x)\mid\mathscr VP$, but the higher coefficient derivatives retain further conditions.

## Exact finite descent criterion

**Theorem.** Let $P\in\mathbb C[a_1,\ldots,a_n,x]$ and $m\ge0$. Then

$$
\boxed{
P=Q(g_1,\ldots,g_N)\text{ for some }\deg Q\le m
\quad\Longleftrightarrow\quad
\mathscr D^\alpha P=0\text{ for every }|\alpha|=m+1.}
\tag{7}
$$

All equalities on the right are identities in the incidence fraction field. This criterion imposes ordinary coefficient degree as well as single-valued symmetric descent.

**Proof.** The forward implication is (6). For the converse, the common constants of the derivations $\mathscr D_i$ in the incidence field are exactly $\mathbb C$. Indeed, their differentials span the cotangent space over the finitely generated field extension; an element with zero differential is algebraic over $\mathbb C$ in characteristic zero and hence belongs to $\mathbb C$.

Proceed by induction on $m$. For $m=0$ this is the constants statement. If every derivative of total order $m+1$ vanishes, then each $\mathscr D^\beta P$, $|\beta|=m$, is a constant $c_\beta$. Set

$$
Q_m(g)=\sum_{|\beta|=m}\frac{c_\beta}{\beta!}g^\beta.
$$

Every order-$m$ derivative of $P-Q_m(g)$ vanishes. Apply induction. $\square$

An equivalent one-parameter form is useful. For independent $\lambda_1,\ldots,\lambda_N$, put

$$
R_\lambda(x)=\sum_{i=1}^{N}\lambda_ix^{N-i},\qquad
\mathscr D_\lambda=\sum_i\lambda_i\mathscr H_i-
\frac{R_\lambda(x)}{F(x)}\mathscr V.
$$

Then the right side of (7) is the single polynomial identity in $\lambda$

$$
\mathscr D_\lambda^{m+1}P=0.
\tag{8}
$$

## Polynomial pole bound

For every polynomial $P$ and every $r\ge1$,

$$
F(x)^{2r-1}\mathscr D_\lambda^rP
\in\mathbb C[a,x,\lambda].
\tag{9}
$$

The first derivative has denominator at most $F$. Applying another $\mathscr D_\lambda$ increases the denominator exponent by at most two, because $\mathscr VF=2F'$. This proves (9) inductively. In particular the exact degree-$n$ source criterion can be imposed polynomially by

$$
\boxed{F(x)^{2n+1}\mathscr D_\lambda^{n+1}P=0.}
\tag{10}
$$

The top pole alone contains only the first branch condition. More precisely, for $r\ge1$,

$$
\boxed{
F^{2r-1}\mathscr D_\lambda^rP
\equiv
-2^{r-1}(2r-3)!!\,
R_\lambda^r(F')^{r-1}\mathscr VP
\pmod F,}
\tag{11}
$$

where $(-1)!!=1$. For $r=1$ this is immediate from (4). At each subsequent step the highest pole comes from differentiating the denominator: $\mathscr D_\lambda F$ has leading part $-2R_\lambda F'/F$, supplying the next factor $2(2r-1)R_\lambda F'$. This proves (11).

Taking $R_\lambda=1$ shows that (10) forces $F\mid\mathscr VP$, because the universal monic $F$ is irreducible in $\mathbb C[a,x]$ and is coprime to $F'$. It does not follow that this first divisibility implies (10). After dividing it, the same branch condition must hold for the resulting true coefficient derivatives, and the terminal derivatives must vanish.

## Action on the actual global generator

Retain

$$
A(z)=\sum_{j=0}^{n}a_jz^j,\qquad
A(z)^2=\sum_{r=0}^{2n}b_rz^r,
$$

and the actual linear row generators

$$
K_j=\sum_{r=0}^{j}(3r-2j)(-1)^r
\binom{2n}{r}a_{j-r}x^r,
\qquad1\le j\le n.
$$

Define

$$
J_j=[z^{j-1}]A(z)(1-xz)^{2n-2}.
$$

**Proposition.** The exact identities are

$$
\boxed{
\mathscr VK_j
=-(2n-1)\sum_{h=0}^{j-2}x^hK_{j-1-h}
-2(n+1)J_j,}
\tag{12}
$$

$$
\boxed{
\mathscr Vb_r=2\sum_{h=0}^{r-1}b_hx^{r-1-h}
\qquad(0\le r\le n).}
\tag{13}
$$

Empty sums are zero. To prove them, first note

$$
\mathscr VA(z)=\frac{z(A(z)-z^nF(x))}{1-xz}.
\tag{14}
$$

The tail containing $F(x)$ starts in degree $n+1$ in $z$ and does not affect (13) in the indicated range. For (12), the generating polynomial for the $K_j$ is

$$
\sum_{j\ge0}K_jz^j
=-2z(1-xz)^{2n-1}
\bigl((1-xz)A'(z)+nxA(z)\bigr),
\tag{15}
$$

where only coefficients through $j=n$ are used. Applying $\mathscr V$ and (14), the omitted tail again starts at $z^{n+1}$. The remaining expression is

$$
-\frac{(2n-1)z}{1-xz}\sum_jK_jz^j
-2(n+1)zA(z)(1-xz)^{2n-2},
$$

which gives (12).

For the Koszul generators

$$
Z_{ij}=(-1)^j\binom{2n}{j}b_ix^j
-(-1)^i\binom{2n}{i}b_jx^i,
\qquad0\le i<j\le n,
$$

the complete corresponding formula is

$$
\begin{aligned}
\mathscr VZ_{ij}
={}&(-1)^j\binom{2n}{j}
\left(2\sum_{h=0}^{i-1}b_hx^{i+j-1-h}+jb_ix^{j-1}\right)\\
&-(-1)^i\binom{2n}{i}
\left(2\sum_{h=0}^{j-1}b_hx^{i+j-1-h}+ib_jx^{i-1}\right).
\end{aligned}
\tag{16}
$$

Terms multiplied by $i=0$ are interpreted as zero. Thus the first branch equation can be imposed on the full global linear/Koszul presentation without suppressing either type of generator or the derivatives of its coefficient functions.

## First branch sufficiency in the actual box

Let

$$
\mathcal T_n=
\mathbb C[Y_1,\ldots,Y_n,x]^{S_n}_{\deg_{Y_i},\deg_x\le n}.
$$

This is the full parabolic source before symmetry in the distinguished root is imposed. Under elementary coordinates it is exactly the space of $P(a,x)$ with $\deg_xP\le n$ and ordinary coefficient degree at most $n$ in $a_1,\ldots,a_n$.

**Theorem.** For every $P\in\mathcal T_n$,

$$
\boxed{
F(x)\mid\mathscr VP
\quad\Longleftrightarrow\quad
P\text{ is symmetric in all }n+1\text{ root variables}.}
\tag{17}
$$

Thus on the actual bounded source the first branch condition is sufficient. This does not hold by the leading-pole argument alone; the following Koszul vanishing provides the additional input.

Put $W=\mathbb C[t]_{\le n}\simeq\operatorname{Sym}^n\mathbb C^2$, and let

$$
\beta:\bigwedge^2W\longrightarrow\mathbb C[t]_{\le2n-2},
\qquad \beta(f\wedge g)=fg'-f'g.
$$

It is surjective, as is seen from pairs of monomials. Its kernel contains no nonzero decomposable bivector: $fg'-f'g=0$ implies that the rational function $f/g$ is constant, so $f,g$ are proportional.

Set $V=W^*$ and $K=\operatorname{im}\beta^*\subset\bigwedge^2V$. Then $K^\perp=\ker\beta$ has no nonzero decomposable element, so the resonance of $(V,K)$ is zero. The imported result is [Aprodu–Farkas–Raicu–Weyman, Theorem 2.2](https://arxiv.org/html/2201.00839v2#S2.SS1): over $\mathbb C$, zero resonance implies vanishing of the Koszul module in degrees at least $\dim V-3$. Here $\dim V=n+1$ and the required degree is $q=n-1\ge n-2$. Hence the complex

$$
\operatorname{Sym}^{n-1}V\otimes K
\xrightarrow{\delta_2}
\operatorname{Sym}^{n}V\otimes V
\xrightarrow{\delta_1}
\operatorname{Sym}^{n+1}V
\tag{18}
$$

is exact in its middle term.

Dualizing, the kernel of $\delta_2^*$ on

$$
\operatorname{Sym}^{n}W\otimes W\simeq\mathcal T_n
$$

is exactly the fully symmetric subspace $\operatorname{Sym}^{n+1}W$, the image of $\delta_1^*$. The map $\delta_2^*$ is, up to a nonzero normalization, the first collision jet

$$
\mathcal J(P)=
\left.(\partial_x-\partial_y)P(Y_1,\ldots,Y_{n-1},y,x)\right|_{x=y=t}.
\tag{19}
$$

To check the map rather than only its representation type, a pure tensor $f_1\cdots f_n\otimes g$ maps to the sum over $i$ of

$$
f_1\cdots\widehat f_i\cdots f_n\otimes(f_i g'-f_i'g).
$$

Normalized averaging in the first $n$ polynomial slots changes this sum only by a nonzero scalar. This is precisely the transpose of $\delta_2(p\otimes(u\wedge v))=pu\otimes v-pv\otimes u$ after the inclusion $K\subset\bigwedge^2V$.

Finally, at $x=Y_i$ the coefficient variation satisfies

$$
\partial_{Y_i}a_j=-q_j(a,Y_i).
$$

Therefore

$$
\left.\mathscr VP\right|_{x=Y_i}
=\left.(\partial_x-\partial_{Y_i})P\right|_{x=Y_i}.
$$

On the dense distinct-root locus, $F\mid\mathscr VP$ is equivalent to the vanishing of all these first collision jets. Symmetry in $Y$ makes them the components of the single map (19). Polynomial continuation extends the equivalence to all coefficients. Exactness of (18) now proves (17).

This use of the cited theorem is limited to the actual Wronskian subspace and the explicitly matched differential (19). No generic-matrix exactness is assumed.

## The unrestricted first-order intersection

By the cited global generation theorem as normalized in [rectangle descent](rectangle-descent.md), every possible actual row kernel of coefficient degree $n$ has a presentation

$$
P=\sum_{j=1}^{n}U_j(a)K_j+
\sum_{0\le i<j\le n}V_{ij}(a)Z_{ij},
\tag{20}
$$

with homogeneous degrees $n-1$ and $n-2$ before setting $a_0=1$. On the monic chart the corresponding ordinary degree bounds are at most $n-1$ and $n-2$.

The stated coefficient bounds put every expression (20) inside $\mathcal T_n$. Theorem (17) therefore strengthens the general finite condition (10): the full fixed-map kernel is exactly the set of nonzero expressions (20) satisfying

$$
\boxed{\operatorname{rem}_{F(x)}(\mathscr VP)=0.}
\tag{21}
$$

Generator presentations of the zero polynomial are quotiented out; they are not counterkernels. Equation (21) is a first-order polynomial system in the complete linear/Koszul coefficient data. Its coefficients are given by (12), (13), and (16), together with the derivatives of $U_j,V_{ij}$. It retains the whole source and every row generator.

Equivalently, define the literal remainder map

$$
\mathcal N_n:
\ker(\mathcal L_F|_{\mathcal T_n})
\longrightarrow\mathbb C[a_1,\ldots,a_n,x]_{\deg_x<n},
\qquad
P\longmapsto\operatorname{rem}_{F(x)}\mathscr VP.
\tag{22}
$$

Then $\ker\mathcal N_n$ is canonically the original fixed rectangle kernel. Injectivity of (22), not merely generation of its source, is the remaining full-width theorem.

For a genuine descendant $P=Q(g)$, the particular division chain

$$
W_0=P,\qquad
W_{r+1}=-F^{-1}\mathscr VW_r
\tag{23}
$$

is polynomial through $r=n$ and satisfies $W_{n+1}=0$, because $W_r=(\partial_{g_N}^rQ)(g)$. The analogous mixed chains give (7). Formula (12) shows that $\mathscr V$ adds the $J_j$ contribution to a linear row generator; formula (16) retains the corresponding Koszul contribution. No assertion that (23) preserves the moment-row kernel is made. Such propagation requires an additional identity, and would be a substantive induction step rather than a consequence of descent alone.

## Remaining obligation

The general finite criterion eliminates the ambiguity between polynomial row syzygies and true coefficient descendants. The sharper theorem (17) shows that the actual bounded box needs only the first collision jet, by the matched Weyman Koszul-module vanishing. This is a structural simplification of the unrestricted intersection, not a new factor family or lower-width range.

The decisive question is now injectivity of the first-order remainder map (22) on the full bounded BGK row module. It has not been proved, and no structural counterkernel has been constructed. A successful derivative induction must establish row-module propagation along the exact division chain, including its $J_j$ and Koszul terms, or prove that their coupled remainder (21) is nonzero. The nonzero residue boundary from the preceding note is retained throughout because the moment equation is never replaced by an ordinary trace. Full rectangle injectivity and RC remain unresolved.
