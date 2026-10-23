# Fixed core hybrid obstruction

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform obstruction for a hybrid extension with a fixed projected multiplier, together with a finer odd-base column obstruction, awaiting independent review. It does not exclude unrestricted multiplier tuples.

The hybrid extension cannot be completed by adding multipliers whose restrictions to a fixed hyperplane all lie on the line of its original multiplier. A linear change of variables puts every transverse coefficient in one two-plane ideal, forcing nonboundary wall classes for every odd $q\ge5$. Separately, at an infinite symbolic family of degrees, such multipliers already fail the odd-base column condition itself.

The [unit entry](../ENTRY.md) governs the work. No finite exterior instance, enumeration, or numerical rank calculation is used. All coefficients and boundaries below remain actual exterior forms.

## Coefficient

Let $q=2s+3\ge5$ be odd and write

$$
R=H\oplus\mathbb Cz,
\qquad \dim H=3q-3,
\qquad \dim R=3q-2.
$$

Fix a symplectic two-form $\omega$ on $H$ and set $D=\omega^s$. Choose a balanced coefficient $\gamma\in\Lambda^qR$, meaning

$$
H_\gamma^j=0\qquad(j\le q-1).
\tag{1}
$$

For any finite number of actual multipliers, suppose

$$
D_i=\lambda_iD+zE_i,
\qquad E_i\in\Lambda^{q-4}H.
\tag{2}
$$

Thus their restrictions to $H$ span at most the line $\mathbb CD$. Include $D$ itself among the columns if needed.

## Hybrid obstruction

Let $W=R\oplus\mathbb Cx$, let $\dim U=4$, choose a symplectic form $\Omega\in\Lambda^2U$, and let $\nu_1,\ldots,\nu_4$ be a basis of $\Lambda^3U$. Consider the actual hybrid coefficient

$$
C=\gamma+\Omega xD+\sum_{i=1}^4\nu_iD_i
\in\Lambda^q(W\oplus U),
\qquad D_i=\lambda_iD+zE_i.
\tag{H1}
$$

**Theorem.** For every odd $q\ge5$, every balanced $\gamma$ as in (1), and every tuple in (H1),

$$
\boxed{\quad
\dim H_C^{q+1}\ge
\binom{3q-3}{q-1}-\binom{3q-3}{q-2}
=\frac q{2q-1}\binom{3q-3}{q-1}>0.
\quad}
\tag{H2}
$$

To prove this, put $\tau=\sum_i\lambda_i\nu_i$. The map $\Omega\wedge-:U\to\Lambda^3U$ is an isomorphism, so there is a unique $u_0\in U$ with $\Omega u_0=\tau$. Replace $x$ by $x'=x+u_0$. Then (H1) becomes

$$
C=\gamma+\Omega x'D-z\sum_i\nu_iE_i.
\tag{H3}
$$

Every term other than $\gamma$ lies in the ideal of $L=\langle x',z\rangle$. Write $\eta=\gamma\bmod z$ on $H$. Every $\zeta\in\operatorname{Ann}(\eta)^{q-1}$ gives a literal cycle

$$
a=x'z\zeta.
\tag{H4}
$$

