# Exclusion of invariant and derivation universal syzygies

Date: 2026-10-28. Status: two actual operator classes are excluded uniformly for every $s\ge2$. A complete classification of arbitrary coefficient-linear universal syzygies remains open.

The universal syzygy required by the rank-one pencil descent cannot come from a symplectic-equivariant operator, a degree-zero exterior derivation in the critical slot, or their sum. The derivation exclusion uses the actual shared base: one nonempty base open is faithful on the entire conformal-symplectic operator space after quotienting. The proof does not replace the base image by an arbitrary subspace.

## Setup

Let $E=\Lambda W$, $\dim W=N=6s+2$, $s\ge2$, and $D=L_W^s$. Put

$$
T=(E/(D))_{4s}\simeq L_W^{s-1}P_L^{2s+2}W,
\qquad \bar T=T/C_\gamma Z,
$$

where $C_\gamma:Z\to T$ is the actual base map. The coefficient degrees and source degrees are

$$
(a_a,a_b,a_c,a_d)=(2s,2s+1,2s+1,2s+2),
\qquad r_g=4s-a_g.
$$

Use the natural coefficient quotients by $D$,

$$
\mathcal A=(E_{2s}/\mathbb CD)
\oplus(E_{2s+1}/DW)^2
\oplus(E_{2s+2}/DE_2),
$$

$$
P=(E_{2s}/\mathbb CD)\oplus E_{2s-1}^2\oplus E_{2s-2}.
$$

The actual multiplication is $F_\theta p=[\sum_g\theta_gp_g]\in\bar T$. Further coefficient directions that act trivially after the base quotient cause no ambiguity: a universal syzygy annihilates them whenever the combined coefficient action has zero common kernel, by polarization.

The target from [pencil-generator-constraint.md](pencil-generator-constraint.md) is a linear map

$$
L:\mathcal A\longrightarrow P,
\qquad
\boxed{F_\theta L(\theta)=0\quad\text{for all }\theta.}
\tag{1}
$$

Its polarization is

$$
F_\theta L(\eta)+F_\eta L(\theta)=0.
\tag{2}
$$

The inherited principal endomorphism theorem concerns a different polynomial module, with a specific complete linear resolution and self-dual pairing. Neither that module nor those hypotheses have been identified here. No self-adjointness assertion from it is imported.

## The raw exterior identity has no solution

There is a useful sharp distinction between (1) and its unquotiented counterpart. Replace $\mathcal A,P$ by the full exterior spaces in their stated degrees, and require

$$
\sum_g\theta_gL_g(\theta)=0\quad\text{in }E_{4s}
\quad\text{for every }\theta.
\tag{3}
$$

Then $L=0$.

To prove this, polarize individual coefficient slots. For a block $f:E_b\to E_{4s-a}$, the resulting equation has the form

$$
x f(y)+y h(x)=0
\qquad(x\in E_a,\ y\in E_b),
\tag{4}
$$

with $a,b\in\{2s,2s+1,2s+2\}$. Fix a coordinate monomial $y=e_Y$, and a monomial coefficient $e_S$ in $f(y)$ whose support does not contain $Y$. Since

$$
N\ge4s+b=a+(4s-a)+b,
$$

there is an $a$-set $X$ disjoint from $S\cup Y$. In (4), the coefficient of $e_{X\cup S}$ on the left comes only from that coefficient of $f(y)$. The right summand is divisible by $e_Y$, whereas $e_{X\cup S}$ is not. Thus the coefficient vanishes. It follows that $f(y)$ is divisible by $y$.

Whenever $a+b>4s$, its output degree is smaller than $b$, so $f=0$. This removes every block except the unique critical diagonal $E_{2s}\to E_{2s}$. On that diagonal, the same argument gives $L(e_Y)=c_Ye_Y$. For disjoint $2s$-sets $X,Y$, polarization gives $c_X+c_Y=0$. Every $Y$ belongs to a triple of pairwise disjoint $2s$-sets because $N\ge6s$. The three pair equations force $c_Y=0$. This proves the claim.

This argument does not apply after quotienting by $D$ or the actual base. Those relations can absorb monomials used in (4). The following exclusions retain those quotients.

## Every equivariant universal map is zero

**Theorem.** If $C_\gamma Z$ is a proper subspace of $T$, every $\operatorname{Sp}(W)$-equivariant map $L:\mathcal A\to P$ satisfying (1) is zero.

Let $m:\mathcal A\otimes P\to T$ be multiplication before the base quotient. If $L$ is equivariant, then

$$
V_L=\operatorname{span}\{m(\theta,L\theta):\theta\in\mathcal A\}
$$

is symplectic-invariant. The target $T\simeq P_L^{2s+2}W$ is irreducible. Since (1) puts $V_L$ inside the proper subspace $C_\gamma Z$, necessarily $V_L=0$. Thus (1)--(2) already hold in $T$.

The highest primitive coefficient spaces in the $b,c,d$ slots are respectively $P^{2s+1},P^{2s+1},P^{2s+2}$. None occurs in any source slot, whose primitive degrees are at most $2s$. Equivariance therefore makes $L$ zero on each of these highest coefficient spaces. Polarizing against a highest coefficient in slot $g\in\{b,c,d\}$ gives

