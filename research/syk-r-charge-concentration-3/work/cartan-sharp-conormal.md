# The sharp Cartan conormal

Date: 2026-10-28. Status: every codimension-$p$ component of a fixed nonzero invisible source's Cartan zero locus is proved to be one critical linear zero-fiber. The component on which all cycle gradients vanish is excluded. The remaining nonstationary linear-fiber Cartan identity is not excluded here.

The unit [entry](../ENTRY.md) was reread in full. The proof uses the completed [Cartan codimension theorem](global-section-cartan-codimension.md), [actual carrier multiplier](global-section-carrier-gauge.md), and [projected evaluation floor](zero-free-rank.md) as inputs. It neither reviews those proofs nor uses a finite exterior matrix.

## Fixed source and the equality question

Put $p=2s\ge4$ and retain the actual omitted space

$$
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1},
\qquad E=\Lambda W,\quad \dim W=3p+2.
$$

Fix a nonzero source $k\in Z_{\mathrm{inv}}$ on the common actual coefficient open. Its quadratic Cartan potential and cycle are

$$
\mathcal P_k(\tau)
=\left[\sum_g\tau_gT_{k,g}(v\tau)\right],
\qquad
Q_{k,v}(\tau)
=F_{v\tau}T_k(v\tau)\in\overline T.
\tag{1}
$$

The same actual base and transport are used for every $v,\tau$. Each $Q_{k,v}$ is homogeneous quadratic in $\tau$, polynomial homogeneous quadratic in $v$, and factors through the raw vector-wedge map

$$
\rho_v:\mathcal E\longrightarrow\bigoplus_gE_{a_g},
\qquad \tau\longmapsto(v\tau_g)_g,
\qquad a_g=(p,p+1,p+1,p+2).
\tag{2}
$$

The coefficient action in (1) then passes to its prescribed $D$ and actual-base quotients. Using the raw map (2) suffices for every contraction-kernel statement below.

The accepted fixed-cycle theorem says

$$
Q_{k,v}(\tau)=0\text{ for all }v,\tau\quad\Longrightarrow\quad k=0.
\tag{3}
$$

The accepted codimension theorem gives $\operatorname{codim}\{\mathcal P_k=0\}\ge p$. Let $X$ be an irreducible component with codimension exactly $p$, viewed with its reduced structure over an algebraic closure of the fixed coefficient field.

**Theorem.** There is one fixed $p$-plane $H\subset W^*$ such that

$$
\boxed{
X=\{\tau\in\mathcal E:\tau_a|_H=0\}.}
\tag{4}
$$

Moreover the cycle differential $dQ_{k,v}|_\tau$ is nonzero for generic $(\tau,v)\in X\times W$. No component for which every cycle gradient vanishes generically can occur.

## Equality in the contraction incidence

For a $p$-dimensional linear space $N\subset\mathcal E^*$, suppose

$$
N\cap\operatorname{ann}(\ker\rho_v)\ne0
\quad\text{for generic }v.
\tag{5}
$$

Then

$$
\boxed{N=\Lambda^{p-1}H}
\tag{6}
$$

in the critical omitted-dual slot, for a $p$-plane $H\subset W^*$.

To prove this, consider the incidence of $[\ell]\in\mathbb P(N)$ and vectors $v$ annihilating every exterior component of $\ell$. Every nonzero $\ell$ has joint contraction rank at least $p-1$. If that rank is at least $p$ on the generic projective stratum, the incidence over that stratum has dimension at most

$$
(p-1)+\dim W-p=\dim W-1.
$$

Any proper projective stratum has dimension at most $p-2$, so even its minimum possible contraction rank gives the same strict bound. Such an incidence cannot cover generic $v$.

Therefore the generic $\ell\in N$ has joint contraction rank exactly $p-1$. Its higher-degree components vanish, and its critical component is a decomposable $(p-1)$-form: after quotienting by its contraction kernel, it is a top form on a $(p-1)$-dimensional space. Closedness then makes every nonzero element of $N$ a decomposable critical form.

A linear space of decomposable $j$-forms, $j=p-1$, is of alpha or beta type. Indeed two independent supports meet in dimension $j-1$; a further support adjacent to both either contains that common $(j-1)$-plane or lies in their $(j+1)$-dimensional sum. If supports of both exclusive types occurred, their intersection would have dimension only $j-2$, contradicting decomposability of their sum.

An alpha space has one fixed $(p-2)$-plane contained in every support. Every vector annihilating one of its forms therefore annihilates that fixed plane. It cannot cover generic $v$. Thus $N$ is contained in a beta space $\Lambda^{p-1}H$ with $\dim H=p$. Both spaces have dimension $p$, proving (6).

For $v|_H\ne0$, this also gives the exact line

