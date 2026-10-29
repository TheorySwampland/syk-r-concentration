# The hyperplane power and its full primitive quotient

Date: 2026-10-28. Status: the primitive quotient, exact linear--quadratic kernel complex, lower quotient exactness, and incidence obstruction below are proved; independent review pending. They do not decide the generic bottom injection for every $p,q$.

The power $\beta^s$ is injective on the ambient degree-$p$ exterior space. Its cohomological kernel is controlled by a quotient complex with both incoming $A$-boundaries and a separate quadratic cycle condition. In the present range the incoming boundaries are generically nonzero, so the stronger raw-preimage injection used in the special central theorem is unavailable.

## Setup and actual cycle problem

Let

$$
q=2s+1\ge3,\qquad p\ge q+1,\qquad
m=p+s,\qquad \dim W=2m+1=2p+q.
$$

Fix a maximal-rank two-form $\beta$ and choose

$$
W=\mathbb Cz\oplus Z,\qquad
\dim Z=2m,\qquad \beta=\omega\in\Lambda^2Z
$$

with $\omega$ nondegenerate. Put $L=\omega\wedge-$ and let $\Lambda$ be symplectic contraction. Write $P^rZ=\ker\Lambda$ in degree $r\le m$.

Let $A\in\Lambda^qW$ have full generic coefficients, with differential $d_A=A\wedge-$. Since $q$ is odd, $A^2=0$. The minimality input is

$$
H_A^r(W)=0\qquad(r<p).
\tag{1}
$$

Only this lower gap, rather than the whole concentration assertion, is needed for the kernel identification below.

An actual class in the desired kernel has representatives satisfying

$$
A\alpha=0,\qquad
L^s\alpha=Ab,
\qquad
\alpha\in\Lambda^pW,\quad b\in\Lambda^{p-1}W.
\tag{2}
$$

The second equation does not by itself imply the first.

## Exact primitive quotient

On $Z$, the Lefschetz map
$L^s:\Lambda^pZ\to\Lambda^{p+2s}Z$
is the middle isomorphism, since $p=m-s$. On the $z$ component,
$L^s:\Lambda^{p-1}Z\to\Lambda^{p+2s-1}Z$
is injective. Hence

$$
\boxed{L^s:\Lambda^pW\longrightarrow\Lambda^{p+2s}W
\text{ is injective}.}
\tag{3}
$$

The only target Lefschetz summand not in its image is

$$
\boxed{
\Lambda^{p+2s}W/L^s\Lambda^pW
\simeq z\,L^{s-1}P^{p+1}Z.}
\tag{4}
$$

Indeed the non-$z$ summand is exhausted by the middle isomorphism. In degree $p+2s-1=m+s-1$ on $Z$, the minimal Lefschetz exponent is $s-1$, with primitive degree $p+1$; every higher exponent belongs to the image of $L^s$.

Define the specified quotient map

$$
Q_s:\Lambda^{p+2s-1}Z\longrightarrow P^{p+1}Z,
\qquad
\boxed{
Q_s=\frac1{((s-1)!)^2}\pi_{p+1}\Lambda^{s-1}.}
\tag{5}
$$

For $u\in P^{p+1}Z$, its Lefschetz string has length $s-1$, so
$\Lambda^{s-1}L^{s-1}u=((s-1)!)^2u$.
Every higher Lefschetz component is killed by the final primitive projection. Thus (5) sends $L^{s-1}u$ to $u$ exactly.

On the full target put

$$
\mathcal Q(u_0+zu_1)=Q_su_1,\qquad
\iota(v)=zL^{s-1}v.
$$

Let $J_s:\Lambda^{p+2s}W\to\Lambda^pW$ be the fixed Lefschetz inverse on $\operatorname{im}L^s$, extended by zero on the summand (4). Then

$$
\boxed{J_sL^s=I,\qquad L^sJ_s=I-\iota\mathcal Q.}
\tag{6}
$$

This is a fixed linear map depending only on $\beta$, not on $A$.

For explicit normalization, on a non-$z$ target string $L^{j+s}u$, where $u\in P^{p-2j}Z$, $J_s$ undoes $s$ powers of $L$. It equals $\Lambda^s$ times
$(j!/(j+s)!)^2$ on that summand. On a $z$ string with primitive degree $p-1-2j$, the corresponding scalar is
$j!(j+1)!/[(j+s)!(j+s+1)!]$.
The exceptional summand $zL^{s-1}P^{p+1}Z$ is sent to zero.

## The full source quotient and its incoming map

Use the actual quotient differential module