$$
\theta_g(L\eta)_g=0\quad\text{in }T
\qquad\text{for every }\theta_g\in P^{a_g},\ \eta\in\mathcal A.
\tag{5}
$$

The action of the highest coefficient space $P^{a_g}$ has zero common kernel on its source slot. Here is an explicit verification on every primitive component. Write a highest source as $L^j e_1\cdots e_d$, with $d=r_g-2j$, and set $h=s-1-j$. Choose a primitive coefficient having opposite Darboux vectors on $h$ selected source indices and fresh singleton vectors on the other coefficient indices. The product has $h$ full pairs and $2s+2$ singleton factors. Exactly $j$ pair planes remain unused, so the source factor $L^j$ completes them and gives a nonzero multiple of $L^{s-1}$ times a primitive singleton monomial. All indices are available because the union uses $3s+1-j$ pair planes. Equivariance makes the action injective on each irreducible source component, and the source decomposition is multiplicity-free. This proves the common-kernel assertion.

Thus (5) kills all three noncritical output rows of $L$. Polarization against the critical coefficient slot then kills every noncritical input column, since the full critical multiplication tensor also has zero common source kernel by the same witness. Only the critical diagonal remains.

Decompose it as

$$
E_{2s}/\mathbb CD=\bigoplus_{i=1}^s L^{s-i}P^{2i}.
$$

By equivariance, $L$ acts by a scalar $\lambda_i$ on each summand. The product of the top primitive component with itself is nonzero in $T$. For example, use

$$
e_1\cdots e_{2s},\qquad
f_1\cdots f_{s-1}e_{2s+1}\cdots e_{3s+1}.
$$

Their product is a nonzero multiple of $L^{s-1}$ times a $2s+2$-singleton monomial. Polarization therefore gives $2\lambda_s=0$. The same opposite-pair construction couples $P^{2s}$ nontrivially to every $L^{s-i}P^{2i}$; it then gives $\lambda_s+\lambda_i=0$, so all $\lambda_i$ vanish.

This excludes all invariant combinations of Lefschetz multiplication, symplectic contraction, and primitive projections between the four slots. It does not make an arbitrary base-dependent map equivariant.

## Avoidance of a prescribed target subspace

The following uses the actual base tensor rather than a freely chosen image in a Grassmannian. Let

$$
B_s=\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3},\qquad
\beta_s=\frac{\dim Z}{\dim T}
=\frac{(3s+2)(2s+1)}{(4s+5)(4s+3)},
\qquad \mu_s=\frac34-\beta_s.
\tag{6}
$$

The actual base balancing gives source Gram $I$, coefficient Gram bounded by $\alpha_s I$ with $\alpha_s<1/4$, and target Gram $\beta_s I$. The [uniform base evaluation theorem](zero-free-rank.md) gives

$$
\operatorname{rank}(\gamma\mapsto C_\gamma z)\ge B_s
\quad(0\ne z\in Z).
$$

**Lemma.** For any fixed subspace $V\subset T$ of dimension $h<\mu_sB_s$, a nonempty actual base open satisfies

$$
\boxed{C_\gamma:Z\to T/V\text{ injective}.}
\tag{7}
$$

In particular, $C_\gamma$ is injective and $C_\gamma Z\cap V=0$ there.

For a source evaluation-rank-$\rho$ stratum, the inherited Gram tangent argument bounds its projective dimension by $(\alpha_s+\beta_s)\rho-1$. The condition $C_\gamma z\in V$ imposes at least $\rho-h$ coefficient equations. Its incidence projection therefore has codimension at least

$$
(1-\alpha_s-\beta_s)\rho-h+1
>\mu_sB_s-h+1>1.
\tag{8}
$$

Projectivization in $z$ is proper, so the bad locus is closed. This proves (7). The same base coefficient is used in every equation; the estimate is not an assumption about random subspaces of $T$.

A consequence useful beyond the present class is the following. Suppose a prescribed linear operator space $\mathcal H\subset\operatorname{End}(T)$ and finitely many spanning vectors $t_j\in T$ satisfy

$$
\dim(\mathcal Ht_j)<\mu_sB_s\quad\text{for every }j.
$$

Intersecting the finitely many opens (7) gives

$$
\boxed{Q(T)\subseteq C_\gamma Z,\ Q\in\mathcal H
\quad\Longrightarrow\quad Q=0.}
\tag{9}
$$

Indeed $Qt_j\in C_\gamma Z\cap\mathcal Ht_j=0$ for every spanning vector. The operator space and spanning vectors must be prescribed independently of the chosen base. No claim that every universal $L$ factors through such an operator space is made.

## Faithfulness on the conformal symplectic operator space

Let $\mathfrak g=\mathfrak{csp}(W)$ act on $T$. For a highest primitive vector $t=L^{s-1}e_1\cdots e_{2s+2}$,

$$
\dim(\mathfrak g t)=6s^2+5s=:d_s^{\rm tan}.
\tag{10}
$$