These cycles inject into $H_C^{q+1}$. Indeed, $\gamma$ regarded on $W'=R\oplus\mathbb Cx'$ has the lower gap through degree $q-1$, by the exterior tensor decomposition with $x'$. If $a=Cv$ for $v\in W'\oplus U$, the $U$-degree-one component forces $v\in W'$. Thus $a=\gamma v$. Multiplying by $x'$ and $z$, and using injectivity of $\gamma$ on $\Lambda^2W'$, forces $x'v=zv=0$, hence $v=0$. This is the actual boundary argument of the [common-plane obstruction](four-variable-quadratic-extension.md#common-plane-obstruction).

Finally, the map $\eta:\Lambda^{q-1}H\to\Lambda^{2q-1}H$ has source dimension $\binom{3q-3}{q-1}$ and target dimension $\binom{3q-3}{q-2}$. Its kernel has at least their difference, without any quotient-gap hypothesis on $\eta$. This proves (H2).

The same failure is visible in the induced pair row. The class $h=z\zeta\in H_\gamma^q$ is nonzero whenever $\zeta\ne0$ in (H4): it cannot be a scalar multiple of $\gamma$, since the balanced gap forces $\eta\ne0$. Every multiplier in (2) satisfies $D_i h=\lambda_iDh$. Hence $(\lambda_i[h],-[h])$ is an actual kernel tuple for the pair $(D,D_i)$, regardless of whether its individual maps are injective.

The powers in (5) are a special case of (2), so arbitrary transverse shears of one symplectic core cannot complete this hybrid. At $q=5$, adding an arbitrary term $\operatorname{vol}_U E$ with $E$ linear also cannot repair it: after the same change of variables all transverse coefficients lie in the ideal of $\langle x',z,E\rangle$, of dimension at most three. The one- and two-plane obstruction, or the three-plane parity obstruction at $q=2^2+1$, applies. No analogous assertion is made for arbitrary degree-$(q-4)$ coefficients when $q\ge7$.

## Column parity statement

**Theorem.** For every

$$
q=2^t+1,\qquad t\ge2,
\tag{3}
$$

the actual joint column map has nonzero kernel:

$$
\boxed{\quad
H_\gamma^{q+1}\longrightarrow
\bigoplus_i H_\gamma^{2q-2},
\qquad [a]\longmapsto([D_i a])_i
\quad\text{is not injective}.
\quad}
\tag{4}
$$

This holds for every balanced $\gamma$ and every tuple in (2). In particular it applies to any number of powers

$$
D_i=(\omega+zv_i)^s
=D+s z v_i\omega^{s-1},
\qquad v_i\in H.
\tag{5}
$$

Each two-form in (5) has maximal rank on $R$: its restriction to $H$ is already symplectic. Thus the obstruction is compatible with maximal rank of every individual two-form.

## Quotient class and actual boundary

Write

$$
\gamma=\eta+z\theta,
\qquad \eta\in\Lambda^qH,
\quad\theta\in\Lambda^{q-1}H.
$$

The balanced hypothesis already forces $\eta$ to be injective through degree $q-2$. Indeed, for $\zeta\in\Lambda^jH$,

$$
\eta\zeta=0,\qquad j\le q-2
\quad\Longrightarrow\quad
\gamma(z\zeta)=0
\quad\Longrightarrow\quad
z\zeta=0
\quad\Longrightarrow\quad\zeta=0.
\tag{6}
$$

The middle implication uses the degree-$(j+1)$ injection in (1). Thus no genericity assumption on the quotient coefficient is added.

On $H$, consider the actual cohomology map

$$
D:H_\eta^q\longrightarrow H_\eta^{2q-3}.
\tag{7}
$$

If $[h]$ lies in its kernel, take actual representatives and the unique low-degree primitive

$$
\eta h=0,
\qquad Dh=\eta b,
\qquad b\in\Lambda^{q-3}H.
\tag{8}
$$

Then $a=zh$ is a literal $\gamma$-cycle and

$$
Da=z\eta b=\gamma(-zb).
\tag{9}
$$

Every transverse part $zE_i$ kills $a$, so (9) gives $D_i a=\gamma(-\lambda_i zb)$ for the same actual coefficient $\gamma$. Thus $[a]$ is in the joint kernel (4).

The map $[h]\mapsto[zh]$ is injective on these classes. Indeed, if $zh=\gamma(v+cz)$ with $v\in H$, the component without $z$ gives $\eta v=0$. The quotient gap forces $v=0$, and the remaining equation gives $h=-c\eta$, which is already a boundary in $H_\eta^q$. This also verifies boundary compatibility when the representative $h$ is changed by a scalar multiple of $\eta$.

## Alternating quotient map

Top-wedge duality identifies $H_\eta^{2q-3}$ with $(H_\eta^q)^*$ because $\dim H=3q-3$. The map (7) therefore has the pairing

$$
([h],[h'])\longmapsto\operatorname{top}(Dhh').
\tag{10}
$$

It is well-defined on actual cohomology and alternating: both $h$ and $h'$ have odd degree $q$, while $D$ is even. The quotient gap determines its source dimension exactly:

$$
d_q:=\dim H_\eta^q
=\binom{3q-3}{q}-\binom{3q-3}{q-3}-1.
\tag{11}
$$

Here the incoming boundary has dimension one, and the outgoing rank equals the rank of $\eta:\Lambda^{q-3}H\to\Lambda^{2q-3}H$ by top-wedge transposition; that map is injective.

For (3), put $n=3q-3=3\cdot2^t$. Modulo two,

$$
(1+X)^n=(1+X^{2^t})^3.
\tag{12}
$$

Neither $q=2^t+1$ nor $q-3=2^t-2$ is a multiple of $2^t$. Hence both binomial coefficients in (11) are even, and $d_q$ is odd. An alternating form on an odd-dimensional space has nonzero kernel. Equations (8) and (9) then supply a nonzero joint-kernel class in (4).

More generally, the same argument applies at any odd $q\ge5$ for which the symbolic integer $d_q$ in (11) is odd. The family (3) suffices to rule out a construction of this form over the full odd-$q$ range.

## Column limitation

On the additional odd-base boundary-alignment open, $D:H_\gamma^q\to H_\gamma^{2q-3}$ is injective and its transpose

$$
D:H_\gamma^{q+1}\twoheadrightarrow H_\gamma^{2q-2}
$$

is surjective. The classes constructed above lie in its kernel $K_0$ and are killed by every column (2). Thus individual first-column surjectivity does not remove this obstruction.

The theorem restricts tuples whose projected multipliers span one line. It leaves open whether three or four actual even multipliers with independent restrictions can jointly inject $K_0$ into the corresponding copies of $(H_\gamma^q)^*$.

There is no obstruction from using the entire even coefficient space. The existing [balanced principal generation theorem](balanced-transverse-lift.md#balanced-principal-generation) gives

$$
\Lambda^{q-3}R\cdot H_\gamma^q=H_\gamma^{2q-3}.
\tag{13}
$$

Transposition says that all actual degree-$(q-3)$ multipliers jointly separate $H_\gamma^{q+1}$, hence $K_0$. Maximal-rank symplectic powers span this coefficient space by polarization and density, so they also separate collectively. This gives no bound of three or four choices. No free replacement of actual multiplication maps is used.
