# Coupled carrier tests for actual response transversality

Date: 2026-10-28. Status: exact sufficient criteria and uniform dimensions of surviving dual tests. Generic injection after the carrier quotient remains unproved. This is an all-degree route to the actual universal syzygy problem, not an additional finite coefficient-degree cutoff.

The accepted response map $\Psi$ is injective before actual base division. The problem is whether a nonzero full response can lie in the same actual base image for every coefficient pair. Decomposable coefficient carriers supply two coupled formulations of that requirement. Neither discards $D$ or substitutes an arbitrary target subspace for the actual base.

## Actual setup

Use $s\ge2$, $N=6s+2$, $D=L_W^s$, $T=(\Lambda W/(D))_{4s}$, and the spaces $\mathcal A,P,Z$ from [global-obstruction-closure.md](global-obstruction-closure.md). The coefficient degrees are $a_i=(2s,2s+1,2s+1,2s+2)$ and the source degrees are $r_i=4s-a_i$.

Fix a base in the inherited injection open, with

$$
C:Z\hookrightarrow T,\qquad
J=(CZ)^\perp=\operatorname{Ann}(D,g_0\text{ for all }g)_{2s+2}.
$$

For a decomposable coefficient $\theta\in E_{a_j}$, put

$$
U_\theta=\theta P_j\subset T.
$$

The product is taken modulo $D$. The dual space satisfying the additional literal equation $\lambda\theta=0$ is exactly

$$
\boxed{J_\theta:=J\cap\operatorname{Ann}(\theta)_{2s+2}
=(CZ+U_\theta)^\perp.}
\tag{1}
$$

The equality follows from perfect top pairing with the entire source slot $P_j$. Its $D$ relation, when present, is already annihilated by $J$.

## Abundant actual tests despite loss of the highest orbit

Write

$$
K_s=\binom{6s+2}{2s},\qquad
b_s=\dim T=\frac{3s}{s+1}K_s,\qquad c_s=\dim Z.
$$

The established ratio $c_s/b_s<3/8$ gives

$$
\dim J=b_s-c_s>\frac54K_s.
$$

A decomposable $\theta$ of degree $a_j$ has multiplication image of dimension at most

$$
\dim U_\theta\le\binom{N-a_j}{r_j}
\le\binom{4s+2}{2s}.
$$

Moreover

$$
\frac{\binom{4s+2}{2s}}{K_s}
=\prod_{\ell=0}^{2s-1}\frac{4s+2-\ell}{6s+2-\ell}
<\frac57\frac9{13}\left(\frac23\right)^2
=\frac{20}{91}<\frac14.
$$

Here the first four factors have the displayed bounds for every $s\ge2$, with the fourth strict; all remaining factors are below one. Consequently

$$
\boxed{
\dim J_\theta\ge b_s-c_s-\dim U_\theta>K_s
\qquad\text{for every decomposable coefficient }\theta.}
\tag{2}
$$

Thus the generic absence of decomposable forms inside $J$ does not mean that no actual dual test survives. The tests in (1) are generally high-complexity forms, and a large space of them annihilates each decomposable coefficient.

Dimension alone does not describe their common annihilator in a source degree.

## Exact quotient-image rigidity target

Suppose $L:\mathcal A\to P$ is a universal syzygy after base division. Polarizing and pairing with $\lambda\in J_\theta$ gives, for every coefficient $\eta_i$,

$$
\operatorname{top}(\lambda\eta_iL_{ij}\theta)=0.
$$

Thus

$$
\boxed{
m_{L_{ij}\theta}(\mathcal A_i)\subseteq CZ+U_\theta.}
\tag{3}
$$

Conversely, for fixed $\theta$ and an output $z\in P_i$, annihilation of $J_\theta$ is equivalent to the image containment in (3). This is an exact equivalence of actual quotient conditions.

A sufficient rigidity theorem would be

$$
\left\{z\in P_i:m_z(\mathcal A_i)\subseteq CZ+\theta P_j\right\}
=
\begin{cases}
0,&r_i<a_j,\\
\mathbb C[\theta],&i=j=a.
\end{cases}
\tag{4}
$$

If one actual base satisfies (4) for every decomposable coefficient, then every universal $L$ is zero. Indeed (3) removes all negative-degree blocks, and the remaining critical endomorphism preserves every projected decomposable line. Irreducibility of the projected Grassmannian makes it scalar, and squares spanning the nonzero proper quotient $T/CZ$ remove that scalar.

Equation (4) is proved before base division by the accepted isotropic-descent theorem. It is not established for the actual generic base.

## A two-carrier criterion eliminating every lift degree

There is a different sufficient statement that directly couples all response coefficients. Choose, in each full exterior coefficient space, a finite set of decomposable monomials spanning its natural quotient $\mathcal A_i$. For two such vectors $\theta$ in slot $i$ and $\eta$ in slot $j$, set

$$
V_{\theta,\eta}=\theta P_i+\eta P_j\subset T.
$$

**Proposition.** If one actual injective base satisfies

$$
\boxed{CZ\cap V_{\theta,\eta}=0
\quad\text{for every pair in these finite spanning sets},}
\tag{5}
$$

then there is no nonzero universal $L$ after actual base division.

For every such pair, the polarized response obeys

$$
\Psi(L)(\theta,\eta)\in V_{\theta,\eta}.
$$

If it also lies in $CZ$, (5) makes it zero. Since the chosen coefficient vectors span $\mathcal A$, polarization then gives $\Psi(L)=0$. The accepted injectivity of $\Psi$ gives $L=0$.

This proposition handles an arbitrary base-dependent operator and any polynomial degree of a cleared-denominator lift. If

$$
\Psi(L_m(\gamma))=C_\gamma Z_{m-1}(\gamma),
$$

then (5) at a generic actual base kills every polarized coefficient of the right side, independently of $m$. There is no inference that $m$ is bounded.

For a fixed pair, (5) is equivalent to injectivity of

$$
C_\gamma:Z\longrightarrow T/V_{\theta,\eta}.
\tag{6}
$$

Thus it is an open condition in the actual base coefficients. Proving one witness for each carrier-overlap type would give a nonempty open for each pair; finite intersection would give one base satisfying all of them. No such witness is asserted here.

## Capacity and the unresolved relative rank estimate

There is no dimension obstruction to (6). The preceding binomial bound gives

$$
\dim V_{\theta,\eta}\le
2\binom{4s+2}{2s}<\frac12K_s,
$$

whereas

$$
\dim Z<\frac38b_s,\qquad b_s\ge2K_s.
$$

Hence $\dim Z+\dim V_{\theta,\eta}<b_s$. This only permits injectivity; it does not prove it for the constrained multiplication tensor.

The proved fixed-target avoidance budget does not cover these full carrier images uniformly, as explained in [actual-response-transversality.md](actual-response-transversality.md). A successful proof of (6) would need to use the carrier overlap, the source support, or the actual rank of coefficient evaluation after this particular quotient.

A possible support stratification separates sources carrying almost all factors of one carrier from the remaining sources. The first family has fewer free exterior factors; the second may have small compression into the carrier image. Primitive projection mixes empty and full Darboux pairs, however, so a weight-counting suppression estimate alone is invalid. An exact projected-star estimate or an explicit actual base witness is still missing.

No special carrier overlap has been proved to force an intersection in (5), and no blanket avoidance theorem is claimed. The present result is the exact all-degree criterion (5), the relative rigidity target (4), and the uniform supply of actual tests (2). These provide a coupled alternative to repeating finite lift-degree exclusions.
