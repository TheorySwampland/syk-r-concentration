# Four variable quadratic extension

Date: 2026-10-23. Author: Lacia research team.

Status: an exact first-wall reduction and an obstruction for multipliers lying in the ideal of one small plane, awaiting independent review. No unrestricted witness or new RC vanishing is proved.

The degree-two extension has a genuine secondary column map and a separate primary row map. All six multipliers and every division primitive below come from the same exterior coefficient. The [unit entry](../ENTRY.md) governs the work; no finite exterior instance, enumeration, or numerical rank calculation is used.

## Coefficient and primary map

Let $q\ge5$ be odd, let $\dim W=m=3q-1$, and let $U=\langle u_1,u_2,u_3,u_4\rangle$. Choose $\beta\in\Lambda^qW$ with

$$
H_\beta^r=0\qquad(r\le q-1).
$$

In these degrees there are no incoming boundaries, so multiplication by $\beta$ is injective on $\Lambda^rW$ for $0\le r\le q-1$. Write $H=H_\beta$, and choose six actual odd forms $B_{ij}\in\Lambda^{q-2}W$. Put

$$
\Delta=\sum_{i<j}u_i u_j B_{ij},
\qquad C=\beta+\Delta.
\tag{1}
$$

Each $B_{ij}$ anticommutes with multiplication by $\beta$ and therefore induces a map on $H$. Define

$$
\begin{aligned}
\Phi_B &:H^{q+1}\longrightarrow\Lambda^2U\otimes H^{2q-1},
&[a]&\longmapsto\sum_{i<j}u_i u_j[B_{ij}a],\\
\Psi_B &:U\otimes H^q\longrightarrow\Lambda^3U\otimes H^{2q-2},
&\sum_i u_i[h_i]&\longmapsto\left[\Delta\sum_i u_i h_i\right].
\end{aligned}
\tag{2}
$$

The second expression uses the usual exterior signs, including those from moving an odd $B_{ij}$ past a vector of $U$. Overall sign changes do not affect its kernel. The target brackets mean coefficientwise $\beta$-cohomology.

## Secondary column map

For $[a]\in\ker\Phi_B$, choose a cycle representative $a\in\Lambda^{q+1}W$. There are unique $b_{ij}\in\Lambda^{q-1}W$ such that

$$
\beta b_{ij}=B_{ij}a.
\tag{3}
$$

Uniqueness uses the lower gap. Define the actual form

$$
\begin{aligned}
S_B(a)={}&B_{12}b_{34}+B_{34}b_{12}
-B_{13}b_{24}-B_{24}b_{13}\\
&+B_{14}b_{23}+B_{23}b_{14}
\in\Lambda^{2q-3}W.
\end{aligned}
\tag{4}
$$

It is a $\beta$-cycle. Indeed, applying $\beta$ to each complementary pair gives the negative of $(B_{ij}B_{kl}+B_{kl}B_{ij})a$, which is zero because both multipliers are odd. This cancellation does not set (4) itself to zero.

Changing $a$ to $a+\beta v$, $v\in W$, changes $b_{ij}$ to $b_{ij}-B_{ij}v$. Every change in (4) cancels in the same way. Thus

$$
\Sigma_B:\ker\Phi_B\longrightarrow H^{2q-3},
\qquad [a]\longmapsto[S_B(a)]
\tag{5}
$$

is a well-defined linear map. Its dependence on the six $B_{ij}$ is quadratic after a fixed choice of division for $\beta$; its two occurrences of each multiplier are not independent coefficients.

**Proposition.** The wall cohomology of (1) is naturally identified by its leading $U$-degree components with

$$
\boxed{\quad
H_C^{q+1}\cong
\ker\Psi_B\ \oplus\ \ker\bigl(\Sigma_B:\ker\Phi_B\to H^{2q-3}\bigr).
\quad}
\tag{6}
$$

To prove this directly, multiplication by $C$ preserves parity of $U$-degree. An even-parity degree-$(q+1)$ element has components in $U$-degrees zero, two, and four. Its cycle equations are exactly

