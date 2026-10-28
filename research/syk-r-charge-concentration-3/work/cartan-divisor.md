# Polynomial Cartan constraint for the rectangle operator

Date: 2026-10-28. Status: proved by the arguments below; independent review remains pending. The actual fixed rectangle operator injects every lower-rectangle invariant sector. More generally, a repeated-root argument injects the entire highest-weight space of a lower rectangle whenever the explicit inequality (17) holds. These statements control nonzero highest weights in the original source, but do not prove full rectangle injectivity or RC.

The second part gives a linear polynomial frame for the fixed apolar row kernel. It shows why absence of poles along the middle catalecticant determinant is insufficient by itself: the remaining requirement is symmetric descent through multiplication of binary forms.

## A general actual covariant family

Fix $n\ge2$ and $0\le s\le n$. Set

$$
V_{n,s}=\mathbb C[X_1,\ldots,X_{n+1}]^{S_{n+1}}_{\deg_{X_i}\le s},
\quad M=2n-s,
\quad W_{n,s}=\mathbb C[Y_1,\ldots,Y_n]^{S_n}_{\deg_{Y_i}\le s+2}.
$$

Retain the actual moments

$$
\mu_j(Y)=\frac{e_j(Y\sqcup Y)}{\binom{2n}{j}},\qquad 0\le j\le2n,
$$

and define

$$
\Psi_{n,s}^{(k)}P=\sum_{r=0}^{s}\mu_{r+k}(Y)[x^r]P(Y,x),
\qquad 0\le k\le M.
\tag{1}
$$

The fixed component $\Psi_{n,s}^{(0)}$ is the restriction of the original $\Psi_p$, $p=n+1$, to $V_{n,s}$. This is an actual source restriction, not a deformation of the moment coefficients.

Write

$$
\mathsf e_X=\sum_i\partial_{X_i},\qquad
\mathsf f_{X,s}=\sum_i(X_i^2\partial_{X_i}-sX_i),
$$

$$
\mathsf e_Y=\sum_i\partial_{Y_i},\qquad
\mathsf f_{Y,s+2}=\sum_i(Y_i^2\partial_{Y_i}-(s+2)Y_i).
$$

The exact identities are

$$
\mathsf e_Y\Psi_{n,s}^{(k)}-\Psi_{n,s}^{(k)}\mathsf e_X
=k\Psi_{n,s}^{(k-1)},
$$

$$
\mathsf f_{Y,s+2}\Psi_{n,s}^{(k)}-\Psi_{n,s}^{(k)}\mathsf f_{X,s}
=-(M-k)\Psi_{n,s}^{(k+1)}.
\tag{2}
$$

To verify the second formula, use

$$
\sum_iY_i^2\partial_{Y_i}\mu_j
=2e_1(Y)\mu_j-(2n-j)\mu_{j+1}.
$$

For $P(Y,x)=\sum_r c_r(Y)x^r$, the $e_1(Y)$ terms cancel. The coefficient of $c_r\mu_{r+k+1}$ is

$$
-(2n-r-k)-(r-s)=-(2n-s-k).
$$

The first formula follows in the same way from $\mathsf e_Y\mu_j=j\mu_{j-1}$. The source and auxiliary degree bounds remove the endpoint terms. Consequently (1) is the specific equivariant map

$$
\Phi_{n,s}:\operatorname{Sym}^{n+1}(\operatorname{Sym}^{s}\mathbb C^2)
\otimes\operatorname{Sym}^{2n-s}\mathbb C^2
\longrightarrow\operatorname{Sym}^{n}(\operatorname{Sym}^{s+2}\mathbb C^2).
\tag{3}
$$

The [middle apolar theorem](dirichlet-structure.md) implies

$$
\bigcap_{k=0}^{M}\ker\Psi_{n,s}^{(k)}=0.
\tag{4}
$$

Indeed, $M\ge n$ and $s\le n$. Pad the coefficient vector $(c_0,\ldots,c_s)$ with zeros through index $n$ and use the first $n+1$ outputs. They are the middle moment matrix $H_n(Y)$ times that padded vector. Its established generic invertibility proves (4).

## Lower rectangle invariant theorem

Let

$$
I_{n,s}=\ker\mathsf e_X\cap\ker\mathsf f_{X,s}\subset V_{n,s}.
$$

**Theorem.** For every $0\le s\le n$,

$$
\boxed{\Psi_p\big|_{I_{n,s}}\text{ is injective}.}
\tag{5}
$$