This is the tangent dimension of the cone over the isotropic Grassmannian: its projective dimension is

$$
(2s+2)(4s)-\frac{(2s+2)(2s+1)}2=6s^2+5s-1.
$$

The symplectic torus already scales the highest vector, so adding the conformal center adds no further tangent dimension.

The margin required in (7) holds for every $s\ge2$:

$$
\boxed{\mu_sB_s>d_s^{\rm tan}.}
\tag{11}
$$

Here is a uniform elementary proof. Since $0<\beta_s<3/8$, one has $3/8<\mu_s<3/4$. Also

$$
\frac{B_{s+1}}{B_s}
=\frac{8(s-1)(2s+7)}{s(s+5)}>6
\quad(s\ge2),
$$

because subtracting six has numerator $2(5s^2+5s-28)>0$. Thus $(\mu_{s+1}B_{s+1})/(\mu_sB_s)>3$. On the other hand,

$$
\frac{d_{s+1}^{\rm tan}}{d_s^{\rm tan}}<3,
$$

because $3d_s^{\rm tan}-d_{s+1}^{\rm tan}=12s^2-2s-11>0$. At the initial endpoint,

$$
\mu_2B_2=\frac{5649}{143}>34=d_2^{\rm tan}.
$$

Induction proves (11). This endpoint is a scalar inequality in the closed formulas, not an exterior-instance rank calculation.

The highest orbit spans the irreducible space $T$. Choose a finite spanning subset $t_j$ of that orbit. Each $\mathfrak g t_j$ has dimension (10). Apply (9) and (11) to obtain one nonempty actual base open on which

$$
\boxed{\delta_T(T)\subseteq C_\gamma Z,
\quad\delta\in\mathfrak{csp}(W)
\quad\Longrightarrow\quad\delta=0.}
\tag{12}
$$

The last implication uses faithfulness of the conformal-symplectic action on $T$: the symplectic Lie algebra acts faithfully in this nontrivial irreducible representation, while the conformal center acts by the nonzero exterior-degree scalar $4s$. A scalar action cannot cancel a symplectic action, whose trace is zero.

## Pure exterior derivation and its invariant extension

Suppose a universal map is supported in the critical row and column and has the form

$$
L_a(\theta)=\delta(\theta_a),\qquad L_b=L_c=L_d=0,
$$

where $\delta$ is a degree-zero exterior derivation induced by an endomorphism of $W$. For this to descend through $E_{2s}/\mathbb CD$, one needs $\delta D\in\mathbb CD$. Since

$$
\delta D=sL^{s-1}\delta L
$$

and multiplication by $L^{s-1}$ is injective on $E_2$, this forces $\delta L\in\mathbb CL$: the derivation is conformal symplectic.

The critical coefficient has even degree, so

$$
\theta\delta\theta=\tfrac12\delta(\theta^2).
$$

Squares of $2s$-forms span $T$ by polarization of exterior products. Therefore (1) implies $\delta_T(T)\subseteq C_\gamma Z$. Equation (12) proves that this entire pure derivation class is zero on the stated actual base open.

The same open excludes the larger class

$$
\boxed{L=L_{\rm inv}+L_\delta,}
\tag{13}
$$

where $L_{\rm inv}$ is any symplectic-equivariant map between the four natural coefficient and source spaces, and $L_\delta$ is the critical derivation just described. Absorb the scalar derivation into $L_{\rm inv}$, so $\delta\in\mathfrak{sp}(W)$. On a coefficient $\theta\in P^{2s}$ in the critical slot, equivariance gives $L_{\rm inv}(\theta)=\lambda_s\theta$ in that slot, with no other output. Hence the universal response is

$$
\theta L\theta=
\left(\lambda_s\operatorname{id}+\tfrac12\delta_T\right)(\theta^2).
$$

Squares from $P^{2s}$ already span $T$: the symmetric primitive product is nonzero by the explicit witness above, so its image is the full irreducible target. The operator in parentheses belongs to the conformal-symplectic operator space. Equation (12) forces it to vanish, and trace separates $\lambda_s=0$ and $\delta=0$. The remaining equivariant universal map vanishes by the preceding theorem.

## Consequence and boundary

If the generic actual pencil has $\dim K_1=1$ and zero first free response, the descent theorem forces a nonzero universal $L$. The present result shows that it must lie outside (13), and outside the raw multiplication classes excluded by (3). It must also have rank at least the exponential transfer cutoff in [zero-free-rank.md](zero-free-rank.md).

This does not exclude every base-dependent non-equivariant linear map $\mathcal A\to P$. Such a map can mix primitive components and coefficient slots without arising from a derivation or an invariant contraction operator. The faithful-operator criterion (9) applies to further prescribed classes only after an actual factorization of their quadratic response through that operator class is proved. Arbitrary low-order contractions are not asserted to have that factorization.

Thus no universal rank-one-pencil exclusion or levelness theorem is claimed. The proved progress is an all-$s$ exclusion of the invariant and first-order derivation classes through the same actual base, together with a reusable fixed-target avoidance estimate. No finite exterior instance, numerical rank certificate, or independent re-audit of the inherited tensor theorem is used.
