# Exclusion of constant contraction universal syzygies

Date: 2026-10-28. Status: the universal contraction response is faithful modulo $D$ for every $s\ge2$, and the complete constant-contraction class is excluded through one nonempty actual base open for every $s\ge6$. The arbitrary linear universal-syzygy problem and RC remain unresolved.

This excludes non-equivariant constant contractions, not only the invariant symplectic contraction already covered by [universal-coefficient-syzygy.md](universal-coefficient-syzygy.md). The proof first retains the Lefschetz quotient exactly, then applies the established actual-base avoidance theorem to finitely many prescribed response spaces. The contraction coefficients may depend on the eventual base.

## Operator class

Let $\dim W=N=6s+2=2n$, $n=3s+1$, $s\ge2$, and $D=L_W^s$. Put

$$
T=(\Lambda W/(D))_{4s},\qquad
(a_a,a_b,a_c,a_d)=(2s,2s+1,2s+1,2s+2),
\qquad r_i=4s-a_i.
$$

For every ordered pair of slots define

$$
k_{ij}=a_i+a_j-4s\in\{0,1,2,3,4\},
\qquad \eta_{ij}\in\Lambda^{k_{ij}}W^*.
$$

Consider the constant-contraction map

$$
L_i(\theta)=\sum_j\iota_{\eta_{ij}}\theta_j,
\qquad \theta_j\in\Lambda^{a_j}W,
\tag{1}
$$

and its quadratic multiplication response

$$
\boxed{\Phi_\eta(\theta)=
\left[\sum_{i,j}\theta_i\iota_{\eta_{ij}}\theta_j\right]\in T.}
\tag{2}
$$

The output degree of every summand is $a_i+a_j-k_{ij}=4s$. We allow the full exterior coefficient spaces while proving faithfulness; any map that also descends through the natural coefficient quotients by $D$ is included in this larger class.

## Faithfulness after the Lefschetz quotient

**Theorem.** For every $s\ge2$,

$$
\boxed{\Phi_\eta(\theta)=0\text{ in }T\text{ for all }\theta
\quad\Longrightarrow\quad\eta_{ij}=0\text{ for every }i,j.}
\tag{3}
$$

The different polynomial multidegrees in the four independent coefficient slots separate diagonal terms and unordered off-diagonal pairs. For one off-diagonal pair, the parameter space is two copies of $\Lambda^kW^*$, with $k=k_{ij}$. Its symplectic decomposition is

$$
\Lambda^kW^*=\bigoplus_{j\ge0}(L^*)^jP^{k-2j}(W^*).
$$

Here $L^*$ denotes the invariant bivector giving symplectic contraction. Each primitive summand occurs once. The kernel of (2) on the pair is symplectic-invariant. If it were nonzero, it would contain a highest vector of the form $(a\eta,b\eta)$ for one of these primitive types. It therefore suffices to separate these two highest-vector copies. A diagonal block has one copy and is treated by the same witness after polarization.

Write $k=m+2j>0$. Choose a Darboux basis $e_1,f_1,\ldots,e_n,f_n$ and use the highest contraction operator

$$
\iota_\eta=\Lambda^j\iota_{f_1^*\wedge\cdots\wedge f_m^*},
\qquad
\Lambda=\sum_{\ell=1}^n\iota_{f_\ell^*}\iota_{e_\ell^*}.
\tag{4}
$$

The order of these commuting even and alternating factors only changes a fixed nonzero sign. Let $I=\{1,\ldots,m\}$. Choose disjoint sets $J,H\subset\{1,\ldots,a_i\}\setminus I$ of sizes

$$
|J|=j,\qquad |H|=s-1.
$$

There is room for all these indices because

$$
a_i-(m+j+s-1)
=3s+1-a_j+j\ge s-1+j\ge0.
\tag{5}
$$

Define the two actual coefficient forms

$$
x=e_1\cdots e_{a_i},
$$

$$
y=f_I\left(\prod_{\ell\in J}e_\ell f_\ell\right)
f_H\left(\prod_{\ell>a_i}e_\ell\right).
\tag{6}
$$

Their degrees are exactly $a_i,a_j$, since

$$
\deg y=m+2j+s-1+n-a_i=k+4s-a_i=a_j.
$$

The form $x$ is isotropic and contains none of the contracted $f_I$ factors. Thus $\iota_\eta x=0$: if $m>0$, the primitive contraction kills it; if $m=0$, then $j>0$ and $\Lambda x=0$.

The only full Darboux pairs in $y$ are those indexed by $J$. Consequently the primitive contractions remove exactly $f_I$, and $\Lambda^j$ removes exactly these $j$ pairs. Hence

$$
x\iota_\eta y
=c\,e_1\cdots e_n f_H,
\qquad c\ne0,
\qquad y\iota_\eta x=0.
\tag{7}
$$

The nonzero term survives in the actual quotient $T$. Indeed the form

$$
\lambda=f_{\{1,\ldots,n\}\setminus H}
\in\Lambda^{2s+2}W
$$

annihilates $D$: only $s-1$ Darboux pair planes remain outside its support, so every term of $L_W^s\lambda$ is zero. But its top pairing with $e_1\cdots e_n f_H$ is nonzero. It therefore detects (7) modulo $(D)$.