$$
\boxed{
N\cap\operatorname{ann}(\ker\rho_v)
=\mathbb C\,\iota_v\lambda,
\qquad 0\ne\lambda\in\Lambda^pH.}
\tag{7}
$$

## The nonstationary component has constant conormal

Suppose first that $dQ_{k,v}|_\tau$ is not identically zero on $X\times W$. Polynomial dependence on $v$ makes it nonzero for generic $(\tau,v)$. At a general smooth point $\tau\in X$, every scalar coordinate of that differential lies in

$$
N_\tau^*X\cap\operatorname{ann}(\ker\rho_v).
$$

The first containment follows because $Q_{k,v}$ vanishes on $X$, and the second follows from (2). Since $\dim N_\tau^*X=p$, equations (5)--(6) give

$$
N_\tau^*X=\Lambda^{p-1}H_\tau,\qquad \dim H_\tau=p.
\tag{8}
$$

The support $H_\tau$ is a rational Grassmannian map on the smooth open of $X$. Its Gauss derivative vanishes along all of $T_\tau X$.

Here is the relevant symbol calculation. It is the beta Gauss argument from [beta plane transport](beta-plane-transport.md), now applied only on $X$, with $\dim H=p\ge4$. Split $W^*=H\oplus U$ and choose a volume on $H$. The derivative of a local frame of $\Lambda^{p-1}H$, modulo that conormal space, has exactly one $U$ factor. Identify the dual one-$U$ coefficient component with $\Lambda^2H\otimes U^*$. Write the $u$-component of the derivative of $H$ in a tangent direction $\xi$ as $t_u(\xi)\in H^*$.

Every local conormal one-form vanishes on $TX$, so its exterior derivative vanishes on two tangent directions. The resulting symmetry is

$$
\sum_u\iota_{t_u(\xi)}\eta_u
=\sum_u\iota_{t_u(\eta)}\xi_u
\qquad(\xi,\eta\in TX).
\tag{9}
$$

The tangent space is exactly the annihilator of (8). It therefore contains all noncritical omitted directions, all critical directions with at least two $U$ factors, and every one-$U$ direction. Taking $\xi$ in either of the first two groups and varying one-$U$ values of $\eta$ makes $t_u(\xi)=0$.

On one-$U$ directions, write the derivative as maps $T_{uv}:\Lambda^2H\to H^*$. Equation (9) becomes

$$
\iota_{T_{uv}(\xi)}\eta
=\iota_{T_{vu}(\eta)}\xi.
\tag{10}
$$

For decomposable bivectors $\xi,\eta$ with disjoint supporting two-planes, the two sides lie in disjoint spaces and are zero. Fixing $\xi$ and varying all two-planes disjoint from its support forces $T_{uv}(\xi)=0$. This works already when $\dim H=4$. Decomposable bivectors span, so all $T_{uv}$ vanish.

Thus $dH_\tau$ vanishes in every tangent direction to $X$. In characteristic zero, the rational map $H_\tau$ is constant on the irreducible $X$. Write its value as $H$.

Every tangent space to the smooth open is now the fixed space

$$
L=\operatorname{Ann}(\Lambda^{p-1}H).
$$

The corresponding linear coordinate functions are constant on $X$, so $X$ lies in an affine translate of $L$. Equality of dimensions makes $X$ that entire translate. Finally, the zero locus of $\mathcal P_k$ is homogeneous. The connected scaling group preserves each of its finitely many irreducible components, so $X$ is a cone and contains the origin. The translate is therefore $L$ itself, proving (4) in this case.

Unlike the moving support family in the earlier beta-plane problem, there are no remaining transverse directions along which this $H$ can vary: every tangent direction of $X$ is already in the annihilator of its conormal.

## The stationary alternative is impossible

Suppose instead that every $dQ_{k,v}|_\tau$ vanishes generically on $X$. Since the gradients are linear in $\tau$, let $R\subset\mathcal E$ be their common linear radical. Then

$$
X\subseteq R,\qquad\operatorname{codim}R\le p.
\tag{11}
$$

If $\operatorname{codim}R\le p-1$, the small-conormal lemma from the accepted codimension proof applies to $R^\perp$. Every scalar gradient everywhere belongs both to $R^\perp$ and to $\operatorname{ann}(\ker\rho_v)$, so that lemma makes every $Q_{k,v}$ identically zero. This contradicts (3).

Hence $\operatorname{codim}R=p$, and dimension gives $X=R$. Nonvanishing in (3), now considered at unrestricted $\tau$, forces (5) for the fixed space $R^\perp$. Therefore

$$
R^\perp=\Lambda^{p-1}H
$$

for one fixed $p$-plane $H$. Let $0\ne\lambda\in\Lambda^pH$.

