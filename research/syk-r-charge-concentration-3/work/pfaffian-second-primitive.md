# The actual cubic primitive for the second compound

Date: 2026-10-28. Status: complete cubic-primitive elimination is proved for every odd $q\ge9$. The elementary $q\ge13$ checkpoint is retained, followed by the sharper fully normalized top-dual trace argument. No ambient second-compound kernel is discarded, and no full second-compound injection is yet asserted.

The unit [entry](../ENTRY.md) was reread in full. This continuation uses the fixed actual body three-space from [the spin candidate](pfaffian-three-span.md), but allows every relative identification of its three forms with the auxiliary skew matrix. It does not rederive the body operator or its anisotropic factor analysis. No finite parameter rank calculation is used.

## Full second-compound primitive equation

Write $q=2r-1$, $\dim E=2r$, $Z=E\otimes\mathbb C^2$, and $W=Z\oplus\mathbb Cz$, so $\dim W=4r+1=2q+3$. Let

$$
L=\operatorname{span}(B_+,B_0,B_-)
\subset\Lambda^2Z
$$

be the actual three-space. Let $\Omega$ be any odd q-by-q alternating matrix whose entries belong to L. In particular its relative identification may be anisotropic. Set $A=\Lambda^2\Omega$.

An actual cohomological kernel vector is a tuple

$$
x\in\Lambda^2U\otimes\Lambda^{q-1}W,
\qquad \eta x=0,
\qquad Ax=\eta\gamma,
\qquad
\gamma\in\Lambda^2U^*\otimes\Lambda^3W.
\tag{1}
$$

The source has no incoming $\eta$ boundaries, since $q-1<q$. The target primitive is a literal cubic form. There is no forced primitive of the form $A v$, because A has exterior degree four.

The strong condition to be proved is

$$
\boxed{
\eta\gamma\in\operatorname{im}
\left(A:\Lambda^2U\otimes\Lambda^{q-1}W
\to\Lambda^2U^*\otimes\Lambda^{q+3}W\right)
\quad\Longrightarrow\quad\gamma=0.}
\tag{2}
$$

This eliminates the primitive; it does not assert that the ambient kernel of A is zero.

## A universal dual-kernel body space

Let

$$
P_r=V_{(2^r)}^{\operatorname{Sp}(E)}
\subset\Lambda^{2r}Z
$$

be the joint three-form socle, and define its contraction span

$$
P_r^-=\sum_{\xi\in Z^*}\iota_\xi P_r
\subset\Lambda^{2r-1}Z.
\tag{3}
$$

The complete body decomposition identifies this space with
$V_{(2^{r-1},1)}^{\operatorname{Sp}(E)}\otimes\mathbb C^2$, the bottom of the standard $\operatorname{Sp}_4$ channel. The argument below also works directly with the contraction span.

Every product of two body quadratic forms kills it. Indeed, for $p\in P_r$ and $B,B'\in L$,

$$
B\iota_\xi p=-(\iota_\xi B)p,
\qquad B'B\iota_\xi p=0,
$$

because $Bp=B'p=0$. Every entry of $\Lambda^2\Omega$ is a sum of such products. Hence, independently of the relative identification,

$$
\boxed{
\Lambda^2U\otimes P_r^-
\subset\ker\left[
A^{\mathsf T}:\Lambda^2U\otimes\Lambda^qW
\to\Lambda^2U^*\otimes\Lambda^{q+4}W
\right].}
\tag{4}
$$

This is the actual dual kernel of the cokernel in (2), under top-wedge duality. Pairing (1) against (4) reduces every auxiliary component of $\gamma$ to the same body detector

$$
\Phi_\eta^{(3)}:\Lambda^3W\longrightarrow(P_r^-)^*,
\qquad
\Phi_\eta^{(3)}(\gamma)(p)=\operatorname{top}_W(\eta\gamma p).
\tag{5}
$$

If (5) is injective, (2) follows simultaneously for every matrix with entries in L. No ambient operator classification is needed for this implication.

## There is no cubic common annihilator

The annihilator of $P_r$ in exterior degree two is exactly L. This follows from the actual primitive detector rank argument in [the first-compound note](pfaffian-spin-compound.md), before any $\eta$ specialization: every nonzero class in $\Lambda^2W/L$ has positive multiplication rank on $P_r$.

Suppose a three-form $\gamma$ kills $P_r^-$. For a basis $v_i$ of W with contractions $\iota_i$, Euler's identity gives, for every $p\in P_r$,

$$
\sum_i v_i\gamma\iota_i p=-2r\,\gamma p.
$$