If $P\in I_{n,s}$ and $\Psi^{(0)}_{n,s}P=0$, the second identity in (2) gives successively $\Psi^{(k)}_{n,s}P=0$ for all $0\le k\le M$. The factors $M-k$ are nonzero until the last step. Equation (4) then gives $P=0$.

When $(n+1)s$ is even, the exact detected multiplicity is

$$
\dim I_{n,s}
=[t^{(n+1)s/2}](1-t)
\begin{bmatrix}n+s+1\\n+1\end{bmatrix}_t;
\tag{6}
$$

it is zero when $(n+1)s$ is odd. This is the usual difference of the weight-zero and weight-two dimensions in $V_{n,s}$. The Gaussian binomial enumerates the Schur rectangle $(s^{n+1})$.

In the original width-$n$ source, each such vector is highest of degree

$$
d_s=\frac{(n+1)s}{2}
$$

and highest weight

$$
L_s=(n+1)(n-s).
\tag{7}
$$

Thus $s<n$ supplies fixed Cartan detection at nonzero original highest weight. The cases $s=0$ and $s=n$ recover the constant sector and the already proved middle invariant sector respectively.

There is a rational differential left inverse on $I_{n,s}$. For $0\le k\le M$,

$$
\Psi_{n,s}^{(k)}P
=(-1)^k\frac{(M-k)!}{M!}\,
\mathsf f_{Y,s+2}^{k}\Psi_pP.
\tag{8}
$$

Insert the outputs for $0\le k\le n$ into the established middle-matrix reconstruction, taking its first $s+1$ coefficient rows. This reconstructs $P$ on the generic apolar chart and hence as a polynomial identity.

## The exact polar syzygy

The preceding argument extends to a range of nonzero highest weights in $V_{n,s}$ itself. Let $P\in V_{n,s}$ be homogeneous of degree $d$, with

$$
\mathsf e_XP=0,\qquad \ell=(n+1)s-2d\ge0.
$$

Set

$$
P_z=\exp(z\mathsf f_{X,s})P,
\qquad R_z(x)=(1-zx)^M.
$$

The source string identity gives $\deg_zP_z\le\ell$. If $\Psi_pP=0$, equivariance (3) gives

$$
\Phi_{n,s}(P_z,R_z)
=\exp(z\mathsf f_{Y,s+2})\Psi_pP=0.
\tag{9}
$$

Write

$$
F(u,v)=\prod_{i=1}^{n}(u-Y_iv)
=\sum_{j=0}^{n}a_j u^{n-j}v^j,
\qquad F^2=\sum_{j=0}^{2n}b_j u^{2n-j}v^j.
$$

Then $\mu_j=(-1)^jb_j/\binom{2n}{j}$. Write

$$
P_z(Y,x)=\sum_{r=0}^{s}c_r(F,z)x^r.
$$

Each $c_r$ is polynomial in the monic coefficients of $F$ and in $z$, with $\deg_zc_r\le\ell$. Direct coefficient differentiation gives

$$
\sum_{k=0}^{M}(-z)^k\binom Mk\mu_{r+k}
=(-1)^r\frac{M!}{(2n)!}
\partial_u^{s-r}\partial_v^r(F^2)(1,z).
\tag{10}
$$

For the coefficient of $z^k$, both sides have the factor

$$
\frac{M!(r+k)!(2n-r-k)!}{(2n)!k!(M-k)!},b_{r+k},
$$

up to the displayed common sign. Therefore (9) is exactly

$$
\sum_{r=0}^{s}(-1)^rc_r(F,z)
\partial_u^{s-r}\partial_v^r(F^2)(1,z)=0.
\tag{11}
$$

After homogenizing $c_r$ to degree $\ell$, this is a degree-$\ell$ polynomial syzygy among the $s$th partial derivatives of the binary square. The actual source coefficients are retained; no generic coefficient vector is substituted for them.

## A root-count theorem for the polar syzygy

For fixed $F$, consider

$$
\mathcal A_{F,s,\ell}:
\bigoplus_{r=0}^{s}\mathbb C[u,v]_\ell
\longrightarrow\mathbb C[u,v]_{2n-s+\ell},
\qquad
(C_r)\longmapsto\sum_{r=0}^{s}C_r\partial_u^{s-r}\partial_v^r(F^2).
\tag{12}
$$

**Lemma.** Suppose $G=F^2$ has $k$ distinct finite roots, each of multiplicity at least $s\ge1$. If

