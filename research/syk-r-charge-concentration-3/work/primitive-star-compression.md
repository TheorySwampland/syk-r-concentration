# Exact compression of a Boolean star to primitive degree

Date: 2026-10-28. Status: the rank, spectrum, and projector identity are proved below for every parameter in their stated range. Their application to the complete actual two-carrier base quotient remains open.

A coordinate star can have exponentially small rank inside a primitive Boolean space, while its projected range still contains unit vectors. The exact relation between its coordinate projector and its projected-range projector has a controlled factor: primitive projection costs at most $h+1$ for a star fixing $h$ occupied sites. This preserves the projection that a raw occupancy count would omit.

## Setup

Let

$$
B_m=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
e=\sum_i z_i,\qquad f=\sum_i\partial_i,
$$

where $\partial_i z_J=z_{J\setminus\{i\}}$ if $i\in J$, and zero otherwise. Give the square-free monomials the orthonormal Hermitian form, so $e^*=f$. Put

$$
P_r(B_m)=\ker[f:(B_m)_r\to(B_m)_{r-1}],
\qquad
\mu_m(r)=\binom mr-\binom m{r-1},
$$

with $0\le r\le m/2$. Let $\pi_r$ be the orthogonal projector onto $P_r(B_m)$.

Fix $I\subseteq\{1,\ldots,m\}$ with $|I|=h\le r$. Let $Q_I$ be the coordinate projector onto

$$
S_I=z_I(B_{m-h})_{r-h}\subseteq(B_m)_r,
$$

the span of monomials containing every site of $I$. Let $\Pi_I$ denote the orthogonal projector in $P_r(B_m)$ onto $\pi_rS_I$.

## Exact rank and eigenvalue

**Theorem.** The projected star has rank

$$
\boxed{\dim\pi_r S_I=\mu_{m-h}(r-h).}
\tag{1}
$$

The nonzero spectrum of $Q_I\pi_rQ_I$ consists of the single eigenvalue

$$
\boxed{\lambda_{m,r,h}=\frac{m-2r+1}{m-2r+h+1},}
\tag{2}
$$

with multiplicity (1).

Split the Boolean algebra into the $h$ sites of $I$ and its complement. Decompose a complement vector of degree $r-h$ into Lefschetz strings:

$$
(B_{m-h})_{r-h}
=\bigoplus_{j\le r-h}e_{I^c}^{r-h-j}P_j(B_{m-h}).
$$

The first factor $z_I$ is the top vector of the length-$h$ string starting at degree zero. A primitive vector of total degree $r$ in its tensor product with a complement string starting at degree $j$ occurs only when the coupling level $r-j$ is at most $h$. Since $j\le r-h$, this forces $j=r-h$.

For $j=r-h$, the second string length is

$$
m-h-2(r-h)=m-2r+h\ge h,
$$

so the coupling level $h$ occurs. The coefficient of the endpoint $z_I\otimes p$ in its primitive vector is nonzero: the equation $f\xi=0$ gives a first-order recurrence among the $h+1$ string coefficients, and every coefficient in that recurrence is nonzero. Thus projection is nonzero and injective on the single complement primitive component $P_{r-h}(B_{m-h})$. All other components are killed. This proves (1).

The same decomposition is multiplicity-free under the symmetric group on the complement sites. The compression $Q_I\pi_rQ_I$ is invariant under that group, so it acts by one scalar on this surviving primitive component and by zero on the others.

Every diagonal entry of $\pi_r$ in the full square-free monomial basis is equal, by permutation symmetry. Its value is

$$
\frac{\mu_m(r)}{\binom mr}
=\frac{m-2r+1}{m-r+1}.
$$

There are $\binom{m-h}{r-h}$ star monomials. Taking the compression trace and using

$$
\mu_{m-h}(r-h)
=\binom{m-h}{r-h}\frac{m-2r+h+1}{m-r+1}
$$

gives (2). The case $h=0$ reduces to $\pi_r$ itself and is included.

## Projector identity