Thus $\gamma p=0$. Contracting this identity then shows $(\iota_\xi\gamma)p=0$ for every $\xi$. Consequently every contraction of $\gamma$ lies in L.

The contraction map of a nonzero three-form has rank equal to its support dimension. Since $\dim L=3$, this would force $\gamma$ to be decomposable on a three-dimensional support. Its nonzero contractions would have exterior rank two. But every nonzero element of L has rank at least $2r\ge4$, by the rank-one/rank-two classification of its binary quadratic coefficient. This contradiction proves

$$
\boxed{\operatorname{Ann}_{\Lambda^3W}(P_r^-)=0.}
\tag{6}
$$

Equation (6) alone is a common-annihilator statement. The next estimate is what makes the generic fixed $\eta$ detector injective.

## Uniform quantitative detector

Write $D_r=\dim P_r$. The exact quadratic contraction traces from [the first-compound detector](pfaffian-spin-compound.md) imply

$$
\operatorname{rank}(a:P_r\to\Lambda^{2r+2}W)
\ge c_A(r):=\frac{rD_r}{2(2r+1)}
\qquad(a\notin L).
\tag{7}
$$

For $0\ne\gamma\in\Lambda^3W$, put
$R(\gamma)=\operatorname{rank}(\gamma:P_r^-\to\Lambda^{2r+2}W)$.
By the argument for (6), some contraction $a=\iota_\xi\gamma$ lies outside L.

Every vector of $P_r$ contains exactly r particles in the a half $Z_a=E\otimes a$, because its H representation is trivial. Applying Euler only on this half gives

$$
\gamma p=-\frac1r\sum_{v_i\in Z_a}v_i\gamma\iota_i p.
$$

There are $2r$ terms, so the image of multiplication by $\gamma$ on $P_r$ has dimension at most $2rR(\gamma)$. The contraction identity

$$
(\iota_\xi\gamma)p
=\iota_\xi(\gamma p)+\gamma\iota_\xi p
$$

then gives $\operatorname{rank}(a|_{P_r})\le(2r+1)R(\gamma)$. Therefore

$$
\boxed{
R(\gamma)\ge
\frac{rD_r}{2(2r+1)^2}
\qquad(\gamma\ne0).}
\tag{8}
$$

For every $r\ge7$, the right side exceeds $\dim\mathbb P(\Lambda^3W)=\binom{4r+1}{3}-1$. At r seven, the Weyl dimension $D_7=379236$ gives a bound greater than $5899$, while the projective source dimension is $3653$. The dimension recurrence

$$
\frac{D_{r+1}}{D_r}
=\frac{4(2r+3)(2r+5)}{(r+4)(r+5)}
$$

makes the left bound grow by a factor greater than six for $r\ge7$, whereas the cubic source dimension grows by a factor less than three. This proves the inequality uniformly; these are dimension formulas, not exterior matrix instances.

The coefficient-evaluation rank of $\eta\mapsto\Phi_\eta^{(3)}(\gamma)$ is exactly $R(\gamma)$ by top-wedge duality. Proper projective incidence now proves that (5) is injective on a nonempty open of unrestricted $\eta$, for every $r\ge7$.

**Checkpoint theorem.** For every odd $q\ge13$, one generic $\eta$ open satisfies the full strong condition (2), simultaneously for every relative identification of every auxiliary matrix with entries in the fixed actual body three-space L.

## What is left after primitive elimination

In the proved range, (1) reduces exactly to

$$
\boxed{
\ker\left[
A:\Lambda^2U\otimes H_\eta^{q-1}
\to\Lambda^2U^*\otimes H_\eta^{q+3}
\right]
=\ker(A|_{\Lambda^{q-1}W})\cap\ker(\eta\wedge-).}
\tag{9}
$$

The right side uses actual forms, and has no source incoming quotient. Thus all nonzero cubic repairs are removed; ambient compound kernels remain fully present. In particular, this theorem is consistent with the accepted isotropic resonance obstruction and does not repair it by fiat.

For reference, if $K=\ker(A|_{\Lambda^2U\otimes\Lambda^{q-1}W})$, every $\eta K$ lies in the actual kernel of A in W degree $2q-1$. Therefore a sufficient dimension obstruction is

$$
\dim K>
\binom q2\binom{2q+3}{4}
-\operatorname{rank}\left[
A:\Lambda^2U\to\Lambda^2U^*\otimes\Lambda^4W
\right].
\tag{10}
$$