$$
\ell+s<k,
\tag{13}
$$

then $\mathcal A_{F,s,\ell}$ is injective.

**Proof.** Put $D_0=2n$ and $g(z)=G(1,z)$. A relation in (12), evaluated at $(1,z)$, becomes

$$
\sum_{j=0}^{s}A_j(z)g^{(j)}(z)=0,
\qquad \deg A_j\le\ell+j.
\tag{14}
$$

For completeness,

$$
\partial_u^{s-r}\partial_v^rG(1,z)
=\sum_{j=r}^{s}(-1)^{j-r}
\binom{s-r}{j-r}
(D_0-j)_{\underline{s-j}}z^{j-r}g^{(j)}(z).
\tag{15}
$$

This gives the degree bound and a triangular transformation from $(C_r(1,z))$ to $(A_j)$. Its diagonal factors $(D_0-j)_{\underline{s-j}}$ are nonzero because $D_0\ge s$.

At a root $\alpha$ of multiplicity $m\ge s$, the unique lowest possible vanishing order in (14) is $m-s$, from $A_sg^{(s)}$. Hence $A_s(\alpha)=0$. There are $k$ distinct such roots, while $\deg A_s\le\ell+s<k$, so $A_s=0$. Repeat the argument for $A_{s-1}$ and then every lower index. All $A_j$ vanish, and triangularity of (15) gives every $C_r=0$. $\square$

Now put

$$
m=\left\lceil\frac s2\right\rceil,
\qquad k=\left\lfloor\frac nm\right\rfloor.
$$

Choose $k$ distinct finite roots, each of multiplicity $m$, and put any remaining degree into an additional factor. This gives one degree-$n$ form $F$ for which $F^2$ has the roots required by the lemma. Consequently the matrix in (12) has a nonzero maximal minor whenever $\ell+s<k$. Its entries are polynomial in $F$, so the same injectivity holds on a nonempty Zariski-open set of degree-$n$ forms. That open also meets the distinct-root locus.

This generic-open step is essential: the actual coefficients $c_r(F,z)$ might vanish at the chosen repeated-root form. Their one specialization is not used to conclude that they vanish identically.

**Theorem.** Let $1\le s\le n$, and let $H_{n,s,d}$ be the entire homogeneous highest space of $V_{n,s}$ in degree $d$. Put $\ell=(n+1)s-2d\ge0$. If

$$
\boxed{
\ell+s<
\left\lfloor\frac{n}{\lceil s/2\rceil}\right\rfloor,
}
\tag{17}
$$

then $\Psi_p$ is injective on $H_{n,s,d}$.

Indeed, a killed $P$ supplies (11). On the nonempty coefficient open just proved, (12) forces every $c_r(F,z)=0$. Since these coefficients are polynomial in $F$ and $z$, they vanish identically. At $z=0$ this gives $P=0$.

The exact certified highest multiplicity is

$$
\dim H_{n,s,d}
=[t^d](1-t)\begin{bmatrix}n+s+1\\n+1\end{bmatrix}_t.
\tag{18}
$$

The range (17) may be empty. No asymptotic or positivity claim is substituted for the literal inequality. The invariant theorem (5) remains stronger at $\ell=0$ whenever (17) fails.

## Safe source combination

Every detected $H_{n,s,d}$ lies in the original width-$n$ highest space in degree $d$. Its original highest weight is $D-2d$, where $D=n(n+1)$. The established translation covariance therefore injects its full original source strings, of length $D-2d+1$.

At a fixed degree $d$, the spaces $H_{n,s,d}$ are nested as $s$ increases, since the translation operator is unchanged. Select the largest certified one, or an already established larger detected space. Do not add their dimensions. Across distinct highest degrees, their source strings can be combined by the usual nilpotent highest-vector argument. In particular, the dimensions in (6) may be added once when their highest degrees are absent from the existing selected multiplicity profile.

A simple complete consequence is injection of the whole width-two rectangle $V_{n,2}$ for every $n\ge2$. The inherited fixed-map theorem injects every original source degree at most $n$. Any nonzero kernel in $V_{n,2}$ would contain a homogeneous translation-highest vector, whose degree is at most $n+1$. The only remaining degree $n+1$ is invariant for the width-two action and is excluded by (5). This uses the inherited low-degree injection without repeating its proof.

## A linear frame without the catalecticant divisor

