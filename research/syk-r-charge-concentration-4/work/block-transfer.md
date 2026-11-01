# Paired volume seed and its even Lefschetz action

Date: 2026-11-01. Status: complete symbolic derivation of a structured-family theorem; not a proof of generic RC. No finite parameter enumeration or numerical rank certificate is used.

## Seed

Fix an odd integer $q\ge3$ and an integer $m\ge1$. Write

$$
V=\bigoplus_{j=1}^{m}(U_j\oplus W_j),
\qquad \dim U_j=\dim W_j=q,
\qquad n=2mq.
$$

Choose ordered bases $u_{ja},w_{ja}$, their volume forms $\omega_{U_j},\omega_{W_j}$, and put

$$
C_0=\sum_{j=1}^{m}(\omega_{U_j}+\omega_{W_j}),
\qquad
\beta=\sum_{j=1}^{m}\sum_{a=1}^{q}u_{ja}\wedge w_{ja}.
$$

For a $q$-dimensional space $T$, set

$$
M_T=\bigoplus_{a=1}^{q-1}\Lambda^aT,
$$

with the exterior action truncated to zero at degree $q$. Equivalently $M_T=(\Lambda^{>0}T)/(\Lambda^qT)$ as a graded exterior module. The volume-multiplication complex on $\Lambda T$ has the contractible pair $\Lambda^0T\to\Lambda^qT$ and zero differential in its other degrees. Künneth, including its induced exterior action, gives

$$
H_{C_0}\cong\bigotimes_{j=1}^{m}(M_{U_j}\otimes M_{W_j}).
\tag{1}
$$

In particular

$$
\operatorname{Hilb}H_{C_0}(t)
=B_q(t)^{2m},
\qquad B_q(t)=(1+t)^q-1-t^q.
\tag{2}
$$

## Even Lefschetz theorem

**Theorem.** The actual exterior multiplication $L=\beta\wedge$ on (1) satisfies

$$
L^{n/2-p}:H_{C_0}^{p}\xrightarrow{\sim}H_{C_0}^{n-p}
\qquad (p\le n/2).
\tag{3}
$$

Thus this volume seed has a full even strong Lefschetz action, uniformly in $q$ and $m$, although its own cohomology is far wider than the RC window.

**Proof.** First consider one pair $U\oplus W$ and $\beta_1=\sum_a u_a\wedge w_a$. It is a nondegenerate symplectic two-form on the $2q$-dimensional space. The usual exterior Lefschetz isomorphism restricts in bidegree to

$$
\beta_1^{q-a-b}:
\Lambda^aU\otimes\Lambda^bW
\xrightarrow{\sim}
\Lambda^{q-b}U\otimes\Lambda^{q-a}W,
\qquad a+b\le q.
\tag{4}
$$

Indeed, the ambient isomorphism is a direct sum of these maps, since $\beta_1$ has bidegree $(1,1)$ and the target bidegrees associated with distinct source bidegrees are distinct. If $1\le a,b\le q-1$, both endpoints in (4), and every intervening bidegree, remain within $1,\ldots,q-1$. Hence (4) is also precisely the induced map on $M_U\otimes M_W$; no quotient or primitive term is discarded.

Equations (4) give a decomposition into Lefschetz strings centered at physical degree $q$. More explicitly, choose homogeneous primitives for the resulting finite nilpotent map and normalize a lowering map separately on each string; this defines an $\mathfrak{sl}_2$ structure with raising operator exactly $\beta_1\wedge$ and weight operator equal to physical degree minus $q$. Tensoring these structures for the $m$ pairs gives raising operator exactly $\sum_j\beta_j\wedge$ and weight operator equal to physical degree minus $mq$. Every irreducible tensor summand is centered at $mq$, proving (3). $\square$

For the cubic case, the lowest map of one pair has a particularly transparent form. After volume identifications, $\beta_1:U\otimes W\to\Lambda^2U\otimes\Lambda^2W$ is, up to one common nonzero sign, $X\mapsto\operatorname{tr}(X)I-X^{\mathsf T}$. Its eigenvalues on scalar, symmetric traceless, and alternating matrices are $2,-1,1$.

## Exact first transfer

For an arbitrary additional odd $q$-form $D$, the first differential of the $t$-adic perturbation $C_0+tD$ is exactly

$$
d_1=[D]\wedge:
\bigotimes_{j=1}^{m}(M_{U_j}\otimes M_{W_j})
\longrightarrow
\bigotimes_{j=1}^{m}(M_{U_j}\otimes M_{W_j}),
\tag{5}
$$

of physical degree $q$. Each term of $D$ acts by exterior multiplication in every block and is zero whenever a target block degree reaches $q$. This follows from the exterior-module identification (1), rather than a replacement of the tensor source by a larger abstract space.

For $q=3$, every nonzero block action in (5) raises degree $1$ to degree $2$. Consequently only those components of $D$ meeting three distinct blocks survive in (5). Choosing a volume on each block identifies the three available local maps with the three-dimensional space of alternating $3\times3$ matrices. Thus (5) is a cubic exterior differential on a Boolean degree lattice, with correlated tensor coefficients in these actual alternating matrix spaces. It is not an ordinary scalar cubic differential with free matrix coefficients.

This first transfer does not imply that the full perturbation has the same cohomology. A contraction for the volume complex resets an occupied top block from degree $q$ to degree zero. Later cross-block terms can refill it. The higher terms in the homological perturbation formula therefore remain part of the problem.