It forces a nonzero $\eta$-closed vector in K for every $\eta$. The rank subtraction follows from duality of the top-degree A map with the displayed constant-source map. Conversely, proving the right side of (9) zero for one actual matrix in this body family would produce a genuine independent-entry rank witness.

The strong condition itself is not automatically open under arbitrary independent-entry deformations: the ambient image and cokernel can change rank. Generic independent-entry cohomological injection can be promoted only after the remaining ambient $\eta$-closed kernel has also been removed. The body rank calculation is a separate obligation.

## The top-dual channel and its normalization

The preceding bound can be sharpened to $r\ge5$, equivalently every odd $q\ge9$. It is essential to take contraction traces on the top-dual channel, not on the bottom channel $P_r^-$.

Put

$$
V=V_{(2^{r-1},1)}^{\operatorname{Sp}(E)},
\qquad d=\dim V=\frac{4r}{r+5}D_r.
\tag{11}
$$

The ratio in (11) follows directly from Weyl's formula: changing the last part of $(2^r)$ from two to one multiplies the dimension by $(2/3)\,r\,6/(r+5)$. The body standard channel has a bottom $V\otimes H$ in degree $2r-1$ and a top $V\otimes H$ in degree $2r+1$. Denote the latter by $P_r^+$. Exterior Hodge duality interchanges these two actual spaces. Therefore multiplication by a cubic on $P_r^-$ has the same rank as contraction by its conjugate on $P_r^+$.

Choose compatible invariant Hermitian products. Write $u_a,u_b$ for the two bottom H weights and $v_a,v_b$ for the two top weights, with a copy of V implicit in each. The actual body raising operators have the normalized action

$$
\begin{array}{c|cc}
&u_a&u_b\\ \hline
B_+&0&v_a\\
B_0&-\tfrac12v_a&\tfrac12v_b\\
B_-&-v_b&0.
\end{array}
\tag{12}
$$

The relative constants are the unique Clebsch--Gordan map
$\operatorname{Sym}^2H\otimes H\to\det H\otimes H$.
The remaining common norm is one: on the bottom b weight, $N_a=r-1$, and the literal symplectic identity $[B_+^*,B_+]=r-N_a$ gives $\|B_+u_b\|=\|u_b\|$. Thus (12) uses the actual wedge operators, not freely normalized unrelated matrices.

## All seven cubic source types

The complete source $\Lambda^3W$ is multiplicity-free under the symplectic group, the H group, and the spectator torus:

$$
\begin{aligned}
\Lambda^3Z={}&
\Lambda^3_0E\otimes\operatorname{Sym}^3H
\oplus V_{(2,1)}E\otimes H\otimes\det H\\
&\oplus E\otimes\operatorname{Sym}^3H
\oplus E\otimes H\otimes\det H,\\
z\Lambda^2Z={}&
zL\oplus z(\Lambda^2_0E\otimes\operatorname{Sym}^2H)
\oplus z(\operatorname{Sym}^2E\otimes\det H).
\end{aligned}
\tag{13}
$$

Its four non-spectator highest vectors may be chosen as

$$
e_1a\,e_2a\,e_3a,\qquad
e_1a\,e_1b\,e_2a,\qquad
B_+e_1a,\qquad
B_+e_1b-B_0e_1a.
\tag{14}
$$

The three spectator types use $zB_+$, $z(e_1a)(e_2a)$, and $z(e_1a)(e_1b)$. The representations in (13) have distinct highest weights, so invariant projective rank degeneration reduces the minimum coefficient-evaluation rank to these seven lines. This step includes arbitrary mixtures of all source channels.

## Cubic contraction traces

The cubic reduced trace operator of $P_r^+$ is scalar on each summand of $\Lambda^3Z$. Let its scalars on the first two types of (13) be $c_3,c_{21}$, and on the two E types be $c_{E,3},c_{E,1}$.

For $\gamma=B_+e_1a$, contraction is $\iota_{e_1a}B_+^*$. By (12) it acts only from the top a copy to the bottom b copy. The latter has a-occupation $r-1$, equally distributed over the $2r$ E coordinates. Its trace is $(r-1)d/(2r)$. Since $\|B_+e_1a\|^2=r-1$,

$$
c_{E,3}=\frac d{2r}.
$$

For $\gamma=B_+e_1b-B_0e_1a$, the squared norm is $3(2r+1)/4$. Its contraction on the two top copies is

$$
v_a\longmapsto\iota_{e_1b}u_b+\tfrac12\iota_{e_1a}u_a,
\qquad
v_b\longmapsto-\tfrac12\iota_{e_1a}u_b.
$$

