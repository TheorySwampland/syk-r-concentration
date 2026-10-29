# A forced last-slot pair deficiency with two individually regular sources

Date: 2026-10-28. Status: the exact dual kernel, uniform deficiency, and individually surjective rebasing below have complete arguments; independent review remains pending. They do not disprove generic joint surjectivity for unrestricted source pairs.

The unit [entry](../ENTRY.md) was read in full. This uses the actual line-reduction setup from [joint-column-separation.md](joint-column-separation.md), preserving the same base quotient in both target copies. No finite parameter enumeration, numerical rank calculation, RESULT edit, or commit is used.

## Actual quotient and dual space

Put $p=2s\ge4$, $N=3p+2=6s+2$, and let $W$ be symplectic with Lefschetz form L. Write

$$
D=L^s,\qquad T=(\Lambda W/(D))_{2p},
\qquad J_C=CZ\subset T,\qquad\overline T=T/J_C,
$$

for any actual injective base C. Set

$$
b=\dim T=\binom N{p+2}-\binom Np,
\qquad c=\dim Z=\binom{N+2}{p-1},
\qquad t=b-c.
\tag{1}
$$

Under top-wedge duality, $T^*$ is the primitive space

$$
H=P_L^{p+2}=\ker(\Lambda:\Lambda^{p+2}W\to\Lambda^pW),
$$

because $\operatorname{Ann}(D)_{p+2}=H$. The actual dual of $\overline T$ is

$$
J=\{\lambda\in H:a_0\lambda=b_0\lambda=c_0\lambda=d_0\lambda=0\},
\qquad \dim J=t.
\tag{2}
$$

For sources $u,v\in\Lambda^{p-2}W$, the dual of their joint evaluation is the literal map

$$
J\oplus J\longrightarrow\Lambda^{2p}W,
\qquad(\lambda,\mu)\longmapsto u\lambda+v\mu.
\tag{3}
$$

The target of (3) is an exterior space, with no division by D. The fact that each source coefficient map lands in $\overline T$ is already encoded by the restrictions in (2).

## A Lefschetz source and one decomposable transverse two-form

Choose any nonzero decomposable two-form $\beta=a\wedge b$, and put

$$
u=L^{s-1},\qquad v=L^{s-2}\beta.
\tag{4}
$$

These are independent: $L^{s-2}$ is injective on $\Lambda^2W$, while a decomposable rank-two form is not proportional to the nondegenerate L.

The single source u gives a surjection $\Lambda^{p+2}W\to T$, hence also onto $\overline T$. Indeed $L^{s-1}$ identifies the primitive component H with the surviving top Lefschetz component of T; all higher-L components of its coefficient source lie in the D ideal.

For $\mu\in H$, write its actual Lefschetz decomposition after multiplication by $\beta$ as

$$
\beta\mu=\alpha_0+L\Theta_\beta\mu+L^2\Psi_\beta\mu,
\tag{5}
$$

where $\Theta_\beta\mu\in P_L^{p+2}$ and $\Psi_\beta\mu\in P_L^p$. The first term is primitive of degree $p+4$, and is absent if that degree exceeds the middle.

There are no further Lefschetz components. To see this directly, let $j_a=[\Lambda,a\wedge-]$ and $j_b=[\Lambda,b\wedge-]$ be the symplectic contractions. On a primitive $\mu$,

$$
\Lambda^2(\beta\mu)=2j_aj_b\mu,
\qquad\Lambda^3(\beta\mu)=0.
$$

Since the half-dimension of W is $3s+1$, the coefficient of $\Psi_\beta\mu$ in $\Lambda^2(L^2\Psi_\beta\mu)$ is $2s(s+1)$. Therefore

$$
\boxed{\Psi_\beta\mu=\frac1{s(s+1)}j_aj_b\mu,
\qquad
\operatorname{rank}\Psi_\beta\le\binom{N-2}{p}.}
\tag{6}
$$

The rank bound is the rank of contraction by two independent covectors on the full exterior space, before restriction to H.

The term $L^{s-2}\alpha_0$ vanishes at the end of its Lefschetz string. Thus

$$
\boxed{v\mu=u\Theta_\beta\mu+D\Psi_\beta\mu.}
\tag{7}
$$

The two terms in (7) belong to distinct Lefschetz components of $\Lambda^{2p}W$. In particular, the second term is not discarded in the dual equation (3).

## Exact dual kernel and its forced dimension

Multiplication by u is injective on H. Equations (3) and (7), together with the distinct components just noted, give the exact kernel description

$$
\boxed{
\ker(3)\cong
\{\mu\in J:\Psi_\beta\mu=0,\ \Theta_\beta\mu\in J\},
\qquad\lambda=-\Theta_\beta\mu.}
\tag{8}
$$

The first condition in (8) is mandatory. It cannot be replaced by an equality modulo D.

The kernel of $\Psi_\beta$ inside J has dimension at least $t-\binom{N-2}{p}$. Requiring its $\Theta_\beta$ image to lie in the same J imposes at most $\operatorname{codim}_HJ=c$ additional conditions. Hence

$$
\boxed{
\dim\operatorname{coker}M_{(u,v)}
=\dim\ker(3)
\ge b-2c-\binom{N-2}{p}>0.}
\tag{9}
$$

Here $M_{(u,v)}:\Lambda^{p+2}W\to\overline T^2$ is the actual common-coefficient evaluation map.

The strict inequality is uniform. Let $K=\binom Np$. The exact binomial ratios give

$$
\frac bK=\frac{3p}{p+2}\ge2,
\qquad
\frac cb=\frac{(3p+4)(p+1)}{2(2p+5)(2p+3)}<\frac38.
$$

Therefore $b-2c>b/4\ge K/2$. On the other hand,

$$
\frac{\binom{N-2}{p}}K
=\frac{(2p+2)(2p+1)}{(3p+2)(3p+1)}<\frac12,
$$

because the positive numerator of the last strict comparison is
$p^2-3p-2=(p-4)(p+1)+2$. This proves (9) for every $p\ge4$ without a finite-parameter calculation.

No positioning hypothesis on $J_C$ was used. The deficiency holds for every injective actual base C, including every generic-base open.

## Two individually surjective sources still fail jointly

For $\tau\in\mathbb C$, put

$$
w_\tau=u+\tau v.
$$

At $\tau=0$, its single evaluation is the proved surjection for u. Rank openness therefore makes the evaluation of $w_\tau$ surjective on a nonempty open of the parameter line. Intersect with $\tau\ne0$; then u and $w_\tau$ are independent and both individually have full evaluation image $\overline T$.

Their joint map is obtained from that of $(u,v)$ by the invertible target-coordinate change

$$
(F_u,F_v)\longmapsto(F_u,F_u+\tau F_v).
$$

Its rank and deficiency are unchanged. Thus, for every fixed actual injective base, there are independent sources that are both individually surjective but whose common-coefficient two-copy evaluation is not surjective.

This rules out an inference from individual full evaluation to joint full evaluation, even within the actual coefficient family. It does not rule out a generic jointly surjective pair in the full last-slot source space. Such a witness would have to avoid the forced dual relation space (8), or use a genuinely different transverse source.
