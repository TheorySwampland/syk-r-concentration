# Exact eigenstate mass across a Kramers cavity

Status: complete proposed forward consequence, not independently reviewed. The independent leakage theorem, combined with an imaginary-time cocycle, gives a fixed positive amount of mass outside every cavity interval of rank at most a small constant times $N^2$, uniformly over every exact eigenstate of the full iid quartic Hamiltonian at every energy. A separate union over sparse cavity supports gives a uniform $c\log N$ lower bound on cavity measurement entropy. No microscopic gap estimate is used. The strong subsystem ETH proposition remains unresolved.

The [entry](../ENTRY.md) was reread in full before this extension. This note combines [Kramers-cavity leakage](kramers-cavity-leakage.md) with the method of [imaginary-time cavity localization](cavity-imaginary-time-localization.md), extending the latter from a bilinear pinching to every fixed Clifford probe needed here.

## Uniform statement

Use physical normalization $K=\sqrt N H_N$. Fix an odd Hermitian coordinate Clifford monomial $Q$ of degree $d\equiv3\pmod4$, with $d$ independent of $N$, and put

$$
K_0=\frac12(K+QKQ),\qquad V=\frac12(K-QKQ).
\tag{1}
$$

There are constants $\kappa_d,\beta_d,c_d,C_d>0$, independent of $N$, such that with probability at least $1-C_de^{-c_dN}$, the following holds simultaneously for every normalized exact positive-parity eigenstate $K\psi=e\psi$, at every energy $e$, and every interval projection $P_I=\mathbf1_I((K_0)_+)$ with rank at most $\kappa_dN^2$:

$$
\boxed{\|(I-P_I)\psi\|^2\ge\beta_d.}
\tag{2}
$$

In particular (2) applies to every deterministic rank cutoff $r_N=o(N^2)$ for sufficiently large $N$. It strengthens exclusion of complete support in such an interval to a fixed missing mass.

There are also constants $\widetilde\kappa_d>0$ and the same type of $\beta_d>0$ for which (2) holds whenever $P$ is the sum of any at most $\lfloor\widetilde\kappa_d N\rfloor$ complete cavity doublets, without requiring their energies to be consecutive. If $P_j$ are the exact doublet projections and $p_j=\|P_j\psi\|^2$, then

$$
\boxed{
-\sum_jp_j\log p_j
\ge\beta_d\log\bigl(\lfloor\widetilde\kappa_dN\rfloor+1\bigr).
}
\tag{3}
$$

This is entropy of the cavity-energy measurement, with each Kramers doublet treated as one outcome. It is not subsystem entropy or a claim that the inverse participation ratio vanishes.

## A cocycle for a fixed Clifford probe

The normalization in this note differs slightly from the earlier one-mode calculation: it is $\sqrt N H_N$, rather than $\sqrt{N-2}H_N$. In the supplied Jacobian theorem's coefficient convention $6J^2/N^3$, it has

$$
J_N^2=\frac{N^4}{6\binom N4}
=\frac{4N^3}{(N-1)(N-2)(N-3)}\le9
\qquad(N\ge10).
\tag{4}
$$

Set $J_*=3$ and $s_0=(532J_*)^{-1}$. The Jacobian event used in [the imaginary-time note](cavity-imaginary-time-localization.md) has failure at most $2e^{-N}$ and gives

$$
\|e^{-sK}\gamma_ae^{sK}\|\le2
\qquad(|\operatorname{Re}s|\le s_0)
\tag{5}
$$

simultaneously for all Majoranas. This is the same mixed-CAR Hermitian-similarity argument as there, with (4) checking the normalization.

Write $Q(s)=e^{-sK}Qe^{sK}$. Since $Q$ is a phased product of $d$ Majoranas, (5) gives $\|Q(s)\|\le2^d$ on that strip. Cauchy differentiation on a circle of radius $s_0/2$ implies

$$
\|Q'(s)\|\le\frac{2^{d+1}}{s_0}
\qquad(|\operatorname{Re}s|\le s_0/2).
$$

Using $Q(s)^2=I$ and $Q'(s)=[Q(s),K]$, the actual evolved breaking satisfies

$$
V(s)=e^{-sK}Ve^{sK}
=\frac12Q(s)Q'(s),
\qquad
\boxed{\|V(s)\|\le B_d:=4^d/s_0.}
\tag{6}
$$