The cross trace is $d/(2r)$: summing $\varepsilon_{e_ib}\iota_{e_ia}$ and its f-coordinate counterparts gives the H lowering operator $u_a\mapsto u_b$, and symplectic invariance makes every coordinate contribution equal. Together with the occupation traces, the displayed operator has trace $3(2r+1)d/(8r)$. Dividing by its norm gives

$$
\boxed{c_{E,3}=c_{E,1}=\frac d{2r}.}
\tag{15}
$$

The top a and b copies have a-occupations $r+1$ and r. Summing all a-only triple contractions therefore gives
$d[\binom{r+1}{3}+\binom r3]$.
Subtracting the E-trace contribution $2r\,c_{E,3}=d$, and using
$\dim\Lambda^3_0E=\binom{2r}{3}-2r$, gives

$$
\boxed{c_3=\frac{d(2r^2+r+3)}{4r(2r+1)}.}
\tag{16}
$$

Finally the total cubic trace is $2d\binom{2r+1}{3}$. Subtracting the first-type contribution and both E-type contributions, using
$\dim V_{(2,1)}E=\frac{8r}{3}(r^2-1)$,
gives

$$
\boxed{c_{21}=\frac{d(2r+3)}{8r}>c_3.}
\tag{17}
$$

The first two highest vectors in (14) are unit decomposable three-vectors. Their contraction operator norms are at most one, so their ranks are at least their traces (16)--(17).

The two E highest vectors need a different norm argument because they are not decomposable. For $B_+e_1a$, restrict the operator in (12) to the top a copy. For $B_+e_1b-B_0e_1a$, restrict to the top b copy, where only the second term survives. In both cases the resulting rank is the rank of one-vector contraction on the bottom b copy, at least

$$
\frac{r-1}{2r}d>c_3\qquad(r\ge3).
\tag{18}
$$

The nonzero scalar $1/2$ in the second restriction does not affect rank. This avoids treating a nondecomposable cubic as an occupation projection.

## Spectator cubic type

The actual quadratic reduced trace scalars on $P_r^+$ are

$$
\begin{array}{c|c}
\text{quadratic type}&\text{scalar}\\ \hline
L&d/r\\
\Lambda^2_0E\otimes\operatorname{Sym}^2H
&d(r^2+r+1)/(r(2r+1))\\
\operatorname{Sym}^2E\otimes\det H
&d(r+2)/(2r+1).
\end{array}
\tag{19}
$$

For the first value, $B_+^*$ has trace d and $\|B_+\|^2=r$. For the second, the total a-pair occupation is $r^2d$; subtract the L contribution and divide by $\dim\Lambda^2_0E$. The last follows from the full pair trace $2d\binom{2r+1}{2}$. These derive every scalar in (19) from the actual standard channel.

The two decomposable spectator highest vectors have ranks at least the last two values in (19), both greater than $c_3$. The remaining vector $zB_+$ has rank exactly d: multiplication by $B_+$ maps one bottom H copy isomorphically onto one top copy, and the spectator is injective. Thus it too has rank greater than $c_3$.

Combining all seven source types proves

$$
\boxed{
\operatorname{rank}(\gamma:P_r^-\to\Lambda^{2r+2}W)
\ge c_3
=D_r\frac{2r^2+r+3}{(r+5)(2r+1)}
\quad(\gamma\ne0,\ r\ge3).}
\tag{20}
$$

## Sharpened strong primitive theorem

For every $r\ge5$,

$$
c_3>\binom{4r+1}{3}-1.
\tag{21}
$$

At r five, the Weyl dimension $D_5=4719$ gives $c_3=12441/5>1329$. The ratio of successive $D_r$ is greater than eight for $r\ge5$; the remaining positive factor in (20) decreases by less than $10/13$. Hence $c_3$ grows by a factor greater than six, whereas the cubic projective source dimension grows by a factor less than three. This proves (21) for the entire range.

Proper incidence applied to (20)--(21) proves the following stronger version of the checkpoint theorem.

**Theorem.** For every odd $q\ge9$, one nonempty open of unrestricted $\eta\in\Lambda^qW$ makes $\Phi_\eta^{(3)}$ injective. Consequently the full strong cubic-primitive condition (2) holds simultaneously for every auxiliary skew matrix with entries in the fixed body three-space L, including every anisotropic relative identification.

The exact remaining cohomological kernel is still (9). The proof removes every nonzero cubic repair, not the ambient compound kernel. The present rank inequality does not decide $q=7$ or $q=5$, and no failure is inferred in either case.