The nonzero spectra of $Q_I\pi_rQ_I$ and $\pi_rQ_I\pi_r$ agree. The latter has image $\pi_rS_I$. Equations (1)--(2) therefore give the exact identity on $P_r(B_m)$

$$
\boxed{\Pi_I=
\frac{m-2r+h+1}{m-2r+1}\,\pi_rQ_I\pi_r.}
\tag{3}
$$

In particular, for every primitive vector $F$,

$$
\boxed{
\|\Pi_I F\|^2
=\left(1+\frac{h}{m-2r+1}\right)\|Q_I F\|^2
\le(h+1)\|Q_I F\|^2.}
\tag{4}
$$

Thus an actual coefficient-summed occupancy estimate may be transferred to the projected star with this explicit loss factor. No raw coordinate subspace is substituted for its primitive projection.

## Exponentially small rank fraction

The rank fraction in the whole primitive space is

$$
\boxed{
\frac{\dim\pi_rS_I}{\dim P_r(B_m)}
=\frac{(r)_h}{(m)_h}
\frac{m-2r+h+1}{m-2r+1}
\le(h+1)2^{-h}.}
\tag{5}
$$

Here $(a)_h=a(a-1)\cdots(a-h+1)$. The ratio of falling factorials is at most $(r/m)^h\le2^{-h}$, and the remaining factor is at most $h+1$.

This is a rank or averaged-trace estimate. It is not an exponentially small operator-norm bound for $\Pi_I$, whose norm is one whenever its image is nonzero. To use the exponential factor for an actual source tensor, one must still establish how that tensor distributes its coefficient energy among the coordinate occupations in (4).

## Two-star boundary

For two fixed stars, the carrier sum is $\pi_rS_I+\pi_rS_J$. Its orthogonal projector cannot generally be bounded by $\Pi_I+\Pi_J$ with constant one. A lower principal-angle bound, or the nonzero spectrum of the joint compression, is needed.

The coordinate union has projector

$$
Q_{I\cup J}^{\mathrm{coord}}
=Q_I+Q_J-Q_{I\cup J},
$$

where the last term means monomials containing every site in the set-theoretic union. Its primitive compression has the correct combined image, but (2) does not determine its smallest nonzero eigenvalue. The one-star identity (3) is therefore retained separately until this coupled spectral issue is resolved.

For the actual base-response problem, one must additionally identify the star in each singleton sector, preserve any forbidden negative singleton weights of the carrier, and control the coefficient-energy distribution in (4). These obligations prevent turning (5) alone into the desired generic base injection through two carrier images.

No finite parameter instance or numerical rank computation is used. The result is an exact all-parameter Boolean representation calculation supporting the all-degree continuation described in [base-response-lift.md](base-response-lift.md).

## Avoiding-star spectrum

The actual high-degree carrier uses the complementary version. Let $Q_I^{\rm av}$ project onto degree-$r$ monomials avoiding $I$, so its image is $(B_{m-h})_r$. Assume $0\le h\le m-r$, and put $g=m-2r\ge0$.

**Theorem.** The nonzero eigenvalues of $Q_I^{\rm av}\pi_rQ_I^{\rm av}$ are

$$
\boxed{\lambda_t^{\rm av}
=\frac{\binom ht}{\binom{g+t+1}{t}},
\qquad \max(0,h-g)\le t\le\min(h,r),}
\tag{6}
$$

with multiplicity $\mu_{m-h}(r-t)$. Consequently its projected rank is

$$
\boxed{\sum_{t=\max(0,h-g)}^{\min(h,r)}
\mu_{m-h}(r-t).}
\tag{7}
$$

For the proof, a complement string beginning in degree $j=r-t$ has length $M=m-h-2j=g-h+2t$. The first factor is now at the bottom of its length-$h$ string, and the second is at level $t$. Primitive coupling occurs exactly when $0\le t\le\min(h,M)$, giving the range in (6).

For a primitive complement vector $p$, use the level-$t$ tensor basis