$$
\beta a=0,
\qquad \beta b_{ij}=B_{ij}a,
\qquad \beta e=S_B(a),
\tag{7}
$$

and its representative is

$$
a-\sum_{i<j}u_i u_jb_{ij}+u_1u_2u_3u_4e.
$$

Here $e\in\Lambda^{q-3}W$, so it too is unique when it exists. The degree-one boundaries change $a$ by $\beta W$, exactly as in (5). An odd-parity element has only $U$-degrees one and three. Its leading tuple is a $\beta$-cycle, and its next equation is precisely that $\Psi_B$ vanish in cohomology. The degree-three primitives have degree $q-2$ and are unique. Its boundaries change each leading $h_i$ by a scalar multiple of $\beta$. There are no remaining source components. This proves (6), with every principal boundary retained.

An optional term $u_1u_2u_3u_4E$, $E\in\Lambda^{q-4}W$, leaves the row map unchanged and replaces (5) by $[a]\mapsto[S_B(a)-Ea]$. A degree-three term can couple the two leading sectors and is not included in (6).

## Common odd multiplier

Let $\Omega\in\Lambda^2U$ be symplectic and specialize $\Delta=\Omega B$ for one odd $B\in\Lambda^{q-2}W$. In a symplectic basis, $\Omega=u_1u_2+u_3u_4$. The primary row map is the tensor product of the isomorphism $\Omega\wedge-:U\to\Lambda^3U$ with

$$
B:H^q\longrightarrow H^{2q-2}.
$$

For a primary-null column, both nonzero primitives equal the unique $b$ solving $Ba=\beta b$, and $S_B(a)=2Bb$. Consequently column survival is exactly the existence of the actual length-three chain

$$
\beta a=0,
\qquad Ba=\beta b,
\qquad Bb=\beta c,
\tag{8}
$$

with degrees $q+1,q-1,q-3$ for $a,b,c$. Its cycle representative is $a-\Omega b+\Omega^2c$. This is the weighted complex with differential $\beta+tB$ on $\mathbb C[t]/(t^3)$, $\deg t=2$, on the scalar Lefschetz string of $\Lambda U$. The four strings starting in $U$ give the row map above. No regularity or exactness for this odd pair is inferred from the presentation.

## Common plane obstruction

**Theorem.** Suppose there is a $k$-plane $L\subset W$, with $k=1$ or $2$, such that all six multipliers lie in its exterior ideal:

$$
B_{ij}\bmod L=0.
\tag{9}
$$

Put $R=W/L$, $\gamma=\beta\bmod L$, and

$$
D_k=\binom{3q-1-k}{q+1-k}-\binom{3q-1-k}{q-2}.
\tag{10}
$$

Then, without any lower-gap assumption on $\gamma$,

$$
\boxed{\qquad
\dim H_C^{q+1}\ge
\begin{cases}
D_1-1>0,&k=1,\\
D_2>0,&k=2.
\end{cases}
\qquad}
\tag{11}
$$

For the proof, fix a nonzero volume $\ell\in\Lambda^kL$ and a complement representing $R$. The condition (9) is equivalent to $\ell B_{ij}=0$. Every $h\in\operatorname{Ann}(\gamma)^{q+1-k}$ gives a literal $C$-cycle $\ell h$: the $\beta$-term vanishes by the quotient cycle equation, and every other term contains $\ell B_{ij}=0$. The injection $h\mapsto\ell h$ produces a cycle space of dimension at least $D_k$, since multiplication by $\gamma$ has target dimension $\binom{3q-1-k}{q-2}$.

Its intersection with the boundary space is small for an actual principal reason. If $\ell h=C(w+u)$, with $w\in W$ and $u\in U$, the $U$-degree-one component is $\beta u$, hence $u=0$. The $U$-degree-zero equation is $\ell h=\beta w$. For every $x\in L$, multiplication by $x$ gives $\beta(xw)=0$. Injectivity of $\beta$ on $\Lambda^2W$ gives $xw=0$. If $k\ge2$, this forces $w=0$, so the entire cycle space injects into cohomology. If $k=1$, it forces $w\in L$, and its boundary intersection is exactly the one-dimensional space $\beta L$: this space is contained because $\gamma^2=0$ and $CL=\beta L$. This proves (11).

