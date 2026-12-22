# The central square lowering kernel and its next symbol

Date: 2026-10-28. Status: proved below, with independent review pending. The kernel line left by the mixed collision calculation has an explicit rational generator, a primitive polynomial generator of minimal degree, and a flat transport equation. The transport argument also proves that every primitive weighted-lowering power has constant rank on the entire distinct-weight locus, extending the inherited generic-rank formula. The central line's next squared weight symbol is nonzero. A genuine fourth collision normal must nevertheless retain companion symbols and source corrections, because an explicit projective identity can cancel that next symbol.

The [entry](../ENTRY.md) was read in full. The only inherited rank input is the pinned [generic weighted lowering theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-generic.md): its central specialization gives generic kernel dimension one. Everything identifying and transporting that line below is proved directly. No finite parameter enumeration or exterior-matrix rank certificate is used.

## Setup

Let $s\ge2$, $N=2s$, and

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
f_i z_I=\mathbf1_{i\in I}z_{I\setminus\{i\}},\qquad
f=\sum_i f_i,\qquad P_j=\ker(f:(T_N)_j\to(T_N)_{j-1}).
$$

For pairwise-distinct weights $v=(v_1,\ldots,v_N)$, put

$$
F_v(t)=\prod_{i=1}^N(t-v_i),\qquad
f_{v^m}=\sum_i v_i^m f_i,
$$

and, with this same ambient $N$ in every degree, define