$$
u_i=\frac{e_I^i}{i!}1\otimes
\frac{e_{I^c}^{t-i}}{(t-i)!}p,
\qquad 0\le i\le t.
$$

Its squared norms, after setting $\|p\|=1$, are $\binom hi\binom M{t-i}$. If $\xi=\sum_i c_i u_i$ is primitive and $c_0=1$, the lowering equation gives

$$
c_{i+1}(h-i)+c_i(M-t+i+1)=0,
\qquad
c_i=(-1)^i\frac{(M-t+1)^{\overline i}}{h^{\underline i}}.
$$

The squared projection fraction of the endpoint $u_0$ is therefore the reciprocal of

$$
\frac{\|\xi\|^2}{\|u_0\|^2}
=\sum_{i=0}^t\binom ti
\frac{(M-t+1)^{\overline i}}{h^{\underline i}}
=\frac{\binom{h+M-t+1}{t}}{\binom ht}.
$$

The last finite identity follows by rewriting its numerator sum as

$$
\sum_{i=0}^t
\binom{M-t+i}{i}\binom{h-i}{t-i}
=\binom{h+M-t+1}{t};
$$

its generating function is $(1+z)^h(1-z/(1+z))^{-(M-t+1)}$. Since $h+M-t+1=g+t+1$, this proves (6). Multiplicity-free complement branching gives (7).

These eigenvalues strictly decrease with $t$ in their admissible range, because

$$
\frac{\lambda_{t+1}^{\rm av}}{\lambda_t^{\rm av}}
=\frac{h-t}{g+t+2}<1.
$$

In particular, if $h\le r$, the inverse smallest eigenvalue is

$$
\boxed{(\lambda_{\min}^{\rm av})^{-1}
=\binom{g+h+1}{h}.}
\tag{8}
$$

For one avoided site and $g\ge1$, both complement branches occur: their eigenvalues are $1$ and $1/(g+2)$, and their dimensions sum to $\mu_m(r)$. Thus the avoiding star projects onto the entire primitive space in that range. It is not the containing star of (1)--(5).

## Actual singleton-sector orientation

Consider $T=(\Lambda W/(L^s))_{4s}$ with $\dim W=6s+2$. Fix a Darboux singleton sector with $\ell$ singleton planes and specified signs. The remaining Boolean parameters are

$$
m=3s+1-\ell,\qquad
R=\frac{4s-\ell}{2},\qquad
r=m-R=\frac{2s+2-\ell}{2},
\qquad m-2r=s-1.
\tag{9}
$$

The target quotient selects the top degree of the Boolean string starting at $P_r(B_m)$, namely the primitive high-degree space in degree $R=m-r$. Coordinate complement is a unitary identification of this high primitive space with $P_r(B_m)$.

For an isotropic monomial carrier $x=e_1\cdots e_p$, a target sector with a negative singleton on one of its marked planes has zero carrier image. In an allowed sector, each marked plane of zero weight must be a full pair before primitive projection; marked positive singletons already contain the required factor. If $I$ is the set of those marked zero-weight planes, the raw high-degree carrier is the containing star on $I$. Coordinate complement converts it into the **avoiding** star on the same set. Every compatible star monomial is obtained by dividing the target monomial by $x$, so this identification retains the complete carrier image in that sector.

Therefore the carrier compression must use (6)--(8), not the small factor in (3). At the actual gap $g=s-1$, equation (8) becomes

$$
\boxed{(\lambda_{\min}^{\rm av})^{-1}=\binom{s+h}{h}
\qquad(h\le r).}
\tag{10}
$$

For $h$ growing proportionally to $\log s$, this is not a fixed polynomial loss. Thus the avoiding-star projector cannot be replaced by a raw occupancy projector with the factor $h+1$, and a blanket smallest-eigenvalue estimate does not supply the proposed exponential suppression.

The exact spectral branches remain available for a refined source-stratum or coefficient-energy argument. Such an argument must control which complement primitive components the actual multiplication tensor occupies, and must still address angles between two carrier ranges. Neither follows from their ranks alone.