In particular $\|V\|\le B_d$. The constants are deliberately unoptimized.

For real $t$, the relative cocycle obeys

$$
\frac{d}{dt}(e^{tK}e^{-tK_0})
=V(-t)e^{tK}e^{-tK_0}.
$$

Grönwall and the adjoint relation therefore give both bounds

$$
\|e^{tK}e^{-tK_0}\|\le e^{B_d|t|},
\qquad
\|e^{tK_0}e^{-tK}\|\le e^{B_d|t|}
\qquad(|t|\le s_0/2).
\tag{7}
$$

Choose

$$
t_d=\frac1{2B_d},\qquad a_d=2t_d=\frac1{B_d}=\frac{s_0}{4^d}.
\tag{8}
$$

For every exact full eigenvector $K\psi=e\psi$, (7) at $\pm t_d$ yields

$$
\|e^{\pm t_d(K_0-e)}\psi\|^2\le\mathrm e.
$$

Since $e^{a|x|}\le e^{ax}+e^{-ax}$,

$$
\boxed{
\langle\psi,e^{a_d|K_0-e|}\psi\rangle\le M:=2\mathrm e.
}
\tag{9}
$$

The same event establishes (9) for every vector in every exact eigenspace and every energy. There is no eigenstate union bound and no conditioning on a full eigenvector. In variance-one normalization, (9) controls $\sqrt N(K_0/\sqrt N-E)$ around $E=e/\sqrt N$.

## A small component cannot carry a large energy residual

The following elementary consequence is the key additional input. Let $P$ be any orthogonal projection commuting with $K_0$, and write

$$
u=P\psi,\qquad w=(I-P)\psi,\qquad q=\|w\|.
$$

For $q>0$, let $\mu_w$ be the unnormalized spectral measure of $K_0-e$ in $w$. Commutation and (9) imply

$$
\mu_w(\mathbb R)=q^2,
\qquad \int e^{a_d|x|}\mu_w(dx)\le M.
$$

Thus $\mu_w(|x|>t)\le\min(q^2,Me^{-a_dt})$. Put $\ell=\log(M/q^2)>0$ and split the tail integral for the second moment at $\ell/a_d$:

$$
\begin{aligned}
\|(K_0-e)w\|^2
&=\int_0^\infty2t\,\mu_w(|x|>t)\,dt\\
&\le\frac{q^2}{a_d^2}(\ell^2+2\ell+2)
\le\frac{q^2}{a_d^2}(\ell+2)^2.
\end{aligned}
$$

Since $M=2\mathrm e$ and $0<q\le1$, $\ell+2\le4\log(\mathrm e/q)$. Consequently

$$
\boxed{
\|(K_0-e)(I-P)\psi\|
\le\frac4{a_d}q\log(\mathrm e/q).
}
\tag{10}
$$

At $q=0$ the right-hand side is interpreted as zero. The projection need not be a contiguous energy interval. The factor $q\log(\mathrm e/q)$ tends to zero with the discarded norm, which a global bound $\|K_0-e\|q$ would not supply uniformly in $N$.

## Combining exact stationarity and outgoing strength

Suppose a cavity spectral projection $P$ obeys

$$
PV(I-P)VP\ge\lambda_dP,
\qquad \lambda_d=2d.
\tag{11}
$$

Apply $I-P$ to the exact equation $(K_0+V-e)\psi=0$. Since $[P,K_0]=0$,

$$
(I-P)Vu=-(K_0-e)w-(I-P)Vw.
$$

Equations (6), (10), and $a_d^{-1}=B_d$ give

$$
\begin{aligned}
\sqrt{2d}\sqrt{1-q^2}
&\le\|(I-P)Vu\|\\
&\le4B_dq\log(\mathrm e/q)+B_dq
\le5B_dq\log(\mathrm e/q).
\end{aligned}
\tag{12}
$$

Choose $q_d\in(0,1/2)$ so small that

$$
5B_dq_d\log(\mathrm e/q_d)<\sqrt{3d/2}.
\tag{13}
$$

The function $q\log(\mathrm e/q)$ increases on $(0,1)$. If $q<q_d$, the left side of (12) is at least $\sqrt{3d/2}$ while its right side is smaller, a contradiction. Therefore

$$
\boxed{\|(I-P)\psi\|^2\ge\beta_d:=q_d^2>0.}
\tag{14}
$$

