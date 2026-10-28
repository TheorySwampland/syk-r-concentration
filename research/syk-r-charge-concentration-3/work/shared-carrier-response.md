# All-degree shared carrier constraint on a universal response

Date: 2026-10-28. Status: an immediate full-coefficient-degree consequence of the proved uniform one-carrier theorem. It strengthens decomposable diagonal vanishing but does not settle the remaining mixed response.

Retain the actual base open from [carrier-source-incidence.md](carrier-source-incidence.md), on which

$$
CZ\cap\rho P_a=0
$$

for every decomposable critical form $\rho\in E_{2s}$. Write $p=2s$, so the coefficient degrees are $(p,p+1,p+1,p+2)$ and the source degrees are $(p,p-1,p-1,p-2)$.

For fixed decomposable $\rho$, define its common-carrier coefficient space

$$
\mathcal A_\rho
=\{(\rho u_a,\rho u_b,\rho u_c,\rho u_d):
u_a\in\mathbb C,\ u_b,u_c\in W,\ u_d\in E_2\}
\subseteq\mathcal A.
$$

The usual $D$ relations are retained in $\mathcal A$.

## Coupled response vanishing

**Proposition.** If $L:\mathcal A\to P$ is an actual universal syzygy after this same base quotient, then

$$
\boxed{\Psi(L)|_{\operatorname{Sym}^2\mathcal A_\rho}=0
\quad\text{in }T
\quad\text{for every decomposable }\rho.}
\tag{1}
$$

For $\theta_i=\rho u_i$, the universal response is

$$
m(\theta,L\theta)
=\rho\left[\sum_i u_i(L\theta)_i\right]\in\rho P_a.
$$

Each term in brackets has degree $p$. By the actual universal identity, this response also belongs to $CZ$. The uniform one-carrier theorem makes it zero in $T$. Polarizing inside the linear space $\mathcal A_\rho$ proves (1).

This tests arbitrary mixtures of the four coefficient slots sharing one carrier, not only a decomposable vector in a single slot.

## Polynomial base lifts

Suppose a cleared-denominator polynomial lift satisfies

$$
\Psi(L_m(\gamma))=C_\gamma Z_{m-1}(\gamma).
$$

For every base in the above open and every $\theta,\eta\in\mathcal A_\rho$, equation (1) and injectivity of $C_\gamma$ imply

$$
Z_{m-1}(\gamma;\theta,\eta)=0.
$$

It is a polynomial identity in the base coordinates, so it holds identically:

$$
\boxed{
Z_{m-1}|_{\operatorname{Sym}^2\mathcal A_\rho}=0
\quad\text{in every base degree}.}
\tag{2}
$$

In particular, all coefficients of the polynomial lift lie in the fixed quadratic ideal of this common-carrier family. The usual single-slot Grassmannian Plücker constraints are included in (2).

## Carrier pairs already covered

If two decomposable coefficient carriers $\theta,\eta$ have a common decomposable divisor of degree at least $p$, choose a degree-$p$ divisor $\rho$ of that common factor. Then

$$
\theta P_i+\eta P_j\subseteq\rho P_a.
$$

Thus the same actual base already has

$$
CZ\cap(\theta P_i+\eta P_j)=0.
\tag{3}
$$

The unresolved two-carrier criterion may therefore be restricted to overlap patterns whose common factor has degree at most $2s-1$. This includes the important opposite-factor configuration with a common $(2s-1)$-factor; that configuration was collectively detected but has not been removed for one generic base by the present argument.

## Boundary

The common-carrier equations alone do not imply $\Psi(L)=0$. For example, a critical degree-zero exterior derivation gives zero response on these common-carrier coefficient spaces, even though its full quadratic response need not vanish. Its exclusion as an actual universal syzygy uses the separate faithful-operator theorem.

No new polynomial degree cutoff is asserted. Equations (1)--(2) are constraints in all base degrees, while (3) removes a complete family of carrier-overlap types. The remaining mixed response and full actual two-carrier injection stay open.