Because $R$ is the common radical, every $Q_{k,v}$ depends only on the $p$ normal coordinates to $R$. By (7), its scalar gradients lie in the one line $\mathbb C\,\iota_v\lambda$. Homogeneous quadraticity gives, for generic $v$,

$$
Q_{k,v}(\tau)=c(v)\,\lambda(v\tau_a)^2
\tag{12}
$$

for a vector $c(v)\in\overline T$.

In fact $c(v)$ is constant. In a volume-adapted basis of $H$, write $\lambda(v\tau_a)=\sum_{i=1}^p z_i(v)t_i$, where the $z_i$ are independent linear forms on $W$ and the $t_i$ are the normal coordinates. Comparing the coefficients of $t_i^2$ in (12) says that $c(v)z_i(v)^2$ is polynomial of degree two for every $i$. Any denominator of a scalar coordinate of $c(v)$ must divide all the relatively prime squares $z_i^2$, so it is constant. Homogeneity then makes $c(v)$ a constant vector $c$.

Define the linear critical response

$$
\mathcal R:E_p\longrightarrow\overline T,
\qquad \mathcal R(\theta)=\lambda(\theta)c.
$$

For a decomposable critical coefficient $\theta=v\tau_a$ with $\lambda(\theta)\ne0$, equation (12) and the actual formula (1) give

$$
\lambda(\theta)^2c=F_\theta T_k(\theta)
\in\pi(\theta E_p).
$$

Thus $\mathcal R(\theta)$ belongs to that same carrier on a dense decomposable open. The accepted actual carrier multiplier theorem supplies a fixed $w\in E_p/\mathbb CD$ with

$$
\mathcal R(\theta)=[\theta w]\qquad(\theta\in E_p).
\tag{13}
$$

If $w\ne0$, regard it as a source in the critical row of $P$. Its full projected coefficient-evaluation image has dimension at most one by (13). This contradicts the accepted uniform floor $d_s\ge3$ after the same actual base quotient. Therefore $w=0$, then $c=0$, and (12) makes every cycle zero. Equation (3) gives the final contradiction.

This excludes the stationary case, including a reduced component on which the defining quadrics vanish to higher order. No assumption that their Jacobian cuts out $X$ with its expected rank has been used.

## The common cycle factor on a sharp component

The surviving necessary form (4) gives a precise bridge to the remaining fixed-fiber problem. Put $0\ne\lambda\in\Lambda^pH$. Then there is one linear raw coefficient map

$$
\mathcal R:\bigoplus_gE_{a_g}\longrightarrow\overline T
$$

such that

$$
\boxed{
F_{v\tau}T_k(v\tau)
=\lambda(v\tau_a)\,\mathcal R(v\tau)
\quad\text{for every }v,\tau.}
\tag{14}
$$

For generic $v$, the annihilator calculation (7) says that $\rho_v(X)$ has codimension one in $\operatorname{im}\rho_v$, and is exactly its hyperplane $\lambda(\theta_a)=0$. Since the quadratic cycle vanishes there, it is divisible by $\lambda(v\tau_a)$.

This division can be made simultaneously in $v$. The bilinear polynomial $\lambda(v\tau_a)$ is primitive as a polynomial in $\tau$ over the polynomial ring in $v$: its coefficients include the independent linear forms $z_i(v)$ above. Gauss's lemma turns the generic-$v$ divisibility into polynomial divisibility. The quotient has degree one in $v$ and one in $\tau$.

Both the cycle and its factor are invariant under translation of $\tau$ by $\ker\rho_v$. The quotient has that invariance as well, first where the factor is nonzero and then by polynomial identity everywhere. Thus its bilinear map in $(v,\tau_g)$ vanishes on every tensor $v\otimes(v\eta)$. Polarization makes it alternating in the first vector and each exterior factor, so it factors through $v\wedge\tau_g$. This gives the single map $\mathcal R$ in (14), across all four slots.

Equation (14) retains the actual cycle and its one fixed transport. It does not assert that $\mathcal R$ is a multiplier in every slot, that it descends through every ineffective raw coefficient direction, or that the Cartan potential is determined by its cycle.

## Remaining obligation

For fixed nonzero invisible $k$, the codimension bound can fail to improve from $p$ to $p+1$ only if its full Cartan potential vanishes on one entire linear fiber

$$
\tau_a|_H=0,\qquad \dim H=p,
$$

with generic cycle gradient nonzero there and with the common cycle factor (14). All other conormal shapes and the common-radical alternative have been excluded.

The outstanding step is to eliminate that actual linear-fiber Cartan identity, or to construct a source satisfying it. A cycle factorization alone cannot replace the full Cartan boundary. Consequently this note proves the sharp-component classification and stationary exclusion, not the stronger codimension bound or universal RC.
