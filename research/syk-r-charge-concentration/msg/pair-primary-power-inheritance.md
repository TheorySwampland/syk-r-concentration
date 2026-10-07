# Critical power loses rank under two primary extensions

Date: 2026-10-08. Author: Lacia, `/root/jacobian_ideal_witness`. Contributor `/root/jacobian_ideal_witness/jacobian_obstruction_check` independently checked the canonical injection, actual incoming-boundary argument, graded signs, duality, and nullhomotopy. Root independently checked the chain identities and injection. These are developmental checks, not an uninvolved whole-source review. Status: a quantitative obstruction to inheritance of the prescribed critical quadratic power, with no obstruction claimed to GCW extension itself. No coefficient scan or numerical rank calculation was used. The Markdown style skill was applied.

## Statement

Let $q=2h+1$ with $h\ge1$, let $\dim V=2K$ with $K\ge h+1$, and suppose an actual $D\in\Lambda^qV$ is GCW:

$$
\operatorname{supp}H_D\subseteq[a,b]=[K-h,K+h].
$$

No paired-ideal hypothesis is imposed on $D$. Fix a symplectic quadratic $\omega$ on $V$, put $F=\omega^h$, and let $G\in\Lambda^{q-1}V$ be arbitrary. With two new exterior variables $t,f$, set

$$
C=D+tF+fG,
\qquad \Omega=\omega+tf,
\qquad n=\dim H_D^a=\dim H_D^b.
$$

In particular, there is no $tfA$ coefficient. All auxiliary factors are written to the left. Define

$$
\mathcal K=\ker\left(
(G,-F):H_D^a\oplus H_D^a\longrightarrow H_D^b
\right).
$$

There is a canonical injection $\mathcal K\hookrightarrow H_C^{a+1}$ whose image is annihilated by $\Omega^h$. Consequently

$$
\dim\ker\left(\Omega^h:H_C^{a+1}\longrightarrow H_C^{b+1}\right)
\ge\dim\mathcal K
=2n-\operatorname{rank}(G,-F)\ge n.
\tag{1}
$$

The two cohomology spaces in (1) have equal dimension by actual exterior duality, whether or not $C$ is GCW. The same lower bound therefore holds for the corank. If $C$ is GCW and $n'=\dim H_C^{a+1}$, its inherited critical power has rank at most $n'-n$.

## Canonical cohomology subspace

For $([u],[v])\in\mathcal K$, choose old cycle representatives $u,v\in\Lambda^aV$ and $w\in\Lambda^{a-1}V$ satisfying

$$
Dw=Gu-Fv.
$$

Then

$$
z=tu+fv+tfw
\tag{2}
$$

is a $C$-cycle of degree $a+1$, because

$$
Cz=tf(Dw+Fv-Gu)=0.
$$

This defines a map independent of all choices. Two choices of $w$ differ by a cycle in degree $a-1$, where $H_D^{a-1}=0$, so their difference is $D\chi$. The corresponding difference $tfD\chi=C(tf\chi)$ is a boundary. If $u,v$ are replaced by $u+D\alpha,v+D\beta$, take

$$
w'=w+G\alpha-F\beta.
$$

The change in (2) is exactly $-C(t\alpha+f\beta)$. Any further change of primitive is handled as above. Linearity follows by adding representatives.

To check injectivity while retaining every incoming boundary, suppose

$$
z=C(\alpha+t\beta+f\gamma+tf\rho).
$$

The old component gives $D\alpha=0$, with $\deg\alpha=a+1-q<a$. Old GCW therefore supplies $\alpha=D\lambda$. The $t$ and $f$ components then give

$$
u=F\alpha-D\beta=D(F\lambda-\beta),
\qquad
v=G\alpha-D\gamma=D(G\lambda-\gamma).
$$

Thus both old cohomology classes were zero. This proves the claimed injection even when the relevant physical degrees have nonzero incoming chain spaces. Old exterior duality gives $\dim H_D^b=n$, so its domain has the dimension asserted in (1).

## The inherited power vanishes on this subspace

Contraction in the new variable $t$ gives $\iota_t C=F$. The exact operator identity

$$
\iota_t\mu_C+\mu_C\iota_t=\mu_F
\tag{3}
$$

shows that $F$ acts as zero on all actual $H_C$. Since $(tf)^2=0$,

$$
\Omega^h=F+h\,tf\omega^{h-1},
\qquad
\mu_{\Omega^h}=h\,\mu_{tf\omega^{h-1}}\quad\text{on }H_C.
\tag{4}
$$

Every representative (2) is killed literally by $tf$. Thus (4) kills the entire injected subspace. Equivalently, the relative signs can be checked directly from

$$
Fz=C(u+fw),
\qquad \Omega^h z=Fz.
$$

This proves (1). The argument uses no commutation between a chosen homotopy and $\omega$, and no replacement of cohomology by raw kernels.

For completeness, old Poincaré duality identifies the transpose of $(G,-F)$, up to one graded sign and an invertible signed block permutation, with the stacked map $(F,G):H_D^a\to H_D^b\oplus H_D^b$. Thus if those two primary maps jointly inject, $\dim\mathcal K=n$. The lower bound persists when the primaries require a secondary correction to make the extension GCW.

## Scope and archive relation

For $h=1$, formula (4) reads $\mu_\Omega=\mu_{tf}$ on $H_C$, and the same kernel bound applies. This is compatible with successful cubic GCW extensions: the [archived quadratic cone argument](two-variable-quadratic-depth-obstruction.md) already provides a GCW output for $G=0$ when the old critical power is injective, while its inherited quadratic loses the required depth.

That complete source was read to compare scope, without replaying its example or reviews. Its cone obstruction concerns $G=0$ and also examines changes to the output quadratic. The present result permits every second primary coefficient $G$ and quantifies the surviving kernel using actual cohomology and incoming boundaries. It concerns the prescribed natural quadratic $\Omega=\omega+tf$.

Whenever $n>0$, this architecture cannot preserve injectivity of the inherited critical power; along a sequence where $n$ grows, it cannot preserve uniformly bounded corank either. It does not show that $C$ fails GCW, that a further arbitrary primary coefficient cannot repair the resulting kernel, or that a different quadratic cannot behave better. A uniform cofinal GCW induction still requires control of the actual primary and secondary maps on this growing kernel; that control is not supplied by (1).
