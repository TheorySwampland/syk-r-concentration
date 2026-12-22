# Exclusion of a small transfer in the zero free rank branch

Date: 2026-10-28. Status: a uniform actual-quotient rank theorem and an exclusion of low-rank transfers are proved. The complete zero first-free-rank stratum and four-coefficient levelness remain unresolved.

On one nonempty open of actual base coefficients, every nonzero source has an exponentially growing coefficient-evaluation rank after quotienting by that same base. A zero-free-rank line kernel would define a unique transfer from coefficient space to source space. Its image contains the whole moving kernel line, so this transfer must have rank strictly larger than the uniform evaluation floor. In particular, transfers of rank at most three are excluded for every $s\ge2$.

## Actual setup and bound

Retain [joint-column-separation.md](joint-column-separation.md). Thus $\dim W=N=6s+2$, $s\ge2$, $D=L^s$, and

$$
T=(\Lambda W/(D))_{4s},\qquad
P=(\Lambda^{2s}W/\mathbb CD)\oplus(\Lambda^{2s-1}W)^2
\oplus\Lambda^{2s-2}W,
$$

$$
Z=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^2
\oplus\Lambda^{2s-3}W.
$$

The actual base is $C_\gamma:Z\to T$. A first layer is the multiplication map $F_\theta:P\to T$ with coefficient degrees $(2s,2s+1,2s+1,2s+2)$. Its full effective coefficient space is denoted $\mathcal A$.

Put

$$
R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2},\qquad
B_s=\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3},
\qquad \rho_s=\min\{2R_s,B_s\},
$$

$$
\boxed{
d_s=1+\left\lfloor\frac12+\frac{3\rho_s}{88}\right\rfloor.}
\tag{1}
$$

Here $\operatorname{Cat}_n=\binom{2n}{n}/(n+1)$. The rational lower bounds $R_s,B_s,\rho_s$ need not themselves be integral.

**Theorem.** There is a nonempty actual base-coefficient open on which $C_\gamma$ is injective and, simultaneously for every $0\ne u\in P$,

$$
\boxed{
\operatorname{rank}\left[
\mathcal A\longrightarrow T/C_\gamma Z,
\quad\theta\longmapsto\overline F_\theta u
\right]\ge d_s.}
\tag{2}
$$

This is a bound after the actual base quotient, uniformly over the full source. The proof uses the inherited [ordered Gram incidence theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/pencil-ordered-gram.md) and its actual tensor normalization. The stronger codimension follows by retaining a uniform evaluation-rank floor.

## Evaluation floor before the shared-base incidence

The inherited [source-border theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/pencil-source-border.md) proves

$$
\operatorname{rank}(\theta\mapsto F_\theta u)\ge R_s
\qquad(0\ne u\in P).
\tag{3}
$$

The same proof gives a stronger floor $B_s$ in a source slot of degree $2s-1$ with coefficient degree $2s+1$. In a source slot of degree $2s-2$ with coefficient degree $2s+2$, it gives

$$
\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+4}>B_s.
$$

These are exactly the first three channels of $C_\gamma$. The last channel, with source degree $2s-3$ and coefficient degree $2s+3$, also has evaluation rank at least $B_s$, as follows directly.

Take a highest primitive source

$$
z_i=L^{s-2-i}e_1\cdots e_{2i+1},
\qquad 0\le i\le s-2.
$$

Let $W'$ be the symplectic complement of the selected $2i+1$ pair planes. For each $(i+1)$-element subset $J$ of those pair indices, use the actual coefficient slice

