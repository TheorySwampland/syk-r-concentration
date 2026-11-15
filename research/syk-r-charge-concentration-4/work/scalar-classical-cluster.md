# Exact quadratic cluster spectrum and the missing scalar gap estimate

Date: 2026-11-15. Status: the comparison-pencil determinant, parity factorization, and cluster bounds below have complete derivations, pending independent review. They identify a precise possible large-spin route and its unresolved hypothesis. No identification of this pencil with the actual finite-$h$ matched compound, and no uniform matched-spin gap, is asserted.

The [entry](../ENTRY.md) was read in full. The full scalar compound and its actual Gaussian normal are retained in [the scalar Gaussian model](scalar-gaussian-normal.md). The comparison below is a scalar quadratic multiplication pencil on the same apolar body; it is not a replacement for the correlated auxiliary matrix. No finite physical parameter enumeration or numerical rank is used.

## An exact scalar quadratic pencil

Fix $s\ge1$, put $d=s-1$, and take the scalar body $A_s=\mathbb C[x,y,z]/\operatorname{Ann}((x^2+y^2+z^2)^s)$. Define

$$
q_u=u z^2-(4-u)x^2,
\qquad
L_u:S_d\longrightarrow(A_s)_{d+2},\quad f\longmapsto q_uf.
\tag{1}
$$

The actual degree-$(d+2)$ relation is the full harmonic space $\mathcal H_{d+2}$. The Laplacian induces an isomorphism $S_{d+2}/\mathcal H_{d+2}\to S_d$. Consequently the rank and determinant roots of (1) are exactly those of

$$
\mathscr L_u=\Delta\circ m_{q_u}:S_d\longrightarrow S_d.
\tag{2}
$$

The same roots occur in the Gaussian Frobenius matrix of $L_u$: its change of target pairing is a fixed invertible matrix, independent of $u$.

Expand a homogeneous source as $\sum_{r=0}^d y^{d-r}f_r(x,z)$, $f_r\in\mathbb C[x,z]_r$. The $\partial_y^2$ term only raises the binary degree by two. Thus (2) is triangular in $r$, with diagonal blocks

$$
\mathscr B_{r,u}=\Delta_{x,z}\circ m_{q_u}:
\mathbb C[x,z]_r\longrightarrow\mathbb C[x,z]_r.
\tag{3}
$$

For $n=r+2$, this block has the exact determinant

$$
\boxed{\det\mathscr B_{r,u}
=4^{r+1}((r+1)!)^2
U_{r+1}\!\left(\frac{u-2}{2}\right),}
\tag{4}
$$

where $U_m$ is the Chebyshev polynomial specified by $U_m(\cos\theta)=\sin((m+1)\theta)/\sin\theta$.

To prove (4), take

$$
u_{n,k}=2+2\cos\frac{k\pi}{n}
=4\cos^2\frac{k\pi}{2n},
\qquad1\le k<n.
\tag{5}
$$

The two real lines of $q_{u_{n,k}}=0$ have angles $\theta=k\pi/(2n)$ and $\pi-\theta$. If $k$ is odd, both lines divide the harmonic polynomial $\operatorname{Re}(x+iz)^n$; if $k$ is even, they divide $\operatorname{Im}(x+iz)^n$. Dividing by $q_{u_{n,k}}$ therefore gives a nonzero kernel vector in (3). These are $r+1$ distinct roots.

The leading coefficient of (3) is $\Delta_{x,z}\circ m_{x^2+z^2}$. On the complex binary basis $(x+iz)^a(x-iz)^{r-a}$ it has eigenvalue $4(a+1)(r-a+1)$. Its determinant is $4^{r+1}((r+1)!)^2\ne0$. The determinant has degree exactly $r+1$; the roots (5) and this leading coefficient prove (4).

It follows that the complete comparison spectrum is

$$
\boxed{\det\mathscr L_u
=\left[\prod_{r=0}^{s-1}4^{r+1}((r+1)!)^2\right]
\prod_{n=2}^{s+1}U_{n-1}\!\left(\frac{u-2}{2}\right).}
\tag{6}
$$

The multiplicities in (6) are genuine multiplicities of this scalar quadratic pencil. They are not finite-$h$ matched-kernel multiplicities.

## Exact parity and repeated cluster

The involution $z\mapsto-z$ preserves (2) and its triangular decomposition. Write $\varepsilon=0$ for its even subspace and $\varepsilon=1$ for its odd subspace. The explicit kernel polynomial used above has $z$ parity even for odd $k$ and odd for even $k$. Hence the determinant on parity $\varepsilon$, up to its fixed nonzero leading coefficient, is

$$
\boxed{\prod_{n=2}^{s+1}
\prod_{\substack{1\le k<n\\k\equiv\varepsilon+1\;({\rm mod}\,2)}}
(u-u_{n,k}).}
\tag{7}
$$

The degree equals the parity-space dimension in every binary block, so (7) omits no roots or multiplicities.