$$
C^r=\Lambda^rW/L^s\Lambda^{r-2s}W,\qquad
d_C[b]=[Ab].
\tag{7}
$$

The differential is well defined because $A$ commutes with the even form $L^s$. Negative exterior degrees mean zero.

At the preimage degree in (2), the complete source is

$$
B=C^{p-1}.
$$

Its primitive decomposition is

$$
\boxed{
B\simeq
\bigoplus_{j=0}^{s-1}L^jP^{p-1-2j}Z
\ \oplus\
z\bigoplus_{j=0}^{s-1}L^jP^{p-2-2j}Z.}
\tag{8}
$$

The assumptions on $p$ make all displayed primitive degrees nonnegative. In particular, this is not a source consisting only of primitive two-forms and vectors.

Write

$$
A=A_0+zA_1,\qquad
A_0\in\Lambda^{2s+1}Z,\quad A_1\in\Lambda^{2s}Z.
$$

For $b=b_0+zb_1$ in degree $p-1$, oddness of $A_0$ gives

$$
Ab=A_0b_0+z(A_1b_0-A_0b_1).
$$

The actual last quotient differential is therefore

$$
\boxed{
F_A:B\longrightarrow P^{p+1}Z,\qquad
F_A[b]=Q_s(A_1b_0-A_0b_1).}
\tag{9}
$$

Its incoming differential is the literal quotient map

$$
\bar d_A:C^{p-q-1}\longrightarrow B,\qquad
[\gamma]\longmapsto[A\gamma].
\tag{10}
$$

One has $F_A\bar d_A=0$ because $A^2=0$. No independent replacement of the two coefficient tensors is made.

The quotient $C$ vanishes above degree $p+2s=p+q-1$: $L^s$ is surjective on $Z$ in degrees at least $m+s$, and on the full odd-dimensional space in degrees at least $m+s+1$. Thus (10)--(9) is the final two-map segment of the actual quotient complex in this residue class.

## The missing cycle equation is quadratic

Define

$$
\boxed{D_A:B\longrightarrow\Lambda^{p+q}W,\qquad
D_A[b]=A\,J_s\,A b.}
\tag{11}
$$

This is well defined on $B$. Replacing $b$ by $b+L^s\delta$, with $\delta$ of degree $p-q$, changes $J_sAb$ by $A\delta$, using (6), and changes (11) by $A^2\delta=0$.

Both maps kill the incoming image:

$$
F_A\bar d_A=0,\qquad D_A\bar d_A=0.
$$

The first map is linear and the second is quadratic in the actual coefficients of $A$. Equation (6) gives the exact relation

$$
\boxed{L^sD_A[b]=-A\,\iota F_A[b].}
\tag{12}
$$

Also $AD_A=0$ identically. Consequently on $\ker F_A$, the value $D_A[b]$ is an actual $A$-cycle in $\ker L^s$, not merely a dimension obstruction.

When $F_A[b]=0$, there is a unique ambient preimage

$$
\alpha=J_sAb,\qquad L^s\alpha=Ab.
$$

Its cycle condition is exactly

$$
\boxed{A\alpha=0\quad\Longleftrightarrow\quad D_A[b]=0.}
\tag{13}
$$

A different fixed extension of the left inverse off $\operatorname{im}L^s$ changes $D_A$ away from $\ker F_A$, but does not change (13) or the joint kernel.

## Exact identification of the cohomological kernel

Under the lower gap (1), there is a canonical isomorphism

$$
\boxed{
\ker\!\left[
L^s:H_A^p(W)\to H_A^{p+q-1}(W)
\right]
\simeq
\frac{\ker(F_A,D_A:B\to
P^{p+1}Z\oplus\Lambda^{p+q}W)}
{\operatorname{im}\bar d_A}.}
\tag{14}
$$

The map from right to left sends $[b]$ to $[J_sAb]$. Equations (9), (11), and (13) show it is an actual cycle killed by the cohomological power. Changing $b$ by $L^s\delta$ changes that cycle by the incoming boundary $A\delta$; changing it by $A\gamma$ changes nothing.

Surjectivity follows directly from (2). For injectivity, suppose $J_sAb=A\delta$. Then
$A(b-L^s\delta)=0$ in degree $p-1$.
By (1), $b-L^s\delta=A\gamma$. Hence $[b]$ belongs to the incoming image (10). This proves (14) with every boundary retained.

Equivalently, let

$$
H_C^{p-1}=\ker F_A/\operatorname{im}\bar d_A.
$$

The quadratic operator defines an actual obstruction on this quotient. Then (14) is its kernel. Ambient Lefschetz injectivity does not say that this obstruction vanishes, nor that the quotient itself is zero.