$$
f_J P^{2s+2-i}(W')\subset P^{2s+3}(W).
\tag{4}
$$

Multiplication by $z_i$ is nonzero and injective on this slice. Indeed, on an isotropic highest vector the product has $i+1$ full pairs and $2s+2$ singleton factors. The factor $L^{s-2-i}$ completes precisely the remaining pairs and produces a nonzero top primitive class. Equivariance and irreducibility on $W'$ give injection of the whole slice. Distinct $J$ have distinct selected-pair torus weights, so their images are independent.

Set $a=s-2-i$. The primitive degree and symplectic rank in (4) are $s+4+a$ and $s+4+2a$. Splitting off a symplectic space of rank $s+4$ and an isotropic $2a$-space gives

$$
\operatorname{rank}(\gamma\mapsto C_\gamma z_i)
\ge\binom{2i+1}{i+1}\binom{2a}{a}\operatorname{Cat}_{s+5}.
$$

The elementary central-binomial estimate used in the inherited source-border proof gives, uniformly for $i+a=s-2\ge0$,

$$
\binom{2i+1}{i+1}\binom{2a}{a}
\ge\frac{4^{s-2}}{2(s-1)}.
$$

For $i+a>0$ this follows from the same product estimate with denominator $2(i+a)$; for $i=a=0$ it is immediate. Since

$$
\frac{\operatorname{Cat}_{s+5}}{\operatorname{Cat}_{s+3}}>4,
$$

the last-channel bound is greater than $B_s$. Highest-weight degeneration extends these bounds to every nonzero vector in a channel. Independent coefficient slots then give

$$
\boxed{\operatorname{rank}(\gamma\mapsto C_\gamma z)\ge B_s
\qquad(0\ne z\in Z).}
\tag{5}
$$

Now consider the complete actual two-row tensor

$$
\Xi_{\gamma,\theta_0,\theta_1}:
P\oplus Z^2\longrightarrow T^2,
$$

$$
\Xi(u,z_0,z_1)=
(F_{\theta_0}u-C_\gamma z_0,
F_{\theta_1}u-C_\gamma z_1).
\tag{6}
$$

For a fixed nonzero source with $u\ne0$, the two independent first-layer coefficient groups give evaluation rank at least $2R_s$. If $u=0$, one of $z_0,z_1$ is nonzero, and projection to its row gives rank at least $B_s$. Hence the coefficient evaluation at every nonzero source of (6) has rank at least $\rho_s$.

## Uniform codimension of a bad coefficient pair

Use the notation and proved metrics of the inherited ordered Gram theorem. Let

$$
K=\binom{6s+2}{2s},\quad k=K-1,\quad
u=\binom{6s+2}{2s-1},\quad b=\dim T,
$$

and $p=\dim P$, $c=\dim Z$. Its two ordered thresholds satisfy

$$
\alpha_1+\beta_1=\frac12+\frac{k/2+u}{b},
\qquad
\alpha_2+\beta_1+\beta_2
\le\frac{11}{72}+\frac{p+2c}{2b}<\frac{65}{72}.
$$

For the first one, the consecutive-binomial ratios give

$$
\frac12+\frac{k/2+u}{b}
<\frac12+\frac{s+1}{6s}
+\frac{2(s+1)}{3(4s+3)}
\le\frac12+\frac14+\frac2{11}
=\frac{41}{44}.
$$

The last inequality holds for every $s\ge2$. Also $65/72<41/44$. Thus the actual ordered threshold obeys

$$
\boxed{\Theta_s<\frac{41}{44}.}
\tag{7}
$$

The inherited source-stratum estimate bounds the projective locus of evaluation rank $\rho$ by $\Theta_s\rho-1$. Vanishing of (6) imposes exactly $\rho$ coefficient conditions at that source. Combining (7) with the floor $\rho\ge\rho_s$, the closed locus where (6) is not injective has codimension

$$
\boxed{\operatorname{codim}(\mathrm{Bad})>
1+\frac{3\rho_s}{44}.}
\tag{8}
$$

The same base coefficient is retained in both rows in (6). No two independent base choices are used in this estimate.

For a generic base $\gamma$, the fiber of this bad locus in $\mathcal A^2$ has at least the same codimension; if its projection to the base space is not dense, that generic fiber is empty. Intersect with the base-injection open.

## A finite coefficient subspace certifies the base property

Fix such a base and put

$$
h_s=d_s+1
=2+\left\lfloor\frac12+\frac{3\rho_s}{88}\right\rfloor.
$$

Choose $h_s$ auxiliary first-layer coefficients. The Grassmannian of two-planes in their coefficient index space has dimension $2(h_s-2)$. By construction,

$$
2(h_s-2)\le1+\frac{3\rho_s}{44}
<\operatorname{codim}(\mathrm{Bad}_\gamma).
$$

For any fixed two-plane, its two independent linear combinations map the auxiliary coefficient tuples surjectively to $\mathcal A^2$. The bad-pair estimate therefore remains valid. Incidence over the Grassmannian proves that a generic auxiliary tuple has the following simultaneous property: every two-plane of its coefficient span yields an injective map (6).

Now fix $0\ne u\in P$. If its full projected coefficient-evaluation rank were at most $h_s-2$, its evaluation on the auxiliary $h_s$-space would have a kernel of dimension at least two. A two-plane in that kernel would make both coefficient values of $u$ lie in $C_\gamma Z$, contradicting injectivity of (6). Therefore its rank is at least $h_s-1=d_s$, proving (2).

The auxiliary coefficients only certify a property of the fixed base and its full coefficient action. They do not enlarge the actual two-layer model. The bound holds for every source after those auxiliary choices are forgotten. The property is open in the base-injection locus by projective incidence on $\mathbb P(P)$.

## Unique transfer forced by zero free rank

Choose two actual first layers $A,B:P\to\bar T=T/C_\gamma Z$ on the inherited common-kernel-free open. Let

$$
k=xu_0+yu_1\ne0,
\qquad Au_0=0,\quad Au_1+Bu_0=0,\quad Bu_1=0.
$$

Suppose its first free rank is zero. The exact evaluation containment in [joint-column-separation.md](joint-column-separation.md) then supplies a unique linear transfer

$$
\mathsf R:\mathcal A\longrightarrow P,
\qquad
A\mathsf R(\theta)=F_\theta u_0,
\qquad
B\mathsf R(\theta)=F_\theta u_1.
\tag{9}
$$

Uniqueness uses injectivity of $p\mapsto(Ap,Bp)$. Its rank equals the actual two-source evaluation dimension $e(H)$, where $H=\operatorname{span}(u_0,u_1)$.

Let $\alpha,\beta\in\mathcal A$ be the coefficient tuples defining $A,B$. The three kernel equations give

$$
\mathsf R(\alpha)=-u_0,\qquad
\mathsf R(\beta)=-u_1.
\tag{10}
$$

Thus $H\subset\operatorname{im}\mathsf R$. The two source vectors are independent, since a proportional pair would give a common constant kernel.

For every $[\lambda:\mu]\in\mathbb P^1$, set $u_{\lambda,\mu}=\lambda u_0+\mu u_1$. Equations (9) imply

$$
F_\theta u_{\lambda,\mu}
=(\lambda A+\mu B)\mathsf R(\theta).
$$

Its evaluation rank is therefore the rank of $(\lambda A+\mu B)$ restricted to $\operatorname{im}\mathsf R$. The nonzero vector $u_{\lambda,\mu}$ belongs to that image and is killed by this restriction. Combining with (2) proves

$$
\boxed{\operatorname{rank}\mathsf R=e(H)\ge d_s+1.}
\tag{11}
$$

This excludes a genuine branch of the zero-free-rank stratum. In particular, elementary monotonicity of the Catalan ratios gives $R_s\ge28$ and $B_s\ge84$ for $s\ge2$, hence $\rho_s\ge56$ and $d_s\ge3$. Therefore no nonzero zero-free-rank kernel has a transfer of rank one, two, or three.

The cutoff grows exponentially. Since

$$
\frac{B_s}{R_s}
=\frac{s(2s+5)}{(s-1)(s+4)}\longrightarrow2,
$$

we have

$$
\rho_s\sim2R_s,\qquad
d_s\sim\frac3{44}R_s
\sim\frac{3}{11\sqrt\pi}\frac{16^s}{s^{5/2}}.
\tag{12}
$$

## Remaining large transfer branch

The proof retains the full actual base quotient and applies to arbitrary source vectors, so it is stronger than an ambient multiplication-rank floor or a statement restricted to a prescribed source cone. It also makes no assumption that the generic line kernel is nonzero.

It does not eliminate transfers satisfying (11). Their possible ranks remain much larger than the cutoff, and the actual source plane must still obey the literal dual identities in the joint-column note. In particular, a pure critical source plane can have coefficient-evaluation dimension below $\dim P$, so dimension alone does not contradict the containment defining zero free rank. A rigidity theorem for the remaining transfer, or a nonzero exact second obstruction on that branch, is still needed for levelness.

No finite exterior instance, parameter enumeration, or numerical rank certificate is used. The new input is the uniform shared-base bad-pair codimension and its Grassmann-family consequence; unchanged inherited tensor balancing is used with its stated actual coefficient structure.