$$
R_j(v)=\sum_{|I|=j}r_I(v)z_I,\qquad
r_I(v)=\frac{\Delta(v_I)^2}{\prod_{i\in I}F_v'(v_i)}.
\tag{1}
$$

Here $R_0=1$ and the square makes the internal Vandermonde orientation immaterial. The relevant line is $\mathbb C R_s(v)$.

## Exact lowering formula

For a subset $J$, let $P_J(t)=\prod_{j\in J}(t-v_j)$. Lagrange interpolation gives

$$
\sum_i\frac{g(v_i)}{F_v'(v_i)}=0\quad(\deg g\le N-2),
\qquad
\sum_i\frac{v_i^{N-1}}{F_v'(v_i)}=1.
\tag{2}
$$

For $|J|=s-1$, the coefficient after one weighted deletion is

$$
[f_{v^m}R_s]_J
=r_J\sum_i\frac{v_i^mP_J(v_i)^2}{F_v'(v_i)}.
\tag{3}
$$

The terms in $J$ vanish. Equations (2)--(3) prove

$$
fR_s=0,\qquad f_vR_s=R_{s-1},\qquad f_v^2R_s=0.
\tag{4}
$$

The last identity uses (2) with a subset of size $s-2$. More precisely,

$$
[f_{v^2}R_s]_J
=\left(\sum_i v_i-2\sum_{j\in J}v_j\right)r_J.
\tag{5}
$$

This follows from the coefficient of $t^{-1}$ in $t^2P_J(t)^2/F_v(t)$ at infinity.

There is a complete formula for powers of one weight symbol. Let $1\le k\le s$ and $m\ge0$. In plethystic notation, the virtual alphabet $v-2v_J$ has complete functions defined by

$$
\sum_{a\ge0}h_a[v-2v_J]u^a
=\frac{\prod_{j\in J}(1-v_ju)^2}{\prod_{i=1}^N(1-v_iu)}.
$$

For $|J|=s-k$,

$$
\boxed{
[f_{v^m}^{\,k}R_s]_J
=\begin{cases}
0,&m<k,\\
k!(-1)^{k(k-1)/2}r_J\,
s_{((m-k)^k)}[v-2v_J],&m\ge k.
\end{cases}}
\tag{6}
$$

To prove this, use the moment functional

$$
\ell_J(t^a)=\sum_i\frac{v_i^aP_J(v_i)^2}{F_v'(v_i)}
=h_{a-2k+1}[v-2v_J],
$$

where negative-index complete functions are zero. The second equality is the same expansion at infinity. Cauchy--Binet applied to the evaluation Vandermonde gives

$$
[f_{v^m}^{\,k}R_s]_J
=k!r_J\det\bigl(\ell_J(t^{m+a+b})\bigr)_{0\le a,b<k}.
$$

The first row is zero when $m<k$. Otherwise reversing the rows gives $(-1)^{k(k-1)/2}$ times the Jacobi--Trudi determinant in (6). In particular,

$$
\boxed{f_{v^k}^{\,k}R_s=k!(-1)^{k(k-1)/2}R_{s-k}.}
\tag{7}
$$

The first new detector is therefore

$$
\boxed{f_{v^2}^{\,2}R_s=-2R_{s-2}\ne0.}
\tag{8}
$$

The right side is nonzero at every distinct configuration, since all its coefficients in (1) are nonzero. Also

$$
f_vf_{v^2}R_s=0,\qquad f_vf_{v^3}R_s=R_{s-2}.
\tag{9}
$$

These follow by applying one weighted deletion to $R_{s-1}$ and using (2).

## Polynomial generator and minimal degree

Let $\Delta(v)$ be the full Vandermonde and put

$$
Q_s(v)=\Delta(v)R_s(v).
\tag{10}
$$

Cancellation in (1) shows that every coefficient is, up to a constant sign depending on $I$,

$$
[Q_s]_I=\pm\Delta(v_I)\Delta(v_{I^c}).
\tag{11}
$$

Thus $Q_s$ is a nonzero homogeneous polynomial vector of weight degree $s(s-1)$. The coefficients have greatest common divisor one: every irreducible factor in any coefficient is a difference $v_i-v_j$, and a partition with $i,j$ in opposite parts supplies a coefficient not divisible by that difference.

The inherited generic-rank theorem has $N=2s$, $j=s$, and $k=2$. Its confined path has ceiling one and endpoint zero, so there is exactly one path. Hence the fraction-field kernel of $f_v^2|_{P_s}$ is one-dimensional, and (4) identifies it with $\mathbb C(v)Q_s$.

Over $A=\mathbb C[v_1,\ldots,v_N]$, it follows that

$$
\boxed{\ker\bigl(f_v^2:A\otimes P_s\to A\otimes P_{s-2}\bigr)=A Q_s.}
\tag{12}
$$

Indeed, a polynomial kernel vector is a rational multiple of $Q_s$, and the gcd-one property forces that multiple to be polynomial. Consequently $s(s-1)$ is the exact minimal weight degree of a nonzero polynomial kernel vector. The same argument works after centering the weights: translation invariance descends (11) to $\sum_i v_i=0$, where the distinct pair differences remain nonproportional linear factors.

Equation (12) is a statement about polynomial sections. At a collision point, specialization of this module need not exhaust the fiber kernel.

## Flat transport and constant rank on the distinct locus

Let $P_{ab}$ exchange the two Boolean sites. On each primitive degree define

$$
\mathcal A_a(v)=\frac13\sum_{b\ne a}\frac{1+P_{ab}}{v_a-v_b},
\qquad \nabla_a=\partial_{v_a}-\mathcal A_a.
\tag{13}
$$

This is a permutation connection of Knizhnik--Zamolodchikov type. Only the direct identities below are used. Its flatness follows from the permutation identities $[P_{ab},P_{cd}]=0$ for disjoint pairs and $[P_{ab},P_{ac}+P_{bc}]=0$, together with the elementary three-denominator partial-fraction identity.

The explicit generator satisfies

$$
\boxed{3\partial_{v_a}Q_s
=\sum_{b\ne a}\frac{1+P_{ab}}{v_a-v_b}Q_s.}
\tag{14}
$$

For a coefficient indexed by $I$ with $a\in I$, put $J=I\setminus\{a\}$, $B=I^c$, and $x=v_a$. Its logarithmic derivative in (11) is $\sum_{j\in J}(x-v_j)^{-1}$. Swaps within $I$ contribute twice this sum to the right side of (14). For swaps into $B$, (1) gives

$$
\frac{r_{I\setminus\{a\}\cup\{b\}}}{r_I}
=\frac{P_J(v_b)P_B(x)}{(v_b-x)P_J(x)P_B'(v_b)}.
$$

The partial fraction identity for $P_J(x)/P_B(x)$ shows that the remaining sum is exactly one further copy of $\sum_{j\in J}(x-v_j)^{-1}$. This proves (14). The case $a\notin I$ interchanges the two parts.

More strongly, the actual map $f_v^2:P_s\to P_{s-2}$ is horizontal:

$$
\boxed{\partial_{v_a}(f_v^2)+f_v^2\mathcal A_a^{(s)}
-\mathcal A_a^{(s-2)}f_v^2=0.}
\tag{15}
$$

Here the superscript denotes the source or target degree, with the same permutation formula (13). For a direct proof put $F=f_v$, $d_{ab}=v_a-v_b$, and $\delta_{ab}=f_a-f_b$. Then

$$
[F,P_{ab}]=d_{ab}\delta_{ab}P_{ab},\qquad
[F^2,P_{ab}]=2d_{ab}\delta_{ab}P_{ab}F-2d_{ab}^2f_af_b.
$$

For a primitive vector $\chi$ of degree $r$, the local identity

$$
\delta_{ab}P_{ab}=-\delta_{ab}+2(z_b-z_a)f_af_b
$$

gives

$$
\sum_{b\ne a}\delta_{ab}P_{ab}\chi=(2r-N-2)f_a\chi.
$$

Apply this with $\chi=F\psi$, $\psi\in P_s$, so $r=s-1$ and $N=2s$. Also $\sum_{b\ne a}d_{ab}f_af_b\psi=-f_aF\psi$. Thus

$$
F^2\mathcal A_a^{(s)}\psi-\mathcal A_a^{(s-2)}F^2\psi
=-2f_aF\psi=-\partial_{v_a}(F^2)\psi,
$$

which is (15).

Parallel transport for the two regular connections on the ordered distinct locus intertwines this map. That locus is connected over $\mathbb C$, so the map has constant rank there. Combining (15) with its inherited generic kernel dimension gives

$$
\boxed{\ker(f_v^2|_{P_s})=\mathbb C R_s(v)
\quad\text{for every pairwise-distinct }v.}
\tag{16}
$$

Equations (8) and (16) yield an actual two-symbol injection, again throughout that locus:

$$
\boxed{P_s\longhookrightarrow P_{s-2}\oplus P_{s-2},
\qquad \psi\longmapsto(f_v^2\psi,f_{v^2}^{\,2}\psi).}
\tag{17}
$$

The map is not claimed to arise as two independent rows of an already established collision normal.

## Every weighted power has constant rank on the distinct locus

The same calculation gives a stronger statement for all primitive weighted-lowering maps. In this section alone, let $N,j,k$ be arbitrary with $1\le k\le j\le N/2$, set

$$
D=N-2j+k+1,\qquad
\mathcal A_a^{[D]}=\frac1D\sum_{b\ne a}\frac{1+P_{ab}}{v_a-v_b},
\qquad F=f_v.
$$

Then the exact horizontality identity is

$$
\boxed{
\partial_{v_a}(F^k)+F^k\mathcal A_a^{[D],(j)}
-\mathcal A_a^{[D],(j-k)}F^k=0
\quad\text{on }P_j(T_N).}
\tag{18}
$$

To prove this, the local swap identity gives

$$
[F^k,P_{ab}]
=k(v_a-v_b)(f_a-f_b)P_{ab}F^{k-1}
-k(k-1)(v_a-v_b)^2f_af_bF^{k-2}.
$$

The second term is omitted when $k=1$. The earlier primitive summation identity, now applied in degree $j-k+1$, and $\sum_{b\ne a}(v_a-v_b)f_af_b=-f_aF$ on primitives give

$$
\begin{aligned}
[F^k,\mathcal A_a^{[D]}]\psi
&=\frac{k}{D}\bigl(2j-2k-N+k-1\bigr)f_aF^{k-1}\psi\\
&=-k f_aF^{k-1}\psi\\
&=-\partial_{v_a}(F^k)\psi.
\end{aligned}
$$

This proves (18). The regular source and target connections identify the map along every path in the ordered distinct locus. Therefore:

**Theorem.** For every allowed $(N,j,k)$, the rank of the actual map $f_v^k:P_j(T_N)\to P_{j-k}(T_N)$ is constant for all pairwise-distinct complex weight vectors.

Consequently the exact inherited path formula holds throughout that locus:

$$
\boxed{
\dim\ker(f_v^k|_{P_j})=
\#\{\text{length-}N\text{ walks from }0\text{ to }N-2j
\text{ staying in }[0,N-2j+k-1]\}.}
\tag{19}
$$

The equality to the walk count uses the inherited generic-rank theorem at one generic configuration; the extension to every distinct configuration follows from (18). This strengthens the input's stated generic scope without independently revisiting its Cox--Nagata derivation. All these rank formulas hold simultaneously for every distinct weight vector. A common additive shift of the weights acts trivially on every primitive restriction, so the centered distinct locus is included.

The map (17) remains a stronger special conclusion about combining two symbols at the central source. In contrast, (19) alone concerns one weighted power and does not supply an extra collision-normal row.

## Projective cancellation and the fourth normal boundary

The rational generator has a simple projective covariance. For $v_i(t)=v_i/(1-tv_i)$,

$$
\boxed{R_s(v(t))=\prod_i(1-tv_i)^sR_s(v).}
\tag{20}
$$

This follows immediately by writing each coefficient in (1) as a constant sign times the inverse product of the differences crossing $I$ and $I^c$. Every site appears in exactly $s$ crossing factors. In particular, the kernel line itself stays fixed under this projective flow.

Since $f_{v(t)}^2R_s(v)=0$, expansion at $t=0$ gives all identities

$$
\boxed{\sum_{\substack{a+b=m+2\\a,b\ge1}}f_{v^a}f_{v^b}R_s=0\qquad(m\ge0).}
\tag{21}
$$

The fourth-weight relation is

$$
f_{v^2}^{\,2}R_s+2f_vf_{v^3}R_s=0.
\tag{22}
$$

Thus a proposed fourth normal involving $\alpha f_{v^2}^{\,2}+\beta f_vf_{v^3}$ acts on this residual line by

$$
(\beta-2\alpha)R_{s-2}.
\tag{23}
$$

The standalone nonzero symbol (8) is insufficient if its actual companion has $\beta=2\alpha$. Parameter-dependent kernel motion gives another necessary correction: for a constant direction $w$, differentiating $f_v^2R_s(v)=0$ gives

$$
f_v^2\partial_wR_s=-2f_vf_wR_s.
$$

The mixed-collision continuation must retain these terms, as well as the old image and all lower normal images. The [actual fourth-normal calculation](fourth-collision-residual.md) subsequently proves that the pure C fourth coefficient on this residual lies in the existing second-normal image. Thus the nonzero standalone symbol supplies no rank gain through that actual quotient. Other mixed higher channels are not decided by this cancellation. The full projected-power determinant and universal RC remain unresolved.