The two cycle-space bounds simplify to

$$
D_1=\frac{3q-1}{4q-2}\binom{3q-2}{q},
\qquad
D_2=\frac q{2q-1}\binom{3q-3}{q-1}.
\tag{12}
$$

They give the strict inequalities in (11) immediately for $q\ge5$. In particular $D_1>\tfrac12\binom{3q-2}{q}>1$.

Thus the common-multiplier family $\beta+\Omega B$ cannot work when $B$ has a linear factor, including $B=x\omega^{(q-3)/2}$. More strongly, it cannot work for $B=xP+yQ$, even if this odd form has no linear factor. The same conclusion applies to six different multipliers all lying in the ideal $(x,y)$. The proof permits additional terms of $U$-degree three or four when every added coefficient lies in the same ideal; it makes no assertion for additional terms outside that ideal.

For a common line $L=\mathbb Cx$, the secondary map explains one manifestation of this obstruction. If $\gamma$ is injective on $\Lambda^{q-1}R$, restricting (3) modulo $x$ forces every $b_{ij}$ to contain $x$. Then every product in (4) vanishes literally, so the secondary map is zero on its whole domain. If instead $0\ne z\in\operatorname{Ann}(\gamma)^{q-1}$, the form $xz$ gives a nonzero class in $H_\beta^q$ killed by all $B_{ij}$: it cannot be a scalar multiple of $\beta$, since the lower gap forces $\gamma\ne0$. Thus the row map has nonzero kernel in this alternative. The direct cycle count (11) covers both alternatives and all six actual coefficients simultaneously.

## Three plane parity obstruction

The same cycle construction also excludes a uniform ansatz in which all multipliers lie in the ideal of one three-plane $L$. Here $\dim R=3q-4$ and the relevant quotient source has degree $p=q-2$, so the multiplication map is square under top-wedge duality. Its bilinear form is

$$
(h,h')\longmapsto\operatorname{top}(\gamma hh'),
\qquad h,h'\in\Lambda^{q-2}R.
\tag{13}
$$

Since $q-2$ is odd, (13) is alternating. If $\binom{3q-4}{q-2}$ is odd, its kernel is nonzero. Multiplication by a volume of $L$ gives a nonzero wall class; the boundary argument above is injective for every $k\ge2$.

In particular the parity condition holds for the infinite family

$$
q=2^t+1,\qquad t\ge2.
\tag{14}
$$

Indeed, then $q-2=2^t-1$ and $3q-4=2^{t+1}+2^t-1$. Modulo two,

$$
(1+z)^{3q-4}=(1+z^{2^{t+1}})(1+z)^{2^t-1},
$$

whose coefficient of $z^{q-2}$ is one. This is a symbolic parity argument, not a finite-instance calculation. It excludes a construction with one common three-plane ideal over the full odd-$q$ range, without excluding every individual odd $q$.

## Remaining target

The [odd-multiplier row theorem](odd-multiplier-row-injection.md) supplies injectivity of $\Psi_B$ on a nonempty full joint parameter open. Its line-factored specialization witnesses only this row condition and is consistent with the column obstruction above. Thus the remaining condition for (6) is exclusion of the primary-null columns whose secondary class also vanishes.

Column vanishing is itself open on the lower-gap parameter space: it is the vanishing of cohomology in a fixed finite complex formed by the even $U$-degree sectors, with the degree-one boundary dimension fixed. Since that joint parameter space is irreducible, any actual witness for column vanishing would have a nonempty intersection of its column open with the row theorem's open. The two conditions need not be witnessed at the same initial special coefficient.

Six unrestricted odd multipliers are not excluded by the common-plane theorem. For the one-multiplier specialization, having no linear factor is insufficient: a viable $B$ must also avoid every decomposable quadratic annihilator, and the three-plane restriction above applies at the stated odd degrees. No witness for the remaining column condition is obtained here. The obstruction does not imply that unrestricted odd multipliers behave as free induced maps.