A sufficient stronger statement would be the exactness

$$
\ker F_A=\operatorname{im}\bar d_A,
\tag{15}
$$

but cohomological injection in (14) requires only that $D_A$ be injective on the remaining quotient. These are different assertions.

## A uniform obstruction to raw-preimage injection

For every $p\ge q+1$, the map $F_A$ is generically noninjective on its full source $B$, for the unavoidable boundary reason in (10).

Here is a uniform witness that the incoming image is not identically zero. Choose an isotropic symplectic basis $e_1,\ldots,e_m$, put

$$
\gamma=e_{q+1}\cdots e_{p-1}
\in\Lambda^{p-q-1}Z,
\qquad
A_0=e_1\cdots e_q,\qquad A_1=0.
$$

An empty product is $1$. Then

$$
A\gamma=e_1\cdots e_{p-1}
$$

is a nonzero primitive $(p-1)$-form. It cannot lie in $L^s\Lambda^{p-q}W$, because it has nonzero Lefschetz exponent-zero component. Thus $[A\gamma]\ne0$ in $B$ at this symbolic choice. Nonvanishing is open in $A$, so generically

$$
\boxed{0\ne\operatorname{im}\bar d_A\subseteq\ker F_A.}
\tag{16}
$$

These vectors give $\alpha=J_sA(A\gamma)=0$, so they are not counterexamples to cohomological injection.

In the special [central even injection](central-even-injection.md), the preimage degree is below $q$, leaving no such incoming $A$-boundary. In the present range the raw analogue of that stronger preimage theorem is false by (16). An incidence argument must remove the moving image (10), rather than count every nonzero vector of $B$ as a bad cohomology class.

## Lower quotient exactness and the honest incidence space

The lower gap also gives a useful exactness range for the quotient complex:

$$
\boxed{H_C^r=0\qquad(r\le p-q-1).}
\tag{17}
$$

Indeed, if $Ab=L^s\alpha$ in degree $r+q$, then $\alpha$ has degree $r+1$. Applying $A$ gives $L^sA\alpha=0$. Here $\deg A\alpha=r+q+1\le p$, where $L^s$ is injective, so $A\alpha=0$. The lower gap gives $\alpha=A\delta$, and then $b-L^s\delta$ is an $A$-cycle below $p$, hence equals $A\gamma$. This is exactness of $C$ with its actual incoming maps.

In particular the rank of (10) is fixed on the lower-gap open set. If
$c_r=\dim C^r$, it is

$$
\operatorname{rank}\bar d_A
=\sum_{j\ge0}(-1)^j c_{p-q-1-jq},
\qquad
c_r=\binom{2p+q}{r}-\binom{2p+q}{r-2s}
\quad(r\le p-q-1),
\tag{18}
$$

with negative-degree terms zero. This rank formula records lower exactness; it is not an incidence rank certificate for (14).

Let $\mathcal U$ be the nonempty generic coefficient open set on which (1) holds. The incoming images form a subbundle
$\mathcal I_A=\operatorname{im}\bar d_A\subset B$ on this set. The genuine bad incidence is

$$
\boxed{
\mathfrak X=
\left\{(A,[b])\in
\mathbb P_{\mathcal U}(B/\mathcal I):
F_A[b]=0,\ D_A[b]=0
\right\}.}
\tag{19}
$$

The equations descend to the quotient because both maps kill $\mathcal I_A$. The projection of (19) to $\mathcal U$ is closed, as a closed subset of a relative projective bundle. By (14), generic injection holds precisely when that projection is a proper subset. A dimension bound
$\dim\mathfrak X<\dim\mathcal U$
would suffice, but none is proved here.

The incidence with only $F_A b=0$ on $\mathbb P(B)$ is not this space: it contains the unavoidable moving boundary component (16), and it omits the actual cycle equation (13).

## Remaining task

The exact fixed-space model is the complex

$$
C^{p-q-1}
\xrightarrow{\ \bar d_A\ } B
\xrightarrow{\ (F_A,D_A)\ }
P^{p+1}Z\oplus\Lambda^{p+q}W,
$$

with $F_A$ and $D_A$ given by (9) and (11). Its middle quotient is exactly the requested cohomological kernel under the established lower gap.

A proof must show that this middle quotient vanishes generically, or exhibit a genuine nonboundary class in it. Neither ambient hard Lefschetz, raw quotient-map injectivity, nor the special-dimension incidence theorem decides that assertion. The bottom $\beta^s$ injection and the all-dimension RC problem remain unresolved by this note.