Applying (7) to a highest-vector pair $(a\eta,b\eta)$ forces $a=0$. Interchanging the two slot roles and using the same construction forces $b=0$. For a diagonal block, its polarized response is $x\iota_\eta y+y\iota_\eta x$, which is nonzero by (7); hence that primitive parameter summand is also not in the kernel.

The only order-zero block is the critical diagonal $i=j=a$. Its response is a scalar multiple of $\theta_a^2$. Choose

$$
x=e_1\cdots e_{2s},\qquad
y=f_1\cdots f_{s-1}e_{2s+1}\cdots e_n.
$$

Both forms have degree $2s$, and $(x+y)^2=2xy$ has the same nonzero quotient test as (7). Thus the order-zero scalar vanishes as well. This proves (3).

The proof is specifically after quotienting by $D$. For example, the fact that symplectic contraction sends all of $E_{4s+2}$ into $(D)_{4s}$ does not create a kernel of (2): the bilinear contraction response also contains terms where contractions are distributed between its two factors. The separating witness keeps those terms distinct.

## Parameter dimension

Let $\mathcal H_s$ be the full space of ordered contraction parameters. The multiplicities of orders $0,1,2,3,4$ are $1,4,6,4,1$. Therefore

$$
\boxed{h_s:=\dim\mathcal H_s
=\sum_{k=0}^4\binom4k\binom Nk
=\binom{N+4}{4}=\binom{6s+6}{4}.}
\tag{8}
$$

Faithfulness in (3) gives a finite collection of coefficient tuples $\theta^{(1)},\ldots,\theta^{(r)}$, chosen independently of the base, whose evaluations jointly inject $\mathcal H_s$. One can choose them successively so that $r\le h_s$. For each tuple set

$$
V_j=\{\Phi_\eta(\theta^{(j)}):\eta\in\mathcal H_s\}\subseteq T.
$$

Each $V_j$ is a prescribed linear subspace of dimension at most $h_s$. The dimension of their sum is not needed below; the actual-base avoidance theorem is applied separately to each and its finitely many opens are intersected.

## Transfer through the same actual base

Let $C_\gamma:Z\to T$ be the actual base map. The established fixed-target avoidance theorem in [universal-coefficient-syzygy.md](universal-coefficient-syzygy.md) says that a prescribed $V\subset T$ of dimension less than

$$
\kappa_s=\mu_s B_s,\qquad
\mu_s=\frac34-
\frac{(3s+2)(2s+1)}{(4s+5)(4s+3)},
\qquad
B_s=\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3}
\tag{9}
$$

has $C_\gamma Z\cap V=0$ on a nonempty actual base open, together with injectivity of $C_\gamma$.

For every $s\ge6$,

$$
\boxed{\kappa_s>h_s.}
\tag{10}
$$

At the initial endpoint, the exact scalar values are

$$
\mu_6=\frac{1309}{3132},\qquad
B_6=\frac{2489344}{5},\qquad h_6=111930,
$$

$$
\kappa_6-h_6=\frac{376431874}{3915}>0.
$$

This is a check of closed scalar formulas, not an exterior-instance rank calculation. The inherited inequalities $3/8<\mu_s<3/4$ and $B_{s+1}/B_s>6$ give $\kappa_{s+1}/\kappa_s>3$. Meanwhile, for $s\ge6$,

$$
\frac{h_{s+1}}{h_s}
=\prod_{i=0}^3\frac{6s+12-i}{6s+6-i}
\le\left(\frac{15}{13}\right)^4<3.
$$

Induction proves (10).

Apply actual-base avoidance to the finitely many spaces $V_j$. Their nonempty base opens have a nonempty intersection. If a contraction parameter $\eta$, possibly depending on that base, gives a universal syzygy

$$
\Phi_\eta(\theta)\in C_\gamma Z\qquad\text{for every }\theta,
$$

then $\Phi_\eta(\theta^{(j)})\in V_j\cap C_\gamma Z=0$ for every $j$. Joint faithfulness of the chosen evaluations gives $\eta=0$.

**Theorem.** For every $s\ge6$, one nonempty open of actual base coefficients satisfies

$$
\boxed{
\left[\sum_{i,j}\theta_i\iota_{\eta_{ij}}\theta_j\right]=0
\text{ in }T/C_\gamma Z\text{ for every }\theta
\quad\Longrightarrow\quad\eta=0.}
\tag{11}
$$

This retains the same actual base for every evaluation and every contraction parameter. It includes every constant-contraction operator that descends to the natural effective coefficient space. No freely chosen Grassmannian image is substituted for $C_\gamma Z$.

## Boundary

Faithfulness before the base quotient is proved for all $s\ge2$. The actual-base transfer for the full non-equivariant contraction class is proved here for $s\ge6$; no conclusion for its entire class at $2\le s\le5$ is inferred from the dimension budget. The previously established invariant-contraction and derivation exclusions in their own scopes remain available.

An arbitrary coefficient-linear universal map need not be a constant contraction. This theorem removes a polynomial-dimensional operator family from that remaining classification problem. It does not establish that every possible transport or universal syzygy belongs to the family, and therefore does not yet prove levelness or RC. The proof uses general exterior and representation arguments and scalar inequalities, with no finite exterior enumeration or numerical rank certificate.