The following calculation concerns the fixed apolar row and clarifies what a stronger divisibility proof must retain. Work initially with arbitrary coefficients

$$
A(t)=\sum_{i=0}^{n}a_it^i,
\qquad A(t)^2=\sum_{r=0}^{2n}b_rt^r,
\qquad
\mathcal L_F(x^r)=\frac{(-1)^rb_r}{\binom{2n}{r}}.
$$

For $1\le j\le n$, define

$$
\boxed{
K_j(F,x)=\sum_{r=0}^{j}(3r-2j)(-1)^r
\binom{2n}{r}a_{j-r}x^r.}
\tag{19}
$$

Then

$$
\mathcal L_F K_j=0,
\qquad
[x^j]K_j=j(-1)^j\binom{2n}{j}a_0.
\tag{20}
$$

The first identity is the coefficient of $t^{j-1}$ in

$$
A(A^2)'-2A'A^2=0:
\qquad
\sum_{r=0}^{j}(3r-2j)a_{j-r}b_r=0.
$$

Therefore $(K_1,\ldots,K_n)$ is a free basis of the fixed row kernel over

$$
\mathbb C[a_0,\ldots,a_n,a_0^{-1}].
\tag{21}
$$

To prove spanning, eliminate the highest $x$ coefficient successively using the invertible leading coefficients in (20). The remainder is constant, and its moment is its value times $a_0^2$, so it vanishes. The different leading degrees prove independence.

On the monic chart $a_0=1$, the first normalized basis elements are

$$
Q_1=x+\frac{a_1}{n},\qquad
Q_2=x^2+\frac{a_1x}{2n-1}-\frac{2a_2}{n(2n-1)}.
\tag{22}
$$

Thus these kernel vectors, and their arbitrary polynomial combinations over the coefficient ring, have no poles along $\det H_n$. In particular, $Q_1=x-n^{-1}\sum_iY_i$ is translation invariant and satisfies the separate-degree bound, but is not symmetric in all $n+1$ variables. It is not an actual rectangle kernel vector.

The divisor condition alone therefore cannot supply fixed-map injectivity. It must be combined with the actual descent condition below, or with the Cartan constraint as in (11).

## Exact symmetric descent

Write a monic degree-$n$ form affinely as

$$
F(t)=\sum_{j=0}^{n}a_jt^{n-j},\qquad a_0=1,
$$

and put

$$
G(t)=(t-x)F(t)=\sum_{j=0}^{n+1}g_jt^{n+1-j},
\qquad g_j=a_j-xa_{j-1},
\tag{23}
$$

with $a_{-1}=a_{n+1}=0$. A polynomial $P(Y,x)$ belongs to $V_n$ exactly when

$$
P(Y,x)=Q(g_1,\ldots,g_{n+1})
\tag{24}
$$

for a polynomial $Q$ of ordinary coefficient degree at most $n$. Indeed, products of at most $n$ elementary generators have separate root degree at most $n$, are independent, and their number equals $\dim V_n=\binom{2n+1}{n+1}$.

Equivalently, use

$$
a_j=\sum_{k=0}^{j}g_{j-k}x^k,
\qquad
G(x)=0.
\tag{25}
$$

The coefficient ring of the root incidence is

$$
\mathbb C[a_1,\ldots,a_n,x]
\simeq
\mathbb C[g_1,\ldots,g_{n+1},x]/(G(x)),
$$

free over $\mathbb C[g_1,\ldots,g_{n+1}]$ with basis $1,x,\ldots,x^n$. Substitute (25) into the unique frame expansion from (21), then reduce modulo the monic polynomial $G(x)$. Symmetric descent is exactly the vanishing of its coefficients of $x,\ldots,x^n$; the surviving constant coefficient must also have degree at most $n$ in the $g_j$.

This is an exact polynomial criterion with the actual source retained. Solving the fixed row over the fraction field, or cancelling a middle-catalecticant denominator, does not impose these conditions automatically.

## Remaining boundary

The new fixed-map results are (5) and (17), together with their exact multiplicities and safe original-source string propagation. The first controls regular lower-width invariant sectors at nonzero original highest weight; the second controls complete lower-rectangle highest spaces through a literal polynomial syzygy vanishing theorem. Full width-$n$ injectivity still requires the other Cartan channels. The frame (19) isolates why a pole-only argument cannot supply that conclusion, while (23)–(25) retain the unresolved symmetric descent system.

No finite parameter enumeration, numerical exterior rank certificate, or external theorem is used in these new arguments.