This is an exact full-eigenstate conclusion. The lower bound (11) was proved using independent cavity vectors, but (12) uses it as an operator inequality on $\operatorname{Ran}P$. No Gaussian concentration inequality is reapplied to the disorder-dependent vector $\psi$.

## Interval rank threshold

The [leakage theorem](kramers-cavity-leakage.md) gives, simultaneously for every cavity interval of rank at most $r$,

$$
PV(I-P)VP\ge
\left(v_{N,d}-C_d\left[
\frac{\sqrt{N+r}}{N^{3/2}}+\frac{N+r}{N^2}
\right]\right)P,
\tag{15}
$$

with failure at most $C_de^{-c_d(N+r)}$. Here $v_{N,d}=4d+O_d(N^{-1})$. For every $r_N=o(N^2)$, (11) follows for sufficiently large $N$. More strongly, choose a sufficiently small fixed $\kappa_d>0$ and put $r=\lfloor\kappa_dN^2\rfloor$. The error in (15) is $C_d\kappa_d+o(1)$, so (11) again follows for all sufficiently large $N$. Combining with the single Jacobian event proves (2).

The argument is uniform over intervals whose centers and endpoints are selected after observing the disorder. It does not constrain them to be centered at the full eigenvalue $e$; (9)–(10) automatically pay for the energy of the discarded component relative to that actual eigenvalue.

## Sparse cavity support and entropy

For completeness, the conditional Gaussian proof also gives (11) on arbitrary sparse unions of cavity doublets. This uses a different count from the interval argument.

Condition on $K_0$, whose selected-sector eigenspaces are almost surely doublets. There are $D_N/2=2^{N/2-2}$ doublets. The number of subsets of at most $\ell$ doublets, combined with fixed-radius complex sphere nets on their subspaces, has logarithm at most $C\ell N$. The [conditional scalar bounds](kramers-cavity-leakage.md) with $x$ a sufficiently large multiple of $\ell N$ therefore imply

$$
\|PVP\|\le C_d\sqrt{\ell/N},
\qquad
\|PV^2P-v_{N,d}P\|
\le C_d\left(\frac{\sqrt\ell}{N}+\frac\ell N\right),
\tag{16}
$$

simultaneously on every such support, with failure at most $C_de^{-c_d\ell N}$. Subtracting $(PVP)^2$ gives

$$
PV(I-P)VP\ge
\left(v_{N,d}-C_d\left[\frac{\sqrt\ell}{N}+\frac\ell N\right]\right)P.
\tag{17}
$$

Choose a sufficiently small fixed $\widetilde\kappa_d>0$ and $\ell=\lfloor\widetilde\kappa_dN\rfloor$. Then (17) implies (11) for large $N$. Equations (9)–(14) apply to these noncontiguous spectral projections because they commute with $K_0$. Thus every full exact eigenstate places at least $\beta_d$ mass outside every union of at most $\ell$ cavity doublets.

Order its doublet probabilities decreasingly, $p_1^\downarrow\ge p_2^\downarrow\ge\cdots$. The preceding statement gives $\sum_{j>\ell}p_j^\downarrow\ge\beta_d$, while ordering and normalization give $p_j^\downarrow\le1/(\ell+1)$ for $j>\ell$. Therefore

$$
-\sum_jp_j\log p_j
\ge\sum_{j>\ell}p_j^\downarrow\log(\ell+1)
\ge\beta_d\log(\ell+1),
$$

proving (3). Likewise, any collection of cavity doublets capturing more than $1-\beta_d$ of an exact eigenstate's mass must contain more than $\ell=\Theta_d(N)$ doublets.

The interval bound alone would not imply this entropy growth: two separated point masses can evade every short contiguous block. The sparse-support union, with its smaller linear rank threshold, is needed for (3).

## Scope

This result concerns every exact full eigenstate, including every vector in an eigenspace, on one high-probability event. It requires no central-band restriction and hence applies to the original central eigenstates. The constants are nonzero but unoptimized, and the entropy lower bound is logarithmic rather than extensive.

The conclusion quantifies collective mixing across the independent Kramers cavity. It does not force the Lorentzian overlap between $K_0+V$ and $K_0-V$ to vanish, nor does it estimate the imaginary current cross entry. A physical cavity window can still contain exponentially many doublets, and local subsystem thermalization does not follow from (2) or (3). These remaining limits retain the original probability-after-exact-eigenstate-supremum target unchanged.