## One extra generator does not turn this into a universal witness

The strongest straightforward use of (3) can be computed exactly. Adjoin a new exterior generator $e$, set $s=(q-1)/2$, and take

$$
\widehat C=C_0+e\wedge\beta^s
\quad\text{on}\quad \widehat V=V\oplus\mathbb Ce.
\tag{6}
$$

The decomposition by $e$ is a literal mapping cone. Consequently, in every degree $p$, there is a short exact sequence

$$
0\longrightarrow
\operatorname{coker}\!\left[
L^s:H_{C_0}^{p-q}\longrightarrow H_{C_0}^{p-1}
\right]
\longrightarrow H_{\widehat C}^p
\longrightarrow
\ker\!\left[
L^s:H_{C_0}^{p}\longrightarrow H_{C_0}^{p+q-1}
\right]
\longrightarrow0.
\tag{7}
$$

This retains both incoming boundaries and outgoing kernels.

For a Lefschetz string in $H_{C_0}$ with degrees $a,a+2,\ldots,b$, where $a+b=n$, write $r=(b-a)/2$ and $k=\min\{s,r+1\}$. Its contribution to the Hilbert series in (7) is exactly

$$
\left(t^{a+1}+t^{b-2k+2}\right)
\frac{1-t^{2k}}{1-t^2}.
\tag{8}
$$

The multiplicity of the string beginning at $a\le n/2$ is $h_a-h_{a-2}$, where $h_a=[t^a]B_q(t)^{2m}$ and $h_{a-2}=0$ below the support. Thus (8), summed with these multiplicities, determines the complete cohomology of (6) for all $q,m$.

In particular the bottom degree of $H_{C_0}$ is $2m$, of dimension $q^{2m}$. The injection range supplied by (3) includes $L^s:H_{C_0}^{2m}\to H_{C_0}^{2m+q-1}$ because

$$
m(q-2)\ge(q-1)/2.
$$

Hence $H_{\widehat C}^{2m}=0$, while (7) contains a canonical injected copy

$$
H_{C_0}^{2m}\hookrightarrow H_{\widehat C}^{2m+1},
\qquad \dim H_{\widehat C}^{2m+1}\ge q^{2m}.
\tag{9}
$$

The degree $2m+1$ lies below the closed RC window whenever

$$
m(q-2)>\frac{q+1}{2}.
\tag{10}
$$

The next cokernel degree is also nonzero: since $2m+2-q<2m$, (7) injects $H_{C_0}^{2m+1}$ into $H_{\widehat C}^{2m+2}$, with

$$
\dim H_{C_0}^{2m+1}=2m\binom q2q^{2m-1}>0.
\tag{11}
$$

This proves failure of the actual nonzero-index RC profile for **every** pair satisfying (10), including the possible zero-index residue at the bottom degree. Indeed the lower closed-window endpoint is the integer $\ell=mq-(q-1)/2$. If $2m+1$ is in its zero-index residue and lies below $\ell$, then $\ell-(2m+1)$ is a positive multiple of $q$, hence at least $q$. The next degree $2m+2$ remains below $\ell$ and has nonzero index. If $2m+1$ does not have zero index, (9) already contradicts RC. This is a failure of this witness family, not a generic counterexample to RC.

## The Lefschetz action does not admit a compatible contraction

The exact even action on cohomology cannot be transported through arbitrary odd perturbations by silently imposing an $L$-linear deformation retract.

**Theorem.** No homogeneous contracting homotopy of physical degree $-q$ from $(\Lambda V,C_0\wedge)$ onto its cohomology can commute with the actual operator $L=\beta\wedge$.

**Proof.** Put $M=n/2=mq$, and let $\Lambda_\beta$ be symplectic contraction for the displayed cross-block form. Every volume summand of $C_0$ contains only the $u$ variables or only the $w$ variables of its pair, so $\Lambda_\beta C_0=0$. Hence $C_0$ is primitive of degree $q$ for the ambient symplectic Lefschetz action, and

$$
L^{M-q+1}C_0=0,
\qquad L^{M-q+1}1\ne0.
\tag{12}
$$

Let $h$ be a homogeneous contraction, with $d_0h+hd_0=\operatorname{id}-i\pi$. Since $H_{C_0}^0=0$ and $h1=0$, its degree-zero identity says $hC_0=1$. Commuting $h$ with $L$ would then turn (12) into

$$
0=hL^{M-q+1}C_0=L^{M-q+1}hC_0=L^{M-q+1}1,
$$

a contradiction. $\square$

For a perturbation $C_0+tD$, the first differential (5) commutes with the induced $L$ because both arise from exterior multiplication. At higher order, the transferred even chain map generally has correction terms as well. The theorem prevents replacing the full transfer by an $L$-linear contraction solely on the strength of (3); it does not prove that every possible transferred differential fails to commute with the uncorrected $L$.

## Remaining mechanism

The paired volume seed provides an actual even Lefschetz module with complete multiplicities and an explicit first perturbation complex. A uniform witness would need either enough correlated odd perturbations to remove the low cokernel in (7), or a proof that the full transferred differential (including its higher terms) concentrates. The single extra generator in (6) cannot supply that mechanism. The even Lefschetz theorem alone does not establish injection of an arbitrary odd perturbation or generic RC.