More explicitly, reduce the angle $k/n=a/b$, with $0<a<b$ and $\gcd(a,b)=1$, and set $M=\lfloor(s+1)/b\rfloor$. Its multiplicity in parity $\varepsilon$ is

$$
\boxed{\#\{1\le m\le M:ma\equiv\varepsilon+1\pmod2\}.}
\tag{8}
$$

For even $a$, all $M$ copies lie in the odd parity sector. For odd $a$, the even sector receives the odd $m$, and the odd sector receives the even $m$.

In particular, the cluster $u=2$ occurs in the even sector at $n=2,6,10,\ldots$, and in the odd sector at $n=4,8,12,\ldots$. Repetition within one parity therefore begins by $s=5$. Removing exchange parity does not make all the classical roots simple. Likewise the cluster $u=1$ has repeated odd-parity copies once $n=3,6$ are both present.

## Uniform separation between distinct clusters

Put $S=s+1$. Every root in (5) lies in

$$
\boxed{\frac4{S^2}\le u\le4-\frac4{S^2}.}
\tag{9}
$$

Indeed the extreme angles are $\pi/S$ and $\pi-\pi/S$, and $\sin(\pi/(2S))\ge1/S$. Two distinct reduced angles with denominators at most $S$ differ by at least $1/S^2$. The cosine difference formula therefore gives

$$
\begin{aligned}
|u-u'|
&=4\sin\!\left(\frac{\pi(\alpha+\alpha')}2\right)
\sin\!\left(\frac{\pi|\alpha-\alpha'|}2\right)\\
&\ge\boxed{\frac8{S^3}},
\qquad
|\sqrt u-\sqrt{u'}|\ge\boxed{\frac2{S^3}}.
\end{aligned}
\tag{10}
$$

Here the first sine is at least $2/S$ and the second is at least $|\alpha-\alpha'|$. Thus distinct classical clusters separate quantitatively. Equation (10) says nothing about different finite-$h$ branches inside the same repeated cluster.

## A precise sufficient quantum localization statement

The following is a conditional criterion, not a proved property of the matched compound. Suppose that, at a fixed scalar depth $s$, every actual matched kernel spin $T$ satisfies

$$
\left|T(T+1)-u\,h(h+1)\right|\le C_s
\tag{11}
$$

for one of the roots (5), with a constant $C_s\ge1$ independent of $h$. Set $H=h(h+1)$. If

$$
\boxed{\frac{4H}{S^2}>C_s^2,\qquad
\frac{8H}{S^3}>4\sqrt{4H+C_s}+6+2C_s,}
\tag{12}
$$

then distinct actual integer kernel spins have distance greater than two.

For the same cluster, (9), (11), and the first inequality in (12) force every occurring spin to be greater than $C_s-1$. Two distinct integer spins then have Casimir difference greater than $2C_s$, contradicting (11). Thus at most one integer spin occurs in each cluster, including a repeated classical cluster. For different clusters, a spin difference at most two gives Casimir difference at most $4\sqrt{4H+C_s}+6$. Adding the two errors $C_s$ contradicts (10) and the second inequality in (12). This proves the conditional criterion.

An error estimate merely of order $H^{1/2}$ would not give this conclusion. For example, the abstract polynomial

$$
(t-H)^2-2(t-H)-4H
\tag{13}
$$

has, at $H=h(h+1)$, the two roots $t=h(h-1)$ and $t=(h+1)(h+2)$. Its leading scaled polynomial is $(t/H-1)^2$, but its integer spins are $h-1$ and $h+1$, with gap exactly two for every $h$. This is a comparison polynomial only, not an actual scalar-compound determinant or an RC counterexample. It shows the specific logical defect in deriving a gap from a repeated leading cluster alone.

## Missing actual bridge

The scalar Gaussian normal and crossed-image equations remain the authoritative finite-$h$ maps. The pencil (1) is a proposed classical comparison because its two distinguished axes represent the sum and difference directions of two large auxiliary spins. Neither that interpretation nor agreement with leading terms of an already known symbolic spectrum proves (11).

A sufficient new mechanism would be an exact Hermitian compression for the actual matched spectrum, with leading operator equal to the comparison blocks and a correction bounded uniformly in $h$ at fixed $s$. The positive magnetic triangle $m_A,m_B\ge1$, $m_A+m_B\le s+1$ has the same path lengths and parity counts as (6)–(7), but it has not been identified with the actual corrected scalar kernel. The naive direct sum of its Casimir chains does not reproduce the retained [scalar-depth-three spectrum](scalar-depth-three-spectrum.md): its antisymmetric chain eigenvalues are $H+6$ and $2H+6$, whereas that actual even-spin spectrum has $H$ and $2H+2$. These are entire symbolic families, and their constant differences show why the lower-order terms cannot be omitted.

The completed result here is the exact comparison factorization and the resulting precise gap hypothesis. Uniform matched-spin separation, the complete joint normal, and generic all-depth scalar injection remain unresolved.
